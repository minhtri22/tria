# TRIA — ACS V01 feasibility execution

CP197 -> CP198. Owner approved integrated feasibility. 83 IDs inherited. Same CP182 anchors and CP192 locked targets 171/182, physical caps and inherited matrix. No independent review, redesign, retry or architecture change. Ordinary Native Core events 6946 and 6948 exit0; exit0 denotes runner completion, not scientific PASS.

## Geometry and Self-QA
Exact binary-rational geometry using frozen effective FP64 routing and sealed weights, exact activation clipping and lift support over 4D box vertices, edge-plane intersections and projected vertex fibers. Preflight 100.235s, 8/8 checks PASS; zero preservation feasible, sole acquisition row remains violated at zero. No model or observer calls. S349 exact activation pieces 1197 vs approximate 1182; positive pieces remain 629. No area-based deletion; prior nine flags included diagnostic floor-band polygons not used in V01. No claim of formal full nonlinear rounding certification.

| Measure | S227 | S349 |
|---|---:|---:|
| Whole positive | 1166 | 1128 |
| Additional partial positive boxes | 288 | 332 |
| Positive partial regions | 489 | 629 |
| Zero boundary regions | 253 | 294 |
| Lift vertices (summed) | 8063 | 10067 |
| Positive boxes | 1454 | 1460 |
| Empty boxes | 82 | 76 |
| ACS obligations | 1655 | 1757 |
| Actual nnz | 1407852 | 1501298 |
| Matrix rows x columns | 42490 x 34098 | 46548 x 35416 |
| Coefficient probe error | 4.16e-17 | 5.55e-16 |
| ACS zero max residual | 0 | 0 |
| Target zero residual | .09830866488055587 | .31217210222632424 |

## Feasibility result
Both exact sealed matrices solved once using scipy 1.17.1 highs-ds, no presolve, inherited 10s and 10000 iterations cap. S227 status2 numeric infeasible after 5575 iterations, 6.343s. S349 status2 numeric infeasible after 2573 iterations, 5.766s. No timeout. No exact Farkas witness; forwarded threads/random_seed options are not OS attestation. No candidate, model call, observer or update. One-shot consumed. Existence of a nonzero admissible update remains UNRESOLVED; strong uniform increment condition may exclude valid directions. Cannot conclude B306 cannot acquire and preserve.

## Append-only scientific knowledge

ACS-K01 — PASS_SCOPED: Exact binary-rational projection, activation partition and lifted support for the frozen effective routing P and sealed CP182 anchors identify 288 and 332 additional source boxes with a positive anchor subregion beyond the 1166 and 1128 whole-positive boxes. 489/629 positive partial activation regions include 253/294 touching zero-margin boundaries. ACS preservation rows are zero-feasible and inherit the exact CP192 base matrix. No observer selection; scope is frozen effective routing geometry, not a formal certificate of real softmax or every FP64 rounded forward.
ACS-K02 — UNRESOLVED: With fixed CP192 anchors, acquisition targets, caps and original K1/K2/fit/CE matrix, adding the ACS V01 uniform sufficient-envelope obligations yields HiGHS numeric infeasible status on both one-shot LPs within the 10s per-seed budgets. No nonzero candidate obtained, no weight update or observer execution. This does not prove actual sign-preservation infeasibility or architecture incapacity; no exact infeasibility witness was obtained. Uniform nonnegative increment on the entire boundary-touching region may be stronger than necessary.

83+2=85 IDs. No infrastructure issue in lineage.

## Evidence custody
Source and terminal/solver receipts published; raw 2 matrix NPZ and 2 roster gzip files preserved locally, pinned by preflight terminal and custody manifest. Bulk publication was blocked before dispatch; no external byte replica established for those four new files. Do not treat CP195 inventory replica as covering new CP198 raw files. No scientific rerun is needed. Source-side SHA pins were verified by solver before solving. Additional independent matrix readback not completed. Publication scope is source and receipts only.

## Next research question
TRIA_K3_ACS_V01_ENVELOPE_INFEASIBILITY_LOCALIZATION — read-only analysis of sealed matrices and region supports to distinguish genuine functional conflict from uniform increment conservatism. No LP retry, no target change, no architecture change. Only after evidence derive a justified less restrictive sufficient condition.
