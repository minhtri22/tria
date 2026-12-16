# TRIA — Native functional reorganization and contribution preservation
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)  
**CP220 → CP221 | 2026-12-16 | Research Author Self-QA**

## 1. Scope and nonduplication
Inherit CP220 `a9022c28310a9c7dc8cb3e973a4a8bf270ed99bd`, 126 unique IDs, exact lineage blob `84f3996acb0047f2f00c4f9cf74f7ea67319ae4d`. Six rectangle exclusions, CP216 envelope, CP217 79 coupling certificates, CP218 compensation, CP219 common direction and CP220 head budgets/dependencies are preserved. Use six pinned sources: CP216 S349, CP217, CP218, CP220 unit records, terminal and QA. New question is preservation of signed contributions during actual-functional reorganization, not deletion. No new triangle, direction search, radius expansion or candidate. Use the fixed S349 anchor routing subcase of the inherited domain, not a new cap. Analyze a symbolic uniform additive q3 preactivation offset of one existing negative-readout unit, holding its gradient/readout and all other contributions fixed. This is a diagnostic analytic restriction, not an implementation proposal, learning rule, selected offset or executed parameter state.

## 2. Exact symbolic change and old functionality
Write c_j=-a_j<0, a_j>0, anchor z_j(X), and symbolic offset τ. For the restricted family, the logit change is exactly
    Δg(X) = -a_j([z_j(X)+τ]_+ - [z_j(X)]_+).
For τ≥0, negative reference signed contributions can only improve; positive reference loss is bounded by its slack when
    τ ≤ [-z_j(R)]_+ + m_R/a_j.
Taking outward conservative lower endpoints gives a sufficient common upper on τ. To preserve every signed contribution without any decrease, all positive-reference preactivations must remain inactive (τ≤min[-z_j(R)]_+); if a positive reference is active, the sufficient bound becomes zero. All strict negative protected representative logits are nonincreasing under τ≥0. This does not require keeping their activation masks.

For τ=-d<0, the nonnegative logit gain is a_j min(d,[z_j(X)]_+). A negative reference with full-removal loss exceeding slack imposes d≤m_R/a_j. A strict protected witness with full-removal gain exceeding its negative anchor margin magnitude imposes d< -g0(B)/a_j. Conservative upper endpoints of these ratios yield necessary bounds. These use archived margins and contributions only, not ablation or forward.

## 3. Active branch — isolated escape is excluded
Ten of 18 negative-readout units are strictly active at target and all three C1 vertices. Mixed strict vertex signs require d>min_i z_j(B_i). The remaining readouts/units stay unchanged and their C1 contribution is zero.

| Unit | First escape lower | Reference necessary decrease upper | Strict protected necessary upper | Protected witness |
|---:|---:|---:|---:|---|
|1|.681714586|.000139669175|.000425087645|B43558|
|2|.599755263|.000088093991|.000268116908|B43558|
|3|.029786169|not certified|.000690870451|B44525|
|9|.523994335|.000088108543|.000268161196|B43558|
|13|.621649085|.000140896388|.000428822706|B43558|
|17|.433261551|.000125609179|.000382295594|B43558|
|19|.017974759|not certified|.001739030974|B44525|
|25|.032800614|not certified|.000998984112|B44525|
|28|.608705030|not certified|.000483081980|B43558|
|29|.111200407|not certified|.000678270325|B44525|

Five reference exclusions are from R734; all ten excluded by protected-only obligations. Units 2 and 9 active on all 144 negative reference points, so decreasing either offset strictly decreases every one of those signed contributions. CP220 deletion results are not used as if they were offset changes. The analytic bound follows from the actual ReLU change. If active-unit reorganization of this restricted type were used, some compensating change outside the family would be necessary. General changes of gradient/readout/routing/other units remain unresolved.

## 4. Inactive branch — favorable curvature without mandatory loss
Eight negative units are strictly inactive at T and the three C1 vertices. At fixed routing, actual barycentric weights (outward enclosure) of B43246/B41055/B39987 are approximately .00593820189607, .20004814424519, .79401365385874. If τ≤-z_j(T), target activation stays zero. Then favorable C1 is a_j Σ_i λ_i[z_j(B_i)+τ]_+, because all unchanged units have zero C1. For any vertex i a sufficient condition for C1>δ is
    τ > -z_j(B_i)+δ/(a_j λ_i).
Use lower endpoints of a_j,λ_i,z_j(B_i), then choose the smallest sufficient lower threshold among the three. Intersect with conservative target-inactive and reference-retention upper bounds. In the stronger certificate intersect also with positive reference contribution preservation. Exact rational endpoints stored; table is approximate, not an instruction to choose an offset.

| Unit | Sufficient interval (open lower, closed upper) for C1 and retention | All signed reference-unit contributions nondecreasing? |
|---:|---|---|
|6|(.141728133691,.282161962665]|No certificate|
|7|(.777022814635,.869966349342]|Yes throughout|
|10|(.135575148893,.154098898825]|No certificate|
|20|(.094033292501,.101933414751]|No certificate|
|24|(.011481463841,.043092059700]|Yes throughout|
|27|(.442700011697,.479678928863]|No certificate|
|30|(.145586470343,.289995894256]|No certificate|
|31|(.020385208091,.075351569597]|Yes throughout|

All eight intervals certify C1>δ, all 192 reference floors and all 312 strict protected representative margins (monotonicity), not the full input domains. C2 cannot decrease because target logit is unchanged and each negative mixture vertex logit is nonincreasing; its anchor contrast ≈.3668631064 is inherited from CP220. In units 7 and 24 the entire compatible group {2,9,31} is unchanged; in unit31 the group's reference contributions are nondecreasing individually. Units 7 and 24 are alternatives, not recommended update targets. No new parameter vector or specific offset generated. Actual cap compatibility not assessed; some sufficient intervals extend beyond prior radii. The lower thresholds are sufficient for this proof, not exact minimum feasible displacement.

## 5. Decisive remaining gap
Target margin remains exactly its anchor interval [-.31217110246871593,-.3121711019839327] in these eight families. Every positive offset of a negative-readout unit is nonincreasing in logit; none alone can raise this target. Thus formation of favorable curvature is separable from absolute acquisition, and does not universally require weakening the compatible group's learned contributions. Simultaneous absolute acquisition plus full retention is still unresolved. Any additional target-increasing contribution must close at least δ minus the anchor upper, ≈.312172101984, while satisfying the shared compensation contract. It cannot be treated as an independently available resource. Prior rectangle exclusions are unchanged; no contradiction with them.

## 6. Author Self-QA and scientific settlement
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CONTRIBUTION_PRESERVATION_V01.js), [unit inequalities](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CONTRIBUTION_PRESERVATION_V01/unit_inequalities.json), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CONTRIBUTION_PRESERVATION_V01/terminal.json), [QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CONTRIBUTION_PRESERVATION_V01/arithmetic_self_qa_v01.json). Six source pins; independently reconstruct three anchor barycentric weights, 18 unit rows, 3456 reference-unit inequalities, 3120 active-unit protected inequalities, 24 inactive curvature threshold bounds, eight retention intervals and three stronger contribution intervals. No prior support analysis replay or old rectangle re-execution. No LP/model forward/updates/candidates, radius expansion, actual cap or architecture change. S227, larger routing and full-domain retention remain unresolved.

ACS-K44 — FAIL_SCOPED: At fixed S349 anchor routing, in the diagnostic family of a single symbolic uniform preactivation offset with all other anchor contributions, gradients, readouts and output bias fixed, all ten anchor-negative units active on the CP216 protected triangle require decreasing their offset to make strict mixed activation. For each, a strict protected witness would lose its required sign before or at the first possible escape threshold. Five units {1,2,9,13,17} additionally have a near-floor reference exclusion (R734). In particular units 2 and 9 must lose positive signed contributions at all 144 negative q3 references for any strictly decreasing offset; their necessary reference-only decrease uppers are approximately .00008809399143 and .00008810854312, versus first escape lower .59975526258 and .52399433542. This excludes isolated offset-induced favorable C1 for these ten active units while retaining the finite protected roster; it does not exclude general reorganization with compensating head changes.

ACS-K45 — PASS_SCOPED: At fixed S349 anchor routing, all eight anchor-negative units inactive on the CP216 protected triangle {6,7,10,20,24,27,30,31} admit a nonempty symbolic positive-offset interval that strictly exceeds C1 curvature quota δ=1e-6, retains all 192 finite q3 reference floors and all 312 strict protected representative margins, leaves the target logit unchanged, and cannot decrease mixed-circuit C2. In three of these intervals (units 7,24,31), no signed reference-unit contribution decreases, since all positive reference activations of the affected unit remain zero and negative references benefit or stay unchanged. For units 7 and 24, the entire compatible group {2,9,31} remains unchanged. Thus mandatory loss of inherited contributions for formation of favorable C1 is disproven in this restricted analytic family without imposing mask preservation. Exact outward-rounded sufficient intervals stored; no offsets selected or parameters executed. The target remains strictly negative, so simultaneous acquisition is not established. Interval admissibility under actual caps not asserted; six exclusions and all prior scientific knowledge preserved. No new learning or update mechanism.

126+2=128. The next distinct unresolved issue is absolute target uplift compatibility with the contribution-preserving curvature certificate and near-boundary protected/reference obligations, using existing evidence and eliminating shared bias symbolically where helpful. Do not perform a new parameter search or treat the restricted family as an update rule. If the archived evidence cannot adjudicate simultaneous realization, settle that gap rather than mechanically expanding support analyses.
