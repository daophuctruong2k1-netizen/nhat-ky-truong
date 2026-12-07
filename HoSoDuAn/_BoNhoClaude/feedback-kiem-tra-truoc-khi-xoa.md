---
name: feedback-kiem-tra-truoc-khi-xoa
description: Bắt buộc tạo file đánh dấu để chứng minh hai đường dẫn khác nhau trước khi xoá thư mục lớn
metadata:
  type: feedback
---

Trước khi xoá bất kỳ thư mục nào lớn hơn 100 MB, phải chứng minh nó KHÔNG phải thư mục thật nhìn qua đường dẫn khác: tạo `__danhdau.txt` trong thư mục thật, kiểm tra nó có xuất hiện trong thư mục định xoá hay không. Xuất hiện = cùng một thư mục = không xoá.

Mọi đường dẫn chứa `AppData\Local\Packages\Claude_*\LocalCache\` là ảnh chiếu của thư mục thật do lớp cách ly của app Claude tạo ra, KHÔNG phải bản sao. Coi như không tồn tại.

Không dùng `robocopy /MIR <thư-mục-rỗng>` để xoá — xoá vĩnh viễn, không vào Thùng rác.

**Why:** ngày 07/12/2026 đã xoá mất 11 GB cài đặt VoiceStudio (`runtime\project`: Python + torch + thư viện) vì tin rằng đó là "bản sao thừa 13,3 GB". Phải cài lại mất ~1 giờ. Backend còn trả `ok` một lúc sau khi file đã mất vì tiến trình nạp trong RAM, nên tưởng không sao.

**How to apply:** dấu hiệu nhận ra sớm — khi xoá cái mình nghĩ là bản sao thừa mà gặp "Device or resource busy" / "file đang mở", nghĩa là app đang chạy đang giữ chính file đó → đó là bản thật, dừng ngay. Xem [[project-voicestudio-nhai-giong]].
