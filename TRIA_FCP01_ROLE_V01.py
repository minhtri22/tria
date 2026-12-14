"""I06 minimal role-worker binding, no automatic execution.
This module and CORE are the only FCP01 Python modules in N's approved package.
Actual access controls, monitor and admission must be independently established.
"""
from fractions import Fraction as F
from TRIA_FCP01_CORE_V01 import (require,unpair,base_jacobian,search_direction,candidate)

def construct(model,role,package,shared_k2,reserve,seal,solver_attestation):
    """Explicit call from a future separately admitted role host; no local fallback."""
    require(set(package)=={"seed","anchor","X","y","baseline","u","l","rows"},"role package")
    require(role in ("N","O"),"role")
    require(package["rows"]==list(range(256,512) if role=="N" else range(256)),"role roster")
    require((role=="N" and shared_k2 is None) or (role=="O" and shared_k2 is not None),"shared K2 package")
    base=base_jacobian(model,package["anchor"],package["X"],package["y"],package["baseline"],reserve)
    seal("base",base)
    k2=base if role=="N" else shared_k2
    k1=None if role=="N" else base
    u,l=unpair(package["u"]),unpair(package["l"])
    r,beta=search_direction(k2,u,l,k1,reserve,seal,solver_attestation)
    slots=[]
    for alpha,scale in ((F(1),"1"),(F(1,2),"1/2")):
        slot=candidate(package["anchor"],r,beta,alpha,u,l)
        slot["slot_id"]=f'{package["seed"]}_{role}_{scale.replace("/","-")}'
        seal("slot_"+scale.replace("/","-"),slot)
        slots.append(slot)
    return {"base":base,"slots":slots}
