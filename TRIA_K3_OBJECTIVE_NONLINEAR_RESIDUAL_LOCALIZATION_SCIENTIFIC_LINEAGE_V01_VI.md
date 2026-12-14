# TRIA — Objective nonlinear residual localization V01

Parent CP171; 59 scientific IDs inherited. Offline algebra based on exact source and sealed endpoint predictions/routes and weights. Verified 113 CP171 and 44 CP170 artifact hashes and 86/19 release bindings. All 13 transitions (11 CP171 attempts plus two inherited CP170 W1) x 192 exact K3 fit rows = 2496. Reconstructed endpoint hidden terms and anchor softmax derivative; no new model predictions, forward calls, LP solves, candidates, updates, scale trials or TEST rerun.

## Exact decomposition
m = signed logit margin; l(m) = logaddexp(0,-m); p = sigma(-m0). Gain G = l(m0)-l(m1). Dm = Dm_lin + rR+rM+rReLU+rV. G = p*Dm_lin + p*rR+p*rM+p*rReLU+p*rV + C, with C = l(m0)-l(m1)-p*Dm <= 0 by convexity in margin. This additive attribution is not an intervention; C is computed along actual sealed margin change. LP objective independently matched from saved sparse objective vector and actual rounded displacement.

|Seed/step|Predicted CE gain|Actual CE gain|CE curvature contribution|ReLU contribution|
|---|---:|---:|---:|---:|
|227 W1|0.06956260058588869|0.06437258752469797|-0.005707875312966422|0.0005348141218586504|
|227 W2|0.05891928018146796|0.052374979985885105|-0.0061043708484774225|-0.00043859056849316117|
|227 W3|0.04831824198167853|0.043352767293825915|-0.004289925500286997|-0.0006522011014183375|
|227 W4|0.03916811586359825|0.034111747525775706|-0.005108411133575754|0.0000742760152207219|
|227 W5|0.029959882532992154|0.024086450626312452|-0.004973685734699793|-0.0008368035926940697|
|227 W6|0.019655333558177158|0.01427572210813609|-0.004746759839814204|-0.0006127029843844225|
|227 W7|0.010626102464267083|0.005652470433892891|-0.00438938524702352|-0.0006001340735900354|
|227 W8 rejected|0.00923394297142503|-0.0039960846277474725|-0.012345151949713917|-0.0008983700486227267|
|349 W1|0.25911050904787264|0.22544010674597922|-0.033035590237253984|-0.0003892335565900352|
|349 W2|0.1821193658304695|0.15674371341270973|-0.024671003246384975|-0.00036222769390650014|
|349 W3|0.13430829190641103|0.10476899957226223|-0.029432131277159865|0.00005602837082051403|
|349 W4|0.06946696677589204|0.045456283650313324|-0.023650638879320573|-0.00015292255621091578|
|349 W5 rejected|0.13607908682058506|-0.1497285081457269|-0.285768730449461|0.00011749677271409196|

Rejected S227 W8 contribution (R, M, ReLU, V, CE): +0.0000011607188288916448, -0.000007072199317712691, -0.0008983700486227267, +0.00001940587965295978, -0.012345151949713917. S349 W5: +0.000004027124853676531, -0.000023694279952368423, +0.00011749677271409196, -0.0001366941344659575, -0.285768730449461. CE remainder accounts for ~93.31% and ~99.986% of net predicted-vs-actual gap. Its absolute size alone exceeds the predicted gain in both cases. This does not imply a counterfactual intervention removing ReLU would keep C unchanged.

Per-q actual fit mean gain (48 rows each), S227 W8: [-.012924583895438727,+.0073804904615922574,-.0014016535571974135,-.00903859151994601]; S349 W5: [+.005798884298432751,+.08108801066543118,-.7242445402860437,+.038443612739271986]. S349 q2 curvature -1.130914324400891, ~98.94% of total curvature with equal group weighting. Two worst rows 130 and 98: margins -2.3519686657281627 -> -16.093554107616885 and -1.0927393057055705 -> -14.726331466675918, zero flips on both. Fit wrong labels decreased 26->22 and 26->25 despite increased mean CE. No rejected candidate observer predictions exist; no observer claims.

## New scientific knowledge (append-only)
ONR-K01 — PASS_SCOPED: CE curvature along actual K3 fit margin changes dominates the predicted-versus-actual CE gain gap for both rejected candidates; unlike CP168 reference-margin localization, ReLU does not dominate. All 13 decompositions and saved LP objective parity verified.
ONR-K02 — PASS_SCOPED: positive aggregate linear CE gain and fewer fit label errors can coexist with negative actual mean CE gain. S349 W5 is concentrated in q2, including deterioration of already misclassified no-flip rows. Neither result proves a global capacity limitation nor implies architecture change.
59 + 2 = 61 IDs.

## Evidence
Source TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION_V01.py SHA256 1be8b28ba4dfa518a5da7abbe2263d8b5546bddd36dd0535fb76487c60cf4ae0.
Terminal diagnostics/TRIA_K3_OBJECTIVE_NONLINEAR_RESIDUAL_LOCALIZATION_V01/terminal.json SHA256 36152cba3a9a9c9a62a44ac84a8ac07904eb8678c463fe287638fd46e4f86716; rows.json 1090229 bytes SHA256 04c8169f8e2cbddc42f5944cb7670a2c80825d2c1c9f05ed0734c0b42584aa39, readback verified. Ordinary Native Core task_job_submit proxy rjob_08317f2819dc3bcc4aa0d3b40a39ebc9 event 6732 exit0. Max margin closure 8.625652275773277e-14, CE closure 7.016609515630989e-14, LP objective parity 4.996003610813204e-16. Original weight hashes checked. No independent reviewer; no scientific rerun. Initial settlement lease expired; recovered only for evidence settlement, no experiment repeated.

## Next scientific action (design only, not run)
TRIA_K3_CURVATURE_AWARE_OBJECTIVE_DESIGN. Derive a sufficient local lower bound on true K3 CE gain accounting for CE curvature AND signed margin-map nonlinear remainder, retaining CP170 preservation constraints and caps. Prefer convex quadratic or piecewise-linear upper bound on CE along certified margin intervals. Analyze source-derived tractability and conservatism before experimentation. No blind scale search, no architecture or parameter change, no lowering retention thresholds, no observer use in selection.