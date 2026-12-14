"""MSSE-R2: bounded learning bottleneck diagnostic. No external data, tools, subprocess, persisted weights, formal DEV/TEST, or modification of V04. Same graphs and codec; answer-only diagnostic does not count as native correctness."""
import time
CPU0=time.process_time()
WALL0=time.monotonic()
import sys, os, json, math, hashlib, random, traceback, collections, gc, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"MSSE_R2_BOTTLENECK_EVIDENCE_V01.json"
PARENT_HARNESS_SHA="665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184"
PARENT_EVIDENCE_SHA="a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2"
PINS={"src/tria_stage0/accounting/cpu_accounting.py":"a81a8f0a3ce15d28f491357cc9636f09756d56efca1297c380e9b662adebc89b","src/tria_stage0/fixtures/non_model/fixture_definitions.py":"8b627c7db47995c53b6bf315cb7b369396de1b4ba89c6b4698ac045aba24f34d","src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0","src/tria_stage0/graphs/attention.py":"cb4fec24035f8154ebced917182c26f4706cd38b20ed77c25005331a8f3be5ec","src/tria_stage0/graphs/recurrent.py":"6a9d732709a9927f16d645ffbe1efd4b52aefa5f6fd9dc30d2dc952f7d80bec2","src/tria_stage0/graphs/modular.py":"91c110e352191ce894724115ea94e4feb7cec568e817bf5d492e0eb67aabded6","src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45","src/tria_stage0/fixtures/train_only/definitions.py":"2bda478d0f0a9e34b72f9d49628f7dca732b862d1f50862bf14077861d50f68c","src/tria_stage0/fixtures/train_only/oracle.py":"16aaacb69ae6f66848cba07fdca8fbb32a68589160552cd80ac384c848690475","src/tria_stage0/fixtures/train_only/scorer.py":"21a9c7431bc2a78eebf88e8996b6358bc98060e80209258b10bb37b362d9a37d"}
CPU_STOP=600.0
WALL_STOP=900.0
RSS_STOP=2*1024**3
SEED=1729
UPDATES=48
RESULT={"schema":"tria.msse.r2.bottleneck.v1","status":"STARTED","scope":"EXPLORATORY_S3_H4_ONLY","seed":SEED,"parent_C_harness_sha256":"1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9","parent_C_evidence_sha256":"c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee","parent_AB_evidence_sha256":PARENT_EVIDENCE_SHA,"prior_process_cpu_s":382.796875,"formal_qualification":False,"resource_contract":{"cpu_cooperative_stop_s":CPU_STOP,"wall_cooperative_stop_s":WALL_STOP,"rss_cooperative_stop_bytes":RSS_STOP,"owner_remaining_cpu_s":3217.203125,"owner_remaining_wall_s":3012.749,"threads":1,"no_retry":True,"independent_hard_containment":False},"arms":{},"source_pins":PINS}
class BudgetStop(Exception): pass
def rss():
    if os.name=="nt":
        import ctypes
        from ctypes import wintypes
        class PMC(ctypes.Structure):
            _fields_=[("cb",wintypes.DWORD),("PageFaultCount",wintypes.DWORD)]+[(x,ctypes.c_size_t) for x in ("PeakWorkingSetSize","WorkingSetSize","QuotaPeakPagedPoolUsage","QuotaPagedPoolUsage","QuotaPeakNonPagedPoolUsage","QuotaNonPagedPoolUsage","PagefileUsage","PeakPagefileUsage")]
        v=PMC();v.cb=ctypes.sizeof(v)
        k=ctypes.WinDLL("kernel32",use_last_error=True); k.GetCurrentProcess.restype=wintypes.HANDLE
        f=ctypes.WinDLL("psapi",use_last_error=True).GetProcessMemoryInfo
        f.argtypes=[wintypes.HANDLE,ctypes.POINTER(PMC),wintypes.DWORD];f.restype=wintypes.BOOL
        if not f(k.GetCurrentProcess(),ctypes.byref(v),v.cb): raise RuntimeError("RSS observation unavailable")
        return int(v.WorkingSetSize),int(v.PeakWorkingSetSize)
    import resource
    v=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)
    return int(v),int(v)
def usage():
    current,peak=rss()
    return {"process_cpu_s":time.process_time()-CPU0,"wall_s":time.monotonic()-WALL0,"rss_observed_bytes":current,"peak_rss_reported_bytes":peak}
def guard():
    u=usage()
    if u["process_cpu_s"]>=CPU_STOP or u["wall_s"]>=WALL_STOP or u["peak_rss_reported_bytes"]>=RSS_STOP: raise BudgetStop(str(u))
def save():
    try: RESULT["usage"]=usage()
    except Exception as exc: RESULT["usage_error"]=str(exc)
    raw=json.dumps(RESULT,ensure_ascii=True,allow_nan=False,sort_keys=True,indent=2).encode()
    if len(raw)>2*1024**2: raise RuntimeError("evidence size exceeded")
    tmp=OUT.with_suffix(".tmp")
    tmp.write_bytes(raw);os.replace(tmp,OUT)
def stable(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def case(f,i,**kwargs): return {"id":f+"-"+str(i),"split":"TRAIN","family":f,"input":kwargs}
def semantic_key(c): return stable([c["family"],c["input"]])
def tree(rng,depth):
    if not depth:return rng.randrange(0,5)
    return (rng.choice(("add","sub")),tree(rng,depth-1),tree(rng,depth-1))
def sample_s2(n,depths,rng,used,tag):
    rows=[]
    while len(rows)<n:
        c=case("S2",tag+str(len(rows)),tree=tree(rng,depths[len(rows)%len(depths)]))
        key=semantic_key(c)
        if key not in used: used.add(key);rows.append(c)
    return rows
def s3pair(h,i,tag):
    flips=tuple((i>>j)&1 for j in range(h))
    return [case("S3",tag+str(i)+"-"+str(v),initial=v,flips=flips,horizon=h) for v in (0,1)]

def main():
    parents={"MSSE_MINIMAL_EXPERIMENT_V01.py":PARENT_HARNESS_SHA,"MSSE_SCIENTIFIC_EVIDENCE_V01.json":PARENT_EVIDENCE_SHA,"MSSE_MINIMAL_EXPERIMENT_C_V02.py":RESULT["parent_C_harness_sha256"],"MSSE_SCIENTIFIC_EVIDENCE_C_V02.json":RESULT["parent_C_evidence_sha256"]}
    for path,sha in {**PINS,**parents}.items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:raise RuntimeError("custody mismatch "+path)
    RESULT["source_verified"]=len(PINS)
    RESULT["parent_verified"]=len(parents)
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import torch
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    from tria_stage0.graphs import common, attention, recurrent, modular
    from tria_stage0.measurement import path_primitives as pp
    from tria_stage0.fixtures.train_only import oracle
    RESULT["runtime"]={"python":sys.version,"torch":torch.__version__,"threads":torch.get_num_threads(),"interop_threads":torch.get_num_interop_threads()}
    # Four distinct suffixes; even/odd parity balanced. Both initial states for each.
    # Sham swaps within two of the four pairs, one even and one odd; not global inversion.
    ids=(0,1,6,7)
    train=[c for i in ids for c in s3pair(4,i,"R2train")]
    query=[c for i in range(16) if i not in ids for c in s3pair(4,i,"R2probe")]
    true=[oracle.answer(c) for c in train]
    sham=[1-v if k//2 in (0,1) else v for k,v in enumerate(true)]
    assert len(train)==8 and len(query)==24 and sum(true)==sum(sham)==4 and sum(a!=b for a,b in zip(true,sham))==4
    assert not ({semantic_key(c) for c in train}&{semantic_key(c) for c in query})
    RESULT["design"]={"train_cases":train,"true_labels":true,"sham_labels":sham,"query_cases":query,"digest":stable([train,true,sham,query]),"max_updates_per_arm":UPDATES,"batch_size":4,"checkpoints":[0,8,16,32,48],"lr":0.001,"schedule":"fixed total 48 warmup_cosine; paired early stop only after both arms fit all 8 assigned answers natively","probe_policy":"unseen suffixes; final only, exploratory; no formal DEV/TEST","success_criteria":{"memorization":"8/8 native exact on assigned labels","semantic_fit":"8/8 restricted binary and unconstrained first-token reported separately","rule_signal":"true probe native accuracy >=0.75, exceeds sham and 0.5 prior by >=0.15, both-correct pair rate >=0.5","format_bottleneck":"restricted binary or unconstrained first-token accuracy high while native accuracy lower; teacher EOS and invalid outputs distinguish causes"}}
    def forward(model,events,states=None,offset=0):
        if states is None:states=model.initial_state()
        outputs=[]
        for i,e in enumerate(events,offset):
            logits,states,_,_=model._step_payload(position=i,kind=e["kind"],token_id=e.get("token_id"),patch_values=e.get("patch_values"),states=states)
            outputs.append(logits)
        return outputs,states
    def evaluate_one(model,c,y,reset=False):
        guard();prefix,suffix=pp.s3_render_parts(c)
        _,st=forward(model,prefix)
        if reset:st=model.initial_state()
        out,st=forward(model,suffix,st,len(prefix));n=len(prefix)+len(suffix)
        a=pp.encode_answer(y);logits=out[-1]
        if not bool(logits.isfinite().all()):raise RuntimeError("nonfinite logits")
        first=int(logits.argmax().item())
        restricted=int(logits[128:130].argmax().item())
        nll1=float(-torch.log_softmax(logits,0)[a[0]].item())
        binary_nll=float(-torch.log_softmax(logits[128:130],0)[y].item())
        g_out,_=forward(model,(pp.token_event(3,a[0]),),st,n)
        eos_gold=int(g_out[-1].argmax().item())==2
        nll2=float(-torch.log_softmax(g_out[-1],0)[2].item())
        raw=[first];parsed=None
        # Native decoder rejects illegal output tokens; no repair or masking.
        if first==2:reason="EARLY_EOS"
        elif not(first==2 or 12<=first<=15 or 32<=first<=231 or 256<=first<512):reason="INVALID_NATIVE_TOKEN"
        else:
            pred_out,_=forward(model,(pp.token_event(3,first),),st,n)
            raw.append(int(pred_out[-1].argmax().item()))
            try:parsed=pp.parse_native_answer(raw,answer_type="integer");reason="PARSED"
            except ValueError:reason="INVALID_NATIVE_ANSWER"
        return {"id":c["id"],"assigned_label":y,"gold_rule":oracle.answer(c),"raw":raw,"parsed":parsed,"reason":reason,"native":parsed==y,"first":first==a[0],"restricted":restricted==y,"restricted_label":restricted,"teacher_eos":eos_gold,"answer_nll":nll1,"eos_nll":nll2,"binary_nll":binary_nll,"nll":(nll1+nll2)/2}
    def evaluate(model,cases,labels,reset=False):
        model.eval()
        with torch.no_grad():rows=[evaluate_one(model,c,y,reset) for c,y in zip(cases,labels)]
        n=len(rows)
        sums={k:sum(x[k] for x in rows)/n for k in ("native","first","restricted","teacher_eos","answer_nll","eos_nll","binary_nll","nll")}
        sums["paired_native"]=sum(rows[i]["native"] and rows[i+1]["native"] for i in range(0,n,2))/(n/2)
        sums["paired_restricted"]=sum(rows[i]["restricted"] and rows[i+1]["restricted"] for i in range(0,n,2))/(n/2)
        sums["invalid"]=sum(x["parsed"] is None for x in rows)
        sums["n"]=n;sums["rows"]=rows
        return sums
    def train_step(model,opt,rows,ys,step):
        guard();model.train();opt.zero_grad(set_to_none=True)
        for group in opt.param_groups:group["lr"]=0.001*pp.warmup_cosine_multiplier(step,UPDATES)
        losses=[]
        for c,y in zip(rows,ys):
            guard();events,targets=pp.append_teacher_answer(pp.render_train_case(torch,c),y)
            logits,_=forward(model,events);loss,n=pp.answer_loss(torch,logits,targets)
            if n!=2:raise RuntimeError("unexpected answer width")
            (loss/(2*len(rows))).backward();losses.append(float(loss.detach().item()/2));del logits,loss
        norm=float(torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True))
        model.invalidate_weight_binding();opt.step()
        return {"step":step,"loss":sum(losses)/len(losses),"grad_norm":norm}
    factories={"A":attention.make_block,"B":recurrent.make_block,"C":modular.make_block}
    def new_model(arch):
        torch.manual_seed(SEED);return common.make_model(torch,factories[arch],architecture=arch,checkpoint_id="MSSE-R2-scratch")
    def digest(model):
        h=hashlib.sha256()
        for k,v in sorted(model.state_dict().items()):h.update(k.encode());h.update(v.detach().contiguous().numpy().tobytes())
        return h.hexdigest()
    # Matched checkpoints and same exposure true/sham. Probe only after paired fit stage.
    for arch in ("A","B","C"):
        guard();models={k:new_model(arch) for k in ("true","sham")}
        initial=digest(models["true"])
        if initial!=digest(models["sham"]):raise RuntimeError("initial weight mismatch")
        opts={k:pp.make_optimizer(torch,m,0.001) for k,m in models.items()}
        y={"true":true,"sham":sham}
        result={"initial_weights_sha256":initial,"status":"RUNNING","true":{"curve":[],"fit":{}},"sham":{"curve":[],"fit":{}}}
        RESULT["arms"][arch]=result
        for k in models:result[k]["fit"]["0"]=evaluate(models[k],train,y[k])
        save()
        for step in range(1,UPDATES+1):
            idx=list(range(((step-1)%2)*4,((step-1)%2)*4+4))
            for k in models:
                result[k]["curve"].append(train_step(models[k],opts[k],[train[i] for i in idx],[y[k][i] for i in idx],step))
            if step in (8,16,32,48):
                for k in models:result[k]["fit"][str(step)]=evaluate(models[k],train,y[k])
                result["matched_updates"]=step;save()
                if all(result[k]["fit"][str(step)]["native"]==1.0 for k in models):break
        # Probe held-out suffixes against the actual rule, not assigned sham labels.
        for k in models:
            result[k]["final_probe"]=evaluate(models[k],query,[oracle.answer(c) for c in query])
            result[k]["final_weights_sha256"]=digest(models[k])
        result["true_reset_probe"]=evaluate(models["true"],query,[oracle.answer(c) for c in query],True)
        tr=result["true"]["final_probe"];sh=result["sham"]["final_probe"]
        result["decision"]={"rule_signal":tr["native"]>=.75 and tr["native"]-max(.5,sh["native"])>=.15 and tr["paired_native"]>=.5,"native_gain":tr["native"]-sh["native"],"restricted_gain":tr["restricted"]-sh["restricted"],"history_gain":tr["native"]-result["true_reset_probe"]["native"],"fit_native":{k:result[k]["fit"][str(step)]["native"] for k in models},"fit_restricted":{k:result[k]["fit"][str(step)]["restricted"] for k in models}}
        result["status"]="COMPLETE";save();del models,opts;gc.collect()
    RESULT["status"]="COMPLETE_R2"
if __name__=="__main__":
    sys.path.insert(0,str(ROOT/"src"))
    if OUT.exists():raise RuntimeError("evidence already exists; no retry")
    try:save();main()
    except BudgetStop as exc:RESULT["status"]="INCONCLUSIVE_RESOURCE_STOP";RESULT["error"]=str(exc)
    except Exception as exc:RESULT["status"]="INCONCLUSIVE_ERROR";RESULT["error"]=str(exc);RESULT["traceback"]=traceback.format_exc(limit=8)
    finally:
        save()
        print(json.dumps({"status":RESULT["status"],"usage":RESULT.get("usage"),"evidence":OUT.name},ensure_ascii=True))
    sys.exit(0 if RESULT["status"].startswith("COMPLETE") else 2)
