"""Independent offline CP154 scoring and exact handover. No model execution."""
import hashlib,json,struct,math,time,sys,os
from pathlib import Path
from itertools import product
from collections import Counter
START=time.monotonic()
ROOT=Path(__file__).resolve().parent
ICC=Path(r"D:\WORK\RESEARCH\ICC")
SRC=ROOT/"diagnostics/SSP_FROZEN_CAPABILITY_EVALUATION_V01"
SSP=ROOT/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"
CSR=ROOT/"diagnostics/CSR_SEALED_FAILURE_LOCALIZATION_V01"
OUT=ROOT/"diagnostics/B306_CP154_HANDOVER_V01"
PLAN="TRIA_SSP_FROZEN_CAPABILITY_EVALUATION_PLAN_V01.json"
GRANT="TRIA_SSP_FROZEN_CAPABILITY_EVALUATION_GRANT_V01.json"
def req(x,m):
    if not x: raise RuntimeError(m)
def digest(b):return hashlib.sha256(b).hexdigest()
def get(p,h=None):
    req(time.monotonic()-START<110,"deadline")
    b=p.read_bytes()
    if h: req(digest(b)==h,"digest "+str(p))
    return b
def j(p,h=None):return json.loads(get(p,h))
def enc(v):return json.dumps(v,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def pack(v):return struct.pack("<"+"d"*len(v),*v)
def sign(x):return int(x>0)-int(x<0)
def sigmoid(d):
    if d>=0:return 1/(1+math.exp(-d))
    e=math.exp(d);return e/(1+e)
def routing(w,role,x,u):
    z=math.fsum(a*b for a,b in zip(w[role],x))
    req(abs(z-u)<=2e-15 and sign(z-.5)==sign(u-.5),"route provenance")
def weights(raw):
    rr=struct.unpack("<16d",raw[:128])
    w=[]
    for k in range(4):
        row=rr[4*k:4*k+4];e=[math.exp(x-max(row)) for x in row];w.append([v/math.fsum(e) for v in e])
    return w
def atomic(raw,records,w):
    req(len(raw)==len(records)*32,"atomic length")
    result={};groups={}
    for rec,v in zip(records,struct.iter_unpack("<4d",raw)):
        key,part,blob,y=rec;q,i,jj,*x=key
        req(all(map(math.isfinite,v)),"atomic finite")
        a,b,u,z=v
        routing(w,i-1,x,u);routing(w,jj-1,x,z)
        m=(2*y-1)*(b-a);r=min((2*x[i-1]-1)*(u-.5),(2*x[jj-1]-1)*(z-.5))
        groups.setdefault(q,[]).append((m,r));result[tuple(key)]=v
    stats=[]
    for q,g in sorted(groups.items()):
        margins=[m for m,r in g];rm=[r for m,r in g]
        gates=["T" if min(margins)-gamma>1e-9 else "F" if min(margins)-gamma< -1e-9 else "U" for gamma in (.04999,.05,.05001)]
        stats.append(dict(q=q,n=len(g),correct=sum(m>0 for m in margins),ties=sum(m==0 for m in margins),route_correct=sum(r>0 for r in rm),min_margin=min(margins),min_route=min(rm),gates=gates))
    return stats,result
def compose(folder,stamp,w,tables,atoms,ops):
    stats={};rows_checked=0;inputs={}
    for interface in "HS":
        previous={}
        for depth in (1,2,3):
            groups={};nextprev={};encoded=bytearray()
            keys=product(range(4),range(2),product(range(2),repeat=4),product(ops,repeat=depth))
            blob=get(folder/f"composition-W{stamp}-{interface}-d{depth}.bin")
            req(len(blob)==128*len(ops)**depth*96,"composition length")
            for (r,e,x,qs),v in zip(keys,struct.iter_unpack("<12d",blob)):
                rows_checked+=1
                pre,post=v[:4],v[4:8];a,b,u,z=v[8:]
                req(all(map(math.isfinite,v)) and all(0<=t<=1 for t in pre+post),"finite state")
                old=(r,e,x,qs[:-1]);native,oracle,prior=(tuple(map(float,x)),x,True) if depth==1 else previous[old]
                req(pack(pre)==pack(native),"prefix")
                req(all(pack([pre[h]])==pack([post[h]]) for h in range(4) if h!=r),"protected copy")
                expected=float(b>a) if interface=="H" else sigmoid(b-a)
                req(pack([post[r]])==pack([expected]),"output feedback")
                j0=(r+depth)%4;i,jj=(r,j0) if (e+depth-1)%2==0 else (j0,r)
                routing(w,i,pre,u);routing(w,jj,pre,z)
                X=list(pre)+[float(k==qs[-1]) for k in range(4)]+[float(k==i) for k in range(4)]+[float(k==jj) for k in range(4)]
                encoded.extend(pack(X))
                if depth==1:
                    av=atoms[(qs[-1],i+1,jj+1,*x)]
                    req((sign(b-a),sign(u-.5),sign(z-.5))==(sign(av[1]-av[0]),sign(av[2]-.5),sign(av[3]-.5)),"depth1 parity")
                table=tables[qs[-1]];target=int(table[2*oracle[i]+oracle[jj]])
                stale=list(oracle);stale[r]=x[r]
                witness=depth>=2 and int(table[2*stale[i]+stale[jj]])!=target
                inside=0<pre[r]<1
                lm=(2*target-1)*(b-a);sm=(2*target-1)*(post[r]-.5);rm=min((2*oracle[i]-1)*(u-.5),(2*oracle[jj]-1)*(z-.5))
                local=lm>0 and sm>0 and rm>0;good=local and prior
                group="K1" if max(qs)<2 else "K2" if min(qs)>=2 else "mixed"
                s=groups.setdefault(group,dict(rows=0,correct=0,local=0,witness=0,interior=0,interior_witness=0,switch_witness=0,saturation=0,ties=0,state_ties=0,min_logit=math.inf,min_state=math.inf,min_route=math.inf,max_error=0.))
                for k,val in dict(rows=1,correct=good,local=local,witness=witness,interior=inside,interior_witness=inside and witness,switch_witness=depth>=2 and inside and witness and qs[-2]//2!=qs[-1]//2,saturation=post[r] in (0.,1.),ties=b==a,state_ties=post[r]==.5).items():s[k]+=int(val)
                s["min_logit"]=min(s["min_logit"],lm);s["min_state"]=min(s["min_state"],sm);s["min_route"]=min(s["min_route"],rm);s["max_error"]=max(s["max_error"],abs(post[r]-target))
                if not good and "first_failure" not in s:s["first_failure"]=[r,e,list(x),list(qs)]
                nxt=list(oracle);nxt[r]=target;nextprev[r,e,x,qs]=(post,tuple(nxt),good)
            stats[f"{interface}/{depth}"]=groups;inputs[f"{interface}{depth}"]=digest(encoded);previous=nextprev
    return stats,rows_checked,inputs
def main():
    req(len(sys.argv)==2 and digest(get(Path(__file__)))==sys.argv[1],"source pin")
    req(Path.cwd().resolve()==ROOT and not OUT.exists(),"fresh allocation")
    plan=j(ROOT/PLAN,"4f861c6187abd7e4acda8f5dd7dc810b4977aab2cb7d40b27aa03edacf6ab010")
    grant=j(ROOT/GRANT,"d56b6b238f6cfdeb6b8d82b1320701b4a72751ff0b84030e256823a863e53205")
    hist=plan["historical"];H=Path(hist["root"])
    man=j(SRC/"manifest.json","1659b7d67c8521cc565285b320a279b37bcbe3286d9e3ed7baaa6f15c75e9eb5")
    terminal=j(SRC/"terminal.json","2450d8a24b1ee86d766f516dc2c1b43190def3b2bd30b561775bf2071791ae2b")
    release=j(SRC/"prediction_release.json","af9ac96e60724f1b6d8205c8ea3e7047ad95fd602a67275fad883630e193d406")
    hm=j(H/"manifest.json",hist["manifest_sha256"]);sm=j(SSP/"manifest.json",plan["ssp_manifest_sha256"])
    req(grant["models"]==plan["models"] and release["weights"]==terminal["weight_hashes"],"model binding")
    req(release["counts"]==terminal["counts"]=={"rows":43520,"batches":14,"updates":0,"LP":0},"quota")
    req(len(man)==33 and len(release["members"])==29 and all(man[k]==v for k,v in release["members"].items()),"release")
    journal=release["journal"];req(len(journal)==14 and [x["sequence"] for x in journal]==list(range(1,15)) and sum(x["rows"] for x in journal)==43520,"journal")
    tables=j(H/"private/draw.json",hm["private/draw.json"]["sha256"])["tables"]
    roster=j(H/"private/roster.json",hist["roster_sha256"])
    tr=[x for x in roster if x[1]=="TRAIN"];te=[x for x in roster if x[1]=="TEST"]
    req(len(tr)==512 and len(te)==256 and len({tuple(x[0]) for x in roster})==768,"roster")
    for key,part,blob,y in roster:
        q,i,jj,*bits=key
        v=bits+[int(k==q) for k in range(4)]+[int(k==i-1) for k in range(4)]+[int(k==jj-1) for k in range(4)]
        req(pack(v).hex()==blob and int(tables[q][2*bits[i-1]+bits[jj-1]])==y,"roster label")
    xt=b"".join(bytes.fromhex(r[2]) for r in te)
    req(digest(xt)==hist["test_features_sha256"] and not {r[2] for r in tr}&{r[2] for r in te},"test identity")
    results={};total=0;oldrows=0;baseline={}
    for key,seed in (("A",227),("B",349)):
        raw=get(ROOT/plan["models"][key]["path"],plan["models"][key]["sha256"]);req(len(raw)==2448,"weights")
        w=weights(raw);ts,ta=atomic(get(SRC/key/"test.bin"),te,w)
        train,trainatoms=atomic(get(SSP/(key+"_panel.bin"),sm[key+"_panel.bin"]["sha256"]),tr,w)
        cs,n,inputs=compose(SRC/key,1000,w,tables,{**ta,**trainatoms},range(4));total+=n+len(te)
        expected=terminal["results"][key]
        req(ts==expected["test"] and cs==expected["composition"],"independent score disagreement "+key)
        req(j(SRC/key/"scores.json")==expected,"scores terminal")
        for entry in journal:
            if entry["key"]==key: req(entry["input_sha256"]==(digest(xt) if entry["kind"]=="TEST" else inputs[entry["kind"]]),"input digest")
        hp=H/str(seed)/"S"
        def oldfile(name):return get(hp/name,hm[f"{seed}/S/{name}"]["sha256"])
        oldraw=oldfile("states.bin")[500*2448:501*2448]
        ot=oldfile("atomic_test.bin")[8192:16384];otr=oldfile("atomic_train.bin")[500*16384:501*16384]
        ow=weights(oldraw);ots,ota=atomic(ot,te,ow);_,ora=atomic(otr,tr,ow)
        oc,on,_=compose(hp,500,ow,tables,{**ota,**ora},range(2));oldrows+=on+len(te)
        req(ots[:2]==ts[:2] and all(oc[k]["K1"]==cs[k]["K1"] for k in oc),"K1 preservation")
        req(ots[:2]==expected["old_comparison"]["baseline_test_K1"] and oc==expected["old_comparison"]["baseline_composition_K1"],"old score disagreement")
        req(all(train[q]["correct"]==128 for q in range(4)),"SSP TRAIN panel")
        baseline[key]={"state.bin":oldraw,"atomic_test_W500.bin":ot,"atomic_train_W500.bin":otr}
        counts={h:sum(v["correct"] for k,g in cs.items() if k.startswith(h+"/") for v in g.values()) for h in "HS"}
        results[key]={"seed":seed,"test_correct":sum(x["correct"] for x in ts),"test_rows":len(te),"hard_correct":counts["H"],"soft_correct":counts["S"],"composition_rows_each":10752,"K1_summary_exact":True,"test":ts,"composition":cs}
    req(total==43520 and oldrows==7680,"scored row count")
    OUT.mkdir(exist_ok=False)
    files={};size=0
    def put(name,b):
        nonlocal size
        size+=len(b);req(size<=32<<20 and time.monotonic()-START<110,"package bounds")
        p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
        with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
        req(p.read_bytes()==b,"copy readback")
        files[name]={"bytes":len(b),"sha256":digest(b)}
    def copy(src,name,h=None):put(name,get(src,h))
    for folder,m,prefix in ((SRC,man,"CP154"),(SSP,sm,"CP152")):
        copy(folder/"manifest.json",prefix+"/manifest.json")
        for n,v in m.items():copy(folder/n,prefix+"/"+n,v["sha256"])
    copy(SSP/"terminal.json","CP152/terminal.json",plan["ssp_terminal_sha256"]) if "terminal.json" not in sm else None
    cm=j(CSR/"manifest.json","240b342238e95034a1ec078d33e2475b0bf101cb1c9d1411842b9d695412eb31")
    copy(CSR/"manifest.json","CP155/manifest.json")
    for n,v in cm.items():copy(CSR/n,"CP155/"+n,v["sha256"])
    for name in (PLAN,GRANT,"TRIA_SSP_FROZEN_CAPABILITY_EVALUATOR_V01.py","TRIA_SSP_DORMANT_READOUT_ACQUISITION_V01.py","TRIA_SSP_RESIDUAL_DIAGNOSTIC_V01.py","TRIA_CSR_SEALED_FAILURE_LOCALIZATION_V01.py"):
        copy(ROOT/name,"TRIA_source/"+name)
    for n,h in plan["source"].items():copy(ICC/n,"ICC_source/"+n,h)
    for key,seed in (("A",227),("B",349)):
        for n,b in baseline[key].items():put(f"historical/{seed}/"+n,b)
        for n,v in hist["pins"].items():
            if n.startswith(str(seed)+"/") and "composition-W500-" in n:copy(H/n,"historical/"+n,v["sha256"])
    for n in ("manifest.json","commitment.json","private/draw.json","private/roster.json","test_release.bin","train/k0-x.bin","train/k1-x.bin","train/k0-y.bin","train/k1-y.bin"):
        copy(H/n,"historical/"+n,hm[n]["sha256"] if n in hm else (hist["commitment_sha256"] if n=="commitment.json" else hist["manifest_sha256"]))
    knowledge={
    "MSSE_R1_R8_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md":"6f2ad9e4f0ff8cac38c0b6c4c5449b09499e924c30f5381dd49659c2a3284fe0",
    "TRIA_S3_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"409a50eeae4c538139177496f26b42638d4c57ee3d573ab002c19fffe2ef8aa9",
    "TRIA_PR03_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"88eefb63eefeaed089b3c9b8aef2bede6ecd48d6b5f799cdf0b2530d8b9c412c",
    "TRIA_JC01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"4513a0dcfb48b9d6bf6a8e43b5e481618b073d93c7f8edc597ccf366e6247f8c",
    "TRIA_PPB_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"7696eb5cc8270cca98bb64ffe0f5890dc1bc3378042373bc6c9d39684f303cb8",
    "TRIA_JCL_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"4f3b8007b70882d72e42728072a4d874ff4a62d5df9612bc27ac80fdb6e1ad78",
    "TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"63e8c34578d7e3bd9f33e9e8c325ac3961699fc4e191b310db54feb6544c96ed",
    "TRIA_FCP01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"e87f7266a8d797f0ccea7e4f8d3e0d4970f2b1c89a8f9a682e9f0a1ad34a0707",
    "TRIA_FCP02_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md":"468c84e7c365dde48cfa16c78c37ba67d0af3488ef93096b06ec344eac80dfbd"}
    for n,h in knowledge.items():copy(ROOT/n,"knowledge/"+n,h)
    copy(Path(__file__),"TRIA_source/"+Path(__file__).name,sys.argv[1])
    receipt={"status":"OFFLINE_SCORES_MATCH_AND_HANDOVER_COMPLETE","parent_checkpoint":155,"CP154_manifest":digest(get(SRC/"manifest.json")),"results":results,"new_model_forwards":0,"new_updates":0,"new_TEST":0,"LP":0,"scored_CP154_rows":total,"scored_historical_rows":oldrows,"source_sha256":sys.argv[1],"knowledge_ids_preserved":44,"verdict":"FAIL_SCOPED","positive_components":["K1 preservation at endpoints","K1/K2 joint TEST","hard composition"],"limits":["finite fixed assignment and two selected seeds","historical TEST held out from SSP fits, not globally fresh","soft composition fails both","external constructive SSP, not autonomous learning or transfer","offline evidence scoring not recomputation of model logits","CP155 localization copied not independently rescored"],"elapsed_s":time.monotonic()-START}
    put("acceptance.json",enc(receipt))
    put("README.md",b"# B306 CP154 frozen handover\nTwo original FP64 checkpoints under CP152/. Keep TEST labels and evidence sealed from any future learning. No refit or model changes authorized. Read acceptance.json and the package manifest. Historical W500 slices are derived from pinned full source files, not original complete trajectories. CP155 is preserved as observational evidence only.\n")
    final=enc({"members":files,"total_bytes":size,"member_count":len(files)})
    with (OUT/"manifest.json").open("xb") as f:f.write(final);f.flush();os.fsync(f.fileno())
    req((OUT/"manifest.json").read_bytes()==final,"manifest readback")
    print(json.dumps({"status":receipt["status"],"manifest_sha256":digest(final),"acceptance_sha256":files["acceptance.json"]["sha256"],"members":len(files),"bytes":size,"rows":total,"historical_rows":oldrows,"results":{k:{x:v[x] for x in ("test_correct","hard_correct","soft_correct")} for k,v in results.items()}}))
if __name__=="__main__":main()
