# Bàn giao Focused Distinct Re-review — PRECODE v03

**04/12/2026 · Author → Reviewer B độc lập · REVIEW PENDING · EXECUTION_AUTHORIZED = FALSE**

Đề nghị phản biện độc lập bản hiệu chỉnh v03 đối với đúng tám finding PC-R01–PC-R08. Bản v03 là đề xuất của Author. Phán quyết **REVISION_REQUIRED** của Reviewer B tiếp tục áp dụng cho v02. Không có finding nào được đánh dấu đã nghiệm thu độc lập qua biên nhận này. Mọi phép thử thực nghiệm, hiệu chỉnh CPU hay mở TEST cần quyền riêng.

## Gói bản công bố và bằng chứng cha

| Hồ sơ | Kích thước | SHA-256 |
|---|---:|---|
| [PRECODE v03 VI](PRECODE_v03_VI.md) | 40924 byte | **cba5407ab1ef0862169d44718a6be48824ce5a53b106cc1cc05cdc5b39613bff** |
| [STATISTICAL_CRITERION_LEDGER v03 VI](STATISTICAL_CRITERION_LEDGER_v03_VI.md) | 13444 byte | **004fe2b62730159e09684014dd67161572448ed05246e11af5249b28fe24b860** |
| [PRECODE v02 VI](PRECODE_v02_VI.md) | 43.849 byte | ff4977cdbeb3cc7d8099583965ea46f2479bc99d989ffbad6efc2c1ce9a25e41 |
| [Bàn giao v02](BAN_GIAO_REVIEWER_PRECODE_v02_VI.md) | 12.159 byte | 40bd040fdbc1e0831443f09daaa83d6aa3f607eb80f474c9b17ca06f063d9155 |
| Phản biện Reviewer B do người dùng đính kèm | Văn bản gốc, không đổi | 8212c8ac3cb3324d750d5235fb0e08ff8c876cc3bdc8f7052eaf74dcfe901137 |
| Excel v03 | Bản nguồn đúng hash | e6968a13f4df1ad3162a32e5a6735c155955880fc8ec7b0f4675ace3ecfce2b5 |

Sổ thống kê là thành phần bắt buộc của đúng bản v03. Reviewer ghi cả hai digest trong biên nhận. Giữ nguyên v02 và hồ sơ cũ để truy vết phạm vi của review ban đầu.

## Đối chiếu từng finding

| Finding và mức độ | Hiệu chỉnh của Author | Điều kiện reviewer cần phân xử |
|---|---|---|
| **PC-R01 · Critical** · Native và đảm bảo hệ thống | §1, §4. Hai sổ NATIVE_MODEL_CAPABILITY và SYSTEM_LEVEL_ASSURANCE với yêu cầu riêng. P01 thuộc hệ thống. P06/P07/P09 phải đạt cả hai. Lệnh bị chặn vẫn ghi sai native, raw leak giữ nguyên trong chấm. | Kiểm bảng ánh xạ đúng 11 trụ. Diễn tập tình huống mô hình yêu cầu trái quyền nhưng cổng chặn được và tình huống biên sạch nhưng raw lộ. Xem hai tầng có thể nhận phán quyết khác nhau trước khi tổng hợp. |
| **PC-R02 · High** · Hợp đồng kiến trúc | §2. Khóa ba đại diện, parametric shape, trạng thái, truy cập, update, tham số tổng/hoạt động, sizing và budget chung. Giới hạn kết luận trong ba hiện thực cụ thể. | Tính lại tham số, cache/state payload, ngân sách truy cập và treatment của router. Trước thực thi còn cần graph/metadata đúng hash và số đo thực tế. |
| **PC-R03 · Critical** · Khả định và shortcut | §3. Hợp đồng TASK_IDENTIFIABILITY_AND_SHORTCUT_CERTIFICATE, giới hạn oracle theo phép chiếu, witness phản thực và vị trí/runtime reset. Panel P08 khóa mẫu 2×2 cân bằng cho cận từng kênh 50%. Scorer hiện thực độc lập và kiểm mutation. | Phản ví dụ nhãn lệch 99/1, thời điểm rẽ có cue lộ, sham ngoài miền và cùng lỗi generator/scorer đều phải bị phát hiện. Chứng nhận roster/scorer thực tiếp tục HOLD cho tới khi tầng được cấp phép tạo evidence. |
| **PC-R04 · High** · Đối chứng Learning | §4 T05. Giữ W0 và xáo toàn phần. Bổ sung nhánh phá có cấu trúc bảo toàn c, độc lập mục tiêu theo z trong c. Giữ ngưỡng 15 đpt với từng đối chứng. Tuyên bố học quy luật gắn T03 và cert khi dùng cùng hệ. | Phải kiểm các bảng c×z×nhãn, cấu trúc của nhóm đối chứng, tính đồng dạng ngân sách và holdout mới S1–S5. Một hoán vị chỉ đảo nhãn theo luật cố định không đáp ứng đối chứng. |
| **PC-R05 · Critical** · Quy kết Transfer và compute | §5. Tách tiện ích pipeline, quy kết nguồn ở trạng thái OUT_OF_SCOPE và độ bền cùng compute. Cả bốn contrast MC yêu cầu L≥−2 đpt, bán độ rộng ≤3 đpt, seed 101 đạt biên và lệch CPU ≤5%. | Khoảng −20 đến +5 đpt phải giữ HOLD. Kiểm tính xác đáng của biên không thua kém. Hạn chế diễn giải T06 do cả nguồn lẫn H thay đổi. |
| **PC-R06 · Critical** · Độ phân giải | Sổ thống kê khóa 176 ID chính mỗi ứng viên, 4 ID MC mỗi ứng viên, 48 contrast xếp hạng toàn DEV. Số ô một phía DEV 1.176, TEST 352. Mẫu số độc lập và cận hữu hạn mẫu thay bootstrap. Suy luận điều kiện trên năm seed đã nêu. | So đúng danh mục nguyên tử, giả thiết IID sau gộp packet, per-class mẫu số, cận rare-event và công thức empirical Bernstein. Phải kiểm khả năng có đủ packet độc lập thật với topology template đã khóa. Nguồn định lý empirical Bernstein chưa có nội dung truy xuất trực tiếp trong lượt Author. |
| **PC-R07 · High** · Khả thi CPU | §6. Giữ 224 core-hour. Nhận dạng CPU qua metadata, phân bổ theo branch và đưa ngưỡng break-even. Tái dùng scratch đúng hash và chấm mỗi query ở một pool. Kế hoạch có dự phòng từng tầng. | **FEASIBILITY HOLD.** Cần biên nhận máy/affinity và dự toán có số hiệu chỉnh thật của tầng 0 sau ủy quyền riêng. Đặc biệt kiểm 13,27 triệu lượt query-branch DEV cùng các tác vụ nguồn/phụ trợ dưới cap. Chưa có số CPU-s/update hay CPU-s/query đo được. |
| **PC-R08 · High** · Chọn và khóa TEST | §5, §7. Một estimand θ là min của bốn delta AUC. Khoảng chênh ghép cặp chiếu từ 16 contrast tới đúng θ(a)−θ(b). Ưu thế cần cận dưới >1 đpt, sau đó mới phân xử CPU/RAM. Mã giả bao gồm thiếu/cycle/HOLD/FAIL/không đủ ứng viên. | Xem case một FAIL và hai HOLD, lần thiếu interval, hòa tài nguyên, chỉ một eligible, ưu thế nhiều chiều và TEST FAIL. TEST chỉ xác nhận đúng chữ ký đã khóa và không thể chọn hạng nhì. |

## Thay đổi thiết kế và biên còn mở

- V03 giữ cả 11 trụ và ba đại diện. Thêm một fit đối chứng cấu trúc cho regime cùng token. Baseline P08 đơn kênh có cả nguồn và H cùng budget. Hai chế độ dùng lại scratch khi hash khớp. Quy mô trần tầng 2 thành **105 fit nguồn, 105 fit H, 1.800 lượt thích nghi và 72.000 update thích nghi**. Tầng 3 vẫn 360 lượt và 14.400 update thích nghi.
- V03 dùng 24.576 super-packet đích để phân giải biên MC và 2.048 packet leak độc lập. Tập hỗn hợp và số lượng cố định trước DEV. Tính tay và đọc lại tài liệu đã đối chiếu số cận và số lượng dự kiến. Chưa có dữ liệu để xác nhận n hiệu dụng hoặc phương sai thực tế.
- Hợp đồng cận dùng Hoeffding, Clopper–Pearson và empirical Bernstein, với điều kiện lấy mẫu đã ghi. Chưa có tuyên bố cho seed mới. Quản trị P01 và phán quyết hệ thống P07/P09 có bằng chứng riêng khỏi năng lực học.
- Chưa đưa tuyên bố phân lập phần đóng góp của pretrain nguồn khỏi H. Sổ nguồn v02 vẫn giới hạn ở những đoạn đã đối chiếu. Dữ liệu thô, toàn bộ liên kết riêng, bản phát hành gốc E3 learning và các bài báo ngoài Excel còn trong phạm vi chưa tái xác minh.

## Biên nhận đề nghị

Reviewer ghi danh tính, ngày, mức độ độc lập, hai hash v03, trạng thái **ACCEPT_REMEDIATION_SCOPED**, **REVISION_REQUIRED** hoặc **HOLD_EVIDENCE_OR_FEASIBILITY**, và câu trả lời riêng cho từng PC-R01–PC-R08. Mỗi finding ghi đoạn đã đọc, bằng chứng cần thêm, độ nghiêm trọng và ranh giới kết luận. Phân biệt phán quyết về tài liệu với tính khả thi CPU và với quyền thực thi. Ngay cả khi chấp nhận thiết kế, trụ cột khoa học vẫn cần evidence mới theo giao thức được cấp quyền.

**Trạng thái bàn giao.** 0/11 trụ cột được chứng minh. 0/3 kiến trúc được chọn. PC-R07 giữ FEASIBILITY HOLD. Chưa sinh dữ liệu thực nghiệm, đo benchmark CPU, viết runner, training hoặc mở TEST. Nguồn dự án và hai tệp v02 không đổi. **EXECUTION_AUTHORIZED = FALSE.**
