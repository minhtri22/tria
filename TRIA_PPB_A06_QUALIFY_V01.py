"""Targeted CP66-A06 no-model qualification. No prior fixture rerun."""
import ast,sys,random,json,math
from pathlib import Path
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_POLICY_V01 as P
import TRIA_PPB_REASON_V01 as R
import TRIA_PPB_ROUTE_V02 as route

def need(v,m):C.need(v,m)
def main():
    need(sys.argv[1:]==["--qualify"],"targeted fixture only")
    need(not C.ATTEMPT.exists() and not C.BACKUP.exists() and not route.EXT.exists(),"attempt absent")
    need(all(not (C.ROOT/f"TRIA_PPB_EXECUTION_ADMISSION_V0{i}.json").exists() for i in (1,2,3,4)),"admission absent")
    pins=route.pins()
    need(pins["TRIA_PPB_POLICY_V01.py"]=="b6edca35186270b66a65b5cddab7074c166e12ade57d7a843f579d45c1547f24","original policy")
    parent=route.load(route.FIX/"receipt.json")
    need(C.digest(route.FIX/"receipt.json")==route.PARENT_INTEGRATION_SHA and all(pins.get(k)==v for k,v in parent["source_pins"].items()),"parent fixture pins")
    # Revert exactly the permitted evidence/pin edits and require byte identity.
    old=(C.ROOT/"TRIA_PPB_WORKER_V03.py").read_text(encoding="utf-8")
    new=(C.ROOT/"TRIA_PPB_WORKER_V04.py").read_text(encoding="utf-8")
    def undo(n,o,count=1):
        nonlocal new
        need(new.count(n)==count,"exact delta "+n[:60]);new=new.replace(n,o)
    undo("import TRIA_PPB_POLICY_V01 as P\nimport TRIA_PPB_REASON_V01 as R","import TRIA_PPB_POLICY_V01 as P")
    undo("TRIA_PPB_EXECUTION_ADMISSION_V04.json","TRIA_PPB_EXECUTION_ADMISSION_V03.json")
    undo("from TRIA_PPB_ROUTE_V02 import require_stage","from TRIA_PPB_ROUTE_V01 import require_stage")
    undo("R.root_reason(q0,sets)",'{"reason":"ROOT_INELIGIBLE"}',2)
    undo("                b_ok=P.b_valid(q0,bq,i,p,bnh,bc,bn)\n                b_reason=R.b_reason(q0,bq,i,p,bnh,bc,bn,b_ok)\n                if b_ok:","                if P.b_valid(q0,bq,i,p,bnh,bc,bn):")
    undo('{"lambda":lam,"valid":False,"reason":"ZERO_DIRECTION","failed_predicates":["P_DIRECTION_NONZERO"],"predicates":{"P_DIRECTION_NONZERO":False}}','{"lambda":lam,"valid":False,"reason":"ZERO_DIRECTION"}')
    undo('"cut":pc,"valid":ok,**R.p_reason(q0,pq,i,p,pnh,pc,pn,bn,ok)}','"cut":pc,"valid":ok}')
    undo("                choice=P.select(valid,benefit)\n                selection=R.selection_reason(log,valid,choice,benefit,b_ok)","                choice=P.select(valid,benefit)")
    undo('"candidates":log,"selected":choice,"B_eligibility":b_reason,"selection":selection}','"candidates":log,"selected":choice}')
    need(new==old,"worker delta outside authorized edits")
    r1=(C.ROOT/"TRIA_PPB_OFFLINE_READER_V01.py").read_text(encoding="utf-8")
    r2=(C.ROOT/"TRIA_PPB_OFFLINE_READER_V02.py").read_text(encoding="utf-8")
    need(r2.replace("from TRIA_PPB_ROUTE_V02 import require_stage","from TRIA_PPB_ROUTE_V01 import require_stage")==r1,"reader route import only")
    def fns(name):
        tree=ast.parse((C.ROOT/name).read_text(encoding="utf-8"))
        return {n.name:ast.dump(n,include_attributes=False) for n in tree.body if isinstance(n,ast.FunctionDef)}
    f1,f2=fns("TRIA_PPB_ROUTE_V01.py"),fns("TRIA_PPB_ROUTE_V02.py")
    need(set(f1)==set(f2),"route function inventory")
    need({k for k in f1 if f1[k]!=f2[k]}=={"admission","child"},"route functional delta only admission/dispatch")
    # Confirm complete root and candidate reason parity including simultaneous failures.
    roots=[([P.G]*8,"NUMERIC_INELIGIBLE"),([0.]*8,"ROOT_INELIGIBLE"),([.2]*8,"ROOT_INELIGIBLE"),([0.]*4+[.2]*4,"ROOT_ELIGIBLE")]
    for q,label in roots:need(R.root_reason(q,P.sets(q))["reason"]==label,"root reason")
    q=[0.]*4+[.1]*4;i,p=P.sets(q)
    rng=random.Random(6606);nb=np_=nr=0;bf=set();pf=set()
    for _ in range(4096):
        qr=[rng.choice([0.,.2,P.G,P.G+P.E,P.G-P.E,.049,.051]) for j in range(8)]
        rr=R.root_reason(qr,P.sets(qr));need(bool(rr["failed_predicates"])==(P.sets(qr) is None),"root parity");nr+=1
        z=[rng.choice([-.1,0.,.001,.049,.05,.05001,.06,.1,.2]) for j in range(8)]
        nonhead=rng.choice([0.,.1]);cut=rng.choice([0.,P.E,.1]);norm=rng.choice([0.,.999,1.,1.00001,1.002])
        br=R.b_reason(q,z,i,p,nonhead,cut,norm,P.b_valid(q,z,i,p,nonhead,cut,norm))
        pr=R.p_reason(q,z,i,p,nonhead,cut,norm,1.,P.p_valid(q,z,i,p,nonhead,cut,norm,1.))
        for row,seen in ((br,bf),(pr,pf)):
            need(row["failed_predicates"]==[k for k,v in row["predicates"].items() if not v],"complete predicate list");seen.update(row["failed_predicates"])
        nb+=1;np_+=1
    need(len(bf)==6 and len(pf)==7,"each predicate rejection covered")
    # Deliberate valid, debt/no-debt, tolerance boundary, and simultaneous failures.
    bz=[.025]*4+[.03]*4;pz=[.01]*4+[.1]*4
    need(R.b_reason(q,bz,i,p,1.,.1,1.,P.b_valid(q,bz,i,p,1.,.1,1.))["valid"],"valid B")
    need(R.p_reason(q,pz,i,p,1.,.1,1.,1.,P.p_valid(q,pz,i,p,1.,.1,1.,1.))["valid"],"valid P")
    def selection(items,b,b_ok,expected):
        v=[x for x in items if x["valid"]];chosen=P.select(v,b)
        report=R.selection_reason(items,v,chosen,b,b_ok)
        need(report["reason"]==expected and P.select(v,b) is chosen,"selection parity")
        return items,report
    selection([],0.,False,"B_INELIGIBLE")
    selection([],1.,True,"ZERO_COMBINED_GRADIENT")
    selection([{"lambda":.25,"valid":False,"reason":"ZERO_DIRECTION"}],1.,True,"NO_VALID_P_CANDIDATE")
    def items():return [{"lambda":.25,"valid":True,"benefit":.02},{"lambda":.5,"valid":True,"benefit":.02},{"lambda":1.,"valid":True,"benefit":.015}]
    x,s=selection(items(),.04,True,"SELECTED")
    need([v["selection_reason"] for v in x]==["SELECTED","TIE_LOST_EARLIER_LAMBDA","LOWER_BENEFIT_THAN_BEST"],"tie reason")
    x,s=selection(items(),.021,True,"SACRIFICE_LT_MIN_PLUS_E")
    need(x[0]["selection_reason"]=="SACRIFICE_LT_MIN_PLUS_E","sacrifice reason")
    need("torch" not in sys.modules and "numpy" not in sys.modules,"no tensor runtime")
    w=C.Writer(route.DELTA)
    checks={"worker_exact_reverse_delta":True,"reader_import_only":True,"route_function_delta":["admission","child"],"parent_pins_preserved":len(parent["source_pins"]),"root_parity_cases":nr+len(roots),"B_parity_cases":nb,"P_parity_cases":np_,"B_rejection_predicates":sorted(bf),"P_rejection_predicates":sorted(pf),"selection_cases":5,"no_model":True}
    w.json("checks.json",checks)
    receipt={"status":"PASS_SCOPED_A06_REASON_ONLY","source_pins":pins,"parent_integration_sha256":route.PARENT_INTEGRATION_SHA,"qualification_source_sha256":C.digest(Path(__file__)),"checks":checks,"scientific_execution_authorized":False,"scientific_updates":0,"model_constructed":False,"attempt_exists":False,"prior_qualification_rerun":False}
    w.json("receipt.json",receipt);mh=w.seal()
    print(json.dumps({"status":receipt["status"],"checks":checks,"receipt_sha256":C.digest(w.root/"receipt.json"),"manifest_sha256":mh}),flush=True)
if __name__=="__main__":main()
