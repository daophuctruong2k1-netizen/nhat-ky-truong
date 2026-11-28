# Xưởng Video AI – hồ sơ bàn giao cho Claude Code

Người dùng: **anh Trương** (gọi "anh Trương"). Trả lời tiếng Việt, ngắn gọn, đi thẳng vào bước làm được ngay. Anh tự nhận "tay mơ" với dòng lệnh → làm mẫu, giải thích ngắn, không bắt anh gõ lệnh dài. Không bao giờ yêu cầu gửi token/mật khẩu qua chat hay ảnh chụp.

Máy: Windows, user `Admin`. Thư mục làm việc: `C:\Users\Admin\Pictures`.

---

## 1. Dự án phim: "Chuyện Tết Quê Nhà" – Tập 1 "Nồi bánh chưng của bà"

- Hoạt hình 3D, khung dọc 9:16, đăng TikTok. 5 phần × 6 clip (~1 phút/phần), mỗi clip Gemini ~10 giây.
- Công cụ: ChatGPT (ảnh keyframe), Gemini 3 tài khoản (video từ ảnh), CapCut, Claude (kiểm tra + ghép).
- Chi phí tháng: Claude 600k, ChatGPT 130k, Gemini 3 TK 230k, CapCut 60k = 1.020.000đ. ~15–27k / video 1 phút.
- Tài liệu prompt đầy đủ (nguồn chuẩn): https://claude.ai/artifact/9CzPnBNcUiDU42exhZgRGt
- Quy trình sản xuất: https://claude.ai/artifact/RpmW72N3nfBXFQvysMPZF1
- Báo cáo chi phí: https://claude.ai/artifact/WVQeRyN9M9LVEmUW5SczHB

### Trạng thái (09/11/2026)
| Phần | Clip | Trạng thái |
|---|---|---|
| 1–3 | 01–19 | Xong, đã ghép `ChuyenTetQueNha_Tap1_Phan1-3.mp4` (2:54) |
| 4 | 20–25 | Xong, `Phan4_clip20-25_v1.mp4` |
| 5 | 26–31 | Ảnh K26–K31 đã duyệt. Video: clip 26 ĐẠT; clip 27 làm lại (ảnh K27 mới: bố mẹ chạy xe máy về); 28–31 chưa chạy (hết hạn mức Gemini) |

Còn lại: video clip 27–31 → ghép Phần 5 → ghép full tập → caption TikTok. Tuỳ chọn: 5 biểu cảm còn lại của Bố Nam.

### Thư mục ảnh: `C:\Users\Admin\Pictures\Anh_chuan`
- Keyframe đã duyệt: `K02…K31.png` (không có K04, K15).
- Tham chiếu: `Boicanh_san_nha.png` (sân), `Ref_BanTho_K23.png` (bàn thờ chuẩn), `HoSo_MeNam.png`, `BoNam_chandung_v1.png`, `HoSo_BoNam.png`.

### NGUYÊN TẮC BẮT BUỘC (rút ra sau nhiều lần sửa)
1. **Bối cảnh giữ nguyên.** Sân: nhà gỗ ngói nâu phía sau, cây đào bên phải, bếp gạch + nồi ở góc, cổng gỗ 2 cánh trong tường gạch đỏ cam, KHÔNG có giếng, đường làng chỉ ở ngoài cổng. Bàn thờ theo `Ref_BanTho_K23.png` (bàn gỗ đỏ cũ 2 ô panel trơn, bục nhỏ, ảnh thờ MỘT cụ ông khung gỗ chạm tối, bát hương sứ xanh trắng, 2 nến đỏ chân đồng, cúc vàng trái, đào phải, mâm ngũ quả, bánh chưng thường lạt tre; vách gỗ trơn, sàn gạch đỏ).
2. **Duyệt ảnh = so với MỌI khung cũ cùng địa điểm**, lấy khung gần nhất về thời gian làm chuẩn.
3. **Góc rộng mặc định** (thấy nhân vật từ đầu đến chân, ~50–60% chiều cao khung); cận chỉ khi cần chi tiết.
4. **Prompt Gemini luôn có:** `STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic)`. Không dùng "push in".
5. **Hợp lý:** tỉ lệ thật, không vật lơ lửng, bóng đổ nhất quán, đồ vật theo diễn biến (bánh của Nam đang bóc ăn thì không còn trên bàn thờ).
6. **Trang phục cố định:**
   - Bà Tư: áo bà ba nâu ngắn ngang hông, quần đen ống rộng, khăn rằn caro ĐEN-TRẮNG, dép quai nâu.
   - Bé Nam: áo len đỏ sẫm hoạ tiết kem, khăn nâu, quần xám, giày trắng; chăn kem hoa đỏ (cảnh đêm).
   - Mẹ Nam: áo phao be, khăn len đỏ, quần jean, giày trắng.
   - Bố Nam: kính, áo khoác gió xanh rêu có mũ trùm + áo len xám trong, quần kaki nâu, giày xám, mũ bảo hiểm đen. (Bố Nam dựa 100% trên ảnh người thật → nhắc anh xin phép người đó trước khi đăng.)
7. **Bánh của Nam:** nhỏ cỡ 2 bàn tay, méo, lá nhăn, lạt đỏ có nút nhỏ. Bánh thường: vuông, lạt tre.
8. **Sửa ảnh:** "Giữ nguyên 100%… CHỈ thay…", 1–2 thay đổi/lần, đính kèm đúng ảnh tham chiếu; KHÔNG đính kèm ảnh có bố cục khác (ChatGPT sẽ chép bố cục). Sửa 2 lần chưa được → mở chat mới.
9. **Video ghép:** bỏ logo Gemini (crop), không chèn chữ tiêu đề.

### Ghép video (ffmpeg)
- Mỗi clip 720×1280; bỏ logo: `scale=822:1460,crop=720:1280:51:0`.
- Nối 6 clip: `xfade` 0.4s, offset 9.626667 / 19.253333 / 28.88 / 38.506667 / 48.133333; âm thanh `acrossfade d=0.4`.
- Fade in/out 0.6s (fade out tại 57.5s). Xuất `libx264 -preset veryfast -crf 20`, `aac 192k`.
- Kiểm tra clip: contact sheet `fps=2,scale=160:-1,tile=10x2`; dò cắt cảnh `select='gt(scene,0.2)',showinfo`.

---

## 2. Dự án n8n: tự động hoá quy trình video

Mục tiêu: 2 chế độ – **bán tự động** (vẫn tạo ảnh/video thủ công trên gói tháng, n8n lo quản lý, nhắc việc, duyệt) và **tự động hoàn toàn qua API** (cho dự án khách). Duyệt qua **Telegram bot "Xưởng Video AI" (@XuongVideoAI_bot)**, dùng chung cho mọi dự án sau này.

### Trạng thái cài đặt
- Node 26 (cài sẵn ở `C:\Program Files\nodejs`) KHÔNG chạy được n8n (MODULE_NOT_FOUND). Gỡ bằng quyền admin thất bại.
- Đã cài **Node 22 portable** tại `%LOCALAPPDATA%\node22` (v22.23.4) và **n8n 2.35.7** với npm prefix `%LOCALAPPDATA%\n8n_npm` → log `n8n_portable_log.txt` báo XONG lúc 16:18 ngày 07/11/2026. **Chưa chạy thử.**
- `ChayN8N.bat` cũ trỏ sai vào Node 26 → dùng file mới **`ChayN8N_Node22.bat`** (tự tìm Node 22 portable, bật `NODES_EXCLUDE=[]` để có node Execute Command).
- Việc dọn dẹp đã hứa: sau khi n8n chạy ổn → gỡ bản n8n lỗi trong `%APPDATA%\npm`, xoá các .bat/log cũ (`CaiDatN8N.bat`, `CaiN8N_KhongAdmin.bat`, `SuaNode22.bat`, log cũ).
- Token bot Telegram: anh giữ, KHÔNG dán vào chat; nhập trực tiếp vào Credentials của n8n. (Token từng lộ qua ảnh chụp → khuyên /revoke trong BotFather rồi dùng token mới.)

### Việc tiếp theo
1. Chạy `ChayN8N_Node22.bat` → mở http://localhost:5678 → tạo tài khoản owner.
2. Tạo credential Telegram (token mới).
3. Workflow 1 (bán tự động): Telegram lệnh `/clip 27` → gửi lại ảnh K + prompt Gemini của clip đó; anh gửi video về bot → lưu vào thư mục `Phan5`, báo "đã nhận".
4. Workflow 2: lệnh `/ghep 5` → chạy ffmpeg ghép 6 clip theo công thức ở trên → gửi file về Telegram để duyệt.
5. Sau đó mới tính chế độ API (cần chọn dịch vụ ảnh/video có API + chi phí).
