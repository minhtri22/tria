# TRIA — Joint head displacement retention necessary support

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued, not a new operation)  
**CP206 → CP207 | 2026-12-16 | Research Author + Self-QA**

## 1. Inheritance and source binding

Exact CP206 branch verified identical to `aafe7e9df31e9c6c101116381778d27042cb12d5`, 98 unique lineage IDs, blob `00e7e81bab30c1f47163be575fba285c346c7d85`; all prior IDs/verdicts unchanged. Reuse CP206 exact runner prefix and pinned CP192/198/202/204/205 evidence; pin CP206 terminal and source. No replay of previous research. Machine-1 same task; Ordinary Native Core task_job_submit event 7270 exit 0, stderr empty. CP202 target and strict protected anchor interval parity 2/2. Reference source roster 768 keys schema/membership/uniqueness checked by inherited prefix. No observer selection.

Only four previously non-excluded rectangles: S227 original R/.0243 H; S227 .0199 R/.0201 H; S349 fixed R/.0714 H; S349 .0300 R/.0300 H. Mathematical analysis boxes, not actual permitted cap changes.

## 2. Joint necessary constraints

For sealed target A and strict negative anchor-correct K3 witness B, g(A)-g(B)>δ. Select first additional top witness in the same CP202 protected region and first in each remaining distinct protected region, following frozen CP202 order, not observer performance. Each selected boundary source point is checked for box membership, nominal polygon membership and zero-margin, then interpolated 1/1024 toward a strict negative vertex using exact fiber construction. Actual softmax anchor sign is verified by an exact interval. Four strict K3 protected witnesses per seed (one inherited and three new). For each rectangle, select one CP206 same-role source reference per q and label using smallest already sealed upper-minus-threshold; verify its native anchor margin. Eight references per rectangle. Negative reference r requires g(A)-g(r)≥δ+G; positive reference r requires g(r)-g(B)>G. G is exact binary rational .04999+1e-10; δ=1/1000000. No observer, target or anchor changes.

Let pair k require g(a_k)-g(b_k)≥t_k (strict where defined). For nonnegative weights λ_k, joint necessity is

    Σ_k λ_k [g(a_k)-g(b_k)] ≥ Σ_k λ_k t_k

strict when a positive-weight strict obligation is included. Collect signed witness coefficients α_i with Σ α_i=0. Output bias cancels. For each hidden unit j, analyze the single shared expression H_j=Σ_i α_i ReLU(z_ij), using common M,b and V, rather than maximizing all differences independently.

## 3. Exact upper bound method

With nominal feature vector at effective P0, z_ij=C_ij+v_ij·D_j+e_ij, common seven-dimensional D_j (six mixing and bias) within U_H, routing residual |e_ij| bounded by CP204 dominant mass softmax motion plus effective anchor error times |M0_jh|+U_H. For same routing role retain correlated x−y feature differences, otherwise use correct independent feature enclosure. ReLU paired hidden bounds: intersect direct coupled interval with two-dimensional shared-affine zonotope interval; split at axes. Round lower down and upper up on 10^-12 grid, preserving containment. Shared readout c_j in [c0_j−2U_H,c0_j+2U_H].

Joint affine tightening: choose α slope (stable mask exact, otherwise anchor sign, secant, or 1/2) and bound ReLU(z)−αz exactly by extrema at interval endpoints and 0 if included. For either direction of H_j, sum signed weighted affine coefficients before taking U_H·||sum coefficients||_1. Take minimum across three valid policies; intersect resulting interval with weighted sum of paired hidden bounds. This retains common head mixing, bias and readout support. Sum max products for all 32 units. Final upper is minimum of individual-pair weighted bound, shared-readout bound, and joint affine bound. No optimization over model parameters or LP; deterministic exact fractions throughout.

Combinations: 9 two-K3-pair weights (1/4,1,4), one average of all four K3 pairs, 16 K0 + positive/negative reference for each q with weights 1/64,1/16,1/4,1; 16 all-K3 average + reference pair with same weights; 3 all-K3 average + all eight reference constraints. 45 per rectangle, 180 total. These finite weights are analysis choices, not an exhaustive dual search. Pair checks included to distinguish joint-only from independently sufficient exclusion.

## 4. Results

| Seed | Routing | Head | Joint tests | Joint tighter vs summed independent | Shared affine tighter vs shared-readout | Excluded combos | Joint-only | Rectangle |
|---|---:|---:|---:|---:|---:|---:|---:|---|
|227|original exact ~.01|.0243|45|34|31|0|0|UNRESOLVED|
|227|.0199|.0201|45|23|29|0|0|UNRESOLVED|
|349|0|.0714|45|45|45|7|0|EXCLUDED|
|349|.0300|.0300|45|26|38|0|0|UNRESOLVED|

Best unnormalized combination gaps (upper minus required): +.005054886411558887, +.022043660416987482, −.2734339599883408, +.026076648086808474, respectively. At fixed S349, K4 (CP202 row45096, F) upper −.0234822468557367 and K8 (row41698, O) upper −.06841679050663022 independently contradict strict δ. Best combined witness K0+4K8: upper −.2734289599883408, required 5e-6. All seven excluded combinations contain one or both independent K3 contradictions (6 two-pair, one all-K3). None of the 140 mixed K3/K1/K2 combinations excludes. Across 48 pair checks (16 K3, 32 K1/K2), exactly two K3 pair contradictions and zero K1/K2 contradictions. 128/180 joint bounds improve relative to summed independent upper bounds (including inherited minima); 143/180 tighten the shared-readout-only bound. No joint-only contradiction. One more rectangle excluded; remaining three not excluded, not feasible.

New necessary head radius for S349 fixed routing >.0714, replacing >.0713. Existing CP205/206 excluded rectangles and bounds remain valid. No evidence that raising H necessarily violates K1/K2, nor that fixed routing is impossible at arbitrary radius. Broader actual joint feasibility UNRESOLVED. Cross-role K1/K2, full-domain margins, all K3 protected regions, other weight choices not covered. Do not infer architecture incapacity.

## 5. Author Self-QA and custody

Execution source [runner](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_V01.py), [terminal exact receipt](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_V01/terminal.json) 303973 bytes, [arithmetic self-QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_JOINT_V01/arithmetic_self_qa_v01.json). Event 7270 succeeded. Readback source and terminal pin/byte count. Exact BigInt recheck 48 pair verdicts and 180 signed coefficient sums, positive weights, threshold, strictness, independent upper arithmetic, minima, verdicts and joint-only classification; four case summaries reconcile. Does not regenerate all interval enclosures independently. Three raw terminal readback segments. All evidence read-only inputs; create-only source and terminal. No new model forward, LP, candidates, updates, observer reads, architecture or actual cap change; no execution budget increase.

## 6. Scientific knowledge append-only

ACS-K16 — FAIL_SCOPED: Under fixed S349 routing and head displacement U_H<=0.0714, two additional strict source witnesses reconstructed from frozen CP202 top rows 45096 (same roles, F component) and 41698 (different first role, O component) prove actual nonlinear target/anchor-correct K3 incompatibility. Exact rational coupled direct/zonotope hidden difference intersections with common readout yield upper bounds -0.0234822468557367 and -0.06841679050663022 (decimal displays), below required strict difference >1e-6 even without L1. This excludes the whole rectangle and implies U_H>0.0714 for that fixed-routing contract. No actual cap change, no unrestricted architecture incapacity, and no mandatory K1/K2 cause established.

ACS-K17 — UNRESOLVED: On the four CP206 non-excluded rectangles, 180 deterministic positive-weight combinations of necessary pair inequalities (45 per rectangle, 40 K3-only and 140 mixed K3/K1/K2 across the four cases) retain common head mixing/bias coefficients before support and common readout coefficients per hidden unit. Joint bounds improve over summed individual upper bounds in 128/180 cases, and shared affine tightening improves over the shared-readout pair sum in 143/180. Seven combinations contradict necessary margins, all at S349 fixed routing and each containing an independently excluding K3 pair; zero joint-only contradictions and zero mixed K3/K1/K2 contradictions. Thus tighter multi-obligation necessary support is established in scope, but a conflict caused specifically by simultaneous K1/K2 retention is not proven. Three rectangles remain not excluded. Finite selected witnesses and weights do not establish joint feasibility, full-domain retention or architectural capacity.

98+2=100. Keep the same scientific operation open for the remaining joint feasibility question; do not open a new update mechanism or authorize training.
