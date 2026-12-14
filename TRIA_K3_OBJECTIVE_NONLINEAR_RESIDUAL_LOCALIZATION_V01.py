"""CP171 offline CE objective decomposition, no model import or forward.
All 13 attempted transitions (including two inherited CP170 steps).
Use sealed endpoint logits/routes, source-derived algebra and saved LP objective.
No new model states, inference, optimizer, LP solve or scale trial.
"""
import hashlib,json,sys,os,io
from pathlib import Path
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01"
A=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01"
O=R/"diagnostics/TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION_V01"
def req(x,m):
    if not x:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(p,h):
    x=p.read_bytes();req(sha(x)==h,"pin "+str(p));return x
def wire(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    for n,h in (("TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01.py","955359b6e3c3e4d6b6f9bf79656d383554821c470afff0ce57fe220432b4f382"),("TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_SCIENTIFIC_LINEAGE_V01_VI.md","d79f4c96158ccd931901085e4285cabdecb8b6b9c0babcf7fc0b8f72bcc7a611"),("TRIA_K3_KNOWLEDGE_UNUSED","")):
        if h:pin(R/n,h)
    pin(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529")
    pin(R/"diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5")
    def package(path,h,n):
        t=json.loads(pin(path/"terminal.json",h));raw={k:pin(path/k,v["sha256"]) for k,v in t["members"].items()}
        req(len(raw)==n and all(len(v)==t["members"][k]["bytes"] for k,v in raw.items()),"inventory")
        return t,raw
    t,raw=package(P,"3728fadfa022ab81300e3e0e33638024276b1472cec365225aa47b4a1a7a9b53",113)
    at,araw=package(A,"69194e7917e003aed2576a6ef8146b11b471d2bb7bea19e8ebeaf3922cbb64fc",44)
    for T,Q,n in ((t,raw,"trajectory_release.json"),(at,araw,"candidate_release.json")):
        rel=json.loads(Q[n]);req(all(T["members"][k]==v for k,v in rel["members"].items()),"release")
    X=np.frombuffer(raw["fit.bin"],dtype="<f8").reshape(192,16)
    req(raw["fit.bin"]==araw["fit.bin"],"same fit")
    q=X[:,4:8].argmax(1);i=X[:,8:12].argmax(1);j=X[:,12:16].argmax(1)
    tables=("0010","0111","1101","0001")
    y=np.array([int(tables[qq][2*int(x[ii]>=.60)+int(x[jj]>=.40)]) for x,qq,ii,jj in zip(X,q,i,j)])
    sign=2*y-1
    def vec(buf):return np.frombuffer(buf,dtype="<f8")
    def dec(buf):
        v=vec(buf);req(len(v)==306,"state shape")
        return v[:16].reshape(4,4),v[16:208].reshape(32,6),v[208:240],v[240:304].reshape(2,32),v[304:]
    def margin(p):return sign*(p[:,1]-p[:,0])
    def ce(m):return np.logaddexp(0,-m)
    def state(seed,step):
        z=str(seed)
        if step<=1:
            tag="base" if step==0 else "aware"
            v=araw[z+"_"+tag+"_state.bin"];req(v==raw[z+f"_W{step}_state.bin"],"inherited state")
            return v,vec(araw[z+"_"+tag+"_fit_prediction.bin"]).reshape(192,4)
        return raw[z+f"_W{step}_candidate.bin"],vec(raw[z+f"_W{step}_fit_prediction.bin"]).reshape(192,4)
    names=["linear_gain","routing_curvature_gain","M_route_cross_gain","ReLU_switch_gain","V_hidden_cross_gain","CE_curvature_gain","actual_gain"]
    results={};allrows={}
    for seed in (227,349):
        z=str(seed);attempts=[{"step":1,"gain":at["results"][z]["states"]["aware"]["fit_gain"],"solver":at["results"][z]["solver"]}]+t["results"][z]["attempts"]
        results[z]=[]
        for att in attempts:
            step=att["step"];before,p0=state(seed,step-1);after,p1=state(seed,step)
            R0,M0,b0,V0,d0=dec(before);R1,M1,b1,V1,d1=dec(after)
            D=vec(after)-vec(before);dR=R1-R0;dM=M1-M0;w=V0[1]-V0[0];dw=(V1[1]-V1[0])-w
            f0=np.column_stack((p0[:,2:],X[:,4:8]));f1=np.column_stack((p1[:,2:],X[:,4:8]));df=f1-f0
            a0=f0@M0.T+b0;a1=f1@M1.T+b1;h0=np.maximum(a0,0);h1=np.maximum(a1,0);mask=a0>0
            # Evaluate only the derivative of the row softmax at the sealed anchor.
            # No new routes/logits predicted, all endpoints from saved panels.
            e=np.exp(R0-R0.max(1,keepdims=True));P0=e/e.sum(1,keepdims=True)
            dP=P0*(dR-(P0*dR).sum(1,keepdims=True))
            du=np.column_stack((np.sum((X[:,:4]@dP.T)*X[:,8:12],1),np.sum((X[:,:4]@dP.T)*X[:,12:16],1)))
            da_lin=du@M0[:,:2].T+f0@dM.T+(b1-b0)
            dm_lin=sign*((mask*da_lin)@w+h0@dw+((d1[1]-d1[0])-(d0[1]-d0[0])))
            m0=margin(p0);m1=margin(p1);dm=m1-m0
            route=sign*((mask*((df[:,:2]-du)@M0[:,:2].T))@w)
            mix=sign*((mask*(df@dM.T))@w)
            relu=sign*((h1-h0-mask*(a1-a0))@w)
            readout=sign*((h1-h0)@dw)
            parts=np.column_stack((route,mix,relu,readout))
            closure=float(abs(dm-dm_lin-parts.sum(1)).max());req(closure<2e-9,"margin closure")
            # CE gain is -delta loss. CE slope magnitude sigma(-m0).
            slope=np.exp(-np.logaddexp(0,m0))
            lin=slope*dm_lin
            terms=slope[:,None]*parts
            actual=ce(m0)-ce(m1)
            curvature=actual-slope*dm
            req(float(curvature.max())<1e-10,"CE convexity")
            values=np.column_stack((lin,terms,curvature,actual))
            ce_close=float(abs(values[:,:6].sum(1)-actual).max());req(ce_close<2e-9,"CE closure")
            # Independently match actual rounded LP objective.
            npz=(araw[z+"_LP_input.npz"] if step==1 else raw[z+f"_W{step}_LP_input.npz"])
            with np.load(io.BytesIO(npz),allow_pickle=False) as data:
                c=data["c"]
            uf=att["solver"]["caps"][0]
            saved_gain=float(-c[:306]@(D/uf))
            predicted=float(lin.mean());observed=float(actual.mean())
            req(abs(predicted-saved_gain)<2e-9 and abs(predicted-att["solver"]["rounded_gain"])<2e-9,"objective parity")
            req(abs(observed-att["gain"])<2e-9,"actual parity")
            flips=np.count_nonzero(mask!=(a1>0),axis=1)
            def group(sel):
                a=values[sel];return {"n":int(sel.sum()),"means":dict(zip(names,map(float,a.mean(0)))),"flip_rows":int(np.count_nonzero(flips[sel])),"wrong_before":int(np.count_nonzero(m0[sel]<=0)),"wrong_after":int(np.count_nonzero(m1[sel]<=0)),"CE_increase_rows":int(np.count_nonzero(actual[sel]<0))}
            # Top loss increase rows and row-level attribution for audit.
            rows=[{"i":k,"q":int(q[k]),"left":int(i[k]),"right":int(j[k]),"label":int(y[k]),"m0":float(m0[k]),"m1":float(m1[k]),"delta_margin_linear":float(dm_lin[k]),"relu_flips":int(flips[k]),"terms":dict(zip(names,map(float,values[k])))} for k in range(192)]
            allrows[f"{seed}/W{step}"]=rows
            rejected=step>t["results"][z]["committed_total"]
            result={"step":step,"rejected":rejected,"all":group(np.ones(192,dtype=bool)),"by_q":[{"q":k,**group(q==k)} for k in range(4)],"margin_closure":closure,"CE_closure":ce_close,"LP_objective_error":abs(predicted-saved_gain),"top_CE_increase":[rows[k] for k in np.argsort(actual)[:5]]}
            results[z].append(result)
    req(sum(map(len,results.values()))==13,"transition count")
    for name,h in (("A","8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c"),("B","9b401efbdd3834175e7378b9a394946b5a9798ec0862cec8a256392453c918b8")):
        pin(R/"diagnostics/B306_CP154_HANDOVER_V01/CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    O.mkdir();members={}
    def save(n,v):
        data=wire(v);p=O/n
        with p.open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req(p.read_bytes()==data,"readback");members[n]={"sha256":sha(data),"bytes":len(data)}
    save("rows.json",allrows)
    save("terminal.json",{"parent":171,"source":sys.argv[1],"knowledge_ids":59,"parent_members":113,"inherited_members":44,"transitions":13,"rows":2496,"model_calls":0,"LP_calls":0,"new_candidates":0,"updates":0,"results":results,"members":dict(members),"limits":["sealed endpoint algebra, no causal intervention","fit CE only for rejected candidates; no observer predictions for rejected candidates","one additive decomposition using CE tangent at anchor","two seeds, same task"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"transitions":13,"rows":2496,"model_calls":0,"LP_calls":0}))
if __name__=="__main__":main()
