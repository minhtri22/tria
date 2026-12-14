"""Targeted no-model coverage of matched reader branch not covered by route fixture."""
import json,struct,sys
from pathlib import Path
import numpy as np
import TRIA_PPB_CODEC_V01 as C
import TRIA_PPB_SCORER_V01 as S
from TRIA_PPB_OFFLINE_READER_V01 import audit
ROOT=C.BASE/"READER_MATCHED_QUAL_V01"
def main():
    C.need(sys.argv[1:]==["--qualify"],"fixture only")
    C.need(not C.ATTEMPT.exists() and not C.BACKUP.exists() and not (C.ROOT/"TRIA_PPB_EXECUTION_ADMISSION_V03.json").exists(),"scientific namespace absent")
    C.need(C.digest(C.ROOT/"TRIA_PPB_OFFLINE_READER_V01.py")=="941283096d49c4c340c719b43abba337fa80db317d9dc14f11ad12ac5f80ab94","reader pin")
    C.need(C.digest(C.BASE/"ROUTE_INTEGRATION_QUAL_V01/receipt.json")=="9d157043d297775240a9cbddfcf3ea579e0a1c5f87823bf5acd7f58226b1268a","route receipt")
    C.newroot(ROOT);w=C.Writer(ROOT/"decision");roster=C.roster("TRAIN");w.json("roster_train.json",roster)
    head={"w":[[0.]*112,[1.]+[0.]*111],"b":[0.,0.]}
    q0=[-.1]*4+[.1]*4
    qb=[q0]+[[-.02]*4+[.04]*4]*3+[[.2]*8]*13
    qp=[q0]+[[-.04]*4+[.1]*4]*6+[[.2]*8]*10
    index=[];cases={};pairs={};panels={}
    def save(tag,x,q,kind,op=None,rng=None):
        m=C.pack({"weight":("<f4",[1],struct.pack("<f",x))});o=C.pack({},{"groups":[],"present":{}});g=C.pack({"rng":("|u1",[1],b"a")})
        rec={"id":tag,"kind":kind,"panel":tag+"/train.json","model":tag+"/model.bin","model_sha256":w.put(tag+"/model.bin",m)}
        for k,v,alias in (("optimizer",o,op),("rng",g,rng)):
            if alias:
                rec[k]=alias[k];rec[k+"_sha256"]=alias[k+"_sha256"]
            else:
                rec[k]=tag+"/"+k+".bin";rec[k+"_sha256"]=w.put(rec[k],v)
        rows=[]
        for r,z in zip(roster,q):
            h=[z*(2*r["y"]-1)]+[0.]*111
            rows.append({"id":r["id"],"y":r["y"],"z":[0.,h[0]],"h":h,"route":[[[0,0] for _ in range(6)] for _ in range(8)]})
        panel={"rows":rows,"head":head,"training":False,"weight_binding":"UNBOUND_LOW_LEVEL_FRESH_INITIAL_STATE_PER_ROW"}
        w.json(rec["panel"],panel);w.json(tag+"/state.json",rec);panels[rec["panel"]]=panel
        return rec
    def dec(x,y):
        a,b=(panels[r["panel"]] for r in (x,y))
        w.json(y["id"]+"/decomposition.json",[S.decompose(i,j,head,head) for i,j in zip(a["rows"],b["rows"])])
    for seed in (1729,203):
        prefix=[]
        for t in range(9):
            r=save(f"{seed}/prefix/W{t:02d}",t*.125,q0,"prefix")
            if prefix:dec(prefix[-1],r)
            prefix.append(r);index.append(r)
        root=prefix[-1];tag=f"{seed}/fork_08"
        br=save(tag+"/B",1.125,qb[1],"candidate_B");dec(root,br)
        pr=save(tag+"/P_0",.875,qp[1],"candidate_P",root);dec(root,pr)
        pc={**pr,"id":tag+"/P_committed","kind":"fork_P","optimizer":br["optimizer"],"optimizer_sha256":br["optimizer_sha256"],"rng":br["rng"],"rng_sha256":br["rng_sha256"]}
        w.json(pc["id"]+"/state.json",pc)
        w.json(tag+"/decision.json",{"root":root,"B":br,"candidates":[{"record":pr}]})
        branches={}
        for name,first,qs,sign in (("B",br,qb,1),("P",pc,qp,-1)):
            seq=[root,first];index.append(first)
            for k in range(2,17):
                r=save(tag+f"/{name}_suffix/W{k:02d}",1+sign*k*.125,qs[k],"suffix")
                dec(seq[-1],r);seq.append(r);index.append(r)
            branches[name]=seq
        cases[str(seed)]={"prefix":prefix,"fork":{"root":root,"ordinal":8,"I0":list(range(4)),"P0":list(range(4,8)),"branches":branches}}
        pairs[str(seed)]=S.pair(qb,qp,[.125]*16,[.125]*16,list(range(4,8)))
    counts=dict.fromkeys(C.Counts.caps,0);counts.update({"states":82,"updates":80,"candidates":4,"adamw":78,"loss":624,"train":672})
    primary={"pairs":pairs,"verdict":S.verdict(pairs),"eligible":2}
    C.need(primary["verdict"]=="PASS_SCOPED","synthetic expected")
    w.json("committed_index.json",index);w.json("cases.json",cases);w.json("counts.json",counts);w.json("primary.json",primary)
    mh=w.seal();w.json("terminal.json",{"status":"FIXTURE","manifest_sha256":mh,"candidate":primary["verdict"],"counts":counts})
    ii,cc,pp,hh=audit(w.root,np);C.need(pp==primary and len(ii)==82 and hh==mh,"matched audit")
    receipt={"status":"PASS_SCOPED_MATCHED_READER_FIXTURE","reader_sha256":C.digest(C.ROOT/"TRIA_PPB_OFFLINE_READER_V01.py"),"route_receipt_sha256":"9d157043d297775240a9cbddfcf3ea579e0a1c5f87823bf5acd7f58226b1268a","fixture_manifest_sha256":mh,"matched_seeds":2,"committed_states":82,"candidate_records":4,"synthetic_primary":pp["verdict"],"actual_model_constructed":False,"actual_probe_execution":False,"scientific_updates":0,"scientific_execution_authorized":False}
    C.put(ROOT/"receipt.json",C.js(receipt));print(json.dumps({"status":receipt["status"],"receipt_sha256":C.digest(ROOT/"receipt.json"),"fixture_manifest_sha256":mh}),flush=True)
if __name__=="__main__":main()
