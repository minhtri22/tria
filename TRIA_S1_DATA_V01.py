"""S1 finite roster and schedules. Standard library only; no model.
Only token_ids enter a future model. Other fields belong to the scorer.
"""
from itertools import product
import hashlib
import json

OPS=("COPY-L","COPY-R","AND","XOR")
PATTERNS=((0,0),(0,1),(1,0),(1,1))
SEEDS=(1729,203)
LAYOUTS=tuple(product((0,1),repeat=4))
OP_IDS=dict(zip(OPS,(40,41,42,43)))
ALIASES=((48,49),(50,51))
TOKEN_MAP={"bos":1,"eos":2,"query":9,"context":[32,33],
           "operators":OP_IDS,"role_aliases":ALIASES,"values":[128,129]}
TRUTH={"COPY-L":(0,0,1,1),"COPY-R":(0,1,0,1),"AND":(0,0,0,1),"XOR":(0,1,1,0)}

def canonical(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False).encode("ascii")

def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()

def bits_key(bits):
    return "".join(map(str,bits))

def row_id(op,layout,bits):
    return op+"|"+bits_key(layout)+"|"+bits_key(bits)

def generate_roster():
    rows=[]
    for layout in LAYOUTS:
        c0,c1,a,o=layout
        left,right=ALIASES[a]
        for op in OPS:
            for i,(x,y) in enumerate(PATTERNS):
                records=[left,128+x,right,128+y] if o==0 else [right,128+y,left,128+x]
                tokens=[1,32+c0,32+c1,OP_IDS[op],left,right]+records+[9]
                rows.append({"id":row_id(op,layout,(x,y)),
                             "split":"TRAIN" if sum(layout)%2==0 else "HELDOUT",
                             "layout":list(layout),"op":op,"bits":[x,y],
                             "token_ids":tokens,"label":TRUTH[op][i]})
    return rows

def _hash_key(value):
    return hashlib.sha256(value.encode("ascii")).hexdigest()

def schedule(seed,rows):
    if seed not in SEEDS:
        raise ValueError("seed")
    index={row["id"]:row for row in rows if row["split"]=="TRAIN"}
    if len(index)!=128:
        raise ValueError("TRAIN roster count")
    batches=[]
    for epoch in range(8):
        layouts=sorted((l for l in LAYOUTS if sum(l)%2==0),
                       key=lambda l:(_hash_key(f"{seed}|{epoch}|{bits_key(l)}"),l))
        for layout in layouts:
            ids=[];true=[];sham=[];shifts={}
            for op in OPS:
                shift_order=sorted(range(4),key=lambda k:(
                    _hash_key(f"TRIA-V03-SHAM|{seed}|{bits_key(layout)}|{op}|{epoch//4}|{k}"),k))
                shift=shift_order[epoch%4]
                shifts[op]=shift
                for i,bits in enumerate(PATTERNS):
                    row=index[row_id(op,layout,bits)]
                    ids.append(row["id"]);true.append(row["label"])
                    sham.append(index[row_id(op,layout,PATTERNS[(i+shift)%4])]["label"])
            batches.append({"step":len(batches)+1,"epoch":epoch,"layout":list(layout),
                            "row_ids":ids,"true_labels":true,"sham_labels":sham,"shifts":shifts})
    return batches

def build_bundle():
    rows=generate_roster()
    return {"schema":"tria.s1.v03.roster.v1","token_map":TOKEN_MAP,
            "rows":rows,"schedules":{str(s):schedule(s,rows) for s in SEEDS}}
