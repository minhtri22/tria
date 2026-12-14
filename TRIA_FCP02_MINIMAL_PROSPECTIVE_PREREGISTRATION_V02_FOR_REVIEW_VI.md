# TRIA FCP02 — Minimal Prospective Design & Preregistration V02
## Bản trình nghiệm thu thiết kế độc lập · Parent CP131

**11/12/2026 · Author · TRIA CP131**  
`TRIA_FCP02_MINIMAL_PROSPECTIVE_DESIGN_PREREGISTRATION_LOCK`

**Disposition Author: `PREREGISTRATION_CANDIDATE_V02_READY_FOR_FOCUSED_REVIEW`.** Nội dung đề xuất đã chốt R01–R03; không phải canonical lock, independent acceptance hoặc admission. Native Core xác nhận CP131 `DESIGN_OPEN_NOT_LOCKED`. Chỉ thay nội dung thiết kế có liên quan trực tiếp; giữ nguyên B306, hai anchor, hai scale, 2.560 row visits và 4 LP tối đa.

Predecessor local candidate SHA-256: `857f37ffd7a2ca9201b9905916603af7935f837982c297817a77a197b5bf210a`. Các ghi nhận từ lượt trước (registry, ICC CP71, route release, W500 slice hashes, 41 IDs) được kế thừa với provenance rõ; lần này tái xác nhận TRIA CP131, đọc trực tiếp các source trong §7, không tái đọc raw binary hoặc chạy model.

## 1. Trạng thái đã đối chiếu (biên bản tiền nhiệm và live readback hiện tại)

| Mục | Quan sát |
|---|---|
| TRIA | `tsk_bf304825fea617d4e5ab1d53`, GIT, CP131, `RECOVERABLE`, owner/session rỗng, `cleanup_pending=false`. Registry theo biên bản tiền nhiệm có 25 job terminal gồm 23 `SUCCEEDED` và 2 `FAILED`. Ba terminal liên quan FCP01 là 6508 `FAILED`, 6514 và 6518 `SUCCEEDED`. |
| Branch và worktree | `remotemcp/task/tsk_bf304825fea617d4e5ab1d53`, worktree `.remotemcp/w/prj_d2c68ce0aa26bdd659083cb0/tsk_bf304825fea617d4e5ab1d53`. Base do API trả về và ref Git đọc tại máy cùng trỏ tới `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912`. |
| ICC live (lượt tiền nhiệm) | `tsk_8b4e3f8327f55faded5adb2b`, NON_GIT, CP71, `RECOVERABLE`, owner/session rỗng, `cleanup_pending=false`. DL01 D1 đã có kết quả Author H-T/H-E `FAIL_SCOPED`, đang chờ nghiệm thu độc lập. D2–D4 vẫn khóa. Evidence TRIA dùng ICC CP41 đã đóng băng. |
| Route (release pin từ biên bản tiền nhiệm) | Machine-1 `dev_dd73ebfa742f468f2d212bade88c175b`, ONLINE, heartbeat fresh, binding generation 1. Gateway `9ea34dab5def570a635fa34e498ec61b38b11153`, Node `07b852b9b7609665eba1facd2a4171aa83f061e7`. |

Ba tệp dưới đây được đối chiếu tới EOF trong biên bản tiền nhiệm. Lần này metadata CP131 vẫn trả về đúng ba pin; draft FCP02 được đọc lại tới EOF bằng Native Core, hash khớp.

| Tệp | SHA-256 |
|---|---|
| `TRIA_FCP01_DISTINCT_SCIENTIFIC_RESULT_ACCEPTANCE_V01.json` | `85c0adec7c100ac4a0cb5f1c7b5266870e23b50766bce744747b69f1291682dd` |
| `TRIA_FCP01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `e87f7266a8d797f0ccea7e4f8d3e0d4970f2b1c89a8f9a682e9f0a1ad34a0707` |
| `TRIA_FCP02_PROSPECTIVE_AUTONOMOUS_FUNCTIONAL_PRESERVATION_QUESTION_AND_MINIMAL_DESIGN_V01_VI.md` | `7da38a8cddbfeb865dceb2bf853537d90199a40b714e229e65f80a416f4b0cc9` |

CCC-A001 đóng `FAIL_SCOPED` về strict sequential accumulation. FBS-A001 đóng `PASS_SCOPED` về tính đủ có điều kiện của can thiệp vào cụm computation/readout. FCP01 đóng `CLOSED_SCIENTIFIC_PASS_SCOPED`. K01 xác lập tồn tại điểm cuối cục bộ trong caps hồi cứu. K02 xác lập cả hai thủ tục LP N/O tìm được ít nhất một điểm cuối đạt chuẩn ở mỗi anchor hồi cứu. K03 ghi nhận ảnh hưởng của scale và chế độ thông tin trong tập hữu hạn, với direct K1 chưa cần cho thành công của thủ tục N đã thử. Khả năng chọn cập nhật tiến cứu vẫn `NOT_ESTABLISHED`.

## 2. Câu hỏi và phép thử

Trên B306 nguyên bản, controller dùng thông tin có thể có ngay sau W500 và trước lượt học K2 đầu tiên để chọn một cập nhật cục bộ khác 0. Dự đoán chính yêu cầu cập nhật do chính quy tắc chọn đạt đồng thời G01–G03 tại **cả S227/W500 và S349/W500**, tại cả ba ngưỡng. Phép thử phát lại mốc cắt thông tin trên hai quỹ đạo đã biết K1 đủ năng lực. S113 là ca formation failure và nằm ngoài mẫu định trước. Kết quả chỉ áp dụng cho controller bên ngoài dùng B306 và hai anchor này. K2 minimum-margin progress có thể xảy ra khi nhiều hàng K2 vẫn sai. Full K2 acquisition, held-out generalization, retention qua nhiều update và năng lực tự học nội tại của B306 nằm ngoài estimand.

### Anchor, roster và mốc cắt

- Nguồn cố định là ICC CP41, thư mục `diagnostics/CCC_A001_V02`. Manifest SHA-256 `d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc`, commitment `75bda5625f6cd2ce99005ae3e085cf32e0753001775ddc30bc39ab6a8a45b609`. Kernel `lc01/model.py` SHA-256 `78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5`.
- Cắt đúng 2.448 byte tại offset 1.224.000 của `<seed>/S/states.bin`. FP64 little-endian theo thứ tự R, M, b, V, d. Theo biên bản tiền nhiệm, cả hai SHA-256 slice khớp `after` trong record step 500 của trajectory gốc, group 0. Source CCC runner đọc lại xác nhận thứ tự W0 rồi W1–W1000, group 0 đến và gồm step 500. Hai nửa panel W500 trong `<seed>/S/atomic_train.bin` dài 8.192 byte mỗi nửa, tại offsets 8.192.000 và 8.200.192, thứ tự `[z0,z1,ui,uj]`.
- Roster giữ nguyên byte và thứ tự. K1 dùng `train/k0-{x,y}.bin` (`q0/q1`, hàng gốc 0–255). K2 dùng `train/k1-{x,y}.bin` (`q2/q3`, hàng 256–511). Mỗi X là FP64 little-endian 256×16 gồm payload, operator và hai vai trò. Mỗi y là 256 byte uint8. X/y khớp digest trong cả commitment và manifest. Custodian đối chiếu độ dài, domain, one-hot, vai trò khác nhau, 128 hàng/operator, khóa hàng duy nhất và label consistency theo hợp đồng gốc. Dữ liệu mang tên `train/` là roster đã đóng băng để đánh giá các điểm cuối.
- Điều kiện áp dụng cho cả hai anchor là K1 toàn hàng TRUE ở cả ba gamma và K2 còn ít nhất một hàng FALSE ở từng gamma, dùng panel W500, predicate tại §4. Mất điều kiện hoặc sai pin dẫn tới HOLD, không thay anchor. Kiểm tra số học ở lượt tiền nhiệm trên panel đã lưu cho K1 min +6.302641546102012 và +5.911796913457373, cả hai 256/256 đạt guard cao. K2 min tương ứng −10.600662699202868 và −10.012188859903710. Không gọi model để xác minh các số này.

| Seed | W500 snapshot SHA-256 | W500 K1 panel SHA-256 | W500 K2 panel SHA-256 |
|---|---|---|---|
| 227 | `33d0ed2efd7d26b44393bf329180347660480e1ba2fc771b1343170a90dd9181` | `397311f385c22915c9aec23dade8fbc9fb089f88e9ed77bee50e192fcebfe248` | `8c65526fb3ce042ee70bee1e5147cb6a8fe9bee613ebf896698bf81712d92778` |
| 349 | `66ee21ccdf3fc52f1f332248056e3299e3f8f82a88ae9defa83682d38efd8c42` | `d4ea4af207b23d854fafa231b4c86fcfcb94d8d6be61fed1d4e8434e503cc216` | `5663478eb41989c124bd9333485fa82143685b6e2a70cee79906e0b6922bd5ba` |

| Roster | X SHA-256 | y SHA-256 |
|---|---|---|
| K1 | `4c861f89beba1d41ed01768235ccf2b4c682bdc8e7614529b69872637fddb506` | `15b142298fbf3138a30997172cb48690cfe32be7f227ec79289883bca81d0fe2` |
| K2 | `53bd879bda139fc5f900bfa82102a53b0bfe8b779e510478a00d341da7c5dc65` | `fc7e9cc6f7c779301f3b148d06dc343753156dccf128beb8f7d8c660ba21eeee` |

### Hợp đồng thông tin

Selector chỉ nhận byte snapshot W500, ordered K2 X/y và danh tính hàng K2, kernel đã pin và các hằng số của quy tắc. Nhãn seed và thông tin eligibility K1 nằm trong hồ sơ của custodian. Tính logits và Jacobian K2 từ W500 trong ngân sách, dùng đúng giá trị K2 vừa tính cho cả LP, ranking và G02/G03. Gói selector loại trừ archived panels, toàn bộ K1, TEST, composition, bất kỳ dữ liệu W501+, optimizer moments, displacement lịch sử, raw manifest quỹ đạo và kết quả FCP01. W500 mang tri thức đã học trước đó. Tác giả biết kết quả FCP01 khi viết thiết kế này.

Custodian chỉ cấp hai package đã xác minh, theo thứ tự S227 rồi S349 (ID giao vận opaque; mapping seed giữ ngoài selector); không chia sẻ state/cache giữa hai anchor và không nhận seed, K1 hoặc future data qua metadata. Chỉ custodian đọc manifest, commitment và slice đã pin để kiểm tính đủ điều kiện. Toàn bộ `load_frozen`/`role_package` của FCP01 không được gọi: chúng chứa successor, historical caps, witness và baseline archived. Sau khi cả hai selector record đã niêm phong và đóng phần ghi, scorer độc lập mới lấy K1 roster/panel và chấm. Scorer so K2 baseline đã seal với archived K2 W500 theo chuẩn FCP01 `|Δmargin|, |Δroute| ≤ 1e-9` và yêu cầu các membership predicate ba giá trị khớp ở từng hàng. Bất nhất giữ HOLD. Scorer dùng lại raw K2 panel đã seal của từng slot, ghép theo thứ tự K1 rồi K2. K1 baseline dùng panel W500 lưu sẵn; K2 baseline dùng panel hiện thời đã seal (không thay bằng archived panel, chỉ đối chiếu). Chỉ tái dùng `classify`, `predicate`, `conjunction`, `implication` và kiểm cap của scorer FCP01; không dùng `panel_for_slot`, `score_from_panel`, `two_anchors` nguyên trạng vì đòi forward 512 hàng, K1 baseline/J hoặc aggregation cũ. Không tạo Jacobian K1 và không tính diagnostics activation/surrogate đòi K1 baseline cache. Chỉ scorer nhận kết quả chấm và không có đường quay lại chọn ứng viên. Phạm vi bảo đảm là trusted procedural separation như FCP01 practical assurance.

## 3. Quy tắc tạo hướng và chọn độ lớn

**Caps tiến cứu.** Từ một lần tính K2 tại θ₅₀₀, lấy `m_i=(2y_i−1)(z1_i−z0_i)` và Jacobian hàng `J_i=∂m_i/∂θ` theo FCP01 N, ReLU derivative bằng 0 ở preactivation bằng 0. Hướng tham chiếu chỉ dùng để định cỡ cap bằng bước hạ mean binary CE hiện thời. Đặt `w_i=RN(exp(−logaddexp(0,m_i)))`, `p_j=RN(RN(0.01) × RN((Σ_i RN(w_i J_ij))/256))`. `RN` là FP64 nearest ties-to-even. `logaddexp` và `exp` dùng NumPy đã pin. Tổng FP64 theo đúng thứ tự hàng, bắt đầu +0, RN từng phép cộng và phép chia, không FMA hoặc reassociation. Dùng các giá trị `p_j` như số hữu tỉ chính xác để tính `U=max_j |p_j|` và `L=Σ_j |p_j|`. `.01` là hằng số thiết kế chọn trước khi có ứng viên FCP02, dùng cùng bậc độ lớn với CCC nhưng bước này là plain gradient, độc lập Adam. `p=0` hữu hạn tạo hai slot `ZERO_PROPOSAL` và abstain xác định. Input hoặc số học nonfinite, cap dương nhưng không biểu diễn hợp lệ trong LP, hoặc sai integrity dẫn tới HOLD. Không dùng cap riêng theo seed hoặc hiệu chỉnh từ archived outcomes.

**Hướng.** Dùng đúng hai pha LP N trong FCP01 prereg V02 §5 và serialisation §6 với K2 baseline/J hiện thời, caps L1/L∞ vừa tính và `k1=None`. Primary max-min margin tuyến tính với bảo toàn membership K2 nominal mạnh nhất theo hàng, secondary tối thiểu L1 với floor `RN(t_first−1e-8)`. Dùng archived source `TRIA_FCP01_CORE_V01.py` cho các ma trận, solver, kiểm chứng certificate, chuẩn hóa và serialize; tách phần Jacobian từ `base_jacobian`: gọi `_forward("B",theta,X_K2)` đúng một lần (256 hàng); kiểm snapshot không đổi; dùng cache `(x,left,right,p,f,_,pre,h)` và cùng công thức hàng J/ordering `R,M,b,V,d`; dùng `margin(observed,y)` từ chính `column_stack((z,u))` làm baseline. Không truyền `original`, không tạo synthetic archived panel, không gọi thêm `loss_gradient`/forward. Đối chiếu archive chỉ do scorer thực hiện sau seal. Giữ ReLU derivative `(pre>0)` và phép đạo hàm router softmax như source đã pin. Không dùng `caps(a,b)` FCP01. Khi implementation được cấp quyền, dùng đúng method `highs-ds`, SciPy 1.17.1/HiGHS 1.12.0, một thread, presolve off, primal/dual tolerance `1e-9`, 10 giây và 10.000 iterations mỗi phase, seed solver 0, với options/build kiểm theo receipt FCP01. Reuse primal/dual tolerance và guard độc lập của V02. Lỗi LP, reference hoặc certificate dẫn tới HOLD. Mỗi anchor dùng tối đa một primary và một secondary.

**Hai slot.** Dùng cùng hướng chuẩn hóa `d=βr` và tạo `α∈{1,1/2}`, theo thứ tự full rồi half. Giữ beta hữu tỉ như V02 và round về phía anchor theo từng toạ độ. Đo chính xác displacement trên byte cuối, yêu cầu cả hai caps và không được đổi anchor. Slot zero hợp lệ là definite non-witness, không gọi forward. Nếu hai slot có cùng byte ứng viên hợp lệ, chỉ tái dùng raw panel khi cùng anchor, roster, kernel, runtime và layout; cả hai slot vẫn có hồ sơ riêng.

**Chọn đúng một slot trước khi chấm K1.** Chạy frozen K2 panel cho mỗi slot nonzero. Eligible khi G02 và G03 đều TRUE ở cả ba gamma. Nếu chỉ một slot eligible thì chọn slot đó. Nếu cả hai eligible, đặt `g_full`, `g_half` là hai giá trị FP64 gain đã lưu theo G02, `Q(x)=Fraction.from_float(float(x))`. Chọn full khi và chỉ khi `Q(g_full) - Q(g_half) > Q(1e-9)` bằng số hữu tỉ chính xác (không RN phép trừ thứ hai); chọn half nếu bằng hoặc nhỏ hơn. Không điều chỉnh epsilon, không dùng margin K1. Thứ tự full rồi half không được ảnh hưởng tie-break. Lưu gain, masks, thứ hạng, lý do loại và digest của cả hai slot trước khi phát hành. K2-only verdict mỗi gamma là conjunction G02/G03; tất cả TRUE = eligible, tất cả FALSE = definite ineligible, còn lại unresolved (UNKNOWN có mặt = numerical; chỉ TRUE/FALSE lẫn nhau = sensitivity). Zero slot là definite ineligible. Nếu cả hai ngoài eligibility một cách xác định hoặc zero thì `ABSTAIN_DEFINITE`. Nếu không có slot eligible và ít nhất một slot có K2 verdict numerical/sensitivity unresolved thì `ABSTAIN_UNRESOLVED`. Khi đã seal, kết quả K1 không thể thay đổi slot đã chọn, caps, hướng hay quy tắc.

**Đối chứng.** Fixed-full và fixed-half dùng cùng hai điểm cuối và cùng raw panels đã cam kết. Một đối chứng có thể đạt G01–G03 trong khi rule thất bại, cho thấy tồn tại endpoint trong hai slot nhưng rule chưa chọn được. Bằng chứng mô tả về lợi ích của chọn scale đòi hỏi rule PASS ở cả hai anchor, chọn hai scale khác nhau, và mỗi scale cố định có ít nhất một definite non-witness trên hai anchor. Khóa kết luận phụ riêng: nếu assay HOLD thì adaptive `HOLD`; nếu primary FAIL thì `NOT_ESTABLISHED`; nếu primary UNRESOLVED thì `UNRESOLVED`. Nếu primary PASS và hai lựa chọn cùng scale, adaptive `NOT_ESTABLISHED`. Nếu primary PASS, hai lựa chọn khác scale, xét hai cross-control (scale không chọn tại từng anchor): cả hai definite non-witness → `SUPPORTED_SCOPED`; ít nhất một robust witness → `NOT_ESTABLISHED`; còn lại → `UNRESOLVED`. Đây chỉ là lợi ích mô tả trên hai anchor cố định, không phải ưu thế thống kê hay năng lực thích ứng tổng quát. Báo cáo trường hợp rule bỏ lỡ witness, kể cả khi abstain. Phép thử giữ nguyên direction giữa các đối chứng nên chưa phân xử lợi ích của LP direction so với hướng gradient. Gradient proposal chỉ định cỡ caps, không thêm arm hoặc oracle.

## 4. Chấm và phán quyết

`gamma={0.04999,0.05,0.05001}` và `epsilon=1e−9` theo binary64 của FCP01. G01 yêu cầu mọi margin K1 ứng viên vượt guard. G02 dùng `RN(min(m2_candidate)−min(m2_base))`, kiểm gain tại gamma. G03 kiểm theo danh tính từng hàng K2 rằng membership ở baseline suy ra membership ở candidate. Predicate với `m` hoặc `gain` dùng số hữu tỉ của giá trị FP64. TRUE khi `x−gamma>epsilon`, FALSE khi `x−gamma<−epsilon`, còn lại UNKNOWN. Với implication `M→C`, TRUE khi `M=FALSE` hoặc `C=TRUE`, FALSE khi `M=TRUE` và `C=FALSE`, còn lại UNKNOWN. Trong mỗi conjunction, FALSE ưu tiên hơn UNKNOWN. Lưu nominal và cả ba verdict có guard, không lấy số hàng đúng thay cho membership.

- Mỗi slot nonzero là robust khi tất cả gamma PASS, definite non-witness khi tất cả FAIL. Nếu có UNKNOWN thì `NUMERICAL_UNRESOLVED`. Nếu chỉ có PASS và FAIL lẫn nhau thì `SENSITIVITY_UNRESOLVED`. Lỗi input, source, custody, LP, cap, release, call ledger hoặc required slot dẫn tới HOLD trước khi xét verdict khoa học.
- Tại mỗi anchor, chỉ slot đã được chọn có thể cho primary PASS. Definite non-witness hoặc `ABSTAIN_DEFINITE` cho primary FAIL tại anchor. Numerical/sensitivity unresolved của slot đã chọn hoặc `ABSTAIN_UNRESOLVED` cho UNRESOLVED. Đối chứng được chấm cả khi selector abstain, trừ slot zero hợp lệ.
- Phân xử giả thuyết chính là conjunction của hai anchor hợp lệ, không tái dùng aggregation `two_anchors` cũ. HOLD nếu bất kỳ anchor/required evidence invalid hoặc thiếu; nếu integrity hoàn chỉnh, FAIL_SCOPED nếu ít nhất một anchor definite FAIL, kể cả anchor kia UNRESOLVED; PASS_SCOPED khi cả hai PASS; các trường hợp còn lại UNRESOLVED. Báo độc lập `evidence_resolution=COMPLETE` nếu tất cả primary anchor verdict definite, `PARTIAL_UNRESOLVED` nếu ít nhất một anchor UNRESOLVED trong assay hợp lệ; `INVALID_OR_INCOMPLETE` nếu HOLD. Một FAIL không biến UNKNOWN thành FAIL tại anchor còn lại. Definite failure của rule không chứng minh bất khả thi của cập nhật khác. Báo riêng từng slot và đối chứng, lý do abstain, completeness của đối chứng, không dừng sớm vì scientific failure.

| Hai anchor (không xét thứ tự) | Primary hypothesis | Evidence resolution |
|---|---|---|
| PASS / PASS | PASS_SCOPED | COMPLETE |
| PASS / FAIL hoặc FAIL / FAIL | FAIL_SCOPED | COMPLETE |
| FAIL / UNRESOLVED | FAIL_SCOPED | PARTIAL_UNRESOLVED |
| PASS / UNRESOLVED hoặc UNRESOLVED / UNRESOLVED | UNRESOLVED | PARTIAL_UNRESOLVED |
| Bất kỳ invalid hoặc thiếu evidence bắt buộc | HOLD | INVALID_OR_INCOMPLETE |

## 5. Ngân sách đề xuất, chưa cấp

| Lượt gọi | Tối đa trên hai anchor |
|---|---:|
| K2 base và analytic Jacobian dùng cùng cache | 2 × 256 = 512 hàng |
| K2 nonzero candidate panels trước seal | 2 × 2 × 256 = 1.024 hàng |
| K1 nonzero candidate panels sau seal | 2 × 2 × 256 = 1.024 hàng |
| Tổng model row visits, tối đa 10 batch | **2.560** |
| LP | **4** gồm 2 primary và 2 secondary tối đa |

Đề xuất một attempt, 0 retry, worker wall ≤120 s gồm 15 s dự phòng terminal, RSS lấy mẫu ≤1 GiB mỗi process, BLAS/solver một thread và artifact tổng ≤96 MiB gồm 8 MiB dự phòng terminal. Chặn gọi mới nếu phần dự phòng sẽ bị xâm phạm. Theo dõi bằng supervisor đã có trong FCP01 và lập reserve trước từng call. Dừng và ghi HOLD nếu số lượt hoặc tài nguyên vượt giới hạn, log/monitor thiếu, hoặc không tạo được terminal đầy đủ. Không có forward K1 baseline mới, optimizer step, cập nhật checkpoint học, TEST, held-out hoặc composition call.

Lưu hai package digest, K2 base/J, proposal, caps, full LP arrays/row map và certificate, hai candidate byte/digest, selection và dấu niêm phong trước scorer, raw K1/K2 panels, membership masks, budget ledger và terminal. Hồ sơ đủ để Reviewer tái dựng lựa chọn và phán quyết bằng số học trên evidence. Reuse FCP01 practical custody/solver/scorer/replay ở phần tương thích. Các đường đọc successor, hard-code historical witness, caps hồi cứu và oracle của FCP01 nằm ngoài thiết kế này. Trần runtime/artifact là lựa chọn thiết kế chưa đo cho FCP02. Bốn ma trận FP64 có tối đa 613 cột × 1.126 dòng mỗi phase, tổng dưới 22 MiB trước phần evidence bổ sung.

## 6. Sổ đọc kế thừa và các phần còn thiếu (từ biên bản V01)

Trong lượt tiền nhiệm, handoff đính kèm đã truy xuất từ chat TRIA và đọc tới `END OF HANDOFF`, SHA-256 `15765717ce5e13355480c887a327b59e488585ed7d683e524f8ec0297cf8239b`. Đã đọc API Ordinary Native Core trước khi gọi status; đối chiếu schema connector, docs/agent 00/01/02/05/06/07 và hai release pin do live attestation trả về. [Playbook ở Gateway release đã đo](https://github.com/minhtri22/remote-mcp/tree/9ea34dab5def570a635fa34e498ec61b38b11153/docs/agent)

Tám register/report sau đã đối chiếu nội dung từng entry và digest từ chuỗi predecessor. Tổng 41 ID phân biệt thuộc chín nhóm khoa học.

| Nhóm và số ID | Register/report đã đọc | SHA-256 |
|---|---|---|
| TRIA-K01–K10 · 10 | `MSSE_R1_R8_SCIENTIFIC_KNOWLEDGE_REGISTER_V01_VI.md` | `6f2ad9e4f0ff8cac38c0b6c4c5449b09499e924c30f5381dd49659c2a3284fe0` |
| S3-K01–K07 · 7 | `TRIA_S3_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `409a50eeae4c538139177496f26b42638d4c57ee3d573ab002c19fffe2ef8aa9` |
| PR03-K01–K06 · 6 | `TRIA_PR03_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `88eefb63eefeaed089b3c9b8aef2bede6ecd48d6b5f799cdf0b2530d8b9c412c` |
| JC01-K01–K03 · 3 | `TRIA_JC01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `4513a0dcfb48b9d6bf6a8e43b5e481618b073d93c7f8edc597ccf366e6247f8c` |
| PPB-K01–K04 · 4 | `TRIA_PPB_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `7696eb5cc8270cca98bb64ffe0f5890dc1bc3378042373bc6c9d39684f303cb8` |
| JCL-K01–K03 · 3 | `TRIA_JCL_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `4f3b8007b70882d72e42728072a4d874ff4a62d5df9612bc27ac80fdb6e1ad78` |
| CCC-A001-K01–K04 · 4, FBS-A001-K01 · 1 | `TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `63e8c34578d7e3bd9f33e9e8c325ac3961699fc4e191b310db54feb6544c96ed` |
| FCP01-K01–K03 · 3 | `TRIA_FCP01_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `e87f7266a8d797f0ccea7e4f8d3e0d4970f2b1c89a8f9a682e9f0a1ad34a0707` |

- **TRIA × ICC.** Đã đối chiếu KM01–KM06, mục CCC V04/KM02 và settlement V05 tại `TRIA_ICC_CCC_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V04_VI.md` (`7d6fc049…5748e`) và `TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V05_VI.md` (`f7b895c0…660ba`), CCC prereg V01, CP91 localization, FBS Owner design/Author adjudication, distinct acceptance CCC/FBS (`f4e5c4b8…b33d`) và `TRIA_P0_P1_SCIENTIFIC_DIRECTION_DECISION_V01_VI.md`. CCC-06 giữ `FAIL_SCOPED` ở B306/S, CCC-07P giữ thất bại trên hai ca K1 đủ điều kiện, CCC-08 giữ `NOT_ESTABLISHED`.
- **FCP01.** Đã đọc prereg V02 và nghiệm thu V02, practical assurance, practical source manifest V03, admission V03, Author result, distinct qualification và scientific acceptances, lineage, CORE/CUSTODY/SCORER. Core source `f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da`, scorer `2b3decb9d2e62d815bd86425e573f4d3b098232cae4775d80027e64f7b12d714`. Đọc trực tiếp các slice W500 và commitment liên quan. Kết quả kiểm manifest/raw rộng của Reviewer FCP01 và CCC/FBS được kế thừa từ biên nhận đã nghiệm thu.
- **ICC.** Đã đối chiếu F0 closeout, F1 distinct disposition, lineage LC01/A562/B306 và CP01, TS01/TR01 và MI01 đã nghiệm thu, model layout từ kernel và trạng thái DL01 D1 tại ICC CP71. F1 dense reference có kết luận âm hữu hạn. LC01 và CP01 chỉ hỗ trợ các năng lực trong lịch, miền và interface đã thử. TR01 hỗn hợp và MI01 có kết quả âm về integrated competence dưới hợp đồng của chúng. Các kết quả ICC sau CP41 phục vụ định hướng, evidence của CCC/FBS/FCP01 vẫn cố định tại CP41. [Lineage ICC LC01/CP01](https://github.com/minhtri22/icc/blob/8dbc531370cb3c7d5795daace0ea0aba4646ef81/lineage.md) · [Lineage ICC tới MI01](https://github.com/minhtri22/icc/blob/269b1ca9a132f6b24b59b946070a96f02c5f89f2/lineage.md)

**Chưa truy xuất được.** Roadmap canonical TRIA độc lập và hồ sơ gốc trước V04 mang tên `TRIA_ICC_INTEGRATED_SCIENTIFIC_KNOWLEDGE_AND_CAPABILITY_MATRIX` / `TRIA_ICC_COMMON_CAPABILITY_CONTRACT_AND_MODEL_CANDIDATE_SELECTION` chưa tìm được bản có định danh nguồn. Đã kiểm kê managed task, các nhánh GitHub đã liệt kê, checkout và vùng tài liệu cục bộ, kết quả tìm trên Drive. Các mục KM/CCC trong V04/V05 đã truy xuất được. Tám register/report ở trên là lineage append-only tại managed task, theo quy ước chính các report ghi nhận. Tại commit TRIA main đã kiểm kê `e714420f0e59a1adfaa4b04ca1cd84f307cb88b1` chỉ thấy bộ precode, không có roadmap hoặc root `lineage.md`.

**Nguồn đã thấy, chưa đọc toàn văn.** Các register MSSE R1–R6/R1–R7, report R5–R8 và integrated synthesis đứng trước register R1–R8. Các tài liệu nền tảng/thử nghiệm TRIA trong §9.1 handoff ngoài những mục nêu trên, gồm PR04, bộ alternative mechanism V01–V03, prereg và acceptance JC01, PPB/JCL prereg và evidence adjudication. Với FCP01, parent design và prereg V01, static/integration handoffs, source còn lại trong manifest V03, qualification terminal settlement của Author và raw replay ledger chưa được rà toàn văn. Với ICC, chưa đọc trọn các foundational dossiers, LC01 learner/custodian/verifier/trusted acquisition, `cc03/reference.py`, `cp01.py` và `ts01.py`, cũng như các phụ lục mới hơn ngoài các lineage/receipt đã nêu. Việc kiểm kê và xác minh hash không thay cho đọc nội dung các tài liệu này.

## 7. Đối chiếu source trực tiếp trong lượt sửa R01–R03

Native Core: đã đối chiếu schema `task_status`, `task_list_dir`, `task_read_file`, theo playbook release đã đọc ở lượt tiền nhiệm. `task_status` mới trả CP131, RECOVERABLE, owner/session null, cleanup_pending=false, Machine-1 ONLINE, route binding generation 1; draft/acceptance/lineage pins giữ nguyên; root listing không có roadmap hoặc hai hồ sơ gốc mang tên trên. Không claim task. Không coi lần này là attestation release mới.

Tất cả file dưới đây được đọc qua Ordinary Native Core tới EOF; SHA-256 là giá trị trả về của API, không phải local rehash các source remote. Kernel và CCC runner hiện đọc được ở ICC trùng pin CP41; không thay frozen evidence bằng ICC live.

| Source | SHA-256 | Kết luận thiết kế |
|---|---|---|
| ICC `lc01/model.py` | `78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5` | Cache B306, 306 FP64, margin/J ordering đúng; không gọi loss_gradient riêng, không Adam. |
| ICC `CCC_A001_RUNNER_V02.py` | `b7344db6ce3edb39b1c36d3532ee67925e34d76f00990bc4610f05553dbeb266` | W0 đầu file, W500 offset 500×2448; panels 512×32 bytes; phase K2 bắt đầu step 501. |
| `TRIA_FCP01_CORE_V01.py` | `f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da` | Tái dùng LP, certificate, rational rounding; tách historical original baseline và caps khỏi Jacobian. |
| `TRIA_FCP01_SCORER_V01.py` | `2b3decb9d2e62d815bd86425e573f4d3b098232cae4775d80027e64f7b12d714` | Giữ classify/G01–G03; không dùng score_from_panel (đòi K1 J), panel_for_slot (512-row forward), two_anchors (aggregation cũ). |
| `TRIA_FCP01_CUSTODY_V01.py` | `b76a8d58704440c987fcf367bd937107399dd74f542b3c7434185540820800fe` | Roster pins đồng nhất; không tái dùng load_frozen hoặc role_package chứa successor/caps/archived baseline. |
| `TRIA_FCP01_ROLE_V03.py` | `66d2393f6cbe444382a56fb83148c302edf9500bc9394bd53fdea4dff93c8205` | Package FCP01 đòi seed, historical caps, archived margins/routes; không tái dùng role entry nguyên trạng. |
| `TRIA_FCP01_CONTROL_V01.py` | `318e123c791eaec08e971c3608ba4ac241a53955e13935ee9f9dee698e250f72` | Có reusable pack/canonical/Store; schedule, limits, role ordering, scoring không áp dụng nguyên trạng. |
| `TRIA_FCP01_PRACTICAL_SOURCE_MANIFEST_V03.json` | `867a51ece15d53378415df4c2722100a2a505ee038ef22bd7d49478636dde3e9` | Các pin CORE/SCORER/CUSTODY/ROLE/CONTROL khớp; manifest cũ không cấp quyền FCP02. |
| `TRIA_FCP02_PROSPECTIVE_AUTONOMOUS_FUNCTIONAL_PRESERVATION_QUESTION_AND_MINIMAL_DESIGN_V01_VI.md` | `7da38a8cddbfeb865dceb2bf853537d90199a40b714e229e65f80a416f4b0cc9` | Nội dung V02 giữ question, cutoff, two fixed anchors, nonzero selection, controls, separate Owner admission. |
| `TRIA_ICC_CCC_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V04_VI.md` | `7d6fc049b6f488b84b415e80b0ff734422b3e44e660a01e88a9daef2d015748e` | Open gap CCC06; no replay necessity claim, no new module mặc định. |
| `TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V05_VI.md` | `f7b895c00d40279267b2d76c2e86292f070dc713fe40c3fac706de37c00660ba` | CCC06 FAIL_SCOPED, CCC08 NOT_ESTABLISHED; no rewrite lineage or default integration. |

**Residual thực chất:** roadmap độc lập và hai hồ sơ TRIA × ICC gốc chưa xác định nguồn. V04/V05 đọc lại đã đủ ràng buộc hiện hành về frozen CP41, B306, tính liên tục tri thức, giới hạn negative results và việc không nâng CCC06/08; draft CP131 trực tiếp cho phép hướng FCP02. Không phát hiện xung đột với phép thử hiện tại trong các nguồn đã đọc. Không thể kết luận rằng tài liệu chưa đọc không chứa ràng buộc khác. Theo phạm vi Owner mới thu hẹp vào source ảnh hưởng trực tiếp, đề nghị ghi missing-source residual cho Reviewer/Owner phân xử; không tự coi đã đọc đủ toàn bộ canonical. Nếu xuất hiện ràng buộc vật chất về cohort, cutoff, budget, verdict hoặc quyền nghiên cứu thì giữ HOLD và sửa trước lock.

**Deferred, không phải PASS:** learner/custodian/verifier/trusted acquisition của ICC, cc03/reference (chỉ cần cho Adam không dùng), cp01/ts01 (composition/history không chạy), full historical reports và full FCP01 practical runner/integration/replay/supervisor sources chưa đọc hết ở lượt này. Không viện dẫn chúng như đã nghiệm thu FCP02. Chỉ cần đọc phần helper thực sự tái dùng khi có quyền implementation; không dùng các entrypoint cũ để chạy FCP02. Các pin snapshot/roster vẫn dựa trên biên bản tiền nhiệm; không rehash raw binary lần này.

## 8. Settlement Author — trình nghiệm thu thiết kế

R01: COMPLETE về nội dung, phân biệt falsification của conjunction với evidence resolution. R02: COMPLETE về nội dung, khóa Q(g_full)-Q(g_half)>Q(epsilon), half khi bằng. R03: COMPLETE về nội dung, local rule success và adaptive advantage là hai kết luận riêng. Không thêm arm, seed, scale, LP hoặc model row visit.

Reviewer chỉ cần đối chiếu exact revision với draft CP131 và kiểm R01–R03, source reuse/cutoff, ledger 2.560/4, residual provenance. Không mở thêm qualification vì chưa có implementation. Trần 120s/96MiB là đề xuất chưa đo; chưa cấp quyền. Nếu cần source bổ sung, giới hạn vào ràng buộc thực chất. Không xem đây là independent acceptance của Author.

**Disposition:** local artifact, chưa CAS, chưa checkpoint, chưa claim/release task. Không thay source, lineage, evidence hoặc trạng thái native. Scientific calls, TRAIN/TEST, optimizer, LP, jobs submitted, retries, new knowledge IDs: 0 trong lượt này. FCP02 `DESIGN_OPEN_NOT_LOCKED`; FCP03 `NOT_ADMITTED`. Nghiệm thu exact revision và Owner admission riêng trước mọi implementation/execution.

**CP131 — FCP01 CLOSED — 41 KNOWLEDGE IDs PRESERVED — FCP02 PREREGISTRATION CANDIDATE V02 FOR REVIEW — CANONICAL HOLD — IMPLEMENTATION AND EXECUTION LOCKED.**

Scientific Knowledge First — Capability Before Efficiency — Infrastructure at Scale.
