# TRIA FCP01 A001 — Minimal implementation candidate V01 / static source lock
2026-12-10 · Owner-authorized implementation and static inspection only · Parent TRIA CP102 · ICC frozen CP41 evidence
Operation TRIA_FCP01_MINIMAL_IMPLEMENTATION_AND_STATIC_SOURCE_LOCK
Exact accepted prereg V02 d226a1671adfadb3efa801955738697808d657da1deab4ae766bf9e101c81fa8; independent review d57c4b0823702c748ae3b3c6743ff49f41f86f2ef4f17fdd2b0f32741b1aad8e. 38 knowledge IDs unchanged. CCC/FBS immutable; no kernel change; no ICC writes. Source in TRIA managed worktree only, no main merge.

## Component mapping and limits
| ID | Source | Implemented scope |
|---|---|---|
| I01 | CUSTODY | Exact 8 member / 4 snapshot / 4 panel pins from V02, source and read-only integrity checks, historical caps/direction, role packages. Binary rehash NOT RUN; witness IDs checked against accepted prereg at future use, mismatch HOLD. |
| I02 | CORE | Analytic B306 derivative from one counted base cache, original baseline comparison. |
| I03 | CORE | Fixed-order two-phase LP, numerical reference/certificate checks, pinned solver options; no solver invocation. |
| I04 | CORE | Exact general rational normalization, directed FP64 rounding, exact displacement caps. |
| I05 | SCORER | Three-valued gate logic, per-anchor aggregation, raw panel/cache alias only, diagnostics. |
| I06 | CONTROL + ROLE | Bounded protocol state, evidence store, counters and monitor/transport interface; minimal role-safe worker binding (CORE/ROLE only). No actual external role host, integrated launcher, end-to-end abort/terminal and admission enforcement demonstrated. |
| I07 | OFFLINE | Manifest reading, LP certificate reconstruction, byte-exact candidate regeneration and per-slot score replay. Shares pure arithmetic routines; not independently accepted. Full evidence-to-verifier assembly, partial-ledger/provenance validation and distinct acceptance pending. |

## Exact source pins
- TRIA_FCP01_CORE_V01.py: f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da
- TRIA_FCP01_CUSTODY_V01.py: b76a8d58704440c987fcf367bd937107399dd74f542b3c7434185540820800fe
- TRIA_FCP01_SCORER_V01.py: 2b3decb9d2e62d815bd86425e573f4d3b098232cae4775d80027e64f7b12d714
- TRIA_FCP01_CONTROL_V01.py: 318e123c791eaec08e971c3608ba4ac241a53955e13935ee9f9dee698e250f72
- TRIA_FCP01_OFFLINE_V01.py: 0159f98d32b1dbe88d3c8c382f8ce284a43b4af94bea8ea74850e400abf94487
- TRIA_FCP01_ROLE_V01.py: 0e9c5522003649868d19f30a788ade6a26473d46865387b245efcc6981b437b7
Source manifest TRIA_FCP01_IMPLEMENTATION_SOURCE_MANIFEST_V01.json SHA256 b474834fb2f0fcccc833b3094c2ba72e9768ec053823aa7ff3a07a26a2d05e9c.

## Static inspection and remaining implementation obligations
All 6 modules individually CAS-created and exact full-body readback; source hashes matched again in manifest preparation. Text-level static inspection inventoried functions/classes, no __main__ entrypoint, no calls to initialize/adam/loss_gradient, no subprocess/process-launch patterns. CORE and ROLE import no full custody/control/scorer/offline module. Two explicit model._forward call sites (base/scorer) and one linprog call site in source, NONE invoked. Not Python AST/compile or import check; no claim syntax/compiler or runtime qualification PASS. Code is an exact component source candidate, not a runnable accepted scientific assay.
I06 remaining: bind actual separately admitted transport/monitor and orchestration to role-safe worker; verify global counters, role receipt/authority binding, writer release and abort/terminal handling, including complete/partial ledger. I07 remaining: wire sealed artifacts to reconstruction and independently verify provenance, isolation, runtime, slot/counter completeness and partial outcomes; no false acceptance of missing evidence. Source does not independently establish real read isolation, solver identity, resource enforcement or artifact budget; exact rational certificate cost unmeasured. No bypass, installation, infrastructure research or unapproved execution. If existing bounded operational mechanisms cannot satisfy the scientific contract, HOLD and return to Owner. A static text check is not an independent correctness audit.
A tool batch hit maximum tool-call count after three source publications; reconciled exact same original claim receipt/epoch 103, read back existing source, continued only missing source publications in bounded batches, without rerunning or overwriting prior sources. This is an operational receipt, not scientific knowledge.

## Scientific budget unchanged, not granted
2 anchors, 14 slots, 7168 candidate rows + 1024 base visits = 8192 max; 8 LP calls max, 180s, RSS 1GiB/process, BLAS/solver1, one proposed attempt, zero retry/optimizer updates. No model/solver calls, no numerical Jacobian, TRAIN, TEST, scientific seed draw, qualification, task job or scientific attempt in current operation. No lineage mutation; 38 canonical IDs. FCP02/FCP03 NOT_ADMITTED.
## Disposition
STATIC_COMPONENT_SOURCE_CANDIDATE_PUBLISHED — IMPLEMENTATION_INTEGRATION_HOLD — EXECUTION_LOCKED. All I01–I07 component groups authored, six exact modules locked; no assertion full implementation complete. Next single action OWNER_SEPARATE_FCP01_MINIMAL_STATIC_REVIEW_AND_QUALIFICATION_DISPOSITION: review exact candidate and approve only necessary integration corrections and bounded static/non-scientific qualification scope separately; no automatic run. Preserve V02. Scientific Knowledge First — Capability Before Efficiency.
