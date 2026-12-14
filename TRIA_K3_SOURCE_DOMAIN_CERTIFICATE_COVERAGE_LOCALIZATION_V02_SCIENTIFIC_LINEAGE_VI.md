# TRIA — Định vị độ bao phủ chứng nhận miền K3 V02

Scientific parent CP192; technical parent CP193; operational custody CP195. Owner authorized full-domain read-only localization and self-QA. 80 IDs inherited. Exact runner SHA-256 176415822e0895a133fe74811b4aecf66a72aa69700f420d98fdb37ddb2c08be; terminal d00bc90c858e03ad2d7112cd9c5d908da90b36f8ace6b991e23cb0504e4c9553; row artifact 336b346f810d631cc580117818b279ba1cf78d9d0347695649e450916c46aaa5. Ordinary Native Core terminal event 6936 exit0. 6144 component/state comparisons; 768 cells x 2 F/O boxes x 4 frozen states. 23 sealed input pins, 5 self-QA checks PASS. No model import/forward, LP, corner evaluations, candidate or weight updates. Sealed observer diagnostics only.

## Kết quả

S227 full domain: 1166->1168 positive components; 570->575 complete unions; O positives 584->585. 6 positive certificates lost, 8 acquired; all 6 losses interval-unresolved. S349: 1128->1131 positive components; 541->548 complete unions; O positives 575->570. 6 lost, 9 acquired; three exact negative O regressions and three interval-unresolved. All 12 losses outside previously represented cells; no previously complete union lost. Candidate carry-only positive components (from inherited represented proofs) 1 and 2. Existing observer CW 1 and 6; all seven lack positive anchor O bound under expanded analysis. Six anchor minima exact nonpositive; one interval unresolved. Candidate minima exact negative for all seven.

### Exact robust-domain regression witnesses (S349, q1, O)

- Row 248, key [1, 1, 0, 2, 0]: anchor lower 0.0322332085645822 -> candidate exact minimum -0.226160969287049 (upper 3.78157624479159).
- Row 328, key [1, 2, 3, 2, 0]: anchor lower 0.0275572118410583 -> candidate exact minimum -0.231547657239547 (upper 3.68606592371991).
- Row 376, key [1, 3, 2, 2, 0]: anchor lower 0.0224270479255413 -> candidate exact minimum -0.2359682914151 (upper 3.67464744747394).

## Append-only scientific knowledge

SCL-K01 — PASS_SCOPED: Full source-domain static analysis exposes 435 (S227) and 429 (S349) previously unrepresented O components with positive anchor certificates; 873 and 843 positive F/O components outside the prior 192 represented cells. Existing positive whole-box protection can be enlarged in scope without requiring incorrect anchor boxes to be positive at zero displacement. This is baseline eligibility, not feasibility of a nonzero acquisition update.
SCL-K02 — FAIL_SCOPED: All seven sealed CP192 observer CW events have nonpositive anchor O lower bounds even under full 768-cell analysis: six exact stable-affine nonpositive minima and one unstable interval unresolved. All seven candidate O minima are exact stable-affine negative. Extending the set of positive whole-box certificates alone does not include these previously correct observer points in its protected obligations; it cannot be claimed sufficient for strict global preservation. No claim that wider constraints cannot indirectly prevent those losses.
SCL-K03 — FAIL_SCOPED: Across all 1536 F/O components per seed, CP192 candidates preserve represented positive certificates but lose 6 positive certificates per seed outside represented scope. Three S349 O components (q1) have exact negative candidate minima after positive anchor bounds, genuine robust-domain regression; the other nine losses have unresolved interval bounds, not proven functional regression. Combined positive component counts increase 1166->1168 and 1128->1131; union counts increase 570->575 and 541->548 with zero lost previously complete unions. Aggregate gain does not establish componentwise preservation.

80+3=83 IDs. Bounds are FP64 real-arithmetic sufficient certificates, not formal outward-rounded interval proof. An exact negative minimum establishes a failing point exists in that box, not that every point fails. Inherited incremental proof remains scoped. No new model or observer evaluations; no observer-based selection or tuning. Zero displacement baseline eligibility does not establish joint positive acquisition/preservation feasibility.

## Next scientific question

Can preservation cover the anchor's actually correct subdomains within nonpositive-minimum boxes, instead of demanding the whole box be correct? Derive a minimal source-only preservation contract that distinguishes already-correct regions from deficient regions, keeps positive F/O certificates and CP180 K1/K2 constraints, and does not use observer samples for selecting constraints. No new training or LP admitted by this report.
