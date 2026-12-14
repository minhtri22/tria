# TRIA Knowledge Transfer K3 V01

## Vấn đề và phép thử

K3 yêu cầu B306 áp dụng bốn toán tử đã học cho cảm biến liên tục, với hai ngưỡng đầu vào 0,60 và 0,40. Phép thử bắt đầu từ CP161 với 47 ID tri thức và hai B306 đã đóng băng. Mỗi seed S227 và S349 có ba nhánh cùng kiến trúc 306 tham số, cùng dữ liệu K3 và cùng 128 bước Adam. Ba nhánh bắt đầu từ bản sao B306 kế thừa, khởi tạo mới và cùng khởi tạo mới đã học bài parity theo mã toán tử. Mỗi panel chấm K3, chấm parity và bảo toàn K1/K2 có 768 dòng riêng. Lượt huấn luyện K3 dùng 192 dòng có lặp.

Tiêu chí đã cố định trước khi chạy gồm ít nhất 95% K3 toàn panel và 90% trên từng toán tử, tăng ít nhất 5 điểm phần trăm từ mốc 0 để xác lập thu nhận mới, lợi thế theo tiêu chí đã định trước so với cả hai đối chứng, và bảo toàn toàn bộ panel K1/K2 tại các mốc 0, 8, 32, 64, 128. Đối chứng parity phải đạt ít nhất 98% trên panel riêng.

## Kết quả thực nghiệm

**JOINT_TRANSFER_NOT_ESTABLISHED.** Cả hai đối chứng parity đạt 768/768. Cả ba nhánh ở cả hai seed đều chưa chạm ngưỡng K3 tại bất kỳ mốc đo nào.

Mỗi ô là số dòng đạt trên 768 theo thứ tự mốc 0, 8, 32, 64, 128.

| Seed | K3 kế thừa B306 | K3 khởi tạo mới | K3 tiền huấn luyện parity | K1/K2 trên bản sao kế thừa |
| --- | --- | --- | --- | --- |
| 227 | 626 → 645 → 672 → 689 → 712 | 290 → 576 → 576 → 578 → 628 | 384 → 384 → 478 → 576 → 568 | 768 → 756 → 768 → 763 → 746 |
| 349 | 620 → 657 → 667 → 667 → 673 | 480 → 576 → 576 → 575 → 615 | 384 → 384 → 589 → 576 → 575 | 768 → 732 → 753 → 759 → 759 |

- S227 đạt 92,71% K3 ở bước 128. Lợi thế là 10,94 điểm phần trăm so với khởi tạo mới và 18,75 điểm so với parity. Toán tử có điểm thấp nhất đạt 168/192.
- S349 đạt 87,63%. Lợi thế tương ứng là 7,55 và 12,76 điểm phần trăm. Toán tử có điểm thấp nhất đạt 163/192.
- Hai bản sao đều đạt bảo toàn tuyệt đối trước cập nhật và cùng mất bảo toàn tại mốc 8. Biên định tuyến dương tại mọi mốc và toán tử. Biên logit âm hiện diện ở từng nhóm có sai lệch bảo toàn. Kết quả định vị lỗi ở đầu ra theo tiêu chí chấm, chưa xác lập nguyên nhân bên trong.

## Tự QA và truy xuất

- Ordinary Native Core `task_job_submit` trên Machine-1. Proxy `rjob_5d44396f151b55885167ee979cbc1661`, node job `job_ecb55954d03251ca73359fe0e339a31d`, terminal event 6694, exit 0, stderr trống. Một lượt thực nghiệm và 0 lần thử lại.
- SHA-256 mã `2bef539940212a49dd14ee8c968718e795513ac33e180079dc2498c203d79529` trùng bản thiết kế đã lưu trước phiên này. SHA-256 terminal `1d86b4e023e3b1b689697ca922e12e56275ac5375c3efc3dd5fe6424ddde2c7e` khớp stdout. Bằng chứng tại `diagnostics/TRIA_KNOWLEDGE_TRANSFER_K3_V01/`.
- Runner xác nhận hai trọng số gốc đúng SHA-256 trước và sau, panel không trùng hàng, soft forward khớp tham chiếu tại 32 dòng, dự đoán và trạng thái được đọc lại sau khi niêm phong, và hai cách chấm scalar/vector khớp nhau. Đã đối chiếu lại chỉ mục 42 khối, các SHA-256 chính, điểm theo toán tử, các điều kiện phán quyết và 8 chuỗi loss từ bằng chứng đã lưu.
- 1024 cập nhật, 196608 dòng tính gradient, 32256 dòng đánh giá, 0.891 giây theo đồng hồ runner. Không đọc hoặc chạy lại TEST CP154. Kiến trúc B306 giữ nguyên. Việc chấm K1/K2 dùng panel gần nhị phân mới.
- Job Ordinary không khai báo manifest qua API artifact. Bằng chứng đọc được trực tiếp trong task, kèm SHA-256. Lượt đọc QA sau chạy không chấm lại toàn bộ logits thô.

## Kết toán tri thức

- **KT-K01.** Ở bước 128, khởi tạo kế thừa B306 vượt cả hai đối chứng về độ chính xác K3, nhưng cả hai seed đều không đạt ngưỡng học K3 đã định. Đây là lợi thế điểm hữu hạn ở endpoint và giới hạn về mức thu nhận của giao thức V01.
- **KT-K02.** Cả hai bản sao kế thừa đạt 768/768 trước cập nhật và đã mất bảo toàn ở mốc 8. Biên định tuyến vẫn dương trên mọi nhóm tại mọi mốc, trong khi các nhóm mất bảo toàn có biên logit âm. Phán quyết về bảo toàn áp dụng cho các mốc quan sát.
- Kế thừa 47 mục tại CP161 và ghi thêm hai mục có phạm vi hẹp tại đây, tổng 49 mục trong lineage TRIA.

Phạm vi kết luận giới hạn ở hai seed, một bộ hiệu chỉnh, một bộ tối ưu và các mốc đã đo. Bài parity đơn giản hơn và lịch sử tiền huấn luyện khác B306. Thí nghiệm giữ cố định dữ liệu qua các bước, nên số bước quan sát không đo hiệu quả mẫu hoặc chi phí tính toán tổng thể.

## Vấn đề khoa học tiếp theo

Với cùng B306 và ngân sách cập nhật, ràng buộc bảo toàn chức năng K1/K2 trong khi học K3 có cho phép đạt đồng thời ngưỡng K3 và bảo toàn K1/K2 trên các panel mới hay không?

Giữ nguyên cặp B306 gốc. Phép đối chiếu tối thiểu cho vòng sau là một cặp nhánh cùng khởi tạo kế thừa, cùng roster mới và ngân sách, khác nhau ở ràng buộc bảo toàn chức năng. Kết quả V01 đã kết toán ở trên.
