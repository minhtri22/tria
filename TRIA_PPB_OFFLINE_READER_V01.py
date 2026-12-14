"""PPB read-only independent process, not an independent human reviewer.
No worker or policy import. Read sealed decision evidence, recompute primary,
then run only the preregistered known-context probes, in a separate process.
"""
import os,sys,json,math,random
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_SCORER_V01 as S

def req(v,m):C.need(v,m)
def load(root,path):
    return json.loads(C.safe(root/path,root).read_bytes())
def state(root,r):
    req(load(root,r["id"]+"/state.json")==r,"state record identity")
    result=[]
    for k in ("model","optimizer","rng"):
        b=C.safe(root/r[k],root).read_bytes()
        req(C.sha(b)==r[k+"_sha256"],"state hash "+k);C.unpack(b);result.append(b)
    return result
def panel(root,r,roster):
    p=load(root,r["panel"]);rows=p["rows"]
    req([(x["id"],x["y"]) for x in rows]==[(x["id"],x["y"]) for x in roster],"TRAIN panel identity")
    req(p.get("training") is False and p.get("weight_binding")=="UNBOUND_LOW_LEVEL_FRESH_INITIAL_STATE_PER_ROW","TRAIN mode")
    for x in rows:S.decompose(x,x,p["head"],p["head"])
    return p
def transition(root,x,y,np):
    a,_=C.unpack(state(root,x)[0]);b,_=C.unpack(state(root,y)[0])
    req(set(a)==set(b),"transition names");v=[]
    for k in sorted(a):
        if k.endswith(".addresses"):req(a[k]==b[k],"buffer drift");continue
        req(a[k][:2]==b[k][:2] and a[k][0]=="<f4","transition schema")
        v.append(np.frombuffer(b[k][2],dtype="<f4").astype(np.float64)-np.frombuffer(a[k][2],dtype="<f4").astype(np.float64))
    vec=np.concatenate(v)
    n=float(np.sqrt(np.dot(vec,vec)));req(math.isfinite(n),"transition norm");return n

def audit(root,np):
    C.verify(root);term=load(root,"terminal.json")
    mh=C.digest(root/"manifest.json");req(term["manifest_sha256"]==mh,"decision terminal manifest")
    counts=load(root,"counts.json");req(set(counts)==set(C.Counts.caps) and all(type(v)==int and 0<=v<=C.Counts.caps[k] for k,v in counts.items()) and counts["probe"]==0,"decision counts")
    index=load(root,"committed_index.json");cases=load(root,"cases.json")
    req(set(cases)=={"1729","203"} and len(index)==counts["states"] and len({r["id"] for r in index})==len(index),"committed roster")
    req(counts["updates"]==counts["states"]-2,"state/update count")
    roster=C.roster("TRAIN");req(load(root,"roster_train.json")==json.loads(C.js(roster)),"TRAIN roster")
    lookup={r["id"]:r for r in index};seen=set();pairs={};panels={}
    def get(r):
        req(lookup.get(r["id"])==r,"index binding");seen.add(r["id"])
        if r["id"] not in panels:
            state(root,r);panels[r["id"]]=panel(root,r,roster)
        return panels[r["id"]]
    def decomposition(x,y,filename):
        a,b=get(x),get(y)
        req(load(root,filename)==[S.decompose(i,j,a["head"],b["head"]) for i,j in zip(a["rows"],b["rows"])],"TRAIN decomposition")
    for seed,case in cases.items():
        seq=case["prefix"];req(seq and len(seq)<=33,"prefix length")
        for r in seq:get(r)
        for x,y in zip(seq,seq[1:]):decomposition(x,y,y["id"]+"/decomposition.json")
        f=case["fork"]
        if f is None:
            req(len(seq)==33,"ineligible prefix length");continue
        req(f["ordinal"] in (8,16,24,32) and len(seq)==f["ordinal"]+1 and f["root"]==seq[-1],"root position")
        req(set(f["branches"])=={"B","P"} and f["P0"] and f["I0"] and sorted(f["P0"]+f["I0"])==list(range(8)),"fork sets")
        b,p=(f["branches"][n] for n in ("B","P"))
        req(len(b)==len(p)==17 and b[0]==p[0]==f["root"],"paired path")
        req(b[1]["optimizer_sha256"]==p[1]["optimizer_sha256"] and b[1]["rng_sha256"]==p[1]["rng_sha256"],"fork parity")
        vals={}
        for name,ss in (("B",b),("P",p)):
            qs=[S.panel(get(r)["rows"]) for r in ss]
            norms=[transition(root,x,y,np) for x,y in zip(ss,ss[1:])]
            for x,y in zip(ss,ss[1:]):
                target=y["id"] if y["kind"]!="fork_P" else str(Path(y["model"]).parent).replace(chr(92),"/")
                decomposition(x,y,target+"/decomposition.json")
            vals[name]=(qs,norms)
        pairs[seed]=S.pair(vals["B"][0],vals["P"][0],vals["B"][1],vals["P"][1],f["P0"])
    req(seen==set(lookup),"committed index coverage")
    # Verify every persisted candidate, including rejected ones, and its full decomposition.
    candidate_count=0
    for f in sorted(root.rglob("decision.json")):
        d=json.loads(C.safe(f,root).read_bytes());old=d["root"];get(old)
        records=[d["B"]]+[x["record"] for x in d["candidates"] if "record" in x]
        for r in records:
            state(root,r);b=panel(root,r,roster);a=get(old)
            req(load(root,r["id"]+"/decomposition.json")==[S.decompose(i,j,a["head"],b["head"]) for i,j in zip(a["rows"],b["rows"])],"candidate decomposition")
            candidate_count+=1
    req(candidate_count==counts["candidates"],"candidate inventory")
    primary={"pairs":pairs,"verdict":S.verdict(pairs),"eligible":len(pairs)}
    req(primary==load(root,"primary.json") and term["candidate"]==primary["verdict"] and term["counts"]==counts,"primary recomputation")
    return index,cases,primary,mh

def main():
    from TRIA_PPB_ROUTE_V01 import require_stage
    require_stage("reader")
    root=C.ATTEMPT/"decision"
    req(not (C.ATTEMPT/"reader").exists(),"reader consumed")
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import numpy as np,torch
    from TRIA_PPB_QUALIFY_V01 import runtime_identity
    q=load(C.QUAL,"receipt.json")
    req(runtime_identity()==q["runtime"],"reader runtime pin")
    torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
    sys.path.insert(0,str(C.ROOT/"src"))
    from tria_stage0.graphs import common,modular
    for mod,path in ((common,"src/tria_stage0/graphs/common.py"),(modular,"src/tria_stage0/graphs/modular.py")):
        req(Path(mod.__file__).resolve()==(C.ROOT/path).resolve(),"reader import path")
    index,cases,primary,mh=audit(root,np);w=C.Writer(C.ATTEMPT/"reader");roster=C.roster("PROBE");w.json("roster_probe.json",roster);w.json("primary_recomputed.json",primary)
    probe_count=0
    def bytes_model(m):
        return C.pack({n:(v.detach().cpu().contiguous().numpy().dtype.str,list(v.shape),v.detach().cpu().contiguous().numpy().tobytes()) for n,v in list(m.named_parameters())+list(m.named_buffers())})
    def restore(m,r):
        raw=state(root,r)[0];a,_=C.unpack(raw);dest=dict(list(m.named_parameters())+list(m.named_buffers()))
        req(set(a)==set(dest),"reader restore names")
        with torch.no_grad():
            for n,v in dest.items():
                dt,shape,b=a[n];req(dt=="<f4" and list(v.shape)==shape and v.dtype==torch.float32 and v.device.type=="cpu","reader tensor schema")
                x=np.frombuffer(b,dtype=dt).copy().reshape(shape);req(np.isfinite(x).all(),"reader finite");v.copy_(torch.from_numpy(x))
        m.invalidate_weight_binding();req(bytes_model(m)==raw,"reader restore bytes")
        m.eval();req(not m.training and m._bound_checkpoint is None,"reader mode")
        return raw
    for seed,case in cases.items():
        random.seed(int(seed));torch.manual_seed(int(seed))
        m=common.make_model(torch,modular.make_block,architecture="C",checkpoint_id=f"PPB_A001_reader_{seed}")
        saved={}
        seqs=[case["prefix"]]+([] if case["fork"] is None else list(case["fork"]["branches"].values()))
        for seq in seqs:
            for r in seq:
                if r["id"] in saved:continue
                raw=restore(m,r);rng=torch.get_rng_state().clone();py=random.getstate();rows=[]
                with torch.no_grad():
                    for item in roster:
                        st=m.initial_state();route=[]
                        for j,(kind,token) in enumerate(item["events"]):
                            z,st,h,trace=m._step_payload(position=j,kind=kind,token_id=token,patch_values=None,states=st)
                            route.append([[x["expert_id"],x["slot_id"]] for x in trace])
                        req(z.shape==(512,) and h.shape==(112,),"reader shape")
                        rows.append({"id":item["id"],"y":item["y"],"z":z[128:130].tolist(),"h":h.tolist(),"route":route})
                    head={"w":m.output.weight[128:130].tolist(),"b":m.output.bias[128:130].tolist()}
                req(bytes_model(m)==raw and torch.equal(rng,torch.get_rng_state()) and random.getstate()==py,"reader mutation")
                p={"rows":rows,"head":head}
                for row in rows:S.decompose(row,row,head,head)
                probe_count+=len(rows);req(probe_count<=C.Counts.caps["probe"],"probe cap")
                w.json(r["id"]+"/probe.json",p);saved[r["id"]]=p
            for x,y in zip(seq,seq[1:]):
                a,b=saved[x["id"]],saved[y["id"]]
                name=y["id"]+"/probe_decomposition.json"
                if not (w.root/name).exists():w.json(name,[S.decompose(i,j,a["head"],b["head"]) for i,j in zip(a["rows"],b["rows"])])
        summary={}
        for name,seq in ([("prefix",case["prefix"])] if case["fork"] is None else list(case["fork"]["branches"].items())):
            scores=[S.probe(saved[r["id"]]["rows"]) for r in seq]
            summary[name]={"panels":scores,"hit":next((i for i,x in enumerate(scores) if x["joint"]),None),"retention":int(len(seq)==17 and all(x["joint"] for x in scores[12:]) and all(transition(root,x,y,np)>0 for x,y in zip(seq[12:],seq[13:])))}
        w.json(seed+"/probe_summary.json",summary);del m
    req(probe_count==8*len(index),"complete probe roster")
    req(C.digest(root/"manifest.json")==mh,"decision immutable");C.verify(root)
    w.json("receipt.json",{"decision_manifest_sha256":mh,"primary_match":True,"probe_rows":probe_count,"scientific_updates":0,"status":"READER_COMPLETE"})
    manifest=w.seal()
    print(json.dumps({"status":"READER_COMPLETE","manifest_sha256":manifest,"probe_rows":probe_count}),flush=True)
if __name__=="__main__":main()
