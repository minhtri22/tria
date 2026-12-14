"""SSP finite residual fit: existing dormant ReLU features, 0/1/2 shared V entries.
No new cells, no slope edits, no gradient trajectory, no FCP03 repeat.
"""
import os,sys,json,hashlib,time
from pathlib import Path
from types import ModuleType
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from TRIA_FCP02_ASSAY_V01 import custody
from TRIA_PPB_EXTERNAL_SUPERVISOR_V01 import peak,current
ROOT=Path(__file__).resolve().parent
SRC=ROOT/"diagnostics/K2_OPERATOR_LOCAL_ACQUISITION_V01"
OUT=ROOT/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"
ICC=Path(r"D:\WORK\RESEARCH\ICC")
CAP=512.; TARGET=.06; TIME=120.; RSS=1<<30
def need(ok,why):
    if not ok:raise RuntimeError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes();need(sha(b)==h,"pin "+str(p));return b
def put(p,b):
    with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
    need(p.read_bytes()==b,"write readback")
def wire(x):return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def one(a,b,original):
    lo=-CAP;hi=CAP
    positive=a>0;negative=a<0;zero=~(positive|negative)
    if np.any(b[zero]>0):return None
    if positive.any():lo=max(lo,float(np.max(b[positive]/a[positive])))
    if negative.any():hi=min(hi,float(np.min(b[negative]/a[negative])))
    if lo>hi:return None
    # interior where possible; closest coefficient to old one
    v=float(np.clip(original,lo,hi))
    if np.min(a*v-b)<-1e-10:return None
    return v
def two(a,b,rhs):
    # Convex polygon clipping in 2D, no external LP call.
    poly=[(-CAP,-CAP),(CAP,-CAP),(CAP,CAP),(-CAP,CAP)]
    for x,y,r in zip(a,b,rhs):
        nextp=[]
        if not poly:return None
        prev=poly[-1];fp=x*prev[0]+y*prev[1]-r
        for curr in poly:
            fc=x*curr[0]+y*curr[1]-r
            if (fc>=0)!=(fp>=0):
                t=fp/(fp-fc);nextp.append((prev[0]+t*(curr[0]-prev[0]),prev[1]+t*(curr[1]-prev[1])))
            if fc>=0:nextp.append(curr)
            prev,fp=curr,fc
        poly=nextp
    if not poly:return None
    v=np.mean(np.array(poly),axis=0)
    if np.min(a*v[0]+b*v[1]-rhs)<-1e-9:return None
    return [float(v[0]),float(v[1])]
def main():
    pin(Path(__file__),sys.argv[1]);need(Path.cwd().resolve()==ROOT,"cwd")
    old=json.loads(pin(ROOT/"TRIA_FCP02_SCIENTIFIC_EXECUTION_ADMISSION_V01.json","e0e1d308ef5a724e90646be11e4f2495f8a73002b8d7376c72d4c791671cb3c8"))
    from TRIA_FCP01_PRACTICAL_RUNNER_V03 import runtime
    runtime(old)
    sources=json.loads(pin(ROOT/"TRIA_FCP02_MINIMAL_SOURCE_MANIFEST_V01.json","1d7f9d13bfbbc705e02cb46ffb1aa42c468e42f7373d7aa5ea9c77cb6e7be7ae"))
    for name,h in sources["active_source"].items():pin(ROOT/name,h)
    prior=json.loads(pin(SRC/"manifest.json","39078e0a73fc366fcd052588a58ed770d9ecc40750f76a00f5d4009eeaaa4403"))
    for name,v in prior.items():need(len(pin(SRC/name,v["sha256"]))==v["bytes"],"prior length")
    pin(ROOT/"diagnostics/SSP_RESIDUAL_DIAGNOSTIC_V01.json","e880672524797c49c6708aa2e4b7072cb1b03faf83365a61d861a4c0e5402d32")
    kernel=pin(ICC/"lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5")
    model=ModuleType("ssp_exact_b306");exec(compile(kernel,str(ICC/"lc01/model.py"),"exec"),model.__dict__)
    start=time.monotonic();peakrss=0
    def check():
        nonlocal peakrss
        peakrss=max(peakrss,peak(current()));need(peakrss<=RSS and time.monotonic()-start<TIME-5,"resource limit")
    def learn(raw,X,y,base):
        # Only K2 data and sealed K2 predictions; no K1 data, labels or feedback.
        theta=model.decode_checkpoint("B",raw)
        M,b,V=theta["M"],theta["b"],theta["V"]
        q=X[:,4:8].argmax(1);s=2*y.astype(float)-1
        logits=base[:,1]-base[:,0];marg=s*logits
        bad=[int(qi) for qi in sorted(set(q)) if np.min(marg[q==qi])<=.050010001]
        need(len(bad)==1,"exactly one residual operator")
        qi=bad[0];ix=q==qi;U=base[ix,2:];Y=s[ix];rhs=TARGET-marg[ix]
        f=np.column_stack((base[:,2:],X[:,4:8]))
        pre=f@M.T+b
        cube=np.maximum(M[:,0],0)+np.maximum(M[:,1],0)+b+np.max(M[:,2:4],axis=1)
        # Existing neuron dormant for K1 over whole operand cube and for all observed K2 rows.
        eligible=np.where((cube< -1e-8)&(pre.max(axis=0)< -1e-8))[0]
        features=[]
        # Thresholds derived from routed operand projections, using four observed input groups;
        # no target truth table or hardcoded implication detector.
        xx=X[ix];rows=np.arange(len(xx));ii=xx[:,8:12].argmax(1);jj=xx[:,12:16].argmax(1)
        group=2*xx[rows,ii].astype(int)+xx[rows,jj].astype(int)
        for n in eligible:
            a=U@M[n,:2]+b[n]
            bounds=sorted(set(float(v) for g in sorted(set(group)) for v in (a[group==g].min(),a[group==g].max())))
            span=max(bounds[-1]-bounds[0],.01)
            thresholds=[bounds[0]-.5*span]+[(x+y)/2 for x,y in zip(bounds,bounds[1:]) if y>x]+[bounds[-1]]
            for th in thresholds:
                h=np.maximum(a-th,0.)
                if not np.any(h>0):continue
                features.append({"unit":int(n),"offset":float(-th),"a":Y*h,"orig":float(V[1,n]-V[0,n]),"threshold":float(th)})
        pairs=[(i,j) for i in range(len(features)) for j in range(i+1,len(features)) if features[i]["unit"]!=features[j]["unit"]]
        counts={"zero":0,"one":0,"two":0};selected=None
        def good(ids,c):
            return bool(np.min(sum((features[i]["a"]*v for i,v in zip(ids,c)),np.zeros_like(rhs))-rhs)>=-1e-9)
        # Within the fixed candidate family, exhaust fewer shared coefficients first.
        for i,f in enumerate(features):
            counts["zero"]+=1
            if good([i],[f["orig"]]):selected=([i],[f["orig"]],[]);break
        if selected is None:
            for i,j in pairs:
                check();counts["zero"]+=1;c=[features[i]["orig"],features[j]["orig"]]
                if good([i,j],c):selected=([i,j],c,[]);break
        if selected is None:
            for i,f in enumerate(features):
                counts["one"]+=1;c=one(f["a"],rhs,f["orig"])
                if c is not None and good([i],[c]):selected=([i],[c],[0]);break
        if selected is None:
            for i,j in pairs:
                check()
                for first,second in ((i,j),(j,i)):
                    counts["one"]+=1;f,g=features[first],features[second]
                    c=one(f["a"],rhs-g["a"]*g["orig"],f["orig"])
                    if c is not None and good([first,second],[c,g["orig"]]):
                        selected=([first,second],[c,g["orig"]],[0]);break
                if selected is not None:break
        if selected is None:
            for i,j in pairs:
                check();counts["two"]+=1
                c=two(features[i]["a"],features[j]["a"],rhs)
                if c is not None and good([i,j],c):selected=([i,j],c,[0,1]);break
        report={"eligible_units":eligible.tolist(),"feature_count":len(features),"pair_count":len(pairs),"tested":counts,"candidate_family":[{k:v for k,v in f.items() if k!="a"} for f in features],"target_margin":TARGET,"coefficient_bound":CAP,"residual_operator":qi,"selection":None}
        if selected is None:return raw,report
        ids,coeff,mutable=selected;edits=[]
        for pos,(i,c) in enumerate(zip(ids,coeff)):
            f=features[i];n=f["unit"];col=2+qi
            old_offset=float(M[n,col]);old_v1=float(V[1,n])
            M[n,col]=f["offset"]
            if pos in mutable:V[1,n]=V[0,n]+c
            edits.append({"unit":n,"M_column":col,"offset_before":old_offset,"offset_after":float(M[n,col]),"V1_before":old_v1,"V1_after":float(V[1,n]),"coefficient":c,"shared_changed":float(V[1,n])!=old_v1})
        report["selection"]=edits
        return model.checkpoint_bytes("B",theta),report
    anchors,_=custody(ICC);OUT.mkdir(exist_ok=False)
    # Save selector results before any new K1 observation.
    releases={};counts={"model_rows":0,"gradient_updates":0,"solver_calls":0};reports={}
    for key,anchor in anchors.items():
        check()
        raw=(SRC/(key+"_states.bin")).read_bytes()[-2448:]
        base=np.frombuffer((SRC/(key+"_panels.bin")).read_bytes(),dtype="<f8").reshape(501,512,4)[-1].copy()
        new,report=learn(raw,anchor["X"][256:].copy(),anchor["y"][256:].copy(),base[256:].copy())
        put(OUT/(key+"_state.bin"),new);put(OUT/(key+"_fit.json"),wire(report))
        releases[key]={"before":sha(raw),"after":sha(new),"fit":sha(wire(report))}
        reports[key]=report
    put(OUT/"release.json",wire(releases))
    results={}
    for key,anchor in anchors.items():
        check()
        raw=(SRC/(key+"_states.bin")).read_bytes()[-2448:]
        base=np.frombuffer((SRC/(key+"_panels.bin")).read_bytes(),dtype="<f8").reshape(501,512,4)[-1].copy()
        new=pin(OUT/(key+"_state.bin"),releases[key]["after"])
        oldt=model.decode_checkpoint("B",raw);newt=model.decode_checkpoint("B",new)
        changed={k:np.argwhere(oldt[k].view("<u8")!=newt[k].view("<u8")).tolist() for k in oldt}
        edits=reports[key]["selection"] or [];units={e["unit"] for e in edits}
        need(all(not changed[k] for k in ("R","b","d")) and all(c==2+reports[key]["residual_operator"] and n in units for n,c in changed["M"]) and all(c==1 and n in units for c,n in changed["V"]),"changed outside selected mask")
        z,u=model.forward("B",newt,anchor["X"]);counts["model_rows"]+=512
        panel=np.column_stack((z,u)).astype("<f8");put(OUT/(key+"_panel.bin"),panel.tobytes())
        q=anchor["X"][:,4:8].argmax(1);m=(2*anchor["y"].astype(float)-1)*(panel[:,1]-panel[:,0])
        k1eq=panel[:256].tobytes()==base[:256].tobytes();q3eq=panel[q==3].tobytes()==base[q==3].tobytes()
        robust=bool(np.all(m>.050010001))
        rows=[{"q":i,"correct":int(np.sum(m[q==i]>0)),"n":int(np.sum(q==i)),"min_margin":float(m[q==i].min())} for i in range(4)]
        results[key]={"seed":anchor["seed"],"verdict":"PASS_SCOPED" if robust and k1eq and q3eq else "FAIL_SCOPED" if reports[key]["selection"] is not None else "NO_WITNESS_IN_FAMILY","k1_exact":k1eq,"q3_exact":q3eq,"shared_changed":len(changed["V"]),"local_changed":len(changed["M"]),"changed":changed,"rows":rows,"selection":reports[key]["selection"],"tested":reports[key]["tested"],"eligible_units":reports[key]["eligible_units"],"feature_count":reports[key]["feature_count"],"pair_count":reports[key]["pair_count"],"min_margin":float(m.min())}
    check()
    terminal={"status":"COMPLETE_PENDING_DISTINCT","results":results,"joint":all(r["verdict"]=="PASS_SCOPED" for r in results.values()),"counts":counts,"elapsed":time.monotonic()-start,"peak_rss_sampled":peakrss,"source":sys.argv[1],"scope":"same sealed K2 training roster; finite feature family <=2 dormant units; no generalization or global minimality; no gradient trajectory or new architecture"}
    put(OUT/"terminal.json",wire(terminal));manifest={p.name:{"bytes":p.stat().st_size,"sha256":sha(p.read_bytes())} for p in sorted(OUT.iterdir())};put(OUT/"manifest.json",wire(manifest));print(json.dumps(terminal))
if __name__=="__main__":main()
