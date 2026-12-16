# TRIA — Shared routing–head necessary support

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)  
**CP209 → CP210 | 2026-12-16 | Research Author Self-QA**

## 1. Inheritance and execution route

Exact GitHub branch CP209 `9949ab85532826c65d468f14d7e1ba084cfea602` with 104 unique scientific IDs and lineage blob `a3aa7f27814c38bd53d30d8f7f205aa3f76d6ab5`. Scientific source algebra performed in the current analysis environment using GitHub exact committed evidence; no Machine-1 scientific job and no additional PowerShell. Source pins: CP208 terminal 259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe, CP209 terminal 5be24c7e31f2530137d32cb47a6261a48b8803f11e29e25699d808f2ef8f68b6, 227 anchor 806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1, 349 anchor 6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804. Compute and check each SHA-256 against inherited pin. Recover each effective nominal routing row by exact rational linear elimination from stored CP208 projection identities; validate all 2110 stored feature coordinates (1038/1072). Independently enclose anchor softmax using positive Taylor series with rigorous geometric remainder, outward fixed grid 10^-24. L1 anchor approximation error <1e-12 on all eight rows. Nine CP208 circuits and all 448 CP209 class rows inherited; no replay of 576 pairs, 14 circuit bounds or 448 hidden analyses.

## 2. Common routing coefficient support

For each inherited target-positive circuit k, H_jk=T_jk−J_jk. T_jk=s_jk D_jk, with s_jk∈[0,1] by monotone 1-Lipschitz ReLU; s=1 or 0 when CP209 full circuit class is stable active/inactive. Nominal barycentric cancellation is checked exactly. Aggregate signed raw input vector X_krh by actual routing row r and feature slot h. Then

    D_jk = Σ_h M_jh Σ_r X_krh · (P_r − p_eff,r)
    Σ_jk c_j T_jk = Σ_r a_r · (P_r − p_eff,r)
    a_ri = Σ_jk,h c_j s_jk M_jh X_krhi.

Enclose each a_ri and a_ri−a_rl by intersecting two common-M affine support constructions (aggregate slopes before slot multiplication, or aggregate slots before slope); multiply common readout and sum over all units before taking support. The per-unit, per-circuit extrema are not independently realizable. Decompose P−p_eff=(P−P_anchor)+(P_anchor−p_eff). Anchor error upper eps·max|a_i|. For the actual softmax path P(t), ΔR is fixed:

    a·(P(1)−P(0)) = ∫_0^1 Σ_{i<l} P_i(t)P_l(t)(a_i−a_l)(ΔR_i−ΔR_l) dt.

Bound path probabilities via anchor enclosure times exp(±2U_R); P_i P_l≤1/4. The support over edge intervals is a convex function of ΔR, so a maximum of this relaxed support occurs at one of the 16 vertices of the four-coordinate row logit box. This is mathematical support maximization, not a parameter candidate or model evaluation. Intersect this covariance bound with the inherited dominant-mass total-variation bound rate·max_i,l(a_i−a_l). Add anchor error. Sum four row supports. Also compute separate per-unit support with the identical new method; this isolates tightening due to aggregation rather than changing the enclosure. All rounding outward on integer grid 10^-24. Take min with prior route upper and new separate support sum.

## 3. Results: routing compensation

| Case | CP209 route upper | New method per-unit separate | Shared routing upper | Reduction vs CP209 | Reduction vs same method |
|---|---:|---:|---:|---:|---:|
|227 CP204|2.682397773055272|.6559065700782761|.33445722243501574|87.53%|49.01%|
|227 original|1.3221118999589694|.3200949498965119|.1642726127811189|87.57%|48.68%|
|349 CP204|17.20257297533162|1.7602346664094286|1.1112434654280527|93.54%|36.87%|

S349: common row upper contributions .5136704214698096, .19036881438599684, .011014271544723194, .39618995802752305; rows 0 and 3 dominate the remaining bound. No inference of actual displacement realization. All 12 aggregate K3 row supports choose the covariance bound over TV. These are tighter upper enclosures, not observed compensation.

Combine with inherited CP209 favorable Jensen-only upper J and take min with inherited group upper. Required strict group sum > n*1e-6.

| Case | Prior CP209 group upper | New route + Jensen group upper | Required > | Verdict |
|---|---:|---:|---:|---|
|227 CP204|2.06052472974048|1.4381829821852643|.000005|UNRESOLVED|
|227 original|1.648585710358871|1.3407427464213204|.000005|UNRESOLVED|
|349 CP204|3.173349118199722|1.4038031409192913|.000004|UNRESOLVED|

No additional exclusion. Routing-only upper is now much smaller than favorable Jensen upper on S227; S349 routing upper still greater than Jensen upper .2925596754912386. Cannot infer sufficiency of either contribution.

## 4. Explicit K1/K2 retention relation

Use CP208 q3 source references, all ordered distinct roles. For each role pair choose exact nominal nearest opposite-label pair, deterministic stable source key tie-break. Same pair roster for both S227 rectangles; 12 distinct pairs per seed, 36 evaluations. Positive r+ and negative r− require g(r+)−g(r−)≥2G, G exact native guard. Decompose that difference into nominal-feature head difference (interval bound over shared M,b,V; q and output bias cancel) plus routing difference. ReLU path slopes for each reference are bounded 0/1 or [0,1] from the nominal and candidate preactivation intervals. Sum reference routing coefficient with the K3 group coefficient before support. Add the reference nominal-head bound and inherited favorable nonlinear K3 bound; take min with separate necessary upper. Mixed required sum > nδ+2G; use downward-rounded threshold, preserving sound exclusion direction.

| Case | K1/K2 pairs | Mixed route tightened | Mixed total upper tightened | Mixed contradictions | Smallest mixed upper |
|---|---:|---:|---:|---:|---:|
|227 CP204|12|12|12|0|8.243730529450787|
|227 original|12|12|12|0|8.22184681455601|
|349 CP204|12|12|12|0|11.704297139896697|

Zero standalone pair or joint-only contradictions. The single positive weight on each new reference difference is a chosen focused necessary test; not exhaustive over combinations. Nominal head/reference bounds remain broad. Full K1/K2 preservation is NOT_ADJUDICATED; mixed scoped test is UNRESOLVED. Head and slope coefficient intervals and path probabilities remain outer-relaxed, not jointly solved. No inference of architecture incapacity or actual compatible parameters.

## 5. Author Self-QA and scientific settlement

Source [reproducible JS analysis function](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_SHARED_ROUTING_V01.js); [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_SHARED_ROUTING_V01/terminal.json), 847737 bytes; [arithmetic QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_SHARED_ROUTING_V01/arithmetic_self_qa_v01.json). Source runs in current connector analysis environment on pinned evidence, exports analyze(c8raw,c9raw,anchorBytes) for reproduction. No Machine-1 file changes required. Separate exact BigInt QA on stored evidence: 300 shared-row supports, 4800 covariance vertex arithmetic checks, 36 mixed reference source/threshold/upper/verdict checks, 3 group settlements, inherited 448 rows and 9 circuit count. Per-unit separate sum checked from recorded scalars. Does not independently regenerate all coefficient intervals, source projection computations, softmax Taylor bounds, or reference selection distances. No LP, model forward, observer, candidates, updates, prior experiments replayed or actual caps/architecture changed.

ACS-K22 — PASS_SCOPED: On all nine inherited q3 K3 barycentric circuits and three remaining rectangles, aggregate routing coefficients across all 32 hidden units and circuits before bounding a common row-logit displacement. Exact source recovery (2110/2110 nominal projection identities), outward 1e-24 rational interval arithmetic, softmax covariance path support at all 16 row-box vertices and total-variation support give route upper bounds .33445722243501574, .1642726127811189, 1.1112434654280527 (S227 CP204, S227 original, S349 CP204), respectively 87.53%, 87.57%, 93.54% below CP209 route bounds. With the same new support method, joint aggregation versus independent per-unit support alone reduces the upper by 49.01%, 48.68%, 36.87%, isolating shared-routing correlation from other enclosure refinements. The previously very loose S349 bound 17.20257297533162 is not an estimate of realizable routing compensation. All three groups tighten, but upper bounds are not attainable-function witnesses.

ACS-K23 — UNRESOLVED: Combining inherited favorable Jensen group uppers with new shared routing supports gives necessary K3 group uppers 1.4381829821852643, 1.3407427464213204, 1.4038031409192913 versus strict required 5e-6,5e-6,4e-6; zero further rectangle exclusions. For each rectangle, include twelve new q3 K1/K2 positive-negative reference-pair differences (one exact nominal nearest opposite-label pair per ordered role pair), each requiring 2G, combined with the entire inherited K3 circuit sum at unit positive weight. Shared routing tightens all 36 mixed upper bounds versus separate support, but no pair, mixed or joint-only contradiction. Full K1/K2 preservation, joint functional feasibility and architecture sufficiency remain unresolved. The bounded shared-routing/head coefficient enclosures still relax head, slope and routing correlations and do not construct actual parameter candidates. No LP/model forward/updates, old pair/circuit/448 hidden replays, architecture or actual cap change.

104+2=106. Continue same operation. Remaining limitation: shared head and slope intervals (especially reference nominal head), cross-unit dependence beyond routing support, and explicit full-domain retention. Do not claim actual feasibility from nonexclusion.
