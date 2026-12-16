# TRIA — Necessary Displacement Envelope and Activation-Region Escape
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP215 → CP216 | 2026-12-16 | Research Author Self-QA**

## 1. Inheritance and exact envelope
CP215 `33037ef5350dc36c71fc6cd5ab167105ebe6b7df`; 116 unique scientific IDs, lineage blob `016ac9dc9fee321cfb0e9e370785d3b8a8182d2f`. Verify eight SHA-256 pins: CP206/207/208/210/214/215 terminal evidence and two anchors. Directly recover six strict inequalities from their sealed source certificates; no rectangle execution or replay.

| Seed | Routing radius r | Head radius h | Certificate |
|---|---:|---:|---|
|227|0|.0507|CP206|
|227|45035994025661/4503599627370496|.0243|CP215|
|227|.0199|.0201|CP214|
|349|0|.0714|CP207|
|349|720575939834989/72057594037927936|.0380|CP206|
|349|.03|.03|CP215|

For a seed s define E_s(r)=max{h_i:r≤r_i} for nonnegative r, only where that set is nonempty. Any feasible displacement with measured radii r,h must avoid each closed rectangle, hence h>E_s(r) on its defined domain. Equivalently for each certificate (r>r_i) OR (h>h_i). Above last routing radius there is no staircase lower bound from these certificates. The union is downward closed; not a continuous interpolated frontier or sufficiency outside it. All previous exclusions preserved.

## 2. Continuous necessary condition
Let f contain two routed scalar features at q3; c_j=V1_j−V0_j. For each decisive target/protected pair use their common anchor activation set A0. Define the affine extension of that anchor mask, even when a new parameter state escapes it. Then g(A)−g(B)=v·d+Σ_j c_j(e_j(A)−e_j(B)), with d=f(A)−f(B), v_i=Σ_{j in A0} c_j M_ji, and e_j(x)=ReLU(z_j(x))−a0_j z_j(x)≥0. It vanishes while the anchor affine expression remains valid (including zero), and equals |z_j| after strict sign reversal. Common output, hidden bias and q3 terms cancel in the affine part.

Along a softmax row path, dot p' = p*(ΔR−E_p ΔR). With |ΔR_i|≤r, E|ΔR−EΔR|≤r by Cauchy-Schwarz and variance bound. Thus total variation ≤r/2 and projection shift ≤r range(x)/2. For shared same-slot row, use range(x_A−x_B)/2, otherwise sum the two ranges/2; call these L_i. Therefore |Δd_i|≤r L_i.

Because |Δc_j|≤2h, |ΔM_ji|≤h, |Δv_i|≤h α_i+β h², where α_i=Σ_A0(|c0_j|+2|M0_ji|), β=2|A0|. Define
    F_aff(r,h)=Σ_i [|v0_i| r L_i +(h α_i+β h²)(|d0_i|+r L_i)].
This bounds the change in the common anchor-mask affine extension, not necessarily attained.

For each endpoint x and unit j let m_jx be a certified positive lower bound on |z0| and Lx=range(x)/2. Bound |Δz_j(x)| by
    E_jx=h (|f0_0|+|f0_1|+2)+r Lx (|M0_j0|+|M0_j1|)+2rh Lx.
Then e_j(x)≤[E_jx−m_jx]_+. A shared readout c_j can only exploit one sign of the residual difference:
    S_escape(r,h)=Σ_j max((c0_j+2h)_+ [E_jA−m_jA]_+, (−c0_j+2h)_+ [E_jB−m_jB]_+).
Use certified upper endpoints for coefficients and lower endpoints for m. Necessity:
    F_aff(r,h)+S_escape(r,h)>D_AB,
where D_AB=δ−upper(g0(A)−g0(B)). If the upper is ≤D_AB, acquisition plus strict preservation is impossible. If F_aff≤D_AB but the joint upper is larger, at least one endpoint must strictly cross its anchor preactivation sign for success. No crossing if all E_jx≤m_jx. These are analytic outer conditions, not tight attainable maxima, not an exact frontier.

For r=0 and no switching, solve scalar monotone polynomial upper a h+b h²>D_AB using outward rational grid. Certified lower brackets (approximations shown):
| Pair | D_AB | a | b | h necessary > | first possible escape lower |
|---|---:|---:|---:|---:|---:|
|227 T0_00/B41850|.09760327885|2.0175493133|1.6971227864|.04655407193|.02325098793|
|227 T0_00/B39044|.09713240615|2.0799440056|1.7476823298|.04499815360|.02325098793|
|349 T0_00/B41683|.27526975220|2.4590165413|1.6496857264|.10460254856|.01332456922|
|349 T0_00/B39987|.31045506268|2.5101525509|1.6816930525|.11484365845|.01332456922|

The exact grid brackets are in per-seed evidence. First possible escape lower is only a necessary lower for a strict sign change in the selected pair at fixed routing, not a guarantee of attainable escape. Do not compare rounded display values as exact certificates. Roots are of the outer support, not actual minimum feasible displacement. No test at new radius rectangles.

## 3. Stronger geometry-based escape condition
Use actual anchor probability enclosures, not nominal approximate hull coordinates. New analytic sign census of 295/312 inherited strict protected representative points and T0_00 per seed. 609 point records, 19,488 exact outward preactivation sign rows, all signs certified. No output logits evaluated; inherit sealed anchor margins. S227 97/295 and S349 72/312 share the entire target anchor mask. Floating-point hull used only to select witnesses; all final certificates exact interval arithmetic.

S349 triangle (CCW) B43246, B41055, B39987: all three strict protected and same mask as T0_00. For edge a→b with u=f(b)−f(a), v=f(T)−f(a), orientation C=det(u,v). Bound component displacement by r Lu,r Lv as above. Hence C(r)≥C0_lower−r A−r² B, A=|u0|Lv1+|v1|Lu0+|u1|Lv0+|v0|Lu1, B=Lu0 Lv1+Lu1 Lv0. Exact three edge coefficients and strict certified lowers stored. At r*=1639134224309664982526/10^24 (≈.00163913422431), lower bounds .03361641490646, 1e−24, .00826452595603; all positive. For readable conservative bound use r≤.001639. Thus target remains strictly inside triangle, for every routing state in radius. If all four points keep the anchor affine expressions, g(T) is a convex combination of the three protected logits, strictly negative, contradiction with δ. This holds for any head displacement h (not just prior boxes). Success implies r>r* OR at least one of the four points/32 units crosses its strict anchor sign. Boundary zero alone does not escape the original affine formula. Necessary only; a sign crossing need not be favorable or sufficient. No claim that this r* is the maximum possible geometric certificate.

S227: direction n≈(.02241614819895482,.10397580045082683) certifies n·f(T0_00)>max over all 97 same-mask strict protected points n·f(B), gap ≥.000713182921664211 (unnormalized). Thus no fixed-routing convex hull obstruction from this finite same-mask subset. An unconstrained affine separator exists in feature space; does not construct a shared B306 head preserving all masks, other protected points, target points, K1/K2 or parameter caps. Switching necessity for S227 beyond conditional analytic inequality unresolved. S349 global switching necessity with unrestricted routing also unresolved.

## 4. Author Self-QA and settlement
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_NECESSARY_ENVELOPE_V01.js), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_NECESSARY_ENVELOPE_V01/terminal.json), [227](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_NECESSARY_ENVELOPE_V01/227.json), [349](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_NECESSARY_ENVELOPE_V01/349.json), [QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_NECESSARY_ENVELOPE_V01/arithmetic_self_qa_v01.json). Separate reconstruction of 609 point records/19,488 sign rows, 256 hinge coefficients, four affine polynomial brackets, 97 separation supports and three robust triangle edges. Exact source hashes verified; inherited CP210 softmax enclosure not regenerated. No exhaustive optimal triangle or radius claim. No LP, forward, updates, parameter candidates, actual cap changes, architecture changes, prior scientific replays. Current connector analysis environment; no Machine-1 scientific job.

ACS-K34 — PASS_SCOPED: Consolidate the six adjacent CP206 rectangle exclusion certificates from CP206/207/214/215 without rerun. Their coordinatewise downward union gives a seed-specific staircase necessary radius envelope, not an exact feasibility frontier. Derive a continuous anchor-relative necessary inequality for four decisive common-anchor-mask pairs: F_aff(r,h)+S_escape(r,h)>delta−(g0(A)−g0(B)), conservatively using the lower deficit. F_aff is a polynomial upper in nonnegative r,h from softmax TV path Lipschitz, common effective affine head and its coefficient displacement bound; S_escape is a nonnegative piecewise-polynomial hinge upper for activation-region crossings. At r=0 the no-switch branch requires head radius greater than certified lower grid thresholds approximately .04655407/.04499815 (S227 B41850/B39044) and .10460255/.11484366 (S349 B41683/B39987), respectively. These bounds are conditional on preserving anchor activation signs and are not claims of exact or sufficient radii. The full hinge inequality permits switching, but an upper bound is not realized capacity. No actual cap changes.

ACS-K35 — PASS_SCOPED: Exact anchor preactivation sign classification on CP208's complete finite strict-protected representative rosters, with target T0_00 per seed, yields 97/295 (S227) and 72/312 (S349) protected points sharing the target's entire anchor mask. For S349, protected triangle B43246/B41055/B39987 strictly contains T0_00 in actual routed 2D feature space at the anchor and throughout routing radius r≤1639134224309664982526/10^24 by three positive determinant lower bounds with analytic linear+quadratic routing perturbation control. If all four points retain their anchor activation affine expressions, logits obey the same affine head and target cannot be positive while all triangle vertices remain negative, regardless of head displacement. Thus at least one hidden preactivation among those four points must strictly cross its anchor sign, or routing must exceed the certified radius. This is a necessary activation-region escape condition, not sufficiency. For S227 a verified linear functional separates target from all 97 same-mask protected points at fixed routing (positive gap .000713182921664211 in the stored unnormalized direction). No corresponding convex-hull obstruction for that finite same-mask subset; no proof of no-switch B306 feasibility or absence of other switching necessities. Global architecture capacity and full-domain retention unresolved.

116+2=118. Six excluded rectangles settled. Necessary envelope and a genuine conditional escape theorem established. Remaining distinct question: whether preserving the learned native functional domains permits the required activation escape (or routing-induced geometric escape) at all, not another arbitrary rectangle increment. Actual caps and B306 frozen.
