# Bàn giao reviewer độc lập — PRECODE v02

**Ngày 04/12/2026 · Từ Author đến reviewer độc lập · REVIEW PENDING · HOLD_EXECUTION**

Review thiết kế khoa học của [PRECODE v02](PRECODE_v02_VI.md) trên đúng tệp có SHA-256 **ff4977cdbeb3cc7d8099583965ea46f2479bc99d989ffbad6efc2c1ce9a25e41**. Bản này được bàn giao trong cuộc chat dưới dạng hai tệp. Biên nhận của reviewer và mọi phê duyệt thực thi vẫn đang chờ. Quyết định trong lượt này chỉ áp dụng cho chất lượng đặc tả. Không triển khai runner, tạo dữ liệu thí nghiệm, chạy mô hình, training, mở TEST hay sửa dự án nguồn.

## Nguồn đối chiếu và cách tái kiểm

Đầu vào là file đính kèm của [Đặc tả kiểm định AI](chatgpt-conversation://6b1294f9-4c14-83ec-8501-2ee26583e867), tên **Tri_thuc_nghien_cuu_AI_7_du_an_v03_Tru_cot(2).xlsx**, SHA-256 **e6968a13f4df1ad3162a32e5a6735c155955880fc8ec7b0f4675ace3ecfce2b5**. Nếu đường dẫn đính kèm tạm thời hết hạn, bản cục bộ đã kiểm hash là **C:/Users/minht/Downloads/Tri_thuc_nghien_cuu_AI_7_du_an_v03_Tru_cot.xlsx**. So mã hồ sơ cột B và locator cột L ở tab **Tri thức**. Các bài tham khảo bổ sung nằm ở tab **Trụ cột AI bổ sung**, cột J. Dùng bản workbook có hash trùng. Link và hash tại đây nhận dạng báo cáo hoặc biên nhận đã đọc; thực nghiệm gốc còn phụ thuộc chứng cứ thô và phạm vi từng dự án.

Các đường dẫn dưới đây dùng gốc **D:/WORK/RESEARCH**. Với mỗi tệp cục bộ, SHA-256 là hash lúc Author đọc. Đường dẫn trên máy khác có thể khác. So bằng tên, locator và hash trước khi xác nhận nội dung.

| Dự án | Tệp hoặc đoạn đã kiểm | SHA-256 hoặc mốc nguồn | Điều cần giữ khi phán quyết |
|---|---|---|---|
| Reflection-E2 | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/_evidents/reflection_e2_thinking_cm0/cm3_frozen_head_exact_information_bound_closeout_20261203/CM3_KNOWLEDGE_REGISTER_V2.md, dòng 28–30 | de15005954da9e036dddb906bbbfd78bbeb0464a95674a6fe85bdb2c21987f84 | Cận roster 0/80 của CM3-K08 là sự tồn tại ánh xạ không hạn chế. Kiểm cả ý nghĩa candidate-only 40/80. |
| Reflection-E2 | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/_evidents/reflection_e2_thinking_cm0/cm3_nmd_scientific_final_closeout_20261203/CM3_KNOWLEDGE_REGISTER_V3.md, dòng 14 | 1054739c3a99de509b9646afc23eec44570b78a0cdb6c7e936c044ab228ad176 | CM3-K17 giữ ranh giới giữa khả năng tồn tại, khả năng tiếp cận trong lớp hạn chế và cơ chế học được. |
| Reflection-E2 | C:/Users/minht/Downloads/REFLECTION_E2_SIX_LAYER_FUNCTIONAL_ATLAS_V01.md, §4 TMP causal transfer | 4d6a88c421ddca9a6252fe42a350d33a22410409dfcfb5b5a51ecac0e66607b4 | Chuyển tác động qua patch tại L3–L6 có phạm vi điều kiện frozen TMP. T06 còn cần thử thích nghi trên D1/D2. |
| CH-Mixer | SSM_Models/Hub_opt/CAUSAL_HUB_V5/Mixer/MIXER_ARCH_R2_SCIENTIFIC_CLOSEOUT_20261203_V01/SCIENTIFIC_CLOSEOUT.md, dòng 16–26 và 56 | 75b91965b09009532d5a95f385a21430e63edb76110f9f88af68735dfcc41ea9 | K04/K10, 0/18 điều kiện binding, 6.072 update hoàn tất. |
| RS-CPU | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/RS_GLC_LEARNING_UTILITY_CAUSAL_ASSAY_DISTINCT_DESIGN_REVIEW_V01.md, R2/R4/R5 | b86e30864627dfc799a9552fe06f75ee6372aa633f0e345b93e5c9021aea073a | Nhánh nguồn thật/giả và W0 phải phân xử hiệu quả học bằng hành vi. Số đo gradient riêng lẻ chỉ chẩn đoán. |
| RS-CPU | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/RS_GLC_LU_V03_NF_R1_IMPLEMENTATION_RECEIPT_20261204.json, trường T04, T05, execution_admitted, scientific_computation | 0678852587c3bb229b0b644b27251f3c9d032c8cbc9c0689b163ff57faf439f8 | Đọc khớp biên nhận được nêu trong chat nguồn. T04/T05 HOLD và chưa có phép assay được nghiệm thu từ receipt này. |
| Reflection-E2 MRS | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/MRS/docs/MRS_KNOWLEDGE_REGISTER_V0_4_R0_R3_CANONICAL.md, dòng 74, 78, 90 | c7e78279e1e3322cab52e30ce91e4d6e7caf1b6571b4583de8891ec594320554 | MRS-K27, K31, NEG22. Tính khả dụng của thông tin, dùng bởi hệ và ảnh hưởng nhân quả có giao thức riêng. |
| CH-EM v0.3.1 | SSM_Models/Elip/moph/docs/CH_EM_V031_PVB_TRAIN_ONLY_EXPOSURE_AND_HEADROOM_CLOSEOUT_20261202.md, dòng 5–8, 12–16, 21, 27 | 2e9b2dcae4259d9506d242af1d3e7950444147c0f847d167af30cae0d46e16cf | 12/16, syntax admission 0/16. Upper bound chỉ cân nhắc khả thi, headroom realized còn HOLD. |
| ICC | Nguồn GitHub F0.3, F0.4, F0.5 và C-KTR tại commit đã ghi. Các đoạn dẫn được đọc qua GitHub và so với nội dung cục bộ. | e309f520c6ef5227d635b15899591e9ee0bc7be0 | Kiểm CM29/CM44, LF08/LF29/LF41/LF46, DC31, KT10–KT12 bằng các locator kế tiếp. |
| Reflection-E3 | SSM_Models/Elip/moph/starfish_elip/reflection_starfish_ultra/_evidents/reflection_e3/E3_STATE_MEMORY_ROUTING_COMPOSITION_KNOWLEDGE_REGISTER_V01.md, dòng 69 và 86 | b5a2e4e942bd01317c92159d5d01c208cff1b517a6731c51991342e05b116b09 | Tách hợp đồng tiếp diễn, biên chọn đúng và lỗi downstream. |
| Reflection-E3 | SSM_Models/Elip/moph/docs/CH_EM_V031_SYSTEM_CAPABILITY_INTAKE_V01/reflection_e3/sources/E3_LEARNING_MECHANISM_KNOWLEDGE_REGISTER_V01.md, dòng 70 | 1d5a1c0fd74609aca6b7836262daf817a9eeca37d64057c84d4e24eac8918f56 | Bản sao intake và bản Downloads cùng hash. Tệp phát hành tại nơi lưu gốc E3 chưa được xác minh. |

Đoạn nguồn ICC đã xác minh trực tiếp. [CM29](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.3.md#L483), [CM44](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.3.md#L671), [LF08](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.4.md#L105), [LF29](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.4.md#L445), [LF41/LF46](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.4.md#L742-L747), [DC31](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/F0.5.md#L426), [KT10–KT12](https://github.com/minhtri22/icc/blob/e309f520c6ef5227d635b15899591e9ee0bc7be0/docs/ICC_C_KTR_SCIENTIFIC_SYNTHESIS_AND_KNOWLEDGE_REGISTER_V01_VI.md#L165-L181)

Phần chưa xác minh gồm dữ liệu thô của cả bảy dự án, toàn bộ link chat/private library ở cột nguồn, đường dẫn nguồn phát hành sổ E3 learning và nội dung bài AI/ML ngoài workbook. Reviewer có thể kiểm thêm nếu có quyền. Việc ghi HOLD ở đây bảo toàn ranh giới bằng chứng, không thay người giữ các gate của dự án nguồn.

## Các quyết định cần reviewer phân xử

| Nghĩa vụ | Phép kiểm độc lập ở mức tài liệu | Căn cứ giữ HOLD thiết kế hoặc yêu cầu sửa |
|---|---|---|
| R01 — Phiên bản và truy vết | Xác minh hash PRECODE và Excel. So đủ 11 mã, ô và đoạn nguồn. Đọc điều kiện phản ví dụ trong nguồn cho T01/T02/T04/T05. | Mã sai, dùng upper bound như số đo realized, dùng phép can thiệp frozen như chứng minh học/chuyển giao, hay nâng kết quả QA thành PASS trụ. |
| R02 — Công bằng kiến trúc | So A/B/C theo input, output, số tham số và quyền tiếp cận dữ liệu. Kiểm module C không được nhận biến ẩn vàng và B nhận đúng phần lịch sử được phép như A/C. Kiểm ablation đúng cùng giao diện. | Họ được lợi do tokenizer/nhãn giản lược, phần cứng, quyền tool hoặc một phần chi phí không được tính. |
| R03 — Dữ liệu, custody, oracle | So sơ đồ gán cụm và source/target, support/query. Yêu cầu danh sách schema/manifest và dạng biên nhận trước chạy. Kiểm các witness cặp, lớp nhãn, nhóm sai số, lỗi tool và ca một kênh không đủ thông tin. | Oracle dùng trường không khả dụng, scorer chặn lộ nhưng che lỗi raw, split có leakage, hoặc quyền/chủ giữ dữ liệu chưa rõ ở thời điểm đề nghị chạy. |
| R04 — Khả năng bác bỏ 11 trụ | Kiểm tính đầy đủ của baseline, ngưỡng tuyệt đối và hiệu ứng nhân quả. Kiểm đặc biệt T01 sham, T04 cùng hành động, T05 nhãn xáo, P06 drift, P07 lộ sentinel hiếm, P08 cặp lệch và P09 chấm môi trường. | Có thể đạt ngưỡng bằng shortcut, đạt trên vài seed được chọn sau, hoặc báo trung bình che một tầng bắt buộc. |
| R05 — Chuyển giao | So hai đích về bộ sinh, support và query. Kiểm các nhánh scratch, nguồn giả và nhánh thật có cùng ngân sách đích. Tính tay AUC, comparator tối thiểu, độ giữ nguồn và chi phí tại một quality floor. | Nhánh thật có thêm nhãn hoặc phơi nhiễm ngoài protocol, kết quả chỉ lặp một đích, hoặc chi phí thích nghi bị đánh đồng chi phí vòng đời. |
| R06 — Độ bất định và tài nguyên | Kiểm đơn vị bootstrap, multiplicity, hiệu lực cận rare-event, rediscovery trên DEV và khả năng đạt 224 core-hour. Kiểm 120 fit nguồn, 90 fit hậu huấn luyện, 2.160 lượt thích nghi dự kiến ở tầng 2, và 360 lượt thích nghi ở tầng 3. | Cỡ mẫu hiệu dụng, số lượt bootstrap, 4,8 core-hour/tổ hợp, máy hoặc công thức matched compute chưa đủ căn cứ. Giữ HOLD tính khả thi cho đến khi có dự toán đủ hoặc thiết kế kế nhiệm. |
| R07 — Quy tắc loại, chọn và xác nhận | Diễn tập trên bảng điểm giả, gồm một trụ FAIL, một trụ HOLD, hòa chi phí, hết ứng viên và TEST thất bại. Kiểm chỉ DEV có quyền xếp hạng và TEST chỉ mở khi có biên nhận khóa. | Quy tắc vẫn chọn khi không đủ điều kiện, hạ ngưỡng, thỏa hiệp giữa các trụ hoặc đổi ứng viên sau khi thấy TEST. |

Ba ca kiểm tay cho R07. Nếu A có R=7,0 đpt, B có R=5,5 đpt và khoảng ghép cặp cho A−B từ 1,2 đến 2,4 đpt, A được ưu tiên khi cả hai qua mọi gate. Nếu khoảng từ 0,2 đến 2,4 đpt, áp dụng phân xử chi phí. Nếu A trượt P08 và B/C còn HOLD, quyết định chọn vẫn ở HOLD. Các số này chỉ là ví dụ trên giấy.

## Biên nhận đề nghị

Người phản biện ghi tên, ngày, vai trò độc lập với Author, SHA-256 bản đã đọc, một phán quyết thiết kế và lý do cho từng R01–R07. Mỗi finding ghi mức độ, mục/ô hoặc đoạn nguồn, cách sai lệch có thể làm đổi kết luận và điều kiện đóng finding. Đính kèm danh sách nguồn chưa mở được, biên bản xung đột lợi ích nếu có, và các yêu cầu trước khi xét quyền thực thi.

| Phán quyết review | Nghĩa |
|---|---|
| ACCEPT_DESIGN_SCOPED | Thiết kế đủ để xem xét một hồ sơ xin phép tầng kế tiếp. Trạng thái khoa học của 11 trụ vẫn HOLD cho đến khi có bằng chứng. |
| REVISION_REQUIRED | Có lỗi thiết kế làm thay đổi khả năng bác bỏ, công bằng hoặc custody. Author công bố bản kế nhiệm với hash mới để reviewer đọc lại. |
| HOLD_EVIDENCE_OR_FEASIBILITY | Thiếu nguồn thiết yếu, bất định, dữ liệu, quyền, tài nguyên hoặc điều kiện người giữ TEST. Nêu đúng nghĩa vụ và kết quả phải có để mở HOLD. |

Biên nhận này không cấp quyền execution. Mọi phê duyệt sau review là hành động riêng. Bản bàn giao tại thời điểm phát hành vẫn **REVIEW PENDING · HOLD_EXECUTION**.
