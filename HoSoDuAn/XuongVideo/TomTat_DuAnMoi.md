# Bàn giao dự án phim mới: "Chú chó chờ cổng" (11/11/2026)

Người làm: anh Trương. Trả lời tiếng Việt, ngắn gọn, làm mẫu từng bước (anh là người mới với máy tính). Không bao giờ xin token, mật khẩu, API key qua chat.

## 1. Ý tưởng phim
- Hoạt hình 3D phong cách Pixar, khung dọc 9:16, đăng TikTok, kênh "Chuyện Làng Việt".
- Chú chó cỏ vàng ở quê, chiều nào cũng ra cổng ngồi chờ cậu chủ đi làm xa ở thành phố. Bà nội ở nhà chăm nó. Tết cậu chủ về, chú chó là người đầu tiên chạy ra cổng.
- **Gần như không thoại** (chỉ vài câu của bà và cậu chủ), kể bằng hình và tiếng nền → ít lỗi khớp môi, rẻ nhất.
- Ít nhân vật (chó, bà, cậu chủ), ít bối cảnh (cổng + đường làng, sân/hiên nhà, có thể thêm bến xe) → dễ giữ đồng nhất.
- Gợi ý độ dài: 3 phần × 6 clip × ~10 giây ≈ 3 phút.

## 2. Công cụ (không thêm chi phí)
| Công cụ | Việc |
|---|---|
| Claude (agent) | Kịch bản, prompt, duyệt ảnh/video, ghép ffmpeg, caption |
| ChatGPT | Hồ sơ nhân vật, ảnh bối cảnh trống, storyboard, ảnh K |
| Gemini (3 tài khoản) | Video ~10 giây từ ảnh K, có tiếng |
| CapCut | Chỉnh thêm nếu cần |
| Bot Telegram @XuongVideoAI_bot (n8n trên máy) | Prompt, lưu file, duyệt, tiến độ, ghép |

Chi phí tháng hiện tại: 1.020.000đ. Máy tự tạo qua API là tuỳ chọn sau này (xem mục 6).

## 3. Quy trình 9 bước
0. Nghiên cứu 10–20 video mẫu cùng thể loại → rút "công thức kênh" (chỉ học cách kể, không chép).
1. Kịch bản bảng: mỗi dòng 1 clip ~10 giây, 6 clip/phần. Cột: ma_clip, phan, dia_diem, nhan_vat, mo_ta_canh (khung đầu, góc rộng), hanh_dong (tiếng Anh, không chuyển động máy), thoai (mỗi người 1 dòng "Tên: câu"), anh_tham_chieu, trang_thai, prompt_video_san. Thêm **câu mở đầu** gây tò mò ở 3 giây đầu và **bảng màu** cả phim.
2. Hồ sơ nhân vật (thẳng, nghiêng, sau + 3 biểu cảm) và ảnh bối cảnh trống, cất trong **1 ChatGPT Project riêng cho phim**.
3. **Storyboard 6 ô** (2×3, mỗi ô 9:16, đánh số) cho cả phần → duyệt cả phần 1 lần. (Bước mới, cần thử.)
4. Ảnh K: "Dùng Ô SỐ N của storyboard làm bố cục… xoá số ô". Clip nối tiếp: lấy khung cuối video trước.
5. Duyệt ảnh K: bối cảnh so với mọi khung cũ cùng địa điểm; đồ vật đúng diễn biến; trang phục; mặt so hồ sơ; góc rộng, tỉ lệ, bóng đổ.
6. Video Gemini: chỉ tải 1 ảnh K, chia đều clip cho 3 tài khoản.
7. Duyệt video (contact sheet, dò cắt cảnh, máy trôi, thừa người) → ghép.
8. Đăng 19h–21h, bật nhãn nội dung AI. Sau 48 giờ đọc TikTok Studio, ghi bài học.

## 4. Nguyên tắc bắt buộc
- Mẫu prompt video Gemini:
```
STYLE LOCK: keep the exact Pixar-style 3D cartoon look of the first frame in every frame: big expressive eyes, thick eyebrows, rounded soft faces, smooth stylized skin. The characters must never turn realistic, live-action or photographic.
Use the uploaded image as the FIRST FRAME. Keep [characters] exactly as in this frame for the whole video: same faces, hair and clothing ([outfits]). No outfit changes, no other people. Stylized 3D animation, vertical 9:16, [light]. STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic).
[hanh_dong]
Only the character who is speaking moves their lips; everyone else keeps their mouth closed while listening.   ← khi có từ 2 giọng
[Nhân vật]: "[thoại tiếng Việt]"
Natural lip-sync in Vietnamese, northern accent. [giọng]. Ambient: [tiếng nền]. No music, no subtitles, no text.
```
- Bối cảnh giữ nguyên theo ảnh bối cảnh; ghi rõ cả những thứ KHÔNG có.
- Góc rộng mặc định (thấy từ đầu đến chân). Máy đứng yên, không "push in".
- Trang phục và đặc điểm cố định (với chó: màu lông, vòng cổ…) suốt phim.
- Nhân vật chưa rõ mặt ở khung đầu thì clip đó không được lộ mặt.
- Giọng qua điện thoại không xuất hiện trong khung; màn hình điện thoại quay vào người cầm.
- Cảnh đông người: người khác nhỏ, mờ. Cảnh đêm, trẻ em: viết theo hướng ấm áp (tránh "tối, bí ẩn, nấp").
- Sửa ảnh: "Giữ nguyên 100%… CHỈ thay…", 1–2 thay đổi/lần, không đính kèm ảnh có bố cục khác; sửa 2 lần chưa được thì mở chat mới.
- Không vật lơ lửng, tỉ lệ thật, bóng đổ nhất quán.
- Không chèn chữ tiêu đề vào video ghép.

## 5. Ghép (bot làm sẵn)
- Bỏ logo Gemini: `scale=822:1460,crop=720:1280:51:0`; xfade 0.4s (0.8s khi đổi thời gian/bối cảnh); fade vào/ra 0.6s.
- Chuẩn âm lượng `loudnorm=I=-14:TP=-1.5:LRA=11`.
- Bản đăng **1080×1920 crf 17**, kèm bản xem thử 720×1280.

## 6. Bot Telegram và tự động hoá
- Lệnh: `/phimmoi <Ma>`, `/dsphim`, `/phim <Ma>`, `/prompt <clip>`, `/clip <clip>`, `/tiendo`, `/ghep <phần>`. Gửi ảnh chú thích `K3`, video chú thích `clip3` → nút Duyệt / Làm lại.
- Thư mục phim: `C:\Users\Admin\Pictures\XuongPhim\<Ma>\` gồm bible.json, kichban.xlsx, anh\, video\, ghep\, prompt\.
- Bot chạy khi cửa sổ `ChayN8N_Node22.bat` còn mở.
- Tự động 100% (máy tự tạo ảnh/video) cần API trả theo lượt. Rẻ nhất hiện nay: ảnh Nano Banana 2.1 ~900đ/ảnh, video Veo 3.1 Lite ~13.000đ/clip 10 giây. Một tập 5 phút: tự động 100% ~850.000đ; lai (dùng hết lượt Gemini app trước) ~250.000đ; bán tự động 0đ. Chỉ thử khi anh đồng ý, nạp thử ~5 USD, anh tự tạo tài khoản và dán key. Chi tiết: `XuongVideo\KeHoach_TuDong.md`.

## 7. Việc đầu tiên trong dự án mới
1. Viết kịch bản bảng 3 phần × 6 clip cho "Chú chó chờ cổng" (câu mở đầu + bảng màu) → anh duyệt.
2. Viết bible: nhân vật (chó, bà, cậu chủ: ngoại hình, trang phục/đặc điểm cố định, giọng) và địa điểm (mô tả bắt buộc + những thứ không có).
3. Viết prompt ChatGPT: hồ sơ 3 nhân vật + ảnh bối cảnh trống, giao bằng file .txt.
