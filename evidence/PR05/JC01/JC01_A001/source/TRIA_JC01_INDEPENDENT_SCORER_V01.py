"""Independent JC01 V01 scorer; no import of update policy."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
from fractions import Fraction as F
import hashlib,struct,math,json
G=F(1,20); R=G; H=F(1,10**10)
GEOM={"G00":(F(0),F(1)),"G60":(F(-3,5),F(4,5)),"G96":(F(-24,25),F(7,25))}
def check(v,m):
    if not v: raise ValueError(m)
def sha(x): return hashlib.sha256(x).hexdigest()
def margins(A,t): return tuple(sum(F(x)*y for x,y in zip(t,a)) for a in A)
def independent_direction(A,q,policy):
    with localcontext() as c:
        c.prec=100;c.rounding=ROUND_HALF_EVEN
        cv=lambda x:D(x.numerator)/D(x.denominator)
        a,b=[tuple(map(cv,z)) for z in A]
        rows=[a,b]
        dp=lambda x,y:x[0]*y[0]+x[1]*y[1]
        normalize=lambda x:tuple(t/dp(x,x).sqrt() for t in x)
        w=[1/(1+cv(v).exp()) for v in q]
        v=tuple((w[0]*a[j]+w[1]*b[j])/2 for j in range(2))
        base=normalize(v)
        bad=[i for i in range(2) if q[i]<G]
        good=[i for i in range(2) if q[i]>=G]
        limits={i:cv((G+H-q[i])/R) for i in good}
        if policy=="B":
            return base,w,v,tuple(tuple(-w[i]*x for x in rows[i]) for i in range(2)),sum((1+(-cv(x)).exp()).ln() for x in q)/2,[base],[dp(base,base)],[dp(base,base)],[0],[0],0
        points=[]
        for i in bad: points += [rows[i],tuple(-x for x in rows[i])]
        points += [base,tuple(-x for x in base)]
        if len(bad)==2:
            diff=(a[0]-b[0],a[1]-b[1])
            p=normalize((-diff[1],diff[0]));points += [p,tuple(-x for x in p)]
        for i in good:
            z=limits[i];check(z<=1,"bad boundary")
            if z < -1: continue
            x,y=rows[i];t=(1-z*z).sqrt()
            points += [(z*x-t*y,z*y+t*x),(z*x+t*y,z*y-t*x)]
        points.append(normalize((a[0]+b[0],a[1]+b[1])))
        feasible=[i for i,p in enumerate(points) if all(dp(rows[k],p)>=z-D("1e-60") for k,z in limits.items())]
        check(feasible,"reference empty")
        f=[min(dp(rows[k],p) for k in bad) if bad else dp(base,p) for p in points]
        align=[dp(base,p) for p in points]
        best=max(f[i] for i in feasible)
        ties=[i for i in feasible if best-f[i]<=D("1e-12")]
        if bad:
            best=max(align[i] for i in ties)
            ties=[i for i in ties if best-align[i]<=D("1e-12")]
        z=D("1e-60")
        chosen=min(ties,key=lambda i:(points[i][0].quantize(z),points[i][1].quantize(z),i))
        return points[chosen],w,v,tuple(tuple(-w[i]*x for x in rows[i]) for i in range(2)),sum((1+(-cv(x)).exp()).ln() for x in q)/2,points,f,align,feasible,ties,chosen
def decode_states(raw):
    check(len(raw)==1040,"missing W64 or incorrect state size")
    vals=list(struct.iter_unpack("<dd",raw))
    check(len(vals)==65 and all(math.isfinite(v) for p in vals for v in p),"state finite")
    return vals
def verify_record(A,policy,old,new,r,step):
    check(r["step"]==step,"step id")
    ob=struct.pack("<dd",*old);nb=struct.pack("<dd",*new)
    check(r["before"]==sha(ob) and r["after"]==sha(nb),"state digest")
    check(r["theta0"]==[v.hex() for v in old] and r["theta1"]==[v.hex() for v in new],"state operands")
    delta=tuple(F(y)-F(x) for x,y in zip(old,new));q=margins(A,old);nq=margins(A,new)
    dq=tuple(y-x for x,y in zip(q,nq));n2=sum(x*x for x in delta)
    check(tuple(map(F,r["delta"]))==delta and tuple(map(F,r["q0"]))==q and tuple(map(F,r["q1"]))==nq and tuple(map(F,r["dq"]))==dq,"margin/update mismatch")
    check(tuple(tuple(map(F,a)) for a in r["A"])==A,"geometry")
    check(dq==tuple(sum(x*y for x,y in zip(a,delta)) for a in A),"affine identity")
    check(F(r["n2"])==n2 and n2>0 and abs(n2-R*R)<=F(1,10**12),"zero or invalid step")
    I=[i for i in range(2) if q[i]<G];P=[i for i in range(2) if q[i]>=G]
    check(r["I"]==I and r["P"]==P and r["optimizer_state"]=="NONE","membership or optimizer")
    check([(i,F(x)) for i,x in r["protection"]]==[(i,nq[i]-G) for i in P],"protection evidence")
    if policy=="C":
        check(all(nq[i]>=G for i in P) and all(dq[i]>=F(706,100000) for i in I),"C guarantee")
    with localcontext() as c:
        c.prec=100;c.rounding=ROUND_HALF_EVEN
        u,w,v,grads,loss,points,f,b,feasible,ties,k=independent_direction(A,q,policy)
        close=lambda x,y,t=D("1e-20"):abs(D(x)-D(y))<=t
        recorded=tuple(map(D,r["u"]))
        check(sum((x-y)**2 for x,y in zip(recorded,u))<=D("1e-20"),"reference direction")
        check(r["feasible"]==feasible and r["ties"]==ties and r["chosen"]==k,"reference candidate identity")
        check(len(r["candidates"])==len(points),"candidate count")
        for rec,p,ff,bb in zip(r["candidates"],points,f,b):
            check(all(close(x,y) for x,y in zip(rec,(*p,ff,bb))),"candidate numeric")
        check(all(close(x,y,D("1e-65")) for x,y in zip(r["w"],w)),"weights")
        check(all(close(x,y,D("1e-65")) for x,y in zip(r["v"],v)) and close(r["loss"],loss,D("1e-65")),"loss/v")
        check(all(close(x,y,D("1e-65")) for rr,gg in zip(r["grads"],grads) for x,y in zip(rr,gg)),"gradients")
        expected=tuple(float(D.from_float(x)+D(1)/20*y) for x,y in zip(old,recorded))
        check(expected==new,"rounded step")
    check(all(isinstance(r[k],(float,int)) and math.isfinite(r[k]) and r[k]>=0 for k in ("cpu_s","wall_s")),"resource counters")
    return q,nq,n2
def score_states(A,states):
    ok=[all(x>=G for x in margins(A,t)) for t in states]
    hit=next((i for i,v in enumerate(ok) if v),None)
    return {"tau":65 if hit is None else hit,"censored":hit is None,
            "retention":int(all(ok[48:65]) and all(states[i]!=states[i-1] for i in range(49,65))),
            "relapses":sum(ok[i-1] and not ok[i] for i in range(1,65)),
            "longest":max((len(s) for s in "".join("1" if x else "0" for x in ok).split("0")),default=0)}
def score_arm(root,arm):
    name=arm["arm"];rho,s=GEOM[arm["geometry"]];A=((F(1),F(0)),(rho,s))
    raw=(root/"states"/(name+".bin")).read_bytes()
    states=decode_states(raw)
    check(states[0]==tuple(float.fromhex(x) for x in arm["theta0"]),"W0 mismatch")
    lines=(root/"updates"/(name+".jsonl")).read_bytes().splitlines(keepends=True)
    check(len(lines)==64 and all(len(l)<=4096 and l.endswith(b"\n") for l in lines),"transition inventory")
    lengths=[]
    for i,l in enumerate(lines,1):
        _,_,n2=verify_record(A,arm["policy"],states[i-1],states[i],json.loads(l),i)
        lengths.append(math.sqrt(float(n2)))
    out=score_states(A,states);out["path_length"]=sum(lengths)
    out["final_sha256"]=sha(raw[-16:])
    return out
def score(root,roster):
    expected=[f"{g}_S{s}_{p}" for g in GEOM for s in (0,1) for p in ("B","C")]
    check([a["arm"] for a in roster]==expected,"roster order")
    scores={a["arm"]:score_arm(root,a) for a in roster}
    cases=[]
    for g in GEOM:
        for s in (0,1):
            b,c=[scores[f"{g}_S{s}_{p}"] for p in ("B","C")]
            cases.append({"case":f"{g}_S{s}","delta":b["tau"]-c["tau"],"RB":b["retention"],"RC":c["retention"]})
    neg=[c for c in cases if not c["case"].startswith("G00")]
    gates=[sum(c["delta"]>0 for c in neg)>=3,sum(c["delta"] for c in neg)>=16,
           all(c["delta"]>=-2 for c in cases[:2]),all(c["RC"]>=c["RB"] for c in cases)]
    return {"arms":scores,"cases":cases,"gates":gates,"verdict":"PASS_SCOPED" if all(gates) else "FAIL_SCOPED"}
