# Luồng 1 (claude.ai) – Nhật ký cá nhân: mọi tương tác với AI

Ghi từ các phiên chat trên claude.ai (web/app). Bản ở thư mục gốc là của Claude Code trên máy anh Trương — không sửa, không đè.

Mẫu mỗi mục:
```
### [Công cụ] Việc / câu hỏi
- Mình hỏi/giao:
- AI làm:
- Lỗi / vướng:
- Bài học:
- Cảm nhận (tuỳ):
```

---

## 28/11/2026

### [Claude.ai] Thiết lập nhánh nhật ký bên claude.ai
- Mình giao: đóng gói 2 luồng nhật ký (cá nhân – mọi tương tác AI; công việc – kế hoạch/kết quả), đóng gói và đẩy GitHub định kỳ.
- AI làm: hỏi rõ anh muốn lưu dạng gì, tần suất bao lâu; cố tạo repo GitHub mới nhưng phiên chat không có quyền tạo repo mới (chỉ thao tác được trên repo đã kết nối sẵn) → anh tự tạo repo `nhat-ky-truong` trên GitHub, giao lại tên; kết nối repo, phát hiện Claude Code trên máy anh đã dựng sẵn toàn bộ hệ thống (README, 2 file nhật ký gốc, hồ sơ dự án, file .bat tự đẩy GitHub 3 ngày/lần); tạo thư mục `chat/` riêng để ghi từ claude.ai, không đụng file gốc.
- Lỗi / vướng: thử `gh repo create` nhiều cách đều bị chặn vì phiên chat chỉ thao tác trên repo đã cấu hình sẵn, không tạo repo mới được.
- Bài học: khi cần repo mới, nhờ anh Trương tạo tay trên github.com rồi gửi tên lại là nhanh nhất; hai bên (Claude Code máy anh + Claude.ai) dùng chung 1 kho nhưng tách thư mục để không đè nhau.
