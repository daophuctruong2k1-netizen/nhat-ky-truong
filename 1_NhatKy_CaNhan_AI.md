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

## 30/11/2026
### [Claude Code] Công cụ nghe video ra chữ + lịch tự ghi nhật ký
- Mình giao: kéo kho nhật ký từ GitHub về, làm cho Claude "nghe" được video, lưu thành skill, và tự cập nhật nhật ký 17h hằng ngày trừ Chủ Nhật.
- AI làm: dựng `_congcu/nghe-video/nghe.py` chạy faster-whisper trên máy (0đ), nghe trọn lời thoại `mi-skillmcp-v6.mp4`; đóng 3 skill dùng được ở mọi phiên (`nghe-video`, `kenh-nhat-ky-ai`, `mau-cau-lenh-mi`); tạo `_congcu/GhiNhatKy.ps1` + tác vụ Windows `GhiNhatKyTuDong` chạy 17h thứ 2–thứ 7.
- Lỗi / vướng: 3 lỗi liên tiếp mới chạy được — thư mục tạm của phiên dài quá giới hạn Windows ("File name too long"); bản `av` trên máy không khớp faster-whisper (`metadata_errors`); cửa sổ lệnh không in được tiếng Việt có dấu.
- Phát hiện: bản `mi-skillmcp-v6.mp4` có một câu lạ ở giây 0 ("Và đó chính là lúc MCP xuất hiện...") không nằm trong kịch bản, đẩy hook thật xuống giây thứ 5 — trái quy tắc hook 2–3 giây đầu. Chưa kiểm tra bản v11 đã đăng.
- Bài học: nghe video ra chữ không cần Whisper API trả phí, nhưng phải chạy từ thư mục có đường dẫn ngắn và phải đọc tiếng bằng ffmpeg rồi đưa mảng số vào mô hình, không đưa đường dẫn file. Kiến thức lâu dài nên để ở skill cấp người dùng, vì bộ nhớ chỉ sống trong một phiên.

### [Claude Code] Tự làm lại quy trình thật cho video "tự làm AI Avatar"
- Mình giao: xem video TikTok mẫu (kênh ai.v.code, 3 bước ChatGPT→Google Flow→tab video), thu thập/làm lại minh hoạ giống hệt, nhưng khi phát hiện ảnh demo đầu có thể trùng mặt người thật thì yêu cầu làm lại bằng chính tài khoản của mình, "y hết như video hướng dẫn nhưng của mình thôi".
- AI làm: ghép + đồng bộ sáng da/nét 8 clip avatar có sẵn; dựng 2 bản minh hoạ (lấy đoạn từ video mẫu, rồi chỉnh vị trí/kích thước theo yêu cầu); sau đó tự thao tác thật trên Google Flow (đã đăng nhập sẵn): tạo nhân vật "Minh" bằng mô tả chữ (tránh phải tải ảnh qua hộp thoại hệ điều hành không tự động hoá được), tạo giọng tuỳ chỉnh, gõ `@Minh` + kịch bản + chọn 9:16, xin duyệt trước khi bấm tốn 15 tín dụng.
- Lỗi / vướng: không tự động hoá được hộp thoại chọn file của Windows và không được tự mở server cục bộ (bị chặn vì lý do an toàn) → né bằng cách dùng ô mô tả nhân vật bằng chữ thay vì tải ảnh.
- Bài học: Google Flow cho tạo nhân vật thẳng từ mô tả chữ, không bắt buộc phải có ảnh — cách này nhanh hơn và né được giới hạn tự động hoá file-upload.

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

### [Claude Code + ChatGPT + Gemini] Phim hoạt hình mới "Gói Bánh Chưng Đầu Tiên" (18 clip)
- Mình giao: làm phim ngắn hoạt hình mới, nhân vật Ông Thìn + Bống, bối cảnh hiên nhà.
- AI làm: dùng computer-use điều khiển ChatGPT tạo hồ sơ nhân vật + bối cảnh + 18 ảnh K, Gemini tạo 18 clip, ffmpeg ghép 3 phần + bản FULL.
- Bài học: quy trình làm phim ngắn độc lập (không qua khung n8n/bible.json) vẫn chạy trôi bằng computer-use điều khiển trực tiếp ChatGPT.
- Việc tiếp: chờ anh duyệt kịch bản Phần 4 "Món Quà Giấu Kỹ" (thêm nhân vật Bà Xoan, cần làm hồ sơ mới).

### [Claude Code] Nghiên cứu kịch bản mới + viết "Bát Đũa Chờ Con"
- AI làm: nghiên cứu diện rộng kênh phim ngắn AI + MV "Về Nhà Là Có Tết" (8,3 triệu view) + trend quốc tế "gặp lại chính mình hồi nhỏ"; đề xuất 3 kịch bản mới; viết kịch bản đầy đủ "Bát Đũa Chờ Con" (Mẹ Tâm/Cô Lành/Hoài, 9 clip), chờ anh duyệt.
- Bài học: bám đúng trend Tết đang hot nhất (đoàn viên) để tăng khả năng viral, nhưng đổi tên phim/câu thoại kết khác MV tham khảo để tránh trùng.

### [Google Flow + Claude Code] Thử tạo video rap "xe bay" bằng mặt thật @trương
- Mình hỏi: lấy giọng thật của mình vào Flow được không; muốn làm video kiểu quảng cáo Vikki Digital Bank (rap cạnh siêu xe bay) bằng mặt mình.
- AI làm: xác nhận Flow không có nút ghi âm/khoá giọng thật (chỉ giọng AI dựng sẵn); dùng skill `watch` phân tích video TikTok Vikki; cảnh báo bản quyền thương hiệu/bài hát, đổi sang nhạc không lời; viết prompt `@me` thay nhân vật; viết quy trình riêng `QuyTrinh_VideoNhacMatThat.md` (7 bước, dùng Wan2.2-Animate chế độ Move, chưa chạy thử).
- Lỗi/vướng: clip Flow bị báo "vi phạm chính sách" khi câu lệnh ép quá mạnh "bắt buộc giữ nguyên 100% khuôn mặt, không đổi má/hàm/cằm" — nghi bộ lọc chống deepfake; câu CTA "để lại bình luận, mình gửi tận tay" cũng nghi bị chặn vì giống mời thu thập thông tin.
- Bài học: câu lệnh Flow không nên ép khuôn mặt bằng từ tuyệt đối ("bắt buộc", "100%") và tránh lời kêu gọi để lại thông tin cá nhân kiểu mời chào — dễ bị chặn chính sách, nên viết tự nhiên hơn.

### [Claude Code] Cập nhật KyNang_ThamKhao.md — nghiên cứu Seedance/Wan2.2-Animate + kỹ thuật đồng bộ màu da
- AI làm: tra nguồn mở (slopcore, seedance2-skill, awesome-seedance) làm MV theo nhịp; cài skill `seedance-prompt-en` (0đ); đo + chỉnh độ sáng da bằng ffmpeg (signalstats + eq) để đồng bộ 8 clip avatar @trương (lệch từ ~70–134 giảm còn ~106–116).
- Bài học: máy card 4 GB VRAM không chạy được Wan2.2-Animate cục bộ, phải dùng bản web (Hugging Face Space, có hàng chờ).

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
