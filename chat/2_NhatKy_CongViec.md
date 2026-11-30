# Luồng 2 (claude.ai) – Nhật ký công việc: Kế hoạch → Kết quả

Ghi từ các phiên chat trên claude.ai. Bản ở thư mục gốc là của Claude Code trên máy anh Trương — không sửa, không đè.

Mẫu mỗi việc:
```
### Tên việc  [✅ Xong | 🟡 Đang làm | ⛔ Kẹt]
- Kế hoạch:
- Kết quả: (file / link / số liệu)
- Việc tiếp:
```

---

## 30/11/2026

### Hoàn thiện quy tắc ghi nhật ký nhánh claude.ai  [✅]
- Kế hoạch: bổ sung 2 quy tắc cho lịch tự động 3 ngày/lần — bỏ qua luồng công việc khi mình nói "cá nhân thôi"; không ghi cuộc chat đã xoá.
- Kết quả: lịch tự động đã cập nhật prompt mới; quy tắc lưu vào bộ nhớ dự án (`/areas/nhat-ky-truong.md`); đóng gói thủ công ngay lần này (ghi bù phần còn thiếu từ 28/11, commit & push) theo yêu cầu trước khi đổi tài khoản.
- Việc tiếp: lịch tự động tiếp tục chạy 3 ngày/lần (lần kế: 3/12/2026, 22:00 giờ VN).

## 28/11/2026

### Thiết lập nhánh nhật ký bên claude.ai  [✅]
- Kế hoạch: tách 2 luồng nhật ký phía claude.ai vào thư mục `chat/` trong kho `nhat-ky-truong`, không đụng file gốc do Claude Code trên máy anh quản lý; đẩy GitHub định kỳ 3 ngày/lần.
- Kết quả: kết nối kho `daophuctruong2k1-netizen/nhat-ky-truong`, tạo `chat/1_NhatKy_CaNhan_AI.md` + `chat/2_NhatKy_CongViec.md`, commit & đẩy lần đầu.
- Việc tiếp: bật lịch tự động 3 ngày/lần cho nhánh claude.ai (đọc chat gần đây, tóm tắt vào 2 file, commit, push).
