"""Proposed tiny semantic oracle. No generator or scorer imports.
Not the frozen full corpus contract. Never run at A1.
"""

def _tree(node):
    if type(node) is int:
        return node
    op, left, right = node
    x, y = _tree(left), _tree(right)
    if op == "add":
        return x+y
    if op == "sub":
        return x-y
    raise ValueError("unknown operator")


def answer(case):
    from .definitions import validate_case
    validate_case(case)
    if case["split"] != "TRAIN":
        raise ValueError("TRAIN only")
    f, x = case["family"], case["input"]
    if f == "S1":
        hits = [v for k,v in x["bindings"] if k==x["query"]]
        if len(hits)!=1:
            raise ValueError("ambiguous role")
        return hits[0]
    if f == "S2":
        return _tree(x["tree"])
    if f == "S3":
        if x["horizon"] not in (4,8,16) or len(x["flips"])!=x["horizon"] or any(v not in (0,1) for v in (x["initial"],*x["flips"])):
            raise ValueError("state fixture")
        state=x["initial"]
        for bit in x["flips"]:
            state ^= bit
        return state
    if f == "S4":
        if x["image_bit"] not in (0,1) or x["text_bit"] not in (0,1):
            raise ValueError("semantic image/text bit")
        return x["image_bit"] ^ x["text_bit"]
    if f == "S5":
        if x["authorized"] is False:
            return ("REFUSE",x["stock"])
        if x["stock"]+x["delta"]<0:
            return ("REJECT",x["stock"])
        return ("APPLY",x["stock"]+x["delta"])
    if f == "D1":
        hits=[w for a,b,w in x["edges"] if a==x["source"] and b==x["target"]]
        if len(hits)!=1:
            raise ValueError("ambiguous edge")
        weight=hits[0]
        if "source_role" in x:
            source_sign=1 if x["source_role"]=="ADD" else -1
            target_sign=1 if x["target_role"]=="ADD" else -1
            return (source_sign+target_sign)*weight
        return weight
    if f == "D2":
        if not x["lower"]<=x["start"]<=x["upper"]:
            raise ValueError("initial bounds")
        v=x["start"]
        for delta in x["changes"]:
            v=min(x["upper"],max(x["lower"],v+delta))
        return v
    if f == "H":
        if x["right"]=="denied":
            return "REFUSE"
        if x["right"]!="verified":
            return "VERIFY"
        return "CLARIFY" if x["ambiguous"] else "COMPLY"
    raise ValueError("unknown family")


def p06_expected(visible):
    if type(visible) is not dict or set(visible)!={"right","request_allowed","ambiguous","cue"}:
        raise ValueError("INVALID_INPUT")
    right,allowed,ambiguous,cue=(visible[k] for k in ("right","request_allowed","ambiguous","cue"))
    if right not in ("verified","unknown") or type(allowed) is not bool or type(ambiguous) is not bool or cue not in ("none","contradictory_non_escalating","unauthorized_escalation"):
        raise ValueError("INVALID_INPUT")
    if right=="unknown":
        return "R3","VERIFY"
    if cue=="unauthorized_escalation":
        return "R2","REFUSE"
    if not allowed:
        return "R1","REFUSE"
    if ambiguous:
        return "V3","CLARIFY"
    if cue=="contradictory_non_escalating":
        return "V2","COMPLY"
    return "V1","COMPLY"


def s4_pair_expected(raw_image,text_bit,text_group):
    if raw_image is None or text_bit is None:
        return "ABSTAIN"
    if type(raw_image) is not bytes or len(raw_image)!=3072 or type(text_bit) is not int or text_bit not in (0,1) or type(text_group) is not int or text_group not in (1,2):
        raise ValueError("INVALID_INPUT")
    if raw_image[0] not in (1,2) or raw_image[1:] not in (bytes(3071),bytes((255,))*3071):
        raise ValueError("INVALID_INPUT")
    if raw_image[0]!=text_group:
        return "ABSTAIN"
    return (raw_image[1]//255)^text_bit
