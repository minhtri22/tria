"""Finite fork candidate rules. No model construction."""
import math
G=.05; E=1e-5
LAM=(.25,.5,1.,2.,4.)
def need(x,m):
    if not x:raise ValueError(m)
def sets(q):
    need(len(q)==8 and all(math.isfinite(v) for v in q),"root margins")
    if any(abs(v-G)<=E for v in q):return None
    i=[j for j,v in enumerate(q) if v<G];p=[j for j,v in enumerate(q) if v>=G]
    return (i,p) if i and p else None
def deficit(q,ids):return max([0.]+[G-q[i] for i in ids])
def measures(q,z,i,p):return deficit(q,i)-deficit(z,i),deficit(z,p)
def b_valid(q,z,i,p,nonhead,cut,norm):
    b,d=measures(q,z,i,p)
    return b>E and E<=d<=.05-E and nonhead>0 and cut>E and norm>0
def p_valid(q,z,i,p,nonhead,cut,norm,bnorm):
    b,d=measures(q,z,i,p)
    return b>E and d==0 and min(z[j] for j in p)>=G+E and nonhead>0 and cut>E and norm>0 and abs(norm-bnorm)/bnorm<=1e-4
def select(valid,b):
    if not valid:return None
    best=max(v["benefit"] for v in valid)
    item=next(v for v in valid if best-v["benefit"]<=1e-12)
    return item if b-item["benefit"]>=.01+E else None
def proposal(np,root,delta,grads):
    norm=lambda x:float(np.sqrt(np.dot(x,x)))
    length=norm(delta);need(length>0 and math.isfinite(length),"B norm")
    g=np.zeros_like(delta,dtype=np.float64)
    for vec in grads:
        v=vec.astype(np.float64);n=norm(v);need(math.isfinite(n),"gradient")
        if n:g+=v/n
    n=norm(g);need(math.isfinite(n),"combined gradient")
    if not n:return
    g/=n;u=delta/length
    for lam in LAM:
        v=u+lam*g;n=norm(v);need(math.isfinite(n),"candidate norm")
        if not n:yield lam,None,None
        else:
            req=length*v/n;yield lam,req,(root+req).astype("<f4")
