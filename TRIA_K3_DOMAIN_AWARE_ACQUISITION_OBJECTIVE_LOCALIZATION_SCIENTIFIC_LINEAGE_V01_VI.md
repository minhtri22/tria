# TRIA — Định vị mục tiêu thu nhận chức năng K3 V01
Parent CP182, 70 scientific IDs. Offline only: zero model imports/forward, LP, candidates, updates, objective changes or observer tuning. Source TRIA_K3_DOMAIN_AWARE_ACQUISITION_OBJECTIVE_LOCALIZATION_V01.py SHA256 61a54820b7124698b0528e3cfbbf6195dfe88472bb575cf77209281a41982ff1. Native Core rjob_37622d16a0750d8c3c84a4f2379f030b, event6796 exit0. Terminal f48717f4b337bd1f6a243cafdad40096624efc82cd711b4fd9d1ea670f7a700e; decomposition.json 568488 bytes d9c0a45036f725afd0dcd2cd918f997267bfc18d07193bb5c6391894650c9705; paired_rows.json 5892014 bytes c1cfda069ad259e34ddaff6c2765859175c87c8ba06a9ba1de06a606139bd4f9. Terminal/decomposition full readback and paired rows hash matched. Verified all 39 CP182,156 CP178,32 CP176 members; 30/119/23 release bindings. 34 comparisons,16320 paired rows including overlapping W2->W6 comparison (not independent samples). Labels, roster and CE/per-q scores checked; max CE partition closure 7.105427357601002e-15. Session expired after terminal; recovered for settlement only, no rerun.

## Evidence
CC correct->correct, WC wrong->correct, CW correct->wrong, WW wrong->wrong. CE gain is sum of group contributions divided by N; correct delta=WC-CW. Signed margin m=(2y-1)(z1-z0); correct iff m>0. Endpoint algebra descriptive, not interventions or calibration.
|panel|CC/WC/CW/WW counts|CE gain contributions (same order, mean over panel)|correct before/after|
|---|---|---|---|
|CP182 S227 fit|172/0/0/20|.0010796754864/0/0/.0011808858402|172/172|
|CP182 S349 fit|171/1/1/19|-.000280098007/.000556912744/-.000766925761/.009978985420|172/172|
|CP182 S227 obs|664/3/2/99|.001340088148/.000090201520/-.000046394967/.000928159300|666/667|
|CP182 S349 obs|665/4/7/92|.000094277979/.001022363881/-.001188715819/.010541933638|672/669|
|CP178 S349 W2->W6 obs|650/21/32/65|-.001993356867/.020094877136/-.025193799617/.073543727534|682/671|

CP182 S349 observer gain .010469859678274985; WW net 100.69% of total, other groups net negative. Fit WW .009978985420247067 exceeds total .009488874395944669. Observer 238 improved margins,530 worsened; fit58/134. Top five observer gains WW q1 label0 levels[1,1]; row229 m -5.158089465433792 -> -4.773638641359775 (gain .381772939188056), still wrong. S227 observer 540 improved/228 worsened. All paired K3 route outputs unchanged exactly in 34 comparisons; no parameter-level causal attribution.

CP182 S349 q1 165->168 (4WC,1CW), q3 165->159 (0WC,6CW), q0/q2 unchanged. q1 label0 27->31/48, label1 138->137/144; q3 label0 129->123/144, label1 36->36/48. All six q3 CW label0, operand levels [1,3] (rows599,631,711,727) or [3,1] (605,669), mixed threshold sides under truth table0001. Four q1 corrected label0 rows all [1,0]. Fit q3 row155 label1 WC,185 label0 CW. q3 fit mean CE gain .009598110023487967 vs observer -.002757338307348936. S349 observer fit-cell seen192 correct167->166, unseen576 correct505->503, both CE gains positive; not restricted to unseen cells. Seen means roster cell, not identical input.

CP178 S349 W2->W6 observer CE gain .06645144818582492, WW contribution .07354372753355619. 21 corrections vs32 new errors. q3 label0 141->122/144, label1 29->37/48; all19 CW label0,8 WC label1, repeated mixed operand levels[1,3] (12) and[3,1] (7). q1 label0 22->31/48, label1 144->135/144. W2->W6 fit +4 correct vs observer -11. All14 adjacent observer CE gains positive; S349 three negative count deltas (-3,-2,-6), S227 none but some zero net with new errors. CP182 repeats S349 decline. Descriptive evidence of functional tradeoff, not inevitable or architecture incapacity.

## Append-only scientific additions
DAO-K01 — PASS_SCOPED: CE gain and functional acquisition decouple on sealed K3 endpoints. CP182 S349 and CP178 W2->W6 net CE improvement dominated by still-wrong group while new wrong cases outnumber corrections; CE alone insufficient for functional acquisition.
DAO-K02 — PASS_SCOPED: Recurring q/label/cell-specific tradeoff localized to q3 mixed-operand label0 loss and gains on q1 label0 and/or q3 label1. Paired route outputs unchanged; fit/observer tradeoffs and seen/unseen cells demonstrate scope beyond unseen-cell failure. No separate causal intervention. 70+2=72 IDs.

## Next sole action — DESIGN_ONLY, NOT_RUN
TRIA_K3_FUNCTIONAL_ACQUISITION_OBJECTIVE_DESIGN. Derive minimal functional acquisition-aware criterion from CP170/174/180. Preserve full-domain K1/K2 constraints; distinguish protection of already-correct K3 fit rows and acquisition of new correct rows; assess sufficient margin-bound constraints and deterministic sparse LP-compatible criterion without arbitrary q weights or observer tuning. Retain CE as diagnostic/secondary as warranted, no claim of feasibility or global monotonicity. Use exact CP182 candidates as prospective anchors, fit for selection and fresh observer for evaluation. No model, LP, candidate, mechanism or architecture changes in design; no automatic trajectory.
