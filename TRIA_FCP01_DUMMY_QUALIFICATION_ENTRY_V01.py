"""Separate non-scientific entry preparation for Q01-Q07.
No ICC evidence paths, no call to scientific execute(), no automatic run.
Actual qualified role host and separate Owner qualification grant NOT established.
The public entry is locked until a separately reviewed source successor binds
the actual host, monitor, runtime/solver and qualification scope.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product,permutations
import ast
import struct
import numpy as np
from TRIA_FCP01_CORE_V01 import (Hold,require,sha,qpair,caps,directed,candidate,
    normalize,guard)
from TRIA_FCP01_SCORER_V01 import predicate,implication,conjunction

PURPOSE="FCP01_NONSCIENTIFIC_DUMMY_QUALIFICATION_ONLY"
LIMITS={"base":512,"candidate":3584,"total_rows":4096,"lp":4,
        "elapsed_seconds":180,"rss_per_process":1073741824,
        "blas_threads":1,"solver_threads":1,"invocations":1}
GROUPS=("Q01","Q02","Q03","Q04","Q05","Q06","Q07")
DUMMY_IDS=(901,902)  # symbolic fixture identifiers, never scientific seeds
SCIENTIFIC_ENTRY_USED=False

def qualify(*args,**kwargs):
    raise Hold("HOLD_R03_DUMMY_HOST_NOT_BOUND_QUALIFICATION_NOT_ADMITTED")

def check_scope(a):
    """Necessary data contract only. Not actual authorization/authentication."""
    require(a["purpose"]==PURPOSE and a["limits"]==LIMITS and a["groups"]==list(GROUPS)
            and a["qualification_authorized"] is True and a["scientific_execution_authorized"] is False,
            "qualification scope")
    for k in ("owner_receipt_sha256","source_manifest_sha256","fixture_manifest_sha256",
              "runtime_sha256","existing_host_sha256","distinct_static_review_sha256"):
        v=a[k];require(type(v) is str and len(v)==64 and all(c in "0123456789abcdef" for c in v),k)
    require(type(a["artifact_limit"]) is int and type(a["terminal_reserve"]) is int
            and a["artifact_limit"]>a["terminal_reserve"]>=65536,"dummy custody ceiling")

def q01_static_sources(root,pins):
    """Future separately admitted static/compile group. No module import."""
    root=Path(root).resolve(strict=True)
    out={}
    for name,h in sorted(pins.items()):
        require(Path(name).name==name and name.endswith(".py"),"source name")
        p=(root/name).resolve(strict=True);require(p.parent==root,"source path")
        raw=p.read_bytes();require(sha(raw)==h,"source pin")
        tree=ast.parse(raw,filename=name)
        compile(tree,name,"exec",dont_inherit=True)
        out[name]={"sha256":h,"imports":[ast.dump(n,include_attributes=False)
                    for n in ast.walk(tree) if isinstance(n,(ast.Import,ast.ImportFrom))],
                   "compiled":True}
    return out

def q02_pure_arithmetic():
    """Fixed technical cases only; no model/solver, no scientific rows."""
    values=("T","F","U")
    for m,c in product(values,repeat=2):
        want="T" if m=="F" or c=="T" else "F" if m=="T" and c=="F" else "U"
        require(implication(m,c)==want,"membership implication")
    for a,b,c in product(values,repeat=3):
        want="F" if "F" in (a,b,c) else "U" if "U" in (a,b,c) else "T"
        require(conjunction((a,b,c))==want,"conjunction")
    require(predicate(0.05,0.05)=="U" and predicate(0.06,0.05)=="T"
            and predicate(0.04,0.05)=="F","boundary")
    # Odd-denominator rational and signed-zero/subnormal directed rounding.
    odd=F(2**30,2**30+1)
    require(odd.denominator==2**30+1,"non-dyadic")
    nz=struct.pack("<d",-0.0)
    require(directed(nz,F(0))==nz,"preserve signed zero")
    tiny=F(1,2**1074)
    require(directed(nz,tiny/2)==nz,"subnormal toward anchor")
    require(directed(nz,tiny)==struct.pack("<d",float(tiny)),"exact subnormal")
    a=struct.pack("<306d",*([0.0]*306))
    b=struct.pack("<306d",1.0,*([0.0]*305))
    u,l=caps(a,b)
    v=np.zeros(306,dtype=np.float64);v[0]=1.0;v[1]=2**-30
    r,beta=normalize(v,u,l)
    require(beta==odd,"actual general rational beta")
    for alpha in (F(1),F(1,2)):
        z=candidate(a,r,beta,alpha,u,l)
        require(z["status"]=="SEALED_NONZERO","dummy candidate")
        require(F(*map(int,z["actual_norms"][0]))<=u and F(*map(int,z["actual_norms"][1]))<=l,"exact caps")
    require(guard(F(0),1e-8)=="PASS" and guard(F.from_float(1e-8),1e-8)=="NUMERICAL_HOLD"
            and guard(F(1),1e-8)=="FAIL","certificate guard")
    return {"scope":PURPOSE,"fixed_arithmetic_cases_only":True,
            "logical_rows":0,"lp_calls":0,"independent_acceptance":False}

def dummy_anchor():
    """One deterministic synthetic anchor. No randomness or frozen evidence.
    Baseline panel is hand-derived from chosen weights, not a model forward.
    The one K2 and one K1 base call in Q03 are reused by Q04.
    """
    rows=[];labels=[]
    for q in range(4):
        count=0
        for x in product((0.,1.),repeat=4):
            for l,r in permutations(range(4),2):
                row=list(x)+[float(i==q) for i in range(4)]+[float(i==l) for i in range(4)]+[float(i==r) for i in range(4)]
                rows.append(row);labels.append(1 if q<2 else 0)
                count+=1
                if count==128:break
            if count==128:break
        require(count==128,"dummy roster quota")
    X=np.array(rows,dtype=np.float64);y=np.array(labels,dtype=np.uint8)
    require(X.shape==(512,16),"dummy roster")
    # R all zero -> uniform routes. M zero, b[0]=1, b[1]=0,
    # remaining preactivations -1. V[1,0]=1, d[1]=-.75.
    # Thus logits=(0,.25) and both routed operands are mean(payload).
    w=np.zeros(306,dtype=np.float64)
    w[208:240]=-1.;w[208]=1.;w[209]=0.;w[272]=1.;w[305]=-.75
    future=w.copy();future[16+4]=-.125;future[16+5]=-.125
    anchor=w.astype("<f8",copy=False).tobytes();successor=future.astype("<f8",copy=False).tobytes()
    route=X[:,:4].sum(axis=1)/4
    panel=np.column_stack((np.zeros(512),np.full(512,.25),route,route))
    q=X[:,4:8].argmax(1);l=X[:,8:12].argmax(1);r=X[:,12:16].argmax(1);ix=np.arange(512)
    u,cap_l=caps(anchor,successor)
    return {"scope":PURPOSE,"seed":DUMMY_IDS[0],"anchor":anchor,"successor":successor,
            "X":X,"y":y,"baseline":panel,"q":q,"operands":np.column_stack((X[ix,l],X[ix,r])),
            "witness":[],"u":qpair(u),"l":qpair(cap_l)}

def expected_dummy_jacobian(p):
    """Closed-form analytic expectation for this synthetic fixture only."""
    y=p["y"];s=2*y.astype(np.float64)-1
    route=p["X"][:,:4].sum(axis=1)/4
    f=np.column_stack((route,route,p["X"][:,4:8]))
    J=np.zeros((256,306),dtype=np.float64)
    J[:,16:22]=s[:,None]*f;J[:,208]=s
    J[:,240]=-s;J[:,272]=s;J[:,304]=-s;J[:,305]=s
    return J

# Host-specific Q03-Q07 execution is deliberately not fabricated.
# Q03/Q04: one dummy anchor, existing B306 and approved solver only,
# one base pass per group (512 total), max four LPs, seven candidate slots
# (<=3584 fresh rows). Verify independently derived expected Jacobian.
# Q05: use dummy canaries and two dummy identities, real positive/negative
# role read probes and writer-release receipts; no scientific source data.
# Q06: actual existing supervisor and durable ledger, deny overbudget,
# monitor loss/timeout, bounded terminal reserve and physical stop.
# Q07: complete/partial/tampered receipts with no additional model/LP.
# These remaining fixtures require a distinct review of actual host binding;
# this file does not claim a runnable Q01-Q07 assay or any PASS.
