# Phim "Bát Đũa Chờ Con" (thư mục Phim_VeNhaLaCoTet)

Hoạt hình 3D kiểu Pixar, dọc 9:16, 9 cảnh × 10 giây (~1 phút 30). Nhân vật: Mẹ Tâm (55t), Hoài (con gái 26t), Cô Lành.
Ảnh keyframe làm bằng ChatGPT, video làm bằng Gemini (1 ảnh + 1 lệnh / cảnh, mỗi cảnh mở chat mới).

## Tiến độ (cập nhật 02/12/2026 – ĐÃ XONG PHIM)

| Cảnh | Ảnh K | Video | Ghi chú |
|---|---|---|---|
| C01 | ✅ K01 | ✅ `video/C01.mp4` | bản gốc từ Gemini, còn logo |
| C02 | ✅ K02 | ✅ `video/C02.mp4` | bản gốc, còn logo |
| C03 | ✅ K03 | ✅ `video/C03_goc.mp4` | |
| C04 | ✅ K04 | ✅ `video/C04_goc.mp4` | K04 bản cũ lỗi (cụ ngược trời) đã thay |
| C05 | ✅ K05 | ✅ `video/C05_goc.mp4` | chạy lại 02/12, cổng vòm đã trống đúng ý |
| C06 | ✅ K06 | ✅ `video/C06_goc.mp4` | |
| C07 | ✅ K07 | ✅ `video/C07_goc.mp4` | làm sáng 02/12 |
| C08 | ✅ K08 | ✅ `video/C08_goc.mp4` | |
| C09 | ✅ K09 | ✅ `video/C09_goc.mp4` | làm sáng 02/12 |
| C10 | dùng lại K09 | ✅ `video/C10_goc.mp4` | **CẢNH KẾT** – nắng tắt dần trong clip, đèn lồng sáng lên, kết lúc chạng vạng |

**Bản đăng (02/12, làm lại đúng quy trình chuẩn trên GitHub):** `ghep/BatDuaChoCon_1080x1920.mp4` — 1 phút 37, **1080×1920**, xoá logo bằng delogo + vá nền **KHÔNG cắt khung** (anh Trương chốt 01/12), nắng tối dần, chuyển cảnh xfade/acrossfade theo `ghep/BangGhep_BatDuaChoCon.txt`, mờ vào/ra 0,6s, làm nét unsharp, loudnorm -14 LUFS.
Caption: `Caption_TikTok.txt` · Ảnh bìa: `bia/AnhBia_BatDuaChoCon.jpg` — làm theo **mẫu chữ các bộ cũ** (vàng kem viền đỏ + huy hiệu đỏ + câu thoại hook dưới), công thức ghi ở `bia/MauChuBia.txt`.

**Ảnh bìa: anh Trương đã duyệt 02/12** — đúng mẫu chữ bộ cũ.

**Còn có thể làm:** phụ đề tiếng Việt bằng CapCut (0đ, đã ghi trong hồ sơ phim).

## Quy ước đã chốt
- Mọi lệnh video có: STYLE LOCK (giữ nguyên nét 3D Pixar), khóa trang phục từng nhân vật, `STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic)`, "không đi lùi".
- Có 2 người trong khung: chia rõ nửa đầu / nửa sau ai nói, người kia "keeps mouth fully closed and still".
- Giọng: Bắc chuẩn; Mẹ Tâm giọng dịu hơi rung, Hoài giọng ấm, nghẹn khi xúc động.
- Cổng nhà: vòm gạch TRỐNG, không bao giờ có cánh cửa.
- Mỗi clip 720×1280, 24 fps, 10.03 giây.
- **Xoá logo cho bộ này: KHÔNG cắt khung** (anh Trương chốt 01/12). Logo ✦ ở x 577–623, y 1136–1186 trên khung 720×1280. Cách dùng: vá đè bằng mảng nền sạch dịch sang trái 120px — `[0:v]split=2[a][b];[b]crop=76:76:446:1124[p];[a][p]overlay=566:1124`. Sạch hẳn, không để vệt mờ như delogo trần.
- **Nắng tối dần theo diễn biến** (anh Trương yêu cầu 02/12): không quay lại, chỉnh màu bằng ffmpeg theo thang k từ 0 (C01) đến 2.0 (C09): `eq=brightness=-0.065k:contrast=1+0.035k:saturation=1+0.05k,colorbalance=rs=0.05k:rm=0.065k:bm=-0.065k:bh=-0.05k`. Cảnh kết C10 tối dần ngay trong clip (brightness theo t, `eval=frame`), đo độ sáng trung bình bằng `scale=1:1` + rawvideo gray để nối cho khớp (C09 cuối 90 → C10 đầu 82 → C10 cuối 44).
- Ghép: xfade + acrossfade, độ dài chọn theo âm lượng hai đầu mối nối (0,3s khi còn thoại; 0,4s mặc định; 0,8s khi thời gian trôi) — xem `ghep/BangGhep_BatDuaChoCon.txt`. Mờ vào/ra 0,6s. Xuất 1080×1920 một lần scale, crf 17 preset slow, unsharp, loudnorm.

## Thư mục
- `Caption_TikTok.txt` caption + tiêu đề · `bia/` ảnh bìa · `anh_chuan/` K01–K09 + hồ sơ nhân vật · `prompt/` lệnh ảnh + lệnh video từng cảnh · `video/` clip gốc · `video/_xem/` ảnh kiểm tra, bản lỗi · `ghep/` bản ghép (đang rỗng)
