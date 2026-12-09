---
name: feedback-khong-tu-xoa-hoi-truoc
description: Dọn ổ đĩa — không xoá thứ Claude cần để nghe video; cần xoá gì thì liệt kê cho anh Trương quyết
metadata:
  type: feedback
---

Khi dọn ổ đĩa: **không được xoá bất cứ thứ gì Claude cần để nghe/hiểu video** (mô hình whisper, `whisperx-venv`, kho huggingface). Mọi thứ khác muốn xoá thì **liệt kê ra cho anh Trương quyết**, đừng tự xoá.

**Why:** anh Trương dặn 09/12/2026 "những thứ để cho Claude không nghe được thì không xoá, cần xoá cái gì thì bảo tôi". Skill `nghe-video` và `watch` là công cụ chính để phân tích video tham khảo — mất là phải tải lại hàng GB. Trước đó Claude đã suýt xoá `whisperx-venv` 3,6 GB vì đọc tên thư mục `.cache\watch` rồi đoán là video tải về.

**How to apply:** đo xong thì trình bảng "cái gì — bao nhiêu MB — vì sao dư — xoá rồi mất gì", rồi dừng chờ anh trả lời. Ngoại lệ tự xoá được: rác tạm thuần (`Temp\chrq_*`, cache trình duyệt, bản `.previous-*` của runtime, scratchpad phiên cũ). Xem thêm [[feedback-kiem-tra-truoc-khi-xoa]].
