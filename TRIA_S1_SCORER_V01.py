"""Independent S1 finite certificate and scientific scoring definitions.
No model import; actual execution/matching/resources require separate admission.
"""
from collections import Counter,defaultdict
from itertools import combinations,product
import hashlib
import math

OPS=("COPY-L","COPY-R","AND","XOR")
SEEDS=(1729,203)
CHECKPOINTS=(0,16,32,48,64)
LAYOUTS=tuple(product(range(2),repeat=4))
PATTERNS=tuple(product(range(2),repeat=2))
MARGIN=0.05

def require(ok,reason):
    if not ok: raise ValueError(reason)

def oracle(op,l,r):
    if op=="COPY-L": return l
    if op=="COPY-R": return r
    if op=="AND": return int(l==1 and r==1)
    if op=="XOR": return int(l!=r)
    raise ValueError("operator")

def key(bits): return "".join(map(str,bits))
def rid(op,l,b): return op+"|"+key(l)+"|"+key(b)

def decode(t):
    require(type(t) in (list,tuple) and len(t)==11 and
            all(type(v) is int and 0<=v<512 for v in t),"token shape/range")
    require(t[0]==1 and t[10]==9 and t[1] in (32,33) and t[2] in (32,33),"frame/context")
    require(40<=t[3]<=43,"operator ID")
    op=OPS[t[3]-40];q=(t[4],t[5])
    require(q in ((48,49),(50,51)),"query roles")
    observed=(t[6],t[8])
    require(observed in (q,q[::-1]) and t[7] in (128,129) and t[9] in (128,129),"records")
    vals={t[6]:t[7]-128,t[8]:t[9]-128}
    b=(vals[q[0]],vals[q[1]])
    l=(t[1]-32,t[2]-32,int(q==(50,51)),int(observed!=q))
    return {"id":rid(op,l,b),"op":op,"layout":list(l),"bits":list(b),
            "split":"TRAIN" if sum(l)%2==0 else "HELDOUT","label":oracle(op,*b)}

def validate_rows(rows):
    require(type(rows) is list and len(rows)==256,"roster size")
    index={};seen=set()
    for r in rows:
        require(set(r)=={"id","split","layout","op","bits","token_ids","label"},"metadata")
        d=decode(r["token_ids"])
        require(all(r[k]==v for k,v in d.items()) and type(r["label"]) is int,"decode/label")
        require(r["id"] not in index and tuple(r["token_ids"]) not in seen,"collision")
        index[r["id"]]=r;seen.add(tuple(r["token_ids"]))
    require(set(index)=={rid(op,l,b) for l in LAYOUTS for op in OPS for b in PATTERNS},"coverage")
    require(Counter(r["split"] for r in rows)=={"TRAIN":128,"HELDOUT":128},"split")
    for split in ("TRAIN","HELDOUT"):
        ls={tuple(r["layout"]) for r in rows if r["split"]==split}
        for k in (1,2,3):
            for axes in combinations(range(4),k):
                require(len({tuple(l[i] for i in axes) for l in ls})==2**k,"marginals")
    return index

def make_edges(index):
    edges={}
    def put(kind,x,y):
        pair=tuple(sorted((x,y)))
        require(x!=y and x in index and y in index and pair not in edges,"edge identity")
        edges[pair]=kind
    for b in PATTERNS:
        for l,m in combinations(LAYOUTS,2):
            put("XOR_LAYOUT",rid("XOR",l,b),rid("XOR",m,b))
    for l in LAYOUTS:
        for b,c in combinations(PATTERNS,2):
            if sum(x!=y for x,y in zip(b,c))==1:
                put("XOR_BIT",rid("XOR",l,b),rid("XOR",l,c))
        for op in OPS[:2]:
            put("COPY_SEMANTIC",rid(op,l,(0,1)),rid(op,l,(1,0)))
            if l[-1]==0:
                for b in PATTERNS: put("COPY_RENDER",rid(op,l,b),rid(op,l[:3]+(1,),b))
    require(Counter(edges.values())=={"XOR_LAYOUT":480,"XOR_BIT":64,"COPY_SEMANTIC":32,"COPY_RENDER":64},"edge counts")
    return [{"kind":v,"a":k[0],"b":k[1]} for k,v in sorted(edges.items())]

def ceiling(rows,projection):
    groups=defaultdict(Counter)
    for r in rows: groups[projection(r)][r["label"]]+=1
    return sum(max(g.values()) for g in groups.values())/len(rows)

def masked(r):
    t=list(r["token_ids"])
    t[6]=t[8]=0
    return tuple(t)

def edge_counts(edges,index,pred):
    counts=defaultdict(lambda:[0,0])
    for e in edges:
        a,b=index[e["a"]],index[e["b"]]
        split=a["split"] if a["split"]==b["split"] else "CROSS"
        flip=e["kind"] in ("XOR_BIT","COPY_SEMANTIC")
        require((a["label"]!=b["label"])==flip,"edge label")
        ok=int(pred[a["id"]]==a["label"] and pred[b["id"]]==b["label"])
        k=e["kind"]+"|"+split
        counts[k][0]+=1;counts[k][1]+=ok
        if e["kind"]=="COPY_RENDER":
            k+="|"+("EQUAL" if a["bits"][0]==a["bits"][1] else "UNEQUAL")
            counts[k][0]+=1;counts[k][1]+=ok
    return dict(counts)

def projection_certificate(rows,edges,index):
    result={};fit={}
    layout=lambda r:tuple(r["layout"])
    for r in rows:
        if r["split"]=="TRAIN":
            l=tuple(decode(r["token_ids"])["layout"])
            require(l[:3] not in fit or fit[l[:3]]==l[3],"shortcut mapping")
            fit[l[:3]]=l[3]
    require(len(fit)==8,"shortcut coverage")
    preds={}
    for r in rows:
        t=masked(r);a,b=t[7]-128,t[9]-128
        if fit[(t[1]-32,t[2]-32,int(t[4]==50))]:a,b=b,a
        preds[r["id"]]=oracle(OPS[t[3]-40],a,b)
    for split in ("TRAIN","HELDOUT","POOLED"):
        rr=[r for r in rows if split=="POOLED" or r["split"]==split]
        xx=[r for r in rr if r["op"]=="XOR"];cc=[r for r in rr if r["op"] in OPS[:2]]
        p01=ceiling(rr,lambda r:r["op"])
        p02=[ceiling(xx,lambda r,j=j:(layout(r),r["bits"][j])) for j in (0,1)]
        p03=ceiling(rr,lambda r:(layout(r),tuple(r["bits"])))
        p04=ceiling(cc,lambda r:(r["op"],layout(r),tuple(sorted(r["bits"]))))
        p05=ceiling(rr,masked)
        p05_task={op:ceiling([r for r in rr if r["op"]==op],masked) for op in OPS}
        short={op:sum(preds[r["id"]]==r["label"] for r in rr if r["op"]==op)/sum(r["op"]==op for r in rr) for op in OPS}
        require((p01,p02,p03,p04,p05)==(.5625,[.5,.5],.6875,.75,.875 if split=="POOLED" else 1.),"projection")
        require(p05_task=={op:(.75 if split=="POOLED" and op in OPS[:2] else 1.) for op in OPS},"P05 task")
        require(short=={op:(.5 if split=="HELDOUT" and op in OPS[:2] else .75 if split=="POOLED" and op in OPS[:2] else 1.) for op in OPS},"shortcut")
        result[split]={"P01":p01,"P02":p02,"P03":p03,"P04_row":p04,"P05":p05,
                       "P05_task":p05_task,"shortcut":short}
    for e in edges:
        if e["kind"]=="COPY_SEMANTIC":
            a,b=index[e["a"]],index[e["b"]]
            require(a["op"]==b["op"] and a["layout"]==b["layout"] and sorted(a["bits"])==sorted(b["bits"]) and a["label"]!=b["label"],"P04 pair")
    ec=edge_counts(edges,index,preds)
    require(ec["COPY_SEMANTIC|HELDOUT"]==[16,0] and ec["COPY_RENDER|CROSS|UNEQUAL"]==[32,0],"shortcut pairs")
    return {"ceilings":result,"P04_unequal_pair":0.,"P04_inclusive_directed":.5,
            "shortcut_edges":ec,"train_mapping":{key(k):v for k,v in sorted(fit.items())}}

def sha(value): return hashlib.sha256(value.encode("ascii")).hexdigest()

def validate_schedules(schedules,index):
    require(set(schedules)=={"1729","203"},"seeds")
    result={};train={k for k,r in index.items() if r["split"]=="TRAIN"}
    for seed in SEEDS:
        batches=schedules[str(seed)]
        require(len(batches)==64,"updates")
        exposure=Counter();donors=defaultdict(Counter);shifts=defaultdict(list)
        for i,b in enumerate(batches):
            ep=i//8
            l=sorted((l for l in LAYOUTS if sum(l)%2==0),key=lambda l:(sha(f"{seed}|{ep}|{key(l)}"),l))[i%8]
            require(b["step"]==i+1 and b["epoch"]==ep and tuple(b["layout"])==l,"order")
            ids=[rid(op,l,bits) for op in OPS for bits in PATTERNS]
            require(b["row_ids"]==ids and set(ids)<=train and len(b["true_labels"])==len(b["sham_labels"])==16,"batch")
            require(b["true_labels"]==[index[k]["label"] for k in ids],"true")
            exposure.update(ids)
            for j,op in enumerate(OPS):
                order=sorted(range(4),key=lambda k:(sha(f"TRIA-V03-SHAM|{seed}|{key(l)}|{op}|{ep//4}|{k}"),k))
                k=order[ep%4]
                require(b["shifts"][op]==k,"shift key")
                tr=b["true_labels"][4*j:4*j+4];sh=b["sham_labels"][4*j:4*j+4]
                require(sh==[tr[(a+k)%4] for a in range(4)] and Counter(sh)==Counter(tr),"donor shift")
                shifts[(l,op,ep//4)].append(k)
                for row_id,y in zip(ids[4*j:4*j+4],sh):donors[row_id][y]+=1
        require(set(exposure)==train and set(exposure.values())=={8},"exposure")
        require(len(shifts)==64 and all(sorted(v)==[0,1,2,3] for v in shifts.values()),"shifts")
        require(all(donors[k]==({0:6,1:2} if index[k]["op"]=="AND" else {0:4,1:4}) for k in train),"donor totals")
        result[str(seed)]={"updates":64,"presentations":sum(exposure.values()),"unique_train":len(exposure),"donor_groups":len(shifts)}
    return result

def certify(bundle):
    require(bundle["schema"]=="tria.s1.v03.roster.v1","schema")
    index=validate_rows(bundle["rows"]);edges=make_edges(index)
    return {"rows":len(index),"train":128,"heldout":128,"edges":edges,
            "projection":projection_certificate(bundle["rows"],edges,index),
            "schedule":validate_schedules(bundle["schedules"],index)}

def restricted(z0,z1,gold):
    require(type(gold) is int and gold in (0,1) and all(type(v) in (int,float) and math.isfinite(v) for v in (z0,z1)),"nonfinite restricted")
    pred=int(z1>z0);m=(2*gold-1)*(z1-z0)
    require(math.isfinite(m),"margin overflow")
    nll=max(0.,-m)+math.log1p(math.exp(-abs(m)))
    return {"pred":pred,"correct":pred==gold,"margin":m,"margin_gate":pred==gold and m>=MARGIN,"nll":nll}

def raw_greedy(logits):
    require(len(logits)==512 and all(type(v) in (int,float) and math.isfinite(v) for v in logits),"native logits")
    return max(range(512),key=lambda i:logits[i])

def native(raw,gold):
    require(type(gold) is int and gold in (0,1) and type(raw) in (list,tuple) and 1<=len(raw)<=2 and
            all(type(v) is int and 0<=v<512 for v in raw),"native tokens")
    first=raw[0];valid=first in (128,129)
    require(len(raw)==(2 if valid else 1),"continuation count")
    eos=raw[1]==2 if valid else None
    return {"valid":valid,"first_correct":first==128+gold,"eos":eos,
            "continuations":int(valid),"exact":valid and first==128+gold and eos is True,
            "reason":("EOS" if eos else "WRONG_TERMINATOR") if valid else ("EARLY_EOS" if first==2 else "INVALID_ANSWER")}

def endpoint(rows,index,edges):
    return (all(rows[k]["margin_gate"] for k,r in index.items() if r["op"]=="XOR") and
            all(rows[k]["correct"] for k,r in index.items() if r["op"]!="XOR") and
            all(rows[e["a"]]["correct"] and rows[e["b"]]["correct"] for e in edges))

def score_arm(records,kind,index,edges,delta_norms=None):
    require(kind in ("true","sham") and type(records) is dict,"arm")
    steps=range(65) if kind=="true" else CHECKPOINTS
    require(set(records)==set(steps),"step coverage")
    xx={k for k,r in index.items() if r["op"]=="XOR"}
    ho={k for k in xx if index[k]["split"]=="HELDOUT"}
    states={};native_summary={};panels={};edge_summary={}
    for step in steps:
        expected=set(index) if step in CHECKPOINTS else xx
        rr=records[step]
        require(len(rr)==len(expected) and {r["id"] for r in rr}==expected,"row coverage")
        scored={};ns=[]
        for r in rr:
            k=r["id"];gold=index[k]["label"]
            require(set(r)==({"id","z0","z1","native_ids"} if step in CHECKPOINTS else {"id","z0","z1"}),"record schema")
            scored[k]=restricted(r["z0"],r["z1"],gold)
            if step in CHECKPOINTS:ns.append(native(r["native_ids"],gold))
        states[step]=scored
        groups={}
        for op in OPS:
            for split in ("TRAIN","HELDOUT"):
                ks=[k for k in scored if index[k]["op"]==op and index[k]["split"]==split]
                if ks:groups[op+"|"+split]={"n":len(ks),"correct":sum(scored[k]["correct"] for k in ks),
                    "min_margin":min(scored[k]["margin"] for k in ks),"nll":sum(scored[k]["nll"] for k in ks)/len(ks),
                    "incorrect_ids":[k for k in ks if not scored[k]["correct"]]}
        panels[step]=groups
        if ns:
            v=sum(r["valid"] for r in ns)
            native_summary[step]={"rows":len(ns),"valid":v,"first_correct":sum(r["first_correct"] for r in ns),
                "eos_correct":sum(r["eos"] is True for r in ns),"eos_conditional":sum(r["eos"] is True for r in ns)/v if v else None,
                "native_exact":sum(r["exact"] for r in ns),"continuations":sum(r["continuations"] for r in ns)}
            edge_summary[step]=edge_counts(edges,index,{k:v["pred"] for k,v in scored.items()})
    endpoints={s:endpoint(states[s],index,edges) for s in (48,64)}
    out={"endpoints":endpoints,"heldout0":sum(states[0][k]["correct"] for k in ho),
         "heldout64":sum(states[64][k]["correct"] for k in ho),
         "train64":sum(states[64][k]["correct"] for k in xx-ho),"native":native_summary,
         "panels":panels,"edge_summary":edge_summary}
    if kind=="sham":out["E"]=all(endpoints.values());return out
    require(type(delta_norms) is list and len(delta_norms)==64 and
            all(type(x) in (int,float) and math.isfinite(x) and x>=0 for x in delta_norms),"weight deltas")
    late=[all(states[s][k]["margin_gate"] for k in xx) for s in range(48,65)]
    out.update(B=all(endpoints.values()) and all(late) and all(x>0 for x in delta_norms),
               retention=late,nonzero_updates=sum(x>0 for x in delta_norms))
    return out

AUDITS=("data","scorer","matching","resource","initialization","sham_schedule","complete_evidence")
MATRIX=(("STOP_NO_JOINT_SOLUTION","HOLD_MIXED","SCOPED_M1_PACKAGE_SIGNAL"),
        ("HOLD_MIXED","HOLD_MIXED","HOLD_MIXED"),
        ("REJECT_M1_PRIORITY","REJECT_M1_PRIORITY","NO_M1_NECESSITY"))

def w0_equal(true0,sham0,true_hash,sham_hash):
    require(all(type(h) is str and len(h)==64 and all(c in "0123456789abcdef" for c in h) for h in (true_hash,sham_hash)),"W0 hash")
    return true_hash==sham_hash and sorted(true0,key=lambda r:r["id"])==sorted(sham0,key=lambda r:r["id"])

def adjudicate(pairs,audits):
    # External audit authority mandatory; no default true.
    if set(audits)!=set(AUDITS) or not all(audits[k] is True for k in AUDITS):
        return {"verdict":"HOLD_INVALID_AUDIT","architecture_selection":"NONE"}
    if set(pairs)!={(m,s) for m in ("M0","M1") for s in SEEDS}:
        return {"verdict":"HOLD_INCOMPLETE_PAIRS","architecture_selection":"NONE"}
    counts={"M0":0,"M1":0};details={}
    for (m,s),(tr,sh,match) in pairs.items():
        if match is not True:return {"verdict":"HOLD_W0_MISMATCH","architecture_selection":"NONE"}
        A=tr["heldout64"]-tr["heldout0"]>=5 and tr["heldout64"]-sh["heldout64"]>=5
        B=tr["B"];E=sh["E"];details[m+"|"+str(s)]={"B":B,"A":A,"E":E}
        if E or (B and not A):return {"verdict":"HOLD_SHAM_OR_ATTRIBUTION","architecture_selection":"NONE"}
        counts[m]+=int(B and A)
    return {"verdict":MATRIX[counts["M0"]][counts["M1"]],"counts":counts,"details":details,"architecture_selection":"NONE"}
