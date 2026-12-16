# TRIA — Absolute target uplift and contribution-preserving curvature compatibility
**Operation:** `TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION` (continued)
**CP221 → CP222 | 2026-12-16 | Research Author Self-QA**

## 1. Kế thừa và phạm vi
CP221 `26fa2ee3b5488280ee94a619684aae8a83f95860`, 128 scientific knowledge IDs, exact lineage blob `f4cbee3d4090e5a2805937a707f849cd41c3019f`. Bảo toàn sáu exclusion certificates, CP216 envelope, 79/96 coupling certificates, CP218 compensation, CP219 alignment, CP220 actual anchor budgets và CP221 contribution-preserving curvature. Kiểm tra năm source pins (CP216 S349, CP217, CP221 unit records, terminal và QA). Không tìm thêm curvature intervals, directions, triangles, displacement radii. Không thực thi model hoặc sinh candidate.

Phạm vi mới: fixed S349 anchor routing, T0_00 và 456 negative witnesses (312 strict protected representatives, 144 label-0 q3 references). Ba nhóm kế thừa: alternatives {7,24}; all contribution-nondecreasing {7,24,31}; all eight inactive negative-readout units {6,7,10,20,24,27,30,31}. Để chứng minh điều kiện cần mạnh hơn, cho phép đồng thời mọi symbolic nonnegative offset của nhóm với điều kiện target activation vẫn bằng zero, không giới hạn bởi certified intervals của CP221, không áp actual caps, bỏ qua positive reference constraints trong cận trên này. Đây là outer relaxation để chứng minh bất khả thi, không phải cho phép thay đổi caps hoặc thiết kế update. Không chọn endpoint hoặc bất kỳ offset nào để thực thi.

## 2. Absolute deficit và relief upper
Sealed target anchor interval:
    [-.31217110246871593, -.3121711019839327] (approx).
Với δ=10^-6, target cần ít nhất:
    D = δ − upper(g0(T)) = 312172101983932678849836/10^24.

Đối với anchor-negative unit j, a_j=−c_j>0 và z_j(T)<0. Grant 0≤τ_j≤−z_j(T). Với negative witness X, relief (logit reduction) là
    L_j(X)=a_j([z_j(X)+τ_j]_+−[z_j(X)]_+).
ReLU increment không giảm theo z và τ khi τ≥0. Vì vậy cận trên rigorous lấy readout upper, preactivation upper của witness và τ upper=−lower(z_j(T)). L(X)=Σ L_j(X), L(T)=0. Tổng các upper là outer bound, không khẳng định extrema đồng thời đạt được. Với negative reference slack m_X=−g0(X)−G_X; protected dùng G=0 và strict inequality. Nếu chỉ có relief và common bias b, target yêu cầu b≥δ−g0(T), negative witness yêu cầu b≤m_X+L(X) (strict < cho protected). So sánh upper của RHS với lower D chứng minh exclusion.

## 3. Kết quả: common bias không hoàn tất acquisition
| Group | Limiting witness | Common bias upper | Residual relative uplift lower | Strict? |
|---|---|---:|---:|---|
|7,24|B44525|.0009871865537798447|.311184915430152834|Yes|
|7,24,31|B44525|.0009871865537798447|.311184915430152834|Yes|
|all eight|R734|.036883384743424694|.275288717240507985|No|

B44525: cả ba units 7,24,31 không thể activate tại witness này nếu target vẫn inactive. Relief upper =0. Near-boundary protected negative margin upper slack ~.0009871865537798447. Vì vậy thêm unit31 vào alternatives không giải quyết decisive obstruction. Đối với relaxed all-eight case, B44525 không còn là witness quyết định; R734 vẫn chỉ nhận relief từ units 24,31. R734 anchor slack upper ~.0003184364527167454, relief upper ~.03656494829070795. B43558 cũng có residual gap ~.2750610871225912. Không khẳng định relief bound là giá trị thực tế hoặc đủ để bảo toàn tất cả references.

## 4. Loại shared bias và định vị scientific gap
Đặt chính xác g(X)=g0(X)−L(X)+b+E(X). E là toàn bộ thay đổi nonbias còn lại sau khi trừ phần offset relief đã định nghĩa. Với một actual native reorganization có tương tác phi tuyến, E chứa cả interaction terms; không xem E(T), E(X) hoặc L là các biến lựa chọn độc lập. Từ target và negative obligations, loại b:
    protected B: E(T)−E(B)>δ−g0(T)+g0(B)−L(B);
    reference R: E(T)−E(R)≥δ−g0(T)+g0(R)+G_R−L(R).
Cận dưới nghiêm ngặt với protected vẫn đúng sau khi thay source margin và relief bởi conservative endpoints. Positive-reference constraints và các target/protected obligations khác vẫn phải giữ trong mọi actual realization. Cận residual không phải cận displacement radius.

| Group | Protected residual gaps >0 | Negative-reference residual gaps >0 |
|---|---:|---:|
|7,24|37|5|
|7,24,31|37|5|
|all eight|18|5|

Do đó ngay cả outer relaxation all-eight và unrestricted common bias không đủ để hoàn thành target. Cần additional differential functional change không triệt tiêu bởi common bias. Đây là nghĩa vụ cần thiết, không phải proof rằng B306 không thể thực hiện nó. CP221 đã chứng minh có thể hình thành curvature mà không mất inherited contribution trong restricted family; CP222 chứng minh sự hình thành đó không tự động kéo theo absolute acquisition. Không có native state nào mới được thử. Không xác lập mandatory loss của units 2/9/31 trong general reorganization.

## 5. Author Self-QA và kết toán
[Source](TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_ABSOLUTE_UPLIFT_COMPATIBILITY_V01.js), [witness inequalities](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_ABSOLUTE_UPLIFT_COMPATIBILITY_V01/witness_inequalities.json), [terminal](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_ABSOLUTE_UPLIFT_COMPATIBILITY_V01/terminal.json), [QA](diagnostics/TRIA_K3_ACS_HEAD_DISPLACEMENT_RETENTION_NECESSARY_CONDITION_ADJUDICATION_ABSOLUTE_UPLIFT_COMPATIBILITY_V01/arithmetic_self_qa_v01.json). Kiểm tra riêng theo piecewise ReLU increment identity và exact integer arithmetic: 5 source pins, 13 offset-domain bindings, 1368 witness inequalities, 5928 component bounds, 3 group summaries. Kế thừa CP216/217 anchor preactivations và CP221 readouts; không replay các analysis đã hoàn thành. Không có LP/model forward/updates/candidates/actual cap changes/architecture changes.

ACS-K46 — FAIL_SCOPED: At fixed S349 anchor routing, even granting simultaneous nonnegative uniform offsets for CP221 units 7/24 or 7/24/31 up to their actual target-inactive limits (an outer relaxation of the certified intervals, without enforcing parameter caps or positive-reference floors), a common output bias cannot complete absolute T0_00 acquisition and negative retention. B44525 remains inactive in all granted units and receives zero relief; common bias must be strictly below certified upper .0009871865537798447, while target uplift must be at least .312172101983932678849836. Even granting all eight CP221 common-inactive negative-readout units {6,7,10,20,24,27,30,31} together under the same target-inactive condition, R734 receives at most .03656494829070795 relief, only from units 24 and 31, giving necessary common bias upper .036883384743424693706140. These exclusions hold for all narrower certified offset subsets; no actual offset or parameter vector selected. They do not exclude general joint native head reorganization.

ACS-K47 — PASS_SCOPED: Eliminate common bias exactly for fixed-anchor S349 offset-relief decomposition g(X)=g0(X)−L(X)+b+E(X), L(T0_00)=0, where L is the nonnegative logit relief of the granted inactive-unit offsets, and E is the residual output change from all other nonbias changes (not independent free variables). For every protected negative B require E(T)−E(B)>δ−g0(T)+g0(B)−L(B); for negative reference R require E(T)−E(R)≥δ−g0(T)+g0(R)+G_R−L(R). Certified necessary residual relative uplift is strictly greater than 311184915430152834171991/10^24 at B44525 for alternatives 7/24 or 7/24/31; even the relaxed all-eight grant requires ≥275288717240507985143696/10^24 at R734. 456 distinct negative witnesses, 1368 group rows, 5928 component relief bounds; positive necessary residual at 37 protected+5 references in either smaller group and 18 protected+5 references in all-eight relaxation. This localizes the remaining absolute-functional compatibility gap without equating curvature with acquisition. Actual simultaneous residual realizability, other targets, full-domain retention and global architecture capacity remain unresolved; existing evidence does not settle them. End the present analytic extension at this scoped settlement rather than mechanically expand supports or radii.

128+2=130. Kết toán scientific extension CP221→CP222: BIAS_ONLY_COMPLETION_AFTER_CURVATURE = FAIL_SCOPED; RESIDUAL_RELATIVE_UPLIFT_NECESSITY = PASS_SCOPED; GENERAL_NATIVE_SIMULTANEOUS_REALIZATION = UNRESOLVED. Current operation retains all results; do not automatically open another necessary-bound analysis. Evidence available does not prove a jointly realizable state or universal impossibility. S227, other targets, full-domain retention, and capacity outside existing exclusions remain unresolved. K3 remains OPEN; no new execution or learning mechanism admitted.
