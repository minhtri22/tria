"""PPB V02 targeted R01/R02 remediation candidate. Scientific dispatch remains locked pending R03 and independent acceptance."""
import os,sys,json,random,time,math,platform
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_POLICY_V01 as P
import TRIA_PPB_SCORER_V01 as S
ADMISSION=C.ROOT/"TRIA_PPB_EXECUTION_ADMISSION_V02.json"
RESIDUAL=C.BASE/"RESIDUAL_QUALIFICATION_V02"
def req(ok,m):C.need(ok,m)
def tuples(v):return tuple(tuples(x) for x in v) if isinstance(v,list) else v
def expected_inventory():
    # Order derived from pinned common.py and modular.py constructors, not live model.
    p={};b={}
    def affine(n,out_,in_):p[n+".weight"]=[out_,in_];p[n+".bias"]=[out_]
    def ln(n):p[n+".weight"]=[112];p[n+".bias"]=[112]
    p["tokens.weight"]=[512,112];p["positions.weight"]=[256,112];p["kinds.weight"]=[4,112]
    affine("patch",112,192)
    for i in range(6):
        n=f"blocks.{i}"
        ln(n+".ln1");ln(n+".ln2")
        for k in ("q","k","v","o"):affine(n+"."+k,112,112)
        affine(n+".router",4,112)
        for j in range(4):
            for k in (0,2):affine(f"{n}.experts.{j}.{k}",112,112)
        b[n+".addresses"]=[8,112]
    ln("final_ln");affine("output",512,112)
    req(sum(math.prod(v) for v in p.values())==1082792,"static parameter arithmetic")
    req(sum(4*math.prod(v) for v in b.values())==21504,"static buffer arithmetic")
    return p,b

def verify_inventory_rows(rows, expected):
    req(rows==[(n,shape,"torch.float32","cpu") for n,shape in expected.items()],"ordered tensor inventory")

def verify_model_inventory(m):
    p,b=expected_inventory()
    def rows(xs):return [(n,list(v.shape),str(v.dtype),v.device.type) for n,v in xs]
    verify_inventory_rows(rows(m.named_parameters()),p)
    verify_inventory_rows(rows(m.named_buffers()),b)
    req(all(v.requires_grad for v in m.parameters()),"trainable roster")

def backend_contract(torch):
    # Standalone tensors, no graph or model construction and no optimizer step.
    import inspect
    from torch.optim.optimizer import _default_to_fused_or_foreach
    x=torch.zeros((2,2),dtype=torch.float32,device="cpu",requires_grad=True)
    y=torch.zeros((2,),dtype=torch.float32,device="cpu",requires_grad=True)
    o=torch.optim.AdamW([{"params":[x],"weight_decay":.01},{"params":[y],"weight_decay":0.}],lr=.0005,betas=(.9,.95),eps=1e-8)
    groups=[{k:v for k,v in g.items() if k!="params"} for g in o.param_groups]
    for g,d in zip(groups,(.01,0.)):
        req(g["lr"]==.0005 and g["betas"]==(.9,.95) and g["eps"]==1e-8 and g["weight_decay"]==d,"optimizer scalar defaults")
        req(g["foreach"] is None and g["fused"] is None and not g["amsgrad"] and not g["maximize"] and not g["capturable"] and not g["differentiable"],"backend flags")
    fused,foreach=_default_to_fused_or_foreach([x,y],False,use_fused=False)
    req(not fused and not foreach,"CPU single tensor backend resolution")
    from torch.optim import adamw
    return json.loads(C.js({"groups":groups,"resolved":{"fused":bool(fused),"foreach":bool(foreach)},"resolver_sha256":C.sha(inspect.getsource(_default_to_fused_or_foreach).encode()),"adamw_module_sha256":C.digest(Path(adamw.__file__))}))

def verify_optimizer(m,o,torch,contract):
    req(type(o) is torch.optim.AdamW,"optimizer type")
    p,_=expected_inventory();names={id(v):n for n,v in m.named_parameters()}
    expected=[[n for n,shape in p.items() if len(shape)>=2],[n for n,shape in p.items() if len(shape)<2]]
    req(len(o.param_groups)==2,"group count")
    for g,ref,roster in zip(o.param_groups,contract["groups"],expected):
        req([names[id(v)] for v in g["params"]]==roster,"group membership and order")
        actual=json.loads(C.js({k:v for k,v in g.items() if k!="params"}))
        req(actual==ref,"optimizer group defaults")

def verify_root_payload(root, rec, state, panel):
    for k,v in zip(("model","optimizer","rng"),state):
        p=C.safe(root/rec[k],root);raw=p.read_bytes()
        req(raw==v and C.sha(raw)==rec[k+"_sha256"],"root readback "+k)
        C.unpack(raw)
    req(C.safe(root/rec["panel"],root).read_bytes()==C.js(panel),"root full TRAIN panel readback")
    return {"root_state_sha256":[C.sha(x) for x in state],"train_panel_sha256":C.sha(C.js(panel))}

def residual_qualification():
    import copy
    from TRIA_PPB_QUALIFY_V01 import runtime_identity
    req(not C.ATTEMPT.exists() and not C.BACKUP.exists() and not ADMISSION.exists(),"scientific namespace locked")
    qraw=(C.QUAL/"receipt.json").read_bytes()
    req(C.sha(qraw)=="144be6a8999b939a25cf03420b4844abd1c6950629d888a23731a70931b9975f","parent qualification")
    q=json.loads(qraw);req(q["controls_pass"]==7,"parent controls")
    for path,pin in q["source_pins"].items():req(C.digest(C.ROOT/path)==pin,"parent pin "+path)
    req(C.digest(C.QUAL/"manifest.json")=="66a5854eb24b0daceb25f5cb91a76873f57da34f3e65dfcdcbe45f5285741f7f","parent manifest")
    C.verify(C.QUAL)
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import torch
    torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
    req(runtime_identity()==q["runtime"],"runtime identity")
    w=C.Writer(RESIDUAL);checks={}
    def rejects(fn):
        try:fn()
        except ValueError:return
        raise ValueError("expected rejection")
    p,b=expected_inventory()
    rows=[(n,shape,"torch.float32","cpu") for n,shape in p.items()]
    verify_inventory_rows(rows,p)
    bad=copy.deepcopy(rows);bad[0]=(bad[0][0],[1],"torch.float32","cpu")
    rejects(lambda:verify_inventory_rows(bad,p))
    rejects(lambda:verify_inventory_rows(rows[::-1],p))
    rejects(lambda:verify_inventory_rows(rows[:-1],p))
    checks["R02"]={"status":"PASS_SCOPED_STATIC_AND_STANDALONE_OPTIMIZER","parameters":p,"buffers":b,"optimizer":backend_contract(torch),"actual_model_guard":"UNEXECUTED"}
    blob=C.pack({"x":("<f4",[1],b"\x00\x00\x00\x00")})
    state=(blob,blob,blob);rec={}
    for k in ("model","optimizer","rng"):
        rec[k]="root/"+k+".bin";rec[k+"_sha256"]=w.put(rec[k],blob)
    panel={"rows":[{"id":"fixture","y":0}],"head":{"w":[],"b":[]}}
    rec["panel"]="root/train.json";w.json(rec["panel"],panel)
    witness=verify_root_payload(w.root,rec,state,panel)
    rejects(lambda:verify_root_payload(w.root,rec,state,{"rows":[],"head":{}}))
    rejects(lambda:verify_root_payload(w.root,rec,(blob,blob,C.pack({})),panel))
    checks["R01"]={"status":"PASS_SCOPED_READBACK_FIXTURE","witness":witness,"actual_root_guard":"UNEXECUTED"}
    # Real reparse test only inside the exclusive disposable fixture root.
    target=w.root/"reparse_target";target.mkdir()
    link=w.root/"reparse_link"
    try:
        os.symlink(target,link,target_is_directory=True)
    except OSError as ex:
        checks["R04"]={"status":"HOLD_REPARSE_CREATION_UNAVAILABLE","winerror":getattr(ex,"winerror",None),"error":str(ex)}
    else:
        try:
            st=link.lstat()
            req(link.is_symlink() and getattr(st,"st_file_attributes",0)&1024,"real Windows reparse attribute")
            rejects(lambda:C.safe(link,w.root))
            rejects(lambda:C.safe(link/"new.bin",w.root))
            req(not (target/"new.bin").exists(),"no target write")
            checks["R04"]={"status":"PASS_SCOPED_REAL_SYMLINK_REPARSE","attribute":int(st.st_file_attributes),"path_guard_rejected":True,"race_claim":False}
        finally:
            # Unlink only the disposable reparse point, never its target.
            os.rmdir(link) if link.is_dir() else link.unlink()
    w.json("checks.json",checks)
    receipt={"status":"PASS_SCOPED_R01_R02_FIXTURES","checks":{k:v["status"] for k,v in checks.items()},"parent_qualification_sha256":C.sha(qraw),"successor_sha256":C.digest(Path(__file__)),"runtime":q["runtime"],"model_constructed":False,"forward_calls":0,"backward_calls":0,"scientific_updates":0,"attempt_exists":C.ATTEMPT.exists(),"R03":"HOLD","scientific_execution_authorized":False}
    w.json("receipt.json",receipt);mh=w.seal()
    print(json.dumps({"receipt":receipt["status"],"checks":receipt["checks"],"receipt_sha256":C.digest(w.root/"receipt.json"),"manifest_sha256":mh}),flush=True)

def main():
    # R03 requires an independent reader and aggregate supervisor. Do not admit this intermediate candidate.
    raise ValueError("HOLD_R03_AND_DISTINCT_ACCEPTANCE")
    req(len(sys.argv)==3 and sys.argv[1]=="--execute","scientific execution locked")
    raw=ADMISSION.read_bytes();req(C.sha(raw)==sys.argv[2],"admission hash")
    a=json.loads(raw);req(a["execution_authorized"] is True and a["attempt_id"]=="PPB_A001" and a["prereg_sha256"]==C.PIN,"admission scope")
    req(a["resource_authority"] and a["backup_authority"] and a["distinct_acceptance"],"missing separate authority")
    qraw=(C.QUAL/"receipt.json").read_bytes()
    req(C.sha(qraw)==a["qualification_sha256"],"qualification hash")
    q=json.loads(qraw);req(q["status"]=="PASS_SCOPED_NO_MODEL" and q["controls_pass"]==7,"qualification")
    C.verify(C.QUAL)
    req(a["source_pins"]==q["source_pins"],"source roster")
    required=set(C.PINS)|{"TRIA_PPB_CODEC_V01.py","TRIA_PPB_SCORER_V01.py","TRIA_PPB_POLICY_V01.py","TRIA_PPB_WORKER_V01.py","TRIA_PPB_QUALIFY_V01.py"}
    req(set(a["source_pins"])==required,"source inventory")
    for path,pin in a["source_pins"].items():req(C.digest(C.ROOT/path)==pin,"source pin "+path)
    req(not C.ATTEMPT.exists() and not C.BACKUP.exists(),"attempt consumed")
    req(__import__("shutil").disk_usage(C.ROOT).free>=12*2**30,"disk reserve")
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    import numpy as np
    import torch
    sys.path.insert(0,str(C.ROOT/"src"))
    from tria_stage0.graphs import common,modular
    from tria_stage0.measurement import path_primitives as pp
    for mod,path in ((common,"src/tria_stage0/graphs/common.py"),(modular,"src/tria_stage0/graphs/modular.py"),(pp,"src/tria_stage0/measurement/path_primitives.py")):
        req(Path(mod.__file__).resolve()==(C.ROOT/path).resolve(),"import path")
    req(platform.python_version()=="3.12.10" and torch.__version__=="2.15.0+cpu" and sys.byteorder=="little","runtime")
    req(q["runtime"]["python"]==sys.version and q["runtime"]["torch"]==torch.__version__ and q["runtime"]["numpy"]==np.__version__,"qualification runtime")
    req(q["runtime"]["executable"]==sys.executable,"interpreter identity")
    from TRIA_PPB_QUALIFY_V01 import runtime_identity
    req(runtime_identity()==q["runtime"],"runtime binary identity")
    torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
    req(torch.get_num_threads()==torch.get_num_interop_threads()==1,"thread contract")
    w=C.Writer(C.ATTEMPT);count=C.Counts();start=time.monotonic();cpu=time.process_time()
    def budget():
        req(time.monotonic()-start<=900 and time.process_time()-cpu<=600,"worker observed budget")
    def arr(t):
        x=t.detach().cpu().contiguous().numpy()
        req(np.isfinite(x).all(),"nonfinite tensor")
        return x.dtype.str,list(x.shape),x.tobytes()
    def tensor(v):
        dt,shape,b=v;return torch.from_numpy(np.frombuffer(b,dtype=dt).copy().reshape(shape))
    def norm(v):
        n=float(np.sqrt(np.dot(v,v)));req(math.isfinite(n),"nonfinite norm");return n
    def modelstate(m):
        return C.pack({n:arr(v) for n,v in list(m.named_parameters())+list(m.named_buffers())})
    def params(m):
        return sorted(m.named_parameters())
    def flat(m):
        return np.concatenate([v.detach().numpy().reshape(-1).astype(np.float64) for _,v in params(m)])
    def restore_model(m,b):
        arrays,_=C.unpack(b);dest=dict(list(m.named_parameters())+list(m.named_buffers()))
        req(set(arrays)==set(dest),"model names")
        with torch.no_grad():
            for n,v in dest.items():
                x=tensor(arrays[n]);req(x.shape==v.shape and x.dtype==v.dtype,"tensor identity");v.copy_(x)
        m.invalidate_weight_binding()
        req(modelstate(m)==b,"model restore bytes")
    def optstate(m,o):
        names={id(v):n for n,v in m.named_parameters()};arrays={};groups=[];present={}
        for g in o.param_groups:
            groups.append({**{k:v for k,v in g.items() if k!="params"},"params":[names[id(v)] for v in g["params"]]})
        for n,v in params(m):
            fields=o.state.get(v,{})
            present[n]=sorted(fields)
            for k,val in fields.items():
                req(torch.is_tensor(val),"optimizer state kind")
                arrays[n+"/"+k]=arr(val)
        return C.pack(arrays,{"groups":groups,"present":present})
    def restore_opt(m,o,b):
        a,z=C.unpack(b);named=dict(m.named_parameters())
        req(set(z["present"])==set(named),"optimizer names")
        sd=o.state_dict();mapping={}
        req(len(sd["param_groups"])==len(z["groups"]),"groups")
        for live,saved,actual in zip(o.param_groups,sd["param_groups"],z["groups"]):
            names=[next(n for n,v in named.items() if v is p) for p in live["params"]]
            req(names==actual["params"],"group order")
            mapping.update(zip(names,saved["params"]))
            for k,v in actual.items():
                if k!="params":saved[k]=tuples(v) if k=="betas" else v
        sd["state"]={mapping[n]:{k:tensor(a[n+"/"+k]) for k in keys} for n,keys in z["present"].items() if keys}
        o.load_state_dict(sd);req(optstate(m,o)==b,"optimizer restore")
    def rng():
        return C.pack({"torch":arr(torch.get_rng_state())},{"python":random.getstate()})
    def restore_rng(b):
        a,z=C.unpack(b);random.setstate(tuples(z["python"]));torch.set_rng_state(tensor(a["torch"]))
        req(rng()==b,"RNG restore")
    def snap(m,o):
        return modelstate(m),optstate(m,o),rng()
    def restore(m,o,s):
        restore_model(m,s[0]);restore_opt(m,o,s[1]);restore_rng(s[2]);o.zero_grad(set_to_none=True)
        req(snap(m,o)==s,"full root parity")
    def replace(m,v):
        off=0
        with torch.no_grad():
            for n,x in params(m):
                k=x.numel();x.copy_(torch.from_numpy(v[off:off+k].copy().reshape(tuple(x.shape))));off+=k
        req(off==len(v),"vector shape");m.invalidate_weight_binding()
    def row(m,r):
        st=m.initial_state();route=[]
        for j,(kind,token) in enumerate(r["events"]):
            z,st,h,trace=m._step_payload(position=j,kind=kind,token_id=token,patch_values=None,states=st)
            route.append([[x["expert_id"],x["slot_id"]] for x in trace])
        req(z.shape==(512,) and h.shape==(112,),"readout shape")
        return z,h,route
    train=C.roster("TRAIN")
    def evaluate(m,rows,split):
        count.add("train" if split=="TRAIN" else "probe",len(rows));budget();m.eval()
        before=modelstate(m);r0=rng()
        out=[]
        with torch.no_grad():
            for r in rows:
                z,h,route=row(m,r)
                out.append({"id":r["id"],"y":r["y"],"z":z[128:130].tolist(),"h":h.tolist(),"route":route})
            head={"w":m.output.weight[128:130].tolist(),"b":m.output.bias[128:130].tolist()}
        req(not m.training and m._bound_checkpoint is None,"eval mode/binding")
        req(modelstate(m)==before and rng()==r0,"evaluation mutation")
        req([(r["id"],r["y"]) for r in out]==[(r["id"],r["y"]) for r in rows],"panel roster")
        S.panel(out)
        for r in out:S.decompose(r,r,head,head)
        return {"rows":out,"head":head,"training":False,"weight_binding":"UNBOUND_LOW_LEVEL_FRESH_INITIAL_STATE_PER_ROW"}
    def gradient(m):
        arrays={};mask=[]
        for n,v in params(m):
            if v.grad is None:mask.append(n);x=np.zeros(v.numel(),dtype="<f4")
            else:x=v.grad.detach().numpy().reshape(-1).copy()
            req(np.isfinite(x).all(),"gradient finite");arrays[n]=("<f4",list(v.shape),x.tobytes())
        return C.pack(arrays,{"absent":mask}),np.concatenate([np.frombuffer(v[2],dtype="<f4") for n,v in sorted(arrays.items())])
    def step(m,o,k,tag=None):
        budget();count.add("adamw");count.add("loss",8);m.train();o.zero_grad(set_to_none=True)
        rate=.0005*pp.warmup_cosine_multiplier(k,48)
        req(rate==C.lr(k),"LR parity")
        for g in o.param_groups:g["lr"]=rate
        losses=[]
        for r in train:
            z,_,_=row(m,r);loss=torch.nn.functional.cross_entropy(z[128:130].reshape(1,2),torch.tensor([r["y"]]))
            req(torch.isfinite(loss).item(),"loss");(loss/8).backward();losses.append(float(loss.item()))
        if tag:w.put(tag+"/preclip.bin",gradient(m)[0],"gradient")
        clip=float(torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True).item())
        if tag:w.put(tag+"/postclip.bin",gradient(m)[0],"gradient")
        m.invalidate_weight_binding();o.step();o.zero_grad(set_to_none=True)
        w.json((tag or f"steps/ordinary_{count.v['adamw']:03d}")+"/loss.json",{"ordinal":k,"lr":rate,"losses":losses,"preclip":clip,"training":m.training,"weight_binding":"INVALIDATED"})
    def metric(before,after,old,new,m):
        d=after-before;mask=np.concatenate([np.full(v.numel(),not n.startswith("output."),dtype=bool) for n,v in params(m)])
        cut=max(norm(np.asarray(x["h"])-np.asarray(y["h"])) for x,y in zip(old["rows"],new["rows"]))
        return norm(d),norm(d[mask]),cut
    index=[];cases={}
    def save(tag,s,panel,kind,opref=None):
        # One immutable state record; optimizer aliases point at exact persisted state.
        w.put(tag+"/model.bin",s[0],"model")
        if opref is None:
            w.put(tag+"/optimizer.bin",s[1],"optimizer");opref=tag+"/optimizer.bin"
        else:req((w.root/opref).read_bytes()==s[1],"optimizer alias")
        w.put(tag+"/rng.bin",s[2]);w.json(tag+"/train.json",panel)
        rec={"id":tag,"kind":kind,"model":tag+"/model.bin","optimizer":opref,"rng":tag+"/rng.bin","panel":tag+"/train.json",
             "model_sha256":C.sha(s[0]),"optimizer_sha256":C.sha(s[1]),"rng_sha256":C.sha(s[2])}
        w.json(tag+"/state.json",rec);return rec
    def commit(rec):
        count.add("states");index.append(rec)
    def read(rec):
        out=tuple((w.root/rec[k]).read_bytes() for k in ("model","optimizer","rng"))
        req(all(C.sha(b)==rec[k+"_sha256"] for b,k in zip(out,("model","optimizer","rng"))),"readback state hashes")
        C.unpack(out[0]);C.unpack(out[1]);C.unpack(out[2]);return out
    def assess(old,new):
        x=json.loads((w.root/old["panel"]).read_bytes());y=json.loads((w.root/new["panel"]).read_bytes())
        return [S.decompose(a,b,x["head"],y["head"]) for a,b in zip(x["rows"],y["rows"])]
    def transition(old,new):
        # Derive actual norm from persisted model bytes, not optimizer report.
        aa,_=C.unpack(read(old)[0]);bb,_=C.unpack(read(new)[0])
        req(set(aa)==set(bb),"transition inventory")
        vals=[]
        for n in sorted(aa):
            if n.endswith(".addresses"):req(aa[n]==bb[n],"address mutation");continue
            req(aa[n][:2]==bb[n][:2],"transition schema")
            vals.append(np.frombuffer(bb[n][2],dtype="<f4").astype(np.float64)-np.frombuffer(aa[n][2],dtype="<f4").astype(np.float64))
        return norm(np.concatenate(vals))
    try:
        w.put("admission.json",raw);w.put("prereg.md",(C.ROOT/next(iter(C.PINS))).read_bytes());w.json("roster_train.json",train)
        w.json("runtime.json",q["runtime"]);w.json("source_pins.json",a["source_pins"])
        for f in a["source_pins"]:w.put("source/"+f,(C.ROOT/f).read_bytes())
        w.put("qualification_receipt.json",qraw);w.put("qualification_manifest.json",(C.QUAL/"manifest.json").read_bytes())
        w.put("qualification_controls.json",(C.QUAL/"controls.json").read_bytes())
        for seed in (1729,203):
            budget();random.seed(seed);torch.manual_seed(seed)
            m=common.make_model(torch,modular.make_block,architecture="C",checkpoint_id=f"PPB_A001_{seed}")
            req(sum(x.numel() for x in m.parameters())==1082792 and all(x.dtype==torch.float32 and x.device.type=="cpu" for x in m.parameters()),"model inventory")
            req(sum(x.numel()*4 for x in m.buffers())==21504,"buffer inventory")
            verify_model_inventory(m)
            o=pp.make_optimizer(torch,m,.0005)
            verify_optimizer(m,o,torch,backend_contract(torch))
            root=snap(m,o);panel=evaluate(m,train,"TRAIN");rec=save(f"{seed}/prefix/W00",root,panel,"prefix");commit(rec)
            prefix=[rec];fork=None;t=0
            while t<=32:
                budget()
                if t in (8,16,24,32):
                    req(not m.training and m._bound_checkpoint is None,"root mode/binding")
                    req(snap(m,o)==root,"live root bytes")
                    proof=verify_root_payload(w.root,prefix[-1],root,panel)
                    w.json(f"{seed}/root_readback_{t:02d}.json",{**proof,"training":m.training,"weight_epoch":m._weight_epoch,"weight_binding":"UNBOUND_LOW_LEVEL_FRESH_INITIAL_STATE_PER_ROW"})
                q0=S.panel(panel["rows"]);sets=P.sets(q0) if t in (8,16,24,32) else None
                if t==32 and sets is None:
                    w.json(f"{seed}/eligibility_{t:02d}.json",{"reason":"ROOT_INELIGIBLE"})
                    break
                if sets is None:
                    if t in (8,16,24):w.json(f"{seed}/eligibility_{t:02d}.json",{"reason":"ROOT_INELIGIBLE"})
                    step(m,o,t+1);t+=1;count.add("updates");root=snap(m,o);panel=evaluate(m,train,"TRAIN")
                    old=prefix[-1];rec=save(f"{seed}/prefix/W{t:02d}",root,panel,"prefix");commit(rec);prefix.append(rec)
                    w.json(rec["id"]+"/decomposition.json",assess(old,rec))
                    continue
                i,p=sets;rootvec=flat(m);old=prefix[-1];tag=f"{seed}/fork_{t:02d}"
                step(m,o,t+1,tag+"/B");bs=snap(m,o);bp=evaluate(m,train,"TRAIN");bv=flat(m)
                count.add("candidates");br=save(tag+"/B",bs,bp,"candidate_B");w.json(br["id"]+"/decomposition.json",assess(old,br))
                bq=S.panel(bp["rows"]);bn,bnh,bc=metric(rootvec,bv,panel,bp,m);benefit,debt=P.measures(q0,bq,i,p)
                valid=[];log=[]
                if P.b_valid(q0,bq,i,p,bnh,bc,bn):
                    grads=[]
                    for j in p:
                        if bq[j]>=P.G:continue
                        restore(m,o,root);m.eval();count.add("gradient")
                        z,_,_=row(m,train[j]);((2*train[j]["y"]-1)*(z[129]-z[128])).backward()
                        blob,vec=gradient(m);w.put(tag+f"/grad_{j}.bin",blob,"gradient");grads.append(vec)
                    for lam,request,target in P.proposal(np,rootvec,bv-rootvec,grads):
                        ct=tag+f"/P_{P.LAM.index(lam)}"
                        if target is None:log.append({"lambda":lam,"valid":False,"reason":"ZERO_DIRECTION"});continue
                        restore(m,o,root);replace(m,target);pr=snap(m,o);ppanel=evaluate(m,train,"TRAIN")
                        count.add("candidates");w.put(ct+"/requested.bin",request.astype("<f8").tobytes(),"request")
                        cr=save(ct,pr,ppanel,"candidate_P",old["optimizer"])
                        w.json(ct+"/decomposition.json",assess(old,cr))
                        pq=S.panel(ppanel["rows"]);pn,pnh,pc=metric(rootvec,flat(m),panel,ppanel,m)
                        ok=P.p_valid(q0,pq,i,p,pnh,pc,pn,bn);pb,pd=P.measures(q0,pq,i,p)
                        item={"lambda":lam,"record":cr,"benefit":pb,"debt":pd,"norm":pn,"nonhead":pnh,"cut":pc,"valid":ok}
                        log.append(item)
                        if ok:valid.append(item)
                choice=P.select(valid,benefit)
                w.json(tag+"/decision.json",{"root":old,"I":i,"P":p,"B":br,"B_benefit":benefit,"B_debt":debt,"B_norm":bn,"B_nonhead":bnh,"B_cut":bc,"candidates":log,"selected":choice})
                if choice is None:
                    restore(m,o,bs)
                    if t==32:break
                    t+=1;count.add("updates");commit(br);prefix.append(br);root=bs;panel=bp;continue
                pr=read(choice["record"]);ps=(pr[0],bs[1],bs[2]);restore(m,o,ps)
                # W1 P uses B moments and RNG, not candidate root state.
                ptag=tag+"/P_committed"
                w.put(ptag+"/rng.bin",ps[2]);pc={**choice["record"],"id":ptag,"kind":"fork_P","optimizer":br["optimizer"],"optimizer_sha256":br["optimizer_sha256"],"rng":ptag+"/rng.bin","rng_sha256":C.sha(ps[2])}
                w.json(ptag+"/state.json",pc)
                req(pc["optimizer_sha256"]==br["optimizer_sha256"] and pc["rng_sha256"]==br["rng_sha256"],"fork parity")
                fork={"root":old,"P0":p,"I0":i,"ordinal":t,"branches":{}}
                for name,ss,first in (("B",bs,br),("P",ps,pc)):
                    restore(m,o,ss);count.add("updates");commit(first);seq=[old,first]
                    for j in range(2,17):
                        step(m,o,t+j);count.add("updates");cur=snap(m,o);cp=evaluate(m,train,"TRAIN")
                        rr=save(tag+f"/{name}_suffix/W{j:02d}",cur,cp,"suffix");commit(rr)
                        w.json(rr["id"]+"/decomposition.json",assess(seq[-1],rr));seq.append(rr)
                    fork["branches"][name]=seq
                break
            cases[str(seed)]={"prefix":prefix,"fork":fork}
            w.json(f"{seed}/case.json",cases[str(seed)])
            del m,o
        # All decisions fixed; no more optimization or candidate calls.
        w.json("committed_index.json",index);w.json("cases.json",cases)
        pair_scores={}
        for seed,case in cases.items():
            f=case["fork"]
            if f is None:continue
            vals={}
            for name,seq in f["branches"].items():
                vals[name]=([S.panel(json.loads((w.root/r["panel"]).read_bytes())["rows"]) for r in seq],[transition(x,y) for x,y in zip(seq,seq[1:])])
            pair_scores[seed]=S.pair(vals["B"][0],vals["P"][0],vals["B"][1],vals["P"][1],f["P0"])
        primary={"pairs":pair_scores,"verdict":S.verdict(pair_scores),"eligible":len(pair_scores)}
        w.json("primary.json",primary)
        # Secondary known-context probes, after primary result immutable.
        probe=C.roster("PROBE");w.json("roster_probe.json",probe)
        for seed,case in cases.items():
            m=common.make_model(torch,modular.make_block,architecture="C",checkpoint_id=f"PPB_A001_probe_{seed}")
            saved={}
            seqs=[case["prefix"]]+([] if case["fork"] is None else list(case["fork"]["branches"].values()))
            for seq in seqs:
                for r in seq:
                    if r["id"] in saved:continue
                    restore_model(m,read(r)[0]);panel=evaluate(m,probe,"PROBE")
                    w.json(r["id"]+"/probe.json",panel);saved[r["id"]]=panel
                for x,y in zip(seq,seq[1:]):
                    a,b=saved[x["id"]],saved[y["id"]]
                    name=y["id"]+"/probe_decomposition.json"
                    if not (w.root/name).exists():w.json(name,[S.decompose(i,j,a["head"],b["head"]) for i,j in zip(a["rows"],b["rows"])])
            summary={}
            for name,seq in ([("prefix",case["prefix"])] if case["fork"] is None else list(case["fork"]["branches"].items())):
                scores=[S.probe(saved[r["id"]]["rows"]) for r in seq]
                summary[name]={"panels":scores,"hit":next((i for i,x in enumerate(scores) if x["joint"]),None),"retention":int(len(seq)==17 and all(x["joint"] for x in scores[12:]) and all(transition(x,y)>0 for x,y in zip(seq[12:],seq[13:])))}
            w.json(seed+"/probe_summary.json",summary);del m
        # Readback every committed state and all payloads by manifest.
        for r in index:read(r)
        w.json("counts.json",count.v)
        w.json("resource.json",{"worker_cpu_s":time.process_time()-cpu,"worker_wall_s":time.monotonic()-start,"external_aggregate_required":True})
        mh=w.seal();w.json("terminal.json",{"status":"WORKER_COMPLETE_PENDING_EXTERNAL_ACCEPTANCE","manifest_sha256":mh,"candidate":primary["verdict"],"counts":count.v})
        print(json.dumps({"manifest_sha256":mh,"candidate":primary["verdict"],"counts":count.v}),flush=True)
    except Exception as ex:
        if not (w.root/"HOLD.json").exists():w.json("HOLD.json",{"error":str(ex),"counts":count.v})
        raise
if __name__=="__main__":
    if sys.argv[1:]==["--qualify-residuals"]:residual_qualification()
    else:main()
