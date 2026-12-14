# TRIA_CANONICAL_REPOSITORY_RECOVERY_AND_SCIENTIFIC_KNOWLEDGE_SETTLEMENT_V01

> **CP195 update (2026-12-14):** raw replica PASS_SCOPED — all 4,790 CP194 inventory paths covered by 721 verified Git paths and 4,069 verified release archive members. Distinct reviewer acceptance and merge remain pending; K3 locked. [Current custody disposition](../governance/RAW_REPLICA_ACCEPTANCE_V01.md). CP194 statements below are historical.


Owner approved 2026-12-14. Recovery branch kế thừa Stage0 A1 commit c17538e691d608d9c0f32582fc5d0a7b179deed8. Main gốc 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83 không thay đổi.

## Acceptance gates

| Gate | Kết quả |
|---|---|
| R01 recursive inventory SHA-256 | PASS_SCOPED 4.790/4.790 worktree files, 3.112.522.975 byte; 15 partitions; exclusions recorded |
| R02 source publication | PASS_SCOPED 706/706 files, 148/148 Python, 12/12 weight paths, no collisions |
| R03 lineage | PASS_SCOPED 25/25 SHA-256 + 80/80 exact IDs; no re-adjudication |
| R04 raw replica | HOLD: 721 original files verified GitHub replica; 4069 original files not yet verified replica; no separate storage target selected |
| R05 timeline / checkpoints | PASS_SCOPED major scientific milestones, CP193 preserved / CP194 saved; full event-by-event 193 checkpoints not restored |
| R06 restore | PASS_SCOPED 739 unique files rehashed from clean Git clone, 25 qualification pins, no execution; full raw restoration NOT_RUN |
| R07 distinct acceptance | PENDING |
| R08 merge | LOCKED |

## Rules

- Scientific lineage append-only, original dispositions and scope unchanged; no technical/infra errors in scientific register.
- Code and manifests on GitHub, large raw evidence separately in immutable custody; manifest is not a backup. Select a separate durable storage target before uploading full raw payload.
- Retain legacy file paths and frozen artifacts. No rewrite history, force push or auto merge.
- No API credentials, tokens, Git internals, caches or unrelated files in repository.
- Record source commit/hash before admission; terminal and manifest after execution; readback, distinct review and scientific settlement before next operation. No full-domain K3 admission until recovery acceptance and Owner decision.

## Technical custody

First whole-tree hash job stopped safely at inventory deadline (rjob_f497e79cd2c3856f14a1d1a10741cc0a); partitioned inventory completed once under new bounded scope (rjob_0282d2dc4a906909b96ce9ec8e47c5e9, event 6896). Source publication event 9f562465c9b8065fd9a5100f980039edbaefe764; non-UTF8 stdout excluded in first pass, exact binary added in custody pass. Clean Git restore job rjob_1c0976cd0f0088cc5f9c711b5b315731 event 6898, commit 65e8ccc34e23efe9b19f7870ad64a993f1da1262. All raw evidence retained, no model calls, LP or weight updates. CP194 operational checkpoint readback exact.

## Next action

TRIA_RAW_EVIDENCE_REPLICA_AND_DISTINCT_RECOVERY_ACCEPTANCE_V01. Do not run K3 or redo completed static qualification.
