---
name: project-nhat-ky-ai
description: "Dự án TikTok \"Nhật Ký AI\" (Mi, muse.ai) — nhiệm vụ công ty VX-5, hạn 30/11/2026"
metadata:
  node_type: memory
  type: project
  originSessionId: 0a8263fd-1b67-4d09-9008-af8556b8eff4
  modified: 2026-11-28T02:09:32.788Z
---

Kênh TikTok **"Nhật Ký AI"** (aliases: Hành trình 100 ngày xây kênh bằng AI, 100 Ngày Cùng AI, AI Cho Người Bận, Trương Thử AI) — nhiệm vụ công ty mã **VX-5** ("Kênh Chia Sẻ AI MKT 100 Ngày"), ưu tiên cao, **hạn chót 30/11/2026**. Hồ sơ gốc: `C:\Users\Admin\Downloads\nhat-ky-ai-project.zip`, đã giải nén vào `C:\Users\Admin\Pictures\nhat-ky-ai-project\nhat-ky-ai-project\` (26/11/2026).

**Nhân vật chủ kênh "Mi"** (nữ, host, dựng bằng muse.ai — giọng nói + khớp khẩu hình tạo trực tiếp, không cần ElevenLabs riêng):
- **CẬP NHẬT 26/11/2026 (quy tắc mới, thay cho "chuẩn series"):** anh Trương quyết định cả **trang phục lẫn bối cảnh của Mi đổi theo từng video**, không khoá cố định vào 1 bộ "hành trình" (cam đất) nữa. Mỗi video mới, hỏi/chốt rõ trang phục + bối cảnh riêng trước khi viết lệnh muse.
- Bộ "hành trình" (váy quấn eo cam đất, bối cảnh góc làm việc ấm cúng) và bộ "học AI" (blazer navy + studio hiện đại) là các bộ ĐÃ DÙNG trước đó, có thể tái dùng làm gợi ý nhưng không bắt buộc.
- **Ranh giới cứng, giữ nguyên dù đổi trang phục/bối cảnh, dù bị yêu cầu nhiều lần:** luôn thanh lịch/chuyên nghiệp, KHÔNG đổi hướng "sexy/quyến rũ".
- Giọng: nữ miền Bắc, nhẹ nhàng có năng lượng, một giọng xuyên suốt mọi clip.
- Khung lệnh muse chuẩn, lỗi thường gặp & cách khắc phục: `templates/mau-cau-lenh-mi.md` trong gói trên — đọc trước khi viết lệnh muse mới (khóa camera/nhân vật, ánh sáng lấy Clip 1 làm chuẩn, nhịp nói ngắn vì muse render ngắn hơn ~25% so với thời lượng xin, hậu kỳ loudnorm + luôn ép `-ar 48000`).

**Dự án tách biệt trong cùng gói, KHÔNG thuộc kênh Mi:** video phân tích giá vàng, host "em Huy" (dựng từ ảnh thật anh Trương, nam miền Bắc, áo polo, bối cảnh phòng làm việc) — xem `video-gia-vang-huy.md`.

**Trạng thái (28/11/2026):** 3 video đã đăng (Bắt đầu học AI cho người trái ngành; Huấn luyện AI Agent như nhân viên mới; Web nhà hàng Than Hồng - AI cho DN nhỏ, tông điện ảnh). Video "Skill và MCP là gì" (bản v2, tông điện ảnh studio tương lai, 10 clip, xem `scripts/lenh_muse_skill_mcp_v2.txt`) — **hoàn tất, đã duyệt, sẵn sàng đăng**. File cuối cùng: `mi-skillmcp-v11-final.mp4` (Desktop, 90.95s) — 10 giây đầu bản gốc ghép nguyên (không cắt theo điểm khớp, vì không trùng nội dung) + toàn bộ thân video đã dựng Video Studio (phụ đề/nhạc/zoom), đã dọn sạch hết các khung chớp cảnh lỗi (~0.1-0.3s mỗi lần, dò bằng cách trích từng khung hình thật).

**Hướng nghiên cứu mới (26/11/2026, trùng với [[feedback-video-research-role]]):** anh Trương muốn Claude tự tìm và phân tích video viral cùng chủ đề (vốn định dùng Whisper API nghe audio) — việc này nay đã có cách làm 0đ hơn qua skill `watch` đã cài sẵn (`C:\Users\Admin\.claude\skills\watch`), không cần tự chế pipeline Whisper riêng cho dự án này.

**Cách làm việc riêng cho dự án này** (`preferences.md`): gửi lệnh muse/kịch bản dạng text thẳng trong chat để anh copy, không kèm file; khi gửi lệnh muse, chỉ gửi đúng phần lệnh dán vào muse, không gộp chung hậu kỳ/ghi chú vào cùng khối.

**Công cụ "Video Studio"** (web tự: chép lời → cắt khoảng lặng → phụ đề chạy chữ → zoom nhấn → nhạc nền → xuất 1080×1920). Anh gọi "mở studio"/"mở edit" là lệnh bật công cụ này. Server nằm ở `C:\Users\Admin\AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\scratch-workspaces\213169e5-9cd9-4c84-9a3e-67a7d1290d25\adc78c24-8f59-4987-a332-1c6937ad1c7f\scratch-2026-11-21-62dd64\video-studio\server.py` — thư mục scratch của 1 phiên Claude Code cũ (27/11/2026 từng phải dò lại bằng PowerShell `Get-ChildItem -Recurse -Filter server.py` vì mất dấu vết), nên thư mục này có thể biến mất khi dọn máy; nếu `cd` vào đó báo lỗi, dò lại bằng lệnh PowerShell trên. Bật bằng: `cd <thư mục trên> && python server.py` (chạy nền), rồi mở `http://localhost:8765`.
