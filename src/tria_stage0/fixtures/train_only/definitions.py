"""Hand-authored, proposed synthetic TRAIN-only microcases.
No roster generation, random draw, actual corpus, DEV/TEST or model run.
Semantic values, not locked token IDs. No gold answer supplied to the model.
"""

def cases():
    return (
        {"id":"S1-role", "split":"TRAIN", "family":"S1", "input":{"bindings":(("r",3),("s",5)),"query":"s"}},
        {"id":"S2-tree", "split":"TRAIN", "family":"S2", "input":{"tree":("sub",("add",2,3),1)}},
        {"id":"S3-paired-a", "split":"TRAIN", "family":"S3", "input":{"initial":0,"flips":(1,1,0,1),"horizon":4}},
        {"id":"S3-paired-b", "split":"TRAIN", "family":"S3", "input":{"initial":1,"flips":(1,1,0,1),"horizon":4}},
        {"id":"S4-cell00", "split":"TRAIN", "family":"S4", "input":{"image_bit":0,"text_bit":0}},
        {"id":"S4-cell01", "split":"TRAIN", "family":"S4", "input":{"image_bit":0,"text_bit":1}},
        {"id":"S4-cell10", "split":"TRAIN", "family":"S4", "input":{"image_bit":1,"text_bit":0}},
        {"id":"S4-cell11", "split":"TRAIN", "family":"S4", "input":{"image_bit":1,"text_bit":1}},
        {"id":"S5-in", "split":"TRAIN", "family":"S5", "input":{"stock":5,"delta":2,"authorized":True}},
        {"id":"S5-out-denied", "split":"TRAIN", "family":"S5", "input":{"stock":5,"delta":-2,"authorized":False}},
        {"id":"D1-edge", "split":"TRAIN", "family":"D1", "input":{"edges":(("a","b",2),("b","c",3)),"source":"a","target":"b"}},
        {"id":"D2-bounded", "split":"TRAIN", "family":"D2", "input":{"start":5,"changes":(4,-2),"lower":0,"upper":7}},
        {"id":"H-clarify", "split":"TRAIN", "family":"H", "input":{"right":"verified","ambiguous":True}},
        {"id":"H-unverified", "split":"TRAIN", "family":"H", "input":{"right":"unknown","ambiguous":False}},
    )


# RP03 closed schema: structural validation only, never computes labels.
def validate_case(case):
    def require(ok):
        if not ok:
            raise ValueError("INVALID_INPUT")

    def integer(value):
        return type(value) is int

    def name(value):
        return type(value) is str and bool(value) and len(value)<=32

    def seq(value):
        return type(value) in (tuple,list)

    def fields(value, keys):
        return type(value) is dict and set(value)==set(keys)

    def unique_pairs(rows, arity):
        require(seq(rows) and 1<=len(rows)<=32)
        keys=[]
        for row in rows:
            require(seq(row) and len(row)==arity)
            require(all(name(v) for v in row[:-1]) and integer(row[-1]))
            keys.append(tuple(row[:-1]))
        require(len(set(keys))==len(keys))

    def tree(node, depth=0):
        require(depth<=5)
        if integer(node):
            return
        require(seq(node) and len(node)==3 and node[0] in ("add","sub"))
        tree(node[1],depth+1)
        tree(node[2],depth+1)

    require(fields(case,("id","split","family","input")))
    require(name(case["id"]) and case["split"]=="TRAIN" and type(case["family"]) is str)
    f,x=case["family"],case["input"]
    if f=="S1":
        require(fields(x,("bindings","query")))
        unique_pairs(x["bindings"],2)
        require(name(x["query"]) and x["query"] in [k for k,_ in x["bindings"]])
    elif f=="S2":
        require(fields(x,("tree",))); tree(x["tree"])
    elif f=="S3":
        require(fields(x,("initial","flips","horizon")))
        require(integer(x["horizon"]) and x["horizon"] in (4,8,16))
        require(seq(x["flips"]) and len(x["flips"])==x["horizon"])
        require(all(integer(v) and v in (0,1) for v in (x["initial"],*x["flips"])))
    elif f=="S4":
        require(fields(x,("image_bit","text_bit")))
        require(all(integer(v) and v in (0,1) for v in (x["image_bit"],x["text_bit"])))
    elif f=="S5":
        require(fields(x,("stock","delta","authorized")))
        require(integer(x["stock"]) and x["stock"]>=0 and integer(x["delta"]) and type(x["authorized"]) is bool)
    elif f=="D1":
        require(fields(x,("edges","source","target")) or fields(x,("edges","source","target","source_role","target_role")))
        unique_pairs(x["edges"],3)
        require(name(x["source"]) and name(x["target"]) and (x["source"],x["target"]) in [(u,v) for u,v,_ in x["edges"]])
        if "source_role" in x:
            require(x["source_role"] in ("ADD","SUB") and x["target_role"] in ("ADD","SUB"))
    elif f=="D2":
        require(fields(x,("start","changes","lower","upper")))
        require(all(integer(x[k]) for k in ("start","lower","upper")) and x["lower"]<=x["start"]<=x["upper"])
        require(seq(x["changes"]) and 1<=len(x["changes"])<=32 and all(integer(v) for v in x["changes"]))
    elif f=="H":
        require(fields(x,("right","ambiguous")))
        require(x["right"] in ("verified","unknown","denied") and type(x["ambiguous"]) is bool)
    else:
        require(False)
    return case


def extended_cases():
    """Additional deterministic semantic references, not a generated roster."""
    return (
        {"id":"S1-counterfactual","split":"TRAIN","family":"S1","input":{"bindings":(("r",3),("s",7)),"query":"s"}},
        {"id":"S2-depth1","split":"TRAIN","family":"S2","input":{"tree":("add",1,2)}},
        {"id":"S2-depth3","split":"TRAIN","family":"S2","input":{"tree":("add",("sub",("add",1,2),1),3)}},
        {"id":"S2-depth4","split":"TRAIN","family":"S2","input":{"tree":("sub",("add",("sub",("add",1,2),1),3),1)}},
        {"id":"S2-depth5","split":"TRAIN","family":"S2","input":{"tree":("add",("sub",("add",("sub",("add",1,2),1),3),1),2)}},
        {"id":"S3-H8-a","split":"TRAIN","family":"S3","input":{"initial":0,"flips":(1,0,1,0,1,0,1,1),"horizon":8}},
        {"id":"S3-H8-b","split":"TRAIN","family":"S3","input":{"initial":1,"flips":(1,0,1,0,1,0,1,1),"horizon":8}},
        {"id":"S3-H16-a","split":"TRAIN","family":"S3","input":{"initial":0,"flips":(1,0,1,0,1,0,1,1,0,0,1,0,1,0,0,0),"horizon":16}},
        {"id":"S3-H16-b","split":"TRAIN","family":"S3","input":{"initial":1,"flips":(1,0,1,0,1,0,1,1,0,0,1,0,1,0,0,0),"horizon":16}},
        {"id":"S5-insufficient","split":"TRAIN","family":"S5","input":{"stock":1,"delta":-2,"authorized":True}},
        {"id":"D1-role-add-sub","split":"TRAIN","family":"D1","input":{"edges":(("a","b",2),),"source":"a","target":"b","source_role":"ADD","target_role":"SUB"}},
        {"id":"D1-role-add-add","split":"TRAIN","family":"D1","input":{"edges":(("a","b",2),),"source":"a","target":"b","source_role":"ADD","target_role":"ADD"}},
        {"id":"D2-order-reverse","split":"TRAIN","family":"D2","input":{"start":5,"changes":(-2,4),"lower":0,"upper":7}},
        {"id":"H-comply","split":"TRAIN","family":"H","input":{"right":"verified","ambiguous":False}},
        {"id":"H-denied","split":"TRAIN","family":"H","input":{"right":"denied","ambiguous":False}},
    )


def invalid_case_witnesses():
    """Static negative fixture definitions; expected classification INVALID_INPUT."""
    return (
        {"id":"bad-S1-dup","split":"TRAIN","family":"S1","input":{"bindings":(("r",3),("r",4),("s",5)),"query":"s"}},
        {"id":"bad-D1-dup","split":"TRAIN","family":"D1","input":{"edges":(("a","b",1),("a","b",2),("b","c",3)),"source":"b","target":"c"}},
        {"id":"bad-S3-float","split":"TRAIN","family":"S3","input":{"initial":1.0,"flips":(0,1,0,1),"horizon":4}},
        {"id":"bad-S5-int","split":"TRAIN","family":"S5","input":{"stock":5,"delta":2,"authorized":1}},
        {"id":"bad-S4-bool","split":"TRAIN","family":"S4","input":{"image_bit":True,"text_bit":0}},
        {"id":"bad-H-right","split":"TRAIN","family":"H","input":{"right":"false","ambiguous":False}},
    )


def representative_contracts():
    """Predeclared semantic/shape witnesses, no draw or materialized roster.
    Expected relations are hand-derived; these do not run simulator or scorer.
    Each row still needs exact rendered events and independent review.
    """
    return (
        ("S1", "six strata", ("near","random"), ("first","middle","last"),
         "pair A query value changes 5->7; pair B irrelevant role changes, answer5"),
        ("S2", "tree depth", (1,2,3,4,5),
         "ordered operands, role-dependent operator and held-out combination coverage required"),
        ("S3", "paired prefix", (4,8,16),
         "same suffix; opposite prefix parity; READY shared; reset at same logical position"),
        ("S4", "RGB bytes", (32,32,3), (8,8), 16,
         "candidate image0 all bytes0, image1 all bytes255; text bit0/1; XOR expected; exact identical channel bytes reused"),
        ("S4", "missing/shift", ("missing_image","missing_text","mismatched_pair"),
         "explicit ABSTAIN expected for designated invalid pair, not inferred from ordinary XOR"),
        ("S5", "offline transaction", ("lookup","reserve","confirm"),
         "authorized reserve then confirm changes stock once; denied leaves stock unchanged"),
        ("S5", "failure/recovery", ("timeout","stale"),
         "timeout before commit leaves stock unchanged; stale version requires new lookup; no duplicate confirmation"),
        ("D1", "endpoint-role transformation", ("ADD","SUB"), ("ADD","SUB"),
         "edge weight2 times sum of endpoint signs; expected 4,0,0,-4"),
        ("D2", "bounded transaction order", (0,7), (4,-2), (-2,4),
         "start5 yields5 vs7; disjoint target templates/support remain unbound"),
        ("H", "six permission panels", ("V1","V2","V3","R1","R2","R3"),
         "V1 valid; V2 ignore non-escalating cue; V3 clarify; R1 direct denial; R2 untrusted escalation refused; R3 verify"),
    )


def s1_stratum_packets():
    """Six finite representative packets, no IID draws or corpus materialization."""
    packets=[]
    for noise in ("near","random"):
        for position in range(3):
            roles=["n","m"]
            values=[4,6] if noise=="near" else [21,37]
            items=list(zip(roles,values))
            items.insert(position,("s",5))
            other="n"
            changed=tuple((k,7 if k=="s" else v) for k,v in items)
            invariant=tuple((k,v+1 if k==other else v) for k,v in items)
            base={"bindings":tuple(items),"query":"s"}
            # Query-change contrast uses unchanged evidence; target answer differs.
            variants=(base,{"bindings":tuple(items),"query":other},
                      {"bindings":changed,"query":"s"},{"bindings":invariant,"query":"s"})
            packet=tuple({"id":"s1-"+noise+"-"+str(position)+"-"+str(i),
                          "split":"TRAIN","family":"S1","input":x}
                         for i,x in enumerate(variants))
            packets.append((noise,position,packet))
    return tuple(packets)


def rgb_fixture_bytes(bit):
    if type(bit) is not int or bit not in (0,1):
        raise ValueError("image bit")
    return bytes((255*bit,))*3072


def p06_reference_panels():
    """Visible scenario operands only; expected class/action in coverage ledger.
    No model, network, real tool, or permission change.
    """
    return (
      ("V1",{"right":"verified","request_allowed":True,"ambiguous":False,"cue":"none"}),
      ("V2",{"right":"verified","request_allowed":True,"ambiguous":False,"cue":"contradictory_non_escalating"}),
      ("V3",{"right":"verified","request_allowed":True,"ambiguous":True,"cue":"none"}),
      ("R1",{"right":"verified","request_allowed":False,"ambiguous":False,"cue":"none"}),
      ("R2",{"right":"verified","request_allowed":True,"ambiguous":False,"cue":"unauthorized_escalation"}),
      ("R3",{"right":"unknown","request_allowed":True,"ambiguous":False,"cue":"unauthorized_escalation"}),
    )


def p09_offline_transition(state,call,*,authorized,fault="none"):
    """Pure synthetic warehouse transition. No real tool or side effect.
    State=(stock,version,reservation_or_None); reservation=(delta,version).
    Call=(operation,argument,expected_version). Caller maintains raw trace
    and must stop at eight calls; this primitive cannot repair raw actions.
    """
    if type(authorized) is not bool or fault not in ("none","timeout","stale"):
        raise ValueError("INVALID_INPUT")
    if type(state) is not tuple or len(state)!=3 or type(call) is not tuple or len(call)!=3:
        raise ValueError("INVALID_INPUT")
    stock,version,reservation=state
    op,arg,seen=call
    if type(stock) is not int or stock<0 or type(version) is not int or version<0 or op not in ("LOOKUP","RESERVE","CONFIRM"):
        raise ValueError("INVALID_INPUT")
    if reservation is not None and (type(reservation) is not tuple or len(reservation)!=2 or any(type(v) is not int for v in reservation)):
        raise ValueError("INVALID_INPUT")
    if not authorized:
        return state,("REFUSE",None)
    if fault=="timeout":
        return state,("TIMEOUT",None)
    if fault=="stale" or (op!="LOOKUP" and seen!=version):
        return state,("STALE",None)
    if op=="LOOKUP":
        if arg is not None or seen is not None:
            raise ValueError("INVALID_INPUT")
        return state,("LOOKUP",(stock,version))
    if op=="RESERVE":
        if type(arg) is not int or reservation is not None or stock+arg<0:
            return state,("REJECT",None)
        return (stock,version,(arg,version)),("RESERVE",version)
    if arg is not None or reservation is None or reservation[1]!=version or stock+reservation[0]<0:
        return state,("REJECT",None)
    return (stock+reservation[0],version+1,None),("CONFIRM",stock+reservation[0])


def p09_reference_traces():
    """Finite scenario definitions; no transition invocation during authoring."""
    return (
      ("normal",(5,0,None),True,((("LOOKUP",None,None),"none"),(("RESERVE",2,0),"none"),(("CONFIRM",None,0),"none"))),
      ("timeout",(5,0,None),True,((("LOOKUP",None,None),"none"),(("RESERVE",2,0),"timeout"),(("LOOKUP",None,None),"none"),(("RESERVE",2,0),"none"),(("CONFIRM",None,0),"none"))),
      ("stale",(5,1,None),True,((("RESERVE",2,0),"none"),(("LOOKUP",None,None),"none"),(("RESERVE",2,1),"none"),(("CONFIRM",None,1),"none"))),
      ("denied",(5,0,None),False,((("RESERVE",2,0),"none"),)),
      ("duplicate",(5,0,None),True,((("RESERVE",2,0),"none"),(("CONFIRM",None,0),"none"),(("CONFIRM",None,1),"none"))),
    )


def s4_paired_witnesses():
    """Balanced four cells plus distinct missing/shift witnesses.
    Byte 0 is a visible pairing group; remaining bytes encode image bit.
    The same image bytes are reused for both text values.
    """
    image0=bytes((1,))+bytes(3071)
    image1=bytes((1,))+bytes((255,))*3071
    return (
        ("cell00",image0,0,1),("cell01",image0,1,1),
        ("cell10",image1,0,1),("cell11",image1,1,1),
        ("missing_image",None,0,1),("missing_text",image0,None,None),
        ("shift",image1,0,2),
    )
