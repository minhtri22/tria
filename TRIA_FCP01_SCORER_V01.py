"""I05 functional adjudication and raw-only alias. No entrypoint."""
import numpy as np
from TRIA_FCP01_CORE_V01 import (F, GAMMAS, EPS, require, f64, finite, margin, sha,
                                   norms, displacement, unpair)

def predicate(x,g):
    d=f64(x)-f64(g)
    return "T" if d>EPS else "F" if d< -EPS else "U"

def conjunction(values):
    v=list(values)
    return "F" if "F" in v else "U" if "U" in v else "T"

def implication(m,c):
    if m=="F" or c=="T":return "T"
    if m=="T" and c=="F":return "F"
    return "U"

def classify(baseline,panel,y):
    old=margin(baseline,y); new=margin(panel,y)
    require(len(old)==512,"full TRAIN")
    gain=float(min(new[256:])-min(old[256:]))
    gates=[]
    for g in GAMMAS:
        m=[predicate(x,g) for x in old[256:]]
        c=[predicate(x,g) for x in new[256:]]
        p1=[predicate(x,g) for x in new[:256]]
        imp=[implication(a,b) for a,b in zip(m,c)]
        nominal_q=old[256:]>=g
        nominal=[bool((new[:256]>=g).all()),gain>=g,bool((new[256:][nominal_q]>=g).all())]
        tri=[conjunction(p1),predicate(gain,g),conjunction(imp)]
        value=conjunction(tri)
        verdict={"T":"PASS","F":"FAIL","U":"NUMERICAL_UNRESOLVED"}[value]
        gates.append({"gamma":g,"nominal":nominal,"nominal_membership":nominal_q.astype(np.uint8),
                      "definite_membership":[x=="T" for x in m],"possible_membership":[x!="F" for x in m],
                      "membership":m,"qualification":c,"K1_predicates":p1,"implications":imp,
                      "gates":tri,"verdict":verdict})
    vals=[r["verdict"] for r in gates]
    result=("ROBUST_WITNESS" if vals==["PASS"]*3 else
            "NO_ROBUST_WITNESS_CANDIDATE" if vals==["FAIL"]*3 else
            "NUMERICAL_UNRESOLVED" if "NUMERICAL_UNRESOLVED" in vals else "SENSITIVITY_UNRESOLVED")
    return {"status":result,"gates":gates,"old_margins":old,"new_margins":new,
            "gain":gain,"correct":(new>0).astype(np.uint8),"ties":(new==0).astype(np.uint8)}

def arm_anchor(slots,expected,integrity=True):
    witnesses=[key for key,val in slots.items() if val=="ROBUST_WITNESS"]
    if not integrity or set(slots)!=set(expected) or any(v in ("HOLD","INVALID","NUMERICAL_HOLD") for v in slots.values()):
        return {"status":"HOLD","witnesses":witnesses}
    if witnesses:return {"status":"PASS_SCOPED","witnesses":witnesses}
    if any(v in ("NUMERICAL_UNRESOLVED","SENSITIVITY_UNRESOLVED") for v in slots.values()):
        return {"status":"UNRESOLVED","witnesses":[]}
    require(all(v in ("NO_ROBUST_WITNESS_CANDIDATE","ZERO_DISPLACEMENT") for v in slots.values()),"slot verdict")
    return {"status":"FAIL_SCOPED","witnesses":[]}

def two_anchors(a,b):
    v=[a,b]
    if "HOLD" in v or "INVALID" in v:return "HOLD"
    if "UNRESOLVED" in v:return "UNRESOLVED"
    require(all(x in ("PASS_SCOPED","FAIL_SCOPED") for x in v),"anchor verdict")
    return "PASS_SCOPED" if all(x=="PASS_SCOPED" for x in v) else "FAIL_SCOPED"

def validate_slot(anchor,slot):
    require(sha(slot["raw"])==slot["sha256"],"candidate bytes")
    u,l=norms(displacement(anchor["anchor"],slot["raw"]))
    require(u<=unpair(anchor["u"]) and l<=unpair(anchor["l"]),"candidate cap")
    require(slot["actual_norms"]==[[str(x.numerator),str(x.denominator)] for x in (u,l)],"actual norms")
    expected="ZERO_DISPLACEMENT" if u==0 else "SEALED_NONZERO"
    require(slot["status"]==expected,"zero slot")
    return expected

def panel_for_slot(model,anchor,slot,runtime_key,raw_cache,reserve):
    status=validate_slot(anchor,slot)
    if status=="ZERO_DISPLACEMENT":
        return {"status":status,"raw_gate_verdict":"NOT_EVALUATED"}
    # Identity includes exact roster bytes, row order, kernel/runtime fingerprint.
    key=(slot["raw"],anchor["X"].astype("<f8",copy=False).tobytes(),anchor["y"].tobytes(),
         tuple(range(512)),runtime_key)
    if key in raw_cache:
        prior=raw_cache[key]
        return {"panel":prior["panel"],"pre":prior["pre"],"alias_of":prior["slot_id"]}
    theta=model.decode_checkpoint("B",slot["raw"])
    reserve("candidate",512)
    z,u,cache=model._forward("B",theta,anchor["X"])
    require(model.checkpoint_bytes("B",theta)==slot["raw"],"candidate mutation")
    panel=finite(np.column_stack((z,u)),(512,4))
    pre=finite(cache[6],(512,32)).copy()
    record={"panel":panel,"pre":pre,"slot_id":slot["slot_id"]}
    raw_cache[key]=record
    return {"panel":panel,"pre":pre,"alias_of":None}

def score_from_panel(anchor,slot,panel_record,k1,k2):
    if validate_slot(anchor,slot)=="ZERO_DISPLACEMENT":
        require(panel_record["status"]=="ZERO_DISPLACEMENT","zero record")
        return {"status":"ZERO_DISPLACEMENT","raw_gate_verdict":"NOT_EVALUATED"}
    panel=finite(panel_record["panel"],(512,4))
    pre=finite(panel_record["pre"],(512,32))
    result=classify(anchor["baseline"],panel,anchor["y"])
    oldpre=np.vstack((k1["pre"],k2["pre"]))
    J=np.vstack((k1["J"],k2["J"]))
    delta=np.array([float(x) for x in displacement(anchor["anchor"],slot["raw"])])
    predicted=result["old_margins"]+J@delta
    require(np.isfinite(predicted).all(),"surrogate finite")
    route_ties=(panel[:,2:]==0.5).any(axis=1)
    route_correct=((panel[:,2:]>0.5)==anchor["operands"]).all(axis=1)&~route_ties
    result.update({"slot_id":slot["slot_id"],"anchor_seed":anchor["seed"],
                   "alias_of":panel_record["alias_of"],"panel_sha256":sha(panel.astype("<f8",copy=False).tobytes()),
                   "pre_sha256":sha(pre.astype("<f8",copy=False).tobytes()),
                   "route_ties":route_ties.astype(np.uint8),"route_correct":route_correct.astype(np.uint8),
                   "activation_changes":((pre>0)!=(oldpre>0)).astype(np.uint8),
                   "surrogate_errors":result["new_margins"]-predicted,
                   "original_witness_margins":result["new_margins"][anchor["witness"]],
                   "operators":{str(q):{"correct":int(result["correct"][anchor["q"]==q].sum()),
                                        "minimum":float(result["new_margins"][anchor["q"]==q].min()),
                                        "qualified":[int((result["new_margins"][anchor["q"]==q]>=g).sum()) for g in GAMMAS]}
                                for q in range(4)}})
    return result
