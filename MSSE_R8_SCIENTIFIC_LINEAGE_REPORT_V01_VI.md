# TRIA — MSSE-R8 · Báo cáo thực nghiệm XOR Context Invariance & Solution Retention
05/12/2026 · Owner-executed independent experiment; Author evidence review. Không phải managed Remote-MCP job hoặc formal qualification.

## 1. Nguồn và lineage
- Exact harness `MSSE_R8_XOR_CONTEXT_RETENTION_V01.py`: `970eacf6c9ceb06710b8c71082de060fc06874eb277ffe5a43cb607d10333d42` (publication epoch24).
- Raw evidence `MSSE_R8_XOR_CONTEXT_RETENTION_EVIDENCE_V01.json`: `8c182d915acbd19de443360e05d21a4fb33d4572d4c0a76da49a0ea694ce2ffb` (555553 bytes; CAS MISSING; exact readback EOF).
- Owner log: syntax PASS, exit0, COMPLETE_R8; harness báo 10 source và 22 parent pins verified. Không independent runtime attestation; không thay thế formal E02/E03.
- R7 historical fixed-context control, không rerun. Source V04 frozen.

## 2. Phương pháp
C-binary, 1,082,792 parameters; seeds 1729/203; 64 updates/seed; batch4; AdamW và lịch warmup cosine peak .0005, final .00005; 256 presentations/seed, 64 mỗi XOR pattern, 32 mỗi unique TRAIN input. TRAIN context00/11; held-out context01/10. Mỗi update chứa complete truth table trong một context, context luân phiên 00 (odd) /11 (even). Không trộn context trong batch. Same initialization, parameters, per-pattern exposure, updates và LR match R7 (5/5 mỗi seed). Context token identity, input diversity và order cùng thay đổi; không cô lập tác động riêng từng yếu tố. Quan sát cả 16 inputs tại mọi state0..64, không feedback/selection từ probe. Gate đã khóa: 100% TRAIN/probe, cả hai intervention axes, context pair fidelity1, min signed margin>=0.05 tại mọi state48..64; checkpoint48/64 cũng phải đạt ở cả hai seed. Chỉ đo restricted binary, không native generation.

## 3. Kiểm lại bằng chứng
128/128 optimizer updates, 130/130 retention states, 2080/2080 signed margins. Tính lại XOR label, prediction correctness, margin sign, train/probe accuracy, hai axis fidelity (8 cạnh/axis), 24 context pairs, margin gate từ từng row: 0 sai lệch. Source/parent counts là báo cáo harness; hash tệp evidence đã xác minh trực tiếp.

## 4. Toàn bộ checkpoint
| Seed | Step | R7 fixed fit | R8 train | R8 probe | Min margin | Train/probe NLL | Context fidelity | Train axes | Probe axes | Gate |
|---:|---:|---:|---:|---:|---:|---|---:|---|---|---|
| 1729 | 0 | 50% | 37.5% | 75% | -1.252384 | 0.867652 / 0.647825 | 0.250000 | 0/0 | 0.5/0.5 | false |
| 1729 | 16 | 50% | 50% | 50% | -1.433666 | 0.784838 / 0.784802 | 0.500000 | 0/0 | 0/0 | false |
| 1729 | 32 | 75% | 50% | 62.5% | -0.671158 | 0.623214 / 0.629431 | 0.375000 | 0.25/0.25 | 0.25/0.25 | false |
| 1729 | 48 | 100% | 62.5% | 50% | -0.544903 | 0.680095 / 0.643066 | 0.416667 | 0.25/0.25 | 0.25/0 | false |
| 1729 | 64 | 100% | 87.5% | 75% | -0.661508 | 0.590367 / 0.575187 | 0.625000 | 0.75/0.75 | 0.5/0.5 | false |
| 203 | 0 | 50% | 25% | 62.5% | -1.232150 | 0.827849 / 0.719018 | 0.166667 | 0/0 | 0.25/0.5 | false |
| 203 | 16 | 75% | 50% | 50% | -2.664677 | 0.936869 / 0.865487 | 0.500000 | 0/0 | 0/0 | false |
| 203 | 32 | 50% | 50% | 37.5% | -0.288994 | 0.639651 / 0.662005 | 0.208333 | 0/0.5 | 0/0 | false |
| 203 | 48 | 100% | 62.5% | 87.5% | -0.677418 | 0.609420 / 0.408670 | 0.541667 | 0.5/0.5 | 0.75/0.75 | false |
| 203 | 64 | 100% | 100% | 87.5% | -0.259004 | 0.328236 / 0.381732 | 0.875000 | 1/1 | 0.75/0.75 | false |

## 5. Retention: mọi state 48..64
| Step | 1729 train/probe | Min margin | 203 train/probe | Min margin | 203 margin gate |
|---:|---|---:|---|---:|---|
| 48 | 62.5%/50% | -0.544903 | 62.5%/87.5% | -0.677418 | false |
| 49 | 50%/62.5% | -0.405489 | 62.5%/75% | -0.694824 | false |
| 50 | 62.5%/62.5% | -0.292740 | 62.5%/87.5% | -0.757602 | false |
| 51 | 50%/50% | -0.254740 | 87.5%/75% | -0.346378 | false |
| 52 | 62.5%/75% | -0.182058 | 87.5%/75% | -0.373663 | false |
| 53 | 62.5%/87.5% | -0.161966 | 87.5%/75% | -0.307801 | false |
| 54 | 87.5%/87.5% | -0.555816 | 75%/100% | -0.111786 | false |
| 55 | 87.5%/87.5% | -0.521643 | 100%/100% | 0.000019 | false |
| 56 | 87.5%/75% | -0.494574 | 100%/100% | 0.056207 | true |
| 57 | 100%/75% | -0.325789 | 75%/87.5% | -0.300951 | false |
| 58 | 100%/87.5% | -0.341493 | 87.5%/87.5% | -0.406291 | false |
| 59 | 100%/87.5% | -0.392314 | 87.5%/100% | -0.398758 | false |
| 60 | 87.5%/75% | -0.439996 | 100%/100% | 0.097042 | true |
| 61 | 87.5%/75% | -0.460223 | 100%/100% | 0.341485 | true |
| 62 | 87.5%/75% | -0.446576 | 100%/100% | 0.437839 | true |
| 63 | 87.5%/75% | -0.331169 | 100%/87.5% | -0.267233 | false |
| 64 | 87.5%/75% | -0.661508 | 100%/87.5% | -0.259004 | false |

Seed1729 TRAIN perfect at 57,58,59, never held-out perfect; max joint15/16; zero all-correct and margin-gate states. Seed203 full16/16 at55,56,60,61,62; margin gate at56,60,61,62 (4/17 late). Step55 minimum margin 0.00001919269561767578 <0.05. Mất nghiệm đúng tại57,58,59,63,64. Both checkpoint and continuous gates fail 0/2. Intermediate witness is diagnostic; not alternate acceptance.

## 6. Terminal per-context signed margins
| Seed | Context | Split | 00 | 01 | 10 | 11 | Correct |
|---:|---|---|---:|---:|---:|---:|---:|
| 1729 | 00 | TRAIN | 0.461099 | 0.093689 | 0.292041 | 0.369838 | 4/4 |
| 1729 | 11 | TRAIN | -0.661508 | 0.460758 | 0.683702 | 0.362376 | 3/4 |
| 1729 | 01 | held-out | 0.634101 | 0.487853 | 0.650728 | -0.281878 | 3/4 |
| 1729 | 10 | held-out | 0.126950 | 0.060869 | -0.027012 | 0.615901 | 3/4 |
| 203 | 00 | TRAIN | 1.123778 | 0.753832 | 0.883890 | 0.168319 | 4/4 |
| 203 | 11 | TRAIN | 1.066597 | 1.382449 | 1.258581 | 1.349031 | 4/4 |
| 203 | 01 | held-out | 1.511024 | -0.259004 | 0.522445 | 1.740900 | 3/4 |
| 203 | 10 | held-out | 1.032593 | 0.561815 | 0.853864 | 1.106567 | 4/4 |

## 7. Scientific failure localization
1729 terminal train7/8, held-out6/8; transient TRAIN acquisition followed by loss, no full held-out competence. 203 terminal train8/8, held-out7/8 (context01, task01 incorrectly predicts0); acquisition plus transient generalization over all four specified contexts, then loss of held-out solution at63/64. R7 both seeds 100% fixed-context at48/64, continuous retention 0/2; R8 both endpoint gates fail. At64 R8 context pair correctness 0.625/0.875, min margins -0.661508/-0.259004. Native accuracy0 at terminal both seeds. R8 does not establish gradient causal mediation: recorded optimizer preclip norms and representation/logit interactions are diagnostic, no direct per-pattern gradient-conflict assay in exact R8 harness. Correct context pairs require correctness, not just same prediction. No claim that logit equality, universal XOR generalization, reasoning, transfer or native generation proved. Neither architecture impossibility nor causal root attribution is supported. Two seeds, finite matched exposure, known logical patterns; hold-out only new context combinations. R8 stricter retention gate is not a post-hoc change.

## 8. Cost and closure
R8 CPU 66.890625s, wall 98.23500000000058s, peak RSS 344657920 bytes. R1–R8 cumulative CPU 1756.593750s, wall 2725.017000s; remaining 1843.406250 CPU-s, 874.983000 wall-s. Cooperative measurement, not independent hard containment.
Scientific disposition: XOR_CONTEXT_RETENTION_GATE_NOT_MET. TRANSIENT_POSITIVE_WITNESS / STABILITY_GATE_NOT_MET. K10 established scoped. Stop C-binary context extension under present exploratory budget. No R9, no R8 rerun, no parity, transfer, DEV/TEST release, formal qualification or V04 change.

## 9. Immutable parent pins
- `MSSE_MINIMAL_EXPERIMENT_C_V02.py`: `1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9`
- `MSSE_MINIMAL_EXPERIMENT_V01.py`: `665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184`
- `MSSE_R1_R6_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md`: `0d4ec7e70dbcfe833473cd0b6d27207f7c38d8f4d4b7fa1ab1a634d4019f243f`
- `MSSE_R1_R7_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md`: `c2edf2fadfac52141367a638abd70be94939f24923fd37b1d991b4bbff6e4b7a`
- `MSSE_R2_BOTTLENECK_EVIDENCE_V01.json`: `116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40`
- `MSSE_R2_BOTTLENECK_V01.py`: `992332020aae46e2b31059ea3790516f12c3b58c56f3fd23bfe96dba526122de`
- `MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json`: `6ac49b9ec93b260b471f8ec6f4aedccc04cce9ee080002103c185a8ad22fdb41`
- `MSSE_R3_OBJECTIVE_GRADIENT_V01.py`: `2bef1b9ebbce90597296f72ee06e899f04ea2652d3f0ef0e229c638a9dec66f3`
- `MSSE_R4_TWO_INPUT_EVIDENCE_V01.json`: `1656f938d8d420ca421db78ee9fadf64edb2a709b652df5f3fa432612c52bef7`
- `MSSE_R4_TWO_INPUT_V01.py`: `b08fbe82e6ab7aa715b3552b018fb2436573b6d4c101616f9a42a81f9dea52a3`
- `MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md`: `2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91`
- `MSSE_R5_XOR_CONTEXT_EVIDENCE_V01.json`: `184abd5761a70e6947229908ce1307410298e9fb652bf2511dab3a2a700f0b15`
- `MSSE_R5_XOR_CONTEXT_V01.py`: `5d61537b17033c87c1549ff47c752b7b0f2c5f3099f6db4f11a71eb4fea0f36f`
- `MSSE_R6_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md`: `f7f0437df77ad8e34bc60b45b0d86e940c63342ea1fb2e3bbdfd34afc05c1489`
- `MSSE_R6_XOR_OPTIMIZATION_EVIDENCE_V01.json`: `73adae5db3aee979a0290a17c82467e73cd6587524b14ca5d45ed40d744fe375`
- `MSSE_R6_XOR_OPTIMIZATION_V01.py`: `c6add4c72cfaab4c316e292e9c254d2ace992dea8f02d2999ff9cf5e7dec931c`
- `MSSE_R7_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md`: `01b20a4c7069268e713ae197e59f3346ce36b6d1da6a419530074710b275c30b`
- `MSSE_R7_XOR_RETENTION_EVIDENCE_V01.json`: `7fbaa6cd9b6ee79ca0ee1b943b6b98fbcecf89beff92b79b8009cc5c41f56ff1`
- `MSSE_R7_XOR_RETENTION_V01.py`: `31faa65b4ae1eb8ca8d2a5c8c03f8fc85824f2839f3c85da9e54de60150fa575`
- `MSSE_SCIENTIFIC_EVIDENCE_C_V02.json`: `c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee`
- `MSSE_SCIENTIFIC_EVIDENCE_V01.json`: `a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2`
- `docs/qualification/stage0/a1/static_review_handover.md`: `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f`
