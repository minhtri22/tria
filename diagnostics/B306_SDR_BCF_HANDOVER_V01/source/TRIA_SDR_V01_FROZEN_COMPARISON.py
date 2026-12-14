"""SDR V01 frozen-state one-shot, exact CP158 design. No learning."""
import os,sys,math,time,hashlib,json,struct,ast,shutil
from pathlib import Path
from types import ModuleType
from itertools import product
from collections import Counter
START=time.monotonic()
ROOT=Path(__file__).resolve().parent
H=ROOT/"diagnostics/B306_CP154_HANDOVER_V01"
OUT=ROOT/"diagnostics/SDR_V01"
DESIGN="TRIA_SDR_STATE_DOMAIN_RELIABILITY_MINIMAL_DESIGN_V01_VI.md"
ROSTER="TRIA_SDR_V01_ROSTER.json"
GAMMA=.04999
GUARD=1e-12
CAP=16<<20
WEIGHTS={"A":"8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c","B":"9b401efbdd3834175e7378b9a394946b5a9798ec0862cec8a256392453c918b8"}
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes();req(sha(b)==h,"pin "+str(p));return b
def wire(v):return json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def pack(v):return struct.pack("<"+"d"*len(v),*v)
def sigmoid(d):
    if d>=0:return 1/(1+math.exp(-d))
    v=math.exp(d);return v/(1+v)
def feedback(d,arm,c):
    if arm=="H":return float(d>0)
    if arm=="S":return sigmoid(d)
    eps,tau=c["eps"],c["tau"]
    return eps+(1-2*eps)*(.5+d/(2*(abs(d)+tau)))
def roles(r,e,t):
    j=(r+(2,1,2,3)[t-1])%4
    return (r,j) if (e+t-1)%2==0 else (j,r)
def make_roster():
    b=list(product((0,1),repeat=4));out=[]
    for mode in range(4):
        for xc,x in enumerate(b):
            for cc,c in enumerate(b):
                qs=[v+2*(0 if mode==0 else 1 if mode==1 else (t+mode-2)%2) for t,v in enumerate(c)]
                out.append([list(x),qs,(xc+cc)%4,(xc//4+cc//4)%2,"K1" if mode==0 else "K2" if mode==1 else "mixed"])
    return out
def main():
    req(len(sys.argv)==2,"source digest")
    source=pin(Path(__file__),sys.argv[1])
    design=pin(ROOT/DESIGN,"1507716006eecb87ee971fc760eed0b36a8d8208c5eefbec1cc833e5fd5e3f81")
    roster_raw=pin(ROOT/ROSTER,"c529aef65b31ed86bede17585dec17fcf260767cfbfcedc65c83ec3d894c718b")
    roster=json.loads(roster_raw)
    req(roster==make_roster() and len(roster)==1024 and len({wire(r) for r in roster})==1024,"roster")
    req(Counter(r[4] for r in roster)=={"K1":256,"K2":256,"mixed":512},"strata")
    req(Path.cwd().resolve()==ROOT and not OUT.exists() and shutil.disk_usage(ROOT).free>=CAP,"allocation")
    for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
    os.environ["PYTHONDONTWRITEBYTECODE"]="1"
    import numpy as np
    from numpy._core import _multiarray_umath as ext
    from threadpoolctl import threadpool_info
    req(sys.version.split()[0]=="3.12.10" and np.__version__=="2.4.4","runtime")
    pin(Path(sys.executable),"4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a")
    pin(Path(ext.__file__),"f4523c2dfe641a904605029ce4a5046388bd61b18afc0594d34018b5e6d848f8")
    for n,h in (("libscipy_openblas64_-63c857e738469261263c764a36be9436.dll","63c857e738469261263c764a36be9436ebdeaa272e340a828f42047a97131080"),("msvcp140-a4c2229bdc2a2a630acdc095b4d86008.dll","a4c2229bdc2a2a630acdc095b4d86008e5c3e3bc7773174354f3da4f5beb9cde")):pin(Path(np.__file__).parent.parent/"numpy.libs"/n,h)
    pools=threadpool_info();req(pools and all(v["num_threads"]==1 for v in pools),"BLAS threads")
    pin(ROOT/"TRIA_PPB_EXTERNAL_SUPERVISOR_V01.py","52fab465100281a1c61d5002633c80cd53b78e12f275f85a098335e53da26cc1")
    from TRIA_PPB_EXTERNAL_SUPERVISOR_V01 import peak,current
    peak_rss=0;size=0
    def check():
        nonlocal peak_rss
        peak_rss=max(peak_rss,peak(current()))
        req(peak_rss<=1<<30 and time.monotonic()-START<115,"resource")
    modelraw=pin(H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5")
    softraw=pin(H/"ICC_source/lc01/cp01.py","0e65a8fe7f018778d171d6a01c4f552c782305f5b4ee385a9129526c2171de8e")
    model=ModuleType("frozen_sdr_b306");exec(compile(modelraw,"model.py","exec"),model.__dict__)
    f=[n for n in ast.parse(softraw).body if isinstance(n,ast.FunctionDef) and n.name=="soft_forward"];req(len(f)==1,"soft source")
    ns={"require":req};exec(compile(ast.Module(body=f,type_ignores=[]),"cp01.py","exec"),ns)
    raw={k:pin(H/"CP152"/(k+"_state.bin"),v) for k,v in WEIGHTS.items()}
    theta={k:model.decode_checkpoint("B",v) for k,v in raw.items()}
    bounds={};weights={}
    for k,th in theta.items():
        for v in th.values():v.flags.writeable=False
        P=[]
        for row in th["R"].tolist():
            ex=[math.exp(v-max(row)) for v in row];P.append([v/math.fsum(ex) for v in ex])
        weights[k]=P
        L=math.fsum(abs(float(th["V"][1,h])-float(th["V"][0,h]))*(abs(float(th["M"][h,0]))+abs(float(th["M"][h,1]))) for h in range(32))
        delta=min(P[i][i]-.5 for i in range(4))
        rho=min(.125,delta/4,GAMMA/(4*L)) if L>0 else min(.125,delta/4)
        feasible=math.isfinite(L) and L>=0 and delta>0 and math.isfinite(rho) and rho>=2**-40
        bounds[k]={"L":L,"delta":delta,"rho":rho,"eps":rho/8,"tau":rho*GAMMA/4,"feasible":feasible}
    OUT.mkdir(exist_ok=False)
    files={}
    def put(name,b):
        nonlocal size
        check();size+=len(b);req(size<=CAP,"artifact cap")
        f=OUT/name;f.parent.mkdir(parents=True,exist_ok=True)
        with f.open("xb") as out:req(out.write(b)==len(b),"write");out.flush();os.fsync(out.fileno())
        req(f.read_bytes()==b,"readback");files[name]={"bytes":len(b),"sha256":sha(b)}
    def save(name,v):put(name,wire(v))
    put("roster.json",roster_raw)
    save("scope.json",{"parent_checkpoint":158,"design_sha256":sha(design),"source_sha256":sha(source),"roster_sha256":sha(roster_raw),"weight_hashes":WEIGHTS,"candidate_constants":bounds,"gamma":GAMMA,"guard":GUARD,"arms":["H","S","C"],"rows_cap":24576,"batches_cap":24,"updates":0,"LP":0,"attempt":1,"retry":0,"train_test_locked":True,"runtime":{"python":sys.version.split()[0],"numpy":np.__version__,"pools":pools},"assurance":"procedural seal before labels, self-sampled RSS/deadline, no OS isolation"})
    counts={"rows":0,"batches":0,"updates":0,"LP":0}
    journal=[]
    try:
        for k,th in theta.items():
            c=bounds[k]
            for arm in "HSC":
                if arm=="C" and not c["feasible"]:continue
                pre=np.array([r[0] for r in roster],dtype=np.float64)
                for t in range(1,5):
                    check();X=np.zeros((1024,16),dtype=np.float64);X[:,:4]=pre
                    for n,(x,qs,r,e,g) in enumerate(roster):
                        i,j=roles(r,e,t);X[n,4+qs[t-1]]=X[n,8+i]=X[n,12+j]=1.
                    counts["rows"]+=len(X);counts["batches"]+=1
                    req(counts["rows"]<=24576 and counts["batches"]<=24,"forward quota")
                    entry={"key":k,"arm":arm,"depth":t,"rows":len(X),"sequence":counts["batches"],"input_sha256":sha(X.astype("<f8").tobytes())}
                    save("reservations/%02d.json"%entry["sequence"],entry)
                    z,u=model.forward("B",th,X) if arm=="H" else ns["soft_forward"](np,model,"B",th,X)
                    req(np.isfinite(z).all() and np.isfinite(u).all(),"finite predictions")
                    post=pre.copy()
                    for n,(_,_,r,_,_) in enumerate(roster):post[n,r]=feedback(float(z[n,1])-float(z[n,0]),arm,c)
                    req(np.isfinite(post).all(),"finite feedback")
                    put(f"{k}/{arm}/d{t}.bin",np.column_stack((pre,post,z,u)).astype("<f8").tobytes())
                    pre=post;journal.append(entry)
                req(model.checkpoint_bytes("B",th)==raw[k],"weights unchanged")
        req(counts["rows"]==1024*counts["batches"] and counts["batches"]==16+4*sum(v["feasible"] for v in bounds.values()),"expected quota")
        seal=dict(files);save("prediction_release.json",{"members":seal,"counts":counts,"journal":journal,"weight_hashes":WEIGHTS})
        for n,v in seal.items():req(len(pin(OUT/n,v["sha256"]))==v["bytes"],"sealed length")
        # Read labels only after predictions and scope have been sealed.
        tables=json.loads(pin(H/"historical/private/draw.json","217a41f8a1c805a59947fa47f58c89e3cbd59f972298230abacc056ffb7dd484"))["tables"]
        req(len(tables)==4 and all(len(t)==4 and set(t)<={0,1} for t in tables),"truth tables")
        results={}
        def route(w,role,pre,u):
            expected=math.fsum(v*x for v,x in zip(w[role],pre))
            req(abs(expected-u)<=2e-15 and ((expected>.5)-(expected<.5))==((u>.5)-(u<.5)),"route provenance")
        def guarded(v):
            return "F" if v < -GUARD else "T" if v > GUARD else "U"
        for k,c in bounds.items():
            check();res={};w=weights[k]
            for arm in "HSC":
                if arm=="C" and not c["feasible"]:res[arm]={"verdict":"UNRESOLVED","reason":"INFEASIBLE_CONSTANTS"};continue
                prior=[(tuple(map(float,r[0])),r[0],True,True) for r in roster]
                coverage=Counter();stats={};by_q={};first=Counter();distinct={0:set(),1:set()};guards=Counter();definite=0;ambiguous=0;all_correct=0;gate_correct=0;premise_min=math.inf
                for t in range(1,5):
                    path=f"{k}/{arm}/d{t}.bin";b=pin(OUT/path,seal[path]["sha256"]);req(len(b)==1024*96,"panel length")
                    nextp=[];encoded=bytearray()
                    for n,(rec,v) in enumerate(zip(roster,struct.iter_unpack("<12d",b))):
                        x,qs,r,e,g=rec;native,oracle,prev_good,prev_gate=prior[n];pre=v[:4];post=v[4:8];z0,z1,u0,u1=v[8:]
                        req(all(map(math.isfinite,v)) and all(0<=a<=1 for a in pre+post),"finite state")
                        req(pack(pre)==pack(native) and all(pack([pre[h]])==pack([post[h]]) for h in range(4) if h!=r),"prefix/copy")
                        d=z1-z0;req(pack([post[r]])==pack([feedback(d,arm,c)]),"feedback replay")
                        i,j=roles(r,e,t);q=qs[t-1]
                        route(w,i,pre,u0);route(w,j,pre,u1)
                        encoded.extend(pack(list(pre)+[float(h==q) for h in range(4)]+[float(h==i) for h in range(4)]+[float(h==j) for h in range(4)]))
                        target=int(tables[q][2*oracle[i]+oracle[j]])
                        stale=list(oracle);stale[r]=x[r];witness=t>=2 and int(tables[q][2*stale[i]+stale[j]])!=target
                        interior=0<pre[r]<1
                        nxt=list(oracle);nxt[r]=target
                        lm=(2*target-1)*d;sm=(2*target-1)*(post[r]-.5);rm=min((2*oracle[i]-1)*(u0-.5),(2*oracle[j]-1)*(u1-.5))
                        preerr=max(abs(a-b) for a,b in zip(pre,oracle));err=max(abs(a-b) for a,b in zip(post,nxt))
                        local=lm>0 and sm>0 and rm>0;good=local and prev_good
                        all_correct+=int(good)
                        gates=[]
                        if arm=="C":
                            for name,val in (("pre_tube",c["rho"]-preerr),("post_tube",c["rho"]-err),("logit_margin",lm-GAMMA/2),("route_margin",rm-c["delta"]/2)):
                                gate=guarded(val);guards[name+"/"+gate]+=1;gates.append(gate)
                            gates.append("T" if 0<post[r]<1 else "F")
                            distinct[target].add(pack([post[r]]))
                        if arm=="H":premise_min=min(premise_min,lm)
                        fail=not local or "F" in gates;uncertain=not fail and "U" in gates
                        definite+=int(fail);ambiguous+=int(uncertain)
                        ggood=prev_gate and not fail and not uncertain;gate_correct+=int(ggood)
                        if witness and (arm=="H" or interior):coverage[g]+=1
                        if prev_good and not local:first[("route" if rm<=0 else "")+("+" if rm<=0 and lm<=0 else "")+("logit" if lm<=0 else "")+("+state" if sm<=0 else "")]+=1
                        for dst,key in ((stats,f"{t}/{g}"),(by_q,str(q))):
                            rstats=dst.setdefault(key,{"rows":0,"correct":0,"local":0,"gate_correct":0,"witness":0,"interior_witness":0,"saturation":0,"min_logit":math.inf,"min_route":math.inf,"min_state":math.inf,"max_error":0.,"max_pre_error":0.})
                            for a,inc in (("rows",1),("correct",good),("local",local),("gate_correct",ggood),("witness",witness),("interior_witness",witness and interior),("saturation",post[r] in (0.,1.))):rstats[a]+=int(inc)
                            for a,val in (("min_logit",lm),("min_route",rm),("min_state",sm)):rstats[a]=min(rstats[a],val)
                            rstats["max_error"]=max(rstats["max_error"],err);rstats["max_pre_error"]=max(rstats["max_pre_error"],preerr)
                        nextp.append((post,nxt,good,ggood))
                    ent=next(v for v in journal if v["key"]==k and v["arm"]==arm and v["depth"]==t)
                    req(sha(encoded)==ent["input_sha256"],"input digest")
                    prior=nextp;check()
                cov=all(coverage[g]>0 for g in ("K1","K2","mixed"))
                if arm=="C":cov=cov and all(len(v)>=2 for v in distinct.values())
                verdict="FAIL_SCOPED" if definite else "UNRESOLVED" if ambiguous or not cov else "PASS_SCOPED"
                res[arm]={"verdict":verdict,"rows":4096,"correct_prefixes":all_correct,"gate_correct_prefixes":gate_correct,"definite_local_failures":definite,"ambiguous_local":ambiguous,"coverage":dict(coverage),"coverage_pass":cov,"first_failures":dict(first),"by_group_depth":stats,"by_operator":by_q,"guard_counts":dict(guards),"distinct_by_target":{str(a):len(b) for a,b in distinct.items()} if arm=="C" else None,"binary_premise_min_logit":premise_min if arm=="H" else None}
            req(pin(H/"CP152"/(k+"_state.bin"),WEIGHTS[k])==raw[k],"post weight")
            results[k]=res
        cv=[r["C"]["verdict"] for r in results.values()];hv=[r["H"]["verdict"] for r in results.values()];sv=[r["S"]["verdict"] for r in results.values()]
        primary="FAIL_SCOPED" if "FAIL_SCOPED" in cv else "PASS_SCOPED" if all(v=="PASS_SCOPED" for v in cv+hv) else "UNRESOLVED"
        benefit="SUPPORTED_SCOPED" if primary=="PASS_SCOPED" and "FAIL_SCOPED" in sv and "UNRESOLVED" not in sv else "NOT_ESTABLISHED" if primary=="PASS_SCOPED" and all(v=="PASS_SCOPED" for v in sv) else "UNRESOLVED"
        term={"status":"COMPLETE_PENDING_ACCEPTANCE","primary":primary,"benefit":benefit,"results":results,"bounds":bounds,"counts":counts,"elapsed_s":time.monotonic()-START,"peak_rss_sampled":peak_rss,"source_sha256":sha(source),"weight_hashes":WEIGHTS,"prediction_release_sha256":files["prediction_release.json"]["sha256"],"limitations":["conditional real-arithmetic bound, not formal FP64 certificate","finite new chain schedule, atomic inputs historically covered","near-binary continuous feedback, no richer semantic representation claim","no autonomy, transfer or learning evidence","procedural separation; sampled resource assurance"],"new_parameters":0,"CP154_refit":False}
        save("terminal.json",term);save("manifest.json",dict(files))
        req(time.monotonic()-START<=120,"terminal deadline")
        print(json.dumps({"primary":primary,"benefit":benefit,"counts":counts,"terminal_sha256":files["terminal.json"]["sha256"],"manifest_sha256":files["manifest.json"]["sha256"]}),flush=True)
    except BaseException as exc:
        save("hold.json",{"status":"HOLD","reason":type(exc).__name__+":"+str(exc),"counts":counts})
        raise
if __name__=="__main__":main()
