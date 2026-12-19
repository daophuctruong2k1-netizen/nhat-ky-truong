---
name: project-kenh-youtube-chuyen-lang-viet
description: Kênh YouTube "Chuyện Làng Việt" — kênh riêng cho phim hoạt hình AI, tạo 18/12/2026
metadata:
  type: project
---

Anh Trương bảo tạo kênh YouTube riêng cho phim ngày **18/12/2026**, tách khỏi [[project-kenh-youtube-ky-su-luoi]] (trước đó 09/12 anh chốt gộp chung, nay đổi ý).

- **Tên kênh:** Chuyện Làng Việt
- **Tên người dùng:** @ChuyenLangVietTV (handle `@ChuyenLangViet` đã có người lấy)
- **ID:** UC3AkTECPkV9mWOWafWhSI9A
- **Tài khoản Google:** vangnhatminh868@gmail.com — cùng tài khoản với kênh "Nay Có Chuyện Gì" (KHÔNG phải vangnhatminh96; tài khoản 96 bị Google chặn 403 vì chưa nằm trong danh sách người thử của ứng dụng "KySuLuoi Dang Phim")

**Vì sao không đặt ở tài khoản daophuctruong2k1 (nơi có Kỹ Sư Lười):** tài khoản đó bị YouTube bắt xác minh danh tính (quay video 6 giây khuôn mặt, hoặc giấy tờ tuỳ thân) mới cho tạo thêm kênh. Muốn chuyển kênh sang đó thì anh phải tự làm bước xác minh.

- Mô tả kênh đã đăng 18/12/2026 (phim làng quê, mỗi tập trọn vẹn, ghi rõ dựng bằng AI và nhân vật hư cấu).
- **Chưa có:** ảnh đại diện (98×98 trở lên), ảnh biểu ngữ 2048×1152, chưa có video nào.
- Luật đăng vẫn giữ: Claude KHÔNG tự đăng, chỉ giao file + cap ([[feedback-khong-tu-dang-page]]); YouTube chỉ đăng bản trọn bộ sau khi xong hết các tập ([[feedback-youtube-doi-tron-bo]]).

## Luật đăng (anh Trương chốt 19/12/2026)
- Kênh này **chỉ đăng Shorts**. Shorts nay cho tối đa 3 phút.
- Phim dài hơn 3 phút thì **chia đôi**, mỗi phần nhắm 2:00–2:20. Phim dưới 3 phút để nguyên.
- Cắt bằng `ffmpeg -c copy` tại điểm chuyển cảnh — **không mã hoá lại**.
- **Đăng thẳng, KHÔNG hẹn giờ.** Trong cùng một phim: mỗi tập/phần cách nhau **5–10 phút**. Hết một phim sang phim khác: chờ **15–20 phút**.
- Thứ tự: Bát Đũa Chờ Con → Căn Nhà Chia Ba → Tiệm Vàng Cô Bảy → Gói Bánh Chưng Đầu Tiên → Người Ngoài → Chuyện Tết Quê Nhà → **Sổ Tang đăng cuối cùng**.
- File đã cắt sẵn: `Pictures\_SHORTS_ChuyenLangViet\` (22 Short, đánh số theo đúng thứ tự đăng).
- Đăng bằng `dangyoutube.py` với `"kenh": "chuyenlangviet"` ([[reference-cong-cu-dang-youtube]]); giấy phép riêng lấy bằng `xacthuc_chuyenlangviet.py` (cổng 8713) — anh Trương tự bấm Cho phép, Claude không bấm hộ.
