"""CP188 source-domain functional preservation V02. Arity correction and qualification gate.

Extends the exact CP186 sparse feasibility runner. Only the K3 acquisition
constraint changes. Both seeds qualify and lock targets before either solve.
"""
import hashlib,json,sys,time,os,io,ast,inspect
from pathlib import Path
from types import ModuleType
from fractions import Fraction
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","BLIS_NUM_THREADS"):os.environ[k]="1"
import numpy as np
import scipy
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
R=Path(__file__).resolve().parent
P=R/"diagnostics/TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01"
V01=R/"diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V01"
QROOT=R/"diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_QUALIFICATION_V02"
O=R/"diagnostics/TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V02"
FAO=R/"diagnostics/TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_V01"
FTG=R/"diagnostics/TRIA_K3_FUNCTIONAL_TRANSFER_GEOMETRY_LOCALIZATION_V01"
DESIGN_SHA="21d62f09f7ca41ec5ff30cc84dfa6c80e5440670d201e418b13c970091547746"
A=R/"diagnostics/TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01"
J=R/"diagnostics/TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01"
T=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01"
F=R/"diagnostics/TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_V01"
C=R/"diagnostics/TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01"
START=time.monotonic()
G=.04999+1e-10;TOL=1e-8
def req(ok,m):
    if not ok:raise RuntimeError(m)
def sha(x):return hashlib.sha256(x).hexdigest()
def pin(path,h):
    x=path.read_bytes();req(sha(x)==h,"pin "+str(path));return x
def mod(path,h,name):
    m=ModuleType(name);m.__file__=str(path);exec(compile(pin(path,h),str(path),"exec"),m.__dict__);return m

DELTA = 1e-6
LEFT_LEVELS = (.22, .55, .65, .82)
RIGHT_LEVELS = (.18, .35, .45, .77)


def source_boxes(fit, labels, table):
    from itertools import permutations, product

    fit_keys = []
    observer_keys = []
    lower = np.full((192, 2, 4), .10)
    upper = np.full_like(lower, .90)
    for group, (q, (left, right)) in enumerate(product(range(4), permutations(range(4), 2))):
        for cell in range(16):
            a, b = divmod(cell, 4)
            key = q, left, right, a, b
            observer_keys.append(key)
            if a % 2 != (group + b // 2) % 2 or b % 2 != (group // 2 + a // 2) % 2:
                continue
            i = len(fit_keys)
            fit_keys.append(key)
            nominal = np.array([LEFT_LEVELS[a], RIGHT_LEVELS[b]])
            lower[i, :, [left, right]] = nominal[:, None] + [-.016, .008]
            upper[i, :, [left, right]] = nominal[:, None] + [-.008, .016]
            row = fit[i]
            req(tuple(block.argmax() for block in (row[4:8], row[8:12], row[12:16])) == key[:3],
                "sealed fit semantic order")
            lo_bits = lower[i, :, [left, right]] >= np.array([.60, .40])[:, None]
            hi_bits = upper[i, :, [left, right]] >= np.array([.60, .40])[:, None]
            req(np.array_equal(lo_bits, hi_bits), "source label constant")
            req(all(int(table[q][2 * int(a) + int(b)]) == labels[i] for a, b in lo_bits.T),
                "source label parity")
    req(len(fit_keys) == len(set(fit_keys)) == 192, "source inventory")
    req(((lower[:, 0] <= fit[:, :4]) & (fit[:, :4] <= upper[:, 0])).all(), "fit inside F")
    req((lower < upper).all() and lower.min() >= 0 and upper.max() <= 1, "source geometry")
    index = {key: i for i, key in enumerate(fit_keys)}
    transfer_map = np.array([index.get(key, -1) for key in observer_keys])
    return lower, upper, fit_keys, transfer_map


def sealed_cache(theta, X, prediction):
    # Reconstruct algebraic intermediates from sealed output routes.
    x, q, left, right = np.split(X, 4, axis=1)
    exp = np.exp(theta["R"] - theta["R"].max(axis=1, keepdims=True))
    P = exp / exp.sum(axis=1, keepdims=True)
    u = prediction[:, 2:]
    routed = x @ P.T
    expected = np.column_stack(((routed * left).sum(1), (routed * right).sum(1)))
    req(np.max(np.abs(u - expected)) <= 1e-10, "sealed route algebra")
    features = np.column_stack((u, q))
    pre = features @ theta["M"].T + theta["b"]
    hidden = np.maximum(0, pre)
    z = prediction[:, :2]
    req(np.max(np.abs(z - (hidden @ theta["V"].T + theta["d"]))) <= 1e-10,
        "sealed readout algebra")
    return z, u, (x, left, right, P, features, None, pre, hidden)


def box_baseline(theta, envelope, fit, labels, cache, lower, upper):
    x, left, right, P, features, _, pre, hidden = cache[2]
    roles = np.column_stack((left.argmax(1), right.argmax(1)))
    M = theta["M"][:, :2]
    H = np.einsum("jt,itk->ijk", M, P[roles])
    dl, dh = lower - x[:, None, :], upper - x[:, None, :]
    low = pre[:, None] + np.minimum(H[:, None] * dl[:, :, None], H[:, None] * dh[:, :, None]).sum(3)
    high = pre[:, None] + np.maximum(H[:, None] * dl[:, :, None], H[:, None] * dh[:, :, None]).sum(3)
    active, inactive = low > 0, high <= 0
    stable = (active | inactive).all(2)
    C = envelope["C"][:, None, :]
    hlow, hhigh = np.maximum(0, low), np.maximum(0, high)
    jac = np.einsum("isj,ijk->isk", active * C, H)
    affine = envelope["m"][:, None] + np.minimum(jac * dl, jac * dh).sum(2)
    affine_high = envelope["m"][:, None] + np.maximum(jac * dl, jac * dh).sum(2)
    change0 = C * (hlow - hidden[:, None])
    change1 = C * (hhigh - hidden[:, None])
    bound = np.where(stable, affine, envelope["m"][:, None] + np.minimum(change0, change1).sum(2))
    bound_high = np.where(stable, affine_high,
                          envelope["m"][:, None] + np.maximum(change0, change1).sum(2))
    req(all(np.isfinite(a).all() for a in (bound, bound_high, low, high)), "finite source bounds")
    req((bound <= bound_high + TOL).all(), "source bound order")
    req((bound[:, 0] <= envelope["m"] + TOL).all(), "F lower at fit")
    req((bound_high[:, 0] >= envelope["m"] - TOL).all(), "F upper at fit")

    # Independent analytical extremum check using the 16 signed affine endpoint choices.
    from itertools import product
    corners = np.array(list(product((False, True), repeat=4)))
    endpoints = np.where(corners[None, None], dh[:, :, None], dl[:, :, None])
    signed = envelope["m"][:, None, None] + np.einsum("isk,isck->isc", jac, endpoints)
    req(np.max(np.abs(signed.min(2) - affine)) <= TOL and
        np.max(np.abs(signed.max(2) - affine_high)) <= TOL, "stable affine endpoint identity")
    return dict(bound=bound, upper=bound_high, active=active, inactive=inactive, stable=stable,
                low=low, high=high, hmid=(hlow + hhigh) / 2, hrad=(hhigh - hlow) / 2,
                dl=dl, dh=dh, roles=roles, P=P, M=M, C=C[:, 0], sign=2 * labels - 1,
                Hcap=(4 + np.abs(M).sum(1) / 2) * envelope["step"] + envelope["step"]**2,
                f=features, Ju=envelope["Ju"][:, :, :16], endpoints=endpoints)


def box_coefficients(box, i, s, U):
    """Return the affine increment and minimal hinge rows in normalized LP coordinates."""
    lower, upper = box["dl"][i, s], box["dh"][i, s]
    route = box["P"][box["roles"][i]]
    gradient_delta = route[:, :, None] * (np.eye(4)[None] - route[:, None, :])

    def max_abs(a):
        lo = np.minimum(a * lower, a * upper).sum(-1)
        hi = np.maximum(a * lower, a * upper).sum(-1)
        return np.maximum(np.abs(lo), np.abs(hi))

    q, d = max_abs(gradient_delta), max_abs(route)
    corners = box["endpoints"][i, s]
    req(np.max(np.abs(q - np.abs(gradient_delta @ corners.T).max(2))) <= TOL and
        np.max(np.abs(d - np.abs(route @ corners.T).max(1))) <= TOL, "source derivative endpoints")
    increment = np.zeros(613)
    hinges = []
    sign = box["sign"][i]
    increment[304:306] = [-sign * U, sign * U]
    for j, signed_weight in enumerate(box["C"][i]):
        hmid, hrad = box["hmid"][i, s, j], box["hrad"][i, s, j]
        increment[[240 + j, 272 + j]] = [-sign * U * hmid, sign * U * hmid]
        increment[[546 + j, 578 + j]] = -U * (hrad + box["Hcap"][j])
        if not signed_weight:
            continue
        M = box["M"][j]
        T = np.zeros(613)
        T[:16] = U * (M @ box["Ju"][i])
        offset = 16 + 6 * j
        T[offset:offset + 6] = U * box["f"][i]
        T[208 + j] = U
        spread = np.zeros_like(T)
        for slot, role in enumerate(box["roles"][i]):
            ix = 306 + 4 * role
            spread[ix:ix + 4] += U * abs(M[slot]) * q[slot]
            spread[306 + offset + slot] = U * d[slot]
        spread[612] = (abs(M).sum() / 2 + 1) * U**2
        A, Z = T - spread, T + spread
        if box["active"][i, s, j]:
            if signed_weight > 0:
                increment += signed_weight * A
            else:
                increment += signed_weight * Z
                hinges.append((-A, -box["low"][i, s, j], signed_weight))
        elif box["inactive"][i, s, j]:
            if signed_weight < 0:
                hinges.append((Z, box["high"][i, s, j], signed_weight))
        elif signed_weight > 0:
            hinges.append((-A, 0., -signed_weight))
        else:
            hinges.append((Z, 0., signed_weight))
    req(all(offset <= 0 and weight < 0 for _, offset, weight in hinges), "zero minimal hinges")
    return increment, hinges


def box_increment(box, D, U):
    """Independent postround calculation with minimal physical auxiliaries."""
    v = np.abs(D)
    r = v[:16].max()
    change = np.zeros_like(box["bound"])
    route_v = v[:16].reshape(4, 4)
    dM = D[16:208].reshape(32, 6)
    vM = np.abs(dM[:, :2])
    delta_V = D[272:304] - D[240:272]
    abs_V = v[272:304] + v[240:272]
    for i, roles in enumerate(box["roles"]):
        P = box["P"][roles]
        corners = box["endpoints"][i]
        g = P[:, :, None] * (np.eye(4)[None] - P[:, None, :])
        q = np.abs(np.einsum("tkd,scd->stkc", g, corners)).max(axis=3)
        d = np.abs(np.einsum("td,scd->stc", P, corners)).max(axis=2)
        M = box["M"]
        T = M @ (box["Ju"][i] @ D[:16]) + dM @ box["f"][i] + D[208:240]
        spread = (q * route_v[roles]).sum(2) @ np.abs(M).T + d @ vM.T
        spread += (np.abs(M).sum(1) / 2 + 1) * U * r
        A, Z = T - spread, T + spread
        c = box["C"][i]
        active, inactive = box["active"][i], box["inactive"][i]
        active_low = np.where(c >= 0, c * A, c * (Z + np.maximum(0, -box["low"][i] - A)))
        inactive_low = np.where(c >= 0, 0., c * np.maximum(0, box["high"][i] + Z))
        unstable_low = np.where(c >= 0, -c * np.maximum(0, -A), c * np.maximum(0, Z))
        relu = np.where(active, active_low, np.where(inactive, inactive_low, unstable_low))
        readout = box["sign"][i] * delta_V * box["hmid"][i] - abs_V * (box["hrad"][i] + box["Hcap"])
        change[i] = (relu + readout).sum(1) + box["sign"][i] * (D[305] - D[304])
    req(np.isfinite(change).all(), "finite source increments")
    return change


def certificate_counts(bounds):
    positive = bounds > 0
    return {"boxes": int(positive.sum()), "unions": int(positive.all(1).sum())}


def main():

    global O
    req(len(sys.argv) in (3,4), "digest + explicit mode")
    qual = sys.argv[2] == "--qualify-only"
    req((qual and len(sys.argv)==3) or (sys.argv[2]=="--execute" and len(sys.argv)==4), "explicit mode")
    own = pin(Path(__file__), sys.argv[1])
    pin(R/"TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_FEASIBILITY_V01.py","40a00d1c1dee6575fa5abda1b3fa2f7bb90c1e45913a4813b249070934c49029")
    frozen={"scope.json":"917b19c4d96a64fb3fda7fb87fb51b137b8203b9a9eaa585385e25424c035221",
        "domain_geometry.bin":"2fb1ae3f68e21383351b59372d7701148633b45d6804b630169d23bda19f01cf",
        "source_geometry.bin":"bb2d5fc01df7d2c74030ca785a145851d7fe2b8e38cb5f771146f3d9ef3cff94",
        "fit.bin":"b36378ea70ef4bbf9f6b4daff6609e971af50941c4b81e5e7a3b9089483822d0",
        "reference.bin":"4e36d2cbe2223f82d5f490ecc35b27b6db101c25cb7f46f36b83c0b21692ff6e"}
    def frozen_check():
        req({p.name for p in V01.iterdir()}==set(frozen),"V01 inventory unchanged")
        for n,h in frozen.items():pin(V01/n,h)
    frozen_check()
    tree=ast.parse(own)
    defs=[n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=="build"]
    calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="build"]
    req(len(defs)==len(calls)==1 and len(defs[0].args.args)==len(calls[0].args)==10 and not calls[0].keywords,"build arity static check")
    qreceipt=None
    if qual:O=QROOT
    else:
        qreceipt=json.loads(pin(QROOT/"terminal.json",sys.argv[3]))
        req(qreceipt["verdict"]=="STATIC_QUALIFICATION_PASS" and qreceipt["source"]==sys.argv[1] and qreceipt["design"]==DESIGN_SHA and all(v==0 for v in qreceipt["counts"].values()),"qualification admission binding")
        for n,rec in qreceipt["members"].items():req(len(pin(QROOT/n,rec["sha256"]))==rec["bytes"],"qualification artifact")

    pin(R / "TRIA_K3_SOURCE_DOMAIN_FUNCTIONAL_PRESERVATION_SCIENTIFIC_DESIGN_V01_VI.md", DESIGN_SHA)
    pin(R / "TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_FEASIBILITY_V01.py",
        "23a78a9b4dcce6f50ec464d3bdf5bd4eaa372966af7143d1f4b1ee97cb7e9eaa")
    pin(R / "TRIA_K3_FUNCTIONAL_TRANSFER_GEOMETRY_LOCALIZATION_V01.py",
        "7984d1db975ec4543a1b0957ad258405a03c37790a7ed3b0b54b04607fcdca6f")
    pin(R / "TRIA_K3_FUNCTIONAL_TRANSFER_GEOMETRY_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md",
        "926add799592d8d96b66a97c3aae9c944972485648c20fbef5dedfd670a709d0")
    fao_terminal = json.loads(pin(FAO / "terminal.json",
        "e2c3ebe121c0c7e388773d0dbe2869ddffd9e553ca1e007377a1cd480534b302"))
    fao_raw = {name: pin(FAO / name, rec["sha256"]) for name, rec in fao_terminal["members"].items()}
    req(len(fao_raw) == 41 and all(len(raw) == fao_terminal["members"][name]["bytes"]
                                   for name, raw in fao_raw.items()), "CP186 inventory")
    fao_release = json.loads(fao_raw["candidate_release.json"])
    req(len(fao_release["members"]) == 32 and all(fao_terminal["members"][name] == rec
        for name, rec in fao_release["members"].items()), "CP186 release")
    pin(FTG / "terminal.json", "6015a492aa0c4ace621b3eaa322d51255dfe2c6f035e1757ee5c6ae10de58886")
    pin(R/"TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_SCIENTIFIC_DESIGN_V01_VI.md","91f127e59b5b2b08d23d68e93fb0228241b05b7f1ec3928edf3203b5c096160c")
    pin(R/"TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","b419d2e02f1a61904fd57bf61f8099affc2f72676ca6159ff66d06478c2b864f")
    pin(R/"TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01.py","61a54820b7124698b0528e3cfbbf6195dfe88472bb575cf77209281a41982ff1")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_V01.py","b258f91920087436b856551ce1dc6afedc20b984266b337d67d6e2c60a88c6ab")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","2f5c3e23be2a215d1884ddcf2f4487744e4e41bd46a84d501ee0ad3be98c7803")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_AWARE_PRESERVATION_SCIENTIFIC_DESIGN_V01_VI.md","8d3ce93cabfe8d21803c4dba09928cb508e0498a3b56867d81373b727d3d658c")
    pin(R/"TRIA_K3_CURVATURE_AWARE_MULTI_STEP_TRANSFER_V01.py","8c58e1047afa12fdea97ce313dfaf51dc66babcd3f0164e4a479c926e7d20506")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_V01.py","160525f65d2febf891b854b6ae120a560de5cef8189539a67c75ca715a62529c")
    pin(R/"TRIA_K3_RETENTION_DOMAIN_MARGIN_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","d43514bc9cbaa43a7399c4eb3dd9b3bd7c8c74d348b60aab193231c9f3728def")
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_V01.py","ea00ae88603131fd4827118406ee73eeeed4cc343659340652e8b277072f9b7b")
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_FEASIBILITY_SCIENTIFIC_LINEAGE_V01_VI.md","940ce65ef2392a51ab800592c89d12cf1ed751067c167af3880d2b872afd3091")
    pin(R/"TRIA_K3_CURVATURE_AWARE_OBJECTIVE_SCIENTIFIC_DESIGN_V01_VI.md","6f0ccab57f2dc9567a4e76b6305db2201b9b3856995b92263c556181c2b5d36d")
    pin(R/"TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION_SCIENTIFIC_LINEAGE_V01_VI.md","81f407a5b45b92de761db1833b9c5a1d32e5fef7fbd5e41d03617f437504c0d5")
    pin(R/"TRIA_K3_ACTIVATION_AWARE_MULTI_STEP_TRANSFER_V01.py","955359b6e3c3e4d6b6f9bf79656d383554821c470afff0ce57fe220432b4f382")
    b=mod(R/"TRIA_KNOWLEDGE_TRANSFER_K3_V01.py","2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529","base")
    core=mod(R/"TRIA_FCP01_CORE_V01.py","f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da","fcp")
    model=mod(b.H/"ICC_source/lc01/model.py","78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5","model")
    model.validate_x=b.validate_continuous;req(scipy.__version__=="1.17.1","solver version")
    if qual:
        def forbidden(*args,**kwargs):raise RuntimeError("QUALIFICATION ONLY: model/solver/candidate forbidden")
        model._forward=forbidden
        core.candidate=forbidden
    solve=forbidden if qual else linprog
    parent=json.loads(pin(P/"terminal.json","3728fadfa022ab81300e3e0e33638024276b1472cec365225aa47b4a1a7a9b53"))
    raw={n:pin(P/n,v["sha256"]) for n,v in parent["members"].items()}
    req(len(raw)==113 and all(len(x)==parent["members"][n]["bytes"] for n,x in raw.items()),"inventory")
    req(all(parent["members"][k]==v for k,v in json.loads(raw["trajectory_release.json"])["members"].items()),"release")
    def ar(n,shape):return np.frombuffer(raw[n],dtype="<f8").reshape(shape)
    fit=ar("fit.bin",(192,16));ref=ar("reference.bin",(768,16));fy=b.labels(fit,"k3_fit");ry=b.labels(ref,"retention")
    cp=json.loads(pin(C/"terminal.json","3d6ed2ae44542d202c4e0cd780d15875058292fcf14041fa4660a0a6bd95b7ea"))
    cr={n:pin(C/n,v["sha256"]) for n,v in cp["members"].items()}
    req(len(cr)==32 and all(len(x)==cp["members"][n]["bytes"] for n,x in cr.items()) and cp["verdict"]=="PASS_SCOPED","CP176 inventory")
    release=json.loads(cr["candidate_release.json"])
    req(all(cp["members"][k]==v for k,v in release["members"].items()) and release["eligible"]==[227,349],"CP176 release")
    req(cr["fit.bin"]==raw["fit.bin"] and cr["reference.bin"]==raw["reference.bin"],"same data")
    tp=json.loads(pin(T/"terminal.json","5d60498608a79e3f565473ad82d271e30e4aa11ce58259899b52ea7fd516b90f"))
    tr={n:pin(T/n,v["sha256"]) for n,v in tp["members"].items()}
    req(len(tr)==156 and all(len(x)==tp["members"][n]["bytes"] for n,x in tr.items()),"CP178 inventory")
    rel=json.loads(tr["trajectory_release.json"])
    req(len(rel["members"])==119 and all(tp["members"][k]==v for k,v in rel["members"].items()),"CP178 release")
    dp=json.loads(pin(F/"terminal.json","4270291ae1b6aa60a810656cca1bd0af761f3bf8f1c10705c3b682d682826a0c"))
    dr={n:pin(F/n,v["sha256"]) for n,v in dp["members"].items()}
    req(all(len(x)==dp["members"][n]["bytes"] for n,x in dr.items()) and dp["model_calls"]==0,"CP179 inventory")
    req(tr["fit.bin"]==raw["fit.bin"] and tr["reference.bin"]==raw["reference.bin"],"same data")
    ap=json.loads(pin(A/"terminal.json","c820c8d800921749211443e91be89702e980223fb92da754ff139a250920388f"))
    ar0={n:pin(A/n,v["sha256"]) for n,v in ap["members"].items()}
    req(len(ar0)==39 and all(len(x)==ap["members"][n]["bytes"] for n,x in ar0.items()) and ap["verdict"]=="PASS_SCOPED","CP182 inventory")
    al=json.loads(ar0["candidate_release.json"]);req(len(al["members"])==30 and all(ap["members"][k]==v for k,v in al["members"].items()),"CP182 release")
    jp=json.loads(pin(J/"terminal.json","f48717f4b337bd1f6a243cafdad40096624efc82cd711b4fd9d1ea670f7a700e"))
    jr={n:pin(J/n,v["sha256"]) for n,v in jp["members"].items()}
    req(len(jr)==2 and all(len(x)==jp["members"][n]["bytes"] for n,x in jr.items()) and jp["model_calls"]==0,"CP184 inventory")
    req(ar0["fit.bin"]==raw["fit.bin"] and ar0["reference.bin"]==raw["reference.bin"],"CP182 same data")
    def roster(split):
        def unit(s,g,c,k):return (int.from_bytes(hashlib.sha256(f"TRIA-K3-SDF-V01|{s}|{g}|{c}|{k}".encode()).digest()[:8],"big")>>11)/2**53
        b.unit=unit;return b.roster(split)
    D=R/"diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01"
    dt=json.loads(pin(D/"terminal.json","e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52"))
    def original_pins():
        for seed,(name,h) in b.WEIGHTS.items():
            pin(b.H/"CP152"/(name+"_state.bin"),h);pin(R/"diagnostics/SSP_DORMANT_READOUT_ACQUISITION_V01"/(name+"_state.bin"),h)
    original_pins();O.mkdir();members={}
    def put(n,data):
        req(time.monotonic()-START<95,"deadline")
        req(sum(v["bytes"] for v in members.values())+len(data)<=128*1024**2,"artifact cap")
        with (O/n).open("xb") as f:f.write(data);f.flush();os.fsync(f.fileno())
        req((O/n).read_bytes()==data,"readback");members[n]={"bytes":len(data),"sha256":sha(data)}
    def save(n,v):put(n,b.wire(v))
    def arr(n,v):put(n,np.asarray(v,dtype="<f8").tobytes())
    # All box geometry derived from reference, not observer.
    bits=ref[:,:4]>=.5;lo=2**-22;hi=lo+2**-20
    low=np.where(bits,1-hi,lo);high=np.where(bits,1-lo,hi)
    dl=ref[:,:4]-low;dh=high-ref[:,:4]
    req((dl>=0).all() and (dh>=0).all(),"reference inside box")
    rho=np.maximum(dl,dh).max(1)
    rs=2*np.column_stack(((ref[:,:4]*ref[:,8:12]).sum(1)>=.5,(ref[:,:4]*ref[:,12:16]).sum(1)>=.5))-1
    lam=np.where(rs>0,dl.max(1)[:,None],dh.max(1)[:,None])
    req((rho<=2**-20).all() and (lam>=0).all(),"domain geometry")
    def keys(X):
        return [tuple([int(x[4:8].argmax()),int(x[8:12].argmax()),int(x[12:16].argmax())]+list(map(int,x[:4]>=.5))) for x in X]
    def lip(theta,U):
        w=abs(theta["V"][1]-theta["V"][0]);a=abs(theta["M"][:,:2]).sum(1)
        v=np.zeros(306);v[16:208].reshape(32,6)[:,:2]=w[:,None]
        v[240:272]=a+2*U;v[272:304]=a+2*U
        return float(w@a),v
    def domain(re,d,U,K0,kvec):
        B,Q=recompute(re,d,U);Kbar=K0+float(kvec@abs(d))
        return B,Q,B-rho*Kbar,Q-lam.ravel(),Kbar
    save("scope.json", {"parent": 188, "design": DESIGN_SHA, "source": sys.argv[1], "mode":sys.argv[2],
                        "knowledge_ids_inherited": 77, "max_LP": 2, "max_rows": 9984,
                        "max_commits": 0, "max_new_candidates": 2, "chord_error": 1e-4,
                        "segment_cap": 512, "nnz_cap": 2500000, "artifact_cap": 134217728,
                        "functional_clearance": DELTA, "CE_secondary": True, "tol": TOL,
                        "observer_salt": "TRIA-K3-SDF-V01", "no_retry": True})
    arr("fit.bin", fit)
    arr("reference.bin", ref)
    arr("domain_geometry.bin", np.column_stack((rho, lam)))
    counts={"LP":0,"model_rows":0,"batches":0,"commits":0}
    def fw(theta,X):
        req(not qual,"qualification model guard")
        req(counts["model_rows"]+len(X)<=9984,"forward budget")
        counts["model_rows"]+=len(X);counts["batches"]+=1
        return model._forward("B",theta,X)
    def margins(z,y):return (2*y-1)*(z[:,1]-z[:,0])
    def ce(m):return np.logaddexp(0,-m)
    def jac(theta,X,y,cached):
        z,u,(x,l,r,p,f,_,pre,h)=cached
        sign=2*y-1;w=theta["V"][1]-theta["V"][0]
        J=np.empty((len(X),306));U=np.zeros((len(X),2,306))
        rs=2*np.column_stack(((x*l).sum(axis=1)>=.5,(x*r).sum(axis=1)>=.5))-1
        for k in range(len(X)):
            ga=sign[k]*w*(pre[k]>0)
            du=(ga@theta["M"])[:2]
            dr=du[0]*l[k]+du[1]*r[k];dp=np.outer(dr,x[k])
            dR=p*(dp-(p*dp).sum(axis=1,keepdims=True))
            J[k]=np.concatenate((dR.ravel(),np.outer(ga,f[k]).ravel(),ga,-sign[k]*h[k],sign[k]*h[k],[-sign[k],sign[k]]))
            for j,role in enumerate((l[k],r[k])):
                dp=np.outer(role,x[k]);U[k,j,:16]=(rs[k,j]*p*(dp-(p*dp).sum(axis=1,keepdims=True))).ravel()
        return margins(z,y),J,(rs*(u-.5)).reshape(-1),U.reshape(-1,306),int(np.count_nonzero(abs(pre)<=1e-9))

    def envelope(theta,X,y,cache,U):
        m,J,br,RU,_=jac(theta,X,y,cache)
        rs=2*np.column_stack(((X[:,:4]*X[:,8:12]).sum(1)>=.5,(X[:,:4]*X[:,12:16]).sum(1)>=.5))-1
        Ju=RU.reshape(len(X),2,306)*rs[:,:,None]
        M=theta["M"];w=theta["V"][1]-theta["V"][0];C=(2*y-1)[:,None]*w
        f=cache[2][4];a=cache[2][6];mask=a>0;sgn=2*mask.astype(float)-1;ms=abs(M[:,:2]).sum(1)
        E=(ms*.5+1)*U*U;H=U*(abs(f).sum(1)[:,None]+1)+ms[None,:]*U/2+U*U
        risk=(C<0)&(abs(a)<=H+1e-12)
        return dict(m=m,J=J,br=br,RU=RU,Ju=Ju,M=M,C=C,f=f,a=a,mask=mask,sgn=sgn,E=E,H=H,risk=risk,step=U)
    def recompute(e,D,U):
        rr=float(abs(D[:16]).max());E=e["E"]*(rr/U)
        T=(e["Ju"][:,:,:16]@D[:16])@e["M"][:,:2].T
        T+=e["f"]@D[16:208].reshape(32,6).T+D[208:240]
        hinge=np.maximum(0,-e["sgn"]*(e["a"]+T)+E)*e["risk"]
        loss1=(abs(e["C"])*e["mask"]*E).sum(1)
        loss2=(abs(e["C"])*hinge).sum(1)
        loss3=e["H"]@(abs(D[240:272])+abs(D[272:304]))
        return e["m"]+e["J"]@D-loss1-loss2-loss3,e["br"]+e["RU"]@D-U*rr/2
    def mesh(m,lo,hi):
        knots=sorted(set([float(lo),float(m),float(hi)]+([0.] if lo<0<hi else [])))
        segments=[]
        def split(l,h):
            k=min(abs(l),abs(h)) if l*h>0 else 0.
            exp=float(np.exp(-k));curv=exp/(1+exp)**2
            if curv*(h-l)**2/8>1e-4:
                mid=l+(h-l)/2;req(l<mid<h,"mesh resolution")
                split(l,mid);split(mid,h)
            else:
                req(len(segments)<512,"segment cap")
                vl,vh=float(ce(l)),float(ce(h))
                slope=(vh-vl)/(h-l);segments.append((l,h,slope,vl-slope*l))
        for l,h in zip(knots,knots[1:]):split(l,h)
        req(segments and all(np.isfinite(x).all() for x in segments),"mesh finite")
        ss=np.array(segments);req((np.diff(ss[:,2])>=-TOL).all() and (ss[:,2]<=TOL).all(),"chord slope")
        req(abs(float((ss[:,2]*m+ss[:,3]).max())-float(ce(m)))<=TOL,"anchor interpolation")
        return ss
    def chord(meshes,B):
        out=[]
        for ss,m in zip(meshes,B):
            req(ss[0,0]-TOL<=m<=ss[-1,1]+TOL,"chord domain")
            out.append(float((ss[:,2]*m+ss[:,3]).max()))
        out=np.array(out);req(float((ce(B)-out).max())<=TOL,"chord sound")
        return out
    def build(fe,re,U,L,K0,kvec,protected,box,floors,target):
        # Same normalized D,v,r as CP170. New hinge variables only for fit.
        ri,rj=np.nonzero(re["risk"]);fi,fj=np.nonzero(fe["risk"])
        nr,nf=len(ri),len(fi);fstart=613+nr;bstart=fstart+nf;estart=bstart+192;n=estart+192
        rows=[];cols=[];vals=[];rhs=[]
        def row(terms,lim):
            k=len(rhs)
            for col,value in terms:
                if value:rows.append(k);cols.append(int(col));vals.append(float(value))
            rhs.append(float(lim))
        for j in range(306):
            for sign in (1,-1):row([(j,sign),(306+j,-1)],0)
        row([(306+j,1.) for j in range(306)],L/U)
        for j in range(16):
            for sign in (1,-1):row([(j,sign),(612,-1.)],0)
        def mrow(e,i,ii,jj,start,extra=()):
            out=list(enumerate(-U*e["J"][i]))+[(612,float(np.sum(abs(e["C"][i])*e["mask"][i]*e["E"])))]
            for j in range(32):out.extend(((546+j,U*e["H"][i,j]),(578+j,U*e["H"][i,j])))
            out.extend((start+k,abs(e["C"][i,jj[k]])) for k in np.flatnonzero(ii==i))
            return out+list(extra)
        def hinges(e,ii,jj,start):
            for k,(i,j) in enumerate(zip(ii,jj)):
                s=e["sgn"][i,j];T=e["M"][j,:2]@e["Ju"][i,:,:16]
                terms=list(enumerate(-s*U*T))+[(16+6*j+l,-s*U*v) for l,v in enumerate(e["f"][i])]+[(208+j,-s*U),(612,e["E"][j]),(start+k,-1.)]
                row(terms,s*e["a"][i,j])
        nz=np.flatnonzero(kvec)
        for i in range(768):
            extra=[(306+j,rho[i]*U*kvec[j]) for j in nz]
            row(mrow(re,i,ri,rj,613,extra),re["m"][i]-G-1e-6-rho[i]*K0)
        for i in range(1536):row(list(enumerate(-U*re["RU"][i]))+[(612,U*U/2)],re["br"][i]-1e-6-lam.ravel()[i])
        hinges(re,ri,rj,613);hinges(fe,fi,fj,fstart)
        A=np.minimum(U*abs(fe["J"]).sum(1),L*abs(fe["J"]).max(1))
        Tmax=U*(abs(fe["f"]).sum(1)[:,None]+1)+abs(fe["M"][:,:2]).sum(1)[None,:]*U/2
        PP=(abs(fe["C"])*fe["mask"]*fe["E"]).sum(1)+(abs(fe["C"])*fe["risk"]*np.maximum(0,-abs(fe["a"])+Tmax+fe["E"])).sum(1)+2*U*fe["H"].sum(1)
        pad=1e-9*(1+abs(fe["m"])+A+PP);lo=fe["m"]-A-PP-pad;hi=fe["m"]+A+pad
        meshes=[]
        for i in range(192):
            row(mrow(fe,i,fi,fj,fstart,[(bstart+i,1.)]),fe["m"][i])
            ss=mesh(fe["m"][i],lo[i],hi[i]);meshes.append(ss)
            for l,h,k,v in ss:row([(bstart+i,k),(estart+i,-1.)],-v)
        req(np.array_equal(box_increment(box, np.zeros(306), U), np.zeros((192, 2))),
            "independent zero increment")
        # A deterministic in-budget perturbation exercises coefficient signs without a solve.
        probe = np.sin(np.arange(306) + 1) * min(U / 4, L / 306)
        scaled_probe = np.r_[probe, abs(probe), abs(probe[:16]).max()] / U
        independent = box_increment(box, probe, U)
        n_base = n
        rows_base = len(rhs)
        acquisition = []
        tested = []
        for i, s in zip(*np.nonzero(floors > 0)):
            increment, terms = box_coefficients(box, i, s, U)
            req(len(terms) <= 32 and np.isfinite(increment).all(), "component shape")
            predicted = float(increment @ scaled_probe)
            nonzero = np.flatnonzero(increment)
            main = [(col, -increment[col]) for col in nonzero]
            for coefficient, offset, weight in terms:
                cols_here = np.flatnonzero(coefficient)
                req(len(cols_here) + 1 <= 64 and np.isfinite(coefficient).all(), "hinge sparsity")
                predicted += weight * max(0., float(coefficient @ scaled_probe) + offset)
                row([(col, coefficient[col]) for col in cols_here] + [(n, -1.)], -offset)
                main.append((n, -weight))
                n += 1
            tested.append(abs(predicted - independent[i, s]))
            if i == target and box["bound"][i, s] < floors[i, s]:
                acquisition.append(len(rhs))
            req(len(main) <= 645, "component sparsity")
            row(main, box["bound"][i, s] - floors[i, s])
        req(acquisition and max(tested) <= TOL, "acquisition zero and independent coefficient parity")
        req(n - n_base <= 12288 and len(rhs) - rows_base <= 12672, "CP188 size caps")
        req(sum(k >= rows_base for k in rows) <= 1034112, "CP188 added nnz cap")
        mat = coo_matrix((vals, (rows, cols)), shape=(len(rhs), n)).tocsr()
        mat.eliminate_zeros()
        lim = ([(-1., 1.)] * 306 + [(0., 1.)] * 307 + [(0., None)] * (nr + nf)
               + list(zip(lo, hi)) + [(0., None)] * (192 + n - n_base))
        objective = np.zeros(n)
        objective[estart:estart + 192] = 1 / 192
        req(not objective[n_base:].any(), "hinges excluded from CE")
        rhs = np.array(rhs)
        req(mat.nnz <= 2500000 and np.isfinite(mat.data).all() and np.isfinite(rhs).all(), "overall sparse cap")
        zero = np.zeros(n)
        zero[bstart:estart] = fe["m"]
        zero[estart:estart + 192] = ce(fe["m"])
        residual = mat @ zero - rhs
        preservation = np.ones(len(rhs), dtype=bool)
        preservation[acquisition] = False
        zero_residual = float(residual[preservation].max())
        req(zero_residual <= TOL and np.flatnonzero(residual > TOL).tolist() == acquisition,
            "zero feasible except acquisition")
        for i in protected:
            k = bstart + i
            low, high = lim[k]
            lim[k] = (max(low, min(float(fe["m"][i]), DELTA)), high)
        req(all((l is None or l <= v) and (h is None or v <= h) for v, (l, h) in zip(zero, lim)),
            "zero within preservation variable bounds")
        return mat, rhs, objective, lim, meshes, {
            "shape": list(mat.shape), "nnz": int(mat.nnz), "new_aux": n - n_base,
            "new_rows": len(rhs) - rows_base, "zero_preservation_max_residual": zero_residual,
            "zero_acquisition_residuals": residual[acquisition].tolist(),
            "max_coefficient_probe_error": max(tested),
            "chords": sum(map(len, meshes)), "max_segments": max(map(len, meshes))}
    def panel(c):return np.column_stack((c[0],c[1]))
    def measure(X,p,split):
        sc=b.score(X,p,split);return {"CE":float(ce(margins(p[:,:2],b.labels(X,split))).mean()),"correct":sc["correct"],"by_q":sc["by_q"]}
    def transitions(X,p0,p1,split):
        y=b.labels(X,split);qq=X[:,4:8].argmax(1)
        m0=margins(p0[:,:2],y);m1=margins(p1[:,:2],y)
        a=m0>0;c=m1>0
        def tally(mask):
            return {"CC":int((mask&a&c).sum()),"WC":int((mask&~a&c).sum()),"CW":int((mask&a&~c).sum()),"WW":int((mask&~a&~c).sum())}
        out={"all":tally(np.ones(len(X),bool)),"by_q":{str(i):tally(qq==i) for i in range(4)},"by_label":{str(i):tally(y==i) for i in (0,1)},"WC_rows":np.flatnonzero(~a&c).tolist(),"CW_rows":np.flatnonzero(a&~c).tolist()}
        if split=="k3_eval":
            seen=[]
            for g in range(48):
                for cell in range(16):
                    u,v=divmod(cell,4);seen.append(u%2==(g+v//2)%2 and v%2==(g//2+u//2)%2)
            seen=np.asarray(seen)
            out["fit_cell_seen"]=tally(seen);out["fit_cell_unseen"]=tally(~seen)
        return out
    def score_observers():
        obs = roster("k3_eval")
        ret = roster("retention")
        seen = set()
        for pack in (raw, cr, tr, ar0, fao_raw):
            for name in ("fit.bin", "reference.bin", "k3_observer.bin", "retention_observer.bin"):
                frozen = pack[name]
                seen.update(frozen[i:i + 128] for i in range(0, len(frozen), 128))
        histories = (
            ("TRIA_KNOWLEDGE_TRANSFER_K3_V01", "1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e", None),
            ("TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01", "11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2", None),
            ("TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01", "e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52",
             ("fit.bin", "ref.bin", "observer.bin", "retention.bin")),
            ("TRIA_K3_ACTIVATION_AWARE_DIRECTION_FEASIBILITY_V01", "69194e7917e003aed2576a6ef8146b11b471d2bb7bea19e8ebeaf3922cbb64fc",
             ("fit.bin", "reference.bin", "k3_observer.bin", "retention_observer.bin")),
        )
        for name, digest, kinds in histories:
            path = R / "diagnostics" / name
            manifest = json.loads(pin(path / "terminal.json", digest))
            for member, record in manifest["members"].items():
                if member in kinds if kinds is not None else member.endswith("_x.bin"):
                    frozen = pin(path / member, record["sha256"])
                    seen.update(frozen[i:i + 128] for i in range(0, len(frozen), 128))
        for X in (obs, ret):
            b.validate_continuous(X)
            rows = {x.astype("<f8").tobytes() for x in X}
            req(len(rows) == 768 and not rows & seen, "fresh observer disjointness")
            seen |= rows
        req(keys(ref) == keys(ret) and len(set(keys(ref))) == 768, "retention semantic pairing")
        req((ret[:, :4] >= low).all() and (ret[:, :4] <= high).all(), "retention inside domain")
        arr("k3_observer.bin", obs)
        arr("retention_observer.bin", ret)
        represented = np.flatnonzero(transfer_map >= 0)
        mapped = transfer_map[represented]
        coords = obs[represented, :4]
        req(len(represented) == 192 and len(set(mapped)) == 192, "observer represented-cell inventory")
        req(((coords >= lower[mapped, 1]) & (coords <= upper[mapped, 1])).all(), "represented observer within O")
        req(np.array_equal(b.labels(obs, "k3_eval")[represented], fy[mapped]), "observer source label")
        for index, fit_index in zip(represented, mapped):
            row = obs[index]
            req(tuple(block.argmax() for block in (row[4:8], row[8:12], row[12:16])) ==
                keys_fit[fit_index][:3], "observer semantic cell roles")
        for z, (base, new, sm, sq, DB, DQ, before, after) in model_states.items():
            rec = results[z]
            observer = {}
            preds = {}
            margin_all = {}
            for tag, state, certs in (("anchor", base, before), ("candidate", new, after)):
                th = model.decode_checkpoint("B", state)
                po, pr = panel(fw(th, obs)), panel(fw(th, ret))
                arr(z + "_" + tag + "_K3_prediction.bin", po)
                arr(z + "_" + tag + "_retention_prediction.bin", pr)
                preds[tag] = po
                mo = margins(po[:, :2], b.labels(obs, "k3_eval"))
                margin_all[tag] = mo
                certified_observer = certs[mapped, 1] > 0
                cert_values = certs[mapped[certified_observer], 1]
                certified_margins = mo[represented[certified_observer]]
                observer[tag] = {
                    "K3": measure(obs, po, "k3_eval"), "retention": measure(ret, pr, "retention"),
                    "certified_sample_count": int(certified_observer.sum()),
                    "K3_certified_bound_breaches": int((certified_margins < cert_values - TOL).sum()),
                    "K3_certified_sign_breaches": int((certified_margins <= 0).sum()),
                }
                if tag == "candidate":
                    mr = margins(pr[:, :2], ry)
                    route = (rs * (pr[:, 2:] - .5)).ravel()
                    rec["fresh_reference_domain_breaches"] = int((mr < DB - TOL).sum() + (mr < sm - TOL).sum())
                    rec["fresh_reference_route_breaches"] = int((route < DQ - TOL).sum() + (route < sq - TOL).sum())
            transfer = transitions(obs, preds["anchor"], preds["candidate"], "k3_eval")
            prior_protected = np.zeros(len(obs), dtype=bool)
            prior_protected[represented] = before[mapped, 1] > 0
            cw = (margin_all["anchor"] > 0) & (margin_all["candidate"] <= 0)
            rec.update({
                "observer": observer, "transfer": transfer,
                "observer_losses_inside_protected": int((cw & prior_protected).sum()),
                "observer_losses_outside_protected": int((cw & ~prior_protected).sum()),
                "retention_pass": all(x["retention"]["correct"] == 768 and not x["K3_certified_bound_breaches"]
                                      and not x["K3_certified_sign_breaches"] for x in observer.values())
                                  and not rec["fresh_reference_domain_breaches"]
                                  and not rec["fresh_reference_route_breaches"],
                "strict_transfer": transfer["all"]["WC"] >= 1 and transfer["all"]["CW"] == 0,
            })

    b.validate_continuous(fit)
    b.validate_continuous(ref)
    req(sha(ar0["fit.bin"]) == "b36378ea70ef4bbf9f6b4daff6609e971af50941c4b81e5e7a3b9089483822d0"
        and sha(ar0["reference.bin"]) == "4e36d2cbe2223f82d5f490ecc35b27b6db101c25cb7f46f36b83c0b21692ff6e",
        "exact CP182 inputs")
    lower, upper, keys_fit, transfer_map = source_boxes(fit, fy, b.TABLES)
    arr("source_geometry.bin", np.stack((lower, upper), axis=-1))
    qualification = {}
    plan = {}
    results = {}
    model_states = {}
    terminal_limits = [
        "one attempt, at most one LP per seed, no trajectory or architecture change",
        "source geometry for 192 represented K3 cells only; two disjoint boxes per cell",
        "real-arithmetic sufficient bounds with FP64 checks",
        "observer is scored only after the candidate-release seal",
    ]

    def finish(verdict, local, transfer):
        original_pins();frozen_check()
        if qual:req(all(v==0 for v in counts.values()),"qualification counters")
        req(counts["LP"] <= 2 and counts["model_rows"] <= 9984 and counts["commits"] == 0, "budget")
        save("terminal.json", {
            "parent": 188, "source": sys.argv[1], "design": DESIGN_SHA, "verdict": verdict,
            "joint_local": local, "joint_transfer": transfer, "results": results, "counts": counts,
            "qualification": qualification, "members": dict(members), "limits": terminal_limits,
        })
        print(json.dumps({"terminal_sha256": members["terminal.json"]["sha256"], "verdict": verdict,
                          "counts": counts, "results": results}, sort_keys=True, allow_nan=False))

    exact_anchor = {
        "227": "806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1",
        "349": "6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804",
    }
    for z, anchor_sha in exact_anchor.items():
        base = ar0[z + "_candidate.bin"]
        req(sha(base) == anchor_sha, "exact CP182 anchor")
        pf = np.frombuffer(ar0[z + "_fit_prediction.bin"], dtype="<f8").reshape(192, 4)
        pr = np.frombuffer(ar0[z + "_reference_prediction.bin"], dtype="<f8").reshape(768, 4)
        th = model.decode_checkpoint("B", base)
        d0 = pin(D / (z + "_base_state.bin"), dt["members"][z + "_base_state.bin"]["sha256"])
        ad = pin(D / (z + "_adam_state.bin"), dt["members"][z + "_adam_state.bin"]["sha256"])
        U, L = core.norms(core.displacement(d0, ad))
        uf, lf = float(U), float(L)
        req([uf, lf] == ap["results"][z]["solver"]["caps"], "inherited physical caps")
        fc, rc = sealed_cache(th, fit, pf), sealed_cache(th, ref, pr)
        fe, re = envelope(th, fit, fy, fc, uf), envelope(th, ref, ry, rc, uf)
        K0, kvec = lip(th, uf)
        box = box_baseline(th, fe, fit, fy, fc, lower, upper)
        points = np.flatnonzero(fe["m"] > 0)
        certified = box["bound"] > 0
        exact_bad = box["stable"] & (box["bound"] <= 0)
        eligible = np.flatnonzero((fe["m"] > 0) & exact_bad.any(1))
        fit_exact_bad = int(((fe["m"] > 0) & exact_bad[:, 0]).sum())
        req(len(points) == 172 and fit_exact_bad == {"227": 17, "349": 12}[z], "CP187 exact fit parity")
        if not len(eligible):
            qualification[z] = {"status": "NO_ELIGIBLE_TARGET"}
            continue
        deficit = box["bound"].min(1)
        target = int(eligible[np.argmax(deficit[eligible])])
        floors = np.where(certified, np.minimum(box["bound"], DELTA), 0.)
        floors[target] = DELTA
        zeroB, zeroQ = re["m"] - rho*K0, re["br"] - lam.ravel()
        req(zeroB.min() >= G + DELTA - TOL and zeroQ.min() >= DELTA - TOL, "preservation at zero")
        req(abs(float(zeroB.min()) - ap["results"][z]["check"]["static_min"]) <= TOL,
            "CP180 static domain parity")
        req(len(inspect.signature(build).parameters)==10,"runtime signature")
        mat, rhs, objective, lim, meshes, info = build(
            fe, re, uf, lf, K0, kvec, points, box, floors, target)
        info.update({
            "status": "STATIC_PASS", "anchor": anchor_sha, "K0": K0, "caps": [uf, lf],
            "exact_caps": [[str(cap.numerator), str(cap.denominator)] for cap in (U, L)],
            "zero_domain_min": float(zeroB.min()), "zero_route_min": float(zeroQ.min()),
            "target": target, "target_key": list(keys_fit[target]), "target_label": int(fy[target]),
            "target_anchor_margin": float(fe["m"][target]),
            "target_anchor_box_bounds": box["bound"][target].tolist(),
            "target_stable": box["stable"][target].tolist(), "eligible": eligible.tolist(),
            "points": points.tolist(), "protected_counts": certificate_counts(box["bound"]),
            "stable_nonpositive_components": int(exact_bad.sum()),
            "uncertified_nonstable_components": int((~box["stable"] & ~certified).sum()),
        })
        qualification[z] = info
        save(z + "_target_lock.json", info)
        put(z + "_anchor.bin", base)
        arr(z + "_anchor_domain.bin", np.column_stack((zeroB, zeroQ.reshape(768, 2))))
        arr(z + "_anchor_K3_certificates.bin",
            np.stack((box["bound"], box["upper"], box["stable"], floors), axis=-1))
        buf = io.BytesIO()
        np.savez_compressed(buf, data=mat.data, indices=mat.indices, indptr=mat.indptr, shape=mat.shape,
                            rhs=rhs, c=objective, limits=np.array([
                                [-np.inf if l is None else l, np.inf if h is None else h] for l, h in lim]),
                            mesh=np.concatenate(meshes), mesh_counts=np.array(list(map(len, meshes))))
        put(z + "_LP_input.npz", buf.getvalue())
        plan[z] = (base, th, pf, pr, U, L, fe, re, K0, kvec, box, points, certified, floors, target,
                   mat, rhs, objective, lim, meshes)
    save("static_qualification.json", {
        "status": "PASS" if len(plan) == 2 else "NO_ELIGIBLE_TARGET",
        "counts": dict(counts), "seeds": qualification, "members": dict(members),
    })
    if len(plan) != 2:
        finish("NO_ELIGIBLE_TARGET", None, None)
        return

    if qual:
        finish("STATIC_QUALIFICATION_PASS",None,None)
        return
    for z in plan:
        for n in (z+"_target_lock.json",z+"_anchor.bin",z+"_anchor_domain.bin",z+"_anchor_K3_certificates.bin"):
            req((O/n).read_bytes()==(QROOT/n).read_bytes(),"qualification exact replay "+n)
        with np.load(O/(z+"_LP_input.npz"),allow_pickle=False) as x, np.load(QROOT/(z+"_LP_input.npz"),allow_pickle=False) as y:
            req(x.files==y.files and all(np.array_equal(x[k],y[k]) for k in x.files),"qualification matrix replay")
    # Model parity is checked for both seeds after static qualification, before either solve.
    for z, (base, th, pf, pr, *_) in plan.items():
        fc, rc = fw(th, fit), fw(th, ref)
        req(np.max(np.abs(panel(fc) - pf)) < 1e-10 and np.max(np.abs(panel(rc) - pr)) < 1e-10,
            "CP182 fresh model parity")
    for z, (base, th, pf, pr, U, L, fe, re, K0, kvec, box, points, certified, floors, target,
            mat, rhs, objective, lim, meshes) in plan.items():
        uf = float(U)
        rec = {"stop": "SOLVER", "local": False, "strict_transfer": None}
        results[z] = rec
        info = {"baseline_CE": float(ce(fe["m"]).mean())}
        rec["solver"] = info
        deadline = 95 - (time.monotonic() - START)
        req(deadline > 0, "runner deadline before solve")
        counts["LP"] += 1
        req(counts["LP"] <= 2, "LP budget")
        req(not qual,"qualification solver guard")
        opt = solve(objective, A_ub=mat, b_ub=rhs, bounds=lim, method="highs-ds", options=dict(core.OPTIONS))
        info.update({"status": int(opt.status), "message": str(opt.message), "nit": int(opt.nit)})
        if not opt.success:
            rec["stop"] = "SELECTED_TARGET_LP_INFEASIBLE" if opt.status == 2 else "SOLVER_UNRESOLVED"
            save(z + "_solver.json", info)
            continue
        x = opt.x
        req(np.isfinite(x).all(), "finite LP solution")
        residual = max(float((mat @ x - rhs).max()),
                       max(max(0., l-v if l is not None else 0., v-h if h is not None else 0.)
                           for v, (l, h) in zip(x, lim)))
        info.update({"primal_residual": residual, "LP_gain": info["baseline_CE"] - float(objective @ x)})
        arr(z + "_LP_solution.bin", x)
        if residual > TOL:
            rec["stop"] = "RESIDUAL"
            save(z + "_solver.json", info)
            continue
        rr, beta = core.normalize(x[:306].copy(), U, L)
        slot = core.candidate(base, rr, beta, Fraction(1), U, L)
        new = slot["raw"]
        d = np.frombuffer(new, dtype="<f8") - np.frombuffer(base, dtype="<f8")
        nu, nl = core.norms(core.displacement(base, new))
        req(nu <= U and nl <= L, "rounded caps")
        B, _ = recompute(fe, d, uf)
        RB, RR, DB, DQ, KB = domain(re, d, uf, K0, kvec)
        source_cut = box["bound"] + box_increment(box, d, uf)
        point_floors = np.minimum(fe["m"][points], DELTA)
        eps = np.minimum(TOL, floors / 4)
        required = floors > 0
        E = chord(meshes, B)
        cert = info["baseline_CE"] - float(E.mean())
        exact = info["baseline_CE"] - float(ce(B).mean())
        info.update({"CE_gain_lower": cert, "softplus_gain_lower": exact, "chord_gap": exact - cert,
                     "min_domain_bound": float(DB.min()), "min_domain_route_bound": float(DQ.min()),
                     "Kbar": KB, "actual_norms": [float(nu), float(nl)], "nonzero": new != base,
                     "target_bounds_after_rounding": source_cut[target].tolist(),
                     "min_required_box_slack": float((source_cut - floors)[required].min()),
                     "min_point_slack": float((B[points] - point_floors).min())})
        save(z + "_solver.json", info)
        arr(z + "_fit_bounds.bin", np.column_stack((fe["m"], B, E, ce(B))))
        arr(z + "_reference_bounds.bin", np.column_stack((RB, DB, RR.reshape(768, 2), DQ.reshape(768, 2))))
        arr(z + "_rounded_increment_certificates.bin", source_cut)
        if (new == base or (source_cut[required] <= 0).any() or
                (source_cut[required] < (floors - eps)[required]).any() or
                (B[points] <= 0).any() or (B[points] < point_floors - np.minimum(TOL, point_floors / 4)).any()):
            rec["stop"] = "ROUNDED_FUNCTIONAL_CERTIFICATE_FAIL"
            continue
        if DB.min() < G + DELTA - TOL or DQ.min() < DELTA - TOL:
            rec["stop"] = "DOMAIN_BOUND"
            continue
        put(z + "_candidate.bin", new)
        ntheta = model.decode_checkpoint("B", new)
        actualK, _ = lip(ntheta, uf)
        nf, nr = fw(ntheta, fit), fw(ntheta, ref)
        npf, npr = panel(nf), panel(nr)
        arr(z + "_fit_prediction.bin", npf)
        arr(z + "_reference_prediction.bin", npr)
        fm, rm = margins(npf[:, :2], fy), margins(npr[:, :2], ry)
        route = (rs * (npr[:, 2:] - .5)).ravel()
        sm, sq = rm - rho * actualK, route - lam.ravel()
        arr(z + "_static_domain.bin", np.column_stack((sm, sq.reshape(768, 2))))
        candidate_fe = envelope(ntheta, fit, fy, nf, uf)
        post = box_baseline(ntheta, candidate_fe, fit, fy, nf, lower, upper)
        combined = np.maximum(source_cut, post["bound"])
        arr(z + "_candidate_K3_certificates.bin",
            np.stack((source_cut, post["bound"], post["upper"], post["stable"], combined), axis=-1))
        fit_delta = transitions(fit, pf, npf, "k3_fit")
        gain = info["baseline_CE"] - float(ce(fm).mean())
        check = {
            "actual_CE_gain": gain, "fit_transition": fit_delta, "reference": measure(ref, npr, "retention"),
            "fit_lower_breaches": int((fm < B - TOL).sum()),
            "K3_stable_bound_breaches": int((post["stable"] & (source_cut > post["bound"] + TOL)).sum()),
            "K3_upper_breaches": int((source_cut > post["upper"] + TOL).sum()),
            "K3_fit_component_breaches": int((combined[:, 0] > fm + TOL).sum()),
            "reference_breaches": int((rm < RB - TOL).sum()),
            "route_breaches": int((route < RR - TOL).sum()),
            "domain_breaches": int((sm < DB - TOL).sum()),
            "domain_route_breaches": int((sq < DQ - TOL).sum()),
            "new_certified_boxes": int(((combined > 0) & ~certified).sum()),
            "new_certified_unions": int(((combined > 0).all(1) & ~certified.all(1)).sum()),
            "selected_union_acquired": bool((combined[target] > 0).all()),
            "post_counts": certificate_counts(combined),
            "post_exact_stable_nonpositive_components": int((post["stable"] & (post["bound"] <= 0)).sum()),
            "post_uncertified_nonstable_components": int((~post["stable"] & (combined <= 0)).sum()),
        }
        rec["check"] = check
        if (actualK > KB + TOL or gain < cert - TOL or gain < exact - TOL or
                any(v for k, v in check.items() if k.endswith("_breaches"))):
            rec["stop"] = "BOUND_MISMATCH"
            continue
        if (fit_delta["all"]["CW"] or check["reference"]["correct"] != 768 or
                sm.min() < G + DELTA - TOL or sq.min() < DELTA - TOL or not check["selected_union_acquired"]):
            rec["stop"] = "LOCAL_FAIL"
            continue
        rec["stop"] = "LOCAL_PASS"
        rec["candidate_sha256"] = sha(new)
        rec["local"] = True
        model_states[z] = (base, new, sm, sq, DB, DQ, box["bound"], combined)

    save("candidate_release.json", {"members": dict(members), "counts": dict(counts),
                                    "eligible": list(model_states), "results": results})
    if model_states:
        score_observers()
    joint_local = all(rec["local"] and rec["retention_pass"] for rec in results.values())
    joint_transfer = joint_local and all(rec["strict_transfer"] for rec in results.values())
    failed = all(rec["stop"] == "SELECTED_TARGET_LP_INFEASIBLE" for rec in results.values())
    verdict = ("PASS_SCOPED" if joint_local else
               "FAIL_SCOPED_FIXED_TARGET_LP_INFEASIBLE" if failed else "PARTIAL_OR_UNRESOLVED")
    finish(verdict, joint_local, joint_transfer)
if __name__=="__main__":main()
