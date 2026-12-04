# TRIA — A1 Static Implementation Admission Proposal V01

Operation proposed: TRIA_STAGE0_A1_STATIC_IMPLEMENTATION_ADMISSION
Role proposed: Author — Minimal Static Qualification Implementation
Status: PROPOSAL ONLY — A1_LOCKED — EXECUTION_AUTHORIZED = FALSE
Exact design settlement 63e44dcc5055947b1ada16911b5753f09ce64985; canonical main 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83.
Bind [Final Design Acceptance Receipt](TRIA_STAGE0_DESIGN_FINAL_OWNER_ACCEPTANCE_RECEIPT_V01.md), [Final Reviewer B report](TRIA_STAGE0_DESIGN_V02_SINGLE_RESIDUAL_FINAL_DISTINCT_ACCEPTANCE_REPORT.txt) SHA-256 54bc429d36e547d37431a69e98fcb1b8f16b9edd0f3e16c2f6c8f5843502ccac, and Addendum SHA-256 18a45270c492e20b3c8a810d7dc305f6ca8fcfedd242df71febd1dd78b86debc. Reviewer verdict STAGE0_DESIGN_V02_RESIDUAL_ACCEPTED_SCOPED, 5/5 findings and 9/9 design obligations PASS SCOPED. This document does not authorize any implementation or execution.

## 1. Purpose and narrow scope
A1 is static source/contract preparation for future A2 and A3, not a full runner, training pipeline or feasibility experiment. Reuse first: inventory existing CPU runtime, measurement mechanisms, graph components, codecs, oracle/scorer and fixture sources available under authorized exact checkout; adapt only if contract parity can be demonstrated; build only missing minimal parts. No assumption existing source is available. On later explicit Owner approval, create isolated worktree/branch at exact accepted design package, restrict writes to approved paths and source inventory. Pin source/dependency versions and document missing or unsuitable components. Do not modify canonical PRECODE, V02 or addendum. If local checkout or authorized scope cannot be established, HOLD. No fast-forward main.

## 2. Proposed work packages and deliverables (static only)
| ID | Scope | Static acceptance evidence |
|---|---|---|
| A1-01 | Exact source custody and reuse audit | Git pins, read-only inventory, reuse/adapt/build decision matrix, path allowlist, dependency lock proposal |
| A1-02 | Minimal non-model measurement fixture source and counter/containment contract | Existing OS/runtime mechanism inventory, independent pre-dispatch containment and bounded stop/cleanup design, source-level accounting and counter semantics, fixture definitions, no run |
| A1-03 | Minimal A/B/C CPU graph and measurement-path source if absent | Static parameter/tensor/FP32/shape/optimizer-state parity ledger; no model initialization, forward/backward, training loop or model run; no persisted learned weights |
| A1-04 | Minimal TRAIN-only fixture/oracle/scorer definitions and W01–W10 workload map | Static schema, deterministic input definitions, independent scorer/oracle source boundaries, expected hand-worked cases, no generated scientific roster or execution |
| A1-05 | Measurement manifest candidates and resource ledgers | Exact proposed paths, hashes, strata, units, inclusion/exclusion, 3×(2+5), SLA 32+512, CPU/RAM/storage lifetime, resource accounting and unresolved bounds; no command execution |
| A1-06 | Static review handover | Additive diff, raw source hashes, dependency pins, per-obligation evidence, budget ledger, explicit HOLDs, exact A2 proposal only; independent static review required |

A1-03 limited to isolated graph and measurement primitives needed for cost qualification; no general orchestration/training runner, checkpoint learning, evaluation pipeline or deployment. Static review inspects source and manually derived algebra/shape/parameter counts only. No import/run, compile/build, test suite, benchmark, fixture execution, model forward/backward, optimizer update, DEV/TEST access or scientific data generation under this proposed A1. If any required proof needs execution, record pending and route to separate A2/A3 admission; never simulate a PASS. No dependency installation or remote job without separate explicit authority. Source artifacts/commands only for future review; not executable authorization.

## 3. Budget and admission boundaries
No new allocation. A1 machine-side static preparation, inventory and packaging charges against existing Stage0 contract/data 3 core-hour = 10800 CPU-s, not extra 3h. Before A1 approval identify actual already charged amount, remaining cap, exact permitted operations, accounting method and stop bounds; unknown remaining or unbounded work HOLD. Reserve unspent for later contract/data obligations; propose exact A1 suballocation only after inventory and Owner review, do not assume full 10800 available. A1 approval must bind a finite scope and resource budget; no automatic A2 or A3. Calibration 4h, reserve 1h, program 224h unchanged. A2 shared startup/counter subcap 900 CPU-s inclusive A3 remaining overhead; no double spend. A2 requires separate exact manifest, independently established initial hard containment, no-model-only fixture permission and separate acceptance. A3 requires A2 PASS and another explicit admission, complete measurement coverage and actual remaining budget. No CPU feasibility verdict before A4 independent review and Owner settlement.

## 4. Proposed Owner approval prerequisites
Owner must explicitly approve exact proposal commit/hash, A1 scope/path list, target repo and managed worktree binding, authorized static operations, exact finite CPU allowance and cost accounting, stop condition, deliverables and independent reviewer handoff. All of those specific admission fields are NOT ISSUED now. No substitute for actual task authorization. Missing local custody or available components → HOLD before mutation. If new code requires more than minimal scope, submit targeted change proposal first. No alternate route to bypass authority. No force push, no main update. Future artifacts are separately reviewed before any non-model fixture runs.

A1 exit: independent static evidence review with exact source and fixture-definition hashes, pass/hold per A1-01–06, unresolved actual measurements marked unknown; proposal for A2 submitted for Owner consideration only. No claim of graph execution parity or counter qualification from static evidence. Scientific thresholds/workloads and both ledgers preserved. No PRECODE v05.
 
A1_ADMISSION_AUTHORIZED = FALSE
A2_FIXTURE_AUTHORIZED = FALSE
A3_MEASUREMENT_AUTHORIZED = FALSE
EXECUTION_AUTHORIZED = FALSE
