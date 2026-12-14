"""CP111 practical one-machine execution candidate. No execution by import.
Trusted procedural separation, NOT OS read isolation. Reuses PPB Windows
supervisor primitives and exact FCP01 numerical/role code. No new host API.
Entry requires separately issued exact admission and Ordinary Native Core route.
"""
import os,sys,time,json,hashlib,subprocess
from pathlib import Path
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parent
CONTRACT="994747d07da35be499ed6282463f46ec2a0816e310b5990a7646e693cce4650f"
PREREG="d226a1671adfadb3efa801955738697808d657da1deab4ae766bf9e101c81fa8"
KERNEL="78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"
MANIFEST="TRIA_FCP01_PRACTICAL_SOURCE_MANIFEST_V03.json"
SCI="FCP01_SCIENTIFIC_ONE_SHOT"
DUMMY="FCP01_NONSCIENTIFIC_DUMMY_QUALIFICATION_ONLY"
THREAD_ENV={k:"1" for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS")}
LIMITS={SCI:{"base":1024,"candidate":7168,"lp":8},DUMMY:{"base":512,"candidate":3584,"lp":4}}

def need(ok,why):
    if not ok:raise RuntimeError(why)

def h(raw):return hashlib.sha256(raw).hexdigest()
def filehash(p):
    with Path(p).open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()

def wire(obj):return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def put(p,obj):
    raw=wire(obj)
    with p.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
    need(p.read_bytes()==raw,"durable readback")
    return h(raw)

def read_admission(name,digest,purpose):
    # The Owner/Reviewer receipt identities are checked against actual files.
    # A local digest is custody, not a grant: native admission must be verified
    # independently BEFORE dispatch. No alternate route on denial.
    need(Path(name).name==name and name.endswith(".json"),"admission filename")
    p=ROOT/name;raw=p.read_bytes();need(h(raw)==digest,"admission pin")
    a=json.loads(raw)
    need(a["purpose"]==purpose and a["prereg_sha256"]==PREREG and a["assurance_sha256"]==CONTRACT
         and a["authorized"] is True and a["invocations"]==1,"scope")
    need(a["limits"]==LIMITS[purpose] and a["seconds"]==180 and a["rss"]==1<<30
         and a["blas_threads"]==a["solver_threads"]==1,"limits")
    need(a["scientific_execution_authorized"]==(purpose==SCI),"science authority")
    need(a["qualification_authorized"]==(purpose==DUMMY),"dummy authority")
    for key in ("owner_receipt","distinct_static_review","solver_runtime_review"):
        pin=a[key];q=ROOT/pin["path"]
        need(Path(pin["path"]).name==pin["path"] and filehash(q)==pin["sha256"],"receipt "+key)
    if purpose==SCI:
        pin=a["distinct_qualification_acceptance"];need(Path(pin["path"]).name==pin["path"]
            and filehash(ROOT/pin["path"])==pin["sha256"],"qualification acceptance")
    raw=(ROOT/MANIFEST).read_bytes()
    need(h(raw)==a["source_manifest_sha256"],"source manifest pin")
    m=json.loads(raw)
    for path,hashv in m["active_source"].items():
        need(Path(path).name==path and filehash(ROOT/path)==hashv,"source pin "+path)
    need(filehash(ROOT/"TRIA_FCP01_PRACTICAL_SCIENTIFIC_EXECUTION_ASSURANCE_V01_VI.md")==CONTRACT
         and filehash(ROOT/"TRIA_FCP01_COMPACT_PREREG_AND_INFORMATION_CONTRACT_V02_VI.md")==PREREG,"contract pins")
    need(type(a["artifact_limit"]) is int and type(a["terminal_reserve"]) is int
         and 0< a["terminal_reserve"] < a["artifact_limit"]-(2<<20) and a["artifact_limit"] <= 256<<20
         and a["terminal_reserve"]>=1<<20,"approved artifact allocation")
    need(Path(a["kernel_path"]).name=="model.py" and filehash(a["kernel_path"])==KERNEL,"B306 pin")
    return a,m

def runtime(a):
    import numpy as np
    import scipy
    import threadpoolctl
    from threadpoolctl import threadpool_info
    from scipy.optimize import _linprog_highs, _linprog
    from scipy.optimize._highspy import _core, _highs_options, _highs_wrapper
    from TRIA_FCP01_CORE_V01 import OPTIONS
    r=a["runtime"]
    need(sys.version.split()[0]=="3.12.10" and np.__version__=="2.4.4" and scipy.__version__=="1.17.1","runtime version")
    need(all(os.environ.get(k)==v for k,v in THREAD_ENV.items()),"thread env")
    need(Path(sys.executable).resolve()==Path(r["python_exe"]).resolve(),"interpreter path")
    need(filehash(sys.executable)==r["python_sha256"]=="4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a","interpreter hash")
    historical={"f4523c2dfe641a904605029ce4a5046388bd61b18afc0594d34018b5e6d848f8","63c857e738469261263c764a36be9436ebdeaa272e340a828f42047a97131080","a4c2229bdc2a2a630acdc095b4d86008e5c3e3bc7773174354f3da4f5beb9cde"}
    need(historical<=set(r["files"].values()),"historical runtime pins")
    for path,digest in r["files"].items():need(filehash(path)==digest,"runtime file "+path)
    need(a["runtime_sha256"]==h(wire({"runtime":r,"solver_attestation":a["solver_attestation"]})),"runtime identity digest")
    # Actual imported module locations must be included in reviewed file pins.
    need(threadpoolctl.__version__=="3.6.0","threadpoolctl pin")
    for mod in (np,scipy,threadpoolctl,_linprog_highs,_linprog,_core,_highs_options,_highs_wrapper):
        need(str(Path(mod.__file__).resolve()) in r["files"],"imported module not pinned")
    pools=threadpool_info()
    need(bool(pools) and all(x["num_threads"]==1 for x in pools),"effective thread pools")
    for pool in pools:
        need(str(Path(pool["filepath"]).resolve()) in r["files"],"unsealed loaded library")
    att=a["solver_attestation"]
    version=tuple(getattr(_core,"HIGHS_VERSION_"+k) for k in ("MAJOR","MINOR","PATCH"))
    need(version==(1,12,0),"HiGHS embedded version")
    opt=_core.HighsOptions()
    want={"presolve":"off","solver":"simplex","simplex_strategy":1,"primal_feasibility_tolerance":1e-9,
          "dual_feasibility_tolerance":1e-9,"time_limit":10.0,"simplex_iteration_limit":10000,"threads":1,"random_seed":0}
    for k,v in want.items():
        setattr(opt,k,v);need(getattr(opt,k)==v,"backend option readback "+k)
    need(att["version"]=="1.17.1" and att["backend_verified"] is True and att["effective_options"]==OPTIONS
         and att["runtime_review_sha256"]==a["solver_runtime_review"]["sha256"],"exact solver review")
    # Backend identity/options must be verified by actual separate reviewed
    # installed-build evidence; no inference from forwarded wrapper warnings.
    return {"python":sys.version.split()[0],"numpy":np.__version__,"scipy":scipy.__version__,
            "pools":pools,"highs_version":list(version),"pre_solve_option_readback":want,
            "runtime_review":a["solver_runtime_review"],"solver_attestation":att}

def load_kernel(a):
    import importlib.util
    p=Path(a["kernel_path"]).resolve(strict=True)
    need(filehash(p)==KERNEL,"kernel source")
    spec=importlib.util.spec_from_file_location("fcp01_exact_b306",p)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    need(filehash(p)==KERNEL,"kernel readback")
    return mod

class Calls:
    """Local durable reservation before each actual call; no hidden retry.
    External PPB supervisor samples RSS and stops during worker execution.
    """
    def __init__(self,ev,limits):
        self.ev=ev;self.limits=limits;self.items=[];self.counts=dict.fromkeys(limits,0);self.active=None
    def reserve(self,kind,role,seed,slot=None,phase=None):
        need(self.active is None and kind in self.limits,"active call")
        n={"base":256,"candidate":512,"lp":1}[kind]
        need(self.counts[kind]+n<=self.limits[kind],"logical ceiling")
        e={"seq":len(self.items)+1,"kind":kind,"role":role,"seed":seed,"slot":slot,"phase":phase,
           "n":n,"start_ns":time.monotonic_ns()}
        self.ev.seal("call_%03d_reserve.json"%e["seq"],e)
        self.counts[kind]+=n;self.active=e;self.items.append({"reserve":e})
    def finish(self,artifact,status="COMPLETE"):
        need(self.active is not None,"no reservation")
        e=self.active;f={"seq":e["seq"],"end_ns":time.monotonic_ns(),"status":status,"artifact":artifact}
        self.ev.seal("call_%03d_terminal.json"%e["seq"],f)
        self.items[-1]["terminal"]=f;self.active=None

def schedule(seeds):
    return [(s,a,x) for s in seeds for a,sc in (("H",("1/8","1/4","1/2")),("N",("1","1/2")),("O",("1","1/2"))) for x in sc]

def assay(anchors,a,model,ev):
    """Shared deterministic computations, separate caller supplies dummy or
    scientific anchors. No scientific loader in this function."""
    from TRIA_FCP01_ROLE_V03 import construct,identity
    from TRIA_FCP01_INTEGRATION_V02 import minimal_package,rebuild,slot_key,raw_key,digest
    from TRIA_FCP01_INTEGRATION_V03 import role_math,aggregate
    from TRIA_FCP01_OFFLINE_V01 import equal
    from TRIA_FCP01_SCORER_V01 import panel_for_slot,score_from_panel
    from TRIA_FCP01_CORE_V01 import sha
    seeds=tuple(sorted(anchors));sch=schedule(seeds)
    calls=Calls(ev,a["limits"]);roles={};arts={};slots={};scores={};cache={}
    failure=None
    try:
        for s in seeds:
            for x in ("1/8","1/4","1/2"):
                z=rebuild(anchors[s],"H",x);slots[z["slot_id"]]=z;ev.seal(z["slot_id"]+"_slot.json",z)
        for role in ("N","O"):
            for s in seeds:
                p=minimal_package(anchors[s],role);ps=identity(p)
                shared=None if role=="N" else arts["N",s]["base"]
                ss=None if shared is None else identity(shared);art={}
                ev.seal(f"{role}_{s}_package.json",{"package":p,"package_sha256":ps,"shared_sha256":ss})
                before=len(calls.items)
                def reserve(kind,n):
                    need(n=={"base":256,"lp":1}[kind],"role charge")
                    phase=None if kind=="base" else (2 if "secondary_lp_input" in art else 1)
                    calls.reserve(kind,role,s,phase=phase)
                def seal(name,obj):
                    need(name not in art,"duplicate role artifact")
                    ev.seal(f"{role}_{s}_{name}.json",obj);art[name]=obj
                    if name=="base" or name.endswith("_lp_output"):
                        calls.finish({"name":f"{role}_{s}_{name}.json","sha256":digest(obj)})
                terminal=construct(model,role,p,ps,shared,ss,reserve,seal,a["solver_attestation"])
                m=role_math(anchors[s],role,p,art,shared,a)
                equal(terminal,m["terminal"],"role terminal")
                actual=[(z["reserve"]["kind"],role,s,z["reserve"]["slot"],z["reserve"]["phase"]) for z in calls.items[before:]]
                need(actual==m["calls"] and calls.active is None,"role calls")
                roles[role,s]=m;arts[role,s]=art
                for key,obj in m["slots"].items():slots[key]=obj;ev.seal(key+"_slot.json",obj)
                ev.seal(f"{role}_{s}_settlement.json",{"terminal":terminal,"calls":calls.items[before:]})
            # Synchronous role calls returned, no role writer remains. This is
            # procedural ordering, NOT OS writer/ACL attestation.
            ev.seal(role+"_release.json",{"role":role,"seeds":list(seeds),"synchronous_calls_returned":True,
                                       "os_isolation_claim":False})
        for s,arm,x in sch:
            key=slot_key(s,arm,x)
            if key not in slots:continue
            anchor=anchors[s];obj=slots[key]
            equal(rebuild(anchor,arm,x,None if arm=="H" else roles[arm,s]["direction"]),obj,"slot intent")
            rid=raw_key(anchor,obj,a["runtime_sha256"])
            def reserve(kind,n):
                need(kind=="candidate" and n==512,"candidate charge");calls.reserve(kind,"SCORER",s,key)
            rec=panel_for_slot(model,anchor,obj,a["runtime_sha256"],cache,reserve)
            raw={"raw_identity":rid,"record":rec} if rec.get("alias_of") is None else {
                "raw_identity":rid,"alias_of":rec["alias_of"],
                "panel_sha256":sha(rec["panel"].astype("<f8",copy=False).tobytes()),
                "pre_sha256":sha(rec["pre"].astype("<f8",copy=False).tobytes())}
            ev.seal(key+"_panel.json",raw)
            if calls.active is not None:calls.finish({"name":key+"_panel.json","sha256":digest(raw)})
            else:need(obj["status"]=="ZERO_DISPLACEMENT" or rec.get("alias_of") in scores,"unpaid fresh panel")
            z=score_from_panel(anchor,obj,rec,roles["O",s]["base"],roles["N",s]["base"])
            ev.seal(key+"_score.json",z);scores[key]=z
    except BaseException as e:
        failure=type(e).__name__+":"+str(e)[:1000]
        if calls.active is not None:
            try:calls.finish(None,"FAILED")
            except BaseException:pass
    complete=failure is None and len(scores)==len(sch)
    summary=aggregate(scores,complete) if a["purpose"]==SCI else {"dummy_only":True,"slot_status":{k:v["status"] for k,v in scores.items()}}
    term={"scope":a["purpose"],"assurance":"TRUSTED_PROCEDURAL_ONLY","status":"COMPLETE_PENDING_DISTINCT" if complete else "HOLD",
          "failure":failure,"counts":calls.counts,"calls":calls.items,"summary":summary,"optimizer_updates":0,"train_test":0}
    ev.finish(term)
    return term,roles

def worker(a,m,target):
    from TRIA_FCP01_INTEGRATION_V02 import Evidence
    from TRIA_FCP01_OFFLINE_V01 import read_manifest,equal
    from TRIA_FCP01_DUMMY_QUALIFICATION_ENTRY_V01 import q01_static_sources,q02_pure_arithmetic,dummy_anchor,expected_dummy_jacobian
    rt=runtime(a);model=load_kernel(a)
    # Reserve a bounded separate area for parent stdout/monitor/terminal.
    ev=Evidence(target/"assay",a["artifact_limit"]-(2<<20),a["terminal_reserve"])
    ev.seal("runtime.json",rt)
    if a["purpose"]==DUMMY:
        ev.seal("Q01.json",q01_static_sources(ROOT,m["active_source"]))
        from TRIA_FCP01_READINESS_FIXTURES_V02 import q02_certificate_boundaries,q06_terminal_controls,q07_arm_hold_control
        ev.seal("Q02.json",{"arithmetic":q02_pure_arithmetic(),"certificate":q02_certificate_boundaries()})
        ev.seal("Q06_synthetic_policy.json",q06_terminal_controls())
        ev.seal("Q07_synthetic_arm_hold.json",q07_arm_hold_control(a["solver_attestation"]))
        d=dummy_anchor();anchors={d["seed"]:d}
    else:
        from TRIA_FCP01_CUSTODY_V01 import load_frozen
        anchors,proof=load_frozen(a["icc_root"]);ev.seal("custody.json",proof)
    term,roles=assay(anchors,a,model,ev)
    # Separate qualification only: no scientific execute or historical data.
    if a["purpose"]==DUMMY:
        from TRIA_FCP01_INTEGRATION_V02 import minimal_package
        import numpy as np
        data=read_manifest(ev.root,filehash(ev.root/"manifest.json"))
        equal(data["terminal.json"],term,"dummy terminal replay")
        for role in ("N","O"):
            key=(role,d["seed"]);need(key in roles,"missing dummy role")
            need(np.array_equal(roles[key]["base"]["J"],expected_dummy_jacobian(minimal_package(d,role))),"dummy analytic derivative")
        # Offline reconstruction of all recorded calculations; no extra solver or model.
        from TRIA_FCP01_PRACTICAL_REPLAY_V01 import verify
        replay=verify(data,anchors,a)
        put(target/"qualification_checks.json",{"Q03":"DUMMY_JACOBIAN_MATCH","Q04":"DUMMY_LP_RECEIPTS_REPLAYED",
            "Q05":"PROCEDURAL_PACKAGE_ORDER_ONLY","Q07":replay,"Q06":"PENDING_SUPERVISOR_TERMINAL",
            "not_independent_acceptance":True})
    return term

def supervisor(a,m,name,digest,purpose,entry):
    """Existing PPB primitives, one bounded child. No OS isolation claim."""
    import ctypes as ct
    import TRIA_PPB_EXTERNAL_SUPERVISOR_V01 as P
    from TRIA_PPB_CODEC_V01 import safe
    from TRIA_FCP01_TERMINAL_POLICY_V01 import monitor_reason,terminal_status
    need(os.name=="nt","Windows route required")
    base=ROOT/"diagnostics";need(base.is_dir(),"diagnostics root missing")
    target=safe(base/("FCP01_A001_V01" if purpose==SCI else "FCP01_DUMMY_QUALIFICATION_V01"),ROOT)
    target.mkdir(exist_ok=False)
    put(target/"attempt.json",{"purpose":purpose,"admission_sha256":digest,"source_manifest_sha256":a["source_manifest_sha256"],
                            "assurance":"TRUSTED_PROCEDURAL_ONLY"})
    env=os.environ.copy()
    for k in ("PYTHONPATH","PYTHONHOME"):env.pop(k,None)
    env.update(THREAD_ENV);env["PYTHONDONTWRITEBYTECODE"]="1"
    job=None;child=None;assigned=False;reason=None;peak=0;parent_peak=0;code=None;active=None
    start=time.monotonic();samples=0;errors=[]
    try:
        job=P.create(None,None);P.checked(job,"job create")
        lim=P.Extended();lim.basic.flags=0x2000|0x8;lim.basic.active_limit=1
        P.checked(P.setinfo(job,9,ct.byref(lim),ct.sizeof(lim)),"job limits")
        read=P.info(job,9,P.Extended())
        need(read.basic.flags&lim.basic.flags==lim.basic.flags and read.basic.active_limit==1,"job limits readback")
        with (target/"stdout.txt").open("xb") as fo,(target/"stderr.txt").open("xb") as fe,(target/"monitor.jsonl").open("xb") as journal:
            child=subprocess.Popen([sys.executable,"-B","-s",str(entry),"--worker",name,digest,str(target)],
                cwd=str(ROOT),env=env,stdin=subprocess.DEVNULL,stdout=fo,stderr=fe,shell=False,close_fds=True)
            handle=P.H(int(child._handle));P.checked(P.assign(job,handle),"job assignment");assigned=True
            need(P.info(job,1,P.Accounting()).active==1,"active process")
            put(target/"gate.json",{"pid":child.pid,"parent":os.getpid(),"admission_sha256":digest})
            last=time.monotonic()
            while child.poll() is None:
                now=time.monotonic()
                reason=monitor_reason(now,last,start,peak,parent_peak,a["rss"],0)
                if reason is None:
                    try:peak=max(peak,P.peak(handle));parent_peak=max(parent_peak,P.peak(P.current()))
                    except OSError:
                        if child.poll() is None:raise
                        break
                    reason=monitor_reason(now,last,start,peak,parent_peak,a["rss"],
                        (target/"stdout.txt").stat().st_size+(target/"stderr.txt").stat().st_size)
                journal.write(wire({"elapsed_s":now-start,"child_peak_rss":peak,"parent_peak_rss":parent_peak,"reason":reason})+b"\n")
                journal.flush();os.fsync(journal.fileno());samples+=1;last=now
                if reason:P.checked(P.terminate(job,124),"bounded stop");break
                time.sleep(.05)
            code=child.wait(timeout=5)
            peak=max(peak,P.peak(handle));parent_peak=max(parent_peak,P.peak(P.current()))
            account=P.info(job,1,P.Accounting());active=int(account.active)
            need(active==0 and account.total==1,"physical terminal accounting")
    except BaseException as e:
        reason=reason or type(e).__name__+":"+str(e)[:500]
    finally:
        # Independent HOLD observations; none may suppress the terminal attempt.
        try:
            if child is not None and child.poll() is None:
                if assigned:P.checked(P.terminate(job,125),"cleanup")
                else:child.terminate()
                code=child.wait(timeout=5)
        except BaseException as e:errors.append("CLEANUP:"+type(e).__name__+":"+str(e)[:300])
        try:
            if assigned:active=int(P.info(job,1,P.Accounting()).active)
        except BaseException as e:
            active=None;errors.append("ACCOUNTING:"+type(e).__name__+":"+str(e)[:300])
        try:
            if job:P.checked(P.close(job),"job close")
        except BaseException as e:errors.append("CLOSE:"+type(e).__name__+":"+str(e)[:300])
    members={};total=0
    try:
        for p in target.rglob("*"):
            if p.is_file():members[p.relative_to(target).as_posix()]={"bytes":p.stat().st_size,"sha256":filehash(p)}
        total=sum(x["bytes"] for x in members.values())
    except BaseException as e:errors.append("INVENTORY:"+type(e).__name__+":"+str(e)[:300])
    elapsed=time.monotonic()-start
    status=terminal_status(reason,code,active,samples,peak,parent_peak,a["rss"],elapsed,total,
                           a["artifact_limit"],"assay/manifest.json" in members,errors)
    terminal={"status":status,"purpose":purpose,"reason":reason,"errors":errors,
        "exit_code":code,"active_after":active,"samples":samples,"peak_rss_child":peak,
        "peak_rss_parent":parent_peak,"elapsed_s":elapsed,"files":members,
        "sampled_assurance_only":True,"os_isolation_claim":False,"independent_acceptance":False}
    try:put(target/"supervisor_terminal.json",terminal)
    except BaseException as e:
        print(json.dumps({"status":"HOLD","scope":"SUPERVISOR_TERMINAL_WRITE_FAILURE",
             "reason":reason,"errors":errors+["TERMINAL_IO:"+type(e).__name__+":"+str(e)[:300]],
             "active_after":active,"exit_code":code,"samples":samples},sort_keys=True),file=sys.stderr,flush=True)
        return 1
    return 0 if status=="PENDING_DISTINCT" else 1

def main(purpose):
    need(len(sys.argv) in (4,5),"explicit admission arguments")
    mode,name,digest=sys.argv[1:4]
    need(mode in ("--supervise","--worker"),"mode")
    a,m=read_admission(name,digest,purpose)
    if mode=="--supervise":
        need(len(sys.argv)==4,"supervisor args")
        return supervisor(a,m,name,digest,purpose,Path(sys.argv[0]).resolve())
    need(len(sys.argv)==5,"worker args")
    target=Path(sys.argv[4]).resolve(strict=True)
    need(target==ROOT/"diagnostics"/("FCP01_A001_V01" if purpose==SCI else "FCP01_DUMMY_QUALIFICATION_V01"),"allocation")
    end=time.monotonic()+5
    while not (target/"gate.json").exists():
        need(time.monotonic()<end,"no supervisor release");time.sleep(.01)
    gate=json.loads((target/"gate.json").read_bytes())
    need(gate=={"pid":os.getpid(),"parent":os.getppid(),"admission_sha256":digest},"supervisor identity")
    term=worker(a,m,target)
    return 0 if term["status"]=="COMPLETE_PENDING_DISTINCT" else 1

if __name__=="__main__":
    raise SystemExit(main(SCI))
