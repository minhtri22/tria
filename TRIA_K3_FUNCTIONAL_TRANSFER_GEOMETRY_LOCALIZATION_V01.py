"""CP186 offline geometry: sealed endpoint predictions, source-derived box algebra.
No model import/call, optimization, new input evaluation or candidate.
"""
import os,sys,json,hashlib
from pathlib import Path
from itertools import product,permutations
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
R=Path(__file__).resolve().parent
O=R/"diagnostics/TRIA_K3_FUNCTIONAL_TRANSFER_GEOMETRY_LOCALIZATION_V01"
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(p,h):
    x=p.read_bytes();req(sha(x)==h,"pin "+str(p));return x
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    for n,h in (
        ("TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529"),
        ("diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"),
        ("TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_V01.py","23a78a9b4dcce6f50ec464d3bdf5bd4eaa372966af7143d1f4b1ee97cb7e9eaa"),
        ("TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","77ff49631e8a14527c248c0b560a1060a5ff1833aa5baa629d7f060a40417a9e"),
        ("TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_SCIENTIFIC_DESIGN_V01_VI.md","91f127e59b5b2b08d23d68e93fb0228241b05b7f1ec3928edf3203b5c096160c"),
        ("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_SCIENTIFIC_DESIGN_V01_VI.md","8d3ce93cabfe8d21803c4dba09928cb508e0498a3b56867d81373b727d3d658c")):pin(R/n,h)
    def pack(name,h,n):
        p=R/"diagnostics"/name;t=json.loads(pin(p/"terminal.json",h));r={k:pin(p/k,v["sha256"]) for k,v in t["members"].items()}
        req(len(r)==n and all(len(v)==t["members"][k]["bytes"] for k,v in r.items()),"inventory")
        rel=json.loads(r["candidate_release.json"]);req(all(t["members"][k]==v for k,v in rel["members"].items()),"release")
        return t,r,len(rel["members"])
    t,raw,nb=pack("TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_V01","e2c3ebe121c0c7e388773d0dbe2869ddffd9e553ca1e007377a1cd480534b302",41)
    a,old,ob=pack("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01","c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f",39)
    req(raw["fit.bin"]==old["fit.bin"] and raw["reference.bin"]==old["reference.bin"],"same fit/reference")
    def ar(x,n):return np.frombuffer(x,dtype="<f8").reshape(n,-1)
    F=ar(raw["fit.bin"],192);X=ar(raw["k3_observer.bin"],768)
    A=np.array([.22,.55,.65,.82]);B=np.array([.18,.35,.45,.77]);tables=("0010","0111","1101","0001")
    meta=[];ix=[]
    for g,(q,(i,j)) in enumerate(product(range(4),permutations(range(4),2))):
        for cell in range(16):
            u,v=divmod(cell,4);seen=u%2==(g+v//2)%2 and v%2==(g//2+u//2)%2
            y=int(tables[q][2*int(u>=2)+int(v>=2)])
            meta.append((q,i,j,u,v,y,seen))
            if seen:ix.append(g*16+cell)
    meta=np.asarray(meta,dtype=int);ix=np.asarray(ix);mf=meta[ix];nuis=np.ones((768,4),bool)
    rows=np.arange(768);q,i,j,u,v,y,seen=meta.T;nuis[rows,i]=False;nuis[rows,j]=False
    def box(M,mode):
        n=len(M);r=np.arange(n);_,i,j,u,v,_,_=M.T
        lo=np.full((n,4),.10);hi=np.full((n,4),.90)
        slo,shi={"fit":(-.016,-.008),"observer":(.008,.016),"hull":(-.016,.016)}[mode]
        lo[r,i]=A[u]+slo;hi[r,i]=A[u]+shi;lo[r,j]=B[v]+slo;hi[r,j]=B[v]+shi
        req(np.array_equal(lo[r,i]>=.60,hi[r,i]>=.60) and np.array_equal(lo[r,j]>=.40,hi[r,j]>=.40),"label stable")
        return lo,hi
    def verify(Z,M,mode):
        n=len(Z);r=np.arange(n);q,i,j,u,v,y,_=M.T;lo,hi=box(M,mode)
        req(np.array_equal(Z[:,4:8].argmax(1),q) and np.array_equal(Z[:,8:12].argmax(1),i) and np.array_equal(Z[:,12:16].argmax(1),j),"roster roles")
        req((Z[:,:4]>=lo-1e-12).all() and (Z[:,:4]<=hi+1e-12).all(),"geometry")
        req(np.array_equal(y,[int(tables[k][2*int(l>=.60)+int(r>=.40)]) for k,l,r in zip(q,Z[np.arange(n),i],Z[np.arange(n),j])]),"labels")
    verify(F,mf,"fit");verify(X,meta,"observer")
    def decode(b):
        x=np.frombuffer(b,dtype="<f8");req(len(x)==306,"state")
        return x[:16].reshape(4,4),x[16:208].reshape(32,6),x[208:240],x[240:304].reshape(2,32),x[304:]
    def margin(p,M):return (2*M[:,5]-1)*(p[:,1]-p[:,0])
    def preparts(theta,Z,p,M):
        R,M0,b,V,d=theta;e=np.exp(R-R.max(1,keepdims=True));P=e/e.sum(1,keepdims=True)
        sign=2*M[:,5]-1;w=V[1]-V[0]
        pre=np.column_stack((p[:,2:],Z[:,4:8]))@M0.T+b
        # Hidden affine terms from existing routed outputs only.
        H=P[M[:,1],:][:,None,:]*M0[None,:,0,None]+P[M[:,2],:][:,None,:]*M0[None,:,1,None]
        J=np.einsum("nj,njk->nk",(pre>0)*(sign[:,None]*w),H)
        return P,pre,H,J,w,sign
    def bounds(theta,Z,p,M,mode):
        _,pre,H,J,w,s=preparts(theta,Z,p,M);lo,hi=box(M,mode)
        dl=lo-Z[:,:4];dh=hi-Z[:,:4]
        al=np.minimum(H*dl[:,None,:],H*dh[:,None,:]).sum(2)
        ah=np.maximum(H*dl[:,None,:],H*dh[:,None,:]).sum(2)
        stable=((pre>0)&(pre+al>0))|((pre<=0)&(pre+ah<=0));stable=stable.all(1)
        cc=s[:,None]*w;hl=np.maximum(pre+al,0)-np.maximum(pre,0);hh=np.maximum(pre+ah,0)-np.maximum(pre,0)
        m=margin(p,M)
        lower=m+np.where(stable,np.minimum(J*dl,J*dh).sum(1),np.minimum(cc*hl,cc*hh).sum(1))
        upper=m+np.where(stable,np.maximum(J*dl,J*dh).sum(1),np.maximum(cc*hl,cc*hh).sum(1))
        return lower,upper,stable
    def paired(theta,pf,po):
        P,pr,H,J,w,s=preparts(theta,F,pf,mf)
        dx=X[ix,:4]-F[:,:4];du=po[ix,2:]-pf[:,2:]
        dd=np.column_stack(((dx*P[mf[:,1]]).sum(1),(dx*P[mf[:,2]]).sum(1)))
        _,pr2,_,_,_,_=preparts(theta,X[ix],po[ix],mf)
        lin=J*dx;rho=np.maximum(pr2,0)-np.maximum(pr,0)-(pr>0)*(pr2-pr)
        rem=(rho*(s[:,None]*w)).sum(1);gap=margin(po[ix],mf)-margin(pf,mf)
        err=float(abs(gap-lin.sum(1)-rem).max());rerr=float(abs(du-dd).max())
        req(err<1e-9 and rerr<1e-9,"paired algebra closure")
        return {"dx":dx,"du":du,"lin":lin,"rem":rem,"gap":gap,"flip":((pr>0)!=(pr2>0)).sum(1),"closure":err,"route_closure":rerr}
    def stats(l,h,stable,m):
        return {"n":len(m),"correct":int((m>0).sum()),"lower_positive":int((l>0).sum()),"upper_nonpositive":int((h<=0).sum()),"stable":int(stable.sum()),"correct_but_exact_min_nonpositive":int(((m>0)&stable&(l<=0)).sum()),"correct_uncertified":int(((m>0)&(l<=0)).sum()),"min_lower":float(l.min())}
    results={};detail={}
    for seed in (227,349):
        z=str(seed);base=raw[z+"_anchor.bin"];new=raw[z+"_candidate.bin"]
        req(base==old[z+"_candidate.bin"],"anchor binding")
        lock=json.loads(raw[z+"_target_lock.json"]);target=lock["target"];target_obs=int(ix[target])
        fs=[ar(old[z+"_fit_prediction.bin"],192),ar(raw[z+"_fit_prediction.bin"],192)]
        ps=[ar(raw[z+"_anchor_K3_prediction.bin"],768),ar(raw[z+"_candidate_K3_prediction.bin"],768)]
        th=[decode(base),decode(new)];f=[margin(p,mf) for p in fs];o=[margin(p,meta) for p in ps]
        req([int((m>0).sum()) for m in f]==[172,173] and [int((m>0).sum()) for m in o]==[t["results"][z]["observer"][k]["K3"]["correct"] for k in ("anchor","candidate")],"score parity")
        req(target==int(np.flatnonzero(f[0]<=0)[np.argmax(f[0][f[0]<=0])]),"target lock")
        pair=[paired(th[k],fs[k],ps[k]) for k in (0,1)]
        bb=[]
        for k in (0,1):
            bf=bounds(th[k],F,fs[k],mf,"fit");bh=bounds(th[k],F,fs[k],mf,"hull")
            bo=bounds(th[k],X,ps[k],meta,"observer")
            req((bh[0]<=o[k][ix]+1e-9).all() and (bh[1]>=o[k][ix]-1e-9).all(),"paired hull witness")
            req((bo[0]<=o[k]+1e-9).all() and (bo[1]>=o[k]-1e-9).all(),"observer bounds")
            bb.append((bf,bh,bo))
        def row(n):
            k=int(np.searchsorted(ix,n));matched=k<len(ix) and ix[k]==n
            d={"observer_index":int(n),"q":int(q[n]),"roles":[int(i[n]),int(j[n])],"levels":[int(u[n]),int(v[n])],"label":int(y[n]),"observer_x":X[n,:4].tolist(),"observer_margins":[float(x[n]) for x in o],"observer_bounds":[[float(bb[k][2][0][n]),float(bb[k][2][1][n]),bool(bb[k][2][2][n])] for k in (0,1)],"fit_index":k if matched else None}
            if matched:
                d.update({"fit_x":F[k,:4].tolist(),"fit_margins":[float(x[k]) for x in f],"fit_bounds":[[float(bb[l][0][0][k]),float(bb[l][0][1][k]),bool(bb[l][0][2][k])] for l in (0,1)],"hull_bounds":[[float(bb[l][1][0][k]),float(bb[l][1][1][k]),bool(bb[l][1][2][k])] for l in (0,1)],"dx":pair[0]["dx"][k].tolist(),"du":[v["du"][k].tolist() for v in pair],"linear_parts":[v["lin"][k].tolist() for v in pair],"relu_remainder":[float(v["rem"][k]) for v in pair],"activation_flips":[int(v["flip"][k]) for v in pair],"input_gap":[float(v["gap"][k]) for v in pair]})
            return d
        wc=np.flatnonzero((o[0]<=0)&(o[1]>0));cw=np.flatnonzero((o[0]>0)&(o[1]<=0))
        req(wc.tolist()==t["results"][z]["transfer"]["WC_rows"] and cw.tolist()==t["results"][z]["transfer"]["CW_rows"],"flip parity")
        allrows=[row(n) for n in rows];detail[z]=allrows
        # Verify whether observer CW cases have same-cell protected fit row.
        losses=[allrows[n] for n in cw];wins=[allrows[n] for n in wc]
        group=(q==q[target_obs])&(u==u[target_obs])&(v==v[target_obs])
        cert=[]
        for k in (0,1):
            bf,bh,bo=bb[k];cert.append({"fit_box":stats(*bf,f[k]),"fit_hull":stats(*bh,f[k]),"observer_box":stats(*bo,o[k]),"anchor_correct_fit_hull_lower_positive":int(((f[0]>0)&(bh[0]>0)).sum())})
        delta={n:float(abs(a-b).max()) for n,a,b in zip(("R","M","b","V","d"),th[0],th[1])}
        results[z]={"target":allrows[target_obs],"wins":wins,"losses":losses,"target_family":{"n":int(group.sum()),"before":int(((o[0]>0)&group).sum()),"after":int(((o[1]>0)&group).sum()),"WC":int(((o[0]<=0)&(o[1]>0)&group).sum()),"CW":int(((o[0]>0)&(o[1]<=0)&group).sum())},"box_stats":cert,"delta_linf":delta,"route_delta_max_fit":float(abs(fs[1][:,2:]-fs[0][:,2:]).max()),"route_delta_max_observer":float(abs(ps[1][:,2:]-ps[0][:,2:]).max()),"paired_closure":max(v["closure"] for v in pair),"route_closure":max(v["route_closure"] for v in pair),"paired_input_max":{"operand":float(abs(pair[0]["dx"][~nuis[ix]]).max()),"nuisance":float(abs(pair[0]["dx"][nuis[ix]]).max())}}
    O.mkdir();members={}
    def save(n,v):
        d=(json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
        with (O/n).open("xb") as f:f.write(d);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==d,"readback");members[n]={"sha256":sha(d),"bytes":len(d)}
    save("geometry_rows.json",detail)
    save("terminal.json",{"parent":186,"source":sys.argv[1],"verified_members":[41,39],"release_bindings":[nb,ob],"fit_observer_pairs":192,"paired_state_rows":768,"observer_state_rows":3072,"model_calls":0,"LP":0,"candidates":0,"updates":0,"results":results,"members":dict(members),"limits":["closed source boxes; hull includes intervening operand values beyond generator support","stable affine exact in real arithmetic anchored to sealed outputs; unstable interval conservative; not formal FP64 certificate","observer diagnostics only, not selection or tuning","no intervention or new model evaluations"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"model_calls":0},sort_keys=True))
if __name__=="__main__":main()
