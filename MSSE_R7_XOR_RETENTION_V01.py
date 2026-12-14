"""MSSE-R7: fixed XOR C-binary full truth-table batch; one preregistered half-peak LR schedule, both R6 seeds. No V04 change, parity, transfer or qualification."""
import time
CPU0=time.process_time()
WALL0=time.monotonic()
import sys, os, json, math, hashlib, random, traceback, collections, gc, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"MSSE_R7_XOR_RETENTION_EVIDENCE_V01.json"
PARENT_HARNESS_SHA="665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184"
PARENT_EVIDENCE_SHA="a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2"
PINS={"src/tria_stage0/accounting/cpu_accounting.py":"a81a8f0a3ce15d28f491357cc9636f09756d56efca1297c380e9b662adebc89b","src/tria_stage0/fixtures/non_model/fixture_definitions.py":"8b627c7db47995c53b6bf315cb7b369396de1b4ba89c6b4698ac045aba24f34d","src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0","src/tria_stage0/graphs/attention.py":"cb4fec24035f8154ebced917182c26f4706cd38b20ed77c25005331a8f3be5ec","src/tria_stage0/graphs/recurrent.py":"6a9d732709a9927f16d645ffbe1efd4b52aefa5f6fd9dc30d2dc952f7d80bec2","src/tria_stage0/graphs/modular.py":"91c110e352191ce894724115ea94e4feb7cec568e817bf5d492e0eb67aabded6","src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45","src/tria_stage0/fixtures/train_only/definitions.py":"2bda478d0f0a9e34b72f9d49628f7dca732b862d1f50862bf14077861d50f68c","src/tria_stage0/fixtures/train_only/oracle.py":"16aaacb69ae6f66848cba07fdca8fbb32a68589160552cd80ac384c848690475","src/tria_stage0/fixtures/train_only/scorer.py":"21a9c7431bc2a78eebf88e8996b6358bc98060e80209258b10bb37b362d9a37d"}
CPU_STOP=600.0
WALL_STOP=900.0
RSS_STOP=2*1024**3
SEED=1729
UPDATES=64
RESULT={"schema":"tria.msse.r7.xor_retention.v1","status":"STARTED","scope":"EXPLORATORY_C_BINARY_FIXED_XOR_LR_RETENTION","seed":SEED,"parent_R2_harness_sha256":"992332020aae46e2b31059ea3790516f12c3b58c56f3fd23bfe96dba526122de","parent_R2_evidence_sha256":"116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40","prior_process_cpu_s":1651.75,"prior_wall_s":2575.532,"formal_qualification":False,"resource_contract":{"cpu_cooperative_stop_s":CPU_STOP,"wall_cooperative_stop_s":WALL_STOP,"rss_cooperative_stop_bytes":RSS_STOP,"owner_remaining_cpu_s":1948.25,"owner_remaining_wall_s":1024.468,"threads":1,"no_retry":True,"independent_hard_containment":False},"stages":{},"source_pins":PINS}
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
    raw=json.dumps(RESULT,ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(",",":")).encode()
    if len(raw)>2*1024**2: raise RuntimeError("evidence size exceeded")
    tmp=OUT.with_suffix(".tmp")
    tmp.write_bytes(raw);os.replace(tmp,OUT)
def stable(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()

def main():
    parents={"MSSE_MINIMAL_EXPERIMENT_V01.py":PARENT_HARNESS_SHA,"MSSE_SCIENTIFIC_EVIDENCE_V01.json":PARENT_EVIDENCE_SHA,"MSSE_MINIMAL_EXPERIMENT_C_V02.py":"1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9","MSSE_SCIENTIFIC_EVIDENCE_C_V02.json":"c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee","MSSE_R2_BOTTLENECK_V01.py":RESULT["parent_R2_harness_sha256"],"MSSE_R2_BOTTLENECK_EVIDENCE_V01.json":RESULT["parent_R2_evidence_sha256"]}
    parents.update({"MSSE_R3_OBJECTIVE_GRADIENT_V01.py":"2bef1b9ebbce90597296f72ee06e899f04ea2652d3f0ef0e229c638a9dec66f3","MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json":"6ac49b9ec93b260b471f8ec6f4aedccc04cce9ee080002103c185a8ad22fdb41"})
    parents.update({"MSSE_R4_TWO_INPUT_V01.py":"b08fbe82e6ab7aa715b3552b018fb2436573b6d4c101616f9a42a81f9dea52a3","MSSE_R4_TWO_INPUT_EVIDENCE_V01.json":"1656f938d8d420ca421db78ee9fadf64edb2a709b652df5f3fa432612c52bef7","docs/qualification/stage0/a1/static_review_handover.md":"043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f"})
    parents.update({"MSSE_R5_XOR_CONTEXT_V01.py":"5d61537b17033c87c1549ff47c752b7b0f2c5f3099f6db4f11a71eb4fea0f36f","MSSE_R5_XOR_CONTEXT_EVIDENCE_V01.json":"184abd5761a70e6947229908ce1307410298e9fb652bf2511dab3a2a700f0b15","MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91"})
    parents.update({"MSSE_R6_XOR_OPTIMIZATION_V01.py":"c6add4c72cfaab4c316e292e9c254d2ace992dea8f02d2999ff9cf5e7dec931c","MSSE_R6_XOR_OPTIMIZATION_EVIDENCE_V01.json":"73adae5db3aee979a0290a17c82467e73cd6587524b14ca5d45ed40d744fe375","MSSE_R6_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"f7f0437df77ad8e34bc60b45b0d86e940c63342ea1fb2e3bbdfd34afc05c1489","MSSE_R1_R6_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md":"0d4ec7e70dbcfe833473cd0b6d27207f7c38d8f4d4b7fa1ab1a634d4019f243f"})
    RESULT["parent_pins"]=parents
    for path,sha in {**PINS,**parents}.items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:raise RuntimeError("custody mismatch "+path)
    RESULT["source_verified"]=len(PINS);RESULT["parent_verified"]=len(parents)
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import torch
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    from tria_stage0.graphs import common, attention, recurrent, modular
    from tria_stage0.measurement import path_primitives as pp
    from itertools import product
    F=torch.nn.functional
    RESULT["runtime"]={"python":sys.version,"torch":torch.__version__,"threads":torch.get_num_threads(),"interop_threads":torch.get_num_interop_threads()}
    RESULT["design"]={"architecture":"C","objective":"binary","seeds":[1729,203],"updates_per_arm":64,"batch":4,"presentations_per_arm":256,"presentations_per_pattern":64,"lr":0.0005,"schedule":"single preregistered 0.5x R6 warmup cosine for every step; peak 0.0005 at step4, final 0.00005; no adaptive schedule","hypothesis":"lower update scale may reduce overshoot and loss of a correct solution, but can slow acquisition; no schedule sweep","checkpoints":[0,16,32,48,64],"retention":"observe all 65 states (initial and after each update) on four unique patterns; no selection, early stop, or training feedback; report first all-correct, first margin gate, loss of solution, suffix retention, and all steps 48..64","control":"existing exact R6 full-batch arms for both seeds, not rerun; compare matching initial weight, input dataset, order, optimizer and exposure; changed LR only, extra inference diagnostic not training","gate":"unchanged R6: at both step48 and64 truth table 100%, both axes 100%, minimum signed margin >=0.05; both seeds must pass. If not, close C-binary branch under current exploratory budget. Intermediate retention separately reported, no alternate gate.","gradient":"same R6 per-pattern gradients, six cosines, cancellation and mean alignment at checkpoints; per-update actual LR and preclip norm; no causal mediation claim","scope":"known four patterns fit only, not native or generalization","budget":"600 CPU-s,900 wall-s,2GiB observed RSS cooperative thresholds; no retry"}
    def make_data(condition):
        def rows(contexts,split):
            out=[]
            for ctx in contexts:
                for bits in product((0,1),repeat=2):
                    out.append({"id":condition+"-"+split+"-"+str(len(out)),"ctx":list(ctx),"bits":list(bits),"y":bits[0]^bits[1],"condition":condition})
            return out
        return rows(((0,0),(1,1)),"train"),rows(((0,1),(1,0)),"probe")
    def prefill(c):
        prefix=(32,32) if c["condition"]=="fixed" else tuple(128+x for x in c["ctx"])
        return (pp.token_event(3,1),)+tuple(pp.token_event(0,x) for x in prefix)+(pp.token_event(3,3),)+tuple(pp.token_event(0,128+x) for x in c["bits"])+(pp.token_event(3,9),pp.token_event(3,10))
    def forward(model,events,states=None,offset=0):
        if states is None:states=model.initial_state()
        out=[];vec=None
        for pos,e in enumerate(events,offset):
            logits,states,vec,_=model._step_payload(position=pos,kind=e["kind"],token_id=e.get("token_id"),patch_values=e.get("patch_values"),states=states)
            out.append(logits)
        return out,states,vec
    def losses(model,c):
        events=prefill(c);y=c["y"];out,st,vec=forward(model,events)
        logits=out[-1];next_out,_,_=forward(model,(pp.token_event(3,128+y),),st,len(events))
        a=F.cross_entropy(logits.reshape(1,-1),torch.tensor([128+y],dtype=torch.long))
        e=F.cross_entropy(next_out[-1].reshape(1,-1),torch.tensor([2],dtype=torch.long))
        b=F.cross_entropy(logits[128:130].reshape(1,-1),torch.tensor([y],dtype=torch.long))
        return a,e,b
    def evaluate(model,cases):
        model.eval();rows=[];vecs=[]
        with torch.no_grad():
            for c in cases:
                guard();events=prefill(c);y=c["y"];out,st,vec=forward(model,events)
                z=out[-1]
                if not bool(z.isfinite().all()):raise RuntimeError("nonfinite logits")
                first=int(z.argmax().item());restricted=int(z[128:130].argmax().item())
                nxt,_,_=forward(model,(pp.token_event(3,128+y),),st,len(events))
                ez=nxt[-1];te=int(ez.argmax().item())==2
                raw=[first];parsed=None
                if first==2:reason="EARLY_EOS"
                elif not(12<=first<=15 or 32<=first<=231 or 256<=first<512):reason="INVALID_NATIVE_TOKEN"
                else:
                    po,_,_=forward(model,(pp.token_event(3,first),),st,len(events));raw.append(int(po[-1].argmax().item()))
                    try:parsed=pp.parse_native_answer(raw,answer_type="integer");reason="PARSED"
                    except ValueError:reason="INVALID_NATIVE_ANSWER"
                margin=float((z[129]-z[128]).item())
                rows.append({"id":c["id"],"y":y,"raw":raw,"parsed":parsed,"reason":reason,"native":parsed==y,"first":first==128+y,"restricted":restricted==y,"teacher_eos":te,"answer_nll":float(-torch.log_softmax(z,0)[128+y].item()),"eos_nll":float(-torch.log_softmax(ez,0)[2].item()),"binary_nll":float(-torch.log_softmax(z[128:130],0)[y].item()),"margin_1_minus_0":margin,"signed_margin":margin*(2*y-1)})
                vecs.append(vec.detach().clone())
        n=len(rows);s={k:sum(r[k] for r in rows)/n for k in ("native","first","restricted","teacher_eos","answer_nll","eos_nll","binary_nll","signed_margin")}
        s.update({"n":n,"invalid":sum(r["parsed"] is None for r in rows),"paired_restricted":sum(rows[i]["restricted"] and rows[i+1]["restricted"] for i in range(0,n,2))/(n/2),"paired_native":sum(rows[i]["native"] and rows[i+1]["native"] for i in range(0,n,2))/(n/2),"pair_query_l2":sum(float(torch.linalg.vector_norm(vecs[i]-vecs[i+1]).item()) for i in range(0,n,2))/(n/2),"pair_margin_abs_delta":sum(abs(rows[i]["margin_1_minus_0"]-rows[i+1]["margin_1_minus_0"]) for i in range(0,n,2))/(n/2),"rows":rows})
        s["balanced_accuracy"]=sum(sum(r["restricted"] for r in rows if r["y"]==y)/sum(r["y"]==y for r in rows) for y in (0,1))/2
        s["native_balanced_accuracy"]=sum(sum(r["native"] for r in rows if r["y"]==y)/sum(r["y"]==y for r in rows) for y in (0,1))/2
        s["majority_accuracy"]=max(sum(r["y"]==y for r in rows) for y in (0,1))/n
        # Data order within each context: 00,01,10,11. Every edge is a
        # fresh full-sequence evaluation; the other task bit and context fixed.
        axis={};interactions=[]
        for a,edges in ((0,((0,2),(1,3))),(1,((0,1),(2,3)))):
            details=[]
            for start in range(0,n,4):
                for i,j in edges:
                    r0,r1=rows[start+i],rows[start+j];v0,v1=vecs[start+i],vecs[start+j]
                    details.append({"ids":[r0["id"],r1["id"]],"gold_change":r0["y"]!=r1["y"],"pred_change":(r0["margin_1_minus_0"]>0)!=(r1["margin_1_minus_0"]>0),"both_correct":r0["restricted"] and r1["restricted"],"native_both_correct":r0["native"] and r1["native"],"query_l2":float(torch.linalg.vector_norm(v1-v0).item()),"margin_delta":r1["margin_1_minus_0"]-r0["margin_1_minus_0"]})
            def fraction(items,key):return sum(x[key] for x in items)/len(items) if items else None
            ch=[x for x in details if x["gold_change"]];inv=[x for x in details if not x["gold_change"]]
            axis[str(a+1)]={"n":len(details),"both_correct":fraction(details,"both_correct"),"native_both_correct":fraction(details,"native_both_correct"),"change_n":len(ch),"change_exact":fraction(ch,"both_correct"),"invariance_n":len(inv),"invariance_exact":fraction(inv,"both_correct"),"prediction_change_rate":fraction(details,"pred_change"),"mean_query_l2":sum(x["query_l2"] for x in details)/len(details),"mean_abs_margin_delta":sum(abs(x["margin_delta"]) for x in details)/len(details),"edges":details}
        for start in range(0,n,4):
            v00,v01,v10,v11=vecs[start:start+4];m00,m01,m10,m11=[x["margin_1_minus_0"] for x in rows[start:start+4]]
            diff=v11-v10-v01+v00
            denom=sum(float(torch.linalg.vector_norm(v).item()) for v in (v10-v00,v11-v01,v01-v00,v11-v10))/4
            interactions.append({"context":cases[start]["ctx"],"query_interaction_l2":float(torch.linalg.vector_norm(diff).item()),"normalized_interaction":float(torch.linalg.vector_norm(diff).item())/denom if denom>0 else None,"margin_interaction":m11-m10-m01+m00,"margins":[m00,m01,m10,m11]})
        s["input_axes"]=axis;s["interactions"]=interactions
        s["mean_interaction_l2"]=sum(x["query_interaction_l2"] for x in interactions)/len(interactions)
        s["mean_abs_margin_interaction"]=sum(abs(x["margin_interaction"]) for x in interactions)/len(interactions)
        return s
    factories={"A":attention.make_block,"B":recurrent.make_block,"C":modular.make_block}
    def new_model(arch,seed):
        torch.manual_seed(seed);return common.make_model(torch,factories[arch],architecture=arch,checkpoint_id="MSSE-R7-scratch")
    def digest(model):
        h=hashlib.sha256()
        for k,v in sorted(model.state_dict().items()):h.update(k.encode());h.update(v.detach().contiguous().numpy().tobytes())
        return h.hexdigest()
    def group(name):
        if name.startswith("output."):return "readout"
        if name.startswith("blocks."):return "block"+name.split(".")[1]
        if name.startswith("final_ln."):return "final_ln"
        return "input_embeddings"
    def gradvec(model):
        groups={};parts=[]
        for name,v in model.named_parameters():
            g=v.grad.detach().reshape(-1).clone() if v.grad is not None else torch.zeros(v.numel(),dtype=v.dtype)
            parts.append(g);k=group(name);groups[k]=groups.get(k,0.0)+float(torch.dot(g,g).item())
        return torch.cat(parts),{k:math.sqrt(v) for k,v in groups.items()}
    def initial_gradient(model,batch):
        result={};vectors={}
        for target in ("answer","eos","binary"):
            guard();model.zero_grad(set_to_none=True);model.train();ls=[]
            for c in batch:
                guard();a,e,b=losses(model,c);v={"answer":a,"eos":e,"binary":b}[target]
                (v/len(batch)).backward();ls.append(float(v.detach().item()))
                del a,e,b,v
            vec,groups=gradvec(model);vectors[target]=vec
            result[target]={"loss":sum(ls)/len(ls),"total_norm":float(torch.linalg.vector_norm(vec).item()),"group_norms":groups}
        a=vectors["answer"];e=vectors["eos"];b=vectors["binary"]
        def cos(a,b):
            denom=float(torch.linalg.vector_norm(a)*torch.linalg.vector_norm(b))
            return float(torch.dot(a,b).item()/denom) if denom>0 else None
        result["cosines"]={"answer_eos":cos(a,e),"answer_binary":cos(a,b),"native_binary":cos((a+e)/2,b)}
        model.zero_grad(set_to_none=True);return result
    def train_step(model,opt,batch,step,obj):
        guard();model.train();opt.zero_grad(set_to_none=True)
        for pg in opt.param_groups:pg["lr"]=0.0005*pp.warmup_cosine_multiplier(step,UPDATES)
        values=[]
        for c in batch:
            guard();a,e,b=losses(model,c);v={"native":(a+e)/2,"answer":a,"binary":b}[obj]
            (v/len(batch)).backward();values.append([float(x.detach().item()) for x in (v,a,e,b)]);del a,e,b,v
        detail=None
        if step in (1,8,16,32):
            vec,detail=gradvec(model);del vec
        norm=float(torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True))
        model.invalidate_weight_binding();opt.step()
        return {"step":step,"lr":opt.param_groups[0]["lr"],"objective_loss":sum(v[0] for v in values)/len(values),"answer_ce":sum(v[1] for v in values)/len(values),"eos_ce":sum(v[2] for v in values)/len(values),"binary_ce":sum(v[3] for v in values)/len(values),"preclip_norm":norm,"group_norms":detail}
    def measurement(model,train,probe):
        f=evaluate(model,train);q=evaluate(model,probe)
        allrows=f["rows"]+q["rows"]
        margins=[r["signed_margin"] for r in allrows]
        per_pattern=[]
        for idx,bits in enumerate(product((0,1),repeat=2)):
            rows=[allrows[k] for k in range(idx,len(allrows),4)]
            vals=[r["margin_1_minus_0"] for r in rows]
            per_pattern.append({"bits":list(bits),"y":bits[0]^bits[1],"raw_margins":vals,"signed_margins":[r["signed_margin"] for r in rows],"correct_all":all(r["restricted"] for r in rows),"context_spread":max(vals)-min(vals),"correct_context_pairs":sum(rows[a]["restricted"] and rows[b]["restricted"] for a in range(4) for b in range(a+1,4))/6})
        gate=(f["restricted"]==1 and q["restricted"]==1 and min(margins)>=.05 and all(x["both_correct"]==1 for x in list(f["input_axes"].values())+list(q["input_axes"].values())))
        return {"fit":f,"probe":q,"min_signed_margin":min(margins),"mean_signed_margin":sum(margins)/len(margins),"mean_context_spread":sum(r["context_spread"] for r in per_pattern)/4,"max_context_spread":max(r["context_spread"] for r in per_pattern),"context_pair_fidelity":sum(r["correct_context_pairs"] for r in per_pattern)/4,"patterns":per_pattern,"gate":gate}
    def gradient_conflict(model,train):
        model.train();vectors=[];details=[]
        for c in train[:4]:
            guard();model.zero_grad(set_to_none=True)
            a,e,b=losses(model,c);b.backward()
            g,groups=gradvec(model)
            if not bool(g.isfinite().all()):raise RuntimeError("nonfinite gradient")
            vectors.append(g);details.append({"bits":c["bits"],"loss":float(b.detach().item()),"norm":float(torch.linalg.vector_norm(g).item()),"groups":groups})
            del a,e,b
        total=sum(vectors);norm=float(torch.linalg.vector_norm(total).item());denom=sum(d["norm"] for d in details)
        def cosine(x,y):
            d=float(torch.linalg.vector_norm(x)*torch.linalg.vector_norm(y))
            return float(torch.dot(x,y).item()/d) if d>0 else None
        pairs=[{"i":i,"j":j,"cos":cosine(vectors[i],vectors[j])} for i in range(4) for j in range(i+1,4)]
        vals=[p["cos"] for p in pairs if p["cos"] is not None]
        for d,g in zip(details,vectors):
            d["cos_to_mean"]=cosine(g,total);d["dot_mean"]=float(torch.dot(g,total/4).item())
        model.zero_grad(set_to_none=True)
        return {"patterns":details,"pair_cosines":pairs,"mean_cosine":sum(vals)/len(vals) if vals else None,"min_cosine":min(vals) if vals else None,"negative_fraction":sum(v<0 for v in vals)/len(vals) if vals else None,"cancellation_ratio":norm/denom if denom else None,"mean_gradient_norm":norm/4,"negative_mean_alignment_count":sum(d["dot_mean"]<0 for d in details)}
    def measured(model,train,probe):
        r=measurement(model,train,probe)
        r["gradient_conflict"]=gradient_conflict(model,train)
        return r
    old=json.loads((ROOT/"MSSE_R6_XOR_OPTIMIZATION_EVIDENCE_V01.json").read_text(encoding="utf-8"))
    def retention_observation(model,train,step):
        model.eval();margins=[];correct=[]
        with torch.no_grad():
            for c in train[:4]:
                guard();out,_,_=forward(model,prefill(c));z=out[-1][128:130]
                if not bool(z.isfinite().all()):raise RuntimeError("nonfinite retention logits")
                margins.append(float((z[1]-z[0]).item())*(2*c["y"]-1))
                correct.append(int(z.argmax().item())==c["y"])
        return {"step":step,"signed_margins":margins,"accuracy":sum(correct)/4,"min_margin":min(margins),"all_correct":all(correct),"margin_gate":all(correct) and min(margins)>=.05}
    def run_seed(seed):
        record={"status":"RUNNING","seed":seed,"arms":{}}
        RESULT["stages"][str(seed)]=record
        guard();train,probe=make_data("fixed");model=new_model("C",seed)
        orders=[list(range(4)) for _ in range(UPDATES)]
        counts=collections.Counter("".join(map(str,train[k]["bits"])) for order in orders for k in order)
        if dict(counts)!={"00":64,"01":64,"10":64,"11":64}:raise RuntimeError("exposure drift")
        control=old["stages"][str(seed)]["arms"]["full"]
        sha=digest(model);ds=stable([train,probe]);order_sha=stable(orders)
        match={"initial_weights":sha==control["initial_weights_sha256"],"dataset":ds==control["dataset_sha256"],"orders":order_sha==control["orders_sha256"],"parameters":sum(v.numel() for v in model.parameters())==control["parameters"],"pattern_counts":dict(counts)==control["pattern_counts"]}
        if not all(match.values()):raise RuntimeError("R6 matched control drift")
        opt=pp.make_optimizer(torch,model,.0005)
        arm={"status":"RUNNING","train":train,"probe":probe,"dataset_sha256":ds,"initial_weights_sha256":sha,"parameters":sum(v.numel() for v in model.parameters()),"orders_sha256":order_sha,"pattern_counts":dict(counts),"control_match":match,"curve":[],"checkpoints":{},"retention":[]}
        record["arms"]["half_lr"]=arm
        arm["checkpoints"]["0"]=measured(model,train,probe);arm["retention"].append(retention_observation(model,train,0));save()
        for step,order in enumerate(orders,1):
            arm["curve"].append(train_step(model,opt,[train[k] for k in order],step,"binary"))
            arm["retention"].append(retention_observation(model,train,step))
            if step in (16,32,48,64):
                arm["checkpoints"][str(step)]=measured(model,train,probe);save()
        a=arm["checkpoints"]["48"];b=arm["checkpoints"]["64"]
        arm["stable_gate"]=a["gate"] and b["gate"]
        arm["max_margin_drift_48_64"]=max(abs(x-y) for r,s in zip(a["patterns"],b["patterns"]) for x,y in zip(r["raw_margins"],s["raw_margins"]))
        obs=arm["retention"]
        first=next((o["step"] for o in obs if o["all_correct"]),None)
        firstg=next((o["step"] for o in obs if o["margin_gate"]),None)
        arm["retention_summary"]={"first_all_correct":first,"first_margin_gate":firstg,"all_correct_states":sum(o["all_correct"] for o in obs),"margin_gate_states":sum(o["margin_gate"] for o in obs),"loss_after_first_correct":[o["step"] for o in obs if first is not None and o["step"]>first and not o["all_correct"]],"all_correct_48_64":all(o["all_correct"] for o in obs[48:]),"margin_gate_48_64":all(o["margin_gate"] for o in obs[48:]),"min_signed_margin_48_64":min(o["min_margin"] for o in obs[48:])}
        arm["control_checkpoints"]={n:{"accuracy":w["fit"]["restricted"],"min_margin":w["min_signed_margin"],"binary_nll":w["fit"]["binary_nll"],"gate":w["gate"],"gradient_mean_cosine":w["gradient_conflict"]["mean_cosine"],"cancellation_ratio":w["gradient_conflict"]["cancellation_ratio"]} for n,w in control["checkpoints"].items()}
        arm["control_stable_gate"]=control["stable_gate"]
        arm["final_weights_sha256"]=digest(model);arm["status"]="COMPLETE";record["status"]="COMPLETE";save();del model,opt;gc.collect()
        return arm["stable_gate"]
    passed=[seed for seed in (1729,203) if run_seed(seed)]
    RESULT["passing_seeds"]=passed
    RESULT["both_seed_gate"]=len(passed)==2
    RESULT["scientific_disposition"]="CONTEXT_INVARIANCE_MAY_BE_CONSIDERED" if len(passed)==2 else "STOP_C_BINARY_CURRENT_EXPLORATORY_BUDGET"
    RESULT["status"]="COMPLETE_R7"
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
