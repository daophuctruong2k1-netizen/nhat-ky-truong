---
name: feedback-truc-page-chi-tin-nhan
description: "Trực page VINEX chỉ trả lời tin nhắn Messenger, không trả lời bình luận; mọi câu trả lời phải kèm ảnh minh hoạ"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6462ab6e-6c42-4bca-b254-1f831bb2c961
  modified: 2026-12-05T07:15:13.993Z
---

Anh Trương chốt 05/12/2026, ba luật cho ca trực page VINEX:

1. **Chỉ trả lời tin nhắn Messenger.** Không trả lời bình luận dưới bài đăng, kể cả khi bình luận hỏi câu ngoài 8 câu FAQ. Thấy bình luận đáng chú ý thì ghi lại báo anh, không gõ lên bài.
2. **Mỗi câu trả lời khách phải kèm hình minh hoạ** — ảnh mẫu lấy từ `C:\Users\Admin\Pictures\_vinex_tam\catalog\` (file `SP<nn> - <Tên mẫu>.png`). Nhắc mẫu nào gửi ảnh mẫu đó; chưa biết khách hỏi mẫu nào thì vẫn gửi vài ảnh đúng tầm giá để khách chỉ vào.

3. **Chỉ trực khi anh Trương mở máy.** Lịch canh phải là session-only, sống theo phiên Claude đang mở; không tạo scheduled task Windows hay cron chạy ngầm. Phải đủ hai điều kiện: công tắc `truc.js` bật VÀ phiên đang mở.

**Why:** bình luận là nội dung công khai nên anh muốn tự quyết; còn khách nhắn tin mà chỉ nhận chữ thì khó hình dung hộp, chậm chốt đơn; và anh không muốn máy tự nhắn khách lúc anh không ngồi đó.

**How to apply:** trong ca trực (`truc.js xem` → DANG TRUC), chỉ mở tab Messenger của hộp thư. Trước khi gửi tin, tìm sẵn file ảnh mẫu trong catalog và đính kèm. Luật đầy đủ nằm ở mục 10 file `Pictures\.claude\NguyenTac_DangBai_VINEX.md`. Bảng tra tên mẫu → file ảnh → giá: `_vinex_tam\TraNhanh_AnhMau.md`. Xem thêm [[project-vinex-lich-dang]], [[feedback-fb-nut-gui-tin-nhan]].
