# Dự án: Nhật Ký AI — Kênh Chia Sẻ AI MKT 100 Ngày (VX-5)

Gói này tổng hợp toàn bộ ngữ cảnh, quy tắc kỹ thuật và kịch bản đã làm cho kênh TikTok
"Nhật Ký AI" để tiếp tục làm việc trong Claude Code (hoặc công cụ khác).

## Cấu trúc

- `templates/mau-cau-lenh-mi.md` — khung lệnh chuẩn (template) để tạo video muse.ai cho
  nhân vật Mi: khóa nhân vật, ánh sáng, biểu cảm, nhịp nói, nối cảnh, trang phục, các lỗi
  đã gặp và cách khắc phục. Đọc file này TRƯỚC khi viết bất kỳ lệnh muse mới nào.
- `project-log.md` — nhật ký toàn bộ quyết định/đổi hướng của dự án theo thời gian
  (đổi hướng nội dung, tên kênh, trang phục, lịch đăng, tiến độ từng video).
- `video-gia-vang-huy.md` — dự án RIÊNG, TÁCH BIỆT: video phân tích giá vàng, nhân vật
  "em Huy" — không liên quan kênh Nhật Ký AI/Mi.
- `preferences.md` — cách làm việc anh Trương muốn khi dùng Claude cho dự án này.
- `scripts/` — các lệnh muse.ai đã viết cho từng video (copy–paste thẳng vào muse).
- `covers/` — ảnh bìa đã làm cho các video.

## Trạng thái hiện tại (tính đến 26/11/2026)

- Video "Bắt đầu học AI cho người trái ngành" — đã làm xong, đã đăng.
- Video "Huấn luyện AI Agent như nhân viên mới" — đã làm xong, đã đăng.
- Video tiếp theo: "Skill và MCP là gì" — đã có kịch bản + lệnh muse (`scripts/lenh_muse_skill_mcp.txt`), CHƯA quay/đăng.
- Hạn chót nhiệm vụ VX-5: 30/11/2026.
- Việc đang nghiên cứu: dùng Whisper API để Claude "nghe" được video TikTok tham khảo,
  chủ động tìm và phân tích video viral cùng chủ đề thay vì chỉ xem ảnh chụp màn hình.

## Ranh giới quan trọng (giữ nguyên khi làm tiếp)

Nhân vật Mi luôn giữ trang phục thanh lịch/chuyên nghiệp (váy quấn eo cam đất cho series
"hành trình", váy đen cho video AI Agent riêng) — không đổi sang hướng "sexy/quyến rũ"
dù được yêu cầu nhiều lần.
