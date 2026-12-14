# TRIA × ICC — Nghiệm thu khoa học độc lập CCC-A001 và FBS-A001

**Ngày 2026-12-10 · Independent Scientific Reviewer · V01**

Operation `TRIA_ICC_CCC_A001_FBS_A001_DISTINCT_SCIENTIFIC_ACCEPTANCE`

- **CCC-A001** — `CCC_A001_DISTINCT_SCIENTIFIC_VERDICT_CONFIRMED_SCOPED`. H-ACC-01 `FAIL_SCOPED`. Lịch S đạt 0/3, lịch I đạt 3/3 tại cả ba ngưỡng.
- **FBS-A001** — `FBS_A001_DISTINCT_CAUSAL_ACCEPTANCE_SCOPED`. Cả S227 và S349 xác nhận `CONDITIONAL_C_SUFFICIENCY` tại 0.04999, 0.05 và 0.05001. F01 tái tạo và F10 khôi phục đúng 36/36 hàng mất K₁.
- **Owner settlement** — `OWNER_SCIENTIFIC_KNOWLEDGE_SETTLEMENT_PENDING`. Mười gate nghiệm thu đạt `PASS_SCOPED` với ranh giới dưới đây.

## 1. Quyền và provenance

- TRIA project `prj_d2c68ce0aa26bdd659083cb0`, task `tsk_bf304825fea617d4e5ab1d53`, GIT, base `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912`, parent CP94.
- ICC project `prj_e41d10043c0e87d137ff9dcb`, task `tsk_8b4e3f8327f55faded5adb2b`, NON_GIT, parent CP41. Canonical repository ICC là nguồn tham chiếu riêng với project binding NON_GIT.
- Hai task đều `RECOVERABLE` và vô chủ lúc kiểm tra. Toàn bộ 20 hàng job TRIA và 35 hàng job ICC ban đầu ở trạng thái terminal. Machine-1 `dev_dd73ebfa742f468f2d212bade88c175b` có heartbeat fresh, key fingerprint `b657d5395e393e0957a9ed358bb5a1fe1588fde5d3a44be71295a68d1e73def9`, binding generation 1.
- Đã đọc AGENTS, README và playbook 00/01/02/05/06/07 theo hai source release được API live chứng thực. Các pin Gateway/Node lần lượt là `9ea34dab5def570a635fa34e498ec61b38b11153` và `07b852b9b7609665eba1facd2a4171aa83f061e7`. Hai job đọc hiện vật được admission thực tế chấp nhận qua Ordinary Native Core. [Gateway release source](https://github.com/minhtri22/remote-mcp/tree/9ea34dab5def570a635fa34e498ec61b38b11153) · [Node release source](https://github.com/minhtri22/remote-mcp/tree/07b852b9b7609665eba1facd2a4171aa83f061e7)
- Reviewer đăng ký riêng agent `agt_6f9e1c936df35901fe7cfbde4ea35f70` và session `ses_5e5539eb80c66780fdb3f81c2d17726b`. ICC claim epoch 42 thực thi offline review. TRIA claim riêng phục vụ publish. Quyền review theo handoff Owner; quyền lịch sử được đối chiếu với prereg, ICC admission V02 và FBS design CP93. CP94 và CP41 lưu outcome Author làm đối tượng kiểm chứng.

## 2. Phân xử A01–A10

| Gate | Nghĩa vụ | Verdict | Cơ sở |
|---|---|---|---|
| A01 | Provenance và thẩm quyền | `PASS_SCOPED` | Hai checkpoint live và binding generation 1 khớp. Quyền lịch sử được đối chiếu với prereg, admission V02, design CP93 và dispatch thực tế. Agent/session Reviewer đăng ký mới. |
| A02 | Toàn vẹn CCC | `PASS_SCOPED` | 154/154 members. Khớp admission, commitment, entropy/roster, acquisition/prediction closures, 12 seals theo trajectory, outcome và terminal. Custody Native event 6444. Assay khoa học do Owner thực thi local. |
| A03 | Phán quyết CCC | `PASS_SCOPED` | Tái chấm toàn bộ trajectory TRAIN, TEST đã lưu ở ba mốc và các panel composition đã niêm phong. S 0/3, I 3/3 tại ba ngưỡng. Giả thuyết H-ACC-01 FAIL_SCOPED. |
| A04 | Định vị mất K₁ | `PASS_SCOPED` | Xác nhận W508→W509 và W509→W510, đúng danh tính 32 + 4 hàng, tất cả toán hạng (1,0). Dấu routing giữ đúng trong cửa sổ K₁, route liên tục có drift. CP91 để cơ chế nhân quả ở UNRESOLVED. |
| A05 | Evaluator thực hiện đúng thiết kế | `PASS_SCOPED` | Exact source, AST và kernel B306. R/C cắt đúng 128/2.320 byte, reuse đường chéo, loop đúng bốn hybrid gọi forward, dùng TRAIN đã khóa, zero optimizer/TRAIN/TEST/composition, pin runtime và input trước forward. |
| A06 | Toàn vẹn FBS và native terminal | `PASS_SCOPED` | 12/12 members và bốn binary 16.384 byte. Terminal event 6456, exit 0, hai stream EOF. Bốn intent receipt khớp hybrid SHA tự ghép, 2.048/2.048 hàng, 0 updates, một dispatch. |
| A07 | Chấm độc lập từ raw panels | `PASS_SCOPED` | 4.096 corner-row observations từ sealed FP64 và TRAIN X/y gốc. K₁/K₂ và từng operator, correctness, ties, routing, ba ngưỡng và tập witness được tái tính. |
| A08 | Causal discrimination | `PASS_SCOPED` | Cả hai seed đều F00 PASS, F10 PASS, F01 FAIL, F11 FAIL tại cả ba ngưỡng. CONDITIONAL_C_SUFFICIENCY trong phạm vi hai frozen transitions. |
| A09 | Hiệu ứng factorial | `PASS_SCOPED` | 1.024 hàng đối chiếu ledger sau khi chấm raw. 0 sai lệch identity. Sai khác số học lớn nhất 2,22×10⁻¹⁶, residual lớn nhất 8,88×10⁻¹⁶. Tính đủ hai hiệu ứng có điều kiện còn lại. |
| A10 | Ranh giới tri thức | `PASS_SCOPED` | Chấp nhận kết luận cục bộ của can thiệp và giới hạn K₂. Các cơ chế từng block, gradient, Adam, freezing và ngoại suy giữ UNRESOLVED. Định đoạt lineage chờ Owner. |

## 3. Toàn vẹn source, custody và native terminal

Reviewer đọc đủ byte và tái băm 154/154 CCC members (133.833.734 byte) và 12/12 FBS members (556.964 byte). Không thiếu member. Hai terminal và chính các manifest được kiểm riêng. Khớp toàn bộ 14 source pins của ICC admission, admission và FBS evaluator. Năm tài liệu TRIA được đối chiếu bằng task-scoped exact readback EOF và SHA-256 tính từ byte trên disk.

| Tài liệu TRIA | SHA-256 |
|---|---|
| `TRIA_ICC_CCC_A001_COMPACT_PREREG_V01_VI.md` | `07cf1fe30401fa771404460d1581432f9792096d0c5759aeb40817b24c2aa015` |
| `TRIA_ICC_CCC_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V04_VI.md` | `7d6fc049b6f488b84b415e80b0ff734422b3e44e660a01e88a9daef2d015748e` |
| `TRIA_ICC_CCC_A001_EARLY_FORGETTING_TRANSITION_LOCALIZATION_V01_VI.md` | `13da6e16f6106f032dc0c7de8ec6f5dbf93d6780f51a3c1db4f242b5c14cd278` |
| `TRIA_ICC_CCC_FBS_A001_OWNER_APPROVED_DESIGN_AND_SOURCE_BINDING_V01_VI.md` | `a6cb7be56ac4b13da4f582bd44f2f035cf3706a8264ae3954d3a88b25d02d84e` |
| `TRIA_ICC_CCC_FBS_A001_AUTHOR_CAUSAL_ADJUDICATION_V01_VI.md` | `d9e165aa4c58e274e4a388016a60a3b55a31e87523d06f81a7b4ad3a751ded3a` |

| Hiện vật ICC | SHA-256 |
|---|---|
| ICC admission V02 | `7c0b379bd22cd98b24d17a1ff688872b907d63b47142f26b339f1a0f596c2f47` |
| ICC runner V02 | `b7344db6ce3edb39b1c36d3532ee67925e34d76f00990bc4610f05553dbeb266` |
| ICC lc01/model.py | `78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5` |
| ICC AGENTS.md | `1905c9c6d5a6d41884d6c584ebea1c50a42e62712421becb7e6c1660e302595d` |
| FBS evaluator | `7865dac268af62d5c63e4fa9f0a6d8601903d4445a4a656de481d306108d9b76` |
| CCC commitment | `75bda5625f6cd2ce99005ae3e085cf32e0753001775ddc30bc39ab6a8a45b609` |
| CCC attempt | `6c747ddc2c901b6d2381ee5be5aba7c5f98407d1c07828fdc33eadf6d737b7cc` |
| CCC acquisition closure | `2dfc2ddf04068710cfa1bd5a4d29afa6436f5db8c6ce24dc39e85ffc5d373421` |
| CCC prediction closure | `e22836c34d3418fefdf26d941fe09190b2f157b1de80736701ada429f954b274` |
| CCC manifest | `d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc` |
| CCC outcome | `8a3df1ffe3b7c280aea17b1c178b5ffc77826e51df7bc046bccba85695da6cde` |
| CCC terminal | `ee18fa21fd90b2f1a8ed6348e87630975751b76da65adedfd5084a94844e7e93` |
| FBS attempt | `c510c94d374eaf7085578d3b658d59beb7021dc7d30c375a8c5d5226b9ff27be` |
| FBS manifest | `495e873f38be484790aa2c486734d89be0cedfbb8d04a0da0a170ca540481279` |
| FBS outcome | `c2633afe2fc8cd5c7fa1c6088bf0a8393513e71b3c8a101d360934b1681ed05c` |
| FBS terminal | `9989d50e31dd78fefd2487f20000de7663a036511c7d78461f9afef2d6e996b3` |
| FBS 227_rows.json | `184547ceac325dd4e058c9c6d24b045ca44e519e46f8e3c75f29091761455ab8` |
| FBS 349_rows.json | `071158024bcb99936999913dbbf41bbcd9948eee136f6c2af9f875ad76b45010` |

CCC V02 có một commitment khớp entropy đã lưu, mapping rejection sampling trên 50.365 cặp đủ điều kiện, split/truth tables, roster 768 hàng và TRAIN/TEST release. Sáu acquisition seal và sáu prediction seal liên kết qua hai closure. Tái kiểm 6.000 update records, 6.006 snapshot, trước/sau SHA, lịch nhóm, TRAIN X/y, norm, Adam moments lưu ở các mốc và W0 trùng byte trong từng cặp seed. Source giữ global ordinal và moments qua W500. Custody sửa trước draw V02 có native terminal 6444 exit 0. Assay CCC có provenance Owner-local PowerShell exit 0 theo CP41 và hồ sơ settlement, với app-level terminal `COMPLETE_PENDING_NATIVE_TERMINAL`. Phạm vi bảo đảm là trusted procedural custody và sealed artifact closure.

FBS dispatch `TRIA_ICC_CCC_FBS_A001_FROZEN_EVAL_V01`, proxy `rjob_427f46aef9e7ffa22c904dfc0b3cdf6f`, node job `job_0498f4bd68d92fba6667a424f960fa86`, argv SHA-256 `77b0a2da00549693675273883f8c5a80c25b29bbe25330318f5d0cb9d8c5e43d`. Native event 6456, `SUCCEEDED`, exit 0, stdout 224 byte EOF và stderr 0 byte EOF. Stdout khớp outcome/manifest, các digest đó cũng được terminal niêm phong. Attempt marker và bốn intent receipts khớp từng hybrid state, seed, mốc và 512 hàng. 2.048/2.048 hàng đã tiêu thụ, zero optimizer updates, zero TRAIN calls, zero recomputed diagonals, zero retry. Evaluator ghi 0,375 giây.

Evaluator kiểm exact source, dữ liệu, runtime và layout trước lời gọi forward. Kernel LC01 giữ nguyên model B306, thứ tự R/M/b/V/d và snapshot little-endian FP64 2.448 byte. R 16 tham số ở 128 byte đầu. M/b/V/d 290 tham số ở 2.320 byte tiếp theo. F10 ghép R+ với C−. F01 ghép R− với C+. Các intent SHA được Reviewer tự ghép từ snapshots và đối chiếu. Vòng lặp hai seed × hai hybrid bao quanh một call site `model.forward("B", theta, X)`, row cap 2.048 và terminal checks. TRAIN roster 512 hàng cố định là input duy nhất cho forward.

Runtime receipt khớp admission V02. Python 3.12.10 `4d6f5f81a4bca11191c4c7c6b43632694d0a4ce74e068619d8fdc161d469859a`, NumPy 2.4.4 extension `f4523c2dfe641a904605029ce4a5046388bd61b18afc0594d34018b5e6d848f8`, FP64, BLAS 1 thread. OpenBLAS `63c857e738469261263c764a36be9436ebdeaa272e340a828f42047a97131080` và MSVCP `a4c2229bdc2a2a630acdc095b4d86008e5c3e3bc7773174354f3da4f5beb9cde`. Danh tính runtime lịch sử được xác minh qua source, admission và receipt.

## 4. CCC-A001 — H-ACC-01 FAIL_SCOPED

Từ 3.075.072 TRAIN rows, 4.608 TEST rows và 150.528 hàng composition được niêm phong, Reviewer tái tính acquisition, retention W500–W1000, late W984–W1000, endpoint, TEST generalization, composition H/S, eligibility và novelty. Tất cả 16 update norms W985–W1000 dương trong từng trajectory. Các verdict và mốc chuyển tiếp dưới đây bất biến tại cả ba margin thresholds. TEST chỉ có W0/W500/W1000.

| Lịch / seed | K₁ W500 min / đúng trên 256 | K₁ retention (đạt γ) | K₂ phase 2 đầu tiên | Joint late / W1000 | TEST W1000 đúng | Composition W500 / W1000 | Verdict |
|---|---:|---:|---:|---|---:|---|---|
| S113 | -0.885837 / 240 | — (0/501) | — | Không / Không | 200/256 | Trượt / Trượt | `FAIL_SCOPED` |
| I113 | +5.975806 / 256 | Có (501/501) | 500 | Có / Có | 256/256 | Đạt / Đạt | `PASS_SCOPED` |
| S227 | +6.302642 / 256 | Không (9/501) | 526 | Không / Không | 222/256 | Đạt / Trượt | `FAIL_SCOPED` |
| I227 | +6.064038 / 256 | Có (501/501) | 500 | Có / Có | 256/256 | Đạt / Đạt | `PASS_SCOPED` |
| S349 | +5.911797 / 256 | Không (10/501) | 544 | Không / Không | 196/256 | Đạt / Trượt | `FAIL_SCOPED` |
| I349 | +5.757389 / 256 | Có (501/501) | 500 | Có / Có | 256/256 | Đạt / Đạt | `PASS_SCOPED` |

- **S113** là formation failure. K₁ chưa từng đạt joint margin, W500 đúng 240/256. Continuous retention của năng lực K₁ đã hình thành là không áp dụng.
- **S227 và S349** đã đạt K₁ ở W500. K₁ đạt 9/501 và 10/501 trạng thái phase 2, sau đó mất trước khi K₂ đạt ở W526/W544. Cả hai đạt K₂ muộn và kết thúc 256/256 K₂, còn K₁ kết thúc 192/256 và 140/256. Cả ba S có 0/1.001 trạng thái đạt K₁ và K₂ đồng thời. Mọi S đạt điều kiện novelty riêng của nhóm tại W0 và W500.
- **I113, I227, I349** đạt joint lần đầu W107, W107, W102, rồi đạt liên tục 894, 894 và 899 trạng thái đến W1000. Mỗi I kết thúc TRAIN 512/512, TEST 256/256, route 64/64, contrasts 1.152/1.152 và H/S composition 21.504/21.504. W500 K₂ của mỗi I đã sign-exact do interleaving. Điều kiện novelty theo stage của S không áp dụng cho I.
- **Composition** của S227/S349 có K₁ baseline W500 đúng 1.792/1.792 cho từng giao diện H và S. W1000 depth 3 K₁ giữ H 420/1.024 và 164/1.024, S 444/1.024 và 188/1.024. K₂-only W1000 đúng 1.792/1.792 ở từng giao diện, còn mixed depth 3 ở S là 3.983/6.144 và 2.574/6.144. Coverage dependency witnesses đạt ở các stratum cần có. Sai số atomic có thể truyền vào composition. Suy luận về retention composition chỉ có hai anchor.

## 5. Định vị first-loss và FBS-A001

Cửa sổ S bắt đầu từ W500. Trước W509 của S227 và W510 của S349, K₁ có margin tối thiểu lần lượt +0.424123846 và +0.648290055. Hai tick mất margin đầu cũng là hai tick đầu có hàng sai dấu K₁. Sau tick, K₁ route ngưỡng 0.5 vẫn đúng. Drift route lớn nhất trên witness là 0.008285077 và 0.009042690. CP91 đã giữ phân xử cơ chế ở mức quan sát, với routing rời rạc được loại trừ như lời giải thích trực tiếp cho các mẫu này.

Bộ đọc độc lập chấm từng record $(z_0,z_1,u_i,u_j)$ từ 8 panel × 512 hàng, với 2.048 sealed diagonal rows và 2.048 sealed hybrid rows. Reviewer giải mã TRAIN X/y và kiểm exact identity trước đối chiếu ledger Author. Mỗi raw panel là 16.384 byte. Margin được tính bằng $(2y-1)(z_1-z_0)$, đúng khi $m>0$, tie tại $m=0$, đủ năng lực khi toàn nhóm đạt $m≥γ$. Tất cả 4.096 hàng không có logit tie hoặc route tie. Mỗi corner đúng route 512/512. Tái dựng riêng xác suất route từ slice R cho sai khác tối đa 2,22×10⁻¹⁶. Cặp corner chung R khớp giá trị route chính xác.

| Seed | Corner | K₁ min | K₁ đúng | K₁ đạt 3 γ | K₂ min | K₂ đúng | K₂ đạt 3 γ | Route đúng |
|---|---|---:|---:|---|---:|---:|---|---:|
| 227 | F00 | +0.424123846 | 256 | 256/256/256 | -3.420004524 | 200 | 200/200/200 | 512/512 |
| 227 | F10 | +0.400379051 | 256 | 256/256/256 | -3.447573516 | 200 | 200/200/200 | 512/512 |
| 227 | F01 | -0.700169019 | 224 | 224/224/224 | -3.145653223 | 196 | 194/194/194 | 512/512 |
| 227 | F11 | -0.718944887 | 224 | 224/224/224 | -3.145653223 | 196 | 192/192/192 | 512/512 |
| 349 | F00 | +0.648290055 | 256 | 256/256/256 | -5.701773539 | 176 | 176/176/176 | 512/512 |
| 349 | F10 | +0.613277003 | 256 | 256/256/256 | -5.782265591 | 176 | 176/176/176 | 512/512 |
| 349 | F01 | -0.085090477 | 252 | 252/252/252 | -4.685167403 | 182 | 180/180/180 | 512/512 |
| 349 | F11 | -0.112652409 | 252 | 252/252/252 | -4.748010181 | 184 | 183/183/183 | 512/512 |

Từng operator có 128 hàng. Mỗi ô ghi min margin · số đúng · số đạt ngưỡng 0.04999/0.05/0.05001. Tất cả operator panels có route đúng 128/128 và ties bằng 0.

| Seed | Corner | q0 | q1 | q2 | q3 |
|---|---|---|---|---|---|
| 227 | F00 | +0.424124 · 128 · 128/128/128 | +3.591318 · 128 · 128/128/128 | -3.420005 · 72 · 72/72/72 | +0.581111 · 128 · 128/128/128 |
| 227 | F10 | +0.400379 · 128 · 128/128/128 | +3.544669 · 128 · 128/128/128 | -3.447574 · 72 · 72/72/72 | +0.547590 · 128 · 128/128/128 |
| 227 | F01 | -0.700169 · 96 · 96/96/96 | +2.784338 · 128 · 128/128/128 | -3.145653 · 72 · 72/72/72 | -0.032995 · 124 · 122/122/122 |
| 227 | F11 | -0.718945 · 96 · 96/96/96 | +2.744250 · 128 · 128/128/128 | -3.145653 · 72 · 72/72/72 | -0.066300 · 124 · 120/120/120 |
| 349 | F00 | +1.548501 · 128 · 128/128/128 | +0.648290 · 128 · 128/128/128 | -5.701774 · 72 · 72/72/72 | -0.678305 · 104 · 104/104/104 |
| 349 | F10 | +1.484185 · 128 · 128/128/128 | +0.613277 · 128 · 128/128/128 | -5.782266 · 72 · 72/72/72 | -0.711049 · 104 · 104/104/104 |
| 349 | F01 | +0.916033 · 128 · 128/128/128 | -0.085090 · 124 · 124/124/124 | -4.685167 · 78 · 76/76/76 | -0.879050 · 104 · 104/104/104 |
| 349 | F11 | +0.859188 · 128 · 128/128/128 | -0.112652 · 124 · 124/124/124 | -4.748010 · 80 · 79/79/79 | -0.953280 · 104 · 104/104/104 |

| Seed | Corner | SHA-256 panel |
|---|---|---|
| 227 | F00 | `016db562a6c8244494b7fb4d9ddd4ae1a9020c617ff4c1094f8e0b3eb3c8f825` |
| 227 | F10 | `e78ee2c184f23cc768b239872e45729f68dbbfd6d1a530f85c4b3b03bb689d34` |
| 227 | F01 | `b170f7356cccd2c4a8762103a694e0798d6920d050eef5c5d00e90eff1b180ac` |
| 227 | F11 | `298a27f161caa5e0ad113606867f7ab2484536536ac75740bdfb8f5f55627b86` |
| 349 | F00 | `02e918e6abbc1b68aa0e49b61b7f8d4415d219068c0a52a49cbe961c645aa2cc` |
| 349 | F10 | `94605fca291ab637f373c271546960e9e6de45656de417f82f13c79948a9dbf5` |
| 349 | F01 | `1e8e15fbbfa8cde6ffa507c824cf3a6e9214e5531dd30410e74595830c5e8bb3` |
| 349 | F11 | `55b5668e97d517914db5f8c48a3724a0da27ac8dc68defa5fb341bc905d822a8` |

### Danh tính witness

- **S227** W508 → W509, q0, 32/128 hàng operator. Chỉ số TRAIN gốc, bắt đầu từ 0 8, 9, 12, 13, 24, 26, 28, 30, 36, 37, 44, 45, 52, 54, 60, 62, 66, 67, 70, 71, 82, 83, 90, 91, 97, 99, 101, 103, 113, 115, 121, 123.
- **S349** W509 → W510, q1, 4/128 hàng operator. Chỉ số TRAIN gốc, bắt đầu từ 0 136, 164, 210, 241.

Mọi witness có toán hạng (1,0). F01 tái tạo đúng tập gốc, 36/36 và 0 hàng sai K₁ ngoài tập. F10 khôi phục 36/36 và đạt K₁ 256/256 ở mỗi seed. Ở cả ba ngưỡng, mẫu F00/F10/F01/F11 là Đạt/Đạt/Trượt/Trượt cho từng seed. Vì vậy đổi C trong khi giữ R cũ đủ gây local forgetting, và khôi phục C cũ với R mới đủ phục hồi năng lực K₁. Riêng đổi R khi giữ C cũ vẫn làm giảm margin trên witness, với margin toàn nhóm còn trên ngưỡng.

### Factorial effects

Tính theo từng hàng từ bốn margin cùng danh tính. $Δ_R=m_{10}-m_{00}$, $Δ_C=m_{01}-m_{00}$, $Δ_{RC}=m_{11}-m_{10}-m_{01}+m_{00}$, total $=m_{11}-m_{00}$. Hai hiệu ứng còn lại là $m_{11}-m_{01}$ và $m_{11}-m_{10}$. Bảng sau dùng đúng first-loss witness subset.

| Seed | Effect | Min | Max | Mean | Dấu |
|---|---|---:|---:|---:|---|
| 227 | `delta_R` | -0.024121634 | -0.019073031 | -0.021591263 | − 32/32 |
| 227 | `delta_C` | -1.182915809 | -1.105042995 | -1.142488826 | − 32/32 |
| 227 | `delta_RC` | +0.002379216 | +0.005762045 | +0.004222738 | + 32/32 |
| 227 | `total` | -1.199694619 | -1.123090526 | -1.159857351 | − 32/32 |
| 227 | `R_given_Cplus` | -0.019395224 | -0.015351341 | -0.017368525 | − 32/32 |
| 227 | `C_given_Rplus` | -1.180513592 | -1.099345731 | -1.138266088 | − 32/32 |
| 349 | `delta_R` | -0.036049465 | -0.031763307 | -0.033883058 | − 4/4 |
| 349 | `delta_C` | -0.735128821 | -0.730160931 | -0.732230975 | − 4/4 |
| 349 | `delta_RC` | +0.007400645 | +0.007471813 | +0.007444254 | + 4/4 |
| 349 | `total` | -0.763706473 | -0.754616281 | -0.758669779 | − 4/4 |
| 349 | `R_given_Cplus` | -0.028577652 | -0.024362663 | -0.026438804 | − 4/4 |
| 349 | `C_given_Rplus` | -0.727657007 | -0.722707491 | -0.724786721 | − 4/4 |

Đối chiếu đủ 1.024/1.024 ledger rows. Sai lệch identity bằng 0. Sai khác số học lớn nhất 2,22×10⁻¹⁶. Residual của phép khôi phục total lớn nhất 8,881784197001252×10⁻¹⁶ ở cả hai seed. Hiệu ứng tương tác dương trên mọi witness và bù một phần mức giảm. Phán quyết nhân quả lấy từ trạng thái pass/fail của các frozen corners trên cùng hàng theo thiết kế can thiệp. Phép phân rã theo hàng kiểm tra tính nhất quán số học.

K₂ trượt joint competence ở mọi corner và cả ba ngưỡng. So với F11, F10 ở S227 có +4 hàng đúng và +8 đạt γ với minimum margin thấp hơn. Ở S349, F10 có −8 hàng đúng và −7 đạt γ cùng minimum margin thấp hơn. Việc giữ C cũ chỉ cho thấy cứu được K₁ cục bộ trong thử nghiệm này.

## 6. Ranh giới tri thức

| Claim | Phân xử |
|---|---|
| Đổi compute/readout đủ gây local forgetting | Chấp nhận với C+ khi R−, trên hai transition và TRAIN roster đã khóa. |
| Đổi routing khi C− | Không đủ gây mất K₁ trong hai transition, dù margin giảm ở từng witness. |
| Khôi phục C− khi R+ | Đủ phục hồi local K₁, đủ cả ba ngưỡng, 36/36 witness. |
| K₂ tradeoff | Tồn tại ở hai transition. Mọi corner trượt joint K₂. |
| Từng block M, b, V, d | UNRESOLVED, can thiệp theo khối kết hợp. |
| Cơ chế gradient | UNRESOLVED. |
| Cơ chế lịch sử Adam | UNRESOLVED. |
| Hiệu quả freezing trong training | UNRESOLVED. |
| Ngoại suy cơ chế | UNRESOLVED ngoài các trạng thái, seed, roster và kiến trúc B306 đã thử. FBS chỉ có TRAIN. |
| Autonomous continual accumulation | Chưa được chứng minh. Interleaving có tiếp xúc K₁ xen kẽ, còn strict S trượt trong phạm vi thử. |

H-ACC-01 bị bác bỏ trong đúng thiết kế B306, một assignment, ba seed, hai schedule và ngân sách đã khóa. Giới hạn giữ nguyên cho các lịch sequential khác, held-out retention liên tục, arbitrary depth, kiến trúc khác và population inference. Bảo toàn 33 knowledge IDs lịch sử, các kết quả MSSE/S3/PR03/JC01/PPB/JCL và các closeout ICC F2/LC01, F3/CP01, F4/TS01. ICC Transfer nằm ngoài scope. Không có thay đổi lineage hay admission mới.

## 7. Ledger Reviewer và công bố

| Native Core offline job | Proxy / node | Source SHA-256 / argv SHA-256 | Terminal / logs EOF | Verifier wall / CPU |
|---|---|---|---|---|
| Rehash, chấm panel và factorial | `rjob_61ef28e86b8fd2db5906c8eeffec7df8` / `job_ccd1320c141914bac5058641e03a1aed` | `81b25c05967f1728c5cf50caaeacccdf52c247624c561355dbe091a1a3b70c5b` / `b6338345b3ac1c798ffda033d92697586f539f6ed770d7eedda6536ae646d278` | 6460 exit 0, stdout 19.258 byte, stderr 0 | 4.813 s / 3.219 s |
| Custody và mốc trajectory | `rjob_b61a94eb72f17289b111962b30798bb7` / `job_815ec0664d01c8aacde9c8c552222424` | `efcb1b7ea6a398f5dbafeca3693f189a931f04e99f4a0b4db13fe93e27af8fa4` / `be3c8cdf9c7bdbcf7366b59282a71757a396227dff32c0aec7ded506b71885d8` | 6464 exit 0, stdout 2.223 byte, stderr 0 | 0.438 s / 0.438 s |

Hai script chỉ dùng thư viện chuẩn, đọc từ hiện vật niêm phong và xuất kết quả vào stdout riêng của từng job. Source SHA được kiểm trước khi chạy Python verifier. **Model forwards mới 0 · optimizer updates mới 0 · scientific attempts mới 0 · Research Adapter 0.** Không có entropy draw mới hay model initialization. ICC task đã release về RECOVERABLE, checkpoint khoa học CP41. Thời gian trong bảng là quan sát trong verifier, còn RSS không được đo.

Báo cáo này là hiện vật CAS-create trong TRIA managed task. Checkpoint nghiệm thu thuộc TRIA, ghi SHA-256, exact readback và hai job receipts từ ICC. Biên nhận công bố đi kèm ghi checkpoint thực tế và receipts release/close. Agent công bố của Reviewer là `agt_73a39902cc4ac96dd7a0fc5e04cd10f2`, session `ses_8a6c24dd7b926f5febba675b2407b673`, TRIA claim epoch 95. Session đọc ICC đã đóng trước khi tạo session công bố.

**Hành động tiếp theo duy nhất** — Owner định đoạt scientific knowledge settlement cho các kết luận scoped ở trên.
