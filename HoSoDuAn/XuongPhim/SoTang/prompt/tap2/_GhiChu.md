# Lệnh ảnh Tập 2 — đợt 1 (3 ảnh chuẩn + K01–K08), làm 16/12/2026

- Mỗi file `.txt` trong thư mục này là THÂN lệnh (đã gộp 1 dòng). Khi gõ vào ChatGPT,
  phía trước luôn thêm một ĐOẠN DẪN về ảnh tham chiếu đính kèm, đại ý:
  "ẢNH ĐÍNH KÈM = KHOÁ PHONG CÁCH: bám đúng mức cách điệu, da matte như đất sét không lỗ chân lông,
   mắt to kiểu hoạt hình, độ sáng. KHÔNG chép bố cục / nền / nhân vật của ảnh đó."
  Kèm thêm câu chỉ rõ nhân vật nào trong ảnh tham chiếu là nhân vật nào trong cảnh mới.

- Ảnh tham chiếu đã dùng:
  * `anh/K13.png` (Tập 1) — khoá phong cách + nhân vật THẮNG, HOA
  * `anh/K17.png` (Tập 1) — khoá phong cách + nhân vật KHANG + bối cảnh ngõ gạch
  * `anh/HoSo_OngDung.png` — nhân vật ÔNG DŨNG
  * crop mặt bà cô từ `anh/K10.png` (Tập 1) — CHỈ dùng làm tham chiếu nhận dạng,
    đã dặn rõ "ảnh này vẽ quá thật, đừng chép cách vẽ" vì K10 có nếp nhăn/lỗ chân lông.

- KHÔNG viết tên hãng phim / tên phim trong bất kỳ lệnh nào (khác bible cũ, đã sửa luật trong bible.json).
- Khối ép chất hoạt hình dùng nguyên văn:
  "3D STYLIZED CARTOON RENDER: smooth matte clay-like skin with NO pores and no skin texture,
   large stylised cartoon eyes, simplified rounded cartoon features and proportions,
   soft cel-like cartoon shading, soft diffused shadows, clearly a drawn animated character,
   NOT photorealistic, NOT a photograph, NOT realistic skin, animated movie look."

- Hậu kỳ mọi ảnh: Real-ESRGAN x4 (`D:\vinex-ai\esrgan`) -> `chuanhoa_anh.py` -> 1530x2720, sáng 138.
- Ảnh K của Tập 2 lưu ở `anh/tap2/` để KHÔNG đè lên K01–K24 của Tập 1 đang nằm ở `anh/`.

---

# Đợt 2 + đợt 3 — K09–K24, làm 16/12/2026

- Thân lệnh của K09–K24 nằm ở `K09.txt` … `K24.txt` trong thư mục này (đã gộp 1 dòng).
  Khi gõ vào ChatGPT, phía trước luôn thêm đoạn dẫn "THE ATTACHED IMAGES ARE A STYLE LOCK…"
  nói rõ ảnh nào là nhân vật nào, ảnh nào là bối cảnh, và câu "Do NOT copy the attached compositions."
- Ảnh tham chiếu đã đính kèm theo nhóm:
  * K09 (ngõ gạch): `anh/K13.png`, `anh/K17.png` (Tập 1) + `anh/tap2/K08.png`
  * K10–K13 (chợ Nôm, CÙNG MỘT CHAT để bốn khung khớp nhau): `anh/K13.png`, `anh/Boicanh_ChoNom.png`, `anh/HoSo_BaHanh.png`
  * K14 (sân, nắng trưa): `anh/K17.png` + `anh/tap2/K03.png`, có dặn "no third person at all"
  * K15–K16 (gian nhà chính, cùng chat): `anh/K17.png`, `anh/tap2/K04.png`, `anh/tap2/K06.png`
  * K17 (sân, cả làng ngoài cổng): `anh/K17.png`, `anh/tap2/K03.png`, `anh/K13.png`
  * K18–K21 (cận đồ vật + hiên, cùng chat): `anh/tap2/K04.png`, `anh/K13.png`
  * K22 + K24 (sân chiều muộn, cùng chat): `anh/HoSo_OngDung.png`, `anh/tap2/K03.png`, `anh/K17.png`
  * K23 làm trong chat cận đồ vật để cuốn sổ A5 nâu đất giống hệt K18
- Luật riêng đợt này, đã viết thẳng vào lệnh:
  * Cảnh "0 mặt" (K11, K13, K18, K21, K23) mở đầu bằng khối CRITICAL RULE "NOT ONE HUMAN FACE ANYWHERE".
  * Khung chợ và khung có dân làng đều có "BACKGROUND/CROWD RULE": khách chợ và người làng chỉ
    thấy LƯNG, cấm mặt kể cả nhoè.
  * K19 (trước bàn thờ): ép ảnh thờ nằm KHUẤT HẲN sau vai Khang để không lọt mặt thứ hai.
  * K13 (rút biên nhận): nhấn "rút ra rồi đặt xuống", cấm xé, cấm giằng, hai bàn tay cách nhau.
  * K24: nhấn mạnh thềm nhà TRỐNG, Khang biến mất.
- K18 phải vẽ lại 1 lần (bản đầu bìa sổ giống da tối và ba mẩu giấy quá vuông vức như thẻ đánh dấu).
- Hậu kỳ: Real-ESRGAN x4 (`D:\vinex-ai\esrgan`) -> `chuanhoa_anh.py` -> 1530x2720, sáng 138.
- File gốc tải về nằm ở `anh/tap2/_raw/K09_raw.png` … `K24_raw.png`, bản phóng ở `_raw/up/`.
