# TRIA — MSSE-R6: Báo cáo thực nghiệm ổn định tối ưu XOR và xung đột gradient
05/12/2026 · Author · Exploratory, không phải formal qualification.

## 1. Câu hỏi và phương pháp
Kiểm tra liệu cân bằng thành phần từng batch có giúp C-binary học XOR ổn định. Bốn input cố định R5, hai token trung tính 32,32, V04 và 1.082.792 parameters giữ nguyên. AdamW, LR 0.001, warmup cosine 64 updates, batch4, gradient clipping như R5. Mini dùng chính xác lịch shuffle R5 trên 8 row IDs (4 input lặp hai lần); full chứa đúng 00,01,10,11 mỗi update. Cùng 256 presentations, 64 mỗi pattern, 64 optimizer updates; cùng initial hash trong seed. Khác thành phần và thứ tự batch, không phải batch size, không matched compute. Fixed probe trùng train input: fit, không holdout. Gradient binary CE riêng từng pattern, unclipped, không cập nhật weights, tại 0/16/32/48/64. R_g=norm(sum g)/sum norm(g); 6 pair cosines; dot với mean gradient là hướng giảm loss cục bộ, không phải AdamW update thực tế. Gate R5 tại cả 48 và64: truth table 100%, 2 axis fidelity 100%, min signed margin >=0.05. Seed203 chỉ mở khi seed1729 có arm đạt gate; cả hai arm xác nhận. Không đổi gate, không chọn checkpoint hậu nghiệm, không retry.

## 2. Lineage
Task `tsk_bf304825fea617d4e5ab1d53`; base `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912`; V04 handover `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f`; parent epoch18, execution epoch19, publication epoch20. 10/10 source và 14/14 parent pins được kiểm trên byte trước training. R5 report là parent trực tiếp.

| Parent artifact | SHA-256 |
|---|---|
| `MSSE_MINIMAL_EXPERIMENT_C_V02.py` | `1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9` |
| `MSSE_MINIMAL_EXPERIMENT_V01.py` | `665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184` |
| `MSSE_R2_BOTTLENECK_EVIDENCE_V01.json` | `116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40` |
| `MSSE_R2_BOTTLENECK_V01.py` | `992332020aae46e2b31059ea3790516f12c3b58c56f3fd23bfe96dba526122de` |
| `MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json` | `6ac49b9ec93b260b471f8ec6f4aedccc04cce9ee080002103c185a8ad22fdb41` |
| `MSSE_R3_OBJECTIVE_GRADIENT_V01.py` | `2bef1b9ebbce90597296f72ee06e899f04ea2652d3f0ef0e229c638a9dec66f3` |
| `MSSE_R4_TWO_INPUT_EVIDENCE_V01.json` | `1656f938d8d420ca421db78ee9fadf64edb2a709b652df5f3fa432612c52bef7` |
| `MSSE_R4_TWO_INPUT_V01.py` | `b08fbe82e6ab7aa715b3552b018fb2436573b6d4c101616f9a42a81f9dea52a3` |
| `MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91` |
| `MSSE_R5_XOR_CONTEXT_EVIDENCE_V01.json` | `184abd5761a70e6947229908ce1307410298e9fb652bf2511dab3a2a700f0b15` |
| `MSSE_R5_XOR_CONTEXT_V01.py` | `5d61537b17033c87c1549ff47c752b7b0f2c5f3099f6db4f11a71eb4fea0f36f` |
| `MSSE_SCIENTIFIC_EVIDENCE_C_V02.json` | `c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee` |
| `MSSE_SCIENTIFIC_EVIDENCE_V01.json` | `a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2` |
| `docs/qualification/stage0/a1/static_review_handover.md` | `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f` |

## 3. Toàn bộ checkpoint measurements
| Seed | Arm | Step | Accuracy | Binary NLL | Min signed margin | Fidelity x1/x2 | Gate | Mean cosine | Negative pair fraction | R_g |
|---:|---|---:|---:|---:|---:|---|---|---:|---:|---:|
| 1729 | mini | 0 | 50.00% | 0.775734 | -0.677976 | 50.00%/0.00% | NO | -0.129759 | 66.67% | 0.420190 |
| 1729 | mini | 16 | 50.00% | 0.708521 | -0.623356 | 0.00%/0.00% | NO | -0.317801 | 66.67% | 0.329114 |
| 1729 | mini | 32 | 50.00% | 0.707431 | -0.367966 | 0.00%/0.00% | NO | -0.333066 | 66.67% | 0.178262 |
| 1729 | mini | 48 | 75.00% | 0.573783 | -0.462690 | 50.00%/50.00% | NO | -0.305699 | 66.67% | 0.129245 |
| 1729 | mini | 64 | 50.00% | 0.919856 | -1.333547 | 0.00%/0.00% | NO | -0.299319 | 66.67% | 0.250031 |
| 1729 | full | 0 | 50.00% | 0.775734 | -0.677976 | 50.00%/0.00% | NO | -0.129759 | 66.67% | 0.420190 |
| 1729 | full | 16 | 50.00% | 0.720544 | -0.780421 | 0.00%/0.00% | NO | -0.316012 | 66.67% | 0.355072 |
| 1729 | full | 32 | 25.00% | 0.892979 | -1.492880 | 0.00%/0.00% | NO | -0.230251 | 66.67% | 0.362616 |
| 1729 | full | 48 | 100.00% | 0.018993 | 3.574263 | 100.00%/100.00% | PASS | 0.064801 | 33.33% | 0.567504 |
| 1729 | full | 64 | 100.00% | 0.005338 | 4.823593 | 100.00%/100.00% | PASS | 0.199960 | 0.00% | 0.635354 |
| 203 | mini | 0 | 50.00% | 0.826569 | -1.640252 | 0.00%/50.00% | NO | -0.261124 | 66.67% | 0.353057 |
| 203 | mini | 16 | 50.00% | 0.686354 | -0.461178 | 0.00%/50.00% | NO | -0.303066 | 66.67% | 0.150126 |
| 203 | mini | 32 | 100.00% | 0.437444 | 0.256634 | 100.00%/100.00% | PASS | -0.272280 | 66.67% | 0.272981 |
| 203 | mini | 48 | 100.00% | 0.224449 | 0.746396 | 100.00%/100.00% | PASS | -0.089631 | 66.67% | 0.490170 |
| 203 | mini | 64 | 75.00% | 1.231327 | -4.901976 | 50.00%/50.00% | NO | -0.135901 | 50.00% | 0.977534 |
| 203 | full | 0 | 50.00% | 0.826569 | -1.640252 | 0.00%/50.00% | NO | -0.261124 | 66.67% | 0.353057 |
| 203 | full | 16 | 50.00% | 0.673730 | -0.102937 | 50.00%/0.00% | NO | -0.318106 | 66.67% | 0.108097 |
| 203 | full | 32 | 50.00% | 0.856257 | -1.468010 | 0.00%/0.00% | NO | -0.326962 | 66.67% | 0.341830 |
| 203 | full | 48 | 50.00% | 0.721816 | -0.672727 | 0.00%/0.00% | NO | -0.295997 | 66.67% | 0.305754 |
| 203 | full | 64 | 75.00% | 0.680276 | -0.512973 | 50.00%/50.00% | NO | -0.303903 | 66.67% | 0.199922 |

| Seed | Arm | Balanced unique batches | Stable gate | Max margin drift 48→64 |
|---:|---|---:|---|---:|
| 1729 | mini | 14/64 | false | 1.322117 |
| 1729 | full | 64/64 | true | 2.614480 |
| 203 | mini | 26/64 | false | 6.444643 |
| 203 | full | 64/64 | false | 1.354121 |

R5 fixed replay: initial hash MATCH=true, final hash MATCH=true, max margin delta=0.

## 4. Per-pattern signed margin và gradient conflict
Signed margin=(2*y−1)*(z129−z128). Dương là đúng. Thứ tự 00/01/10/11.
| Seed | Arm | Step | 00 | 01 | 10 | 11 |
|---:|---|---:|---:|---:|---:|---:|
| 1729 | mini | 0 | -0.670386 | 0.591701 | -0.677976 | 0.457126 |
| 1729 | mini | 16 | 0.684572 | -0.455980 | -0.623356 | 0.632141 |
| 1729 | mini | 32 | 0.359941 | -0.338090 | -0.367966 | 0.358039 |
| 1729 | mini | 48 | 0.485100 | -0.462690 | 0.779235 | 0.466643 |
| 1729 | mini | 64 | 0.124721 | -1.333547 | -0.542883 | 0.488997 |
| 1729 | full | 0 | -0.670386 | 0.591701 | -0.677976 | 0.457126 |
| 1729 | full | 16 | 1.106071 | -0.780421 | -0.518591 | 0.556746 |
| 1729 | full | 32 | 1.257128 | -0.377789 | -0.065043 | -1.492880 |
| 1729 | full | 48 | 4.533442 | 3.574263 | 4.555249 | 3.591689 |
| 1729 | full | 64 | 5.259851 | 6.188744 | 5.094237 | 4.823593 |
| 203 | mini | 0 | -1.640252 | -0.288715 | 1.303743 | 0.707583 |
| 203 | mini | 16 | 0.458612 | 0.569855 | -0.304859 | -0.461178 |
| 203 | mini | 32 | 1.266965 | 0.371541 | 0.256634 | 0.697473 |
| 203 | mini | 48 | 1.780703 | 1.749712 | 0.746396 | 1.542668 |
| 203 | mini | 64 | 5.529883 | 5.297800 | 4.961452 | -4.901976 |
| 203 | full | 0 | -1.640252 | -0.288715 | 1.303743 | 0.707583 |
| 203 | full | 16 | -0.102937 | 0.113598 | -0.016840 | 0.175119 |
| 203 | full | 32 | 0.943017 | -0.451266 | -1.468010 | 0.492911 |
| 203 | full | 48 | 0.159388 | -0.672727 | -0.252010 | 0.841148 |
| 203 | full | 64 | 0.088122 | 0.129659 | 0.541912 | -0.512973 |

Cosine 6 cặp tại step64 (00–01, 00–10, 00–11, 01–10, 01–11, 10–11):
| Seed | Arm | 6 cosines | Negative mean-alignment count | Mean gradient norm |
|---:|---|---|---:|---:|
| 1729 | mini | -0.801682, -0.883022, 0.881354, 0.759939, -0.754223, -0.998278 | 2 | 2.741233 |
| 1729 | full | 0.024847, 0.048319, 0.207111, 0.677288, 0.112396, 0.129799 | 0 | 0.072661 |
| 203 | mini | 0.056328, 0.047454, -0.021387, 0.650789, -0.591324, -0.957265 | 3 | 5.726938 |
| 203 | full | -0.843557, -0.814649, 0.764792, 0.804367, -0.796062, -0.938308 | 2 | 2.046713 |

## 5. Phân xử khoa học
Seed1729 full đạt 100% step48/64, min margin cuối 4.823593, NLL 0.005338, cả hai axis 100%; mini tái lập R5 50% cuối. Đây là existence witness về khả năng học XOR của C-binary và tác động can thiệp batch trên seed này. Seed203 full 50% step48, 75% step64; mini 100% step32/48 rồi 75% cuối. Cả hai fail stable gate. Chỉ 1/4 arm-seed đạt gate; full confirmation thất bại, không có lịch đạt cả hai seed. Gradient seed1729 full mean cosine −0.129759→+0.199960, cuối 0/6 cặp âm, R_g 0.635354; mini cuối 4/6 âm, R_g 0.250031. Seed203 mini cuối R_g 0.977534 dù sai pattern11 và 3/4 gradient dot âm với mean. Seed203 mini step32 đạt accuracy100% dù 4/6 cặp âm. Do đó conflict thấp hay R_g cao không bảo đảm nghiệm đúng; không chứng minh mediation hoặc nguyên nhân duy nhất. Chỉ fit truth table đã học, không chứng minh native, context invariance, generalization hay formal T03/T05. Không chọn seed/checkpoint thuận lợi để PASS.

## 6. Chi phí và evidence
R6 135.625 process CPU-s, 181.875 wall-s, peak RSS 363929600 bytes. 4 arms, 256 optimizer updates, 1024 presentations. Tổng R1–R6 1651.750 CPU-s / 3600; 2575.532 wall-s / 3600; còn 1948.250 CPU-s và 1024.468 wall-s. Process accounting khám phá, không thay E02/E03. Không retry. Job `rjob_2c161bfe5143e856b3db309ce87fbad4`; terminal event 6164, exit0 SUCCEEDED. Harness `MSSE_R6_XOR_OPTIMIZATION_V01.py` SHA-256 `c6add4c72cfaab4c316e292e9c254d2ace992dea8f02d2999ff9cf5e7dec931c`; evidence `MSSE_R6_XOR_OPTIMIZATION_EVIDENCE_V01.json` SHA-256 `73adae5db3aee979a0290a17c82467e73cd6587524b14ca5d45ed40d744fe375` (EOF).

## 7. Disposition
XOR_LEARNABILITY_WITNESSED_SEED_SENSITIVE_CONFIRMATION_FAILED. Bảo toàn kết quả dương; không tuyên bố seed-stable XOR. Không dừng C vì bất khả học (đã có phản ví dụ), nhưng không tiếp tục lịch hiện tại như phương án đáng tin. Nếu tiếp tục, chỉ một phép thử causal stability với learning-rate schedule được khóa trước, full-batch cân bằng, cùng exposure, đối chứng R6 hiện hữu; cả hai seed qua gate; không sweep hoặc chọn hậu nghiệm. Nếu thất bại, dừng nhánh C-binary trong ngân sách hiện tại. Không thực thi thêm tại lượt R6.
A1 CLOSED PASS SCOPED; formal E02/E03 HOLD; EXECUTION_AUTHORIZED=FALSE (formal); 0/11 formal pillars; architecture selection NONE; parity/transfer/DEV/TEST locked.
