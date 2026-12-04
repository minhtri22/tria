# TRIA — PRECODE v03 Local Publication Receipt

Date: 2026-12-04
Role: Author — Publication & Evidence Custody
Operation: TRIA_PRECODE_V03_LOCAL_REPOSITORY_PUBLICATION_AND_CUSTODY

- Device: machine-1
- Project: prj_dd41f20b9c93f19df7333ccc
- Task: tsk_3ed7c9be891ce8fae551828f
- Project kind: NON_GIT (newly created directory confirmed by Owner).
- Publication location: docs/precode/ under the registered TRIA project.
- Method: scoped path leases; file_write_cas with expected prior state MISSING; direct task_read_file full-file SHA-256 readback.
- Five source documents written and independently read back by the Author through Remote-MCP. All five readback SHA-256 values match the attached source bytes.

| File | SHA-256 |
|---|---|
| PRECODE_v02_VI.md | ff4977cdbeb3cc7d8099583965ea46f2479bc99d989ffbad6efc2c1ce9a25e41 |
| BAN_GIAO_REVIEWER_PRECODE_v02_VI.md | 40bd040fdbc1e0831443f09daaa83d6aa3f607eb80f474c9b17ca06f063d9155 |
| PRECODE_v03_VI.md | cba5407ab1ef0862169d44718a6be48824ce5a53b106cc1cc05cdc5b39613bff |
| STATISTICAL_CRITERION_LEDGER_v03_VI.md | 004fe2b62730159e09684014dd67161572448ed05246e11af5249b28fe24b860 |
| BAN_GIAO_FOCUSED_DISTINCT_REREVIEW_PRECODE_v03_VI.md | e7e63e05acab97216bd1810008cdf8b3292d8963bac028caf66a1d190873e911 |
| SHA256SUMS.txt | b6c0f79013de5a086b06d4760240903cf681cde8c46e28491ce2be8bb654a2bb |

LOCAL_DOCUMENT_PUBLICATION = PASS (five attached documents)
GITHUB_PUBLICATION = PENDING (not a Git checkout)
INDEPENDENT_REVIEW = PENDING
FEASIBILITY = HOLD
EXECUTION_AUTHORIZED = FALSE

The original Reviewer B report for v02, Excel v03 and original source-project evidence are not included in this five-document publication. Their provenance remains referenced by the published handoff; independent source access must be resolved if required. No scientific test, runner, benchmark, training, TEST opening, Git initialization, commit, push or source-project modification was performed. This receipt certifies local publication only, not acceptance of the design. Creating a NON_GIT task means the bootstrap-only in-place Git materialization API is no longer applicable; future Git setup is a separate owner-authorized operation.

Reviewer B should read the exact v03 and ledger hashes, independently adjudicate PC-R01–PC-R08, and preserve the CPU feasibility HOLD unless separately authorized evidence supports it.
