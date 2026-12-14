"""CP66-A06 evidence-only descriptions. V01 policy remains decision authority."""
import TRIA_PPB_POLICY_V01 as P

def root_reason(q,sets):
    numeric=[j for j,v in enumerate(q) if abs(v-P.G)<=P.E]
    i=[j for j,v in enumerate(q) if v<P.G]
    p=[j for j,v in enumerate(q) if v>=P.G]
    failed=(["ROOT_NUMERIC_GUARD"] if numeric else [])+([] if i else ["ROOT_EMPTY_I0"])+([] if p else ["ROOT_EMPTY_P0"])
    P.need((sets is None)==bool(failed),"root reason parity")
    P.need(sets is None or sets==(i,p),"root set parity")
    return {"reason":"NUMERIC_INELIGIBLE" if numeric else "ROOT_INELIGIBLE" if failed else "ROOT_ELIGIBLE","failed_predicates":failed,"numeric_guard_rows":numeric,"I":i,"P":p}

def predicate_report(checks,valid):
    failed=[k for k,v in checks.items() if not v]
    P.need(bool(valid)==(not failed),"candidate reason parity")
    return {"valid":bool(valid),"predicates":{k:bool(v) for k,v in checks.items()},"failed_predicates":failed}

def b_reason(q,z,i,p,nonhead,cut,norm,valid):
    b,d=P.measures(q,z,i,p)
    return predicate_report({"B_BENEFIT_GT_E":b>P.E,"B_DEBT_GE_E":d>=P.E,"B_DEBT_LE_CAP_MINUS_E":d<=.05-P.E,"B_NONHEAD_GT_ZERO":nonhead>0,"B_CUT_GT_E":cut>P.E,"B_NORM_GT_ZERO":norm>0},valid)

def p_reason(q,z,i,p,nonhead,cut,norm,bnorm,valid):
    b,d=P.measures(q,z,i,p)
    return predicate_report({"P_BENEFIT_GT_E":b>P.E,"P_DEBT_EQ_ZERO":d==0,"P_PROTECTED_MARGIN_GE_G_PLUS_E":min(z[j] for j in p)>=P.G+P.E,"P_NONHEAD_GT_ZERO":nonhead>0,"P_CUT_GT_E":cut>P.E,"P_NORM_GT_ZERO":norm>0,"P_RELATIVE_NORM_ERROR_LE_TOL":abs(norm-bnorm)/bnorm<=1e-4},valid)

def selection_reason(log,valid,choice,b,b_valid):
    # Preserve exact P.select choice, including first-in-order tie handling.
    best=max((v["benefit"] for v in valid),default=None)
    top=next((v for v in valid if best-v["benefit"]<=1e-12),None)
    P.need(choice is P.select(valid,b),"selection reason parity")
    if not b_valid: reason="B_INELIGIBLE"
    elif not log:reason="ZERO_COMBINED_GRADIENT"
    elif not valid:reason="NO_VALID_P_CANDIDATE"
    elif choice is None:reason="SACRIFICE_LT_MIN_PLUS_E"
    else:reason="SELECTED"
    for item in log:
        if not item["valid"]:
            item["selection_reason"]="CANDIDATE_INELIGIBLE"
        elif item is choice:
            item["selection_reason"]="SELECTED"
        elif item is top:
            item["selection_reason"]="SACRIFICE_LT_MIN_PLUS_E"
        elif best-item["benefit"]<=1e-12:
            item["selection_reason"]="TIE_LOST_EARLIER_LAMBDA"
        else:
            item["selection_reason"]="LOWER_BENEFIT_THAN_BEST"
    return {"reason":reason,"best_benefit":best,"top_lambda":None if top is None else top["lambda"],"sacrifice":None if top is None else b-top["benefit"]}
