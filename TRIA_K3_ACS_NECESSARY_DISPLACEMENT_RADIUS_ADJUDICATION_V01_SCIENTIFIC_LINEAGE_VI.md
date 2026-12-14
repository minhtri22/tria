# TRIA — Necessary displacement radius adjudication V01

Operation TRIA_K3_ACS_NECESSARY_DISPLACEMENT_RADIUS_ADJUDICATION. CP202 -> CP203. Inherit 92 scientific IDs; append one negative scoped result. Keep CP182 anchors, CP192 acquisition targets, all anchor-correct preservation obligations and architecture. No new LP, candidate, model forward, observer access, weight update, or execution cap change. Numerical radii here are hypothetical domains for mathematical bounds, not authorized update budgets.

## 1. Scope and inherited witnesses

Use the exact two strictly-correct same-q3/same-ordered-role CP202 witness pairs, no new witness selection. S227 target [3,2,0,3,2], protected [3,2,0,3,1], O row39606; S349 target [3,3,0,2,3], protected [3,3,0,1,3], O row45111. CP202 exact certificate SHA-256 7b0961bb6f6b8b55b435fc50a7933b979c5505241a3fac0ff6825f704e6c2502; V02 source 3dd049961959b7b16ee7f6b476b1206017c2eb90f575ff9acdcad61de1721eac. Model source SHA-256 78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5. Exact CP198 roster and CP192 terminal/anchor pins; verify target corner and protected source box membership, convex strict witness identity, exact mathematical-softmax anchor interval with positive protected margin. Original strict witness margin lower .0006725132174964883 / .001366785070867393. Regenerate all 306 gradient absolute bounds at the exact CP202 caps and require rational equality with the prior certificates, as well as exact anchor intervals and exact coupled upper parity. Both pass. No new observer selection.

## 2. Necessary radius theorem and improved bound

For G(theta)=g_theta(x_A)-g_theta(x_B), the fixed full acquisition and strictly-correct preservation require G(theta+D)>delta=1e-6. Let h_j(r) be a valid coordinatewise absolute derivative upper bound of G over the complete anchor-relative box ||D||inf<=r. Inherit CP202 exact shared-head formulas and interval mask enumeration, but regenerate at each hypothetical radius r: routing row p within [p_eff-eps-r/2,p_eff+eps+r/2] intersect [0,1], eps=1e-12 proved from exact exponential enclosure; M,b radius r, readout difference radius 2r; use correlated feature and routing Jacobian differences, shared hidden bias and output bias cancellation whenever justified. ReLU masks recomputed from preactivation interval at each radius; do not extrapolate original fixed-mask slopes. Output bias cancels at all radii.

Single-box bound G<=A+r sum_j h_j(r), A the exact upper of G(theta0). Direct endpoint upper from shared hidden differences is also computed. For a partition 0=r_0<...<r_n=r, write theta(s)=theta0+sD/r. Since |D_j/r|<=1 for any endpoint in the box, the derivative along each subinterval is bounded above by sum_j h_j(r_i). Therefore rigorous integrated upper G<=A+sum_i (r_i-r_(i-1))*sum_j h_j(r_i). This covers all paths from the anchor to every endpoint in the r-box via the straight segment, including ReLU crossings; absolute continuity suffices. It does not require monotonicity of computed interval estimates. Take the minimum of three valid upper bounds: integrated path, single-box, direct endpoint. If upper<=delta, strict necessary condition is contradicted for the entire box, and hence every smaller box. The L1 budget is deliberately relaxed in all final exclusion claims; diagnostic fixed-L support is retained separately. No claim of a sufficient preservation mechanism.

Analysis-only grid: 0.001 coarse steps up to 0.1 maximum, stopping at first non-exclusion; refine the final coarse segment in steps 0.0001 using the prior coarse integral prefix. Fixed grid and first-open rule are a deterministic bounded analysis choice, not proof of an exact threshold or optimal partition. 30/40 radius evaluations including old-cap parity; 20+9 and 30+10 coarse/fine rows, respectively, with some overlap. 69 row sums independently verified using exact rational arithmetic against stored box-upper-derived gradient sums, step lengths, combined minimum and L1 subset relation.

## 3. Results

| Measure | S227 | S349 |
|---|---:|---:|
| Original U | .009999999500833968 | .009999999992446455 |
| Largest sampled exclusion by single-box/direct only | .017 | .024 |
| Largest certified exclusion with radial integration | .0198 | .0299 |
| Combined upper at certified exclusion | -.0017235401030334407 | -.0011731963450398212 |
| First finer point not excluded by this test | .0199 | .0300 |
| Combined upper at that point | .000052456902093160114 | .0010162572396608905 |
| Exclusion radius / original U | 1.9800000988348794 | 2.9900000022585105 |
| Uncertain ReLU masks at old cap, target/protected | 0/0 | 0/0 |
| Uncertain masks at certified exclusion, target/protected | 2/0 | 6/5 |
| Nonzero derivative bounds at old cap | 60 | 92 |
| Nonzero derivative bounds at exclusion radius | 72 | 116 |

Because strict witness preservation requires G>delta, all updates with ||D||inf<=.0198 for S227 or <=.0299 for S349 are proven incompatible even without L1. The necessary displacement for any feasible individual endpoint is strictly larger than these values. If the minimum is defined as an infimum, the non-strict lower bound follows; no upper bound on it is established. The first non-excluded test point is not an upper bound on actual U_min, not a feasibility witness, not evidence that increasing the cap to that value would work. Joint common cap would have to exceed .0299 for feasible endpoints on both seeds. No proposal or permission to change execution caps. The exact mathematical real-arithmetic result is not formal hardware FP64 certification.

At the original cap, both witness activations are stable and paired: S227 19 inactive/inactive and 13 active/active; S349 11 and 21. At larger exclusion radii, possible activation changes increase the derivative support; simple linear extrapolation of original slopes would be unjustified. Integrated bounds extend the certified exclusion while accounting for these changes. No proof of architecture incapacity or multi-step incompatibility outside the anchor-relative radius. CP201 robust separation guarantee was restricted to original cap; its proof must be re-adjudicated at different radii, and loss of robust separation proof is not proof of collision.

## 4. Self-QA and custody

Ordinary Native Core event7024 exit0, elapsed 1.359s; no retries or scientific runs. Source SHA-256 7d47d0328d66a4ed33c977de4b0516ba3aec74c6c788aefde491e76d8a8f45c4; terminal SHA-256 5c383c0e75694c2490c7dfb4084a868ebf8af07861222594eabc53fc68589ff9, 158360 bytes; Git blob 1b85eb96db95c9cc18e5ea21516ea00e739fd2ef. Exact CP202 anchor, gradient, coupled-upper parity 2/2, strict witness binding 2/2, exact support inclusion and mask interval validity checks throughout. Independent BigInt arithmetic verifies 69 grid records, integration accumulators and both final exclusion/open inequalities. Source-only mathematical analysis, no LP or native forward. Full terminal retained and published; CP198 raw external replica remains pending. CP202 prior full derivative replay had been blocked; this analysis regenerates the two exact strict-witness derivative vectors at old cap and matches the stored certificates exactly.

## 5. Append-only scientific knowledge

ACS-K10 — FAIL_SCOPED: On the same two strictly-correct CP202 source witness pairs, exact cap-dependent coupled-gradient interval bounds, integrated along the radial parameter segment, prove that no update can simultaneously satisfy the fixed acquisition and complete anchor-correct preservation contract for S227 at any anchor-relative L-infinity displacement radius <=0.0198, or S349 at any radius <=0.0299, even with the L1 constraint removed. The combined final coupled logit-difference upper bounds at these radii are -0.0017235401030334407 and -0.0011731963450398212 respectively, below the necessary strict difference >1e-6. Relative to the old exact caps these certified exclusion radii are 1.9800000988348794 and 2.9900000022585105 times larger. The first evaluated radii not excluded by this combined upper-bound test are 0.0199 and 0.0300, which do not establish feasible updates, exact minimum radii, or upper bounds on actual required displacement. The proof allows radius-dependent ReLU mask transitions and mathematical softmax motion; no new parameters, execution-budget change, solver, or model update.

92+1=93 IDs. Preserve all prior entries. No ID for a purported feasible radius because none was established.

## 6. Next sole research question

TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION — compare the newly established necessary displacement lower bounds with the CP201 representation-separation obligations and inherited K1/K2 retention conditions as analytic radius-dependent necessary conditions. Determine whether the radius needed for target/protected coupled change introduces unavoidable representation or retention conflict, distinguishing a loss of sufficient robust separation proof from actual mandatory collision. Reuse sealed geometry, no LP, no actual cap change, no candidate, no architecture change. No claim that any radius is feasible solely because the CP203 test no longer excludes it.
