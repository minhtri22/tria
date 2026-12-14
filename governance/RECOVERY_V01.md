# TRIA_CANONICAL_REPOSITORY_RECOVERY_AND_SCIENTIFIC_KNOWLEDGE_SETTLEMENT_V01

Owner đã chấp thuận ngày 2026-12-14. Nhánh recovery kế thừa Stage0 A1 commit c17538e691d608d9c0f32582fc5d0a7b179deed8; main gốc 5d35d3fc76a1c9c16678ef94a51a6f60a4713b83 không thay đổi. Không rewrite history, không force push.

## Quy tắc
- Mã nguồn và báo cáo lịch sử giữ nguyên đường dẫn hoặc có ánh xạ rõ ràng; manifest ghi SHA-256 của byte gốc.
- Lineage chỉ ghi scientific findings, giữ nguyên ID, disposition, giới hạn. Lỗi kỹ thuật và hạ tầng tách riêng.
- Không đưa Git internals, token, credential, caches hay dữ liệu ngoài phạm vi vào GitHub.
- Evidence lớn: manifest không thay thế replica thật. Tách chứng cứ gốc và bản sao đã readback; không đánh dấu restore PASS nếu thiếu payload.
- Nghiệm thu độc lập trước merge main; không mở K3 full-domain trước admission riêng.

## Trạng thái kiểm kê
Job Ordinary Native Core rjob_f497e79cd2c3856f14a1d1a10741cc0a dừng tại giới hạn 55 giây (inventory deadline); chưa tạo manifest toàn bộ. Không retry. Danh mục cấp gốc và terminal qualification đã đọc trực tiếp, không phải full raw audit. Kết quả scientific không đổi.

## Acceptance gates
R01 inventory recursive + hashes; R02 exact source publication/readback; R03 unique 80 IDs source binding and scope; R04 evidence replica and model custody; R05 timeline + checkpoint mapping; R06 restore/reproducibility dry run (no model execution); R07 distinct acceptance; R08 merge. Tất cả chưa hoàn tất.
