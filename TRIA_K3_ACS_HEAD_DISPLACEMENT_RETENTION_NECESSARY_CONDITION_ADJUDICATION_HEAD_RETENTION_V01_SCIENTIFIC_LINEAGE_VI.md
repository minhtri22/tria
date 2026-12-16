# TRIA — Shared head functional retention coupling

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)  
**CP210 → CP211 | 2026-12-16 | Research Author Self-QA**

## 1. Inheritance and execution

Exact baseline CP210 `314c657c6b77d037350db7c0dcee4852512a777d`, 106 unique lineage IDs, lineage blob `07ca0ad38f427cb64309cad9c7c1946eb6dd992a`. Use current connector analysis environment, not a new Machine-1 scientific job. Verify five SHA-256 source pins (CP208, CP209 and CP210 terminals and both 306-parameter anchors). Nine inherited circuits, 448 inherited CP209 unit rows, all 36 CP210 mixed reference-pair identities and their common routing upper bounds. No previous pair, circuit, hidden or routing evaluation replay. No LP, model forward, observer, candidate, updates, actual cap or architecture changes. Scope q3 source points from CP208; 192 unique reference points per seed, 576 reference-case rows across three rectangles. Do not claim full-domain K1/K2.

## 2. Retention obligations of the critical hidden group

Let C be the CP209 union of hidden units with possible favorable Jensen capacity, not an individually indispensable or architecturally selected set. For signed reference margin s*g(x), s=2*y−1, separate:

    s*g(x) = A_C(x) + A_complement(x)
    A_C = s*Σ_{j∈C} c_j ReLU(z_j)
    A_complement = s*(d + Σ_{j∉C} c_j ReLU(z_j)).

The native retention floor is G. Thus a necessary obligation is A_C ≥ G−U_complement. At anchor, use the inherited certified signed logit interval minus the exact anchor critical-group contribution enclosure. At the allowed displacement rectangle, directly enclose complementary units and output bias, using common row-rate routing residual bounds from CP210 and outward rational interval arithmetic. Use downward-rounded G and upper complement, so a positive lower bound is a certificate of necessity for every admissible state that satisfies the retention obligation. This is a decomposition, not a model forward, ablation or parameter intervention.

| Case | Critical union | Q3 points | Anchor positive required group | Rectangle positive required group | Max required group lower, rectangle |
|---|---|---:|---:|---:|---:|
|227 CP204|11,13,16,29|192|48|12|.545987373176565|
|227 original|11,13,16,29|192|48|11|.29254901972766023|
|349 CP204|3,19,20,24,25,29,31|192|1|0|−3.612279522754975|

All anchor and rectangle necessity records concern label 0. 97 anchor case rows correspond to 49 distinct seed/reference identities (48 S227, 1 S349). At S227 the maximum anchor requirement is 2.2663194057585145 (R653); at S349 R734 has .03680281636844507. The 12 CP204 rectangle identities cover all 12 ordered role pairs: R590,R606,R622,R637,R653,R669,R683,R699,R715,R727,R743,R759. The original rectangle certifies the same list except R743. These are 23 rectangle-case rows, 12 distinct source identities. The two rectangles are not nested (different routing/head caps). No reference rectangle excluded by comparing required critical contribution with its own upper. S349's absence of a positive bound does not establish that its critical units are dispensable.

## 3. Shared head coupling beyond CP210

Retain CP210 common routing upper for the K3 group plus each selected K1/K2 positive-negative reference pair. Decompose the remaining per-unit head term as

    c_j [ReLU(z_nom,+) − ReLU(z_nom,−) − Σ_k J_jk].

The Jensen gap is expressed as weighted protected activations minus the activation of their weighted preactivation mean, at actual routed features. Aggregate repeated witnesses by exact rational weights. For each direction of the signed head expression, use ReLU(z)=alpha*z+r(z). Stable sign fixes alpha=0/1; otherwise four deterministic choices (secant slope, midpoint sign, 0, 1). Bound signed r at endpoints and zero. Sum nominal coefficients and signed raw vectors by actual shared routing row before applying common mixing and bias bounds. Use CP210 row-rate residuals for these affine terms. Intersect the signed affine result with the direct nominal difference minus the inherited sum of Jensen intervals. Apply one common readout interval; take minimum with independent nominal-reference upper plus inherited CP209 per-unit favorable Jensen upper. The mixed upper is the sum of per-unit joint head bounds plus the inherited CP210 mixed routing bound, intersected with prior mixed upper. All intervals outward on grid 10^-24; no LP, candidate, model call or exhaustive search.

The nominal reference-head term, Jensen term and their joint enclosure are all over the same head parameters, but still relax many dependencies. The common-readout improvement is identified by a same-new-nominal-head comparison with independent upper. The additional affine tightening may reflect both joint cancellation and stronger component bounds, so do not attribute its entire magnitude to mixing dependency alone.

| Case | Mixed pairs | Unit-pair rows | Readout tightening rows | Additional affine tightening rows | Critical affine rows | Mixed improved | Contradictions |
|---|---:|---:|---:|---:|---:|---:|---:|
|227 CP204|12|384|20|48|48|12|0|
|227 original|12|384|35|48|48|12|0|
|349 CP204|12|384|26|30|30|12|0|
|Total|36|1152|81|126|126|36|0|

Every affine-tightened unit row is on the inherited critical group. Both S227 cases tighten all four critical units for each pair. S349 affine improvements concentrate in 3,25,29 or 20,29, depending on reference pair. The new nominal pair upper alone improves on CP210 in 10 S349 cases, none S227; mixed upper improves all 36. This is scoped evidence that the critical head group participates in both capacity and retention and that shared-parameter enclosures matter. It does not establish a necessary resource tradeoff causing incompatibility.

| Case | Min mixed CP210 upper | Min mixed CP211 upper | Required strict > | Max per-test reduction |
|---|---:|---:|---:|---:|
|227 CP204|8.243730529450787|7.6244496906626456|.09998500020000001|.6785706180008515|
|227 original|8.22184681455601|7.644524754206484|.09998500020000001|.781174997227123|
|349 CP204|11.704297139896697|11.693544438083798|.09998400019999999|.12404851828803092|

Minima may belong to different pairs; use the max per-test reduction column for paired reduction. Zero additional exclusions. Three rectangles remain UNRESOLVED. The full K1/K2 domain and actual shared head feasibility are not adjudicated; broad remaining nominal head and slope intervals cannot be interpreted as available actual capacity.

## 4. Author Self-QA and settlement

Reproducible [source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HEAD_RETENTION_V01.js) and [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HEAD_RETENTION_V01/terminal.json), 2137999 bytes, exact readback SHA-256. [Arithmetic QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HEAD_RETENTION_V01/arithmetic_self_qa_v01.json) verifies 576 source-reference records and signed complement obligations, 1152 shared head unit rows, 36 mixed thresholds and upper settlements, source identities, inherited 448 rows and 9 circuits, inherited Jensen bounds and CP210 route bounds. Does not independently reconstruct all preactivation and affine residual enclosures. The stored source uses standalone exact BigInt arithmetic, no donor scientific execution. No PowerShell or new Machine-1 computation. Append-only lineage.

ACS-K24 — PASS_SCOPED: The CP209 favorable-Jensen unit union is not a freely disposable capacity at the inherited S227 anchor. Using an exact signed-logit decomposition with output bias assigned to the complementary units, 48/192 q3 K1/K2 reference points at S227 (all label 0) require strictly positive aggregate signed contribution from units {11,13,16,29} at the anchor. Over the entire allowed displacement rectangles, the same group must supply strictly positive signed contribution at 12/192 reference points in S227 CP204 and 11/192 in S227 original; the latter is a subset of the former. The 12 cover all ordered role pairs. Largest certified minimum required critical-group contribution is .545987373176565 at R653 (CP204) and .29254901972766023 at R653 (original). S349's union {3,19,20,24,25,29,31} is similarly necessary at the frozen anchor for one label-0 reference R734, but no positive rectangle-wide group-necessity lower bound is certified by this enclosure. This is an algebraic conditional necessity on the group, not an ablation, individual-unit indispensability, an architectural limit, or proof of an incompatible parameter update.

ACS-K25 — UNRESOLVED: On the 36 inherited CP210 mixed reference-pair identities, retain CP210 shared routing supports unchanged and bound the remaining nominal reference head difference minus K3 Jensen group using common mixing, bias and readout per hidden unit. Exact signed ReLU affine envelopes aggregate shared feature and routing coefficients before support; CP209 Jensen bounds and readout boxes are inherited. Common readout tightens 81/1152 unit-pair upper rows; the additional affine enclosure tightens 126/1152, all on CP209 critical units. All 36 mixed upper bounds improve over CP210, minima 7.6244496906626456, 7.644524754206484, 11.693544438083798 versus strict required approximately .099985,.099985,.099984. No additional rectangle or mixed contradiction. The affine improvement is not isolated entirely to dependency cancellation (same envelope may also improve individual terms); no actual realization of head capacity, full K1/K2 retention, or architecture sufficiency is proven. Q3 point-scope obligations only, shared per-unit coefficient boxes and common routing upper remain relaxed. No LP, model forward, updates, prior experiment replay, architecture or actual cap changes.

106+2=108. Continue same operation only; prioritize the 12 S227 protected references with certified critical-group necessity and the difference between anchor necessity and rectangle-wide necessity, instead of mechanically increasing combination counts. Determine whether the signed contributions needed by retention and Jensen-enabled K3 acquisition can coexist in the same critical-unit configurations; keep B306 frozen.
