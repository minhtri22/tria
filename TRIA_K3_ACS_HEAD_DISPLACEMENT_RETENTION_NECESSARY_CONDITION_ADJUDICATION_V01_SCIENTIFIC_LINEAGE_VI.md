# TRIA — Head displacement retention necessary condition

**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION`  
**CP205 → CP206 | 2026-12-16 | Research Author + Self-QA**

## 1. Kế thừa khoa học

GitHub research branch đã được đối chiếu identical với exact CP205 `4f1df75cd1718944768afaadfc64606561ec5ee1`. Đọc toàn bộ lineage blob `06468fdf6515782c272633f17c8bb29b067fe3ca`: 96/96 ID duy nhất. Đọc 34 báo cáo nguồn liên kết, đối chiếu 96/96 dòng tri thức theo chuẩn hóa khoảng trắng; giữ nguyên verdict và phạm vi. Đây là đối chiếu tài liệu nguồn, không tái thực nghiệm lịch sử. Đọc CP205, PROJECT_STATE, timeline, B306 manifest và báo cáo CP204/205.

Năng lực hiện hữu: học các quy luật logic và vai trò quan hệ trong roster hữu hạn (MSSE/S3/PR03); interleaved K1/K2 đạt 3/3 seed nhưng strict sequential 0/3 (CCC); head 290 tham số đủ tái hiện mất K1 tại hai chuyển trạng thái FBS; FCP01/FCP02 chứng minh tồn tại finite endpoint bảo toàn và tiến bộ K2 bằng thủ tục ngoài mô hình, không chứng minh tự chủ; SDR/BCF 4096/4096 prefix mỗi seed với feedback, không phải học nhiều bước không quên. KT/FPT/DFE/NRL/AAF/AAM/ONR/COF/CMT/RDM/RDP/DAO/FAO/FTG phân biệt giảm CE, bảo toàn margin, sign, điểm và miền: chuyển ReLU/độ cong CE/độ dự trữ margin giải thích những giới hạn cụ thể; không suy ra cơ chế nhân quả phổ quát. SDF CP192 thu nhận +5 thành phần và +1 union mỗi seed, giữ nghĩa vụ đã bảo vệ; strict observer transfer thất bại, 7 correct→wrong. SCL xác định thiếu coverage/granularity và 3 domain regression thật. ACS xác định phần miền anchor-correct, phân xử bất khả thi envelope LP, loại trừ collision representation trong routing cap rồi chứng minh actual nonlinear bounded incompatibility. CP205 thiết lập sáu rectangle exclusion; không có feasible radius.

Ba vấn đề mở: nhận diện tri thức native, tự chủ lựa chọn/thu nhận tri thức và duy trì qua nhiều bước; full joint K1/K2/K3 feasibility vẫn mở. Không có căn cứ thay đổi B306.

## 2. Source binding và phạm vi

Machine-1, task hiện hữu `tsk_bf304825fea617d4e5ab1d53`; runtime Python 3.12.10. Local HEAD là base lịch sử `d0e3f170bc1c7fd68a2bd04c9126d4390c0eb912`, không reset/checkout. Đọc local source binding event 7250 exit 0: hai CP182 anchors, hai target locks, reference.bin, hai CP198 rosters, CP202 exact certificate, CP204 refinement, CP205 source và terminal đều trùng pins handoff. V02 kiểm tra lại source donor, generator, CP192 source, model manifest pin, CP192/198 receipts; CP202 anchor interval parity 2/2; 768 unique semantic reference keys; 128 same-role source reference anchor margins đạt native G; strict K3 witness membership và nhãn được kiểm tra. Không sử dụng observer.

Phạm vi chỉ là sáu rectangle liền kề trước đó chưa bị loại trừ, không tăng cap thực thi. CP204 routing/representation certificates kế thừa theo subset của R; không kéo dài function lower certificates sang larger H.

## 3. Điều kiện cần trên hàm thật

Đặt h_j(z)=ReLU(M_j f(z)+b_j), c_j=V_1j−V_0j. Với target a nhãn 1, protected b nhãn 0 strict-correct, cần g(a)−g(b)>δ, δ=10^-6. Với reference r nhãn 0, cần g(a)−g(r)≥δ+G; với reference nhãn 1 cần g(r)−g(b)>G, G là exact binary rational của .04999+1e-10. Output bias triệt tiêu trên cả hai trường hợp; q one-hot khác nhau phải giữ chênh lệch.

**Refined routing:** P0 hiệu dụng có sai số L1 < ε=10^-12 đối với softmax thật. Suốt đường routing, p_d≥ell=max(P0)-ε-U_R/2. Khi ell>1/2, CP204 dominant-mass derivative cho ||p'||_1≤4 U_R ell(1−ell); do tổng p' bằng 0, độ dịch chuyển feature trên x ≤2 U_R ell(1−ell) range(x) cộng ε||x||inf. Nếu ell≤1/2 dùng U_R/2·range(x). Với same-role, áp dụng trực tiếp cho x−y; không thay bằng hiệu hai khoảng độc lập. Tính khoảng preactivation chung với M,b và hiệu feature. ReLU difference nằm đồng thời trong hiệu hai khoảng ReLU và [min(0, lower(Δpre)),max(0,upper(Δpre))]; khi cả hai active chắc chắn, lấy chính Δpre. Nhân c trong [c0−2U_H,c0+2U_H], cộng 32 hidden contributions. Đây là upper cho toàn bộ rectangle.

**Shared-affine zonotope:** dùng feature danh định f_a,f_b tại P0, với cùng perturbation của M_j,b_j. Cặp preactivation nằm trong 2D zonotope có tâm (M0_j f_a+b0_j,M0_j f_b+b0_j), generators U_H(f_ak,f_bk) cho 6 hệ số M và U_H(1,1) cho bias. Bổ sung hai axis generators để bao sai số routing feature, giới hạn bởi tổng (|M0_jk|+U_H)·error_k. Polygon hull hữu tỉ; chia theo hai đường a=0,b=0. ReLU(a)−ReLU(b) affine trên từng miền nên extrema nằm ở vertices, edge/axis intersections hoặc origin nếu thuộc polygon. Kết hợp interval c_j; tổng upper per-unit bao hàm mọi shared parameter hợp lệ (các tương quan bị nới chỉ làm bound bảo thủ). Không dựng candidate, không forward model, không LP. Lấy min giữa CP205 inherited upper, refined direct upper và zonotope upper.

## 4. Kết quả thực tế

| Seed | U_R | U_H | CP205 adjacent upper | Upper tốt nhất CP206 | Verdict |
|---|---:|---:|---:|---:|---|
| S227 | 0 | .0507 | .0001517589857533976 | -.0006046175610302389 | EXCLUDED (zonotope) |
| S227 | original exact ~.01 | .0243 | .004005015805236418 | .004005015805236418 | UNRESOLVED |
| S227 | .0199 | .0201 | .006726161992646738 | .006726161992646738 | UNRESOLVED |
| S349 | 0 | .0714 | .00036984831478798126 | .0003383042137963644 | UNRESOLVED |
| S349 | original exact ~.01 | .0380 | .001463811793732874 | -.07897179690763696 | EXCLUDED (dominant-mass coupled direct) |
| S349 | .0300 | .0300 | .0009230082123146379 | .0009230082123146379 | UNRESOLVED |

Hai exclusion mới là mâu thuẫn với actual K3 strict sign + acquisition, đủ bác bỏ toàn bộ joint contract tại hai rectangle và mọi subset, ngay cả bỏ L1. Không kết luận tất yếu mất K1/K2: nguyên nhân loại trừ đã đủ từ K3. Không kết luận mọi update larger H gây mất; bốn scope chưa loại trừ không phải feasible.

K1/K2: 64 reference điểm same ordered roles mỗi seed/case, q0–q3, cả hai label; 384 pair tests, 0 contradiction. Tighten thêm 6 cặp có upper-minus-required nhỏ nhất bằng zonotope; 0 contradiction. Min sau tightening theo thứ tự bảng: 4.047427501263505, 2.272711857673899, 1.960393168059886, 3.475593559032901, 2.107369033464999, 2.208513496383475; thresholds tương ứng δ+G, G, G, δ+G, δ+G, δ+G. Cận trên lớn không chứng minh margin đạt được đồng thời. Không kiểm tra toàn bộ cross-role, full domain lower bound, multi-witness joint support hoặc mọi K3 region. Vì vậy vấn đề rộng hơn vẫn UNRESOLVED.

## 5. Evidence và Self-QA

Ordinary Native Core task_job_submit; event7250 source binding PASS. V01 event7252 fail kỹ thuật tại literal CP204 SHA-256 (thiếu ký tự, file thực tế khớp); dừng trước phân tích, không ghi lineage. V02 thay đúng một dòng từ CP205 runner đã pin; event7254 terminal SUCCEEDED exit0, stderr rỗng. Source [V02](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_V02.py); terminal [exact rational receipt](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_V01/terminal.json) 221339 bytes; [arithmetic Self-QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_V01/arithmetic_self_qa_v01.json). Readback source/terminal exact SHA-256; 6/6 case min/verdict, 384/384 pair inequality/verdict, 6/6 tightened identity/min/verdict được kiểm lại bằng BigInt rational ngoài runner, không chạy lại research. QA không độc lập tái dựng mọi polygon hay interval. Local evidence giữ nguyên; V01 thất bại kỹ thuật không công bố như kết quả khoa học. CP198 raw external replica chưa được giải quyết. Không ghi credential.

Resource audit: 0 LP, 0 model calls/forward, 0 candidates, 0 updates, 0 observer reads, 0 architecture/cap changes. Không tăng ngân sách thực thi.

## 6. Scientific knowledge append-only

ACS-K14 — FAIL_SCOPED: Exact rational endpoint necessary bounds on the sealed CP202 strict K3 witness pair extend two of CP205's anisotropic exclusion rectangles to their previously non-excluded adjacent grid points. S227 fixed routing with U_H<=0.0507: shared-affine ReLU pair zonotope upper -0.0006046175610302389; S349 with U_R<=720575939834989/72057594037927936 and U_H<=0.0380: dominant-mass refined coupled direct upper -0.07897179690763696. Both upper bounds lie below the strict necessary target/protected difference >1e-6, even without L1. Proof is on the actual real-arithmetic softmax/ReLU function, not a sufficient update envelope. Four other tested adjacent rectangles are not excluded by these bounds. No unrestricted architecture incapacity, mandatory routing change, or universal larger-head conflict established.

ACS-K15 — UNRESOLVED: Across six CP205 adjacent analysis rectangles, 384 exact source-defined same-role K1/K2 reference-point necessary pair tests (64 per rectangle, all four q; negative reference versus locked positive K3 target and positive reference versus locked strict negative K3 witness) and six tightened zonotope tests on the smallest direct upper-minus-threshold pair yield zero K1/K2 contradictions. Native margin G and strict/weak comparisons applied; output bias cancels, q coefficients cancel only for equal q. This does not establish joint K1/K2/K3 retention or show that K1/K2 is the binding cause of the two K3 exclusions. Cross-role pairs, remaining K3 regions, full-domain function floors and multi-witness joint support remain outside this focused adjudication; no observer reads or updates.

96+2=98. Hai scope mới FAIL_SCOPED; broader joint compatibility UNRESOLVED. Giữ câu hỏi khoa học hiện tại; không mở design cơ chế cập nhật, không mở TRAIN/TEST hoặc operation quản trị.
