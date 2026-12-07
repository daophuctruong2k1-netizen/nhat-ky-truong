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
- Kỹ năng tham khảo đã lọc (0đ / cần kiểm tra / không hợp): `XuongVideo\KyNang_ThamKhao.md`
- Quy trình tối ưu 9 bước (11/11/2026, có bước 🆕 chưa thử: nghiên cứu video mẫu, storyboard 6 ô, ChatGPT Project, đo số liệu sau đăng): `XuongVideo\QuyTrinh_ToiUu.md`. Bot ghép (từ 11/11/2026) xuất bản đăng 1080×1920 crf 17 + loudnorm và bản `_xemthu` 720×1280; gửi bản đăng qua Telegram nếu ≤ 50 MB.
- **Tự cải thiện (anh Trương giao 11/11/2026):** mỗi lần duyệt ảnh/video, sửa lỗi hay ghép xong, Claude ghi bài học mới vào `XuongVideo\KyNang_ThamKhao.md` (lỗi gì, cách sửa, đã thử hay chưa). Cái gì đã thử và tốt hơn: tự sửa bot (`xuong.js`) và viết sẵn đoạn để anh dán vào skill "lam-phim-hoat-hinh-ai" trên claude.ai. Không tự đổi sang công cụ hay gói trả phí.

### Trạng thái (09/11/2026)
| Phần | Clip | Trạng thái |
|---|---|---|
| 1–3 | 01–19 | Xong, đã ghép `ChuyenTetQueNha_Tap1_Phan1-3.mp4` (2:54) |
| 4 | 20–25 | Xong, `Phan4_clip20-25_v1.mp4` |
| 5 | 26–31 | Ảnh K26–K31 đã duyệt. Video: clip 26 ĐẠT; clip 27 làm lại (ảnh K27 mới: bố mẹ chạy xe máy về); 28–31 chưa chạy (hết hạn mức Gemini) |

**Cập nhật 09/11/2026: anh Trương báo đã xong hết đến K31** (bảng trên là trạng thái cũ; bản đầy đủ `Video_Tap1\ChuyenTetQueNha_Tap1_Full.mp4`). Tập 2 của bộ này chỉ làm khi Tập 1 được đón nhận; trong lúc chờ, làm bộ phim khác. Tuỳ chọn: 5 biểu cảm còn lại của Bố Nam.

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

## 2. Dự án n8n: tự động hoá quy trình video — ĐÃ GỠ 05/12/2026

> **Đã gỡ bỏ (05/12/2026, anh Trương duyệt):** n8n không còn dùng từ tháng 11 — đã thay bằng trang web Xưởng Video (`MoWeb_XuongVideo.bat`) và 2 phòng agent (VINEX, Làm Phim). Đã xoá bản cài trong `%LOCALAPPDATA%\n8n_npm` (1,9 GB) và các file `CaiDatN8N.bat`, `CaiN8N_KhongAdmin.bat`, `ChayN8N.bat`, `ChayN8N_Node22.bat`, `SuaNode22.bat`. **Còn giữ:** thư mục `C:\Users\Admin\.n8n` (6 MB — workflow + credential token Telegram) và Node 22 portable `%LOCALAPPDATA%\node22` (95 MB). Muốn dùng lại thì cài lại n8n bằng npm với Node 22. Phần dưới giữ nguyên làm tư liệu.


Mục tiêu: 2 chế độ – **bán tự động** (vẫn tạo ảnh/video thủ công trên gói tháng, n8n lo quản lý, nhắc việc, duyệt) và **tự động hoàn toàn qua API** (cho dự án khách). Duyệt qua **Telegram bot "Xưởng Video AI" (@XuongVideoAI_bot)**, dùng chung cho mọi dự án sau này.

### Trạng thái cài đặt
- Node 26 (cài sẵn ở `C:\Program Files\nodejs`) KHÔNG chạy được n8n (MODULE_NOT_FOUND). Gỡ bằng quyền admin thất bại.
- Đã cài **Node 22 portable** tại `%LOCALAPPDATA%\node22` (v22.23.4) và **n8n 2.35.7** với npm prefix `%LOCALAPPDATA%\n8n_npm`. n8n chạy được, 2 workflow đã bật (09/11/2026). Toàn bộ 0đ.
- Bot dùng long polling (node riêng `XuongVideo\custom_nodes`), không cần địa chỉ công khai. Token chỉ nằm trong Credentials "Telegram Xuong Video"; **anh tự dán, Claude không nhập hộ**. KHÔNG `import:credentials` lên n8n thật (sẽ ghi đè token).
- Đã thử đủ lệnh trên bản n8n riêng với Telegram giả. Telegram thật: token đã lưu, `/start` chạy và đã khoá chủ bot lúc 16:30 ngày 09/11/2026; các lệnh còn lại chưa dùng thật. Token từng lộ qua ảnh và chat → khuyên `/revoke` rồi dán lại.
- Sửa workflow: sửa `XuongVideo\tao_workflow.js` → chạy nó → `import:workflow` + `publish:workflow` → khởi động lại n8n. Trên Windows, n8n làm mất stdout của lệnh ngoài → `xuong.js` ghi kết quả ra `_kq\<id>.json`.
- `ChayN8N.bat` cũ trỏ sai vào Node 26 → dùng file mới **`ChayN8N_Node22.bat`** (tự tìm Node 22 portable, bật `NODES_EXCLUDE=[]` để có node Execute Command).
- Việc dọn dẹp đã hứa: sau khi n8n chạy ổn → gỡ bản n8n lỗi trong `%APPDATA%\npm`, xoá các .bat/log cũ (`CaiDatN8N.bat`, `CaiN8N_KhongAdmin.bat`, `SuaNode22.bat`, log cũ).
- Token bot Telegram: anh giữ, KHÔNG dán vào chat; nhập trực tiếp vào Credentials của n8n. (Token từng lộ qua ảnh chụp → khuyên /revoke trong BotFather rồi dùng token mới.)

### Việc tiếp theo
1. Chạy `ChayN8N_Node22.bat` → mở http://localhost:5678 → tạo tài khoản owner.
2. Tạo credential Telegram (token mới).
3. Workflow 1 (bán tự động): Telegram lệnh `/clip 27` → gửi lại ảnh K + prompt Gemini của clip đó; anh gửi video về bot → lưu vào thư mục `Phan5`, báo "đã nhận".
4. Workflow 2: lệnh `/ghep 5` → chạy ffmpeg ghép 6 clip theo công thức ở trên → gửi file về Telegram để duyệt.
5. Sau đó mới tính chế độ API (cần chọn dịch vụ ảnh/video có API + chi phí).

---

## 3. THIẾT KẾ: biến quy trình làm phim thành hệ thống n8n dùng cho MỌI phim sau này

Ý tưởng: mọi kiến thức rút ra từ Tập 1 (nguyên tắc, trang phục, bối cảnh, mẫu prompt, công thức ghép) được đóng thành **dữ liệu + mẫu**. Phim mới chỉ cần điền kịch bản, n8n lo phần lặp lại. Điều khiển qua Telegram bot @XuongVideoAI_bot.

**Đã xây (09/11/2026, 0đ):** WF1–WF6, lõi ở `XuongVideo\xuong.js`, mẫu ở `XuongVideo\mau\bible_mau.json`. Lệnh: `/phimmoi`, `/dsphim`, `/phim`, `/prompt`, `/clip`, `/tiendo`, `/ghep`; gửi ảnh chú thích `K27`, video chú thích `clip27` → nút Duyệt / Làm lại. Mã phim bỏ qua được (dùng phim đang chọn). Tiến độ lưu ở `trangthai.json` của mỗi phim (không ghi vào kichban.xlsx để tránh xung đột khi đang mở Excel). Cột thêm `prompt_video_san`: dùng nguyên prompt viết sẵn. Prompt video luôn có dòng STYLE LOCK; có từ 2 giọng (kể cả giọng qua điện thoại) thì thêm dòng "Only the character who is speaking moves their lips…"; prompt viết sẵn thiếu 2 dòng này được tự bổ sung (11/11/2026). `XuongPhim\Tap1` chỉ chứa Phần 5 (clip 26–31), là bản chép, file gốc vẫn ở `Anh_chuan` và `Video_Tap1`. Cảnh báo máy trôi (so nền đầu/cuối, ngưỡng 0.5) mới là gợi ý, chưa kiểm chứng trên clip lỗi thật. Chưa làm: WF7–WF8 (trả phí), tài liệu đào tạo, ghép full tập qua bot.

**Trang web trên máy (14/11/2026, 0đ):** `MoWeb_XuongVideo.bat` → http://127.0.0.1:7788. Máy chủ `XuongVideo\web.js` + giao diện `XuongVideo\web\index.html`, không thư viện ngoài, không cần n8n. Xem cả loạt clip, lấy prompt kèm nút sao chép, tải ảnh/video lên, duyệt, ghép. Dùng chung `xuong.js` và `trangthai.json` với bot nên web và Telegram luôn khớp. Thêm lệnh `dulieu` trong `xuong.js` (chỉ đọc, dành cho web). Chỉ nghe ở 127.0.0.1, chặn đọc file ngoài `XuongPhim`. Hướng dẫn: `XuongVideo\HuongDan_Web.md`. Chưa thử qua web: ghép, tải video lên.

### 3.1 Cấu trúc thư mục chuẩn cho mỗi phim
```
C:\Users\Admin\Pictures\XuongPhim\<MaPhim>\
  bible.json        # "kinh thánh" phim: nhân vật (ngoại hình, trang phục cố định, ảnh hồ sơ),
                    # địa điểm (mô tả bắt buộc + ảnh tham chiếu), nguyên tắc chung, phong cách
  kichban.xlsx      # mỗi dòng = 1 clip: ma_clip, phan, dia_diem, nhan_vat, mo_ta_canh,
                    # hanh_dong, thoai (ai nói gì), anh_tham_chieu, trang_thai
  anh\              # K01.png... (ảnh đã duyệt)
  video\            # clip01.mp4...
  ghep\             # PhanX.mp4, TapY_full.mp4
  prompt\           # prompt ảnh + video sinh tự động
```
Tập 1 "Chuyện Tết Quê Nhà" chuyển sang làm mẫu đầu tiên (bible.json lấy từ mục 1).

### 3.2 Các workflow
| # | Lệnh Telegram | Việc n8n làm | Chi phí thêm |
|---|---|---|---|
| WF1 | `/phimmoi <MaPhim>` | Tạo thư mục chuẩn + bible.json, kichban.xlsx mẫu | 0 |
| WF2 | `/prompt <MaPhim> <clip>` | Đọc kịch bản + bible → ghép prompt ảnh (ChatGPT) và prompt video (Gemini) theo mẫu, tự chèn: trang phục cố định, mô tả bối cảnh, STATIC CAMERA, góc rộng, (not photorealistic). Gửi về Telegram: prompt (mỗi prompt 1 tin để copy) + đúng các ảnh tham chiếu cần đính kèm | 0 |
| WF3 | Gửi ảnh vào bot, caption `K27` | Lưu vào `anh\`, gửi lại checklist 5 bước + ảnh khung chuẩn cùng địa điểm để so; nút **Duyệt / Làm lại** | 0 (bản AI tự so: cần API) |
| WF4 | Gửi video vào bot, caption `clip27` | Lưu vào `video\`; ffmpeg tạo contact sheet + dò cắt cảnh/máy trôi; gửi lại ảnh tổng quan; nút **Duyệt / Làm lại** | 0 |
| WF5 | `/ghep <MaPhim> <phan>` | ffmpeg: bỏ logo, xfade 0.4s, fade in/out → gửi file về Telegram | 0 |
| WF6 | `/tiendo <MaPhim>` | Bảng clip: chưa làm / chờ duyệt / đạt | 0 |
| WF7 (giai đoạn 2) | tự động sau WF3/WF4 | Gọi API Claude (vision) chấm ảnh/video theo checklist, so với khung cũ | Phí API theo lượt |
| WF8 (giai đoạn 3) | `/chaytudong` | Gọi API tạo ảnh + video thay bước thủ công (dự án khách) | Phí API theo lượt |

### 3.3 Giới hạn cần nói rõ với anh
- ChatGPT app và Gemini app (gói tháng) KHÔNG có API cho n8n điều khiển → ở chế độ bán tự động, anh vẫn tự dán prompt và tải ảnh/video về gửi bot. n8n bỏ được phần soạn prompt, chọn ảnh tham chiếu, lưu file, kiểm tra kỹ thuật, ghép, theo dõi.
- Bước "mắt người" (so mặt, áo, bối cảnh) chỉ tự động được khi có API (WF7), tốn thêm phí ngoài gói Claude 600k.

### 3.4 Thứ tự xây
1. Chạy được n8n + Telegram (mục 2).
2. WF6 + WF1 (dễ, để quen).
3. WF2 (quan trọng nhất – tiết kiệm thời gian soạn prompt, tránh quên chi tiết).
4. WF4 + WF5 (ffmpeg; cần cài ffmpeg trên Windows nếu chưa có).
5. WF3.
6. Đóng gói thành tài liệu đào tạo đội ngũ.
7. Giai đoạn 2–3 khi có dự án khách cần.

---

## 4. Nhật ký 2 luồng (28/11/2026)
`C:\Users\Admin\Pictures\NhatKy\` → kho GitHub PRIVATE **`nhat-ky-truong`** (https://github.com/daophuctruong2k1-netizen/nhat-ky-truong), gộp chung với claude.ai (bên chat ghi vào `chat/`):
- `1_NhatKy_CaNhan_AI.md` – chi tiết mọi tương tác với AI (hỏi gì, AI làm gì, lỗi, bài học).
- `2_NhatKy_CongViec.md` – việc làm được: Kế hoạch → Kết quả → Việc tiếp + bảng việc đang mở.
- Lịch Claude "Nhật ký + hồ sơ → GitHub hằng ngày)" 17:00 (tác vụ `nhat-ky-hang-ngay-3`, tạo lại 02/12/2026): ghi 2 luồng cho các ngày chưa ghi, gom hồ sơ dự án (chữ, không media) vào `HoSoDuAn`, chạy `DayLenGitHub.bat`. Nối kho lần đầu: anh chạy `NoiGitHub.bat` và tự đăng nhập GitHub.
- **Cập nhật công việc 17:00 hằng ngày (anh yêu cầu 04/12/2026):** nội dung ghi theo TỪNG DỰ ÁN — hôm nay làm thêm được gì → đang vướng gì → việc tiếp theo; giữ bảng "Dự án đang chạy" ở đầu `2_NhatKy_CongViec.md`; có dự án mới thì thêm dòng kèm ngày bắt đầu. Tóm tắt cuối viết cho anh đọc trên điện thoại: làm thêm được gì → dự án mới → đang vướng/chờ ai. Việc anh bảo là chuyện cá nhân thì không đưa vào (vẫn ghi ở luồng 1).
- Anh nói "ghi nhật ký" → ghi ngay phiên hiện tại. Không ghi token/mật khẩu/email vào nhật ký.
- Mặc định: luồng 1 ghi MỌI tab/phiên (việc gì cũng được); luồng 2 ghi mọi việc có kết quả, TRỪ khi anh nói rõ trong phiên đó "không phải công việc" / "đừng lưu vào công việc" → khi đó bỏ qua luồng 2 cho phiên đó (vẫn ghi luồng 1).

---

## 5. Phòng agent VINEX (04/12/2026, 0đ)

Dự án VINEX có phòng agent riêng trong `Pictures\.claude`. Điều khiển từ điện thoại qua **Remote Control** (mở claude.ai trên điện thoại → phiên Claude Code này trên máy), chạy được qua 4G, nằm trong gói Claude đã trả.

- **Nguồn chuẩn nguyên tắc đăng bài:** `.claude\NguyenTac_DangBai_VINEX.md` — nhịp 5 bài/ngày, 5 khung giờ lệch dần, **vòng xen kẽ MẪU → LẺ → VIDEO**, luật cứng (bật "Thu hút tin nhắn", cap không ghi giá, chưa duyệt thì không lên lịch, chân bài 085 207 6688). Agent nào cũng đọc file này trước.
- **5 nhân viên agent** trong `.claude\agents`: `vinex-caption` (viết cap), `vinex-anh` (làm/soi ảnh), `vinex-tuvan` (giá, chiết khấu, trả lời khách), `vinex-lichdang` (lên lịch Business Suite), `vinex-thuthap` (gom video & bài đăng có người thật).
- **Lệnh gọi nhanh:** `/vinex <việc cần làm>` → lễ tân phân việc cho đúng agent.
- **Kho tham khảo:** `Pictures\VINEX_Kho_ThamKhao\` — `ChoDuyet.json` (agent tìm được, chờ anh duyệt), `video\` + `baidang\` (đã duyệt), `DanhMuc.md`. **Video chỉ vào kho sau khi anh Trương duyệt** — agent tìm xong chỉ trình danh sách, anh nhắn "duyệt 1,3,5" mới tải. Kho để học cách làm và tự quay lại, KHÔNG đăng lại của người khác.
- **Duyệt từ điện thoại (04/12/2026):** anh Trương dùng **app Claude trên điện thoại** (tab Code → phiên "Phòng agent VINEX", Remote Control đã bật, chạy 3G). Agent soạn bài xong **trình thẳng trong phiên** (ảnh gửi bằng `SendUserFile`, kèm loại bài + giờ định đăng + cap, đánh số nếu nhiều bài) → anh nhắn "duyệt" / "sửa ..." / "bỏ" → **chưa duyệt thì không lên lịch, không đăng**. Video vào kho cũng theo luật này.
- **App điện thoại "Phòng agent VINEX" (04/12/2026, 0đ):** `MoPhongAgent_VINEX.bat` mở máy chủ `VINEX_PhongAgent\server.js` (cổng 7799) **và** đường ra internet bằng `_tunnel\cloudflared.exe`. Ba tab: **Phòng** (chat tổng, nhắn lệnh cho cả phòng) · **Bảng** · **Duyệt**. Chat gọi Claude Code CLI (`claude -p`, `chat.js`), giữ phiên bằng `--resume`, quyền để trong `QuyenApp.json` — **anh Trương chọn mức C ngày 04/12/2026: phòng tự sửa file và chạy lệnh (ffmpeg, yt-dlp) được**. Muốn quay về an toàn thì đổi `cheDo` thành `default` và bỏ `Write Edit Bash` khỏi `tools`. Luật "chưa duyệt thì không đăng, không lên lịch" vẫn giữ nguyên. Mật khẩu ở `VINEX_PhongAgent\MatKhau.txt`. Địa chỉ 3G đổi mỗi lần mở lại — đọc dòng trycloudflare trong `_tunnel\tunnel.log`. Mọi agent báo việc về phòng chat bằng `node baocao.js <agent> "<nội dung>" <ảnh...>`, kèm ảnh dẫn chứng; luật này đã ghi trong hồ sơ cả 5 agent. Báo cáo KHÔNG thay cho duyệt.
- **Bảng điều khiển (tuỳ chọn, chỉ ở nhà):** `MoPhongAgent_VINEX.bat` → `VINEX_PhongAgent\server.js`, cổng 7799, giao diện iPhone, `http://192.168.1.21:7799` khi cùng Wi-Fi. Chỉ để nhìn tổng quan.
- **Chân bài bắt buộc mọi cap:** VINEX - Quà tặng Ocean Park / 📍 Số 42, San Hô 4, Vinhomes Ocean Park 2, Xã Nghĩa Trụ, Hưng Yên / ☎️ **085 207 6688** / 🌐 vinexgroup.vn. Số khách gọi luôn là 085 207 6688, kể cả khi gửi giấy tờ. Giấy ATTP in sẵn 0911 359 989 thì gửi kèm câu "Mọi liên hệ anh/chị gọi giúp em 085 207 6688"; không đưa số 0911 ra như số liên hệ.
- Kênh Telegram đã viết xong nhưng **không dùng**, để ở `VINEX_PhongAgent\_dutru\`.

## 6. Phòng agent Làm Phim (04/12/2026, 0đ)

Nhân bản kiến trúc Phòng agent VINEX (mục 5) cho mọi phim hoạt hình AI — dùng chung cho cả Chuyện Tết Quê Nhà và các phim sau này, không riêng một phim.

- **Nguồn chuẩn nguyên tắc:** `.claude\NguyenTac_LamPhim_PhongAgent.md` — luật cứng: 1 ảnh tham chiếu mới phải qua 4 agent "bàn với nhau" (phim-kiemduyet chủ trì, gọi 3 agent kia góp ý) rồi mới trình anh Trương; ảnh đạt mới làm video; mỗi video 10 giây xong phải đợi duyệt qua điện thoại mới làm clip tiếp; ghép phần/tập xong cũng phải đợi duyệt; duyệt xong toàn bộ thì cả 5 agent mới bàn nhau làm ảnh bìa + cap. Agent nào cũng đọc file này trước.
- **5 nhân viên agent** trong `.claude\agents`: `phim-kichban` (chia cảnh, kịch bản), `phim-anh` (soạn prompt ảnh, soi ảnh), `phim-video` (soạn prompt video 10s, soi video), `phim-kiemduyet` (chủ trì soi + "bàn với nhau", dùng tool Agent gọi 3 agent kia), `phim-ghep` (ffmpeg nối clip).
- **Lệnh gọi nhanh:** `/phim <việc cần làm>` → lễ tân phân việc cho đúng agent.
- **Dữ liệu phim** vẫn theo cấu trúc cũ (mục 3.1): `XuongPhim\<MaPhim>\` (bible.json, kichban.xlsx, trangthai.json, anh\, video\, ghep\, prompt\), phim đang chọn ở `XuongPhim\_dangchon.json`.
- **App điện thoại "Phòng agent Làm Phim" (04/12/2026, 0đ):** `MoPhongAgent_LamPhim.bat` mở máy chủ `PhongAgent_LamPhim\server.js` (cổng **7800**, khác cổng VINEX 7799 để chạy song song được) và đường ra internet bằng `_tunnel\cloudflared.exe` riêng. Ba tab: **Phòng** (chat tổng) · **Bảng** (tiến độ ảnh/video của phim đang chọn + 5 nhân viên) · **Duyệt** (ảnh/video/ghép chờ quyết, nút Duyệt/Làm lại). Quyền ở `QuyenApp.json`, đang để **Mức C** như VINEX (phòng tự sửa file, chạy ffmpeg). Mật khẩu ở `PhongAgent_LamPhim\MatKhau.txt`. Địa chỉ 3G đổi mỗi lần mở lại — đọc dòng trycloudflare trong `PhongAgent_LamPhim\_tunnel\tunnel.log`. Agent báo việc bằng `node baocao.js <agent> "<nội dung>" <ảnh/video...>` (file `baocao.js` giống VINEX nguyên vẹn). Báo cáo KHÔNG thay cho duyệt.
- Mục chờ duyệt ghi vào `PhongAgent_LamPhim\ChoDuyet.json` (mảng `muc`, `loai`: `anh`/`video`/`ghep`).
- Việc còn để sau: thử thật quy trình "bàn với nhau" (phim-kiemduyet gọi 3 agent qua tool Agent) trên một ảnh thật; dùng `/phimmoi` (hệ thống n8n cũ, mục 3.2) hay lệnh phòng chat để tạo phim mới khi cần.

---

## 7. Dọn ổ đĩa 07/12/2026 — các thư mục đã chuyển sang ổ D

Ổ C từ 4,55 GB → **20,33 GB** trống. Ổ D còn 8,7 GB.

**Đã chuyển sang ổ D (dữ liệu tĩnh, không script nào trỏ tới):**
| Cũ (ổ C) | Mới (ổ D) | Dung lượng |
|---|---|---|
| `C:\Users\Admin\Videos` | `D:\Videos_tuC` | 5,9 GB |
| `C:\Users\Admin\Downloads` | `D:\Downloads_cu` | 4,7 GB |
| `C:\Users\Admin\Documents\Claude-SaoLuu-TaiKhoanCu` | `D:\Claude-SaoLuu-TaiKhoanCu` | 1,3 GB |
| `C:\Users\Admin\Documents\Codex` | `D:\Codex` | 0,5 GB |

`Downloads` và `Videos` bên C đã được tạo lại rỗng để dùng tiếp như thường.

**KHÔNG chuyển, giữ nguyên ở ổ C:**
- Toàn bộ `C:\Users\Admin\Pictures` — mọi script, 10 agent, bot và CLAUDE.md đều trỏ vào đây.
- `C:\Users\Admin\Documents\VINEX-video-Tet` (2 GB) — `NguyenTac_DangBai_VINEX.md` và lịch đăng đang trỏ tới.

**Đã xoá:** `D:\vinex-ai\pylib` + `hf` + `pipcache` (11,7 GB — môi trường Stable Diffusion, bỏ từ 01/12). **Giữ `D:\vinex-ai\esrgan`** 51 MB — công cụ làm nét Real-ESRGAN, bản duy nhất trên máy.

**Bài học:** máy reset giữa lúc copy làm file 2,7 GB bên đích có đủ dung lượng nhưng nội dung hỏng. Từ nay chuyển file lớn phải đối chiếu mã hạch MD5 trước khi xoá bản nguồn, không tin con số dung lượng.
