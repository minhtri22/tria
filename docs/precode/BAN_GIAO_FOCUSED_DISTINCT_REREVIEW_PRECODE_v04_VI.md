# TRIA — Bàn giao Focused Distinct Re-review PRECODE v04

04/12/2026 · Author — Targeted Residual Scientific Design Remediation
Operation: TRIA_PRECODE_V03_TARGETED_RESIDUAL_REMEDIATION
REVIEW PENDING · FEASIBILITY HOLD · EXECUTION_AUTHORIZED = FALSE

## 1. Exact custody
Machine-1; project prj_dd41f20b9c93f19df7333ccc; publication task tsk_56a58f6dfb10c8c9cf16226f; docs/precode/. Remote-MCP Core task lease + path lease + file_write_cas MISSING + native task_read_file exact readback. Giữ v02/v03 nguyên bản. Đã đọc lại hash cả năm tệp sau ghi v04.

| File | SHA-256 |
|---|---|
| PRECODE_v03_VI.md | cba5407ab1ef0862169d44718a6be48824ce5a53b106cc1cc05cdc5b39613bff |
| STATISTICAL_CRITERION_LEDGER_v03_VI.md | 004fe2b62730159e09684014dd67161572448ed05246e11af5249b28fe24b860 |
| BAN_GIAO_FOCUSED_DISTINCT_REREVIEW_PRECODE_v03_VI.md | e7e63e05acab97216bd1810008cdf8b3292d8963bac028caf66a1d190873e911 |
| PRECODE_v04_VI.md | e8ce0c0914b0cd4c136de7025f14c32a3cb6c97b5c0f47c912874a00161a8595 |
| STATISTICAL_CRITERION_LEDGER_v04_VI.md | 6c53bc15a27dd34714e28c897066c1c88f85667b0cf60b599ec17ea12d787511 |

Candidate gồm hai tệp v04, bắt buộc nghiệm thu cùng nhau. Bằng chứng review trước là báo cáo Reviewer B do Owner cung cấp trong chat: verdict REVISION_REQUIRED, 5/8 PASS SCOPED, 2/8 residual, 1/8 FEASIBILITY HOLD. Không tự biến báo cáo đó thành nghiệm thu v04; không có file nguyên văn Reviewer B trong workspace đợt này. GitHub minhtri22/tria vẫn chưa xác minh; local project NON_GIT đã được Owner xác nhận là thư mục tạo sẵn. Chỉ chứng nhận local publication, không có commit, push hay quyền GitHub mới.

## 2. Phân xử Author, không phải verdict reviewer
| Finding | Hiệu chỉnh | Điều kiện distinct reviewer |
|---|---|---|
| PC-R01–R05 | Bảo toàn PASS SCOPED v03 và giới hạn quy kết transfer toàn pipeline. | Không mở lại trừ regression có bằng chứng. |
| PC-R06.a HIGH | V1–V3/R1–R3, n=4096/lớp, 26 ID P06; 190 ID chính, 1260 cận DEV, 380 TEST. Không gộp lớp; ngưỡng cũ giữ nguyên. | So ontology và phân xử mơ hồ; ca aggregate đạt nhưng một lớp trượt; tính đủ ID và cận. |
| PC-R06.b CRITICAL | Partition trước draw, IID parent packet theo mixture cố định với hoàn lại, không quota/dedup/replacement sau draw; audit gate không tuyển mẫu; conditional inference đúng phạm vi. Chứng nhận IID còn HOLD. | Kiểm ca quota, shared random parent, near duplicate, missing sham, pool thiếu, coverage vô điều kiện; phân biệt đặc tả và dữ liệu thực. |
| PC-R08.a HIGH | Tiebreak theo k128 fixed workload, 80% sàn mỗi đích; CPU trung bình 5 seed, một lần source/H, một adaptation mỗi đích (mean 4 pool), 10k episode/đích; RAM max RSS, CPU 5%/RAM 64MiB rồi active params/A-B-C. | Ca cost-to-floor k32 vs fixed k128, missing assurance cost, nondiscrimination không tương đương. |
| PC-R07 | Query upper bound 15.482.880 DEV nếu zero-shot không reuse, 14.745.600 nếu chỉ scratch zero-shot reuse, 13.271.040 nếu đủ 6 reuse; TEST 2.949.120. P06 thêm kế toán panel, phục vụ chuẩn hóa và mọi chi phí phụ. | Kiểm exact reuse key và non-overlap category. FEASIBILITY HOLD đến qualification được cấp quyền. |

## 3. Arithmetic và quy tắc bất biến
P06 3×4+3×3+5=26; tổng 176−12+26=190. DEV 2×[3×(190+4)+48]=1260; TEST 2×190=380. Hoeffding MC 2,871856 đpt/RK 5,743712 đpt; CP leak 0/2048 DEV 0,493631%, TEST 0,435373%. Empirical Bernstein phương sai 0/.05/.25, DEV n4096,R=2: 1,233931/2,859813/4,869514 đpt. Không bootstrap, không thay ngưỡng hoặc phương pháp. Theorem 4 do Reviewer B v03 báo đã xác minh, Author không tuyên bố độc lập đọc bài gốc lượt này.

Giữ 11 trụ, ba kiến trúc và 224 core-hour. Fit 105 nguồn +105 H, 1800 adaptations DEV (72000 updates) với scratch reuse exact, 360 TEST (14400). Trần 27 core-hour scoring DEV trước chi phí phụ tương ứng 6,278 ms/query ở worst case. P06 921600/307200 logical branch-packet DEV/TEST; standardized serving đến 300000 episode DEV trước reuse. Không phải số đo; nếu dự toán không đủ HOLD. Không hạ chuẩn.

## 4. Handover
Distinct Reviewer B chỉ phân xử PC-R06.a/.b và PC-R08.a, kế toán PC-R07 và custody v04. Verdict tài liệu ACCEPT_REMEDIATION_SCOPED / REVISION_REQUIRED / HOLD_EVIDENCE_OR_FEASIBILITY; CPU feasibility vẫn HOLD dù chấp nhận thiết kế. 0/11 trụ chứng minh, 0/3 kiến trúc chọn. Chưa roster thực nghiệm, benchmark, runner, training, mở TEST hay sửa dự án nguồn. Excel/source-project evidence và nguyên văn reviewer v03 chưa được chuyển vào thư mục trong đợt này; giữ hạn chế nguồn v03. Không tự mở phase mới.
