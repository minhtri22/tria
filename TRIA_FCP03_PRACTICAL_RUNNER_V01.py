"""FCP03 V02 one-shot host. Adapted only from FCP01 practical runner V03.
No science by import. Requires future exact Owner grant and Native admission.
Trusted procedural separation; sampled resource assurance, no hard OS isolation.
"""
import os, sys, time, json, subprocess, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PURPOSE = "FCP03_SCIENTIFIC_ONE_SHOT"
PREREG = "a318316c5f60e2f5fa7cacdf5254e36f76a54c69bb50f59e33bc3eff282592bd"
REVIEW = "d906f24a37180f830c4cc8ee85c3a4272f6a61324991ac31fc45dfa1226f58e1"
DESIGN_PATH = "TRIA_FCP03_MULTI_STEP_FUNCTIONAL_PRESERVATION_SCIENTIFIC_QUESTION_AND_MINIMAL_DESIGN_V02_VI.md"
REVIEW_PATH = "TRIA_FCP03_DISTINCT_FOCUSED_SCIENTIFIC_DESIGN_REVIEW_V01.json"
MANIFEST = "TRIA_FCP03_MINIMAL_SOURCE_MANIFEST_V01.json"
ADMISSION = "TRIA_FCP03_SCIENTIFIC_EXECUTION_ADMISSION_V01.json"
OWNER = "TRIA_FCP03_OWNER_SCIENTIFIC_EXECUTION_GRANT_V01.json"
KERNEL = "78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"
OUTER_RESERVE = 2 << 20
THREAD_ENV = {k:"1" for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","BLIS_NUM_THREADS")}
LIMITS = {"base": 16384, "k2": 16384, "k1": 16384, "lp": 64}
SOURCE_NAMES = set(["TRIA_FCP02_SELECTOR_V01.py","TRIA_FCP02_ASSAY_V01.py","TRIA_FCP01_CORE_V01.py","TRIA_FCP01_SCORER_V01.py","TRIA_FCP01_CONTROL_V01.py","TRIA_FCP01_CUSTODY_V01.py","TRIA_FCP01_ROLE_V02.py","TRIA_FCP01_INTEGRATION_V02.py","TRIA_FCP01_OFFLINE_V01.py","TRIA_FCP01_PRACTICAL_RUNNER_V03.py","TRIA_PPB_CODEC_V01.py","TRIA_PPB_EXTERNAL_SUPERVISOR_V01.py","TRIA_FCP03_ASSAY_V01.py","TRIA_FCP03_PRACTICAL_RUNNER_V01.py"])
EXACT_SCOPE = {
    "purpose": PURPOSE, "prereg_sha256": PREREG, "reviewer_sha256": REVIEW,
    "route": "ORDINARY_NATIVE_CORE", "architecture": "B306",
    "anchors": ["S227/W500", "S349/W500"], "scales": ["1"], "arms": ["LP_FIXED_FULL", "DIRECT_GRADIENT_FULL"], "horizon": 16,
    "limits": LIMITS, "max_batches": 192, "max_logical_rows": 49152, "cwd": ".",
    "seconds": 900, "active_seconds": 870,
    "rss": 1 << 30, "artifact_limit": 1 << 30, "terminal_reserve": 32 << 20,
    "blas_threads": 1, "solver_threads": 1, "invocations": 1, "retry": 0,
    "frozen_checkpoint": 41, "train_test": False, "optimizer": False,
    "qualification_authorized": False,
    "assurance": "TRUSTED_PROCEDURAL_ONLY",
    "operation_id": "fcp03-v02-scientific-one-shot",
}
def need(ok,why):
    if not ok: raise RuntimeError(why)
def h(raw): return hashlib.sha256(raw).hexdigest()
def filehash(p):
    with Path(p).open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def wire(obj): return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def put(p,obj):
    raw=wire(obj)
    with p.open("xb") as f:
        need(f.write(raw)==len(raw),"short write")
        f.flush();os.fsync(f.fileno())
    need(p.read_bytes()==raw,"durable readback")
    return h(raw)

def pin_receipt(pin, expected=None):
    name = pin["path"]
    need(Path(name).name == name and (expected is None or name == expected), "receipt path")
    raw = (ROOT/name).read_bytes()
    need(h(raw) == pin["sha256"], "receipt pin " + name)
    return json.loads(raw)

def read_admission(name, digest):
    # Proposal is not executable. Local hash custody is not a Native grant.
    need(name == ADMISSION, "EXECUTION_LOCKED: exact future admission required")
    raw = (ROOT/name).read_bytes()
    need(h(raw) == digest, "admission pin")
    a = json.loads(raw)
    need(a.get("schema") == "FCP03_SCIENTIFIC_EXECUTION_ADMISSION_V01"
         and a.get("authorized") is True and a.get("scientific_execution_authorized") is True
         and all(a.get(k) == v for k,v in EXACT_SCOPE.items()), "EXECUTION_LOCKED: scope")
    need(filehash(ROOT/DESIGN_PATH) == PREREG and filehash(ROOT/REVIEW_PATH) == REVIEW, "design/review pins")
    mraw = (ROOT/MANIFEST).read_bytes()
    need(h(mraw) == a["source_manifest_sha256"], "source manifest pin")
    m = json.loads(mraw)
    need(m["prereg_sha256"] == PREREG and m["reviewer_sha256"] == REVIEW
         and m["implementation_complete"] is True and m["frozen_checkpoint"] == 41
         and m["kernel_sha256"] == a["kernel_sha256"] == KERNEL
         and set(m["active_source"]) == SOURCE_NAMES, "source inventory")
    for path, expected in m["active_source"].items():
        need(Path(path).name == path and filehash(ROOT/path) == expected, "source pin " + path)
        compile((ROOT/path).read_bytes(), path, "exec")
    owner = pin_receipt(a["owner_receipt"], OWNER)
    need(owner.get("schema") == "FCP03_OWNER_SCIENTIFIC_EXECUTION_GRANT_V01"
         and owner.get("scientific_execution_authorized") is True
         and owner.get("source_manifest_sha256") == a["source_manifest_sha256"]
         and owner.get("runtime_sha256") == a["runtime_sha256"]
         and all(owner.get(k) == v for k,v in EXACT_SCOPE.items()), "Owner exact grant scope")
    pin_receipt(a["solver_runtime_review"])
    need(a["runtime_sha256"] == m["runtime_sha256"]
         == h(wire({"runtime": a["runtime"], "solver_attestation": a["solver_attestation"]})), "runtime pin")
    need(Path.cwd().resolve() == ROOT and Path(sys.executable).resolve() == Path(a["runtime"]["python_exe"]).resolve()
         and filehash(sys.executable) == a["runtime"]["python_sha256"], "working directory/interpreter pin")
    need(a["solver_runtime_review"] == m["solver_runtime_review"], "solver review pin")
    need(Path(a["icc_root"]).resolve() == Path(r"D:\WORK\RESEARCH\ICC").resolve()
         and Path(a["kernel_path"]).resolve() == Path(a["icc_root"],"lc01/model.py").resolve()
         and filehash(a["kernel_path"]) == m["kernel_sha256"], "frozen B306 path/pin")
    return a, m

def monitor_reason(now,last,start,peak,parent_peak,rss,output):
    if now-last>0.5: return "MONITOR_STALE"
    if now-start>=870: return "WORKER_DEADLINE"
    if max(peak,parent_peak)>rss: return "RSS_LIMIT"
    if output>65536: return "OUTPUT_LIMIT"
    return None

def terminal_status(reason,code,active,samples,peak,parent_peak,rss,elapsed,total,limit,manifest,errors):
    return "PENDING_DISTINCT" if (not errors and reason is None and code==0 and active==0
        and samples>0 and 0<peak<=rss and 0<parent_peak<=rss and elapsed<=900
        and total<=limit and manifest) else "HOLD"

def worker(a, target, deadline):
    from TRIA_FCP01_PRACTICAL_RUNNER_V03 import runtime
    need(time.monotonic() < deadline, "worker deadline")
    rt = runtime(a)
    from TRIA_FCP01_INTEGRATION_V02 import Evidence
    from TRIA_FCP03_ASSAY_V01 import run_assay
    # Execute the bytes verified here rather than letting the loader consult a cached kernel.
    from types import ModuleType
    path = Path(a["kernel_path"])
    raw = path.read_bytes()
    need(h(raw) == KERNEL, "kernel byte pin")
    model = ModuleType("fcp03_exact_b306")
    model.__file__ = str(path)
    exec(compile(raw, str(path), "exec"), model.__dict__)
    ev = Evidence(target/"assay", a["artifact_limit"]-OUTER_RESERVE, a["terminal_reserve"])
    ev.seal("runtime.json", rt)
    return run_assay(model, a["icc_root"], ev, deadline, a["solver_attestation"])

def supervisor(a,m,name,digest,purpose,entry):
    """Existing PPB primitives, one bounded child. No OS isolation claim."""
    import ctypes as ct
    import TRIA_PPB_EXTERNAL_SUPERVISOR_V01 as P
    from TRIA_PPB_CODEC_V01 import safe
    # FCP03 deadline policy below; reuse the PPB process primitives unchanged.
    need(os.name=="nt","Windows route required")
    base=ROOT/"diagnostics";need(base.is_dir(),"diagnostics root missing")
    target=safe(base/"FCP03_A001_V01",ROOT)
    start=time.monotonic()
    import shutil
    need(shutil.disk_usage(ROOT).free >= a["artifact_limit"], "artifact disk capacity")
    target.mkdir(exist_ok=False)
    env=os.environ.copy()
    for k in ("PYTHONPATH","PYTHONHOME"):env.pop(k,None)
    env.update(THREAD_ENV);env["PYTHONDONTWRITEBYTECODE"]="1"
    job=None;child=None;assigned=False;reason=None;peak=0;parent_peak=0;code=None;active=None
    samples=0;errors=[];last=None
    try:
        put(target/"attempt.json",{"purpose":purpose,"admission_sha256":digest,
            "source_manifest_sha256":a["source_manifest_sha256"],"assurance":"TRUSTED_PROCEDURAL_ONLY"})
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
            put(target/"gate.pending",{"pid":child.pid,"parent":os.getpid(),"admission_sha256":digest,
                                      "deadline":start+a["active_seconds"]})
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
                if samples==1:
                    (target/"gate.pending").rename(target/"gate.json")
                time.sleep(.05)
            code=child.wait(timeout=5)
            peak=max(peak,P.peak(handle));parent_peak=max(parent_peak,P.peak(P.current()))
            reason=reason or monitor_reason(time.monotonic(),last,start,peak,parent_peak,a["rss"],
                (target/"stdout.txt").stat().st_size+(target/"stderr.txt").stat().st_size)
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
    verified=False
    try:
        manifest=json.loads((target/"assay"/"manifest.json").read_bytes())
        need(manifest == {k.removeprefix("assay/"): v for k,v in members.items()
                         if k.startswith("assay/") and k != "assay/manifest.json"}, "assay manifest inventory")
        term=json.loads((target/"assay"/"terminal.json").read_bytes())
        verified=(term["status"]=="COMPLETE_PENDING_DISTINCT" and term["failure"] is None
                  and term["summary"]["primary"] in ("PASS_SCOPED","FAIL_SCOPED","UNRESOLVED")
                  and term["logical_rows"]<=a["max_logical_rows"] and term["model_batches"]<=a["max_batches"]
                  and term["counts"]["lp"]<=a["limits"]["lp"])
    except (OSError, ValueError, RuntimeError, KeyError) as e:
        errors.append("ASSAY_TERMINAL:"+type(e).__name__+":"+str(e)[:300])
    elapsed=time.monotonic()-start
    status=terminal_status(reason,code,active,samples,peak,parent_peak,a["rss"],elapsed,total,
                           a["artifact_limit"],verified,errors)
    terminal={"status":status,"purpose":purpose,"reason":reason,"errors":errors,
        "exit_code":code,"active_after":active,"samples":samples,"peak_rss_child":peak,
        "peak_rss_parent":parent_peak,"elapsed_s":elapsed,"files":members,
        "sampled_assurance_only":True,"os_isolation_claim":False,"independent_acceptance":False}
    try:
        need(total+len(wire(terminal))<=a["artifact_limit"],"supervisor terminal reserve")
        put(target/"supervisor_terminal.json",terminal)
    except BaseException as e:
        print(json.dumps({"status":"HOLD","scope":"SUPERVISOR_TERMINAL_WRITE_FAILURE",
             "reason":reason,"errors":errors+["TERMINAL_IO:"+type(e).__name__+":"+str(e)[:300]],
             "active_after":active,"exit_code":code,"samples":samples},sort_keys=True),file=sys.stderr,flush=True)
        return 1
    return 0 if status=="PENDING_DISTINCT" else 1

def main():
    need(len(sys.argv) in (4,5), "explicit admission arguments")
    mode,name,digest=sys.argv[1:4]
    need(mode in ("--supervise","--worker"), "mode")
    a,m=read_admission(name,digest)
    if mode=="--supervise":
        need(len(sys.argv)==4,"supervisor args")
        return supervisor(a,m,name,digest,PURPOSE,Path(sys.argv[0]).resolve())
    need(len(sys.argv)==5,"worker args")
    target=Path(sys.argv[4]).resolve(strict=True)
    need(target==ROOT/"diagnostics"/"FCP03_A001_V01","allocation")
    end=time.monotonic()+5
    while not (target/"gate.json").exists():
        need(time.monotonic()<end,"no supervisor release")
        time.sleep(.01)
    gate=json.loads((target/"gate.json").read_bytes())
    need(set(gate)=={"pid","parent","admission_sha256","deadline"}
         and gate["pid"]==os.getpid() and gate["parent"]==os.getppid()
         and gate["admission_sha256"]==digest
         and type(gate["deadline"]) is float and 0<gate["deadline"]-time.monotonic()<=870,
         "supervisor identity and deadline")
    term=worker(a,target,gate["deadline"])
    return 0 if term["status"]=="COMPLETE_PENDING_DISTINCT" else 1

if __name__=="__main__":
    raise SystemExit(main())
