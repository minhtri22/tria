# TRIA — Báo cáo thực nghiệm MSSE-R5 và lineage khoa học R1–R5

Ngày: 05/12/2026. Vai trò: Author. Trạng thái: thực nghiệm khám phá đã hoàn thành, chưa đạt gate XOR. Không phải formal qualification hoặc chứng nhận độc lập.

## 1. Câu hỏi và giả thuyết
R4 cho thấy A/B học được COPY-FIRST/SECOND, AND, OR; C-binary XOR có 75% accuracy fit/probe và 50% fidelity mỗi trục, chưa đạt gate. R5 kiểm tra liệu loại bỏ nuisance biến thiên có đủ để C-binary học toàn bộ XOR ổn định hay không. Không chạy lại các nhiệm vụ đạt. Không sửa V04, không tăng parameters, không parity/transfer/DEV/TEST.

## 2. Lineage và provenance
Technical base: `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912`; managed task `tsk_bf304825fea617d4e5ab1d53`; exact accepted V04 handover `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f`. R5 kế thừa epoch 17, thực thi epoch 18. Các hash sau được chương trình kiểm trực tiếp trên byte trước khi huấn luyện (11/11 parent pins, 10/10 source pins).

| Hồ sơ cha | SHA-256 |
|---|---|
| `MSSE_MINIMAL_EXPERIMENT_C_V02.py` | `1d213373a623c9d60bac2df6f1508a71d8d6041d24c94b9fe0019478099096c9` |
| `MSSE_MINIMAL_EXPERIMENT_V01.py` | `665b0feae0e7ee790855c68aeefbc03ec9fd6102b65947f5bab338417578c184` |
| `MSSE_R2_BOTTLENECK_EVIDENCE_V01.json` | `116cce058138445c05b6e6ce10937e33c721ab92cabd6f70f795137df3c2fc40` |
| `MSSE_R2_BOTTLENECK_V01.py` | `992332020aae46e2b31059ea3790516f12c3b58c56f3fd23bfe96dba526122de` |
| `MSSE_R3_OBJECTIVE_GRADIENT_EVIDENCE_V01.json` | `6ac49b9ec93b260b471f8ec6f4aedccc04cce9ee080002103c185a8ad22fdb41` |
| `MSSE_R3_OBJECTIVE_GRADIENT_V01.py` | `2bef1b9ebbce90597296f72ee06e899f04ea2652d3f0ef0e229c638a9dec66f3` |
| `MSSE_R4_TWO_INPUT_EVIDENCE_V01.json` | `1656f938d8d420ca421db78ee9fadf64edb2a709b652df5f3fa432612c52bef7` |
| `MSSE_R4_TWO_INPUT_V01.py` | `b08fbe82e6ab7aa715b3552b018fb2436573b6d4c101616f9a42a81f9dea52a3` |
| `MSSE_SCIENTIFIC_EVIDENCE_C_V02.json` | `c0346c5a09f5aa588408926785f36326cba00a797ed0f0b53f43eda88ff2b6ee` |
| `MSSE_SCIENTIFIC_EVIDENCE_V01.json` | `a6bb2aa402e81d58ee838ba985a231af005733dc7118f6eb3b5c9b19e805bff2` |
| `docs/qualification/stage0/a1/static_review_handover.md` | `043c6f554605259f719e76e03bb2e69ac8fdf44da3fe8e18ec8b8200e6d0cf8f` |

| Vòng | Kết quả khoa học đã ghi trong checkpoint | Giới hạn |
|---|---|---|
| R1 | 6/6 arms, 96 updates; A true–sham +4.69 pp, B/C 0; không đạt Learn/Compose/History; transfer pruned | 1 seed, 16 updates/arm; C phải sửa lỗi decode harness riêng |
| R2 | 6/6 arms, 288 updates; EOS 100%, không học thuộc đủ 8 mẫu; C đạt 75% train step32 nhưng probe cuối 41.67% vs sham 50% | S3 H4, không chứng minh parity |
| R3 | 27 arms, 864 updates; COPY/NOT có gate, XOR không; C-binary 75% fit/probe | Restricted metric không đồng nghĩa native, mọi tổ hợp bit đã thấy |
| R4 | 30 arms, 960 updates; 19 semantic gates; A/B đạt 4 nhiệm vụ tuyến tính, XOR không đạt; C-binary XOR 75%, cả hai axis 50% | Probe chỉ đổi context, chưa phải tổ hợp mới |
| R5 | 2 arms, 128 updates; không nhánh đạt stable gate; seed203 pruned | 1 seed, 64 updates, chỉ C-binary |

R1–R4 ở bảng trên là kết quả kế thừa theo checkpoint/evidence đã pin, không phải tái thực hiện hay review độc lập. R5 là phép thử mới. Source pins chi tiết trong evidence R5.

## 3. Phương pháp
CPU FP32, C 1.082.792 parameters, binary CE trên token 128/129, AdamW, LR 0.001, warmup cosine 64 updates, batch 4, seed 1729; seed 203 chỉ chạy nếu có arm đạt gate. C0=fixed: hai token cố định 32,32 ở context slots. C1=varying: context train 00/11, probe 01/10; giữ chiều dài và vị trí, cùng thứ tự row và số lượt, cùng initial weight hash trong seed. C0 có 4 input riêng biệt lặp lại, C1 có 8 input train riêng biệt. C0 probe là phép đo fit lặp lại, không phải holdout. Tất cả 4 tổ hợp XOR đã có trong train. Matched exposure, không khẳng định matched compute.
Gate khóa trước khi submit: tại cả step48 và step64, fit/probe 100%, fidelity từng trục 100%, min signed margin ≥0.05. Nếu đạt một arm thì lặp cả hai trên seed203; chỉ gọi ổn định qua seed khi cùng arm đạt cả hai. Không đổi gate hoặc tự tăng training sau khi xem kết quả.

## 4. Kết quả thực nghiệm
| Checkpoint | C0 fit (probe trùng) | C1 fit | C1 unseen context | C0 min signed margin | C1 min signed margin |
|---:|---:|---:|---:|---:|---:|
| 0 | 50.00% | 37.50% | 75.00% | -0.677976 | -1.252384 |
| 16 | 50.00% | 37.50% | 50.00% | -0.623356 | -0.645472 |
| 32 | 50.00% | 50.00% | 50.00% | -0.367966 | -0.234315 |
| 48 | 75.00% | 50.00% | 50.00% | -0.462690 | -0.110295 |
| 64 | 50.00% | 50.00% | 50.00% | -1.333547 | -0.127172 |

| Metric cuối | C0 | C1 |
|---|---:|---:|
| Probe binary NLL | 0.919856 | 0.695022 |
| Mean signed margin | -0.315678 | 0.000004 |
| Min signed margin | -1.333547 | -0.127172 |
| Axis 1 exact pair fidelity | 0.000000 | 0.000000 |
| Axis 2 exact pair fidelity | 0.000000 | 0.000000 |
| Context-pair both-correct | 0.500000 | 0.500000 |
| Max margin spread across contexts | 0.000000 | 0.007380 |
| Mean representation interaction L2 (probe) | 4.451256 | 0.000552 |
| Mean absolute logit-margin interaction (probe) | 1.262712 | 0.000014 |
| Max raw margin drift 48→64 | 1.322117 | 0.033742 |

Truth table cuối: raw margin m=z129−z128 (âm dự đoán 0).

| Bits | Gold | C0 margin | C1 margins (train00,11; probe01,10) |
|---|---:|---:|---|
| 00 | 0 | -0.124721 | -0.130632, -0.123281, -0.124649, -0.128873 |
| 01 | 1 | -1.333547 | -0.125519, -0.118139, -0.119518, -0.123757 |
| 10 | 1 | -0.542883 | -0.127172, -0.119908, -0.121280, -0.125428 |
| 11 | 0 | -0.488997 | -0.122073, -0.114780, -0.116165, -0.120323 |

## 5. Phân xử khoa học
C0 không đạt dù loại nuisance biến thiên: 75% ở step48 rồi 50% ở step64; đây là phản ví dụ cho giả thuyết loại nuisance là đủ trong điều kiện đã thử. C1 cuối 50%, cả hai dự đoán nhãn 0 trên toàn truth table. Margin spread C1 giảm, nhưng output ổn định sai và factorial interaction tại query/logit gần 0. Không đánh đồng invariance với đúng ngữ nghĩa. C0 có interaction L2 và logit interaction khác 0 nhưng không học đủ XOR: sự tồn tại tương tác không chứng minh sử dụng hữu ích. Không xác lập root cause của collapse, không suy rộng tới mọi C hoặc mọi optimizer. Hai điều kiện còn khác token identity và diversity nên không ước lượng tác động riêng của nhiễu ngẫu nhiên. Lịch 64 updates khác R4; không quy suy giảm riêng cho exposure. Không sham trong R5; không phải T05 qualification. Seed203 không chạy vì không có stable gate; không có xác nhận qua seed. Không tuyên bố đã bác bỏ khả năng học XOR về nguyên tắc.

## 6. Chi phí và custody
R5: 64.172 process CPU-s; 86.562 wall-s; peak RSS 331239424 bytes. Tổng R1–R5 1516.125 CPU-s / 3600; 2393.657 wall-s / 3600; còn 2083.875 CPU-s và 1206.343 wall-s. Đo process CPU, không thay thế E02 historical accounting hoặc E03 hard containment. Không có retry.
Job `rjob_f871b81ea66187d8284ee51beca3d4d7`; node job `job_975e9973d0785d783a2a88201cdd76d2`; terminal event 6162; SUCCEEDED exit 0. Scientific verdict: NO_STABLE_XOR_SIGNAL. Harness `MSSE_R5_XOR_CONTEXT_V01.py` SHA-256 `5d61537b17033c87c1549ff47c752b7b0f2c5f3099f6db4f11a71eb4fea0f36f`; evidence `MSSE_R5_XOR_CONTEXT_EVIDENCE_V01.json` SHA-256 `184abd5761a70e6947229908ce1307410298e9fb652bf2511dab3a2a700f0b15` (read to EOF).

## 7. Kết luận và next scientific decision
Chưa mở parity/transfer/formal qualification. Tín hiệu 75% nhất thời không đủ xác nhận. Nếu Owner chọn tiếp tục, đề xuất chỉ một assay phân lập khả năng tối ưu XOR với dữ liệu cố định: full-batch cân bằng và đối chứng lịch học cũ, cùng 4 input và 64 updates, theo dõi per-pattern signed margins/gradient conflict; chỉ mở seed độc lập khi gate đạt. Không mặc định tăng parameters hoặc xây hạ tầng. Nếu không còn giả thuyết cụ thể có thể bác bỏ trong ngân sách, dừng nhánh nghiên cứu này.

A1 CLOSED PASS SCOPED. Formal E02/E03 HOLD. EXECUTION_AUTHORIZED = FALSE (không cấp quyền formal). Scientific pillars formally proven: 0/11. Architecture selection: NONE.
