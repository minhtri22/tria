# TRIA — FPT V01: kết toán tri thức khoa học

CP165 kế thừa 49 ID. Hai B306 S227/S349 được sao chép nguyên trạng. Cùng 128 đề xuất Adam mỗi nhánh, cùng K3 fit/eval và K1/K2 reference/observer gần nhị phân, không trùng byte giữa các panel và với K3 V01. Hai nhánh đều đánh giá bốn tỷ lệ 1, 1/2, 1/4, 1/8; ordinary luôn chọn 1, preserving chọn tỷ lệ lớn nhất có biên logit >=0.04999+1e-10 và biên route >1e-10, nếu không thì abstain. Moment Adam vẫn tiến ở mỗi đề xuất. Observer không dùng lựa chọn. Tiêu chí thu nhận K3 >=95% toàn panel, >=90% mỗi toán tử, tăng >=5 điểm %, bảo toàn 768/768 tại năm mốc.

## Kết quả
FAIL_SCOPED cho mục tiêu đồng thời.
Mỗi số điểm trên 768 dòng, mốc 0/8/32/64/128.
|Seed|Arm|K3|K1/K2|Commit khác zero|
|---|---|---|---|---|
|227|ordinary|625/646/674/681/698|768/756/766/755/750|128|
|227|preserving|625/625/625/625/625|768/768/768/768/768|0|
|349|ordinary|616/653/670/666/665|768/732/756/757/750|128|
|349|preserving|616/631/631/631/631|768/768/768/768/768|1|

K3 cuối theo toán tử 192 dòng: ordinary 227 [176,174,168,180], preserving 227 [171,154,144,156], ordinary 349 [169,165,166,165], preserving 349 [169,156,157,149]. 255/256 đề xuất preserving bị từ chối; 1020/1024 ứng viên tỷ lệ không đạt logit, tất cả đạt route; 4 ứng viên khả thi tại đề xuất đầu S349. Đây là giới hạn của hướng và tập tỷ lệ đã thử, không phải chứng minh bất khả thi của toàn bộ không gian tham số.

## Tri thức bổ sung
- FPT-K01 — PASS_SCOPED: gate tham chiếu bảo toàn K1/K2 trên panel observer mới tại cả năm mốc, cả hai seed. Không chứng minh bảo toàn tổng quát hay liên tục giữa các mốc.
- FPT-K02 — FAIL_SCOPED: Adam với gate tỷ lệ cố định không đạt thu nhận K3 đồng thời bảo toàn K1/K2; 255/256 đề xuất abstain, mọi ứng viên bị loại do logit. Không suy ra phải đổi kiến trúc.

Tổng 51 ID: 49 + 2.

## Bằng chứng
Source TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01.py SHA256 9ae915f3619d555884f2d37aed96a3c8b031532e0deceb02398c69197feecd29.
Terminal diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_TRANSFER_V01/terminal.json SHA256 11a9dba08cf0e6bbe9cc46bb1c6379a8ef765894daaf370c0d532cd8e6f0fef2.
Ordinary Native Core task_job_submit proxy rjob_ea0c27229e795d0eadacfacb0cef3f6b, terminal event 6707, exit 0. 512 đề xuất, 257 commit khác zero, 98304 dòng gradient, 1574400 dòng reference, 30720 dòng đánh giá. Runner 1.015s. Self-QA scalar/vector, state bytes, roster disjoint, exact starts, original SHA before/after. Đối chiếu 11/11 member SHA, toàn bộ trace và score, phân loại 1024 ứng viên; không chạy lại. Kiến trúc 306 giữ nguyên, CP154 TEST không chạy lại. Các panel khác byte nhưng cùng các ô ngữ nghĩa gần nhị phân. Cùng bài K3, hai seed, reference supervision, không đo lợi thế chuyển giao mới hay năng lực tự chủ.

Hướng tiếp theo: phân xử khả thi của hướng cập nhật thay thế Adam bằng kế thừa FCP, xác minh actual nonlinear witness thay vì chỉ dựa vào tuyến tính hóa.
