"""CP169 activation-aware direction V01. Exact old anchors and objective.
One sparse LP per seed, full step, fresh observers only after state seal.
No model modifications, no trajectory, no new parameters or scale search.
"""
import hashlib,json,sys,time,os
from pathlib import Path
from types import ModuleType
from fractions import Fraction
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
O=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01"
START=time.monotonic()
TOL=1e-8
G=.04999+1e-10
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    b=path.read_bytes();req(sha(b)==h,"pin "+str(path));return b
def mod(path,h,name):
    m=ModuleType(name);m.__file__=str(path)
    exec(compile(pin(path,h),str(path),"exec"),m.__dict__);return m
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    pin(R/"TRIA_K3_ACTIVATION_AWARE_DIRECTION_SCIENTIFIC_DESIGN_V01_VI.md","b1b9cf8dd81bdaee4b62fd691b10f04a2de2b3e85308558bc3664d8f05de34bf")
    pin(R/"TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","afe11f7bc409a0a62c4801c46e584074043fce9b544f9a3dfb02dfccc5118255")
    b=mod(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529","base")
    core=mod(R/"TRIA_FCP01_CORE_V01.py","f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da","fcp")
    model=mod(b.H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5","model")
    model.validate_x=b.validate_continuous
    req(scipy.__version__=="1.17.1","solver version")
    parent=json.loads(pin(P/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    raw={n:pin(P/n,v["sha256"]) for n,v in parent["members"].items()}
    req(len(raw)==54 and all(len(v)==parent["members"][k]["bytes"] for k,v in raw.items()),"parent inventory")
    def ar(n,shape):return np.frombuffer(raw[n],dtype="<f8").reshape(shape)
    fit=ar("fit.bin",(192,16));ref=ar("ref.bin",(768,16))
    s=2*b.labels(ref,"retention")-1
    rs=2*np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(1)>=.5,(ref[:,:4]*ref[:,12:16]).sum(1)>=.5))-1
    def roster(split):
        def unit(s,g,c,k):
            return (int.from_bytes(hashlib.sha256(f"TRIA-K3-AAFE-V01|{s}|{g}|{c}|{k}".encode()).digest()[:8],"big")>>11)/2**53
        b.unit=unit
        return b.roster(split)
    obs=roster("k3_eval");ret=roster("retention")
    seen=set()
    for n in ("fit.bin","ref.bin","observer.bin","retention.bin"):
        v=raw[n];seen.update(v[i:i+128] for i in range(0,len(v),128))
    for dirname,h in (("TRIA_KNOWLEDGE_TRANSFER_K3_V01","1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e"),("TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01","11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2")):
        p=R/"diagnostics"/dirname
        t=json.loads(pin(p/"terminal.json",h))
        for n,v in t["members"].items():
            if n.endswith("_x.bin"):
                x=pin(p/n,v["sha256"]);seen.update(x[i:i+128] for i in range(0,len(x),128))
    for X in (obs,ret):
        b.validate_continuous(X);k={x.astype("<f8").tobytes() for x in X}
        req(len(k)==768 and not k&seen,"observer disjoint");seen|=k
    for seed,(name,h) in b.WEIGHTS.items():
        pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    O.mkdir();members={}
    def put(n,data):
        req(time.monotonic()-START<95,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(data)<=64*1024**2,"artifact cap")
        with (O/n).open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==data,"readback")
        members[n]={"bytes":len(data),"sha256":sha(data)}
    def save(n,v):put(n,b.wire(v))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    for n,X in (("fit",fit),("reference",ref),("k3_observer",obs),("retention_observer",ret)):arr(n+".bin",X)
    save("scope.json",{"parent":169,"knowledge_ids":55,"design":"b1b9cf8dd81bdaee4b62fd691b10f04a2de2b3e85308558bc3664d8f05de34bf","source":sys.argv[1],"LP_max":2,"rows_max":14976,"guard":1e-6,"envelope_tolerance":TOL,"plasticity_floor":.5})
    counts={"LP":0,"model_rows":0,"batches":0,"commits":0}
    results={};states={};bounds_by_seed={}
    for seed in (227,349):
        z=str(seed);anchor=raw[z+"_base_state.bin"];old=raw[z+"_LP_state.bin"];adam=raw[z+"_adam_state.bin"]
        U,L=core.norms(core.displacement(anchor,adam));uf,lf=float(U),float(L)
        req([uf,lf]==parent["results"][z]["solver"]["caps"],"caps")
        theta=model.decode_checkpoint("B",anchor)
        M=theta["M"];w=theta["V"][1]-theta["V"][0];C=s[:,None]*w
        base=ar(z+"_base_reference_prediction.bin",(768,4))
        f0=np.column_stack((base[:,2:],ref[:,4:8]));a=f0@M.T+theta["b"];mask=a>0;sgn=2*mask.astype(float)-1
        oldA=ar(z+"_A.bin",(2917,612));rhs=ar(z+"_rhs.bin",(2917,)).copy()
        J=-oldA[613:1381,:306]/uf;RU=-oldA[1381:,:306]/uf
        Ju=RU.reshape(768,2,306)*rs[:,:,None]
        bm=ar(z+"_reference_m.bin",(768,));br=ar(z+"_route_m.bin",(1536,))
        req(np.max(abs(bm-s*(base[:,1]-base[:,0])))<1e-10,"base margin")
        req(np.max(abs(br-(rs*(base[:,2:]-.5)).ravel()))<1e-10,"base route")
        ms=np.sum(abs(M[:,:2]),axis=1)
        # r variable normalized; actual r=uf*r.
        Ecoef=(ms*.5+1)*uf*uf
        H=uf*(abs(f0).sum(1)[:,None]+1)+ms[None,:]*uf/2+uf*uf
        risk=(C<0)&(abs(a)<=H+1e-12)
        ii,jj=np.nonzero(risk);nt=len(ii);n=613+nt
        # Preserve old LP blocks; add margin loss coefficients on v, r, t.
        rows=[];cols=[];vals=[]
        def add(i,j,v):
            if v:rows.append(int(i));cols.append(int(j));vals.append(float(v))
        for i in range(768):
            row=613+i
            add(row,612,np.sum(abs(C[i])*mask[i]*Ecoef))
            for j in range(32):
                add(row,306+240+j,uf*H[i,j]);add(row,306+272+j,uf*H[i,j])
        for i in range(1536):add(1381+i,612,uf*uf/2)
        for k,(i,j) in enumerate(zip(ii,jj)):add(613+i,613+k,abs(C[i,j]))
        A=hstack((csr_matrix(oldA),csr_matrix((2917,n-612))),format="csr")+coo_matrix((vals,(rows,cols)),shape=(2917,n)).tocsr()
        rows=[];cols=[];vals=[];extra_rhs=[]
        for j in range(16):
            for sign in (1,-1):
                k=len(extra_rhs);add(k,j,sign);add(k,612,-1);extra_rhs.append(0.)
        for k,(i,j) in enumerate(zip(ii,jj)):
            row=len(extra_rhs)
            T=M[j,:2]@Ju[i,:,:16]
            for l,v in enumerate(T):add(row,l,-sgn[i,j]*uf*v)
            for l,v in enumerate(f0[i]):add(row,16+6*j+l,-sgn[i,j]*uf*v)
            add(row,208+j,-sgn[i,j]*uf);add(row,612,Ecoef[j]);add(row,613+k,-1)
            extra_rhs.append(sgn[i,j]*a[i,j])
        A=vstack((A,coo_matrix((vals,(rows,cols)),shape=(len(extra_rhs),n)).tocsr()),format="csr")
        rhs=np.concatenate((rhs,np.asarray(extra_rhs)));c=np.concatenate((ar(z+"_objective.bin",(612,)),np.zeros(1+nt)))
        limits=[(-1.,1.)]*306+[(0.,1.)]*307+[(0.,None)]*nt
        req(A.nnz<=2500000 and n<=25189 and np.isfinite(A.data).all() and np.isfinite(rhs).all(),"matrix cap")
        req(float(rhs.min())>=0,"zero feasible")
        # Sparse, immutable solver evidence before solve.
        npz=__import__("io").BytesIO();np.savez_compressed(npz,data=A.data,indices=A.indices,indptr=A.indptr,shape=A.shape,rhs=rhs,c=c,risk_i=ii,risk_j=jj)
        put(z+"_LP_input.npz",npz.getvalue())
        counts["LP"]+=1
        opt=linprog(c,A_ub=A,b_ub=rhs,bounds=limits,method="highs-ds",options=dict(core.OPTIONS))
        info={"status":int(opt.status),"message":str(opt.message),"nit":int(opt.nit),"shape":list(A.shape),"nnz":int(A.nnz),"risk_pairs":int(nt),"caps":[uf,lf]}
        states[seed]={"base":anchor,"oldLP":old};results[z]={"solver":info}
        if not opt.success:
            save(z+"_solver.json",info);break
        x=opt.x;res=max(float(np.max(A@x-rhs)),float(np.max(abs(x[:306])-1)),float(np.max(-x[306:])),float(np.max(x[306:613]-1)),0.)
        info.update({"primal_residual":res,"linear_gain":float(-c@x)})
        arr(z+"_LP_solution.bin",x)
        if res>TOL:
            info["stop"]="PRIMAL_RESIDUAL";save(z+"_solver.json",info);break
        r,beta=core.normalize(x[:306].copy(),U,L)
        slot=core.candidate(anchor,r,beta,Fraction(1),U,L)
        delta=np.frombuffer(slot["raw"],dtype="<f8")-np.frombuffer(anchor,dtype="<f8")
        # Recompute actual bound after exact rounding, not solver auxiliary values.
        rr=float(abs(delta[:16]).max());E=(ms*.5+1)*uf*rr
        T=np.einsum("hj,rij,j->rh",M[:,:2],Ju[:,:,:16],delta[:16]) if False else ((Ju[:,:,:16]@delta[:16])@M[:,:2].T)
        T+=f0@delta[16:208].reshape(32,6).T+delta[208:240]
        hinge=np.maximum(0,-sgn*(a+T)+E[None,:])*risk
        lin=bm+J@delta
        loss1=(abs(C)*mask*E[None,:]).sum(1)
        loss2=(abs(C)*hinge).sum(1)
        loss3=H@(abs(delta[240:272])+abs(delta[272:304]))
        lower=lin-loss1-loss2-loss3
        route_lower=br+RU@delta-uf*rr/2
        info.update({"rounded_gain":float(-c[:306]@(delta/uf)),"rounded_min_bound":float(lower.min()),"rounded_min_route_bound":float(route_lower.min()),"nonzero":bool(slot["raw"]!=anchor),"actual_norms":list(map(float,core.norms(core.displacement(anchor,slot["raw"])))),"bound_loss_mean":[float(v.mean()) for v in (loss1,loss2,loss3)],"r":rr})
        arr(z+"_bound.bin",np.column_stack((lin,lower,loss1,loss2,loss3,route_lower.reshape(768,2))))
        if slot["raw"]==anchor or lower.min()<G+1e-6-TOL or route_lower.min()<1e-6-TOL:
            info["stop"]="ZERO_OR_BOUND";save(z+"_solver.json",info);break
        save(z+"_solver.json",info)
        states[seed]["aware"]=slot["raw"];bounds_by_seed[seed]=(lower,route_lower)
        for name,state in states[seed].items():put(z+"_"+name+"_state.bin",state)
    # No observer forward until all candidate bytes fixed.
    save("candidate_release.json",{"members":dict(members),"counts":dict(counts)})
    def evaluate(raw,X,split):
        z,u,cache=model._forward("B",model.decode_checkpoint("B",raw),X)
        counts["batches"]+=1;counts["model_rows"]+=len(X)
        panel=np.column_stack((z,u));m=(2*b.labels(X,split)-1)*(z[:,1]-z[:,0]);score=b.score(X,panel,split)
        return panel,cache[6]>0,{"CE":float(np.logaddexp(0,-m).mean()),"correct":score["correct"],"n":score["n"],"by_q":score["by_q"]}
    if len(bounds_by_seed)==2:
        for seed in (227,349):
            z=str(seed);results[z]["states"]={};base_masks={}
            for name,rawstate in states[seed].items():
                rec={}
                for pn,X,split in (("fit",fit,"k3_fit"),("reference",ref,"retention"),("k3_observer",obs,"k3_eval"),("retention_observer",ret,"retention")):
                    panel,mask,score=evaluate(rawstate,X,split);arr(z+"_"+name+"_"+pn+"_prediction.bin",panel)
                    if name=="base":base_masks[pn]=mask
                    score["flip_rows"]=int(np.count_nonzero(np.any(mask!=base_masks[pn],axis=1)))
                    if name=="aware" and pn=="reference":
                        m=s*(panel[:,1]-panel[:,0]);r=(rs*(panel[:,2:]-.5)).ravel();lo,rl=bounds_by_seed[seed]
                        score["envelope"]={"margin_min_slack":float((m-lo).min()),"route_min_slack":float((r-rl).min()),"margin_breaches":int(np.count_nonzero(m<lo-TOL)),"route_breaches":int(np.count_nonzero(r<rl-TOL))}
                    rec[pn]=score
                results[z]["states"][name]=rec
            d=results[z]["states"]
            for name,rec in d.items():
                rec["fit_gain"]=d["base"]["fit"]["CE"]-rec["fit"]["CE"]
                rec["observer_gain"]=d["base"]["k3_observer"]["CE"]-rec["k3_observer"]["CE"]
            req(abs(d["oldLP"]["fit_gain"]-parent["results"][z]["states"]["LP"]["fit_gain"])<1e-10,"old fit parity")
            req(d["base"]["retention_observer"]["correct"]==768,"baseline observer")
            v=d["aware"];ratio=v["fit_gain"]/d["oldLP"]["fit_gain"]
            env=v["reference"]["envelope"]
            results[z]["verdicts"]={"witness":bool(v["fit_gain"]>1e-6 and v["reference"]["correct"]==768 and v["retention_observer"]["correct"]==768),"observer_gain":bool(v["observer_gain"]>1e-6),"plasticity_ratio":ratio,"plasticity_floor":bool(ratio>=.5),"envelope":bool(env["margin_breaches"]==0 and env["route_breaches"]==0)}
    for seed,(name,h) in b.WEIGHTS.items():
        pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    req(counts["LP"]<=2 and counts["model_rows"]<=14976 and counts["commits"]==0,"budget")
    if len(bounds_by_seed)!=2:verdict="UNRESOLVED_SOLVER_OR_ZERO_BOUND"
    else:
        v=[x["verdicts"] for x in results.values()]
        verdict="PASS_SCOPED" if all(x["witness"] and x["observer_gain"] and x["plasticity_floor"] and x["envelope"] for x in v) else "PARTIAL_OR_FAIL_SCOPED"
    terminal={"verdict":verdict,"results":results,"counts":counts,"source":sys.argv[1],"parent_members":54,"members":dict(members),"elapsed_s":time.monotonic()-START,"limits":["two local anchors, one candidate each","conservative real-arithmetic bound, not formal FP64 certificate","fresh byte rows same semantic cells","50% floor is design choice","single-step progress not full acquisition"]}
    save("terminal.json",terminal)
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":verdict,"counts":counts},sort_keys=True))
if __name__=="__main__":main()
