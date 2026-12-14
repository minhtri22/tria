"""FCP01 I06/I07 integration candidate, no automatic execution.
All actual host/monitor/authority bindings must be separately qualified.
No new scientific method; immutable CORE/CUSTODY/SCORER V01 reused.
"""
import os
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from TRIA_FCP01_CORE_V01 import require,sha,margin,unpair,caps,displacement,candidate,normalize,qpair
from TRIA_FCP01_CUSTODY_V01 import load_frozen,KERNEL,PREREG
from TRIA_FCP01_CONTROL_V01 import canonical,SCHEDULE,SEEDS
from TRIA_FCP01_ROLE_V02 import identity,validate_package,base_view
from TRIA_FCP01_SCORER_V01 import panel_for_slot,score_from_panel
from TRIA_FCP01_OFFLINE_V01 import verify_lp,equal,read_manifest

LIMITS={"base":1024,"candidate":7168,"lp":8,"total_rows":8192,
        "elapsed_seconds":180,"rss_per_process":1073741824,"blas_threads":1,"solver_threads":1}
ROLE_ORDER=tuple((a,s) for a in ("N","O") for s in SEEDS)
SLOTS=tuple(f"{s}_{a}_{x.replace('/','-')}" for s,a,x in SCHEDULE)
VALID={"ROBUST_WITNESS","NO_ROBUST_WITNESS_CANDIDATE","NUMERICAL_UNRESOLVED",
       "SENSITIVITY_UNRESOLVED","ZERO_DISPLACEMENT"}
ROLE_KEYS={"base","primary_lp_input","primary_lp_output","primary_certificate",
           "secondary_lp_input","secondary_lp_output","secondary_certificate","direction","slot_1","slot_1-2"}

def digest(x):return sha(canonical(x))

def pin(x):return isinstance(x,str) and len(x)==64 and all(c in "0123456789abcdef" for c in x)

def admission_binding(a):
    require(a["purpose"]=="FCP01_SCIENTIFIC_ONE_SHOT" and a["scientific_execution_authorized"] is True
            and type(a["attempts"]) is int and a["attempts"]==1 and a["prereg_sha256"]==PREREG
            and a["limits"]==LIMITS,"EXECUTION_LOCKED")
    for k in ("source_manifest_sha256","runtime_sha256","qualification_sha256","distinct_acceptance_sha256",
              "owner_receipt_sha256","role_host_sha256"):
        require(pin(a[k]),"admission pin "+k)
    require(type(a["artifact_limit"]) is int and type(a["terminal_reserve"]) is int
            and a["artifact_limit"]>a["terminal_reserve"]>=65536,"artifact reserve")
    require(isinstance(a["attempt_id"],str) and bool(a["attempt_id"]),"attempt identity")
    return {"admission_sha256":digest(a),"source_manifest_sha256":a["source_manifest_sha256"],
            "runtime_sha256":a["runtime_sha256"],"role_host_sha256":a["role_host_sha256"],
            "attempt_id":a["attempt_id"]}

class Evidence:
    def __init__(self,root,limit,reserve):
        self.root=Path(root);self.root.mkdir(parents=False,exist_ok=False)
        self.limit=limit;self.reserve=reserve;self.used=0;self.members={}
    def seal(self,name,obj,closing=False):
        require(name and all(c.isalnum() or c in "_-." for c in name) and name not in (".","..")
                and name not in self.members,"artifact name")
        require(closing or name not in ("terminal.json","manifest.json"),"terminal namespace")
        raw=canonical(obj)
        require(self.used+len(raw)+(0 if closing else self.reserve)<=self.limit,"artifact ceiling")
        with (self.root/name).open("xb") as f:
            require(f.write(raw)==len(raw),"short write");f.flush();os.fsync(f.fileno())
        require((self.root/name).read_bytes()==raw,"artifact readback")
        self.used+=len(raw);self.members[name]={"bytes":len(raw),"sha256":sha(raw)}
    def finish(self,terminal):
        raw=canonical(terminal);pred=dict(self.members)
        pred["terminal.json"]={"bytes":len(raw),"sha256":sha(raw)}
        require(len(raw)+len(canonical(pred))<=self.reserve,"terminal reserve exhausted")
        self.seal("terminal.json",terminal,True);manifest=dict(self.members)
        self.seal("manifest.json",manifest,True)
        return self.members["manifest.json"]

def minimal_package(anchor,role):
    sl=slice(256,512) if role=="N" else slice(0,256)
    y=anchor["y"][sl].copy();p=anchor["baseline"][sl]
    obj={"seed":anchor["seed"],"anchor":anchor["anchor"],"X":anchor["X"][sl].copy(),"y":y,
         "baseline_margin":margin(p,y).copy(),"routes":p[:,2:].copy(),
         "u":anchor["u"],"l":anchor["l"],"rows":list(range(sl.start,sl.stop))}
    validate_package(role,obj)
    return obj

def slot_key(seed,arm,scale):return f"{seed}_{arm}_{scale.replace('/','-')}"

def rebuild(anchor,arm,scale,direction=None):
    u,l=caps(anchor["anchor"],anchor["successor"])
    require((u,l)==(unpair(anchor["u"]),unpair(anchor["l"])),"anchor caps")
    r,beta=(displacement(anchor["anchor"],anchor["successor"]),F(1)) if arm=="H" else direction
    obj=candidate(anchor["anchor"],r,beta,F(scale),u,l);obj["slot_id"]=slot_key(anchor["seed"],arm,scale)
    return obj

def phase(art,name):
    return {"input":art[name+"_lp_input"],"output":art[name+"_lp_output"],"certificate":art[name+"_certificate"]}

def check_role_math(anchor,role,p,art,shared,a,offline=False):
    require(set(art)==ROLE_KEYS,"role artifacts")
    base=base_view(role,p,art["base"])
    require(np.max(np.abs(margin(base["observed"],p["y"])-p["baseline_margin"]))<=1e-9
            and np.max(np.abs(base["observed"][:,2:]-p["routes"]))<=1e-9,"base comparison")
    require(base["near_kinks"]==int(np.count_nonzero(abs(base["pre"])<=1e-9)),"kink count")
    k1=None if role=="N" else base
    k2=base if role=="N" else base_view("N",minimal_package(anchor,"N"),shared)
    for n in ("primary","secondary"):
        out=art[n+"_lp_output"]
        require(out["status"]==0 and out["success"] is True and art[n+"_certificate"]["verdict"]=="PASS"
                and out["solver_identity"]==a["solver_attestation"]
                and all(w in a["solver_attestation"]["permitted_warnings"] for w in out["warnings"]),"solver receipt")
    u,l=unpair(anchor["u"]),unpair(anchor["l"])
    v=art["secondary_lp_output"]["x"][:306]
    r,beta=verify_lp(k2,k1,u,l,phase(art,"primary"),phase(art,"secondary")) if offline else normalize(v,u,l)
    equal({"v":v,"r":[qpair(x) for x in r],"beta":qpair(beta)},art["direction"],"direction")
    for scale in ("1","1/2"):
        equal(rebuild(anchor,role,scale,(r,beta)),art["slot_"+scale.replace("/","-")],"slot intent")
    return (r,beta),base

def call_key(kind,role,seed,slot=None,phase=None):return (kind,role,seed,slot,phase)

def construction_calls():
    return [k for a,s in ROLE_ORDER for k in (call_key("base",a,s),call_key("lp",a,s,phase=1),call_key("lp",a,s,phase=2))]

def check_calls(events,expected,complete=False):
    require(isinstance(events,list) and len(events)<=len(expected),"call count")
    counts={"base":0,"lp":0,"candidate":0};ids=set();previous=0
    for i,e in enumerate(events):
        require(call_key(e["kind"],e["role"],e["seed"],e["slot"],e["phase"])==expected[i] and e["seq"]==i+1,"call order")
        require(isinstance(e["permit_id"],str) and e["permit_id"] and e["permit_id"] not in ids,"duplicate permit")
        ids.add(e["permit_id"]);n={"base":256,"candidate":512,"lp":1}[e["kind"]]
        require(type(e["n"]) is int and e["n"]==n,"call charge")
        counts[e["kind"]]+=n
        require(counts[e["kind"]]<=LIMITS[e["kind"]] and counts["base"]+counts["candidate"]<=8192,"global quota")
        require(e["state"] in ("COMPLETE","FAILED","RESERVED") and (e["state"]=="COMPLETE" or i==len(events)-1),"call terminal")
        require(type(e["start_ns"]) is int and e["start_ns"]>=previous,"call time")
        if e["state"]=="RESERVED":require(e["end_ns"] is None,"reserved end")
        else:
            require(type(e["end_ns"]) is int and e["end_ns"]>=e["start_ns"],"call end")
            previous=e["end_ns"]
    if complete:require(len(events)==len(expected) and all(e["state"]=="COMPLETE" for e in events),"incomplete ledger")
    return counts

def aggregate(scores,complete):
    """Only records with independently checked per-slot provenance may enter."""
    require(set(scores)<=set(SLOTS),"unknown slot")
    valid={k:v["status"] for k,v in scores.items() if v.get("status") in VALID}
    out={}
    for arm in ("H","N","O"):
        av=[]
        for seed in SEEDS:
            keys={slot_key(s,a,x) for s,a,x in SCHEDULE if s==seed and a==arm}
            got={k:valid[k] for k in keys if k in valid}
            witnesses=[k for k in SLOTS if got.get(k)=="ROBUST_WITNESS"]
            status=("HOLD" if set(got)!=keys else "PASS_SCOPED" if witnesses else
                    "UNRESOLVED" if any(x in ("NUMERICAL_UNRESOLVED","SENSITIVITY_UNRESOLVED") for x in got.values())
                    else "FAIL_SCOPED")
            av.append({"seed":seed,"status":status,"witnesses":witnesses})
        v=[x["status"] for x in av]
        out[arm]={"anchors":av,"procedure":"HOLD" if not complete or "HOLD" in v else
                  "UNRESOLVED" if "UNRESOLVED" in v else "PASS_SCOPED" if v==["PASS_SCOPED"]*2 else "FAIL_SCOPED"}
    return {"arms":out,"witness_candidates":[k for k in SLOTS if valid.get(k)=="ROBUST_WITNESS"],
            "missing_or_invalid":[k for k in SLOTS if k not in valid],"independent_acceptance":False}

def raw_key(anchor,slot,runtime):
    return identity({"theta":slot["raw"],"X":anchor["X"],"y":anchor["y"],"rows":list(range(512)),
                     "kernel":KERNEL,"runtime":runtime,"layout":"<f8:z0,z1,ui,uj+pre32"})

def role_receipt(binding,verified,art,role,seed,pin_p,pin_shared):
    require(verified["attempt_id"]==binding["attempt_id"] and verified["role"]==role and verified["seed"]==seed
            and verified["package_sha256"]==pin_p and verified["shared_sha256"]==pin_shared
            and verified["source_manifest_sha256"]==binding["source_manifest_sha256"]
            and verified["runtime_sha256"]==binding["runtime_sha256"]
            and verified["artifacts"]=={k:digest(v) for k,v in art.items()},"role receipt")

def execute(tria_root,icc_root,a,host,model):
    """EXPLICIT future entry only. Qualified external host required:
    verify_admission, check, run_role, verify_role, release_role, verify_release,
    ledger, reserve_candidate, finish_candidate, stop, verify_stop.
    The host must perform actual native authority, DURING-call monitoring,
    role isolation, immutable per-role artifact custody and global reservations.
    No local implementation or fallback of the host exists here.
    """
    bind=admission_binding(a)
    proof=host.verify_admission(a)
    require(proof["binding"]==bind,"verified admission")
    root=Path(tria_root).resolve(strict=True);icc=Path(icc_root).resolve(strict=True)
    require(root!=icc and not root.is_relative_to(icc) and not icc.is_relative_to(root),"separate custody")
    target=(root/"diagnostics"/"FCP01_A001_V01").resolve()
    require(target.is_relative_to(root) and not target.is_relative_to(icc),"allocation")
    require(sha(Path(model.__file__).read_bytes())==KERNEL,"kernel source")
    host.check(a)
    ev=Evidence(target,a["artifact_limit"],a["terminal_reserve"])
    ev.seal("attempt.json",{"admission":a,"proof":proof})
    slots={};bases={};directions={};arts={};scores={};cache={}
    expected=construction_calls();events=[];complete=False;failure=None
    try:
        anchors,source=load_frozen(icc);ev.seal("custody.json",source)
        for seed in SEEDS:
            for scale in ("1/8","1/4","1/2"):
                obj=rebuild(anchors[seed],"H",scale)
                slots[obj["slot_id"]]=obj;ev.seal(obj["slot_id"]+"_slot.json",obj)
        for role,seed in ROLE_ORDER:
            host.check(a);p=minimal_package(anchors[seed],role)
            shared=None if role=="N" else arts["N",seed]["base"]
            ps=identity(p);ss=None if shared is None else identity(shared)
            ev.seal(f"{role}_{seed}_package.json",{"package":p,"package_sha256":ps,"shared_sha256":ss})
            reply=host.run_role(role,seed,p,ps,shared,ss,a)
            art=reply["artifacts"];require(set(art)<=ROLE_KEYS,"role artifact names")
            verified=host.verify_role(reply["receipt"],role,seed,ps,ss,a)
            role_receipt(bind,verified,art,role,seed,ps,ss)
            ev.seal(f"{role}_{seed}_receipt.json",reply["receipt"])
            for k,v in art.items():ev.seal(f"{role}_{seed}_{k}.json",v)
            events=host.ledger(a);check_calls(events,expected)
            require(reply["status"]=="CONSTRUCTION_COMPLETE","HOLD_ROLE_TERMINAL")
            require(len(events)==(ROLE_ORDER.index((role,seed))+1)*3 and all(e["state"]=="COMPLETE" for e in events),"role calls")
            d,b=check_role_math(anchors[seed],role,p,art,shared,a)
            arts[role,seed]=art;directions[role,seed]=d;bases[role,seed]=b
            for scale in ("1","1/2"):
                obj=art["slot_"+scale.replace("/","-")];slots[obj["slot_id"]]=obj
                ev.seal(obj["slot_id"]+"_slot.json",obj)
            if seed==SEEDS[-1]:
                receipt=host.release_role(role,a);rel=host.verify_release(receipt,role,a)
                require(rel["attempt_id"]==bind["attempt_id"] and rel["role"]==role and rel["all_writers_released"] is True,"release")
                ev.seal(role+"_release.json",receipt)
        require(set(slots)==set(SLOTS) and len(bases)==4,"sealed slots")
        for seed,arm,scale in SCHEDULE:
            host.check(a);key=slot_key(seed,arm,scale);anchor=anchors[seed];obj=slots[key]
            equal(rebuild(anchor,arm,scale,None if arm=="H" else directions[arm,seed]),obj,"pre-score intent")
            rid=raw_key(anchor,obj,a["runtime_sha256"]);permit=None
            def reserve(kind,n):
                nonlocal permit
                require(kind=="candidate" and n==512 and permit is None,"scorer reserve")
                expected.append(call_key("candidate","SCORER",seed,key))
                permit=host.reserve_candidate(seed,key,n,a)
                require(permit is not None,"durable permit")
            try:rec=panel_for_slot(model,anchor,obj,a["runtime_sha256"],cache,reserve)
            except BaseException:
                if permit is not None:host.finish_candidate(permit,"FAILED",a)
                raise
            if permit is not None:host.finish_candidate(permit,"COMPLETE",a)
            if rec.get("alias_of") is not None:
                require(permit is None,"alias charged")
                raw={"raw_identity":rid,"alias_of":rec["alias_of"],"panel_sha256":sha(rec["panel"].astype("<f8",copy=False).tobytes()),
                     "pre_sha256":sha(rec["pre"].astype("<f8",copy=False).tobytes())}
            else:
                require((permit is None)==(obj["status"]=="ZERO_DISPLACEMENT"),"candidate charge")
                raw={"raw_identity":rid,"record":rec}
            ev.seal(key+"_panel_record.json",raw)
            score=score_from_panel(anchor,obj,rec,bases["O",seed],bases["N",seed])
            require(score["status"] in VALID,"score status")
            ev.seal(key+"_score.json",score);scores[key]=score
            events=host.ledger(a);check_calls(events,expected,True)
        host.check(a);complete=set(scores)==set(SLOTS)
    except BaseException as exc:
        # Stop entire incomplete attempt fail-closed; never label a technical
        # failure as a finite scientific no-witness. No retry.
        failure=type(exc).__name__+":"+str(exc)[:1000]
    stop_receipt=None;counts=None
    try:
        stop_receipt=host.stop(a);st=host.verify_stop(stop_receipt,a)
        require(st["attempt_id"]==bind["attempt_id"] and st["all_workers_stopped"] is True,"stop witness")
        events=host.ledger(a);counts=check_calls(events,expected,complete and failure is None)
    except BaseException as exc:
        complete=False;failure=(failure or "")+";STOP_OR_LEDGER_HOLD:"+str(exc)[:500]
    terminal={"attempt_id":bind["attempt_id"],"status":"COMPLETE_PENDING_NATIVE_AND_DISTINCT"
              if complete and failure is None else "HOLD_INCOMPLETE",
              "failure":failure,"calls":events,"counts":counts,"stop_receipt":stop_receipt,
              "unscored_slots":[k for k in SLOTS if k not in scores],
              "summary":aggregate(scores,complete and failure is None),"optimizer_updates":0,"train_calls":0,"test_calls":0}
    manifest=ev.finish(terminal)
    return {"terminal":terminal,"manifest":manifest,"independent_acceptance":False}

def replay(root,icc_root,expected_manifest_sha,native_receipt,audit):
    """I07: stored artifacts only. audit is a separately trusted receipt verifier.
    Returns reconstruction, NOT a distinct reviewer decision.
    No model or solver calls. Partial score prefix can survive full-procedure HOLD.
    """
    data=read_manifest(root,expected_manifest_sha)
    att=data["attempt.json"];a=att["admission"];bind=admission_binding(a)
    require(audit.verify_admission(a)["binding"]==bind and att["proof"]["binding"]==bind,"admission replay")
    term=data["terminal.json"]
    native=audit.verify_native_terminal(native_receipt,expected_manifest_sha,a)
    require(native["attempt_id"]==bind["attempt_id"] and native["manifest_sha256"]==expected_manifest_sha
            and native["source_manifest_sha256"]==bind["source_manifest_sha256"]
            and native["stdout_eof"] is True and native["stderr_eof"] is True
            and native["ledger_sha256"]==digest(term["calls"]),"native terminal binding")
    require(term["attempt_id"]==bind["attempt_id"] and term["optimizer_updates"]==term["train_calls"]==term["test_calls"]==0,"terminal scope")
    require(audit.verify_stop(term["stop_receipt"],a)["all_workers_stopped"] is True,"physical stop")
    anchors,source=load_frozen(icc_root);equal(source,data["custody.json"],"custody replay")
    arts={};dirs={};bases={};expected=construction_calls();checked={};raws={}
    full_roles=True
    for role,seed in ROLE_ORDER:
        prefix=f"{role}_{seed}_"
        required={prefix+"package.json",prefix+"receipt.json"}|{prefix+k+".json" for k in ROLE_KEYS}
        if not required<=set(data):
            full_roles=False;break
        p=minimal_package(anchors[seed],role);ps=identity(p)
        shared=None if role=="N" else arts["N",seed]["base"];ss=None if shared is None else identity(shared)
        equal(data[prefix+"package.json"],{"package":p,"package_sha256":ps,"shared_sha256":ss},"role input replay")
        art={k:data[prefix+k+".json"] for k in ROLE_KEYS}
        verified=audit.verify_role(data[prefix+"receipt.json"],role,seed,ps,ss,a)
        role_receipt(bind,verified,art,role,seed,ps,ss)
        d,b=check_role_math(anchors[seed],role,p,art,shared,a,offline=True)
        arts[role,seed]=art;dirs[role,seed]=d;bases[role,seed]=b
        if seed==SEEDS[-1]:
            if role+"_release.json" not in data:full_roles=False;break
            rel=audit.verify_release(data[role+"_release.json"],role,a)
            require(rel["role"]==role and rel["attempt_id"]==bind["attempt_id"] and rel["all_writers_released"] is True,"release replay")
    actual_scored={k for k in SLOTS if k+"_score.json" in data}
    require(not actual_scored or full_roles,"scoring before construction/role release")
    next_unscored=None
    if full_roles:
        for seed,arm,scale in SCHEDULE:
            key=slot_key(seed,arm,scale);anchor=anchors[seed]
            if key not in actual_scored:
                next_unscored=key;break
            obj=rebuild(anchor,arm,scale,None if arm=="H" else dirs[arm,seed])
            equal(obj,data[key+"_slot.json"],"slot reconstruction")
            if arm!="H":equal(obj,arts[arm,seed]["slot_"+scale.replace("/","-")],"role slot reconstruction")
            entry=data[key+"_panel_record.json"];rid=raw_key(anchor,obj,a["runtime_sha256"])
            require(entry["raw_identity"]==rid,"raw key")
            if obj["status"]=="ZERO_DISPLACEMENT":
                rec=entry["record"];require(rec=={"status":"ZERO_DISPLACEMENT","raw_gate_verdict":"NOT_EVALUATED"},"zero")
            elif "alias_of" in entry:
                prior,record,prior_anchor,prior_slot=raws[entry["alias_of"]]
                require(prior==rid and prior_slot["raw"]==obj["raw"] and prior_anchor["X"].tobytes()==anchor["X"].tobytes()
                        and prior_anchor["y"].tobytes()==anchor["y"].tobytes(),"alias exact identity")
                require(entry["panel_sha256"]==sha(record["panel"].astype("<f8",copy=False).tobytes())
                        and entry["pre_sha256"]==sha(record["pre"].astype("<f8",copy=False).tobytes()),"alias raw hashes")
                rec={"panel":record["panel"],"pre":record["pre"],"alias_of":entry["alias_of"]}
            else:
                rec=entry["record"];require(rec["alias_of"] is None,"fresh panel")
                raws[key]=(rid,rec,anchor,obj);expected.append(call_key("candidate","SCORER",seed,key))
            result=score_from_panel(anchor,obj,rec,bases["O",seed],bases["N",seed])
            require(result["status"] in VALID,"score alphabet");equal(result,data[key+"_score.json"],"anchor score replay")
            checked[key]=result
        require(set(checked)==actual_scored,"nonprefix score ledger")
    # A terminal failure may have charged one next candidate before a score.
    if len(term["calls"])>len(expected):
        require(full_roles and next_unscored is not None and len(term["calls"])==len(expected)+1,"unexplained call")
        expected.append(call_key("candidate","SCORER",int(next_unscored.split("_")[0]),next_unscored))
    complete=full_roles and set(checked)==set(SLOTS) and term["status"]=="COMPLETE_PENDING_NATIVE_AND_DISTINCT" and term["failure"] is None
    counts=check_calls(term["calls"],expected,complete)
    equal(counts,term["counts"],"terminal counters")
    equal([k for k in SLOTS if k not in checked],term["unscored_slots"],"terminal missing")
    result=aggregate(checked,complete)
    equal(result,term["summary"],"terminal score summary")
    return {"status":"REPLAY_COMPLETE_PENDING_DISTINCT" if complete else "HOLD_PARTIAL_REPLAY",
            "summary":result,"counts":counts,"independent_acceptance":False}
