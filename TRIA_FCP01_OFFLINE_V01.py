"""I07 offline evidence recomputation primitives. Never call model or solver.
Separate reader; distinct Reviewer must independently adjudicate raw evidence and
role/runtime receipts. No execution entrypoint in static candidate.
"""
from pathlib import Path
import json
from fractions import Fraction as F
from TRIA_FCP01_CORE_V01 import (require,sha,unpair,caps,displacement,
                                    candidate,normalize,make_primary,make_secondary,certificate,primal,guard)
from TRIA_FCP01_CONTROL_V01 import canonical,unpack,SCHEDULE
from TRIA_FCP01_SCORER_V01 import score_from_panel,arm_anchor,two_anchors,validate_slot

def read_manifest(root,expected_manifest_sha):
    root=Path(root).resolve(strict=True)
    manifest_raw=(root/"manifest.json").read_bytes()
    require(sha(manifest_raw)==expected_manifest_sha,"manifest pin")
    manifest=json.loads(manifest_raw)
    require(set(p.name for p in root.iterdir())==set(manifest)|{"manifest.json"},"evidence inventory")
    result={}
    for name,info in manifest.items():
        path=(root/name).resolve(strict=True)
        require(path.parent==root and path.is_file(),"member path")
        raw=path.read_bytes()
        require(len(raw)==info["bytes"] and sha(raw)==info["sha256"],"member hash")
        result[name]=unpack(json.loads(raw))
    return result

def equal(actual,expected,label):
    require(canonical(actual)==canonical(expected),label)

def verify_lp(k2,k1,u,l,first,second):
    """Inputs include actual phase arrays, output and certificate receipts."""
    lp=make_primary(k2,u,l,k1)
    equal(lp,first["input"],"primary arrays")
    require(guard(primal(lp,lp["reference"])[0],1e-8)=="PASS","primary reference")
    c=certificate(lp,first["output"]);equal(c,first["certificate"],"primary cert")
    require(c["verdict"]=="PASS","primary certificate")
    lp2=make_secondary(lp,first["output"]["x"])
    equal(lp2,second["input"],"secondary arrays")
    require(guard(primal(lp2,lp2["reference"])[0],1e-8)=="PASS","secondary reference")
    c2=certificate(lp2,second["output"]);equal(c2,second["certificate"],"secondary cert")
    require(c2["verdict"]=="PASS","secondary certificate")
    return normalize(second["output"]["x"][:306],u,l)

def verify_slots(anchors,bases,slots,phase_evidence,panels,scores):
    """Reconstruct every logical slot and each score; alias raw/cache only.
    Caller must separately verify source/member pins, complete role receipts and
    runtime key, authority, counters, abort provenance before procedure acceptance.
    """
    reconstructed={};raw_sources={};results={}
    schedule=[f"{s}_{a}_{scale.replace('/','-')}" for s,a,scale in SCHEDULE]
    require(set(slots)==set(schedule)==set(panels)==set(scores),"slot inventory")
    for seed,arm,scale in SCHEDULE:
        a=anchors[seed];u,l=caps(a["anchor"],a["successor"])
        require((u,l)==(unpair(a["u"]),unpair(a["l"])),"original cap")
        key=f"{seed}_{arm}_{scale.replace('/','-')}"
        if (seed,arm) not in reconstructed:
            if arm=="H":r,beta=displacement(a["anchor"],a["successor"]),F(1)
            else:
                ev=phase_evidence[seed,arm]
                r,beta=verify_lp(bases[seed]["K2"],None if arm=="N" else bases[seed]["K1"],
                                 u,l,ev["primary"],ev["secondary"])
            reconstructed[seed,arm]=r,beta
        r,beta=reconstructed[seed,arm]
        rebuilt=candidate(a["anchor"],r,beta,F(scale),u,l);rebuilt["slot_id"]=key
        equal(rebuilt,slots[key],"slot reconstruction")
        validate_slot(a,slots[key])
        panel=panels[key]
        if rebuilt["status"]=="ZERO_DISPLACEMENT":
            require(panel=={"status":"ZERO_DISPLACEMENT","raw_gate_verdict":"NOT_EVALUATED"},"zero panel")
        elif panel.get("alias_of") is not None:
            ref=panel["alias_of"]
            require(ref in raw_sources,"alias earlier valid raw source")
            source,record=raw_sources[ref]
            require(source["raw"]==rebuilt["raw"],"alias candidate bytes")
            # Compare exact roster per anchor, not anchor scores. Runtime key
            # is common only if verified in external provenance review.
            other_seed=int(ref.split("_")[0]);other=anchors[other_seed]
            require(a["X"].tobytes()==other["X"].tobytes() and a["y"].tobytes()==other["y"].tobytes(),"alias roster")
            panel={"panel":record["panel"],"pre":record["pre"],"alias_of":ref}
        else:
            raw_sources[key]=(rebuilt,panel)
        actual=score_from_panel(a,rebuilt,panel,bases[seed]["K1"],bases[seed]["K2"])
        equal(actual,scores[key],"anchor-bound score")
        results[key]=actual["status"]
    summary={}
    for arm in ("H","N","O"):
        verdicts=[]
        for seed in (227,349):
            prefix=f"{seed}_{arm}_";sub={k:v for k,v in results.items() if k.startswith(prefix)}
            verdicts.append(arm_anchor(sub,[k for k in schedule if k.startswith(prefix)]))
        summary[arm]={"anchors":verdicts,"procedure":two_anchors(verdicts[0]["status"],verdicts[1]["status"])}
    return {"scope":"OFFLINE_ARITHMETIC_RECONSTRUCTION_ONLY","summary":summary,
            "full_independent_acceptance":False}
