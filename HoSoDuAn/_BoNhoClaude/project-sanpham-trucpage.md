---
name: project-sanpham-trucpage
description: "Phần mềm trực page bán cho khách — thiết kế đã duyệt 07/12/2026, đang dựng demo trong Pictures\\SanPham_TrucPage"
metadata:
  node_type: memory
  type: project
  originSessionId: e3492c8c-32ce-4bc4-a5c9-b539767c915c
  modified: 2026-12-07T10:23:51.991Z
---

Anh Trương đóng gói quy trình trực page VINEX thành **phần mềm bán cho chủ shop khác**. Thiết kế ở `C:\Users\Admin\Pictures\SanPham_TrucPage\ThietKe.md`, anh duyệt 07/12/2026. Kế hoạch 8 bước ở `KeHoach_Demo.md`.

Anh đã chốt:
- **Bán phần mềm khách tự dùng** (không phải dịch vụ tháng mình giữ quyền page).
- Gói: trực tin nhắn + bình luận + lên lịch đăng + viết cap. **Không làm ảnh** — khách có ảnh sẵn.
- Khách nạp tài liệu sản phẩm bằng cách **phần mềm hỏi qua chat**, không bắt khách điền form.
- Tiền: **mình có máy chủ, khách trả khoản mua ban đầu + phí tháng**. Đề xuất 3 triệu + 900.000đ/tháng, giá vốn ~300.000đ/khách/tháng.
- **Làm demo trước, gửi giấy tờ công ty sau** khi có khách thật cần thương mại. Anh có công ty.

Ba cửa ải Meta khi bán thật (demo trên page của chính anh thì không cần): xác minh doanh nghiệp → Tech Provider → App Review. Dự kiến 4–8 tuần, 0đ.

Demo chạy 0đ vì gọi `claude -p` (ăn vào gói Claude anh đã trả) + `cloudflared` có sẵn + máy anh ở nhà. Phí API chỉ phát sinh khi bán thật.

Phiên này tuyệt đối không đụng VINEX đang chạy: không mở Business Suite, không sửa 12 agent trong `.claude\agents\`. Xem [[project-vinex-lich-dang]].
