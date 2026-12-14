# TRIA — nghiên cứu năng lực học liên tục

> **CP195 update (2026-12-14):** raw replica PASS_SCOPED — all 4,790 CP194 inventory paths covered by 721 verified Git paths and 4,069 verified release archive members. Distinct reviewer acceptance and merge remain pending; K3 locked. [Current custody disposition](governance/RAW_REPLICA_ACCEPTANCE_V01.md). CP194 statements below are historical.


**Recovery V01 · CP194 · PASS_SCOPED / FULL_CUSTODY_HOLD.** Nhánh phục hồi chưa merge main. Mục tiêu: nhận diện tri thức, bảo toàn chức năng, thu nhận tri thức mới; ba điều kiện cần chưa được chứng minh đủ.

| Điểm bắt đầu | Nội dung |
|---|---|
| [PROJECT_STATE.md](PROJECT_STATE.md) | Trạng thái và khóa admission |
| [ROADMAP.md](ROADMAP.md) | Thứ tự ưu tiên khoa học |
| [lineage.md](lineage.md) | 80 ID khoa học lịch sử, append-only |
| [knowledge/lineage_index_v01.json](knowledge/lineage_index_v01.json) | Chỉ mục định danh và nguồn |
| [Dòng thời gian](docs/RESEARCH_TIMELINE_V01.md) | Các mốc PRECODE → CP193/CP194 |
| [CP194](checkpoints/CP194.json) | Checkpoint quản trị |
| [B306 model manifest](models/B306_MANIFEST_V01.json) | 12 đường dẫn trọng số niêm phong |
| [Source publication manifest](evidence/recovery/source_publication_manifest_v01.json) | 706 tệp, 148 Python |
| [Full hash inventory](evidence/recovery/hash_partitions_v01/terminal.json) | 4.790 tệp, 15 phân đoạn |
| [Restore runbook](docs/RECOVERY_RESTORE_V01.md) | Khôi phục và giới hạn |
| [Governance](governance/RECOVERY_V01.md) | Các nghĩa vụ và HOLD |

Đường dẫn nguồn/evidence lịch sử giữ nguyên để không phá hash binding hoặc khả năng tái lập. Không chuyển file vật lý vào cấu trúc mới cho đến khi có kế hoạch tương thích. Source files root và src/ được ánh xạ bằng manifest. Không chạy model, LP, TRAIN/TEST hoặc K3 full-domain khi chưa có admission riêng.
