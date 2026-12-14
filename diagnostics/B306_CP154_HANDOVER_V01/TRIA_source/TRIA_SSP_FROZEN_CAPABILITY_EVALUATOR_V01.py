"""CP153 exact frozen SSP evaluation, one-shot, no training or refitting."""
import os,sys,time,json,hashlib,ast,math,struct,shutil
from pathlib import Path
from itertools import product
from types import ModuleType
from fractions import Fraction
START=time.monotonic()
ROOT=Path(__file__).resolve().parent
ICC=Path(r"D:\WORK\RESEARCH\ICC")
OUT=ROOT/"diagnostics/SSP_FROZEN_CAPABILITY_EVALUATION_V01"
PLAN=ROOT/"TRIA_SSP_FROZEN_CAPABILITY_EVALUATION_PLAN_V01.json"
GRANT=ROOT/"TRIA_SSP_FROZEN_CAPABILITY_EVALUATION_GRANT_V01.json"
PLAN_SHA="4f861c6187abd7e4acda8f5dd7dc810b4977aab2cb7d40b27aa03edacf6ab010"
GAMMAS=(.04999,.05,.05001)
EPS=Fraction.from_float(1e-9)
CAP=16<<20
DEADLINE=START+115
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return Path(p).read_bytes()
def pin(p,h):
    b=read(p);req(sha(b)==h,"pin "+str(p));return b
def wire(v):return json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def inventory(root):
    return {p.relative_to(root).as_posix():{"bytes":p.stat().st_size,"sha256":sha(read(p))} for p in sorted(root.rglob("*")) if p.is_file()}
def put(p,b):
    req(sum(x.stat().st_size for x in OUT.rglob("*") if x.is_file())+len(b)<=CAP,"artifact cap")
    with p.open("xb") as f:
        req(f.write(b)==len(b),"short write");f.flush();os.fsync(f.fileno())
    req(read(p)==b,"readback")
def save(p,v):put(p,wire(v))
def extract(raw,names,namespace,filename):
    tree=ast.parse(raw,filename=filename)
    funcs=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    req({n.name for n in funcs}==set(names),"source helper set")
    exec(compile(ast.Module(body=funcs,type_ignores=[]),filename,"exec"),namespace)
def pred(v,g):
    d=Fraction.from_float(float(v))-Fraction.from_float(float(g))
    return "T" if d>EPS else "F" if d< -EPS else "U"
def conj(v):
    return "F" if "F" in v else "U" if "U" in v else "T"
def aggregate(v):
    return "FAIL_SCOPED" if "FAIL_SCOPED" in v else "UNRESOLVED" if "UNRESOLVED" in v else "PASS_SCOPED"
def main():
    req(len(sys.argv)==2,"exact admission digest")
    grant=json.loads(pin(GRANT,sys.argv[1]))
    req(grant["plan_sha256"]==PLAN_SHA and grant["source_sha256"]==sha(read(Path(__file__))) and grant["scope"]=={"test":True,"composition":True,"train":False,"updates":0,"LP":0,"rows":43520,"batches":14,"seconds":120,"attempts":1,"retry":0},"grant")
    plan=json.loads(pin(PLAN,PLAN_SHA));req(grant["models"]==plan["models"] and grant["historical_manifest_sha256"]==plan["historical"]["manifest_sha256"],"plan binding")
    req(Path.cwd().resolve()==ROOT and not OUT.exists() and shutil.disk_usage(ROOT).free>=CAP,"allocation")
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
    os.environ["PYTHONDONTWRITEBYTECODE"]="1"
    import numpy as np
    from threadpoolctl import threadpool_info
    from numpy._core import _multiarray_umath as ext
    req(sys.version.split()[0]=="3.12.10" and np.__version__=="2.4.4","runtime")
    pin(sys.executable,"4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a")
    pin(ext.__file__,"f4523c2dfe641a904605029ce4a5046388bd61b18afc0594d34018b5e6d848f8")
    for n,h in (("libscipy_openblas64_-63c857e738469261263c764a36be9436.dll","63c857e738469261263c764a36be9436ebdeaa272e340a828f42047a97131080"),("msvcp140-a4c2229bdc2a2a630acdc095b4d86008.dll","a4c2229bdc2a2a630acdc095b4d86008e5c3e3bc7773174354f3da4f5beb9cde")):pin(Path(np.__file__).parent.parent/"numpy.libs"/n,h)
    pools=threadpool_info();req(pools and all(x["num_threads"]==1 for x in pools),"BLAS threads")
    pin(ROOT/"TRIA_PPB_EXTERNAL_SUPERVISOR_V01.py","52fab465100281a1c61d5002633c80cd53b78e12f275f85a098335e53da26cc1")
    from TRIA_PPB_EXTERNAL_SUPERVISOR_V01 import peak,current
    peakrss=0
    def check():
        nonlocal peakrss
        peakrss=max(peakrss,peak(current()));req(peakrss<=1<<30 and time.monotonic()<DEADLINE,"resource envelope")
    source={n:pin(ICC/n,h) for n,h in plan["source"].items()}
    model=ModuleType("ssp_frozen_b306");exec(compile(source["lc01/model.py"],"lc01/model.py","exec"),model.__dict__)
    ns=dict(globals());extract(source["CCC_A001_RUNNER_V02.py"],("keys","roles","sigmoid","sign","weightrows","routecheck","score_atomic","composition","comp_gate"),ns,"CCC_A001_RUNNER_V02.py")
    soft={"require":req};extract(source["lc01/cp01.py"],("soft_forward",),soft,"lc01/cp01.py")
    keys,roles,sigmoid=ns["keys"],ns["roles"],ns["sigmoid"]
    hist=plan["historical"];H=Path(hist["root"])
    hm=json.loads(pin(H/"manifest.json",hist["manifest_sha256"]))
    c=json.loads(pin(H/"commitment.json",hist["commitment_sha256"]))
    req(c["rows"]==[512,256] and c["roster_sha256"]==hist["roster_sha256"] and c["test_features_sha256"]==hist["test_features_sha256"],"roster identity")
    req(all(hm[k]==v for k,v in hist["pins"].items()),"historical members")
    def historical(n):
        item=hm[n];b=pin(H/n,item["sha256"]);req(len(b)==item["bytes"],"historical length "+n);return b
    xt=historical("test_release.bin");req(sha(xt)==hist["test_features_sha256"],"test features")
    xtrain=b"".join(historical("train/k%d-x.bin"%g) for g in (0,1))
    req(all(hm[k]==v for k,v in c["train"].items()),"train binding")
    req(len(xt)==256*128 and len(xtrain)==512*128,"roster bytes")
    testset={xt[i:i+128] for i in range(0,len(xt),128)};trainset={xtrain[i:i+128] for i in range(0,len(xtrain),128)}
    req(len(testset)==256 and len(trainset)==512 and not testset&trainset,"disjoint features")
    Xt=np.frombuffer(xt,dtype="<f8").reshape(256,16);model.validate_x(Xt)
    req(np.array_equal(np.bincount(Xt[:,4:8].argmax(1),minlength=4),[64]*4),"test quotas")
    ssproot=ROOT/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"
    sm=json.loads(pin(ssproot/"manifest.json",plan["ssp_manifest_sha256"]))
    pin(ssproot/"terminal.json",plan["ssp_terminal_sha256"])
    for k,v in sm.items():req(len(pin(ssproot/k,v["sha256"]))==v["bytes"],"SSP member")
    rawmodels={k:pin(ROOT/v["path"],v["sha256"]) for k,v in plan["models"].items()}
    req(all(len(b)==2448 for b in rawmodels.values()),"weights size")
    OUT.mkdir(exist_ok=False)
    save(OUT/"sealed_scope.json",{"grant_sha256":sys.argv[1],"plan_sha256":PLAN_SHA,"source_sha256":grant["source_sha256"],"models":plan["models"],"roster_sha256":hist["roster_sha256"],"test_features_sha256":sha(xt),"train_disjoint":True,"gammas":GAMMAS,"guard":1e-9,"composition_sign_only":True,"pools":pools,"scope":grant["scope"]})
    counts={"rows":0,"batches":0,"updates":0,"LP":0};journal=[]
    def forward(key,kind,theta,X,interface):
        check();req(counts["rows"]+len(X)<=43520 and counts["batches"]<14,"forward cap")
        entry={"key":key,"kind":kind,"rows":len(X),"input_sha256":sha(X.astype("<f8").tobytes()),"sequence":counts["batches"]+1}
        save(OUT/("batch_%02d_reserve.json"%entry["sequence"]),entry)
        counts["rows"]+=len(X);counts["batches"]+=1
        z,u=model.forward("B",theta,X) if interface=="H" else soft["soft_forward"](np,model,"B",theta,X)
        req(np.isfinite(z).all() and np.isfinite(u).all(),"finite")
        journal.append(entry);return z,u
    try:
        # No roster labels or oracle tables read until both prediction sets are sealed.
        for key,raw in rawmodels.items():
            p=OUT/key;p.mkdir();theta=model.decode_checkpoint("B",raw)
            for v in theta.values():v.flags.writeable=False
            z,u=forward(key,"TEST",theta,Xt,"H");put(p/"test.bin",np.column_stack((z,u)).astype("<f8").tobytes())
            for interface in ("H","S"):
                prev={}
                for t in (1,2,3):
                    ks=keys(t,range(4));req(len(ks)=={1:512,2:2048,3:8192}[t],"composition quota")
                    X=np.zeros((len(ks),16),dtype=np.float64)
                    for ix,(r,e,x,q) in enumerate(ks):
                        X[ix,:4]=x if t==1 else prev[r,e,x,q[:-1]]
                        i,j=roles(r,e,t);X[ix,4+q[-1]]=X[ix,8+i]=X[ix,12+j]=1.
                    z,u=forward(key,interface+str(t),theta,X,interface)
                    post=X[:,:4].copy()
                    for ix,(r,e,x,q) in enumerate(ks):post[ix,r]=float(z[ix,1]>z[ix,0]) if interface=="H" else sigmoid(float(z[ix,1])-float(z[ix,0]))
                    put(p/f"composition-W1000-{interface}-d{t}.bin",np.column_stack((X[:,:4],post,z,u)).astype("<f8").tobytes())
                    prev={k:tuple(post[ix]) for ix,k in enumerate(ks)}
            req(model.checkpoint_bytes("B",theta)==raw,"weight mutation")
        req(counts=={"rows":43520,"batches":14,"updates":0,"LP":0},"exact quota")
        seal=inventory(OUT);save(OUT/"prediction_release.json",{"members":seal,"counts":counts,"journal":journal,"weights":{k:sha(v) for k,v in rawmodels.items()}})
        for name,v in seal.items():req(len(pin(OUT/name,v["sha256"]))==v["bytes"],"prediction seal")
        # Custodian/scorer only after seal; reproduce original committed roster and label mapping.
        draw=json.loads(historical("private/draw.json"));roster=json.loads(historical("private/roster.json"))
        req(sha(read(H/"private/roster.json"))==hist["roster_sha256"],"roster")
        rec=[(tuple(k),part,bytes.fromhex(x),y) for k,part,x,y in roster]
        train=[r for r in rec if r[1]=="TRAIN"];test=[r for r in rec if r[1]=="TEST"]
        req(len(rec)==768 and len({r[0] for r in rec})==768 and len(train)==512 and len(test)==256,"roster rows")
        req(b"".join(r[2] for r in train)==xtrain and b"".join(r[2] for r in test)==xt,"roster feature order")
        tables=draw["tables"]
        for key,part,blob,y in rec:
            q,i,j,*bits=key
            expected=np.zeros(16,dtype="<f8");expected[:4]=bits;expected[4+q]=expected[8+i-1]=expected[12+j-1]=1
            req(expected.tobytes()==blob and y==int(tables[q][2*bits[i-1]+bits[j-1]]),"roster key and label")
        for g in (0,1):req(bytes(r[3] for r in train if r[0][0]//2==g)==historical("train/k%d-y.bin"%g),"train label pin")
        results={}
        def atomic_detail(blob,records,w):
            _,rows=ns["score_atomic"](blob,records,w);detail=[]
            for q in range(4):
                rr=[(k,r) for k,r in rows.items() if k[0]==q]
                m=[(2*r["target"]-1)*(r["v"][1]-r["v"][0]) for k,r in rr]
                routes=[min((2*k[i]-1)*(r["v"][2]-.5),(2*k[j]-1)*(r["v"][3]-.5)) for k,r in rr for i,j in [(k[1]+2,k[2]+2)]]
                gates=[conj([pred(v,g) for v in m]) for g in GAMMAS]
                detail.append({"q":q,"n":len(rr),"correct":sum(v>0 for v in m),"ties":sum(v==0 for v in m),"route_correct":sum(v>0 for v in routes),"min_margin":min(m),"min_route":min(routes),"gates":gates})
            return detail,rows
        def atomic_verdict(d):
            if any(x["correct"]!=x["n"] or x["route_correct"]!=x["n"] or x["gates"]==["F"]*3 for x in d):return "FAIL_SCOPED"
            return "PASS_SCOPED" if all(x["gates"]==["T"]*3 for x in d) else "UNRESOLVED"
        def comp_verdict(c,interface):
            sub={k:v for k,v in c.items() if k.startswith(interface+"/")}
            valid,cov=ns["comp_gate"](sub)
            return "FAIL_SCOPED" if not valid else "PASS_SCOPED" if cov else "UNRESOLVED"
        for key,raw in rawmodels.items():
            check();seed=plan["models"][key]["seed"];p=OUT/key;w=ns["weightrows"](raw)
            test_detail,testrows=atomic_detail(read(p/"test.bin"),test,w)
            tr=pin(ssproot/(key+"_panel.bin"),sm[key+"_panel.bin"]["sha256"])
            train_detail,trainrows=atomic_detail(tr,train,w)
            req(all(x["correct"]==128 for x in train_detail),"sealed train status")
            atomic={**trainrows,**testrows};req(len(atomic)==768,"atomic key union")
            comp=ns["composition"](p,1000,raw,tables,atomic,DEADLINE)
            # Historical W500 comparison without another forward.
            oldraw=historical(f"{seed}/S/states.bin")[500*2448:501*2448]
            oldtrain=historical(f"{seed}/S/atomic_train.bin")[500*16384:501*16384]
            oldtest=historical(f"{seed}/S/atomic_test.bin")[8192:16384]
            oldw=ns["weightrows"](oldraw)
            bd,br=atomic_detail(oldtest,test,oldw);_,bt=atomic_detail(oldtrain,train,oldw)
            for interface in ("H","S"):
                for t in (1,2,3):historical(f"{seed}/S/composition-W500-{interface}-d{t}.bin")
            basecomp=ns["composition"](H/f"{seed}/S",500,oldraw,tables,{**bt,**br},DEADLINE)
            oldcomparison={"baseline_test_K1":bd[:2],"current_test_K1":test_detail[:2],"baseline_test_K1_verdict":atomic_verdict(bd[:2]),"current_test_K1_verdict":atomic_verdict(test_detail[:2]),"baseline_composition_K1":basecomp,"current_composition_K1":{k:{"K1":v["K1"]} for k,v in comp.items()}}
            gv=atomic_verdict(test_detail);hv=comp_verdict(comp,"H");sv=comp_verdict(comp,"S")
            results[key]={"seed":seed,"test":test_detail,"generalization":gv,"hard_composition":hv,"soft_composition":sv,"composition":comp,"old_comparison":oldcomparison,"verdict":aggregate([gv,hv,sv])}
            save(p/"scores.json",results[key])
            req(pin(ROOT/plan["models"][key]["path"],plan["models"][key]["sha256"])==raw,"post-eval weights")
        check()
        terminal={"status":"COMPLETE_PENDING_DISTINCT","verdict":aggregate([v["verdict"] for v in results.values()]),"results":results,"counts":counts,"elapsed_s":time.monotonic()-START,"peak_rss_sampled":peakrss,"prediction_release_sha256":sha(read(OUT/"prediction_release.json")),"weight_hashes":{k:sha(v) for k,v in rawmodels.items()},"assurance":"trusted procedural evaluator/scorer separation; sampled RSS/deadline; no OS isolation","source_sha256":grant["source_sha256"]}
        save(OUT/"terminal.json",terminal);save(OUT/"manifest.json",inventory(OUT))
        req(time.monotonic()-START<=120,"terminal deadline")
        print(json.dumps({"status":terminal["status"],"verdict":terminal["verdict"],"counts":counts}),flush=True)
    except BaseException as e:
        save(OUT/"hold.json",{"status":"HOLD","reason":type(e).__name__+":"+str(e)[:1000],"counts":counts,"elapsed_s":time.monotonic()-START});raise
if __name__=="__main__":main()
