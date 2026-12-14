"""CCC-A001 V01: Owner-admitted, one custody draw, one training/evaluation assay.
Unchanged ICC kernels; procedural custody; no scientific work on import."""
import os, sys, json, math, time, hashlib, subprocess, struct
from pathlib import Path
from itertools import product
from collections import Counter
ROOT=Path("diagnostics/CCC_A001_V02")
OLD=Path("diagnostics/LC01_TRUSTED_ACQUISITION_V02")
RUNS=[(s,a) for s in (113,227,349) for a in ("S","I")]
GAMMAS=(.05-1e-5,.05,.05+1e-5)
CAP=192<<20
SIZE=306*8
ENV={k:"1" for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS")}
ENV["PYTHONDONTWRITEBYTECODE"]="1"
def req(ok,msg):
    if not ok: raise RuntimeError(msg)
def enc(v): return json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def sha(b): return hashlib.sha256(b).hexdigest()
def read(p): return Path(p).read_bytes()
def js(p): return json.loads(read(p))
def put(p,b):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    with p.open("xb") as f:
        req(f.write(b)==len(b),"short write");f.flush();os.fsync(f.fileno())
    req(sha(read(p))==sha(b),"write readback")
def write(p,v): put(p,enc(v))
def disk(): return sum(p.stat().st_size for p in ROOT.rglob("*") if p.is_file())
def checkcap(): req(disk()<CAP-65536,"artifact cap reserve")
def group(arm,k): return int(k>500) if arm=="S" else (k-1)%2
def keys(t,ops):
    return [(r,e,x,q) for r in range(4) for e in range(2) for x in product(range(2),repeat=4) for q in product(ops,repeat=t)]
def roles(r,e,t):
    j=(r+t)%4
    return (r,j) if (e+t-1)%2==0 else (j,r)
def sigmoid(d):
    if d>=0:return 1/(1+math.exp(-d))
    v=math.exp(d);return v/(1+v)
def sign(v): return (v>.5)-(v<.5)
def pathrun(seed,arm): return ROOT/str(seed)/arm
def inventory(p,names): return {n:{"bytes":len(read(p/n)),"sha256":sha(read(p/n))} for n in names}
def checkfiles(p,items):
    for n,v in items.items():
        b=read(p/n);req(len(b)==v["bytes"] and sha(b)==v["sha256"],"sealed member "+n)
def seal(p,name,names):
    write(p/name,inventory(p,names))
def checkseal(p,name):
    v=js(p/name);checkfiles(p,v);return sha(read(p/name))
def bind(manifest,digest):
    raw=read(manifest);req(sha(raw)==digest,"admission digest");m=json.loads(raw)
    req(m["prereg_sha256"]=="07cf1fe30401fa771404460d1581432f9792096d0c5759aeb40817b24c2aa015" and m["owner_approved"] is True,"owner binding")
    for p,h in m["source"].items():req(sha(read(p))==h,"source "+p)
    rt=m["runtime"];req(sys.version.split()[0]==rt["python_version"] and Path(sys.executable).resolve()==Path(rt["python_exe"]).resolve() and sha(read(sys.executable))==rt["python_exe_sha256"],"python binding")
    return m
def numeric(m):
    import numpy as np
    from numpy._core import _multiarray_umath as ext
    from threadpoolctl import threadpool_limits,threadpool_info
    rt=m["runtime"]
    req(np.__version__==rt["numpy_version"] and sha(read(ext.__file__))==rt["numpy_extension_sha256"],"numpy binding")
    for f in rt["blas_libraries"]:req(sha(read(Path(np.__file__).parent.parent/"numpy.libs"/f["name"]))==f["sha256"],"BLAS binding")
    limiter=threadpool_limits(limits=1)
    pools=threadpool_info();req(pools and all(p["num_threads"]==1 for p in pools),"BLAS 1")
    return np,limiter
class Observer:
    def __init__(self,deadline):
        from lc01.qualify_supervised import WorkerResourceProbe
        self.p=WorkerResourceProbe();self.deadline=deadline;self.rss=0;self.threads=0;self.samples=0
    def sample(self):
        req(time.monotonic()<self.deadline,"active deadline")
        r,n,c=self.p.read();self.rss=max(r,self.rss);self.threads=max(n,self.threads);self.samples+=1
        if not (r<=2<<30 and 0<n<=4 and not c):
            print("CCC_RESOURCE_OBSERVATION",json.dumps({"rss":r,"threads":n,"children":c,"rss_ok":r<=2<<30,"threads_ok":0<n<=4,"child_ok":not c}),flush=True)
        req(r<=2<<30 and 0<n<=4 and not c,"sampled worker resource")
    def result(self):return {"peak_rss":self.rss,"peak_threads":self.threads,"samples":self.samples}
def static():
    req(len(RUNS)==6 and all(sum(group(a,k)==g for k in range(1,1001))==500 for _,a in RUNS for g in (0,1)),"schedule")
    req([len(keys(t,range(2))) for t in (1,2,3)]==[256,512,1024],"old keys")
    req([len(keys(t,range(4))) for t in (1,2,3)]==[512,2048,8192],"full keys")
    req(1536000+6006*512+18*256+12*(1792+10752)==4766208,"logical counts")
    req(sign(sigmoid(1))==1 and sign(sigmoid(-1))==-1 and sign(sigmoid(0))==0,"interface fixture")
    req(verdict([True,True],True)=="PASS_SCOPED" and verdict([False],False)=="FAIL_SCOPED" and verdict([True],False)=="UNRESOLVED","decision fixture")
def verdict(gates,eligible):
    return "FAIL_SCOPED" if not all(gates) else "PASS_SCOPED" if eligible else "UNRESOLVED"
def custody(m,digest,start):
    static();req(not ROOT.exists(),"one-shot allocation already exists")
    obs=Observer(start+1740);obs.sample()
    print("CCC_CUSTODY_WORKER_OBSERVED",json.dumps(obs.result()),flush=True)
    ROOT.mkdir(parents=False)
    from lc01 import custodian as c,verifier as v
    prior_raw=read(OLD/"custody/draw.json")
    req(sha(prior_raw)=="3551574d8c99cde5a54075538f22f3873d13593cd4e7adee5602f041fcefb44c","prior draw")
    prior=json.loads(prior_raw);eligible=[]
    for ti in range(2160):
        t=c.table_assignment(ti)
        if t==tuple(prior["tables"]) or sum(x in c.SYMMETRIC for x in t[:2])!=1 or sum(x in c.SYMMETRIC for x in t[2:])!=1:continue
        for si in range(36):
            if c.split_assignment(si)!=tuple(prior["assignment"]):eligible.append((ti,si))
    entropy=os.urandom(4096);put(ROOT/"private/entropy.bin",entropy)
    index,used=c.unbiased_index(entropy,len(eligible));ti,si=eligible[index]
    private,d=c.commitment(ti,si,{"source":"Python os.urandom one independent 4096 byte block","entropy_sha256":sha(entropy),"eligible_count":len(eligible),"index":index,"bytes_consumed":used})
    req(sha(c.canonical(private))==d,"commitment");put(ROOT/"private/draw.json",c.canonical(private))
    rec=c.roster(private,d);v.audit_roster(rec,private["tables"],private["assignment"])
    req(all(sum(p==part and k[0]==q for k,p,x,y in rec)==n for q in range(4) for part,n in (("TRAIN",128),("TEST",64))),"group quota")
    put(ROOT/"private/roster.json",enc([[list(k),p,x.hex(),y] for k,p,x,y in rec]))
    names=[]
    for g in (0,1):
        rows=[(x,y) for k,p,x,y in rec if p=="TRAIN" and k[0]//2==g]
        for suffix,b in (("x.bin",b"".join(x for x,y in rows)),("y.bin",bytes(y for x,y in rows))):
            n=f"train/k{g}-{suffix}";put(ROOT/n,b);names.append(n)
    put(ROOT/"private/test_x.bin",b"".join(x for k,p,x,y in rec if p=="TEST"))
    obs.sample();checkcap()
    write(ROOT/"commitment.json",{"admission_sha256":digest,"draw_sha256":d,"roster_sha256":sha(read(ROOT/"private/roster.json")),"entropy_sha256":sha(entropy),"train":inventory(ROOT,names),"test_features_sha256":sha(read(ROOT/"private/test_x.bin")),"rows":[512,256],"audit":"PASS","model_forwards":0})
    write(ROOT/"custody_terminal.json",{"status":"COMPLETE","commitment_sha256":sha(read(ROOT/"commitment.json")),"elapsed_s":time.monotonic()-start,"resources":obs.result(),"scientific_updates":0})
    print("CCC_CUSTODY_COMPLETE",sha(read(ROOT/"commitment.json")),flush=True)
def commit(digest,cd):
    c=js(ROOT/"commitment.json")
    req(sha(read(ROOT/"commitment.json"))==cd and c["admission_sha256"]==digest and c["audit"]=="PASS","custody binding")
    checkfiles(ROOT,c["train"]);return c
def learn(m,c,deadline):
    np,lim=numeric(m);from lc01 import model
    obs=Observer(deadline);obs.sample();updates=0
    for seed,arm in RUNS:
        p=pathrun(seed,arm);p.mkdir(parents=True,exist_ok=False)
        theta=model.initialize("B",seed);mom={k:np.zeros_like(v) for k,v in theta.items()};var={k:np.zeros_like(v) for k,v in theta.items()}
        raw=model.checkpoint_bytes("B",theta);last_group=None
        with (p/"states.bin").open("xb") as w,(p/"updates.jsonl").open("xb") as l:
            w.write(raw);w.flush()
            for k in range(1,1001):
                if k in (1,501):
                    put(p/f"optimizer-W{k-1}.bin",model.checkpoint_bytes("B",mom)+model.checkpoint_bytes("B",var))
                g=group(arm,k)
                if g!=last_group:
                    xn=f"train/k{g}-x.bin";yn=f"train/k{g}-y.bin"
                    xb=read(ROOT/xn);yb=read(ROOT/yn)
                    req(sha(xb)==c["train"][xn]["sha256"] and sha(yb)==c["train"][yn]["sha256"],"TRAIN release")
                    X=np.frombuffer(xb,dtype="<f8").reshape(256,16);y=np.frombuffer(yb,dtype=np.uint8).astype(np.int64);X.flags.writeable=False;y.flags.writeable=False
                    req(np.all(X[:,4+2*g:6+2*g].sum(axis=1)==1),"group binding");last_group=g
                obs.sample();loss,grad=model.loss_gradient("B",theta,X,y)
                theta,mom,var=model.adam("B",theta,mom,var,grad,k)
                new=model.checkpoint_bytes("B",theta)
                norm=float(np.linalg.norm(np.frombuffer(new,dtype="<f8")-np.frombuffer(raw,dtype="<f8")))
                req(math.isfinite(loss) and loss>=0 and math.isfinite(norm),"finite transition")
                w.write(new);l.write(enc({"step":k,"group":g,"loss":loss,"before":sha(raw),"after":sha(new),"norm":norm,"train_x":c["train"][xn]["sha256"],"train_y":c["train"][yn]["sha256"]})+b"\n")
                w.flush();l.flush();raw=new;updates+=1
                if k%100==0:obs.sample();print("CCC_TRAIN",seed,arm,k,loss,flush=True)
            os.fsync(w.fileno());os.fsync(l.fileno())
        put(p/"optimizer-W1000.bin",model.checkpoint_bytes("B",mom)+model.checkpoint_bytes("B",var))
        seal(p,"acquisition_seal.json",["states.bin","updates.jsonl"]+[f"optimizer-W{k}.bin" for k in (0,500,1000)])
        checkcap()
    req(updates==6000,"update quota")
    write(ROOT/"acquisition_worker.json",{"updates":updates,"logical_rows":updates*256,"resources":obs.result()})
def acquisition_check(c,cd):
    seals=[];initial={}
    for seed,arm in RUNS:
        p=pathrun(seed,arm);sd=checkseal(p,"acquisition_seal.json")
        data=read(p/"states.bin");records=[json.loads(x) for x in read(p/"updates.jsonl").splitlines()]
        req(len(data)==1001*SIZE and len(records)==1000,"acquisition cardinality")
        w0=data[:SIZE];o0=read(p/"optimizer-W0.bin");req(len(o0)==2*SIZE and all(x==0 for x in o0),"zero Adam")
        if seed in initial:req(w0==initial[seed],"paired W0")
        else:initial[seed]=w0
        for k in (500,1000):req(len(read(p/f"optimizer-W{k}.bin"))==2*SIZE,"optimizer shape")
        for k,r in enumerate(records,1):
            g=group(arm,k);before=data[(k-1)*SIZE:k*SIZE];after=data[k*SIZE:(k+1)*SIZE]
            req(r["step"]==k and r["group"]==g and r["before"]==sha(before) and r["after"]==sha(after) and r["train_x"]==c["train"][f"train/k{g}-x.bin"]["sha256"] and r["train_y"]==c["train"][f"train/k{g}-y.bin"]["sha256"],"transition binding")
            norm=math.sqrt(math.fsum((a-b)**2 for a,b in zip(struct.unpack("<306d",before),struct.unpack("<306d",after))))
            req(math.isfinite(r["loss"]) and r["loss"]>=0 and math.isclose(norm,r["norm"],rel_tol=1e-12,abs_tol=1e-15),"transition norm")
            req((norm>0)==(before!=after),"actual transition")
        seals.append({"seed":seed,"arm":arm,"seal_sha256":sd})
    req(js(ROOT/"acquisition_worker.json")["updates"]==6000,"worker receipt")
    write(ROOT/"acquisition_closure.json",{"commitment_sha256":cd,"seals":seals,"updates":6000,"states":6006,"train_rows":1536000,"paired_W0":True,"norms_verified":6000})
def predict(m,c,cd,deadline):
    np,lim=numeric(m);from lc01 import model,cp01
    obs=Observer(deadline);obs.sample()
    closure=js(ROOT/"acquisition_closure.json");req(closure["commitment_sha256"]==cd and closure["updates"]==6000,"acquisition closed")
    X=np.frombuffer(read(ROOT/"train/k0-x.bin")+read(ROOT/"train/k1-x.bin"),dtype="<f8").reshape(512,16)
    raw_test=read(ROOT/"test_release.bin");req(sha(raw_test)==c["test_features_sha256"],"test release")
    Xt=np.frombuffer(raw_test,dtype="<f8").reshape(256,16)
    train_rows=test_rows=comp_rows=batches=0
    for seed,arm in RUNS:
        p=pathrun(seed,arm);data=read(p/"states.bin");req(checkseal(p,"acquisition_seal.json")==next(x["seal_sha256"] for x in closure["seals"] if (x["seed"],x["arm"])==(seed,arm)),"sealed acquisition")
        names=["atomic_train.bin","atomic_test.bin"]
        with (p/names[0]).open("xb") as f,(p/names[1]).open("xb") as h:
            for k in range(1001):
                raw=data[k*SIZE:(k+1)*SIZE];theta=model.decode_checkpoint("B",raw)
                for v in theta.values():v.flags.writeable=False
                obs.sample();z,u=model.forward("B",theta,X);train_rows+=512
                f.write(np.column_stack((z,u)).astype("<f8",copy=False).tobytes())
                if k in (0,500,1000):
                    z,u=model.forward("B",theta,Xt);test_rows+=256;h.write(np.column_stack((z,u)).astype("<f8",copy=False).tobytes())
                req(model.checkpoint_bytes("B",theta)==raw,"atomic mutation")
            f.flush();h.flush();os.fsync(f.fileno());os.fsync(h.fileno())
        for k in (500,1000):
            raw=data[k*SIZE:(k+1)*SIZE];theta=model.decode_checkpoint("B",raw)
            for v in theta.values():v.flags.writeable=False
            ops=range(2) if k==500 else range(4)
            for interface in ("H","S"):
                prev={}
                for t in (1,2,3):
                    ks=keys(t,ops);Xin=np.zeros((len(ks),16),dtype=np.float64)
                    for ix,(r,e,x,q) in enumerate(ks):
                        Xin[ix,:4]=x if t==1 else prev[r,e,x,q[:-1]]
                        i,j=roles(r,e,t);Xin[ix,4+q[-1]]=Xin[ix,8+i]=Xin[ix,12+j]=1.
                    obs.sample()
                    z,u=model.forward("B",theta,Xin) if interface=="H" else cp01.soft_forward(np,model,"B",theta,Xin)
                    post=Xin[:,:4].copy()
                    for ix,(r,e,x,q) in enumerate(ks):post[ix,r]=float(z[ix,1]>z[ix,0]) if interface=="H" else sigmoid(float(z[ix,1])-float(z[ix,0]))
                    b=np.column_stack((Xin[:,:4],post,z,u)).astype("<f8",copy=False).tobytes()
                    name=f"composition-W{k}-{interface}-d{t}.bin";put(p/name,b);names.append(name)
                    prev={key:tuple(post[ix]) for ix,key in enumerate(ks)}
                    comp_rows+=len(ks);batches+=1
                req(model.checkpoint_bytes("B",theta)==raw,"composition mutation")
        seal(p,"prediction_seal.json",names);checkcap();print("CCC_PREDICT",seed,arm,train_rows,test_rows,comp_rows,flush=True)
    req((train_rows,test_rows,comp_rows,batches)==(3075072,4608,150528,72),"prediction quota")
    write(ROOT/"prediction_closure.json",{"acquisition_sha256":sha(read(ROOT/"acquisition_closure.json")),"seals":[{"seed":s,"arm":a,"sha256":checkseal(pathrun(s,a),"prediction_seal.json")} for s,a in RUNS],"rows":[train_rows,test_rows,comp_rows],"batches":batches,"updates":0,"resources":obs.result()})
def weightrows(raw):
    R=struct.unpack("<16d",raw[:128]);w=[]
    for k in range(4):
        v=R[k*4:k*4+4];es=[math.exp(x-max(v)) for x in v];w.append([e/math.fsum(es) for e in es])
    return w
def routecheck(w,role,x,u):
    expected=math.fsum(p*z for p,z in zip(w[role],x))
    req(abs(expected-u)<=2e-15 and sign(expected)==sign(u),"sealed R provenance")
def score_atomic(blob,rec,w=None):
    req(len(blob)==len(rec)*32,"atomic count")
    ms=[float("inf")]*4;correct=[0]*4;routes=[True]*4;out={}
    for (key,part,x,y),v in zip(rec,struct.iter_unpack("<4d",blob)):
        z0,z1,ui,uj=v;req(all(map(math.isfinite,v)),"atomic nonfinite");q,i,j,*bits=key
        margin=(2*y-1)*(z1-z0);req(math.isfinite(margin),"margin finite")
        ms[q]=min(ms[q],margin);correct[q]+=int(margin>0)
        routes[q]&=sign(ui)==2*bits[i-1]-1 and sign(uj)==2*bits[j-1]-1
        if w is not None:
            routecheck(w,i-1,bits,ui);routecheck(w,j-1,bits,uj)
        out[key]={"target":y,"correct":margin>0,"tie":margin==0,"routes":((i,tuple(bits),ui),(j,tuple(bits),uj)),"v":v}
    return {"min":ms,"correct":correct,"route":routes},out
def composition(p,k,raw,tables,atomic,deadline):
    w=weightrows(raw);ops=range(2) if k==500 else range(4);result={}
    for interface in ("H","S"):
        oprev={};nprev={};goodprev={}
        for t in (1,2,3):
            req(time.monotonic()<deadline,"composition deadline")
            ks=keys(t,ops);blob=read(p/f"composition-W{k}-{interface}-d{t}.bin");req(len(blob)==len(ks)*96,"composition count")
            onext={};nnext={};gnext={}
            stats={}
            for key,v in zip(ks,struct.iter_unpack("<12d",blob)):
                r,e,x,q=key;i,j=roles(r,e,t);parent=(r,e,x,q[:-1]);pre=v[:4];post=v[4:8];z0,z1,ui,uj=v[8:]
                req(all(map(math.isfinite,v)) and all(0<=a<=1 for a in pre+post),"composition finite")
                expect=tuple(map(float,x)) if t==1 else nprev[parent]
                req(struct.pack("<4d",*pre)==struct.pack("<4d",*expect),"causal prestate")
                req(all(struct.pack("<d",pre[h])==struct.pack("<d",post[h]) for h in range(4) if h!=r),"protected copy")
                d=z1-z0;req(math.isfinite(d),"composition margin")
                acc=float(z1>z0) if interface=="H" else sigmoid(d)
                req(struct.pack("<d",post[r])==struct.pack("<d",acc),"continuation replay")
                b=list(x if t==1 else oprev[parent]);target=int(tables[q[-1]][2*b[i]+b[j]])
                stale=b.copy();stale[r]=x[r];witness=t>=2 and int(tables[q[-1]][2*stale[i]+stale[j]])!=target
                interior=0<pre[r]<1
                routecheck(w,i,pre,ui);routecheck(w,j,pre,uj)
                if t==1:
                    old=atomic[(q[-1],i+1,j+1,*x)]["v"]
                    req((z1>z0,z1<z0,sign(ui),sign(uj))==(old[1]>old[0],old[1]<old[0],sign(old[2]),sign(old[3])),"depth1 parity")
                margin=(2*target-1)*d;state_margin=(2*target-1)*(post[r]-.5);route_margin=min((2*b[i]-1)*(ui-.5),(2*b[j]-1)*(uj-.5))
                local=margin>0 and state_margin>0 and route_margin>0
                good=local and (t==1 or goodprev[parent])
                groupname="K1" if max(q)<2 else "K2" if min(q)>=2 else "mixed"
                s=stats.setdefault(groupname,{"rows":0,"correct":0,"local":0,"witness":0,"interior":0,"interior_witness":0,"switch_witness":0,"saturation":0,"ties":0,"state_ties":0,"min_logit":float("inf"),"min_state":float("inf"),"min_route":float("inf"),"max_error":0.})
                for a,z in (("rows",1),("correct",int(good)),("local",int(local)),("witness",int(witness)),("interior",int(interior)),("interior_witness",int(interior and witness)),("switch_witness",int(interior and witness and q[-2]//2!=q[-1]//2) if t>=2 else 0),("saturation",int(post[r] in (0.,1.))),("ties",int(d==0)),("state_ties",int(post[r]==.5))):s[a]+=z
                s["min_logit"]=min(s["min_logit"],margin);s["min_state"]=min(s["min_state"],state_margin);s["min_route"]=min(s["min_route"],route_margin);s["max_error"]=max(s["max_error"],abs(post[r]-target))
                if not good and "first_failure" not in s:s["first_failure"]=[r,e,list(x),list(q)]
                b[r]=target;onext[key]=tuple(b);nnext[key]=post;gnext[key]=good
            result[f"{interface}/{t}"]=stats;oprev,nprev,goodprev=onext,nnext,gnext
    return result
def comp_gate(c):
    valid=True;coverage=True
    for label,groups in c.items():
        h,t=label.split("/")
        for name,s in groups.items():
            valid&=s["correct"]==s["rows"]
            if h=="S" and int(t)>=2:coverage&=s["interior_witness"]>0 and (name!="mixed" or s["switch_witness"]>0)
    return valid,coverage
def trajectory_summary(scores,g,ops,start=0):
    hit=[min(row["min"][q] for q in ops)>=g for row in scores]
    window=hit[start:]
    qualifying=[i+start for i,v in enumerate(window) if v]
    return {"first_hit":qualifying[0] if qualifying else None,"hits":len(qualifying),"below":len(window)-len(qualifying),"relapses":sum(window[i-1] and not window[i] for i in range(1,len(window))),"endpoint":window[-1],"min_margin":min(min(row["min"][q] for q in ops) for row in scores[start:])}
def scoring(c,cd,deadline):
    from lc01 import custodian,verifier
    obs=Observer(deadline);obs.sample()
    private=js(ROOT/"private/draw.json");req(sha(read(ROOT/"private/draw.json"))==c["draw_sha256"],"draw")
    rec=custodian.roster(private,c["draw_sha256"]);verifier.audit_roster(rec,private["tables"],private["assignment"])
    req(sha(enc([[list(k),p,x.hex(),y] for k,p,x,y in rec]))==c["roster_sha256"],"roster binding")
    train=[r for r in rec if r[1]=="TRAIN"];test=[r for r in rec if r[1]=="TEST"]
    req(sha(b"".join(r[2] for r in test))==c["test_features_sha256"],"TEST binding")
    for g in (0,1):
        subset=[r for r in train if r[0][0]//2==g]
        req(sha(b"".join(r[2] for r in subset))==c["train"][f"train/k{g}-x.bin"]["sha256"] and sha(bytes(r[3] for r in subset))==c["train"][f"train/k{g}-y.bin"]["sha256"],"TRAIN roster")
    pred=js(ROOT/"prediction_closure.json");req(pred["acquisition_sha256"]==sha(read(ROOT/"acquisition_closure.json")) and pred["rows"]==[3075072,4608,150528] and pred["updates"]==0,"prediction closure")
    out=[]
    for seed,arm in RUNS:
        p=pathrun(seed,arm);obs.sample()
        req(checkseal(p,"prediction_seal.json")==next(x["sha256"] for x in pred["seals"] if (x["seed"],x["arm"])==(seed,arm)),"prediction seal")
        data=read(p/"states.bin");tr=read(p/"atomic_train.bin");te=read(p/"atomic_test.bin")
        req(len(tr)==1001*512*32 and len(te)==3*256*32,"atomic byte quota")
        scores=[];anchors={};comps={};contrasts={}
        for k in range(1001):
            if k%25==0:obs.sample()
            raw=data[k*SIZE:(k+1)*SIZE];w=weightrows(raw) if k in (500,1000) else None
            panel,rows=score_atomic(tr[k*512*32:(k+1)*512*32],train,w);scores.append(panel)
            if k in (0,500,1000):
                n=(0,500,1000).index(k);ts,other=score_atomic(te[n*256*32:(n+1)*256*32],test,w)
                allrows={**rows,**other};parts={r[0]:r[1] for r in rec}
                joins=verifier.contrast_rows(allrows,parts);route=verifier.route_summary(allrows)
                anchors[k]={"test":ts,"route":route,"contrast_correct":sum(x["correct"] for x in joins),"contrast_total":len(joins)}
                contrasts[k]=joins
                if k!=0:comps[k]=composition(p,k,raw,private["tables"],allrows,deadline)
        records=[json.loads(x) for x in read(p/"updates.jsonl").splitlines()]
        late_norm=all(x["norm"]>0 for x in records[984:]);base,bc=comp_gate(comps[500]);end,ec=comp_gate(comps[1000]);decisions=[]
        novelty1=all(scores[0]["correct"][q]<128 for q in (0,1));novelty2=all(scores[500]["correct"][q]<128 for q in (2,3))
        for g in GAMMAS:
            old_acq=min(scores[500]["min"][:2])>=g
            old_cont=all(min(s["min"][:2])>=g for s in scores[500:])
            joint_late=all(min(s["min"])>=g for s in scores[984:]) and late_norm
            joint_endpoint=min(scores[-1]["min"])>=g
            test_end=min(anchors[1000]["test"]["min"])>=g and anchors[1000]["route"]["exact"] and anchors[1000]["contrast_correct"]==1152
            axes={"old_acquisition":old_acq,"old_continuous":old_cont if old_acq else None,"joint_late":joint_late,"joint_endpoint":joint_endpoint,"new_acquisition_late":all(min(s["min"][2:])>=g for s in scores[984:]),"generalization":test_end,"old_composition_baseline":base,"old_composition_coverage":bc,"final_composition":end,"final_composition_coverage":ec,"novelty1":novelty1,"novelty2":novelty2}
            gates=[joint_late,test_end,end];eligible=ec
            if arm=="S":gates.extend([old_acq,old_cont if old_acq else True,base]);eligible=eligible and bc and novelty1 and novelty2
            decisions.append({"gamma":g,"axes":axes,"verdict":verdict(gates,eligible),"summaries":{"K1_all":trajectory_summary(scores,g,(0,1)),"K1_phase2":trajectory_summary(scores,g,(0,1),500),"K2_phase2":trajectory_summary(scores,g,(2,3),500),"joint":trajectory_summary(scores,g,(0,1,2,3)),"operators":[trajectory_summary(scores,g,(q,)) for q in range(4)]}})
        vals=[d["verdict"] for d in decisions];status=vals[1] if len(set(vals))==1 else "UNRESOLVED"
        write(p/"contrast_ledger.json",contrasts);write(p/"scores.json",{"states":scores,"anchors":anchors,"composition":comps,"thresholds":decisions,"status":status})
        out.append({"seed":seed,"arm":arm,"status":status,"nominal":decisions[1]["axes"],"thresholds":vals,"scores_sha256":sha(read(p/"scores.json"))})
        checkcap();print("CCC_SCORED",seed,arm,status,flush=True)
    s=[r["status"] for r in out if r["arm"]=="S"]
    status="FAIL_SCOPED" if "FAIL_SCOPED" in s else "PASS_SCOPED" if all(x=="PASS_SCOPED" for x in s) else "UNRESOLVED"
    write(ROOT/"outcome.json",{"hypothesis":"H-ACC-01","verdict":status,"trajectories":out,"updates":6000,"logical_forwards":4766208,"scientific_updates_in_reader":0,"resources":obs.result()})
def runrole(role,manifest,digest,cd,deadline):
    remaining=deadline-time.monotonic();req(remaining>0,"deadline before role")
    result=subprocess.run([sys.executable,"-B","-u",__file__,role,manifest,digest,cd,str(deadline)],env={**os.environ,**ENV},timeout=remaining)
    req(result.returncode==0,role+" nonzero exit")
def assay(m,manifest,digest,cd):
    start=time.monotonic();c=commit(digest,cd);ct=js(ROOT/"custody_terminal.json")
    req(ct["status"]=="COMPLETE" and ct["commitment_sha256"]==cd and ct["scientific_updates"]==0,"custody terminal")
    req(not (ROOT/"attempt.json").exists(),"scientific attempt consumed")
    write(ROOT/"attempt.json",{"admission_sha256":digest,"commitment_sha256":cd,"attempt":1})
    deadline=start+1740-ct["elapsed_s"]-2
    try:
        runrole("train",manifest,digest,cd,deadline)
        acquisition_check(c,cd);req(time.monotonic()<deadline,"closure deadline")
        raw=read(ROOT/"private/test_x.bin");req(sha(raw)==c["test_features_sha256"],"conditional TEST commitment")
        put(ROOT/"test_release.bin",raw)
        runrole("predict",manifest,digest,cd,deadline)
        runrole("score",manifest,digest,cd,deadline)
        req(time.monotonic()<deadline,"evaluation deadline")
        o=js(ROOT/"outcome.json");checkcap()
        entries={str(p.relative_to(ROOT)).replace("\\","/"):{"bytes":p.stat().st_size,"sha256":sha(read(p))} for p in sorted(ROOT.rglob("*")) if p.is_file()}
        write(ROOT/"manifest.json",entries);checkcap()
        write(ROOT/"terminal.json",{"status":"COMPLETE_PENDING_NATIVE_TERMINAL","outcome_sha256":sha(read(ROOT/"outcome.json")),"manifest_sha256":sha(read(ROOT/"manifest.json")),"verdict":o["verdict"],"elapsed_s":ct["elapsed_s"]+time.monotonic()-start,"artifact_bytes":disk()})
        print("CCC_COMPLETE",o["verdict"],sha(read(ROOT/"outcome.json")),flush=True)
    except Exception as exc:
        write(ROOT/"terminal.json",{"status":"INVALID_HOLD","reason":str(exc),"elapsed_s":ct["elapsed_s"]+time.monotonic()-start})
        raise
def main():
    role,manifest,digest=sys.argv[1:4];m=bind(manifest,digest)
    if role=="custody":
        req(len(sys.argv)==4,"custody args")
        start=time.monotonic()
        old=Path("diagnostics/CCC_A001_V01")
        req(old.is_dir() and not any(old.iterdir()) and not ROOT.exists(),"pre-draw predecessor allocation")
        p=subprocess.run([sys.executable,"-B","-u",__file__,"custody-worker",manifest,digest,str(start)],env={**os.environ,**ENV},timeout=1740)
        req(p.returncode==0,"custody worker nonzero exit")
        return
    if role=="custody-worker":
        req(len(sys.argv)==5 and all(os.environ.get(k)==v for k,v in ENV.items()),"custody worker environment")
        custody(m,digest,float(sys.argv[4]));return
    cd=sys.argv[4]
    if role=="assay":req(len(sys.argv)==5,"assay args");assay(m,manifest,digest,cd);return
    req(len(sys.argv)==6 and all(os.environ.get(k)==v for k,v in ENV.items()),"worker environment")
    deadline=float(sys.argv[5]);c=commit(digest,cd);req((ROOT/"attempt.json").exists(),"attempt missing")
    if role=="train":learn(m,c,deadline)
    elif role=="predict":predict(m,c,cd,deadline)
    elif role=="score":scoring(c,cd,deadline)
    else:raise RuntimeError("unknown role")
if __name__=="__main__":main()
