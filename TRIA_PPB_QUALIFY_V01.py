"""PPB Q00-Q06, no-model qualification; no scientific worker import or dispatch."""
import ast,sys,os,platform,subprocess,random,math,struct,copy,json,time,importlib.metadata as md
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_POLICY_V01 as P
import TRIA_PPB_SCORER_V01 as S
SOURCES=("TRIA_PPB_CODEC_V01.py","TRIA_PPB_POLICY_V01.py","TRIA_PPB_SCORER_V01.py","TRIA_PPB_WORKER_V01.py","TRIA_PPB_QUALIFY_V01.py")
def need(v,m):C.need(v,m)
def reject(f,msg):
    try:f()
    except (ValueError,FileExistsError) as e:return str(e)
    raise ValueError("mutation accepted: "+msg)
def runtime_identity():
    import numpy as np, torch
    # No model, forward, or optimizer construction here.
    need(platform.python_version()=="3.12.10" and torch.__version__=="2.15.0+cpu" and sys.byteorder=="little","exact runtime mismatch")
    binaries=[]
    for pkg in ("torch","numpy"):
        dist=md.distribution(pkg)
        for f in sorted(dist.files or [],key=str):
            path=Path(dist.locate_file(f)).resolve()
            if path.suffix.lower() in (".dll",".pyd",".so",".dylib") or ".so." in path.name:
                need(path.is_file(),"runtime binary missing")
                binaries.append([pkg,str(f),path.stat().st_size,C.digest(path)])
    need(binaries,"binary inventory empty")
    return {"python":sys.version,"torch":torch.__version__,"numpy":np.__version__,"executable":sys.executable,
            "executable_sha256":C.digest(Path(sys.executable)),"torch_path":str(Path(torch.__file__).resolve()),
            "numpy_path":str(Path(np.__file__).resolve()),"platform":platform.platform(),
            "distributions":sorted([[d.metadata.get("Name",""),d.version] for d in md.distributions()]),"binaries":binaries}
def main():
    need(len(sys.argv)==1,"qualification only")
    need(not C.ATTEMPT.exists() and not (C.ROOT/"TRIA_PPB_EXECUTION_ADMISSION_V01.json").exists(),"scientific namespace must be absent")
    os.environ["OMP_NUM_THREADS"]="1";os.environ["MKL_NUM_THREADS"]="1"
    start=time.monotonic();cpu=time.process_time();w=C.Writer(C.QUAL);controls={}
    try:
        pins=dict(C.PINS)
        for f in SOURCES:pins[f]=C.digest(C.ROOT/f)
        for f,pin in pins.items():
            need(C.digest(C.ROOT/f)==pin,"source pin "+f)
            if f.endswith(".py"):ast.parse((C.ROOT/f).read_text(encoding="utf-8"),filename=f)
        runtime=runtime_identity()
        import numpy as np,torch
        torch.set_num_threads(1);torch.set_num_interop_threads(1);torch.use_deterministic_algorithms(True)
        need(torch.get_num_threads()==torch.get_num_interop_threads()==1,"threads")
        # Static parameter arithmetic from pinned factories; no factory call.
        d=112;aff=d*d+d
        block=4*d+4*aff+(4*d+4)+8*aff
        params=512*d+256*d+4*d+192*d+d+6*block+2*d+512*d+512
        need(params==1082792 and 6*8*d*4==21504,"static inventory")
        train,probe=C.roster("TRAIN"),C.roster("PROBE")
        need(len(train)==len(probe)==8 and not(set(r["id"] for r in train)&set(r["id"] for r in probe)),"split")
        need(len({tuple(r["events"]) for r in train+probe})==16 and all(len(r["events"])==8 for r in train+probe),"event roster")
        sys.path.insert(0,str(C.ROOT/"src"))
        from tria_stage0.measurement import path_primitives as pp
        need(Path(pp.__file__).resolve()==(C.ROOT/"src/tria_stage0/measurement/path_primitives.py").resolve(),"import path")
        need(all(C.lr(k)==.0005*pp.warmup_cosine_multiplier(k,48) for k in range(1,49)),"schedule parity")
        controls["Q00"]={"status":"PASS_SCOPED_STATIC_RUNTIME","parameters_static":params,"buffers_static_bytes":21504,"schedule":[C.lr(k) for k in range(1,49)],"train":train,"probe":probe,"actual_model_inventory":"NOT_TESTED"}
        # Synthetic typed tensors, absent moment and RNG bytes; no module.
        a={"weight":("<f4",[2],struct.pack("<ff",.125,-.25)),"addresses":("<f4",[1,2],struct.pack("<ff",1.,0.)),
           "weight/exp_avg":("<f4",[2],struct.pack("<ff",.01,.02)),
           "weight/exp_avg_sq":("<f4",[2],struct.pack("<ff",.001,.002)),
           "weight/step":("<f4",[],struct.pack("<f",8.)),
           "rng":("|u1",[4],b"abcd")}
        meta={"present":{"weight":["exp_avg","exp_avg_sq","step"],"unused":[]},"python":random.getstate(),"groups":[{"params":["weight","unused"],"lr":.0005}]}
        blob=C.pack(a,meta);aa,mm=C.unpack(blob)
        need(C.pack(aa,mm)==blob and mm["present"]["unused"]==[],"state roundtrip")
        mutated=bytearray(blob);mutated[-1]^=1
        reject(lambda:C.unpack(bytes(mutated)),"state mutation")
        before=C.sha(blob);root=bytes(blob);need(C.sha(root)==before,"root identity")
        controls["Q01"]={"status":"PASS_SCOPED_CODEC_FIXTURE","bytes":len(blob),"sha256":before,"absent_state_preserved":True,"actual_model_adapter":"NOT_TESTED"}
        q=[-.2]*4+[.2]*4;i,p=P.sets(q);need(i==list(range(4)) and p==list(range(4,8)),"membership")
        b=[-.1]*4+[.04]+[.2]*3;v=[-.15]*4+[.06]+[.2]*3
        need(P.b_valid(q,b,i,p,1.,1.,1.) and P.p_valid(q,v,i,p,1.,1.,1.,1.),"B/P guard")
        need(not P.p_valid(q,v,i,p,1.,1.,1.001,1.) and P.sets([.05]*8) is None,"norm/guard")
        need(P.select([{"benefit":.05,"id":1},{"benefit":.05,"id":2}],.10)["id"]==1,"tie")
        need(P.select([{"benefit":.099,"id":1}],.10) is None,"sacrifice")
        proposed=list(P.proposal(np,np.array([0.,0.]),np.array([.125,0.]),[np.array([-1.,0.],dtype=np.float32)]))
        need(len(proposed)==5 and proposed[2][1] is None and proposed[2][2] is None,"zero direction")
        need(all(t is None or (t.dtype.str=="<f4" and abs(np.linalg.norm(r)-.125)<1e-12) for _,r,t in proposed),"rounding")
        count=C.Counts();count.add("updates",128);reject(lambda:count.add("updates"),"workload")
        # Earliest eligible/last root no-commit is static worker control flow, fixture selector.
        roots=[(8,False),(16,True),(24,True),(32,True)]
        need(next((k for k,ok in roots if ok),None)==16 and next((k for k in (8,16,24,32) if False),None) is None,"root order")
        controls["Q02"]={"status":"PASS_SCOPED_POLICY_FIXTURE","lambdas":list(P.LAM),"zero_direction":True,"first_eligible":16}
        q0=[-.1]*4+[.1]*4
        b=[q0]+[[-.02]*4+[.04]*4]*3+[[.2]*8]*13
        p=[q0]+[[-.04]*4+[.1]*4]*6+[[.2]*8]*10
        n=[1.]*16;ids=list(range(4,8))
        good=S.pair(b,p,n,n,ids)
        need(all(good["nominal"]["gates"]) and not good["numeric_ambiguity"],"PASS scorer")
        need(S.verdict({"1729":good,"203":good})=="PASS_SCOPED","PASS verdict")
        bad=S.pair(p,b,n,n,ids)
        need(S.verdict({"1729":good,"203":bad})=="FAIL_SCOPED","FAIL verdict")
        need(S.verdict({})==S.verdict({"1729":good})=="UNRESOLVED","eligibility")
        nohit=[q0]*17;ns=S.arm(nohit,n,ids);need(ns["censored"] and ns["tau"]==17,"censor")
        relapse=copy.deepcopy(b);relapse[14]=q0
        need(S.arm(relapse,n,ids)["relapses"]==1 and not S.arm(relapse,n,ids)["retention"],"relapse")
        z=n.copy();z[12]=0.;need(not S.arm(b,z,ids)["retention"],"zero update")
        near=copy.deepcopy(b);near[4]=[.05]*8;near[5]=q0
        need(S.pair(near,p,n,n,ids)["numeric_ambiguity"],"threshold sensitivity")
        controls["Q03"]={"status":"PASS_SCOPED_SCORING_FIXTURE","pass":good,"fail":bad}
        def row(h,head):
            return {"id":"fixture","y":1,"h":h,"z":[math.fsum(x*y for x,y in zip(h,a))+b for a,b in zip(head["w"],head["b"])],"route":[[[0,0] for _ in range(6)] for _ in range(8)]}
        h0=[.125]*112;h1=[.25]*112
        a={"w":[[0.]*112,[.125]*112],"b":[0.,.25]};b={"w":[[.125]*112,[.25]*112],"b":[.25,.5]}
        r0,r1=row(h0,a),row(h1,b);r1["route"][0][0]=[1,1]
        terms=S.decompose(r0,r1,a,b)
        need(terms["route_changes"]==1,"route")
        bad=copy.deepcopy(r1);bad["z"][0]+=1
        reject(lambda:S.decompose(r0,bad,a,b),"readout")
        controls["Q04"]={"status":"PASS_SCOPED_DECOMPOSITION_FIXTURE","decomposition":terms}
        need(C.bound()==5861544320<C.CAP,"storage bound")
        fixture=w.root/"custody_fixture";fw=C.Writer(fixture)
        for name,data in (("root.bin",blob),("final.bin",blob),("moment.bin",blob),("candidate.bin",blob)):
            fw.put(name,data)
        fw.seal()
        # Scoped real backup fixture in the stable workspace; no scientific attempt created.
        target=C.BACKUP.parent/"QUALIFICATION_BINARY_FIXTURE_V01"
        need(__import__("shutil").disk_usage(C.ROOT).free>=12*2**30,"disk reserve")
        C.backup(fixture,target,C.BACKUP.parent)
        need(C.verify(fixture)==C.verify(target),"backup")
        reject(lambda:C.put(fixture/"root.bin",blob),"overwrite")
        reject(lambda:C.safe(fixture/".."/".."/"outside",fixture),"escape")
        # Simulated controlled exception after one durable file.
        partial=C.Writer(w.root/"partial")
        try:
            partial.put("prefix.bin",blob)
            raise ValueError("fixture interruption")
        except ValueError as e:need(str(e)=="fixture interruption","fixture error")
        need((partial.root/"prefix.bin").read_bytes()==blob,"partial prefix")
        # Isolated mutation fixture, never alter the verified backup or source fixture.
        mut=C.Writer(w.root/"mutation");mut.put("final.bin",blob);mut.put("moment.bin",blob);mut.put("candidate.bin",blob);mut.seal()
        for name in ("final.bin","moment.bin","candidate.bin"):
            f=mut.root/name;data=f.read_bytes();f.unlink()
            reject(lambda:C.verify(mut.root),"missing "+name);C.put(f,data)
        f=mut.root/"final.bin";f.write_bytes(blob[:-1]);reject(lambda:C.verify(mut.root),"digest mutation")
        controls["Q05"]={"status":"PASS_SCOPED_CUSTODY_FIXTURE","bound":C.bound(),"backup":str(target),"binary_readback":True,"partial_preserved":True,"actual_reparse_fixture":"NOT_RUN; static guard only"}
        exits=[]
        for code in (0,7):
            proc=subprocess.Popen([sys.executable,"-B","-c",f"raise SystemExit({code})"],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            out,err=proc.communicate();actual=proc.returncode
            need(type(actual)==int and actual==code,"exit code witness")
            exits.append({"pid":proc.pid,"expected":code,"exit_code":actual,"stdout_sha256":C.sha(out),"stderr_sha256":C.sha(err)})
        controls["Q06"]={"status":"PASS_SCOPED_EXIT_FIXTURES","exits":exits,"null_disposition":"HOLD","measurement_scope":"qualification launcher only; scientific aggregate supervisor pending"}
        w.json("controls.json",controls)
        receipt={"status":"PASS_SCOPED_NO_MODEL","controls_pass":7,"source_pins":pins,"runtime":runtime,
          "qualification_cpu_s":time.process_time()-cpu,"qualification_wall_s":time.monotonic()-start,
          "model_constructed":False,"scientific_updates":0,"forward_calls":0,"backward_calls":0,
          "attempt_exists":C.ATTEMPT.exists(),"qualification_scope":"static/fabricated only; actual model restore, reparse attack fixture and aggregate resource route pending"}
        need(not receipt["attempt_exists"],"scientific namespace")
        w.json("receipt.json",receipt);mh=w.seal()
        print(json.dumps({"status":receipt["status"],"controls_pass":7,"receipt_sha256":C.digest(w.root/"receipt.json"),"manifest_sha256":mh,"scientific_updates":0}),flush=True)
    except Exception as ex:
        w.json("HOLD.json",{"status":"HOLD","error":str(ex),"completed":controls,"model_constructed":False,"scientific_updates":0})
        raise
if __name__=="__main__":main()
