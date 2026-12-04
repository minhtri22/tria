# TRIA — Stage 0 V02: Single Residual Settlement Addendum V01 (S0-R04.a)

**Operation:** TRIA_STAGE0_CPU_QUALIFICATION_DESIGN_V02_SINGLE_RESIDUAL_SETTLEMENT  
**Vai trò:** Author — Targeted Residual Measurement Contract Settlement  
**Ngày:** 04/12/2026  
**Trạng thái:** AUTHOR REMEDIATED — FOCUSED DISTINCT RESIDUAL ACCEPTANCE PENDING  
**EXECUTION_AUTHORIZED = FALSE**

Canonical main: `5d35d3fc76a1c9c16678ef94a51a6f60a4713b83`  
Exact V02 parent: `ae6b7b53c2f73fc9682671974bb4eea5c128933e`  
Exact V01 ancestor: `fc09f70bfa7ca197453ae74819712593dc0150c4`

Báo cáo Reviewer B: [nguyên bản](TRIA_STAGE0_DESIGN_V02_FOCUSED_DISTINCT_REVIEWER_B_REPORT.txt), SHA-256 `520421774994ebe5f6e8ecc8a0be34bb0f30d6e1414f26c3cb793d2e969b8006`, 22.615 byte; verdict STAGE0_DESIGN_V02_HOLD_SINGLE_RESIDUAL. S0-R01/R02/R03/R05 PASS SCOPED; tám nội dung S0-R04 đã PASS, chỉ S0-R04.a MEDIUM còn HOLD. Q00/Q01/Q02/Q06/Q07/Q08 đã PASS SCOPED hoặc PRESERVED; Q03/Q04/Q05 còn HOLD do cùng residual. Không thay phán quyết độc lập.

## 1. Authority, precedence và exact anchors

Addendum là successor **chỉ đối với S0-R04.a**, có hiệu lực normative sau khi Distinct Reviewer B nghiệm thu exact settlement và Owner chấp thuận settlement; trước đó là candidate, không cấp quyền thực hiện. Bộ hợp đồng V02 gồm năm tài liệu immutable tại exact parent, cộng addendum này; không tạo V03 của năm tài liệu, không tạo PRECODE v05. PRECODE v04 có thẩm quyền cao nhất về scientific design và hard cap; các phần V02 không thuộc residual giữ nguyên. Nếu còn xung đột ngoài scope, HOLD và trình reviewer, không tự dùng addendum để thay quy tắc khác.

Ba anchor được ràng buộc chính xác:
| Tài liệu | Git blob V02 | Anchor và cách đọc bắt buộc |
|---|---|---|
| [Protocol V02](TRIA_STAGE0_CPU_QUALIFICATION_PROTOCOL_V02.md) | b921a028c1f56a545ec3601c4b1fc4fc28ebbe54 | §4, TIMING_STRATUM_MEASUREMENT_CONTRACT: câu “Fixed overhead repeated across blocks uses the same complete-scope accounting with u=1 event; record all 3 independently measured events.” được thay nghĩa normative bằng §2 addendum. 3 là số block, KHÔNG phải số event đo. |
| [Workload & Cost Ledger V02](TRIA_STAGE0_WORKLOAD_AND_COST_LEDGER_V02.md) | 583233686861079b94a392a1c2b5393afba31133 | §4 S0-R04 và BUDGET_COST_ENVELOPE: “3 blocks ×5 valid measured invocations” bao gồm fixed-overhead event strata; “one event as unit” nghĩa một đơn vị trên mỗi invocation, không phải một invocation/block. §5 MCEE dùng ba hệ số block đã tính từ 15 event. |
| [Admission Proposal V02](TRIA_STAGE0_EXECUTION_ADMISSION_PROPOSAL_V02.md) | 2a4df60aa5d2daacbd071708f40fb06c9d860393 | §2 A3, §3 manifest, §4 3 restarted timing blocks: áp dụng §2–4 addendum cho tất cả ordinary critical timing strata bao gồm fixed overhead, phải khóa toàn bộ số lần và ngân sách trước cấp quyền. A2 fixture admission và SLA riêng không bị sửa. |

Các tệp V02, bao gồm Hardware Contract và Stop Criteria, giữ nguyên bytes. Hồ sơ admission tương lai bắt buộc pin exact commit chứa addendum, SHA-256 addendum và các blob/commit V02, phán quyết focused review và Owner approval; thiếu pin hoặc dùng cách đọc V02 cũ → HOLD. Không cấp PASS từ addendum đơn lẻ.

## 2. SINGLE_FIXED_OVERHEAD_MEASUREMENT_CONTRACT

Chọn thống nhất khuyến nghị Reviewer B: mỗi critical ordinary timing stratum, **kể cả fixed overhead**, có đúng 3 block khởi tạo độc lập, mỗi block đúng 2 warm-up invocation và 5 measured invocation. Mỗi fixed-overhead invocation thực hiện đúng một event hoàn chỉnh, u=1, theo prelocked scope; ví dụ cold startup, process/model/optimizer initialization, checkpoint load/save, production reset hoặc cleanup khi được tính riêng. Mỗi invocation phải tái tạo precondition tương đương đã khóa (cold/warm, file format, tensor shape, cache policy, state, filesystem và completion boundary); hai warm-up không được biến cold-start measured event thành warm-start proxy. Restoration/reset riêng phục vụ đo được ghi chi phí calibration-only, không nhập nhằng với event cần đo. Các event không tương đương tách stratum, chỉ chia sẻ khi có chứng minh equivalence/dominance đã khóa trước theo V02.

| Đại lượng | Mỗi block | Mỗi stratum |
|---|---:|---:|
| Warm-up events | 2 | 6 |
| Measured events | 5 | 15 |
| Tổng invocation theo lịch | 7 | 21 |

Không có ngoại lệ fixed overhead “1 event/block”. Không thay ordinary schedule bằng 3 event. SLA giữ nguyên 32+512; A2 giữ nguyên tối đa sáu non-model qualification fixture theo hợp đồng riêng, không áp 21 invocation vào từng A2 fixture. Nếu một A3 timing stratum đo startup/counter overhead, nó thuộc ordinary schedule, không được dùng A2 fixture receipt thay 15 lượt đo nếu chưa có đúng equivalence và lịch tương ứng. Không thêm nghĩa vụ đo ngoài W01–W10 đã khóa.

Với stratum fixed overhead j, block b=1,2,3 và event r=1..5:
- C_(j,b,r) = CPU user+kernel seconds inclusive contained event scope, gồm descendants, theo bộ đo đã nghiệm thu. Một event hoàn thành hợp lệ có u=1.
- c_(j,b) = sum_(r=1..5) C_(j,b,r) / 5, đơn vị CPU-s/event.
- Công thức general V02 sum C / sum u giữ nguyên; ở fixed overhead sum u=5.
- Ba c_b, không phải 15 individual extrema, đi vào point mean (c_1+c_2+c_3)/3, BUDGET_COST_ENVELOPE B_j=1.25 max_b c_b và MCEE [max(0,min_b c_b−e_j), max_b c_b+e_j]. e_j là instrument error bound per event theo A2 đã nghiệm thu, không mặc định 0. Không sửa MCEE target, ngưỡng 1.05 hay actual verification.
- Ghi đủ 21 invocation ID, phase warmup/measured, block index, completion status, CPU/wall raw, event count, hash source/fixture, cold/warm/reset, attribution, RAM/IO, error receipt; ba block summaries và exact manifest IDs.

**Invalidity.** Warm-up không hoàn thành đúng precondition, bất kỳ measured event thiếu/failed/aborted/incomplete, u≠1, thiếu/invalid counter, scope mismatch, nonpositive c_b, hardware/runtime drift, không chứng minh được event state hay attribution → block invalid và stratum HOLD. Không thay thế event, không rút mẫu, không lấy 4 event chia 4, không lấy hai block còn lại làm envelope. Phải đủ 3 valid block ×5 valid measured event và 2 warmup hợp lệ/block. Giữ mọi chi phí đã phát sinh; các lượt chưa dispatch đánh dấu NOT_RUN, không tạo kết quả giả. Nếu đủ ba block nhưng max_b c_b/min_b c_b >1.20 thì HOLD; bằng 1.20 không vi phạm riêng điều kiện variability (các gate khác vẫn áp dụng). Không tự retry, không bỏ block chậm; chỉ tiếp tục residual bằng phê duyệt mới hợp lệ, mọi CPU đã dùng tiếp tục tính cap.

## 3. Exclusive accounting và tổng chi phí

Cho K fixed-overhead strata đã freeze trong manifest, mỗi stratum có 6K warm-up và 15K measured event trên toàn bộ K strata (tổng 21K, không phải 3K đo). Phân loại cost ID của từng invocation và overhead phụ thành các scope loại trừ lẫn nhau:
- Measured event CPU dùng tính c_b và đồng thời ghi vào actual Stage0, không ghi hai lần vào tổng actual.
- Warmup CPU chỉ tính actual Stage0, không dùng tính c_b.
- Preparation, block setup/restart, scratch restoration, counter/logging, mandatory cleanup và failed/partial invocations tính actual Stage0 một lần theo exclusive scope. Nếu cleanup/restart/startup chính là event được đo, phần CPU thuộc event scope đã tính trong event, không cộng lại như overhead phụ. Inclusive parent tree total chỉ là reconciliation, không cộng thêm child detail.
- C_actual_fixed = sum CPU của toàn bộ warm-up, measured và failed/partial event đã dispatch + sum exclusive ancillary CPU chưa nằm trong event. Từng invocation chỉ một row chính; unexplained residual HOLD. Không giả định failed event có cost=0; giữ evidence.
- Dự toán production tách riêng: số occurrence thực tế/phải dự kiến N_j theo stage/fit/phase × B_j, cộng unbundled overhead khác đúng một lần. Không nhân production count với 15 hay 21; đó là số lần calibration. MCEE dùng cùng occurrence counts với coefficient error envelope riêng. Không cộng lại Stage0 measurement CPU vào mỗi production event.

Ví dụ số học (không benchmark): 3 block, mỗi block năm event có chi phí 2 CPU-s, hai warmup cùng chi phí 2 CPU-s, tổng ancillary độc lập 3 CPU-s. c_b=(5×2)/5=2 CPU-s/event; max/min=1; B_j=2.5 CPU-s/event. Actual Stage0 = 15×2+6×2+3=45 CPU-s. Với N=10 production events, budget projection =25 CPU-s (không gồm overhead production riêng nếu có). Với sai số giả định e_j=0 chỉ cho ví dụ, MCEE [2,2] mỗi event. Nếu c_b=[2,2.2,2.5], max/min=1.25 → HOLD; nếu 1 event thiếu trong block2 → HOLD dù các event còn lại đều 2. Không chạy fixture để kiểm toán ví dụ.

## 4. Measurement manifest, cap và predispatch

A3 manifest phải khóa số K và danh sách strata/shape/architecture/branch, exact event ID, 3×(2+5) schedule từng fixed-overhead stratum, cold/warm scope và reset, counter/containment, unit/event completion, bound CPU trên từng invocation, ancillary/cleanup bound, category cost IDs, production occurrence counts và inclusion/exclusion map. Ghi dự toán tối đa của đủ 21K invocation và ancillary CPU (không dựa chỉ vào 3K event). Chỉ dispatch nếu actual spent + upper bound remaining scheduled work + mandatory cleanup reservation phù hợp mọi subcap và tổng 8 core-hour, không tính trùng. Thiếu upper bound, số stratum, coverage hoặc cap headroom → HOLD trước execution admission. Không tự giảm số lượt hay workload nếu ngân sách không đủ.

Giữ nguyên 3/4/1 h Stage0 (10.800/14.400/3.600 CPU-s), 1.50/1.25/0.50/0.50/0.25 h calibration subcaps và 8/24/144/48 h toàn chương trình. Trong subcap startup/counter 900 CPU-s, actual A2 charge + remaining A3 startup/counter bound + chưa tính cleanup reserve thuộc subcap ≤900; không cấp lại 900 cho A3. Nếu A2 đã dùng hết, A3 còn 0 ở subcap đó; chỉ được mở khi toàn bộ chi phí còn lại chứng minh phù hợp phân bổ đã đăng ký, nếu không HOLD. Không tự chuyển category hay dùng reserve cho measurement thường. Mandatory safety cleanup theo quyền dự trù V02, không trì hoãn dừng an toàn. Giữ nguyên 224 core-hour, 8 GiB peak tree RSS/run và 20 GiB program output cap.

## 5. Preservation và focused acceptance handoff
| Nghĩa vụ | Author disposition |
|---|---|
| S0-R04.a repeat count, warm-up, c_b, invalidity, variability và cost | REMEDIATED — pending independent acceptance |
| S0-R04 weighted CPU/unit, homogeneous unit, exclusive accounting, calibration-only/production overhead, failed blocks, critical coverage, no selective replacement | PRESERVED |
| S0-R01/R02/R03/R05 | PASS SCOPED — PRESERVED |
| Q00/Q01/Q02/Q06/Q07/Q08 | PASS SCOPED/PRESERVED từ Reviewer B |
| Q03/Q04/Q05 | HOLD chờ adjudication S0-R04.a |
| PRECODE v04, A/B/C, 11 pillars, scientific workload/thresholds, native/system, IID, transfer/noninferiority | PRESERVED |
| PC-R07 CPU feasibility | HOLD — chưa có số đo |
| A1/A2/A3/A4 | LOCKED |
| EXECUTION_AUTHORIZED | FALSE |

Chỉ yêu cầu focused acceptance của S0-R04.a: (1) exact precedence, (2) 3×(2+5) và u=1, (3) c_b và các envelope không đổi, (4) invalidity và >1.20, (5) exclusive actual/projection, đủ 21K và 900 CPU-s không cấp hai lần, (6) preservation. Không yêu cầu review lại finding PASS. Local checkout, actual hardware, implementation, K, manifests và chi phí thực tế vẫn chưa xác minh. Chưa thể chứng minh 8h đủ.

NEXT: TRIA_STAGE0_CPU_QUALIFICATION_DESIGN_V02_SINGLE_RESIDUAL_FOCUSED_DISTINCT_ACCEPTANCE. Distinct Reviewer B review exact successor only; chưa tự close Stage0 hoặc cấp A1. Không PRECODE v05, không runner, không code/harness, không fixture execution/benchmark, không training, không DEV/TEST, không fast-forward main.

Reuse first — Adapt second — Build only what is missing.
Remember — Route — Compose — Learn — Transfer — Think.
