# TRIA — Khả thi của hướng cập nhật có bảo toàn chức năng V01

## Câu hỏi và kế thừa
CP167 kết toán FPT V01 với 51 tri thức. Phân xử tồn tại hướng cập nhật cục bộ cải thiện K3, đồng thời duy trì K1/K2 trên B306 hiện hữu. Kế thừa Jacobian signed-logit, giới hạn L1/Linf và directed rounding của FCP; điều chỉnh bài toán LP sang mục tiêu giảm cross-entropy K3 bậc nhất với ràng buộc biên logit và route trên 768 dòng reference. Không thay đổi kiến trúc.

Hai anchor là endpoint nhánh preserving của FPT V01: S227 (trọng số gốc) và S349 (sau một cập nhật khác zero). Cùng fit/reference FPT. Một đề xuất Adam bước đầu với moment mới tại mỗi anchor, không phải tiếp nối moment cũ; dùng độ dịch chuyển thực của đề xuất để chặn cả L1 và Linf của LP. Mỗi seed một LP, một candidate full, không dò tỷ lệ. Tất cả candidate được niêm phong trước khi forward observer. Hai observer mới 768 dòng/panel khác byte với toàn bộ panel K3 V01/FPT, nhưng cùng miền ngữ nghĩa. Witness: cập nhật khác zero, giảm fit CE >1e-6, 768/768 reference và 768/768 retention observer đạt biên đã khóa. CE observer và accuracy báo riêng, không dùng lựa chọn. Không commit candidate thành model gốc.

## Kết quả
PARTIAL_WITNESS. Hai LP có trạng thái optimal theo HiGHS, residual primal lần lượt 6.94e-18 và 0. Không tuyên bố chứng chỉ tối ưu toán học chính xác. Cả hai candidate đáp ứng điều kiện tuyến tính hóa; chỉ S349 đạt witness phi tuyến thực tế.

|Seed|State|K3 observer CE|K3 observer đúng/768|K1/K2 observer đạt/768|Fit CE|
|---|---|---:|---:|---:|---:|
|227|base|0.5898039395|627|768|0.5307987049|
|227|Adam|0.5259023366|630|732|0.4665986672|
|227|LP|0.5243714078|627|760|0.4663985497|
|349|base|1.0561530108|630|768|0.9964224933|
|349|Adam|0.6601758878|644|722|0.6402419963|
|349|LP|0.8057449789|644|768|0.7690392395|

S227: LP giảm fit CE 0.0644001553; observer CE giảm 0.0654325316; biên logit tối thiểu reference tuyến tính 0.0499910001, thực tế 0.0333443013 và observer 0.0333435624. 8 dòng không đạt ngưỡng biên, không đồng nghĩa 8 nhãn sai: min logit vẫn dương, min route vẫn dương. S349: LP giảm fit CE 0.2273832538 và observer CE 0.2504080319; biên logit tuyến tính reference 0.0499910001, thực tế 0.0532291979, observer 0.0532183943; đạt 768/768 cả reference và observer. Adam mới mất bảo toàn ở cả hai anchor. L1/Linf caps đối chứng được kiểm tra bằng displacement của FCP. Không suy ra LP ưu thế chung, không xác lập học K3 hoàn chỉnh hoặc quỹ đạo nhiều bước.

## Tri thức bổ sung
- DFE-K01 — PASS_SCOPED: ở cả hai anchor, bài toán LP cục bộ có nghiệm giảm CE bậc nhất và đáp ứng biên tuyến tính với caps Adam. Một witness phi tuyến cụ thể trên S349 giảm CE và tăng 14 dòng K3 đúng đồng thời bảo toàn 768/768 K1/K2 trên reference và observer. Đây là bằng chứng tồn tại hữu hạn, không chứng minh khả năng học liên tục.
- DFE-K02 — FAIL_SCOPED: candidate LP full của S227 không đạt điều kiện bảo toàn margin thực tế dù đạt tuyến tính hóa và giảm CE. Tám dòng observer không đạt ngưỡng margin, min signed logit vẫn dương. Không suy ra mọi hướng cập nhật bất khả thi; cần định vị chênh lệch tuyến tính-phi tuyến trước khi thay đổi phương pháp.

51 + 2 = 53 tri thức. Không ghi lỗi hạ tầng vào lineage khoa học.

## Bằng chứng và tự QA
Source: TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01.py SHA256 b9a0d158cad47b0973bc891a71bfab7a65597cf2e59ce8b72d116279a1591098.
Terminal: diagnostics/TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01/terminal.json SHA256 e1849fe5ccf15336e4c95e59b453379bec3d7d39346e0825606f773c87d66c52.
Ordinary Native Core task_job_submit proxy rjob_aa195244c3eba96eff6ab334bbcea3a7, event 6714, exit 0. 2 LP, 28 batches, 16896 logical forward rows, 0 commits, 0 retries, 0 CP154 TEST reruns, 0 thay đổi trọng số gốc. 54 evidence members, 30427375 bytes; runner readback tại mỗi write, scalar/vector score parity, exact cap and source pins. Read-only hậu kiểm 9/9 artifact trọng yếu SHA khớp, 29/29 member bindings của candidate release khớp terminal. Không tuyên bố đã tái chấm toàn bộ logits độc lập sau run. Hạn chế: 2 anchor, một objective, full-step, reference supervision, near-binary finite observer, không học tự chủ.

## Hướng tiếp theo (chưa thực thi)
TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION: phân tích offline dữ liệu LP/Jacobian và candidate predictions đã niêm phong để định vị chênh lệch margin tuyến tính-phi tuyến theo từng dòng, từng toán tử, nhất là 8 dòng S227 không qua ngưỡng. Đối chiếu S349, không forward mới, không tăng tham số, không thử thêm scale mặc định. Chỉ đề xuất điều chỉnh tối thiểu sau khi định vị.
