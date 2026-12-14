"""MSSE-R3: diagnostic only, no changes to V04. Native vs answer-only vs restricted binary CE on identical architecture/input, independent scratch initializations. No subprocess/network/install/weights persistence/formal DEV or TEST."""
import time
CPU0=time.process_time()
WALL0=time.monotonic()
import sys, os, json, math, hashlib, random, traceback, collections, gc, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json"
PARENT_HARNESS_SHA="665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184"
PARENT_EVIDENCE_SHA="a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2"
PINS={"src/tria_stage0/accounting/cpu_accounting.py":"a81a8f0a3ce15d28f491357cc9636f09756d56efca1297c380e9b662adebc89b","src/tria_stage0/fixtures/non_model/fixture_definitions.py":"8b627c7db47995c53b6bf315cb7b369396de1b4ba89c6b4698ac045aba24f34d","src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0","src/tria_stage0/graphs/attention.py":"cb4fec24035f8154ebced917182c26f4706cd38b20ed77c25005331a8f3be5ec","src/tria_stage0/graphs/recurrent.py":"6a9d732709a9927f16d645ffbe1efd4b52aefa5f6fd9dc30d2dc952f7d80bec2","src/tria_stage0/graphs/modular.py":"91c110e352191ce894724115ea94e4feb7cec568e817bf5d492e0eb67aabded6","src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45","src/tria_stage0/fixtures/train_only/definitions.py":"2bda478d0f0a9e34b72f9d49628f7dca732b862d1f50862bf14077861d50f68c","src/tria_stage0/fixtures/train_only/oracle.py":"16aaacb69ae6f66848cba07fdca8fbb32a68589160552cd80ac384c848690475","src/tria_stage0/fixtures/train_only/scorer.py":"21a9c7431bc2a78eebf88e8996b6358bc98060e80209258b10bb37b362d9a37d"}
CPU_STOP=600.0
WALL_STOP=900.0
RSS_STOP=2*1024**3
SEED=1729
UPDATES=32
RESULT={"schema":"tria.msse.r3.objective_gradient.v1","status":"STARTED","scope":"EXPLORATORY_CAUSAL_OBJECTIVE_DIAGNOSTIC","seed":SEED,"parent_R2_harness_sha256":"992332020aae46e2b31059ea3790516f12c3b58c56f3fd23bfe96dba526122de","parent_R2_evidence_sha256":"116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40","prior_process_cpu_s":612.796875,"prior_wall_s":948.923,"formal_qualification":False,"resource_contract":{"cpu_cooperative_stop_s":CPU_STOP,"wall_cooperative_stop_s":WALL_STOP,"rss_cooperative_stop_bytes":RSS_STOP,"owner_remaining_cpu_s":2987.203125,"owner_remaining_wall_s":2651.077,"threads":1,"no_retry":True,"independent_hard_containment":False},"stages":{},"source_pins":PINS}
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

def main():
    parents={"MSSE_MINIMAL_EXPERIMENT_V01.py":PARENT_HARNESS_SHA,"MSSE_SCIENTIFIC_EVIDENCE_V01.json":PARENT_EVIDENCE_SHA,"MSSE_MINIMAL_EXPERIMENT_C_V02.py":"1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9","MSSE_SCIENTIFIC_EVIDENCE_C_V02.json":"c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee","MSSE_R2_BOTTLENECK_V01.py":RESULT["parent_R2_harness_sha256"],"MSSE_R2_BOTTLENECK_EVIDENCE_V01.json":RESULT["parent_R2_evidence_sha256"]}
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
    objectives=("native","answer","binary")
    tasks=(("COPY",1),("NOT",1),("XOR",2),("PARITY",4))
    RESULT["design"]={"tasks":tasks,"objectives":objectives,"updates_per_arm":UPDATES,"batch":4,"lr":0.001,"schedule":"same fixed total 32 warmup cosine","checkpoints":[0,8,16,32],"train_contexts":[[0,0],[1,1]],"probe_contexts":[[0,1],[1,0]],"all_logical_bit_patterns":True,"probe_claim":"unseen nuisance context, not unseen logical combination","input":"BOS, two irrelevant nuisance bits, SEP, task bits, QUERY, ANSWER","gate":"restricted accuracy 100% on train, >=87.5% on probes and >=75% counterfactual pairs both right on probes; native validity reported separately; all objectives run on next level only for architectures with >=1 qualifying arm","objective_contrast":"same initial weights and batches; native CE=(answer CE+teacher EOS CE)/2; answer CE over 512; binary CE over logits 128:130; identical teacher input for all objectives","gradient_contrast":"same init, first batch, answer, EOS, binary separate gradients; preclip norms and cosines, not proof of root cause","representation":"query vector before output; opposite-bit matched pair Euclidean distance and signed output margin; no fitted probe","no_sham":"R3 contrasts optimization objectives, not new T05 sham qualification; balanced deterministic labels and context probes"}
    def make_data(task,n):
        def rows(contexts,split):
            out=[]
            for ctx in contexts:
                for bits in product((0,1),repeat=n):
                    y=(1-bits[0]) if task=="NOT" else (sum(bits)%2)
                    out.append({"id":task+"-"+split+"-"+str(len(out)),"ctx":list(ctx),"bits":list(bits),"y":y})
            return out
        return rows(((0,0),(1,1)),"train"),rows(((0,1),(1,0)),"probe")
    def prefill(c):
        return (pp.token_event(3,1),)+tuple(pp.token_event(0,128+x) for x in c["ctx"])+(pp.token_event(3,3),)+tuple(pp.token_event(0,128+x) for x in c["bits"])+(pp.token_event(3,9),pp.token_event(3,10))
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
        return s
    factories={"A":attention.make_block,"B":recurrent.make_block,"C":modular.make_block}
    def new_model(arch):
        torch.manual_seed(SEED);return common.make_model(torch,factories[arch],architecture=arch,checkpoint_id="MSSE-R3-scratch")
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
        for pg in opt.param_groups:pg["lr"]=0.001*pp.warmup_cosine_multiplier(step,UPDATES)
        values=[]
        for c in batch:
            guard();a,e,b=losses(model,c);v={"native":(a+e)/2,"answer":a,"binary":b}[obj]
            (v/len(batch)).backward();values.append([float(x.detach().item()) for x in (v,a,e,b)]);del a,e,b,v
        detail=None
        if step in (1,8,16,32):
            vec,detail=gradvec(model);del vec
        norm=float(torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True))
        model.invalidate_weight_binding();opt.step()
        return {"step":step,"objective_loss":sum(v[0] for v in values)/len(values),"answer_ce":sum(v[1] for v in values)/len(values),"eos_ce":sum(v[2] for v in values)/len(values),"binary_ce":sum(v[3] for v in values)/len(values),"preclip_norm":norm,"group_norms":detail}
    active=["A","B","C"]
    for task,n in tasks:
        guard()
        if not active:
            RESULT["stages"][task]={"status":"PRUNED_NO_PREVIOUS_SIGNAL"};save();continue
        train,probe=make_data(task,n)
        assert len(train)%4==0 and len(train)==len(probe)
        assert sum(x["y"] for x in train)==len(train)//2
        assert sum(x["y"] for x in probe)==len(probe)//2
        stage={"status":"RUNNING","train":train,"probe":probe,"dataset_sha256":stable([train,probe]),"active_architectures":active.copy(),"architectures":{}}
        RESULT["stages"][task]=stage
        # Same deterministic shuffle every objective; each epoch covers all rows.
        indices=list(range(len(train)));batches=[]
        for step in range(UPDATES):
            if step%(len(train)//4)==0:random.Random(SEED+step).shuffle(indices)
            start=(step%(len(train)//4))*4;batches.append([train[i] for i in indices[start:start+4]])
        stage["batch_order_sha256"]=stable([[c["id"] for c in row] for row in batches])
        next_active=[]
        for arch in active:
            guard();model=new_model(arch);initial=digest(model)
            rec={"status":"RUNNING","initial_weights_sha256":initial,"parameters":sum(v.numel() for v in model.parameters()),"initial_gradient":initial_gradient(model,batches[0]),"arms":{}}
            stage["architectures"][arch]=rec;save();del model;gc.collect()
            for obj in objectives:
                guard();model=new_model(arch)
                if digest(model)!=initial:raise RuntimeError("init drift")
                opt=pp.make_optimizer(torch,model,0.001)
                arm={"status":"RUNNING","curve":[],"fit":{"0":evaluate(model,train)}}
                rec["arms"][obj]=arm;save()
                for step,batch in enumerate(batches,1):
                    arm["curve"].append(train_step(model,opt,batch,step,obj))
                    if step in (8,16,32):
                        arm["fit"][str(step)]=evaluate(model,train);save()
                arm["probe"]=evaluate(model,probe);f=arm["fit"]["32"];q=arm["probe"]
                arm["semantic_gate"]=f["restricted"]==1.0 and q["restricted"]>=.875 and q["paired_restricted"]>=.75
                arm["native_gate"]=f["native"]==1.0 and q["native"]>=.875 and q["paired_native"]>=.75
                arm["status"]="COMPLETE";arm["final_weights_sha256"]=digest(model)
                save();del model,opt;gc.collect()
            rec["passing_objectives"]=[obj for obj in objectives if rec["arms"][obj]["semantic_gate"]]
            rec["native_passing_objectives"]=[obj for obj in objectives if rec["arms"][obj]["native_gate"]]
            rec["status"]="COMPLETE"
            if rec["passing_objectives"]:next_active.append(arch)
            save()
        stage["next_active"]=next_active;stage["status"]="COMPLETE";active=next_active;save()
    RESULT["status"]="COMPLETE_R3"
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
