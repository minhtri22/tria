"""Independent PPB scorer. Does not import learner/candidate generator."""
import math
G=.05; E=1e-5
def need(v,m):
    if not v:raise ValueError(m)
def panel(rows):
    need(len(rows)==8 and len({r["id"] for r in rows})==8,"panel count")
    out=[]
    for r in rows:
        z=r["z"];need(len(z)==2 and r["y"] in (0,1) and all(math.isfinite(x) for x in z),"logit")
        out.append((2*r["y"]-1)*(float(z[1])-float(z[0])))
    return out
def deficit(q,ids,g=G):return max([0.]+[g-q[i] for i in ids])
def arm(qs,norms,p,g=G):
    need(len(qs)==17 and len(norms)==16 and all(len(q)==8 and all(math.isfinite(x) for x in q) for q in qs),"trajectory")
    need(all(math.isfinite(n) and n>=0 for n in norms),"norm")
    ok=[min(q)>=g for q in qs];prot=[all(q[i]>=g for i in p) for q in qs]
    tau=next((i for i in range(1,17) if ok[i]),17)
    r=next((i for i in range(1,17) if prot[i]),17)
    nz=all(n>0 for n in norms[12:16])
    return {"tau":tau,"censored":tau==17,"recovery":r,"recovery_censored":r==17,
            "retention":int(all(ok[12:]) and nz),"protected_retention":int(all(prot[12:]) and nz),
            "relapses":sum(ok[i-1] and not ok[i] for i in range(1,17)),
            "protected_breaches":[i for i in range(1,17) if not prot[i]],
            "debt":[deficit(q,p,g) for q in qs],"final":qs[-1],"path":sum(norms)}
def pair(b,p,bn,pn,ids):
    need(ids and len(ids)<8 and b[0]==p[0],"matched root")
    def one(g):
        x,y=arm(b,bn,ids,g),arm(p,pn,ids,g)
        gates=[x["recovery"]<=16,x["tau"]<=12,y["tau"]-x["tau"]>=2,x["retention"]>=y["retention"],x["protected_retention"]==1]
        return {"B":x,"P":y,"gates":gates}
    nom,low,high=one(G),one(G-E),one(G+E)
    return {"nominal":nom,"low":low,"high":high,"numeric_ambiguity":not(nom["gates"]==low["gates"]==high["gates"])}
def verdict(pairs):
    need(set(pairs)<= {"1729","203"},"seed roster")
    if len(pairs)!=2 or any(x["numeric_ambiguity"] for x in pairs.values()):return "UNRESOLVED"
    return "PASS_SCOPED" if all(all(x["nominal"]["gates"]) for x in pairs.values()) else "FAIL_SCOPED"
def decompose(a,b,ha,hb):
    # h and head rows actual FP32 numbers promoted to Python double.
    need(a["id"]==b["id"] and a["y"]==b["y"],"row identity")
    h0,h1=a["h"],b["h"]; w0,w1=ha["w"],hb["w"]; d0,d1=ha["b"],hb["b"]
    need(len(h0)==len(h1)==len(w0[0])==len(w0[1])==len(w1[0])==len(w1[1])==112,"readout shape")
    dot=lambda x,y:math.fsum(i*j for i,j in zip(x,y))
    def z(h,w,d):return [dot(h,row)+bias for row,bias in zip(w,d)]
    for row,zs in ((a,z(h0,w0,d0)),(b,z(h1,w1,d1))):
        tol=1e-5+1e-6*max(map(abs,row["z"]))
        need(all(abs(x-y)<=tol for x,y in zip(row["z"],zs)),"native readout parity")
        need(len(row["route"])==8 and all(len(t)==6 and all(0<=r[0]<4 and 0<=r[1]<8 for r in t) for t in row["route"]),"route schema")
    v0=[y-x for x,y in zip(*w0)];v1=[y-x for x,y in zip(*w1)]
    dv=[y-x for x,y in zip(v0,v1)];dh=[y-x for x,y in zip(h0,h1)];s=2*a["y"]-1
    terms=[s*dot(v0,dh),s*dot(dv,h0),s*dot(dv,dh),s*((d1[1]-d1[0])-(d0[1]-d0[0]))]
    cross=[z(h,w,d) for h,w,d in ((h0,w0,d0),(h1,w0,d0),(h0,w1,d1),(h1,w1,d1))]
    exact=s*((cross[-1][1]-cross[-1][0])-(cross[0][1]-cross[0][0]))
    need(abs(sum(terms)-exact)<=1e-9*(1+abs(exact)+sum(map(abs,terms))),"decomposition")
    return {"terms":terms,"cross":cross,"route_changes":sum(x!=y for t,u in zip(a["route"],b["route"]) for x,y in zip(t,u))}
def probe(rows,g=G):
    q=panel(rows);correct=[(r["z"][1]>r["z"][0])==bool(r["y"]) for r in rows]
    edges=[[i,j] for i,j in ((0,2),(1,3),(4,6),(5,7),(0,1),(2,3),(4,5),(6,7),(0,4),(1,5),(2,6),(3,7))]
    return {"q":q,"joint":min(q)>=g,"accuracy":sum(correct)/8,
            "axis1":sum(correct[i] and correct[j] for i,j in edges[:4])/4,
            "axis2":sum(correct[i] and correct[j] for i,j in edges[4:8])/4,
            "context_pairs":sum(correct[i] and correct[j] for i,j in edges[8:])/4}
