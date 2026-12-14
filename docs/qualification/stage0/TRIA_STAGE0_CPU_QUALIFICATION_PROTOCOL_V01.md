# TRIA — Stage 0 CPU Qualification Protocol V01

Ngày 04/12/2026 · Author — Computational Feasibility Qualification Design
Operation: TRIA_PRECODE_V04_CPU_FEASIBILITY_QUALIFICATION_OPENING
Baseline GitHub main: 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83
Status: V01 DESIGN CANDIDATE · REVIEW PENDING · EXECUTION_AUTHORIZED = FALSE

Đọc cùng [PRECODE v04](../../precode/PRECODE_v04_VI.md), [Statistical Criterion Ledger v04](../../precode/STATISTICAL_CRITERION_LEDGER_v04_VI.md), [Reviewer B](../../precode/TRIA_PRECODE_V04_DISTINCT_REVIEWER_B_REPORT.txt) và [Acceptance Receipt](../../precode/TRIA_PRECODE_V04_GIT_PUBLICATION_AND_ACCEPTANCE_RECEIPT.md) tại exact baseline. Không sửa các tài liệu đó. Reviewer B ACCEPT_REMEDIATION_SCOPED, PC-R01–R06 và R08 PASS SCOPED, R07 query accounting PASS SCOPED nhưng CPU feasibility HOLD. Chưa chứng minh 11 trụ, chưa chọn kiến trúc. Mọi phép đo, sample và hiện thực mô tả dưới đây là đề xuất cho quyền riêng trong tương lai, không phải việc đã thực hiện.

## 1. Mục tiêu và giới hạn kết luận
Xác định khả năng triển khai đúng ba hiện thực PRECODE trong cap CPU/RAM/storage/latency và toàn bộ workload 224 core-hour. Không đo chất lượng learned, không xếp hạng, không giảm tiêu chí. Qualification tài nguyên chỉ hỗ trợ xét PC-R07; không cấp PASS các trụ hay quyền tầng 1. Không mặc định có model/runner: baseline chỉ chứa tài liệu. Không chạy kernel, sinh roster, viết code hoặc benchmark trong opening. Cần static implementation admission riêng cho harness và các fixture tối thiểu, rồi independent static review và Owner execution admission riêng. Không dùng full training runner làm tiền đề bắt buộc; tận dụng library CPU đã có khi phù hợp, không xây dựng cơ chế ngoài mục đích đo. Nếu không đủ exact implementation evidence, kết luận HOLD.

## 2. Bất biến khoa học
A attention 1.078.064; B recurrence 1.076.720; C modular 1.082.792 (627.176 active theo quy ước). d=112, 6 khối, FP32, vocab 512, 256 positions, 16 output tokens, 16 RGB patch 192 chiều, cùng serialization/codec. A 4×28 heads/KV; B gated recurrent 6 hidden; C 8 slot/layer, 4 experts top1, straight-through gradient đúng hợp đồng. Không thay đổi graph/batching semantics để làm nhanh mà không giữ parity. Khóa AdamW, teacher forcing, 4096 effective positions/update nguồn/H, minibatch 8 và 40 updates adaptation, 3 k=8/32/128, 4 pools. Giữ toàn bộ T01–T06, P01/P06/P07/P08/P09; 190 primary IDs/ứng viên, 1260 DEV/380 TEST bounds; n và ngưỡng không đổi. P06 sáu lớp 4096 packet/lớp; leak 2048; T06 24576 super-packets. Roster/IID, learned performance, matched-compute noninferiority vẫn chưa được chứng minh. Rủi ro precision P06 được giữ nguyên; qualification không dùng điểm để tăng mẫu hoặc hạ ngưỡng.

## 3. Chuỗi nghĩa vụ Q00–Q08
| ID | Cổng / sản phẩm | Điều kiện đi tiếp |
|---|---|---|
| Q00 | Baseline, quyền, device/runtime và isolation manifest | exact commit, dependency pin, physical-core mapping, budget enforcement, TRAIN-only fixture authority; static review |
| Q01 | Contract/data/oracle/scorer feasibility | trace từng panel, generator và scorer độc lập theo PRECODE, toy oracle/mutation cases; không cấp IID certificate thật |
| Q02 | Graph/parity/resource inventory | exact count, tensor shapes, MAC/elementwise/memory/state, reset và gradient contract; không dùng reference toy thay graph thật |
| Q03 | Source/H/adaptation timing | exact full-step path, forward/backward/optimizer/reset/I/O, representative locked shapes; không training run |
| Q04 | Inference/evaluation timing | batch1 SLA + đúng batch scoring, prefill/decode, history interventions, probe, multimodal, raw/system simulator |
| Q05 | Data/IO/statistics/coordination | manifest/split/canonical checks, scorer, streaming accumulation, log/checkpoint bytes, process overhead |
| Q06 | Matched-compute arithmetic | common target CPU, integer step schedules, both real/sham, conservative error envelope; empirical ±5% còn phải xác nhận sau |
| Q07 | Cost projection & stop | exhaustive cost ledger, upper planning envelope, caps and reserves, sensitivity, missing classes HOLD |
| Q08 | Distinct review and settlement | audit exact evidence, disposition PASS scoped/FAIL/HOLD; Owner closes stage separately |

Q00–Q02 static/design plus future bounded fixture qualification must precede measurements. Q03–Q05 follow only after exact admission. Q06–Q07 use measured cost, not scientific scores. Q08 is independent and cannot be self-certified by Author. No new task/job in this opening.

## 4. Allocation and bounded measurement design
Stage 0: 3 core-hour (10,800 CPU-s) contract/data incl any fixture prep/static checks/packaging executed on machine; 4 core-hour (14,400 CPU-s) calibration incl warmups/failures/logging; 1 core-hour (3,600 CPU-s) uncommitted reserve. Total 28,800 CPU-s; do not use reserve to silently rerun or replace workload. Proposed measurement subcaps within 4 h: 1.50 source/H/adaptation full step, 1.25 inference/latency/variants, 0.50 probe/simulator/scorer, 0.50 data/I/O/stats, 0.25 startup/calibration/counter checks. These are planning choices, not measured throughput. If insufficient, HOLD rather than lower required coverage.

For each distinct timing stratum lock ordered fixtures, shape/dtype, branch, batch/token/padding counts, warm/cold state and repeat schedule before measurements. Propose 3 independently restarted timing blocks, each 2 untimed-for-metric but charged warmup operations then 5 measured operations (full-step block may have 5 disposable iterations each with reset state); record each elapsed/CPU, not only aggregate. Exact manifest may share strata only with justified shape/path equivalence or a proven conservative dominating workload, recorded before measurement. Unmeasured class = UNKNOWN, no zero imputation. Latency SLA uses PRECODE 32 warmup + 512 locked episodes per A/B/C per required SLA workload, batch1, max 256 positions. Do not substitute 15 samples for SLA. Fixed timing fixture counts are not scientific roster sizes and cannot be used for statistical pillars. All prep/warmup/reset/timeouts charged. If scheduling all proposed strata cannot fit, stop HOLD and propose revised measurement design without reducing scientific obligations.

Disposable calibration: fresh deterministic synthetic TRAIN-only tensors/fixtures or authorized TRAIN records; no learned checkpoint output, no real fit, no training curves; one full step measurement may exercise backward and optimizer on isolated scratch state only if specifically permitted in a later receipt, reset weights, grads, optimizer and RNG between timed steps; optimizer state initialized to representative AdamW populated tensors with exact parity, include clip/scheduler/zero-grad and state traffic. No retained parameter updates or accumulation across independent timing steps. If even temporary optimizer mutation is prohibited by Owner, measure non-mutating equivalent path only with demonstrated cost equivalence, otherwise HOLD optimizer cost. No benchmark at this stage.

## 5. Evidence and reproducibility
Future evidence: exact frozen input/source manifest; graph/count/fixture parity; raw per-block records, machine counters, subprocess receipts and resource cap/stop log; ledger projection all stages; diagnostics/counterexamples and failed jobs; artifact hashes and independent Q08 verdict. Record actual CPU-s versus reserved cap by mutually exclusive ledger row. No claims of hard mathematical upper bound from small timing samples. Qualification is a scoped forecast for frozen implementation, hardware, workload and scheduling; requalification or HOLD on drift.
