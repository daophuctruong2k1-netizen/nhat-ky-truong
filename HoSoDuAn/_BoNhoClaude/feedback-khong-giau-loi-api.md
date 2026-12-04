---
name: feedback-khong-giau-loi-api
description: "Script gọi API phải xoá file kết quả trước khi gọi và báo lỗi rõ, đừng >/dev/null"
metadata:
  node_type: memory
  type: feedback
  originSessionId: cd87813f-9eb1-4157-8c09-5a3e0a6c0e24
  modified: 2026-12-03T15:20:21.622Z
---

Khi viết script gọi API (Gemini, hay bất cứ dịch vụ nào) rồi đọc kết quả từ file: **xoá file kết quả trước khi gọi, in rõ lỗi, thoát mã khác 0 khi thất bại.** Không bao giờ đẩy phần báo lỗi vào `>/dev/null`.

**Why:** 03/12/2026, khi bóc băng cuộc họp Zoom VINEX, Gemini trả 503/429 nên script không ghi đè `out.txt`. Claude đọc lại file cũ, tưởng bản ghi tiếng bị lặp, rồi đi sửa nhầm phần ghi âm trong trình duyệt gần 30 phút. Lỗi thật chỉ là script giấu lỗi.

**How to apply:** trong script: `if out.exists(): out.unlink()` ngay đầu; mỗi lần thử in `OK <model>` hoặc `FAIL <model> <lỗi>`; hết cách thì `sys.exit(1)`. Khi thấy hai lần chạy ra kết quả giống hệt nhau một cách bất thường, nghi ngờ file cũ trước khi nghi ngờ dữ liệu.

Thêm: Gemini **bịa** ra nội dung dài khi đoạn audio quá ngắn hoặc gần như im lặng — luôn đối chiếu độ dài file với lượng chữ trả về trước khi tin. Xem [[project-vinex-tet-2027]].
