# TRIA — JCL_A001 · Scientific adjudication candidate V01
Parent checkpoint 84 · 09/12/2026 · JCL_A001_SCIENTIFIC_ADJUDICATION_EXISTING_EVIDENCE_ONLY
AUTHOR SCIENTIFIC ADJUDICATION COMPLETE; DISTINCT ACCEPTANCE AND ADDITIVE LINEAGE PUBLICATION PENDING. Attempt permanently consumed; no retry, temperature sweep, new study, qualification or model execution. Same author/execution conversation cannot certify independent reviewer status. 30 accepted knowledge IDs unchanged pending acceptance.

## 1. Exact evidence
Preregistration TRIA_JCL_A001_COMPACT_PREREG_V01_VI.md SHA-256 33d517a1b66d721667daecfc2153de6ec2023e41b1321266276ed541a4047d55; runner bc2eabbb854ab58c1eb8b43b1e3bc2d33139960d65c2c94ff712c59bb4b38229; admission 568c0a0b82552868e3f363d1a53615d1a5752c4ab6270a86ad1105565aa390f8. Original job rjob_1a54237758462955768ba89c8f04a24f, node job_35068f4e59cca1005725a321a3555e02, terminal event6436 SUCCEEDED exit0, stdout/stderr EOF and empty stderr as verified CP84; terminal directly rechecked now. Primary and recomputed SHA-256 dd6455ed9cc89d2c16d3b91737dc14a304aaee62e0fcc1a8ed04ed5b1429434e; reader receipt 785131fabe69e9aded188ec4f17e0d741ba9829118fad2c32aa9a49ec7777fcd; raw manifest ccc3a32d267670f7e3666834a67f2604d1608f0de4554ec05f198f426cf81643; final manifest 1b33e57abd3ed0cda7fa24b6acb4436c0f91f7da60727620460506a5aa22caec; terminal ff064365140f8fb15f3e21bb9aa7b858e6c8a8da1a7c0ad0360a3e637cfff3b1. Final manifest 297 payloads, plus manifest and terminal files; runner reports both copies matched. Publisher readback does not independently rehash both full binary copies. Offline recomputation uses same pure scorer function on sealed rows with independently read trajectories and recomputed snapshot norms; not a separate independently authored scorer or reviewer. Author separately recomputed all four trajectories' margin hits, final margins, loss-weight traces and update counts directly from stored JSON. No model forward or training.
All four trajectory SHA-256:
- 1729/A: 0ad0949e85c009687bee6d521d4e4540786050913ae2d245c6dd1d21e32598e5
- 1729/J: 06cfa3a28922d8ac32ecc5e08178fb38234e8016eb325890c9602cb43db4a5c1
- 203/A: 3c3031d877500e5cd7919c09613c0b6771d59cbcfb655f3b44919b8a1605223e
- 203/J: efb139f813c2114602780c295a9e8f82db964a3aa5d238f61052c8d51e95c6e5
256/256 actual nonzero updates, 260 recorded states including paired W0, 2048 training loss rows, 2080 TRAIN evaluation rows, 0 PROBE. W0 hash matched within both seeds, W0 not joint. Primary numerical ambiguity false. No P2/generalization, native, transfer, semantic attribution versus sham, population inference or architecture selection.

## 2. Frozen scientific decision
JCL-H1 FAIL_SCOPED. A=mean CE, J=smooth worst-row CE T=.25, same C-binary graph, all 8 TRAIN rows, 64 updates/arm, paired historical seeds 1729/203, AdamW and fixed schedule.
| Seed/arm | First joint margin hit | P0 tau<=48 | P1 W48..64 | Joint margin hits | Final correct | Final min margin |
|---|---|---|---|---|---|---|
| 1729/A | censored65 | false | false | none | 7/8 | -.1014119610 |
| 1729/J | censored65 | false | false | none | 7/8 | -1.1917484999 |
| 203/A | W56 | false | false | W56,61,62,63,64 | 8/8 | 1.2458748221 |
| 203/J | W33 | true | false | W33 only | 7/8 | -.3773968518 |
P0 A0/2 J1/2; P1 A0/2 J0/2; joint A0/2 J0/2. All 16 late transitions nonzero in each arm. Same primary disposition at gamma=.05 ±1e-5. Neither seed is substituted. A203 hit at W56 lost at W57 then recovered W61; J203 hit at W33 (.0877477527 min margin), lost W34 (-.9973575994) and never recovered. J203 earlier first hit by 23 updates, not a durable advantage. 1729 both arms have no joint margin hit at any observed state, hence no evidence of previously acquired joint competence to retain. No causal inference from failure pattern to internal mechanism.

## 3. Proposed additive knowledge — NOT YET ACCEPTED
| ID | Disposition | New scoped knowledge and nonduplication |
|---|---|---|
| JCL-K01 | FAIL_SCOPED | The preregistered JCL-H1 prediction fails: changing mean CE to smooth worst-row CE with T=.25 at every update does not establish P0+P1 joint competence on this matched finite neural roster (0/2 for each objective). J P0 1/2, A 0/2; P1 both 0/2. New compared with K08/K09 and JC01-K01/PPB-K01: full-trajectory nonlinear loss aggregation contrast, not batch balance/LR, affine protection or conditional one-step replacement. No claim about all temperatures, optimizers or worst-case objectives. |
| JCL-K02 | PASS_SCOPED | In paired seed203, J first achieves all-eight margin competence at W33 versus A W56 (23 updates earlier) but has only one qualifying state, loses at W34 and never recovers; A has five qualifying states and finishes 8/8, min margin 1.2458748221. Neither meets continuous retention. New compared with K07/K09/K10 and PPB-K02/K03: matched objective replacement across a full learning trajectory can advance first acquisition while observed duration and endpoint are worse. Not proof of a necessary acquisition/retention tradeoff or isolated gradient mediator. Seed1729 has no hit in either arm; formation failure remains distinct. |
| JCL-K03 | PASS_SCOPED | Descriptive localized endpoint failure: T11-00 (context11, bits00, gold0) is the sole sign-incorrect row at W64 in 1729/A,1729/J,203/J, and correct in 203/A. Final signed margins respectively -.1014119610,-1.1917484999,-.3773968518,+3.5163919926. Its mean per-update loss aggregation coefficient is .125 in A and .1520112005/.1625007337 in J1729/J203; it receives the maximum coefficient at 12/64 and 20/64 J updates, maxima .8674577475/.7021670341. Elevated relative loss weighting coexists with failure to learn this row at endpoint; not proof of actual parameter-gradient contribution, row-specific causal mechanism, context causality, or impossibility. Distinct from PR03-K03/K04 operator-layout failure descriptions, scoped to a different roster and actual objective contrast. Sole sign error does not imply every other margin exceeds .05. |
Proposed increment 3, accepted count remains 30 until distinct acceptance. General observation that retention and formation differ is already established, not a fourth ID. P2 not tested, not a new scientific knowledge ID.

## 4. Predecessors and disposition
All five predecessor registers directly read to EOF and matched:
- MSSE_R1_R8_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md 6f2ad9e4f0ff8cac38c0b6c4c5449b09499e924c30f5381dd49659c2a3284fe0 (10)
- TRIA_S3_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md 409a50eeae4c538139177496f26b42638d4c57ee3d573ab002c19fffe2ef8aa9 (7)
- TRIA_PR03_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md 88eefb63eefeaed089b3c9b8aef2bede6ecd48d6b5f799cdf0b2530d8b9c412c (6)
- TRIA_JC01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md 4513a0dcfb48b9d6bf6a8e43b5e481618b073d93c7f8edc597ccf366e6247f8c (3)
- TRIA_PPB_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md 7696eb5cc8270cca98bb64ffe0f5890dc1bc3378042373bc6c9d39684f303cb8 (4)
No historical mutation or infrastructure entry. PPB remains closed. P0 scoped transient witness, P1 not met, P2 not tested. 0/11 formal pillars, architecture NONE, DEV/TEST locked.
Sole next action: distinct Reviewer B adjudication of exact candidate using existing evidence, accept/correct scope and novelty of JCL-K01..K03, then Owner acceptance and append-only scientific closure. No further science authorized. No automatic successor.
