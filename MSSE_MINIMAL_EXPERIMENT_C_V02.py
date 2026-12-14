"""Owner-approved MSSE exploratory Ordinary Core workload, not formal A2/A3.
No subprocess, network, installs, device/infra changes, persisted weights or DEV/TEST.
Cooperative process CPU/wall/RSS checks, NOT independent hard containment.
V04 preserved; low-level graph payload for scratch science, no state authority claim.
"""
import time
CPU0=time.process_time()
WALL0=time.monotonic()
import sys, os, json, math, hashlib, random, traceback, collections, gc, platform
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"MSSE_SCIENTIFIC_EVIDENCE_C_V02.json"
PARENT_HARNESS_SHA="665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184"
PARENT_EVIDENCE_SHA="a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2"
PINS={"src/tria_stage0/accounting/cpu_accounting.py":"a81a8f0a3ce15d28f491357cc9636f09756d56efca1297c380e9b662adebc89b","src/tria_stage0/fixtures/non_model/fixture_definitions.py":"8b627c7db47995c53b6bf315cb7b369396de1b4ba89c6b4698ac045aba24f34d","src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0","src/tria_stage0/graphs/attention.py":"cb4fec24035f8154ebced917182c26f4706cd38b20ed77c25005331a8f3be5ec","src/tria_stage0/graphs/recurrent.py":"6a9d732709a9927f16d645ffbe1efd4b52aefa5f6fd9dc30d2dc952f7d80bec2","src/tria_stage0/graphs/modular.py":"91c110e352191ce894724115ea94e4feb7cec568e817bf5d492e0eb67aabded6","src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45","src/tria_stage0/fixtures/train_only/definitions.py":"2bda478d0f0a9e34b72f9d49628f7dca732b862d1f50862bf14077861d50f68c","src/tria_stage0/fixtures/train_only/oracle.py":"16aaacb69ae6f66848cba07fdca8fbb32a68589160552cd80ac384c848690475","src/tria_stage0/fixtures/train_only/scorer.py":"21a9c7431bc2a78eebf88e8996b6358bc98060e80209258b10bb37b362d9a37d"}
CPU_STOP=600.0
WALL_STOP=900.0
RSS_STOP=2*1024**3
SEED=1729
UPDATES=16
RESULT={"schema":"tria.msse.science.v1","status":"STARTED","scope":"EXPLORATORY_ONLY","seed":SEED,"source_updates_per_arm":UPDATES,"adaptation_updates":8,"resource_contract":{"cpu_cooperative_stop_s":CPU_STOP,"wall_cooperative_stop_s":WALL_STOP,"rss_cooperative_stop_bytes":RSS_STOP,"owner_ceiling_cpu_s":3600,"owner_ceiling_wall_s":3600,"owner_ceiling_ram_bytes":8589934592,"output_bytes_max":104857600,"independent_hard_containment":False,"accounting_scope":"current process, not historical E02","threads":1,"retries":0},"source_pins":PINS,"arms":{},"transfer":None,"formal_qualification":False}
RESULT["scope"]="EXPLORATORY_C_ONLY_RESIDUAL"
RESULT["parent_harness_sha256"]=PARENT_HARNESS_SHA
RESULT["parent_evidence_sha256"]=PARENT_EVIDENCE_SHA
RESULT["prior_usage"]={"process_cpu_s":248.0625,"wall_s":399.797,"peak_rss_reported_bytes":390356992}
RESULT["completed_AB_preserved"]=True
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
def data():
    rng=random.Random(SEED);used=set()
    s2=sample_s2(64,[1,2],rng,used,"train")
    comp=sample_s2(32,[3],rng,used,"probe")
    shallow=sample_s2(16,[1,2],rng,used,"probe-shallow")
    h4=list(range(16));rng.shuffle(h4)
    train3=[c for i in h4[:12] for c in s3pair(4,i,"train")]
    probe4=[c for i in h4[12:] for c in s3pair(4,i,"probe4")]
    h8=rng.sample(range(256),16)
    probe8=[c for i in h8 for c in s3pair(8,i,"probe8")]
    batches=[]
    for step in range(UPDATES):
        a=s2[step*4:step*4+4]
        j=(step*4)%len(train3);b=train3[j:j+4]
        batches.append(a+b)
    return batches,{"S2_shallow":shallow,"S2_depth3":comp,"S3_H4":probe4,"S3_H8":probe8}
def d2data():
    rng=random.Random(SEED+31);used=set();rows=[]
    while len(rows)<48:
        c=case("D2",len(rows),start=rng.randrange(0,8),changes=tuple(rng.choice((-3,-2,-1,1,2,3)) for _ in range(2)),lower=0,upper=7)
        k=semantic_key(c)
        if k not in used:used.add(k);rows.append(c)
    return rows[:16],rows[16:]
def main():
    for path,sha in (("MSSE_MINIMAL_EXPERIMENT_V01.py",PARENT_HARNESS_SHA),("MSSE_SCIENTIFIC_EVIDENCE_V01.json",PARENT_EVIDENCE_SHA)):
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:raise RuntimeError("parent custody mismatch "+path)
    for path,sha in PINS.items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=sha:raise RuntimeError("V04 source hash mismatch "+path)
    RESULT["source_verified"]=len(PINS)
    # Ordinary Python workload; use existing dependency only. No installation.
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import torch
    torch.set_num_threads(1);torch.set_num_interop_threads(1)
    from tria_stage0.graphs import common, attention, recurrent, modular
    from tria_stage0.measurement import path_primitives as pp
    from tria_stage0.fixtures.train_only import oracle, scorer
    RESULT["runtime"]={"python":sys.version,"torch":torch.__version__,"platform":platform.platform(),"torch_threads":torch.get_num_threads(),"torch_interop_threads":torch.get_num_interop_threads()}
    guard()
    batches,probes=data()
    labels=[[oracle.answer(c) for c in row] for row in batches]
    rng=random.Random(SEED+11);shams=[]
    for row in labels:
        sh=[]
        for start in (0,4):
            v=row[start:start+4].copy();rng.shuffle(v);sh.extend(v)
        shams.append(sh)
    # Preserve per-family per-batch label multisets; no fixed inversion.
    RESULT["dataset"]={"train_batches":batches,"true_labels":labels,"sham_labels":shams,"probe_cases":probes,"digest":stable([batches,labels,shams,probes]),"sham_changed_count":sum(a!=b for row,sh in zip(labels,shams) for a,b in zip(row,sh)),"probe_train_semantic_overlap":len({semantic_key(c) for row in batches for c in row}&{semantic_key(c) for row in probes.values() for c in row})}
    if RESULT["dataset"]["probe_train_semantic_overlap"]:raise RuntimeError("probe leakage")
    if RESULT["dataset"]["digest"]!="4888d6a68758f81d74a441bb0feb0b88471120c9d959a4c25eb94051d06c0677":raise RuntimeError("dataset identity drift")
    # Reuse native codec, oracle, loss, graph factory. Scratch path uses the
    # actual graph recurrence, with same absolute position after reset.
    def forward(model,events,states=None,offset=0):
        if states is None:states=model.initial_state()
        outputs=[]
        for i,e in enumerate(events,offset):
            logits,states,_,_=model._step_payload(position=i,kind=e["kind"],token_id=e.get("token_id"),patch_values=e.get("patch_values"),states=states)
            outputs.append(logits)
        return outputs,states
    def render(c):return pp.render_train_case(torch,c)
    def evaluate_one(model,c,reset=False):
        guard();gold=oracle.answer(c)
        if c["family"]=="S3":
            prefix,suffix=pp.s3_render_parts(c)
            _,st=forward(model,prefix)
            if reset:st=model.initial_state()
            out,st=forward(model,suffix,st,len(prefix));n=len(prefix)+len(suffix)
        else:
            pre=render(c);out,st=forward(model,pre);n=len(pre)
        a=pp.encode_answer(gold);logits=out[-1]
        first=int(logits.argmax().item())
        nll1=float(-torch.log_softmax(logits,0)[a[0]].item())
        g_out,_=forward(model,(pp.token_event(3,a[0]),),st,n)
        nll2=float(-torch.log_softmax(g_out[-1],0)[2].item())
        # Preserve V01 two-token metric on accepted codec tokens. Record rejected
        # live token as raw wrong answer, without refeeding or repair. No masking.
        try: pred_event=pp.token_event(3,first)
        except ValueError as exc:
            if str(exc)!="invalid live token":raise
            return {"id":c["id"],"gold":gold,"raw_two_tokens":[first],"parsed":None,"correct":False,"first_token_correct":first==a[0],"nll":(nll1+nll2)/2,"decode_stop":"INVALID_LIVE_TOKEN"}
        pred_out,_=forward(model,(pred_event,),st,n)
        second=int(pred_out[-1].argmax().item());raw=[first,second]
        try: parsed=pp.parse_native_answer(raw,answer_type="integer")
        except ValueError:parsed=None
        return {"id":c["id"],"gold":gold,"raw_two_tokens":raw,"parsed":parsed,"correct":parsed==gold,"first_token_correct":first==a[0],"nll":(nll1+nll2)/2}
    def summarize(rows):
        return {"n":len(rows),"accuracy":sum(x["correct"] for x in rows)/len(rows),"first_token_accuracy":sum(x["first_token_correct"] for x in rows)/len(rows),"nll":sum(x["nll"] for x in rows)/len(rows),"invalid":sum(x["parsed"] is None for x in rows),"rows":rows}
    def probe(model,case_groups):
        model.eval()
        with torch.no_grad():
            result={k:summarize([evaluate_one(model,c) for c in v]) for k,v in case_groups.items()}
        return result
    def train_step(model,opt,rows,ys,step,total,lr):
        guard();model.train();opt.zero_grad(set_to_none=True)
        for group in opt.param_groups:group["lr"]=lr*pp.warmup_cosine_multiplier(step,total)
        losses=[]
        # Per-record gradient accumulation, same answer-token mean, low memory.
        for c,y in zip(rows,ys):
            guard();events,targets=pp.append_teacher_answer(render(c),y)
            logits,_=forward(model,events)
            loss,n=pp.answer_loss(torch,logits,targets)
            if n!=2:raise RuntimeError("unexpected answer width")
            (loss/(2*len(rows))).backward()
            losses.append(float(loss.detach().item()/2))
            del logits,loss
        norm=float(torch.nn.utils.clip_grad_norm_(model.parameters(),1.0,error_if_nonfinite=True))
        model.invalidate_weight_binding();opt.step()
        return {"step":step,"loss":sum(losses)/len(losses),"grad_norm":norm,"usage":usage()}
    factories={"A":attention.make_block,"B":recurrent.make_block,"C":modular.make_block}
    def new_model(arch):
        torch.manual_seed(SEED);return common.make_model(torch,factories[arch],architecture=arch,checkpoint_id="MSSE-scratch")
    def clone(model):return {k:v.detach().clone() for k,v in model.state_dict().items()}
    def digest_weights(state):
        h=hashlib.sha256()
        for k,v in sorted(state.items()):
            h.update(k.encode());h.update(v.contiguous().numpy().tobytes())
        return h.hexdigest()
    def mean_probe(p):
        # equal weighting for four probe groups, not sample-size weighting
        return {k:sum(q[k] for q in p.values())/len(p) for k in ("accuracy","first_token_accuracy","nll")}
    retained={}
    for arch in ("C",):
        guard();model=new_model(arch);initial=clone(model)
        base=probe(model,probes)
        RESULT["arms"][arch]={"parameters":sum(v.numel() for v in model.parameters()),"initial_weight_sha256":digest_weights(initial),"baseline":base,"baseline_mean":mean_probe(base)}
        save()
        for arm,targets in (("true",labels),("sham",shams)):
            guard();model.load_state_dict(initial);model.invalidate_weight_binding();opt=pp.make_optimizer(torch,model,0.001)
            rec={"curve":[],"status":"RUNNING"};RESULT["arms"][arch][arm]=rec
            for k,(rows,ys) in enumerate(zip(batches,targets),1):
                rec["curve"].append(train_step(model,opt,rows,ys,k,UPDATES,0.001))
                if k in (4,8,12,16):save()
            rec["probe"]=probe(model,probes);rec["mean"]=mean_probe(rec["probe"])
            if arm=="true":
                with torch.no_grad():
                    reset=summarize([evaluate_one(model,c,True) for c in probes["S3_H8"]])
                cont=rec["probe"]["S3_H8"];cr=cont["rows"]
                rec["history"]={"continued_accuracy":cont["accuracy"],"reset_accuracy":reset["accuracy"],"gain":cont["accuracy"]-reset["accuracy"],"continued_pair_both_correct":sum(cr[i]["correct"] and cr[i+1]["correct"] for i in range(0,len(cr),2))/(len(cr)/2),"reset":reset}
            retained[arch,arm]=clone(model);rec["weight_sha256"]=digest_weights(retained[arch,arm]);rec["status"]="COMPLETE";save()
            del opt;gc.collect()
        retained[arch,"scratch"]=initial
        a=RESULT["arms"][arch];tr=a["true"];sh=a["sham"]
        counts=collections.Counter(y for row in labels for y in row[:4]);prior=max(counts,key=lambda k:(counts[k],-k))
        freq=sum(oracle.answer(c)==prior for c in probes["S2_depth3"])/len(probes["S2_depth3"])
        gap=tr["mean"]["accuracy"]-sh["mean"]["accuracy"]
        comp=tr["probe"]["S2_depth3"]["accuracy"]-max(sh["probe"]["S2_depth3"]["accuracy"],freq)
        his=tr["history"]
        a["signals"]={"learn":gap>=0.10 and tr["mean"]["nll"]<sh["mean"]["nll"],"learn_gap":gap,"compose":comp>=0.10,"compose_gap":comp,"composition_frequency_baseline":freq,"history":his["gain"]>=0.25 and his["continued_pair_both_correct"]>=0.5}
        del model;gc.collect();save()
    eligible=[a for a in ("C",) if RESULT["arms"][a]["signals"]["learn"]]
    if not eligible:
        RESULT["transfer"]={"status":"PRUNED_NO_LEARN_SIGNAL"};RESULT["status"]="COMPLETE_NO_LEARN_SIGNAL";return
    arch=max(eligible,key=lambda a:(sum(RESULT["arms"][a]["signals"][k] for k in ("compose","history")),RESULT["arms"][a]["signals"]["learn_gap"],-RESULT["arms"][a]["true"]["mean"]["nll"]))
    support,query=d2data()
    trans={"status":"RUNNING","architecture":arch,"support":support,"query":query,"digest":stable([support,query]),"arms":{}}
    RESULT["transfer"]=trans
    for arm in ("true","sham","scratch"):
        guard();model=new_model(arch);model.load_state_dict(retained[arch,arm]);opt=pp.make_optimizer(torch,model,0.00025)
        rec={"before":probe(model,{"D2":query})["D2"],"curve":[]};trans["arms"][arm]=rec;save()
        for k in range(8):
            rows=support[(k%2)*8:(k%2+1)*8]
            rec["curve"].append(train_step(model,opt,rows,[oracle.answer(c) for c in rows],k+1,8,0.00025))
            save()
        rec["after"]=probe(model,{"D2":query})["D2"];save();del model,opt;gc.collect()
    t=trans["arms"];v=t["true"]["after"]["accuracy"]
    trans["gain_vs_scratch"]=v-t["scratch"]["after"]["accuracy"]
    trans["gain_vs_sham"]=v-t["sham"]["after"]["accuracy"]
    trans["signal"]=min(trans["gain_vs_scratch"],trans["gain_vs_sham"])>=0.10
    trans["status"]="COMPLETE";RESULT["status"]="COMPLETE"
if __name__=="__main__":
    sys.path.insert(0,str(ROOT/"src"))
    if OUT.exists():raise RuntimeError("evidence already exists; no retry")
    try:
        save();main()
    except BudgetStop as exc:RESULT["status"]="INCONCLUSIVE_RESOURCE_STOP";RESULT["error"]=str(exc)
    except Exception as exc:RESULT["status"]="INCONCLUSIVE_ERROR";RESULT["error"]=str(exc);RESULT["traceback"]=traceback.format_exc(limit=8)
    finally:
        save()
        print(json.dumps({"status":RESULT["status"],"usage":RESULT.get("usage"),"evidence":OUT.name},ensure_ascii=True))
    sys.exit(0 if RESULT["status"].startswith("COMPLETE") else 2)
