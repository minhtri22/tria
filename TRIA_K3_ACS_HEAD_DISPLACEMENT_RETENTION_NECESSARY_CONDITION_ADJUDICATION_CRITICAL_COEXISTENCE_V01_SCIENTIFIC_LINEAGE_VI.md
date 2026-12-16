# TRIA — Critical hidden functional coexistence

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)  
**CP211 → CP212 | 2026-12-16 | Research Author Self-QA**

## 1. Scope and inheritance

Exact baseline CP211 `0c14e55b8e44e655b2737bf409d274bca9f9fdf6`, 108 unique scientific IDs, lineage blob `9b1a19947586562c905c18cc836780be47841182`. Verify exact SHA-256 of CP208, CP209, CP210, CP211 terminals and S227 306-parameter anchor. Current connector analysis environment; no Machine-1 scientific job or external PowerShell. Scope is only S227 CP204 and original rectangles. Inherit 23/23 CP211 necessity certificate rows, their 12 distinct references, four critical units C={11,13,16,29}, five barycentric circuits, CP209 Jensen and full circuit bounds, CP210 routing rates. S349 is unchanged. No replay of 1152 head analyses, earlier hidden, circuit, pair or routing runs.

## 2. Distinguish critical necessity from binding retention

For each reference with label y, s=2y−1, write signed margin s*g=A_C+A_complement. CP211 encloses each term in [L_C,U_C] and [L_O,U_O]. Its positive necessity certificate is A_C≥G−U_O>0. This does not prove that the obligation restricts the rectangle. Use inherited lower endpoints directly:

    A_C ≥ L_C;
    s*g ≥ L_C+L_O.

Compute allocation slack L_C−(G_down−U_O) and full retention slack L_C+L_O−G_up. The upward-rounded exact source floor G_up is essential for sufficient certification; all computations outward on 10^-24 integer grid.

| Case | Inherited positive necessity rows | Allocation automatic | Full retention uniform | Min allocation slack | Min full retention slack |
|---|---:|---:|---:|---:|---:|
| CP204 | 12 | 12 | 12 | 3.8829537590881906 | .41568684351979085 |
| original | 11 | 11 | 11 | 4.067926135929621 | .07975878621759343 |

The union of 12 distinct references (R590,R606,R622,R637,R653,R669,R683,R699,R715,R727,R743,R759) has full retention certified throughout both rectangles. R743 also passes in original although CP211 did not certify positive critical-group necessity there. These point-specific inequalities hold for *every* actual parameter configuration in the rectangles; selected retention constraints therefore do not restrict the configurations further. Group necessity remains valid, but it is not a capacity tradeoff certificate.

Apply the same endpoint algebra, without regenerating CP211 enclosures, to its complete q3 reference roster:

| Case | Robust reference margin | Unresolved | Identities |
|---|---:|---:|---|
| CP204 | 190/192 | 2 | R589,R701 |
| original | 188/192 | 4 | R589,R615,R701,R749 |

All unresolved points have label 0. Negative lower-bound slack is not evidence of actual failure. CP204 R589/R701 lower slacks approximately −.00040439796245/−.00782758550149; original R589/R615/R701/R749 approximately −.23457721175278/−.01462137086970/−.24299865204638/−.19415364858876. No claim about the remaining full K1/K2 domain.

## 3. Common activation configuration and Jensen coexistence

New analysis only for the 12 reference identities and four critical hidden units in both rectangles (96 unit-reference-case rows). Use anchor mixing/bias/readout parameter boxes, exact source raw inputs and nominal features, CP210 dominant-mass routing rates plus nominal softmax error. All four readouts have strictly negative upper endpoints. Each reference has identical sign-certified activation pattern throughout both rectangles:

| Unit | Reference activation |
|---|---|
| 11 | strictly inactive |
| 13 | strictly active |
| 16 | strictly active |
| 29 | strictly active |

72 strict-active and 24 strict-inactive rows; zero unfixed. These are analytical preactivation enclosures, not execution of a model or a candidate.

For each K3 circuit, sum -c_j J_jk over critical units using inherited CP209 readout and Jensen intervals. The 28 other units have Jensen gap exactly zero for these five circuits throughout both rectangles. Favorable Jensen intervals:

| Center | CP204 lower | CP204 upper | original lower | original upper |
|---|---:|---:|---:|---:|
| T0_00 | 0 | .16100198702606489 | 0 | .1784826798230974 |
| T0_02 | 0 | .15861687687306422 | 0 | .17399163858167047 |
| T0_08 | .006657249841027578 | .21026871122255644 | 0 | .2286598608824896 |
| T0_10 | .11746937928589908 | .24481055372771454 | .10790506221107303 | .2568874726348961 |
| T1_00 | .21327754635779414 | .32902763090084847 | .20472165657577268 | .33844848171804787 |

All bounds within a rectangle are simultaneous universal statements. At the inherited anchor, CP209 certifies forced-mixed protected-mixture sign for units 13,16,29 on all five circuits. With positive barycentric weights and negative readouts, Jensen gap and favorable contribution are strictly positive there. This proves coexistence of positive favorable Jensen and the 12 retained reference margins under one actual common anchor configuration. It does not claim sufficiency of the contribution to meet target margins.

## 4. Contrast versus actual acquisition

For each circuit use only CP208 sealed anchor logit intervals, exact positive weights, and protected strict-negative intervals to derive anchor contrast g(A)−Σw_i g(B_i). No forward replay.

| Center | Anchor target interval (approx) | Contrast lower (approx) | Contrast > delta | Target ≥ delta |
|---|---:|---:|---|---|
| T0_00 | −.098307665 | .07165740049 | PASS | FAIL |
| T0_02 | −.052599493 | .07512987135 | PASS | FAIL |
| T0_08 | −.021731828 | .10447514310 | PASS | FAIL |
| T0_10 | .023976344 | .18176341578 | PASS | PASS |
| T1_00 | .268544362 | .27007523022 | PASS | PASS |

All five contrast conditions satisfied but only two absolute target conditions satisfied at anchor. This is a direct counterexample to contrast or favorable Jensen positivity being sufficient for acquisition, not a new model run. The inherited per-circuit noncritical full upper U_O and routing-only upper U_T imply critical full >delta−U_O and favorable Jensen >delta−U_T. All these lower thresholds are nonpositive in both rectangles. They do not certify a positive Jensen quota with routing movable; they do not prove a quota is unnecessary in the actual jointly constrained problem. This distinction prevents incorrectly using arbitrary allocated Jensen targets to claim infeasibility.

## 5. Self-QA, scope and settlement

[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CRITICAL_COEXISTENCE_V01.js), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CRITICAL_COEXISTENCE_V01/terminal.json) (484754 bytes), [arithmetic Self-QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_CRITICAL_COEXISTENCE_V01/arithmetic_self_qa_v01.json). Separate exact BigInt arithmetic verifies 384 reference-case rows, 23 certificate rows and robust classifications, 96 new activation arithmetic/classification rows, 10 inherited circuit summaries, 40 critical Jensen unit rows, 5 anchor contrast and absolute target verdicts. Verify source/evidence SHA-256 readback. No independent reconstruction of all preactivation or inherited interval enclosures. No LP, model forward, candidates, observer reads, updates, prior scientific replay, architecture or actual cap changes.

ACS-K26 — PASS_SCOPED: In both remaining S227 rectangles all 23 inherited CP211 positive critical-group necessity case rows (12 CP204,11 original) have automatically satisfied allocated lower bounds, and the stronger full signed reference margin lower bound also meets the exact retention floor uniformly throughout each rectangle. Minimum full-margin slack on these rows is .41568684351979085 and .07975878621759343 respectively; all 12 distinct reference identities satisfy full retention throughout both rectangles, including R743 in original without a positive group-necessity certificate there. The 96 new reference-unit preactivation enclosures fix unit 11 strictly inactive and units 13,16,29 strictly active on all 12 references in both rectangles; all four readout coefficients are strictly negative. Inherited CP209 favorable Jensen contribution lower bounds are simultaneously strictly positive for three K3 circuits in CP204 and two in original; at the inherited anchor, units 13,16,29 are forced-mixed on the protected mixture for all five circuits, certifying coexistence of positive Jensen contributions on all five with the selected reference retention under that one configuration. Thus these selected retention obligations do not restrict admissible configurations further within the rectangles, despite their critical-group necessity. This is a scoped coexistence result, not full K1/K2 retention or K3 acquisition.

ACS-K27 — UNRESOLVED: At the same inherited S227 anchor, all five barycentric circuit contrasts strictly exceed delta, yet T0_00,T0_02,T0_08 have certified absolute target margin below delta, so favorable Jensen and contrast satisfaction are insufficient for acquisition. No strictly positive lower quota for critical full circuit contribution or Jensen alone follows from the inherited per-circuit complement and routing uppers. Algebraic combination of CP211 full signed-margin enclosures certifies 190/192 q3 reference identities throughout CP204 and 188/192 throughout original (unresolved R589,R701 and R589,R615,R701,R749 respectively); uncertified is not failure. Three remaining rectangles remain UNRESOLVED; S349 not reopened. Absolute target margins, strict protected margins and residual reference obligations must be distinguished from the already automatic 12-reference group. No LP, model forward, candidate, updates, prior scientific replay, architecture or cap changes.

108+2=110. Continue same operation. Do not expand combinations of the now-certified 12 references. Focus on S227 absolute target acquisition at the three failed anchor centers, together with the four residual q3 reference identities and actual protected sign requirements, using tighter joint necessary conditions. Neither new update mechanism nor B306 modification.
