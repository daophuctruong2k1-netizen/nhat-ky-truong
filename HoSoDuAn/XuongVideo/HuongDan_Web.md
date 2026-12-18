# Trang web Xưởng Video (chạy trên máy, 0đ)

Thay cho việc gõ lệnh trên Telegram. Cùng một lõi `xuong.js`, nên web và bot luôn khớp nhau: duyệt ở đâu cũng ghi vào `trangthai.json` của phim.

## Dùng thế nào
1. Bấm đúp **`C:\Users\Admin\Pictures\MoWeb_XuongVideo.bat`**.
2. Trình duyệt tự mở **http://127.0.0.1:7788**. Nếu trang báo lỗi, chờ 2 giây rồi bấm F5.
3. Xong việc thì **đóng cửa sổ đen** là tắt web.

Không cần n8n, không cần Telegram, không cần mạng. Web chỉ nghe trên máy này, người ngoài không vào được.

## Chế độ "Dán nhanh" (cách làm nhanh nhất)
Bấm nút **▶ Dán nhanh** ở trên cùng. Trang tự tìm clip chưa xong và dẫn anh qua 4 bước, mỗi lúc chỉ một việc:

1. **Tạo ảnh** — prompt ảnh **tự chép sẵn vào bộ nhớ tạm**, anh sang ChatGPT bấm Ctrl+V là xong. Trang hiện luôn những ảnh cần đính kèm, bấm vào ảnh là tải về.
2. **Duyệt ảnh** — xem ảnh vừa gửi, bấm Duyệt hoặc Làm lại.
3. **Tạo video** — prompt video tự chép sẵn, kèm nút tải ảnh K về để đưa lên Gemini.
4. **Duyệt video** — xem video, bấm Duyệt. Duyệt xong trang **tự nhảy sang clip tiếp theo**.

Ba cách đưa file vào, cách nào cũng được:
- **Ctrl+V**: chép ảnh trong ChatGPT rồi dán thẳng vào trang.
- **Kéo thả**: kéo file từ thư mục Tải xuống thả vào khung viền cam.
- **Bấm "Chọn file từ máy"**.

Nút **◀ Clip trước** và **Clip tiếp theo ▶** ở cuối để đi tới đi lui.

## Trang có gì
- **Chọn phim** ở góc trên trái. Đổi phim ở đây cũng đổi luôn phim đang chọn của bot Telegram.
- **Mỗi clip một thẻ**: ảnh K, mô tả cảnh, trạng thái ảnh và video (chưa có / chờ duyệt / đạt / làm lại).
- **Prompt**: hiện prompt ảnh và prompt video, mỗi cái có nút **Sao chép**, kèm đúng những ảnh cần đính kèm khi tạo ảnh.
- **Tải ảnh / Tải video**: chọn file vừa tải từ ChatGPT hoặc Gemini. Web lưu vào đúng thư mục phim, kiểm tra kỹ thuật video (cắt cảnh, máy trôi, có tiếng không), và hiện khung chuẩn cùng địa điểm để so.
- **Duyệt / Làm lại** cho ảnh và cho video.
- **Xem video** từng clip.
- **Ghép phần**: chọn phần, bấm Ghép. Ra bản đăng 1080×1920 có chuẩn âm lượng, xem ngay trên trang và tải về được.

## Khác gì bot Telegram
| | Web trên máy | Bot Telegram |
|---|---|---|
| Xem nhiều clip cùng lúc | Có | Không |
| Dùng từ điện thoại | Không | Có |
| Cần n8n chạy | Không | Có |

Hai cái dùng chung dữ liệu, nên xen kẽ thoải mái.

## Cho người sửa về sau
- Máy chủ: `XuongVideo\web.js`, giao diện: `XuongVideo\web\index.html`. Không dùng thư viện ngoài, không cài gì thêm.
- Đổi cổng: đặt biến môi trường `XUONG_WEB_PORT`.
- Web chỉ là lớp vỏ: mọi việc thật đều gọi `node xuong.js <ma_kq> <lệnh> ...` rồi đọc `_kq\<ma_kq>.json`. Thêm lệnh mới thì thêm vào `xuong.js` trước.
- Lệnh `dulieu` (thêm 14/11/2026) trả dữ liệu phim dạng JSON cho web, không ảnh hưởng bot.
- Chỉ cho đọc file nằm trong `XuongPhim`, đường dẫn đi ra ngoài bị chặn (đã thử, trả về 403).
- Đã thử 14/11/2026 trên phim Tap1: xem danh sách, lấy prompt, tải ảnh lên, duyệt, hiện ảnh. Chưa thử phần ghép qua web và chưa thử tải video lên qua web.
