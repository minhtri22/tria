"""JCL_A001: compact paired TRAIN-only objective experiment; one authorized attempt."""
import ast,hashlib,json,math,os,platform,random,sys,time
from pathlib import Path
ROOT=Path(__file__).absolute().parent
OUT=ROOT/"evidence"/"JCL"/"JCL_A001"
BACKUP=Path(r"D:\WORK\RESEARCH\TRIA\evidence\JCL\JCL_A001")
ADMISSION=ROOT/"TRIA_JCL_A001_ADMISSION_V01.json"
PREREG="33d517a1b66d721667daecfc2153de6ec2023e41b1321266276ed541a4047d55"
SEEDS=(1729,203)
ARMS=("A","J")
T=.25
def need(v,m):
    if not v: raise ValueError(m)
def digest(p):
    with p.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def lr(k):
    need(1<=k<=64,"ordinal")
    return .0005*(k/3 if k<=3 else .1+.9*(1+math.cos(math.pi*(k-3)/61))/2)
def aggregate(torch,losses,arm):
    if arm=="A":return losses.mean()
    need(arm=="J","arm")
    return T*(torch.logsumexp(losses/T,dim=0)-math.log(8))
def score(panels,norms,g):
    need(len(panels)==65 and len(norms)==64,"score workload")
    qs=[[(2*r["y"]-1)*(float(r["z"][1])-float(r["z"][0])) for r in p] for p in panels]
    need(all(len(q)==8 and all(math.isfinite(x) for x in q) for q in qs),"score margins")
    need(all(math.isfinite(x) and x>=0 for x in norms),"score norms")
    hits=[min(q)>=g for q in qs]
    tau=next((i for i in range(1,65) if hits[i]),65)
    ret=all(hits[48:65]) and all(x>0 for x in norms[48:64])
    return {"w0_joint":hits[0],"tau":tau,"censored":tau==65,"acquisition":tau<=48,"retention":ret,"joint":tau<=48 and ret,"relapses":sum(hits[i-1] and not hits[i] for i in range(1,65)),"min_margin":[min(q) for q in qs],"final_correct":sum((r["z"][1]>r["z"][0])==bool(r["y"]) for r in panels[-1]),"late_joint_states":sum(hits[48:65])}
def result(curves):
    scores={str(g):{key:score(v["panels"],v["norms"],g) for key,v in curves.items()} for g in (.05,.05-1e-5,.05+1e-5)}
    nominal=scores[str(.05)]
    ambiguous=any(any(s[key]["joint"]!=v["joint"] or s[key]["w0_joint"]!=v["w0_joint"] for s in scores.values()) for key,v in nominal.items())
    initial=any(v["w0_joint"] for s in scores.values() for v in s.values())
    counts={arm:sum(nominal[f"{seed}/{arm}"]["joint"] for seed in SEEDS) for arm in ARMS}
    verdict="UNRESOLVED" if ambiguous or initial else ("PASS_SCOPED" if counts["J"]==2 and counts["A"]<2 else "FAIL_SCOPED")
    return {"verdict":verdict,"joint_counts":counts,"ambiguous":ambiguous,"w0_joint":initial,"scores":scores}
def fixtures(torch):
    x=torch.tensor([.1,.2,.3,.4,.5,.6,.7,.8],dtype=torch.float64,requires_grad=True)
    for arm in ARMS:
        y=aggregate(torch,x,arm)
        g,=torch.autograd.grad(y,x)
        expected=torch.full_like(x,1/8) if arm=="A" else torch.softmax(x/T,dim=0)
        ref=sum(x.tolist())/8 if arm=="A" else T*math.log(sum(math.exp(v/T) for v in x.tolist())/8)
        need(abs(y.item()-ref)<1e-12 and torch.allclose(g,expected,rtol=0,atol=1e-12),"objective fixture")
    good=[{"y":0,"z":[1.,0.]} for _ in range(8)]
    bad=[{"y":0,"z":[0.,1.]} for _ in range(8)]
    p=[bad]*48+[good]*17
    need(score(p,[1.]*64,.05)["joint"],"scorer positive")
    p[60]=bad
    need(not score(p,[1.]*64,.05)["retention"],"scorer relapse")
    need(not score([bad]*65,[1.]*64,.05)["acquisition"],"scorer censor")
    need(not score([bad]*48+[good]*17,[1.]*63+[0.],.05)["retention"],"scorer zero update")
    need(lr(1)==.0005/3 and lr(3)==.0005 and abs(lr(64)-.00005)<1e-15,"schedule")
def main():
    started=time.monotonic();cpu=time.process_time()
    need(len(sys.argv)==3 and sys.argv[1]=="--execute","execution requires exact admission")
    need(digest(ADMISSION)==sys.argv[2],"admission hash")
    adm=json.loads(ADMISSION.read_bytes())
    need(adm["execution_authorized"] is True and adm["attempt_id"]=="JCL_A001" and adm["prereg_sha256"]==PREREG and adm["attempts_authorized"]==1,"admission")
    for n,h in adm["source_pins"].items():
        p=ROOT/n;need(digest(p)==h,"source pin "+n)
        if p.suffix==".py":ast.parse(p.read_text(encoding="utf-8"),filename=n)
    need(adm["source_pins"][Path(__file__).name]==digest(Path(__file__)),"runner pin")
    need(adm["source_pins"]["TRIA_JCL_A001_COMPACT_PREREG_V01_VI.md"]==PREREG,"prereg pin")
    import TRIA_PPB_CODEC_V01 as C
    import TRIA_PPB_EXTERNAL_SUPERVISOR_V01 as W
    import torch,numpy as np
    from src.tria_stage0.graphs import common,modular
    from src.tria_stage0.measurement import path_primitives as pp
    need(platform.python_version()=="3.12.10" and torch.__version__=="2.15.0+cpu" and np.__version__=="2.4.4" and sys.byteorder=="little","runtime versions")
    torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
    need(torch.get_num_threads()==torch.get_num_interop_threads()==1 and torch.are_deterministic_algorithms_enabled(),"runtime configuration")
    for m in (common,modular,pp,C,W):
        p=Path(m.__file__).absolute();need(digest(p)==adm["source_pins"][p.relative_to(ROOT).as_posix()],"import identity")
    fixtures(torch)
    train=C.roster("TRAIN")
    expected=[{"id":f"T{c}{d}-{x}{y}","y":x^y,"events":[(3,1),(0,128+c),(0,128+d),(3,3),(0,128+x),(0,128+y),(3,9),(3,10)]} for c,d in ((0,0),(1,1)) for x in (0,1) for y in (0,1)]
    need(train==expected,"exact roster")
    need(not OUT.exists() and not BACKUP.exists(),"exclusive attempt")
    C.newroot(OUT,ROOT)
    def put(n,b):return C.put(OUT/n,b,ROOT)
    def js(n,v):return put(n,C.js(v))
    def arr(v):
        x=v.detach().cpu().contiguous().numpy()
        need(np.isfinite(x).all(),"nonfinite tensor")
        return x.dtype.str,list(x.shape),x.tobytes()
    def modelbytes(m):
        return C.pack({n:arr(v) for n,v in list(m.named_parameters())+list(m.named_buffers())})
    def optbytes(m,o):
        names={id(v):n for n,v in m.named_parameters()}
        groups=[{**{k:v for k,v in g.items() if k!="params"},"params":[names[id(v)] for v in g["params"]]} for g in o.param_groups]
        arrays={};present={}
        for n,v in m.named_parameters():
            f=o.state.get(v,{})
            present[n]=sorted(f)
            for k,x in f.items():arrays[n+"/"+k]=arr(x)
        return C.pack(arrays,{"groups":groups,"present":present})
    def rngbytes():
        return C.pack({"torch":arr(torch.get_rng_state())},{"python":random.getstate()})
    def flat_bytes(b,parameter_names):
        a,_=C.unpack(b)
        need(set(parameter_names)<=set(a),"parameter inventory")
        return np.concatenate([np.frombuffer(a[n][2],dtype=a[n][0]).astype(np.float64) for n in parameter_names])
    def delta(x,y):return float(np.linalg.norm(y-x))
    def row(m,r):
        st=m.initial_state()
        for pos,(kind,token) in enumerate(r["events"]):
            z,st,_,_=m._step_payload(position=pos,kind=kind,token_id=token,patch_values=None,states=st)
        need(z.shape==(512,) and torch.isfinite(z).all().item(),"logits")
        return z[128:130]
    def evaluate(m):
        m.eval();b=modelbytes(m);r0=rngbytes()
        with torch.no_grad():rows=[{"id":r["id"],"y":r["y"],"z":row(m,r).tolist()} for r in train]
        need(modelbytes(m)==b and rngbytes()==r0 and not m.training and m._bound_checkpoint is None,"eval mutation")
        return rows
    js("admission.json",adm);put("prereg.md",(ROOT/"TRIA_JCL_A001_COMPACT_PREREG_V01_VI.md").read_bytes())
    for n in adm["source_pins"]:put("source/"+n,(ROOT/n).read_bytes())
    js("roster.json",train)
    binary_paths=[Path(sys.executable),Path(torch.__file__),Path(torch._C.__file__),Path(np.__file__)]
    js("runtime.json",{"python":platform.python_version(),"torch":torch.__version__,"numpy":np.__version__,"deterministic":True,"threads":1,"interop":1,"binaries":{str(p):digest(p) for p in binary_paths},"torch_config":torch.__config__.show(),"fixture_checks":"PASS","source_pins":adm["source_pins"]})
    curves={};index={}
    for seed in SEEDS:
        init=None
        for arm in ARMS:
            key=f"{seed}/{arm}";random.seed(seed);torch.manual_seed(seed)
            m=common.make_model(torch,modular.make_block,architecture="C",checkpoint_id=f"JCL-{seed}-{arm}")
            names=sorted(n for n,v in m.named_parameters())
            need(sum(v.numel() for v in m.parameters())==1082792 and all(v.requires_grad and v.dtype==torch.float32 and v.device.type=="cpu" for v in m.parameters()),"model inventory")
            need(len(list(m.named_buffers()))==6 and all(tuple(v.shape)==(8,112) and v.dtype==torch.float32 for v in m.buffers()),"buffers")
            o=pp.make_optimizer(torch,m,.0005)
            need(not o.state and all(tuple(g["betas"])==(.9,.95) and g["eps"]==1e-8 and all(g["weight_decay"]==(.01 if p.ndim>=2 else 0.) for p in g["params"]) for g in o.param_groups),"optimizer")
            need({id(p) for g in o.param_groups for p in g["params"]}=={id(p) for p in m.parameters()},"optimizer inventory")
            b=modelbytes(m);ob=optbytes(m,o);rb=rngbytes();panel=evaluate(m)
            identity=(C.sha(b),C.sha(ob),C.sha(rb),panel,names)
            if arm=="A":init=identity
            else:need(identity==init,"paired W0")
            put(key+"/optimizer_W00.bin",ob);put(key+"/rng_W00.bin",rb)
            hashes=[put(key+"/W00.bin",b)];panels=[panel];norms=[];steps=[]
            prev=flat_bytes(b,names)
            for k in range(1,65):
                m.train();o.zero_grad(set_to_none=True)
                rate=lr(k)
                for g in o.param_groups:g["lr"]=rate
                losses=torch.stack([torch.nn.functional.cross_entropy(row(m,r).reshape(1,2),torch.tensor([r["y"]],dtype=torch.long)) for r in train])
                objective=aggregate(torch,losses,arm)
                need(torch.isfinite(objective).item(),"loss")
                weights=torch.full_like(losses,1/8) if arm=="A" else torch.softmax(losses.detach()/T,dim=0)
                record={"ordinal":k,"lr":rate,"losses":losses.detach().tolist(),"weights":weights.tolist(),"objective":objective.item()}
                objective.backward()
                record["preclip"]=float(torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True).item())
                m.invalidate_weight_binding();o.step();o.zero_grad(set_to_none=True)
                del objective,losses,weights
                b=modelbytes(m);now=flat_bytes(b,names);n=delta(prev,now);prev=now
                need(math.isfinite(n),"update norm")
                hashes.append(put(key+f"/W{k:02d}.bin",b))
                record.update({"norm":n,"before_sha256":hashes[-2],"after_sha256":hashes[-1]})
                norms.append(n);steps.append(record);panels.append(evaluate(m))
                if k%16==0:print(json.dumps({"seed":seed,"arm":arm,"step":k,"min_margin":min((2*r["y"]-1)*(r["z"][1]-r["z"][0]) for r in panels[-1])}),flush=True)
            put(key+"/optimizer_W64.bin",optbytes(m,o));put(key+"/rng_W64.bin",rngbytes())
            js(key+"/trajectory.json",{"panels":panels,"norms":norms,"steps":steps,"hashes":hashes,"parameter_names":names})
            curves[key]={"panels":panels,"norms":norms};index[key]=hashes
            del m,o,b,prev,now
    primary=result(curves);js("primary.json",primary)
    # Sealed raw trajectories read back; recompute scores and parameter norms without learner.
    raw_inventory=C.inventory(OUT);raw_sha=js("raw_manifest.json",raw_inventory)
    for entry in raw_inventory:need(digest(OUT/entry["path"])==entry["sha256"],"raw evidence")
    readcurves={}
    for seed in SEEDS:
        for arm in ARMS:
            key=f"{seed}/{arm}";v=json.loads((OUT/key/"trajectory.json").read_bytes())
            need(len(v["steps"])==64 and len(v["hashes"])==65,"reader counts")
            old=None
            for k,h in enumerate(v["hashes"]):
                b=(OUT/key/f"W{k:02d}.bin").read_bytes();need(C.sha(b)==h,"state hash")
                now=flat_bytes(b,v["parameter_names"])
                if k:
                    s=v["steps"][k-1]
                    need(s["ordinal"]==k and s["lr"]==lr(k) and s["before_sha256"]==v["hashes"][k-1] and s["after_sha256"]==h and delta(old,now)==v["norms"][k-1]==s["norm"],"transition evidence")
                    need(len(s["losses"])==len(s["weights"])==8 and abs(sum(s["weights"])-1)<1e-6,"loss weights")
                    ref=[.125]*8 if arm=="A" else [math.exp((x-max(s["losses"]))/T) for x in s["losses"]]
                    ref=[x/sum(ref) for x in ref]
                    need(all(abs(x-y)<1e-6 for x,y in zip(ref,s["weights"])),"objective weights")
                need([(r["id"],r["y"]) for r in v["panels"][k]]==[(r["id"],r["y"]) for r in train],"panel roster")
                old=now
            for n in ("optimizer_W00.bin","optimizer_W64.bin","rng_W00.bin","rng_W64.bin"):C.unpack((OUT/key/n).read_bytes())
            readcurves[key]={"panels":v["panels"],"norms":v["norms"]}
        for n in ("W00.bin","optimizer_W00.bin","rng_W00.bin"):need(digest(OUT/f"{seed}/A"/n)==digest(OUT/f"{seed}/J"/n),"reader paired identity")
        need(readcurves[f"{seed}/A"]["panels"][0]==readcurves[f"{seed}/J"]["panels"][0],"reader W0 panel")
    recomputed=result(readcurves);need(C.js(recomputed)==(OUT/"primary.json").read_bytes(),"primary recomputation")
    js("primary_recomputed.json",recomputed)
    js("reader_receipt.json",{"raw_manifest_sha256":raw_sha,"primary_match":True,"updates":256,"panels":260,"train_rows":2080,"loss_rows":2048,"probe_rows":0,"scientific_updates":0})
    js("resource.json",{"scope":"observed application process before backup; not physical capacity certification","cpu_s":time.process_time()-cpu,"wall_s":time.monotonic()-started,"peak_rss_bytes":W.peak(W.current()),"primary_bytes_before_seal":sum(x["bytes"] for x in C.inventory(OUT))})
    manifest=js("manifest.json",C.inventory(OUT));C.verify(OUT)
    js("terminal.json",{"status":"SCIENCE_COMPLETE_PENDING_NATIVE_TERMINAL","verdict":primary["verdict"],"manifest_sha256":manifest,"attempt":"JCL_A001"})
    C.backup(OUT,BACKUP,BACKUP.parent);need(C.verify(OUT)==C.verify(BACKUP),"two copy custody")
    print(json.dumps({"status":"COMPLETE_PENDING_NATIVE_TERMINAL","verdict":primary["verdict"],"joint_counts":primary["joint_counts"],"manifest_sha256":manifest,"files":len(C.verify(OUT)),"backup_manifest_sha256":digest(BACKUP/"manifest.json"),"cpu_s":time.process_time()-cpu,"wall_s":time.monotonic()-started,"peak_rss_bytes":W.peak(W.current())}),flush=True)
if __name__=="__main__":main()
