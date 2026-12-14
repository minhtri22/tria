"""CP154 offline first-failure localization. Standard-library evidence arithmetic only.
No model import, forward, optimizer, TEST execution, or intervention."""
import sys,math,struct,json,hashlib,time,os
from pathlib import Path
from itertools import product
from collections import Counter
ROOT=Path(__file__).resolve().parent
SRC=ROOT/"diagnostics/SSP_FROZEN_CAPABILITY_EVALUATION_V01"
OUT=ROOT/"diagnostics/CSR_SEALED_FAILURE_LOCALIZATION_V01"
ICC=Path(r"D:\WORK\RESEARCH\ICC")/"diagnostics/CCC_A001_V02"
SSP=ROOT/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"
START=time.monotonic()
def req(ok,msg):
    if not ok:raise RuntimeError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes();req(sha(b)==h,"pin "+str(p));return b
def wire(x):return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def put(p,b):
    req(time.monotonic()-START<115,"deadline")
    req(sum(x.stat().st_size for x in OUT.iterdir() if x.is_file())+len(b)<16<<20,"artifact cap")
    with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
    req(p.read_bytes()==b,"readback")
def keys(t):
    return [(r,e,x,q) for r in range(4) for e in range(2) for x in product(range(2),repeat=4) for q in product(range(4),repeat=t)]
def roles(r,e,t):
    j=(r+t)%4
    return (r,j) if (e+t-1)%2==0 else (j,r)
def sig(d):
    if d>=0:return 1/(1+math.exp(-d))
    v=math.exp(d);return v/(1+v)
def sign(x):return (x>.5)-(x<.5)
def group(q):return "K1" if max(q)<2 else "K2" if min(q)>=2 else "mixed"
def rawbytes(v):return struct.pack("<"+"d"*len(v),*v)
def weights(raw):
    R=struct.unpack("<16d",raw[:128]);w=[]
    for j in range(4):
        v=R[j*4:j*4+4];e=[math.exp(x-max(v)) for x in v];w.append([x/math.fsum(e) for x in e])
    return w
def bounds(v):
    return {"min":min(v),"max":max(v)} if v else None
def main():
    req(len(sys.argv)==2,"source digest");pin(Path(__file__),sys.argv[1])
    man=json.loads(pin(SRC/"manifest.json","1659b7d67c8521cc565285b320a279b37bcbe3286d9e3ed7baaa6f15c75e9eb5"))
    for n,m in man.items():req(len(pin(SRC/n,m["sha256"]))==m["bytes"],"member length")
    term=json.loads(pin(SRC/"terminal.json","2450d8a24b1ee86d766f516dc2c1b43190def3b2bd30b561775bf2071791ae2b"))
    seal=json.loads(pin(SRC/"prediction_release.json","af9ac96e60724f1b6d8205c8ea3e7047ad95fd602a67275fad883630e193d406"))
    req(all(man[k]==v for k,v in seal["members"].items()) and seal["counts"]==term["counts"]=={"rows":43520,"batches":14,"updates":0,"LP":0},"prediction closure")
    draw=json.loads(pin(ICC/"private/draw.json","217a41f8a1c805a59947fa47f58c89e3cbd59f972298230abacc056ffb7dd484"))
    tables=draw["tables"]
    req(tables==[[0,0,1,0],[0,1,1,1],[1,1,0,1],[0,0,0,1]],"truth tables") if isinstance(tables[0],list) else None
    OUT.mkdir(exist_ok=False)
    results={};total=0
    for key,seed in (("A",227),("B",349)):
        raw=pin(SSP/(key+"_state.bin"),term["weight_hashes"][key]);w=weights(raw)
        # Hard panels are observed matched controls; no counterfactual inference calls.
        hard={};oracle={};prev={};good={};root={};records=[];first=[];bydepth={};allfail=Counter();firsttypes=Counter();transition=Counter();srcops=Counter();dstops=Counter();parentmargin=[];routeparent=[];computeparent=[];bothparent=[];routeidentity=[];first_by_group=Counter();roots=Counter();rootid={}
        for t in (1,2,3):
            ks=keys(t);hb=pin(SRC/key/f"composition-W1000-H-d{t}.bin",man[f"{key}/composition-W1000-H-d{t}.bin"]["sha256"])
            sb=pin(SRC/key/f"composition-W1000-S-d{t}.bin",man[f"{key}/composition-W1000-S-d{t}.bin"]["sha256"])
            req(len(hb)==len(sb)==len(ks)*96,"depth bytes")
            nprev={};nora={};ngood={};nroot={};hnext={};stats={}
            for ix,(k,h,s) in enumerate(zip(ks,struct.iter_unpack("<12d",hb),struct.iter_unpack("<12d",sb))):
                r,e,x,q=k;i,j=roles(r,e,t);par=(r,e,x,q[:-1]);b=tuple(x if t==1 else oracle[par])
                target=int(tables[q[-1]][2*b[i]+b[j]])
                bo=list(b);bo[r]=target;bo=tuple(bo)
                pre,post=s[:4],s[4:8];z0,z1,ui,uj=s[8:];d=z1-z0
                req(all(map(math.isfinite,s+h)) and all(0<=v<=1 for v in pre+post),"finite")
                req(rawbytes(pre)==rawbytes(tuple(map(float,x)) if t==1 else prev[par][4:8]),"soft chain")
                req(rawbytes(h[:4])==rawbytes(tuple(map(float,b))) and rawbytes(h[4:8])==rawbytes(tuple(map(float,bo))),"hard control state")
                req((2*target-1)*(h[9]-h[8])>0 and sign(h[10])==2*b[i]-1 and sign(h[11])==2*b[j]-1,"hard control exact")
                req(rawbytes((post[r],))==rawbytes((sig(d),)) and all(rawbytes((pre[v],))==rawbytes((post[v],)) for v in range(4) if v!=r),"soft continuation")
                for role,u in ((i,ui),(j,uj)):
                    v=math.fsum(a*z for a,z in zip(w[role],pre))
                    req(abs(v-u)<=2e-15 and sign(v)==sign(u),"route provenance")
                lm=(2*target-1)*d;sm=(2*target-1)*(post[r]-.5)
                rm=[(2*b[i]-1)*(ui-.5),(2*b[j]-1)*(uj-.5)]
                route_ok=min(rm)>0;logit_ok=lm>0;state_ok=sm>0
                local=route_ok and logit_ok and state_ok;parent_ok=t==1 or good[par]
                g=group(q);st=stats.setdefault(g,Counter());st["rows"]+=1;st["local_correct"]+=int(local);st["correct"]+=int(local and parent_ok)
                ngood[k]=local and parent_ok;nprev[k]=s;nora[k]=bo
                if not ngood[k]:
                    isfirst=parent_ok and not local
                    typ=("ROUTE_AND_LOGIT" if not route_ok and not logit_ok else "ROUTE_ONLY" if not route_ok and logit_ok and state_ok else "LOGIT_WITH_CORRECT_ROUTE" if route_ok and not logit_ok else "STATE_ONLY" if route_ok and logit_ok and not state_ok else "ROUTE_AND_STATE" if not route_ok else "OTHER")
                    if isfirst:
                        rid=f"{key}/d{t}/{ix}";nroot[k]=rid;st["first"]+=1;firsttypes[typ]+=1;first_by_group[f"d{t}/{g}/{typ}"]+=1
                        srcops[str(q[-2]) if t>1 else "none"]+=1;dstops[str(q[-1])]+=1
                        transition["->".join(map(str,q[-2:]))]+=1
                        pm=(2*b[r]-1)*(pre[r]-.5)
                        hm=(2*b[r]-1)*(h[r]-.5)
                        parentmargin.append(pm)
                        if typ=="ROUTE_ONLY":routeparent.append(pm)
                        elif typ=="LOGIT_WITH_CORRECT_ROUTE":computeparent.append(pm)
                        elif typ=="ROUTE_AND_LOGIT":bothparent.append(pm)
                        # Routing error due to observed continuous input vs observed hard counterpart.
                        deltas=[w[i][r]*(pre[r]-b[r]),w[j][r]*(pre[r]-b[r])]
                        req(max(abs(ui-h[10]-deltas[0]),abs(uj-h[11]-deltas[1]))<=4e-15,"route deviation identity")
                        if not route_ok:routeidentity.append(max(abs(ui-h[10]-deltas[0]),abs(uj-h[11]-deltas[1])))
                        rootid[rid]={"depth":t,"group":g,"type":typ,"chain":list(q)}
                    else:
                        rid=root[par];nroot[k]=rid;st["inherited"]+=1;st["inherited_local_fail"]+=int(not local);st["inherited_local_pass"]+=int(local)
                    roots[rid]+=1;allfail[f"d{t}/{g}"]+=1
                    rr={"id":f"{key}/d{t}/{ix}","root":rid,"first":isfirst,"type":typ if not local else "LOCAL_PASS_INHERITED","key":[r,e,list(x),list(q)],"roles":[i,j],"oracle_pre":b,"target":target,"soft_pre":pre,"soft_post":post,"soft_logits":[z0,z1],"soft_routes":[ui,uj],"hard_logits":h[8:10],"hard_routes":h[10:12],"logit_margin":lm,"state_margin":sm,"route_margins":rm,"parent_state_margin":(2*b[r]-1)*(pre[r]-.5),"parent_state_error":abs(pre[r]-b[r]),"route_ok":route_ok,"logit_ok":logit_ok,"state_ok":state_ok,"local_ok":local}
                    records.append(rr)
                    if isfirst:first.append(rr)
            for g,st in stats.items():
                old=term["results"][key]["composition"][f"S/{t}"][g]
                req(st["rows"]==old["rows"] and st["correct"]==old["correct"] and st["local_correct"]==old["local"],"CP154 score parity")
            bydepth[str(t)]={g:dict(v) for g,v in stats.items()}
            total+=len(ks);prev=nprev;oracle=nora;good=ngood;root=nroot
        req(len(records)==sum(allfail.values()) and len(first)==sum(firsttypes.values()) and sum(roots.values())==len(records),"failure closure")
        req(pin(SSP/(key+"_state.bin"),term["weight_hashes"][key])==raw,"weight immutable")
        # Confidence is descriptive, not a proven intervention or a threshold selected from TEST.
        examples={typ:next(x for x in first if x["type"]==typ) for typ in firsttypes}
        report={"seed":seed,"rows":10752,"all_failed_prefixes":len(records),"first_failures":len(first),"inherited":len(records)-len(first),"first_types":dict(firsttypes),"first_by_group":dict(first_by_group),"by_depth":bydepth,"previous_operator":dict(srcops),"current_operator":dict(dstops),"transition":dict(transition),"parent_state_margin":bounds(parentmargin),"parent_margin_route_only":bounds(routeparent),"parent_margin_logit_route_ok":bounds(computeparent),"parent_margin_both":bounds(bothparent),"route_delta_max_residual":max(routeidentity,default=0),"examples":examples,"root_cluster_sizes":dict(Counter(roots.values())),"roots":rootid}
        put(OUT/(key+"_failures.jsonl"),b"".join(wire(x)+b"\n" for x in records))
        put(OUT/(key+"_first.jsonl"),b"".join(wire(x)+b"\n" for x in first))
        results[key]=report
    req(total==21504,"soft quota")
    terminal={"status":"COMPLETE_PENDING_DISTINCT","source_sha256":sys.argv[1],"parent_terminal_sha256":sha((SRC/"terminal.json").read_bytes()),"parent_manifest_sha256":sha((SRC/"manifest.json").read_bytes()),"verified_parent_members":len(man),"soft_rows":total,"matched_hard_rows":total,"new_model_forwards":0,"new_model_batches":0,"updates":0,"LP":0,"results":results,"elapsed_s":time.monotonic()-START,"limitation":"Observational first-failure partition and exact routing arithmetic on sealed observations. Does not establish causal sufficiency of stronger output or alternative routing; no new forward, no intervention, no refit. Correct-route wrong-logit indicates failure on intermediate operand domain, not proof of a unique internal cause."}
    put(OUT/"terminal.json",wire(terminal));put(OUT/"manifest.json",wire({p.name:{"bytes":p.stat().st_size,"sha256":sha(p.read_bytes())} for p in sorted(OUT.iterdir())}))
    print(json.dumps({"status":terminal["status"],"first":{k:v["first_failures"] for k,v in results.items()},"elapsed":terminal["elapsed_s"]}))
if __name__=="__main__":main()
