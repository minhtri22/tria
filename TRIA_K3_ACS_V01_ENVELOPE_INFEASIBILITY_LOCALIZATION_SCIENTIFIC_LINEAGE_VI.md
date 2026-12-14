# TRIA — ACS V01: định vị mâu thuẫn của cận gia số

Operation TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION. CP198 -> CP199. Kế thừa 85 ID; bổ sung 2 ID. No new LP, no model call, no candidate, no observer read, no target or architecture change. Ordinary Native Core only. Historical CP198 solver status is superseded in scope by exact algebraic contradiction of the sealed LP, while nonlinear nonzero sign-preserving acquisition remains UNRESOLVED.

## 1. Source custody and exact inheritance

CP198 GitHub a6ec5ccc19b053bcc23f9543126611768d57e1c7; preflight terminal 2e92953e21a5238e57ad3a5af7bb338bfad45ba6fb690df78fd948f3ff63083d; solve terminal 41c102909ce2a2d96793ea3d022ee95def7806c9c70e9a46258c59a7b8822edc. CP192 terminal 3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9. All four local CP198 matrix/roster files read with exact byte size/SHA pins; compared original CP192 sparse block, RHS, objective and bounds exactly, zero appended columns in inherited rows. Historical CP192 LP solutions pinned. No observer arrays. Raw CP198 external replica remains pending (19,611,034 bytes); no raw repack/upload in this task.

## 2. Exact contradiction (the two LPs, not the model)

Normalized D variables 0..305, v variables 306..611, r variable 612. The inherited epigraph rows enforce v>=abs(D), r>=abs(D_R), and nonnegative auxiliary bounds. All hinge coefficients outside the physical/epigraph block in the two main rows are nonnegative. For each selected acquisition row A and opposite-label boundary row B, add their inequalities with weight 1. The sum has signed coefficients a_j on D and nonnegative coefficients c_j on v. For the same-role witness in each seed, c_j>=abs(a_j) for every physical coordinate, checked on exact fractions of the serialized FP64 coefficients. Shared hidden/output bias coefficients cancel. Router r coefficient remains positive. Adding the correctly signed absolute-value epigraph rows and nonnegative variable lower bounds cancels every coefficient exactly. The resultant RHS is negative. The certificate includes explicit exact rational multipliers and independent column cancellation recheck.

| Seed | Acquisition row, key, label | Boundary O row, key, label | RHS exact | Matrix rows in certificate | Nonnegative bounds |
|---|---|---|---|---:|---:|
| 227 | 13008; [3,2,0,3,2]; 1 | 39606; [3,2,0,3,1]; 0 | -3541942932186899/36028797018963968 | 62 | 131 |
| 349 | 15712; [3,3,0,2,3]; 1 | 45111; [3,3,0,1,3]; 0 | -5623592653047753/18014398509481984 | 94 | 147 |

Both are q3, same ordered roles as each locked target, neighboring operand level, opposite truth label. F/O component order is 0/1; target row acquisition is F, witness is O. Result 0<=-0.09830866488055587 / 0<=-0.31217210222632424. This contradiction needs no other preservation region, K1/K2/CE rows, total displacement cap or solver. It does not establish that removing just one row suffices: checked each of 253/294 boundary rows with the same target row, found 12/24 direct exact contradictions, 1/2 same-role rows. No claim these exhaust all possible infeasibility cores. Upper caps not used by selected certificates, but changing U may alter envelope coefficients and is not studied.

Positive coefficients after cancellation reflect conservative spread and readout-cross penalties. For selected witness the strict positive abs-slack counts R/M/V are 8/26/64 and 8/42/64 respectively; all 306 abs slacks nonnegative. Bias blocks have zero slack. Uniform interval envelope treats adverse extrema independently and requires nonnegative increment on all of the boundary-touching region. This mechanism, in combination with the inherited target lower envelope, is sufficient to force contradiction. It is not a proof of actual functional conflict: the true criterion m0(x)>0 => m1(x)>0 is weaker. No conclusion that a pointwise alternative is feasible.

## 3. Historical direction localization

At the sealed CP192 LP solution, keep original normalized D/v/r and all base LP variables fixed. Set each new hinge to its minimal feasible value (vectorized sparse read-only algebra). Evaluate all new main rows, not the model. Base maximum residual 3.317105580472221e-11 / 1.059488028546155e-9. Count residual >1e-8 only.

| Group | S227 violations/rows | S227 max residual | S349 violations/rows | S349 max residual |
|---|---:|---:|---:|---:|
| Whole positive | 4/1166 | .009195419473984388 | 9/1128 | .25841018987075143 |
| Partial interior | 2/236 | .044298550661993744 | 0/335 | -.0863952069325317 |
| Boundary | 202/253 | .11440932231963198 | 161/294 | .4139802289405953 |

363 of 378 positive-residual main rows across both seeds are boundary rows. This measures failed sufficient inequalities for one historical direction, not actual classification loss. Exact contradiction above is independent of this diagnostic.

## 4. Self-QA and limits

Events 6956 and 6958 exit0; exact row multiplier verification uses Fraction with no LP/optimization call. First two read-only script attempts had scalar conversion (event6950) and NumPy int JSON serialization (event6954) errors; corrected via vectorized sparse computation and native scalar conversion, no scientific solve/retry or scientific lineage entry for technical errors. Runner and terminal pins in checkpoint. Exact proof applies to binary64 coefficients of the sealed sufficient LP, not exact mathematical softmax, all nonlinear updates, or real-world task generalization. True nonzero acquisition with full sign preservation remains unresolved.

## 5. Append-only scientific knowledge

ACS-K03 — FAIL_SCOPED: For the two sealed CP198 ACS V01 LP matrices, exact binary-rational row combinations establish infeasibility independently of HiGHS. Each certificate uses one inherited acquisition row, one opposite-label boundary-touching ACS main row of the same q and ordered roles, and only absolute-displacement epigraph rows and nonnegative-variable bounds. All column coefficients cancel exactly and the RHS is strictly negative. Twelve S227 and twenty-four S349 boundary rows individually yield such direct conflicts with the fixed target under the checked certificate construction. This proves contradiction in the sufficient-envelope formulation, not infeasibility of true pointwise sign preservation, the nonlinear model or a different envelope.
ACS-K04 — PASS_SCOPED: Exact inherited CP192 sparse block, RHS, variable bounds and objective are unchanged in both CP198 matrices. Read-only extension of the sealed CP192 LP solution with minimal new hinge auxiliaries violates 202/253 and 161/294 boundary-region main rows at tolerance 1e-8; whole-positive violations 4/1166 and 9/1128, partial interior violations 2/236 and 0/335. The historical local acquisition solution fails predominantly the new uniform boundary increment requirements. This is a scoped historical-direction diagnostic, not a count of actual sign losses or proof that removing these rows suffices.

85+2=87 IDs. No changes to prior entries.

## 6. Next sole research action

TRIA_K3_ACS_POINTWISE_SIGN_PRESERVATION_ENVELOPE_DESIGN — use the same anchor-correct domains and locked acquisition targets; preserve sign rather than requiring a nonnegative uniform increment over every boundary-touching region. Derive a pointwise correlated sufficient lower envelope for candidate margin (e.g. retain positive fraction of the anchor margin, allowing interior slack) and test analytically against the exact conflict witnesses without a solve. Do not simply remove boundary rows, allow a constant negative tolerance at zero margin, change architecture, or assume feasibility. Preserve K1/K2 and inherited evidence. Design only until justified.
