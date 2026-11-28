# Phim mới: "Tết Về Bên Ông Bà"

Dự án phim Tết mới, đăng trên kênh Chuyện Làng Việt. Nối từ cốt truyện tham khảo một video TikTok (kênh "Mùa hoa cải": ông bà giận dỗi vì nồi cơm khê) — giữ nguyên nội dung/thoại ông bà, đổi thiết kế nhân vật, sau này viết tiếp sang bối cảnh chợ Tết quê và các con về ăn Tết (Tập 2, tạm dừng — xem Trạng thái).

**Chuẩn giọng: toàn bộ nhân vật nói giọng Bắc (không phải giọng Nam), đúng tuổi nhân vật, không đổi giữa các clip.**

**Phong cách hình ảnh: TẢ THỰC (photorealistic 3D CGI).**

**Công cụ video: GEMINI** (24/11/2026) — Muse liên tục lỗi giọng lẫn vùng miền/lẫn mặt dù đã thử nhiều cách khóa bằng mô tả chữ.

## QUY TẮC CHUẨN: mỗi CẢNH = 1 clip Gemini 10 giây, có thể gộp 2-3 người nói

Giữ nguyên cách làm như Tập 1: **mỗi clip Gemini dài 10 giây và tương ứng với 1 cảnh** (có thể chứa 2-3 câu thoại của nhiều người, theo khuôn SPEAKER SCRIPT tách rõ từng người theo mốc thời gian). KHÔNG mặc định tách thành 1-video-1-người ngay từ đầu.

**Chỉ khi nào 1 cảnh bị lỗi lặp lại 2-3 lần liên tiếp** (lẫn giọng, đảo giọng, nhảy cảnh giữa chừng, đứng hình không chuyển động...) mới chuyển sang cách dự phòng: tách CHỈ đoạn/người bị lỗi đó thành 1 clip solo riêng (người đó nói suốt, lặp lại câu 2 lần), rồi cắt–ghép đoạn đó vào clip chính bằng ffmpeg — không cần tách toàn bộ cảnh.

**Khuôn lệnh chuẩn cho 1 cảnh nhiều người nói (SPEAKER SCRIPT), 10 giây — LUÔN VIẾT ĐẦY ĐỦ, không viết tắt "giữ nguyên như trên":**
```
STYLE LOCK: giữ nguyên phong cách render photorealistic 3D CGI của khung hình đầu tiên trong mọi khung hình.
STATIC CAMERA: máy quay đứng yên hoàn toàn, không lia, không zoom.

Dùng ảnh tải lên làm FIRST FRAME. GIỮ NGUYÊN bố cục, vị trí đứng và số lượng người chính xác như trong ảnh suốt clip — không ai đổi vị trí, không ai biến mất, không ai bị thay bằng người khác. Chỉ cho phép: miệng mấp máy khi nói, tay/đầu cử động nhẹ tự nhiên (không yêu cầu nhân vật di chuyển/chạy trong khung hình — dễ khiến Gemini vẽ lại bố cục).

SPEAKER SCRIPT (làm đúng theo thứ tự, tại mỗi thời điểm chỉ 1 người mấp máy miệng):
[0:00–0:0X] SPEAKER: [Tên] ([mô tả ngoại hình khóa đầy đủ], [giọng khóa đầy đủ]): "[câu thoại]" — SILENT: tất cả nhân vật khác, đứng yên, miệng khép, không mấp máy.
[... các mốc tiếp theo ...]

QUY TẮC: tại mọi thời điểm chỉ đúng 1 người mấp máy miệng, không bao giờ 2 người cùng nói. Mọi nhân vật khác đứng yên đúng vị trí, đúng khuôn mặt như ảnh gốc suốt clip.
Âm thanh nền: không nhạc, không phụ đề, không chữ, không watermark.
```

**Khuôn lệnh dự phòng (chỉ dùng khi 1 người/đoạn bị lỗi lặp lại 2-3 lần) — tách riêng người đó thành 1 clip solo, viết đầy đủ:**
```
STYLE LOCK: giữ nguyên phong cách render photorealistic 3D CGI của khung hình đầu tiên trong mọi khung hình.
STATIC CAMERA: máy quay đứng yên hoàn toàn, không lia, không zoom.

Dùng ảnh tải lên làm FIRST FRAME. GIỮ NGUYÊN bố cục, vị trí đứng và số lượng người chính xác như trong ảnh suốt clip — không ai đổi vị trí, không ai biến mất, không ai bị thay bằng người khác.

Chỉ [Tên] ([mô tả+giọng khóa đầy đủ]) nói, lặp lại câu 2 lần: "[câu thoại]. [câu thoại]." — TẤT CẢ nhân vật khác đứng yên, miệng khép hoàn toàn, không mấp máy, không phát ra tiếng.

Âm thanh nền: không nhạc, không phụ đề, không chữ, không watermark.
```

**Lưu ý lỗi hay gặp:** Gemini hay lẫn giọng/lẫn miệng giữa 2 người, đảo giọng sai người, hoặc giữa chừng tự vẽ lại bố cục/đổi nhân vật — là lỗi ngẫu nhiên, không phải lỗi prompt. Thử chạy lại (regenerate) cùng 1 lệnh trước 1 lần nếu chỉ lỗi 1 chỗ nhỏ (ví dụ giọng 1 người bị đổi) — Gemini ra kết quả ngẫu nhiên nên lần sau có thể đúng. Chỉ tách solo khi lỗi lặp lại nhiều lần ở cùng 1 chỗ.

**Lưu ý khi dựng ảnh K (bối cảnh) lần sau:** ảnh bối cảnh "cả hai ngồi ăn" (Tập 1) có 1 thanh gỗ/xà nhà chéo vắt ngang sát mép trên cùng của ảnh — lỗi này có sẵn từ ảnh K gốc (ChatGPT dựng), không phải lỗi Gemini. Cách xử lý đã chọn: **crop bớt ~5-8% mép trên khi ghép phim bằng ffmpeg** ở bước edit cuối. Các ảnh K Tập 2 đã dựng đúng 9:16, không bị lỗi này.

**Lưu ý QUAN TRỌNG về giữ đúng ngoại hình nhân vật khi dựng ảnh K mới:** chỉ viết mô tả chữ (dù đúng) KHÔNG đủ để ChatGPT giữ đúng mặt/trang phục qua các lần tạo ảnh khác nhau. BẮT BUỘC mọi lệnh tạo ảnh K cảnh mới phải đính kèm trực tiếp 1 ảnh tham chiếu có mặt nhân vật cần giữ, kèm câu "giữ nguyên y hệt khuôn mặt/trang phục như ảnh đính kèm, không vẽ lại theo cách khác". Trước khi báo đạt, phải tự soi đối chiếu ảnh mới với ảnh gốc.

**Lưu ý đạo cụ theo đúng dịp:** không dùng đèn ông sao (đồ Trung Thu) cho cảnh Tết Nguyên Đán — dùng phong bao lì xì, que kẹo, chong chóng giấy, bóng bay thay thế.

**Lưu ý QUAN TRỌNG — lỗi lặp lại hành động cũ của ảnh K khi dùng chung 1 ảnh K cho nhiều clip liên tiếp trong cùng cảnh:** nếu ảnh K có người đang làm 1 hành động dở dang (ví dụ ông Thìn đang rót trà), mỗi lần dùng lại ảnh đó làm first frame cho clip tiếp theo, Gemini có xu hướng lặp lại hành động đó từ đầu — kể cả khi đã thêm câu chữ yêu cầu "đã làm xong rồi, không làm nữa" (đã thử 2 lần với câu chữ, không dứt điểm 100%, chỉ giảm bớt). **Cách xử lý hiệu quả nhất đã kiểm chứng (Clip 2c, 25/11/2026): KHÔNG dùng lại ảnh K gốc — thay vào đó, trích xuất khung hình CUỐI của clip ngay trước đó (lúc hành động đã kết thúc, ví dụ ấm trà đã đặt xuống bàn) bằng ffmpeg, dùng khung đó làm ảnh FIRST FRAME cho clip kế tiếp.** Cách này cho kết quả sạch 100%, nên áp dụng mặc định cho mọi clip thứ 2 trở đi trong cùng 1 cảnh có hành động dở dang, thay vì chỉ sửa bằng câu chữ.

**Lưu ý QUAN TRỌNG — giới hạn số nhân vật mỗi khung hình (rút kinh nghiệm Cảnh 3 Tập 2, 25-26/11/2026):** cảnh có **7 nhân vật cùng khung** (chợ Tết) liên tục bị lỗi nhân vật đứng hình/không chuyển động tự nhiên dù đã thử: (1) nới lỏng câu "đứng yên" trong prompt, (2) làm ảnh tham chiếu mới với tư thế động hơn cho người nói, (3) tách solo từng người — cả 3 cách đều không dứt điểm được việc cả nhóm đứng hình. Kết luận: **giới hạn tối đa 2-3 nhân vật/khung hình** cho các phim sau; đông người hơn thì chia nhỏ khung hình hoặc đổi góc máy để mỗi khung chỉ còn vài người, không đưa cả nhóm đông vào 1 khung tĩnh rồi bắt thay nhau nói.

## Ảnh K (keyframe) chính thức — ĐÃ CHỐT (đúng tỉ lệ 9:16)

- **Ảnh K Clip 1**: Bà Xoan đứng cạnh bàn, bưng mâm cơm chuẩn bị đặt xuống, bối cảnh nhà gỗ Bắc Bộ có hoa đào hồng ngoài sân, gà đi lại, câu đối đỏ "Phúc"/"An Khang Thịnh Vượng".
- **Ảnh K Clip 2-9**: Ông Thìn + Bà Xoan đã ngồi vào bàn, đang ăn cơm (bát cơm, đũa, đĩa rau, thịt kho), cùng bối cảnh trên. Ông Thìn ngồi bên TRÁI khung hình, Bà Xoan ngồi bên PHẢI.
- **Ảnh K Tập 2 — Cảnh 1 "Con cháu về đến cổng"** (file: anh_K_tap2_canh1_con_chau_ve.png, 941x1672): sân nhà gỗ Bắc Bộ ngày Tết, hoa đào + câu đối đỏ, cổng gạch phía sau. Ông Thìn + Bà Xoan đứng giữa gần cổng; Đức + Hoa đứng bên trái; Lan (đang ôm bà Xoan) + Phúc đứng bên phải; Bé Tôm chạy phía trước. Đủ mặt 7 nhân vật — dùng ảnh này làm ảnh tham chiếu bắt buộc cho mọi ảnh K Tập 2 khác cùng thời điểm.
- **Ảnh K Tập 2 — Cảnh 2 "Mâm cỗ sum họp"** (file: anh_K_tap2_canh2_mam_co_sum_hop.png, 941x1672): trong nhà gỗ Bắc Bộ, cả 7 người quây quần quanh mâm cỗ (bánh chưng, giò, dưa hành). Ông Thìn đang rót trà (tư thế dở dang — xem lưu ý lặp hành động ở trên).
- **Ảnh K Tập 2 — Cảnh 3 "Chợ Tết quê"** (file: anh_K_tap2_canh3_cho_tet.png, 941x1672): chợ Tết quê Bắc Bộ, sạp hoa đào/mứt Tết, cả 7 người dàn trải trong khung hình. **Cảnh này bị lỗi 7 người đứng hình, đã TẠM DỪNG — xem lưu ý giới hạn nhân vật/khung ở trên.**

→ Dùng đúng các ảnh này làm khung đầu (first frame) khi gửi Gemini, mỗi clip 1 ảnh, mở chat Gemini mới cho mỗi clip. Từ clip thứ 2 trở đi trong cùng cảnh có hành động dở dang (như Cảnh 2), dùng khung cuối của clip trước thay vì ảnh K gốc (xem lưu ý ở trên).

## Nhân vật, giọng & câu giọng cố định — ĐÃ KHÓA, dùng nguyên văn mọi lúc, không sửa lại

| Nhân vật | Mô tả ngoại hình (khóa, theo ảnh thật) | Câu giọng cố định (khóa) |
|---|---|---|
| **Ông Thìn** | 67 tuổi, dáng gầy, tóc hoa râm chải gọn, mặt nhiều nếp nhăn, áo bà ba nâu cổ Tàu cài khuy vải, quần đen, dép lê, da sạm nắng, cười hiền | Giọng nam, ĐÚNG 67 tuổi, giọng Bắc đặc trưng (không pha Nam/Trung), trầm ấm, nói chậm rãi |
| **Bà Xoan** | 63 tuổi, dáng nhỏ, mặt tròn phúc hậu, đeo kính, khăn vấn nhung xanh rêu nơ caro đỏ, áo bà ba hoa rêu | Giọng nữ, ĐÚNG 63 tuổi, giọng Bắc đặc trưng (không pha Nam/Trung), ấm, lúc gắt lúc cười |
| **Đức** | 35 tuổi, con trai, áo sơ mi be giản dị, hay xách túi quà Tết | Giọng nam, đúng 35 tuổi, giọng Bắc, vui vẻ, rổn rảng |
| **Hoa** | 30 tuổi, vợ Đức, áo khoác be | Giọng nữ, đúng 30 tuổi, giọng Bắc, nhẹ nhàng |
| **Lan** | 32 tuổi, con gái, áo đỏ | Giọng nữ, đúng 32 tuổi, giọng Bắc, tình cảm, lúc hoảng lúc nghẹn |
| **Phúc** | 34 tuổi, chồng Lan, áo nâu, hay kéo vali | Giọng nam, đúng 34 tuổi, giọng Bắc, điềm đạm |
| **Bé Tôm** | 5 tuổi, áo sọc be-navy | Giọng bé trai, đúng 5 tuổi, giọng Bắc, trong trẻo, líu lo |

**Quy tắc:** chép nguyên văn cột mô tả/giọng vào mọi prompt Gemini, không viết lại/rút gọn.

## Kịch bản Tập 1 — "Nồi Cơm Khê"

**Cảnh 0 — Bà gọi ông vào ăn cơm**
- Bà Xoan: (bưng mâm cơm vào, gọi vọng) "Ông ơi, cơm nước xong rồi, vào ăn thôi!"
- Ông Thìn: (từ ngoài sân vọng vào) "Đây, ra ngay đây."
- Bà Xoan: (đặt mâm xuống, giục) "Ông vào nhanh không cơm nguội."

**Cảnh 1 — Nồi cơm khê**
- Ông Thìn: (thắc mắc) "Bà ơi, hôm nay cơm làm sao mà khê thế?"
- Bà Xoan: (hơi gắt) "Khê thì ông ăn chỗ không khê. Có ai bắt ông ăn chỗ cháy đâu?"
- Ông Thìn: (phân trần, dịu giọng) "Tôi hỏi thế thôi, bà làm gì mà gắt gỏng?"
- Bà Xoan: (tủi thân) "Tôi có gắt đâu. Người ta nấu cơm cả đời, thi thoảng cháy một bữa cũng bị hỏi tội."
- Ông Thìn: (ngạc nhiên) "Ơ hay, tôi có trách bà câu nào đâu?"
- Bà Xoan: (vặn lại) "Không trách mà vừa ngồi xuống đã chê."
- Bà Xoan: (hỏi vặn) "Thế nào mới gọi là trách?"
- Ông Thìn: (xuống nước) "Thôi được rồi, cơm khê nhưng vẫn ngon."
- Bà Xoan: (nghi ngờ) "Ông không phải nói lấy lòng. Không ngon thì để đấy."
- Bà Xoan: (than) "Ông lạ thật, chê cũng không được, khen cũng chẳng xong."
- Bà Xoan: (nhẹ nhàng) "Tại ông cứ tưởng người nấu cơm không biết giận."
- Ông Thìn: (ấm lại) "Ừm, thế bà ăn đi. Để phần cơm cháy tôi ăn."
- Bà Xoan: (xúc động nhẹ) "Ông lại định nhường tôi à?"
- Ông Thìn: (cười nhẹ) "Không, tôi ăn cơm cháy quen rồi."

**Cảnh 2 — Hoài niệm, làm hòa**
- Ông Thìn: (hoài niệm) "Ngày xưa bà mới về nhà này, tôi toàn tranh ăn đấy thôi."
- Bà Xoan: (trêu) "Ngày xưa ông tranh vì thích, giờ ông tranh vì sợ tôi giận chứ gì?"
- Ông Thìn: (bật cười) "Thì cả hai!"
- Ông Thìn: (đùa) "Bà giận còn khó dỗ hơn nồi cơm khê."
- Bà Xoan: (cười xòa) "Ông cứ nói thế, mai tôi lại nấu cơm cháy cho mà ăn đấy!"
- Ông Thìn: (vui vẻ) "Thỉnh thoảng thôi, bà nhé!"

## Tập 2 — "Con cháu về quê ăn Tết" (TẠM DỪNG ở Cảnh 3 — xem Trạng thái)

- **Cảnh 1 "Con cháu về đến cổng"**: ảnh K đã chốt. Thoại đã viết (8 câu, 7 người). Chia thành 3 clip 10s: 1a (3 câu đầu), 1b (3 câu tiếp), 1c (2 câu cuối). **CẢ 3 CLIP ĐÃ ĐẠT** — sẵn sàng ghép ffmpeg.
- **Cảnh 2 "Mâm cỗ sum họp"**: ảnh K đã chốt. Thoại đã viết. Chia 3 clip: 2a (Ông Thìn→Bà Xoan→Bé Tôm), 2b (Đức→Hoa→Lan), 2c (Phúc→Ông Thìn). **CẢ 3 CLIP ĐÃ ĐẠT** (2b chốt tạm — xem ghi chú) — sẵn sàng ghép ffmpeg.
- **Cảnh 3 "Chợ Tết quê"**: ảnh K đã chốt. Thoại đã viết. **TẠM DỪNG** — lỗi 7 nhân vật đứng hình không chuyển động, thử nhiều cách sửa prompt/ảnh tham chiếu không dứt điểm. Quyết định (26/11/2026): dừng Cảnh 3, không làm tiếp phim 7 người/khung này; rút kinh nghiệm giới hạn 2-3 người/khung cho phim mới.

### Thoại Cảnh 1
- Bé Tôm: "Ông ơi, bà ơi, con về rồi!"
- Bà Xoan: "Ôi cháu bà, về đến nơi rồi à!"
- Ông Thìn: "Cả nhà về đông đủ thế này ông bà mừng lắm!"
- Lan: "Mẹ ơi, con nhớ mẹ quá!"
- Bà Xoan: "Ừ, về là tốt rồi, đường xá xa xôi có mệt không con?"
- Đức: "Bố ơi, con biếu bố ít chè với rượu Tết đây ạ."
- Ông Thìn: "Khỏi bày vẽ, chúng mày về là quý rồi."
- Phúc: "Chúng con chào bố mẹ ạ, năm nay nhà mình đông vui thật."

### Thoại Cảnh 2
- Ông Thìn: "Năm nay đông đủ, ông mừng lắm. Nào, ăn miếng bánh chưng nóng đi."
- Bà Xoan: "Cháu bà ăn thử miếng này, bà gói riêng phần nhân đỗ nhiều cho cháu đấy."
- Bé Tôm: "Con thích bánh chưng bà gói nhất!"
- Đức: "Bố mẹ cứ khỏe mạnh thế này là chúng con mừng rồi."
- Hoa: "Năm nào về cũng thấy mẹ nấu khéo hơn năm trước."
- Lan: "Lâu lắm rồi nhà mình mới đông đủ thế này."
- Phúc: "Vâng, Tết sum họp mới thực sự là Tết."
- Ông Thìn: "Ừ, chỉ cần các con khỏe, về được với ông bà là vui rồi."

### Thoại Cảnh 3 (đã viết, chưa dùng — xem Trạng thái: tạm dừng)
- Bà Xoan: "Ông thấy cành này được không, hoa nở đều mà không bị dập."
- Ông Thìn: "Được đấy, cắm giữa nhà là đẹp phải biết."
- Đức: "Bố ơi, con lấy thêm chậu quất này nhé, sai quả lắm."
- Hoa: "Mứt dừa với mứt gừng, năm nào em cũng mê mấy món này."
- Lan: "Để con chụp cái ảnh cả nhà đi chợ Tết, đăng lên cho mọi người xem."
- Phúc: "Chụp xong nhớ gửi cho bố mẹ giữ làm kỷ niệm."
- Bé Tôm: "Ông ơi, con được lì xì rồi, con cất để dành mua đồ chơi!"
- Ông Thìn: "Cha bố anh, mới đi chợ đã xin được lì xì của ai thế?"

### Tiến độ clip Cảnh 1 — XONG
- **Clip 1a (Bé Tôm → Bà Xoan → Ông Thìn)**: ĐÃ ĐẠT.
- **Clip 1b (Lan → Bà Xoan → Đức)**: ĐÃ ĐẠT.
- **Clip 1c (Ông Thìn → Phúc)**: ĐÃ ĐẠT.

### Tiến độ clip Cảnh 2 — XONG
- **Clip 2a (Ông Thìn → Bà Xoan → Bé Tôm)**: ĐÃ ĐẠT.
- **Clip 2b (Đức → Hoa → Lan)**: ĐÃ ĐẠT (chốt tạm) — ông Thìn vẫn cầm/rót ấm trà trong lúc không phải lúc ông nói (lỗi lặp hành động từ ảnh K gốc), đã thử sửa prompt 2 lần không dứt điểm hoàn toàn, anh Trương chấp nhận dùng bản này.
- **Clip 2c (Phúc → Ông Thìn)**: ĐÃ ĐẠT — dùng khung cuối của Clip 2b (ấm trà đã đặt xuống bàn) làm first frame thay vì ảnh K gốc → hết hẳn lỗi rót trà, Ông Thìn nói đúng đoạn, bố cục chuẩn.

### Tiến độ clip Cảnh 3 — TẠM DỪNG (25-26/11/2026)
- **Clip 3a (Bà Xoan → Ông Thìn → Đức)**: ĐÃ ĐẠT.
- **Clip 3b (Hoa → Lan → Phúc)**: thất bại 2 lần liên tiếp — cả nhóm 7 người gần như đứng hình suốt 10s, không mấp máy/chuyển động rõ. Đã thử: nới lỏng câu "đứng yên" trong prompt (vẫn đứng hình), làm ảnh tham chiếu mới với tư thế Hoa/Lan động hơn (vẫn đứng hình). Chuyển sang đề xuất tách solo nhưng anh Trương quyết định dừng hẳn Cảnh 3 thay vì tiếp tục sửa.
- **Quyết định (26/11/2026): dừng dự án ở đây, không làm tiếp Cảnh 3/phim 7 người.** Cảnh 1 + Cảnh 2 vẫn giữ nguyên, có thể ghép thành 1 video Tập 2 rút gọn (chỉ 2 cảnh) nếu sau này muốn dùng lại.

## Trạng thái (cập nhật 26/11/2026)
- **Tập 1 "Nồi Cơm Khê": ĐÃ GHÉP VÀ ĐĂNG TIKTOK** (ảnh bìa + caption đã gửi).
- Tập 2: ảnh K + thoại cả 3 cảnh đã xong.
- **Cảnh 1: XONG cả 3 clip (1a, 1b, 1c)** — sẵn sàng ghép ffmpeg.
- **Cảnh 2: XONG cả 3 clip (2a, 2b, 2c)** — sẵn sàng ghép ffmpeg.
- **Cảnh 3: TẠM DỪNG HẲN** — lỗi 7 người/khung đứng hình không sửa được qua 2 lần thử nhiều cách; quyết định không tiếp tục dự án Tập 2 nữa, Cảnh 1+2 giữ để dùng sau nếu cần.
- **Dự án mới đang bắt đầu (26/11/2026): "Gói Bánh Chưng Đầu Tiên"** — Ông Thìn (dùng lại nhân vật) + Bống (cháu gái 8 tuổi, mới), CHỈ 2 nhân vật/khung để tránh lặp lại lỗi đông người. Kịch bản 3 cảnh đã viết (háo hức & gói hỏng → trục trặc, ông kiên nhẫn chỉ → thành công, cảm động), đang chờ duyệt kịch bản rồi làm hồ sơ nhân vật Bống.
- Quy tắc chuẩn: mỗi cảnh = 1 clip Gemini 10 giây, gộp nhiều người theo SPEAKER SCRIPT; chỉ tách solo 1 người khi lỗi lặp lại nhiều lần ở đúng chỗ đó; luôn viết lệnh đầy đủ, không viết tắt; nếu ảnh K có hành động dở dang dùng cho nhiều clip liên tiếp, dùng khung cuối clip trước làm ảnh đầu clip sau thay vì ảnh K gốc; **giới hạn tối đa 2-3 nhân vật/khung hình cho mọi phim sau này.**
