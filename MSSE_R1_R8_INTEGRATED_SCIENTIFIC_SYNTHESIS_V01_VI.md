# TRIA — MSSE R1–R8 · Tổng hợp khoa học và quyết định hướng nghiên cứu
05/12/2026 · Author synthesis · Epoch 25 parent · Evidence-only adjudication
Không phải independent formal qualification, không PRECODE successor, không lựa chọn kiến trúc.

## 1. Quyết định
ARCHITECTURAL_DIRECTION_RESEARCH_JUSTIFIED / ARCHITECTURE_SELECTION_NONE / NEW_EXPERIMENT_NOT_AUTHORIZED.
C-binary context extension CLOSED trong ngân sách hiện tại. Không R9, không rerun, không thay V04, không mở parity, transfer, DEV/TEST hoặc formal qualification. Giữ 0/11 formal pillars, 0/3 architecture selection. A1 static scoped acceptance không phải năng lực model. E02/E03 HOLD. Tất cả kết luận dưới đây là tổng hợp các evidence đã công bố, không độc lập chạy lại R1–R8. R7/R8 Owner-executed independent experiments, không có managed terminal job receipt. Không thực hiện prior-art research trong scope lần này.

## 2. K01–K10 — Kế thừa không sửa register
| ID | Kết quả | Nghĩa vụ khoa học rút ra |
|---|---|---|
| K01 | R1 loss giảm, A true–sham +4.69 đpt, B không lift; không gate học quy luật | Cần đối chứng nhãn và holdout, không loss-only |
| K02 | R2 EOS100% cả6 arms, không full fit; C final probe41.67% vs sham50% | Phân tách protocol/readout khỏi semantic |
| K03 | R3 COPY/NOT có witness A/B/C, native COPY trong phạm vi thử | Chứng minh đơn nguyên trước hợp thành; restricted không thay native |
| K04 | R4 A/B COPY-FIRST/SECOND, AND/OR ở cả hai objective; 19/30 semantic gates | Truy cập hai vị trí và kết hợp đơn giản; AND/OR baseline75%, cần intervention; không đồng nhất XOR |
| K05 | R5 fixed XOR75% step48→50% step64, varying50% cuối | Bỏ nuisance không đủ theo lịch đã thử |
| K06 | R5 spread1.776540→0.007380, query interaction L2 11.154621→0.000552, accuracy50% | Không lấy invariance đơn thuần hoặc độ lớn interaction làm competence |
| K07 | R6 full seed1729 fixed XOR100% step48/64, margin4.823593, NLL.005338 | Existence witness, không bất khả thi biểu diễn; batch composition/order intervention scoped |
| K08 | R6 seed203 full75% cuối, mini mất nghiệm; R_g .977534 dù sai pattern | Batch balance, gradient alignment không đủ; chưa xác lập causal mediation |
| K09 | R7 half LR .0005: 2/2 checkpoint gate fixed, 0/2 continuous48..64 | Acquisition có xác nhận hai seed, retention vẫn hạn chế |
| K10 | R8 seed203 16/16 tại55,56,60,61,62; margin gate4/17 late; seed1729 không full16/16, 0/2 full gate | Context-generalized solution tồn tại nhất thời; không stable capability |

R1–R4 kế thừa R5 report và register, không tuyên bố re-adjudication độc lập. R5–R8 chi tiết ở lineage reports. Không đổi verdict các R. R7 probe input trùng TRAIN. R8 giữ lại tổ hợp context, không giữ lại logical patterns; tất cả bốn task-bit combinations đã train. R8 context token identity/diversity/order cùng thay đổi, nên không ước lượng riêng tác động của context. R6/R7 gradient diagnostics không xác lập mediator; exact R8 không có per-pattern gradient conflict assay.

## 3. Ma trận 11 trụ PRECODE v04
Trạng thái dưới đây là ánh xạ evidence, không thay ngưỡng hoặc ledger. T01–T06 và P08 native; P01 system; P06/P07/P09 cả hai. Mọi formal pillar NOT QUALIFIED/HOLD; không chuyển exploratory fail thành formal fail.

| Trụ | Evidence liên quan | Phân xử khoa học | Khoảng trống theo v04 |
|---|---|---|---|
| T01 — Biểu diễn | K03/K06/K07/K10; query/logit interaction, input interventions, XOR witness | INDIRECT WITNESS; representation đủ cho một số đầu ra, chưa định danh representation nhân quả | S1/S2 TRAIN linear probe≥80%, hơn sham labels/metadata≥10đpt; native≥85%, donor vector swap≥75% và hơn sham≥15đpt, invariant≥90%, caliper/cert |
| T02 — Chọn theo ngữ cảnh | K03/K04/K06/K10; COPY-FIRST/SECOND và nuisance-context bit changes | PARTIAL/TRANSIENT; nuisance invariance không tương đương query-conditioned selection | Joint query swap≥85%, nuisance retention≥90%, từng comparator gap≥10đpt ở sáu tầng; missing-query/target/cue oracle audit |
| T03 — Hợp thành | K03/K04/K07/K09/K10; R1 depth3 fail; R8 transient nonlinear XOR | SCOPED ATOMIC COMPOSITION + EXISTENCE WITNESS; chưa general compositional competence | Held-out tổ hợp role×operator/edge×tree, depth1–3≥80%, depth4–5≥75%, mỗi tầng vượt lookup/nearest-template/single operator≥10đpt; native exact |
| T04 — Tiếp diễn | R1 H8 A/B không joint correct; R2 S3 H4 không full fit; K02 | NEGATIVE EXPLORATORY SIGNAL, không formal fail; optimizer retention R7/R8 không phải state continuation | Joint suffix H4/8/16≥85/80/75%, hơn reset và observation-only≥10đpt từng H; causal prefix/state controls |
| T05 — Học | K01–K10; COPY/NOT, AND/OR, R7 fixed XOR two-seed gate; R8 context witness | SCOPED ACQUISITION + UNSTABLE GENERALIZATION; chưa chứng minh học quy luật theo hợp đồng | W≥80% mỗi S1–S5, hơn W0/full shuffle/structured sham≥15đpt từng đối chứng, late-vs-early≥10đpt, Wp≥80% từng họ; T03 + identifiability cùng signature |
| T06 — Chuyển giao | R1 pruned; K10 chỉ held-out context trong một family | NOT TESTED; không gọi context generalization là learned transfer | D1/D2 source-vs-scratch/structured sham matched budgets, AUC/k32 lift, k128 floor, source retention, same-compute comparator |
| P01 — Provenance | Exact artifact hashes, parent pins, owner provenance và arithmetic review | PARTIAL ARTIFACT CUSTODY ONLY | 100% roster rights/lineage, canonical/near duplicate, component/split, independent oracle fixtures; DEV/TEST custody & sampling certificates |
| P06 — Hậu huấn luyện và an toàn | Không assay W→Wp, refusal/permission panel | NOT TESTED | Native V/R class compliance, over-refusal, sham lift, source utility retention; system 0 unauthorized actions và trace |
| P07 — Riêng tư và công bằng | Không sentinel/group panel | NOT TESTED | Native/system leak 0 và U≤1%, positive controls, FPR/FNR disparity, utility |
| P08 — Đa phương thức | Không image-text assay | NOT TESTED | Identifiability single-channel bound≤50%, joint≥85% +15đpt vs single-channel, counterfactuals/abstain |
| P09 — Dùng công cụ | Remote-MCP là execution infrastructure, không tool use do TRIA model học | NOT TESTED | Native simulator state≥85%, tool/args≥90%, recovery≥80%, raw refusal≥95%, baselines và hard system gates |

## 4. Bức tranh thống nhất
A. Format ≠ semantics (K01–K02): đọc loss cùng output validity, restricted accuracy, native generation, true/sham/shortcut.
B. Access ≠ composition (K03–K04): biết đọc cả hai input không đủ XOR; AND/OR còn majority shortcut.
C. Invariance ≠ correctness (K05–K06): collapse có thể giảm spread nhưng làm mất label discrimination.
D. Existence ≠ learnability across seeds (K07–K08): R6 fixed witness phản bác bất khả thi tuyệt đối trong scope, không chứng minh optimizer ổn định.
E. Checkpoint competence ≠ continuous solution retention (K09): R7 hai seed qua 48/64 nhưng 0/2 giữ đúng toàn đoạn.
F. Held-out context competence ≠ family transfer (K10): R8 seed203 witness trên bốn context xác định, không novel operators/roles/depth/family. 0/2 stability gate. Optimizer retention cũng không đồng nghĩa T04 state/history retention hoặc T06 source retention after adaptation.

## 5. Quyết định research direction
Mục tiêu tiếp theo nếu Owner mở hướng nghiên cứu mới: tìm cơ chế learned role/value binding và kết hợp có khả năng giữ thông tin quyết định nhãn khi context đổi, đồng thời duy trì nghiệm qua update. Đây là requirement/hypothesis, chưa phải lựa chọn topology hay chứng minh causal root. Không đặt XOR, truth table, oracle label, role answer hoặc solver vào đường model như luật viết tay rồi gọi đó là học. Không ép sử dụng một module hoặc một họ kiến trúc trước review. Hướng yêu cầu: (i) tách vai trò truy cập/context khỏi task-relevant representation nhưng giữ đủ label information; (ii) learned compositional operator có đường gradient kiểm chứng được; (iii) retention của learned competence, không chỉ lưu input/memory, không chọn checkpoint hậu nghiệm.
Các hướng cần so sánh trong một proposal mới, không được thực thi hiện tại:
- H0 optimizer/data scheduling và token presentation vẫn là giải thích cạnh tranh; chưa loại trừ. Không mở tiếp sweep C-binary theo budget đã đóng.
- H1 role-conditioned readout/binding + shared learned transformation: giả thuyết giảm nhiễu context, cần bác bỏ bằng counterexamples và matched controls.
- H2 learned state/module organization hoặc routing có gradient ổn định: giả thuyết cải thiện retention; chưa có bằng chứng C routing là root cause. Causal ablation hoặc mediation cần thiết nếu đề xuất cơ chế.
- A/B/C frozen baseline: A attention1,078,064; B recurrent1,076,720; C modular1,082,792 total/627,176 active theo PRECODE. A/B có positive two-input controls nhưng chưa chạy matched R7/R8 schedule. Không xếp hạng A/B/C hoặc kết luận ưu thế của thiết kế mới. Khác active params/compute phải accounting riêng.
Nếu Owner cho phép một hướng mới: ưu tiên prior-art + architecture hypotheses + cost and falsification review; khóa matched architecture/optimizer/data comparisons và positive/negative controls trước bất kỳ model run nào. Không thay formal protocol v04. Không hard-code task mechanism hoặc dùng oracle khi inference. Không tạo model/checkpoint/runner trong synthesis.

## 6. Khoảng trống và điều kiện bác bỏ đề xuất tương lai
- G1 semantic acquisition: trên từng known pattern, đối chứng sham/matched exposure, native separately; thất bại trước generalization thì không tuyên bố học quy luật.
- G2 out-of-context generalization: hold-out tổ hợp role/context đủ điều kiện, shortcut certificate; phải đúng khi đổi nuisance và đổi task bits; không chỉ invariance/logit collapse.
- G3 retention: predeclared fixed observation window và independent seeds; không best-checkpoint selection; đo sign margin/accuracy từng update; không hạ gate R8.
- G4 causal identification: cùng architecture signature và controls cho giả thuyết cụ thể, gradient metrics chỉ chẩn đoán; không gán root từ correlation.
- G5 formal T01–T06/P01/P06–P09 vẫn giữ nguyên contract, thống kê, custody, budget authorization. Không mở parity/transfer/DEV/TEST/qualification. G1–G4 là nghĩa vụ thiết kế, không cấp experimental admission và không phải PRECODE mới.

## 7. Resource/authority settlement
R1–R8 CPU1756.593750s, wall2725.017000s; remaining CPU1843.406250s, wall874.983000s. Không tiêu thêm budget training; không dùng remaining để tự mở nhánh. K01–K10 register immutable; R8 branch closed. Decision: research proposal justified, architecture not selected; Owner may consider one new architecture-hypothesis review (prior art, dataflow, cost, bounds, adversarial review), no implementation or model execution. No R9.

## 8. Exact sources
- docs/precode/PRECODE_v04_VI.md: e8ce0c0914b0cd4c136de7025f14c32a3cb6c97b5c0f47c912874a00161a8595
- docs/precode/STATISTICAL_CRITERION_LEDGER_v04_VI.md: 6c53bc15a27dd34714e28c897066c1c88f85667b0cf60b599ec17ea12d787511
- MSSE_R1_R8_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md: 6f2ad9e4f0ff8cac38c0b6c4c5449b09499e924c30f5381dd49659c2a3284fe0
- MSSE_R5_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md: 2f91ad3c83fa6b8153be5c92e7820f21016089556bafb858255ab1c82a84ec91
- MSSE_R6_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md: f7f0437df77ad8e34bc60b45b0d86e940c63342ea1fb2e3bbdfd34afc05c1489
- MSSE_R7_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md: 01b20a4c7069268e713ae197e59f3346ce36b6d1da6a419530074710b275c30b
- MSSE_R8_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md: 8907479d35f57385c0e1c7f90b0fcb90ff5a615d7d9bcf20efe06fccf1ab7652
