# TRIA — MSSE-R7 · Báo cáo thực nghiệm XOR Solution Retention & Optimization Dynamics
05/12/2026 · Owner-executed independent experiment; Author evidence review. Không phải Remote-MCP job, không phải formal qualification.

## 1. Phương pháp và lineage
Exact harness `MSSE_R7_XOR_RETENTION_V01.py` SHA-256 `31faa65b4ae1eb8ca8d2a5c8c03f8fc85824f2839f3c85da9e54de60150fa575`. Uploaded owner evidence `MSSE_R7_XOR_RETENTION_EVIDENCE_V01.json` SHA-256 `7fbaa6cd9b6ee79ca0ee1b943b6b98fbcecf89beff92b79b8009cc5c41f56ff1` (exact readback). 10 source và 18 parent pins được harness báo xác minh; chưa có independent execution attestation. R6 full-batch historical control; C-binary, 1.082.792 parameters, 64 updates/seed, 256 presentations/seed, 64 mỗi pattern; LR peak 0.0005 (0.5x R6), same AdamW/warmup cosine/clipping, seed1729/203. Initial weight, dataset, order, parameters, exposure matches reported 5/5 per seed. No rerun. Fixed probe trùng input train; chỉ fit. Gate locked trước execution: 48/64 truth table 100%, cả hai axis 100%, min margin>=.05. Observe 65 states mỗi seed, không adaptive selection.

## 2. Toàn bộ checkpoint
| Seed | Step | Accuracy R6/R7 | Min margin R6/R7 | NLL R6/R7 | Axis x1/x2 R7 | Mean cosine R7 | Gate R7 |
|---:|---:|---|---|---|---|---:|---|
| 1729 | 0 | 50% / 50% | -0.677976 / -0.677976 | 0.775734 / 0.775734 | 50%/0% | -0.129759 | false |
| 1729 | 16 | 50% / 50% | -0.780421 / -0.699084 | 0.720544 / 0.610400 | 0%/0% | -0.285474 | false |
| 1729 | 32 | 25% / 75% | -1.492880 / -0.039674 | 0.892979 / 0.428755 | 50%/50% | -0.115028 | false |
| 1729 | 48 | 100% / 100% | 3.574263 / 1.101652 | 0.018993 / 0.131650 | 100%/100% | -0.042932 | true |
| 1729 | 64 | 100% / 100% | 4.823593 / 1.153582 | 0.005338 / 0.118877 | 100%/100% | -0.046404 | true |
| 203 | 0 | 50% / 50% | -1.640252 / -1.640252 | 0.826569 / 0.826569 | 0%/50% | -0.261124 | false |
| 203 | 16 | 50% / 75% | -0.102937 / -0.955284 | 0.673730 / 0.556940 | 50%/50% | -0.185139 | false |
| 203 | 32 | 50% / 50% | -1.468010 / -0.261176 | 0.856257 / 0.689652 | 0%/0% | -0.330593 | false |
| 203 | 48 | 50% / 100% | -0.672727 / 0.518741 | 0.721816 / 0.355930 | 100%/100% | -0.228949 | true |
| 203 | 64 | 75% / 100% | -0.512973 / 2.023252 | 0.680276 / 0.097374 | 100%/100% | -0.085747 | true |

## 3. Retention
| Seed | First correct | All-correct states /65 | Loss after first correct | Min margin 48–64 | Continuous retention 48–64 |
|---:|---:|---:|---|---:|---|
| 1729 | 39 | 17/65 | 40, 41, 44, 49, 50, 51, 52, 53, 54 | -1.407770 | false |
| 203 | 47 | 16/65 | 53, 54 | -1.617974 | false |
Both seeds retain correct predictions from step55 through64, but neither maintains truth table throughout steps48–64. R7 primary gate 2/2 PASS SCOPED; continuous retention 0/2. Seed1729 final margin/NLL worse than R6; seed203 improved. Native accuracy 0 at final both seeds. Lower LR intervention improves the prespecified joint gate, not universal optimizer superiority or causal mediation. No context invariance yet.

## 4. Cost and disposition
R7 process CPU 37.953125 s; wall51.25 s; peak RSS361410560 bytes. Total R1–R7 CPU1689.703125 s, wall2626.782 s; remaining1910.296875 CPU-s,973.218 wall-s. Resource accounting is self-reported by owner-executed harness, not hard containment. R7 scientific verdict FIXED_XOR_TWO_SEED_CHECKPOINT_GATE_PASS_CONTINUOUS_RETENTION_FAIL. No parity/transfer/formal. R8 authorized context extension only, with new stronger continuous gate declared in advance.

## 5. Parent hashes
- `MSSE_MINIMAL_EXPERIMENT_C_V02.py`: `1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9`
- `MSSE_MINIMAL_EXPERIMENT_V01.py`: `665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184`
- `MSSE_R1_R6_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md`: `0d4ec7e70dbcfe833473cd0b6d27207f7c38d8f4d4b7fa1ab1a634d4019f243f`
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
- `MSSE_SCIENTIFIC_EVIDENCE_C_V02.json`: `c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee`
- `MSSE_SCIENTIFIC_EVIDENCE_V01.json`: `a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2`
- `docs/qualification/stage0/a1/static_review_handover.md`: `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f`
