# TRIA — Thiết kế bảo toàn miền đúng của anchor (ACS V01)

Operation: TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_DESIGN. CP196 -> CP197. DESIGN_COMPLETE_SCOPED; 83 IDs kế thừa, 0 ID mới. Tự QA trong cùng tiến trình. Đây là thiết kế và định cỡ hình học, không phải kết quả feasibility cập nhật. No model forward, LP construction/solve, candidate generation, weight update, new state/rule/architecture, observer array access or observer-based selection.

## 1. Câu hỏi và đối tượng bảo toàn

CP196 SCL-K01..K03 chứng minh thiếu độ bao phủ và độ phân giải của chứng nhận toàn box. Cả bảy CW lịch sử nằm ngoài các box O có anchor lower dương; ba S349 O khác có suy giảm miền thực sự. Không dùng các row CW hoặc bất kỳ observer sample nào làm target/constraint. Câu hỏi: liệu có bước D khác không vừa thu nhận một union K3 đã khóa vừa bảo toàn dấu đúng trên toàn bộ phần đúng thực sự của anchor trong source support?

Giữ nguyên CP182 anchors S227 806fa7d0639fb4d9c55ce504a956349400a89d4f80646ff2f1712f1dc28caeb1, S349 6f76acebca8f4566aabd37ec0cd8e1b622cce571e073e0329b28b7c88ad1b804; giữ CP192 candidates làm đối chiếu lịch sử, không chạy lại. Source generator 2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529; CP192 source aca6c1a3be7716851025ad469fba970b69b67de07978c9cac210e70c390ad69c; CP196 terminal d00bc90c858e03ad2d7112cd9c5d908da90b36f8ace6b991e23cb0504e4c9553. Giữ 768 ô semantic, mỗi ô có hai box F/O tách biệt, nuisance [.10,.90], hai operand với các offset nguồn [-.016,-.008]/[.008,.016]. Không dùng hull nối F với O. y constant trên mỗi box, s=2y-1.

Với anchor m0(x)=s(z1-z0), tập đúng K0={x trong source support: m0(x)>0}. Điều kiện mục tiêu tối thiểu là mD(x)>0 với mọi x trong K0; không yêu cầu mD(x)>0 trên phần sai của anchor, ngoại trừ target thu nhận. Không đồng nhất bảo toàn dấu với bảo toàn logits. Do liên tục, tại biên m0=0 tiếp giáp K0 chỉ cần mD>=0, không yêu cầu margin dương cứng; không được đặt floor 1e-6 cố định trên mọi điểm đúng tiến sát biên. Hợp đồng đủ được chọn dưới đây có tính bảo thủ, không phải điều kiện cần.

## 2. Biểu diễn đúng miền con từ chính trọng số

P=row-softmax(R); với q,i,j cố định, u=P[[i,j]]x thuộc R^2. a_k(u)=M[k,:2]u+M[k,2+q]+b_k. 32 đường a_k=0 chia mặt phẳng u thành không quá 529 miền hoạt hóa full-dimensional nếu tổng quát; đường trùng, hằng, tiếp xúc, rank suy biến cần xử lý, không giả sử general position. Ảnh của box x qua P là zonotope lồi (<=8 đỉnh nếu rank 2). Clip zonotope theo các halfspace hoạt hóa; trên miền sigma, m0(u)=g_sigma dot u + c_sigma affine chính xác về số học thực. Cắt tiếp theo m0>=0, giữ closure của phần m0>0; region identically zero hoặc m0<=0 không tạo nghĩa vụ. Điểm đúng trên biên hoạt hóa cũng nằm trong closure vùng đúng do liên tục. Không bỏ vùng mỏng hoặc boundary-only witness bằng ngưỡng diện tích; giải quyết bằng predicate chính xác/bảo thủ, nếu chưa phân xử thì HOLD, không gọi coverage hoàn tất.

Ba nhánh cố định:
A. Box có lower L>0: giữ nguyên CP192 uniform bound và floor p=min(L,delta), delta=1e-6.
B. Box có upper <=0 được xác minh: không có nghĩa vụ bảo toàn; vẫn cho phép cải thiện, không cấm acquisition.
C. Các box còn lại: phân hoạch chính xác activation của anchor và cắt theo m0>=0. Mỗi vùng có m0>0 được giữ một polytope K. Với min m0 trên K =0, yêu cầu uniform lower của Delta m trên K >=0; với min m0=L_K>0, dùng L_K+Delta_bound >=min(L_K,delta) và dương. Không ép cả box chưa hoàn chỉnh có lower dương. Với vùng mỏng chưa phân xử không bỏ qua; phải xác minh hoặc dừng.

Quan trọng: không chỉ bảo toàn u ở 2D. Lift K về x: K = {x trong B: P[[i,j]]x nằm trong polygon đúng}. Candidate có D_R, vì thế các x chung u anchor có thể tách khi cập nhật. Mọi cận gia số được tính trên K trong R^4, bao phủ cả hai nuisance coordinates. Hỗ trợ (support extrema) của affine form lấy từ vertices của polytope lift: xét giao 4 ràng buộc độc lập; semantic planes rank<=2 nên chỉ cần 0/1/2 semantic equalities và đủ coordinate equalities. Dùng cạnh polygon sau khi clip hoặc hệ halfspace tương đương, giải hệ nhỏ bằng predicate kiểm chứng, giữ cả degeneracy/tie. Vertices dùng làm hình học cho extrema, không chạy model/corner prediction. Nếu rank khác hoặc không chứng minh được completeness, HOLD. Kiểm tra projected union và lift equivalence, không lấy số đỉnh 2D thay cho số đỉnh 4D.

## 3. Cận gia số kế thừa CP192 — một nghĩa vụ mỗi vùng

D physical displacement, v>=|D|, r>=max|D_R|, caps v<=U, r<=U, sum v<=L. Giữ đúng rational U,L, normalization, CP180 K1/K2 domain+route floors, CP185 fit point floors và CE chords. Reference x0 lấy tâm box từ generator (có thể ngoài K); chỉ tính algebra từ sealed weights. T_k(x)=M[k,:2] J_u(x) D_R + D_M[k] f0(x)+D_b[k] affine theo x tại D cố định; |Delta a_k-T_k|<=E_k=(sum|M[k,:2]|/2+1) U r. Lấy q_lh=max_K |P_lh(e_h-P_l) dot (x-x0)| và d_l=max_K |P_l dot (x-x0)| bằng support extrema. S_k(v)=sum_slots |M_kt| sum_h q_role,h v_R(role,h)+sum_slots d_role v_Mkt. A_k=T_k(x0)-S_k-E_k, Z_k=T_k(x0)+S_k+E_k. Uniform A<=Delta a<=Z trên K. Tương tự lấy anchor a_k^- và a_k^+ từ affine support, h^-=relu(a^-), h^+=relu(a^+), hbar/hrad. Không dùng margin ảo tại x0 làm intercept box O; áp dụng CP193 absolute affine algebra.

Với c_k=s(V1k-V0k), signed lower change F_k:
- active anchor (a^- >=0; boundary zero được phép): nếu c>=0, c*A; nếu c<0, c*(Z+t), t>=0, t>=-a^- - A.
- inactive (a^+<=0): nếu c>=0, 0; nếu c<0, c*t, t>=0, t>=a^++Z.
- whole-positive box unstable: giữ CP192 general ReLU bound: c>=0 -> -c*t, t>=max(0,-A); c<0 -> c*t, t>=max(0,Z).
- c=0 skip signed change nhưng vẫn giữ readout displacement. a=0 identically có thể chọn inactive; không dùng branch dựa trên candidate sign.

Hcap_k=(4+sum|M[k,:2]|/2)U+U^2; C_k=v_V0k+v_V1k. Cận đủ cho gia số margin:
I_K(D)=sum_k [F_k+s*(D_V1k-D_V0k)*hbar_k-C_k*(hrad_k+Hcap_k)] + s*(D_d1-D_d0).
Đây là CP192 incremental envelope với support của K thay cho box đầy đủ, không thêm tham số mô hình, không yêu cầu candidate giữ activation pattern. Theo proof CP192, với mọi x thuộc K, mD(x)>=m0(x)+I_K(D). Hinge variables chia sẻ D/v/r nhưng độc lập giữa region; objective hinge coefficient zero. Postround recompute minimal auxiliaries với D thực và kiểm tra tất cả support bounds. Whole positive: L_K+I_K>=p_K=min(L_K,delta)>0 (target floor delta). Partial touching boundary: I_K>=0, suy ra mD>=m0>0 trên K0; closure m0=0 chỉ cần nonnegative. Không áp dụng tol âm 1e-8 cho zero lower: một gia số -epsilon có thể gây CW sát biên. Đây là lý do không dùng floor dương cố định trên closure và không chỉ kiểm tra sampled fit.

Tại D=v=r=t=0, I_K=0 (hinges zero minimal), mọi preservation obligation zero-feasible theo đại số. K1/K2 và point floors kế thừa CP192 zero eligibility (CP182 anchors). Acquisition target vẫn cố tình không zero-feasible. Đây không chứng minh D khác không khả thi. Uniform I>=0 trên vùng chạm biên là đủ nhưng mạnh hơn sign preservation, có thể bỏ mất các D hợp lệ. Không suy luận architecture incapacity từ infeasible/timeout của certificate. Hợp đồng min(m0,delta) pointwise hoặc vertex-based có thể ít bảo thủ hơn, nhưng không dùng ở V01 để tránh nổ matrix; không chạy song song lựa chọn cơ chế.

## 4. Định cỡ source-only, không observer

Sizing event 6942 exit0. Runner 7ba1a96cd750b2ad22370a37150cbcc3fd43fde74165ef717d8e32d16480b023, terminal 22cd30ad5201e1c4388053fa22cb28ca0b5070d990098c65dbf67708848d6b48, rows 425f87bbd1104381ebac0ccc180e40e93fb9792a15eba9a38aa6cd2725688f54. Đối chiếu aggregate CP196 anchor exact, không mở observer arrays hoặc CP196 row artifact chứa observer margins. Projected polygon partition bằng FP64, area accounting 5/5 self-QA, max relative area error ~6.74e-14/3.55e-14; đây không phải chứng minh hình học exact hay lifted support.

| Inventory theo seed | S227 | S349 |
|---|---:|---:|
| Whole box positive | 1166 | 1128 |
| Stable mixed (min<=0, max>0) | 140 | 157 |
| Unstable previously unresolved with projected positive region | 148 | 175 |
| Total boxes with estimated positive part (including whole positives) | 1454 | 1460 |
| Boxes with no estimated positive part | 82 | 76 |
| Activation pieces explored in non-whole-positive ambiguous boxes | 704 | 1182 |
| Positive pieces in these boxes | 489 | 629 |
| Whole+positive-piece obligations | 1655 | 1757 |
| Near-degenerate polygons flagged | 0 | 9 |

The 9 flags count projected activation/floor-band polygons, not necessarily 9 distinct source boxes. Floor-band sizing 1908/2051 obligations was diagnostic only; V01 does not split at delta. No exact coverage conclusion from area alone. Resolve degeneracies, including narrow fragments, before accepting a candidate. Counts from FP64 sizing may change after certified geometry.

## 5. Minimal sparse construction and resource contract

Reuse same B306, LP variables, CP192 objective and acquisition rule. One uniform inequality per positive whole box or retained activation-positive region, plus at most one hinge per hidden unit/region. Coalesce duplicate identical obligations by strongest floor; no dropping regions, no observer selection. Keep CP192 locked targets: seed227 fit row171 key [3,2,0,3,2], seed349 fit row182 key [3,3,0,2,3]; same targets chosen by source-only historical rule, no reselection. Each target F and O must have candidate lower >= delta; include at most two additional whole-box rows if not already present. No requirement to improve wrong region outside these targets.

Naive CP188 64/645 nnz bound would exceed 2.5M for full scope; exploit actual sparse support: at most 24 nonzeros/hinge (D_R 8, D_M 3, D_b 1, v_R 8, v_M 2, r 1, hinge 1). Main row <=371 (D_R 8, D_M 96, D_b 32, D_V 64, D_d 2, v_R 8, v_M 64, v_V 64, r 1, hinges 32). With <=32 hinges/obligation, <=1139 nnz/obligation. Conservative estimate double counts full existing CP192 matrix as base: S227 412034 + 1657*1139=2299357; S349 421365 + 1759*1139=2424866. Max added hinges 53024/56288. These estimates fit overall 2.5M ceiling for observed provisional counts, not proof of actual build, memory or solve time. Actual measured counts, shape, serialization/artifact cap 128 MiB and time must pass before solve. Proposed replace obsolete represented-192-specific added nnz cap 1034112 with derived structural bound (32*24+371)*actual obligation count, still enforce total 2.5M. This is a prospective design change to scope-specific bookkeeping, not relaxation of overall resource budget. If exact geometry grows beyond cap, report HOLD; do not coarsen, discard regions, increase budget or retry automatically. Inherit max 10s/LP, 95s scientific runner, 512 CE segments, CE chord error 1e-4, max 2 LPs total (one per seed), 2 candidates, no trajectory. Max 9984 logical forward rows for future execution unchanged; actual counters declared. Geometry preparation source-only, bounded separately in preflight, no scientific forward or solver; if not practical stop and report.

## 6. Self-QA and acceptance contract for future execution (NOT_RUN)

Within one research task, build exact lifted region roster from generator/anchor only, independently verify halfspace predicates, source coverage, positive/empty classification, support extrema, zero feasibility and CP192 coefficient parity. Frozen effective FP64 P may be represented as exact binary rationals for geometric predicates; do not conflate with mathematical softmax. Propagate arithmetic error / directed conservative enclosures for actual certificate and support; if sign or inclusion is ambiguous use exact/bounded predicates or HOLD. Area agreement alone is insufficient. No numerical tolerance that permits negative I for boundary regions or nonpositive actual floors; if actual postround cannot establish nonnegative conservative lower, classify unresolved, no all-domain PASS. Claims remain scoped to real-arithmetic sufficient bounds with numerical checks, not a formal guarantee for every FP64 rounded forward near a zero margin.

Exact anchor/target pins and CP180/CP185 preservation, same U,L (CP192 exact caps), same CE secondary, fixed target. Seal roster and matrix before solver. Technical gate: no observer reads, finite support, no dropped positive region, true zero preservation feasible, zero acquisition fails as expected, numerical and resource checks. One LP per seed; no replacement candidate on failure. Rounded D nonzero, exact caps, all region obligations, target F/O floors, existing point and retention conditions, independent static lower consistency, candidate seal before fresh observer. Use fresh salt distinct from historical panels; compare strict WC>=1,CW=0, K1/K2 retention 768/768 and certified bound consistency. Observer is separate diagnostic, never selection/tuning. Historical CP192 outputs are comparison evidence only. No new model evaluations now.

Results distinguish:
- PASS_SCOPED for nonzero acquisition with certified full anchor-correct source-region preservation (both seeds for joint witness), only within proven numerical scope.
- FAIL_SCOPED for observed CW or violated postround obligation, no automatic alternative selection.
- UNRESOLVED/HOLD when geometry, numeric proof, caps, timeout or sufficient-envelope feasibility prevents conclusion. No claim that architecture cannot learn/preserve. No guarantee outside F/O source support, no claim of arbitrary repeated-step lifelong learning.

## 7. Decision

Design is complete scoped; source-only sizing PASS, exact lifted coverage and coefficient feasibility NOT_RUN. No scientific lineage append: 83 IDs unchanged. Next sole action TRIA_K3_ANCHOR_CORRECT_SUBDOMAIN_PRESERVATION_FEASIBILITY_EXECUTION: implement the one-region uniform envelope, self-QA and run only under the above fixed contract and appropriate execution authorization. No additional independent-review round.
