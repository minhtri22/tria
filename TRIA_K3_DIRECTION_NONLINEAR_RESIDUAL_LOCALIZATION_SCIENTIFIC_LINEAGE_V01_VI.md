# TRIA — K3 Nonlinear Residual Localization V01

CP167, kế thừa 53 tri thức. Phân tích offline toàn bộ 54 artifact DFE đã niêm phong; không import model, không gọi forward, không LP mới, không cập nhật, không tạo candidate/scale mới. Dùng ma trận ràng buộc LP đã lưu, delta trọng số đã niêm phong, logits và routes đã lưu. Tái dựng đại số các hạng tử activation tại hai endpoint từ routes và trọng số hiện hữu (không tạo prediction mới). Logits niêm phong là nguồn sự thật. Đối chiếu 3.072 reference rows và 3.072 observer rows theo khóa ngữ nghĩa q/i/j/bits; hai panel khác byte. Hai seed, hai candidate LP/Adam mỗi seed.

## Kết quả — LOCALIZED_SCOPED
S227 LP: 8/768 reference và 8/768 observer không đạt biên logit 0.0499900001, cùng đúng 8 khóa ngữ nghĩa, toàn bộ q2. Không sai nhãn, không vi phạm định tuyến. Cả 8 dòng có 3–4 trạng thái kích hoạt ReLU thay đổi. Chỉ mục reference zero-based: 397,423,459,471,509,519,557,571. S349 LP: 0/768 vi phạm ở cả hai panel; không sai nhãn, route dương. S227 LP 219/768 và S349 LP 193/768 reference rows có ít nhất một ReLU flip; riêng q2 72/192 và 33/192. Thay đổi ReLU không tự nó đủ gây vi phạm.

Phân rã phần dư signed margin actual - (base + J delta) thành routing curvature, M × route cross, ReLU switch và V × hidden cross. Trung bình signed trên 8 dòng S227: [-0.000053306790633771066, 0.00008561222523847553, -0.026198957551397357, 0.0006780039047680235]; trung bình độ lớn tuyệt đối [0.000053306790633771066,0.00016469374563461627,0.026198957551397357,0.0006780039047680235]. ReLU switch là thành phần âm trội từng dòng; khoảng 96.7% tổng mean absolute thành phần. Residual từng dòng lỗi nằm [-0.03873112504664834,-0.014706663810367837]. Min logit S227 LP tuyến tính 0.04999100009999991, thực tế 0.03334430128208732, observer 0.033343562437896934; S349 0.049991000100007454, 0.053229197913563744, 0.05321839431399544. S349 q2 vẫn có residual âm đến -0.061421257722741984 trên một dòng, nhưng không vi phạm do biên dự trữ khác nhau. Không đồng nhất min tuyến tính và min thực tế nếu khác dòng.

Độ khép kín decomposition max trên S227 LP 8.550777273741428e-15, S349 LP 6.985211020715809e-14; cả hai Adam <1.1e-13. Linear reconstruction error LP S227 1.915134717478395e-15, S349 3.375077994860476e-14. Độ lệch route thực tế so với tuyến tính max abs S227 1.749265256595356e-5 và S349 1.8668034564850446e-5. Tất cả 4 candidate cùng xác nhận điểm bảo toàn từ terminal DFE.

## Tri thức bổ sung (append-only)
- NRL-K01 — PASS_SCOPED: sai lệch phi tuyến làm mất biên chức năng của S227 LP được định vị đại số đến hạng tử chuyển trạng thái ReLU là thành phần âm trội trong cả tám dòng q2; reference/observer khớp khóa ngữ nghĩa, không lỗi nhãn hay route. Không phải xác lập nhân quả bằng can thiệp hoặc chứng minh cần thay kiến trúc.
- NRL-K02 — PASS_SCOPED: sự xuất hiện chuyển trạng thái ReLU không đủ để suy ra mất bảo toàn chức năng; S349 có 193/768 reference rows với flip, 33/192 q2, song toàn bộ reference và observer đạt. Cần xét phần dư có dấu tương đối với biên dự trữ. Giới hạn hai anchor, một LP full candidate mỗi seed.

Tổng 55 ID = 53 + 2.

## Evidence
Source TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION_V01.py SHA256 bdc99e233dae8cf9ec625bef218eef67efa06bd12bb7016a650b2a3e2a9c82db.
Evidence diagnostics/TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION_V01/terminal.json SHA256 daec849e72c23637ca7397956b6943150e7dc7e1d7c6e306fcc2149176ea998a; row_residuals.json 1259157 bytes SHA256 7bb2740622afa92e6e01ed3b69ba76a4f2a0127004def0ec98fb34d7db53cd8f. Ordinary Native Core task_job_submit proxy rjob_89cff6477d576262de9ba0cfbeb25108 terminal event 6716 exit 0. 54/54 parent hash, 29/29 candidate release bindings, readback output and original weights verified. Zero model calls, LP calls, updates, candidates, retries, CP154 TEST. Hạn chế: reference Jacobian only; observer match semantic key, not exact continuous row; no causal intervention, no universal inference.

## Hướng tiếp theo (chưa thực thi)
TRIA_K3_ACTIVATION_AWARE_DIRECTION_DESIGN — thiết kế tối thiểu kế thừa FCP để giữ bất đẳng thức margin đồng thời tính đến chuyển trạng thái ReLU; ưu tiên phân tích ràng buộc tránh vượt điểm gãy có chọn lọc trên reference và tính khả thi, không khóa toàn bộ ReLU theo mặc định vì có flip không gây mất bảo toàn. Chỉ thiết kế trước, không thêm model run, tham số hoặc quy luật kiến trúc. Không dùng observer đã công bố để lựa chọn candidate.
