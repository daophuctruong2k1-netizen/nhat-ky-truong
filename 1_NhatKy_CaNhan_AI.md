# Luồng 1 – Nhật ký cá nhân: mọi tương tác với AI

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

### [Claude Code] Đóng gói nhật ký
- Mình giao: nhật ký 2 luồng (cá nhân – mọi thứ với AI; công việc – kế hoạch/kết quả), hằng ngày Claude gửi lên GitHub.
- AI làm: tạo thư mục `NhatKy`, 2 file nhật ký, ghi bù từ 09/11; kho git + file tự đẩy lên GitHub + lịch chạy hằng ngày.
- Bài học: nhật ký cá nhân để kho GitHub **riêng tư**.

### [Google Flow] Tạo nhân vật AI mặt thật "trương"
- Mình làm: lập tài khoản Flow (chỉ cho kênh cá nhân), tạo nhân vật `@trương` bằng mặt mình, giọng "Charon tuỳ chỉnh" nam miền Bắc.
- Claude làm: viết kịch bản gốc video "tạo AI avatar miễn phí" (8 clip ~10s), chốt bối cảnh phòng làm việc đêm + áo polo tối.
- Lỗi / vướng:
  - Đan tay trước bụng → tay lệch tỉ lệ.
  - Quay nghiêng 3/4 → mặt lệch (má tròn, lông mày dày).
  - Dùng khung cuối clip trước làm ảnh tham chiếu → mặt trôi dần qua các clip.
  - Đúng công thức vẫn có lần lệch mặt ngẫu nhiên; bàn/decor cũng trôi.
  - Đứng trước bàn thay vì ngồi; có video hơi tối mặt.
- Bài học: mặt dựa vào `@trương` + câu khoá 100% mặt, góc trực diện; bối cảnh thì đính kèm ảnh khung cuối; mỗi clip tạo 2–3 lần chọn bản tốt nhất. Chốt khuôn prompt rút gọn, chỉ thay phần thoại.

### [Claude Code + muse.ai] Video Mi "Skill và MCP là gì" – bản cuối
- AI làm: ghép 10 giây đầu bản gốc + thân bài đã dựng Video Studio; dò từng khung hình xoá các khung chớp cảnh lỗi 0,1–0,3s; làm thêm bản v12 có minh hoạ.
- Bài học: lỗi chớp cảnh rất ngắn, phải trích từng khung mới thấy.

## 27/11/2026
### [Claude Code] Video Studio
- Vướng: mất dấu thư mục máy chủ Video Studio (nằm trong thư mục tạm của phiên cũ) → phải dò lại bằng PowerShell.
- Bài học: công cụ quan trọng không nên để trong thư mục tạm.

## 26/11/2026
### [Claude.ai → Claude Code] Chuyển hồ sơ kênh Nhật Ký AI sang máy
- Mình làm: tải gói `nhat-ky-ai-project.zip` từ dự án claude.ai, giải nén vào `Pictures`.
- Quyết định: trang phục + bối cảnh của Mi đổi theo từng video; ranh giới cứng: luôn thanh lịch, không hướng "sexy".
- Giao vai: Claude Code lo việc tìm/phân tích video viral (skill `watch`, yt-dlp), Claude.ai chỉ nhận báo cáo.
- Bài học: không cần Whisper API trả phí, skill `watch` làm được 0đ.

## 21/11/2026
### [Claude.ai] Đổi hướng kênh
- Quyết định: kênh không bán quần áo nữa; Mi là chủ kênh kể hành trình xây kênh bằng AI. Tên kênh "Nhật Ký AI". Giọng + khẩu hình tạo thẳng bằng muse.ai.

## 20/11/2026
- Quy tắc caption: chỉ video đầu ngày nhắc "Ngày X"/"100 ngày".

## 14/11/2026
### [Claude Code] Trang web Xưởng Video trên máy
- AI làm: web 127.0.0.1:7788 dùng chung dữ liệu với bot Telegram (xem prompt, tải lên, duyệt, ghép).

## 11/11/2026
### [Claude Code] Quy trình tối ưu + giao việc "tự cải thiện"
- Mình giao: mỗi lần duyệt/sửa/ghép, Claude tự ghi bài học vào `KyNang_ThamKhao.md` và tự sửa bot.
- AI làm: quy trình 9 bước, hồ sơ phim mới "Chú chó chờ cổng", bot xuất bản 1080×1920.

## 09/11/2026
### [Claude Code] Cài n8n + bot Telegram
- Vướng: Node 26 không chạy được n8n; gỡ bằng quyền admin thất bại; token bot lộ qua ảnh chụp.
- AI làm: cài Node 22 portable + n8n 2.35.7, bot @XuongVideoAI_bot, WF1–WF6 (0đ).
- Bài học: không gửi token qua chat/ảnh; tự dán token vào n8n.

### [ChatGPT + Gemini + Claude] Phim "Chuyện Tết Quê Nhà" Tập 1
- Bài học lớn: giữ nguyên bối cảnh; duyệt ảnh so mọi khung cũ cùng địa điểm; góc rộng; prompt Gemini luôn có STATIC CAMERA; sửa ảnh 1–2 thay đổi/lần; sửa 2 lần chưa được thì mở chat mới.
