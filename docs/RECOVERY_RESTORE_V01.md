# TRIA — phục hồi có giới hạn

> **CP195 update (2026-12-14):** raw replica PASS_SCOPED — all 4,790 CP194 inventory paths covered by 721 verified Git paths and 4,069 verified release archive members. Distinct reviewer acceptance and merge remain pending; K3 locked. [Current custody disposition](../governance/RAW_REPLICA_ACCEPTANCE_V01.md). CP194 statements below are historical.


## Exact recovery baseline

Commit `65e8ccc34e23efe9b19f7870ad64a993f1da1262`, private repository minhtri22/tria, branch recovery/canonical-tria-v01. Clone sạch --no-checkout, depth=1, then git cat-file --batch checked SHA-256 against original pins. Receipt: [clean Git restore](../evidence/recovery/clean_git_restore_receipt_v01.json).

## Restore instructions (no execution)

1. Fetch exact commit from private repository into an approved separate workspace, not the original Machine-1 worktree.
2. Read [source manifest](../evidence/recovery/source_publication_manifest_v01.json) and [qualification custody manifest](../evidence/recovery/qualification_custody_manifest_v01.json); verify path, bytes, SHA-256 before using files. Preserve raw byte content (no line-ending conversion). The clean clone proof validates Git blobs, not a model runtime.
3. Verify 25 qualification pins from terminal and exact runner SHA-256. Do not run runner without separately approved qualification or science admission.
4. Read [full inventory terminal](../evidence/recovery/hash_partitions_v01/terminal.json) and verify each of 15 partition manifests. Restore other files from an independently verified raw replica, when available, using exact original paths and SHA-256.
5. Verify 4.790 original file paths and hashes after full restore. Until every path has a verified replica, full disaster recovery is HOLD.

721 original worktree files have verified GitHub replica (6.071.001 byte); 4.069 files / 3.106.451.974 byte not yet verified in GitHub. No claim other external replicas are absent. No scientific execution performed in restore. Full checkpoint-event history and owner-only historical artifacts outside worktree are not certified by this package.
