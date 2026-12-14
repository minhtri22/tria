"""FCP01 V02 I02-I04. Source candidate only. No entrypoint, data, or automatic execution.
Role-safe common functions: no historical K1 values/rows or scientific filesystem paths.
All model/solver calls are explicit, future admitted role-worker operations only.
"""
from fractions import Fraction as F
import math
import struct
import hashlib
import numpy as np

GAMMAS = (0.04999, 0.05, 0.05001)
EPS = F.from_float(1e-9)
N = 306
OPTIONS = {"presolve": False, "primal_feasibility_tolerance": 1e-9,
           "dual_feasibility_tolerance": 1e-9, "time_limit": 10.0,
           "maxiter": 10000, "threads": 1, "random_seed": 0}

class Hold(RuntimeError):
    pass

def require(ok, reason):
    if not bool(ok):
        raise Hold(reason)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def f64(x):
    x = float(x)
    require(math.isfinite(x), "NONFINITE")
    return F.from_float(x)

def exact(x):
    return x if isinstance(x, F) else f64(x)

def qpair(x):
    x = exact(x)
    return [str(x.numerator), str(x.denominator)]

def unpair(x):
    require(isinstance(x, list) and len(x) == 2, "rational shape")
    n, d = map(int, x)
    require(d > 0, "rational denominator")
    q = F(n, d)
    require(qpair(q) == x, "noncanonical rational")
    return q

def finite(a, shape):
    require(isinstance(a, np.ndarray) and a.dtype == np.float64
            and a.shape == shape and np.isfinite(a).all(), "FP64 array")
    return a

def vec(raw):
    require(type(raw) is bytes and len(raw) == N*8, "snapshot length")
    return tuple(f64(x) for x in struct.unpack("<306d", raw))

def norms(v):
    return max(map(abs, v), default=F(0)), sum(map(abs, v), F(0))

def displacement(a, b):
    return tuple(y-x for x,y in zip(vec(a),vec(b)))

def caps(a,b):
    u,l = norms(displacement(a,b))
    require(u>0 and l>0, "zero caps")
    return u,l

def directed(anchor_bytes, q):
    a = struct.unpack("<d",anchor_bytes)[0]
    x = f64(a)
    if q == x:
        return anchor_bytes
    try:
        b = float(q)
    except OverflowError:
        b = math.copysign(float.fromhex("0x1.fffffffffffffp+1023"), 1 if q>0 else -1)
    if not math.isfinite(b):
        b = math.copysign(float.fromhex("0x1.fffffffffffffp+1023"),b)
    y = f64(b)
    if q>x and y>q:
        b = math.nextafter(b,-math.inf)
    elif q<x and y<q:
        b = math.nextafter(b,math.inf)
    y = f64(b)
    require(min(x,q)<=y<=max(x,q), "directed rounding segment")
    if y==x:
        return anchor_bytes
    return struct.pack("<d",0.0 if y==0 else b)

def normalize(v, u, l):
    finite(v,(N,))
    uf = f64(float(u))
    require(uf>0 and f64(float(l))>0, "rounded cap")
    r = tuple(uf*f64(x) for x in v)
    ru,rl = norms(r)
    beta = min(F(1),u/ru,l/rl) if ru else F(1)
    require(beta >= 1-F(1,10_000_000), "NUMERICAL_HOLD beta")
    return r,beta

def candidate(anchor, r, beta, alpha, u,l):
    a = vec(anchor)
    require(len(r)==N and 0<alpha<=1 and 0<beta<=1, "candidate direction")
    require(all(isinstance(x,F) for x in r), "exact vector")
    raw = b"".join(directed(anchor[i*8:i*8+8],x+alpha*beta*z)
                   for i,(x,z) in enumerate(zip(a,r)))
    actual = displacement(anchor,raw)
    du,dl = norms(actual)
    require(du<=u and dl<=l, "cap violation")
    pre = norms(r)
    return {"raw":raw,"sha256":sha(raw),"beta":qpair(beta),"alpha":qpair(alpha),
            "pre_norms":list(map(qpair,pre)),"normalized_norms":list(map(qpair,norms([beta*x for x in r]))),
            "actual_norms":[qpair(du),qpair(dl)],"status":"ZERO_DISPLACEMENT" if du==0 else "SEALED_NONZERO"}

def margin(panel,y):
    require(y.dtype==np.uint8 and y.ndim==1 and np.isin(y,(0,1)).all(),"labels")
    finite(panel,(len(y),4))
    result=(2*y.astype(np.float64)-1)*(panel[:,1]-panel[:,0])
    return finite(result,(len(y),))

def base_jacobian(model,anchor,X,y,original,reserve):
    """One counted base visit per row. Original panel is authoritative."""
    finite(X,(256,16))
    baseline=margin(original,y)
    theta=model.decode_checkpoint("B",anchor)
    reserve("base",256)
    z,u,cache=model._forward("B",theta,X)
    require(model.checkpoint_bytes("B",theta)==anchor,"base mutation")
    observed=np.column_stack((z,u))
    require(np.max(np.abs(margin(observed,y)-baseline))<=1e-9
            and np.max(np.abs(u-original[:,2:]))<=1e-9,"historical base mismatch")
    x,left,right,p,f,_,pre,h=cache
    J=np.empty((256,N),dtype=np.float64)
    w=theta["V"][1]-theta["V"][0]
    for k in range(256):
        sign=2*int(y[k])-1
        ga=sign*w*(pre[k]>0)
        du=(ga@theta["M"])[:2]
        dr=du[0]*left[k]+du[1]*right[k]
        dp=np.outer(dr,x[k])
        dR=p*(dp-(p*dp).sum(axis=1,keepdims=True))
        J[k]=np.concatenate((dR.ravel(),np.outer(ga,f[k]).ravel(),ga,
                             -sign*h[k],sign*h[k],[-sign,sign]))
    finite(J,(256,N))
    return {"J":J,"m":baseline,"p":p,"f":f,"pre":pre,
            "mask":(pre>0).astype(np.uint8),"near_kinks":int(np.count_nonzero(abs(pre)<=1e-9)),
            "observed":observed}

def make_primary(k2,u,l,k1=None):
    """Actual binary64 LP arrays; fixed row order; no solver call."""
    J=finite(k2["J"],(256,N)); m=finite(k2["m"],(256,))
    uf,lf=float(u),float(l)
    require(math.isfinite(uf) and math.isfinite(lf) and uf>0 and lf>0,"rounded caps")
    A=[]; b=[]; ids=[]
    def add(row,rhs,key):
        A.append(row); b.append(float(rhs)); ids.append(key)
    for k in range(N):
        for sign in (1,-1):
            row=np.zeros(613);row[k]=sign;row[N+k]=-1
            add(row,0,["abs",k,sign])
    row=np.zeros(613);row[N:2*N]=1;add(row,lf/uf,["sum_cap"])
    scaled=uf*J
    for k in range(256):
        row=np.zeros(613);row[:N]=-scaled[k];row[-1]=1
        add(row,m[k],["K2_maxmin",k])
    for k in range(256):
        eligible=[g for g in GAMMAS if m[k]>=g]
        if eligible:
            row=np.zeros(613);row[:N]=-scaled[k]
            g=max(eligible);add(row,float(m[k])-g,["K2_preserve",k,g])
    if k1 is not None:
        J1=finite(k1["J"],(256,N));m1=finite(k1["m"],(256,))
        scaled1=uf*J1
        for k in range(256):
            row=np.zeros(613);row[:N]=-scaled1[k]
            add(row,float(m1[k])-GAMMAS[-1],["K1_preserve",k])
    c=np.zeros(613);c[-1]=-1
    bounds=[(-1.,1.)]*N+[(0.,1.)]*N+[(None,None)]
    A=np.asarray(A,dtype=np.float64);b=np.asarray(b,dtype=np.float64)
    finite(A,(len(ids),613));finite(b,(len(ids),))
    ref=np.zeros(613);ref[-1]=float(min(m))
    return {"A":A,"b":b,"c":c,"bounds":[list(x) for x in bounds],"ids":ids,
            "phase":1,"reference":ref,"floor":None,"t_first":None}

def make_secondary(primary,x):
    x=finite(x,(613,))
    t=float(x[-1]); floor=t-1e-8
    require(math.isfinite(floor) and floor<=t,"floor")
    row=np.zeros(613);row[-1]=-1
    c=np.zeros(613);c[N:2*N]=1
    return {"A":np.vstack((primary["A"],row)),"b":np.append(primary["b"],-floor),
            "c":c,"bounds":primary["bounds"],"ids":primary["ids"]+[["floor"]],
            "phase":2,"reference":x.copy(),"floor":floor,"t_first":t}

def guard(value,limit):
    limit=f64(limit)
    if value<limit-EPS: return "PASS"
    if value>limit+EPS: return "FAIL"
    return "NUMERICAL_HOLD"

def combine_checks(checks):
    return "HOLD" if "FAIL" in checks else ("NUMERICAL_HOLD" if "NUMERICAL_HOLD" in checks else "PASS")

def sparse_rows(lp):
    A=finite(lp["A"],(len(lp["ids"]),613))
    b=finite(lp["b"],(len(lp["ids"]),))
    for row,rhs in zip(A,b):
        yield [(int(i),f64(row[i])) for i in np.flatnonzero(row)],f64(rhs)
    for i,(lo,hi) in enumerate(lp["bounds"]):
        if lo is not None: yield [(i,F(-1))],-f64(lo)
        if hi is not None: yield [(i,F(1))],f64(hi)

def dot_sparse(row,x):
    return sum((a*x[i] for i,a in row),F(0))

def primal(lp,x):
    x=tuple(map(f64,finite(x,(613,))))
    slacks=[b-dot_sparse(row,x) for row,b in sparse_rows(lp)]
    P=max(F(0),max(-v for v in slacks))
    return P,slacks

def certificate(lp,result):
    require(result["status"]==0 and result["success"] is True,"solver status")
    x=finite(result["x"],(613,)); P,slacks=primal(lp,x)
    xx=tuple(map(f64,x))
    rows=list(sparse_rows(lp)); nr=len(lp["ids"])
    mu=finite(result["ineqlin"],(nr,));lo=finite(result["lower"],(613,));hi=finite(result["upper"],(613,))
    lam=[-f64(v) for v in mu]
    absent=[]
    for k,(l,u) in enumerate(lp["bounds"]):
        if l is None: absent.append(abs(f64(lo[k])))
        else: lam.append(f64(lo[k]))
        if u is None: absent.append(abs(f64(hi[k])))
        else: lam.append(-f64(hi[k]))
    require(len(lam)==len(rows),"dual correspondence")
    c=tuple(-f64(v) for v in finite(lp["c"],(613,)))
    station=[-v for v in c]
    d=F(0)
    for (row,b),z in zip(rows,lam):
        d+=z*b
        if z:
            for k,a in row: station[k]+=z*a
    D=max(F(0),max(-z for z in lam))
    S=max(map(abs,station))
    p=sum((a*b for a,b in zip(c,xx)),F(0));gap=d-p
    Fun=abs(f64(result["fun"])+p)
    absent_error=max(absent,default=F(0))
    metrics={"P":P,"D":D,"S":S,"F":Fun,"abs_gap":abs(gap),"absent":absent_error,
             "t_residual":abs(station[-1])}
    if lp["phase"]==1:
        # slack = affine margin minus t on max-min rows
        metrics["primary_t_consistency"]=abs(min(slacks[k] for k,ident in enumerate(lp["ids"])
                                                if ident[0]=="K2_maxmin"))
    checks={k:guard(v,1e-7 if k=="abs_gap" else 1e-8) for k,v in metrics.items()}
    return {"verdict":combine_checks(list(checks.values())),"checks":checks,
            "metrics":{k:qpair(v) for k,v in metrics.items()},"p":qpair(p),"d":qpair(d),
            "gap":qpair(gap),"lambda":[qpair(z) for z in lam],
            "stationarity":[qpair(z) for z in station],"slacks":[qpair(z) for z in slacks],
            "rigorous_upper_bound":False}

def solve_phase(lp, reserve, seal, solver_attestation):
    """Future role entry only; no fallback. Attestation must be independently admitted."""
    import scipy
    from scipy.optimize import linprog
    import warnings
    require(scipy.__version__=="1.17.1" and solver_attestation["version"]=="1.17.1"
            and solver_attestation["effective_options"]==OPTIONS
            and solver_attestation["backend_verified"] is True,"HOLD_SOLVER_IDENTITY")
    P,_=primal(lp,lp["reference"])
    require(guard(P,1e-8)=="PASS","HOLD_PHASE_REFERENCE")
    seal("lp_input",lp)
    reserve("lp",1)
    with warnings.catch_warnings(record=True) as captured:
        warnings.simplefilter("always")
        r=linprog(lp["c"],A_ub=lp["A"],b_ub=lp["b"],bounds=lp["bounds"],
                  method="highs-ds",options=dict(OPTIONS))
    warnings_seen=[str(w.message) for w in captured]
    raw={"status":int(r.status),"success":bool(r.success),"message":str(r.message),
         "nit":int(r.nit),"warnings":warnings_seen,"options":dict(OPTIONS),
         "solver_identity":solver_attestation}
    if r.status==0 and r.success:
        raw.update({"x":r.x,"fun":float(r.fun),"ineqlin":r.ineqlin.marginals,
                    "lower":r.lower.marginals,"upper":r.upper.marginals})
    seal("lp_output",raw)
    require(all(w in solver_attestation["permitted_warnings"] for w in warnings_seen),"HOLD_SOLVER_WARNING")
    cert=certificate(lp,raw);seal("certificate",cert)
    require(cert["verdict"]=="PASS","HOLD_CERTIFICATE")
    return raw

def search_direction(k2,u,l,k1,reserve,seal,attestation):
    primary=make_primary(k2,u,l,k1)
    x=solve_phase(primary,reserve,lambda n,o:seal("primary_"+n,o),attestation)["x"]
    secondary=make_secondary(primary,x)
    v=solve_phase(secondary,reserve,lambda n,o:seal("secondary_"+n,o),attestation)["x"][:N]
    r,beta=normalize(v,u,l)
    seal("direction",{"v":v,"r":[qpair(z) for z in r],"beta":qpair(beta)})
    return r,beta
