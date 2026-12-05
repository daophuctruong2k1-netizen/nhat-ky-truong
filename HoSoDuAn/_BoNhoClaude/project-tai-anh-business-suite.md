---
name: project-tai-anh-business-suite
description: "Cách agent tự tải ảnh lên Meta Business Suite — gài bẫy giữ input file Facebook dựng động rồi dùng file_upload"
metadata:
  type: project
---

Giải được 05/12/2026, 0đ. Trước đó agent không đăng được bài có ảnh vì nút "Thêm ảnh/video" mở hộp thoại Windows nằm ngoài trình duyệt.

Facebook **có** dựng `input[type=file]` thật nhưng giấu đi ngay. Gài bẫy `document.createElement` để giữ lại, gắn vào DOM, rồi `file_upload` với ref của nó. Trong 3 ô Facebook dựng, ô ảnh là ô có `multiple=true` và `accept` chứa `.jpg`.

Hai ràng buộc: ảnh **phải nằm trong thư mục phiên** (`Pictures\...`, không nhận Desktop) và **dưới 10 MB một lượt gọi**.

Kho ảnh để đăng: `Pictures\_vinex_tam\_anh_dang\` — 113 ảnh, bản chép của `Desktop\ANH QUA VINEX`.

Không chạy được, đừng thử lại: dán clipboard vào composer (Messenger thì được, composer không) · máy chủ ảnh cục bộ rồi fetch (CSP chặn) · upload ảnh chụp màn hình (mất nét, không dùng cho ảnh bán hàng).

**Why:** đây là cái chặn duy nhất khiến phòng VINEX không tự lên lịch đăng được; gỡ xong thì `vinex-lichdang` chạy trọn gói.

**How to apply:** quy trình 5 bước ở `Pictures\.claude\CachTaiAnhLen_BusinessSuite.md`, đã chép tóm tắt vào hồ sơ `vinex-lichdang`, `vinex-kiemduyet`, `vinex-anh`. Xem thêm [[feedback-agent-tu-duyet-bai]], [[project-vinex-lich-dang]].
