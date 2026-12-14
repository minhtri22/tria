"""P02 fixed synthetic controls; called only by separately admitted dummy entry.
No historical anchors, model calls, LP solves or process launches.
Shared pure supervisor policy functions are also used by practical runner V02.
"""
from fractions import Fraction as F
import numpy as np
from TRIA_FCP01_CORE_V01 import require,certificate,make_secondary,primal,guard,OPTIONS,unpair
from TRIA_FCP01_INTEGRATION_V03 import phase_result,aggregate,role_math
from TRIA_FCP01_INTEGRATION_V02 import SLOTS,minimal_package
from TRIA_FCP01_ROLE_V03 import identity
from TRIA_FCP01_DUMMY_QUALIFICATION_ENTRY_V01 import dummy_anchor,expected_dummy_jacobian

def monitor_reason(now,last,start,peak,parent_peak,rss,output):
    if now-last>0.5:return "MONITOR_STALE"
    if now-start>=175:return "WORKER_DEADLINE"
    if max(peak,parent_peak)>rss:return "RSS_LIMIT"
    if output>65536:return "OUTPUT_LIMIT"
    return None

def terminal_status(reason,code,active,samples,peak,parent_peak,rss,elapsed,total,limit,manifest,errors):
    return "PENDING_DISTINCT" if (not errors and reason is None and code==0 and active==0
        and samples>0 and 0<peak<=rss and 0<parent_peak<=rss and elapsed<=180
        and total<=limit and manifest) else "HOLD"

def fixed_lp(bound):
    A=np.zeros((1,613),dtype=np.float64);A[0,-1]=1
    x=np.zeros(613,dtype=np.float64);x[-1]=float(bound)
    c=np.zeros(613,dtype=np.float64);c[-1]=-1
    lp={"A":A,"b":np.array([bound],dtype=np.float64),"c":c,
        "bounds":[[-1.,1.]]*306+[[0.,1.]]*306+[[None,None]],
        "ids":[["K2_maxmin",0]],"phase":1,"reference":x.copy(),"floor":None,"t_first":None}
    return lp,x

def q02_certificate_boundaries():
    # Exact signed gap = bound * (lambda - 1), stationarity perturbation
    # remains <1e-8. Use a power-of-two perturbation to avoid decimal guessing.
    cases=[]
    for bound,want in ((1,"PASS"),(107,"NUMERICAL_HOLD"),(128,"HOLD")):
        lp,x=fixed_lp(bound)
        for sign in (-1,1):
            lam=1.+sign*2.**-30
            r={"status":0,"success":True,"x":x,"fun":-float(bound),
               "ineqlin":np.array([-lam],dtype=np.float64),
               "lower":np.zeros(613,dtype=np.float64),"upper":np.zeros(613,dtype=np.float64)}
            cert=certificate(lp,r)
            require(unpair(cert["gap"])==F(sign*bound,2**30),"signed gap exact")
            require(cert["verdict"]==want and cert["checks"]["S"]=="PASS","signed gap guard")
            cases.append({"bound":bound,"sign":sign,"verdict":want,"gap":cert["gap"]})
    # Secondary reference is accepted primary x, not zero. Deliberately
    # perturb only the reference below the actual floor, by > guard.
    lp,x=fixed_lp(1);sec=make_secondary(lp,x)
    require(guard(primal(sec,x)[0],1e-8)=="PASS","valid secondary reference")
    bad=sec["reference"].copy();bad[-1]=sec["floor"]-2e-8
    sec["reference"]=bad
    used=set();calls=[]
    got,why=phase_result(sec,{},"secondary",{},used,calls,"N",901)
    require(got is None and why=="HOLD_PHASE_REFERENCE" and not used and not calls,"no secondary invocation")
    return {"signed_gap_cases":cases,"secondary_reference":"HOLD_NO_LP","model_calls":0,"lp_calls":0}

def q06_terminal_controls():
    # Same policy used by actual supervisor. Faults here are synthetic receipts,
    # not actual OS failures or a new process-qualification invocation.
    require(monitor_reason(1.6,1.,0.,1,1,1<<30,0)=="MONITOR_STALE","stale")
    require(monitor_reason(175.,174.9,0.,1,1,1<<30,0)=="WORKER_DEADLINE","deadline")
    require(monitor_reason(1.,.9,0.,(1<<30)+1,1,1<<30,0)=="RSS_LIMIT","rss")
    require(monitor_reason(1.,.9,0.,1,1,1<<30,65537)=="OUTPUT_LIMIT","output")
    good=[None,0,0,3,1024,1024,1<<30,1.,1024,1<<20,True,[]]
    require(terminal_status(*good)=="PENDING_DISTINCT","normal terminal")
    for index,value in ((0,"MONITOR_STALE"),(1,7),(2,None),(3,0),(4,(1<<30)+1),
                        (8,2<<20),(10,False),(11,["CLEANUP:synthetic"]),(11,["CLOSE:synthetic"])):
        v=good.copy();v[index]=value
        require(terminal_status(*v)=="HOLD","fault must HOLD")
    return {"pure_policy_cases":13,"actual_os_negative_controls":"REUSE_PPB_PINNED_EXIT7_AND_WALL_STOP",
            "new_processes":0,"lp_calls":0,"model_calls":0}

def q07_arm_hold_control(attestation):
    # Synthetic dummy base and a synthetic primary failure receipt; no solver
    # is invoked. Exercise exact role_math rather than trust terminal label.
    from TRIA_FCP01_CORE_V01 import make_primary,unpair
    d=dummy_anchor();seed=d["seed"];p=minimal_package(d,"N")
    route=p["X"][:,:4].sum(axis=1)/4
    f=np.column_stack((route,route,p["X"][:,4:8]))
    pre=np.full((256,32),-1.,dtype=np.float64);pre[:,0]=1.;pre[:,1]=0.
    base={"J":expected_dummy_jacobian(p),"m":p["baseline_margin"].copy(),"p":np.full((4,4),.25),
          "f":f,"pre":pre,"mask":(pre>0).astype(np.uint8),
          "near_kinks":256,"observed":d["baseline"][256:].copy()}
    binding={"seed":seed,"role":"N","anchor_sha256":__import__("hashlib").sha256(p["anchor"]).hexdigest(),
             "rows":p["rows"],"package_sha256":identity(p)}
    art={"base":{"binding":binding,"base":base},
         "primary_lp_input":make_primary(base,unpair(p["u"]),unpair(p["l"])),
         "primary_lp_output":{"status":2,"success":False,"solver_identity":attestation,
                              "options":dict(OPTIONS),"warnings":[]},
         "role_terminal":{"role":"N","seed":seed,"status":"ARM_HOLD","stage":"PRIMARY","reason":"solver status"}}
    m=role_math(d,"N",p,art,None,{"solver_attestation":attestation})
    require(m["terminal"]["status"]=="ARM_HOLD" and not m["slots"] and m["direction"] is None
            and [x[0] for x in m["calls"]]==["base","lp"],"local hold preserves base and suppresses secondary")
    # SLOTS are symbolic schema identifiers only. No data from scientific
    # anchors are used; score labels are synthetic, not witnesses.
    scores={k:{"status":"NO_ROBUST_WITNESS_CANDIDATE"} for k in SLOTS if "_N_" not in k}
    for k in SLOTS:
        if "_H_" in k and k.endswith("_1-8"):scores[k]={"status":"ROBUST_WITNESS"}
    out=aggregate(scores,False)
    require(out["assay"]=="HOLD" and out["arms"]["N"]["procedure"]=="HOLD"
            and out["arms"]["H"]["procedure"]=="PASS_SCOPED"
            and out["arms"]["O"]["procedure"]=="FAIL_SCOPED"
            and len(out["witness_candidates"])==2,"local HOLD independent arm and witness")
    return {"synthetic_only":True,"local_role_hold":m["terminal"],"retained_base":True,
            "secondary_not_invoked":True,"symbolic_aggregate":out,"actual_model_calls":0,"actual_lp_calls":0}
