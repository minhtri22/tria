# TRIA — A1 Admission Prerequisite Reconciliation V01

Operation: TRIA_STAGE0_A1_ADMISSION_PREREQUISITE_SETTLEMENT
Role: Author — Static Admission Prerequisite Reconciliation
Exact Owner Receipt parent: 0d168f45a401711ac585c2b20ffcdfa791cce064
Owner Receipt Git blob: 1735b5ac3edc739d2c6855e07affd9e9fdd7dcd5
Final Design Settlement: 94579f7ef0cff9a828be3a57201b810efea4a2c2
Canonical main: 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83
Owner scope approval A1-01–06 preserved. Owner approved consideration of 3600 CPU-s; not evidence of consumed CPU or final activation. No code, fixture execution, benchmark, training, DEV/TEST or main update.

## 1. Reconciliation verdict
| Gate | Evidence | Disposition |
|---|---|---|
| P01 exact remote source | GitHub main and review/stage0-a1-scoped-admission directly read at expected commits; parent diff one added receipt, zero edits/deletions; exact Owner Receipt read and blob matched | PASS SCOPED |
| P02 source inventory | recursive tree non-truncated 31 blobs: 30 documents plus .gitattributes, no src/ or docs/qualification/stage0/a1/ files | PASS SCOPED on exact GitHub tree only |
| P03 local custody | registered GIT prj_d2c68ce0aa26bdd659083cb0 ACTIVE, machine-1 dev_dd73ebfa742f468f2d212bade88c175b ONLINE, binding generation 1, active tasks 0 at read | binding verified; local HEAD, cleanliness, exact commit object and managed worktree UNVERIFIED |
| P04 prior CPU ledger | reviewed receipt and available prior conversation evidence; no attributable Stage0 contract/data actual CPU sum or conservative upper bound verified | HOLD UNKNOWN |
| P05 finite A1 allowance | 3600 CPU-s candidate, unchanged six package ceilings; arithmetic conditional on prior cost | PASS arithmetic only; ratification and accounting activation pending |
| P06 exact file/operation allowlist | section 3 finite candidate roster, all absent at exact remote parent | locked candidate boundary; no source write authority |
| P07 static resource enforcement | no current verified bounded accounting/containment proof for machine-side operations; no A2 fixture may be run to establish it under A1 | HOLD |
No current task-scoped exact readback exists for a managed worktree of this receipt. Available Core status does not prove HEAD or resource spend. Do not create/claim a task or perform a machine-side command to bypass missing preconditions. Previous historical local bootstrap transcript is not evidence for latest exact successor. No new remote task/job, no local sync or command execution, no assumption that all prior spending is zero.

## 2. Budget reconciliation
Contract/data cap 10800 CPU-s. A1 proposed maxima A1-01=300, A1-02=600, A1-03=1000, A1-04=700, A1-05=600, A1-06=400; sum 3600. Preserve at least 3600 for remaining contract/data obligations. Required C_prior + 3600 + 3600 <= 10800. C_prior UNKNOWN, required verified upper bound <=3600. Accept attributable prior ledger or Owner statement supported by bounded work records, distinguishing measured and conservative upper estimates; include all relevant preparation, file operations and failures; no unsupported zero. Prior cost before activation includes any additional machine-side preflight work if chargeable. No new allocation; no borrowing calibration/reserve. Per package charge actual, upper bound remaining authorized operations and reserved cleanup, no double count. 8/224 core-hour, 900 CPU-s shared A2/A3 unchanged. If insufficient evidence or cap, HOLD. No minimum spend or automatic carryover.

## 3. Exact file allowlist (candidate, deny by default)
Author chooses a finite minimal roster within Owner-approved roots; Python filenames are proposed source organization, not dependency selection or implementation. All 20 paths are new at exact parent. Each is allowed only if needed after reuse assessment; not a mandatory file creation quota. No extra package __init__, CI, root config, full runner, deployment, scientific output, generated roster or dependency install. If additional source path or different language becomes necessary, stop affected package and obtain targeted approval. A1-01 must first record exact approved dependency/reuse pins and check compatibility of this roster without importing code; no reuse from external project absent explicit permission. Source-level definitions only; no import-time work.
| Work package | Exact path |
|---|---|
| A1-01 | `docs/qualification/stage0/a1/source_inventory.md` |
| A1-01 | `docs/qualification/stage0/a1/dependency_lock_proposal.md` |
| A1-02 | `src/tria_stage0/accounting/cpu_accounting.py` |
| A1-02 | `src/tria_stage0/fixtures/non_model/fixture_definitions.py` |
| A1-02 | `docs/qualification/stage0/a1/containment_contract.md` |
| A1-03 | `src/tria_stage0/graphs/common.py` |
| A1-03 | `src/tria_stage0/graphs/attention.py` |
| A1-03 | `src/tria_stage0/graphs/recurrent.py` |
| A1-03 | `src/tria_stage0/graphs/modular.py` |
| A1-03 | `src/tria_stage0/measurement/path_primitives.py` |
| A1-03 | `docs/qualification/stage0/a1/graph_static_parity.md` |
| A1-04 | `src/tria_stage0/fixtures/train_only/definitions.py` |
| A1-04 | `src/tria_stage0/fixtures/train_only/oracle.py` |
| A1-04 | `src/tria_stage0/fixtures/train_only/scorer.py` |
| A1-04 | `docs/qualification/stage0/a1/workload_coverage.md` |
| A1-05 | `docs/qualification/stage0/a1/measurement_manifest_candidate.md` |
| A1-05 | `docs/qualification/stage0/a1/resource_projection_ledger.md` |
| A1-05 | `docs/qualification/stage0/a1/cpu_cost_ledger.md` |
| A1-06 | `docs/qualification/stage0/a1/static_review_handover.md` |
| A1-06 | `docs/qualification/stage0/a1/a2_admission_proposal.md` |
Operations allowed only AFTER active A1 receipt and managed worktree authority: read-only metadata/tree/text inventory within approved project and exact approved dependency source; author text/static source in these paths; bounded file creation (expected missing CAS), edit only newly admitted A1 files by exact SHA CAS under path lease; raw readback/hash; manual graph/shape/parameter arithmetic and static review; additive publication on new A1 review branch, no main update. Exact source pin and readback before each write. No shell/job dispatch, dependency install, build, compile, import, test, model initialization, forward/backward, optimizer, fixture execution, scientific data generation, network execution, training, benchmark, DEV/TEST. No modification of baseline, other project, existing branch or root settings. Any runtime proof remains HOLD until separately approved A2/A3. Existing runtime/source may be read only with confirmed authorization; no arbitrary system exploration.
This allowlist locks scope for subsequent ratification, not permissions. Before activation must bind receipt hash/commit, exact GIT worktree/base authority, finite budget and stop bounds, permitted operations and roster, with A1-01 reuse audit prerequisite to A1-02–06. No full model runner.

## 4. Remaining evidence (single prerequisite settlement, no repeat design)
E01: Owner-provided existing local readback or authorized read-only custody evidence for TRIA-GIT on Machine-1: checkout root, actual HEAD, branch/ref, clean/dirty state, presence of exact approved admission ancestor, managed worktree binding and intended exact base. Local main need not be fast-forwarded to design review branch. Do not assume object present or create worktree while HOLD. No mutation/checkout/fetch in this operation.
E02: attributable prior contract/data CPU ledger or bounded Owner custody statement, covering relevant Stage0 machine-side preparation and failures, with evidence and total/upper bound. No requirement to redo past work or benchmark. E01/E02 alone do not grant active lease.
E03: reconcile existing authority and bounded file-operation CPU accounting/cleanup evidence without running A2; confirm exact finite allowance and file roster with Owner. If the required evidence cannot be established from existing records, remain HOLD, not a workaround or duplicate operation.

## 5. Disposition
OWNER_SCOPE_APPROVAL = RECEIVED
GITHUB_CUSTODY = PASS_SCOPED
LOCAL_EXACT_CUSTODY = UNVERIFIED
CONTRACT_DATA_PRIOR_CPU = UNKNOWN
A1_ALLOWLIST = LOCKED_CANDIDATE (20 paths)
A1_ALLOWANCE = PROPOSED_3600_CPU_S
A1_ACTIVATION = HOLD_ACTIVATION_PREREQUISITES
A1_IMPLEMENTATION_STARTED = FALSE
A1_ADMISSION_AUTHORIZED = FALSE
A2_FIXTURE_AUTHORIZED = FALSE
A3_MEASUREMENT_AUTHORIZED = FALSE
EXECUTION_AUTHORIZED = FALSE
PC_R07_CPU_FEASIBILITY = HOLD
Stage0 OPEN, PRECODE formal closeout LOCKED, Stage1 UNOPENED. No new design revision, no training/DEV/TEST, no fast-forward main.
Next: continue SAME prerequisite settlement only on missing E01–E03, ratify allowance and exact file/operation boundary; then separate activation receipt if all gates satisfied. No repeated source design review or new science.

Reuse first — Adapt second — Build only what is missing.
Remember — Route — Compose — Learn — Transfer — Think.
