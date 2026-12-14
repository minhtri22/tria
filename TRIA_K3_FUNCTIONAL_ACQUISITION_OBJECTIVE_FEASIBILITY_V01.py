"""FAO CP185: exact CP182 anchors, one fit target per seed, preserve every correct fit row.
CP180 domain constraints unchanged; CE secondary, no positive CE gate.
One LP each, no retries, no observer selection.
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
O=R/"diagnostics/TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_V01"
A=R/"diagnostics/TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01"
J=R/"diagnostics/TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01"
T=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01"
F=R/"diagnostics/TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_V01"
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
    pin(R/"TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_SCIENTIFIC_DESIGN_V01_VI.md","91f127e59b5b2b08d23d68e93fb0228241b05b7f1ec3928edf3203b5c096160c")
    pin(R/"TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","b419d2e02f1a61904fd57bf61f8099affc2f72676ca6159ff66d06478c2b864f")
    pin(R/"TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01.py","61a54820b7124698b0528e3cfbbf6195dfe88472bb575cf77209281a41982ff1")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01.py","b258f91920087436b856551ce1dc6afedc20b984266b337d67d6e2c60a88c6ab")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","2f5c3e23be2a215d1884ddcf2f4487744e4e41bd46a84d501ee0ad3be98c7803")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_SCIENTIFIC_DESIGN_V01_VI.md","8d3ce93cabfe8d21803c4dba09928cb508e0498a3b56867d81373b727d3d658c")
    pin(R/"TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01.py","8c58e1047afa12fdea97ce313dfaf51dc66babcd3f0164e4a479c926e7d20506")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_V01.py","160525f65d2febf891b854b6ae120a560de5cef8189539a67c75ca715a62529c")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","d43514bc9cbaa43a7399c4eb3dd9b3bd7c8c74d348b60aab193231c9f3728def")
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
    tp=json.loads(pin(T/"terminal.json","5d60498608a79e3f565473ad82d271e30e4aa11ce58259899b52ea7fd516b90f"))
    tr={n:pin(T/n,v["sha256"]) for n,v in tp["members"].items()}
    req(len(tr)==156 and all(len(x)==tp["members"][n]["bytes"] for n,x in tr.items()),"CP178 inventory")
    rel=json.loads(tr["trajectory_release.json"])
    req(len(rel["members"])==119 and all(tp["members"][k]==v for k,v in rel["members"].items()),"CP178 release")
    dp=json.loads(pin(F/"terminal.json","4270291ae1b6aa60a810656cca1bd0af761f3bf8f1c10705c3b682d682826a0c"))
    dr={n:pin(F/n,v["sha256"]) for n,v in dp["members"].items()}
    req(all(len(x)==dp["members"][n]["bytes"] for n,x in dr.items()) and dp["model_calls"]==0,"CP179 inventory")
    req(tr["fit.bin"]==raw["fit.bin"] and tr["reference.bin"]==raw["reference.bin"],"same data")
    ap=json.loads(pin(A/"terminal.json","c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f"))
    ar0={n:pin(A/n,v["sha256"]) for n,v in ap["members"].items()}
    req(len(ar0)==39 and all(len(x)==ap["members"][n]["bytes"] for n,x in ar0.items()) and ap["verdict"]=="PASS_SCOPED","CP182 inventory")
    al=json.loads(ar0["candidate_release.json"]);req(len(al["members"])==30 and all(ap["members"][k]==v for k,v in al["members"].items()),"CP182 release")
    jp=json.loads(pin(J/"terminal.json","f48717f4b337bd1f6a243cafdad40096624efc82cd711b4fd9d1ea670f7a700e"))
    jr={n:pin(J/n,v["sha256"]) for n,v in jp["members"].items()}
    req(len(jr)==2 and all(len(x)==jp["members"][n]["bytes"] for n,x in jr.items()) and jp["model_calls"]==0,"CP184 inventory")
    req(ar0["fit.bin"]==raw["fit.bin"] and ar0["reference.bin"]==raw["reference.bin"],"CP182 same data")
    def roster(split):
        def unit(s,g,c,k):return (int.from_bytes(hashlib.sha256(f"TRIA-K3-FAO-V01|{s}|{g}|{c}|{k}".encode()).digest()[:8],"big")>>11)/2**53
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
    for n in ("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"):
        x=tr[n];seen.update(x[i:i+128] for i in range(0,len(x),128))
    for n in ("fit.bin","reference.bin","k3_observer.bin","retention_observer.bin"):
        x=ar0[n];seen.update(x[i:i+128] for i in range(0,len(x),128))
    for X in (obs,ret):
        b.validate_continuous(X);k={x.astype("<f8").tobytes() for x in X};req(len(k)==768 and not k&seen,"observer overlap");seen|=k
    D=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
    dt=json.loads(pin(D/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    def original_pins():
        for seed,(name,h) in b.WEIGHTS.items():
            pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    original_pins();O.mkdir();members={}
    def put(n,data):
        req(time.monotonic()-START<95,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(data)<=128*1024**2,"artifact cap")
        with (O/n).open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==data,"readback");members[n]={"bytes":len(data),"sha256":sha(data)}
    def save(n,v):put(n,b.wire(v))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    # All box geometry derived from reference, not observer.
    bits=ref[:,:4]>=.5;lo=2**-22;hi=lo+2**-20
    low=np.where(bits,1-hi,lo);high=np.where(bits,1-lo,hi)
    dl=ref[:,:4]-low;dh=high-ref[:,:4]
    req((dl>=0).all() and (dh>=0).all(),"reference inside box")
    rho=np.maximum(dl,dh).max(1)
    rs=2*np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(1)>=.5,(ref[:,:4]*ref[:,12:16]).sum(1)>=.5))-1
    lam=np.where(rs>0,dl.max(1)[:,None],dh.max(1)[:,None])
    req((rho<=2**-20).all() and (lam>=0).all(),"domain geometry")
    def keys(X):
        return [tuple([int(x[4:8].argmax()),int(x[8:12].argmax()),int(x[12:16].argmax())]+list(map(int,x[:4]>=.5))) for x in X]
    req(keys(ref)==keys(ret) and len(set(keys(ref)))==768,"retention semantic pairing")
    req((ret[:,:4]>=low).all() and (ret[:,:4]<=high).all(),"observer in domain")
    def lip(theta,U):
        w=abs(theta["V"][1]-theta["V"][0]);a=abs(theta["M"][:,:2]).sum(1)
        v=np.zeros(306);v[16:208].reshape(32,6)[:,:2]=w[:,None]
        v[240:272]=a+2*U;v[272:304]=a+2*U
        return float(w@a),v
    def domain(re,d,U,K0,kvec):
        B,Q=recompute(re,d,U);Kbar=K0+float(kvec@abs(d))
        return B,Q,B-rho*Kbar,Q-lam.ravel(),Kbar
    save("scope.json",{"parent":185,"knowledge_ids":72,"source":sys.argv[1],"max_LP":2,"max_rows":9984,"max_commits":0,"chord_error":1e-4,"segment_cap":512,"nnz_cap":2500000,"artifact_cap":134217728,"functional_clearance":1e-6,"CE_secondary":True,"tol":TOL,"observer_salt":"TRIA-K3-FAO-V01","no_retry":True})
    for n,X in (("fit",fit),("reference",ref),("k3_observer",obs),("retention_observer",ret)):arr(n+".bin",X)
    arr("domain_geometry.bin",np.column_stack((rho,lam)))
    counts={"LP":0,"model_rows":0,"batches":0,"commits":0}
    def fw(theta,X):
        req(counts["model_rows"]+len(X)<=9984,"forward budget")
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
    def build(fe,re,U,L,K0,kvec,protected,target,floors):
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
        nz=np.flatnonzero(kvec)
        for i in range(768):
            extra=[(306+j,rho[i]*U*kvec[j]) for j in nz]
            row(mrow(re,i,ri,rj,613,extra),re["m"][i]-G-1e-6-rho[i]*K0)
        for i in range(1536):row(list(enumerate(-U*re["RU"][i]))+[(612,U*U/2)],re["br"][i]-1e-6-lam.ravel()[i])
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
        req(float((mat@zero-rhs).max())<=TOL,"zero row feasibility")
        def violations(bounds):
            return [k for k,(v,(l,h)) in enumerate(zip(zero,bounds)) if (l is not None and v<l) or (h is not None and v>h)]
        req(not violations(lim),"zero base bounds")
        for i in protected:
            k=bstart+i;l,h=lim[k];newl=max(l,float(floors[i]));req(newl<=h,"INVALID_BASELINE")
            lim[k]=(newl,h)
        req(not violations(lim),"zero preservation bounds")
        k=bstart+target;l,h=lim[k];newl=max(l,float(floors[target]))
        target_possible=bool(newl<=h)
        if target_possible:
            lim[k]=(newl,h)
            req(violations(lim)==[k],"zero fails only target")
        else:
            return None,None,None,None,None,{"target_bound_infeasible":True,"target_upper":float(h),"target_floor":newl}
        return mat,rhs,c,lim,meshes,{"ref_risk":nr,"fit_risk":nf,"chords":sum(map(len,meshes)),"max_segments":max(map(len,meshes)),"shape":list(mat.shape),"nnz":int(mat.nnz)}
    def panel(c):return np.column_stack((c[0],c[1]))
    def measure(X,p,split):
        sc=b.score(X,p,split);return {"CE":float(ce(margins(p[:,:2],b.labels(X,split))).mean()),"correct":sc["correct"],"by_q":sc["by_q"]}
    def transitions(X,p0,p1,split):
        y=b.labels(X,split);qq=X[:,4:8].argmax(1)
        m0=margins(p0[:,:2],y);m1=margins(p1[:,:2],y)
        a=m0>0;c=m1>0
        def tally(mask):
            return {"CC":int((mask&a&c).sum()),"WC":int((mask&~a&c).sum()),"CW":int((mask&a&~c).sum()),"WW":int((mask&~a&~c).sum())}
        out={"all":tally(np.ones(len(X),bool)),"by_q":{str(i):tally(qq==i) for i in range(4)},"by_label":{str(i):tally(y==i) for i in (0,1)},"WC_rows":np.flatnonzero(~a&c).tolist(),"CW_rows":np.flatnonzero(a&~c).tolist()}
        if split=="k3_eval":
            seen=[]
            for g in range(48):
                for cell in range(16):
                    u,v=divmod(cell,4);seen.append(u%2==(g+v//2)%2 and v%2==(g//2+u//2)%2)
            seen=np.asarray(seen)
            out["fit_cell_seen"]=tally(seen);out["fit_cell_unseen"]=tally(~seen)
        return out
    locks={}
    for seed in (227,349):
        z=str(seed);base=ar0[z+"_candidate.bin"]
        req(sha(base)=={"227":"806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1","349":"6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804"}[z],"exact CP182 anchor")
        mp=margins(np.frombuffer(ar0[z+"_fit_prediction.bin"],dtype="<f8").reshape(192,4)[:,:2],fy)
        req(np.isfinite(mp).all(),"sealed margins finite")
        protected=np.flatnonzero(mp>0);wrong=np.flatnonzero(mp<=0)
        req(len(protected)==172 and len(wrong)==20,"sealed partition")
        target=int(wrong[np.argmax(mp[wrong])]);floors=np.zeros(192);floors[protected]=np.minimum(mp[protected],1e-6);floors[target]=1e-6
        locks[z]=(mp,protected,wrong,target,floors)
        save(z+"_target_lock.json",{"anchor":sha(base),"fit_prediction":ap["members"][z+"_fit_prediction.bin"]["sha256"],"target":target,"target_margin":float(mp[target]),"target_q":int(fit[target,4:8].argmax()),"target_label":int(fy[target]),"protected":protected.tolist(),"wrong":wrong.tolist(),"floors":floors.tolist(),"rule":"max wrong margin; ties lowest row index"})
    results={};states={};static={}
    for seed in (227,349):
        z=str(seed);base=ar0[z+"_candidate.bin"]
        mp,protected,wrong,target,floors=locks[z]
        ids=np.r_[protected,target];eps=np.minimum(TOL,floors[ids]/4)
        d0=pin(D/(z+"_base_state.bin"),dt["members"][z+"_base_state.bin"]["sha256"])
        ad=pin(D/(z+"_adam_state.bin"),dt["members"][z+"_adam_state.bin"]["sha256"])
        U,L=core.norms(core.displacement(d0,ad));uf,lf=float(U),float(L)
        req([uf,lf]==ap["results"][z]["solver"]["caps"],"exact caps")
        th=model.decode_checkpoint("B",base);fc=fw(th,fit);rc=fw(th,ref)
        req(np.max(abs(panel(fc)-np.frombuffer(ar0[z+"_fit_prediction.bin"],dtype="<f8").reshape(192,4)))<1e-10 and np.max(abs(panel(rc)-np.frombuffer(ar0[z+"_reference_prediction.bin"],dtype="<f8").reshape(768,4)))<1e-10,"anchor parity")
        fe=envelope(th,fit,fy,fc,uf);re=envelope(th,ref,ry,rc,uf);K0,kvec=lip(th,uf)
        req(np.array_equal(fe["m"]>0,mp>0) and abs(fe["m"]-mp).max()<1e-10,"target parity")
        baseline=float(ce(fe["m"]).mean());zeroB=re["m"]-rho*K0;zeroQ=re["br"]-lam.ravel()
        req(zeroB.min()>=G+1e-6-TOL and zeroQ.min()>=1e-6-TOL,"zero anchor")
        put(z+"_anchor.bin",base)
        arr(z+"_anchor_domain.bin",np.column_stack((zeroB,zeroQ.reshape(768,2))))
        mat,rhs,c,lim,meshes,info=build(fe,re,uf,lf,K0,kvec,protected,target,floors)
        if info.get("target_bound_infeasible"):
            results[z]={"solver":info,"stop":"SELECTED_TARGET_BOUND_INFEASIBLE","witness":False,"local":False,"target":target};save(z+"_solver.json",info);continue
        buf=io.BytesIO();np.savez_compressed(buf,data=mat.data,indices=mat.indices,indptr=mat.indptr,shape=mat.shape,rhs=rhs,c=c,limits=np.array([[float("-inf") if l is None else l,float("inf") if h is None else h] for l,h in lim]),mesh=np.concatenate(meshes),mesh_counts=np.array(list(map(len,meshes))))
        put(z+"_LP_input.npz",buf.getvalue())
        info.update({"base_fit_CE":baseline,"K0":K0,"zero_domain_min":float(zeroB.min()),"zero_route_min":float(zeroQ.min()),"caps":[uf,lf]})
        rec={"solver":info,"stop":"SOLVER","witness":False,"local":False,"target":target,"target_anchor_margin":float(mp[target]),"target_q":int(fit[target,4:8].argmax()),"target_label":int(fy[target])};results[z]=rec
        counts["LP"]+=1;req(counts["LP"]<=2,"LP budget")
        opt=linprog(c,A_ub=mat,b_ub=rhs,bounds=lim,method="highs-ds",options=dict(core.OPTIONS))
        info.update({"status":int(opt.status),"message":str(opt.message),"nit":int(opt.nit)})
        if not opt.success:
            rec["stop"]="SELECTED_TARGET_LP_INFEASIBLE" if opt.status==2 else "SOLVER_UNRESOLVED";save(z+"_solver.json",info);continue
        x=opt.x;res=max(float((mat@x-rhs).max()),max(max(0.,l-v if l is not None else 0.,v-h if h is not None else 0.) for v,(l,h) in zip(x,lim)))
        info.update({"primal_residual":res,"LP_gain":baseline-float(c@x)});arr(z+"_LP_solution.bin",x)
        if res>TOL:rec["stop"]="RESIDUAL";save(z+"_solver.json",info);continue
        rr,beta=core.normalize(x[:306].copy(),U,L);slot=core.candidate(base,rr,beta,Fraction(1),U,L)
        new=slot["raw"];d=np.frombuffer(new,dtype="<f8")-np.frombuffer(base,dtype="<f8")
        nu,nl=core.norms(core.displacement(base,new));req(nu<=U and nl<=L,"rounded caps")
        B,_=recompute(fe,d,uf);RB,RR,DB,DQ,KB=domain(re,d,uf,K0,kvec)
        E=chord(meshes,B);cert=baseline-float(E.mean());exact=baseline-float(ce(B).mean())
        info.update({"cert":cert,"softplus_bound_gain":exact,"chord_gap":exact-cert,"min_ref_bound":float(RB.min()),"min_route_bound":float(RR.min()),"min_domain_bound":float(DB.min()),"min_domain_route_bound":float(DQ.min()),"Kbar":KB,"norms":[float(nu),float(nl)],"nonzero":new!=base})
        arr(z+"_fit_bounds.bin",np.column_stack((fe["m"],B,E,ce(B))))
        arr(z+"_reference_bounds.bin",np.column_stack((RB,DB,RR.reshape(768,2),DQ.reshape(768,2))))
        save(z+"_solver.json",info)
        info["target_bound"]=float(B[target]);info["protected_min_bound"]=float(B[protected].min());info["floor_min_slack"]=float((B[ids]-floors[ids]).min())
        save(z+"_functional_bounds.json",{"target_bound":info["target_bound"],"protected_min_bound":info["protected_min_bound"],"floor_min_slack":info["floor_min_slack"],"floor_breaches":int((B[ids]<floors[ids]-eps).sum())})
        if new==base or (B[ids]<floors[ids]-eps).any() or (B[ids]<=0).any():rec["stop"]="NUMERICAL_UNRESOLVED";continue
        if DB.min()<G+1e-6-TOL or DQ.min()<1e-6-TOL:rec["stop"]="DOMAIN_BOUND";continue
        put(z+"_candidate.bin",new)
        ntheta=model.decode_checkpoint("B",new);actualK,_=lip(ntheta,uf)
        nf=fw(ntheta,fit);nr=fw(ntheta,ref)
        npf,npr=panel(nf),panel(nr);arr(z+"_fit_prediction.bin",npf);arr(z+"_reference_prediction.bin",npr)
        fm=margins(npf[:,:2],fy);rm=margins(npr[:,:2],ry);route=(rs*(npr[:,2:]-.5)).ravel()
        sm=rm-rho*actualK;sq=route-lam.ravel()
        arr(z+"_static_domain.bin",np.column_stack((sm,sq.reshape(768,2))))
        gain=baseline-float(ce(fm).mean());mr=measure(ref,npr,"retention")
        check={"actual_gain":gain,"actual_minus_cert":gain-cert,"actual_minus_softplus_bound":gain-exact,"fit_breaches":int((fm<B-TOL).sum()),"reference_breaches":int((rm<RB-TOL).sum()),"route_breaches":int((route<RR-TOL).sum()),"domain_breaches":int((sm<DB-TOL).sum()),"domain_route_breaches":int((sq<DQ-TOL).sum()),"K_actual":actualK,"Kbar_minus_actual":KB-actualK,"static_min":float(sm.min()),"static_route_min":float(sq.min()),"static_minus_robust_min":float((sm-DB).min()),"reference":mr,"fit_before":measure(fit,panel(fc),"k3_fit"),"fit_after":measure(fit,npf,"k3_fit")}
        check["functional_breaches"]=int((fm[ids]<B[ids]-eps).sum());check["target_margin"]=float(fm[target]);check["transitions"]=transitions(fit,panel(fc),npf,"k3_fit")
        rec["check"]=check
        if not (actualK<=KB+TOL and gain>=cert-TOL and gain>=exact-TOL and check["functional_breaches"]==0 and not any(check[k] for k in ("fit_breaches","reference_breaches","route_breaches","domain_breaches","domain_route_breaches"))):rec["stop"]="BOUND_MISMATCH";continue
        if not ((fm[ids]>0).all() and check["transitions"]["all"]["WC"]>=1 and check["transitions"]["all"]["CW"]==0 and check["fit_after"]["correct"]>=173 and mr["correct"]==768 and sm.min()>=G+1e-6-TOL and sq.min()>=1e-6-TOL):rec["stop"]="LOCAL_FAIL";continue
        rec["stop"]="LOCAL_PASS";rec["local"]=True;states[seed]=(base,new);static[seed]=(sm,sq,DB,DQ)
    save("candidate_release.json",{"members":dict(members),"counts":dict(counts),"eligible":list(states),"results":results})
    for seed,(base,new) in states.items():
        z=str(seed);rec=results[z];o={};preds={}
        for tag,state in (("anchor",base),("candidate",new)):
            theta=model.decode_checkpoint("B",state);o[tag]={}
            for pn,X,split in (("K3",obs,"k3_eval"),("retention",ret,"retention")):
                pp=panel(fw(theta,X));arr(z+"_"+tag+"_"+pn+"_prediction.bin",pp);o[tag][pn]=measure(X,pp,split)
                if pn=="K3":preds[tag]=pp
                if tag=="candidate" and pn=="retention":
                    sm,sq,DB,DQ=static[seed];om=margins(pp[:,:2],ry);oq=(rs*(pp[:,2:]-.5)).ravel()
                    rec["observer_domain_breaches"]=int((om<DB-TOL).sum()+(om<sm-TOL).sum())
                    rec["observer_route_breaches"]=int((oq<DQ-TOL).sum()+(oq<sq-TOL).sum())
        rec["observer"]=o;rec["observer_gain"]=o["anchor"]["K3"]["CE"]-o["candidate"]["K3"]["CE"]
        rec["transfer"]=transitions(obs,preds["anchor"],preds["candidate"],"k3_eval")
        t=rec["transfer"]["all"]
        rec["retention_pass"]=bool(o["anchor"]["retention"]["correct"]==768 and o["candidate"]["retention"]["correct"]==768 and rec["observer_domain_breaches"]==0 and rec["observer_route_breaches"]==0)
        rec["transfer_verdict"]="PASS_SCOPED" if t["CW"]==0 and t["WC"]>=1 else "PARTIAL_TRANSFER" if t["WC"]>t["CW"] else "NO_TRANSFER_WITNESS"
        rec["witness"]=bool(rec["retention_pass"] and rec["transfer_verdict"]=="PASS_SCOPED")
    original_pins();req(counts["LP"]<=2 and counts["model_rows"]<=9984 and counts["commits"]==0,"budget")
    joint=len(results)==2 and all(v["witness"] for v in results.values())
    verdict="PASS_SCOPED" if joint else "PARTIAL_OR_UNRESOLVED"
    save("terminal.json",{"parent":185,"source":sys.argv[1],"verdict":verdict,"joint":joint,"results":results,"counts":counts,"members":dict(members),"parent_members":39,"localization_members":2,"inherited_members":302,"elapsed_s":time.monotonic()-START,"limits":["one LP each; no trajectory","real arithmetic domain bound with FP64 checks not formal interval certificate","768 exact near-binary boxes only","no K3 acquisition claim"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":verdict,"counts":counts},sort_keys=True))
if __name__=="__main__":main()
