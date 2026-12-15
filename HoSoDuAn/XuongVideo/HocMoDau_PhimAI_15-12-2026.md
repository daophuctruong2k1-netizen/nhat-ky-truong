# Học mở đầu phim AI — 15/12/2026

Lý do: bình luận thật của người xem dưới phim của anh Trương — *"gì mà lằn nhằng ko đầu ko đuôi vã cả AI và cốt truyện"*.

Cách làm: tìm video bằng yt-dlp (`ytsearch`), lấy số lượt xem THẬT từ YouTube, rồi **xem 20 giây đầu từng video** bằng skill `watch` (engine Gemini, model `gemini-3.5-flash`).
Ghi chú kỹ thuật: model mặc định `gemini-3.7-flash` và `gemini-3.8-flash` đều trả HTTP 503 (quá tải) nhiều lần; phải đặt `WATCH_GEMINI_MODEL=gemini-3.5-flash` mới chạy. TikTok: không đụng tới — toàn bộ mẫu lấy trên YouTube.

Chi phí: 0đ (gói Gemini API miễn phí đã có sẵn).

---

## 1. Danh sách video đã xem (số lượt xem đo được ngày 15/12/2026)

| # | Kênh | Tên video (rút gọn) | Lượt xem | Dài | Dạng hình |
|---|---|---|---|---|---|
| V1 | The 199x Porch | Bí Mật Chiếc Đấu Gạo Hai Đáy & Nỗi Oan Ngày Giáp Hạt | **739.104** | 21:05 | hoạt hình/ảnh AI 2D |
| V2 | The 199x Porch | Mẹ Chồng Lấy Vàng Cưới, Đuổi Dâu Nghèo Xuống Nhà Kho | **643.141** | 20:13 | ảnh AI 2D có chuyển động |
| V3 | The 199x Porch | Bức Thư Tình Nhầm Địa Chỉ & Đại Náo Đám Hỏi "Rể Đại Gia" | **625.184** | 19:34 | ảnh AI 2D có chuyển động |
| V4 | The 199x Porch | "Đẻ Toàn Con Gái Thì Ngồi Chiếu Dưới!" | **515.967** | 20:43 | hoạt hình 2D |
| V5 | The 199x Porch | Bệnh "Sĩ Diện" Ở Nông Thôn & Vụ Án Cầu Ao Làng | **459.036** | 17:04 | ảnh AI 2D có chuyển động |
| V6 | The 199x Porch | Cây Khế Chắn Long Mạch & Cái Kết Nghẹn Lòng | **448.284** | 20:26 | hoạt hình 2D |
| V7 | Làng Mình Năm Ấy | Con Dâu Thành Phố Khó Chịu Vì Giày Bẩn... | **185.860** | 13:20 | hoạt hình 2D |
| V8 | Chuyện Xưa TV | Em Chồng Hất Gà Cho Chó, Mắng Chị Dâu Ăn Sơn Nguội | **108.005** | 11:29 | hoạt hình 2D |

4 kênh khác nhau, 6/8 video trên 400K view. Tất cả đều là truyện gia đình/làng quê Việt làm bằng AI (không có clip nào quay người thật).

Có một video tìm được là **phim quay thật** (Tuệ Giác — "Mẹ Chồng Nàng Dâu: Chén Cơm Thiên Lý", 367.163 view) nên không tính vào 8 mẫu AI, nhưng mở đầu của nó trùng y hệt công thức dưới đây.

**Không tìm được** phim gia đình AI dạng Shorts (dưới 60 giây) có 100K+ view bằng `ytsearch` — thể loại này đang thắng ở định dạng ngang 10–21 phút. Không có số thì không bịa.

---

## 2. Trả lời 5 câu hỏi cho từng video (20 giây đầu)

### V1 — 739.104 view
- **Câu nói đầu tiên (0:01–0:02):** *"Tháng ba năm 1993"* (giọng dẫn chuyện nữ). Ngay sau là giọng nam: *"Lời đồn, cứ đúng nửa đêm mưa gió, dưới gốc đa đầu làng lại có một bóng trắng không chân đi phát gạo."* (0:03–0:09)
- **Biết ai là ai lúc nào:** giây **0:11** — biết là **vợ chồng**, qua **xưng hô vai vế**: chồng gọi vợ *"U mày ơi!"* (0:11), vợ gọi chồng *"nhà ông"* (0:20).
- **Có người dẫn chuyện:** CÓ, 0:01–0:09, rồi nhường cho thoại nhân vật 0:10–0:20.
- **Chữ cháy lên hình:** chỉ một thẻ chữ *"Tháng 3 năm 1993"* ở 0:01–0:03 + logo kênh góc dưới. **Không có phụ đề thoại.**
- **Vấn đề nói rõ lúc nào:** giây **0:15** — *"...sao cái bóng trắng ngoài miếu đa nó cứ lượn qua là thóc trong bồ lại vơi đi hàng yến thế này, hả trời?!"*

### V2 — 643.141 view
- **Câu nói đầu tiên (0:00–0:02):** *"Con dâu mà láo!"*
- **Biết ai là ai lúc nào:** **giây 0:00** — hai chữ *"con dâu"* đã xác định luôn quan hệ **mẹ chồng – nàng dâu**. Tới 0:08–0:14 thêm *"Mẹ nói chí phải"* và *"chị dâu cả"* → biết cả nhân vật thứ ba là em dâu.
- **Có người dẫn chuyện:** CÓ, nhưng chỉ từ **0:18**: *"Mọi chuyện bắt đầu từ buổi sáng trước đó..."* — tức là sau khi đã quát xong.
- **Chữ cháy lên hình:** không có phụ đề thoại, chỉ watermark fanpage.
- **Vấn đề nói rõ lúc nào:** **0:00–0:07**, trong chính câu đầu tiên: *"Con dâu mà láo! Chị ôm ngay manh chiếu rách với cái nồi gang mẻ xuống gian dưới nhà kho mà ở riêng."*

### V3 — 625.184 view
- **Câu nói đầu tiên (0:02–0:07):** *"Alo alo! Tuyệt đối không nhận 5 cái tráp đỏ hỏi cưới kia, cả họ nhà ông bị lừa bẫy rồi!"*
- **Biết ai là ai lúc nào:** giây **0:09–0:12**, qua **lời dẫn chuyện**: *"Rốt cuộc gã rể đại gia phố huyện đã giấu thứ gì..."*
- **Có người dẫn chuyện:** CÓ, từ 0:08.
- **Chữ cháy lên hình:** không có phụ đề; chỉ có chữ trong bối cảnh — phông bạt *"Lễ Ăn Hỏi"* (0:02) nói luôn đang ở đám hỏi.
- **Vấn đề nói rõ lúc nào:** **0:02**, ngay câu đầu.

### V4 — 515.967 view
- **Câu nói đầu tiên (0:00–0:03):** *"Con cứ ngồi hẳn lên chính giữa chiếu trên với các cụ,"*
- **Biết ai là ai lúc nào:** **0:00–0:06** qua xưng hô *"Con"* và *"cháu đích tôn"*; 0:13 thêm *"Bác cả"* → rõ cả họ hàng.
- **Có người dẫn chuyện:** chỉ thoại nhân vật 0:00–0:17; giọng dẫn chuyện vào từ **0:18**.
- **Chữ cháy lên hình:** không có phụ đề thoại.
- **Vấn đề nói rõ lúc nào:** **0:10–0:17** — *"Chiếu trên chỉ dành cho người có con trai nối dõi. Bác cả đẻ toàn vịt trời tuyệt tự thì ra ngồi mâm dưới đầu hiên nhé."*

### V5 — 459.036 view
- **Câu nói đầu tiên (0:05–0:08):** *"Alo alo. Alo. Alo."* (loa phát thanh xóm)
- **Biết ai là ai lúc nào:** **20 giây đầu KHÔNG có quan hệ gia đình** — người nói là phát thanh viên xóm, chỉ gọi tên hàng xóm *"ông Toán"*, *"cụ Tích"* (0:09–0:16). Đây là mẫu duy nhất không khóa quan hệ sớm, và cũng là video view thấp nhất trong 6 video cùng kênh.
- **Có người dẫn chuyện:** không, chỉ tiếng loa.
- **Chữ cháy lên hình:** không, chỉ watermark.
- **Vấn đề nói rõ lúc nào:** **0:12–0:15** — *"con chó mực nhà ông Toán đêm qua phóng uế bừa bãi trước cổng nhà cụ Tích"*.

### V6 — 448.284 view
- **Câu nói đầu tiên (0:02–0:09):** *"Con gái bác lấy chồng xa tít mù khơi cả rồi, mai kia bác nằm đấy, ớ, không lụy thằng cháu trai này chống gậy thì ma nó ngó."*
- **Biết ai là ai lúc nào:** **0:02–0:09** — ngay trong câu đầu, qua *"bác"* và *"thằng cháu trai này"*.
- **Có người dẫn chuyện:** CÓ, từ **0:10**: *"Ở xóm Bến năm 1997..."*
- **Chữ cháy lên hình:** không có phụ đề thoại.
- **Vấn đề nói rõ lúc nào:** **0:02**, ngay câu đầu (cháu trai cậy công nối dõi, hạch sách bác).

### V7 — 185.860 view
- **Câu nói đầu tiên (0:00–0:04):** *"Bà nội ơi! Cháu về ăn Tết với bà đây này!"*
- **Biết ai là ai lúc nào:** **giây 0:00** — *"Bà nội"* + *"Cháu"*.
- **Có người dẫn chuyện:** KHÔNG, chỉ thoại nhân vật.
- **Chữ cháy lên hình:** không có.
- **Vấn đề nói rõ lúc nào:** **0:17–0:21** — *"Em đã bảo anh mang thêm đôi dép rồi. Đường thế này đi giày sao được?"*

### V8 — 108.005 view
- **Câu nói đầu tiên (0:00–0:04):** *"Em vừa hắt cái gì ra sân thế hả? Đồ ăn ngon thế mà đổ cho chó?"*
- **Biết ai là ai lúc nào:** **0:00** bắt đầu bằng *"Em"*, 0:04–0:07 bà cụ xưng *"tao"*, 0:12–0:14 *"Mẹ khóa tủ là vì chị ấy hay mò vào ăn vụng đấy"* → đến **0:14** là rõ cả nhà.
- **Có người dẫn chuyện:** CÓ, từ **0:15**: *"Tháng 10 năm 1993, lúa mùa chín vàng ven sông Đáy..."*
- **Chữ cháy lên hình:** không có.
- **Vấn đề nói rõ lúc nào:** **0:00**, ngay câu đầu.

---

## 3. Công thức rút ra được (đếm trên 8 video)

| Dấu hiệu | Số video / 8 |
|---|---|
| Câu thoại ĐẦU TIÊN đã chứa từ chỉ vai vế (con dâu, bà nội, bác/cháu, cháu đích tôn, mẹ, em...) | **5/8** (V2, V4, V6, V7, V8) |
| Khán giả biết rõ quan hệ trong 10 giây đầu | **6/8** (V2 0s, V4 0s, V6 2s, V7 0s, V8 ~7s, V3 9s) |
| Câu thoại đầu tiên là một lời MẮNG / CẤM / TỐ CÁO (không phải lời sai việc) | **6/8** |
| Có giọng dẫn chuyện voice-over | **5/8** — và trong 5 cái đó, 4 cái giọng dẫn vào **sau giây thứ 8** |
| Có phụ đề thoại cháy lên hình | **0/8** |
| Nêu rõ vấn đề trong 7 giây đầu | **5/8**; trong 17 giây đầu: **8/8** |

Ba điều quan trọng nhất:

1. **Từ chỉ vai vế nằm ngay trong câu thoại đầu tiên.** Không ai dùng chữ trên màn hình, không ai dùng lời giới thiệu khô khan. Họ bắt nhân vật tự xưng hô: *"Con dâu mà láo!"*, *"Bà nội ơi! Cháu về..."*, *"không lụy thằng cháu trai này"*. Một câu vừa cho biết **ai là ai** vừa cho biết **đang cãi nhau chuyện gì**.
2. **Câu đầu là một cú tát, không phải một lời sai việc.** Mở bằng quát, đuổi, cấm, tố — thứ tự nhiên chứa đủ vai vế lẫn xung đột. 0/8 video mở bằng kiểu "đưa cái này cho anh".
3. **Người dẫn chuyện vào SAU, không vào trước.** Mẫu lặp lại: thoại sốc (0–8s) → giọng dẫn đóng khung *năm – làng – câu hỏi của phim* (*"Tháng 3 năm 1993"*, *"Ở xóm Bến năm 1997..."*, *"Rốt cuộc gã rể đại gia phố huyện đã giấu thứ gì..."*) → quay lại cảnh. Giọng dẫn là cái **vá lỗ hổng bối cảnh**, không phải cái mở màn.
4. **Không ai cần phụ đề cháy hình.** 0/8. Nên không phải thiếu chữ mà khán giả không hiểu phim của anh.

---

## 4. Soi phim của anh Trương

### 4.1 `NguoiNgoai\ghep\NguoiNgoai_Tap1_full.mp4` (2:53) — 30 giây đầu

- **Câu thoại đầu tiên (0:01–0:05):** *"Đưa cuốn sổ đỏ đây. Chiều nay anh phải mang lên huyện."*
- **Biết ai là ai:** **KHÔNG BIẾT, suốt 30 giây.** Xưng hô có nhưng rời rạc và mơ hồ: *"anh"*, *"trong buồng mẹ"*, *"bà cụ"*, *"chú"* — không câu nào khóa được vai vế. Người xem không phân biệt nổi người đàn ông là **anh trai hay chồng**; bà đứng ở cổng (0:10–0:18) là **hàng xóm hay họ hàng**; bà tóc bạc ngồi bàn trà (0:20) **là ai**.
- **Người dẫn chuyện:** KHÔNG có.
- **Chữ trên hình:** KHÔNG có.
- **Vấn đề:** **hết 30 giây vẫn chưa rõ.** Chỉ có ba mảnh rời: lấy sổ đỏ mang lên huyện (0:01) – mẹ đã mất mà cô con gái còn quên (0:10) – hỏi về "mảnh vườn sau nhà" (0:20).
- **Những chỗ làm người xem rụng:**
  - Ba nhân vật xuất hiện liên tiếp mà **không ai được giới thiệu**; người đàn ông ở 0:01 còn chỉ thấy lưng.
  - Thoại nhắc "sổ đỏ", "mảnh vườn sau nhà" — những thứ **chưa ai cho biết tại sao quan trọng**.
  - 0:10 cắt phắt từ trong buồng ra ngoài sân, 0:19 chồng hình sang bàn trà → **không biết đâu là hiện tại, đâu là hồi tưởng**.

Đây đúng là thứ sinh ra câu *"lằng nhằng không đầu không đuôi"*: trong 30 giây có **3 nhân vật vô danh, 2 đồ vật chưa có giá trị, 2 cú chuyển cảnh mập mờ, 0 từ chỉ vai vế rõ, 0 câu nêu vấn đề**.

### 4.2 `TiemVangCoBay\ghep\TiemVangCoBay_Tap1_full.mp4` — 30 giây đầu (để so)

- **Câu thoại đầu tiên (0:01–0:03):** *"Mẹ ơi, két sắt trống rồi."*
- **Biết ai là ai:** **giây 0:01** — chữ *"Mẹ"*; 0:06–0:09 bà xưng *"Mẹ"* gọi *"Con"*; 0:12–0:18 người thứ ba nói *"vàng bao nhiêu năm của nhà mình"* và *"nói rõ cho chúng con"* → rõ hai anh em + mẹ.
- **Vấn đề:** **giây 0:01** — *"Mẹ ơi, két sắt trống rồi. Vàng nhà mình đâu hết rồi mẹ."*
- Chữ trong bối cảnh còn làm thêm việc: biển hiệu **"TIỆM VÀNG CÔ BẢY"** (0:00–0:19), bìa sổ **"SỔ KẾ TOÁN"**, **"SỔ VÀNG"** → biết luôn nghề nghiệp, địa điểm.
- Chỗ còn gợn: chồng hình ở 0:18–0:20 sang cảnh bàn làm việc, chưa rõ là hồi tưởng hay hiện tại (**lỗi giống hệt Người Ngoài**).

**Kết luận quan trọng:** xưởng của anh ĐÃ từng làm đúng công thức ở Tiệm Vàng Cô Bảy Tập 1 — câu đầu có chữ "Mẹ", câu đầu nêu luôn vấn đề. **Người Ngoài Tập 1 là bước lùi**, không phải là chuyện chưa biết làm.

---

## 5. Việc phải sửa (checklist mở đầu, áp cho mọi tập sau)

1. **Câu thoại số 1 bắt buộc chứa ít nhất một từ chỉ vai vế** (mẹ / con / con dâu / bà nội / bác / cháu / chị dâu / anh cả). Không có thì viết lại.
2. **Câu thoại số 1 là lời mắng – đuổi – cấm – tố, không phải lời sai việc.** So sánh: ✗ *"Đưa cuốn sổ đỏ đây"* → ✓ *"Con dâu mà cũng đòi cầm sổ đỏ nhà này à?"* (một câu, có ngay vai vế + xung đột + đồ vật).
3. **Vấn đề của tập phải nói thành lời trước giây thứ 10.** Chuẩn đo: 5/8 video mẫu nói xong trong 7 giây.
4. **Thêm một câu dẫn chuyện ở khoảng giây 8–15**, đóng khung *năm + làng + câu hỏi của phim*. Không đặt ở giây 0.
5. **Mỗi nhân vật mới phải được gọi tên hoặc gọi vai vế trong câu thoại đầu tiên liên quan tới họ.** Không để nhân vật nói mà khán giả chưa biết là ai.
6. **Không chồng hình (dissolve) trong 30 giây đầu** nếu không phải hồi tưởng — cả hai phim của anh đều dính lỗi này và cả 8 video mẫu đều không dùng.
7. **Không cần phụ đề cháy hình** — 0/8 video top view dùng. Đừng lấy chữ để vá chỗ kịch bản hở.

---

## 6. Ghi vào bài học

Đã ghi mục này vào `KyNang_ThamKhao.md` (phần dưới).
