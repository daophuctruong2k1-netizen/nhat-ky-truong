# Luồng 2 – Nhật ký công việc: Kế hoạch → Kết quả

Mẫu mỗi việc:
```
### Tên việc  [✅ Xong | 🟡 Đang làm | ⛔ Kẹt]
- Kế hoạch:
- Kết quả: (file / link / số liệu)
- Việc tiếp:
```

## Việc đang mở (cập nhật 01/12/2026)
| Việc | Hạn | Trạng thái |
|---|---|---|
| VINEX bán quà Tết trên Facebook — làm tiếp ảnh + video các mẫu hộp | Tết 06/02/2027 | 🟡 nền trang xong, 5 ảnh + 3 video đã có, đang làm dần từng mẫu |
| VINEX — thêm 3 dịch vụ, tên người dùng `vinexoceanpark`, số điện thoại + email | – | ⏸ chưa xong |
| VINEX — chọn và ghép nhạc cho 3 video (Gemini quá tải giữa buổi) | – | 🟡 đang dở |
| Phim "Về Nhà Là Có Tết" — clip C05 chạy lại, rồi C06–C09 và ghép ffmpeg | – | 🟡 C01–C04 đã duyệt |
| Kịch bản "Cành Đào Của Bà" (kênh Chuyện Làng Việt) | – | ⏸ chờ anh duyệt |
| Gộp 2 nơi ghi nhật ký (`github-backup\nhat-ky-truong` và `Pictures\NhatKy`) để không ghi trùng ngày | – | ⏸ chưa làm |
| Chạy thử skill `veltrix-quy-trinh` cho một trang mới | – | ⏸ chưa thử |
| VX-5 "Kênh Chia Sẻ AI MKT 100 Ngày" (kênh Nhật Ký AI) | 30/11/2026 | 🟡 4 video đã đăng (gồm Skill/MCP) |
| Nghe lại `mi-skillmcp-v11-final.mp4` đã đăng — kiểm tra câu lạ ở giây 0 như bản v6 | – | ⏸ chưa làm |
| Video kênh cá nhân bằng Flow `@trương` (8 clip) | – | 🟡 đang tạo clip, vướng lỗi "vi phạm chính sách" khi ép khuôn mặt quá mạnh |
| Phim "Gói Bánh Chưng Đầu Tiên" — Phần 4 "Món Quà Giấu Kỹ" (thêm Bà Xoan) | – | ⏸ chờ anh duyệt kịch bản |
| Quy trình video "mặt thật" kiểu Vikki xe bay (`QuyTrinh_VideoNhacMatThat.md`) | – | ⏸ chưa chạy thử lần nào |
| Tập 2 "Chuyện Tết Quê Nhà" | chờ Tập 1 được đón nhận | ⏸ |
| n8n: dọn bản lỗi `%APPDATA%\npm` + .bat/log cũ | khi n8n ổn | ⏸ |
| Thử qua web Xưởng Video: ghép, tải video lên | – | ⏸ chưa thử |
| 7 dự án claude.ai của tài khoản cũ chưa tạo lại trong tài khoản mới | – | ⏸ làm khi cần |

---

## 01/12/2026

### VINEX — 3 ảnh đăng mẫu Kim Quang Lộc + cap  [✅]
- Kế hoạch: ảnh đăng Facebook phải trông như ảnh của page chính VINEX, không phải ảnh AI ghép thô; mỗi mẫu hộp một bộ ảnh kèm cap bán hàng.
- Kết quả: `Desktop\ANH QUA VINEX` có 5 ảnh hoàn chỉnh (Bích Ngọc An, Chu Sa Khánh 1 hộp, Chu Sa Khánh chồng hộp, Kim Quang Lộc, Lâm Thịnh Dương) + 2 phông nền Gemini dùng lại được (phông đỏ Tết, phông kem vàng); cap ở `CAP - Kim Quang Loc 3 mau.txt` và `out\bai-dang\kim-quang-loc-3-mau.md`. Quy trình chốt: Gemini ghép và deco, ChatGPT xoá icon, Claude chèn logo và làm nét.
- Việc tiếp: làm tiếp các mẫu còn lại, mỗi mẫu đổi phông và cải thiện deco dần (yêu cầu của anh Trương trong phiên).

### VINEX — 3 video Tết + cap  [✅]
- Kế hoạch: trang cần video, không chỉ ảnh tĩnh; thử Veo3 nhưng làm trên Canva để không phát sinh phí riêng.
- Kết quả: 3 video lưu ở `Desktop\ANH QUA VINEX`, đều không có tiếng theo đúng ý: "VIDEO - Con 67 ngay nua la Tet.mp4" (36 giây, 1080×1920, thẻ chữ dựng từ HTML), "VIDEO - Kim Quang Loc 15 giay.mp4" và "VIDEO - Lam Thinh Duong 15 giay.mp4" (15 giây, làm trên Canva). Kèm 3 file cap + kịch bản `out\video-tet\KICH-BAN.md`, lệnh `LENH-VEO3.md`, script `dung.py`, `canh.py`, `nhac_tet.py`.
- Việc tiếp: chọn nhạc phù hợp rồi ghép (đang dở vì Gemini quá tải); đăng lần lượt theo `LICH-DANG-DAN.md`.

### Phim "Về Nhà Là Có Tết" — clip C01 đến C04  [🟡]
- Kế hoạch: xong bộ keyframe thì viết lệnh video cho 9 clip, mỗi clip 10 giây, anh Trương tự chạy trên Gemini rồi Claude soi và duyệt.
- Kết quả: K09 duyệt xong nên đủ bộ K01–K09; 9 lệnh video `prompt\C01_video.txt` đến `C09_video.txt`; đã duyệt C01, C02 (xoá logo bằng delogo + vá thảm, giữ 720×1280, bản crop cũ để ở `video\_cu_crop`), C03_goc, C04_goc (xoá logo ở bản ghép cuối). Thoại từng clip kiểm bằng công cụ nghe, kết quả ở `github-backup\_nghe-video\c01…c05b-ketqua.txt`.
- Việc tiếp: C05 chạy lại (lần 1 cổng gỗ tự khép giữa clip, lần 2 gửi trùng file cũ), rồi C06–C09, cuối cùng ghép ffmpeg.

### Skill veltrix-quy-trinh  [✅]
- Kế hoạch: gom toàn bộ quy trình Veltrix trong kho GitHub H-Veltrix/veltrix-quy-trinh thành skill dùng được ở mọi phiên.
- Kết quả: skill `veltrix-quy-trinh` đã cài trong thư mục skill của máy: SKILL.md 8 bước, 4 file hướng dẫn chi tiết, 12 trang mẫu, 61 script. Chi phí 0đ.
- Việc tiếp: chạy thử một trang mới theo skill để kiểm xem hướng dẫn có đủ không.

### Lịch ghi nhật ký — tạo lại sau khi đổi tài khoản  [✅]
- Kế hoạch: nhật ký phải tự ghi và tự đẩy GitHub hằng ngày, chạy ban ngày vì buổi tối anh Trương tắt máy.
- Kết quả: lịch cũ chỉ còn ở tài khoản Claude cũ nên từ 30/11 chưa chạy lần nào; đã tạo lại lịch 17:02 hằng ngày, lệnh mới bắt buộc ghi cả mạch trò chuyện ở 2 luồng và quét mọi phiên còn tồn tại.
- Việc tiếp: gộp hai nơi ghi nhật ký (tác vụ Windows ghi ở `github-backup\nhat-ky-truong`, lịch Claude ghi ở `Pictures\NhatKy`) để không ghi trùng ngày.

## 30/11/2026 (chiều – tối, ghi bổ sung)

### Dự án mới: bán quà Tết VINEX trên Facebook  [🟡]
- Kế hoạch: trang Page mới chỉ 25 ngày, chưa đủ tuổi đổi tên, nên dùng trang cá nhân cũ 628 người theo dõi bật chế độ chuyên nghiệp; nghiên cứu đối thủ trước, đăng sau.
- Kết quả: trang đã đổi tên "VINEX - Quà tặng Ocean Park" (khoá 60 ngày), logo tròn, ảnh bìa 1640×856, tiểu sử, địa chỉ Ocean Park 2 Hưng Yên, liên kết vinexgroup.vn, 2 dịch vụ. Nghiên cứu 6 trang cùng nghề, tra Thư viện Quảng cáo Meta (đối thủ lớn ~170 mẫu, cả thị trường ~340 mẫu). Bóc 2 catalogue ra 32 bộ quà + bảng giá lẻ 26.000đ–520.000đ; tải 15 ảnh mockup + 39 ảnh lẻ; viết 26 bài. Tài liệu trong `Documents\VINEX-video-Tet`: KE-HOACH-BAN-QUA-TET.md, HOC-TU-DOI-THU.md, LICH-DANG-DAN.md, CAC-BUOC-XAY-DUNG.md, BAO-CAO-30-11-2026.md, BAN-GIAO-TRANG-FACEBOOK.md.
- Việc tiếp: thêm 3 dịch vụ còn thiếu, đặt tên người dùng vinexoceanpark, điền số điện thoại và email; xin VINEX ảnh các mẫu hộp còn thiếu.

### Chuyển dữ liệu từ tài khoản Claude cũ về máy  [✅]
- Kế hoạch: mang hết ngữ cảnh, dự án, skill từ tài khoản Claude cũ sang tài khoản mới.
- Kết quả: bộ nhớ cũ đã nhập thành bộ nhớ dùng chung; 2 kho GitHub tải về `Documents\github-backup`, đối chiếu mã SHA khớp với GitHub (nhat-ky-truong 10 commit, lam-phim-hoat-hinh 2 commit); 7 dự án claude.ai chép về `Documents\Claude-SaoLuu-TaiKhoanCu`.
- Việc tiếp: 7 dự án đó chưa tạo lại trong tài khoản Claude mới — làm khi cần; các trình kết nối phải anh Trương tự bấm đăng nhập, không nối hết.

### Cài 5 skill dùng chung cho mọi dự án  [✅]
- Kế hoạch: áp dụng cho tất cả dự án, không phải nhắc lại từng phiên.
- Kết quả: brainstorming, writing-plans, test-driven-development, theme-factory, web-design-guidelines đã cài ở thư mục skill chung; quy tắc dùng đúng lúc đã ghi vào `.claude\CLAUDE.md`; thêm huashu-design. Tất cả 0đ.
- Việc tiếp: không có.

### Kịch bản "Cành Đào Của Bà" cho kênh Chuyện Làng Việt  [🟡]
- Kế hoạch: phim ngắn mới cho kênh Chuyện Làng Việt, dựa trên nghiên cứu kênh cùng ngách và cách viết thoại Tết có chiều sâu.
- Kết quả: kịch bản 58 giây, dọc 1080×1920, phong cách tranh khắc gỗ, màu đỏ hoa đào chỉ hiện ở cao trào; giữ nguyên ruột 18 cảnh anh đã viết (ông Sáu, bé Mai, câu neo "Đào đẹp là cành có nụ hướng lên trời"), cắt lại theo mạch thiếu vắng → thấu hiểu → ấm.
- Việc tiếp: anh Trương duyệt kịch bản, rồi dựng ảnh và clip.

### Phim "Về Nhà Là Có Tết" — sửa hồ sơ + bộ ảnh K01–K07  [🟡]
- Kế hoạch: nối lại ngữ cảnh phim đang dở ở tab mới, làm tiếp bộ keyframe.
- Kết quả: sửa dòng khoá Mẹ Tâm trong `lam-phim-hoat-hinh\phim-ve-nha-la-co-tet.md` và file hồ sơ nhân vật cho khớp ảnh đã duyệt (áo gile tím than, khăn len nâu bắt buộc có); lệnh ảnh K01–K09 đã viết trong `Phim_VeNhaLaCoTet\prompt`; ghi mục "TRẠNG THÁI HIỆN TẠI" ở cuối hồ sơ để tab mới chỉ cần một câu là tiếp được.
- Việc tiếp: duyệt nốt ảnh K rồi viết lệnh video (đã làm ngày 01/12).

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
