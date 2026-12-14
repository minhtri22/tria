# TRIA — Anisotropic displacement necessary condition V01

CP204 -> CP205. No actual cap change, solver, candidate, model forward, observer or weight update. Fixed CP202 strict witnesses, CP203 and CP204 evidence pinned; 2/2 exact old-cap gradient and coupled upper parity.

For ||D_R||inf<=U_R and ||D_H||inf<=U_H (H=M,b,V,d), integrate upper coordinate derivative sums on 32 equal radial path segments: G<=A+(U_R/32)sum S_R(t_i)+(U_H/32)sum S_H(t_i). Recompute interval softmax and ReLU masks at each anisotropic enclosing box. Take minimum with direct and endpoint box upper. G>1e-6 necessary; upper<=1e-6 excludes full rectangle including all smaller boxes, even absent L1. Finite binary grid bracketing with step .0001, maximum .1; adjacent non-excluded point is not an upper bound on required radius, and no monotonic numerical tightness or feasibility claim. Different radial partition from CP203 can tighten or loosen the bound.

| Seed | U_R cap | U_H excluded through | Next test not excluded | Exclusion upper |
|---|---|---|---|---|
|227|0|.0506|.0507|-.00008833935198404632|
|227|original exact (~.01)|.0242|.0243|-.006065770579194198|
|227|.0199|.0200|.0201|-.001838761803553138|
|349|0|.0713|.0714|-.001636081964533727|
|349|original exact (~.01)|.0379|.0380|-.0013371663144429616|
|349|.0300|.0299|.0300|-.004764529334445635|

At U_H=0 all three routing caps per seed excluded. At U_H=CP204 radius and fixed or old routing, both seeds excluded. At isotropic CP204 radius S227 now excluded, S349 not excluded by current test. Retain CP203 exclusions independently; no conflict with earlier first non-exclusion. CP204 separation and routing certificates inherit for all tested R boxes. K1/K2 function certificates apply only to subsets of CP204 full parameter boxes, not larger H. No mandatory routing change established; only necessary head displacement under specified R limits. True joint feasible region unresolved.

Event7048 exit0, 125.906s; 2510 interval evaluations. Event7057 exit0 arithmetic self-QA 83/83 cases, 2656/2656 stored segments, exact integral/box/minimum/bracket checks. Original run verified strict anchor and gradient parity; self-QA did not independently regenerate all derivatives. Full raw terminal 2520626 bytes, preserved as four ordered parts; manifest and SHA-256. CP198 raw external replica remains pending.

## Scientific knowledge
ACS-K13 — FAIL_SCOPED: Exact anisotropic coupled-margin bounds on the fixed CP202 strict witnesses prove six rectangular exclusion regions even after relaxing L1. For S227, U_H must exceed .0506 with routing fixed, .0242 with routing bounded by original exact cap (~.01), and .0200 with U_R<=.0199. For S349, corresponding necessary lower bounds are .0713, .0379, .0299 with last U_R<=.0300. Routing-only updates under each tested routing radius also excluded. The adjacent grid radii not excluded by these upper bounds are not feasible witnesses. All CP204 routing/representation certificates inherit in R by subset; its functional certificates do not extend automatically to the larger head boxes. No proof that routing changes are necessary, that head-only acquisition is possible, or that larger radii preserve K1/K2/K3 jointly.
95+1=96 IDs, append-only.

## Next sole research action
TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION — examine whether the larger head displacement necessary when routing is fixed or limited is compatible with K1/K2 and anchor-correct K3 functional obligations using actual shared-head necessary conditions; do not infer feasible updates from non-exclusion. No cap change, LP, model update, architecture change or new update mechanism.
