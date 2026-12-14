"""TRIA K3 V01, prospective protocol and one bounded experiment from CP161.

K3 calibrates inherited Boolean operators to a new continuous sensor domain.
Target is table[q][2*(left >= .60)+(right >= .40)]. At the old binary
corners this agrees with the K1/K2 task. Both new cut-points differ from .50.
Three matched B306 arms per S227/S349: CP152 frozen-copy start, ICC scratch
start, and that same scratch start pretrained on the unrelated q parity task.
The parity control must score >=98% on its own new held-out panel.
Every arm uses identical K3 inputs, masked-off hold-out labels, full 306
parameters, fresh Adam .01/.9/.999/1e-8 and exactly 128 full-batch updates.
Train uses 192 distinct K3 rows. Readouts at steps 0, 8, 32, 64, 128 are
passive. Report first observed joint threshold (>=95% overall and >=90%
per operator), endpoint accuracy, and per-update learning curves at probes.
Acquisition requires inherited endpoint threshold, baseline below it, and
>=5 percentage points gain. Transfer benefit requires acquisition and either
>=5 points endpoint advantage over both controls per seed, or threshold at
an earlier probe than both with persistence to endpoint and endpoint within
one point of both. Both seeds and qualified controls required.
For joint transfer require K1 and K2 retention on fresh near-binary states:
all 768 rows per original copy at every probe, signed logit >= .04999 and
strictly correct routing. Check both original files after computing results.
Pretrain on 192 unrelated rows and 128 full-batch updates per seed. Never
use CP154 TEST, nor use any held-out panel for training, stopping or tuning.
Finite fixture, two selected seeds, one optimizer and K3 calibration only.
Caps: 1024 updates, 196608 gradient rows, 32256 scored evaluation rows,
4 MiB evidence, 100 s cooperative deadline, one experiment, zero retries.
"""
import hashlib
import json
import math
import os
import sys
import time
from itertools import permutations, product
from pathlib import Path
from types import ModuleType

START = time.monotonic()
ROOT = Path(__file__).resolve().parent
H = ROOT / "diagnostics/B306_CP154_HANDOVER_V01"
SDR = ROOT / "diagnostics/B306_SDR_BCF_HANDOVER_V01"
OUT = ROOT / "diagnostics/TRIA_KNOWLEDGE_TRANSFER_K3_V01"
PROBES = (0, 8, 32, 64, 128)
WEIGHTS = {
    227: ("A", "8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c"),
    349: ("B", "9b401efbdd3834175e7378b9a394946b5a9798ec0862cec8a256392453c918b8"),
}
MANIFEST = "7c79f4e2a34136224059281094937e99f6b910e2aa40b0cb7b002eabd37637fa"
SDR_MANIFEST = "c2cb04d488abc56ebde9f497d3a904823e9a394436f3d808c4c710f796272d9e"
TABLES = ("0010", "0111", "1101", "0001")
GAMMA = .04999
GUARD = 1e-10
for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[var] = "1"

import numpy as np


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pin(path, digest):
    raw = path.read_bytes()
    require(sha(raw) == digest, "source identity: " + path.name)
    return raw


def deadline():
    require(time.monotonic() - START < 100, "cooperative wall cap")


def wire(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()


def put(name, raw):
    deadline()
    require(sum(p.stat().st_size for p in OUT.iterdir()) + len(raw) <= 4 * 1024**2, "artifact cap")
    with (OUT / name).open("xb") as out:
        require(out.write(raw) == len(raw), "short write")
        out.flush()
        os.fsync(out.fileno())
    require((OUT / name).read_bytes() == raw, "artifact readback")
    return {"sha256": sha(raw), "bytes": len(raw)}


def validate_continuous(X):
    require(X.dtype == np.float64 and X.ndim == 2 and X.shape[1] == 16
            and len(X) and np.isfinite(X).all(), "shape or dtype")
    require(((0 < X[:, :4]) & (X[:, :4] < 1)).all(), "fresh continuous inputs")
    for block in (X[:, 4:8], X[:, 8:12], X[:, 12:16]):
        require(np.isin(block, (0., 1.)).all() and (block.sum(axis=1) == 1).all(), "onehot")
    require(not (X[:, 8:12] * X[:, 12:16]).any(), "distinct roles")


def unit(split, group, cell, coord):
    token = f"TRIA-K3-V01|{split}|{group}|{cell}|{coord}".encode()
    return (int.from_bytes(hashlib.sha256(token).digest()[:8], "big") >> 11) / 2**53


def roster(split):
    all_groups = list(product(range(4), permutations(range(4), 2)))
    rows = []
    retention = split == "retention"
    unrelated = split.startswith("parity")
    for group, (q, (i, j)) in enumerate(all_groups):
        for cell in range(16):
            a, b = divmod(cell, 4)
            if split == "k3_fit" and not (a % 2 == (group + b // 2) % 2
                                          and b % 2 == (group // 2 + a // 2) % 2):
                continue
            if split == "parity_fit" and cell >= 4:
                continue
            noise = [unit(split, group, cell, coord) for coord in range(4)]
            if retention:
                x = [noise[k] * 2**-20 + 2**-22 for k in range(4)]
                x = [1 - x[k] if (cell >> k) & 1 else x[k] for k in range(4)]
            else:
                x = [.10 + .80 * n for n in noise]
                if not unrelated:
                    shift = -.012 if split == "k3_fit" else .012
                    x[i] = (.22, .55, .65, .82)[a] + shift + .008 * (noise[i] - .5)
                    x[j] = (.18, .35, .45, .77)[b] + shift + .008 * (noise[j] - .5)
            row = x + [0.] * 12
            row[4 + q] = row[8 + i] = row[12 + j] = 1.
            rows.append(row)
    return np.asarray(rows, dtype=np.float64)


def labels(X, split):
    q = X[:, 4:8].argmax(axis=1)
    if split.startswith("parity"):
        return q % 2
    a = X[:, :4][np.arange(len(X)), X[:, 8:12].argmax(axis=1)]
    b = X[:, :4][np.arange(len(X)), X[:, 12:16].argmax(axis=1)]
    ta, tb = (.50, .50) if split == "retention" else (.60, .40)
    cells = 2 * (a >= ta).astype(int) + (b >= tb)
    return np.asarray([int(TABLES[op][cell]) for op, cell in zip(q, cells)])


def score(X, prediction, split):
    q_list = X[:, 4:8].argmax(axis=1)
    y = labels(X, split)
    sign = 2 * y - 1
    delta = prediction[:, 1] - prediction[:, 0]
    margin = sign * delta
    target_routes = np.column_stack(((X[:, :4] * X[:, 8:12]).sum(axis=1),
                                     (X[:, :4] * X[:, 12:16]).sum(axis=1)))
    route_margin = (2 * (target_routes >= .5) - 1) * (prediction[:, 2:] - .5)
    ok = margin > 0
    if split == "retention":
        ok = (margin >= GAMMA + GUARD) & (route_margin > GUARD).all(axis=1)
    groups = []
    for q in range(4):
        mask = q_list == q
        groups.append({"n": int(mask.sum()), "correct": int(ok[mask].sum()),
                       "min_signed_logit": float(margin[mask].min()),
                       "min_route_margin": float(route_margin[mask].min()),
                       "guard_rows": int((mask & ((abs(margin-GAMMA) <= GUARD)
                                         | (abs(route_margin) <= GUARD).any(axis=1))).sum())
                                     if split == "retention" else 0})
    # Separate scalar check against sealed logits and raw inputs.
    scalar = 0
    for x, (z0, z1, r0, r1) in zip(X.tolist(), prediction.tolist()):
        q, i, j = x[4:8].index(1.), x[8:12].index(1.), x[12:16].index(1.)
        if split.startswith("parity"):
            target = q % 2
        else:
            ca, cb = (.5, .5) if split == "retention" else (.60, .40)
            target = int(TABLES[q][2 * int(x[i] >= ca) + int(x[j] >= cb)])
        signed = (z1 - z0) if target else (z0 - z1)
        if split == "retention":
            passed = signed >= GAMMA + GUARD and all(
                (r - .5 if x[k] >= .5 else .5 - r) > GUARD for r, k in [(r0, i), (r1, j)])
        else:
            passed = signed > 0
        scalar += int(passed)
    require(scalar == int(ok.sum()) == sum(g["correct"] for g in groups), "self score parity")
    require(np.isfinite(prediction).all(), "nonfinite predictions")
    return {"n": len(X), "correct": scalar, "ties": int((delta == 0).sum()), "by_q": groups}


def enough(s):
    return s["correct"] * 100 >= s["n"] * 95 and all(
        g["correct"] * 100 >= g["n"] * 90 for g in s["by_q"])


def finalize(scores):
    results = {}
    for seed in WEIGHTS:
        curves = {arm: [scores[f"{seed}/{arm}/{step}/k3_eval"] for step in PROBES]
                  for arm in ("inherited", "scratch", "unrelated")}
        first = {arm: next((step for ix, step in enumerate(PROBES)
                            if all(map(enough, curve[ix:]))), None)
                 for arm, curve in curves.items()}
        accuracies = {arm: [s["correct"]/s["n"] for s in curve] for arm, curve in curves.items()}
        own = accuracies["inherited"]
        acquired = not enough(curves["inherited"][0]) and enough(curves["inherited"][-1]) and own[-1] - own[0] >= .05
        start = first["inherited"]
        qualified = scores[f"{seed}/unrelated/128/parity_eval"]
        qualified = qualified["correct"] * 100 >= qualified["n"] * 98
        endpoint = all(own[-1] - accuracies[arm][-1] >= .05 for arm in ("scratch", "unrelated"))
        earlier = start is not None and all(
            (first[arm] is None or start < first[arm]) and own[-1] >= accuracies[arm][-1] - .01
            for arm in ("scratch", "unrelated"))
        retention_scores = [scores[f"{seed}/inherited/{s}/retention"] for s in PROBES]
        retained = all(r["correct"] == r["n"] for r in retention_scores)
        results[str(seed)] = {"acquired": acquired, "advantage": acquired and qualified and (endpoint or earlier),
                              "absolute_endpoint_advantage": endpoint, "earlier_probe_advantage": earlier,
                              "unrelated_qualified": qualified, "retained": retained, "first_sustained_probe": first,
                              "baseline_retention_pass": retention_scores[0]["correct"] == retention_scores[0]["n"]}
    if not all(r["unrelated_qualified"] for r in results.values()):
        status = "UNRESOLVED_CONTROL"
    elif all(r["advantage"] and r["retained"] for r in results.values()):
        status = "SUPPORTED_SCOPED_JOINT_TRANSFER"
    elif all(r["advantage"] for r in results.values()):
        status = "ADVANTAGE_WITHOUT_JOINT_RETENTION"
    else:
        status = "JOINT_TRANSFER_NOT_ESTABLISHED"
    return status, results


def main():
    require(len(sys.argv) == 2, "exact source digest expected")
    pin(Path(__file__), sys.argv[1])
    core = json.loads(pin(H / "manifest.json", MANIFEST))["members"]
    sdr = json.loads(pin(SDR / "manifest.json", SDR_MANIFEST))["members"]
    knowledge = [path for path in sdr if "/knowledge/" in path or path.startswith("knowledge/")]
    require(len(knowledge) == 10, "47 inherited IDs, 10 lineage files")
    for path in sorted(knowledge):
        pin(SDR / path, sdr[path]["sha256"])
    draw = "historical/private/draw.json"
    require(tuple(json.loads(pin(H / draw, core[draw]["sha256"]))["tables"]) == TABLES, "table lineage")
    core_path = "ICC_source/lc01/model.py"
    soft_path = "ICC_source/lc01/cp01.py"
    binary = pin(H / core_path, core[core_path]["sha256"])
    model = ModuleType("tria_b306_continuous_training")
    exec(compile(binary, core_path, "exec"), model.__dict__)
    original_validate = model.validate_x
    model.validate_x = validate_continuous
    import ast
    from threadpoolctl import threadpool_info
    cp01 = ast.parse(pin(H / soft_path, core[soft_path]["sha256"]))
    funcs = [node for node in cp01.body if isinstance(node, ast.FunctionDef) and node.name == "soft_forward"]
    require(len(funcs) == 1, "soft reference")
    ns = {"require": require}
    exec(compile(ast.Module(body=funcs, type_ignores=[]), soft_path, "exec"), ns)
    pools = threadpool_info()
    require(pools and all(pool["num_threads"] == 1 for pool in pools), "single BLAS thread")
    frozen = {seed: pin(H / "CP152" / (name + "_state.bin"), digest)
              for seed, (name, digest) in WEIGHTS.items()}
    panels = {split: roster(split) for split in ("k3_fit", "k3_eval", "parity_fit", "parity_eval", "retention")}
    require({k: len(x) for k, x in panels.items()} ==
            {"k3_fit": 192, "k3_eval": 768, "parity_fit": 192, "parity_eval": 768, "retention": 768}, "row quotas")
    seen = set()
    for X in panels.values():
        validate_continuous(X)
        keys = {x.astype("<f8").tobytes() for x in X}
        require(len(keys) == len(X) and seen.isdisjoint(keys), "roster isolation")
        seen |= keys
    try:
        original_validate(panels["retention"])
    except ValueError:
        pass
    else:
        raise RuntimeError("historical binary domain overlap")

    # Assert exact CP01 soft forward parity on existing planned step-zero readouts,
    # using a small slice within the same batch as a reference QA calculation.
    OUT.mkdir()
    members = {}
    scope = {"parent_checkpoint": 161, "knowledge_ids": 47, "source_sha256": sys.argv[1],
             "cp157_manifest": MANIFEST, "cp161_sdr_manifest": SDR_MANIFEST,
             "inherited_weight_sha256": {str(k): v[1] for k, v in WEIGHTS.items()},
             "steps": list(PROBES), "python": sys.version.split()[0], "numpy": np.__version__,
             "blas_threads": [p["num_threads"] for p in pools],
             "k3_thresholds": [.60, .40], "test_cp154_reruns": 0, "attempt": 1, "retries": 0}
    members["scope.json"] = put("scope.json", wire(scope))
    for split, X in panels.items():
        name = split + "_x.bin"
        members[name] = put(name, X.astype("<f8").tobytes())

    predictions = bytearray()
    states = bytearray()
    index = []
    losses = {}
    counts = {"updates": 0, "gradient_rows": 0, "eval_rows": 0, "qa_reference_rows": 0}

    def predict(seed, arm, step, split, theta):
        X = panels[split]
        z, u = model.forward("B", theta, X)
        if arm == "inherited" and step == 0 and split == "k3_eval":
            zr, ur = ns["soft_forward"](np, model, "B", theta, X[:16])
            require(np.allclose(z[:16], zr, atol=2e-12, rtol=0)
                    and np.allclose(u[:16], ur, atol=2e-15, rtol=0), "CP01 forward parity")
            counts["qa_reference_rows"] += 16
        block = np.column_stack((z, u)).astype("<f8").tobytes()
        raw = model.checkpoint_bytes("B", theta)
        index.append({"key": f"{seed}/{arm}/{step}/{split}", "offset": len(predictions),
                      "rows": len(X), "pred_sha256": sha(block), "state_offset": len(states),
                      "state_sha256": sha(raw)})
        predictions.extend(block)
        states.extend(raw)
        counts["eval_rows"] += len(X)

    def train(seed, arm, initial, fit, observed):
        X = panels[fit]
        y = labels(X, fit)
        theta = model.decode_checkpoint("B", initial)
        m = {k: np.zeros_like(a) for k, a in theta.items()}
        v = {k: np.zeros_like(a) for k, a in theta.items()}
        beta1_power, beta2_power = 1., 1.
        trace = []
        for step in range(129):
            deadline()
            for split in observed:
                if step in PROBES and (split != "parity_eval" or step == 128):
                    predict(seed, arm, step, split, theta)
            if step == 128:
                break
            require(counts["updates"] < 1024, "update cap")
            loss, grad = model.loss_gradient("B", theta, X, y)
            trace.append(loss)
            beta1_power *= .9
            beta2_power *= .999
            for k in theta:
                m[k] = .9 * m[k] + (1. - .9) * grad[k]
                v[k] = .999 * v[k] + (1. - .999) * grad[k]**2
                theta[k] -= .01 * (m[k] / (1. - beta1_power)) / (np.sqrt(v[k] / (1. - beta2_power)) + 1e-8)
            counts["updates"] += 1
            counts["gradient_rows"] += len(X)
        losses[f"{seed}/{arm}/{fit}"] = trace
        return model.checkpoint_bytes("B", theta)

    for seed in WEIGHTS:
        scratch = model.checkpoint_bytes("B", model.initialize("B", seed))
        unrelated = train(seed, "unrelated", scratch, "parity_fit", ("parity_eval",))
        require(scratch != unrelated and frozen[seed] not in (scratch, unrelated), "distinct starts")
        for arm, start in (("inherited", frozen[seed]), ("scratch", scratch), ("unrelated", unrelated)):
            observed = ("k3_eval", "retention") if arm == "inherited" else ("k3_eval",)
            final = train(seed, arm, start, "k3_fit", observed)
            require(start != final, "no-op K3 trajectory")
    require(counts == {"updates": 1024, "gradient_rows": 196608,
                       "eval_rows": 32256, "qa_reference_rows": 32}, "observed counts")

    # All forecast bytes, states and fit traces are sealed before hold-out scoring.
    members["predictions.bin"] = put("predictions.bin", predictions)
    members["states.bin"] = put("states.bin", states)
    members["index.json"] = put("index.json", wire(index))
    members["fit_losses.json"] = put("fit_losses.json", wire(losses))
    members["prediction_release.json"] = put("prediction_release.json", wire({"members": members, "counts": counts}))
    sealed = pin(OUT / "predictions.bin", members["predictions.bin"]["sha256"])
    sealed_states = pin(OUT / "states.bin", members["states.bin"]["sha256"])
    scores = {}
    for row in index:
        deadline()
        key = row["key"]
        split = key.rsplit("/", 1)[1]
        region = sealed[row["offset"]:row["offset"] + row["rows"] * 32]
        require(sha(region) == row["pred_sha256"], "prediction index")
        require(sha(sealed_states[row["state_offset"]:row["state_offset"] + 2448]) == row["state_sha256"], "state index")
        require(key not in scores, "duplicate observation")
        scores[key] = score(panels[split], np.frombuffer(region, dtype="<f8").reshape(-1, 4), split)
    indexed = {row["key"]: row["state_sha256"] for row in index}
    for seed, (name, digest) in WEIGHTS.items():
        require(indexed[f"{seed}/inherited/0/k3_eval"] == digest, "inherited start")
        require(indexed[f"{seed}/unrelated/128/parity_eval"] == indexed[f"{seed}/unrelated/0/k3_eval"], "pretrained start")
        pin(H / "CP152" / (name + "_state.bin"), digest)
    verdict, results = finalize(scores)
    members["scores.json"] = put("scores.json", wire(scores))
    term = {"verdict": verdict, "per_seed": results, "counts": counts, "scope": scope,
            "members": members, "elapsed_s": round(time.monotonic()-START, 6),
            "old_test_accesses": 0, "old_weights_sha256_verified_before_and_after": True,
            "self_qa": ["47-ID lineage bindings", "roster disjointness and quotas", "CP01 forward parity",
                        "forecast and state raw readback", "scalar/vector score agreement",
                        "exact inherited and unrelated start bytes"],
            "limitations": ["K3 is a continuous-domain sensor calibration of inherited operators",
                            "two selected seeds; same task and optimizer; no generalization across tasks",
                            "q-parity pretraining is simpler and source training history is unmatched",
                            "same 192 rows repeated; probe differences measure updates, not sample efficiency",
                            "new K1/K2 retention panel is near-binary and scored only at fixed probes"]}
    info = put("terminal.json", wire(term))
    print(json.dumps({"verdict": verdict, "per_seed": results, "counts": counts,
                      "terminal_sha256": info["sha256"], "terminal": str(OUT.relative_to(ROOT) / "terminal.json")},
                     sort_keys=True))


if __name__ == "__main__":
    main()
