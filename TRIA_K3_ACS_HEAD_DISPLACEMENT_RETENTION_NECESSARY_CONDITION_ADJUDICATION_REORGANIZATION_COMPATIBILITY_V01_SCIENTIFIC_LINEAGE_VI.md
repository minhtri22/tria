# TRIA — Necessary functional reorganization and knowledge preservation compatibility
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP216 → CP217 | 2026-12-16 | Research Author Self-QA**

## 1. Scope
CP216 `959df0e9ef56d2567b92f90fc76263a24d519819`, 118 unique IDs, lineage blob `93dc68b9da46718b7b9b4c85448e0164af47cc8d`. Preserve six rectangle exclusions, continuous necessary displacement envelope, S349 conditional escape theorem. Verify five exact SHA-256 source pins: CP208 terminal, CP210 terminal, CP216 S349 and terminal, S349 anchor. No rerun of excluded rectangles or increase of radius. Analyze only S349 and its inherited robust triangle (T0_00 inside B43246/B41055/B39987) for exact r≤1639134224309664982526/10^24. S227 finite same-mask separation is inherited, not reopened; larger-routing geometric escape branch remains unresolved. Current connector analysis, no Machine-1 scientific job.

## 2. From activation escape to favorable curvature
For every actual routed state in the inherited domain, positive barycentric weights λ_i sum to one and f(T)=Σ λ_i f(B_i). All points have q3, hence the same relation holds for every affine hidden preactivation. Set
    J_j = Σ_i λ_i ReLU(z_j(B_i)) − ReLU(Σ_i λ_i z_j(B_i)).
Convexity implies J_j≥0. It is strictly positive exactly if at least one protected vertex is strictly active and at least one strictly inactive (positive weights; zero alone does not give strict Jensen gap).
    g(T)−Σ_i λ_i g(B_i)=−Σ_j c_j J_j.
Target g(T)≥δ and all three protected g(B_i)<0 imply the necessary condition
    Σ_{c_j<0} |c_j| J_j > δ + Σ_{c_j>0} c_j J_j.
Positive-readout curvature is adverse, zero readout neutral, negative-readout curvature favorable. This refers to actual coefficients, not fixed anchor signs. Consequently at least one negative-readout unit must have mixed strict signs among protected vertices. Since all three shared anchor mask, at least one protected vertex must strictly change sign and another must retain its strict anchor sign for that unit. Target-only escape, touching zero, or common same-sign reversal of all protected vertices cannot solve the obstruction alone. This theorem is independent of head radius.

## 3. Link to K1/K2 activation organization
For each unit j, pool the 192 q3 K1/K2 reference points having the same strict anchor sign as the three protected vertices. 144 label-0 and 48 label-1 points; all anchor signed margins meet source floor. For each unit-vertex slot, seek a triangle of such references containing the vertex at anchor; verify strict containment throughout the unchanged CP216 r* using exact outward determinants:
    C(r)≥C0_lower − A r − B r².
Reuse CP216 softmax path Lipschitz; same-row raw input difference where applicable. Floating-point hull only selects candidate certificates; final arithmetic exact on grid 10^-24. Repeat restricted pool for each label, not an exhaustive proof of noncontainment.

| Protected vertex | all-reference robust slots | label-0-only robust | label-1-only robust |
|---|---:|---:|---:|
|B43246|27/32|24/32|0|
|B41055|26/32|24/32|0|
|B39987|26/32|0|0|
|Total|79/96|48/96|0|

Every selected triangle certificate remains robust at inherited r*. 23 units have coverage of all three vertices; nine do not. 18 anchor-negative readouts; nine covered for all three, nine partially or not covered. All 14 anchor-positive readouts are covered at all three. Zero uncertain reference signs, 6144 reference sign rows.

For certified containment B=Σ μ_l f(R_l), the actual affine preactivation obeys z_j(B)=Σ μ_l z_j(R_l). Thus if B strictly crosses the common anchor sign, at least one R_l strictly crosses. Stronger, for the anchor-sign residual e_j=ReLU(z)−a0 z:
    e_j(B)≤Σ μ_l e_j(R_l)≤max_l e_j(R_l).
This is an activation coupling certificate (and magnitude lower obligation on some reference residual), not a proof of functional loss.

If all 192 references preserve every anchor affine activation expression, the 79 covered slots cannot strictly reverse sign. Combine with ACS-K36: at least one favorable mixed protected-vertex unit must have a strict reversal in the following 17 slots, not an arbitrary unit. All nine units have negative readout at anchor; actual negative readout is still required.

| Unit | Uncovered slots (not certified, not feasible) |
|---|---|
|3|B43246,B41055,B39987|
|6|B43246,B39987|
|9|B39987|
|19|B41055|
|25|B41055|
|28|B41055|
|29|B43246,B41055,B39987|
|30|B43246,B39987|
|31|B43246,B41055,B39987|

Five units {3,19,25,29,31} intersect the inherited CP209 favorable-Jensen union {3,19,20,24,25,29,31}; 20 and 24 fully covered. This intersection is descriptive, not an admissible update set or proof of unique necessary units under functional-only retention. The smallest certified anchor-distance in uncovered slots is unit 19 at B41055 (.01797475917589553), followed by unit31 at B41055 (.02037458291046932); these are preactivation distances, not displacement thresholds or proof of actual escape. No new radius calculation.

## 4. Functional retention is weaker than activation retention
For reference label y and s=2y−1 define its own anchor-mask affine extension ġθ(R) (not necessarily the target mask). Exact identity
    s*gθ(R)=s*ġθ(R)+Σ_j s*c_j e_j(R)≥G_R.
For actual c_j<0, the residual has favorable sign for label 0, unfavorable for label 1. For c_j>0 the signs reverse. The affine extension changes too, so neither favorable residual nor strict activation escape determines total margin. Negative-only containment guarantees a negative reference escape if the corresponding protected slot crosses, but does not guarantee total retention. Mixed-label containment does not identify which reference crosses or force a positive-label escape. No positive-only certificate found. Uncovered slots are not proofs of free reorganization; actual activation consistency and shared head constraints still apply.

Thus under the CP216 small-routing theorem, successful reorganization must either include a favorable mixed-sign unit with an uncovered protected escape slot while preserving reference activation signs, or include reference activation changes (which might preserve function). More precisely, if no favorable strict opposite-sign protected slot lies outside the certified coverage, some reference sign must strictly reverse. Neither alternative is certified realizable. Functional-only K1/K2 retention does not require activation masks to stay fixed. No incompatibility with functional knowledge preservation proved; no actual simultaneous solution constructed. Larger routing can only evade this theorem if the specific containment no longer holds or the needed curvature is formed; r>r* alone is not sufficient. Entire K1/K2 and K3 domains, S227 and universal architecture capacity remain unresolved.

## 5. Author Self-QA
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_REORGANIZATION_COMPATIBILITY_V01.js), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_REORGANIZATION_COMPATIBILITY_V01/terminal.json), [QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_REORGANIZATION_COMPATIBILITY_V01/arithmetic_self_qa_v01.json). Separate reconstruction of 192 reference feature/sign records, 6144 sign rows, 192 anchor floor checks, 96 unit-vertex rows, 79 all-label and 48 label-0 selected triangle certificates, 381 determinant checks, all robust at exact inherited r*. No positive-only triangle certified. No claim of exhaustive optimality or nonexistence for uncertified slots. A QA preparation had a duplicate JavaScript variable name and stopped before checks; corrected QA completed; no scientific result changed. CP210 softmax enclosure inherited. No LP/model forward/updates/candidates/replays/cap/B306 changes.

ACS-K36 — PASS_SCOPED: In the inherited S349 robust protected triangle at r≤r* (exact CP216 radius), actual positive barycentric weights λ_i satisfy z_j(T)=Σ_i λ_i z_j(B_i) for every shared affine preactivation, independent of head radius. Hence g(T)−Σ_i λ_i g(B_i)=−Σ_j c_j J_j where J_j=Σ_i λ_i ReLU(z_j(B_i))−ReLU(Σ_i λ_i z_j(B_i))≥0. J_j>0 iff the protected vertices have both strictly positive and strictly negative preactivations. Acquisition with all three protected logits strictly negative requires Σ_{c_j<0}|c_j|J_j>δ+Σ_{c_j>0}c_j J_j. A favorable negative actual readout and mixed protected-vertex signs are necessary; merely changing target activation, touching zero, or making all protected vertices switch to the same new sign is not sufficient. This strengthens CP216 from unspecified endpoint escape to signed curvature and protected-vertex reorganization. No bound on head radius or assumption of preserved readout sign; no sufficiency or claim outside the inherited triangle.

ACS-K37 — PASS_SCOPED: On 192 CP208 q3 K1/K2 reference points (144 negative,48 positive) and the three S349 CP216 protected vertices, exact sign and robust same-sign reference-hull certificates establish 79/96 unit-vertex containments throughout the unchanged r≤r* domain, including all three vertices for 23/32 hidden units. Any strict opposite-sign escape at such a vertex forces a strict opposite-sign escape at at least one same-anchor-sign reference of that unit, by affine preactivation and convexity. If all reference activation signs are preserved, a favorable Jensen contribution in ACS-K36 must involve an uncovered vertex-unit slot among 17 slots of units {3,6,9,19,25,28,29,30,31}, all negative-readout at anchor (actual readout must still be negative). Of these nine units, five belong to the CP209 favorable Jensen union {3,19,25,29,31}. 48/96 slots have negative-label-only robust containment, none positive-label-only certified. Reference activation escape is not equivalent to functional margin loss: signed residual s*c*e can help or hurt retention depending on label and actual readout, while the affine extension also changes. No certificate of actual compatibility or incompatibility under functional-only retention, no proof that uncovered slots allow escape, no global or full-domain result. S227 and larger routing geometry unresolved.

118+2=120. Preserve the current operation; the unresolved distinction is functional retention versus mask retention. Next question, if continued: derive signed functional compensation conditions at the reference witnesses coupled to favorable protected escape, rather than enforce artificial mask preservation or expand radii.
