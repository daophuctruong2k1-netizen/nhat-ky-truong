---
name: project-phong-agent-lam-phim
description: "Phòng agent Làm Phim (04/12/2026) — nhân bản kiến trúc VINEX cho mọi phim, cổng 7800, luật \"bàn với nhau\" trước khi duyệt"
metadata:
  node_type: memory
  type: project
  originSessionId: 64968b4e-32fb-4ce2-be17-a7ebcfdf2a41
  modified: 2026-12-04T09:33:06.053Z
---

Anh Trương giao 04/12/2026: dựng phòng agent riêng cho dự án làm phim (1 agent kịch bản, 1 làm ảnh, 1 làm video, 1 kiểm duyệt, 1 ghép), điều khiển qua app điện thoại dùng được cả 3G, giống [[project-vinex-lich-dang]] nhưng 5 agent này phải "bàn với nhau" trước khi trình anh duyệt.

Đã dựng xong (chưa thử việc thật): `C:\Users\Admin\Pictures\PhongAgent_LamPhim\` (clone server.js/chat.js/khoa.js/baocao.js/web từ VINEX_PhongAgent, cổng 7800 để chạy song song với VINEX 7799), 5 agent `.claude\agents\phim-*.md`, lệnh `/phim`, nguyên tắc `.claude\NguyenTac_LamPhim_PhongAgent.md`, launcher `MoPhongAgent_LamPhim.bat`. Quyền Mức C (tự sửa file + chạy ffmpeg) như VINEX. Mật khẩu ở `PhongAgent_LamPhim\MatKhau.txt`.

**Why:** đây là template dùng chung cho mọi phim sau này (không riêng một phim) — dữ liệu phim vẫn theo cấu trúc cũ `XuongPhim\<MaPhim>\` đã có từ dự án n8n trước.

**How to apply:** khi anh nhắc "phòng agent làm phim" hay "/phim", dùng đúng app này; đừng tạo lại từ đầu. Việc "phim-kiemduyet bàn với 3 agent kia qua tool Agent rồi mới báo anh duyệt" chưa được kiểm chứng trên việc thật — lần đầu dùng thật nên theo dõi kỹ xem luồng "bàn với nhau" có chạy đúng không, có thể cần sửa lại cách gọi.
