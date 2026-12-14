"""CP178 offline retention localization. No model import/call, solver, new state or candidate.
All margins/routes from sealed endpoints. Source-derived algebra for paired-input differences.
"""
import os,sys,hashlib,json
from pathlib import Path
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01"
C=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01"
O=R/"diagnostics/TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_V01"
G=.04999+1e-10; guard=1e-10; gate=G+1e-6; tol=1e-9
def req(x,m):
    if not x:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(p,h):
    x=p.read_bytes();req(sha(x)==h,"pin "+str(p));return x
def wire(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    for n,h in (
        ("TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01.py","8c58e1047afa12fdea97ce313dfaf51dc66babcd3f0164e4a479c926e7d20506"),
        ("TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_SCIENTIFIC_LINEAGE_V01_VI.md","28670ca91880c3c6a6165be3cc1c829a52535dfcc5b4110e431c99434c932072"),
        ("TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529"),
        ("diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5")):pin(R/n,h)
    def package(p,h,n,rel):
        t=json.loads(pin(p/"terminal.json",h));raw={k:pin(p/k,v["sha256"]) for k,v in t["members"].items()}
        req(len(raw)==n and all(len(v)==t["members"][k]["bytes"] for k,v in raw.items()),"inventory")
        a=json.loads(raw[rel]);req(all(t["members"][k]==v for k,v in a["members"].items()),"release")
        return t,raw
    t,raw=package(P,"5d60498608a79e3f565473ad82d271e30e4aa11ce58259899b52ea7fd516b90f",156,"trajectory_release.json")
    ct,cr=package(C,"3d6ed2ae44542d202c4e0cd780d15875058292fcf14041fa4660a0a6bd95b7ea",32,"candidate_release.json")
    def ar(b,n):return np.frombuffer(b,dtype="<f8").reshape(n,-1)
    X=ar(raw["reference.bin"],768);Y=ar(raw["retention_observer.bin"],768)
    def key(row):return tuple([int(row[4:8].argmax()),int(row[8:12].argmax()),int(row[12:16].argmax())]+list(map(int,row[:4]>=.5)))
    ix={key(row):j for j,row in enumerate(X)};iy={key(row):j for j,row in enumerate(Y)}
    req(len(ix)==len(iy)==768 and ix.keys()==iy.keys(),"semantic pairing")
    order=np.array([iy[key(row)] for row in X]);Y=Y[order]
    req(np.array_equal(X[:,4:],Y[:,4:]) and np.array_equal(X[:,:4]>=.5,Y[:,:4]>=.5),"same roles and bits")
    # Exact retention generator: near-binary [2^-22,2^-22+2^-20], reflected for ones.
    lo=2**-22;hi=lo+2**-20
    for A in (X,Y):
        n=np.minimum(A[:,:4],1-A[:,:4]);req((n>=lo-tol).all() and (n<=hi+tol).all(),"domain")
    q=X[:,4:8].argmax(1);i=X[:,8:12].argmax(1);j=X[:,12:16].argmax(1);rows=np.arange(768)
    bits=X[:,:4]>=.5;tables=("0010","0111","1101","0001")
    y=np.array([int(tables[qq][2*int(v[ii])+int(v[jj])]) for v,qq,ii,jj in zip(bits,q,i,j)])
    s=2*y-1;rs=2*np.column_stack((bits[rows,i],bits[rows,j])).astype(int)-1
    def dec(buf):
        v=np.frombuffer(buf,dtype="<f8");req(len(v)==306,"state")
        return v[:16].reshape(4,4),v[16:208].reshape(32,6),v[208:240],v[240:304].reshape(2,32),v[304:]
    def mar(z):return s*(z[:,1]-z[:,0])
    def route(z):return rs*(z[:,2:]-.5)
    result={};detail={};cache={}
    for seed in (227,349):
        z=str(seed);result[z]=[]
        for st in t["results"][z]["states"]:
            k=st["step"];prefix=z+f"_W{k}"
            buf=raw[prefix+("_state.bin" if k==0 else "_candidate.bin")]
            req(sha(buf)==st["sha256"],"state binding")
            rp=ar(cr[z+"_candidate_reference_prediction.bin"] if k==0 else raw[prefix+"_reference_prediction.bin"],768)
            op=ar(raw[prefix+"_retention_prediction.bin"],768)[order]
            R0,M,b,V,d=dec(buf);w=V[1]-V[0]
            mR,mO=mar(rp),mar(op);rR,rO=route(rp),route(op)
            goodR=(mR>=G)&(rR>guard).all(1);goodO=(mO>=G)&(rO>guard).all(1)
            req(int(goodR.sum())==st["reference"]["correct"] and int(goodO.sum())==st["observer"]["retention"]["correct"],"score parity")
            req(abs(float(mR.min())-min(v["min_signed_logit"] for v in st["reference"]["by_q"]))<tol and abs(float(mO.min())-min(v["min_signed_logit"] for v in st["observer"]["retention"]["by_q"]))<tol,"minimum parity")
            # Reconstruct only hidden terms using sealed routed operands, never call forward.
            fR=np.column_stack((rp[:,2:],X[:,4:8]));fO=np.column_stack((op[:,2:],Y[:,4:8]))
            aR=fR@M.T+b;aO=fO@M.T+b;mask=aR>0
            da=(op[:,2:]-rp[:,2:])@M[:,:2].T
            rho=np.maximum(aO,0)-np.maximum(aR,0)-mask*(aO-aR)
            lin=s*((mask*da)@w);relu=s*(rho@w);gap=mO-mR
            err=float(abs(gap-lin-relu).max());req(err<tol,"input margin closure")
            e=np.exp(R0-R0.max(1,keepdims=True));P0=e/e.sum(1,keepdims=True)
            # Exact linear input derivative at frozen router, not new route predictions.
            dx=Y[:,:4]-X[:,:4];dr=dx@P0.T;du=np.column_stack((dr[rows,i],dr[rows,j]))
            uerr=float(abs(du-(op[:,2:]-rp[:,2:])).max());req(uerr<tol,"route difference closure")
            # Split signed linear input difference by each of four physical input coordinates.
            gu=(mask*(s[:,None]*w))@M[:,:2]
            Jx=gu[:,0,None]*P0[i]+gu[:,1,None]*P0[j]
            xparts=Jx*dx
            req(float(abs(xparts.sum(1)-lin).max())<tol,"input derivative closure")
            # Real arithmetic conservative bound for arbitrary jitter in same semantic box.
            # |du| <= width because row-softmax weights positive sum 1.
            # ReLU is 1-Lipschitz; this is analysis, not a new constraint.
            width=2**-20
            global_box=float(width*np.sum(abs(w)*abs(M[:,:2]).sum(1)))
            # A sharper fixed-state local cell bound based on reference-specific box endpoints.
            low=np.where(bits,1-hi,lo);high=np.where(bits,1-lo,hi)
            dl=low-X[:,:4];dh=high-X[:,:4]
            ul=np.column_stack(((dl@P0.T)[rows,i],(dl@P0.T)[rows,j]))
            uh=np.column_stack(((dh@P0.T)[rows,i],(dh@P0.T)[rows,j]))
            aa=M[:,:2]
            al=ul@np.maximum(aa,0).T+uh@np.minimum(aa,0).T
            ah=uh@np.maximum(aa,0).T+ul@np.minimum(aa,0).T
            # If all cells stay in same activation region over full jitter box,
            # the exact affine margin lower bound is sum of per-coordinate minima.
            stable=((aR+al>0)&mask)|((aR+ah<=0)&~mask)
            stable_rows=stable.all(1)
            linear_min=np.minimum(Jx*dl,Jx*dh).sum(1)
            # Always sound interval bound for unstable rows, retain stable affine case.
            hlo=np.maximum(aR+al,0)-np.maximum(aR,0)
            hhi=np.maximum(aR+ah,0)-np.maximum(aR,0)
            cc=s[:,None]*w
            box_gap=np.where(stable_rows,linear_min,np.minimum(cc*hlo,cc*hhi).sum(1))
            box_lower=mR+box_gap
            req(float((box_lower-mO).max())<tol,"box bound check")
            # Route lower signed bound for full cell.
            box_route=rR+np.minimum(rs*ul,rs*uh)
            req(float((box_route-rO).max())<tol,"route box bound")
            dct={"step":k,"ref_pass":int(goodR.sum()),"obs_pass":int(goodO.sum()),"wrong_labels":int((mO<=0).sum()),"route_fail":int((rO<=guard).any(1).sum()),"ref_min":float(mR.min()),"obs_min":float(mO.min()),"ref_gate_fail":int((mR<gate).sum()),"gap_min":float(gap.min()),"gap_max":float(gap.max()),"max_abs_gap":float(abs(gap).max()),"max_abs_input_delta":float(abs(dx).max()),"max_abs_route_delta":float(abs(du).max()),"flip_rows":int((mask!=(aO>0)).any(1).sum()),"stable_box_rows":int(stable_rows.sum()),"box_min":float(box_lower.min()),"box_below_G":int((box_lower<G).sum()),"box_route_min":float(box_route.min()),"global_box_loss_bound":global_box,"closure":err,"route_closure":uerr,"failed_ref_indices":np.flatnonzero(~goodR).tolist(),"failed_obs_indices":np.flatnonzero(~goodO).tolist()}
            result[z].append(dct)
            cache[(seed,k)]={"mR":mR,"mO":mO,"rR":rR,"rO":rO,"gap":gap,"lin":lin,"relu":relu,"du":du,"xparts":xparts,"stable":stable_rows,"box":box_lower,"box_route":box_route,"Jx":Jx,"pre":aR,"pre_obs":aO,"mask":mask,"rp":rp,"op":op}
            detail[prefix]=[{"reference_index":int(n),"observer_index":int(order[n]),"q":int(q[n]),"left":int(i[n]),"right":int(j[n]),"bits":bits[n].astype(int).tolist(),"label":int(y[n]),"m_ref":float(mR[n]),"m_obs":float(mO[n]),"routes_ref":rR[n].tolist(),"routes_obs":rO[n].tolist(),"input_gap":float(gap[n]),"linear_gap":float(lin[n]),"relu_gap":float(relu[n]),"box_lower":float(box_lower[n]),"stable_box":bool(stable_rows[n]),"box_route":box_route[n].tolist()} for n in rows]
    failed=result["349"][-1]["failed_obs_indices"];req(len(failed)==1 and result["349"][-1]["step"]==6,"unique failure")
    n=failed[0];a=cache[(349,5)];b=cache[(349,6)]
    bounds=ar(raw["349_W6_reference_bounds.bin"],768)
    def witness(c):
        return {k:(c[k][n].tolist() if np.ndim(c[k][n]) else float(c[k][n])) for k in ("mR","mO","rR","rO","gap","lin","relu","du","xparts","Jx","box","box_route","rp","op")}
    target={"reference_index":n,"observer_index":int(order[n]),"q":int(q[n]),"left":int(i[n]),"right":int(j[n]),"bits":bits[n].astype(int).tolist(),"label":int(y[n]),"reference_x":X[n,:4].tolist(),"observer_x":Y[n,:4].tolist(),"delta_x":dx[n].tolist(),"W5":witness(a),"W6":witness(b),"W5_W6_reference_margin_change":float(b["mR"][n]-a["mR"][n]),"W5_W6_observer_margin_change":float(b["mO"][n]-a["mO"][n]),"gap_change":float(b["gap"][n]-a["gap"][n]),"W6_bound":bounds[n].tolist(),"W6_ref_slack":float(b["mR"][n]-bounds[n,0]),"W6_ref_gate_diff":float(b["mR"][n]-gate),"W6_observer_threshold_diff":float(b["mO"][n]-G),"W5_stable_box":bool(a["stable"][n]),"W6_stable_box":bool(b["stable"][n]),"W5_flip_cells":np.flatnonzero(a["mask"][n]!=(a["pre_obs"][n]>0)).tolist(),"W6_flip_cells":np.flatnonzero(b["mask"][n]!=(b["pre_obs"][n]>0)).tolist()}
    # Parameter-vs-input paired difference, with signed weight changes and existing preactivations.
    R5,M5,b5,V5,d5=dec(raw["349_W5_candidate.bin"]);R6,M6,b6,V6,d6=dec(raw["349_W6_candidate.bin"])
    target["parameter_delta_linf"]={k:float(abs(v1-v0).max()) for k,v0,v1 in zip(("R","M","b","V","d"),(R5,M5,b5,V5,d5),(R6,M6,b6,V6,d6))}
    # Compare fixed activation sensitivities between W5/W6; decomposition of observed input-gap change,
    # not a counterfactual forward. Jx5 and Jx6 act on identical dx.
    target["input_gap_change_by_coordinate"]=((b["Jx"][n]-a["Jx"][n])*dx[n]).tolist()
    target["input_gap_change_relu"]=float(b["relu"][n]-a["relu"][n])
    target["nearby_same_q"]=[detail["349_W6"][j] for j in np.argsort(b["mO"])[:5]]
    target["S227_same_cell"]={str(k):{"mR":float(cache[(227,k)]["mR"][n]),"mO":float(cache[(227,k)]["mO"][n]),"gap":float(cache[(227,k)]["gap"][n]),"box":float(cache[(227,k)]["box"][n])} for k in (0,5,6,8)}
    req(abs(target["gap_change"]-sum(target["input_gap_change_by_coordinate"])-target["input_gap_change_relu"])<tol,"difference in differences")
    O.mkdir();members={}
    def save(n,v):
        data=wire(v);p=O/n
        with p.open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req(p.read_bytes()==data,"readback");members[n]={"sha256":sha(data),"bytes":len(data)}
    save("paired_rows.json",detail)
    save("terminal.json",{"parent":178,"source":sys.argv[1],"parent_members":156,"inherited_members":32,"semantic_pairs":768,"states":16,"paired_state_rows":12288,"model_calls":0,"LP_calls":0,"new_candidates":0,"updates":0,"results":result,"target":target,"members":dict(members),"limits":["source-derived endpoint algebra only; no model calls or intervention","box bound applies to exact near-binary jitter generator, real arithmetic with observed numerical tolerance, not formal FP64 interval certificate","no claim of general input domain"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"target":target,"model_calls":0},sort_keys=True))
if __name__=="__main__":main()
