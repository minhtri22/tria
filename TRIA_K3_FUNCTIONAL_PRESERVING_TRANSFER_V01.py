"""CP165 successor. Frozen design, matched two-arm 128 Adam proposals per seed.
Reuse K3 V01 learning and scorer. Single policy delta: largest of four fixed
scales 1,1/2,1/4,1/8 satisfying K1/K2 reference logit/route constraints; else
abstain. Both arms evaluate all four candidate reference panels (ordinary
ignores them and commits scale 1). Moments advance on every attempt in both
arms. No eval feedback. K3 fit/eval and reference/eval retention have different
hash salts from each other and prior K3 rows; same task/semantic cells, not a
new task. Reference uses all 768 near-binary cells; no CP154 TEST access.
Endpoint K3 >=95% overall and >=90% each operator, +5pp from baseline, retention
768/768 at all five probes (not continuous held-out retention). Report each
component and actual nonzero commits. No refit of originals, no new params.
One run, no retry. Data access/compute matched; policy compares gate not generic
transfer advantage or autonomy. Self QA on sealed state/prediction bytes."""
import hashlib,json,sys,time
from pathlib import Path
from types import ModuleType
R=Path(__file__).resolve().parent
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    b=path.read_bytes()
    if sha(b)!=h:raise RuntimeError("pin "+str(path))
    return b
def req(x,m):
    if not x:raise RuntimeError(m)
def main():
    req(len(sys.argv)==2,"digest")
    pin(Path(__file__),sys.argv[1])
    src="TRIA_KNOWLEDGE_TRANSFER_K3_V01.py"
    b=ModuleType("k3_base");b.__file__=str(R/src)
    exec(compile(pin(R/src,"2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529"),src,"exec"),b.__dict__)
    np=b.np
    b.OUT=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01"
    H=b.H
    core=json.loads(pin(H/"manifest.json",b.MANIFEST))["members"]
    sdr=json.loads(pin(b.SDR/"manifest.json",b.SDR_MANIFEST))["members"]
    kl=[k for k in sdr if k.startswith("knowledge/") or "/knowledge/" in k]
    req(len(kl)==10,"47 lineage")
    for k in kl:pin(b.SDR/k,sdr[k]["sha256"])
    pin(R/"TRIA_KNOWLEDGE_TRANSFER_K3_SCIENTIFIC_LINEAGE_V01_VI.md","e417806b322237e08bdc874856c35ceb6c48571d595ff549f964963a7f868f7a")
    old=R/"diagnostics/TRIA_KNOWLEDGE_TRANSFER_K3_V01"
    prior=json.loads(pin(old/"terminal.json","1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e"))
    model=ModuleType("fpt_model")
    path="ICC_source/lc01/model.py"
    exec(compile(pin(H/path,core[path]["sha256"]),path,"exec"),model.__dict__)
    model.validate_x=b.validate_continuous
    req(tuple(json.loads(pin(H/"historical/private/draw.json",core["historical/private/draw.json"]["sha256"]))["tables"])==b.TABLES,"tables")
    def roster(split,salt):
        def unit(s,g,c,k):
            t=f"TRIA-K3-FPT-V01|{salt}|{s}|{g}|{c}|{k}".encode()
            return (int.from_bytes(hashlib.sha256(t).digest()[:8],"big")>>11)/2**53
        b.unit=unit
        return b.roster(split)
    panels={"fit":roster("k3_fit","fit"),"k3_eval":roster("k3_eval","eval"),
            "reference":roster("retention","reference"),"retention":roster("retention","observer")}
    seen=set()
    for n,v in prior["members"].items():
        if n.endswith("_x.bin"):
            raw=pin(old/n,v["sha256"])
            seen.update(raw[i:i+128] for i in range(0,len(raw),128))
    req([len(x) for x in panels.values()]==[192,768,768,768],"quota")
    for X in panels.values():
        b.validate_continuous(X)
        keys={x.astype("<f8").tobytes() for x in X}
        req(len(keys)==len(X) and not keys&seen,"row overlap")
        seen|=keys
    originals={s:pin(H/"CP152"/(n+"_state.bin"),h) for s,(n,h) in b.WEIGHTS.items()}
    for s,(n,h) in b.WEIGHTS.items():pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(n+"_state.bin"),h)
    b.OUT.mkdir()
    members={}
    def put(n,x):members[n]=b.put(n,x)
    def save(n,x):put(n,b.wire(x))
    scope={"parent":165,"knowledge_ids":49,"source_sha256":sys.argv[1],"prior_sha256":sha((old/"terminal.json").read_bytes()),"scales":[1,.5,.25,.125],"probes":list(b.PROBES),"same_compute":True,"attempts_per_arm":128,"gamma":b.GAMMA,"guard":b.GUARD,"K3_thresholds":[.60,.40],"old_TEST":0}
    save("scope.json",scope)
    for k,x in panels.items():put(k+"_x.bin",x.astype("<f8").tobytes())
    X=panels["fit"];y=b.labels(X,"k3_fit")
    ref=panels["reference"];ry=b.labels(ref,"retention")
    routes=np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(axis=1),(ref[:,:4]*ref[:,12:16]).sum(axis=1)))
    signs=2*(routes>=.5)-1
    counts={"proposals":0,"gradient_rows":0,"reference_rows":0,"eval_rows":0,"commits":0}
    def gate(theta):
        z,u=model.forward("B",theta,ref)
        counts["reference_rows"]+=len(ref)
        req(np.isfinite(z).all() and np.isfinite(u).all(),"nonfinite gate")
        m=float(((2*ry-1)*(z[:,1]-z[:,0])).min())
        r=float((signs*(u-.5)).min())
        return [bool(m>=b.GAMMA+b.GUARD and r>b.GUARD),m,r]
    preds=bytearray();states=bytearray();idx=[];traces={}
    scales=(1.,.5,.25,.125)
    for s,raw in originals.items():
        req(gate(model.decode_checkpoint("B",raw))[0],"reference baseline")
        for arm in ("ordinary","preserving"):
            theta=model.decode_checkpoint("B",raw)
            m={k:np.zeros_like(v) for k,v in theta.items()};v={k:np.zeros_like(w) for k,w in theta.items()}
            a1=a2=1.;trace=[]
            for step in range(129):
                b.deadline()
                state=model.checkpoint_bytes("B",theta)
                off=len(states);states.extend(state)
                if step in b.PROBES:
                    for split in ("k3_eval","retention"):
                        Xo=panels[split];z,u=model.forward("B",theta,Xo)
                        q=np.column_stack((z,u)).astype("<f8").tobytes()
                        idx.append({"key":f"{s}/{arm}/{step}/{split}","offset":len(preds),"rows":len(Xo),"sha256":sha(q),"state_offset":off,"state_sha256":sha(state)})
                        preds.extend(q);counts["eval_rows"]+=len(Xo)
                if step==128:break
                loss,g=model.loss_gradient("B",theta,X,y)
                a1*=.9;a2*=.999
                for k in theta:
                    m[k]=.9*m[k]+(1-.9)*g[k];v[k]=.999*v[k]+(1-.999)*g[k]**2
                d={k:.01*(m[k]/(1-a1))/(np.sqrt(v[k]/(1-a2))+1e-8) for k in theta}
                cs=[{k:theta[k]-scale*d[k] for k in theta} for scale in scales]
                gates=[gate(c) for c in cs]
                chosen=0 if arm=="ordinary" else next((i for i,g in enumerate(gates) if g[0]),None)
                nexttheta=theta if chosen is None else cs[chosen]
                new=model.checkpoint_bytes("B",nexttheta)
                commit=new!=state
                req(arm=="ordinary" or chosen is None or gates[chosen][0],"gate bypass")
                trace.append({"loss":float(loss),"gates":gates,"chosen":chosen,"commit":commit})
                theta=nexttheta
                counts["proposals"]+=1;counts["gradient_rows"]+=len(X);counts["commits"]+=int(commit)
            traces[f"{s}/{arm}"]=trace
    req(counts["proposals"]==512 and counts["gradient_rows"]==98304 and counts["reference_rows"]==1574400 and counts["eval_rows"]==30720,"counts")
    put("predictions.bin",preds);put("states.bin",states);save("index.json",idx);save("traces.json",traces)
    save("prediction_release.json",{"members":members,"counts":counts})
    rawpred=pin(b.OUT/"predictions.bin",members["predictions.bin"]["sha256"])
    rawstate=pin(b.OUT/"states.bin",members["states.bin"]["sha256"])
    req(len(rawstate)==516*2448 and len(idx)==40 and len(rawpred)==30720*32,"lengths")
    scores={}
    for e in idx:
        key=e["key"];q=rawpred[e["offset"]:e["offset"]+32*e["rows"]]
        req(sha(q)==e["sha256"] and sha(rawstate[e["state_offset"]:e["state_offset"]+2448])==e["state_sha256"],"index")
        split=key.rsplit("/",1)[1]
        scores[key]=b.score(panels[split],np.frombuffer(q,dtype="<f8").reshape(-1,4),split)
    results={}
    for s,(n,h) in b.WEIGHTS.items():
        results[str(s)]={}
        for arm in ("ordinary","preserving"):
            prefix=f"{s}/{arm}"
            k3=[scores[f"{prefix}/{p}/k3_eval"] for p in b.PROBES]
            ret=[scores[f"{prefix}/{p}/retention"] for p in b.PROBES]
            req(next(e for e in idx if e["key"]==f"{prefix}/0/k3_eval")["state_sha256"]==h,"start")
            req(ret[0]["correct"]==768,"baseline observer")
            t=traces[prefix]
            offset=(list(b.WEIGHTS).index(s)*2+int(arm=="preserving"))*129*2448
            for i,a in enumerate(t):
                before=rawstate[offset+i*2448:offset+(i+1)*2448];after=rawstate[offset+(i+1)*2448:offset+(i+2)*2448]
                req(a["commit"]==(before!=after),"commit bytes")
                expected=0 if arm=="ordinary" else next((j for j,g in enumerate(a["gates"]) if g[0]),None)
                req(a["chosen"]==expected and (expected is not None or before==after),"selection rule")
            acquired=not b.enough(k3[0]) and b.enough(k3[-1]) and (k3[-1]["correct"]-k3[0]["correct"])/768>=.05
            retained=all(r["correct"]==768 for r in ret)
            results[str(s)][arm]={"k3":[r["correct"] for r in k3],"retention":[r["correct"] for r in ret],"k3_end_by_q":[q["correct"] for q in k3[-1]["by_q"]],"acquired":bool(acquired),"retained":bool(retained),"joint":bool(acquired and retained),"commits":sum(a["commit"] for a in t),"scales":[sum(a["chosen"]==i for a in t) for i in range(4)],"abstained":sum(a["chosen"] is None for a in t)}
        req(results[str(s)]["ordinary"]["k3"][0]==results[str(s)]["preserving"]["k3"][0],"paired starts")
        pin(H/"CP152"/(n+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(n+"_state.bin"),h)
    verdict="PASS_SCOPED" if all(results[str(s)]["preserving"]["joint"] for s in b.WEIGHTS) else "FAIL_SCOPED"
    save("scores.json",scores)
    term={"verdict":verdict,"scope":scope,"counts":counts,"results":results,"members":members,"self_qa":["49 lineage pins","old/new exact row disjointness","paired exact starts","fixed candidate policy and committed-state byte check","sealed scalar/vector score parity","weight SHA before/after"],"limitations":["same finite K3 task and selected seeds","reference supervision added; control computes but ignores reference","128 proposals not necessarily nonzero updates","fixed scales, gate only, not universal preservation or optimal mechanism","held-out retention only at probes"],"old_TEST":0,"elapsed_s":time.monotonic()-b.START}
    save("terminal.json",term)
    print(json.dumps({"terminal_sha256":members["terminal.json"]["sha256"],"verdict":verdict,"results":results,"counts":counts},sort_keys=True))
if __name__=="__main__":main()
