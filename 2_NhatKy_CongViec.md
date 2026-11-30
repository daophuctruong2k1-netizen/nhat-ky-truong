# Luồng 2 – Nhật ký công việc: Kế hoạch → Kết quả

Mẫu mỗi việc:
```
### Tên việc  [✅ Xong | 🟡 Đang làm | ⛔ Kẹt]
- Kế hoạch:
- Kết quả: (file / link / số liệu)
- Việc tiếp:
```

## Việc đang mở (cập nhật 30/11/2026)
| Việc | Hạn | Trạng thái |
|---|---|---|
| VX-5 "Kênh Chia Sẻ AI MKT 100 Ngày" (kênh Nhật Ký AI) | 30/11/2026 | 🟡 4 video đã đăng (gồm Skill/MCP) |
| Nghe lại `mi-skillmcp-v11-final.mp4` đã đăng — kiểm tra câu lạ ở giây 0 như bản v6 | – | ⏸ chưa làm |
| Video kênh cá nhân bằng Flow `@trương` (8 clip) | – | 🟡 đang tạo clip, vướng lỗi "vi phạm chính sách" khi ép khuôn mặt quá mạnh |
| Phim "Gói Bánh Chưng Đầu Tiên" — Phần 4 "Món Quà Giấu Kỹ" (thêm Bà Xoan) | – | ⏸ chờ anh duyệt kịch bản |
| Kịch bản mới "Bát Đũa Chờ Con" | – | ⏸ chờ anh duyệt |
| Quy trình video "mặt thật" kiểu Vikki xe bay (`QuyTrinh_VideoNhacMatThat.md`) | – | ⏸ chưa chạy thử lần nào |
| Tập 2 "Chuyện Tết Quê Nhà" | chờ Tập 1 được đón nhận | ⏸ |
| n8n: dọn bản lỗi `%APPDATA%\npm` + .bat/log cũ | khi n8n ổn | ⏸ |
| Thử qua web Xưởng Video: ghép, tải video lên | – | ⏸ chưa thử |

---

## 30/11/2026 (5h chiều)
### Công cụ nghe video ra chữ + lịch tự ghi nhật ký  [✅]
- Kế hoạch: kéo kho nhật ký từ GitHub về máy; làm cho Claude nghe được video TikTok/YouTube; lưu thành skill; tự cập nhật nhật ký 17h hằng ngày trừ Chủ Nhật.
- Kết quả: `_congcu/nghe-video/nghe.py` (faster-whisper chạy trên máy, 0đ) đã nghe trọn 82 giây lời thoại `mi-skillmcp-v6.mp4`; 3 skill cấp người dùng đã cài (`nghe-video`, `kenh-nhat-ky-ai`, `mau-cau-lenh-mi`); 9 file bộ nhớ từ `HoSoDuAn/_BoNhoClaude` đã nạp; tác vụ Windows `GhiNhatKyTuDong` chạy `_congcu/GhiNhatKy.ps1` lúc 17h thứ 2–thứ 7.
- Việc tiếp: nghe bản `mi-skillmcp-v11-final.mp4` đã đăng để xem có bị câu lạ ở giây 0 như bản v6 không; thử tải trực tiếp từ link TikTok/YouTube (chưa thử lần nào, hai nền tảng này hay chặn tải tự động).

## 30/11/2026 (4h30 chiều)
### Video kênh cá nhân "tự làm AI Avatar" (nhân vật Minh/Trương)  [🟡]
- Kế hoạch: dựng video hướng dẫn "tự làm AI Avatar miễn phí" theo đúng 3 bước của 1 video mẫu tham khảo (ChatGPT → Google Flow tạo nhân vật/giọng → tab tạo video), minh hoạ bằng cảnh quay thật.
- Kết quả: ghép 8 clip avatar gốc + chỉnh đồng bộ sáng da/nét (`Truong_AIAvatar_ghep_v2_dongbo.mp4`); ghép thêm 3 đoạn minh hoạ đúng lúc nói "Bước 1/2/3" (`Truong_AIAvatar_v3/v4_minhhoa...mp4`); sau đó làm lại bước 2–3 BẰNG THẬT tài khoản Google Flow của anh: tạo nhân vật "Minh" (mô tả bằng chữ, không cần tải ảnh), tạo giọng nam miền Bắc tuỳ chỉnh, gõ `@Minh` + kịch bản + chọn khung 9:16, đã duyệt chi phí 15 tín dụng để tạo clip bước 3 thật.
- Việc tiếp: tải video Google Flow thật vừa tạo về, ghép thay cho đoạn minh hoạ tạm; kiểm tra lại với tình trạng "vướng lỗi vi phạm chính sách" mà anh báo ở bản cập nhật khác (có thể là 2 nỗ lực song song, cần anh xác nhận bản nào dùng tiếp).

## 28/11/2026
### Nhật ký 2 luồng + tự gửi GitHub  [🟡]
- Kế hoạch: 2 file nhật ký, hằng ngày đẩy lên GitHub riêng tư.
- Kết quả: thư mục `Pictures\NhatKy`, ghi bù 09–28/11, kho git + `DayLenGitHub.bat` + lịch hằng ngày.
- Việc tiếp: anh tạo kho riêng tư trên GitHub + đăng nhập lần đầu.

### Video "Skill và MCP là gì" (Mi, 10 clip)  [✅]
- Kế hoạch: nối lời hứa cuối video "Bắt đầu học AI".
- Kết quả: `mi-skillmcp-v11-final.mp4` (Desktop, 90,95s), đã duyệt; thêm bản minh hoạ v12.
- Việc tiếp: đăng TikTok trước 30/11.

### Nhân vật Flow `@trương` cho kênh cá nhân  [🟡]
- Kế hoạch: avatar AI mặt thật làm host kênh cá nhân.
- Kết quả: đã tạo nhân vật + giọng; chốt bối cảnh, trang phục, khuôn prompt cuối; video "Man_warning_about_AI_impact" khớp mặt tốt.
- Việc tiếp: tạo đủ 8 clip, mỗi clip 2–3 lần chọn bản khớp; thử thêm ảnh "Cơ thể" vào hồ sơ.

### Phim hoạt hình mới "Gói Bánh Chưng Đầu Tiên" (18 clip)  [✅ Phần 1-3, 🟡 chờ duyệt Phần 4]
- Kế hoạch: phim ngắn độc lập, nhân vật Ông Thìn + Bống, bối cảnh hiên nhà.
- Kết quả: `Phim_GoiBanhChungDauTien\ghep\GoiBanhChungDauTien_FULL.mp4` (18 clip, ghép 3 phần + bản full).
- Việc tiếp: anh duyệt kịch bản Phần 4 "Món Quà Giấu Kỹ" (thêm nhân vật Bà Xoan) trước khi làm tiếp.

### Kịch bản mới "Bát Đũa Chờ Con"  [🟡 chờ duyệt]
- Kế hoạch: nghiên cứu trend Tết (MV "Về Nhà Là Có Tết" 8,3 triệu view) → viết kịch bản mới bám trend đoàn viên.
- Kết quả: `lam-phim-hoat-hinh\nghien-cuu-kichban-moi-11-2026.md` (3 đề xuất) + `lam-phim-hoat-hinh\phim-ve-nha-la-co-tet.md` (kịch bản đầy đủ 9 clip: Mẹ Tâm/Cô Lành/Hoài) + hồ sơ nhân vật `Phim_VeNhaLaCoTet\prompt\`.
- Việc tiếp: anh duyệt kịch bản → làm ảnh hồ sơ nhân vật + bối cảnh trống → ảnh K01–K09.

### Quy trình video "mặt thật" kiểu Vikki xe bay  [🟡 chưa chạy thử]
- Kế hoạch: làm video nhạc rap bằng mặt thật anh Trương, đổi bối cảnh, không dính bản quyền thương hiệu/bài hát.
- Kết quả: `XuongVideo\QuyTrinh_VideoNhacMatThat.md` (7 bước, dùng Wan2.2-Animate chế độ Move); thử tạo clip qua Google Flow bị chặn chính sách vì câu lệnh ép khuôn mặt quá mạnh, đã sửa câu lệnh để qua được.
- Việc tiếp: anh chọn nhạc + 2 bối cảnh + vật trung tâm, chạy thử quy trình lần đầu.

## 26/11/2026
### Chuyển dự án Nhật Ký AI sang Claude Code  [✅]
- Kết quả: hồ sơ ở `Pictures\nhat-ky-ai-project`; video "Web nhà hàng Than Hồng" xong (`web_than_hong_edit_v5_final.mp4`).

## 21–25/11/2026
### Kênh Nhật Ký AI – video đã đăng  [✅]
- "Bắt đầu học AI cho người trái ngành" (8 clip).
- "Huấn luyện AI Agent như nhân viên mới" (4 yếu tố: Tri thức, Công cụ, Skill, Tiêu chí kiểm tra).
- "Web nhà hàng Than Hồng – AI cho DN nhỏ".

## 14/11/2026
### Web Xưởng Video  [✅]
- Kết quả: `MoWeb_XuongVideo.bat` → http://127.0.0.1:7788 (0đ).

## 11/11/2026
### Quy trình tối ưu 9 bước + hồ sơ phim "Chú chó chờ cổng"  [✅]
- Kết quả: `XuongVideo\QuyTrinh_ToiUu.md`, `XuongVideo\TomTat_DuAnMoi.md`.

## 09/11/2026
### Phim "Chuyện Tết Quê Nhà" Tập 1  [✅]
- Kết quả: `Video_Tap1\ChuyenTetQueNha_Tap1_Full.mp4` (5 phần, clip 01–31).

### n8n + bot Telegram @XuongVideoAI_bot  [✅]
- Kết quả: n8n 2.35.7 trên Node 22 portable, WF1–WF6 chạy, 0đ.
