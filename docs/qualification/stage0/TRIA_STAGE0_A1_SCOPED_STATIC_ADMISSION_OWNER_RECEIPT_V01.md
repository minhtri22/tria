# TRIA — A1 Scoped Static Implementation Admission — Owner Receipt V01

Operation: TRIA_STAGE0_A1_STATIC_IMPLEMENTATION_ADMISSION
Vai trò: Owner — Scoped Static Implementation Admission (recorded on explicit Owner scope approval)
Ngày: 04/12/2026
Exact Final Design Settlement: 94579f7ef0cff9a828be3a57201b810efea4a2c2
Canonical main: 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83
Exact A1 Proposal: [V01](TRIA_STAGE0_A1_STATIC_IMPLEMENTATION_ADMISSION_PROPOSAL_V01.md), SHA-256 c2210b6535b7aa45120dc6119f66aaeb853a2c7a355fba2d26cb50b2855d4342
Final Design Acceptance Receipt: [V01](TRIA_STAGE0_DESIGN_FINAL_OWNER_ACCEPTANCE_RECEIPT_V01.md), SHA-256 8d5b1e3579848814a16120bf39859615e49ce28b33f9b9a3849b2a356283f8e7
Inherited: STAGE0_DESIGN_V02_RESIDUAL_ACCEPTED_SCOPED; 5/5 findings and 9/9 design obligations PASS SCOPED.
A1_SCOPE_APPROVED = TRUE
A1_ADMISSION_AUTHORIZED = FALSE (HOLD_ACTIVATION_PREREQUISITES)
A2_FIXTURE_AUTHORIZED = FALSE
A3_MEASUREMENT_AUTHORIZED = FALSE
EXECUTION_AUTHORIZED = FALSE

## 1. Quyết định phạm vi và hiệu lực
Tiếp nhận explicit Owner approval của A1-01–A1-06, chỉ xem xét cấp quyền hiện thực tĩnh tối thiểu, không cấp A2/A3, không benchmark/training/full runner/DEV/TEST/fast-forward main. Phạm vi đã được phê duyệt; hồ sơ này khóa candidate admission boundary. Proposal yêu cầu exact local custody, chi phí đã hạch toán, finite CPU allowance, path allowlist và điều kiện dừng trước mutation. Chưa có bằng chứng cho tất cả điều kiện này, nên không biến scope approval thành quyền active. Các suballocation và path dưới đây là lựa chọn thiết kế được lập theo yêu cầu Owner, chưa phải số đo hay phê duyệt riêng của Owner về giá trị cụ thể. Chỉ một preflight admission settlement nữa để khóa chúng; không mở lại design review. No source/harness authored in this operation.

## 2. Source inventory và custody
Exact GitHub recursive tree at 94579f7ef0cff9a828be3a57201b810efea4a2c2: non-truncated, 30 blobs (13 initial canonical files +17 Stage0 documents); only .gitattributes and docs/precode/, docs/qualification/stage0/. No model implementation, measurement harness, runtime dependency lock, fixture implementation or runner in this tree. This is GitHub-only inventory, not proof no reusable component exists on Machine-1. Do not copy from historical source projects without explicit scope and provenance. Reuse existing approved libraries/OS/runtime primitives where demonstrable; adapt only with static parity evidence, build missing isolated primitives.
Remote-MCP project prj_d2c68ce0aa26bdd659083cb0 GIT ACTIVE, machine-1 dev_dd73ebfa742f468f2d212bade88c175b ONLINE, generation 1, active tasks 0 at observation; no new task or job created. Existing NON_GIT project preserved. Status is not exact checkout or historical budget proof. Local HEAD/worktree, dependencies and available CPU accounting remain UNKNOWN. No remote machine command, sync, source mutation or job submitted here.
Future A1 must pin exact approved admission receipt commit and exact design ancestor, in an isolated managed worktree of registered GIT project; check clean source state, exact parent and binding/lease. No modification of canonical main, existing branches or historical project. No force push, no merge; new A1 candidate branch only.

## 3. Proposed locked allowlist and work packages
All additions only, deny-by-default. Proposed roots: src/tria_stage0/{accounting,graphs,fixtures,measurement}/ and docs/qualification/stage0/a1/. No other path mutation; no root-level config, CI/workflow, deployment or dependency installation; dependency lock proposal in docs only. No generated scientific datasets/weights. Exact file roster and reuse source pins must be listed before first write; no symlink/out-of-root writes, no editing baseline. These roots are an upper boundary, not blanket permission.
| ID | Scope / new paths | Exit evidence | Proposed CPU-s maximum on Machine-1 |
|---|---|---|---:|
| A1-01 | docs/qualification/stage0/a1/source_inventory.md | exact checkout, reuse/adapt/build ledger, dependency pins and file roster | 300 |
| A1-02 | src/tria_stage0/accounting/ and fixtures/non_model/ | minimal static source for accounting and non-model fixture definitions, independent containment contract, no execution | 600 |
| A1-03 | src/tria_stage0/graphs/ and measurement/ | isolated A/B/C graph and measurement primitives, exact parameter/shape/FP32/optimizer parity ledger, no initialization/run | 1000 |
| A1-04 | src/tria_stage0/fixtures/train_only/ and docs/qualification/stage0/a1/ | minimal fixture/oracle/scorer definitions, independent boundaries, W01–W10 map, hand-derived expectations, no roster | 700 |
| A1-05 | docs/qualification/stage0/a1/ | candidate manifest and cost/resource/retention ledger, 3×(2+5), SLA32+512, missing bounds explicitly HOLD | 600 |
| A1-06 | docs/qualification/stage0/a1/ | immutable handover, exact source hashes, additive diff, per-obligation static evidence, A2 proposal only | 400 |
Total proposed ceiling 3600 CPU-s (1 core-hour), including preparation, file operations, static review packaging, readback, all mandatory cleanup and failures on Machine-1. No minimum spend, no automatic carryover between packages. These ceilings are not throughput estimates. Any changes require explicit Owner settlement before affected work. A1-01 source inventory is read-only except admitted documentation output after gates; no build/test/compile/import/model forward/backward/optimizer, benchmark, fixture execution or training. Static source review and hand arithmetic only. No claim of graph/runtime parity from source alone.

## 4. Budget activation gate
Existing Stage0 3/4/1h = 10800/14400/3600 CPU-s unchanged. Program 224h unchanged. Let C_prior be verified actual prior CPU-s in contract/data, including relevant preparation and failed work. Unknown does NOT equal zero. Proposed full A1 ceiling 3600 within 10800; keep at least 3600 CPU-s for later contract/data obligations. Require C_prior + 3600 + 3600 <=10800, i.e. C_prior<=3600, and per-work-package actual + outstanding upper bound + reserved cleanup <= its subcap and A1 total. No use of 4h calibration or 1h reserve for ordinary A1. If C_prior cannot be reconciled, or 3600 cannot fit, HOLD and ask only for targeted budget settlement, no silently reduce mandatory scope. Actual C_prior UNKNOWN; 3600 is a proposed bounded allowance, not actual spending or a measured capacity claim.
Before activation obtain prior ledger or attributable Owner custody statement and verify accounting/containment for permitted static file operations without running A2 fixtures. If hard predispatch bounds cannot be established for machine-side operations, no dispatch. Charge observed actuals and retain failures; no double counting parent/child. 900 CPU-s shared A2/A3 remains unchanged, no allocation here. Receipt publication used GitHub connector; no remote job or scientific CPU measurement. Machine-side administrative overhead not measured; cannot infer zero historic consumption from zero active tasks.

## 5. Stop conditions and independent exit
Before each write: exact pins, authorized managed worktree, valid scope/lease, approved finite allowance, safe bounded cleanup, expected file absence or exact CAS, capacity and remaining budget. If mismatch/unknown, stop HOLD; no alternate path. No unauthorized dependency installs, network execution, import, compile/build, test suite, model initialization, forward/backward, training, optimizer, roster, fixture or benchmark. No A2/A3. Stop on new scope, drift, budget risk, inability to bound costs or loss of authority. Preserve evidence and charge mandatory safe cleanup; no automatic retry, no new task to bypass HOLD.
After separately activated A1, independent static review checks exact source roster, parameter derivation and A/B/C parity, fixture boundaries, W01–W10 and manifest coverage, measurement schedule and resource projection method; unknown runtime evidence stays HOLD. A1 exit is review acceptance of static deliverables only plus separate A2 proposal, not A2 permission. PRECODE v04, 11 pillars, three architectures, all thresholds/workload, 8/224h and scientific evidence boundaries preserved.

## 6. Current disposition
OWNER_SCOPE_APPROVAL = RECEIVED
ADMISSION_CONTRACT = PUBLISHED_CANDIDATE
LOCAL_EXACT_CUSTODY = UNVERIFIED
CONTRACT_DATA_PRIOR_CPU = UNKNOWN
A1_ACTIVATION = HOLD
A1_IMPLEMENTATION_STARTED = FALSE
PC_R07_CPU_FEASIBILITY = HOLD
Stage0 OPEN, PRECODE formal closeout LOCKED, Stage1 UNOPENED, DEV/TEST LOCKED.
Next only: TRIA_STAGE0_A1_ADMISSION_PREREQUISITE_SETTLEMENT — exact read-only custody and budget reconciliation, ratify finite CPU allowance and exact file/operation allowlist before source mutation. No repeat of design review, no automatic new operation or actual source work under this receipt. EXECUTION_AUTHORIZED = FALSE.

Reuse first — Adapt second — Build only what is missing.
Remember — Route — Compose — Learn — Transfer — Think.
