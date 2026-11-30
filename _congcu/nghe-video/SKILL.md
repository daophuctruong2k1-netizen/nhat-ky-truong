---
name: nghe-video
description: Nghe video hoặc audio ra chữ (transcript) tiếng Việt, chạy hoàn toàn trên máy, không tốn phí. Dùng khi anh Trương gửi link TikTok/YouTube hoặc file video/audio trên máy và muốn biết nội dung nói gì, phân tích hook, cấu trúc, hoặc so lời thoại thật với kịch bản. Cũng dùng khi cần tìm hiểu vì sao một video cùng chủ đề lên view.
---

# Nghe video ra chữ

Công cụ nghe chạy trên máy bằng `faster-whisper`, không gọi API trả phí.

## Cách dùng

Từ link (TikTok, YouTube, Facebook…) — tải về trước rồi nghe:

```
cd C:\Users\Admin\Documents\github-backup\_nghe-video
yt-dlp -o "tai-ve.%(ext)s" "<LINK>"
python -I nghe.py "tai-ve.mp4" "ket-qua.txt"
```

Từ file có sẵn trên máy:

```
cd C:\Users\Admin\Documents\github-backup\_nghe-video
python -I nghe.py "C:/duong/dan/video.mp4" "ket-qua.txt"
```

Tham số thứ 3 là ngôn ngữ, mặc định `vi`. Ví dụ video tiếng Anh: thêm `en`.

Kết quả là file text có dấu thời gian từng câu, dạng `[00:05] Chào mọi người!`.

## Ba cái bẫy đã gặp — đừng mất thời gian lại

1. **Phải chạy từ thư mục có đường dẫn ngắn.** Thư mục tạm của phiên Claude dài hơn giới hạn của Windows, chạy Python từ đó báo "File name too long". Luôn `cd` vào `_nghe-video` rồi gọi `nghe.py` bằng tên tương đối.
2. **Không dùng `model.transcribe(<đường dẫn file>)`.** Bản `av` trên máy không khớp với faster-whisper, sẽ báo `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. `nghe.py` đã xử lý: đọc tiếng bằng ffmpeg rồi đưa thẳng mảng số vào mô hình.
3. **Cửa sổ lệnh Windows không in được tiếng Việt có dấu.** `nghe.py` đã tự chuyển sang utf-8 khi in. Nếu viết script mới thì nhớ `sys.stdout.reconfigure(encoding="utf-8")`.

## Lưu ý khi tải từ TikTok/YouTube

Hai nền tảng này có lúc chặn tải tự động (bắt đăng nhập, chống bot). Nếu `yt-dlp` báo lỗi thì đừng kết luận là công cụ nghe hỏng — báo rõ cho anh Trương là vướng ở bước tải, không phải bước nghe.

## Dùng kết quả để làm gì

Khi nghe xong một video, việc có giá trị nhất là:

- So lời thoại thật với kịch bản gốc (trong `nhat-ky-truong/HoSoDuAn/nhat-ky-ai-project/nhat-ky-ai-project/scripts/`) xem clip có bị thiếu, lặp, hay lệch thứ tự.
- Kiểm tra **hook có nằm trong 2–3 giây đầu** không. Đây là quy tắc kênh "Nhật Ký AI" đã chốt.
- Với video tham khảo của người khác: ghi lại hook, cách nêu vấn đề, cách chốt và lời kêu gọi tương tác.

## Mô hình

Đang dùng bản `small`. Nghe video 80 giây mất khoảng vài phút trên CPU. Muốn chính xác hơn thì sửa `"small"` thành `"medium"` trong `nghe.py`, nhưng sẽ chậm hơn nhiều.
