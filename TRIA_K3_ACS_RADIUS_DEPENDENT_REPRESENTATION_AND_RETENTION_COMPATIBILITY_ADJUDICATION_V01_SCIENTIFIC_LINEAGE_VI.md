# TRIA — Radius-dependent representation and retention compatibility

Operation TRIA_K3_ACS_RADIUS_DEPENDENT_REPRESENTATION_AND_RETENTION_COMPATIBILITY_ADJUDICATION. CP203 -> CP204. 93 IDs inherited. No LP, model forward, candidates, observer reads, weight updates, architecture change or actual cap change. Analyze first CP203 non-excluded grid radii .0199/.0300 only, not feasible or authorized radii. Preserve CP182 anchors, CP192 targets and CP198/CP201 source geometry; CP202 and CP203 actual incompatibility results remain valid.

## 1. Scientific conditions

If full acquisition and preservation are possible at a larger radius, the target and opposite-label protected representations must not coincide for common q; K1/K2 source boxes must retain required route sign/clearance and function sign/margin. Different q is distinguished by one-hot q. Retention native floor G=.04999+1e-10 (source scalar), CP192 stronger certificate floor G+1e-6 and route clearance 1e-6. We use exact binary rational G and rational delta=1e-6. Exact real arithmetic, not hardware FP64 certification. Reference data source is pinned CP192 reference.bin (768 distinct q,ordered roles,bit patterns); full source boxes reconstructed from original binary domain low=2^-22, high=5*2^-22 and their complements, no observer. All 768 anchors meet native floor by exact direct interval; anchor minimum lower .12898608180701973/.05027949844289353. First CP203 non-excluded radius remains only a point not excluded by a particular necessary-bound test.

## 2. Stronger routing motion bounds

For logit displacement D with |D_h|<=r, p'_h=p_h(D_h-E_p D). Generic L1 derivative <=r, as CP201. If d is the anchor dominant coordinate and p_d has lower bound ell>1/2 throughout the path, convexity of E|D-E D| in D implies its maximum over the cube occurs at a vertex. For vertex D_h=+/-r with subset mass s, E|D-E D|=4r*s*(1-s). Every subset either contains d or does not, hence s>=ell or s<=1-ell. Derivative L1<=4r*ell*(1-ell). Obtain ell from exact softmax odds bound: p_d>=p0_lower/[p0_lower+(1-p0_lower)*exp(2r)], with certified Taylor upper exp and conservative rounding. Anchor effective row error <1e-12 as CP201. Integration and zero probability-sum change give |delta p dot x|<=2r*ell*(1-ell)*range(x). Use source-box range bounds and CP201 separating normal n normalized by ||n||1; total projected movement from each source set bounded by weighted sum of its corresponding row motion, plus effective-anchor errors. Thus strictly positive residual gives robust separation for all allowed routing. Refinement uses 1e-12 outward rational rounding. Initial pass used weaker derivative <=min(r,4r(1-ell_simple)) with ell_simple=max anchor row probability-eps-r/2. Reuse all CP201 exact support gaps and verify closure support equality from geometry; boundary gaps inherited from sealed CP201.

| Measure | S227 | S349 |
|---|---:|---:|
| Analysis radius | .0199 | .0300 |
| CP201 generic closure certificate count at new radius | 590/590 | 596/624 |
| Weaker row-specific certificate count | 590/590 | 620/624 |
| Dominant-mass refined closure certificates | 590/590 | 624/624 |
| Refined boundary certificates | 96/96 | 96/96 |
| Minimum final closure residual | .016776723188 | .000580806026 |
| Minimum final zero-face residual | .017900847051 | .000674400315 |

The refinement clears all four remaining S349 closures and four corresponding zero-face comparisons, not a proof of collision reversal. 1214/1214 closures and 192/192 zero faces are separated throughout the full analysis routing boxes. This addresses CP203 concern about generic proof losing separation at S349 radius. It is not an upper bound on allowed displacement, or proof of head compatibility.

## 3. K1/K2 retention and cross-domain compatibility

Use exact anchor row enclosures and weaker row-specific routing motion (already sufficient for these checks), exact direct interval propagation through shared head on each full K1/K2 box under independently enclosed parameters at the analysis radius. Direct lower bound certifies the entire box for all parameter displacements in the analysis cube; lack of certificate is not actual loss. Direct upper below native floor would imply an individual conflict, not found. For q3 opposite labels, compare target F/O projected polygons with K1/K2 projected boxes across ordered role pairs; apply weighted separating-normal motion bounds. For actual joint necessity, take the fixed CP202 acquisition F corner and every opposite-label q3 K1/K2 reference point. Necessary g_A-g_B>=delta+G=.0499910001. Use exact shared preactivation difference (q and b cancel), same-role routing input difference, shared ReLU monotonic 1-Lipschitz bound and readout coefficient intervals; output bias cancels. No LP or new candidate. Finite point subset and conservative upper bound: absence of contradiction is not a feasibility witness.

| Measure | S227 | S349 |
|---|---:|---:|
| K1/K2 full reference boxes | 768 | 768 |
| Route coordinates robustly above 1e-6 | 1536/1536 | 1536/1536 |
| Minimum route lower | .337504060038224 | .32231502729878553 |
| Full-box robust native and stronger function margin | 663/768 | 565/768 |
| Not certified by direct lower | 105 | 203 |
| Worst lower bound | -2.1613149204409616 | -39.89608081686532 |
| Individual upper below native floor | 0 | 0 |
| K3 target component/K1/K2 opposite box geometry | 288/288 | 288/288 |
| Min remaining cross-domain separation | .25732691255277684 | .37879533162620277 |
| Fixed-target/reference coupled necessary checks | 144 | 144 |
| Contradictions | 0 | 0 |
| Smallest coupled upper | 2.6452944274624497 | 2.369152509522542 |

No observed losses, no forward calls. Worst lower bound is conservative interval uncertainty, not actual margin. The K1/K2 conditions are not shown jointly achievable with acquisition and all CP198 preservation. Current result separates routing/representation from functional head obligations; no conclusion that all 308 uncertified boxes must fail. No basis for authorizing larger caps. The necessary global radius need not be spent uniformly on R,M,b,V,d.

## 4. Self-QA and custody

Main source exact pin 53c1411d26034d8dc603993d8280ec55879604580b2901a50dffd41093a061f7, event7033 exit0, full terminal 0a420be64ca030652bf2359726407341f5cd595356db9658d46a12af7d19a71e, 2988944 bytes. Refinement source e7f86d91c73f8a4ad9abc34101242f5567ad85fdedac5fb31a501a8fba4221e0, event7038 exit0, refinement receipt f58f6bfa21915b10e9951ea7e176c1fc19d076374d079f4d4d4d6e9c310fcf67, 495058 bytes, Git blob d573ae0434766033c528be9a230738354a301fa4. Independently recheck all 1406 residuals against CP201 sealed separating normals, row-rate outward rounding and approximate rational .8 source span (difference from binary64 endpoint span bounded below 1e-12; exact span used in runner). All final residuals strictly positive; exact source/roster/anchor pins, all reference keys unique, no observer, both stages succeeded. Full main terminal preserved in four ordered byte parts, original SHA and offsets in manifest. Prior CP198 raw external replica remains pending; no new cap or execution.

## 5. Scientific knowledge (append-only)

ACS-K11 — PASS_SCOPED: At the hypothetical CP203 first non-excluded maximum coordinate displacement radii 0.0199/0.0300, refined dominant-mass softmax motion bounds preserve strict target-versus-opposite-label representation separation for all 590/624 K3 protected closures and 96/96 zero faces; minimum certified remaining closure gaps 0.016776723188/0.000580806026. All 288/288 cross-domain q3 target-component versus K1/K2 opposite-label source boxes also remain separated per seed under the preceding, weaker row-specific bound; all 1536/1536 K1/K2 signed route coordinates meet the inherited route clearance throughout each complete analysis box. Thus the necessary larger radius does not itself imply representation collision or loss of routing retention in this scope. No claim of shared-head functional feasibility.
ACS-K12 — UNRESOLVED: At those same hypothetical radii, exact direct interval bounds certify the stronger CP192 K1/K2 functional domain margin floor on 663/768 and 565/768 source boxes respectively; the remaining 105/203 are not certified by these bounds, not observed failures. No individual domain upper bound falls below the native K1/K2 margin floor. Direct actual shared-head necessary difference bounds for the fixed CP202 acquisition F corner against all 144 opposite-label q3 K1/K2 reference points per seed yield no contradiction. These tests neither prove joint acquisition/retention feasibility nor establish mandatory K1/K2 functional conflict. Larger-radius full-function compatibility remains unresolved.

93+2=95 IDs. Keep earlier results intact. CP203 excluded radii remain excluded even with L1 relaxed. CP204 proves geometry and routing compatibility at the analysis radii, not full functional compatibility.

## 6. Next sole scientific question

TRIA_K3_ACS_ANISOTROPIC_DISPLACEMENT_NECESSARY_CONDITION_ADJUDICATION — determine whether the necessary coupled margin change can be obtained from head-parameter displacement while routing displacement is independently limited or fixed, and quantify necessary trade-offs between R and shared head using CP202/CP203 fixed witnesses and K1/K2 retention obligations. Use mathematical upper bounds only, no LP, no actual cap change, no model updates, no architecture or target change. Do not treat a non-excluded bound as feasible.