# TRIA FCP01 — Nghiệm thu độc lập preregistration và information contract V01

**2026-12-10 · Independent Scientific Reviewer · HOLD_DESIGN**

Operation `TRIA_FCP01_DISTINCT_PREREG_AND_INFORMATION_CONTRACT_ACCEPTANCE` · TRIA CP98 · ICC CP41.

**Phán quyết** — Exact preregistration V01 cần chỉnh có mục tiêu trước khi dùng làm cơ sở xin quyền triển khai. Qua phân tích tĩnh, formulation LP max–min, biểu thức đạo hàm B306, ranh giới thông tin được viết và số lượng phép tính dự kiến đều phù hợp với câu hỏi FCP01. Bốn gate đang `HOLD_DESIGN` vì các lựa chọn trong V01 có thể đổi verdict, thay đổi cách sinh candidate hoặc làm thiếu khả năng kiểm chứng độc lập. Đây là phán quyết về tài liệu thiết kế. Hiện chưa có kết quả FCP01.

Reviewer agent `agt_2f6448acb429d13c46d4f7c8931f8d3e` · session `ses_8faf4e0519acc80f178f79908124780e` · TRIA lease epoch 99.

## 1. Nguồn và thẩm quyền

Remote-MCP live chứng thực Gateway `9ea34dab5def570a635fa34e498ec61b38b11153` và Node `07b852b9b7609665eba1facd2a4171aa83f061e7`. Đối chiếu AGENTS, README và playbook 00/01/02/05/06/07 ở hai exact commits với schemas tool hiện có. Machine-1 đúng device và fingerprint từ binding trước, heartbeat fresh, route generation 1. TRIA GIT và ICC NON_GIT đều `RECOVERABLE`, vô chủ ở thời điểm xác minh. Job registry ban đầu có 20 hàng TRIA và 37 hàng ICC, tất cả terminal. Mọi lệnh đọc theo task và thao tác lifecycle dùng Ordinary Native Core. Bản đọc tài liệu sơ bộ trên disk được đối chiếu lại bằng task-scoped readback. ICC CP41 chỉ đọc. [Gateway release](https://github.com/minhtri22/remote-mcp/tree/9ea34dab5def570a635fa34e498ec61b38b11153) · [Node release](https://github.com/minhtri22/remote-mcp/tree/07b852b9b7609665eba1facd2a4171aa83f061e7)

CP98 xác nhận prereg có parent CP97 và handoff đã công bố đúng pin. CP96 chốt 38 canonical knowledge IDs, 33 mục lịch sử cộng bốn CCC và một FBS. Các mục đã đóng được dùng làm bằng chứng nền trong phạm vi đã chấp nhận.

| Tài liệu đọc đủ EOF qua Native Core | SHA-256 |
|---|---|
| `TRIA_FCP01_DISTINCT_PREREG_REVIEW_HANDOFF_V01_VI.md` | `6d20248ca33fe857c022aebcca1693fd17b2d24908d2c415b2bc383c11625fb7` |
| `TRIA_FCP01_COMPACT_PREREG_AND_INFORMATION_CONTRACT_V01_VI.md` | `6496a38aa9e9f9d14f0919a42815ed11518ac989e3029cd46413a7d39235e829` |
| `TRIA_FCP01_FUNCTIONAL_PRESERVATION_FEASIBILITY_QUESTION_AND_MINIMAL_DESIGN_V01_VI.md` | `9d4c9a107e12b54aa73d7371de8a8cb0226b0101b9babe73e2444983aaf16739` |
| `TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_SETTLEMENT_AND_KNOWLEDGE_MATRIX_V05_VI.md` | `f7b895c00d40279267b2d76c2e86292f070dc713fe40c3fac706de37c00660ba` |
| `TRIA_ICC_CCC_A001_FBS_A001_SCIENTIFIC_LINEAGE_REPORT_V01_VI.md` | `63e8c34578d7e3bd9f33e9e8c325ac3961699fc4e191b310db54feb6544c96ed` |
| `TRIA_ICC_CCC_A001_FBS_A001_DISTINCT_SCIENTIFIC_ACCEPTANCE_V01_VI.md` | `f4e5c4b818567a77580ebd8135fc791f2ad5245b852ebd400d1fb5c7d4c0b33d` |
| `lc01/model.py` | `78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5` |
| `CCC_A001_ADMISSION_V02.json` | `7c0b379bd22cd98b24d17a1ff688872b907d63b47142f26b339f1a0f596c2f47` |
| `diagnostics/CCC_A001_V02/manifest.json` | `d710fa734a5ab47930404ff4aaa120a11c381fa02fe4a87e9a43547bfff631dc` |
| `diagnostics/CCC_FBS_A001_V01/outcome.json` | `c2633afe2fc8cd5c7fa1c6088bf0a8393513e71b3c8a101d360934b1681ed05c` |
| `diagnostics/CCC_FBS_A001_V01/manifest.json` | `495e873f38be484790aa2c486734d89be0cedfbb8d04a0da0a170ca540481279` |
| `AGENTS.md` | `1905c9c6d5a6d41884d6c584ebea1c50a42e62712421becb7e6c1660e302595d` |
| `CCC_A001_RUNNER_V02.py` | `b7344db6ce3edb39b1c36d3532ee67925e34d76f00990bc4610f05553dbeb266` |
| `diagnostics/CCC_A001_V02/commitment.json` | `75bda5625f6cd2ce99005ae3e085cf32e0753001775ddc30bc39ab6a8a45b609` |
| `diagnostics/CCC_A001_V02/outcome.json` | `8a3df1ffe3b7c280aea17b1c178b5ffc77826e51df7bc046bccba85695da6cde` |
| `diagnostics/CCC_A001_V02/terminal.json` | `ee18fa21fd90b2f1a8ed6348e87630975751b76da65adedfd5084a94844e7e93` |
| `diagnostics/CCC_FBS_A001_V01/terminal.json` | `9989d50e31dd78fefd2487f20000de7663a036511c7d78461f9afef2d6e996b3` |

8/8 cặp kích thước/SHA-256 của binary members trong V01 dòng 17–24 khớp CCC manifest 154 members. Admission V02 có 14/14 source pins khớp ICC CP41. Bốn snapshot và bốn panel đường chéo khớp FBS outcome theo đúng seed, W và corner. Hai terminal liên kết đúng manifest/outcome. Native FBS event 6456 được mang sang từ ICC CP41 và nghiệm thu độc lập CP95. Đây là kiểm định bảng định danh đã niêm phong. Các binary members và slices chưa được tái băm trong operation thiết kế này.

| Mốc | Corner | Byte offset snapshot, dài 2.448 | Byte offset panel, dài 16.384 | Đối chiếu |
|---|---|---:|---:|---|
| 227 W508 | F00 | 1243584 | 8323072 | Khớp cả hai SHA-256 |
| 227 W509 | F11 | 1246032 | 8339456 | Khớp cả hai SHA-256 |
| 349 W509 | F00 | 1246032 | 8339456 | Khớp cả hai SHA-256 |
| 349 W510 | F11 | 1248480 | 8355840 | Khớp cả hai SHA-256 |

F00 K₁ min +0.424123846 và +0.648290055 tại S227 W508 và S349 W509. K₂ có 200/256 và 176/256 hàng đạt cả ba ngưỡng. Số hàng đạt của F11 là 192 và 183. Số lượng này không xác lập tập hàng giữ được theo G03. Các con số đến từ accepted FBS outcome, không phát sinh forward.

## 2. Phân xử R01–R10

| Gate | Verdict | Cơ sở |
|---|---|---|
| R01 | `PASS_SCOPED` | Authority, source và metadata pin khớp. 8/8 manifest members, 4/4 snapshot slices, 4/4 original panels đối chiếu theo digest đã niêm phong. |
| R02 | `HOLD_DESIGN` | G01–G03 và yêu cầu cùng candidate đúng. Quy tắc ưu tiên sai số sát ngưỡng còn hai cách đọc. |
| R03 | `HOLD_DESIGN` | Cap L∞/L₁ và rounding hướng về anchor đúng về mô hình. β có thể tạo số hữu tỉ không dyadic. |
| R04 | `PASS_SCOPED` | Chuỗi đạo hàm ký hiệu phù hợp kernel B306 và thứ tự tham số. Một base cache cho từng nhóm tại mỗi anchor. |
| R05 | `HOLD_DESIGN` | Formulation max–min đúng. Cần sửa invariant ở LP phụ và khóa ánh xạ/kiểm tra dual. HiGHS thực tế chưa xác minh. |
| R06 | `PASS_SCOPED` | Hợp đồng dữ liệu viết đủ phân biệt N, O, custodian và scorer. Enforcement còn là điều kiện trước admission. |
| R07 | `PASS_SCOPED` | Denominator ceiling 8.192 lượt hàng và 8 LP calls đúng. Các trần thời gian/tài nguyên là đề xuất chưa được đo hoặc cấp quyền. |
| R08 | `PASS_SCOPED` | Tách Q-E, Q-S, Q-I. Giới hạn kết luận đúng cho hai anchor hồi cứu và tập tìm kiếm đã đăng ký. |
| R09 | `HOLD_DESIGN` | Cần tách alias raw panel khỏi kết quả phụ thuộc anchor và khóa đủ dữ liệu để tái kiểm LP. |
| R10 | `PASS_SCOPED` | Thẩm quyền chỉ review tài liệu, phạm vi dừng rõ. Không có quyền triển khai, chạy assay hay mở FCP02/FCP03. |

## 3. Chỉnh lý bắt buộc cho bản kế tiếp

### R02 · Chốt thứ tự xử lý sát ngưỡng

V01 §3 dòng 38–39 khóa đúng ba ngưỡng, công thức signed margin, hiệu p₂, G03 theo từng row ID trong Qγ của anchor và yêu cầu **cùng một candidate** đạt cả ba. Hợp đồng giữ raw FP64 values và classification nominal. Cụm “boundary controlling that verdict” vẫn để ngỏ khi một predicate trượt rõ còn một predicate khác sát ngưỡng. Ví dụ bằng suy luận tĩnh, G01 lệch xa về phía trượt trong khi một hàng baseline K₂ cách γ không quá 10⁻⁹. Một cách đọc lấy G01 đủ quyết định fail, cách đọc kia đưa toàn verdict vào `NUMERICAL_UNRESOLVED`. Hai nhánh có thể đổi kết luận finite search.

Chỉnh đúng điểm này bằng bảng quyết định theo gamma. Ghi rõ membership hai phía của γ ở mọi hàng K₂ baseline, khi nào ambiguity chi phối một conjunction đã có gate trượt rõ, và ưu tiên integrity/zero-slot/numerical/sensitivity khi tổng hợp candidate, anchor và hai anchor. Giữ nguyên 10⁻⁹, ba γ, công thức FP64 và raw diagnostics. Chỉ một candidate hợp lệ đạt mọi γ có thể là robust witness. Giữ quyền báo cáo witness hợp lệ riêng nếu ledger toàn procedure chưa hoàn chỉnh, với claim N/O đầy đủ vẫn HOLD.

### R03 · Dùng số hữu tỉ chính xác sau β

V01 §4 dòng 42 và §6 dòng 53 xác định đúng D, U và L từ hai snapshot FP64 như các giá trị dyadic. Nếu mỗi tọa độ được làm tròn về phía anchor, độ dịch chuyển thực tế từng tọa độ không vượt độ dịch chuyển đích. Với α ≤ 1 và β chung thỏa cả hai cap, điều này bảo toàn cả L∞ và L₁. Kiểm lại từ bytes vẫn cần thiết cho mỗi slot.

β là tỷ số của các số dyadic và có thể có mẫu lẻ. Ví dụ ký hiệu, U=1, L=2, r=(1+2⁻³⁰, 1/2, 0, …). Vượt cap L∞ rất nhỏ và β=2³⁰/(2³⁰+1) nằm trong khoảng được V01 cho normalize. Tọa độ thứ hai βr₂ có mẫu lẻ. Yêu cầu tính toàn bộ bước tiếp theo bằng “exact binary rational arithmetic” không biểu diễn được giá trị đó nếu hiểu là dyadic. Bản chỉnh cần viết rõ dùng **hữu tỉ chính xác với mẫu tổng quát** từ β đến phép chọn FP64, khóa cách xử lý byte signed zero, áp β một lần cho cùng hướng N/O trước hai α, rồi chấm cap trên displacement thực tế. Giữ nguyên tiêu chí material excess và không dùng dữ liệu score để điều chỉnh.

### R05 · Khóa hai LP và quy ước chứng chỉ

V01 §5 dòng 48–50 dùng biến `v[306], a[306], t`. Với SciPy dạng minimize và A x ≤ b, quy đổi đúng là:

| Nghĩa | Bất đẳng thức dạng ≤ |
|---|---|
| Abs auxiliary | vⱼ − aⱼ ≤ 0 và −vⱼ − aⱼ ≤ 0 |
| Tổng displacement chuẩn hóa | Σa ≤ L_f/U_f |
| Mọi hàng K₂ đưa vào max–min | −U_f Jⱼv + t ≤ mⱼ0 |
| Bảo toàn hàng K₂ theo tập Qγ | −U_f Jⱼv ≤ mⱼ0 − γⱼ, với γⱼ lớn nhất áp dụng cho đúng hàng j |
| O thêm toàn bộ K₁ | −U_f Jᵢv ≤ mᵢ0 − 0.05001 |
| Sàn ở LP phụ | −t ≤ −(t_first − 10⁻⁸) |

LP đầu minimize −t với t free. LP phụ minimize Σa và giữ đúng constraints của LP đầu cùng sàn, cho phép độ hụt mục tiêu 10⁻⁸ đã khóa. N/O chung bài toán K₂ và caps, O có thêm 256 constraints K₁. Pinned solve và tie policy cho một lựa chọn tái lập theo build/order dự kiến, không đòi nghiệm duy nhất.

- **Feasibility ở hai pha.** Dòng 49 dùng mệnh đề “v=0 feasible” mà chưa giới hạn vào LP đầu. Với a=v=0, LP đầu có thể lấy t ≤ min mⱼ0. Nếu LP đầu cải thiện đủ để sàn LP phụ vượt min mⱼ0 thì v=0 vi phạm sàn. Nêu riêng invariant hai pha. Khóa cách lấy t_first từ primal và đối chiếu với objective/row slacks. Kiểm nghiệm primary solution dưới constraints LP phụ và sàn đã serialize theo rule xác định. Nếu kiểm tra hoặc solver thất bại, ghi trạng thái theo HOLD/UNRESOLVED đã đăng ký.
- **Dual.** Đối với max form, c_t=1 ở LP đầu, nên hệ số t yêu cầu Σλ_K₂=1. Ở LP phụ c_t=0 và có hàng −t, nên Σλ_K₂−λ_floor=0. Bind chuyển đổi từ SciPy minimization sang dual max form kể cả finite lower/upper bounds. Với marginals μ và lower ghi thành −x≤−ℓ, các hệ số ở max form lần lượt là −μ_ineqlin, +μ_lower và −μ_upper. Ghi rõ phép kiểm dấu, norm residual, cách kiểm gap không cho gap âm lớn qua điều kiện một phía, và dữ liệu gốc để tính lại. Với giá trị gần ngưỡng kiểm chứng, giữ numerical disposition đã khóa. Kiểm tolerance chỉ tạo chứng chỉ số học. Một strict upper bound cần dual feasibility chính xác hoặc một chặn residual được chứng minh riêng; equality ở t chỉ là một điều kiện trong đó.
- **Target solver.** Tag SciPy v1.17.1 tồn tại, source wrapper nhận `time_limit`, presolve, primal/dual tolerance và ánh xạ `maxiter` vào `simplex_iteration_limit`. `threads` và `random_seed` đi qua `unknown_options`; wrapper phát cảnh báo rồi chuyển nguyên sang HiGHS. Cảnh báo phía SciPy và trạng thái có hiệu lực trong backend là hai kiểm tra khác nhau. Freeze exact wheel/build, embedded HiGHS, artifact hashes, compatible Python/NumPy, backend options thực nhận, single-thread và chính sách sai lỗi ở lần admission riêng. Metadata phiên bản công khai có khoảng Python/NumPy phù hợp về khai báo; chưa có bằng chứng vận hành Machine-1. [Wrapper v1.17.1](https://github.com/scipy/scipy/blob/v1.17.1/scipy/optimize/_linprog_highs.py#L270-L342) · [Package metadata v1.17.1](https://github.com/scipy/scipy/blob/v1.17.1/pyproject.toml)

### R09 · Alias output theo byte, chấm theo anchor và giữ bản LP có thể kiểm

V01 §4 dòng 43 cho tái dùng first score khi candidate bytes trùng. Cần khóa phạm vi alias. Trùng θ′ có thể cho phép tái dùng raw output khi roster/kernel/numerical contract trùng, còn G02 dùng p₂(θ₀), G03 dùng Qγ(θ₀), và cap, zero-slot, ReLU diagnostic, surrogate/identity đều phụ thuộc anchor hoặc slot. Ví dụ ở hai anchor đã đăng ký, một p₂(θ′)=−4.0 giả định cho kết luận G02 khác nhau do p₂(θ₀) là khoảng −3.42 và −5.70. Đây là phản ví dụ cho việc sao chép verdict nếu cùng output, không phải bằng chứng có candidate đó dưới cap hai anchor. Chỉ alias **raw panel** với khóa input phù hợp và chấm lại từng slot logic từ panel đã lưu, hoặc giới hạn alias trong cùng anchor và vẫn kiểm intent/cap/zero ở từng slot. Không thêm forward khi chấm lại raw score. Đặt valid zero-slot trước alias và giữ provenance H/N/O tách biệt.

V01 §8 dòng 61 yêu cầu receipts và matrix digest. Để tái kiểm primal/dual độc lập, pin exact coefficients, RHS, objective, row order và t floor của mỗi phase, hoặc giữ sealed K₂/K₁ Jacobians, margins và phép dựng có thể cho lại đúng byte. O tự tạo K₁ J từ cache đã tính một lần sau khi N đã niêm phong; tài liệu role nên ghi rõ thời điểm đó để cụm “nhận … J” ở §7 không ngụ ý một producer hay base pass khác. Giữ dữ liệu activation đủ cho diagnostic đã hứa và scorer raw panels, ties, route và per-operator scores. Reviewer hậu kiểm phải có thể tái tạo cap và candidate bytes, nhận đủ slot ledger, tính lại tiêu chí và kiểm chứng chỉ bằng hiện vật đã lưu.

## 4. Phần thiết kế đạt và giới hạn của kết luận

**R04 — Đạo hàm.** Đọc tĩnh `lc01/model.py` dòng 6–14, 46–80, 129–143. B306 lưu đúng R, M, b, V, d với 16+192+32+64+2 tọa độ và 2.448 byte. Kernel softmax theo hàng R, route theo role one-hot, f=(u,q), pre=Mf+b, ReLU rồi Vh+d. Dấu s=2y−1 và w=V₁−V₀ cho g_pre=s·w·1(pre>0), ∂M=g_pre⊗f, ∂b=g_pre và ∂u=(g_preᵀM)[:2]. Scatter theo hai role khác nhau rồi áp Jacobian row-softmax p⊙(dp−⟨p,dp⟩) là đúng. Dấu V₁/V₀ và d₁/d₀ cũng đúng. Slope 0 ở kink là quy ước. Việc dùng `_forward` cho z, u và cache trong một lần là phù hợp với wrapper gốc. Đạo hàm trên là biểu thức giải tích của mô hình, với sai số và branch changes cần được ghi trong lần thực thi riêng.

**R06 — Quyền đọc theo vai trò.** Custodian giữ D, θ₁ và H. N chỉ có anchor, hai cap scalar, K₂ X/y, K₂ baseline và role config tối thiểu. N không nhìn toàn bộ prereg, K₁ inputs/labels/J/witnesses, dữ liệu tương lai hay feedback. Cả hai anchor N niêm phong candidate và K₂ package, rồi release writer trước khi O mở gói K₁. O dùng cùng byte K₂ và phần K₁ được cấp. Scorer chỉ nhận các slot đã niêm phong sau construction và không được sửa candidate. Phải có enforceable deny-by-default và bằng chứng allow/deny tới đúng roles trước admission. Task lease quản lý ghi; NON_GIT root và task/path lease không cấp bảo mật đọc. Nếu cơ chế thực không có, `HOLD_INFORMATION_ISOLATION` cho so sánh N/O. Mọi đề xuất procedural-only cần Owner xét riêng.

**R07 — Sổ ngân sách.** 2×(3 H+2 N+2 O)=14 slots, tối đa 14×512=7.168 hàng candidate. Bốn group/anchor base passes là 2×(256 K₂+256 K₁)=1.024 lượt hàng, tổng 8.192. Hàng base vẫn tính khi gọi đường cached/analytic; không tính lại từ alias, không recompute 2.048 hàng đường chéo lịch sử, không finite differences. Tối đa bốn primary + bốn secondary LP calls. Mọi invocation đã thử đều vào ledger. 10 giây và 10.000 iterations mỗi LP, 180 giây worker cumulative, 1 GiB RSS mỗi process và BLAS/solver một thread là các trần V01 đề xuất. Chưa có đo lường hay chứng cứ enforce. Thời gian solver không thay thế bound toàn worker. Gate trước execution phải khóa cách theo dõi, stop và lưu partial slot/abort trong đúng ngân sách.

**R08 — Identifiability.** Q-E được chứng minh cục bộ bằng một candidate hữu hạn, thực sự qua nonlinear scoring dưới cả hai cap. Q-S chỉ mô tả hai thuật toán tìm kiếm đã đăng ký trên cả hai anchor. Q-I là contrast của hai chế độ truy cập thông tin trực tiếp. Thêm constraints thu hẹp miền LP O nên optimum tuyến tính O không thể vượt N dưới cùng data và cap lý tưởng, trong khi kết quả witness nonlinear có thể đi theo cả hai chiều. O PASS và N FAIL có thể phân biệt hai quy trình hữu hạn; novelty này không xác lập K₁ là thông tin tất yếu, đủ nhỏ nhất, hay cơ chế training. N PASS chỉ cho thấy phép dựng dưới gói K₂ cùng prior có thể tạo candidate được scorer ngoài xác nhận. θ₀, selection và hai cap dẫn từ successor vẫn mang thông tin lịch sử. H là control hồi cứu. Không tìm được witness để lại Q-E rộng hơn `UNRESOLVED`. FCP01 không định danh một đường nối bảo toàn, joint K₂ acquisition, liên tục, held-out, composition hay population.

## 5. Điều kiện tương lai và đóng operation

Bản chỉnh tài liệu cần xử lý R02, R03, R05 và R09. Sau một quyết định riêng của Owner, các điều kiện cho admission gồm exact source/runtime/solver pins và options thực nhận, kiểm chứng giải tích và numerical ledger tách scope, role isolation thực tế, rehash binary/slices trước dùng, cùng cơ chế enforce/observe ngân sách. Mục này ghi điều kiện tương lai; không mở công việc qualification trong operation hiện tại.

**Ledger review** — 0 task jobs · 0 solver calls · 0 numerical Jacobian evaluations · 0 model forwards · 0 optimizer updates · 0 TRAIN · 0 TEST · 0 scientific attempts · 0 Research Adapter. Không có code triển khai hay thay đổi source/evidence. 38 canonical knowledge IDs được bảo toàn. FCP01 implementation/execution và FCP02/FCP03 chưa được cấp quyền. ICC giữ CP41.

Công bố báo cáo qua Native Core CAS-create với `MISSING`. SHA-256 và exact readback được ràng vào checkpoint TRIA. Biên nhận kèm theo ghi kết quả checkpoint, path/task release và session close.

**Hành động tiếp theo duy nhất** — Owner định đoạt việc chỉnh prereg V02 đúng bốn gate đang HOLD rồi đưa bản chỉnh đi nghiệm thu thiết kế lại.
