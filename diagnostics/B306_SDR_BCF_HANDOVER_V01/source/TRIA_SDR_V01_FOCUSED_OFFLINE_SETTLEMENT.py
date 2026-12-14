"""SDR CP159 focused evidence review. Standard library only; never execute model."""
import sys,math,struct,json,hashlib,time,os,ast
from pathlib import Path
from collections import Counter
from itertools import product
ROOT=Path(__file__).resolve().parent
H=ROOT/"diagnostics/B306_CP154_HANDOVER_V01"
P=ROOT/"diagnostics/SDR_V01"
S=ROOT/"diagnostics/SDR_V01_OFFLINE_ACCEPTANCE"
OUT=ROOT/"diagnostics/B306_SDR_BCF_HANDOVER_V01"
START=time.monotonic()
G=.04999
W={"A":"8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c","B":"9b401efbdd3834175e7378b9a394946b5a9798ec0862cec8a256392453c918b8"}
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h=None):
    req(time.monotonic()-START<110,"deadline")
    b=p.read_bytes()
    if h:req(sha(b)==h,"hash "+str(p))
    return b
def js(p,h=None):return json.loads(read(p,h))
def wire(x):return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def pack(x):return struct.pack("<"+"d"*len(x),*x)
def sgn(x):return int(x>0)-int(x<0)
def sig(d):
    if d>=0:return 1/(1+math.exp(-d))
    a=math.exp(d);return a/(1+a)
def bcf(d,c):return c["eps"]+(1-2*c["eps"])*(.5+d/(2*(abs(d)+c["tau"])))
def roles(r,e,t):
    j=(r+(2,1,2,3)[t-1])%4
    return (r,j) if (e+t-1)%2==0 else (j,r)
def main():
    req(len(sys.argv)==2 and sha(read(Path(__file__)))==sys.argv[1],"source")
    req(Path.cwd().resolve()==ROOT and not OUT.exists(),"allocation")
    req(sys.version.split()[0]=="3.12.10","runtime")
    read(Path(sys.executable),"4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a")
    hm=js(H/"manifest.json","7c79f4e2a34136224059281094937e99f6b910e2aa40b0cb7b002eabd37637fa")
    release=js(P/"prediction_release.json","6672ea0d5c00d8b06bfc7930273c3c149dc415c4d71565c293c6a8dd10cbe4d5")
    scope=js(P/"scope.json","8bcb798d3497d76ec2459d15c7d49dae115b0525773165c6052c9a5e84c5eb77")
    hold=js(P/"hold.json","f812c566bf8d307db4a8736bce9d2d7a6b5dfc33da51e44a3fdd1a74b2c4b11c")
    terminal=js(S/"terminal.json","38d942769f0fb886604251c4be1e0dd4c88d6578c0ddff67e0a766160b4df153")
    sm=js(S/"manifest.json","3086063265cdd42f11e4e600f9f0e3730c62286d6ed53b7ce7af11dcbc0be8a8")
    req(sm["terminal.json"]["sha256"]==sha(read(S/"terminal.json")),"offline manifest")
    counts={"rows":24576,"batches":24,"updates":0,"LP":0}
    req(release["counts"]==hold["counts"]==terminal["counts"]==counts and hold["reason"]=="RuntimeError:truth tables","counters")
    req(release["weight_hashes"]==scope["weight_hashes"]==terminal["weight_hashes"]==W,"weights identity")
    req(terminal["prediction_release_sha256"]==sha(read(P/"prediction_release.json")) and terminal["original_hold_sha256"]==sha(read(P/"hold.json")),"closure")
    members=release["members"];req(len(members)==50,"members")
    for n,m in members.items():req(len(read(P/n,m["sha256"]))==m["bytes"],"length")
    journal=release["journal"];req(len(journal)==24 and [(v["key"],v["arm"],v["depth"]) for v in journal]==list(product("AB","HSC",range(1,5))),"journal order")
    for i,j in enumerate(journal,1):req(j["sequence"]==i and j["rows"]==1024 and js(P/("reservations/%02d.json"%i))==j,"reservations")
    paths={"TRIA_SDR_STATE_DOMAIN_RELIABILITY_MINIMAL_DESIGN_V01_VI.md":"1507716006eecb87ee971fc760eed0b36a8d8208c5eefbec1cc833e5fd5e3f81","TRIA_SDR_V01_ROSTER.json":"c529aef65b31ed86bede17585dec17fcf260767cfbfcedc65c83ec3d894c718b","TRIA_SDR_V01_FROZEN_COMPARISON.py":"8238234f72bd7c5b057a26f3248f6c9fdf01cb42cd36dccc9ca59bb3f6756cff","TRIA_SDR_V01_OFFLINE_SCORER_FORMAT_RECOVERY.py":"105dbd3b79ec021ee23c012921fa2905035b2f139fed7e8e330a3036f8a7d312"}
    for n,h in paths.items():read(ROOT/n,h)
    original=read(ROOT/"TRIA_SDR_V01_FROZEN_COMPARISON.py").decode()
    recovery=read(ROOT/"TRIA_SDR_V01_OFFLINE_SCORER_FORMAT_RECOVERY.py").decode()
    start=original.index("        results={}\n        def route")
    end=original.index("        term={",start)
    scorer="\n".join(x[4:] for x in original[start:end].splitlines())
    req(scorer in recovery,"unchanged scorer body")
    req("model.forward(" not in recovery and "soft_forward" not in recovery and "model.decode_checkpoint" not in recovery,"offline no model call")
    roster=js(P/"roster.json",paths["TRIA_SDR_V01_ROSTER.json"])
    # Reconstruct from integer codes, independent of author roster generator.
    bits=lambda n:tuple((n>>j)&1 for j in (3,2,1,0))
    expected=[]
    for mode in range(4):
        for x in range(16):
            for c in range(16):
                q=[b+2*(0 if mode==0 else 1 if mode==1 else ((i+mode-2)%2)) for i,b in enumerate(bits(c))]
                expected.append([list(bits(x)),q,(x+c)%4,(x//4+c//4)%2,("K1","K2","mixed","mixed")[mode]])
    req(roster==expected and len({wire(v) for v in roster})==1024,"exact roster")
    draw=js(H/"historical/private/draw.json","217a41f8a1c805a59947fa47f58c89e3cbd59f972298230abacc056ffb7dd484")
    table=draw["tables"];req(len(table)==4 and all(len(t)==4 and set(t)<={"0","1"} for t in table),"truth")
    results={};total=0
    for key in "AB":
        raw=read(H/"CP152"/(key+"_state.bin"),W[key]);req(len(raw)==2448,"size")
        a=struct.unpack("<306d",raw);p=[]
        for i in range(4):
            row=a[4*i:4*i+4];e=[math.exp(v-max(row)) for v in row];p.append([v/math.fsum(e) for v in e])
        L=math.fsum(abs(a[272+h]-a[240+h])*(abs(a[16+6*h])+abs(a[17+6*h])) for h in range(32))
        delta=min(p[i][i]-.5 for i in range(4));rho=min(.125,delta/4,G/(4*L)) if L>0 else min(.125,delta/4)
        c={"L":L,"delta":delta,"rho":rho,"eps":rho/8,"tau":rho*G/4,"feasible":math.isfinite(L) and L>=0 and delta>0 and math.isfinite(rho) and rho>=2**-40}
        req(c==scope["candidate_constants"][key]==terminal["bounds"][key] and c["feasible"],"bound reconstruction")
        rr={}
        for arm in "HSC":
            panels=[list(struct.iter_unpack("<12d",read(P/key/arm/f"d{t}.bin",members[f"{key}/{arm}/d{t}.bin"]["sha256"]))) for t in range(1,5)]
            req(all(len(b)==1024 for b in panels),"panel count")
            inputs=[bytearray() for _ in range(4)]
            correct=0;gate_correct=0;fail=0;amb=0;coverage=Counter();first=Counter();guards=Counter();distinct=[set(),set()];groups={};ops={}
            for n,(x,qs,r,e,g) in enumerate(roster):
                native=tuple(map(float,x));oracle=x[:];good=True;gated=True
                for t in range(1,5):
                    v=panels[t-1][n];pre=v[:4];post=v[4:8];z0,z1,u,vv=v[8:];D=z1-z0
                    req(all(map(math.isfinite,v)) and all(0<=f<=1 for f in pre+post),"finite/range")
                    req(pack(pre)==pack(native) and all(pack([pre[i]])==pack([post[i]]) for i in range(4) if i!=r),"causal copy")
                    f=float(D>0) if arm=="H" else sig(D) if arm=="S" else bcf(D,c)
                    req(pack([f])==pack([post[r]]),"feedback")
                    i,j=roles(r,e,t);q=qs[t-1]
                    for k,y in ((i,u),(j,vv)):
                        z=math.fsum(w*b for w,b in zip(p[k],pre))
                        req(abs(z-y)<=2e-15 and sgn(z-.5)==sgn(y-.5),"routing")
                    inputs[t-1].extend(pack(list(pre)+[float(h==q) for h in range(4)]+[float(h==i) for h in range(4)]+[float(h==j) for h in range(4)]))
                    target=int(table[q][2*oracle[i]+oracle[j]])
                    stale=oracle[:];stale[r]=x[r]
                    witness=t>1 and int(table[q][2*stale[i]+stale[j]])!=target
                    interior=0<pre[r]<1
                    nxt=oracle[:];nxt[r]=target
                    lm=(2*target-1)*D;rm=min((2*oracle[i]-1)*(u-.5),(2*oracle[j]-1)*(vv-.5));stm=(2*target-1)*(post[r]-.5)
                    pe=max(abs(a-b) for a,b in zip(pre,oracle));err=max(abs(a-b) for a,b in zip(post,nxt))
                    local=min(lm,rm,stm)>0
                    if good and not local:first[("route" if rm<=0 else "")+("+" if rm<=0 and lm<=0 else "")+("logit" if lm<=0 else "")+("+state" if stm<=0 else "")]+=1
                    good=good and local;correct+=good
                    gates=[]
                    if arm=="C":
                        for name,value in (("pre_tube",rho-pe),("post_tube",rho-err),("logit_margin",lm-G/2),("route_margin",rm-delta/2)):
                            status="F" if value< -1e-12 else "T" if value>1e-12 else "U"
                            guards[name+"/"+status]+=1;gates.append(status)
                        gates.append("T" if 0<post[r]<1 else "F")
                        distinct[target].add(pack([post[r]]))
                    bad=not local or "F" in gates;uncertain=not bad and "U" in gates
                    fail+=bad;amb+=uncertain;gated=gated and not bad and not uncertain;gate_correct+=gated
                    if witness and (arm=="H" or interior):coverage[g]+=1
                    for d,k in ((groups,f"{t}/{g}"),(ops,str(q))):
                        z=d.setdefault(k,dict(rows=0,correct=0,gate_correct=0,local=0,witness=0,interior_witness=0,saturation=0,min_logit=math.inf,min_route=math.inf,min_state=math.inf,max_error=0.,max_pre_error=0.))
                        for name,value in dict(rows=1,correct=good,gate_correct=gated,local=local,witness=witness,interior_witness=witness and interior,saturation=post[r] in (0.,1.)).items():z[name]+=int(value)
                        for name,value in (("min_logit",lm),("min_route",rm),("min_state",stm)):z[name]=min(z[name],value)
                        z["max_error"]=max(z["max_error"],err);z["max_pre_error"]=max(z["max_pre_error"],pe)
                    native=post;oracle=nxt;total+=1
            for t,b in enumerate(inputs,1):
                j=next(j for j in journal if (j["key"],j["arm"],j["depth"])==(key,arm,t))
                req(sha(b)==j["input_sha256"],"batch hash")
            cov=all(coverage[g]>0 for g in ("K1","K2","mixed")) and (arm!="C" or all(len(d)>=2 for d in distinct))
            verdict="FAIL_SCOPED" if fail else "UNRESOLVED" if amb or not cov else "PASS_SCOPED"
            x=dict(verdict=verdict,rows=4096,correct_prefixes=correct,gate_correct_prefixes=gate_correct,definite_local_failures=fail,ambiguous_local=amb,coverage=dict(coverage),coverage_pass=cov,first_failures=dict(first),by_group_depth=groups,by_operator=ops,guard_counts=dict(guards),distinct_by_target={str(i):len(v) for i,v in enumerate(distinct)} if arm=="C" else None,binary_premise_min_logit=min(v["min_logit"] for v in groups.values()) if arm=="H" else None)
            req(x==terminal["results"][key][arm],"score mismatch "+key+arm)
            rr[arm]=x
        results[key]=rr
    req(total==24576,"row total")
    req(all(r["H"]["verdict"]==r["C"]["verdict"]=="PASS_SCOPED" for r in results.values()) and results["A"]["S"]["verdict"]=="FAIL_SCOPED" and results["B"]["S"]["verdict"]=="PASS_SCOPED" and terminal["primary"]=="PASS_SCOPED" and terminal["benefit"]=="SUPPORTED_SCOPED","verdict")
    # Self-contained BCF kernel uses EXACT original feedback arithmetic. No run.
    kernel="""\"\"\"SDR V01 BCF, frozen-model interface; no training or forward on import.\"\"\"
import math
GAMMA=.04999
def constants(theta):
    R,M,V=theta["R"],theta["M"],theta["V"]
    P=[]
    for row in R:
        row=[float(v) for v in row]
        e=[math.exp(v-max(row)) for v in row]
        P.append([v/math.fsum(e) for v in e])
    L=math.fsum(abs(float(V[1][h])-float(V[0][h]))*(abs(float(M[h][0]))+abs(float(M[h][1]))) for h in range(32))
    delta=min(P[i][i]-.5 for i in range(4))
    rho=min(.125,delta/4,GAMMA/(4*L)) if L>0 else min(.125,delta/4)
    if not (math.isfinite(L) and L>=0 and delta>0 and math.isfinite(rho) and rho>=2**-40):
        raise ValueError("BCF infeasible")
    return dict(L=L,delta=delta,rho=rho,eps=rho/8,tau=rho*GAMMA/4,feasible=True)
def feedback(D,c):
    eps,tau=c["eps"],c["tau"]
    return eps+(1-2*eps)*(.5+D/(2*(abs(D)+tau)))
"""
    ast.parse(kernel)
    lineage="""# TRIA SDR V01 — Scientific lineage (append-only extension)

Parent CP159; evidence CP159 prediction release 6672ea0d5c00d8b06bfc7930273c3c149dc415c4d71565c293c6a8dd10cbe4d5 and offline terminal 38d942769f0fb886604251c4be1e0dd4c88d6578c0ddff67e0a766160b4df153. Independent-method offline review reproduced all score fields on 24,576 sealed rows. Same assistant, separate scorer implementation; not a distinct human or independently attested agent reviewer.

| ID | Verdict | Scientific knowledge and boundary |
|---|---|---|
| SDR-K01 | PASS_SCOPED | Frozen B306 feedback-only intervention: H and C 4096/4096 prefixes each on both selected seeds; S227 sigmoid 3629/4096, S349 sigmoid 4096/4096. BCF removes 467 failing S227 prefixes on this fixed new chain roster, without weight changes; no benefit in S349 accuracy established. Not a universal mechanism or necessity claim. |
| SDR-K02 | PASS_SCOPED | Conditional invariant-tube construction from R/M/V and prior gamma=.04999 maintained all 8192 BCF pre/post tube and margin gates without ambiguity. Max errors 3.8484994915031436e-5 and 4.430748291403586e-6 below rho 1.6800730864416613e-4 and 3.4587513596773874e-5. Sufficient in this finite assay; real-arithmetic argument conditional on binary margin, not formal FP64 or universal depth certificate. |
| SDR-K03 | PASS_SCOPED | Hard quantization is not necessary in this assay: BCF has zero saturated written outputs; distinct FP64 values by target 1233/1229 and 1068/959; each seed 626 interior dependency witnesses. Near-binary, no demonstration of richer continuous semantics, autonomy or transfer. |

Inherited 44 IDs unchanged; three scoped additions, total 47. Historical CP154 and CP155 evidence preserved, not refit; CP155 not independently rescored. No new experiment. Transfer and autonomous learning remain open.
"""
    OUT.mkdir(exist_ok=False);inventory={};size=0
    def put(n,b):
        nonlocal size
        size+=len(b);req(size<=32<<20 and time.monotonic()-START<110,"package cap")
        f=OUT/n;f.parent.mkdir(parents=True,exist_ok=True)
        with f.open("xb") as out:req(out.write(b)==len(b),"write");out.flush();os.fsync(out.fileno())
        req(f.read_bytes()==b,"copy readback");inventory[n]={"bytes":len(b),"sha256":sha(b)}
    # Preserve whole previous custody package, with no mutation.
    for n,m in hm["members"].items():
        b=read(H/n,m["sha256"]);req(len(b)==m["bytes"],"parent member");put("CP157/"+n,b)
    put("CP157/manifest.json",read(H/"manifest.json"))
    for n,m in members.items():put("CP159/predictions/"+n,read(P/n,m["sha256"]))
    for n in ("prediction_release.json","hold.json"):put("CP159/predictions/"+n,read(P/n))
    for n in ("terminal.json","manifest.json"):put("CP159/offline/"+n,read(S/n))
    for n,h in paths.items():put("source/"+n,read(ROOT/n,h))
    put("source/"+Path(__file__).name,read(Path(__file__),sys.argv[1]))
    put("source/bcf.py",kernel.encode())
    put("knowledge/TRIA_SDR_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md",lineage.encode())
    receipt=dict(status="INDEPENDENT_METHOD_SCORES_MATCH_HANDOVER_COMPLETE",parent=159,primary="PASS_SCOPED",benefit="SUPPORTED_SCOPED",score_fields_equal=True,scored_rows=total,verified_members=50,verified_parent_members=hm["member_count"],source_sha256=sys.argv[1],weight_hashes=W,results={k:{a:{f:x[f] for f in ("verdict","correct_prefixes","gate_correct_prefixes","coverage","distinct_by_target","first_failures")} for a,x in v.items()} for k,v in results.items()},new_forwards=0,new_updates=0,new_tests=0,LP=0,knowledge_inherited=44,new_knowledge=3,knowledge_total=47,review_independence="separate implementation; same assistant, no distinct reviewer identity attestation",limitations=terminal["limitations"],elapsed_s=time.monotonic()-START)
    put("acceptance.json",wire(receipt))
    put("README.md",b"# B306 + SDR BCF handover\nUse CP157/CP152/A_state.bin and B_state.bin with exact CP157/ICC_source/lc01 model and soft_forward. source/bcf.py implements frozen constants and feedback, not an experiment entrypoint. Exact constants are in CP159/predictions/scope.json. Keep historic labels and sealed prediction panels away from learning. No authorization to run or refit is conveyed. See knowledge/ and acceptance.json for scope; CP157 contains all inherited evidence. BCF is a near-binary interface, not a new learned architecture.\n")
    data=wire(dict(members=inventory,member_count=len(inventory),total_bytes=size))
    with (OUT/"manifest.json").open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
    req((OUT/"manifest.json").read_bytes()==data,"manifest")
    print(json.dumps(dict(status=receipt["status"],rows=total,manifest_sha256=sha(data),acceptance_sha256=inventory["acceptance.json"]["sha256"],lineage_sha256=inventory["knowledge/TRIA_SDR_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md"]["sha256"],members=len(inventory),bytes=size)))
if __name__=="__main__":main()
