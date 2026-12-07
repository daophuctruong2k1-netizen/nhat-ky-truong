---
name: project-phong-agent-day-ai
description: "Phòng Agent 22 nhân sự chạy ẩn theo lịch ở C:\\PhongAgent cho kênh dạy AI (tên kênh chưa đặt), dựng 07/12/2026"
metadata:
  node_type: memory
  type: project
  originSessionId: 470aadeb-cb97-43db-ac1f-84612f78781c
  modified: 2026-12-07T08:18:57.578Z
---

Dựng 07/12/2026 tại `C:\PhongAgent` — văn phòng 22 agent Claude Code chạy ẩn theo Task Scheduler, làm nội dung và chăm khách cho một kênh dạy người Việt dùng AI miễn phí. Khác với [[project-phong-agent-lam-phim]] và phòng VINEX (web app + chat), phòng này chạy hoàn toàn tự động bằng `claude -p` theo lịch, không có người duyệt.

**Anh Trương chọn 07/12/2026:** kênh mới (tên điền sau vào `du-lieu/cai-dat.json`), **tự đăng 100% không chờ duyệt** (uỷ quyền ghi ở `du-lieu/uy-quyen.md`), HeyGen bản **miễn phí** (sẽ cạn lượt nhanh — hết lượt thì dừng khâu video và báo, không làm video tĩnh).

**Why:** anh muốn một hệ thống chạy một mình, không phải trả lời duyệt từng bài như phòng VINEX.

**How to apply:** trần an toàn nằm cứng trong `cong-cu/chot-quota.py` (5 Reel, 8 bài fanpage, 5 TikTok, 20 bình luận hội nhóm, 40 tin Zalo, chỉ 07:00–22:00) — agent chạy ẩn không sửa được. Cầu dao tắt: tạo `du-lieu/TAM-DUNG.txt`. Prompt phải đi qua **stdin**, không qua đối số dòng lệnh (PowerShell tách chuỗi nhiều dòng thành nhiều đối số). Thư mục chưa "tin cậy" thì Claude bỏ qua cả allow lẫn deny trong `.claude/settings.json` — nên `CHAY-AN.ps1` truyền `--allowedTools` và `--disallowedTools` theo dòng lệnh.

Trang giám sát riêng tư (5 tab + văn phòng 3D): https://claude.ai/artifact/SWSjYTi1M6K5KhuU2TbB3W — máy đẩy dữ liệu bằng lượt `day-trang` (db_write vào `trang_thai/hien_tai`).

Hướng dẫn cho anh: `C:\PhongAgent\BAT-DAU.md`. Bài kiểm tra an toàn: `python cong-cu\kiem-tra.py` (35 bài).
