"""CP167 local feasibility, 2 anchors, 2 LP calls, 1 finite full candidate each.
Inherit FCP signed-logit Jacobian and exact L1/Linf caps/rounding. Adapt objective
to K3 cross entropy directional decrease; preserve both logit and routing.
Reference and fit are exact FPT V01; new observers sealed before scoring, never
used in direction choice. Compare a fresh first Adam step (not continued moments)
at both stalled endpoints. No scale search, no training trajectory, no commits
to original models. A witness needs actual fit CE decrease >1e-6, nonzero
displacement, all 768 reference and all 768 new retention rows valid.
Observer K3 CE/accuracy reported separately; not acquisition proof.
"""
import hashlib,json,sys,time,os
from pathlib import Path
from types import ModuleType
from fractions import Fraction
R=Path(__file__).resolve().parent
START=time.monotonic()
def sha(x):return hashlib.sha256(x).hexdigest()
def req(x,m):
    if not x:raise RuntimeError(m)
def pin(path,h):
    b=path.read_bytes();req(sha(b)==h,"pin "+str(path));return b
def module(path,digest,name):
    m=ModuleType(name);m.__file__=str(path)
    exec(compile(pin(path,digest),str(path),"exec"),m.__dict__);return m
def main():
    req(len(sys.argv)==2,"source digest")
    pin(Path(__file__),sys.argv[1])
    b=module(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529","base")
    core=module(R/"TRIA_FCP01_CORE_V01.py","f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da","fcp")
    np=b.np
    import scipy
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    req(scipy.__version__=="1.17.1","solver version")
    H=b.H
    model=module(H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5","model")
    model.validate_x=b.validate_continuous
    pin(R/"TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_SCIENTIFIC_LINEAGE_V01_VI.md","a651c894506d6656a4021ac5dbd83092e5db1e566476bc12dcc38e682084aeca")
    F=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01"
    t=json.loads(pin(F/"terminal.json","11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2"))
    def read(n):return pin(F/n,t["members"][n]["sha256"])
    idx=json.loads(read("index.json"));states=read("states.bin")
    anchors={}
    for s in (227,349):
        e=next(x for x in idx if x["key"]==f"{s}/preserving/128/k3_eval")
        raw=states[e["state_offset"]:e["state_offset"]+2448]
        req(sha(raw)==e["state_sha256"],"anchor")
        anchors[s]=raw
    for s,(n,h) in b.WEIGHTS.items():pin(H/"CP152"/(n+"_state.bin"),h)
    fit=np.frombuffer(read("fit_x.bin"),dtype="<f8").reshape(-1,16)
    ref=np.frombuffer(read("reference_x.bin"),dtype="<f8").reshape(-1,16)
    fy=b.labels(fit,"k3_fit");ry=b.labels(ref,"retention")
    def roster(split,salt):
        def unit(s,g,c,k):
            raw=f"TRIA-K3-PDF-V01|{salt}|{s}|{g}|{c}|{k}".encode()
            return (int.from_bytes(hashlib.sha256(raw).digest()[:8],"big")>>11)/2**53
        b.unit=unit
        return b.roster(split)
    obs=roster("k3_eval","observer");ret=roster("retention","observer")
    seen=set()
    for n in ("fit_x.bin","reference_x.bin","k3_eval_x.bin","retention_x.bin"):
        raw=read(n);seen.update(raw[i:i+128] for i in range(0,len(raw),128))
    O=R/"diagnostics/TRIA_KNOWLEDGE_TRANSFER_K3_V01"
    ot=json.loads(pin(O/"terminal.json","1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e"))
    for n,v in ot["members"].items():
        if n.endswith("_x.bin"):
            raw=pin(O/n,v["sha256"]);seen.update(raw[i:i+128] for i in range(0,len(raw),128))
    for X in (obs,ret):
        b.validate_continuous(X);keys={x.astype("<f8").tobytes() for x in X}
        req(len(keys)==768 and not keys&seen,"observer disjoint")
        seen|=keys
    out=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
    out.mkdir();members={}
    def put(n,raw):
        req(time.monotonic()-START<95,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(raw)<=40*1024**2,"artifact limit")
        with (out/n).open("xb") as f:
            req(f.write(raw)==len(raw),"short write");f.flush();os.fsync(f.fileno())
        req((out/n).read_bytes()==raw,"readback")
        members[n]={"sha256":sha(raw),"bytes":len(raw)}
    def save(n,o):put(n,b.wire(o))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    scope={"parent":167,"knowledge_ids":51,"source_sha256":sys.argv[1],"anchor_sha":{str(s):sha(v) for s,v in anchors.items()},"gamma":b.GAMMA,"guard":b.GUARD,"linear_guard":1e-6,"gain":1e-6,"LP_max":2,"candidate_count_per_seed":2,"old_TEST":0,"fit_reference":"FPT exact","observer":"new byte-disjoint, same semantic cells"}
    save("scope.json",scope)
    for k,X in (("fit",fit),("ref",ref),("observer",obs),("retention",ret)):arr(k+".bin",X)
    counts={"model_rows":0,"batches":0,"LP":0,"commits":0}
    def fw(theta,X):
        counts["model_rows"]+=len(X);counts["batches"]+=1
        return model._forward("B",theta,X)
    def margins(z,y):return (2*y-1)*(z[:,1]-z[:,0])
    def ce(m):return float(np.logaddexp(0,-m).mean())
    def jac(theta,X,y):
        z,u,(x,l,r,p,f,_,pre,h)=fw(theta,X)
        sign=2*y-1;w=theta["V"][1]-theta["V"][0]
        J=np.empty((len(X),306));U=np.zeros((len(X),2,306))
        rs=2*np.column_stack(((x*l).sum(axis=1)>=.5,(x*r).sum(axis=1)>=.5))-1
        for k in range(len(X)):
            ga=sign[k]*w*(pre[k]>0)
            du=(ga@theta["M"])[:2]
            dr=du[0]*l[k]+du[1]*r[k];dp=np.outer(dr,x[k])
            dR=p*(dp-(p*dp).sum(axis=1,keepdims=True))
            J[k]=np.concatenate((dR.ravel(),np.outer(ga,f[k]).ravel(),ga,-sign[k]*h[k],sign[k]*h[k],[-sign[k],sign[k]]))
            for j,role in enumerate((l[k],r[k])):
                dp=np.outer(role,x[k]);U[k,j,:16]=(rs[k,j]*p*(dp-(p*dp).sum(axis=1,keepdims=True))).ravel()
        return margins(z,y),J,(rs*(u-.5)).reshape(-1),U.reshape(-1,306),int(np.count_nonzero(abs(pre)<=1e-9))
    def eval_state(raw,X,split):
        z,u,_=fw(model.decode_checkpoint("B",raw),X)
        return np.column_stack((z,u))
    def exact_caps(anchor,adam):
        return core.norms(core.displacement(anchor,adam))
    results={};candidates={}
    for s,anchor in anchors.items():
        th=model.decode_checkpoint("B",anchor)
        fm,FJ,_,_,fk=jac(th,fit,fy)
        rm,RJ,route,RU,rk=jac(th,ref,ry)
        req(float(rm.min())>=b.GAMMA+b.GUARD and float(route.min())>b.GUARD,"anchor reference")
        g=-(np.exp(-np.logaddexp(0,fm))[:,None]*FJ).mean(axis=0)
        # Same fresh first Adam proposal, as exact binary64 candidate.
        avec=np.frombuffer(anchor,dtype="<f8")
        d=-.01*g/(np.sqrt(g*g)+1e-8)
        adam=np.asarray(avec+d,dtype="<f8").tobytes()
        U,L=exact_caps(anchor,adam);uf,lf=float(U),float(L)
        req(uf>0 and lf>0,"nonzero cap")
        # LP variable is normalized displacement and abs auxiliaries.
        I=np.eye(306);Z=np.zeros((1,306))
        A=np.vstack((np.hstack((I,-I)),np.hstack((-I,-I)),
                     np.hstack((Z,np.ones((1,306)))),
                     np.hstack((-uf*RJ,np.zeros_like(RJ))),
                     np.hstack((-uf*RU,np.zeros_like(RU)))))
        rhs=np.concatenate((np.zeros(612),[lf/uf],rm-(b.GAMMA+b.GUARD+1e-6),route-1e-6))
        c=np.concatenate((uf*g,np.zeros(306)))
        bounds=[(-1.,1.)]*306+[(0.,1.)]*306
        req(float(rhs.min())>=0,"zero reference feasible")
        for n,v in (("A",A),("rhs",rhs),("objective",c),("fit_J",FJ),("fit_m",fm),("reference_m",rm),("route_m",route)):arr(f"{s}_{n}.bin",v)
        counts["LP"]+=1
        lp=linprog(c,A_ub=csr_matrix(A),b_ub=rhs,bounds=bounds,method="highs-ds",options=dict(core.OPTIONS))
        info={"status":int(lp.status),"message":str(lp.message),"iterations":int(lp.nit),"shape":list(A.shape),"caps":[uf,lf],"near_kinks":[fk,rk]}
        cand={"base":anchor,"adam":adam}
        if lp.success:
            x=lp.x
            res=max(float(np.max(A@x-rhs)),float(np.max(abs(x[:306])-1)),float(np.max(-x[306:])),float(np.max(x[306:]-1)),0.)
            arr(f"{s}_lp_x.bin",x)
            info.update({"linear_gain":float(-c@x),"primal_residual":res})
            if res<=1e-8:
                r,beta=core.normalize(x[:306].copy(),U,L)
                slot=core.candidate(anchor,r,beta,Fraction(1),U,L)
                cand["LP"]=slot["raw"]
                actual=np.asarray(np.frombuffer(slot["raw"],dtype="<f8")-avec)
                info["rounded_linear_gain"]=float(-g@actual)
                info["rounded_linear_min_logit"]=float((rm+RJ@actual).min())
                info["rounded_linear_min_route"]=float((route+RU@actual).min())
        save(f"{s}_solver.json",info)
        for k,raw in cand.items():put(f"{s}_{k}_state.bin",raw)
        candidates[s]=cand;results[str(s)]={"solver":info,"states":{}}
    # All candidate states fixed before any observer forwards.
    save("candidate_release.json",{"members":dict(members),"counts":dict(counts)})
    for s,cand in candidates.items():
        for k,raw in cand.items():
            panels={}
            for split,X in (("fit",fit),("reference",ref),("k3_eval",obs),("retention",ret)):
                p=eval_state(raw,X,split);arr(f"{s}_{k}_{split}_prediction.bin",p)
                panels[split]=p
            record={}
            for split,X in (("fit",fit),("reference",ref),("k3_eval",obs),("retention",ret)):
                n=f"{s}_{k}_{split}_prediction.bin";p=np.frombuffer(pin(out/n,members[n]["sha256"]),dtype="<f8").reshape(-1,4)
                mode="retention" if split in ("reference","retention") else "k3_eval"
                y=b.labels(X,mode);sc=b.score(X,p,mode)
                record[split]={"CE":ce(margins(p[:,:2],y)),"correct":sc["correct"],"n":sc["n"],"min_logit":min(q["min_signed_logit"] for q in sc["by_q"]),"min_route":min(q["min_route_margin"] for q in sc["by_q"])}
            record["nonzero"]=raw!=cand["base"]
            record["norms"]=list(map(float,core.norms(core.displacement(cand["base"],raw))))
            results[str(s)]["states"][k]=record
        d=results[str(s)]["states"]
        for k,v in d.items():
            v["fit_gain"]=d["base"]["fit"]["CE"]-v["fit"]["CE"]
            v["observer_gain"]=d["base"]["k3_eval"]["CE"]-v["k3_eval"]["CE"]
            v["witness"]=bool(v["nonzero"] and v["fit_gain"]>1e-6 and v["reference"]["correct"]==768 and v["retention"]["correct"]==768)
        req(d["base"]["retention"]["correct"]==768,"observer baseline")
        for k,v in d.items():
            if k=="LP":req(all(x<=y for x,y in zip(v["norms"],results[str(s)]["solver"]["caps"])),"caps")
    for s,(n,h) in b.WEIGHTS.items():
        pin(H/"CP152"/(n+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(n+"_state.bin"),h)
    wins=sum(bool(v["states"].get("LP",{}).get("witness")) for v in results.values())
    verdict="PASS_SCOPED" if wins==2 else "PARTIAL_WITNESS" if wins else "UNRESOLVED_NO_FINITE_WITNESS"
    req(counts["LP"]==2 and counts["commits"]==0 and counts["model_rows"]<=16900,"budget")
    terminal={"scope":scope,"verdict":verdict,"witness_count":wins,"results":results,"counts":counts,"members":dict(members),"elapsed_s":time.monotonic()-START,"limits":["2 local selected anchors","fresh Adam not carried moments","one LP objective and full step","no global impossibility proof","K3 progress is CE not acquisition","observer same semantic cells new byte rows","external reference constraints not autonomous"],"self_qa":["exact anchors and sources","disjoint observer rows","exact caps","raw candidate seal","scalar/vector scores","original weights unchanged"]}
    save("terminal.json",terminal)
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":verdict,"results":results,"counts":counts},sort_keys=True))
if __name__=="__main__":main()
