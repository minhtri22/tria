# TRIA × ICC — Định vị chuyển tiếp quên sớm CCC-A001

**Ngày 10/12/2026 · Phụ lục Author cho KM03/KM06 V04**

Operation `TRIA_ICC_CCC_A001_EARLY_FORGETTING_TRANSITION_LOCALIZATION` hoàn tất phần phân tích quan sát trong hai cửa sổ đã khóa. Cơ chế nhân quả giữ `UNRESOLVED`. Kết quả bổ sung vào CCC-A001-K03 ở cấp Author. Nghiệm thu Distinct Reviewer của CCC-A001 vẫn `PENDING`.

## Nguồn và phạm vi

- Parent TRIA checkpoint 90, settlement V04 SHA-256 `7d6fc049b6f488b84b415e80b0ff734422b3e44e660a01e88a9daef2d015748e`. TRIA `main` ở `5d35d3fc76a1c9c16678ef94a51a6f60a4713b83`. Sáu báo cáo trong managed worktree trên `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912` chứa 33 historical knowledge IDs.
- ICC checkpoint thực tế 39, `main` ở `43167223571476d35ad3b1a2584b8c7e3f609c37`. CP01 và TS01 đã đóng scoped. TS01 xác lập sử dụng lịch sử với cell A/B đóng băng và trạng thái theo hợp đồng. TR01 ở mức thiết kế. CCC-A001 giữ B306, comparator A562 và V04.
- Đọc đủ hai tệp Owner. SHA-256 handoff `99631dee40d4e1fe2cf4fe97aa652ba6c14acf1eac4978b1e6d75ec804fdd8fe`, PowerShell `254c059ca05cddbce07c6d24b08ef51a79e564af008597f1ef51013128096c49`. Có bốn JSON và terminal marker. Kiểm tra từ dữ liệu đã niêm phong bằng số học trên byte FP64 và roster, xác minh 21/154 mục thực sự dùng, bao gồm tám tệp nhị phân, bốn score, commitment, roster, bốn tệp TRAIN, outcome và hai closure. Manifest SHA-256 `d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc`. Runner V02 SHA-256 `b7344db6ce3edb39b1c36d3532ee67925e34d76f00990bc4610f05553dbeb266`. Roster khớp đúng thứ tự K₁ trước K₂ của runner.
- Cả 42 trạng thái, năm block và bốn baseline zero đều khớp output Owner. Quy ước drift từ W500, step từ trạng thái liền trước và W500 định nghĩa step bằng 0. Phân tích này có 0 model forward, 0 optimizer update và 0 lần chạy lại. CCC-A001 one-shot đã tiêu thụ.

## Phát hiện quan sát

| Seed và cửa sổ | Chuyển tiếp mất K₁ trong Sequential | K₁ minimum margin của Interleaved |
|---|---|---|
| 227, W500–509 | q₀ W508→W509, +0.424124 → −0.718945, 32/128 mẫu chuyển sang sai. q₁ tại W509 +2.744250. | +6.064038 → +6.102343 |
| 349, W500–510 | q₁ W509→W510, +0.648290 → −0.112652, 4/128 mẫu chuyển sang sai. q₀ tại W510 +0.859188. | +5.757389 → +5.800068 |

Cả 36 mẫu K₁ chuyển sang sai đều có cặp giá trị toán hạng có thứ tự (1,0) theo roster. Định tuyến ngưỡng 0.5 đúng cho mọi hàng TRAIN thuộc cả bốn operator trong cả bốn cửa sổ. Các giá trị định tuyến liên tục vẫn đổi. Trên các hàng K₁ vừa mất, drift định tuyến lớn nhất của bước chuyển là 0.008285 và 0.009043. S227 và S349 mất K₁ trước khi đạt joint K₂ theo ngưỡng margin 0.05. I giữ đúng 512/512 ở từng trạng thái trong cửa sổ và minimum margin của từng operator tăng. Hai lịch cùng seed và khởi tạo có lịch sử exposure và trạng thái tham số/Adam khác nhau ở W500, nên I là tham chiếu quan sát.

| Seed/arm | Drift route K₁ tối đa W501 → cuối | Drift logit gap K₁ tối đa W501 → cuối | L2 cuối so W500 theo R / M / b / V / d |
|---|---:|---:|---|
| 227/S | 0.003553 → 0.065763 | 0.839247 → 8.075409 | 0.912403 / 2.150832 / 0.941254 / 1.468229 / 0.119063 |
| 227/I | 0.000038 → 0.000339 | 0.006071 → 0.050362 | 0.008651 / 0.023148 / 0.005053 / 0.017720 / 0.000306 |
| 349/S | 0.004680 → 0.090918 | 1.478985 → 11.027444 | 1.057745 / 2.663534 / 1.217033 / 1.940976 / 0.178761 |
| 349/I | 0.000049 → 0.000479 | 0.005985 → 0.068116 | 0.009640 / 0.023604 / 0.004780 / 0.021140 / 0.000186 |

Năm block đều đã đổi tại W501. R/M/b/V tăng drift L2 theo từng trạng thái trong cả bốn cửa sổ. d có quỹ đạo không đơn điệu ở S. Các bước L2 lớn nhất của R/M/b/V xảy ra trước bước mất K₁ ở cả hai S. Relative drift của d phụ thuộc norm W500 nhỏ, ví dụ 0.01653 ở S227. Kích thước block, đơn vị route và đơn vị logit khác nhau, nên các cực đại này chỉ mô tả độ dịch chuyển trong từng đại lượng.

## KM03 — Giới hạn cơ chế

- Mất quyết định chọn toán hạng theo ngưỡng bị loại trừ như lời giải thích cho các hàng đã quan sát. Dịch chuyển định tuyến liên tục, compute/readout và tương tác giữa chúng vẫn là các giả thuyết.
- Riêng thay đổi bias đầu ra d tại bước mất K₁ không đủ để làm hàng vừa sai rơi dưới 0.05 nếu cố định các phần khác ở trạng thái trước bước. Với mọi hàng, đóng góp trực tiếp vào signed margin có trị tuyệt đối ≤ √2 × step_L2(d), tức ≤0.05402 cho S227 và ≤0.01033 cho S349. Khoảng cách nhỏ nhất tới 0.05 trước bước ở các hàng này lần lượt là 0.37412 và 0.59829. Giới hạn đại số này áp dụng đúng một bước cuối và không quy kết vai trò tích lũy của d.
- Gradient attribution, Adam moment interference và cơ chế riêng của composition vẫn `UNRESOLVED`. Mẫu (1,0) trong hai seed là đầu mối định vị hữu hạn, chưa xác lập một quy luật chung.

## KM06 — Một hành động khoa học tiếp theo

Soạn thiết kế phân xử Author để Owner xét duyệt phép hoán đổi đóng băng router R và phần tính toán/readout M,b,V,d giữa hai snapshot ngay trước/sau mất K₁, theo từng seed. Dùng W508/W509 cho S227 và W509/W510 cho S349. Hai góc gốc có dự đoán niêm phong, hai góc chéo mỗi seed là phép thử tương lai cần quyền riêng. Khóa trước chuẩn margin 0.05 trên toàn bộ K₁, theo dõi nhóm (1,0) và margin K₂ để đo đánh đổi. Hai góc chéo cho phép phân xử tác động có điều kiện của R, phần tính toán/readout và tương tác tại các trạng thái cụ thể. Thiết kế này chưa cấp quyền evaluation, TRAIN, rerun hoặc thay đổi kiến trúc.

Phụ lục nối tiếp V04. Lineage và số ID đã chấp nhận của hai chương trình được bảo toàn. Checkpoint chỉ ghi phân xử Author.
