"""Offline algebra on sealed CP167 endpoints only. No model import/forward,
no optimizer, no LP solve, no new input, candidate, or scale. Reconstruct
hidden endpoint activation terms from saved routes and exact weights solely
to partition the observed signed-logit residual; sealed logits are authority.
"""
import hashlib,json,sys,time,os
from pathlib import Path
from collections import Counter
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[v]="1"
import numpy as np
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
O=R/"diagnostics/TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION_V01"
G=.04999+1e-10
TABLES=("0010","0111","1101","0001")
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes();req(sha(b)==h,"pin "+str(p));return b
def wire(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    pin(R/"TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","c64a110845531537da3ed12bc31ddb4e5a8bc75f0176bc251bab492d766c8755")
    t=json.loads(pin(P/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    M=t["members"]
    raw={n:pin(P/n,v["sha256"]) for n,v in M.items()}
    req(len(raw)==54 and all(len(v)==M[k]["bytes"] for k,v in raw.items()),"inventory")
    rel=json.loads(raw["candidate_release.json"]);req(all(M[k]==v for k,v in rel["members"].items()),"release")
    def ar(n,shape):return np.frombuffer(raw[n],dtype="<f8").reshape(shape)
    def decode(n):
        a=ar(n,(306,));return a[:16].reshape(4,4),a[16:208].reshape(32,6),a[208:240],a[240:304].reshape(2,32),a[304:]
    def keys(X):
        q=X[:,4:8].argmax(1);i=X[:,8:12].argmax(1);j=X[:,12:16].argmax(1);bits=(X[:,:4]>=.5).astype(int)
        sign=np.array([2*int(TABLES[qq][2*bb[ii]+bb[jj]])-1 for qq,ii,jj,bb in zip(q,i,j,bits)])
        k=[(int(qq),int(ii),int(jj),*map(int,bb)) for qq,ii,jj,bb in zip(q,i,j,bits)]
        req(len(set(k))==768,"semantic key bijection")
        route_sign=2*np.column_stack((bits[np.arange(len(X)),i],bits[np.arange(len(X)),j]))-1
        return k,q,sign,route_sign
    X=ar("ref.bin",(768,16));Y=ar("retention.bin",(768,16))
    k,q,s,rs=keys(X);ky,qy,sy,rsy=keys(Y)
    req(set(k)==set(ky),"reference observer key match")
    order=np.array([ky.index(v) for v in k]);req(np.array_equal(s,sy[order]),"labels")
    def stats(a):
        return {"min":float(a.min()),"max":float(a.max()),"mean":float(a.mean()),"max_abs":float(abs(a).max())}
    results={};rowdata={}
    for seed in (227,349):
        z=str(seed)
        def pred(arm,split):return ar(f"{z}_{arm}_{split}_prediction.bin",(768,4))
        A=ar(z+"_A.bin",(2917,612));rhs=ar(z+"_rhs.bin",(2917,));uf=t["results"][z]["solver"]["caps"][0]
        J=-A[613:1381,:306]/uf;U=-A[1381:,:306]/uf
        base=pred("base","reference");obase=pred("base","retention")[order]
        bm=s*(base[:,1]-base[:,0]);br=rs*(base[:,2:]-.5)
        req(np.max(abs(bm-ar(z+"_reference_m.bin",(768,))))<1e-10,"base signed margin")
        req(np.max(abs(br.ravel()-ar(z+"_route_m.bin",(1536,))))<1e-10,"base route")
        req(np.max(abs(rhs[613:1381]-(bm-G-1e-6)))<1e-10,"logit constraint layout")
        req(np.max(abs(rhs[1381:]-(br.ravel()-1e-6)))<1e-10,"route constraint layout")
        R0,M0,b0,V0,d0=decode(z+"_base_state.bin");w0=V0[1]-V0[0]
        results[z]={}
        for arm in ("LP","adam"):
            nxt=pred(arm,"reference");onxt=pred(arm,"retention")[order]
            actual=s*(nxt[:,1]-nxt[:,0]);obs=s*(onxt[:,1]-onxt[:,0]);route=rs*(nxt[:,2:]-.5);oroute=rs*(onxt[:,2:]-.5)
            delta=ar(z+"_"+arm+"_state.bin",(306,))-ar(z+"_base_state.bin",(306,))
            linear=bm+J@delta;route_linear=br+(U@delta).reshape(768,2)
            residual=actual-linear
            # Endpoint algebra based on sealed route outputs only. No router or
            # complete model evaluation. Reconstruct hidden terms for decomposition.
            R1,M1,b1,V1,d1=decode(z+"_"+arm+"_state.bin")
            dM=M1-M0;dw=(V1[1]-V1[0])-w0
            f0=np.column_stack((base[:,2:],X[:,4:8]))
            f1=np.column_stack((nxt[:,2:],X[:,4:8]))
            df=f1-f0
            p0=f0@M0.T+b0;p1=f1@M1.T+b1
            h0=np.maximum(p0,0);h1=np.maximum(p1,0);mask=p0>0
            # Signed routing Jacobian converted back to unsigned coordinate delta.
            du_lin=(U@delta).reshape(768,2)*rs
            dpre_lin=du_lin@M0[:,:2].T+f0@dM.T+(b1-b0)
            dpre=p1-p0
            relu=h1-h0-mask*dpre
            route_curv=(df[:,:2]-du_lin)@M0[:,:2].T
            feature_cross=df@dM.T
            a=s*((mask*route_curv)@w0)
            b=s*((mask*feature_cross)@w0)
            c=s*(relu@w0)
            d=s*((h1-h0)@dw)
            reconstructed=s*((mask*dpre_lin)@w0+h0@dw+((d1[1]-d1[0])-(d0[1]-d0[0])))
            linerr=float(np.max(abs(reconstructed-(linear-bm))))
            close=float(np.max(abs(a+b+c+d-residual)))
            req(linerr<2e-9 and close<2e-9,"residual closure")
            flip=np.count_nonzero(mask!=(p1>0),axis=1)
            failure=actual<G;ofail=obs<G
            req((route>1e-10).all() and (oroute>1e-10).all(),"route")
            expected=t["results"][z]["states"][arm]
            req(int((~failure).sum())==expected["reference"]["correct"] and int((~ofail).sum())==expected["retention"]["correct"],"terminal scores")
            comp=np.column_stack((a,b,c,d))
            groups=[]
            for op in range(4):
                m=q==op
                groups.append({"q":op,"rows":int(m.sum()),"ref_fail":int((m&failure).sum()),"observer_fail":int((m&ofail).sum()),"linear_min":float(linear[m].min()),"actual_min":float(actual[m].min()),"residual":stats(residual[m]),"relu_switch_rows":int((m&(flip>0)).sum())})
            rows=[]
            for i in range(768):
                rows.append({"index":i,"observer_index":int(order[i]),"key":list(k[i]),"base":float(bm[i]),"linear":float(linear[i]),"actual":float(actual[i]),"observer":float(obs[i]),"residual":float(residual[i]),"route_min":float(route[i].min()),"linear_route_min":float(route_linear[i].min()),"parts":list(map(float,comp[i])),"relu_flips":int(flip[i]),"ref_fail":bool(failure[i]),"observer_fail":bool(ofail[i])})
            bad=np.flatnonzero(failure|ofail)
            summary={"ref_fail":int(failure.sum()),"observer_fail":int(ofail.sum()),"same_fail_keys":bool(np.array_equal(failure,ofail)),"label_errors":int((actual<=0).sum()),"observer_label_errors":int((obs<=0).sum()),"linear_min":float(linear.min()),"actual_min":float(actual.min()),"observer_min":float(obs.min()),"residual":stats(residual),"route_residual":stats(route-route_linear),"linear_reconstruction_error":linerr,"decomposition_closure_error":close,"groups":groups,"relu_switch_rows":int((flip>0).sum()),"parts_names":["routing_curvature","M_route_cross","ReLU_switch","V_hidden_cross"],"parts_all":{n:stats(comp[:,j]) for j,n in enumerate(("routing_curvature","M_route_cross","ReLU_switch","V_hidden_cross"))},"failure_rows":[rows[i] for i in bad] if arm=="LP" else [],"failed_part_mean":list(map(float,comp[failure].mean(0))) if failure.any() else None,"failed_part_abs_mean":list(map(float,abs(comp[failure]).mean(0))) if failure.any() else None}
            results[z][arm]=summary;rowdata[z+"/"+arm]=rows
    req(results["227"]["LP"]["ref_fail"]==8 and results["349"]["LP"]["ref_fail"]==0,"scope")
    for seed,name,h in ((227,"A","8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c"),(349,"B","9b401efbdd3834175e7378b9a394946b5a9798ec0862cec8a256392453c918b8")):
        pin(R/"diagnostics/B306_CP154_HANDOVER_V01/CP152"/(name+"_state.bin"),h)
        pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    O.mkdir();members={}
    def save(n,x):
        data=wire(x);path=O/n
        with path.open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req(path.read_bytes()==data,"readback")
        members[n]={"sha256":sha(data),"bytes":len(data)}
    save("row_residuals.json",rowdata)
    term={"parent":167,"inherited_knowledge":53,"source_sha256":sys.argv[1],"parent_terminal_sha256":"e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52","verified_parent_members":54,"reference_rows":3072,"matched_observer_rows":3072,"model_calls":0,"LP_calls":0,"updates":0,"new_candidates":0,"results":results,"members":dict(members),"limits":["endpoint decomposition from sealed routes and exact parameters, no new predictions","reference linear Jacobian only; observer matched by semantic key, not exact inputs","algebraic attribution not counterfactual causal intervention","two anchors and two candidates each"]}
    save("terminal.json",term)
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"reference_rows":3072,"model_calls":0,"LP_calls":0,"updates":0}))
if __name__=="__main__":main()
