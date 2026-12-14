"""FCP02 V02: K2-only prospective selector. No paths, seed, archive or K1 input.
No execution at import; the future admitted host owns reservations and sealing.
"""
from fractions import Fraction as F
import numpy as np
from TRIA_FCP01_CORE_V01 import (
    require, finite, margin, vec, sha, f64, norms, qpair, candidate,
    search_direction, GAMMAS, EPS,
)
from TRIA_FCP01_SCORER_V01 import predicate, conjunction, implication

SCALES = (("full", F(1)), ("half", F(1, 2)))
FIELDS = {"anchor", "X", "y", "rows"}
UNRESOLVED = {"NUMERICAL_UNRESOLVED", "SENSITIVITY_UNRESOLVED"}

def validate_package(p):
    require(set(p) == FIELDS, "selector package fields")
    vec(p["anchor"])
    X = finite(p["X"], (256, 16))
    y = p["y"]
    require(y.dtype == np.uint8 and y.shape == (256,) and np.isin(y, (0, 1)).all(), "labels")
    require(p["rows"] == list(range(256, 512)), "K2 row order")
    require((X[:, 4:6] == 0).all() and (X[:, 6:8].sum(axis=1) == 1).all(), "K2 operators")

def base_and_jacobian(model, p, reserve):
    validate_package(p)
    theta = model.decode_checkpoint("B", p["anchor"])
    for a in theta.values():
        a.flags.writeable = False
    reserve("base", 256)
    z, u, cache = model._forward("B", theta, p["X"])
    require(model.checkpoint_bytes("B", theta) == p["anchor"], "base mutation")
    observed = finite(np.column_stack((z, u)), (256, 4))
    x, left, right, prob, f, _, pre, h = cache
    finite(pre, (256, theta["b"].size))
    J = np.empty((256, 306), dtype=np.float64)
    w = theta["V"][1] - theta["V"][0]
    for k in range(256):
        sign = 2 * int(p["y"][k]) - 1
        ga = sign * w * (pre[k] > 0)
        du = (ga @ theta["M"])[:2]
        dr = du[0] * left[k] + du[1] * right[k]
        dp = np.outer(dr, x[k])
        dR = prob * (dp - (prob * dp).sum(axis=1, keepdims=True))
        J[k] = np.concatenate((dR.ravel(), np.outer(ga, f[k]).ravel(), ga,
                               -sign * h[k], sign * h[k], [-sign, sign]))
    return {"J": finite(J, (256, 306)), "m": margin(observed, p["y"]),
            "observed": observed, "p": prob, "f": f, "pre": pre, "mask": (pre > 0).astype(np.uint8),
            "near_kinks": int(np.count_nonzero(abs(pre) <= 1e-9))}

def prospective_caps(base):
    J = finite(base["J"], (256, 306))
    m = finite(base["m"], (256,))
    with np.errstate(over="raise", invalid="raise", divide="raise", under="ignore"):
        weights = np.exp(-np.logaddexp(np.float64(0), m))
        total = np.zeros(306, dtype=np.float64)
        # Separate ufuncs: row-ordered RN product and RN addition, no FMA.
        for i in range(256):
            total = np.add(total, np.multiply(weights[i], J[i]))
        proposal = np.multiply(np.float64(0.01), np.divide(total, np.float64(256)))
    finite(weights, (256,))
    finite(proposal, (306,))
    U, L = norms(tuple(map(f64, proposal)))
    require((U == 0) == (L == 0), "cap zero parity")
    if U:
        require(f64(float(U)) > 0 and f64(float(L)) > 0, "rounded cap")
    return {"weights": weights, "proposal": proposal, "u": qpair(U), "l": qpair(L)}, U, L

def k2_assess(base, panel, y):
    old = margin(base, y)
    new = margin(panel, y)
    gain = float(min(new) - min(old))
    f64(gain)
    gates = []
    for g in GAMMAS:
        m = [predicate(x, g) for x in old]
        c = [predicate(x, g) for x in new]
        imp = [implication(a, b) for a, b in zip(m, c)]
        g02 = predicate(gain, g)
        g03 = conjunction(imp)
        nominal = old >= g
        gates.append({"gamma": g, "membership": m, "qualification": c, "implications": imp,
                      "nominal_membership": nominal.astype(np.uint8),
                      "nominal": [gain >= g, bool((new[nominal] >= g).all())],
                      "gates": [g02, g03], "verdict": conjunction([g02, g03])})
    v = [r["verdict"] for r in gates]
    status = ("ELIGIBLE" if v == ["T"] * 3 else "DEFINITE_INELIGIBLE" if v == ["F"] * 3
              else "NUMERICAL_UNRESOLVED" if "U" in v else "SENSITIVITY_UNRESOLVED")
    return {"status": status, "gain": gain, "gates": gates, "old_margins": old, "new_margins": new}

def choose(records):
    require(set(records) == {"full", "half"}, "selection roster")
    require(all(r["status"] in {"ELIGIBLE", "DEFINITE_INELIGIBLE"} | UNRESOLVED
                for r in records.values()), "selection status")
    eligible = [s for s, _ in SCALES if records[s]["status"] == "ELIGIBLE"]
    diff = None
    if len(eligible) == 2:
        diff = f64(records["full"]["gain"]) - f64(records["half"]["gain"])
        selected = "full" if diff > EPS else "half"
        rank = [selected, "half" if selected == "full" else "full"]
        reason = "EXACT_GAIN_DIFFERENCE_GT_EPS" if selected == "full" else "HALF_TIE_OR_GAIN"
    elif len(eligible) == 1:
        selected = eligible[0]
        rank = eligible
        reason = "ONLY_ELIGIBLE"
    else:
        selected = None
        rank = []
        reason = ("ABSTAIN_UNRESOLVED" if any(r["status"] in UNRESOLVED for r in records.values())
                  else "ABSTAIN_DEFINITE")
    return {"selected": selected, "reason": reason, "eligible_ranking": rank,
            "exact_full_minus_half": None if diff is None else qpair(diff)}

def frozen_panel(model, raw, X, reserve, kind):
    theta = model.decode_checkpoint("B", raw)
    for a in theta.values():
        a.flags.writeable = False
    reserve(kind, 256)
    z, u, _ = model._forward("B", theta, X)
    require(model.checkpoint_bytes("B", theta) == raw, "candidate mutation")
    return finite(np.column_stack((z, u)), (256, 4))

def select(model, package, reserve, seal, solver_attestation):
    """Allowed package fields only. Callback seal is write-once, no scorer feedback."""
    base = base_and_jacobian(model, package, reserve)
    seal("base", base)
    caps, U, L = prospective_caps(base)
    seal("caps", caps)
    anchor = package["anchor"]
    if U:
        r, beta = search_direction(base, U, L, None, reserve, seal, solver_attestation)
    else:
        r, beta = None, None
        seal("direction", {"status": "ZERO_PROPOSAL"})
    records = {}
    cache = {}  # One anchor only, identical roster/kernel/runtime/layout.
    for scale, alpha in SCALES:
        if U == 0:
            slot = {"raw": anchor, "sha256": sha(anchor), "alpha": qpair(alpha),
                    "actual_norms": [qpair(F(0)), qpair(F(0))], "status": "ZERO_PROPOSAL"}
        else:
            slot = candidate(anchor, r, beta, alpha, U, L)
        slot["slot_id"] = scale
        seal(scale + "_slot", slot)
        if slot["status"] in {"ZERO_PROPOSAL", "ZERO_DISPLACEMENT"}:
            record = {"status": "DEFINITE_INELIGIBLE", "gain": None, "reason": slot["status"]}
            panel_record = {"status": slot["status"]}
        else:
            raw = slot["raw"]
            if raw in cache:
                panel, alias = cache[raw]
            else:
                panel = frozen_panel(model, raw, package["X"], reserve, "k2")
                alias = None
                cache[raw] = (panel, scale)
            panel_record = {"panel": panel if alias is None else None, "alias_of": alias,
                            "panel_sha256": sha(panel.astype("<f8", copy=False).tobytes())}
            record = k2_assess(base["observed"], panel, package["y"])
        seal(scale + "_k2_panel", panel_record)
        record.update({"slot_sha256": slot["sha256"], "panel_sha256": panel_record.get("panel_sha256")})
        seal(scale + "_k2_assessment", record)
        records[scale] = record
    decision = choose(records)
    decision["slots"] = {s: {"status": r["status"], "gain": r["gain"],
                             "slot_sha256": r["slot_sha256"], "panel_sha256": r["panel_sha256"]}
                         for s, r in records.items()}
    seal("selection", decision)
    return decision
