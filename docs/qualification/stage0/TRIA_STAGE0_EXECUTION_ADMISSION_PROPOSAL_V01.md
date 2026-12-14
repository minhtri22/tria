# TRIA — Stage 0 Execution Admission Proposal V01

Ngày 04/12/2026 · Author — Computational Feasibility Qualification Design
Operation: TRIA_PRECODE_V04_CPU_FEASIBILITY_QUALIFICATION_OPENING
Baseline GitHub main: 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83
Status: V01 DESIGN CANDIDATE · REVIEW PENDING · EXECUTION_AUTHORIZED = FALSE

Đọc cùng [PRECODE v04](../../precode/PRECODE_v04_VI.md), [Statistical Criterion Ledger v04](../../precode/STATISTICAL_CRITERION_LEDGER_v04_VI.md), [Reviewer B](../../precode/TRIA_PRECODE_V04_DISTINCT_REVIEWER_B_REPORT.txt) và [Acceptance Receipt](../../precode/TRIA_PRECODE_V04_GIT_PUBLICATION_AND_ACCEPTANCE_RECEIPT.md) tại exact baseline. Không sửa các tài liệu đó. Reviewer B ACCEPT_REMEDIATION_SCOPED, PC-R01–R06 và R08 PASS SCOPED, R07 query accounting PASS SCOPED nhưng CPU feasibility HOLD. Chưa chứng minh 11 trụ, chưa chọn kiến trúc. Mọi phép đo, sample và hiện thực mô tả dưới đây là đề xuất cho quyền riêng trong tương lai, không phải việc đã thực hiện.

## 1. Formal request (NOT an admission)
Owner authorized opening for documentation only. Request for now: independent review of five design documents (Q00–Q08 coverage and stop rules). Candidate has no execution key, scientific gate, task/job admission, runner, benchmark, model forward, fit or generated roster. This proposal cannot serve as executable authorization. No secret credentials in receipt.

Baseline source pins (SHA-256 from canonical custody, re-read GitHub at exact commit in opening):
- PRECODE v04 e8ce0c0914b0cd4c136de7025f14c32a3cb6c97b5c0f47c912874a00161a8595
- Statistical Ledger v04 6c53bc15a27dd34714e28c897066c1c88f85667b0cf60b599ec17ea12d787511
- Reviewer B report 7cb77e4c496ad90516fc7529e71dbb3fa0d603f29fac92f6dfa34a5c47f3f1ff
- Exact accepted Git baseline 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83.
- Candidate files: [Protocol](TRIA_STAGE0_CPU_QUALIFICATION_PROTOCOL_V01.md), [Cost ledger](TRIA_STAGE0_WORKLOAD_AND_COST_LEDGER_V01.md), [Hardware contract](TRIA_STAGE0_HARDWARE_RUNTIME_CONTRACT_V01.md), [Stop/acceptance](TRIA_STAGE0_STOP_AND_ACCEPTANCE_CRITERIA_V01.md), this proposal. Exact publication commit pinned in Author handover after readback, no circular self-hash.

## 2. Proposed future approval chain (one gate at a time)
A. Distinct design review of this V01 package, preserve v04, reject any scope expansion; no execution.
B. Owner approval of exact design and scoped static measurement harness/fixture implementation admission, if missing. Confirm no full runner or learning pipeline required; reuse first, adapt second, build only missing. Review source, verify graph and counter/containment design statically. No timing/forward/backward before separate execution authority. Baseline currently documentation only; source implementation absent from baseline, so cannot grant execution now.
C. After distinct static acceptance, Owner may approve one exact Stage0 measurement manifest containing complete paths/commands, SHA-256 of source and inputs, implementation revision, workload list, physical core affinity, process supervision/caps, working directory and output paths, permission scope, stop and cleanup rules, max number of commands, expected CPU-s upper reserve per block and all completed/remaining cost. If any preconditions unknown, do not submit. Future admission explicitly distinguish permitted metadata/contract fixtures from disposable timing operations including full-step backward/optimizer only if Owner explicitly authorizes. No real training, no retained updated weights, no optimizer updates that accumulate learning. No DEV or TEST.
D. Distinct review of measured evidence and Owner settlement. PC-R07 remains HOLD if missing proof. No automatic next phase.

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
| approved measurement list and per-block upper dispatch bound | NOT LOCKED |
| authorized scientific execution | FALSE |

Use Remote-MCP Core only as previously approved; no Research Adapter. No claim of API admission from a design document. Any actual future job must use correct binding, current lease, explicit task scope, source/receipt pins, and supported Core APIs; do not bypass a refusal, create alternative task to evade controls, or invent a scientific execution key. Read current Core contract before execution. If local main is stale, exact fetch/fast-forward and readback are separately required before local work. No remote execution or local synchronization in this design publication.

## 4. Owner boundary and design choices for review
Proposed choices: 3 restarted timing blocks with 2 warmup +5 measured per distinct class, stage0 calibration subcaps 1.5/1.25/.5/.5/.25, planning envelope 1.25×max valid block CPU/unit and variation >20% HOLD, stricter conservative pair-ratio check for matched compute planning, nearest-rank p95, conservative containment budget guard. These choices need independent review and are not new PRECODE scientific thresholds. If too expensive, revise measurement design before execution without altering 11 pillars, three architectures, roster sizes, or budget. No empirical timing, no claim CPU feasibility. Exact source-project Excel/raw evidence not newly available or reviewed; reference limitations inherited. Preserve 224 core-hour and all reservations. This is opening design only, not PRECODE v05, not a new experiment phase.

NEXT proposed: TRIA_STAGE0_CPU_QUALIFICATION_DESIGN_DISTINCT_REVIEW — review only five V01 documents and publication custody, no repeat of accepted v04 review. Only after review present scoped static implementation admission. EXECUTION_AUTHORIZED = FALSE.
