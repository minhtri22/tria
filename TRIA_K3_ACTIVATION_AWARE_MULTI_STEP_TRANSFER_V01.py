"""CP170 continuation: eight total steps per seed incl sealed AAF step1.
14 new LP max, same caps per step, relinearize, no scale search.
Stop per seed on solver/bound/reference failure or fit gain <=1e-6.
Seal both trajectories before any fresh observer evaluation.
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
P=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01"
O=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01"
START=time.monotonic()
G=.04999+1e-10
TOL=1e-8
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    x=path.read_bytes();req(sha(x)==h,"pin "+str(path));return x
def mod(path,h,name):
    m=ModuleType(name);m.__file__=str(path);exec(compile(pin(path,h),str(path),"exec"),m.__dict__);return m
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    pin(R/"TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01.py","dadd35c682205aa00d33e9a6420913c18b74c920ab83c83307488567a8ae9941")
    pin(R/"TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","ed93fd7b51652e5043bd4c1f505f6eda66da0c2c1bc7f95bfae5b6732d5770ab")
    b=mod(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529","base")
    core=mod(R/"TRIA_FCP01_CORE_V01.py","f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da","fcp")
    model=mod(b.H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5","model")
    model.validate_x=b.validate_continuous
    req(scipy.__version__=="1.17.1","solver version")
    parent=json.loads(pin(P/"terminal.json","69194e7917e003aed2576a6ef8146b11b471d2bb7bea19e8ebeaf3922cbb64fc"))
    raw={n:pin(P/n,v["sha256"]) for n,v in parent["members"].items()}
    req(len(raw)==44 and all(len(v)==parent["members"][k]["bytes"] for k,v in raw.items()),"inventory")
    req(all(parent["members"][k]==v for k,v in json.loads(raw["candidate_release.json"])["members"].items()),"parent release")
    def ar(n,shape):return np.frombuffer(raw[n],dtype="<f8").reshape(shape)
    fit=ar("fit.bin",(192,16));ref=ar("reference.bin",(768,16));fy=b.labels(fit,"k3_fit");ry=b.labels(ref,"retention")
    s=2*ry-1
    rs=2*np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(1)>=.5,(ref[:,:4]*ref[:,12:16]).sum(1)>=.5))-1
    def roster(split):
        def unit(s,g,c,k):return (int.from_bytes(hashlib.sha256(f"TRIA-K3-AAM-V01|{s}|{g}|{c}|{k}".encode()).digest()[:8],"big")>>11)/2**53
        b.unit=unit;return b.roster(split)
    obs=roster("k3_eval");ret=roster("retention");seen=set()
    for n in ("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"):
        v=raw[n];seen.update(v[i:i+128] for i in range(0,len(v),128))
    for dirname,h,ns in (("TRIA_KNOWLEDGE_TRANSFER_K3_V01","1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e",None),("TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01","11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2",None),("TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52",("fit.bin","ref.bin","observer.bin","retention.bin"))):
        d=R/"diagnostics"/dirname;t=json.loads(pin(d/"terminal.json",h))
        for n,v in t["members"].items():
            if (n in ns if ns is not None else n.endswith("_x.bin")):
                x=pin(d/n,v["sha256"]);seen.update(x[i:i+128] for i in range(0,len(x),128))
    for X in (obs,ret):
        b.validate_continuous(X);k={x.astype("<f8").tobytes() for x in X};req(len(k)==768 and not k&seen,"observer disjoint");seen|=k
    D=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
    dt=json.loads(pin(D/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    def original_pins():
        for seed,(name,h) in b.WEIGHTS.items():
            pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    original_pins();O.mkdir();members={}
    def put(n,data):
        req(time.monotonic()-START<95,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(data)<=64*1024**2,"artifact cap")
        with (O/n).open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==data,"readback");members[n]={"bytes":len(data),"sha256":sha(data)}
    def save(n,v):put(n,b.wire(v))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    save("scope.json",{"parent":170,"knowledge_ids":57,"source":sys.argv[1],"total_horizon":8,"inherited_steps_per_seed":1,"max_new_LP":14,"max_forward_rows":43008,"per_step_caps":"fixed CP170 exact caps","fit_gain_min":1e-6,"retention_all_states":768,"acquisition":{"overall":.95,"per_q":.90,"baseline_gain":.05},"observer":"after trajectory seal only; same semantic cells, disjoint bytes","tolerance":TOL})
    for n,X in (("fit",fit),("reference",ref),("k3_observer",obs),("retention_observer",ret)):arr(n+".bin",X)
    counts={"LP":0,"model_rows":0,"batches":0,"new_copy_commits":0}
    def fw(theta,X):
        counts["model_rows"]+=len(X);counts["batches"]+=1
        return model._forward("B",theta,X)
    def margins(z,y):return (2*y-1)*(z[:,1]-z[:,0])
    def ce(m):return float(np.logaddexp(0,-m).mean())
    def jac(theta,X,y,cached):
        z,u,(x,l,r,p,f,_,pre,h)=cached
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
    def solve(z,anchor,U,L,theta,fc,rc):
        uf,lf=float(U),float(L)
        M=theta["M"];w=theta["V"][1]-theta["V"][0];C=s[:,None]*w
        f0=rc[2][4];a=rc[2][6];mask=a>0;sgn=2*mask.astype(float)-1
        fm,FJ,_,_,_=jac(theta,fit,fy,fc)
        bm,J,br,RU,_=jac(theta,ref,ry,rc)
        Ju=RU.reshape(768,2,306)*rs[:,:,None]
        g=-(np.exp(-np.logaddexp(0,fm))[:,None]*FJ).mean(axis=0)
        I=np.eye(306);Z=np.zeros((1,306))
        oldA=np.vstack((np.hstack((I,-I)),np.hstack((-I,-I)),np.hstack((Z,np.ones((1,306)))),np.hstack((-uf*J,np.zeros_like(J))),np.hstack((-uf*RU,np.zeros_like(RU)))))
        rhs=np.concatenate((np.zeros(612),[lf/uf],bm-G-1e-6,br-1e-6))
        c0=np.concatenate((uf*g,np.zeros(306)))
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
        rhs=np.concatenate((rhs,np.asarray(extra_rhs)));c=np.concatenate((c0,np.zeros(1+nt)))
        limits=[(-1.,1.)]*306+[(0.,1.)]*307+[(0.,None)]*nt
        req(A.nnz<=2500000 and n<=25189 and np.isfinite(A.data).all() and np.isfinite(rhs).all(),"matrix cap")
        req(float(rhs.min())>=0,"zero feasible")
        # Sparse, immutable solver evidence before solve.
        npz=__import__("io").BytesIO();np.savez_compressed(npz,data=A.data,indices=A.indices,indptr=A.indptr,shape=A.shape,rhs=rhs,c=c,risk_i=ii,risk_j=jj)
        put(z+"_LP_input.npz",npz.getvalue())
        counts["LP"]+=1
        opt=linprog(c,A_ub=A,b_ub=rhs,bounds=limits,method="highs-ds",options=dict(core.OPTIONS))
        info={"status":int(opt.status),"message":str(opt.message),"nit":int(opt.nit),"shape":list(A.shape),"nnz":int(A.nnz),"risk_pairs":int(nt),"caps":[uf,lf]}
        if not opt.success:
            save(z+"_solver.json",info);return None,info,None,None
        x=opt.x;res=max(float(np.max(A@x-rhs)),float(np.max(abs(x[:306])-1)),float(np.max(-x[306:])),float(np.max(x[306:613]-1)),0.)
        info.update({"primal_residual":res,"linear_gain":float(-c@x)})
        arr(z+"_LP_solution.bin",x)
        if res>TOL:
            info["stop"]="PRIMAL_RESIDUAL";save(z+"_solver.json",info);return None,info,None,None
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
            info["stop"]="ZERO_OR_BOUND";save(z+"_solver.json",info);return None,info,None,None
        save(z+"_solver.json",info)
        return slot["raw"],info,lower,route_lower
    def panel(cache):return np.column_stack((cache[0],cache[1]))
    def measure(X,p,split):
        sc=b.score(X,p,split);return {"CE":ce(margins(p[:,:2],b.labels(X,split))),"correct":sc["correct"],"n":sc["n"],"by_q":sc["by_q"]}
    results={};trajectories={}
    for seed in (227,349):
        z=str(seed);base=raw[z+"_base_state.bin"];anchor=raw[z+"_aware_state.bin"]
        adam=pin(D/(z+"_adam_state.bin"),dt["members"][z+"_adam_state.bin"]["sha256"])
        U,L=core.norms(core.displacement(base,adam));req([float(U),float(L)]==parent["results"][z]["solver"]["caps"],"caps")
        req(all(x<=y for x,y in zip(core.norms(core.displacement(base,anchor)),(U,L))),"inherited caps")
        tr=[base,anchor];recs=[];attempts=[]
        for step,name in ((0,"base"),(1,"aware")):
            pf=ar(z+"_"+name+"_fit_prediction.bin",(192,4));pr=ar(z+"_"+name+"_reference_prediction.bin",(768,4))
            recs.append({"step":step,"sha256":sha(tr[step]),"fit":measure(fit,pf,"k3_fit"),"reference":measure(ref,pr,"retention")})
            req(recs[-1]["reference"]["correct"]==768,"inherited retention");put(z+f"_W{step}_state.bin",tr[step])
        req(recs[0]["fit"]["CE"]-recs[1]["fit"]["CE"]>1e-6,"inherited gain")
        theta=model.decode_checkpoint("B",anchor);fc=fw(theta,fit);rc=fw(theta,ref)
        req(np.max(abs(panel(fc)-ar(z+"_aware_fit_prediction.bin",(192,4))))<1e-10 and np.max(abs(panel(rc)-ar(z+"_aware_reference_prediction.bin",(768,4))))<1e-10,"anchor parity")
        stop="HORIZON"
        for step in range(2,9):
            prefix=z+f"_W{step}"
            candidate,info,lo,rl=solve(prefix,anchor,U,L,theta,fc,rc)
            attempts.append({"step":step,"solver":info})
            if candidate is None:stop="SOLVER_OR_BOUND";break
            put(prefix+"_candidate.bin",candidate)
            th=model.decode_checkpoint("B",candidate);f2=fw(th,fit);r2=fw(th,ref);pf=panel(f2);pr=panel(r2)
            arr(prefix+"_fit_prediction.bin",pf);arr(prefix+"_reference_prediction.bin",pr)
            fm=measure(fit,pf,"k3_fit");rm=measure(ref,pr,"retention")
            m=margins(pr[:,:2],ry);r=(rs*(pr[:,2:]-.5)).ravel()
            env={"margin_breaches":int(np.count_nonzero(m<lo-TOL)),"route_breaches":int(np.count_nonzero(r<rl-TOL)),"min_margin_slack":float((m-lo).min()),"min_route_slack":float((r-rl).min())}
            gain=recs[-1]["fit"]["CE"]-fm["CE"];flip=int(np.count_nonzero(np.any((r2[2][6]>0)!=(rc[2][6]>0),axis=1)))
            attempts[-1].update({"gain":gain,"reference":rm["correct"],"envelope":env,"flip_rows":flip})
            if env["margin_breaches"] or env["route_breaches"]:stop="ENVELOPE_BREACH";break
            if rm["correct"]!=768:stop="REFERENCE_FAIL";break
            if gain<=1e-6:stop="FIT_STAGNATION";break
            counts["new_copy_commits"]+=1
            tr.append(candidate);recs.append({"step":step,"sha256":sha(candidate),"fit":fm,"reference":rm,"fit_gain":gain,"envelope":env,"flip_rows":flip})
            anchor=candidate;theta=th;fc=f2;rc=r2
        trajectories[seed]=tr;results[z]={"stop":stop,"committed_total":len(tr)-1,"attempts":attempts,"states":recs}
    save("trajectory_release.json",{"members":dict(members),"counts":dict(counts),"trajectories":{str(s):[sha(x) for x in tr] for s,tr in trajectories.items()}})
    for seed,tr in trajectories.items():
        z=str(seed);recs=results[z]["states"]
        for step,state in enumerate(tr):
            th=model.decode_checkpoint("B",state)
            for n,X,split in (("k3_observer",obs,"k3_eval"),("retention_observer",ret,"retention")):
                pp=panel(fw(th,X));arr(z+f"_W{step}_"+n+"_prediction.bin",pp);recs[step][n]=measure(X,pp,split)
        first,last=recs[0],recs[-1];req(first["retention_observer"]["correct"]==768,"baseline observer")
        preserved=all(x["retention_observer"]["correct"]==768 and x["reference"]["correct"]==768 for x in recs)
        acq=not b.enough(first["k3_observer"]) and b.enough(last["k3_observer"]) and (last["k3_observer"]["correct"]-first["k3_observer"]["correct"])/768>=.05
        results[z]["verdicts"]={"all_states_preserved":preserved,"horizon_complete":len(tr)==9,"acquired":bool(acq),"observer_CE_gain":first["k3_observer"]["CE"]-last["k3_observer"]["CE"],"joint":bool(acq and preserved)}
    original_pins();req(counts["LP"]<=14 and counts["new_copy_commits"]<=14 and counts["model_rows"]<=43008,"budget")
    v=[x["verdicts"] for x in results.values()]
    repeat=all(x["all_states_preserved"] and x["horizon_complete"] and x["observer_CE_gain"]>1e-6 for x in v);joint=all(x["joint"] for x in v)
    terminal={"verdict":"JOINT_ACQUISITION_PASS_SCOPED" if joint else "REPEATED_PRESERVATION_PASS_ACQUISITION_NOT_ESTABLISHED" if repeat else "PARTIAL_OR_UNRESOLVED","repeated_preservation":repeat,"joint_acquisition":joint,"results":results,"counts":counts,"members":dict(members),"parent_members":44,"elapsed_s":time.monotonic()-START,"source":sys.argv[1],"limits":["eight total including inherited step; fixed caps","two selected anchors, same task, new byte rows","no matched fresh competing trajectory; prior FPT not matched","reference supervision, not autonomous","no global inference from short horizon"]}
    save("terminal.json",terminal);print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":terminal["verdict"],"counts":counts},sort_keys=True))
if __name__=="__main__":main()
