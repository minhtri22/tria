# TRIA — Stage 0 Execution Admission Proposal V02

Ngày 04/12/2026 · Author — Targeted Computational Feasibility Design Remediation
Operation: TRIA_STAGE0_CPU_QUALIFICATION_DESIGN_TARGETED_REMEDIATION_V02
Baseline GitHub main: 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83
Status: V02 TARGETED REMEDIATION CANDIDATE · REVIEW PENDING · EXECUTION_AUTHORIZED = FALSE
Exact V01 parent commit: fc09f70bfa7ca197453ae74819712593dc0150c4
Exact V01 parent document: TRIA_STAGE0_EXECUTION_ADMISSION_PROPOSAL_V01.md (Git blob f07699cbba2036b61abd4815b3478518a90b00d6).
Stage 0 Reviewer B V01 verdict: STAGE0_DESIGN_V01_HOLD_TARGETED_REMEDIATION. S0-R01–R03 HIGH, R04–R05 MEDIUM. Q01/Q02/Q08 PASS SCOPED preserved; remaining obligations pending focused review. [Review report](TRIA_STAGE0_DESIGN_V01_DISTINCT_REVIEWER_B_REPORT.txt); [Remediation ledger](TRIA_STAGE0_DESIGN_V02_REMEDIATION_LEDGER.md).

Đọc cùng [PRECODE v04](../../precode/PRECODE_v04_VI.md), [Statistical Criterion Ledger v04](../../precode/STATISTICAL_CRITERION_LEDGER_v04_VI.md), [Reviewer B](../../precode/TRIA_PRECODE_V04_DISTINCT_REVIEWER_B_REPORT.txt) và [Acceptance Receipt](../../precode/TRIA_PRECODE_V04_GIT_PUBLICATION_AND_ACCEPTANCE_RECEIPT.md) tại exact baseline. Không sửa các tài liệu đó. Reviewer B ACCEPT_REMEDIATION_SCOPED, PC-R01–R06 và R08 PASS SCOPED, R07 query accounting PASS SCOPED nhưng CPU feasibility HOLD. Chưa chứng minh 11 trụ, chưa chọn kiến trúc. Mọi phép đo, sample và hiện thực mô tả dưới đây là đề xuất cho quyền riêng trong tương lai, không phải việc đã thực hiện.

## 1. Formal request (NOT an admission)
Owner authorized opening for documentation only. Request for now: independent review of five design documents (Q00–Q08 coverage and stop rules). Candidate has no execution key, scientific gate, task/job admission, runner, benchmark, model forward, fit or generated roster. This proposal cannot serve as executable authorization. No secret credentials in receipt.

Baseline source pins (SHA-256 from canonical custody, re-read GitHub at exact commit in opening):
- PRECODE v04 e8ce0c0914b0cd4c136de7025f14c32a3cb6c97b5c0f47c912874a00161a8595
- Statistical Ledger v04 6c53bc15a27dd34714e28c897066c1c88f85667b0cf60b599ec17ea12d787511
- Reviewer B report 7cb77e4c496ad90516fc7529e71dbb3fa0d603f29fac92f6dfa34a5c47f3f1ff
- Exact accepted Git baseline 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83.
- Candidate files: [Protocol](TRIA_STAGE0_CPU_QUALIFICATION_PROTOCOL_V02.md), [Cost ledger](TRIA_STAGE0_WORKLOAD_AND_COST_LEDGER_V02.md), [Hardware contract](TRIA_STAGE0_HARDWARE_RUNTIME_CONTRACT_V02.md), [Stop/acceptance](TRIA_STAGE0_STOP_AND_ACCEPTANCE_CRITERIA_V02.md), this proposal. Exact publication commit pinned in Author handover after readback, no circular self-hash.

## 2. Proposed future approval chain (one gate at a time)
A0. Focused distinct design review V02 five findings and preservation; no execution. Q01/Q02/Q08 already PASS SCOPED; no rerun of full review.
A1. Owner separate static implementation admission for missing minimal harness/fixture; reuse first, adapt second, build only missing; no benchmark, no model forward/backward. Independent static review exact source and approved existing containment mechanism. Code/fixture static prep charged to 3h contract/data (when performed on machine); no full runner.
A2. Separate Owner NON_MODEL_FIXTURE_ADMISSION after A1 and independently bounded OS/runtime containment established (not relying on untested supervisor). Exact six-or-fewer invocations, ≤120 CPU-s each inclusive cleanup, ≤720 total + ≤180 overhead within 900 CPU-s startup/counter subcap of 4h calibration. Hardware V02 defines inputs, evidence, independent stop bounds, acceptance tolerance and failure policy. No model import/forward/backward, optimizer, roster or DEV/TEST. Reserve emergency cleanup preauthorized explicitly and bounded, no wait for extra approval to terminate. Distinct A2 acceptance of actual counter/containment, instrument error bounds and custody required before A3; incomplete evidence HOLD. No A2 permission now.
A3. Separate Owner MODEL_PATH_MEASUREMENT_ADMISSION after exact A2 PASS, reviewed implementation, known actual remaining budget (including A2 charge), frozen workload list and resource projection ledger preliminary coverage. Exact paths/commands, SHA-256 of source and inputs, workload shapes/units/counts, batch, device and physical core affinity, stop/cleanup bounds, max commands, allowed files, expected outputs, task/lease receipt. Disposable full-step backward/optimizer only if explicitly authorized, scratch reset between iterations, no persisted updated parameters/no cumulative learning. Model path commands not permitted under A2. Timing contract three blocks and SLA 32+512 as V02. No scientific training, DEV or TEST. Unknown preconditions HOLD.
A4. Distinct review and Owner settlement of actual measurement evidence, resource projection, matched-compute planning; PC-R07 HOLD until accepted. No automatic next phase. ACTUAL_MATCHED_COMPUTE_VERIFICATION only later approved matched-compute runs.
 
## 3. Admission manifest fields (all UNSET until approved)
| Field | Current state |
|---|---|
| exact design commit and independent verdict | candidate pending |
| exact local checkout and managed worktree | UNVERIFIED at baseline; GitHub main verified |
| task / lease / agent / authorized execution receipt | NOT ISSUED |
| model graph/harness implementation commit and SHA-256 | NOT PRESENT IN BASELINE / UNVERIFIED |
| generator/scorer fixture hashes and TRAIN lineage | NOT MATERIALIZED |
| device / project | machine-1 / prj_d2c68ce0aa26bdd659083cb0 proposed |
| physical cores, runtime, RAM and disk availability | UNVERIFIED |
| fixed argv/cwd, allowed files, expected output, cleanup | NOT LOCKED |
| stage0 subcaps and stop reserve | 3+4+1=8 core-hour proposed per v04 |
| A2 non-model fixture manifest, independent cap proof, receipt | NOT ISSUED |
| A3 model-path manifest and A2 PASS evidence | NOT ISSUED |
| approved measurement list and per-block upper dispatch bound | NOT LOCKED |
| authorized scientific execution | FALSE |

Use Remote-MCP Core only as previously approved; no Research Adapter. No claim of API admission from a design document. Any actual future job must use correct binding, current lease, explicit task scope, source/receipt pins, and supported Core APIs; do not bypass a refusal, create alternative task to evade controls, or invent a scientific execution key. Read current Core contract before execution. If local main is stale, exact fetch/fast-forward and readback are separately required before local work. No remote execution or local synchronization in this design publication.

## 4. Owner boundary and design choices for review
Proposed choices: 3 restarted timing blocks with 2 warmup +5 measured per distinct class, stage0 calibration subcaps 1.5/1.25/.5/.5/.25, BUDGET_COST_ENVELOPE 1.25×max only for absolute budget; separate MCEE min/max+bounded instrument error with fixed overhead and integer schedules; all critical W01–W10 variation >20% HOLD; A2 900 CPU-s existing subcap (6×120+180), mandatory cleanup preauthorization; conservative cumulative output and lifetime peak resource ledger; nearest-rank p95 with censored interval/G/B/U and invalid observation rules. These refinements are Author choices, not measured evidence. These choices need independent review and are not new PRECODE scientific thresholds. If too expensive, revise measurement design before execution without altering 11 pillars, three architectures, roster sizes, or budget. No empirical timing, no claim CPU feasibility. Exact source-project Excel/raw evidence not newly available or reviewed; reference limitations inherited. Preserve 224 core-hour and all reservations. This is opening design only, not PRECODE v05, not a new experiment phase.

NEXT proposed: TRIA_STAGE0_CPU_QUALIFICATION_DESIGN_V02_FOCUSED_DISTINCT_REREVIEW — review S0-R01–R05 and preservation, no repeat of accepted v04 review. Only after review present scoped static implementation admission; A2 and A3 remain separate and locked. EXECUTION_AUTHORIZED = FALSE.
