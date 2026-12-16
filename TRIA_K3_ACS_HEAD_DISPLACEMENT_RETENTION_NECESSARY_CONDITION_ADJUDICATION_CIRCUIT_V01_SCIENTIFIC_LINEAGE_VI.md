# TRIA — Source-expanded convex-circuit adjudication

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP207 → CP208 | 2026-12-16 | Research Author Self-QA**

## 1. Baseline and source expansion

Exact CP207 branch `80b89325afb505082420de91ea1a46b439b7dd87` verified before execution, 100 unique lineage IDs, prior blob `ba041e04a1d39bdfc57acc8087ea809ce3fce5d8`. Pin CP207 source and terminal, inherited CP192/198/202/204/205/206 sources, and CP201 full opposite-q3 closure roster. Only three unresolved rectangles are assessed. No replay of CP207's 180 combinations.

S227: 295 distinct opposite-q3 CP201 regions (235 whole, 60 partial); S349: 312 (228 whole, 84 partial). Construct one strictly anchor-correct negative witness per region, choosing the nearest projected vertex to the locked CP202 target corner, with fallback to strict negative vertex for whole regions, or interpolation 1/1024 toward the negative nominal vertex and exact fiber reconstruction for partial regions. Strict real-arithmetic anchor sign certified using exact nominal affine/ReLU evaluation and bounded softmax approximation error. Zero skipped regions. Both target components, all 16 corners each; all q3 references (144 negative, 48 positive) with their native anchor margin verified. 519+536=1055 source points, including 607 strict protected points, 64 target corners, 384 reference points. q3 cross-role sources included. These are finite points per source region, not full domain certificates.

## 2. Algebraic circuit construction (not a weight grid)

For a central projected point u, query whether it lies inside the exact rational convex hull of the opposite-label finite source pool. Order by exact squared projected distance and stable source key; binary search smallest containing prefix, triangulate convex hull by fan, solve barycentric coefficients by 2D determinants. Require positive weights, sum one, exact two-coordinate identity; discard duplicate selections and single-point identities. No LP or parameter search.

For each seed, query 32 target corners against protected K3, negative K1/K2, and combined pools, and 16 nearby strict protected points against target-only and target+positive K1/K2 pools. 128 queries per seed, 256 total.

| Hull query | S227 inside / total | S349 inside / total |
|---|---:|---:|
| Target in K3 protected hull | 5/32 | 4/32 |
| Target in negative K1/K2 reference hull | 0/32 | 0/32 |
| Target in combined negative hull | 5/32 | 4/32 |
| Protected in target-only hull | 0/16 | 0/16 |
| Protected in target+positive reference hull | 0/16 | 0/16 |

Combined pool selected circuits duplicate protected-only choices; nine distinct circuits, all K3-only, selected. Hull membership means nominal convex mixture, not representation equality between opposite-label points. No claim that other mixed circuits cannot exist.

## 3. Shared-routing and Jensen necessary enclosure

Given central A and opposite-label B_i with positive weights summing to one, at nominal routing u_A = Σ w_i u_Bi. Define D = z_A - Σ w_i z_Bi, where z is the common hidden preactivation. Aggregate signed raw input vectors separately by each actual shared routing row in each feature slot, then bound the projection difference using the inherited dominant mass softmax motion. Bias and q coefficients cancel exactly. Nominal feature differences cancel exactly; actual routing residual remains bounded, not assumed zero. The preactivation D interval includes the common perturbed mixing coefficients.

The convex Jensen gap J = Σ w_i ReLU(z_i) - ReLU(Σ w_i z_i) is nonnegative. Its upper bound follows from ReLU(z)=(z+|z|)/2 and the triangle inequality:

    J <= (1/2) Σ w_i |z_i - Σ w_j z_j|
      <= Σ_{i<j} w_i w_j |z_i-z_j|.

Use the smaller of this pairwise difference enclosure and direct interval Jensen gap upper. If all mixture preactivation intervals are stably of the same sign, J=0. Thus

    min(0,D_lower)-J_upper <= ReLU(z_A)-Σ w_i ReLU(z_i) <= max(0,D_upper).

Reverse sign for a central negative witness. Intersect with weighted coupled hidden difference intervals, then use common readout c_j interval and sum maximum products across 32 units. Minimum of independent weighted pair, shared-readout and Jensen joint upper bounds is a valid necessary upper. Strict if any positive-weight strict obligation is included. Exact fractions; outward rounding to 10^-12 for intervals. No LP. No actual candidate routing or head evaluation.

## 4. Expanded pair and circuit results

For each target corner, select four nearest strict protected points and two nearest negative q3 reference points by nominal geometry, giving 192 pair evaluations per rectangle, 576 total. Circuit tests evaluate the nine unique circuits at applicable remaining rectangles, 14 evaluations.

| Seed | U_R | U_H | Pair checks | Best pair upper | Circuit tests | Best circuit upper-minus-required | Jensen tightened | Exclusions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|227|original exact ~.01|.0243|192|.0655619070000884|5|.27803689431526185|5|0|
|227|.0199|.0201|192|.16878384820723083|5|.369035978107401|5|0|
|349|.0300|.0300|192|.23021699363539327|4|.7569549744140729|4|0|

All best pairs have required strict >1e-6. All 14 Jensen joint uppers strictly improve shared-readout sum and independent weighted upper. Zero pair or circuit contradictions, zero joint-only contradictions. Three rectangles remain UNRESOLVED. This method selects one nearest-prefix circuit per query; it does not enumerate all mixtures, larger support circuits, other q, full protected positive regions, or continuous source domains. No inference of actual compatibility from these tests. The remaining ambiguity has not been settled; source coverage and algebraic structural evidence increased, but relaxation/selection limitations remain.

## 5. Author Self-QA and custody

Ordinary Native Core on existing Machine-1 task. First runner V01 event 7276 stopped at source-prefix parsing before scientific calculations; the string split matched the nested donor expression. Corrected delimiter to start-of-line in V02; first attempted corrective submit rejected for expired authority without a job; closed stale session, verified RECOVERABLE, acquired new lease and submitted exact corrected V02. Event 7282 SUCCEEDED exit 0, empty stderr. No change to scientific design or execution caps. Technical attempts are not scientific lineage IDs.

Source [runner](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CIRCUIT_V02.py); raw [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CIRCUIT_V01/terminal.json) 1433580 bytes, SHA-256 `259d29717ac6cd27461505be354884110778006263283fbd06d0bb7ee3c703fe`; [arithmetic self-QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CIRCUIT_V01/arithmetic_self_qa_v01.json). Readback 12 byte-contiguous chunks with identical remote file SHA; exact BigInt recomputation of 607 strict anchor-sign checks, 576 pair thresholds/verdicts, 14 positive-weight barycentric identities, strict thresholds, minima/verdicts and case summary counts. All 1055 point records accounted for. No separate independent acceptance and no independent reconstruction of all interval bounds.

## 6. Scientific knowledge

ACS-K18 — PASS_SCOPED: Exact source-expanded nominal convex geometry establishes nine distinct nontrivial one-versus-mixture barycentric identities in q3 (S227 five, S349 four), with positive weights and exact cancellation of both nominal projected coordinates. The source pool includes one actual-anchor-strict negative point from every CP201 opposite-q3 protected region (295+312, no skipped region), all 32 locked target corners per seed, and all 192 q3 K1/K2 reference points per seed. At S227/S349, respectively 5/32 and 4/32 target corners lie in the finite protected-point convex hull; 0/32 in the negative K1/K2 reference hull; the combined negative pool gives the same membership and duplicates the selected K3 circuits. All 16 selected nearby strict protected points per seed lie outside both tested positive pools (target only; target plus positive K1/K2 references). These are nominal convex-mixture identities, not point collisions, actual routing-invariant identities, or exhaustively enumerated mixed circuits.

ACS-K19 — UNRESOLVED: On the three CP207 unresolved rectangles, 576 expanded proximity-selected necessary pair evaluations (192 each: 128 target versus strict protected, 64 target versus negative q3 K1/K2 reference) and 14 algebraically selected circuit evaluations (5+5+4) yield zero contradictions. Aggregate signed raw inputs by shared routing row before bounding softmax motion; exact rational Jensen-gap upper bound and common head/readout intersection tighten every one of the 14 circuit upper bounds relative to both shared-readout pair sums and independent weighted pair bounds. No joint-only or rectangle exclusion. The finite near-prefix circuit construction selects K3-only circuits, not an exhaustive mixed K1/K2-K3 dual family; coverage expanded but functional compatibility is not established. The absence of contradiction is still not distinguishable from remaining witness/relaxation/circuit-selection limitations. No LP, model forward, observer, parameter candidate, updates, actual cap or architecture change.

100+2=102. Continue same operation if additional scientific obligation is admitted; no new update mechanism, no LP, no model calls, no B306 architecture or cap change.
