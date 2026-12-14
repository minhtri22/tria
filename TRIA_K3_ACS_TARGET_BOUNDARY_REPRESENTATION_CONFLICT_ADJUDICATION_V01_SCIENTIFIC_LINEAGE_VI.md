# TRIA — Target/boundary representation conflict adjudication V01

Operation TRIA_K3_ACS_TARGET_BOUNDARY_REPRESENTATION_CONFLICT_ADJUDICATION. CP200 -> CP201. Inherit 89 scientific IDs, append one scoped result. Research First and Self-QA. No new LP, model forward, candidate, observer reads, weight updates, target change, or architecture change. Reject unavoidable representation collision within tested scope, actual nonlinear compatibility remains UNRESOLVED.

## 1. Scientific question and necessary condition

Read exact B306 source diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py, Git blob 2fdc6e5f7f7dda708d6ee16103f012c18080d01f, SHA-256 78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5; source readback matches Machine-1. For arm B, f=concat(u,q) with u=(P_i x,P_j x) in ordered slots, P=row-softmax(R). The extra direct role-feature path is arm A only. Thus different ordered roles can be compared only after applying their respective routing rows into the same ordered coordinates; q3 is common. For same q, shared head g(u,q)=z1-z0. If acquisition point x_A (label 1) and protected point x_B (label 0) have identical candidate representation, g must satisfy g>=delta>0 and g<=0 at the same argument (strict negative on correct interior, weak nonpositive on closure). This is a necessary representation-separation condition, independent of sufficient incremental envelopes. If q differs, q one-hot distinguishes arguments; no direct equality claim across different q.

Anchors and caps from exact CP192 terminal 3fd9e56ee2c55ff7088284bd7ad07a46fd1816027658a2ad2c3967a0561482c9; CP198 complete roster and CP199 witnesses pinned. CP200 terminal 48ec52d3d46490d89c0f5f1790c2ae15bd456ee27f373a2f7f4e338655d248ac. Keep locked acquisition targets S227 [3,2,0,3,2], S349 [3,3,0,2,3]; both F and O target components separately, no hull connecting F/O. CP198 correct closure defined by frozen effective FP64 routing, exact binary rational geometry and activation; do not assume exact real-softmax anchor boundary equals that effective boundary. First audit 36 CP199 conflict regions, then extend same necessary-condition test to every CP198 protected region of q3 with opposite label, across all ordered role pairs. Scope extension is to avoid overlooking collision outside previously conflicting rows, not a new design or acquisition target.

## 2. Exact support separation and routing perturbation

For target box A, project all 16 source box vertices by anchor effective ordered routing P_eff, take exact rational convex hull (zonotope). For each protected activation region B, inherit exact projected polygon and verify its margin/activation predicates; zero-margin face is the convex hull of vertices where m0=0. For whole-positive source boxes use complete box projection and pinned positive lower. Compare projected target and protected closures separately, plus zero faces where present. Both sets are convex; exact separating axes and polygon clipping agree on disjointness; direct oriented support recomputation verifies positive gaps in full audit. For each separating n, normalized ||n||_1=1, g0=min_B n dot u - max_A n dot u > 0; orientation chosen so separation positive.

Bound actual routing motion, not empirical perturbation: for logits R+tD_R, |D_R,h|<=U, p'_h(t)=p_h(D_h-E_p D). Thus ||dp/dt||_1=E|D-E D|<=sqrt(Var D)<=U. Row probability differences sum to zero; for input coordinates in [0,1], |(p(1)-p(0)) dot x|<=U/2. Exact positive exponential Taylor enclosure (95th degree and geometric upper tail x/96/(1-x/97) times last term, range x<20), reciprocal and normalized intervals, verify maximum effective-to-mathematical-softmax row L1 error <1e-12 using fractions. Use conservative eps=1e-12 rather than serializing huge fractions. Thus each ordered coordinate moves by <=U/2+eps relative to P_eff, uniformly over the full target and protected lift. Both sets may use different ordered roles, but the bound holds for every row and input. Any separating unit-L1 normal preserves gap >=g0-U-2eps. Positive gap proves separation for EVERY real-arithmetic softmax routing within the logit cap, even without using additional total-displacement or K1/K2 constraints. Does not certify FP64 evaluation near zero or the entire nonlinear model.

| Seed | Exact routing cap U | Pair motion upper U+2eps |
|---|---|---:|
| 227 | 45035994025661/4503599627370496 | 0.009999999502833968 |
| 349 | 720575939834989/72057594037927936 | 0.009999999994446455 |

## 3. Prior 36 conflicts

| Measure | S227 | S349 |
|---|---:|---:|
| CP199 conflict regions | 12 | 24 |
| Target component/zero-face comparisons | 24 | 48 |
| Robustly separated zero faces | 24 | 48 |
| Target component/whole-correct-closure comparisons | 24 | 48 |
| Robustly separated closures | 24 | 48 |
| Minimum robust zero-face gap | .0156959538788095 | .004399999116738322 |
| Minimum robust closure gap | .014558730540914954 | .004271473407942627 |

Same-role selected witness S227 O row39606: anchor projected gaps to target F/O .03357480364861121/.04186133293202843. S349 O row45111: .02452755342309169/.0340343897474255. Subtract pair motion upper in each seed; all remain positive. S349 same-role F row45096 also separates both targets. Therefore no representation collision for those exact witnesses even at cap extremes, contrary to mandatory-collision hypothesis. Separation holds for whole protected closure, not only sampled vertices.

## 4. Full opposite-label q3 coverage

| Measure | S227 | S349 |
|---|---:|---:|
| Unique opposite-label source boxes with protected part | 288 | 288 |
| Whole-positive regions | 235 | 228 |
| Partial interior regions | 12 | 36 |
| Partial boundary-touching regions | 48 | 48 |
| Total protected regions | 295 | 312 |
| Closure comparisons against two target components | 590 | 624 |
| Robustly separated closure comparisons | 590 | 624 |
| Zero-face comparisons | 96 | 96 |
| Robustly separated zero faces | 96 | 96 |
| Minimum effective closure gap | .024558730043748922 | .014271473402389082 |
| Minimum robust closure gap | .014558730540914956 | .004271473407942629 |
| Minimum effective zero-face gap | .025695953381643467 | .014399999111184777 |
| Minimum robust zero-face gap | .0156959538788095 | .004399999116738323 |

1,214/1,214 closure pairs and 192/192 zero-face pairs separated; no unresolved or collision cases under this sufficient separation test. These are region-component comparisons, not independent samples. All 72 CP199 region/target component pairs match the first audit exactly in both zero-face and closure gaps. All 288 possible opposite-label q3 F/O boxes per seed have a protected part in CP198; source whole-positive and partial-region obligations retained. This establishes the necessary no-representation-equality condition throughout the inherited routing cap for these fixed targets and protected source support. It does not establish that a shared finite 32-ReLU head can realize the required sign changes with the allowed M,b,V,d displacement, preserve other functions, satisfy target margin floor, or achieve a simultaneous parameter update. Pairwise disjointness also does not prove existence of one shared separating hyperplane. True nonlinear feasibility remains UNRESOLVED. The prior envelope contradictions are not evidence of unavoidable projection overlap.

## 5. Self-QA and evidence

Ordinary Native Core event6990 stopped on huge exact rational JSON integer digit conversion; replaced only the proved tiny softmax error by conservative rational 1e-12 in successor V02. Technical failure is not a scientific result, no solver rerun. Corrected event6992 exit0, .734s; full extension event6994 exit0, 7.813s. Exact anchor/target/roster pins, label and q, activation, zero-face membership, support/clip agreement, direct support parity, inherited 36-pair parity verified. Model source readback exact. Exact fractions and normals in terminal evidence. First terminal 7246a113428f87025db957ea59177cc437dc29d49823ef6230b7e78bca055e0b, 109266 bytes; full terminal 1e64cef126e607e2f1f23736529a409b680eeece75a05cc4bf2ac88d0d682a43, 1142276 bytes, Git blob 8bb3c17f8bd1f2765956bc2ac14928519e27175e. No new scientific execution, no LP or model forward. CP198 raw external replica remains pending; both CP201 terminal artifacts are published.

## 6. Append-only scientific knowledge

ACS-K07 — FAIL_SCOPED: The hypothesis that the fixed q3 acquisition union must collide in B306's shared ordered two-coordinate representation with an anchor-correct opposite-label q3 region is rejected for both CP182 anchors, throughout the inherited routing L-infinity displacement cap. Exact source-polygon support separation plus a certified softmax perturbation bound establishes strict separation for all 590/624 target-component versus protected-region-closure pairs, including all 96/96 zero-boundary comparisons per seed and all 36 CP199 conflict regions. Worst conservative remaining separation along L1-normalized separating normals is 0.014558730540914956 / 0.004271473407942629. This rules out unavoidable representation equality as the cause within the tested support and cap; no inference of feasibility for the actual shared 32-ReLU head, other parameter caps, or the full nonlinear acquisition/preservation problem.

89+1=90 IDs. No duplicate knowledge ID for the 36-region subset because full audit subsumes it. Prior CP199/CP200 exact sufficient-envelope failures remain valid.

## 7. Next sole action

TRIA_K3_ACS_SHARED_HEAD_COUPLED_MARGIN_NECESSARY_CONDITION_ADJUDICATION — now that target/protected representation equality is excluded, study the actual shared nonlinear head under inherited parameter caps, using necessary joint target/protected margin-change inequalities and correlated signed logit differences at fixed source witnesses, rather than another sufficient preservation LP. Distinguish actual shared-parameter conflict from conservative envelope loss. Keep target and all preservation obligations fixed, no new LP, no tuning, no architecture change. No claim of infeasibility without a sound necessary-condition contradiction, and no claim of feasibility from separation alone.
