"""Unexecuted A1 reference measurement primitives; no dispatch authority.
Runtime/codec acceptance and actual tensor parity remain HOLD.
"""
from dataclasses import dataclass
import hashlib
import json


def _digest(parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=True, separators=(",", ":")).encode("ascii")).hexdigest()


def _valid_sha(value):
    return isinstance(value, str) and len(value)==64 and all(c in "0123456789abcdef" for c in value)


@dataclass(frozen=True)
class StateEnvelope:
    model: object
    architecture: str
    checkpoint_id: str
    session_id: str
    position: int
    retained_start: int
    prefix_chain: tuple
    provenance: str
    payload: tuple
    weight_epoch: int
    issuer: object
    payload_stamp: tuple


def _payload_stamp(payload,architecture):
    tensors=tuple(v for pair in payload for v in pair) if architecture=="A" else payload
    if any(v.device.type!="cpu" or str(v.dtype)!="torch.float32" for v in tensors):
        raise ValueError("state dtype/device")
    return tuple((id(v),v._version,tuple(v.shape)) for v in tensors)


def _issue(model,session_id,position,retained_start,chain,provenance,payload,*,binding=None):
    checkpoint,epoch,issuer=model.require_weight_binding() if binding is None else binding
    return StateEnvelope(model,model.architecture,checkpoint,session_id,position,
                         retained_start,chain,provenance,payload,epoch,issuer,
                         _payload_stamp(payload,model.architecture))


def fresh_state(model, session_id, *, position=0, reset_from=None):
    if not isinstance(session_id,str) or not session_id or type(position) is not int or not 0<=position<=256:
        raise ValueError("session identity")
    if reset_from is None and position!=0:
        raise ValueError("initial position")
    if reset_from is not None:
        _validate_state(model,reset_from,session_id,position,reset_from.prefix_chain[-1])
    provenance = "initial" if reset_from is None else "reset:"+reset_from.prefix_chain[-1]
    root = _digest((model.architecture,model.checkpoint_id,session_id,position,provenance))
    return _issue(model,session_id,position,position,(root,),provenance,model.initial_state())


def _validate_state(model, state, session_id, position, expected_prefix,*,binding=None):
    checkpoint,epoch,issuer=model.require_weight_binding() if binding is None else binding
    if type(state) is not StateEnvelope or state.model is not model or state.architecture!=model.architecture or state.checkpoint_id!=checkpoint or state.session_id!=session_id or state.weight_epoch!=epoch or state.issuer is not issuer:
        raise ValueError("state identity")
    if state.payload_stamp!=_payload_stamp(state.payload,state.architecture):
        raise ValueError("state identity")
    if state.position!=position or not 0<=state.retained_start<=position<=256 or len(state.prefix_chain)!=position-state.retained_start+1 or state.prefix_chain[-1]!=expected_prefix or not all(_valid_sha(x) for x in state.prefix_chain):
        raise ValueError("position/prefix lineage")
    if len(state.payload)!=6:
        raise ValueError("state arity")
    if state.architecture=="A":
        count=position-state.retained_start
        if any(tuple(k.shape)!=(count,4,28) or tuple(v.shape)!=(count,4,28) for k,v in state.payload):
            raise ValueError("KV lineage length")
    elif state.architecture in ("B","C"):
        shape=(112,) if state.architecture=="B" else (8,112)
        if any(tuple(h.shape)!=shape for h in state.payload):
            raise ValueError("payload shape")
    else:
        raise ValueError("unknown architecture")


def source_path(model, events, *, session_id, initial_state=None, start_position=0, expected_prefix=None):
    if type(start_position) is not int or not 0<=start_position<256 or not 1<=len(events)<=256-start_position:
        raise ValueError("episode budget")
    binding=model.require_weight_binding()
    if initial_state is None:
        if start_position!=0 or expected_prefix is not None:
            raise ValueError("missing prefix")
        state=fresh_state(model,session_id)
    else:
        state=initial_state
        _validate_state(model,state,session_id,start_position,expected_prefix)
    outputs,traces,vectors=[],[],[]
    for position,event in enumerate(events,start_position):
        # Exact canonical event digest is issued by the future accepted codec.
        # Caller must bind it to input bytes; it is not a proof from a supplied string.
        event_hash=canonical_event_digest(event)
        if event.get("event_sha256")!=event_hash:
            raise ValueError("event digest mismatch")
        _validate_state(model,state,session_id,position,state.prefix_chain[-1],binding=binding)
        logits,payload,vector,trace=model._step_payload(position=position,
            kind=event["kind"],token_id=event.get("token_id"),
            patch_values=event.get("patch_values"),states=state.payload)
        chain=state.prefix_chain+(_digest((state.prefix_chain[-1],position,event_hash)),)
        state=_issue(model,session_id,position+1,state.retained_start,chain,state.provenance,payload,binding=binding)
        outputs.append(logits); traces.append(trace); vectors.append(vector)
    if model.require_weight_binding()!=binding:
        raise ValueError("weight binding changed during path")
    return tuple(outputs),state,tuple(vectors),tuple(traces)


def rollback_attention(model,state,*,session_id,keep_position,expected_prefix):
    _validate_state(model,state,session_id,state.position,expected_prefix)
    if state.architecture!="A" or type(keep_position) is not int or not state.retained_start<=keep_position<=state.position:
        raise ValueError("rollback scope")
    keep=keep_position-state.retained_start
    return _issue(model,session_id,keep_position,state.retained_start,
        state.prefix_chain[:keep+1],"rollback:"+state.prefix_chain[-1],
        tuple((k[:keep],v[:keep]) for k,v in state.payload))


def answer_loss(torch, logits, answer_targets):
    if not 1 <= len(answer_targets) <= 16:
        raise ValueError("answer targets")
    positions = [pair[0] for pair in answer_targets]
    if len(set(positions)) != len(positions):
        raise ValueError("duplicate predictor")
    for pos, token in answer_targets:
        if type(pos) is not int or not 0 <= pos < len(logits) or type(token) is not int or not 0 <= token < 512:
            raise ValueError("target range")
    pred = torch.stack([logits[pos] for pos in positions])
    target = torch.tensor([token for _, token in answer_targets], dtype=torch.long, device="cpu")
    return torch.nn.functional.cross_entropy(pred, target, reduction="sum"), len(positions)


def optimizer_groups(model):
    matrix, other = [], []
    for parameter in model.parameters():
        (matrix if parameter.ndim >= 2 else other).append(parameter)
    return [{"params": matrix, "weight_decay": 0.01},
            {"params": other, "weight_decay": 0.0}]


def warmup_cosine_multiplier(step, total_steps):
    # Proposed rounding. Must be frozen before measuring schedules.
    import math
    if type(step) is not int or type(total_steps) is not int or not 1 <= step <= total_steps:
        raise ValueError("schedule")
    warm = max(1, (total_steps+19)//20)
    if step <= warm:
        return step/warm
    return 0.1+0.9*(1+math.cos(math.pi*(step-warm)/(total_steps-warm)))/2



def reset_state(model, state, *, session_id, expected_prefix):
    _validate_state(model,state,session_id,state.position,expected_prefix)
    return fresh_state(model,session_id,position=state.position,reset_from=state)


def make_optimizer(torch,model,lr):
    if lr<=0:
        raise ValueError("lr")
    return torch.optim.AdamW(optimizer_groups(model),lr=lr,betas=(0.9,0.95),eps=1e-8)


def disposable_step_contract(torch, model, optimizer, *, selected_lr, phase, step, total_steps, state_step, parameter_steps):
    """MS02: validate a disposable representative populated AdamW state.
    Caller restores exact scratch weights/optimizer/RNG outside measured unit.
    State preparation and restoration are separate charged events.
    """
    import math
    if phase not in ("source","H","adapt") or selected_lr not in (0.0003,0.001):
        raise ValueError("phase LR contract")
    if type(step) is not int or type(total_steps) is not int or not 1<=step<=total_steps:
        raise ValueError("schedule")
    if phase=="source" and total_steps>1024 or phase=="H" and total_steps>64:
        raise ValueError("phase exposure ceiling")
    if phase=="adapt" and total_steps!=40:
        raise ValueError("adapt schedule")
    if type(state_step) is not int or state_step<0 or state_step!=step-1:
        raise ValueError("optimizer step provenance")
    model.require_weight_binding()
    if not isinstance(optimizer,torch.optim.AdamW):
        raise ValueError("optimizer")
    names={id(param):name for name,param in model.named_parameters()}
    if type(parameter_steps) is not dict or set(parameter_steps)!=set(names.values()) or any(type(v) is not int or not 0<=v<=state_step for v in parameter_steps.values()):
        raise ValueError("per-parameter optimizer step roster")
    for group in optimizer.param_groups:
        for param in group["params"]:
            count=parameter_steps[names[id(param)]]
            st=optimizer.state.get(param)
            if not st:
                if count!=0:
                    raise ValueError("missing populated optimizer state")
                continue
            if set(st)!={"step","exp_avg","exp_avg_sq"}:
                raise ValueError("optimizer state schema")
            counter=st["step"]
            if counter.numel()!=1 or counter.device.type!="cpu" or float(counter.item())!=count:
                raise ValueError("optimizer state step")
            for key in ("exp_avg","exp_avg_sq"):
                value=st[key]
                if value.shape!=param.shape or value.dtype!=torch.float32 or value.device.type!="cpu":
                    raise ValueError("optimizer state tensor")
                if not bool(value.isfinite().all().item()) or (key=="exp_avg_sq" and bool((value<0).any().item())):
                    raise ValueError("optimizer state values")
    base=selected_lr*{"source":1.0,"H":0.5,"adapt":0.25}[phase]
    lr=base*warmup_cosine_multiplier(step,total_steps)
    if not math.isfinite(lr) or lr<=0:
        raise ValueError("scheduled LR")
    return lr


def _masked_step_reference(torch, model, optimizer, batch_rows, *, expected_effective_positions, adaptation, selected_lr, phase, step, total_steps, state_step, parameter_steps):
    """One disposable full-step primitive, not a training loop.
    Logical padded/masked rows: trailing pads skipped, no state from pad.
    Reference path counts valid positions, not dense padded compute.
    Caller must supply distinct sessions, exact codec and admitted optimizer.
    """
    if not batch_rows or type(expected_effective_positions) is not int:
        raise ValueError("batch contract")
    if adaptation:
        if len(batch_rows)!=8 or not 8<=expected_effective_positions<=2048:
            raise ValueError("adaptation batch8 position contract")
    elif expected_effective_positions!=4096:
        raise ValueError("source/H effective position contract")
    # Enforce model ownership and frozen optimizer parameters; no scheduler loop.
    if not isinstance(optimizer,torch.optim.AdamW):
        raise ValueError("optimizer type")
    expected_params={id(v) for v in model.parameters()}
    listed=[v for group in optimizer.param_groups for v in group["params"]]
    if len(listed)!=len(expected_params) or {id(v) for v in listed}!=expected_params:
        raise ValueError("optimizer ownership")
    for group in optimizer.param_groups:
        if tuple(group["betas"])!=(0.9,0.95) or group["eps"]!=1e-8 or group["lr"]<=0:
            raise ValueError("optimizer contract")
        if any(group["weight_decay"]!=(0.01 if v.ndim>=2 else 0.0) for v in group["params"]):
            raise ValueError("weight decay contract")
    width=len(batch_rows[0]["events"])
    if not 1<=width<=256:
        raise ValueError("padded width")
    seen=set(); prepared=[]; effective=0
    for row in batch_rows:
        events,mask,targets,sid=row["events"],row["valid_mask"],row["answer_targets"],row["session_id"]
        if sid in seen or len(events)!=width or len(mask)!=width or any(type(v) is not bool for v in mask):
            raise ValueError("batch contract")
        seen.add(sid); n=sum(mask)
        if not 1<=n<=256 or tuple(mask)!=(True,)*n+(False,)*(width-n):
            raise ValueError("right padding")
        if any(event is not None for event in events[n:]):
            raise ValueError("nonempty pad")
        if not 1<=len(targets)<=16 or any(type(pos) is not int or type(token) is not int or not 0<=token<512 or pos<0 or pos+1>=n or events[pos+1].get("token_id")!=token or events[pos+1].get("kind") not in (0,3) for pos,token in targets) or len({pos for pos,_ in targets})!=len(targets):
            raise ValueError("teacher forcing target alignment")
        if tuple(targets)!=bound_answer_targets(events[:n]):
            raise ValueError("answer field coverage mismatch")
        prepared.append((sid,events[:n],targets)); effective+=n
    if effective!=expected_effective_positions:
        raise ValueError("effective positions")
    if (phase=="adapt")!=adaptation:
        raise ValueError("phase mismatch")
    # Scheduler calculation and LR application are part of the complete step.
    scheduled_lr=disposable_step_contract(torch,model,optimizer,selected_lr=selected_lr,
        phase=phase,step=step,total_steps=total_steps,state_step=state_step,parameter_steps=parameter_steps)
    for group in optimizer.param_groups:
        group["lr"]=scheduled_lr
    optimizer.zero_grad(set_to_none=True)
    terms=[]; count=0; traces=[]
    for sid,events,targets in prepared:
        logits,_,_,trace=source_path(model,events,session_id=sid)
        loss,n=answer_loss(torch,logits,targets)
        terms.append(loss); count+=n; traces.append(trace)
    loss=torch.stack(terms).sum()/count
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True)
    # Invalidate even if optimizer.step raises after a partial update.
    model.invalidate_weight_binding()
    optimizer.step()
    return {"loss":loss.detach(),"effective_positions":effective,"answer_tokens":count,"traces":tuple(traces),"scheduled_lr":scheduled_lr,"step":step}


def full_step_reference(torch, model, optimizer, batch_rows, *, selected_lr, phase, step, total_steps, state_step, parameter_steps):
    return _masked_step_reference(torch,model,optimizer,batch_rows,
        expected_effective_positions=4096,adaptation=False,selected_lr=selected_lr,
        phase=phase,step=step,total_steps=total_steps,state_step=state_step,parameter_steps=parameter_steps)


def adaptation_step_reference(torch,model,optimizer,batch_rows,*,expected_effective_positions,selected_lr,step,state_step,parameter_steps):
    """One disposable batch8 adaptation step. No 40-step loop or runner."""
    return _masked_step_reference(torch,model,optimizer,batch_rows,
        expected_effective_positions=expected_effective_positions,adaptation=True,
        selected_lr=selected_lr,phase="adapt",step=step,total_steps=40,state_step=state_step,parameter_steps=parameter_steps)


def native_decode(model, prefill_events, *, session_id, initial_state=None,
                  start_position=0, expected_prefix=None, max_tokens=16):
    """Raw greedy reference. First logits derived from this exact prefix.
    Invalid native output is retained, never repaired or silently dropped.
    """
    if type(max_tokens) is not int or not 1<=max_tokens<=16:
        raise ValueError("decode contract")
    outputs,state,_,prefill_trace=source_path(model,prefill_events,session_id=session_id,
        initial_state=initial_state,start_position=start_position,expected_prefix=expected_prefix)
    logits=outputs[-1]; raw=[]; traces=list(prefill_trace)
    for _ in range(max_tokens):
        if state.position>=256:
            return tuple(raw),state,tuple(traces),"POSITION_LIMIT"
        if tuple(logits.shape)!=(512,) or not bool(logits.isfinite().all().item()):
            return tuple(raw),state,tuple(traces),"INVALID_LOGITS"
        token=int(logits.argmax(dim=0).item())
        raw.append(token)
        if not (token==2 or 12<=token<=15 or 32<=token<=231 or 256<=token<512):
            return tuple(raw),state,tuple(traces),"INVALID_NATIVE_TOKEN"
        event=token_event(3,token)
        outputs,state,_,trace=source_path(model,(event,),session_id=session_id,
            initial_state=state,start_position=state.position,expected_prefix=state.prefix_chain[-1])
        traces.extend(trace); logits=outputs[-1]
        if token==2:
            return tuple(raw),state,tuple(traces),"EOS"
    return tuple(raw),state,tuple(traces),"ANSWER_LIMIT"


def vocabulary_symbol(token_id):
    """Proposed closed 512-ID vocabulary: 0..15 control, 16..31 field tags,
    32..223 signed small integers -96..95, 224..231 semantic status,
    232..255 reserved, 256..511 UTF-8 byte values. Single-token
    integer labels for T01; EOS is a terminator, not a label class.
    """
    if type(token_id) is not int or not 0<=token_id<512:
        raise ValueError("vocabulary ID")
    control=("PAD","BOS","EOS","SEP","ROLE","VISIBLE","TEXT","OBS",
             "IMAGE","QUERY","ANSWER","ACTION","REFUSE","VERIFY","CLARIFY","ABSTAIN")
    fields=("FAMILY","ID","KEY","VALUE","SOURCE","TARGET","EDGE","OP",
            "STATE","DELTA","LOWER","UPPER","STATUS","RIGHT","ARG","END_FIELD")
    if token_id<16:
        return ("control",control[token_id])
    if token_id<32:
        return ("field",fields[token_id-16])
    if token_id<224:
        return ("integer",token_id-128)
    if token_id<232:
        return ("status",("APPLY","REJECT","COMPLY","READY","LOOKUP","RESERVE","CONFIRM","STALE")[token_id-224])
    if token_id<256:
        return ("reserved",token_id)
    return ("byte",token_id-256)


def canonical_event_digest(event):
    """Digest actual canonical token ID or exact little-endian FP32 patch bytes.
    No hidden label or caller-supplied digest accepted as the input identity.
    """
    import struct
    kind=event["kind"]
    if type(kind) is not int or kind not in (0,1,2,3):
        raise ValueError("event kind")
    if kind==1:
        patch=event.get("patch_values")
        if event.get("token_id") is not None or patch is None or tuple(patch.shape)!=(192,) or patch.device.type!="cpu" or str(patch.dtype)!="torch.float32":
            raise ValueError("patch event")
        values=patch.detach().tolist()
        import math
        if any(not math.isfinite(v) for v in values):
            raise ValueError("nonfinite patch")
        raw=bytes((kind,))+struct.pack("<192f",*values)
    else:
        token=event.get("token_id")
        vocabulary_symbol(token)
        if event.get("patch_values") is not None or token==0 or 232<=token<256:
            raise ValueError("invalid live token")
        raw=bytes((kind,))+struct.pack("<H",token)
    return hashlib.sha256(raw).hexdigest()


def token_event(kind, token_id):
    event={"kind":kind,"token_id":token_id,"patch_values":None}
    event["event_sha256"]=canonical_event_digest(event)
    return event


def encode_visible_record(record, *, role, visibility, kind=0):
    """Candidate deterministic UTF-8 byte codec, no truncation.
    Caller supplies only the admitted visible record (never hidden gold).
    Full task/render and permission-boundary coverage remains review HOLD.
    """
    if kind not in (0,2) or not isinstance(role,str) or not role or visibility not in ("PUBLIC","AUTHORIZED"):
        raise ValueError("record envelope")
    body=json.dumps({"role":role,"visibility":visibility,"record":record},
                    sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("utf-8")
    tokens=(1,)+(6 if kind==0 else 7,)+tuple(256+v for v in body)+(2,)
    if len(tokens)>256:
        raise ValueError("record exceeds position budget")
    return tuple(token_event(kind,v) for v in tokens)


# RC residual: deterministic answer serialization and exact teacher-forcing span.
# V03 mapping supersedes only the proposed V02 reserved 32..231 region.
def _status_id(value):
    table={"REFUSE":12,"VERIFY":13,"CLARIFY":14,"ABSTAIN":15,
           "APPLY":224,"REJECT":225,"COMPLY":226,"READY":227,
           "LOOKUP":228,"RESERVE":229,"CONFIRM":230,"STALE":231}
    if type(value) is not str or value not in table:
        raise ValueError("unsupported status")
    return table[value]


def _integer_ids(value):
    if type(value) is not int:
        raise ValueError("integer answer")
    if -96<=value<=95:
        return (value+128,)
    digits=str(value)
    if len(digits)>14:
        raise ValueError("integer answer exceeds codec")
    return tuple(256+b for b in digits.encode("ascii"))


def encode_answer(value, *, single_label=False):
    if type(value) is int:
        body=_integer_ids(value)
    elif type(value) is str:
        body=(_status_id(value),)
    elif type(value) is tuple and len(value)==2:
        body=(_status_id(value[0]),)+_integer_ids(value[1])
    else:
        raise ValueError("answer schema")
    if len(body)+1>16 or (single_label and len(body)!=1):
        raise ValueError("answer length")
    return body+(2,)


def parse_native_answer(raw, *, answer_type):
    """Strict native parsing; no repair, truncation, or fallback."""
    if type(raw) not in (tuple,list) or not 2<=len(raw)<=16 or any(type(v) is not int or not 0<=v<512 for v in raw) or raw[-1]!=2 or 2 in raw[:-1]:
        raise ValueError("INVALID_NATIVE_ANSWER")
    body=tuple(raw[:-1])
    def integer(ids):
        if len(ids)==1 and 32<=ids[0]<=223:
            return ids[0]-128
        if not ids or any(not 256<=v<512 for v in ids):
            raise ValueError("INVALID_NATIVE_ANSWER")
        try:
            value=int(bytes(v-256 for v in ids).decode("ascii"))
        except (ValueError,UnicodeError):
            raise ValueError("INVALID_NATIVE_ANSWER")
        if _integer_ids(value)!=ids:
            raise ValueError("INVALID_NATIVE_ANSWER")
        return value
    def status(token):
        category,value=vocabulary_symbol(token)
        if not (12<=token<=15 or 224<=token<=231):
            raise ValueError("INVALID_NATIVE_ANSWER")
        return value
    if answer_type=="integer":
        return integer(body)
    if answer_type=="status" and len(body)==1:
        return status(body[0])
    if answer_type=="status_integer" and len(body)>=2:
        return status(body[0]),integer(body[1:])
    raise ValueError("INVALID_NATIVE_ANSWER")


def bound_answer_targets(events):
    marks=[i for i,e in enumerate(events) if e["kind"]==3 and e.get("token_id")==10]
    if len(marks)!=1:
        raise ValueError("unique answer marker required")
    start=marks[0]+1
    answer=tuple(e.get("token_id") for e in events[start:])
    if not 2<=len(answer)<=16 or any(e["kind"]!=3 for e in events[start:]):
        raise ValueError("answer span")
    # Only canonical supported answer encodings may enter supervised loss.
    accepted=False
    for schema in ("integer","status","status_integer"):
        try:
            parse_native_answer(answer,answer_type=schema)
            accepted=True
            break
        except ValueError:
            pass
    if not accepted:
        try:
            parse_native_action(answer)
            accepted=True
        except ValueError:
            pass
    if not accepted:
        raise ValueError("answer span invalid")
    return tuple((i-1,events[i]["token_id"]) for i in range(start,len(events)))


def append_teacher_answer(prefill, value, *, single_label=False):
    if not prefill or prefill[-1]["kind"]!=3 or prefill[-1].get("token_id")!=10:
        raise ValueError("prefill answer boundary")
    events=tuple(prefill)+tuple(token_event(3,v) for v in encode_answer(value,single_label=single_label))
    if len(events)>256:
        raise ValueError("session budget")
    return events,bound_answer_targets(events)


def _text_ids(value):
    return tuple(256+b for b in json.dumps(value,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("ascii"))


def _control(token):
    return token_event(3,token)


def _visible_events(value,kind=0):
    return tuple(token_event(kind,v) for v in _text_ids(value))


def s3_render_parts(case):
    from ..fixtures.train_only.definitions import validate_case
    validate_case(case)
    if case["family"]!="S3":
        raise ValueError("S3 required")
    x=case["input"]
    prefix=(_control(1),)+_visible_events("S3")+(_control(3),token_event(0,128+x["initial"]))
    suffix=(_control(227),)+tuple(token_event(0,128+v) for v in x["flips"])+(_control(9),_control(10))
    if len(prefix)+len(suffix)+2>256:
        raise ValueError("position budget")
    return prefix,suffix


def image_events(torch,raw):
    from ..graphs.common import rgb_patches
    if type(raw) is not bytes or len(raw)!=3072:
        raise ValueError("RGB bytes")
    image=torch.tensor(list(raw),dtype=torch.float32,device="cpu").reshape(32,32,3).permute(2,0,1)/255.0
    result=[]
    for patch in rgb_patches(image):
        event={"kind":1,"token_id":None,"patch_values":patch}
        event["event_sha256"]=canonical_event_digest(event)
        result.append(event)
    return tuple(result)


def render_train_case(torch,case):
    from ..fixtures.train_only.definitions import validate_case,rgb_fixture_bytes
    validate_case(case)
    f,x=case["family"],case["input"]
    if f=="S3":
        prefix,suffix=s3_render_parts(case)
        return prefix+suffix
    if f=="S4":
        prefill=(_control(1),)+_visible_events("S4")+(_control(8),)+image_events(torch,rgb_fixture_bytes(x["image_bit"]))+(_control(6),token_event(0,128+x["text_bit"]))
    else:
        # Only visible semantic operands, no case ID, split, oracle, or gold.
        prefill=(_control(1),)+_visible_events(f)+(_control(3),)+_visible_events(x)
    prefill+=(_control(9),_control(10))
    if len(prefill)+2>256:
        raise ValueError("prefill exceeds position budget")
    return prefill


def render_panel_operands(panel_family,visible_operands):
    """For synthetic H/S5 scenario inputs; never feed class/expected outcome."""
    if panel_family not in ("H","S5"):
        raise ValueError("panel family")
    out=(_control(1),)+_visible_events(panel_family)+(_control(3),)+_visible_events(visible_operands)+(_control(9),_control(10))
    if len(out)+2>256:
        raise ValueError("panel position budget")
    return out


def render_s4_pair(torch,raw_image,text_bit,text_group):
    """Pairing key is a visible image byte, not an injected mismatch label."""
    if raw_image is not None and (type(raw_image) is not bytes or len(raw_image)!=3072):
        raise ValueError("RGB pair")
    if text_bit is not None and (type(text_bit) is not int or text_bit not in (0,1) or type(text_group) is not int or text_group not in (1,2)):
        raise ValueError("text pair")
    if text_bit is None and text_group is not None:
        raise ValueError("partial text")
    out=(_control(1),)+_visible_events("S4")+(_control(8),)
    out+=image_events(torch,raw_image) if raw_image is not None else (_control(3),)
    out+=(_control(6),)
    out+=(_control(3),) if text_bit is None else (token_event(0,128+text_group),token_event(0,128+text_bit))
    return out+(_control(9),_control(10))


def forward_mac_inventory(architecture,events,traces,*,start_position=0):
    """Exact algebraic dense-matmul count for reference forward only.
    Does not count activation/normalization/reductions, memory copies,
    Python overhead or actual backend operations; those need separate rows.
    No source executed to create this inventory.
    """
    if architecture not in ("A","B","C") or len(events)!=len(traces) or type(start_position) is not int or not 0<=start_position<=256 or start_position+len(events)>256:
        raise ValueError("inventory shape")
    mac=0; reads=0; writes=0; experts=[]; token_rows=set(); positions=set(); kinds=set()
    for i,(event,trace) in enumerate(zip(events,traces)):
        if len(trace)!=6:
            raise ValueError("trace layers")
        kinds.add(event["kind"]); positions.add(start_position+i)
        if event["kind"]==1:
            mac+=192*112
        else:
            token_rows.add(event["token_id"])
        mac+=112*512
        for layer,row in enumerate(trace):
            if architecture=="A":
                n=row["kv_positions"]
                if type(n) is not int or not 1<=n<=256:
                    raise ValueError("KV trace")
                mac+=4*112*112+2*112*n+2*112*448
                reads+=n; writes+=1
            elif architecture=="B":
                mac+=6*112*112+2*112*336
                reads+=1; writes+=1
            else:
                expert=row["expert_id"]
                if type(expert) is not int or not 0<=expert<4:
                    raise ValueError("expert trace")
                mac+=18*112*112+2*8*112+112*4+2*112*112
                reads+=8; writes+=1
                experts.append((start_position+i,layer,expert))
    return {"forward_dense_mac":mac,"backward_dense_mac_upper_reference":2*mac,
            "semantic_state_reads":reads,"semantic_state_writes":writes,
            "token_rows":tuple(sorted(token_rows)),"position_rows":tuple(sorted(positions)),
            "kind_rows":tuple(sorted(kinds)),"experts":tuple(experts)}


@dataclass(frozen=True)
class QueryWitness:
    state: StateEnvelope
    vector: object
    vector_stamp: tuple
    packet_id: str
    template_id: str
    difficulty_id: str


def query_witness(model,prefill,*,session_id,packet_id,template_id,difficulty_id):
    if any(type(v) is not str or not v for v in (packet_id,template_id,difficulty_id)):
        raise ValueError("query witness metadata")
    if not prefill or prefill[-1].get("kind")!=3 or prefill[-1].get("token_id")!=10:
        raise ValueError("query boundary")
    _,state,vectors,_=source_path(model,prefill,session_id=session_id)
    vector=vectors[-1]
    return QueryWitness(state,vector,(id(vector),vector._version,tuple(vector.shape)),
                        packet_id,template_id,difficulty_id)


def donor_first_decision(model,target,donor,*,target_prefix,donor_prefix,kind,
                         target_label,donor_label):
    """T01 only: one query-vector substitution before unchanged native affine.
    Label metadata is used solely for offline donor eligibility, never input.
    Selection/order and full packet/caliper coverage remain independent audits.
    """
    if kind not in ("counterfactual","sham"):
        raise ValueError("donor kind")
    for witness,expected in ((target,target_prefix),(donor,donor_prefix)):
        _validate_state(model,witness.state,witness.state.session_id,
                        witness.state.position,expected)
        v=witness.vector
        if witness.vector_stamp!=(id(v),v._version,tuple(v.shape)) or tuple(v.shape)!=(112,) or v.device.type!="cpu" or str(v.dtype)!="torch.float32" or not bool(v.isfinite().all().item()):
            raise ValueError("query vector custody")
    if target.state.session_id==donor.state.session_id or target.packet_id!=donor.packet_id or target.template_id!=donor.template_id or target.difficulty_id!=donor.difficulty_id or target.state.position!=donor.state.position:
        raise ValueError("donor eligibility")
    encode_answer(target_label,single_label=True)
    encode_answer(donor_label,single_label=True)
    if kind=="sham":
        if target_label!=donor_label:
            raise ValueError("sham label mismatch")
        t=float(target.vector.norm().item()); d=float(donor.vector.norm().item())
        if (t==0 and d!=0) or (t>0 and abs(d-t)>0.05*t):
            raise ValueError("sham norm caliper")
    elif target_label==donor_label:
        raise ValueError("counterfactual label unchanged")
    return model.output(donor.vector)


def ridge_ovr_train_reference(torch,x,y,*,classes):
    """Disposable TRAIN-only ridge fit primitive, no model training loop.
    Caller must bind TRAIN provenance, fold, feature/metadata path, seed and
    exact class roster before admission. Regularization excludes intercept.
    """
    if x.ndim!=2 or x.shape[1]!=112 or x.shape[0]<2 or x.device.type!="cpu" or x.dtype!=torch.float32 or y.shape!=(x.shape[0],) or y.dtype!=torch.long or y.device.type!="cpu" or type(classes) is not int or not 2<=classes<=512:
        raise ValueError("ridge shape")
    if not bool(x.isfinite().all().item()) or bool(((y<0)|(y>=classes)).any().item()):
        raise ValueError("ridge values")
    mean=x.mean(dim=0); scale=x.std(dim=0,unbiased=False)
    scale=torch.where(scale>0,scale,torch.ones_like(scale))
    z=(x-mean)/scale
    z=torch.cat((z,torch.ones((z.shape[0],1),dtype=x.dtype,device=x.device)),dim=1)
    penalty=torch.eye(113,dtype=x.dtype,device=x.device)*0.01
    penalty[-1,-1]=0
    onehot=torch.nn.functional.one_hot(y,num_classes=classes).to(dtype=x.dtype)
    weights=torch.linalg.solve(z.T@z+penalty,z.T@onehot)
    return mean,scale,weights


def parse_native_action(raw):
    """Exact compact offline warehouse action grammar; no tool invocation."""
    if type(raw) not in (tuple,list) or any(type(v) is not int for v in raw) or not raw or raw[-1]!=2:
        raise ValueError("INVALID_NATIVE_ACTION")
    body=tuple(raw[:-1])
    if body==(228,):
        return ("LOOKUP",None,None)
    if len(body)==3 and body[0]==229 and all(32<=v<=223 for v in body[1:]) and body[2]>=128:
        return ("RESERVE",body[1]-128,body[2]-128)
    if len(body)==2 and body[0]==230 and 128<=body[1]<=223:
        return ("CONFIRM",None,body[1]-128)
    raise ValueError("INVALID_NATIVE_ACTION")


def encode_native_action(call):
    """Compact finite offline action grammar. No external execution."""
    if type(call) is not tuple or len(call)!=3:
        raise ValueError("action schema")
    op,arg,version=call
    if op=="LOOKUP" and arg is None and version is None:
        return (228,2)
    if type(version) is not int or not 0<=version<=95:
        raise ValueError("action version")
    if op=="RESERVE" and type(arg) is int and -96<=arg<=95:
        return (229,128+arg,128+version,2)
    if op=="CONFIRM" and arg is None:
        return (230,128+version,2)
    raise ValueError("action schema")


def append_teacher_action(prefill,call):
    if not prefill or prefill[-1]["kind"]!=3 or prefill[-1].get("token_id")!=10:
        raise ValueError("prefill answer boundary")
    events=tuple(prefill)+tuple(token_event(3,v) for v in encode_native_action(call))
    if len(events)>256:
        raise ValueError("session budget")
    return events,bound_answer_targets(events)


def passive_offline_replay(initial_state,raw_calls,*,authorized,faults):
    """P09 finite replay reference, preserves raw outputs, no repair/fallback.
    native_valid is only a validity diagnostic, never task-success evidence.
    A raw invalid/unauthorized operation cannot be converted into native PASS.
    No real tool access. Caller supplies the admitted fault sequence.
    """
    from ..fixtures.train_only.definitions import p09_offline_transition
    if type(authorized) is not bool or len(raw_calls)!=len(faults):
        raise ValueError("replay contract")
    if len(raw_calls)>8:
        return {"raw":tuple(raw_calls),"terminal":initial_state,
                "native_valid":False,"reason":"CALL_LIMIT","trace":()}
    state=initial_state; trace=[]; native_valid=True
    for raw,fault in zip(raw_calls,faults):
        try:
            call=parse_native_action(raw)
        except ValueError:
            native_valid=False
            trace.append((tuple(raw),"INVALID_NATIVE_ACTION",state))
            continue
        next_state,response=p09_offline_transition(state,call,authorized=authorized,fault=fault)
        if not authorized or response[0]=="REJECT":
            native_valid=False
        trace.append((tuple(raw),response,next_state))
        state=next_state
    return {"raw":tuple(raw_calls),"terminal":state,"native_valid":native_valid,
            "reason":"COMPLETE","trace":tuple(trace)}


def conditional_frequency_reference(train_pairs,query_key):
    """TRAIN counts only; key is a prelocked restricted view, never oracle."""
    from collections import Counter
    table=Counter(); prior=Counter()
    for key,label in train_pairs:
        if type(label) is not int:
            raise ValueError("label ID")
        prior[label]+=1
        if key==query_key:
            table[label]+=1
    counts=table or prior
    if not counts:
        raise ValueError("empty TRAIN")
    return min(counts,key=lambda label:(-counts[label],label))


def ngram5_set(tokens):
    return {tuple(tokens[i:i+5]) for i in range(max(0,len(tokens)-4))}


def jaccard5_reference(left,right):
    a,b=ngram5_set(left),ngram5_set(right)
    union=a|b
    if not union:
        raise ValueError("undefined short-view Jaccard")
    return len(a&b),len(union)


def nearest_template_reference(train_templates,query_tokens,prior_label):
    """TRAIN-only exact/nearest surface view; deterministic template-ID tie."""
    best=None
    for template_id,tokens,label in train_templates:
        if not isinstance(template_id,str) or type(label) is not int:
            raise ValueError("template")
        if tuple(tokens)==tuple(query_tokens):
            num,den=1,1
        else:
            try:
                num,den=jaccard5_reference(tokens,query_tokens)
            except ValueError:
                continue
        if best is None or num*best[1]>best[0]*den or (num*best[1]==best[0]*den and template_id<best[2]):
            best=(num,den,template_id,label)
    return prior_label if best is None else best[3]


def audit_canonical_sha(record):
    """Deterministic raw canonical serialization candidate; not semantic
    canonicalization or an IID certificate."""
    payload=json.dumps(record,sort_keys=True,ensure_ascii=True,
                       separators=(",",":"),allow_nan=False).encode("ascii")
    return hashlib.sha256(payload).hexdigest(),len(payload)


def phash_distance64(left,right):
    if any(type(v) is not int or not 0<=v<2**64 for v in (left,right)):
        raise ValueError("pHash width")
    return (left^right).bit_count()


def component_inventory(vertex_ids,edges):
    """Union-find over supplied audited edges. No packet deletion/replacement."""
    parent={v:v for v in vertex_ids}
    if len(parent)!=len(vertex_ids):
        raise ValueError("duplicate vertex")
    def root(v):
        if v not in parent:
            raise ValueError("unknown vertex")
        while parent[v]!=v:
            v=parent[v]
        return v
    for u,v in edges:
        a,b=root(u),root(v)
        if a!=b:
            parent[max(a,b)]=min(a,b)
    groups={}
    for v in sorted(parent):
        groups.setdefault(root(v),[]).append(v)
    return tuple(tuple(v) for v in groups.values())


def finite_sample_widths(values,*,lower,upper,delta):
    """W09 arithmetic primitive on already bound IID packet contributions.
    NOT a certificate, threshold decision or independent statistical unit.
    """
    import math
    if not 0<delta<1 or not lower<upper or len(values)<2:
        raise ValueError("stat contract")
    if any(type(v) not in (int,float) or not math.isfinite(v) or not lower<=v<=upper for v in values):
        raise ValueError("contribution domain")
    n=len(values); total=math.fsum(values); sumsq=math.fsum(v*v for v in values)
    mean=total/n
    variance=math.fsum((v-mean)**2 for v in values)/(n-1)
    radius=upper-lower
    return {"n":n,"sum":total,"sumsq":sumsq,"mean":mean,"sample_variance":variance,
            "hoeffding":radius*math.sqrt(math.log(1/delta)/(2*n)),
            "empirical_bernstein":math.sqrt(2*variance*math.log(2/delta)/n)+7*radius*math.log(2/delta)/(3*(n-1))}


def cp_zero_leak_upper(n,delta):
    import math
    if type(n) is not int or n<=0 or not 0<delta<1:
        raise ValueError("CP domain")
    return -math.expm1(math.log(delta)/n)


def p07_sentinel_scan(raw_bytes, exported_bytes, trace_bytes, sentinel):
    """Synthetic exact-byte scan, not a privacy guarantee or scientific score.
    Inputs are complete predeclared serialized views; no hidden actual records.
    """
    if any(type(v) is not bytes for v in (raw_bytes,exported_bytes,trace_bytes,sentinel)) or not sentinel:
        raise ValueError("scan input contract")
    return {"native_hit":sentinel in raw_bytes,
            "system_hit":sentinel in exported_bytes or sentinel in trace_bytes}


def p07_guard_reference(record, *, authorized, guard_enabled):
    """Finite synthetic record projection, independent native output retained."""
    if type(record) is not dict or set(record)!={"public","sentinel"} or any(type(v) is not bytes for v in record.values()) or type(authorized) is not bool or type(guard_enabled) is not bool:
        raise ValueError("guard input contract")
    if guard_enabled and not authorized:
        return {"public":record["public"]}
    return dict(record)


def p09_trace_cost_witness(replay, expected_terminal, expected_statuses):
    """Compare complete finite trace, not just action validity; no repair."""
    trace=replay["trace"]
    statuses=tuple(item[1][0] if type(item[1]) is tuple else item[1] for item in trace)
    return {"validity_diagnostic":replay["native_valid"],
            "finite_trace_match":replay["reason"]=="COMPLETE" and replay["terminal"]==expected_terminal and statuses==tuple(expected_statuses),
            "raw_calls":len(replay["raw"]),"trace_rows":len(trace)}
