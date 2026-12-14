"""Direct full K2 acquisition with K1 preservation, B306 unchanged.
One bounded experiment on two eligible W500 anchors, 500 K2-only learning steps each.
Operator-local M columns 4:6 are the only trainable entries. Fresh Adam moments;
original ICC learning rate/betas/epsilon. No test, LP, architecture or FCP03 repeat.
"""
import os,sys,time,json,hashlib,shutil
from pathlib import Path
from types import ModuleType
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"diagnostics"/"K2_OPERATOR_LOCAL_ACQUISITION_V01"
ICC=Path(r"D:\WORK\RESEARCH\ICC")
KERNEL="78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"
REFERENCE="26bf3c5785a0c4674f6649e14a2d515cb38b8a754a0236aed3c7fc73d1d029a5"
MANIFEST="1d7f9d13bfbbc705e02cb46ffb1aa42c468e42f7373d7aa5ea9c77cb6e7be7ae"
RUNTIME_ADMISSION="e0e1d308ef5a724e90646be11e4f2495f8a73002b8d7376c72d4c791671cb3c8"
GAMMAS=(.04999,.05,.05001)
STEPS=500
LIMIT=64<<20
RSS=1<<30
SECONDS=120
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def digest(raw):return hashlib.sha256(raw).hexdigest()
def read_pin(path,sha):
    raw=path.read_bytes();need(digest(raw)==sha,"pin "+path.name);return raw
def write(name,raw):
    need(sum(p.stat().st_size for p in OUT.iterdir() if p.is_file())+len(raw)<=LIMIT,"artifact cap")
    path=OUT/name
    with path.open("xb") as f:
        need(f.write(raw)==len(raw),"short write");f.flush();os.fsync(f.fileno())
    need(path.read_bytes()==raw,"readback")
    return digest(raw)
def wire(x):return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def inventory():
    return {p.name:{"bytes":p.stat().st_size,"sha256":digest(p.read_bytes())} for p in sorted(OUT.iterdir()) if p.is_file()}
def main():
    need(len(sys.argv)==2,"exact source digest argument")
    read_pin(Path(__file__),sys.argv[1])
    need(Path.cwd().resolve()==ROOT and os.name=="nt","native task cwd")
    need(shutil.disk_usage(ROOT).free>=LIMIT,"free disk")
    manifest=json.loads(read_pin(ROOT/"TRIA_FCP02_MINIMAL_SOURCE_MANIFEST_V01.json",MANIFEST))
    for name,h in manifest["active_source"].items():read_pin(ROOT/name,h)
    old=json.loads(read_pin(ROOT/"TRIA_FCP02_SCIENTIFIC_EXECUTION_ADMISSION_V01.json",RUNTIME_ADMISSION))
    for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[key]="1"
    os.environ["PYTHONDONTWRITEBYTECODE"]="1"
    from TRIA_FCP01_PRACTICAL_RUNNER_V03 import runtime
    rt=runtime(old) # runtime identity only; no inherited execution grant
    import numpy as np
    import TRIA_PPB_EXTERNAL_SUPERVISOR_V01 as P
    from TRIA_FCP02_ASSAY_V01 import custody,package_for
    from TRIA_FCP01_SCORER_V01 import predicate
    from TRIA_FCP01_CORE_V01 import margin
    kernel=read_pin(ICC/"lc01/model.py",KERNEL)
    read_pin(ICC/"cc03/reference.py",REFERENCE)
    model=ModuleType("tria_k2_local_exact_b306");model.__file__=str(ICC/"lc01/model.py")
    exec(compile(kernel,model.__file__,"exec"),model.__dict__)
    OUT.mkdir(exist_ok=False)
    start=time.monotonic();peak=0;counts={"learning_rows":0,"observer_rows":0,"updates":0}
    def check():
        nonlocal peak
        peak=max(peak,P.peak(P.current()))
        need(peak<=RSS and time.monotonic()-start<SECONDS-5,"resource cap")
    def pinned_part(theta):
        return b"".join(theta[k].astype("<f8",copy=False).tobytes() if k!="M" else theta[k][:,:4].astype("<f8",copy=False).tobytes() for k in model.shapes("B"))
    def learn(p):
        # K2-only package, no seed/K1 labels/panels/feedback.
        need(set(p)=={"anchor","X","y","rows"} and p["rows"]==list(range(256,512)),"package")
        need((p["X"][:,4:6]==0).all() and (p["X"][:,6:8].sum(axis=1)==1).all(),"K2 operator identity")
        theta=model.decode_checkpoint("B",p["anchor"]);fixed=pinned_part(theta)
        m=np.zeros((32,2),np.float64);v=m.copy();b1=b2=1.;states=[p["anchor"]];trace=[];losses=[]
        for step in range(1,STEPS+1):
            check()
            loss,g=model.loss_gradient("B",theta,p["X"],p["y"]);counts["learning_rows"]+=256
            local=g["M"][:,4:6].copy()
            m=.9*m+(1.-.9)*local;v=.999*v+(1.-.999)*(local*local);b1*=.9;b2*=.999
            delta=.01*(m/(1.-b1))/(np.sqrt(v/(1.-b2))+1e-8)
            theta["M"][:,4:6]=theta["M"][:,4:6]-delta
            raw=model.checkpoint_bytes("B",theta)
            need(pinned_part(theta)==fixed and np.isfinite(delta).all(),"frozen block changed")
            states.append(raw);trace.append(np.stack((local,m,v)));losses.append(loss);counts["updates"]+=1
        return states,np.asarray(trace,dtype="<f8"),np.asarray(losses,dtype="<f8")
    def score(states,anchor):
        X,y=anchor["X"],anchor["y"];need((X[:256,6:8]==0).all(),"K1 operator identity")
        panels=[];rows=[];base=None;first=None;loss_step=None;last16=0
        for step,raw in enumerate(states):
            check()
            theta=model.decode_checkpoint("B",raw);z,u=model.forward("B",theta,X);counts["observer_rows"]+=512
            panel=np.column_stack((z,u)).astype("<f8",copy=False);marg=margin(panel,y)
            if step==0:
                archive=np.vstack((anchor["k1_archive"],anchor["k2_archive"]))
                need(np.max(abs(marg-margin(archive,y)))<=1e-9 and np.max(abs(panel[:,2:]-archive[:,2:]))<=1e-9 and all(predicate(x,g)==predicate(z,g) for g in GAMMAS for x,z in zip(marg,margin(archive,y))),"W500 archive consistency")
                base=panel[:256].tobytes()
            k1=[all(predicate(x,g)=="T" for x in marg[:256]) for g in GAMMAS]
            k2=[all(predicate(x,g)=="T" for x in marg[256:]) for g in GAMMAS]
            if not all(k1) and loss_step is None:loss_step=step
            if all(k2) and first is None:first=step
            last16=last16+1 if all(k1) and all(k2) else 0
            rows.append({"step":step,"sha256":digest(raw),"k1_correct":int(np.sum(marg[:256]>0)),"k2_correct":int(np.sum(marg[256:]>0)),"k1_min":float(min(marg[:256])),"k2_min":float(min(marg[256:])),"k1_robust":all(k1),"k2_robust":all(k2),"k1_panel_byte_equal":panel[:256].tobytes()==base,"nonzero_update":step>0 and raw!=states[step-1]})
            panels.append(panel)
        result={"seed":anchor["seed"],"first_k2_robust":first,"first_k1_nonrobust":loss_step,"all_k1_panel_byte_equal":all(r["k1_panel_byte_equal"] for r in rows),"late_joint_states":last16,"last16_updates_nonzero":all(r["nonzero_update"] for r in rows[-16:]),"start":rows[0],"end":rows[-1],"verdict":"PASS_SCOPED" if loss_step is None and last16>=17 and all(r["nonzero_update"] for r in rows[-16:]) else "FAIL_SCOPED"}
        return result,rows,np.asarray(panels,dtype="<f8")
    try:
        anchors,proof=custody(ICC);write("custody.json",wire(proof));write("runtime.json",wire(rt))
        scope={"question":"Can full K2 acquisition occur with existing operator-local plasticity and exact K1 preservation?","model":"B306","trainable":"M[:,4:6] only, 64/306","frozen":242,"steps":STEPS,"seeds":[227,349],"optimizer":"fresh local Adam, lr .01, betas .9/.999, epsilon1e-8, repeated multiplication bias correction","K1_feedback":False,"test":False,"LP":0,"primary":"K1 robust at every state; K2 and K1 robust in final 17 states, last 16 nonzero updates; both anchors required","resource":{"seconds":SECONDS,"rss_sampled":RSS,"artifact":LIMIT},"attempts":1,"retry":0}
        write("scope.json",wire(scope));release={}
        for key in ("A","B"):
            p=package_for(anchors[key]);states,trace,losses=learn(p)
            release[key]={"states":write(key+"_states.bin",b"".join(states)),"gradient_m_v":write(key+"_gradient_m_v.bin",trace.tobytes()),"loss":write(key+"_loss.bin",losses.tobytes()),"start":digest(states[0]),"end":digest(states[-1])}
        write("learner_release.json",wire(release))
        results={}
        for key in ("A","B"):
            raw=read_pin(OUT/(key+"_states.bin"),release[key]["states"]);need(len(raw)==(STEPS+1)*2448,"states size")
            states=[raw[i:i+2448] for i in range(0,len(raw),2448)]
            result,rows,panels=score(states,anchors[key]);write(key+"_panels.bin",panels.tobytes());write(key+"_scores.json",wire(rows));results[key]=result
        check()
        need(counts=={"learning_rows":256000,"observer_rows":513024,"updates":1000},"exact budget")
        terminal={"status":"COMPLETE_PENDING_DISTINCT","verdict":"PASS_SCOPED" if all(x["verdict"]=="PASS_SCOPED" for x in results.values()) else "FAIL_SCOPED","results":results,"counts":counts,"elapsed_s":time.monotonic()-start,"peak_rss_sampled":peak,"architecture_modified":False,"test":False,"LP":0,"assurance":"trusted procedural separation; self sampled RSS; no OS isolation","source_sha256":sys.argv[1]}
        write("terminal.json",wire(terminal));write("manifest.json",wire(inventory()));print(json.dumps(terminal),flush=True);return 0
    except BaseException as e:
        write("hold.json",wire({"status":"HOLD","reason":type(e).__name__+":"+str(e)[:1000],"counts":counts,"elapsed_s":time.monotonic()-start,"peak_rss_sampled":peak}));raise
if __name__=="__main__":raise SystemExit(main())
