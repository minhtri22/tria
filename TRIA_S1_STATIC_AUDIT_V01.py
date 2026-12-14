"""No-model S1 audit only: source compilation, finite roster and dummy scorer fixtures.
Never imports TRIA_S1_MODEL_V01 or a tensor backend; never constructs a model.
"""
import ast
import copy
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import TRIA_S1_DATA_V01 as data
import TRIA_S1_SCORER_V01 as scorer
from src.tria_stage0.measurement import path_primitives as pp

PINNED={
    "TRIA_ALTERNATIVE_MECHANISM_BOUNDED_SCIENTIFIC_DESIGN_V03_VI.md":"3a20f2db9b5e8b469fec0c0169966076b64f37e937ddba999fb3bcd74964699a",
    "TRIA_V03_FINAL_FOCUSED_DISTINCT_ACCEPTANCE_RECEIPT_VI.md":"97379a9fa34ddd5a086d374339e551cc0de0887e0f1321e2c150cae99ce06c89",
    "TRIA_S1_OWNER_ADMISSION_RECEIPT_V01_VI.md":"0ea298ef89514726b833b235aa0de233f79da66de0cbf5e4b5743858360d6ee7",
    "TRIA_S1_MODEL_V01.py":"b466503a33e940e5f0e2facb661da8b2b9da4c2d521bf3c5b6434d908edf4b54",
    "TRIA_S1_DATA_V01.py":"d756b04d0abc7c77953fca622d8e35074e29fe4a72a0059596d93814581d1b54",
    "TRIA_S1_SCORER_V01.py":"3a8f709440e88097bfbfba2fe5b1b72ef5150f3981411f100baf138170e2be1c",
    "src/tria_stage0/graphs/common.py":"6367647320778f90e8a3811388cfc78b3145a344d9e5b2d13845cd71ad11cdf0",
    "src/tria_stage0/graphs/attention.py":"cb4fec24035f8154ebced917182c26f4706cd38b20ed77c25005331a8f3be5ec",
    "src/tria_stage0/measurement/path_primitives.py":"8724cc85bfcd3316c2e1efab56abb1e11f273f606aab559c439fa1109ad74e45",
    "MSSE_R8_XOR_CONTEXT_RETENTION_V01.py":"970eacf6c9ceb06710b8c71082de060fc06874eb277ffe5a43cb607d10333d42",
}
ROSTER=Path("TRIA_S1_FINITE_ROSTER_V01.json")
EVIDENCE=Path("TRIA_S1_STATIC_EVIDENCE_V01.json")

def req(ok,reason):
    if not ok: raise ValueError(reason)

def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()

def rejects(fn):
    try: fn()
    except ValueError: return True
    raise ValueError("negative fixture accepted")

def static_cost():
    d=112;r=32;h=273
    emb=(512+256+4)*d+192*d+d
    block=4*(d*d+d)+2*d*(4*d)+4*d+d+4*d
    a=emb+6*block+2*d+d*512+512
    removed=2*d*(4*d)+4*d+d+2*d
    base=a-removed
    m0=2*d*h+h+d
    m1=2*d+2*(d*d+d)+2*(d*r+r)+(2*d+r)*d+d
    req((a,base,m0,m1)==(1078064,976928,61537,61552),"parameter arithmetic")
    totals={"M0":base+m0,"M1":base+m1}
    req(totals=={"M0":1038465,"M1":1038480},"parameter totals")
    costs={}
    for n in (11,12):
        heads={"M0":2*d*h,"M1":2*n*d*d+4*n*d+2*d*r+(2*d+r)*d}
        triangular=64*n*d*d+6*n*(n+1)*d+d*512
        dense=64*n*d*d+12*n*n*d+d*512
        costs[str(n)]={"V03_triangular":{m:triangular+v for m,v in heads.items()},
                       "implemented_dense_matmul":{m:dense+v for m,v in heads.items()}}
        for kind in costs[str(n)].values():req(abs(kind["M1"]/kind["M0"]-1)<=.05,"static MAC delta")
    req(costs["11"]["V03_triangular"]=={"M0":9038176,"M1":9293760},"n11 parent MAC")
    req(costs["12"]["V03_triangular"]=={"M0":9857120,"M1":10138240},"n12 parent MAC")
    # Full dense score matmul has masked positions; no false triangular execution claim.
    per_arm={}
    for m in totals:
        for label in ("true","sham"):
            eval_rows=5120 if label=="true" else 1280
            n11=costs["11"]["implemented_dense_matmul"][m]
            n12=costs["12"]["implemented_dense_matmul"][m]
            per_arm[m+"|"+label]={"training_batches":64,"evaluation_batches":eval_rows//16,
                "native_continuation_batches_max":80,
                "illustrative_MAC_equiv":(3*1024+eval_rows)*n11+1280*n12}
    return {"base":base,"head":{"M0":m0,"M1":m1},"total":totals,
            "text_path_module_parameters_excluding_patch":{m:v-(192*d+d) for m,v in totals.items()},
            "parameter_difference_percent":100*abs(totals["M1"]/totals["M0"]-1),
            "MAC_per_row":costs,"per_arm":per_arm,
            "dense_illustrative_total":2*sum(v["illustrative_MAC_equiv"] for v in per_arm.values()),
            "actual_matching":"UNMEASURED","actual_feasibility":"HOLD",
            "notes":"CPU FP32 parameters; dense masked matmul estimate excludes LN, softmax, elementwise, optimizer, actual backward, logging and memory/IO. Active module counts are static; embedding row use and optimizer decay require actual audit. 3x training multiplier illustrative only."}

def make_dummy_records(index,kind):
    steps=range(65) if kind=="true" else scorer.CHECKPOINTS
    result={}
    for step in steps:
        rows=[]
        for k,r in sorted(index.items()):
            if step not in scorer.CHECKPOINTS and r["op"]!="XOR":continue
            good=kind=="true" and step>0
            z0,z1=((1-r["label"]),r["label"]) if good else (0,0)
            item={"id":k,"z0":z0,"z1":z1}
            if step in scorer.CHECKPOINTS:item["native_ids"]=[2]
            rows.append(item)
        result[step]=rows
    return result

def main():
    req(not ROSTER.exists() and not EVIDENCE.exists(),"outputs already exist; no retry")
    pins={k:sha_bytes(Path(k).read_bytes()) for k in PINNED}
    req(pins==PINNED,"source pin mismatch")
    source_paths=("TRIA_S1_MODEL_V01.py","TRIA_S1_DATA_V01.py","TRIA_S1_SCORER_V01.py",Path(__file__).name)
    for name in source_paths:
        raw=Path(name).read_bytes()
        ast.parse(raw,filename=name)
        compile(raw,name,"exec")
    source=ast.parse(Path("TRIA_S1_MODEL_V01.py").read_bytes())
    req(all(isinstance(n,(ast.Expr,ast.Import,ast.ImportFrom,ast.Assign,ast.FunctionDef)) for n in source.body),"model import structure")
    req("TRIA_S1_MODEL_V01" not in sys.modules and "torch" not in sys.modules,"no model import")
    bundle=data.build_bundle()
    req(data.canonical(bundle)==data.canonical(data.build_bundle()),"determinism")
    cert=scorer.certify(bundle)
    index=scorer.validate_rows(bundle["rows"]);edges=cert["edges"]
    fixtures={}
    def check(name,ok):
        req(ok,name);fixtures[name]="PASS"
    check("unique_split",len(index)==256 and cert["train"]==cert["heldout"]==128)
    check("edge_counts",Counter(e["kind"] for e in edges)=={"XOR_LAYOUT":480,"XOR_BIT":64,"COPY_SEMANTIC":32,"COPY_RENDER":64})
    check("AND_minority",sum(r["op"]=="AND" and r["label"]==1 for r in index.values())==16)
    check("codec_pinned",pp.vocabulary_symbol(1)==("control","BOS") and pp.vocabulary_symbol(2)==("control","EOS") and pp.encode_answer(0)==(128,2) and pp.encode_answer(1)==(129,2))
    for r in bundle["rows"]:
        for i,token in enumerate(r["token_ids"]):
            pp.token_event(3 if i in (0,10) else 0,token)
    check("all_2816_roster_tokens_codec_valid",True)
    ii=next(i for i,r in enumerate(bundle["rows"]) if r["op"]=="COPY-L" and r["bits"]==[0,1])
    for name in ("swap_roles","swap_record_order","flip_label","wrong_split","extra_token","role_id_as_answer","extra_metadata"):
        rows=copy.deepcopy(bundle["rows"]);r=rows[ii];t=r["token_ids"]
        if name=="swap_roles":t[6],t[8]=t[8],t[6]
        elif name=="swap_record_order":t[6:10]=t[8:10]+t[6:8]
        elif name=="flip_label":r["label"]=1-r["label"]
        elif name=="wrong_split":r["split"]="TRAIN" if r["split"]=="HELDOUT" else "HELDOUT"
        elif name=="extra_token":t.append(128+r["label"])
        elif name=="role_id_as_answer":t[6]=128+r["label"]
        else:r["model_metadata"]=r["split"]
        check("reject_"+name,rejects(lambda:scorer.validate_rows(rows)))
    schedules=copy.deepcopy(bundle["schedules"])
    schedules["1729"][0]["sham_labels"][0]^=1
    check("reject_sham_mutation",rejects(lambda:scorer.validate_schedules(schedules,index)))
    for gold in (0,1):
        token=128+gold
        good=scorer.native([token,2],gold);wrong=scorer.native([token,1],gold);early=scorer.native([2],gold)
        check(f"codec_valid_{token}_EOS2",good["exact"] and good["continuations"]==1 and pp.parse_native_answer([token,2],answer_type="integer")==gold)
        check(f"codec_reject_{token}_BOS1",not wrong["exact"] and wrong["valid"] and wrong["continuations"]==1 and rejects(lambda:pp.parse_native_answer([token,1],answer_type="integer")))
        check(f"codec_early_EOS_gold{gold}",not early["valid"] and not early["exact"] and early["continuations"]==0 and rejects(lambda:pp.parse_native_answer([2],answer_type="integer")))
        check(f"wrong_valid_answer_gold{gold}",not scorer.native([129-gold,2],gold)["exact"] and scorer.native([129-gold,2],gold)["continuations"]==1)
    check("native_first_tie",scorer.raw_greedy([0.]*512)==0)
    check("restricted_tie",scorer.restricted(0.,0.,0)["pred"]==0 and not scorer.restricted(0.,0.,0)["margin_gate"])
    check("margin_inclusive",scorer.restricted(0.,.05,1)["margin_gate"] and not scorer.restricted(0.,.049,1)["margin_gate"])
    check("nonfinite_rejected",rejects(lambda:scorer.restricted(float("nan"),0.,0)))
    check("continuation_missing_rejected",rejects(lambda:scorer.native([128],0)))
    true_records=make_dummy_records(index,"true");sham_records=make_dummy_records(index,"sham")
    tr=scorer.score_arm(true_records,"true",index,edges,[1.]*64)
    sh=scorer.score_arm(sham_records,"sham",index,edges)
    check("dummy_joint_behavior",tr["B"] and not sh["E"] and tr["heldout64"]==32 and tr["heldout0"]==sh["heldout64"]==16)
    check("native_independent_of_binary_gate",all(v["native_exact"]==0 for v in tr["native"].values()))
    check("dummy_W0_match",scorer.w0_equal(true_records[0],sham_records[0],"a"*64,"a"*64) and not scorer.w0_equal(true_records[0],sham_records[0],"a"*64,"b"*64))
    bad=copy.deepcopy(true_records);bad[53][0]["z0"]=bad[53][0]["z1"]=0
    check("continuous_gate_rejects_single_bad_state",not scorer.score_arm(bad,"true",index,edges,[1.]*64)["B"])
    check("zero_update_rejected",not scorer.score_arm(true_records,"true",index,edges,[0.]+[1.]*63)["B"])
    missing=copy.deepcopy(true_records);missing[53].pop()
    check("missing_observation_rejected",rejects(lambda:scorer.score_arm(missing,"true",index,edges,[1.]*64)))
    ok={k:True for k in scorer.AUDITS}
    expected=(("STOP_NO_JOINT_SOLUTION","HOLD_MIXED","SCOPED_M1_PACKAGE_SIGNAL"),
              ("HOLD_MIXED","HOLD_MIXED","HOLD_MIXED"),
              ("REJECT_M1_PRIORITY","REJECT_M1_PRIORITY","NO_M1_NECESSITY"))
    for i in range(3):
        for j in range(3):
            pairs={}
            for m,count in (("M0",i),("M1",j)):
                for n,s in enumerate(scorer.SEEDS):
                    pairs[(m,s)]=(dict(tr,B=n<count),sh,True)
            result=scorer.adjudicate(pairs,ok)
            check(f"decision_{i}_{j}",result["verdict"]==expected[i][j] and result["architecture_selection"]=="NONE")
    pairs={(m,s):(tr,sh,True) for m in ("M0","M1") for s in scorer.SEEDS}
    check("invalid_audit_precedence",scorer.adjudicate(pairs,dict(ok,resource=False))["verdict"]=="HOLD_INVALID_AUDIT")
    first=("M0",1729)
    pairs[first]=(tr,dict(sh,E=True),True)
    check("sham_confounds",scorer.adjudicate(pairs,ok)["verdict"]=="HOLD_SHAM_OR_ATTRIBUTION")
    pairs[first]=(tr,dict(sh,heldout64=28),True)
    check("attribution_4_rejected",scorer.adjudicate(pairs,ok)["verdict"]=="HOLD_SHAM_OR_ATTRIBUTION")
    pairs[first]=(tr,dict(sh,heldout64=27),True)
    check("attribution_5_accepted",scorer.adjudicate(pairs,ok)["verdict"]=="NO_M1_NECESSITY")
    pairs[first]=(tr,sh,False)
    check("W0_mismatch_HOLD",scorer.adjudicate(pairs,ok)["verdict"]=="HOLD_W0_MISMATCH")
    check("no_tensor_backend_imported","torch" not in sys.modules and "TRIA_S1_MODEL_V01" not in sys.modules)
    cost=static_cost()
    roster_bytes=data.canonical(bundle)
    cert["roster_sha256"]=sha_bytes(roster_bytes)
    # Dummy observations not persisted as scientific evidence.
    out={"schema":"tria.s1.static.audit.v1","status":"PASS_SCOPED_NO_MODEL",
         "pins":pins,"audit_source_sha256":sha_bytes(Path(__file__).read_bytes()),
         "compiled":list(source_paths),"roster_bytes":len(roster_bytes),
         "certificate":cert,"fixtures":fixtures,"static_cost":cost,
         "scientific_observations":0,"model_constructed":False,"model_forward":False,
         "backward":False,"optimizer_update":False,"training":False,"resource_measurement":False,
         "S2":"LOCKED","S3":"LOCKED","actual_feasibility":"HOLD","architecture_selection":"NONE",
         "serialization":"ASCII compact sorted JSON, allow_nan=False; float values not rounded; future raw FP32 logits and full audit evidence required"}
    with ROSTER.open("xb") as f:f.write(roster_bytes)
    with EVIDENCE.open("xb") as f:f.write(data.canonical(out))
    print(json.dumps({"status":out["status"],"fixtures":len(fixtures),"rows":cert["rows"],
                      "edges":len(edges),"roster_sha256":cert["roster_sha256"],
                      "evidence_sha256":sha_bytes(EVIDENCE.read_bytes()),"model_forward":False}))

if __name__=="__main__":
    main()
