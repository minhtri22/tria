"""I06 bounded role protocol + write-once evidence. No launcher / automatic dispatch.
An independently qualified external transport/monitor is REQUIRED; not supplied by this
implementation candidate. Native task leases do not provide read isolation.
"""
import os
import time
import json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from TRIA_FCP01_CORE_V01 import (require,sha,qpair,unpair,base_jacobian,
                                    search_direction,candidate)
from TRIA_FCP01_CUSTODY_V01 import role_package,historical
from TRIA_FCP01_SCORER_V01 import panel_for_slot,score_from_panel,arm_anchor,two_anchors

SEEDS=(227,349)
SCHEDULE=tuple((seed,arm,scale) for seed in SEEDS for arm,scales in
               (("H",("1/8","1/4","1/2")),("N",("1","1/2")),("O",("1","1/2"))) for scale in scales)
LIMITS={"base":1024,"candidate":7168,"lp":8}

def pack(v):
    if isinstance(v,np.ndarray):
        require(v.dtype.kind in "fiu" and (v.dtype.kind!="f" or np.isfinite(v).all()),"evidence dtype")
        a=np.ascontiguousarray(v.astype(v.dtype.newbyteorder("<"),copy=False))
        return {"$array":a.dtype.str,"shape":list(a.shape),"hex":a.tobytes().hex()}
    if isinstance(v,bytes):return {"$bytes":v.hex()}
    if isinstance(v,F):return {"$rational":qpair(v)}
    if isinstance(v,np.generic):return pack(v.item())
    if isinstance(v,dict):return {str(k):pack(x) for k,x in v.items()}
    if isinstance(v,(tuple,list)):return [pack(x) for x in v]
    return v

def canonical(v):
    return json.dumps(pack(v),sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")

def unpack(v):
    if isinstance(v,list):return [unpack(x) for x in v]
    if isinstance(v,dict):
        if "$array" in v:
            dtype=np.dtype(v["$array"])
            require(dtype.kind in "fiu" and dtype.itemsize in (1,2,4,8),"stored dtype")
            a=np.frombuffer(bytes.fromhex(v["hex"]),dtype=dtype).reshape(v["shape"]).copy()
            require(dtype.kind!="f" or np.isfinite(a).all(),"stored finite")
            return a
        if "$bytes" in v:return bytes.fromhex(v["$bytes"])
        if "$rational" in v:return unpair(v["$rational"])
        return {k:unpack(x) for k,x in v.items()}
    return v

class Store:
    """Custodian/scorer evidence only; not visible to N or O."""
    def __init__(self,root,artifact_limit):
        require(type(artifact_limit) is int and artifact_limit>0,"artifact admission")
        self.root=Path(root);self.root.mkdir(parents=False,exist_ok=False)
        self.limit=artifact_limit;self.used=0;self.members={}
    def seal(self,name,obj):
        require(name and all(c.isalnum() or c in "_-." for c in name) and name not in (".","..")
                and name not in self.members,"artifact identity")
        raw=canonical(obj)
        require(self.used+len(raw)<=self.limit,"HOLD_ARTIFACT_BUDGET")
        with (self.root/name).open("xb") as f:
            require(f.write(raw)==len(raw),"short write");f.flush();os.fsync(f.fileno())
        require((self.root/name).read_bytes()==raw,"write readback")
        self.used+=len(raw);self.members[name]={"bytes":len(raw),"sha256":sha(raw)}
        return self.members[name]
    def finalize(self,terminal):
        # Terminal included in manifest; reserve for manifest separately before dispatch.
        self.seal("terminal.json",terminal)
        return self.seal("manifest.json",dict(self.members))

class Budget:
    """Logical counters plus external monitor contract, not OS enforcement."""
    def __init__(self,monitor):
        self.monitor=monitor
        self.counts=dict.fromkeys(LIMITS,0)
        self.started=time.monotonic()
    def reserve(self,kind,n):
        self.check()
        require(kind in LIMITS and type(n) is int and n>0,"counter")
        require(self.counts[kind]+n<=LIMITS[kind],"HOLD_BUDGET")
        self.counts[kind]+=n
        require(self.counts["base"]+self.counts["candidate"]<=8192,"row ceiling")
    def check(self):
        require(time.monotonic()-self.started<180,"HOLD_ELAPSED")
        # Transport/monitor must supply fresh externally observed facts and enforce stop.
        self.monitor.check_or_abort(rss_per_process=1<<30,blas_threads=1,solver_threads=1,
                                    cumulative_seconds=180)

class Protocol:
    """Finite stage ledger. External attestation is a mandatory precondition.
    This class is not a security boundary and cannot establish role isolation.
    """
    def __init__(self,admission,transport,store):
        require(admission["execution_authorized"] is True and admission["attempts"]==1
                and admission["prereg_sha256"]=="d226a1671adfadb3efa801955738697808d657da1deab4ae766bf9e101c81fa8",
                "EXECUTION_LOCKED")
        # No local fallback. Future independent qualification must supply actual
        # external implementation of verify_admission and role transport.
        transport.verify_admission(admission)
        self.transport=transport;self.store=store
        self.stage="N";self.sealed={};self.events=[]
        self.store.seal("attempt.json",admission)
    def record_role(self,role,seed,receipt):
        require(role==self.stage and seed in SEEDS and (role,seed) not in self.sealed,"role order")
        require(seed==SEEDS[len([k for k in self.sealed if k[0]==role])],"anchor order")
        self.transport.verify_sealed_role_receipt(role,seed,receipt)
        self.store.seal(f"{role}_{seed}_receipt.json",receipt)
        self.sealed[role,seed]=receipt
        self.events.append([role,seed])
    def advance(self):
        require(all((self.stage,s) in self.sealed for s in SEEDS),"missing role seals")
        self.transport.verify_writer_release(self.stage)
        self.store.seal(self.stage+"_release.json",{"verified":True,"role":self.stage})
        self.stage={"N":"O","O":"SCORER"}[self.stage]
    def allow_scorer(self):
        require(self.stage=="SCORER" and all((a,s) in self.sealed for a in ("N","O") for s in SEEDS),"scorer gate")

def construct_role(model,role,package,shared_k2,reserve,seal,solver_attestation):
    """Role worker computation; package and callable supplied by admitted transport.
    N must never import this module (which imports full custody). The transport
    must use a minimal entry binding to CORE functions with this exact sequence.
    This reference function is for controller-side contract review, not a launch target.
    """
    require(set(package)=={"seed","anchor","X","y","baseline","u","l","rows"},"role package")
    require(role in ("N","O"),"role")
    require(package["rows"]==list(range(256,512) if role=="N" else range(256)),"role roster")
    require((role=="N" and shared_k2 is None) or (role=="O" and shared_k2 is not None),"shared package")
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
        seal("slot_"+scale.replace("/","-"),slot);slots.append(slot)
    return {"base":base,"slots":slots}

def score_sealed(model,anchors,slots,bases,budget,store,runtime_key):
    """Future scorer; caller MUST have passed Protocol.allow_scorer and external admission.
    All expected logical slots retained even on failures; no candidate construction.
    """
    expected={f"{s}_{a}_{scale.replace('/','-')}" for s,a,scale in SCHEDULE}
    require(set(slots)==expected,"incomplete slot ledger")
    cache={};results={}
    for seed,arm,scale in SCHEDULE:
        key=f"{seed}_{arm}_{scale.replace('/','-')}"
        slot=slots[key];require(slot["slot_id"]==key,"slot identity")
        budget.check()
        rec=panel_for_slot(model,anchors[seed],slot,runtime_key,cache,budget.reserve)
        # Record panel and cache only for fresh nonzero candidates. Alias records
        # reference exactly the prior source; score record always anchor-bound.
        if rec.get("alias_of") is not None:
            store.seal(key+"_alias.json",{"alias_of":rec["alias_of"]})
        else:store.seal(key+"_panel.json",rec)
        result=score_from_panel(anchors[seed],slot,rec,bases[seed]["K1"],bases[seed]["K2"])
        store.seal(key+"_score.json",result);results[key]=result["status"]
    summary={}
    for arm in ("H","N","O"):
        a=[]
        for seed in SEEDS:
            prefix=f"{seed}_{arm}_";subset={k:v for k,v in results.items() if k.startswith(prefix)}
            a.append(arm_anchor(subset,[k for k in expected if k.startswith(prefix)]))
        summary[arm]={"anchors":a,"procedure":two_anchors(a[0]["status"],a[1]["status"])}
    return summary
