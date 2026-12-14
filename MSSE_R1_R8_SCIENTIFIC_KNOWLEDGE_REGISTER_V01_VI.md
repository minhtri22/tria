# TRIA — Sổ tri thức khoa học MSSE R1–R7
05/12/2026 · Author · Exploratory evidence register, additive worktree publication. Không phải independent acceptance.

R5 report `MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` SHA-256 `2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91`; R6 report `MSSE_R6_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` SHA-256 `f7f0437df77ad8e34bc60b45b0d86e940c63342ea1fb2e3bbdfd34afc05c1489`; R6 evidence SHA-256 `73adae5db3aee979a0290a17c82467e73cd6587524b14ca5d45ed40d744fe375`.

| ID | Tri thức có căn cứ | Evidence | Giới hạn |
|---|---|---|---|
| TRIA-K01 | Loss giảm không đủ chứng minh học quy luật | R1 true/sham A +4.69 pp, B 0; NLL cả hai giảm | Một seed, exposure16; cần contrast và probe |
| TRIA-K02 | Học giao thức đầu ra không đồng nghĩa học nội dung | R2 EOS100% cả6 arms, 0/3 full fit, true không vượt sham trên probe | Parity H4, một optimizer |
| TRIA-K03 | A/B/C có thể học COPY và NOT một bit | R3 semantic gates, native COPY3/3 | Restricted khác native; context probes, không tổ hợp mới |
| TRIA-K04 | A/B truy cập cả hai vị trí và học AND/OR | R4 19/30 semantic gates; A/B pass 4 nhiệm vụ ở cả hai objective | Majority baseline75%, kiểm intervention; không composition tổng quát |
| TRIA-K05 | Loại nuisance biến thiên không đủ để C-binary học XOR ổn định theo lịch R5 | Fixed75% step48→50% step64; varying50% cuối | Khác token identity/diversity |
| TRIA-K06 | Context invariance có thể đồng thời mất phân biệt nhãn | R5 spread1.776540→0.007380; interaction L2 11.154621→0.000552; 50% cuối | Query/logit cụ thể, không root cause |
| TRIA-K07 | C-binary có thể học đủ XOR cố định; full truth-table batch tạo lợi thế seed1729 không tăng parameters | R6 full100% step48/64, min margin4.823593, NLL0.005338, axis100%; mini50% cuối exact replay | Existence witness, train fit, seed203 không xác nhận |
| TRIA-K08 | Batch balance không đủ cho seed-stable learning; gradient agreement/cancellation không đủ cho nghiệm đúng | R6 seed203 full75% cuối; mini100% step32/48→75%; mini cuối R_g0.977534, 3/4 dot âm; seed1729 full0/6 pair âm cuối | Descriptive checkpoint gradients, không mediation hay nguyên nhân duy nhất |

## Evidence index (SHA-256)
- `MSSE_R2_BOTTLENECK_EVIDENCE_V01.json`: `116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40`
- `MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json`: `6ac49b9ec93b260b471f8ec6f4aedccc04cce9ee080002103c185a8ad22fdb41`
- `MSSE_R4_TWO_INPUT_EVIDENCE_V01.json`: `1656f938d8d420ca421db78ee9fadf64edb2a709b652df5f3fa432612c52bef7`
- `MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md`: `2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91`
- `MSSE_R5_XOR_CONTEXT_EVIDENCE_V01.json`: `184abd5761a70e6947229908ce1307410298e9fb652bf2511dab3a2a700f0b15`
- `MSSE_SCIENTIFIC_EVIDENCE_C_V02.json`: `c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee`
- `MSSE_SCIENTIFIC_EVIDENCE_V01.json`: `a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2`
- `MSSE_R6_XOR_OPTIMIZATION_EVIDENCE_V01.json`: `73adae5db3aee979a0290a17c82467e73cd6587524b14ca5d45ed40d744fe375`

R1–R5 kế thừa, không chạy lại hay independent re-adjudication. R6 thêm K07/K08. XOR_LEARNABILITY_WITNESSED_SEED_SENSITIVE_CONFIRMATION_FAILED. 0/11 formal pillars; architecture selection NONE. V04 frozen; parity/transfer/DEV/TEST/qualification locked. Chỉ tiếp tục giả thuyết stability cụ thể, hữu hạn; không tăng exposure vô hạn.


## R7 additive knowledge (không thay đổi K01–K08)

| ID | Tri thức có căn cứ | Evidence | Giới hạn |
|---|---|---|---|
| TRIA-K09 | Giảm peak LR từ 0.001 xuống 0.0005 với balanced full truth-table batch giúp cả hai seed đạt fixed XOR tại gate 48/64, nhưng không đủ cho continuous retention | R7 seed1729/203 100% step48/64, min margins cuối 1.153582/2.023252; mất nghiệm đúng ở các update giữa gate, 0/2 continuous 48–64; đúng từ55–64 | Hai seed, 4 known patterns, restricted binary; không chứng minh context invariance, native generation hoặc generalization; không kết luận LR tối ưu phổ quát |

R7 evidence `7fbaa6cd9b6ee79ca0ee1b943b6b98fbcecf89beff92b79b8009cc5c41f56ff1`; R7 report `01b20a4c7069268e713ae197e59f3346ce36b6d1da6a419530074710b275c30b`; R6 register `0d4ec7e70dbcfe833473cd0b6d27207f7c38d8f4d4b7fa1ab1a634d4019f243f`. R7 Owner-executed, không có Remote-MCP terminal event. R7 bổ sung K09, không mở formal qualification.


## R8 additive knowledge — K10 (K01–K09 preserved byte-for-byte)

| ID | Tri thức có căn cứ | Evidence | Giới hạn |
|---|---|---|---|
| TRIA-K10 | Khả năng đạt nghiệm XOR đúng trên context chưa gặp không đồng nghĩa với khả năng duy trì nghiệm ổn định. | R8 C-binary, seed203 đạt 16/16 tại 55,56,60,61,62; margin>=0.05 tại56,60,61,62. Seed1729 không có full16/16; cả hai không đạt gate checkpoint48/64 và retention48..64. | Hai seed, bốn context được xác định, all logical patterns đã train, restricted binary, 64 updates/seed; context identity/diversity/order cùng thay đổi. Không chứng minh root cause, general reasoning, native generation hoặc transfer. |

R8 evidence `8c182d915acbd19de443360e05d21a4fb33d4572d4c0a76da49a0ea694ce2ffb`; R8 report `8907479d35f57385c0e1c7f90b0fcb90ff5a615d7d9bcf20efe06fccf1ab7652`; R7 register `c2edf2fadfac52141367a638abd70be94939f24923fd37b1d991b4bbff6e4b7a`; R8 harness `970eacf6c9ceb06710b8c71082de060fc06874eb277ffe5a43cb607d10333d42`.

Owner-executed independent experiment; không có managed job receipt. R8 complete, 130 states/2080 margins checked; transient positive witness, stability gate not met. Cumulative CPU1756.593750s; wall2725.017000s; remaining CPU1843.406250s/wall874.983000s. Close C-binary context extension within current exploratory budget. Không R9, không rerun, V04 frozen, parity/transfer/formal qualification/DEV/TEST locked. Không root-cause certification.
