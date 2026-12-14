"""PPB R03 bounded sequential route. Fixture and scientific namespaces disjoint.
Scientific mode requires a separate exact owner admission; this file is not authority.
Observed CPU/RSS/output limits are not hard whole-machine containment.
"""
import time
START=time.monotonic()
import os,sys,json,math,struct,shutil,subprocess,ast
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_EXTERNAL_SUPERVISOR_V01 as W
import TRIA_PPB_SCORER_V01 as S
ADMISSION=C.ROOT/"TRIA_PPB_EXECUTION_ADMISSION_V04.json"
DELTA=C.BASE/"A06_REASON_QUAL_V01"
PARENT_ROUTE_SHA="2e74f87e74dcffab457f6c5835dbb70151ff4e105b8a85bc9d29459dc5dd8b9e"
PARENT_INTEGRATION_SHA="9d157043d297775240a9cbddfcf3ea579e0a1c5f87823bf5acd7f58226b1268a"
FIX=C.BASE/"ROUTE_INTEGRATION_QUAL_V01"
EXT=C.BASE/"PPB_A001_EXTERNAL"
SUPERVISOR="TRIA_PPB_EXTERNAL_SUPERVISOR_V01.py"
WORKER="TRIA_PPB_WORKER_V04.py"
READER="TRIA_PPB_OFFLINE_READER_V02.py"
ROUTE="TRIA_PPB_ROUTE_V02.py"
NEW={SUPERVISOR:"52fab465100281a1c61d5002633c80cd53b78e12f275f85a098335e53da26cc1",WORKER:"52005aa8ba24a777241e7c1abd39b4859531cff1b35f97b21cdee47d9e387da9",READER:"60f28cb0015519bfe4a0a0d93f44a58358d7f37b0c7a279ca43ec60b0cfa4b24","TRIA_PPB_WORKER_V03.py":"aaf05d8648925b44b9aa1cd8b4592efa0aba64da8afa0398809a26c786e473ed","TRIA_PPB_OFFLINE_READER_V01.py":"941283096d49c4c340c719b43abba337fa80db317d9dc14f11ad12ac5f80ab94","TRIA_PPB_ROUTE_V01.py":PARENT_ROUTE_SHA,"TRIA_PPB_REASON_V01.py":"8f706aa44e5b4b8eb5caf47fdb876fdb1613625987dd05b0c72f283ca35ed972","TRIA_PPB_WORKER_V02.py":"c18c48780e8af1caba8bcc9203b5136e14e8053153b90645bd95badf3185c3d3"}
PARENT_RECEIPTS={"QUALIFICATION_V01/receipt.json":"144be6a8999b939a25cf03420b4844abd1c6950629d888a23731a70931b9975f","RESIDUAL_QUALIFICATION_V02/receipt.json":"740971056ba599d8308656adec865f96c90b9ab0b6f1dd5921239894efdeed40","EXTERNAL_SUPERVISOR_QUAL_V01/receipt.json":"c6e134610f4ceb1076203920629d3797a33bc84c01711633b2ebabf788667ede"}
CAPS={"cpu_s":600,"wall_s":900,"rss_bytes":2*2**30,"output_bytes":8*2**30,"compute_threads":1,"scientific_workers":1}
EXTERNAL_CAP=64*2**20
STAGES=("worker","reader","backup")
def req(v,m):C.need(v,m)
def load(p):return json.loads(p.read_bytes())
def pinned(p,h):
    req(C.digest(p)==h,"pin "+str(p));return p.read_bytes()
def pins():
    for name,h in PARENT_RECEIPTS.items():pinned(C.BASE/name,h)
    q=load(C.QUAL/"receipt.json");req(q["controls_pass"]==7,"parent controls")
    p={**q["source_pins"],**NEW,ROUTE:C.digest(Path(__file__).resolve())}
    for name,h in p.items():
        req(C.digest(C.ROOT/name)==h,"source "+name)
        if name.endswith(".py"):ast.parse((C.ROOT/name).read_text(encoding="utf-8"),filename=name)
    return p
def admission(h):
    raw=pinned(ADMISSION,h);a=json.loads(raw)
    req(a["execution_authorized"] is True and a["attempt_id"]=="PPB_A001" and a["prereg_sha256"]==C.PIN,"admission scope")
    req(a["source_pins"]==pins() and a["resource_caps"]==CAPS,"exact route source and caps")
    req(a["qualification_sha256"]==PARENT_RECEIPTS["QUALIFICATION_V01/receipt.json"],"qualification identity")
    req(a["resource_authority"]=="OWNER_ACCEPTED_OBSERVED_AGGREGATE_WITH_LIMITATIONS" and a["backup_authority"]=="OWNER_ACCEPTED_EXACT_TWO_COPY_CUSTODY","separate resource and custody authority")
    acceptance=a["distinct_acceptance"];req(isinstance(acceptance,dict) and acceptance["status"]=="ACCEPTED_EXACT_CANDIDATE" and acceptance["source_pins"]==a["source_pins"] and isinstance(acceptance["reviewer_receipt_sha256"],str) and len(acceptance["reviewer_receipt_sha256"])==64,"distinct acceptance")
    f=FIX/"receipt.json";req(a["integration_receipt_sha256"]==PARENT_INTEGRATION_SHA,"parent integration pin");pinned(f,PARENT_INTEGRATION_SHA);r=load(f)
    req(r["status"]=="PASS_SCOPED_ROUTE_INTEGRATION_FIXTURE" and all(a["source_pins"].get(k)==v for k,v in r["source_pins"].items()) and r["scientific_execution_authorized"] is False,"parent integration evidence")
    d=DELTA/"receipt.json";pinned(d,a["a06_receipt_sha256"]);dr=load(d)
    req(dr["status"]=="PASS_SCOPED_A06_REASON_ONLY" and dr["source_pins"]==a["source_pins"] and dr["parent_integration_sha256"]==PARENT_INTEGRATION_SHA and dr["scientific_execution_authorized"] is False,"targeted delta evidence")
    req(acceptance["integration_receipt_sha256"]==PARENT_INTEGRATION_SHA and acceptance["a06_receipt_sha256"]==a["a06_receipt_sha256"],"review evidence pins")
    return raw
def roots(mode):
    if mode=="fixture":return FIX/"primary",FIX/"backup",FIX/"external"
    req(mode=="science","mode");return C.ATTEMPT,C.BACKUP,EXT
def wait_gate(mode,stage,h):
    req(stage in STAGES,"stage");_,_,ext=roots(mode)
    gate=ext/(stage+".gate.json")
    deadline=time.monotonic()+15.
    while not gate.exists():
        req(time.monotonic()<deadline,"route gate timeout");time.sleep(.02)
    req(load(C.safe(gate,ext))=={"pid":os.getpid(),"parent":os.getppid(),"mode":mode,"stage":stage,"admission_sha256":h},"route gate identity")
def require_stage(stage):
    req(len(sys.argv)==5 and sys.argv[1:4]==["--child","science",stage],"route-only scientific stage")
    h=sys.argv[4];wait_gate("science",stage,h)
    return admission(h)
def size(root):
    if not root.exists():return 0
    total=0
    for p in root.rglob("*"):
        C.safe(p,root)
        if p.is_file():total+=p.stat().st_size
    return total
def output_guard(mode):
    primary,backup,ext=roots(mode);p,b,e=map(size,(primary,backup,ext))
    req(p<=C.COPY_CAP and b<=C.COPY_CAP and e<=EXTERNAL_CAP and p+b+e<=C.CAP,"retained output cap")
    return {"primary":p,"backup":b,"external":e,"total":p+b+e}
def observed_guard(mode,prior,child_cpu=0.,child_peak=0):
    wall=time.monotonic()-START
    cpu=W.total(W.cpu(W.current()))+sum(W.total(x["lifetime_cpu"]) for x in prior)+child_cpu
    rss=W.peak(W.current())+max([child_peak]+[x["peak_rss_bytes"] for x in prior])
    capcpu=600 if mode=="science" else 100;capwall=900 if mode=="science" else 180
    req(cpu<=capcpu and wall<=capwall and rss<=CAPS["rss_bytes"],"aggregate observed resource cap")
    return {"cpu_s":cpu,"wall_s":wall,"conservative_peak_rss_bytes":rss}
def run_stage(mode,stage,h,prior):
    _,_,ext=roots(mode);job=W.create(None,None);W.checked(job,"CreateJobObject")
    p=None;assigned=False;start=time.monotonic();observed_peak=0;reason=None
    out=ext/(stage+".stdout");err=ext/(stage+".stderr")
    try:
        limits=W.Extended();limits.basic.flags=0x2000|0x8|0x200;limits.basic.active_limit=1;limits.job_memory=1536*2**20
        W.checked(W.setinfo(job,9,W.ct.byref(limits),W.ct.sizeof(limits)),"job limits")
        actual=W.info(job,9,W.Extended())
        req(actual.basic.flags&limits.basic.flags==limits.basic.flags and actual.basic.active_limit==1 and actual.job_memory==limits.job_memory,"job limits readback")
        with out.open("xb") as fo,err.open("xb") as fe:
            p=subprocess.Popen([sys.executable,"-B",str(Path(__file__).resolve()),"--child",mode,stage,h],cwd=str(C.ROOT),stdin=subprocess.DEVNULL,stdout=fo,stderr=fe,shell=False,close_fds=True)
            handle=W.H(int(p._handle));W.checked(W.assign(job,handle),"assign owned child");assigned=True
            req(W.info(job,1,W.Accounting()).active==1,"one active child")
            C.put(ext/(stage+".gate.json"),C.js({"pid":p.pid,"parent":os.getpid(),"mode":mode,"stage":stage,"admission_sha256":h}))
            next_disk=0.
            while p.poll() is None:
                try:
                    observed_peak=max(observed_peak,W.peak(handle));cc=W.total(W.cpu(handle))
                    observed_guard(mode,prior,cc,observed_peak)
                    if time.monotonic()>=next_disk:
                        output_guard(mode);next_disk=time.monotonic()+.5
                    req(out.stat().st_size+err.stat().st_size<=2*2**20,"stage log cap")
                except (OSError,ValueError) as ex:
                    if p.poll() is not None:break
                    reason=str(ex);W.checked(W.terminate(job,124),"stop owned stage");break
                time.sleep(.02)
            code=p.wait(timeout=5);lifetime=W.cpu(handle);final_peak=W.peak(handle);observed_peak=max(observed_peak,final_peak)
        ac=W.info(job,1,W.Accounting());after=W.info(job,9,W.Extended())
        req(ac.total==1 and ac.active==0,"terminal child inventory")
        result={"stage":stage,"pid":p.pid,"exit_code":code,"stop_reason":reason,"lifetime_cpu":lifetime,"job_cpu":{"user_s":ac.user/1e7,"kernel_s":ac.kernel/1e7},"peak_rss_bytes":observed_peak,"terminal_peak_rss_bytes":final_peak,"job_peak_commit_bytes":int(after.peak_job_memory),"active_after_exit":int(ac.active),"wall_s":time.monotonic()-start,"stdout_sha256":C.digest(out),"stderr_sha256":C.digest(err)}
        C.put(ext/(stage+".result.json"),C.js(result))
        req(code==0 and reason is None and err.stat().st_size==0,"stage failed "+stage)
        req(abs(W.total(lifetime)-(ac.user+ac.kernel)/1e7)<.1,"CPU witness consistency")
        observed_guard(mode,prior,W.total(lifetime),observed_peak);output_guard(mode)
        return result
    finally:
        if p is not None and p.poll() is None:
            if assigned:W.checked(W.terminate(job,127),"terminate owned job")
            else:p.terminate()
            p.wait(timeout=5)
        W.checked(W.close(job),"close job")
def verify_two_copies(primary,backup):
    req(C.verify(primary)==C.verify(backup),"copy inventory")
    req(C.digest(primary/"manifest.json")==C.digest(backup/"manifest.json"),"primary/backup manifest")
    for name in ("decision","reader"):
        req(C.verify(primary/name)==C.verify(backup/name),"stage copy inventory")
        req(C.digest(primary/name/"manifest.json")==C.digest(backup/name/"manifest.json"),"stage manifest")
    req(C.digest(primary/"decision/terminal.json")==C.digest(backup/"decision/terminal.json"),"terminal copy")
def backup_stage(mode):
    primary,backup,ext=roots(mode)
    d=primary/"decision";r=primary/"reader";C.verify(d);C.verify(r)
    term=load(d/"terminal.json");reader=load(r/"receipt.json")
    req(term["manifest_sha256"]==C.digest(d/"manifest.json") and reader["decision_manifest_sha256"]==term["manifest_sha256"] and reader["primary_match"] is True,"stage custody linkage")
    req(not (primary/"manifest.json").exists() and not backup.exists(),"exclusive final copy")
    output_guard(mode)
    rows=C.inventory(primary)
    req(sum(x["bytes"] for x in rows)+len(C.js(rows))<=C.COPY_CAP,"final primary cap")
    C.put(primary/"manifest.json",C.js(rows));C.verify(primary)
    C.backup(primary,backup,backup.parent);verify_two_copies(primary,backup);output_guard(mode)
    receipt={"status":"EXACT_TWO_COPY_CUSTODY","primary_manifest_sha256":C.digest(primary/"manifest.json"),"backup_manifest_sha256":C.digest(backup/"manifest.json"),"decision_manifest_sha256":term["manifest_sha256"],"reader_manifest_sha256":C.digest(r/"manifest.json"),"files":len(rows)}
    C.put(ext/"custody.json",C.js(receipt))
    print(json.dumps(receipt),flush=True)
def fake_worker(primary):
    # Two complete synthetic ineligible prefixes, no tensor runtime and no model.
    # Exercises decision sealing, index/transition/decomposition readback and custody.
    C.newroot(primary);w=C.Writer(primary/"decision");roster=C.roster("TRAIN")
    w.json("roster_train.json",roster);index=[];cases={}
    head={"w":[[0.]*112,[1.]+[0.]*111],"b":[0.,0.]}
    def panel():
        rows=[]
        for r in roster:
            h=[-.1*(2*r["y"]-1)]+[0.]*111
            rows.append({"id":r["id"],"y":r["y"],"z":[0.,h[0]],"h":h,"route":[[[0,0] for _ in range(6)] for _ in range(8)]})
        return {"rows":rows,"head":head,"training":False,"weight_binding":"UNBOUND_LOW_LEVEL_FRESH_INITIAL_STATE_PER_ROW"}
    pp=panel()
    for seed in (1729,203):
        seq=[]
        for t in range(33):
            tag=f"{seed}/prefix/W{t:02d}";m=C.pack({"weight":("<f4",[1],struct.pack("<f",t/32))});o=C.pack({},{"present":{},"groups":[]});g=C.pack({"rng":("|u1",[1],bytes([t]))})
            rec={"id":tag,"kind":"prefix","panel":tag+"/train.json"}
            for k,v in zip(("model","optimizer","rng"),(m,o,g)):
                rec[k]=tag+"/"+k+".bin";rec[k+"_sha256"]=w.put(rec[k],v)
            w.json(rec["panel"],pp);w.json(tag+"/state.json",rec)
            if t:w.json(tag+"/decomposition.json",[S.decompose(x,x,head,head) for x in pp["rows"]])
            seq.append(rec);index.append(rec)
        cases[str(seed)]={"prefix":seq,"fork":None}
    counts=dict.fromkeys(C.Counts.caps,0);counts.update({"states":66,"updates":64,"adamw":64,"loss":512,"train":528})
    w.json("committed_index.json",index);w.json("cases.json",cases);w.json("counts.json",counts)
    primary_result={"pairs":{},"verdict":"UNRESOLVED","eligible":0};w.json("primary.json",primary_result)
    mh=w.seal();w.json("terminal.json",{"status":"FIXTURE_DECISION_COMPLETE","manifest_sha256":mh,"candidate":"UNRESOLVED","counts":counts})
    print(json.dumps({"fixture":"worker","manifest_sha256":mh}),flush=True)
def fake_reader(primary):
    from TRIA_PPB_OFFLINE_READER_V01 import audit
    import numpy as np
    d=primary/"decision";index,cases,p,mh=audit(d,np)
    req(len(index)==66 and p["verdict"]=="UNRESOLVED","fixture result")
    w=C.Writer(primary/"reader");w.json("primary_recomputed.json",p);w.json("receipt.json",{"decision_manifest_sha256":mh,"primary_match":True,"probe_rows":0,"status":"FIXTURE_READER_COMPLETE","model_constructed":False})
    w.seal();print(json.dumps({"fixture":"reader","decision_manifest_sha256":mh}),flush=True)
def child(mode,stage,h):
    wait_gate(mode,stage,h)
    primary,_,_=roots(mode)
    if mode=="fixture":
        req(h=="NO_MODEL_FIXTURE" and not ADMISSION.exists() and not C.ATTEMPT.exists() and not C.BACKUP.exists(),"fixture isolation")
        if stage=="worker":fake_worker(primary)
        elif stage=="reader":fake_reader(primary)
        else:backup_stage(mode)
    else:
        require_stage(stage)
        if stage=="worker":
            from TRIA_PPB_WORKER_V04 import main
            main()
        elif stage=="reader":
            from TRIA_PPB_OFFLINE_READER_V02 import main
            main()
        else:backup_stage(mode)
def main(mode,h):
    req(os.name=="nt","Windows route only");p=pins();primary,backup,ext=roots(mode)
    req(not primary.exists() and not backup.exists() and not ext.exists(),"exclusive route")
    if mode=="fixture":
        req(h=="NO_MODEL_FIXTURE" and not ADMISSION.exists() and not C.ATTEMPT.exists() and not C.BACKUP.exists(),"fixture isolation")
        C.newroot(FIX)
    else:
        admission(h);req(shutil.disk_usage(C.ROOT).free>=12*2**30 and shutil.disk_usage(C.BACKUP.parent).free>=12*2**30,"disk reserve")
        req(os.path.splitdrive(str(C.ROOT))[0].lower()==os.path.splitdrive(str(C.BACKUP))[0].lower(),"same-volume custody")
    C.newroot(ext);results=[]
    try:
        for stage in STAGES:results.append(run_stage(mode,stage,h,results))
        verify_two_copies(primary,backup)
        receipt={"status":"PASS_SCOPED_ROUTE_INTEGRATION_FIXTURE" if mode=="fixture" else "ROUTE_COMPLETE_PENDING_EXTERNAL_ACCEPTANCE","source_pins":p,"stages":results,"distinct_stage_pids":len({x["pid"] for x in results})==3,"custody":load(ext/"custody.json"),"resource":observed_guard(mode,results),"output":output_guard(mode),"scientific_execution_authorized":mode=="science","model_constructed":mode=="science","measurement_scope":"Observed application supervisor and sequential child lifetime CPU/RSS; no hard aggregate CPU/RSS or filesystem confinement; outer Native terminal required","hard_containment_claim":False}
        req(receipt["distinct_stage_pids"],"distinct process identity")
        if mode=="fixture":receipt.update({"scientific_updates":0,"actual_probe_execution":False,"fixture_primary":"UNRESOLVED_SYNTHETIC_ONLY"})
        target=FIX/"receipt.json" if mode=="fixture" else ext/"receipt.json"
        C.put(target,C.js(receipt));output_guard(mode)
        print(json.dumps({"status":receipt["status"],"receipt_sha256":C.digest(target),"stages":[x["stage"] for x in results],"custody":receipt["custody"]}),flush=True)
    except Exception as e:
        C.put(ext/"HOLD.json",C.js({"status":"HOLD","error":str(e),"completed_stages":results}));raise
if __name__=="__main__":
    if sys.argv[1:]==["--qualify"]:raise ValueError("parent route qualification preserved; use targeted A06 fixture only")
    elif len(sys.argv)==3 and sys.argv[1]=="--execute":main("science",sys.argv[2])
    elif len(sys.argv)==5 and sys.argv[1]=="--child":child(*sys.argv[2:])
    else:raise ValueError("exact route mode required")
