# Quy trình giữ MỌI clip luôn nét — sửa từ khâu đầu, KHÔNG vá hậu kỳ

Phòng agent Làm Phim bàn ngày 09/12/2026. Anh Trương chốt: **"cái tôi quan trọng là chất lượng video, không phải làm ra mờ rồi làm nét lại. Tìm nguyên nhân ngay khâu đầu tiên."**

> **LUẬT SỐ 0:** ESRGAN / unsharp hậu kỳ **KHÔNG phải lời giải** và không được coi là clip đạt. Clip mờ thì **dựng lại trên Gemini bằng ảnh đầu vào đạt chuẩn**, không vá.

---

## 1. NGUYÊN NHÂN GỐC — đã đo trên chính các ảnh đầu vào

Đo bằng cùng một công thức Laplacian ở 720x1280 cho **cả ảnh và video**, nên so trực tiếp được.

| Clip | Ảnh đầu vào | Kích thước ảnh | **Nét của ẢNH** | Sáng ảnh | **Nét VIDEO ra** | Tỉ lệ ra/vào |
|---|---|---|---|---|---|---|
| C01 | `anh/K01.png` (K dựng mới) | 941x1670 | 6,49 | 129,4 | 3,04 | 0,47 |
| C09 | khung cuối C08 | 720x1280 | 1,81 | 107,0 | 3,20 | – |
| **C16** | `anh/K11.png` (K dựng mới) | **1530x2720** | **6,88** | 103,5 | **5,58** | 0,81 |
| C17 | khung cuối C16 | 720x1280 | 5,50 | 102,1 | (nguồn cho C18) | – |
| C18 | khung cuối C17 | 720x1280 | 3,47 | 101,2 | – | – |
| C19 | khung cuối C18 | 720x1280 | 2,76 | 100,5 | 2,35 | 0,85 |
| C20 | khung cuối C19 | 720x1280 | 2,38 | 99,7 | – | – |
| C21 | khung cuối C20 | 720x1280 | 2,09 | 97,8 | 1,90 | 0,91 |
| C22 | khung cuối C21 | 720x1280 | 1,96 | 97,4 | 1,91 | 0,97 |

**Chuỗi suy giảm đo được: 5,50 → 3,47 → 2,76 → 2,38 → 2,09 → 1,96.** Năm vòng photocopy chồng photocopy.

### Ba nguyên nhân, xếp theo mức độ

1. **(CHÍNH) Độ nét của video ra bị ảnh đầu vào quyết định gần như tuyệt đối.** Gemini chỉ giữ 80–95% độ nét của ảnh vào, không bao giờ tạo thêm chi tiết. Lấy khung cuối clip trước (bản thân đã mất 5–20%) làm ảnh vào cho clip sau → mất tiếp 5–20% nữa, tích lũy. Đây là toàn bộ chuyện mờ dần từ C17.
2. **(QUAN TRỌNG, bị bỏ sót) Ảnh K dựng mới quá NHỎ cũng làm mờ.** K01 nét tới 6,49 nhưng chỉ 941x1670 → Gemini phải phóng lên → video chỉ 3,04 (giữ 47%). K11 1530x2720 nét 6,88 → video 5,58 (giữ 81%). **Kích thước và độ nét là HAI điều kiện độc lập, phải đạt cả hai.** K09 chỉ 1051x1497 — cũng dưới chuẩn.
3. **(ĐỘ SÁNG) Độ sáng của video = độ sáng của ảnh vào, truyền y nguyên.** K01 sáng 129 → C01 ra 119. Mọi ảnh vào sau chỉ 97–103 → video ra ~100 (tối hơn chuẩn 19 điểm). Đáng chú ý: **K10.png chỉ sáng 86,6 — ảnh K dựng mới cũng bị tối.** Vậy phải ép sáng Ở KHÂU DỰNG ẢNH, gamma hậu kỳ chỉ làm bóng đổ bị xám.

### Đã loại trừ (không phải nguyên nhân)
- **Khâu tải về:** file trong kho trùng từng byte với file Gemini tải về. Sạch.
- **Độ phân giải Gemini xuất ra:** mọi clip, kể cả C01 bản gốc (`Downloads/gemini_generated_video_d3fa234e.mp4`), đều là **720x1280**. Không có clip nào được Gemini cho 1080p, nên đây không phải chỗ chênh lệch.
- **Dung lượng / bitrate thấp** (C01 2,31 Mbps vs C21 1,00 Mbps) là **hệ quả** của ảnh vào ít chi tiết, không phải nguyên nhân.
- **Mô hình Neon / Tự động, độ dài prompt:** ảnh hưởng độ bám lệnh (khẩu hình, máy tĩnh), **không có bằng chứng nào** cho thấy đổi độ nét. Phòng không ghi lại mô hình/tài khoản theo từng clip — đây là **lỗ hổng dữ liệu phải bịt từ nay** (xem bước 5).

### Mốc chuẩn phải đổi
C01 không phải mốc tốt nhất. **C16 = 5,58 mới là mốc, và nó đạt được 100% ở khâu đầu.** Chuẩn mới:

| Chỉ số | Chuẩn |
|---|---|
| Nét ẢNH đầu vào | **≥ 6,0** |
| Kích thước ảnh | **≥ 1440x2560**, chuẩn vàng **1530x2720** (như K11) |
| Sáng ảnh đầu vào | **119–130** |
| Nét VIDEO ra | **≥ 4,5** (đạt tốt ≥ 5,0) · dưới 3,2 là không đạt |
| Sáng video ra | **115–125** |

---

## 2. CHECKLIST — ai làm bước nào

### Bước 1 — `phim-kichban`: không để kịch bản ép nối khung
- [ ] Mỗi clip 10s là **một cú máy độc lập, có ảnh K riêng**, không phải một đoạn của cú dài.
- [ ] Cùng địa điểm vẫn tách góc: toàn cảnh / trung cảnh 2 người / cận mặt / cận bàn tay–đạo cụ / qua vai. Ghi rõ **góc máy** trong `mo_ta_canh`.
- [ ] Đối thoại dài: cắt theo **lượt nói**, mỗi lượt một góc, mỗi góc một ảnh K.
- [ ] **Tối đa 2 clip liền nhau dùng chung một góc.** Không bao giờ để 10 clip liên tiếp cùng góc như T1-C13→C22 hiện nay.
- [ ] Thêm cột **`nguon_anh`** vào `kichban.xlsx` (sau `anh_tham_chieu`), giá trị: `K_MOI` (mặc định) · `K_CO` (dùng lại ảnh K đã có, phải vẫn ≥1440x2560). **Bỏ hẳn giá trị "nối khung".**
- [ ] Giữ mạch khi cắt nhiều: thoại vắt qua cắt · đạo cụ dẫn đường · hướng nhìn khớp · khoá ánh sáng + trang phục + vị trí theo `bible.json`.
- [ ] **Giao trước cho `phim-anh` danh sách ảnh K cần dựng, TRƯỚC khi chạy video clip nào.**

### Bước 2 — `phim-anh`: ảnh đầu vào phải qua "cổng kiểm 3 số"
- [ ] Dựng ảnh K **mới** cho từng clip. **CẤM tuyệt đối trích khung video làm ảnh đầu vào cho Gemini.**
- [ ] **PNG, không JPG** (JPG gài khối 8x8 + ringing — đúng loại nhiễu đã làm mờ C17→C22; PNG giữ màu 4:4:4).
- [ ] Yêu cầu ChatGPT/Gemini xuất **≥ 1530x2720**. Ảnh ra nhỏ hơn 1440 chiều rộng thì **dựng lại**, không phóng to.
- [ ] Trong lệnh dựng ảnh, **tả ánh sáng cụ thể để ảnh sáng sẵn**, ví dụ: `bright warm ceiling tube lights inside the gold shop plus daylight from the open shop front; faces clearly lit, no dark shadows on faces, overall bright even exposure`. Không ra lệnh "sáng hơn" chung chung.
- [ ] Khoá máy quay bằng CHỮ trong `bible.json` cho từng địa điểm (góc nhìn, cao độ máy, khoảng cách, ai đứng bên nào, chiếm bao nhiêu % chiều cao khung, hướng sáng) — chữ chống trôi qua nhiều chat tốt hơn ảnh đính kèm.
- [ ] **Cổng kiểm 3 số, đo xong mới được upload:** kích thước ≥1440x2560 · nét ≥6,0 · sáng 119–130. Không đạt → dựng lại ảnh, không upload.
- [ ] Lưu mọi ảnh đầu vào thành `anh\_input\T1C21_input.png` theo mã clip, để truy được clip nào mờ vì ảnh nào.

### Bước 3 — `phim-video`: dựng trên Gemini
- [ ] Chọn **tỉ lệ dọc 9:16 trước khi gửi**. Không bao giờ dựng ngang rồi crop (mất ~44% pixel).
- [ ] Chọn mô hình có tên (**Neon "Phân tích sâu hơn"**, Hydrogen khi hết hạn mức), **không để "Tự động"**.
- [ ] Gộp prompt thành **1 dòng duy nhất** rồi bấm gửi (luật 2b — 1 lần gửi = 1 video).
- [ ] Thêm đúng **1 dòng** này dưới dòng STATIC CAMERA của mọi prompt:
  `IMAGE FIDELITY: keep the exact sharpness, colors and lighting of the input image; subject in sharp focus edge-to-edge, clean crisp detail on faces and gold jewelry, no soft focus, no haze, no bokeh, no motion blur, no film grain, no depth-of-field blur (keep the original 3D animation style, not photorealistic).`
- [ ] **KHÔNG viết:** "cinematic", "4K", "8K", "ultra HD" — "cinematic" kéo mô hình vào xoá nền + hạt phim, mờ nặng nhất.
- [ ] Tải **bản gốc**, không dùng nút chia sẻ/liên kết.
- [ ] **Ghi lại mô hình + tài khoản đã dùng cho từng clip** (lỗ hổng dữ liệu hiện nay). Nếu một tài khoản cho điểm nét lệch hẳn thì đó là tin quan trọng.

### Bước 4 — `phim-video`: đo ngay, trước khi vào kho
Đo **ngay khi vừa tải về, trước khi copy vào `video\`** — đo sau là đã trễ.

```
ffmpeg -v info -ss 1 -i FILE -frames:v 20 -vf "scale=720:1280,convolution='0 -1 0 -1 4 -1 0 -1 0':'0 -1 0 -1 4 -1 0 -1 0':'0 -1 0 -1 4 -1 0 -1 0',signalstats,metadata=print:key=lavfi.signalstats.YAVG" -f null - 2>&1 | sed -n 's/.*YAVG=\([0-9.]*\).*/\1/p'
```
- [ ] **Chốt một mốc duy nhất cho mọi clip: `-ss 1`**, 20 khung, `scale=720:1280`, `-v info`, lấy **trung bình** (không lấy khung đơn). Đo mốc khác thì số không so sánh được.
- [ ] Đo luôn **độ sáng** (bỏ phần `convolution`) và ghi **kích thước + dung lượng byte** bằng `ffprobe`. Dung lượng dưới ~3 MB là cờ đỏ sớm.
- [ ] Ghi số đo vào cột **`do_net`** của `kichban.xlsx`.

### Bước 5 — xử lý khi không đạt (KHÔNG hậu kỳ)
| Kết quả đo | Xử lý |
|---|---|
| Video ≥ 4,5 | Đạt → trình anh Trương duyệt |
| Video 3,2 – 4,5 | Kiểm ảnh vào: ảnh < 6,0 hoặc < 1440px → **dựng lại ảnh K rồi làm lại clip** |
| Video < 3,2 | **Không đạt. Dựng lại ảnh K đạt chuẩn và làm lại clip trên Gemini.** Cấm giao bản vá hậu kỳ |
| Ảnh đã đạt cả 3 số mà video vẫn < 3,2 | Làm lại **1 lần** trên Gemini với cùng ảnh; vẫn mờ → báo anh Trương, nghi cảnh chuyển động quá mạnh, `phim-kichban` viết lại cho cảnh tĩnh hơn |

### Bước 6 — `phim-kiemduyet`
- [ ] Không trình anh Trương bất kỳ clip nào chưa có **số đo nét + sáng** kèm theo.
- [ ] Không ghi `dat` vào `trangthai.json` cho clip dưới chuẩn, kể cả khi nội dung diễn xuất tốt.

---

## 3. Ý KIẾN KHÁC NHAU TRONG PHÒNG — và lý do chốt

| Vấn đề | Các ý | Chốt |
|---|---|---|
| Nối khung clip trước | `phim-anh` + `phim-video`: cho phép nối nhưng bắt buộc ESRGAN ảnh lên 1440 trước; `phim-kichban`: gần như không bao giờ bắt buộc nối, nối là dấu hiệu kịch bản viết cú quá dài | **Theo `phim-kichban`: cấm hẳn.** Anh Trương không chấp nhận ESRGAN ở bất kỳ khâu nào, kể cả khâu ảnh. Số đo chứng minh ngay mắt nối ĐẦU TIÊN (C19 = 2,35) đã rơi dưới chuẩn → không có "chuỗi nối an toàn" nào tồn tại |
| Bao lâu nạp lại ảnh K mới | `phim-video`: mỗi 4–5 clip; `phim-anh`: mỗi 3 clip | **Mỗi clip một ảnh K.** Hai đề xuất trên đều dựa trên giả định còn được nối khung — giả định đó đã bị bỏ |
| Ép sáng | `phim-video` + `phim-anh`: tả ánh sáng trong prompt trước, gamma chỉ để vá | **Chỉ tả trong prompt (của ảnh VÀ của video).** Bằng chứng mới: sáng video = sáng ảnh vào, nên sửa ở ảnh là xong. K10 sáng 86,6 cho thấy khâu dựng ảnh đang để ảnh tối — đó mới là chỗ phải sửa |
| Mốc `-ss` khi đo | file memory ghi `-ss 5`, bằng chứng của phòng dùng `-ss 1` | **`-ss 1`.** Clip 8–10s, giây 5 nhiều clip đã vào chuyển động mạnh nên bị trừ điểm oan |
| Mốc chuẩn độ nét | memory cũ: C01 = 3,17 | **Đổi sang ≥ 4,5 (mốc C16 = 5,58).** C01 bản gốc đo lại chỉ 3,04 và bị kéo xuống vì ảnh K01 quá nhỏ — lấy nó làm chuẩn là đóng băng một lỗi |
| Từ khoá độ nét trong prompt | `phim-video`: giúp nhẹ, nhưng "crisp/high detail" dễ làm trôi sang ảnh thật, "bright" dễ bay màu vàng | Dùng **đúng 1 dòng IMAGE FIDELITY** ở bước 3 — cấm 5 thứ gây mờ thay vì khen "nét", và khoá phong cách ở cuối câu |

---

## 4. Việc cần anh Trương quyết

1. **Cho dựng thêm ảnh K mới** cho các clip phải làm lại (ước ~12–16 ảnh cho T1-C13…C22 và Tập 2) — không thêm nhân vật, không thêm bối cảnh mới.
2. **Cho viết lại nhịp cắt T1-C13…C22** (cùng số clip, cùng nội dung, chỉ đổi góc máy) để mỗi clip có ảnh K riêng.
3. **Làm lại những clip nào:** chỉ C17–C22 (dưới 3,2), hay cả các clip 3,2–4,5 để toàn tập bằng mức C16.

## 5. Cảnh báo cần xử lý ngay
Script làm nét đã **ghi đè `video\T1-C01.mp4`** bằng bản hậu kỳ 1440x2560 (31,8 MB). Bản Gemini gốc của C01 còn ở `C:\Users\Admin\Downloads\gemini_generated_video_d3fa234e.mp4` (720x1280, 4.102.160 byte, nét 3,04) — cần phục hồi về kho. Cũng còn `video\T1-C02_tam.mp4` và `video\_cu\T1-C19_NET1440.mp4`, `video\_cu\T1-C20_NET_SANG.mp4` là bản hậu kỳ, nên xoá để không lẫn.
