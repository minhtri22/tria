"""CP182 offline objective localization, sealed predictions only.
No model import, forward, LP, candidate, objective tuning or observer selection.
"""
import os,sys,hashlib,json
from pathlib import Path
from itertools import product,permutations
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
R=Path(__file__).resolve().parent
O=R/"diagnostics/TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01"
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(p,h):
    x=p.read_bytes();req(sha(x)==h,"pin "+str(p));return x
def wire(x):return (json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode()
def main():
    req(len(sys.argv)==2,"digest");pin(Path(__file__),sys.argv[1])
    for n,h in (
        ("TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529"),
        ("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01.py","b258f91920087436b856551ce1dc6afedc20b984266b337d67d6e2c60a88c6ab"),
        ("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","2f5c3e23be2a215d1884ddcf2f4487744e4e41bd46a84d501ee0ad3be98c7803"),
        ("TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01.py","8c58e1047afa12fdea97ce313dfaf51dc66babcd3f0164e4a479c926e7d20506"),
        ("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_SCIENTIFIC_DESIGN_V01_VI.md","8d3ce93cabfe8d21803c4dba09928cb508e0498a3b56867d81373b727d3d658c")):pin(R/n,h)
    def pack(name,h,n,release):
        p=R/"diagnostics"/name;t=json.loads(pin(p/"terminal.json",h))
        raw={k:pin(p/k,v["sha256"]) for k,v in t["members"].items()}
        req(len(raw)==n and all(len(v)==t["members"][k]["bytes"] for k,v in raw.items()),"inventory")
        rel=json.loads(raw[release]);req(all(t["members"][k]==v for k,v in rel["members"].items()),"release")
        return t,raw,len(rel["members"])
    d,dr,db=pack("TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01","c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f",39,"candidate_release.json")
    c,cr,cb=pack("TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01","5d60498608a79e3f565473ad82d271e30e4aa11ce58259899b52ea7fd516b90f",156,"trajectory_release.json")
    f,fr,fb=pack("TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01","3d6ed2ae44542d202c4e0cd780d15875058292fcf14041fa4660a0a6bd95b7ea",32,"candidate_release.json")
    req(dr["fit.bin"]==cr["fit.bin"]==fr["fit.bin"],"fit bytes")
    def ar(raw,n):return np.frombuffer(raw,dtype="<f8").reshape(n,-1)
    tables=("0010","0111","1101","0001")
    def roster(raw,split):
        X=ar(raw,192 if split=="fit" else 768);meta=[]
        for g,(q,(i,j)) in enumerate(product(range(4),permutations(range(4),2))):
            for cell in range(16):
                a,b=divmod(cell,4);seen=a%2==(g+b//2)%2 and b%2==(g//2+a//2)%2
                if split=="fit" and not seen:continue
                n=len(meta);x=X[n];req(x[4+q]==x[8+i]==x[12+j]==1,"roster order")
                shift=-.012 if split=="fit" else .012
                req(abs(x[i]-(.22,.55,.65,.82)[a]-shift)<=.004+1e-12 and abs(x[j]-(.18,.35,.45,.77)[b]-shift)<=.004+1e-12,"cell geometry")
                y=int(tables[q][2*int(x[i]>=.60)+int(x[j]>=.40)])
                req(y==int(tables[q][2*int(a>=2)+int(b>=2)]),"semantic label")
                meta.append((q,i,j,a,b,y,int(seen),float(x[i]),float(x[j])))
        req(len(meta)==len(X),"roster length")
        return X,np.asarray(meta)
    fit,fm=roster(dr["fit.bin"],"fit");obs,om=roster(dr["k3_observer.bin"],"observer");oldobs,cm=roster(cr["k3_observer.bin"],"observer")
    rowsout={};results={};closure=0.;nrows=0
    def compare(name,X,meta,pa,pb,expected0,expected1):
        nonlocal closure,nrows
        n=len(X);pa=ar(pa,n);pb=ar(pb,n);req(pa.shape==pb.shape==(n,4) and np.isfinite(pa).all() and np.isfinite(pb).all(),"panel")
        y=meta[:,5].astype(int);q=meta[:,0].astype(int);s=2*y-1
        m0=s*(pa[:,1]-pa[:,0]);m1=s*(pb[:,1]-pb[:,0]);l0=np.logaddexp(0,-m0);l1=np.logaddexp(0,-m1);gain=l0-l1
        ok0=m0>0;ok1=m1>0;tag=2*ok0.astype(int)+ok1.astype(int)
        dm=m1-m0;route_delta=pb[:,2:]-pa[:,2:]
        for m,l,ok,ex in ((m0,l0,ok0,expected0),(m1,l1,ok1,expected1)):
            req(abs(float(l.mean())-ex["CE"])<1e-10 and int(ok.sum())==ex["correct"],"score parity "+name)
            req([int(ok[q==k].sum()) for k in range(4)]==[v["correct"] for v in ex["by_q"]],"q parity")
        def stat(mask):
            k=int(mask.sum())
            return {"n":k,"correct_before":int((mask&ok0).sum()),"correct_after":int((mask&ok1).sum()),"gain_sum":float(gain[mask].sum()),"gain_mean_panel":float(gain[mask].sum()/n),"gain_mean_group":float(gain[mask].mean()) if k else None,"margin_delta_mean":float(dm[mask].mean()) if k else None,"improved_margin":int((mask&(dm>0)).sum()),"worsened_margin":int((mask&(dm<0)).sum()),"gain_positive_sum":float(gain[mask&(gain>0)].sum()),"gain_negative_sum":float(gain[mask&(gain<0)].sum()),"transitions":{g:{"n":int((mask&(tag==v)).sum()),"gain_sum":float(gain[mask&(tag==v)].sum()),"gain_mean_panel":float(gain[mask&(tag==v)].sum()/n)} for v,g in enumerate(("WW","WC","CW","CC"))}}
        allstat=stat(np.ones(n,dtype=bool));groups=allstat["transitions"]
        err=abs(sum(v["gain_sum"] for v in groups.values())-float(gain.sum()));closure=max(closure,err);req(err<1e-10,"CE closure")
        req(groups["WC"]["n"]-groups["CW"]["n"]==int(ok1.sum())-int(ok0.sum()),"flip closure")
        req(abs(float(gain.mean())-(float(l0.mean())-float(l1.mean())))<1e-12,"CE mean closure")
        # Confidence refers only to signed margin, not calibration.
        res={"CE_before":float(l0.mean()),"CE_after":float(l1.mean()),"gain":float(gain.mean()),"all":allstat,"by_q":{str(k):stat(q==k) for k in range(4)},"by_label":{str(k):stat(y==k) for k in range(2)},"by_q_label":{str(k)+":"+str(j):stat((q==k)&(y==j)) for k in range(4) for j in range(2)},"fit_cell_seen":stat(meta[:,6]==1),"fit_cell_unseen":stat(meta[:,6]==0),"route_max_abs_delta":float(abs(route_delta).max()),"zero_margin_before":int((m0==0).sum()),"zero_margin_after":int((m1==0).sum())}
        def row(k):
            return {"row":int(k),"q":int(q[k]),"roles":meta[k,1:3].astype(int).tolist(),"operand_levels":meta[k,3:5].astype(int).tolist(),"label":int(y[k]),"fit_cell_seen":bool(meta[k,6]),"operands":meta[k,7:9].tolist(),"margin_before":float(m0[k]),"margin_after":float(m1[k]),"CE_gain":float(gain[k]),"tag":("WW","WC","CW","CC")[tag[k]],"routes_before":pa[k,2:].tolist(),"routes_after":pb[k,2:].tolist()}
        res["flips"]=[row(k) for k in np.flatnonzero(ok0!=ok1)]
        res["largest_gains"]=[row(k) for k in np.argsort(-gain,kind="stable")[:5]]
        res["largest_losses"]=[row(k) for k in np.argsort(gain,kind="stable")[:5]]
        rowsout[name]=[row(k) for k in range(n)];results[name]=res;nrows+=n
    for seed,step in ((227,8),(349,5)):
        z=str(seed);pre=z+f"_W{step}"
        req(dr[z+"_anchor.bin"]==cr[pre+"_candidate.bin"],"anchor binding")
        compare("RDP_"+z+"_fit",fit,fm,cr[pre+"_fit_prediction.bin"],dr[z+"_fit_prediction.bin"],d["results"][z]["check"]["fit_before"],d["results"][z]["check"]["fit_after"])
        compare("RDP_"+z+"_observer",obs,om,dr[z+"_anchor_K3_prediction.bin"],dr[z+"_candidate_K3_prediction.bin"],d["results"][z]["observer"]["anchor"]["K3"],d["results"][z]["observer"]["candidate"]["K3"])
        st=c["results"][z]["states"]
        for k in range(1,len(st)):
            compare(f"CMT_{z}_W{k-1}_W{k}_fit",fit,fm,fr[z+"_candidate_fit_prediction.bin"] if k==1 else cr[z+f"_W{k-1}_fit_prediction.bin"],cr[z+f"_W{k}_fit_prediction.bin"],st[k-1]["fit"],st[k]["fit"])
            compare(f"CMT_{z}_W{k-1}_W{k}_observer",oldobs,cm,cr[z+f"_W{k-1}_K3_prediction.bin"],cr[z+f"_W{k}_K3_prediction.bin"],st[k-1]["observer"]["K3"],st[k]["observer"]["K3"])
    st=c["results"]["349"]["states"]
    compare("CMT_349_W2_W6_observer",oldobs,cm,cr["349_W2_K3_prediction.bin"],cr["349_W6_K3_prediction.bin"],st[2]["observer"]["K3"],st[6]["observer"]["K3"])
    compare("CMT_349_W2_W6_fit",fit,fm,cr["349_W2_fit_prediction.bin"],cr["349_W6_fit_prediction.bin"],st[2]["fit"],st[6]["fit"])
    O.mkdir();members={}
    def save(n,v):
        data=wire(v);p=O/n
        with p.open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req(p.read_bytes()==data,"readback");members[n]={"sha256":sha(data),"bytes":len(data)}
    save("paired_rows.json",rowsout);save("decomposition.json",results)
    small={}
    for name,v in results.items():
        small[name]={k:v[k] for k in ("CE_before","CE_after","gain","all","by_q","fit_cell_seen","fit_cell_unseen","route_max_abs_delta")}
    save("terminal.json",{"parent":182,"source":sys.argv[1],"members":dict(members),"verified_members":[39,156,32],"release_bindings":[db,cb,fb],"comparisons":len(results),"paired_rows":nrows,"max_CE_sum_closure":closure,"model_calls":0,"LP":0,"candidates":0,"updates":0,"results":small,"limits":["paired sealed endpoints, no interventions","gain partitions descriptive, not causal optimizer ablation","seen/unseen means exact roster cell membership, not independence or proof of generalization","CE is not calibration"]})
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"comparisons":len(results),"rows":nrows,"model_calls":0},sort_keys=True))
if __name__=="__main__":main()
