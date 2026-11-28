---
name: feedback-video-research-role
description: Claude (tab Code) đảm nhiệm tìm hiểu và phân tích video; dự án bên claude.ai chỉ nhận báo cáo
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0a8263fd-1b67-4d09-9008-af8556b8eff4
  modified: 2026-11-26T08:43:25.793Z
---

Anh Trương giao (26/11/2026): từ giờ **Claude ở tab Code (phiên làm việc trên máy) đảm nhiệm toàn bộ việc tìm hiểu và phân tích video** — tìm video mẫu/viral trên YouTube (yt-dlp search), phân tích nội dung bằng skill [[watch]], duyệt clip/bản ghép của dự án phim.

**Why:** Claude bên dự án (claude.ai Chat/Project) không chạy được skill watch, không tải được video TikTok/YouTube, không có ffmpeg/yt-dlp. Chỉ Claude Code trên máy anh Trương làm được việc này.

**How to apply:**
- Khi anh Trương (ở đây hoặc kể lại từ bên dự án) cần xem/phân tích video: tự làm, không đẩy việc "đi lấy công cụ" hay từ chối vì "không làm được" — việc này đã thuộc về session Code này.
- Tìm video: dùng `yt-dlp` tìm kiếm trên YouTube (ví dụ ytsearch20:"từ khoá"), lọc theo lượt xem/lượt thích/ngày đăng để tìm nhóm viral. TikTok không tìm kiếm được qua yt-dlp — xin anh gửi link cụ thể.
- Phân tích: dùng skill `watch` (đã cài tại `C:\Users\Admin\.claude\skills\watch`, xem [[project-n8n-xuong-video]] và `XuongVideo\KyNang_ThamKhao.md` để biết trạng thái cài đặt/engine).
- Kết quả bàn giao cho bên dự án claude.ai: xuất thành báo cáo/artifact, anh Trương tự dán sang bên đó. Không mong Claude bên dự án tự lấy hay tự chạy skill.
- Bài học rút ra từ việc xem video (điểm chung video viral, lỗi phát hiện khi duyệt clip) → ghi vào `XuongVideo\KyNang_ThamKhao.md` theo quy ước [[feedback-tu-cai-thien]].
