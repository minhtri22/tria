"""FCP03 V02. Four sealed trajectories, no K1 feedback; reuse exact FCP02 helpers."""
import time
import numpy as np
from fractions import Fraction as F
from TRIA_FCP01_CORE_V01 import require,sha,margin,finite,GAMMAS,qpair,unpair,candidate,search_direction,displacement,norms
from TRIA_FCP01_SCORER_V01 import predicate,classify,conjunction
from TRIA_FCP01_CONTROL_V01 import canonical
from TRIA_FCP02_SELECTOR_V01 import base_and_jacobian,prospective_caps,frozen_panel,k2_assess
from TRIA_FCP02_ASSAY_V01 import custody,package_for,read_sealed
LIMITS={"base":16384,"k2":16384,"k1":16384,"lp":64}
PATHS=(("P1","A","L"),("P2","A","G"),("P3","B","L"),("P4","B","G"))
HORIZON=16
def compare(x,y,labels):
    x=finite(x,(256,4)); y=finite(y,(256,4))
    a,b=margin(x,labels),margin(y,labels)
    require(np.max(abs(a-b))<=1e-9 and np.max(abs(x[:,2:]-y[:,2:]))<=1e-9 and
        all(predicate(i,g)==predicate(j,g) for g in GAMMAS for i,j in zip(a,b)),"K2 consistency")
def acquired(panel,y):
    return all(predicate(v,g)=="T" for v in margin(panel,y) for g in GAMMAS)
class Calls:
    def __init__(self,ev,deadline):
        self.ev=ev; self.deadline=deadline; self.counts=dict.fromkeys(LIMITS,0); self.items=[]; self.active=None; self.keys=set()
    def reserve(self,kind,n,path,t,phase=None):
        require(self.active is None and kind in LIMITS and n==(1 if kind=="lp" else 256),"call identity")
        require(path in ("P1","P2","P3","P4") and 1<=t<=HORIZON,"path step")
        require((kind=="k1")==("selector_release.json" in self.ev.members),"release ordering")
        require((kind=="lp" and phase in (1,2) and path in ("P1","P3")) or (kind!="lp" and phase is None),"phase")
        key=(path,t,kind,phase)
        require(key not in self.keys and (kind=="base" or (path,t,"base",None) in self.keys),"call uniqueness")
        if kind=="lp" and phase==2: require((path,t,"lp",1) in self.keys,"LP order")
        require(time.monotonic()+(10 if kind=="lp" else 1)<self.deadline,"deadline")
        require(self.counts[kind]+n<=LIMITS[kind],"quota")
        require(self.ev.used+self.ev.reserve+(4<<20 if kind=="lp" else 2<<20)<=self.ev.limit,"artifact reserve")
        e={"seq":len(self.items)+1,"path":path,"step":t,"kind":kind,"phase":phase,"n":n,"start_ns":time.monotonic_ns()}
        self.ev.seal("call_%03d_reserve.json"%e["seq"],e)
        self.items.append({"reserve":e}); self.keys.add(key); self.counts[kind]+=n; self.active=e
    def finish(self,name=None,status="COMPLETE"):
        require(self.active is not None,"missing reservation")
        e=self.active; f={"seq":e["seq"],"status":status,"end_ns":time.monotonic_ns(),"artifact":None if name is None else {"name":name,**self.ev.members[name]}}
        self.ev.seal("call_%03d_terminal.json"%e["seq"],f); self.items[-1]["terminal"]=f; self.active=None
def run_path(model,path,arm,p,ev,calls,att):
    ev.seal(path+"_package.json",{"package":p,"package_sha256":sha(canonical(p)),"arm":arm})
    raw=p["anchor"]; previous=None; steps=[]; committed=0; reason="HORIZON"
    for t in range(1,HORIZON+1):
        prefix="%s_%02d_"%(path,t); phase=None
        def reserve(kind,n):
            require(kind in ("base","lp","k2"),"selector kind")
            calls.reserve(kind,n,path,t,phase if kind=="lp" else None)
        def seal(name,obj):
            nonlocal phase
            require(time.monotonic()<calls.deadline,"deadline")
            full=prefix+name+".json"
            ev.seal(full,obj)
            if name in ("primary_lp_input","secondary_lp_input"): phase=1 if name.startswith("primary") else 2
            if calls.active is not None:
                e=calls.active
                expected={"base":"base","k2":"k2_panel","lp":("primary_lp_output" if e["phase"]==1 else "secondary_lp_output")}
                require(name==expected[e["kind"]],"output order");calls.finish(full)
        base=base_and_jacobian(model,dict(p,anchor=raw),reserve);seal("base",base)
        if previous is not None:compare(base["observed"],previous,p["y"])
        caps,U,L=prospective_caps(base);seal("caps",caps)
        start=sha(raw); slot=None; record=None; panel=None
        if U==0:
            seal("direction",{"status":"ZERO_PROPOSAL"}); reason="ABSTAIN_DEFINITE"
        else:
            if arm=="L":r,beta=search_direction(base,U,L,None,reserve,seal,att)
            else:
                r=tuple(F.from_float(float(x)) for x in caps["proposal"]);beta=F(1)
                seal("direction",{"r":[qpair(x) for x in r],"beta":qpair(beta)})
            slot=candidate(raw,r,beta,F(1),U,L);seal("slot",slot)
            if slot["status"]=="ZERO_DISPLACEMENT":reason="ABSTAIN_DEFINITE"
            else:
                panel=frozen_panel(model,slot["raw"],p["X"],reserve,"k2");seal("k2_panel",{"panel":panel})
                record=k2_assess(base["observed"],panel,p["y"]);seal("k2_assessment",record)
                if record["status"]=="ELIGIBLE": reason="COMMIT"
                elif record["status"]=="DEFINITE_INELIGIBLE":reason="ABSTAIN_DEFINITE"
                else:reason="ABSTAIN_UNRESOLVED"
        decision={"step":t,"before":start,"candidate":None if slot is None else slot["sha256"],"commit":reason=="COMMIT","reason":reason}
        if decision["commit"]:
            raw=slot["raw"];previous=panel;committed+=1;decision["acquired"]=acquired(panel,p["y"])
        else: decision["acquired"]=False
        seal("decision",decision);steps.append(decision)
        if not decision["commit"]:break
        if decision["acquired"]:reason="ACQUIRED";break
        reason="HORIZON"
    result={"arm":arm,"steps":steps,"committed":committed,"reason":reason,"final_sha256":sha(raw)}
    ev.seal(path+"_trajectory.json",result)
    return ev.members[path+"_trajectory.json"]["sha256"]
def agg(v):
    return "FAIL_SCOPED" if "FAIL" in v else "UNRESOLVED" if "UNRESOLVED" in v else "PASS_SCOPED"
def secondary(l,g):
    if l=="FAIL_SCOPED":return "NOT_ESTABLISHED"
    if l=="UNRESOLVED" or "UNRESOLVED" in g:return "UNRESOLVED"
    return "SUPPORTED_SCOPED" if "FAIL" in g else "NOT_ESTABLISHED"
def score_path(model,path,anchor,ev,calls,release):
    get=lambda name:read_sealed(ev,path+"_"+name+".json")
    pr=get("package");p=package_for(anchor);require(pr["package_sha256"]==sha(canonical(p))==sha(canonical(pr["package"])),"package binding")
    traj=get("trajectory");require(release["paths"][path]==ev.members[path+"_trajectory.json"]["sha256"],"trajectory pin")
    raw=p["anchor"];prev=anchor["k2_archive"];k1prev=anchor["k1_archive"];y=anchor["y"];rows=[];stops=[];first_loss=None
    start_min=float(min(margin(prev,y[256:])))
    for d in traj["steps"]:
        t=d["step"];prefix="%02d_"%t
        require(t==len(rows)+1 and d["before"]==sha(raw) and get(prefix+"decision")==d,"state chain")
        base=get(prefix+"base");compare(base["observed"],prev,y[256:]);require(np.array_equal(base["m"],margin(base["observed"],y[256:])),"base margin")
        caps,U,L=prospective_caps(base);require(canonical(caps)==canonical(get(prefix+"caps")),"caps replay")
        direction=get(prefix+"direction")
        if U==0:
            require(direction=={"status":"ZERO_PROPOSAL"} and d["reason"]=="ABSTAIN_DEFINITE" and not d["commit"],"zero proposal")
            stops.append("FAIL");break
        r=[unpair(x) for x in direction["r"]];beta=unpair(direction["beta"])
        slot=get(prefix+"slot");require(canonical(candidate(raw,r,beta,F(1),U,L))==canonical(slot) and slot["sha256"]==d["candidate"],"slot replay")
        if traj["arm"]=="G":require(r==[F.from_float(float(x)) for x in caps["proposal"]] and beta==1,"gradient direction")
        if slot["status"]=="ZERO_DISPLACEMENT":
            require(not d["commit"] and d["reason"]=="ABSTAIN_DEFINITE","zero displacement");stops.append("FAIL");break
        panel=get(prefix+"k2_panel")["panel"];rec=k2_assess(base["observed"],panel,y[256:]);require(canonical(rec)==canonical(get(prefix+"k2_assessment")),"K2 assessment")
        eligible=rec["status"]=="ELIGIBLE";require(eligible==d["commit"],"commit rule")
        if not eligible:
            fail=rec["status"]=="DEFINITE_INELIGIBLE"
            require(d["reason"]==("ABSTAIN_DEFINITE" if fail else "ABSTAIN_UNRESOLVED"),"abstain rule")
            stops.append("FAIL" if fail else "UNRESOLVED");break
        raw=slot["raw"];name=path+"_"+prefix+"k1_panel.json"
        k1=frozen_panel(model,raw,anchor["X"][:256],lambda k,n:calls.reserve(k,n,path,t),"k1")
        ev.seal(name,{"panel":k1});calls.finish(name)
        score=classify(np.vstack((k1prev,base["observed"])),np.vstack((k1,panel)),y)
        ev.seal(path+"_"+prefix+"score.json",score)
        v="PASS" if score["status"]=="ROBUST_WITNESS" else "FAIL" if score["status"]=="NO_ROBUST_WITNESS_CANDIDATE" else "UNRESOLVED"
        k1g=[g["gates"][0] for g in score["gates"]]
        if k1g==["F"]*3 and first_loss is None:first_loss=t
        k2acq=acquired(panel,y[256:]);require(k2acq==d["acquired"],"acquisition")
        rows.append({"step":t,"verdict":v,"k1_gates":k1g,"k1_min":float(min(margin(k1,y[:256]))),"k1_correct":int(np.sum(margin(k1,y[:256])>0)),"k2_min":float(min(margin(panel,y[256:]))),"k2_correct":int(np.sum(margin(panel,y[256:])>0)),"gain":rec["gain"],"actual_norms":slot["actual_norms"],"state_sha256":sha(raw),"acquired":k2acq})
        prev=panel;k1prev=k1
    require(len(rows)==traj["committed"] and sha(raw)==traj["final_sha256"],"trajectory terminal")
    vals=[x["verdict"] for x in rows]+stops
    terminal=traj["reason"]
    require((terminal=="HORIZON" and len(rows)==16 and not stops and not rows[-1]["acquired"]) or (terminal=="ACQUIRED" and rows and rows[-1]["acquired"] and not stops) or (terminal in ("ABSTAIN_DEFINITE","ABSTAIN_UNRESOLVED") and len(stops)==1),"stop reason")
    verdict="FAIL" if "FAIL" in vals else "UNRESOLVED" if "UNRESOLVED" in vals or len(rows)<2 else "PASS"
    return {"seed":anchor["seed"],"arm":traj["arm"],"verdict":verdict,"committed":len(rows),"reason":terminal,"first_definite_k1_loss":first_loss,"k2_acquisition_step":len(rows) if terminal=="ACQUIRED" else None,"initial_to_final_gain":float(min(margin(prev,y[256:])))-start_min,"states":rows}
def run_assay(model,icc_root,ev,deadline,solver_attestation):
    calls=Calls(ev,deadline);results={};failure=None
    try:
        anchors,proof=custody(icc_root);ev.seal("custody.json",proof)
        seals={}
        for path,key,arm in PATHS:seals[path]=run_path(model,path,arm,package_for(anchors[key]),ev,calls,solver_attestation)
        ev.seal("selector_release.json",{"paths":seals,"members":dict(ev.members),"synchronous_writers_returned":True,"os_isolation_claim":False})
        release=read_sealed(ev,"selector_release.json")
        require(release["paths"]==seals and release["members"]=={k:v for k,v in ev.members.items() if k!="selector_release.json"},"release binding")
        for path,key,arm in PATHS:
            results[path]=score_path(model,path,anchors[key],ev,calls,release);ev.seal(path+"_settlement.json",results[path])
        require(calls.active is None and all(i["terminal"]["status"]=="COMPLETE" for i in calls.items) and time.monotonic()<deadline,"ledger complete")
    except Exception as exc:
        failure=type(exc).__name__+":"+str(exc)[:1000]
        if calls.active is not None:
            try:calls.finish(status="FAILED")
            except Exception as e:failure+="; terminal "+str(e)[:300]
    if failure is None and len(results)==4:
        lv=[results[k]["verdict"] for k in ("P1","P3")];gv=[results[k]["verdict"] for k in ("P2","P4")]
        primary=agg(lv);summary={"primary":primary,"gradient":agg(gv),"Q_C":secondary(primary,gv),"evidence_resolution":"PARTIAL_UNRESOLVED" if "UNRESOLVED" in lv else "COMPLETE","gradient_resolution":"PARTIAL_UNRESOLVED" if "UNRESOLVED" in gv else "COMPLETE","paths":results}
    else:summary={"primary":"HOLD","Q_C":"HOLD","evidence_resolution":"INVALID_OR_INCOMPLETE","paths":results}
    term={"status":"COMPLETE_PENDING_DISTINCT" if summary["primary"]!="HOLD" else "HOLD","failure":failure,"summary":summary,"counts":calls.counts,"calls":calls.items,"logical_rows":sum(calls.counts[k] for k in ("base","k2","k1")),"model_batches":sum(i["reserve"]["kind"]!="lp" for i in calls.items),"optimizer_updates":0,"train_test":0,"assurance":"TRUSTED_PROCEDURAL_ONLY"}
    ev.finish(term);return term
