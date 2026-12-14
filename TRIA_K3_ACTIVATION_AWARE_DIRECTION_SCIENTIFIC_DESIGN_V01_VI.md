# TRIA — Thiết kế hướng cập nhật có nhận thức trạng thái kích hoạt V01
Operation TRIA_K3_ACTIVATION_AWARE_DIRECTION_DESIGN. Parent CP168; 55 ID khoa học kế thừa; DESIGN_ONLY. Không chạy model/LP, không tạo candidate hay sửa code kernel.

## 1. Phân tích từ logic mã nguồn
Đọc trực tiếp toàn bộ hoặc phần liên quan trong các source đã pin:
- diagnostics/B306_CP154_HANDOVER_V01/ICC_source/lc01/model.py SHA256 78b7b0aec72821d0cad6e110e31abd910652611da3133d0da88810a9df5cfec5.
- TRIA_FCP01_CORE_V01.py f4437659e4f2464522161008c8d1eb0a8bd66c674e73fe8c360ed1a4b51da0da.
- TRIA_KNOWLEDGE_TRANSFER_K3_V01.py 2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529.
- TRIA_K3_FUNCTIONAL_PRESERVING_DIRECTION_FEASIBILITY_V01.py b9a0d158cad47b0973bc891a71bfab7a65597cf2e59ce8b72d116279a1591098.
- TRIA_K3_DIRECTION_NONLINEAR_RESIDUAL_LOCALIZATION_V01.py bdc99e233dae8cf9ec625bef218eef67efa06bd12bb7016a650b2a3e2a9c82db.
- NRL lineage afe11f7bc409a0a62c4801c46e584074043fce9b544f9a3dfb02dfccc5118255.

Kernel B306: P=row-softmax(R); routes=x P^T; u selected by left/right role; f=concat(u,q); a=M f+b; h=max(a,0); z=V h+d. R 16, M 192, b 32, V 64, d 2 =306 FP64. B không có nhánh C của A. K3 không phải toán tử mới: hiệu chỉnh hai ngưỡng operand .60/.40 trên bốn bảng chân trị, trong khi retention .50/.50 trên miền gần nhị phân. K3 CE chỉ dựa logits; retention đòi signed logit >=.04999+1e-10 và signed route >1e-10. Không được đồng nhất dự đoán nhãn đúng với bảo toàn biên.

FCP/DFE ga=sign*w*(pre>0), w=V[1]-V[0]. Đạo hàm cục bộ hợp lý ngoài điểm gãy, nhưng không phải dự đoán chính xác hữu hạn khi mask thay đổi. DFE đặt rm+RJ delta >= gamma+guard+1e-6; không có biên cho sai số phi tuyến. CP168 đã định vị 8 dòng q2 S227, mọi nhãn vẫn đúng; ReLU switch âm trội (~96.7% tổng mean absolute thành phần). S349 có 193/768 flip rows mà không mất biên. Không có bằng chứng lỗi kernel, không khóa toàn bộ mask, không đổi ReLU, không giảm gamma và không thêm tham số model. Không tuyên bố đã audit toàn bộ repository.

## 2. Điều chỉnh LP tối thiểu theo dấu đóng góp
Mục tiêu giữ nguyên: minimize g_K3 dot delta (CE bậc nhất trên fit), cùng caps chính xác L1,Linf và directed rounding từ FCP. Bảo toàn dựa trên cận dưới signed margin thay vì chỉ tangent. Chỉ thay các bất đẳng thức bảo toàn; không đổi forward, optimizer nội tại hay kiến trúc. Thiết kế LP thêm biến phụ toán học, không phải tham số model.

Ký hiệu cho từng reference row i, cell j: s=2y-1, c_j=s*(V1j-V0j), a_j tiền kích hoạt ban đầu, h_j=max(0,a_j), k_j=1[a_j>0], w=V1-V0. D là delta thực tế; U=cap Linf; L=cap L1. T_j = (M0[:,:2] J_u D_R)_j + (D_M f0)_j + D_bj là phần tuyến tính của delta pre. J_u lấy từ signed route Jacobian đã lưu và đảo dấu theo oracle route. m_lin=m0+J_m D.
ReLU convex: rho_j=relu(a_j+delta a_j)-relu(a_j)-k_j delta a_j=max(0,-(2k_j-1)*(a_j+delta a_j)) >=0, kể cả a=0 với k=0. Do đó c_j>=0 thì c_j*rho_j>=0, có thể bỏ khi xây cận dưới. c_j<0 thì cần cận trên rho_j; chỉ dùng biến phụ t_ij>=0, t_ij>=-(2k_j-1)*(a_j+T_j)+E_j. Không buộc t=0 hay cấm flip. Nếu |a_j|>H_ij theo cận dưới đây, chắc chắn không đổi miền và bỏ t. Xác định tập có nguy cơ hoàn toàn từ anchor, reference và U; không dùng 8 observer lỗi để chọn. c_j=0 bỏ t, vẫn tính cross readout.

## 3. Bao phủ phần dư khác: cận đại số, không fit hệ số từ lỗi cũ
Trên x trong [0,1]^4, mỗi u là kỳ vọng theo softmax một hàng; đặt r>=|D_R,ab|, 0<=r<=U, và absolute auxiliaries v_l>=|D_l|. Với đường R+t D_R, |u'|<=r/2 (Cauchy-Schwarz, Popoviciu) và |u''|<=r^2 (u''=E[(x-E x)*(D_R-E D_R)^2], range x<=1); do đó |delta u|<=r/2, |delta u-J_u D_R|<=r^2/2<=U*r/2. Hai operand được chặn riêng, q bất biến.
E_j=(sum abs(M0[j,:2]))*U*r/2 + U*r là cận |delta a_j-T_j|, vì mỗi |D_M|<=U, hai operand delta u <=r/2. 
H_ij=U*(sum abs(f0_i)+1) + (sum abs(M0[j,:2]))*U/2 + U^2 là cận |delta a_j| và |delta h_j|. Cận này có thể rộng, nhưng không phụ thuộc observer hoặc candidate đã biết. 
Từ NRL decomposition:
m_actual = m_lin + sum_j c_j*k_j*(delta a_j-T_j) + sum_j c_j*rho_j + s*sum_j(delta w_j*delta h_j).
Do đó cận dưới:
B_i(D)=m_lin - sum_j |c_j|*k_j*E_j - sum_{j:c_j<0, risk}|c_j|*t_ij - sum_j H_ij*(v_V0j+v_V1j).
Ràng buộc B_i(D)>=gamma+guard+1e-6, và từng signed route lin - U*r/2 >=1e-6. Norm v constraints và cap giữ nguyên. Với D=0, r=v=t=0 hợp lệ nếu base vượt guards; kiểm tra cụ thể trước solver. Cận dựa trên đại số số thực, không phải certificate FP64 end-to-end. Recompute cận trên delta đã directed-round, kiểm tra abs auxiliaries và solver residual; forward thực tế sau seal là phán quyết. Có thể dùng sparse LP: <=768*32 biến t, 306 D,306 v,1 r; không dùng dense matrix lớn. Hệ số S349 lớn có thể làm cận bảo thủ, phải đo thay vì suy luận bất khả thi. Không solve ở CP169.

## 4. Phép thử tối thiểu tương lai (NOT_RUN)
Hai exact anchor DFE: S227 original 8285d44e09a6aec8a3f6b21fe4b2ef21fefcb26d91e7e4ec59a602034f6b7a0c, S349 FPT endpoint 77ded2b7bfd8637839e8beefc08f8ee96c0b9a1400156509900cd6efcc36dbb2. Hai B306 gốc frozen. Fit 192, reference 768 lấy exact DFE, reuse sealed base and J, caps, CE objective, old LP candidate as control (no repeat solver). One activation-aware LP per seed, no scale search, one full-step candidate, no retry, no commits. Seal all state bytes before observers. Fresh byte-disjoint K3 and retention observers 768 each, same semantic cells; previous observer never used in solver. Same panels and caps for base, historical LP and new candidate; at most 2 new LP, 6 states *2496 =14976 forward rows if reevaluate all three states per seed across 4 panels. No CP154 TEST, no long training. Solver time bounded 10s/call as FCP; sparse matrix and artifact quota sized from nonzero count before solving. If no nonzero feasible direction or numerical failure, stop and report scoped unresolved; no fallback ratio, no new rule. 
Primary: nonzero exact displacement within same caps; fit CE improvement >1e-6, reference and fresh retention 768/768 each; observer CE decrease >1e-6 as additional generalization signal; report label accuracy/per-q, min signed logit/route, active transitions, actual margin vs bound and false lower-bound cases. Compare actual fit gain with historical LP under identical anchor/fit; report gain ratio, prospectively proposed >=50% old LP fit gain per seed as pragmatic plasticity floor, not scientific constant. If either gain ratio <50%, classify preservation witness separately from practical plasticity, no automatic weakening. Any bound breach beyond fixed numerical tolerance invalidates envelope claim; actual finite witness separately report. Both seeds must meet joint witness and plasticity floor to support design in this scope. Single-step gain not K3 acquisition >=95% or general autonomous learning. No global capacity inference.

## 5. Trạng thái
55 ID unchanged; zero new scientific empirical results. New derivation is design hypothesis, not an accepted scientific ID. Source read and static reasoning only. Next: implement sparse LP and run exactly the bounded comparison if continuing. 
