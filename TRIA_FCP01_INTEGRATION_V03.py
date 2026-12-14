"""FCP01 R01/R02 targeted successor, preserving exact scientific V02.
R03 NOT BOUND. No execution grant, launcher, fallback, or auto-run.
This candidate is hard-locked at its public scientific entry. Private control
logic is supplied for distinct static review and future admitted host binding.
"""
from pathlib import Path
import numpy as np
from TRIA_FCP01_CORE_V01 import (Hold,require,sha,margin,unpair,normalize,qpair,
    make_primary,make_secondary,certificate,primal,guard,OPTIONS)
from TRIA_FCP01_CUSTODY_V01 import load_frozen,KERNEL
from TRIA_FCP01_CONTROL_V01 import SCHEDULE,SEEDS,canonical
from TRIA_FCP01_ROLE_V03 import identity,base_view
from TRIA_FCP01_SCORER_V01 import panel_for_slot,score_from_panel
from TRIA_FCP01_OFFLINE_V01 import equal,read_manifest
from TRIA_FCP01_INTEGRATION_V02 import (LIMITS,ROLE_ORDER,SLOTS,VALID,digest,
    admission_binding,Evidence,minimal_package,slot_key,rebuild,call_key,
    check_calls,raw_key,role_receipt)

def execute(*args,**kwargs):
    raise Hold("HOLD_R03_EXISTING_HOST_NOT_BOUND")

def phase_result(lp,art,name,a,used,calls,role,seed):
    """Reconstruct one phase, including a local non-invocation or failed result.
    A solver return with status != 0 is a completed invocation, not a skipped call.
    Any missing/malformed evidence, identity or warning is a global integrity STOP.
    """
    P,_=primal(lp,lp["reference"])
    if guard(P,1e-8)!="PASS":
        return None,"HOLD_PHASE_REFERENCE"
    inp=name+"_lp_input";outkey=name+"_lp_output";ck=name+"_certificate"
    equal(art[inp],lp,"exact LP input")
    out=art[outkey];used.update((inp,outkey))
    require(out["solver_identity"]==a["solver_attestation"] and out["options"]==OPTIONS
            and all(w in a["solver_attestation"]["permitted_warnings"] for w in out["warnings"]),"solver identity/options/warnings")
    require(type(out["status"]) is int and type(out["success"]) is bool,"solver result shape")
    calls.append(call_key("lp",role,seed,phase=lp["phase"]))
    if out["status"]!=0 or not out["success"]:
        return None,"solver status"
    cert=certificate(lp,out);equal(cert,art[ck],"recomputed certificate");used.add(ck)
    if cert["verdict"]!="PASS":
        return None,"HOLD_CERTIFICATE"
    return out["x"],None

def role_math(anchor,role,p,art,shared,a):
    """Same exact certificate verification online and offline. No LP/model call."""
    seed=anchor["seed"];base=base_view(role,p,art["base"]);term=art["role_terminal"]
    used={"base","role_terminal"}
    calls=[call_key("base",role,seed)]
    require(np.max(np.abs(margin(base["observed"],p["y"])-p["baseline_margin"]))<=1e-9
            and np.max(np.abs(base["observed"][:,2:]-p["routes"]))<=1e-9,"base comparison")
    require(base["near_kinks"]==int(np.count_nonzero(abs(base["pre"])<=1e-9)),"base kink count")
    if role=="N":
        require(shared is None,"N dependency");k1,k2=None,base
    else:
        require(shared is not None,"O sealed K2 dependency")
        k1,k2=base,base_view("N",minimal_package(anchor,"N"),shared)
    u,l=unpair(anchor["u"]),unpair(anchor["l"])
    primary=make_primary(k2,u,l,k1)
    x,why=phase_result(primary,art,"primary",a,used,calls,role,seed)
    stage="PRIMARY"
    if why is None:
        stage="SECONDARY"
        secondary=make_secondary(primary,x)
        x,why=phase_result(secondary,art,"secondary",a,used,calls,role,seed)
    direction=None;slots={}
    if why is None:
        stage="NORMALIZE"
        v=x[:306]
        try:r,beta=normalize(v,u,l)
        except Hold as e:
            require(str(e)=="NUMERICAL_HOLD beta","normalization integrity")
            why=str(e)
        if why is None:
            direction=(r,beta)
            equal({"v":v,"r":[qpair(z) for z in r],"beta":qpair(beta)},art["direction"],"exact direction")
            used.add("direction")
            for scale in ("1","1/2"):
                k="slot_"+scale.replace("/","-");obj=rebuild(anchor,role,scale,direction)
                equal(obj,art[k],"candidate intent");used.add(k);slots[obj["slot_id"]]=obj
    expected={"role":role,"seed":seed,"status":"CONSTRUCTION_COMPLETE" if why is None else "ARM_HOLD",
              "stage":"COMPLETE" if why is None else stage,"reason":why}
    equal(term,expected,"role terminal reconstruction")
    require(set(art)==used,"unexpected or missing phase/slot artifact")
    return {"base":base,"direction":direction,"slots":slots,"calls":calls,"terminal":term}

def freeze_prefix(old,new):
    require(len(new)>=len(old) and canonical(new[:len(old)])==canonical(old),"durable ledger prefix changed")
    return new

def verified_role(host,receipt,bind,role,seed,ps,ss,a,art,math,ledger,prior):
    v=host.verify_role(receipt,role,seed,ps,ss,a)
    role_receipt(bind,v,art,role,seed,ps,ss)
    equal(v["terminal"],math["terminal"],"authenticated role terminal")
    suffix=ledger[len(prior):]
    equal(v["calls"],suffix,"authenticated role call receipts")
    require([call_key(e["kind"],e["role"],e["seed"],e["slot"],e["phase"]) for e in suffix]==math["calls"],
            "every consumed role calculation has one call")
    require(all(e["state"]=="COMPLETE" for e in suffix),"role invocation incomplete")
    return v

def release_checked(host,receipt,role,bind,a):
    v=host.verify_release(receipt,role,a)
    require(v["attempt_id"]==bind["attempt_id"] and v["role"]==role and v["all_writers_released"] is True,
            "verified writer release")
    return v

def aggregate(scores,assay_complete):
    """Caller supplies only provenance-validated records. Missing/invalid arm HOLD
    does not erase other complete arms or already validated scoped witnesses."""
    require(set(scores)<=set(SLOTS),"unknown slot")
    require(all(x.get("status") in VALID for x in scores.values()),"unrecognized status")
    out={}
    for arm in ("H","N","O"):
        av=[]
        for seed in SEEDS:
            keys={slot_key(s,a,x) for s,a,x in SCHEDULE if s==seed and a==arm}
            got={k:scores[k]["status"] for k in keys if k in scores}
            w=[k for k in SLOTS if got.get(k)=="ROBUST_WITNESS"]
            status=("HOLD" if set(got)!=keys else "PASS_SCOPED" if w else
                    "UNRESOLVED" if any(v in ("NUMERICAL_UNRESOLVED","SENSITIVITY_UNRESOLVED") for v in got.values())
                    else "FAIL_SCOPED")
            av.append({"seed":seed,"status":status,"witnesses":w})
        v=[x["status"] for x in av]
        out[arm]={"anchors":av,"procedure":"HOLD" if "HOLD" in v else
                  "UNRESOLVED" if "UNRESOLVED" in v else "PASS_SCOPED" if v==["PASS_SCOPED"]*2 else "FAIL_SCOPED"}
    witnesses=[k for k in SLOTS if k in scores and scores[k]["status"]=="ROBUST_WITNESS"]
    return {"assay":"COMPLETE_PENDING_DISTINCT" if assay_complete else "HOLD",
            "arms":out,"existence":"PASS_SCOPED" if witnesses else "UNRESOLVED",
            "witness_candidates":witnesses,"missing_or_invalid":[k for k in SLOTS if k not in scores],
            "independent_acceptance":False}

def fresh_binding(bind,seed,key,rid,panel):
    return {"attempt_id":bind["attempt_id"],"source_manifest_sha256":bind["source_manifest_sha256"],
            "runtime_sha256":bind["runtime_sha256"],"seed":seed,"slot_id":key,"raw_identity":rid,
            "panel_sha256":sha(panel["panel"].astype("<f8",copy=False).tobytes()),
            "pre_sha256":sha(panel["pre"].astype("<f8",copy=False).tobytes())}

def verified_fresh(host,receipt,bind,seed,key,rid,panel,a,event):
    v=host.verify_candidate(receipt,a)
    equal(v["binding"],fresh_binding(bind,seed,key,rid,panel),"candidate receipt binding")
    equal(v["call"],event,"fresh panel invocation receipt")
    require(event["state"]=="COMPLETE" and
            call_key(event["kind"],event["role"],event["seed"],event["slot"],event["phase"])==
            call_key("candidate","SCORER",seed,key),"fresh call")

def available_slots(anchors,roles):
    """H construction is independent. Scoring requires both verified base caches
    for its anchor, even if either search is terminal ARM_HOLD."""
    out={}
    for seed in SEEDS:
        if ("N",seed) not in roles or ("O",seed) not in roles:continue
        for scale in ("1/8","1/4","1/2"):
            obj=rebuild(anchors[seed],"H",scale);out[obj["slot_id"]]=obj
        for role in ("N","O"):out.update(roles[role,seed]["slots"])
    return out

def _control_after_external_admission(tria_root,icc_root,a,host,model):
    """NOT an admitted entry. Future separately bound host must authenticate
    actual source/runtime/role, enforce reservations DURING calls and sign
    the role/candidate/release/stop receipts. No host implementation here.
    """
    bind=admission_binding(a);proof=host.verify_admission(a)
    equal(proof["binding"],bind,"admission binding")
    root=Path(tria_root).resolve(strict=True);icc=Path(icc_root).resolve(strict=True)
    require(root!=icc and not root.is_relative_to(icc) and not icc.is_relative_to(root),"separate custody")
    target=(root/"diagnostics"/"FCP01_A001_V01").resolve()
    require(target.is_relative_to(root) and not target.is_relative_to(icc),"allocation")
    require(sha(Path(model.__file__).read_bytes())==KERNEL,"kernel source")
    host.check(a);ev=Evidence(target,a["artifact_limit"],a["terminal_reserve"])
    roles={};artifacts={};scores={};cache={};expected=[];ledger=[];eligible={}
    failure=None;all_terminal=False;stopped=None;counts=None;unresolved_call=[]
    next_role=None;next_slot=None
    try:
        ev.seal("attempt.json",{"admission":a,"proof":proof})
        anchors,source=load_frozen(icc);ev.seal("custody.json",source)
        # H intent sealed separately, before any scoring or O input.
        for seed in SEEDS:
            for scale in ("1/8","1/4","1/2"):
                obj=rebuild(anchors[seed],"H",scale);ev.seal(obj["slot_id"]+"_slot.json",obj)
        for role,seed in ROLE_ORDER:
            host.check(a);next_role=(role,seed)
            if role=="O":require(("N",seed) in roles,"missing verified K2 base")
            p=minimal_package(anchors[seed],role)
            shared=None if role=="N" else artifacts["N",seed]["base"]
            ps=identity(p);ss=None if shared is None else identity(shared)
            ev.seal(f"{role}_{seed}_package.json",{"package":p,"package_sha256":ps,"shared_sha256":ss})
            reply=host.run_role(role,seed,p,ps,shared,ss,a)
            art=reply["artifacts"]
            # Preserve authenticated role artifacts before deriving a verdict.
            v=host.verify_role(reply["receipt"],role,seed,ps,ss,a)
            role_receipt(bind,v,art,role,seed,ps,ss)
            ev.seal(f"{role}_{seed}_receipt.json",reply["receipt"])
            for k,z in art.items():ev.seal(f"{role}_{seed}_{k}.json",z)
            m=role_math(anchors[seed],role,p,art,shared,a)
            equal(reply["status"],m["terminal"]["status"],"host role status")
            current=freeze_prefix(ledger,host.ledger(a));new_expected=expected+m["calls"]
            check_calls(current,new_expected,True)
            verified_role(host,reply["receipt"],bind,role,seed,ps,ss,a,art,m,current,ledger)
            for key,obj in m["slots"].items():ev.seal(key+"_slot.json",obj)
            ev.seal(f"{role}_{seed}_settlement.json",m["terminal"])
            roles[role,seed]=m;artifacts[role,seed]=art
            ledger=current;expected=new_expected;next_role=None
            if seed==SEEDS[-1]:
                rel=host.release_role(role,a);release_checked(host,rel,role,bind,a)
                ev.seal(role+"_release.json",rel)
        all_terminal=True
        eligible=available_slots(anchors,roles)
        ev.seal("score_schedule.json",{"eligible":[k for k in SLOTS if k in eligible],
                                     "not_constructed_or_blocked":[k for k in SLOTS if k not in eligible]})
        for seed,arm,scale in SCHEDULE:
            key=slot_key(seed,arm,scale)
            if key not in eligible:continue
            host.check(a);next_slot=key
            anchor=anchors[seed];obj=eligible[key];rid=raw_key(anchor,obj,a["runtime_sha256"])
            permit=None
            def reserve(kind,n):
                nonlocal permit
                require(kind=="candidate" and n==512 and permit is None,"candidate reserve")
                permit=host.reserve_candidate(seed,key,n,a)
                require(permit is not None,"durable permit")
            try:rec=panel_for_slot(model,anchor,obj,a["runtime_sha256"],cache,reserve)
            except BaseException:
                if permit is not None:host.finish_candidate(permit,"FAILED",None,a)
                raise
            if permit is not None:
                require(rec["alias_of"] is None and obj["status"]=="SEALED_NONZERO","fresh nonzero")
                receipt=host.finish_candidate(permit,"COMPLETE",fresh_binding(bind,seed,key,rid,rec),a)
                current=freeze_prefix(ledger,host.ledger(a))
                ek=call_key("candidate","SCORER",seed,key);new_expected=expected+[ek]
                check_calls(current,new_expected,True)
                verified_fresh(host,receipt,bind,seed,key,rid,rec,a,current[-1])
                ev.seal(key+"_call_receipt.json",receipt)
                ledger=current;expected=new_expected
            else:
                require(obj["status"]=="ZERO_DISPLACEMENT" or rec.get("alias_of") in scores,"unpaid fresh panel or invalid alias")
                equal(host.ledger(a),ledger,"hidden alias/zero call")
            if rec.get("alias_of") is not None:
                raw={"raw_identity":rid,"alias_of":rec["alias_of"],
                     "panel_sha256":sha(rec["panel"].astype("<f8",copy=False).tobytes()),
                     "pre_sha256":sha(rec["pre"].astype("<f8",copy=False).tobytes())}
            else:raw={"raw_identity":rid,"record":rec}
            ev.seal(key+"_panel_record.json",raw)
            z=score_from_panel(anchor,obj,rec,roles["O",seed]["base"],roles["N",seed]["base"])
            require(z["status"] in VALID,"score alphabet")
            ev.seal(key+"_score.json",z);scores[key]=z;next_slot=None
        host.check(a);equal(host.ledger(a),ledger,"final hidden call")
    except BaseException as ex:
        failure=type(ex).__name__+":"+str(ex)[:1000]
    # A global stop is mandatory on unexpected fault. Preserve exact actual
    # ledger even if the current partial role cannot support any claim.
    try:
        stopped=host.stop(a);st=host.verify_stop(stopped,a)
        require(st["attempt_id"]==bind["attempt_id"] and st["all_workers_stopped"] is True,"physical stop")
        actual=freeze_prefix(ledger,host.ledger(a));suffix=actual[len(ledger):]
        if suffix:
            require(failure is not None,"unaccounted call on normal terminal")
            if next_role is not None:
                r,s=next_role
                allowed=[call_key("base",r,s),call_key("lp",r,s,phase=1),call_key("lp",r,s,phase=2)]
            elif next_slot is not None:
                allowed=[call_key("candidate","SCORER",int(next_slot.split("_")[0]),next_slot)]
            else:raise Hold("unexpected unbound call suffix")
            require(len(suffix)<=len(allowed),"unexpected suffix count")
            unresolved_call=allowed[:len(suffix)]
        counts=check_calls(actual,expected+unresolved_call,False)
        ledger=actual
    except BaseException as ex:
        failure=(failure or "")+";STOP_OR_LEDGER_HOLD:"+str(ex)[:500]
        # No synthesized count, stop or ledger receipt on failed verification.
        counts=None
    complete=(all_terminal and failure is None and set(scores)==set(SLOTS) and counts is not None)
    term={"attempt_id":bind["attempt_id"],"status":"COMPLETE_PENDING_NATIVE_AND_DISTINCT" if complete else "HOLD_INCOMPLETE",
          "failure":failure,"calls":ledger,"counts":counts,"unbound_suffix":[list(k) for k in unresolved_call],
          "next_role":list(next_role) if next_role is not None else None,"next_slot":next_slot,
          "stop_receipt":stopped,"unscored_slots":[k for k in SLOTS if k not in scores],
          "summary":aggregate(scores,complete),"optimizer_updates":0,"train_calls":0,"test_calls":0}
    return {"terminal":term,"manifest":ev.finish(term),"independent_acceptance":False}

def replay(root,icc_root,expected_manifest_sha,native_receipt,audit):
    """Offline only. Each accepted calculation has an authenticated call.
    No solver or model replay. Whole-assay HOLD does not erase valid prior slots.
    Distinct reviewer still adjudicates external trust, source and runtime."""
    data=read_manifest(root,expected_manifest_sha)
    att=data["attempt.json"];a=att["admission"];bind=admission_binding(a)
    equal(audit.verify_admission(a)["binding"],bind,"admission");equal(att["proof"]["binding"],bind,"stored admission")
    t=data["terminal.json"]
    native=audit.verify_native_terminal(native_receipt,expected_manifest_sha,a)
    require(native["attempt_id"]==bind["attempt_id"] and native["manifest_sha256"]==expected_manifest_sha
            and native["source_manifest_sha256"]==bind["source_manifest_sha256"]
            and native["stdout_eof"] is True and native["stderr_eof"] is True
            and native["ledger_sha256"]==digest(t["calls"]),"native terminal binding")
    require(t["attempt_id"]==bind["attempt_id"] and t["optimizer_updates"]==t["train_calls"]==t["test_calls"]==0,"terminal scope")
    st=audit.verify_stop(t["stop_receipt"],a)
    require(st["attempt_id"]==bind["attempt_id"] and st["all_workers_stopped"] is True,"physical stop")
    anchors,source=load_frozen(icc_root);equal(source,data["custody.json"],"custody")
    roles={};arts={};expected=[];ledger=[];checked={};raws={};all_terminal=True
    for role,seed in ROLE_ORDER:
        prefix=f"{role}_{seed}_"
        settlement=prefix+"settlement.json"
        if settlement not in data:
            all_terminal=False;break
        p=minimal_package(anchors[seed],role)
        shared=None if role=="N" else arts["N",seed]["base"]
        ps=identity(p);ss=None if shared is None else identity(shared)
        equal(data[prefix+"package.json"],{"package":p,"package_sha256":ps,"shared_sha256":ss},"package")
        # Artifacts are named by worker; settlement and receipt are separate.
        art={k[len(prefix):-5]:v for k,v in data.items() if k.startswith(prefix) and k.endswith(".json")
             and k not in (prefix+"package.json",prefix+"receipt.json",settlement)
             and k[len(prefix):-5] in {"base","role_terminal","primary_lp_input","primary_lp_output","primary_certificate",
                "secondary_lp_input","secondary_lp_output","secondary_certificate","direction","slot_1","slot_1-2"}}
        m=role_math(anchors[seed],role,p,art,shared,a)
        equal(data[settlement],m["terminal"],"role settlement")
        ne=expected+m["calls"];current=t["calls"][:len(ne)]
        require(len(current)==len(ne),"missing base/LP receipt")
        check_calls(current,ne,True);freeze_prefix(ledger,current)
        verified_role(audit,data[prefix+"receipt.json"],bind,role,seed,ps,ss,a,art,m,current,ledger)
        for key,obj in m["slots"].items():equal(data[key+"_slot.json"],obj,"sealed role slot")
        roles[role,seed]=m;arts[role,seed]=art;expected=ne;ledger=current
        if seed==SEEDS[-1]:
            if role+"_release.json" not in data:all_terminal=False;break
            release_checked(audit,data[role+"_release.json"],role,bind,a)
    eligible=available_slots(anchors,roles) if all_terminal else {}
    actual_scores={k for k in SLOTS if k+"_score.json" in data}
    require(actual_scores<=set(eligible),"score without complete terminal/release or local dependencies")
    if "score_schedule.json" in data:
        equal(data["score_schedule.json"],{"eligible":[k for k in SLOTS if k in eligible],
              "not_constructed_or_blocked":[k for k in SLOTS if k not in eligible]},"score schedule")
    elif actual_scores:raise Hold("missing score schedule")
    gap=False
    for seed,arm,scale in SCHEDULE:
        key=slot_key(seed,arm,scale)
        if key not in eligible:continue
        if key not in actual_scores:gap=True;continue
        require(not gap,"score after missing eligible slot")
        anchor=anchors[seed];obj=eligible[key];equal(data[key+"_slot.json"],obj,"sealed intent")
        entry=data[key+"_panel_record.json"];rid=raw_key(anchor,obj,a["runtime_sha256"])
        require(entry["raw_identity"]==rid,"raw identity")
        if obj["status"]=="ZERO_DISPLACEMENT":
            rec=entry["record"];equal(rec,{"status":"ZERO_DISPLACEMENT","raw_gate_verdict":"NOT_EVALUATED"},"zero")
            require(key+"_call_receipt.json" not in data,"zero call")
        elif "alias_of" in entry:
            prior,raw,pa,po=raws[entry["alias_of"]]
            require(prior==rid and po["raw"]==obj["raw"] and pa["X"].tobytes()==anchor["X"].tobytes()
                    and pa["y"].tobytes()==anchor["y"].tobytes(),"alias exact bytes")
            require(entry["panel_sha256"]==sha(raw["panel"].astype("<f8",copy=False).tobytes()) and
                    entry["pre_sha256"]==sha(raw["pre"].astype("<f8",copy=False).tobytes()),"alias hashes")
            require(key+"_call_receipt.json" not in data,"alias call")
            rec={"panel":raw["panel"],"pre":raw["pre"],"alias_of":entry["alias_of"]}
        else:
            rec=entry["record"];require(rec["alias_of"] is None,"fresh raw")
            ne=expected+[call_key("candidate","SCORER",seed,key)]
            current=t["calls"][:len(ne)]
            require(len(current)==len(ne),"missing fresh call")
            check_calls(current,ne,True);freeze_prefix(ledger,current)
            verified_fresh(audit,data[key+"_call_receipt.json"],bind,seed,key,rid,rec,a,current[-1])
            ledger=current;expected=ne;raws[key]=(rid,rec,anchor,obj)
        z=score_from_panel(anchor,obj,rec,roles["O",seed]["base"],roles["N",seed]["base"])
        require(z["status"] in VALID,"score status");equal(z,data[key+"_score.json"],"anchor replay")
        checked[key]=z
    # Unscored failed/incomplete current-call suffix is counted, never used
    # as candidate provenance. A completed-but-unscored fresh call may have
    # been committed before a later output write failed.
    suffix=t["calls"][len(expected):]
    if suffix:
        require(t["failure"] is not None,"unexplained normal suffix")
        if not all_terminal:
            next_expected=next((x for x in ROLE_ORDER if x not in roles),None)
            require(next_expected is not None and t["next_role"]==list(next_expected),"partial role identity")
            r,s=next_expected;allowed=[call_key("base",r,s),call_key("lp",r,s,phase=1),call_key("lp",r,s,phase=2)]
        else:
            key=next((k for k in SLOTS if k in eligible and k not in checked),None)
            require(key is not None and t["next_slot"]==key,"partial score identity")
            allowed=[call_key("candidate","SCORER",int(key.split("_")[0]),key)]
        require(len(suffix)<=len(allowed),"unexpected partial calls")
        expected+=allowed[:len(suffix)]
    counts=check_calls(t["calls"],expected,False)
    equal(counts,t["counts"],"terminal counts")
    equal(t["unscored_slots"],[k for k in SLOTS if k not in checked],"unscored slots")
    complete=(all_terminal and t["failure"] is None and set(checked)==set(SLOTS))
    require(t["status"]==("COMPLETE_PENDING_NATIVE_AND_DISTINCT" if complete else "HOLD_INCOMPLETE"),"terminal status")
    result=aggregate(checked,complete);equal(result,t["summary"],"terminal summary")
    return {"status":"REPLAY_COMPLETE_PENDING_DISTINCT" if complete else "HOLD_PARTIAL_REPLAY",
            "summary":result,"counts":counts,"independent_acceptance":False}
