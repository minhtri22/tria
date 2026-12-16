# TRIA — Joint Head–Routing Secant Compatibility
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP213 → CP214 | 2026-12-16 | Research Author Self-QA**

## 1. Inheritance and scope
Exact CP213 `91c95b2c659c08a180d0332e7efbee58dcfde533`, 112 unique IDs, lineage blob `00669985ccdec1e48b2e70141ceaff47e23c7645`. Focus only on S227 CP204, T0_00/B41850/B39044 and R589/R701. Retain CP213 bias-only exclusion, T0_00 minimum nonrouting head contribution, CP212 12 selected uniform references and 23 certificate rows across the two S227 rectangles. Original S227 and S349 unchanged. Source pins: CP208 terminal, CP210 terminal, CP213 CP204 raw and S227 anchor verified SHA-256. Current connector analysis, no Machine-1 scientific job. First technical attempt stopped on BigInt default denominator conversion for integer strings, before a valid result; corrected V02 is the sole settled analysis.

## 2. Exact stable activation reduction
All three primary witnesses share identical activation classes throughout the entire CP204 rectangle and at anchor: 13 strictly active units {0,1,3,4,9,15,17,20,23,26,28,30,31}, 19 strictly inactive, zero uncertain. Thus each ReLU secant is exactly 1 or 0. For q3 target A and protected B, define routed feature difference f_AB=(P_role(A,0) x_A−P_role(B,0) x_B,P_role(A,1) x_A−P_role(B,1) x_B). The exact pair contrast is
    g(A)−g(B)=Σ_{j active} c_j M_{j,0:2}·f_AB .
Common hidden bias, q3 coefficient and output bias cancel. No Jensen switching contribution at these three endpoints in the box. No claim about every witness of the five barycentric circuits.

## 3. Joint routing and head support without separate maxima
For a single row at the actual anchor P0, P'(δ)·x = Σ_i P0_i exp(δ_i)x_i / Σ_i P0_i exp(δ_i). With |δ_i|≤U_R, scale all exp factors by exp(U_R), so t_i∈[1,exp(2U_R)]. Holding other coordinates fixed, the ratio is monotone or constant in each t_i because its denominator is positive; min/max over the box occur at its 16 vertices. Enclose exp(2U_R) with a positive Taylor sum and rigorous geometric remainder, and use inherited CP210 anchor probability enclosures. All computations outward at grid 10^-24. This is analytic support, not a model forward or parameter candidate.

For each pair, all four actual routing rows are distinct. Their projection ranges induce a two-feature difference box. For a fixed shared head, the affine expression in f_AB has extrema at its four corners. For each feature corner, sum common per-unit c_j times the interval dot product M_j·f_AB; anchor contrast of the same unit is subtracted using anchor parameter/projection enclosures. This retains common head and feature difference before maximizing, rather than summing independent head and routing displacement maxima. The maximum over the four corners is a sound upper for every point in the original rectangle, without imposing additional L1 constraints. Finite interval arithmetic introduces outward enclosure only; no optimization solver or search for an actual parameter vector.

| Pair | CP213 upper | CP214 upper | Required strict > | Exclusion gap |
|---|---:|---:|---:|---:|
|T0_00/B41850|.10830994318607466|.09200898726496737|.097603278854951|.0055942915899836266|
|T0_00/B39044|.10872213579579683|.09180954228102021|.09713240615233486|.005322863871314659|

Both independently contradict the necessary condition. Consequently the entire S227 CP204 rectangle U_R≤.0199,U_H≤.0201 is excluded. The original S227 and S349 CP204 rectangles are not reopened. This does not establish a universal architecture limitation.

## 4. Residual retention
The same exact row-projection intervals yield absolute preactivation enclosures for R589/R701. Sum c_j ReLU(z_j) intervals with output bias. Intersect with the inherited CP213 absolute interval; use upper-rounded exact guard for sufficient retention.

| Reference | Logit upper | Required ≤ | Slack |
|---|---:|---:|---:|
|R589|−.08327693051579821|−.0499900001|.033286930415798215|
|R701|−.07454232618327862|−.0499900001|.024552326083278612|

Both robust, completing the finite 192/192 CP208 q3 reference roster for CP204 together with the 190 certificates inherited from CP212. The rectangle remains excluded by K3 acquisition vs strict protected signs, despite this K1/K2 reference retention. Full K1/K2 functional regions and full K3 protected roster not adjudicated. Do not interpret this finite roster result as full-domain retention.

## 5. Author Self-QA
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_SECANT_V02.js), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_SECANT_V02/terminal.json), [arithmetic QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_SECANT_V02/arithmetic_self_qa_v01.json). Verified SHA-256 readback. Separate reconstruction of new arithmetic from pinned binary anchor, CP208 source points and CP210 probability enclosures: exact rational Taylor remainder check, 160 projection vertex intervals, 160 point-unit preactivation sign rows (each anchor and displaced enclosure), 8 pair feature corners, 104 active-unit corner supports, 64 residual reference unit contributions. No regeneration of inherited CP210 anchor softmax enclosure; no replay of CP213 2176 head supports or 4352 covariance checks. No LP, model calls, parameter candidates, updates, architecture or cap changes. Source terminology "candidate" in per-unit corner records denotes an interval for the displaced affine expression, not a generated parameter candidate.

ACS-K30 — FAIL_SCOPED: S227 CP204 rectangle U_R≤.0199,U_H≤.0201 is incompatible with simultaneous T0_00 acquisition and either B41850 or B39044 strict preservation. All three witnesses share the identical 13 strictly active and 19 strictly inactive hidden units throughout the rectangle, including at anchor. Thus ReLU secants are fixed and q3, hidden bias and output bias cancel exactly in each pair difference. Exact softmax row projection outer extrema by fractional-linear corner support, followed by common two-feature difference corner support of the shared affine head, bound relative displacement by .09200898726496737 and .09180954228102021 versus strict required >.097603278854951 and >.09713240615233486. Each pair independently excludes the full rectangle; contradiction gaps .0055942915899836266 and .005322863871314659. No L1 constraint needed. This excludes a bounded displacement domain, not B306 architecture, native learning in general, or the other rectangles.

ACS-K31 — PASS_SCOPED: New direct absolute interval bounds from tight softmax projection enclosures certify R589 and R701 throughout S227 CP204, with logit uppers −.08327693051579821 and −.07454232618327862 against required ≤−.0499900001. Together with CP212's inherited 190/192 q3 reference certificates, all 192 CP208 q3 point references are uniformly retained throughout this rectangle. The K3 target/protected incompatibility therefore occurs despite retention of this finite K1/K2 point roster. This is not certification of the full K1/K2 domains or the eight strict protected points simultaneously. The original S227 and S349 CP204 rectangles remain unresolved.

112+2=114. Continue same operation only. Two remaining rectangles unresolved. The next scientifically distinct obligation is to determine whether S227 original and S349 CP204 admit analogous stable activation reductions or need exact mixed-activation outer support, inheriting CP214 excluded rectangle without replay. No new update mechanism.
