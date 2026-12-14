"""Offline arithmetic replay for trusted procedural assurance.
Not a distinct Reviewer or native receipt verifier. No model/solver execution.
External Reviewer MUST bind exact supervisor inventory, Native terminal and
admission receipts before accepting any result.
"""
from TRIA_FCP01_CORE_V01 import require,sha
from TRIA_FCP01_CONTROL_V01 import canonical
from TRIA_FCP01_OFFLINE_V01 import equal
from TRIA_FCP01_ROLE_V03 import identity,validate_package
from TRIA_FCP01_INTEGRATION_V02 import minimal_package,rebuild,slot_key,raw_key,digest
from TRIA_FCP01_INTEGRATION_V03 import role_math,aggregate,VALID
from TRIA_FCP01_SCORER_V01 import score_from_panel

def ledger(data,a):
    """Check actual durable files, not terminal counters alone."""
    term=data["terminal.json"];items=term["calls"]
    counts=dict.fromkeys(a["limits"],0);previous=0;keys=set()
    require(isinstance(items,list),"call list")
    for i,item in enumerate(items,1):
        r=item["reserve"];equal(r,data["call_%03d_reserve.json"%i],"reservation readback")
        k=r["kind"];n={"base":256,"candidate":512,"lp":1}[k]
        require(r["seq"]==i and type(r["n"]) is int and r["n"]==n
                and type(r["start_ns"]) is int and r["start_ns"]>=previous,"call identity/time")
        counts[k]+=n;require(counts[k]<=a["limits"][k],"call ceiling")
        keys.add("call_%03d_reserve.json"%i)
        t=item.get("terminal")
        if t is None:
            require(i==len(items) and term["failure"] is not None,"unterminated call")
            continue
        name="call_%03d_terminal.json"%i;keys.add(name)
        equal(t,data[name],"call terminal")
        require(t["seq"]==i and t["end_ns"]>=r["start_ns"] and t["status"] in ("COMPLETE","FAILED"),"terminal call")
        previous=t["end_ns"]
        if t["status"]=="COMPLETE":
            obj=t["artifact"];require(obj["name"] in data and digest(data[obj["name"]])==obj["sha256"],"call artifact hash")
        else:require(i==len(items) and term["failure"] is not None,"call after failure")
    require({k for k in data if k.startswith("call_")}==keys,"unexpected call journal")
    equal(counts,term["counts"],"counter settlement")
    return items,counts

def key(r):return (r["kind"],r["role"],r["seed"],r["slot"],r["phase"])
def consume(items,at,want,artifact):
    require(at<len(items),"missing call")
    x=items[at];require(key(x["reserve"])==want and x.get("terminal",{}).get("status")=="COMPLETE","call provenance")
    require(x["terminal"]["artifact"]["name"]==artifact,"call artifact identity")
    return at+1

def _verify(data,anchors,a):
    from TRIA_FCP01_PRACTICAL_RUNNER_V01 import schedule,SCI,DUMMY
    term=data["terminal.json"]
    require(term["scope"]==a["purpose"] and term["assurance"]=="TRUSTED_PROCEDURAL_ONLY"
            and term["optimizer_updates"]==term["train_test"]==0,"terminal scope")
    items,counts=ledger(data,a);at=0
    seeds=tuple(sorted(anchors));sch=schedule(seeds);roles={};arts={};slots={};scores={};raws={}
    # Historical candidate intents are deterministic; incomplete artifacts do
    # not establish a witness. A global stop before scoring keeps assay HOLD.
    for s in seeds:
        for x in ("1/8","1/4","1/2"):
            z=rebuild(anchors[s],"H",x);name=z["slot_id"]+"_slot.json"
            if name in data:equal(z,data[name],"historical intent");slots[z["slot_id"]]=z
    stopped=False
    names={"base","role_terminal","primary_lp_input","primary_lp_output","primary_certificate",
           "secondary_lp_input","secondary_lp_output","secondary_certificate","direction","slot_1","slot_1-2"}
    for role in ("N","O"):
        if stopped:break
        for s in seeds:
            prefix=f"{role}_{s}_";settlement=prefix+"settlement.json"
            if settlement not in data:stopped=True;break
            p=minimal_package(anchors[s],role);shared=None if role=="N" else arts["N",s]["base"]
            equal(data[prefix+"package.json"],{"package":p,"package_sha256":identity(p),
                  "shared_sha256":None if shared is None else identity(shared)},"role package")
            art={n:data[prefix+n+".json"] for n in names if prefix+n+".json" in data}
            m=role_math(anchors[s],role,p,art,shared,a)
            start=at
            for k in m["calls"]:
                fname=prefix+("base" if k[0]=="base" else ("primary" if k[4]==1 else "secondary")+"_lp_output")+".json"
                at=consume(items,at,k,fname)
            equal(data[settlement],{"terminal":m["terminal"],"calls":items[start:at]},"role settlement")
            for k,z in m["slots"].items():equal(z,data[k+"_slot.json"],"role slot");slots[k]=z
            roles[role,s]=m;arts[role,s]=art
        if not stopped:
            release=role+"_release.json"
            if release not in data:stopped=True
            else:equal(data[release],{"role":role,"seeds":list(seeds),"synchronous_calls_returned":True,
                                     "os_isolation_claim":False},"procedural release")
    observed={k[:-11] for k in data if k.endswith("_score.json")}
    require(not stopped or not observed,"score before role release")
    missing=False
    for s,arm,x in sch:
        k=slot_key(s,arm,x)
        if k not in observed:
            if k in slots:missing=True
            continue
        require(not missing and k in slots and ("N",s) in roles and ("O",s) in roles,"score order/dependency")
        a0=anchors[s];obj=slots[k];raw=data[k+"_panel.json"];rid=raw_key(a0,obj,a["runtime_sha256"])
        require(raw["raw_identity"]==rid,"raw panel key")
        if obj["status"]=="ZERO_DISPLACEMENT":
            rec=raw["record"];equal(rec,{"status":"ZERO_DISPLACEMENT","raw_gate_verdict":"NOT_EVALUATED"},"zero panel")
        elif "alias_of" in raw:
            prior,record,pa,po=raws[raw["alias_of"]]
            require(prior==rid and po["raw"]==obj["raw"] and pa["X"].tobytes()==a0["X"].tobytes()
                    and pa["y"].tobytes()==a0["y"].tobytes(),"exact raw alias")
            require(raw["panel_sha256"]==sha(record["panel"].astype("<f8",copy=False).tobytes())
                    and raw["pre_sha256"]==sha(record["pre"].astype("<f8",copy=False).tobytes()),"alias hashes")
            rec={"panel":record["panel"],"pre":record["pre"],"alias_of":raw["alias_of"]}
        else:
            rec=raw["record"];require(rec["alias_of"] is None,"fresh panel")
            at=consume(items,at,("candidate","SCORER",s,k,None),k+"_panel.json")
            raws[k]=(rid,rec,a0,obj)
        z=score_from_panel(a0,obj,rec,roles["O",s]["base"],roles["N",s]["base"])
        require(z["status"] in VALID,"score alphabet");equal(z,data[k+"_score.json"],"score replay");scores[k]=z
    require(set(scores)==observed,"unknown score")
    complete=not stopped and term["failure"] is None and len(scores)==len(sch)
    if at!=len(items):
        # Retain unclaimed actual calls as charged evidence, never use them as
        # witness provenance. No normal success with unexplained suffix.
        require(term["failure"] is not None,"unexplained calls")
    require(term["status"]==("COMPLETE_PENDING_DISTINCT" if complete else "HOLD"),"terminal disposition")
    summary=aggregate(scores,complete) if a["purpose"]==SCI else {"dummy_only":True,"slot_status":{k:v["status"] for k,v in scores.items()}}
    equal(term["summary"],summary,"summary replay")
    return {"status":"REPLAY_COMPLETE_PENDING_DISTINCT" if complete else "HOLD_PARTIAL_REPLAY",
            "counts":counts,"verified_scores":len(scores),"unclaimed_calls":len(items)-at,
            "summary":summary,"independent_acceptance":False}

def _denied(fn,label):
    try:fn()
    except (RuntimeError,ValueError,KeyError,AssertionError):return label
    raise RuntimeError("negative fixture passed: "+label)

def verify(data,anchors,a):
    out=_verify(data,anchors,a)
    if a["purpose"]=="FCP01_NONSCIENTIFIC_DUMMY_QUALIFICATION_ONLY":
        # Fixed dummy-only negative controls; never repeat model or solver.
        d=next(iter(anchors.values()));p=minimal_package(d,"N")
        checks=[_denied(lambda:validate_package("N",{**p,"forbidden_K1":"dummy-canary"}),"extra field denied"),
                _denied(lambda:validate_package("N",minimal_package(d,"O")),"wrong group denied")]
        original=data["terminal.json"];bad={**data,"terminal.json":{**original,"counts":{**original["counts"],"lp":999}}}
        checks.append(_denied(lambda:ledger(bad,a),"counter tamper denied"))
        if original["calls"]:
            first="call_001_reserve.json"
            bad=dict(data);bad.pop(first)
            checks.append(_denied(lambda:ledger(bad,a),"missing reservation denied"))
            bad={**data,first:{**data[first],"n":999}}
            checks.append(_denied(lambda:ledger(bad,a),"reservation tamper denied"))
        checks.append(_denied(lambda:consume([],0,("candidate","SCORER",d["seed"],"dummy",None),"dummy"),"missing fresh receipt denied"))
        # Simulate an interrupted final score using existing dummy artifacts;
        # all charged calls retained, no new model/solver calls.
        keys=list(original["summary"]["slot_status"])
        require(len(keys)>1 and out["status"]=="REPLAY_COMPLETE_PENDING_DISTINCT","dummy complete control unavailable")
        from TRIA_FCP01_PRACTICAL_RUNNER_V01 import schedule
        sch=schedule(tuple(sorted(anchors)))
        last=slot_key(*sch[-1]);require(last in keys,"last dummy slot")
        partial=dict(data);partial.pop(last+"_score.json")
        partial["terminal.json"]={**original,"status":"HOLD","failure":"SYNTHETIC_DUMMY_INTERRUPTION",
            "summary":{"dummy_only":True,"slot_status":{k:v for k,v in original["summary"]["slot_status"].items() if k!=last}}}
        pcheck=_verify(partial,anchors,a)
        require(pcheck["status"]=="HOLD_PARTIAL_REPLAY" and pcheck["verified_scores"]==out["verified_scores"]-1
                and pcheck["counts"]==out["counts"],"partial witness custody")
        out["dummy_partial_control"]=pcheck
        out["dummy_negative_controls"]=checks
        out["information_assurance"]="PROCEDURAL_ONLY"
    return out
