# TRIA — Shared hidden-unit capacity adjudication

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP208 → CP209 | 2026-12-16 | Research Author Self-QA**

## 1. Baseline and external execution

Exact CP208 branch `9875a1bcb7481983980b8109b9e5b1f1cfd4146b`, 102 unique IDs, prior lineage blob `6ac13ab3d64acb130979ed3dcf204a6a7ca789fb`. User executed provided external PowerShell on the existing Machine-1 task worktree; supplied console exit 0 and empty stderr. Read back exact runner and terminal from task; source and terminal SHA-256 and byte sizes match the supplied receipt. No new Remote-MCP scientific job and no replay. Previous in-chat submit was blocked and did not produce a scientific result; external execution is the sole successful scientific run. Runner V02 is standalone, checks the exact task root and six source pins, creates outputs only once; no donor execution. Inherits 9/9 CP208 distinct circuits (5 S227, 4 S349), 3 remaining rectangles, 96 hidden unit-case rows, 448 circuit-unit rows. Inherited CP208's 576 pair and 14 circuit evaluations are not replayed.

## 2. Decomposition and sound outer-mask constraints

For each central positive target A and protected-negative mixture B with weights w_i, define zbar=Σ w_i z_i, D=z_A-zbar, T=ReLU(z_A)-ReLU(zbar), J=Σ w_i ReLU(z_i)-ReLU(zbar). Then H=T-J, J≥0, min(0,D_lo)≤T≤max(0,D_hi). With common readout c_j, favorable nonlinear component -c_j J can have positive upper only if c_j can be negative and J upper positive. For a given activation mask, J=min(weighted positive part, weighted negative part). Exact rational intervals enclose both parts. Aggregate signed raw inputs by actual shared routing row, then bound softmax displacement with inherited dominant mass refinement; common M,b retained within each affine combination. Stable protected-mixture active/inactive sign implies J=0, not necessarily zero full circuit contribution (routing residual can remain). Forced-mixed vs possible-mixed are interval sign properties.

Enumerate per-unit possible shared activation masks over the inherited witness set. A strictly positive certified z_a-z_b rules out inactive a with active b. Remove only masks with proven order violation or empty sound interval intersection; retained masks are outer possibilities, not realizable candidates. For each mask, sum circuit affine coefficients before enclosure, use common readout, and intersect with route + favorable nonlinear upper. Sum per-unit maxima for the group of all circuits within each seed/case, take minimum with the sum of inherited CP208 individual upper bounds. Required sum strictly > n*delta, delta=1e-6. The two seed anchors are separate, no cross-seed shared parameters. No LP or model execution.

## 3. Unit capacity localization

| Case | Circuit-unit rows | Stable active | Stable inactive | Forced mixed | Possible mixed | Favorable nonlinear upper > 0 |
|---|---:|---:|---:|---:|---:|---:|
|227 CP204|160|65|78|9|8|17|
|227 original|160|65|78|9|8|17|
|349 CP204|128|69|32|0|27|27|
|Total|448|199|188|18|43|61|

Both S227 cases: possible favorable Jensen units union {11,13,16,29}; common all five {13,16,29}; unit 11 only two circuits. The upper capacity is concentrated in 13,29,16. S349: union {3,19,20,24,25,29,31}, common all four {3,19,20,24,25,31}; unit 29 only three circuits. Unit 3 and 25 lead favorable nonlinear upper. Positive lower J bounds occur in seven S227 CP204 rows (T0_08 unit13, T0_10 and T1_00 units13,16,29), six S227 original rows (T0_10 and T1_00 units13,16,29), no S349 rows. Not a proof of positive net circuit logit or retention. Indexing zero-based.

## 4. Shared-mask capacity and necessary conditions

| Case | Masks examined | Order pruned | Interval pruned | Retained | Mask-tightening units | Readout-only tightening units | Joint-tightening units |
|---|---:|---:|---:|---:|---:|---:|---:|
|227 CP204|126|76|0|50|0|0|14|
|227 original|606|553|0|53|0|0|13|
|349 CP204|2669|2551|0|118|3|0|23|
|Total|3401|3180|0|221|3|0|50|

Counts sum masks over units, not a global count of network states. S349 units 19,24,31 reduce shared-mask group upper relative to individually maximized contributions. No readout-only further tightening. Strict upper tightening is evidence of relaxation coupling, not an actual proof that the functions conflict. All groups have 1 all-circuit group per case; no additional overlap subgroup.

| Case | Independent upper (CP209) | Inherited CP208 sum | Shared joint upper | Required strict > | Route upper | Favorable nonlinear upper |
|---|---:|---:|---:|---:|---:|---:|
|227 CP204|2.091131949009083|2.091397662523793|2.06052472974048|.000005|2.682397773055272|1.1037257597502486|
|227 original|1.6637428344950747|1.662197017601545|1.648585710358871|.000005|1.3221118999589692|1.1764701336402015|
|349 CP204|3.1778496863078005|3.252214639743019|3.173349118199722|.000004|17.20257297533162|.2925596754912386|

All three group bounds tighten versus inherited independent sums. Zero new contradictions; all three rectangles UNRESOLVED. In S349, the routing residual upper is much looser than the favorable nonlinear upper; it is a bound artifact/limitation, not proof that actual routing supplies the needed margin. Cannot determine if 32 units suffice or if B306 architecture is limiting. No new full K1/K2 retention test. Scope is nine finite q3 K3 circuits, shared head per unit with routing enclosure, not joint routing realization across all 32 units.

## 5. Author Self-QA and evidence

External console receipt: EXIT_CODE=0, no stderr, scientific terminal pending settlement. Read all 548080 bytes from Machine-1 in five contiguous chunks with matching remote SHA; read exact 18503-byte runner. Source review: positive weights, sound interval intersections, mask pruning only by necessary constraints; separate exact rational stored-evidence arithmetic recheck of 9 weight sets, 96 unit rows, 448 circuit-unit rows, 3 group sums/verdicts, stable J=0, J/D interval ordering, route/nonlinear arithmetic, readout/group bounds, all mask accounting and classification aggregates. QA decimal display uses runner summary rather than lossy separate large-BigInt float conversion; exact values preserved. Does not regenerate all interval enclosures or enumerate masks independently. No independent acceptance operation. No LP, model forward, observer, candidates, updates, cap/architecture change. No replay of previous checks.

Runner [source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HIDDEN_V02.py), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HIDDEN_V02/terminal.json), [arithmetic Self-QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_HIDDEN_V02/arithmetic_self_qa_v01.json).

## 6. Scientific knowledge

ACS-K20 — PASS_SCOPED: For nine inherited CP208 q3 K3 barycentric circuits at the three remaining rectangles, exact rational activation-mask outer enclosures and Jensen decomposition localize possible favorable nonlinear contribution to four distinct hidden units (zero-based indices 11,13,16,29) in each S227 rectangle and seven (3,19,20,24,25,29,31) in S349 CP204. Common potentially helpful units across all circuits within each seed/case are respectively 3/32 (13,16,29) and 6/32 (3,19,20,24,25,31). Of 448 circuit-unit rows, 387 have stable protected-mixture ReLU sign with J=0, 18 forced-mixed, 43 possible-mixed; 61 have positive favorable nonlinear upper capacity. Positive Jensen lower bounds are certified on seven S227 CP204 and six S227 original circuit-unit rows, zero S349 rows. Shared preactivation sign-order constraints eliminate 3180/3401 per-unit masks, leaving 221 outer possibilities, not feasible parameter witnesses. Three S349 units (19,24,31) show strict shared-mask upper tightening; zero shared-readout-only tightening units. These are scoped displacement-dependent capacity and coupling bounds, not observed new functions or architecture limits.

ACS-K21 — UNRESOLVED: Exact shared-mask/head affine support over all inherited circuits within each seed/case tightens the summed per-circuit upper at 50/96 unit-case rows (14,13,23), and improves all three inherited CP208 independent group upper bounds. Final group necessary upper values are 2.06052472974048 (S227 CP204), 1.648585710358871 (S227 original), and 3.173349118199722 (S349 CP204), versus strict required sums 5e-6,5e-6,4e-6. No group contradiction or additional rectangle exclusion. Favorable Jensen-only group upper is .2925596754912386 for S349 versus 1.1037257597502486 and 1.1764701336402015 for S227; the routing residual upper there is particularly loose (17.20257297533162). These are non-attainability-agnostic upper enclosures, not actual capacity or a proven shortage of units. Full K1/K2 preservation, joint routing across units and feasibility of retained masks remain unresolved. No LP/model forward/updates, prior experiment replay, new mechanism, architecture or cap changes.

102+2=104. Continue the same operation only. Prioritize tighter jointly shared routing residual support across hidden units, and explicit retention constraints where needed, rather than expanding weight combinations mechanically. No architecture or update mechanism change.
