# TRIA — Functional compensation under knowledge reorganization
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP217 → CP218 | 2026-12-16 | Research Author Self-QA**

## 1. Scope
CP217 `a7e9f79eef10e862fd41d831b5bc39eeae4b269a`, 120 unique scientific IDs, lineage blob `778c04725dccf007f36c7202a7a5899526cef58e`. Preserve six exclusions, CP216 envelope/escape theorem, CP217 signed curvature theorem and 79/96 coupling slots. Focus on S349 unchanged exact radius r≤1639134224309664982526/10^24; S227 and larger routing inherited unresolved. Source algebra on CP217 and CP216 S349 records plus CP208 source witnesses and CP216 terminal (four SHA-256 pins). No new model execution, no anchor sign census or old rectangle replay. No mask-retention assumption.

## 2. Exact signed functional compensation
For each reference R, s=2y−1, G_R exact required floor, m_R=s*g0(R)−G_R. Its own anchor mask defines affine extension aθ(R); a0(R)=g0(R). Let
    aθ(R)−g0(R)=Δd+H_R,
    N_R=Σ_{c_j<0}|c_j|e_j(R), P_R=Σ_{c_j>0}c_j e_j(R).
H_R includes nonbias affine changes from mixing, readout and routing. e_j=ReLU(z_j)−a_j^0 z_j≥0. Actual logit gθ=g0+Δd+H_R+P_R−N_R, hence retention is equivalent to
    label 1: Δd ≥ N_R−P_R−H_R−m_R,
    label 0: Δd ≤ m_R−H_R−P_R+N_R.
Define L=max over positive references of first right side, U=min over negative references of second right side. L≤U is necessary and sufficient for existence of a common unrestricted output bias satisfying the finite reference roster conditional on a fixed actual nonbias configuration. With an existing bias cap intersect the interval with it. To add K3 target/strict-protected obligations, intersect with their required lower and strict upper bias bounds as well. This is an exact conditional algebraic test, not independent freedom to choose H_R,N_R,P_R; they share one head and actual routing. Equivalently every positive/negative pair must have its lower ≤ upper; no pair grid execution required.

Anchor evidence (no nonbias change, no residual) yields minimum slack intervals:
| Label | Count | Minimum slack lower | Witness | Maximum slack upper |
|---|---:|---:|---|---:|
|0|144|.0003184358097684059|R734|20.677857580704174|
|1|48|7.926304067779245|R617|9.186818194607559|

Reference-only common shift at unchanged nonbias anchor has exact endpoints enclosed by [-7.926304068422194,-7.926304067779245] and [.0003184358097684059,.00031843645271674537]. A conservative sufficient shift interval uses the inner endpoints. No actual cap or parameter change; this is not an acquired state. All 13 anchor mask groups on this finite roster are label-pure, but no assertion about new masks or full domains. Large positive slack does not guarantee future compensation; the near-floor negative reference constrains a common upward bias when other terms remain unchanged.

## 3. Escape-credit and compensation coupling
For any CP217 same-sign containment B=Σ_R μ_R f(R), convexity of the corresponding anchor-sign residual gives e_j(B)≤Σ μ_R e_j(R). If the actual readout c_j<0, define K_jB=|c_j|e_j(B). Split by reference labels:
    K_jB ≤ Σ_neg μ_R N_R + Σ_pos μ_R N_R.
For positive references, functional retention implies N_R≤m_R+Δd+H_R+P_R. Therefore
    K_jB ≤ Σ_neg μ_R N_R + Σ_pos μ_R(m_R+Δd+H_R+P_R).
Equivalently weighted positive-reference compensation Σ_pos μ_R(Δd+H_R+P_R) must be at least K_jB−Σ_neg μ_R N_R−Σ_pos μ_R m_R (and at least −Σ_pos μ_R m_R from nonnegative positive-reference burden). This is a lower obligation on a signed aggregate, not an unconditional positive requirement. Negative-reference escape residual N_R helps its signed margin; positive-reference N_R hurts relative to its own affine extension. The other residual P_R has opposite effect. Negative retention also bounds P_R≤m_R−Δd−H_R+N_R. No upper bound on negative credit N_R follows from negative functional retention alone; no independent arbitrary choice of credits implied either. All terms must come from the same native parameters. Covered slots may escape, and negative-only triangle alternatives do not force positive-reference escape. If a slot has multiple certificates they are simultaneous constraints; do not sum them as independent resources.

For all 127 inherited triangles (79 all-reference and 48 negative-only alternatives), enclose actual barycentric weights using positive edge determinants. At inherited r*, edge interval is [C0_lower−Ar−Br²,C0_upper+Ar+Br²]. For weight of vertex i use opposite-edge orientation over sum of all three, bounded with shared numerator in denominator. No new containment search for these certificates. 77/79 chosen all-reference triangles are mixed label, two all-negative. 35/77 mixed slots have anchor-negative readout; actual readout is not constrained to anchor sign. For examples conditional on actual negative readout:
| Unit / B | Positive reference | Positive weight interval (approx) | Weighted anchor slack interval (approx) |
|---|---|---|---|
|24/B43246|R639|.02136869–.02687242|.19511700–.24537145|
|19/B43246|R703|.26611247–.26966526|2.42986633–2.46230675|
|19/B39987|R635|.52431183–.53519146|4.81435067–4.91424988|

These are slack enclosures, not ceilings on actual escape or compensation, and not proof any selected unit can escape. A mixed triangle alone does not imply a positive reference must escape (negative vertices could carry it). Thus CP217 activation coupling is retained without converting it into artificial mask preservation.

## 4. Additional mixed old/new functional curvature quota
Select one certificate from the anchor convex hull of the 312 inherited strict protected points plus 144 negative q3 references. The choice uses floating-point hull selection only, then exact determinant verification. There were 63 robust candidate triangles in this restricted hull-vertex selection with two negative references and one protected point containing T0_00. Choose the largest certified lower reference-mass quota among those found, not a global optimum. New triangle R734→B42284→R622:
| Edge | Lower orientation at inherited r* |
|---|---:|
|R734→B42284|.009998010400266728|
|B42284→R622|.015203666437806327|
|R622→R734|.07887762793089684|

Positive barycentric intervals (approximate display):
| Vertex | Weight lower | Weight upper | Functional requirement |
|---|---:|---:|---|
|R734|.1313281568|.1588643981|g≤−G|
|B42284|.7124875405|.7723891034|g<0|
|R622|.0890256643|.1378591075|g≤−G|

Joint old-reference mass [ .22761089660273762, .2875124594863672 ] uses normalization as well as separate intervals. All q3, so common actual affine preactivations respect the barycentric identity regardless of anchor masks. With J_j for this new triangle,
    N_J−P_J = −Σ_j c_j J_j = g(T)−Σ_i λ_i g(vertex_i).
T≥δ, R734/R622≤−G and B42284<0 imply
    N_J−P_J > δ + Σ_old λ_i G_i
               ≥ 11379268743931943663124/10^24.
This is strictly stronger than δ on this circuit, independent of head radius and output bias. It explicitly couples old functional retention floors to necessary new curvature. Do not substitute this quota into the different CP217 protected-only circuit, sum the quotas as disjoint resources, or conclude an actual configuration exists. No new radius; the same CP216 r* is used throughout.

## 5. Self-QA and settlement
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_FUNCTIONAL_COMPENSATION_V01.js), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_FUNCTIONAL_COMPENSATION_V01/terminal.json), [QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_FUNCTIONAL_COMPENSATION_V01/arithmetic_self_qa_v01.json). Exact source identity readback. Separate arithmetic QA reconstructs 192 reference slacks from CP208 and CP217, 127 inherited triangle weight sets plus the new triangle, 384 weight intervals and 384 orientation interval checks (381 inherited plus 3 newly derived determinants), 13 mask groups and bias endpoints. No re-analysis of prior sign census or old geometry; no claim of exhaustive triangle optimality. First preparation stopped on a mistyped CP217 SHA-256 literal before analysis; exact pin verified and corrected. No scientific lineage for technical error.

ACS-K38 — PASS_SCOPED: For S349 within the unchanged CP216 routing domain, split each reference logit into its own anchor-mask affine extension and actual signed escape residuals N_R=Σ_{c_j<0}|c_j|e_j(R), P_R=Σ_{c_j>0}c_j e_j(R). With m_R=s_R g0(R)−G_R≥0 and Δaffine=Δd+H_R, functional retention is exactly equivalent to common bias inequalities Δd≥N_R−P_R−H_R−m_R on label 1, and Δd≤m_R−H_R−P_R+N_R on label 0. Their max-lower/min-upper intersection is necessary and sufficient for reference-only retention conditional on a fixed actual nonbias configuration and unrestricted output bias; actual cap and target/protected obligations must additionally hold. Anchor nonbias unchanged gives reference-only bias interval with endpoints near −7.9263040678 (R617) and +.00031843581 (R734); these are source-dependent slack bounds, not new caps. For every CP217 same-sign containment slot with actual c_j<0, |c_j|e_j(B)≤Σ_neg μ N_R+Σ_pos μ(m_R+Δd+H_R+P_R), hence weighted positive-reference adverse burden exceeding slack plus available negative-reference credit requires shared functional compensation. 127 inherited triangles quantified (79 all-reference, 48 negative-only alternatives), 77/79 all-reference certificates mixed label, including 35 slots with negative anchor readout; actual readout signs may change. No positive-reference escape or compensation is forced unconditionally merely by mixed containment. No mask preservation imposed; no actual joint compensation feasibility established.

ACS-K39 — PASS_SCOPED: Within the same exact CP216 radius, T0_00 lies strictly inside the mixed old/new negative triangle R734/B42284/R622, with all three robust orientation lower bounds positive. R734 and R622 are K1/K2 label-0 references required to satisfy g≤−G, G≈.0499900001; B42284 is a strict K3 protected witness. Actual barycentric reference mass is enclosed by [.22761089660273762,.2875124594863672] (approximate display, exact outward endpoints stored). Convexity yields N_J−P_J=g(T)−Σ_i λ_i g(B_i)>δ+Σ_old λ_i G_i≥.011379268743931945 (exact grid lower 11379268743931943663124/10^24), independently of head radius, output bias and anchor masks. Thus retaining old functional margins imposes a positive quantitative signed-curvature quota on this additional circuit, not just a strict >δ sign requirement. This circuit differs from the CP217 same-anchor-mask protected triangle and its curvature terms must not be equated or summed as one quota. Neither compensation feasibility nor architecture insufficiency follows; global acquisition, full-domain retention, S227 and larger-routing escape unresolved.

120+2=122. Functional compensation possibility remains unresolved. Next scientifically distinct obligation is shared curvature-budget compatibility of the protected-only and mixed old/new negative circuits with actual common head and reference compensation bounds; avoid more triangle searches, arbitrary radius increments, or assuming independent residual variables realizable. No LP/model forward/updates/candidates/replays/actual cap or B306 changes.
