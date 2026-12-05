---
name: project-n8n-xuong-video
description: n8n đã gỡ 05/12/2026 — thay bằng trang web Xưởng Video và 2 phòng agent
metadata:
  node_type: memory
  type: project
  originSessionId: 3812c53c-e2f7-4a9c-ac5f-52bf32635a0a
  modified: 2026-12-05T09:05:34.288Z
---

n8n (bản cài `%LOCALAPPDATA%\n8n_npm`, 1,9 GB) đã được gỡ ngày 05/12/2026 khi dọn ổ cứng, anh Trương duyệt. Các file `CaiDatN8N.bat`, `CaiN8N_KhongAdmin.bat`, `ChayN8N.bat`, `ChayN8N_Node22.bat`, `SuaNode22.bat` trong `Pictures` cũng đã xoá.

Còn giữ: `C:\Users\Admin\.n8n` (6 MB — workflow + credential token Telegram bot @XuongVideoAI_bot) và Node 22 portable `%LOCALAPPDATA%\node22` (95 MB).

**Vì sao:** từ tháng 11/2026 n8n không còn được dùng — trang web Xưởng Video (`MoWeb_XuongVideo.bat`, cổng 7788) và 2 phòng agent (VINEX cổng 7799, Làm Phim cổng 7800) đã thay toàn bộ vai trò của nó.

**How to apply:** đừng đề xuất chạy `ChayN8N_Node22.bat` hay lệnh n8n nữa. Nếu anh Trương muốn dùng lại, cài lại n8n bằng npm với Node 22 portable (vẫn còn trên máy). Xem [[project-phong-agent-lam-phim]].
