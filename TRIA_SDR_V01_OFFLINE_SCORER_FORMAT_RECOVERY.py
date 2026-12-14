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

# Exact original scorer body below; only input preparation and historical label
# decoding differ. No model import or forward/backward path in this script.
def main():
    req(len(sys.argv)==2,"source digest")
    source=pin(Path(__file__),sys.argv[1])
    orig=pin(ROOT/"TRIA_SDR_V01_FROZEN_COMPARISON.py","8238234f72bd7c5b057a26f3248f6c9fdf01cb42cd36dccc9ca59bb3f6756cff")
    pin(ROOT/DESIGN,"1507716006eecb87ee971fc760eed0b36a8d8208c5eefbec1cc833e5fd5e3f81")
    hold=json.loads(pin(OUT/"hold.json","f812c566bf8d307db4a8736bce9d2d7a6b5dfc33da51e44a3fdd1a74b2c4b11c"))
    release=json.loads(pin(OUT/"prediction_release.json","6672ea0d5c00d8b06bfc7930273c3c149dc415c4d71565c293c6a8dd10cbe4d5"))
    scope=json.loads(pin(OUT/"scope.json","8bcb798d3497d76ec2459d15c7d49dae115b0525773165c6052c9a5e84c5eb77"))
    counts=release["counts"];journal=release["journal"];seal=release["members"]
    req(hold=={"counts":counts,"reason":"RuntimeError:truth tables","status":"HOLD"} and counts=={"rows":24576,"batches":24,"updates":0,"LP":0},"hold/counters")
    req(len(seal)==50 and release["weight_hashes"]==scope["weight_hashes"]==WEIGHTS,"release")
    req(len(journal)==24 and [(v["key"],v["arm"],v["depth"]) for v in journal]==list(product("AB","HSC",range(1,5))),"journal order")
    req([v["sequence"] for v in journal]==list(range(1,25)) and all(v["rows"]==1024 for v in journal),"journal quotas")
    for n,v in seal.items():req(len(pin(OUT/n,v["sha256"]))==v["bytes"],"sealed length")
    for v in journal:req(json.loads((OUT/("reservations/%02d.json"%v["sequence"])).read_bytes())==v,"reservation")
    roster_raw=pin(OUT/"roster.json","c529aef65b31ed86bede17585dec17fcf260767cfbfcedc65c83ec3d894c718b")
    roster=json.loads(roster_raw);req(roster==make_roster() and len(roster)==1024,"roster")
    pin(Path(sys.executable),"4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a")
    pin(ROOT/"TRIA_PPB_EXTERNAL_SUPERVISOR_V01.py","52fab465100281a1c61d5002633c80cd53b78e12f275f85a098335e53da26cc1")
    from TRIA_PPB_EXTERNAL_SUPERVISOR_V01 import peak,current
    peak_rss=0
    def check():
        nonlocal peak_rss
        peak_rss=max(peak_rss,peak(current()));req(peak_rss<=1<<30 and time.monotonic()-START<115,"offline resource")
    raw={k:pin(H/"CP152"/(k+"_state.bin"),v) for k,v in WEIGHTS.items()}
    bounds=scope["candidate_constants"];weights={}
    for k,b in raw.items():
        req(len(b)==2448,"weights size")
        flat=struct.unpack("<306d",b);P=[]
        for i in range(4):
            row=flat[i*4:i*4+4];ex=[math.exp(v-max(row)) for v in row];P.append([v/math.fsum(ex) for v in ex])
        weights[k]=P
        L=math.fsum(abs(flat[272+h]-flat[240+h])*(abs(flat[16+6*h])+abs(flat[17+6*h])) for h in range(32))
        delta=min(P[i][i]-.5 for i in range(4));rho=min(.125,delta/4,GAMMA/(4*L)) if L>0 else min(.125,delta/4)
        candidate={"L":L,"delta":delta,"rho":rho,"eps":rho/8,"tau":rho*GAMMA/4,"feasible":math.isfinite(L) and L>=0 and delta>0 and math.isfinite(rho) and rho>=2**-40}
        req(candidate==bounds[k],"candidate constants")
    # Original scorer expected arrays of integer bits; actual immutable historical
    # artifact stores four ASCII bit strings. Exact format adapter only.
    rawtables=json.loads(pin(H/"historical/private/draw.json","217a41f8a1c805a59947fa47f58c89e3cbd59f972298230abacc056ffb7dd484"))["tables"]
    req(len(rawtables)==4 and all(isinstance(t,str) and len(t)==4 and set(t)<={"0","1"} for t in rawtables),"truth table string format")
    tables=[[int(v) for v in t] for t in rawtables]
    req(all("".join(map(str,t))==rawtables[i] for i,t in enumerate(tables)),"lossless label adapter")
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
    # Retain original failure/hold and prediction release unchanged.
    dest=ROOT/"diagnostics/SDR_V01_OFFLINE_ACCEPTANCE"
    req(not dest.exists(),"fresh offline allocation")
    dest.mkdir(exist_ok=False)
    term={"status":"OFFLINE_SCORING_COMPLETE_PENDING_ACCEPTANCE","primary":primary,"benefit":benefit,"results":results,"bounds":bounds,"counts":counts,"offline_counts":{"new_forwards":0,"new_batches":0,"updates":0,"LP":0,"rows_scored":24576},"offline_elapsed_s":time.monotonic()-START,"offline_peak_rss_sampled":peak_rss,"source_sha256":sha(source),"original_source_sha256":sha(orig),"original_hold_sha256":sha((OUT/"hold.json").read_bytes()),"weight_hashes":WEIGHTS,"prediction_release_sha256":sha((OUT/"prediction_release.json").read_bytes()),"verified_sealed_members":len(seal),"correction":"lossless ASCII truth-table decoding; exact original scorer body; no prediction rerun","limitations":["conditional real-arithmetic bound, not formal FP64 certificate","finite new chain schedule, atomic inputs historically covered","near-binary continuous feedback, no richer semantic representation claim","no autonomy, transfer or learning evidence","procedural separation; sampled resource assurance","original job exit 1 after full prediction seal; scorer-only correction, no new scientific execution"],"new_parameters":0,"CP154_refit":False}
    data=wire(term);req(len(data)<CAP,"offline artifact cap")
    def put(path,b):
        with path.open("xb") as f:req(f.write(b)==len(b),"write");f.flush();os.fsync(f.fileno())
        req(path.read_bytes()==b,"readback")
    put(dest/"terminal.json",data)
    manifest=wire({"terminal.json":{"bytes":len(data),"sha256":sha(data)}})
    put(dest/"manifest.json",manifest)
    req(time.monotonic()-START<=120,"offline terminal deadline")
    print(json.dumps({"primary":primary,"benefit":benefit,"counts":counts,"offline_counts":term["offline_counts"],"terminal_sha256":sha(data),"manifest_sha256":sha(manifest)}),flush=True)
if __name__=="__main__":main()
