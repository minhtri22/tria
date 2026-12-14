"""I06/M01. Minimal N/O worker binding; no entrypoint or scientific path access.
Host must independently enforce the admitted role, source/runtime and global quota.
This module never imports CUSTODY, CONTROL, SCORER or OFFLINE.
"""
import json
import numpy as np
from fractions import Fraction as F
from TRIA_FCP01_CORE_V01 import require,sha,finite,unpair,base_jacobian,search_direction,candidate

FIELDS={"seed","anchor","X","y","baseline_margin","routes","u","l","rows"}

def pack_role(v):
    if isinstance(v,np.ndarray):
        a=np.ascontiguousarray(v.astype(v.dtype.newbyteorder("<"),copy=False))
        require(a.dtype.kind in "fiu" and (a.dtype.kind!="f" or np.isfinite(a).all()),"role array")
        return {"dtype":a.dtype.str,"shape":list(a.shape),"sha256":sha(a.tobytes())}
    if isinstance(v,bytes):return {"bytes":len(v),"sha256":sha(v)}
    if isinstance(v,np.generic):return pack_role(v.item())
    if isinstance(v,dict):return {str(k):pack_role(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [pack_role(x) for x in v]
    return v

def identity(v):
    return sha(json.dumps(pack_role(v),sort_keys=True,separators=(",",":"),allow_nan=False).encode())

def validate_package(role,p):
    require(role in ("N","O") and set(p)==FIELDS,"role payload fields")
    require(type(p["seed"]) is int and type(p["anchor"]) is bytes and len(p["anchor"])==2448,"anchor identity")
    rows=list(range(256,512)) if role=="N" else list(range(256))
    require(p["rows"]==rows,"role rows")
    X=finite(p["X"],(256,16))
    require(p["y"].dtype==np.uint8 and p["y"].shape==(256,) and np.isin(p["y"],(0,1)).all(),"labels")
    q=X[:,4:8].argmax(1)
    require((q>=2).all() if role=="N" else (q<2).all(),"group identity")
    finite(p["baseline_margin"],(256,));finite(p["routes"],(256,2))
    require(unpair(p["u"])>0 and unpair(p["l"])>0,"role caps")
    return {"seed":p["seed"],"role":role,"anchor_sha256":sha(p["anchor"]),
            "rows":rows,"package_sha256":identity(p)}

def base_view(role,p,b):
    binding=validate_package(role,p)
    require(b["binding"]==binding,"base binding")
    base=b["base"]
    require(set(base)=={"J","m","p","f","pre","mask","near_kinks","observed"},"base fields")
    finite(base["J"],(256,306));finite(base["m"],(256,))
    finite(base["p"],(4,4));finite(base["f"],(256,6))
    finite(base["pre"],(256,32));finite(base["observed"],(256,4))
    require(base["m"].astype("<f8",copy=False).tobytes()==p["baseline_margin"].astype("<f8",copy=False).tobytes(),"baseline margin bytes")
    require(base["mask"].dtype==np.uint8 and base["mask"].shape==(256,32)
            and np.array_equal(base["mask"],base["pre"]>0),"activation mask")
    return base

def construct(model,role,package,expected_package_sha,shared_k2,expected_shared_sha,reserve,seal,solver_attestation):
    """Future qualified host invokes exactly once per allowed role/anchor.
    reserve is the host's durable GLOBAL pre-call reservation, not a local counter.
    Host binds each artifact to the actual admitted runtime and role.
    """
    binding=validate_package(role,package)
    require(binding["package_sha256"]==expected_package_sha,"input package pin")
    if role=="N":
        require(shared_k2 is None and expected_shared_sha is None,"N shared input denied")
    else:
        require(shared_k2 is not None and identity(shared_k2)==expected_shared_sha,"sealed shared base")
        b=shared_k2["binding"]
        require(b["role"]=="N" and b["seed"]==package["seed"]
                and b["anchor_sha256"]==binding["anchor_sha256"] and b["rows"]==list(range(256,512)),"shared anchor/rows")
    # Adapt authorized signed margins to the original kernel-cache helper.
    # This is a synthetic logit pair, NOT disclosure of historical logits.
    y=package["y"]
    z1=(2*y.astype(np.float64)-1)*package["baseline_margin"]
    original=np.column_stack((np.zeros(256,dtype=np.float64),z1,package["routes"]))
    base=base_jacobian(model,package["anchor"],package["X"],y,original,reserve)
    envelope={"binding":binding,"base":base}
    base_view(role,package,envelope)
    seal("base",envelope)
    k2=base if role=="N" else shared_k2["base"]
    k1=None if role=="N" else base
    u,l=unpair(package["u"]),unpair(package["l"])
    r,beta=search_direction(k2,u,l,k1,reserve,seal,solver_attestation)
    for alpha,scale in ((F(1),"1"),(F(1,2),"1/2")):
        slot=candidate(package["anchor"],r,beta,alpha,u,l)
        slot["slot_id"]=f'{package["seed"]}_{role}_{scale.replace("/","-")}'
        seal("slot_"+scale.replace("/","-"),slot)
    return {"role":role,"seed":package["seed"],"status":"CONSTRUCTION_COMPLETE"}
