"""JC01 V01 arithmetic, no executable scientific entrypoint."""
from decimal import Decimal as D, localcontext, ROUND_HALF_EVEN
from fractions import Fraction as F
import math, struct, hashlib, json
GAMMA=RADIUS=F(1,20)
GUARD=F(1,10**10)
PRECODE="1d86954591bcebd1839a01763d9450fb2edec749d88d25db9abbd914b77a5d0d"
GEOMETRIES={"G00":(F(0),F(1)),"G60":(F(-3,5),F(4,5)),"G96":(F(-24,25),F(7,25))}
def need(ok,msg):
    if not ok: raise ValueError(msg)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def d(x): return D(x.numerator)/D(x.denominator) if isinstance(x,F) else D(x)
def norm(a): return dot(a,a).sqrt()
def unit(a):
    n=norm(a); need(n>0,"zero direction")
    return tuple(x/n for x in a)
def neg(a): return tuple(-x for x in a)
def perp(a): return (-a[1],a[0])
def matrix(g):
    rho,s=GEOMETRIES[g]
    return ((F(1),F(0)),(rho,s))
def exactq(A,theta):
    return tuple(dot(a,tuple(F(x) for x in theta)) for a in A)
def pack(theta):
    need(len(theta)==2 and all(math.isfinite(x) for x in theta),"nonfinite state")
    return struct.pack("<dd",*theta)
def sha(b): return hashlib.sha256(b).hexdigest()
def roster():
    rows=[]
    for g,(rho,s) in GEOMETRIES.items():
        for k,q in enumerate(((F(-1,4),F(11,200)),(F(11,200),F(-1,4)))):
            theta=(float(q[0]),float((q[1]-rho*q[0])/s))
            got=exactq(matrix(g),theta)
            need(sum(x<GAMMA for x in got)==1 and all(abs(x-y)<F(1,10**12) for x,y in zip(got,q)),"initial membership")
            for p in ("B","C"):
                rows.append({"arm":f"{g}_S{k}_{p}","geometry":g,"start":k,"policy":p,"theta0":[x.hex() for x in theta]})
    return rows
def choose(A,q,policy):
    need(policy in ("B","C"),"policy")
    with localcontext() as ctx:
        ctx.prec=80;ctx.rounding=ROUND_HALF_EVEN
        a=tuple(tuple(d(x) for x in z) for z in A)
        z=tuple(d(x) for x in q)
        w=tuple(1/(1+x.exp()) for x in z)
        grads=tuple(tuple(-w[i]*x for x in a[i]) for i in range(2))
        v=tuple(-(grads[0][j]+grads[1][j])/2 for j in range(2))
        ub=unit(v)
        loss=sum((1+(-x).exp()).ln() for x in z)/2
        I=[i for i in range(2) if q[i]<GAMMA]; P=[i for i in range(2) if q[i]>=GAMMA]
        cand=[];bounds={i:d((GAMMA+GUARD-q[i])/RADIUS) for i in P}
        if policy=="B":
            cand=[ub]; feasible=[0];fs=[dot(ub,ub)];bs=fs;ties=[0];chosen=0
        else:
            for i in I: cand.extend((a[i],neg(a[i])))
            cand.extend((ub,neg(ub)))
            if len(I)==2:
                u=unit(perp(tuple(a[0][j]-a[1][j] for j in range(2))))
                cand.extend((u,neg(u)))
            for i,b in bounds.items():
                need(b<=1,"protection impossible")
                if b < -1: continue
                p=perp(a[i]); s=(1-b*b).sqrt()
                cand.extend(tuple(b*a[i][j]+sg*s*p[j] for j in range(2)) for sg in (1,-1))
            cand.append(unit(tuple(a[0][j]+a[1][j] for j in range(2))))
            need(len(cand)<=11,"candidate count")
            need(all(abs(dot(u,u)-1)<=D("1e-55") for u in cand),"candidate norm")
            fs=[min(dot(a[i],u) for i in I) if I else dot(ub,u) for u in cand]
            bs=[dot(ub,u) for u in cand]
            feasible=[j for j,u in enumerate(cand) if all(dot(a[i],u)>=b-D("1e-60") for i,b in bounds.items())]
            need(feasible,"empty direction set")
            best=max(fs[j] for j in feasible)
            ties=[j for j in feasible if best-fs[j]<=D("1e-12")]
            if I:
                bestb=max(bs[j] for j in ties)
                ties=[j for j in ties if bestb-bs[j]<=D("1e-12")]
            quant=D("1e-60")
            chosen=min(ties,key=lambda j:(cand[j][0].quantize(quant),cand[j][1].quantize(quant),j))
            need(best-fs[chosen]<=D("1e-12"),"objective selection")
        u=cand[chosen]
        return dict(u=u,w=w,grads=grads,v=v,loss=loss,I=I,P=P,cand=cand,fs=fs,bs=bs,
                    feasible=feasible,ties=ties,chosen=chosen,bounds=bounds)
def transition(A,theta,policy):
    q=exactq(A,theta); c=choose(A,q,policy)
    with localcontext() as ctx:
        ctx.prec=80;ctx.rounding=ROUND_HALF_EVEN
        after=tuple(float(D.from_float(x)+d(RADIUS)*u) for x,u in zip(theta,c["u"]))
    pack(after)
    delta=tuple(F(y)-F(x) for x,y in zip(theta,after))
    nq=exactq(A,after);dq=tuple(y-x for x,y in zip(q,nq))
    n2=dot(delta,delta)
    need(delta!=(F(0),F(0)) and abs(n2-RADIUS**2)<=F(1,10**12),"actual norm")
    need(dq==tuple(dot(a,delta) for a in A),"affine identity")
    if policy=="C":
        need(all(nq[i]>=GAMMA for i in c["P"]),"protection breach")
        need(all(dq[i]>=F(706,100000) for i in c["I"]),"minimum improvement")
    return after,c,q,nq,delta,n2
def record(A,theta,after,c,q,nq,delta,n2,step,cpu,wall):
    short=lambda x:format(x,".24g")
    full=lambda x:str(x)
    flat=lambda seq:[full(x) for x in seq]
    return {"step":step,"before":sha(pack(theta)),"after":sha(pack(after)),
      "theta0":[x.hex() for x in theta],"theta1":[x.hex() for x in after],
      "delta":[str(x) for x in delta],"A":[[str(x) for x in a] for a in A],
      "q0":[str(x) for x in q],"q1":[str(x) for x in nq],"dq":[str(y-x) for x,y in zip(q,nq)],
      "n2":str(n2),"loss":full(c["loss"]),"w":flat(c["w"]),"v":flat(c["v"]),
      "grads":[flat(g) for g in c["grads"]],"u":flat(c["u"]),"I":c["I"],"P":c["P"],
      "candidates":[[short(u[0]),short(u[1]),short(f),short(b)] for u,f,b in zip(c["cand"],c["fs"],c["bs"])],
      "feasible":c["feasible"],"ties":c["ties"],"chosen":c["chosen"],
      "protection":[[i, str(nq[i]-GAMMA)] for i in c["P"]],
      "cpu_s":cpu,"wall_s":wall,"optimizer_state":"NONE"}
def line(r):
    b=(json.dumps(r,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
    need(len(b)<=4096,"record cap")
    return b
