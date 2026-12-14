"""FCP02 V02 custody, two-anchor sequence and scorer.
Trusted procedural separation only. No scientific entrypoint or execution by import.
"""
import json
import time
import hashlib
from pathlib import Path
import numpy as np
from TRIA_FCP01_CORE_V01 import require, sha, finite, margin, vec, GAMMAS, unpair, qpair
from TRIA_FCP01_SCORER_V01 import classify, predicate, validate_slot
from TRIA_FCP01_CONTROL_V01 import canonical, unpack
from TRIA_FCP02_SELECTOR_V01 import select, frozen_panel, k2_assess, choose, prospective_caps, SCALES

MANIFEST = "d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc"
COMMITMENT = "75bda5625f6cd2ce99005ae3e085cf32e0753001775ddc30bc39ab6a8a45b609"
CCC_ADMISSION = "7c0b379bd22cd98b24d17a1ff688872b907d63b47142f26b339f1a0f596c2f47"
KERNEL = "78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5"
ROSTER = {
    "train/k0-x.bin": (32768, "4c861f89beba1d41ed01768235ccf2b4c682bdc8e7614529b69872637fddb506"),
    "train/k0-y.bin": (256, "15b142298fbf3138a30997172cb48690cfe32be7f227ec79289883bca81d0fe2"),
    "train/k1-x.bin": (32768, "53bd879bda139fc5f900bfa82102a53b0bfe8b779e510478a00d341da7c5dc65"),
    "train/k1-y.bin": (256, "fc7e9cc6f7c779301f3b148d06dc343753156dccf128beb8f7d8c660ba21eeee"),
}
SLICES = {
    227: ("33d0ed2efd7d26b44393bf329180347660480e1ba2fc771b1343170a90dd9181",
          "397311f385c22915c9aec23dade8fbc9fb089f88e9ed77bee50e192fcebfe248",
          "8c65526fb3ce042ee70bee1e5147cb6a8fe9bee613ebf896698bf81712d92778"),
    349: ("66ee21ccdf3fc52f1f332248056e3299e3f8f82a88ae9defa83682d38efd8c42",
          "d4ea4af207b23d854fafa231b4c86fcfcb94d8d6be61fed1d4e8434e503cc216",
          "5663478eb41989c124bd9333485fa82143685b6e2a70cee79906e0b6922bd5ba"),
}
STEP500 = {227: "c47841dd7afd11996b48a267bb36e59f14fa3a70d791ea45e523a14aea21711a",
           349: "2ea11be1734c271f050fd7a2d9300e1f60046469a10bffffb2057f0a0552e66e"}
ORDER = (("A", 227), ("B", 349))
LIMITS = {"base": 512, "k2": 1024, "k1": 1024, "lp": 4}
SLOT_FAIL = {"NO_ROBUST_WITNESS_CANDIDATE", "ZERO_DISPLACEMENT", "ZERO_PROPOSAL"}
SLOT_UNRESOLVED = {"NUMERICAL_UNRESOLVED", "SENSITIVITY_UNRESOLVED"}

def filehash(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def member(root, name):
    p = (root / name).resolve(strict=True)
    require(p.is_relative_to(root) and p.is_file(), "frozen member path")
    return p

def pinned(root, name, digest):
    b = member(root, name).read_bytes()
    require(sha(b) == digest, "frozen pin " + name)
    return b

def slice_at(p, offset, size, digest):
    with p.open("rb") as f:
        f.seek(offset)
        raw = f.read(size)
    require(len(raw) == size and sha(raw) == digest, "W500 slice")
    return raw

def custody(icc_root):
    root = Path(icc_root).resolve(strict=True)
    require(filehash(member(root, "lc01/model.py")) == KERNEL, "kernel pin")
    frozen = (root / "diagnostics/CCC_A001_V02").resolve(strict=True)
    require(frozen == root / "diagnostics/CCC_A001_V02" and frozen.is_dir(), "frozen root")
    root = frozen
    man = json.loads(pinned(root, "manifest.json", MANIFEST))
    commit = json.loads(pinned(root, "commitment.json", COMMITMENT))
    require(len(man) == 154 and commit["audit"] == "PASS" and commit["rows"] == [512, 256]
            and commit["admission_sha256"] == CCC_ADMISSION, "frozen custody identity")
    blobs = {}
    for name, (size, digest) in ROSTER.items():
        require(man[name] == commit["train"][name] == {"bytes": size, "sha256": digest}, "roster pin")
        blobs[name] = pinned(root, name, digest)
        require(len(blobs[name]) == size, "roster bytes")
    X = np.frombuffer(blobs["train/k0-x.bin"] + blobs["train/k1-x.bin"], dtype="<f8").reshape(512, 16)
    y = np.frombuffer(blobs["train/k0-y.bin"] + blobs["train/k1-y.bin"], dtype=np.uint8)
    require(np.isin(X, (0, 1)).all() and np.isin(y, (0, 1)).all()
            and len(np.unique(X, axis=0)) == 512, "roster domain and uniqueness")
    for block in (X[:, 4:8], X[:, 8:12], X[:, 12:16]):
        require((block.sum(axis=1) == 1).all(), "onehot")
    q, left, right = X[:, 4:8].argmax(1), X[:, 8:12].argmax(1), X[:, 12:16].argmax(1)
    require((left != right).all() and np.array_equal(np.bincount(q, minlength=4), [128]*4)
            and (q[:256] < 2).all() and (q[256:] >= 2).all(), "roster group order")
    i = np.arange(512)
    operands = np.column_stack((X[i, left], X[i, right]))
    for op in range(4):
        for a in (0, 1):
            for b in (0, 1):
                labels = y[(q == op) & (operands[:, 0] == a) & (operands[:, 1] == b)]
                require(len(labels) > 0 and len(set(labels.tolist())) == 1, "label consistency")
    anchors, proof = {}, {}
    for opaque, seed in ORDER:
        prefix = str(seed) + "/S/"
        members = {}
        for leaf, size in (("states.bin", 1001*2448), ("atomic_train.bin", 1001*16384),
                           ("updates.jsonl", None)):
            name = prefix + leaf
            p = member(root, name)
            item = man[name]
            require(p.stat().st_size == item["bytes"] and (size is None or size == item["bytes"]),
                    "frozen file length " + leaf)
            members[leaf] = p
        a, b, c = SLICES[seed]
        raw = slice_at(members["states.bin"], 500*2448, 2448, a)
        vec(raw)
        k1raw = slice_at(members["atomic_train.bin"], 500*16384, 8192, b)
        k2raw = slice_at(members["atomic_train.bin"], 500*16384+8192, 8192, c)
        with members["updates.jsonl"].open("rb") as f:
            for k in range(500):
                line = f.readline()
                require(bool(line), "missing W500 journal")
            require(sha(line) == STEP500[seed], "W500 journal pin")
            step = json.loads(line)
        require(step["step"] == 500 and step["group"] == 0 and step["after"] == a
                and step["train_x"] == ROSTER["train/k0-x.bin"][1]
                and step["train_y"] == ROSTER["train/k0-y.bin"][1], "W500 journal identity")
        k1 = np.frombuffer(k1raw, dtype="<f8").reshape(256, 4)
        k2 = np.frombuffer(k2raw, dtype="<f8").reshape(256, 4)
        m1, m2 = margin(k1, y[:256]), margin(k2, y[256:])
        require(all(all(predicate(v, g) == "T" for v in m1) and
                    any(predicate(v, g) == "F" for v in m2) for g in GAMMAS), "anchor eligibility")
        anchors[opaque] = {"seed": seed, "anchor": raw, "k1_archive": k1, "k2_archive": k2,
                           "X": X, "y": y}
        proof[opaque] = {"seed": seed, "window": 500, "slice_sha256": [a, b, c],
                         "step500": step, "k1_min": float(min(m1)), "k2_min": float(min(m2))}
    return anchors, {"manifest": MANIFEST, "commitment": COMMITMENT, "kernel": KERNEL,
                     "roster": ROSTER, "anchors": proof, "exact_w500_slice_hashes_verified": True}

def read_sealed(ev, name):
    record = ev.members[name]
    raw = (ev.root / name).read_bytes()
    require(len(raw) == record["bytes"] and sha(raw) == record["sha256"], "seal readback " + name)
    return unpack(json.loads(raw))

class Calls:
    def __init__(self, ev, deadline):
        self.ev, self.deadline = ev, deadline
        self.counts = dict.fromkeys(LIMITS, 0)
        self.items = []
        self.keys = set()
        self.active = None
    def reserve(self, kind, n, opaque, slot=None, phase=None):
        require(self.active is None and kind in LIMITS and n == (1 if kind == "lp" else 256), "call identity")
        valid = {"base": slot is None and phase is None,
                 "lp": slot is None and phase in (1, 2),
                 "k2": slot in ("full", "half") and phase is None,
                 "k1": slot in ("full", "half") and phase is None}
        key = (opaque, kind, slot, phase)
        require(opaque in ("A", "B") and valid[kind] and key not in self.keys, "call schedule")
        if kind != "base":
            require((opaque, "base", None, None) in self.keys, "missing base call")
        if kind == "k1":
            require("selector_release.json" in self.ev.members, "K1 before selector release")
        else:
            require("selector_release.json" not in self.ev.members, "selector call after release")
        if phase == 2:
            require((opaque, "lp", None, 1) in self.keys, "LP phase order")
        require(time.monotonic() + (10 if kind == "lp" else 1) < self.deadline, "worker active deadline")
        require(self.counts[kind] + n <= LIMITS[kind], "call quota")
        # LP input is sealed before reserve; reserve conservative output space.
        require(self.ev.used + self.ev.reserve + (4 << 20 if kind == "lp" else 2 << 20)
                <= self.ev.limit, "pre-call artifact reserve")
        e = {"seq": len(self.items)+1, "kind": kind, "n": n, "opaque": opaque,
             "slot": slot, "phase": phase, "start_ns": time.monotonic_ns()}
        self.ev.seal("call_%03d_reserve.json" % e["seq"], e)
        self.items.append({"reserve": e})
        self.keys.add(key)
        self.counts[kind] += n
        self.active = e
    def finish(self, name=None, status="COMPLETE"):
        require(self.active is not None, "no pending call")
        e = self.active
        f = {"seq": e["seq"], "status": status, "end_ns": time.monotonic_ns(),
             "artifact": None if name is None else {"name": name, **self.ev.members[name]}}
        self.ev.seal("call_%03d_terminal.json" % e["seq"], f)
        self.items[-1]["terminal"] = f
        self.active = None

def package_for(anchor):
    # No seed, archived panel, caps, K1 or optimizer state in this object.
    return {"anchor": anchor["anchor"], "X": anchor["X"][256:].copy(),
            "y": anchor["y"][256:].copy(), "rows": list(range(256, 512))}

def run_selector(model, opaque, anchor, ev, calls, att):
    p = package_for(anchor)
    ev.seal(opaque+"_package.json", {"package": p, "package_sha256": sha(canonical(p))})
    context = {"slot": None, "phase": None}
    def reserve(kind, n):
        require(kind in ("base", "k2", "lp"), "selector call allowlist")
        calls.reserve(kind, n, opaque, context["slot"] if kind == "k2" else None,
                      context["phase"] if kind == "lp" else None)
    def seal(name, obj):
        require(time.monotonic() < calls.deadline, "active deadline")
        full = opaque+"_"+name+".json"
        ev.seal(full, obj)
        if name in ("full_slot", "half_slot"):
            context["slot"] = name.split("_")[0]
        if name in ("primary_lp_input", "secondary_lp_input"):
            context["phase"] = 1 if name.startswith("primary") else 2
        if calls.active is not None:
            active = calls.active
            expected = {"base": "base", "k2": str(active["slot"]) + "_k2_panel",
                        "lp": {1: "primary_lp_output", 2: "secondary_lp_output"}.get(active["phase"])}
            require(name == expected[active["kind"]], "call output order")
            calls.finish(full)
    result = select(model, p, reserve, seal, att)
    require(calls.active is None and read_sealed(ev, opaque+"_selection.json") == result, "selector terminal")
    return ev.members[opaque+"_selection.json"]["sha256"]

def score_anchor(model, opaque, anchor, ev, calls, release):
    require(release["selections"][opaque] == ev.members[opaque+"_selection.json"]["sha256"], "release pin")
    get = lambda name: read_sealed(ev, opaque+"_"+name+".json")
    p = get("package")
    require(p["package_sha256"] == sha(canonical(package_for(anchor)))
            and p["package_sha256"] == sha(canonical(p["package"])), "package digest")
    y, X = anchor["y"], anchor["X"]
    base = get("base")
    old = finite(base["observed"], (256, 4))
    saved = anchor["k2_archive"]
    oldm, savedm = margin(old, y[256:]), margin(saved, y[256:])
    require(np.max(np.abs(oldm-savedm)) <= 1e-9 and np.max(np.abs(old[:, 2:]-saved[:, 2:])) <= 1e-9
            and all(all(predicate(a, g) == predicate(b, g) for a,b in zip(oldm,savedm))
                    for g in GAMMAS), "sealed K2 baseline archive mismatch")
    require(np.array_equal(base["m"], oldm), "base margin binding")
    caps = get("caps")
    rebuilt, U, L = prospective_caps(base)
    require(canonical(rebuilt) == canonical(caps), "cap replay")
    direction = get("direction")
    baseline = np.vstack((anchor["k1_archive"], old))
    scores, k2records, k2cache, k1cache = {}, {}, {}, {}
    decision = get("selection")
    for scale, alpha in SCALES:
        slot, panelrec, record = get(scale+"_slot"), get(scale+"_k2_panel"), get(scale+"_k2_assessment")
        require(slot["slot_id"] == scale and slot["alpha"] == qpair(alpha)
                and slot["sha256"] == sha(slot["raw"]), "slot binding")
        require(record["slot_sha256"] == slot["sha256"] and
                record["panel_sha256"] == panelrec.get("panel_sha256"), "K2 assessment binding")
        if U == 0:
            require(direction == {"status": "ZERO_PROPOSAL"} and slot["raw"] == anchor["anchor"]
                    and slot["status"] == "ZERO_PROPOSAL" and slot["actual_norms"] == [qpair(0.),qpair(0.)],
                    "zero proposal")
        else:
            from TRIA_FCP01_CORE_V01 import candidate
            r = [unpair(v) for v in direction["r"]]
            expected = candidate(anchor["anchor"], r, unpair(direction["beta"]), alpha, U, L)
            expected["slot_id"] = scale
            require(canonical(expected) == canonical(slot), "candidate reconstruction")
            validate_slot({"anchor": anchor["anchor"], "u": caps["u"], "l": caps["l"]}, slot)
        if slot["status"] in ("ZERO_PROPOSAL", "ZERO_DISPLACEMENT"):
            require(panelrec == {"status": slot["status"]} and record["status"] == "DEFINITE_INELIGIBLE"
                    and record["gain"] is None, "zero slot record")
            score = {"status": slot["status"], "raw_gate_verdict": "NOT_EVALUATED"}
            ev.seal(opaque+"_"+scale+"_k1_panel.json", {"status": slot["status"]})
        else:
            raw = slot["raw"]
            alias = panelrec["alias_of"]
            if alias is not None:
                require(alias in k2cache and panelrec["panel"] is None and k2cache[alias][0] == raw, "K2 alias")
                k2 = k2cache[alias][1]
            else:
                k2 = finite(panelrec["panel"], (256, 4))
            require(sha(k2.astype("<f8", copy=False).tobytes()) == panelrec["panel_sha256"], "K2 panel digest")
            k2cache[scale] = (raw, k2)
            assessed = k2_assess(old, k2, y[256:])
            assessed.update({"slot_sha256": slot["sha256"], "panel_sha256": panelrec["panel_sha256"]})
            require(canonical(assessed) == canonical(record), "K2 ranking replay")
            name = opaque+"_"+scale+"_k1_panel.json"
            if raw in k1cache:
                k1, prior = k1cache[raw]
                ev.seal(name, {"panel": None, "alias_of": prior,
                               "panel_sha256": sha(k1.astype("<f8", copy=False).tobytes())})
            else:
                k1 = frozen_panel(model, raw, X[:256],
                                  lambda kind,n: calls.reserve(kind,n,opaque,scale), "k1")
                k1cache[raw] = (k1, scale)
                ev.seal(name, {"panel": k1, "alias_of": None,
                               "panel_sha256": sha(k1.astype("<f8", copy=False).tobytes())})
                calls.finish(name)
            score = classify(baseline, np.vstack((k1,k2)), y)
            score["candidate_sha256"] = slot["sha256"]
        scores[scale] = score["status"]
        k2records[scale] = record
        ev.seal(opaque+"_"+scale+"_score.json", score)
    expected = choose(k2records)
    expected["slots"] = {s: {"status": r["status"], "gain": r["gain"],
                             "slot_sha256": r["slot_sha256"], "panel_sha256": r["panel_sha256"]}
                         for s,r in k2records.items()}
    require(expected == decision, "sealed selection replay")
    chosen = decision["selected"]
    if chosen is None:
        primary = "FAIL" if decision["reason"] == "ABSTAIN_DEFINITE" else "UNRESOLVED"
    elif scores[chosen] == "ROBUST_WITNESS":
        primary = "PASS"
    elif scores[chosen] in SLOT_FAIL:
        primary = "FAIL"
    else:
        require(scores[chosen] in SLOT_UNRESOLVED, "selected verdict")
        primary = "UNRESOLVED"
    return {"seed": anchor["seed"], "primary": primary, "selected": chosen, "scores": scores,
            "reason": decision["reason"],
            "missed_witness": primary != "PASS" and "ROBUST_WITNESS" in scores.values()}

def aggregate(results, integrity):
    valid_primary = {"PASS", "FAIL", "UNRESOLVED"}
    valid_score = {"ROBUST_WITNESS"} | SLOT_FAIL | SLOT_UNRESOLVED
    if (not integrity or set(results) != {"A", "B"}
            or any(r.get("primary") not in valid_primary or set(r.get("scores", {})) != {"full", "half"}
                   or any(score not in valid_score for score in r["scores"].values())
                   or (r["primary"] == "PASS" and r["scores"].get(r.get("selected")) != "ROBUST_WITNESS")
                   for r in results.values())):
        return {"primary": "HOLD", "evidence_resolution": "INVALID_OR_INCOMPLETE", "adaptive": "HOLD"}
    a, b = [results[k] for k in ("A","B")]
    v = [a["primary"], b["primary"]]
    primary = "FAIL_SCOPED" if "FAIL" in v else "UNRESOLVED" if "UNRESOLVED" in v else "PASS_SCOPED"
    resolution = "PARTIAL_UNRESOLVED" if "UNRESOLVED" in v else "COMPLETE"
    if primary == "FAIL_SCOPED":
        adaptive = "NOT_ESTABLISHED"
    elif primary == "UNRESOLVED":
        adaptive = "UNRESOLVED"
    elif a["selected"] == b["selected"]:
        adaptive = "NOT_ESTABLISHED"
    else:
        cross = [r["scores"]["half" if r["selected"] == "full" else "full"] for r in (a,b)]
        adaptive = ("SUPPORTED_SCOPED" if all(x in SLOT_FAIL for x in cross) else
                    "NOT_ESTABLISHED" if "ROBUST_WITNESS" in cross else "UNRESOLVED")
    controls = {scale: ("PARTIAL_UNRESOLVED" if any(r["scores"][scale] in SLOT_UNRESOLVED for r in (a, b))
                        else "COMPLETE") for scale, _ in SCALES}
    return {"primary": primary, "evidence_resolution": resolution, "adaptive": adaptive,
            "control_resolution": controls, "anchors": results}

def run_assay(model, icc_root, ev, deadline, solver_attestation):
    calls = Calls(ev, deadline)
    results, failure = {}, None
    try:
        anchors, proof = custody(icc_root)
        ev.seal("custody.json", proof)
        seals = {}
        for opaque, _ in ORDER:
            seals[opaque] = run_selector(model, opaque, anchors[opaque], ev, calls, solver_attestation)
        # No selector invocation or modification after this sealed release.
        ev.seal("selector_release.json", {"selections": seals, "members": dict(ev.members),
                                         "synchronous_writers_returned": True,
                                         "os_isolation_claim": False})
        release = read_sealed(ev, "selector_release.json")
        require(release["selections"] == seals and release["synchronous_writers_returned"] is True
                and release["members"] == {k: v for k, v in ev.members.items() if k != "selector_release.json"},
                "selector release binding")
        for opaque, _ in ORDER:
            results[opaque] = score_anchor(model, opaque, anchors[opaque], ev, calls, release)
            ev.seal(opaque+"_settlement.json", results[opaque])
        require(calls.active is None and time.monotonic() < deadline and calls.counts["base"] == 512
                and all(item["terminal"]["status"] == "COMPLETE" for item in calls.items),
                "complete call ledger")
    except Exception as exc:
        failure = type(exc).__name__ + ":" + str(exc)[:1000]
        if calls.active is not None:
            try:
                calls.finish(status="FAILED")
            except Exception as sub:
                failure += "; terminal: "+str(sub)[:300]
    summary = aggregate(results, failure is None and calls.active is None)
    complete = summary["primary"] != "HOLD"
    term = {"status": "COMPLETE_PENDING_DISTINCT" if complete else "HOLD", "failure": failure,
            "summary": summary, "counts": calls.counts, "calls": calls.items,
            "logical_rows": sum(calls.counts[k] for k in ("base","k2","k1")),
            "model_batches": sum(item["reserve"]["kind"] != "lp" for item in calls.items),
            "optimizer_updates": 0, "train_test": 0, "assurance": "TRUSTED_PROCEDURAL_ONLY"}
    ev.finish(term)
    return term
