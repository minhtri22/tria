"""CMT V01 — exact CP176 continuation, CP174 envelope and CE objective.
Eight new attempts per seed maximum; no repeats or scale search.
All accepted trajectories sealed before fresh observer evaluation.
"""
import hashlib,json,sys,time,os,io
from pathlib import Path
from types import ModuleType
from fractions import Fraction
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01"
O=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01"
C=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01"
START=time.monotonic()
G=.04999+1e-10;TOL=1e-8
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    x=path.read_bytes();req(sha(x)==h,"pin "+str(path));return x
def mod(path,h,name):
    m=ModuleType(name);m.__file__=str(path);exec(compile(pin(path,h),str(path),"exec"),m.__dict__);return m
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01.py","ea00ae88603131fd4827118406ee73eeeed4cc343659340652e8b277072f9b7b")
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","940ce65ef2392a51ab800592c89d12cf1ed751067c167af3880d2b872afd3091")
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_SCIENTIFIC_DESIGN_V01_VI.md","6f0ccab57f2dc9567a4e76b6305db2201b9b3856995b92263c556181c2b5d36d")
    pin(R/"TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","81f407a5b45b92de761db1833b9c5a1d32e5fef7fbd5e41d03617f437504c0d5")
    pin(R/"TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01.py","955359b6e3c3e4d6b6f9bf79656d383554821c470afff0ce57fe220432b4f382")
    b=mod(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529","base")
    core=mod(R/"TRIA_FCP01_CORE_V01.py","f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da","fcp")
    model=mod(b.H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5","model")
    model.validate_x=b.validate_continuous;req(scipy.__version__=="1.17.1","solver version")
    parent=json.loads(pin(P/"terminal.json","3728fadfa022ab81300e3e0e33638024276b1472cec365225aa47b4a1a7a9b53"))
    raw={n:pin(P/n,v["sha256"]) for n,v in parent["members"].items()}
    req(len(raw)==113 and all(len(x)==parent["members"][n]["bytes"] for n,x in raw.items()),"inventory")
    req(all(parent["members"][k]==v for k,v in json.loads(raw["trajectory_release.json"])["members"].items()),"release")
    def ar(n,shape):return np.frombuffer(raw[n],dtype="<f8").reshape(shape)
    fit=ar("fit.bin",(192,16));ref=ar("reference.bin",(768,16));fy=b.labels(fit,"k3_fit");ry=b.labels(ref,"retention")
    cp=json.loads(pin(C/"terminal.json","3d6ed2ae44542d202c4e0cd780d15875058292fcf14041fa4660a0a6bd95b7ea"))
    cr={n:pin(C/n,v["sha256"]) for n,v in cp["members"].items()}
    req(len(cr)==32 and all(len(x)==cp["members"][n]["bytes"] for n,x in cr.items()) and cp["verdict"]=="PASS_SCOPED","CP176 inventory")
    release=json.loads(cr["candidate_release.json"])
    req(all(cp["members"][k]==v for k,v in release["members"].items()) and release["eligible"]==[227,349],"CP176 release")
    req(cr["fit.bin"]==raw["fit.bin"] and cr["reference.bin"]==raw["reference.bin"],"same data")
    def roster(split):
        def unit(s,g,c,k):return (int.from_bytes(hashlib.sha256(f"TRIA-K3-CMT-V01|{s}|{g}|{c}|{k}".encode()).digest()[:8],"big")>>11)/2**53
        b.unit=unit;return b.roster(split)
    obs=roster("k3_eval");ret=roster("retention");seen=set()
    for n in ("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"):
        x=raw[n];seen.update(x[i:i+128] for i in range(0,len(x),128))
    for dirname,h,ns in (("TRIA_KNOWLEDGE_TRANSFER_K3_V01","1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e",None),("TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01","11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2",None),("TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52",("fit.bin","ref.bin","observer.bin","retention.bin")),("TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01","69194e7917e003aed2576a6ef8146b11b471d2bb7bea19e8ebeaf3922cbb64fc",("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"))):
        d=R/"diagnostics"/dirname;t=json.loads(pin(d/"terminal.json",h))
        for n,v in t["members"].items():
            if (n in ns if ns is not None else n.endswith("_x.bin")):
                x=pin(d/n,v["sha256"]);seen.update(x[i:i+128] for i in range(0,len(x),128))
    for n in ("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"):
        x=cr[n];seen.update(x[i:i+128] for i in range(0,len(x),128))
    for X in (obs,ret):
        b.validate_continuous(X);k={x.astype("<f8").tobytes() for x in X};req(len(k)==768 and not k&seen,"observer overlap");seen|=k
    D=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
    dt=json.loads(pin(D/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    def original_pins():
        for seed,(name,h) in b.WEIGHTS.items():
            pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    original_pins();O.mkdir();members={}
    def put(n,data):
        req(time.monotonic()-START<240,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(data)<=128*1024**2,"artifact cap")
        with (O/n).open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==data,"readback");members[n]={"bytes":len(data),"sha256":sha(data)}
    def save(n,v):put(n,b.wire(v))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    save("scope.json",{"parent":176,"knowledge_ids":63,"source":sys.argv[1],"max_new_steps_per_seed":8,"max_LP":16,"max_rows":48000,"max_copy_commits":16,"chord_error":1e-4,"segment_cap":512,"nnz_cap":2500000,"artifact_cap":134217728,"gain_floor":1e-6,"tol":TOL,"observer_salt":"TRIA-K3-CMT-V01","acquisition":{"overall":.95,"each_q":.90,"gain_pp":.05,"baseline":"CP171 W0 on fresh observer"},"no_retry":True})
    for n,X in (("fit",fit),("reference",ref),("k3_observer",obs),("retention_observer",ret)):arr(n+".bin",X)
    counts={"LP":0,"model_rows":0,"batches":0,"commits":0}
    def fw(theta,X):
        req(counts["model_rows"]+len(X)<=48000,"forward budget")
        counts["model_rows"]+=len(X);counts["batches"]+=1
        return model._forward("B",theta,X)
    def margins(z,y):return (2*y-1)*(z[:,1]-z[:,0])
    def ce(m):return np.logaddexp(0,-m)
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

    def envelope(theta,X,y,cache,U):
        m,J,br,RU,_=jac(theta,X,y,cache)
        rs=2*np.column_stack(((X[:,:4]*X[:,8:12]).sum(1)>=.5,(X[:,:4]*X[:,12:16]).sum(1)>=.5))-1
        Ju=RU.reshape(len(X),2,306)*rs[:,:,None]
        M=theta["M"];w=theta["V"][1]-theta["V"][0];C=(2*y-1)[:,None]*w
        f=cache[2][4];a=cache[2][6];mask=a>0;sgn=2*mask.astype(float)-1;ms=abs(M[:,:2]).sum(1)
        E=(ms*.5+1)*U*U;H=U*(abs(f).sum(1)[:,None]+1)+ms[None,:]*U/2+U*U
        risk=(C<0)&(abs(a)<=H+1e-12)
        return dict(m=m,J=J,br=br,RU=RU,Ju=Ju,M=M,C=C,f=f,a=a,mask=mask,sgn=sgn,E=E,H=H,risk=risk)
    def recompute(e,D,U):
        rr=float(abs(D[:16]).max());E=e["E"]*(rr/U)
        T=(e["Ju"][:,:,:16]@D[:16])@e["M"][:,:2].T
        T+=e["f"]@D[16:208].reshape(32,6).T+D[208:240]
        hinge=np.maximum(0,-e["sgn"]*(e["a"]+T)+E)*e["risk"]
        loss1=(abs(e["C"])*e["mask"]*E).sum(1)
        loss2=(abs(e["C"])*hinge).sum(1)
        loss3=e["H"]@(abs(D[240:272])+abs(D[272:304]))
        return e["m"]+e["J"]@D-loss1-loss2-loss3,e["br"]+e["RU"]@D-U*rr/2
    def mesh(m,lo,hi):
        knots=sorted(set([float(lo),float(m),float(hi)]+([0.] if lo<0<hi else [])))
        segments=[]
        def split(l,h):
            k=min(abs(l),abs(h)) if l*h>0 else 0.
            exp=float(np.exp(-k));curv=exp/(1+exp)**2
            if curv*(h-l)**2/8>1e-4:
                mid=l+(h-l)/2;req(l<mid<h,"mesh resolution")
                split(l,mid);split(mid,h)
            else:
                req(len(segments)<512,"segment cap")
                vl,vh=float(ce(l)),float(ce(h))
                slope=(vh-vl)/(h-l);segments.append((l,h,slope,vl-slope*l))
        for l,h in zip(knots,knots[1:]):split(l,h)
        req(segments and all(np.isfinite(x).all() for x in segments),"mesh finite")
        ss=np.array(segments);req((np.diff(ss[:,2])>=-TOL).all() and (ss[:,2]<=TOL).all(),"chord slope")
        req(abs(float((ss[:,2]*m+ss[:,3]).max())-float(ce(m)))<=TOL,"anchor interpolation")
        return ss
    def chord(meshes,B):
        out=[]
        for ss,m in zip(meshes,B):
            req(ss[0,0]-TOL<=m<=ss[-1,1]+TOL,"chord domain")
            out.append(float((ss[:,2]*m+ss[:,3]).max()))
        out=np.array(out);req(float((ce(B)-out).max())<=TOL,"chord sound")
        return out
    def build(fe,re,U,L):
        # Same normalized D,v,r as CP170. New hinge variables only for fit.
        ri,rj=np.nonzero(re["risk"]);fi,fj=np.nonzero(fe["risk"])
        nr,nf=len(ri),len(fi);fstart=613+nr;bstart=fstart+nf;estart=bstart+192;n=estart+192
        rows=[];cols=[];vals=[];rhs=[]
        def row(terms,lim):
            k=len(rhs)
            for col,value in terms:
                if value:rows.append(k);cols.append(int(col));vals.append(float(value))
            rhs.append(float(lim))
        for j in range(306):
            for sign in (1,-1):row([(j,sign),(306+j,-1)],0)
        row([(306+j,1.) for j in range(306)],L/U)
        for j in range(16):
            for sign in (1,-1):row([(j,sign),(612,-1.)],0)
        def mrow(e,i,ii,jj,start,extra=()):
            out=list(enumerate(-U*e["J"][i]))+[(612,float(np.sum(abs(e["C"][i])*e["mask"][i]*e["E"])))]
            for j in range(32):out.extend(((546+j,U*e["H"][i,j]),(578+j,U*e["H"][i,j])))
            out.extend((start+k,abs(e["C"][i,jj[k]])) for k in np.flatnonzero(ii==i))
            return out+list(extra)
        def hinges(e,ii,jj,start):
            for k,(i,j) in enumerate(zip(ii,jj)):
                s=e["sgn"][i,j];T=e["M"][j,:2]@e["Ju"][i,:,:16]
                terms=list(enumerate(-s*U*T))+[(16+6*j+l,-s*U*v) for l,v in enumerate(e["f"][i])]+[(208+j,-s*U),(612,e["E"][j]),(start+k,-1.)]
                row(terms,s*e["a"][i,j])
        for i in range(768):row(mrow(re,i,ri,rj,613),re["m"][i]-G-1e-6)
        for i in range(1536):row(list(enumerate(-U*re["RU"][i]))+[(612,U*U/2)],re["br"][i]-1e-6)
        hinges(re,ri,rj,613);hinges(fe,fi,fj,fstart)
        A=np.minimum(U*abs(fe["J"]).sum(1),L*abs(fe["J"]).max(1))
        Tmax=U*(abs(fe["f"]).sum(1)[:,None]+1)+abs(fe["M"][:,:2]).sum(1)[None,:]*U/2
        PP=(abs(fe["C"])*fe["mask"]*fe["E"]).sum(1)+(abs(fe["C"])*fe["risk"]*np.maximum(0,-abs(fe["a"])+Tmax+fe["E"])).sum(1)+2*U*fe["H"].sum(1)
        pad=1e-9*(1+abs(fe["m"])+A+PP);lo=fe["m"]-A-PP-pad;hi=fe["m"]+A+pad
        meshes=[]
        for i in range(192):
            row(mrow(fe,i,fi,fj,fstart,[(bstart+i,1.)]),fe["m"][i])
            ss=mesh(fe["m"][i],lo[i],hi[i]);meshes.append(ss)
            for l,h,k,v in ss:row([(bstart+i,k),(estart+i,-1.)],-v)
        mat=coo_matrix((vals,(rows,cols)),shape=(len(rhs),n)).tocsr()
        lim=[(-1.,1.)]*306+[(0.,1.)]*307+[(0.,None)]*(nr+nf)+list(zip(lo,hi))+[(0.,None)]*192
        c=np.zeros(n);c[estart:]=1/192
        rhs=np.array(rhs);req(mat.nnz<=2500000 and np.isfinite(mat.data).all() and np.isfinite(rhs).all(),"sparse cap")
        zero=np.zeros(n);zero[bstart:estart]=fe["m"];zero[estart:]=ce(fe["m"])
        req(float((mat@zero-rhs).max())<=TOL,"zero feasibility")
        return mat,rhs,c,lim,meshes,{"ref_risk":nr,"fit_risk":nf,"chords":sum(map(len,meshes)),"max_segments":max(map(len,meshes)),"shape":list(mat.shape),"nnz":int(mat.nnz)}
    def panel(c):return np.column_stack((c[0],c[1]))
    def measure(X,p,split):
        sc=b.score(X,p,split);return {"CE":float(ce(margins(p[:,:2],b.labels(X,split))).mean()),"correct":sc["correct"],"by_q":sc["by_q"]}
    results={};states={};original={}
    for seed,oldstep in ((227,7),(349,4)):
        z=str(seed);base=cr[z+"_candidate.bin"];req(cp["results"][z]["witness"] is True,"parent witness")
        req(sha(base)=={"227":"e019481c9fa6c564baca43a44f1aa1708d6d7a3b561f4795ed00d360fca5e62b","349":"c231ac0476bd01ad5d38ce5ede99223a17b6c58fb549773908277440346a61f5"}[z],"exact COF anchor")
        original[seed]=raw[z+"_W0_state.bin"]
        d0=pin(D/(z+"_base_state.bin"),dt["members"][z+"_base_state.bin"]["sha256"])
        ad=pin(D/(z+"_adam_state.bin"),dt["members"][z+"_adam_state.bin"]["sha256"])
        U,L=core.norms(core.displacement(d0,ad));uf,lf=float(U),float(L)
        req([uf,lf]==parent["results"][z]["attempts"][-1]["solver"]["caps"],"caps")
        th=model.decode_checkpoint("B",base);fc=fw(th,fit);rc=fw(th,ref)
        req(np.max(abs(panel(fc)-np.frombuffer(cr[z+"_candidate_fit_prediction.bin"],dtype="<f8").reshape(192,4)))<1e-10 and np.max(abs(panel(rc)-np.frombuffer(cr[z+"_candidate_reference_prediction.bin"],dtype="<f8").reshape(768,4)))<1e-10,"anchor parity")
        put(z+"_W0_state.bin",base)
        states[seed]=[base];rec={"attempts":[],"states":[{"step":0,"sha256":sha(base),"fit":measure(fit,panel(fc),"k3_fit"),"reference":measure(ref,panel(rc),"retention")}],"caps":[uf,lf],"stop":"HORIZON"}
        results[z]=rec
        for step in range(1,9):
            prefix=z+f"_W{step}";fe=envelope(th,fit,fy,fc,uf);re=envelope(th,ref,ry,rc,uf)
            if not ((re["m"]>=G+1e-6).all() and (re["br"]>=1e-6).all()):
                rec["stop"]="REFERENCE_BASELINE";break
            mat,rhs,c,lim,meshes,info=build(fe,re,uf,lf)
            buf=io.BytesIO();np.savez_compressed(buf,data=mat.data,indices=mat.indices,indptr=mat.indptr,shape=mat.shape,rhs=rhs,c=c,limits=np.array([[float("-inf") if l is None else l,float("inf") if h is None else h] for l,h in lim]),mesh=np.concatenate(meshes),mesh_counts=np.array(list(map(len,meshes))))
            put(prefix+"_LP_input.npz",buf.getvalue())
            baseline=float(ce(fe["m"]).mean());info["base_fit_CE"]=baseline
            att={"step":step,"parent_sha256":sha(base),"solver":info,"accepted":False};rec["attempts"].append(att)
            counts["LP"]+=1;req(counts["LP"]<=16,"LP budget")
            opt=linprog(c,A_ub=mat,b_ub=rhs,bounds=lim,method="highs-ds",options=dict(core.OPTIONS))
            info.update({"status":int(opt.status),"message":str(opt.message),"nit":int(opt.nit)})
            if not opt.success:
                rec["stop"]="SOLVER";save(prefix+"_solver.json",info);break
            x=opt.x;res=max(float((mat@x-rhs).max()),max(max(0.,l-v if l is not None else 0.,v-h if h is not None else 0.) for v,(l,h) in zip(x,lim)))
            info.update({"primal_residual":res,"LP_gain":baseline-float(c@x)})
            arr(prefix+"_LP_solution.bin",x)
            if res>TOL:
                rec["stop"]="RESIDUAL";save(prefix+"_solver.json",info);break
            rr,beta=core.normalize(x[:306].copy(),U,L);slot=core.candidate(base,rr,beta,Fraction(1),U,L)
            new=slot["raw"];d=np.frombuffer(new,dtype="<f8")-np.frombuffer(base,dtype="<f8")
            B,_=recompute(fe,d,uf);RB,RR=recompute(re,d,uf)
            E=chord(meshes,B);cert=baseline-float(E.mean());exact=baseline-float(ce(B).mean())
            info.update({"cert":cert,"softplus_bound_gain":exact,"chord_gap":exact-cert,"min_ref_bound":float(RB.min()),"min_route_bound":float(RR.min()),"norms":list(map(float,core.norms(core.displacement(base,new)))),"nonzero":new!=base})
            arr(prefix+"_fit_bounds.bin",np.column_stack((fe["m"],B,E,ce(B))))
            arr(prefix+"_reference_bounds.bin",np.column_stack((RB,RR.reshape(768,2))))
            put(prefix+"_candidate.bin",new);save(prefix+"_solver.json",info)
            if new==base or cert<=1e-6 or RB.min()<G+1e-6-TOL or RR.min()<1e-6-TOL:
                rec["stop"]="NO_POSITIVE_CERT_OR_BOUND";break
            ntheta=model.decode_checkpoint("B",new);nf=fw(ntheta,fit);nr=fw(ntheta,ref)
            npf,npr=panel(nf),panel(nr);arr(prefix+"_fit_prediction.bin",npf);arr(prefix+"_reference_prediction.bin",npr)
            fm=margins(npf[:,:2],fy);rm=margins(npr[:,:2],ry)
            rs=2*np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(1)>=.5,(ref[:,:4]*ref[:,12:16]).sum(1)>=.5))-1
            route=(rs*(npr[:,2:]-.5)).ravel()
            gain=baseline-float(ce(fm).mean());mr=measure(ref,npr,"retention");mf=measure(fit,npf,"k3_fit")
            check={"actual_gain":gain,"actual_minus_cert":gain-cert,"actual_minus_softplus_bound":gain-exact,"fit_breaches":int((fm<B-TOL).sum()),"reference_breaches":int((rm<RB-TOL).sum()),"route_breaches":int((route<RR-TOL).sum()),"reference_correct":mr["correct"]}
            att["check"]=check
            if not (gain>=cert-TOL and not any(check[k] for k in ("fit_breaches","reference_breaches","route_breaches"))):
                rec["stop"]="ENVELOPE_MISMATCH";break
            if not (gain>1e-6 and mr["correct"]==768):
                rec["stop"]="FIT_OR_REFERENCE";break
            counts["commits"]+=1;att["accepted"]=True
            states[seed].append(new);rec["states"].append({"step":step,"sha256":sha(new),"fit":mf,"reference":mr})
            base,th,fc,rc=new,ntheta,nf,nr
    save("trajectory_release.json",{"members":dict(members),"counts":dict(counts),"trajectories":{str(k):[sha(x) for x in v] for k,v in states.items()},"results":results})
    def observe(seed,tag,state):
        theta=model.decode_checkpoint("B",state);out={}
        for pn,X,split in (("K3",obs,"k3_eval"),("retention",ret,"retention")):
            pp=panel(fw(theta,X));arr(str(seed)+"_"+tag+"_"+pn+"_prediction.bin",pp);out[pn]=measure(X,pp,split)
        return out
    for seed,trajectory in states.items():
        rec=results[str(seed)];ref0=observe(seed,"CP171_W0",original[seed]);rec["original_baseline"]=ref0
        for j,state in enumerate(trajectory):
            rec["states"][j]["observer"]=observe(seed,f"W{j}",state)
        first=rec["states"][0]["observer"];last=rec["states"][-1]["observer"]
        rec["observer_gain"]=first["K3"]["CE"]-last["K3"]["CE"]
        rec["retention_all"]=all(v["observer"]["retention"]["correct"]==768 and v["reference"]["correct"]==768 for v in rec["states"]) and ref0["retention"]["correct"]==768
        rec["acquisition"]=bool(rec["retention_all"] and last["K3"]["correct"]>=.95*768 and all(x["correct"]>=.90*192 for x in last["K3"]["by_q"]) and last["K3"]["correct"]-ref0["K3"]["correct"]>=.05*768)
        rec["progress"]=bool(len(trajectory)>1 and rec["retention_all"] and rec["observer_gain"]>1e-6 and rec["stop"]!="ENVELOPE_MISMATCH")
    original_pins();req(counts["LP"]<=16 and counts["model_rows"]<=48000 and counts["commits"]<=16,"budget")
    joint=all(v["acquisition"] for v in results.values());progress=all(v["progress"] for v in results.values())
    verdict="PASS_SCOPED" if joint else "PARTIAL_OR_UNRESOLVED" if progress else "NO_JOINT_PROGRESS"
    save("terminal.json",{"parent":176,"verdict":verdict,"joint_acquisition":joint,"joint_progress":progress,"results":results,"counts":counts,"members":dict(members),"parent_members":32,"elapsed_s":time.monotonic()-START,"source":sys.argv[1],"limits":["eight attempts per seed maximum; copy commits only","same CP174 sparse LP and caps","real arithmetic envelope with numerical tolerance, not formal FP64 certificate","fresh byte rows on same semantic cells","no global capacity conclusion"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":verdict,"counts":counts},sort_keys=True))
if __name__=="__main__":main()
