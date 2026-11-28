#  Quy trình làm phim hoạt hình AI – kênh Chuyện Làng Việt

Quy trình chuẩn rút ra từ Tập 1 "Chuyện Tết Quê Nhà" (31 clip, đã đăng TikTok), Tập 1 "Tết này con về" (cập nhật 18/11/2026), và tài liệu "Nguyên tắc viết câu lệnh tạo video" rút từ dự án phim "vợ chồng" LINH/KHANG. Áp dụng cho mọi phim mới trong dự án "làm phim".

## 1. Công cụ và vai trò
| Công cụ | Việc làm | Chi phí/tháng |
|---|---|---|
| ChatGPT | Tạo ảnh hồ sơ nhân vật, ảnh bối cảnh trống, keyframe (ảnh K) | ~130.000đ |
| Gemini (3 tài khoản) | Biến ảnh K thành video ~10 giây có thoại và tiếng | ~230.000đ |
| Claude | Viết kịch bản và prompt, duyệt ảnh và video, ghép phim bằng ffmpeg, caption và ảnh bìa | ~600.000đ |
| CapCut | Chỉnh sửa thêm khi cần | ~60.000đ |

Tổng khoảng 1.020.000đ/tháng, tương đương 15.000–27.000đ cho mỗi phút phim.
Google Flow (Veo 3.1 Lite): đã thử, nhân vật bị mất nét nên chỉ để dự phòng. Có thể thử bản Omni 1.2 Flash kết hợp mục "Nhân vật" của Flow.

## 2. Thư mục chuẩn cho mỗi phim
```
C:\Users\Admin\Pictures\<TenPhim>\
  KichBan_<TenPhim>.xlsx        kịch bản + nhân vật + địa điểm + đạo cụ + prompt
  GuiChatGPT_<TenPhim>.txt      Phần A dán 1 lần + Phần B từng khung
  Prompt_ChatGPT_<TenPhim>.txt  prompt đầy đủ từng ảnh (dự phòng)
  anh_chuan\                    HoSo_*.png, BoiCanh_*.png, K đã duyệt
  video\  ghep\                 clip Gemini, bản ghép
```

## 3. Các bước sản xuất
0. **Nghiên cứu video mẫu trước khi viết kịch bản** (thêm 26/11/2026, 0đ). Tìm 5–8 video cùng chủ đề trên TikTok và YouTube Shorts, gồm cả video nhiều view và video ít view. Ghi lượt xem, thích, bình luận, chia sẻ, thời lượng (dùng `yt-dlp -j --skip-download`, không tải video). Xem 3 giây đầu, cách mở chuyện và kết, rồi đọc bình luận để biết người xem thích hoặc chê gì. Rút ra 3–5 điểm áp dụng cho kịch bản, lưu thành `nghien-cuu-video-mau-<chude>.md`. Không chép kịch bản, nhân vật hay hình ảnh của kênh khác, chỉ học cách làm. Kiểm tra kịch bản trước khi duyệt: (a) có câu "ai cũng từng" để người xem thấy mình trong đó, (b) clip 1 mở ngay bằng tình huống, (c) có trục trặc hoặc chuyện hài, không chỉ có cảnh ấm áp, (d) cười trước, cảm động sau, kết lửng. Mẫu đầu tiên: `nghien-cuu-video-mau-tet-ong-chau.md`.
1. **Kịch bản dạng bảng.** Mỗi dòng là 1 clip khoảng 10 giây, mỗi phần 6 clip. Các cột: ma_clip, phan, dia_diem, nhan_vat, mo_ta_canh (khung đầu, góc rộng), hanh_dong (tiếng Anh, không chuyển động máy), thoai (mỗi người 1 dòng, tối đa 2–3 câu ngắn), anh_tham_chieu, trang_thai, prompt_video_san. Đi kèm danh sách nhân vật, địa điểm (ghi cả những thứ KHÔNG có), đạo cụ. **Xem thêm mục 10 về cách viết kịch bản hấp dẫn, giữ chân người xem.**
2. **Hồ sơ nhân vật** (ChatGPT): bảng tham chiếu gồm toàn thân nhìn thẳng, nhìn nghiêng, nhìn sau, và 3 biểu cảm. Lưu tên `HoSo_<Ten>.png`. Nếu ảnh ra khác mô tả mà vẫn đẹp, sửa mô tả theo ảnh. Viết sẵn **1 câu mô tả cố định** cho ngoại hình + trang phục mỗi nhân vật (xem mục 4, nguyên tắc 13) để dùng lại nguyên văn về sau.
3. **Ảnh bối cảnh trống** (không người) cho từng địa điểm. Đính kèm một bối cảnh đã duyệt để giữ cùng phong cách. Lưu tên `BoiCanh_<DiaDiem>.png`.
4. **Keyframe (ảnh K)**, đính kèm theo thứ tự: ảnh K trước cùng địa điểm, rồi ảnh bối cảnh, rồi hồ sơ các nhân vật có trong cảnh. Prompt luôn có:
   - "GIỮ NGUYÊN Y HỆT ẢNH K trước: địa điểm, góc máy, hướng nhìn, vị trí mọi đồ vật, ánh sáng, trang phục; chỉ cách vài giây"
   - "CHỈ THAY ĐỔI: …"
   - trang phục cố định của từng nhân vật, những thứ KHÔNG có, LƯU Ý riêng của cảnh
   - Nếu nhiều clip liên tiếp cùng bối cảnh chỉ đổi biểu cảm/thoại (không đổi tư thế đứng/ngồi), có thể dùng CHUNG 1 ảnh K cho các clip đó, không cần vẽ ảnh K riêng từng clip.
   - **Nhân vật vừa đi xe máy/phương tiện đến (cảnh "vừa về tới"/"vừa đến nơi")**: PHẢI ghi rõ trong prompt là đầu xe (bánh trước, đèn pha) hướng THẲNG vào trong cảnh/bối cảnh, cùng hướng di chuyển với nhân vật đang dắt/đẩy xe — không để xe nằm chéo ngang hoặc quay đầu ra ngoài như đã dừng sẵn từ trước (xem nguyên tắc 18).
5. **Duyệt ảnh K (Claude)** theo 5 bước:
   1. bối cảnh so với MỌI khung cũ cùng địa điểm, lấy khung gần nhất làm chuẩn;
   2. đồ vật đúng diễn biến;
   3. trang phục và giày dép;
   4. mặt nhân vật so với hồ sơ — **nhưng nếu nhân vật đang trong tư thế di chuyển/bước tới/dắt xe và quay lưng hoặc nghiêng mặt khỏi máy quay, đó KHÔNG phải lỗi, không cần sửa cho thấy mặt bằng được** (xem nguyên tắc 2);
   5. góc rộng, tỉ lệ, bóng đổ, không vật lơ lửng.
   Thêm: so ảnh K với clip liền trước xem nhân vật có **xuất hiện đột ngột** không (xem mục 4, nguyên tắc 12); nếu có xe/phương tiện vừa đến, kiểm tra hướng đầu xe đúng theo nguyên tắc 18.
6. **Video Gemini**:
   - **Trước khi gửi prompt video cho Gemini, BẮT BUỘC gửi lại file ảnh K đã duyệt (không chỉ nói "đã duyệt") để anh Trương xem lại lần cuối, xác nhận đúng phong cách Pixar-cartoon và đúng nhân vật** — tránh tốn lượt Gemini nếu ảnh K đã lệch phong cách (vd trôi sang ảnh thật) ngay từ bước ChatGPT mà chưa ai phát hiện.
   - Chỉ tải đúng 1 ảnh K lên Gemini (không kèm hồ sơ nhân vật), dán prompt tiếng Anh. Mẫu prompt:
   ```
   STYLE LOCK: keep the exact Pixar-style 3D cartoon look of the first frame in every frame: big expressive eyes, thick eyebrows, rounded soft faces, smooth stylized skin. The characters must never turn realistic, live-action or photographic.
   Use the uploaded image as the FIRST FRAME. Keep [characters] exactly as in this frame for the whole video: same faces, hair and clothing ([outfits — chép nguyên văn câu mô tả cố định của từng nhân vật, không viết lại/rút gọn]). No outfit changes, no other people. Stylized 3D animation, vertical 9:16, [light]. STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic).
   [hanh_dong — chỉ 1-2 hành động chính; ghi rõ trạng thái đứng/ngồi ở đầu và cuối hành động; nếu nhân vật đổi hướng/quay người thì mô tả rõ hướng (vd "turns around and walks toward the door"), KHÔNG để nhân vật đi lùi/lùi bước hay để AI tự suy ra hướng]
   [Xem nguyên tắc 16 — nếu có từ 2 người trở lên cùng trong khung thay nhau nói, BẮT BUỘC tách theo 2 (hoặc nhiều) nửa thời gian riêng biệt, không chỉ ghi 1 dòng "only the speaking character moves their lips" rồi liệt kê hết câu thoại]
   Natural lip-sync in Vietnamese. [Nhân vật]: [giới tính] [tuổi] tuổi, giọng [Bắc/Nam], [tông giọng]. Ambient: [âm thanh nền]. No music, no subtitles, no text.
   ```
   - Dòng STYLE LOCK: bắt buộc. Thiếu dòng này Gemini hay vẽ mặt nhân vật thành người thật (lỗi C06 Tết này con về); nếu gặp lại, mở chat Gemini mới/đổi tài khoản và nhấn mạnh thêm "absolutely NOT realistic, NOT live-action, NOT photographic — flat stylized skin like a Pixar movie".
   - Dòng giọng nói: luôn ghi rõ giới tính, tuổi, giọng vùng miền (Bắc/Nam) và tông giọng cho mỗi nhân vật có thoại.
   - **Cảnh có từ 2 người trở lên cùng trong khung thay nhau nói (kể cả không phải điện thoại)**: xem nguyên tắc 16 — BẮT BUỘC tách theo từng nửa thời gian, ghi rõ người không nói phải "mouth fully closed and still, no smiling with open mouth". Lỗi đã gặp (T3-C11): chỉ ghi chung "only the speaking character moves their lips" rồi liệt 2 câu thoại liền nhau → Gemini để CẢ 2 người cùng mấp máy/cười mở miệng suốt clip thay vì thay phiên.
   - **Cảnh có thoại qua điện thoại (xem thêm nguyên tắc 16)**: phải viết TÁCH RIÊNG theo thứ tự thời gian — "First half: [người cầm máy] mouth stays fully closed and still, just listening/reacting, while the caller's voice is heard" rồi mới tới "Second half: [người cầm máy] speaks their own line". Không viết chung chung "chỉ người đang nói mới mấp máy môi" rồi để 2 câu thoại (câu của người gọi + câu của người cầm máy) cạnh nhau — Gemini hay hiểu lầm và cho người cầm máy mấp máy môi ở CẢ 2 câu, kể cả câu của người gọi không hiện diện.
   - **Cảnh chạy xe / di chuyển trên đường**: thay câu STATIC CAMERA bằng câu TRACKING SHOT: "the camera moves backward smoothly at exactly the same speed as the riders, so the riders stay the same size and position in frame while they ride forward in the direction their motorbikes face. The road markings, roadside trees, guardrail and power poles slide past the riders and recede into the distance behind them, showing real speed. Wheels turn. … no new buildings, no new people. No zoom, no cuts, no exhaust smoke." Lỗi đã gặp khi để STATIC CAMERA: xe chạy lùi (C13 bản 1), xe và cảnh đứng yên (C13 bản 2). Nếu nhiều xe đi cạnh nhau, ghi rõ hướng tiến THẲNG về phía máy quay để tránh Gemini hiểu lầm thành đi ngang qua khung dọc 9:16.
7. **Duyệt video (Claude)** – kiểm đủ danh sách sau trước khi báo "duyệt":
   - **Chuyển động có thật không**: người, xe, đồ vật có di chuyển đúng hướng (xe chạy theo hướng đầu xe), bánh xe có quay, cảnh nền có trôi khi đang chạy; có gì đứng im bất thường, chạy lùi, hoặc lùi bước sai tư thế không;
   - **Máy quay và bối cảnh**: máy có trôi không, có mọc thêm nhà, người, đồ vật không; có khói, chữ, logo lạ không (kể cả chữ/tên hãng in nổi trên xe máy — vd chữ "WAVE" trên vỏ máy — phải xóa);
   - **Phong cách**: nhân vật có còn đúng Pixar-cartoon không hay đã trôi sang ảnh thật/photorealistic (da, tay, ánh sáng giống người thật) — kiểm tra NGAY CẢ KHI prompt đã có dòng STYLE LOCK;
   - **Mặt**: cắt mặt nhân vật ở 3–4 thời điểm, đặt cạnh hồ sơ để so (không chỉ nhìn tổng thể); nhân vật đang di chuyển/quay lưng tạm thời không thấy mặt là bình thường, không tính là lỗi;
   - **Trang phục, mũ, xe, đạo cụ**: đúng màu, đúng người, đúng diễn biến; đạo cụ đã xuất hiện ở clip trước (vd túi trứng, thùng quà) phải giữ xuyên suốt các clip sau, không được tự nhiên biến mất;
   - **Thoại**: đo âm lượng theo thời gian để tìm chỗ có thoại và điểm cắt; đo cao độ giọng để biết câu nào của ai (giọng trẻ em ~350 Hz, nữ ~230 Hz), kiểm tra miệng đúng người nói; câu thừa ngoài kịch bản thì cắt bỏ; **cảnh có ≥2 người: kiểm tra riêng xem người không nói có bị mấp máy/cười mở miệng cùng lúc với người đang nói không (xem nguyên tắc 16); cảnh có điện thoại: kiểm tra riêng xem người cầm máy có mấp máy môi nhầm vào câu của người gọi không**; nếu Gemini lặp lại nguyên đoạn thoại 2 lần trong cùng 1 clip (thừa thời lượng), không cần làm lại — ghi chú cắt bớt đoạn lặp ở bước ghép (mục 3, bước 8);
   - **Logic cảnh**: hành động có hợp lý ngoài đời không, nối với clip trước có liền mạch không (trạng thái đứng/ngồi đầu và cuối clip phải khớp với clip liền kề, và **tình trạng xe/đồ vật phải khớp — ví dụ xe đã thủng lốp thì không được tự nhiên chạy bình thường ở clip sau nếu chưa có cảnh vá/sửa**); **tư thế đạo cụ (điện thoại, đũa, mũ…) có giữ nguyên xuyên suốt clip không, hay bị đổi giữa chừng (vd đang áp tai lại chuyển sang nhìn màn hình)**; **xe/phương tiện vừa đến có hướng đầu xe đúng chiều di chuyển không (xem nguyên tắc 18)**;
   - anh Trương nghe lại phần thoại.
   - Ghi điểm cắt và kiểu chuyển cảnh của mỗi clip vào `BangGhep_<Tap>.txt`; ghép cả phần một lần ở cuối.
8. **Ghép (Claude, ffmpeg)**:
   - bỏ logo bằng `scale=822:1460,crop=720:1280:51:0` (crop+rescale một lần, không delogo);
   - **riêng clip có ảnh K lấy từ khung hình của video trước**: không phóng to lần nữa, chỉ xóa logo tại chỗ `delogo=x=568:y=1128:w=64:h=64` (nếu phóng to sẽ lệch khung ở chỗ nối). Đã cân nhắc đổi sang crop+rescale cho cả trường hợp này (tài liệu LINH/KHANG khuyên tránh delogo vì để lại vệt mờ nhẹ), nhưng anh Trương quyết định **giữ delogo như cũ** cho trường hợp riêng này để không lệch khung ở chỗ nối;
   - **clip bị Gemini lặp lại thoại (thừa thời lượng so với kịch bản)**: cắt chỉ giữ 1 lượt thoại (đoạn đầu rõ nhất) trước khi đưa vào bản ghép;
   - chuyển cảnh `xfade` + `acrossfade` 0,4 giây; dùng **0,8 giây** khi thời gian trôi, đổi bối cảnh hoặc nhân vật đổi vị trí; **rút ngắn còn 0,3 giây nếu thoại của clip trước/sau kéo dài sát tới cuối clip (kiểm tra bằng đo âm lượng đoạn cuối mỗi clip trước khi chọn thời lượng chuyển cảnh) để không cắt ngang câu nói**;
   - mờ vào và mờ ra 0,6 giây ở đầu, cuối;
   - điểm cắt đặt ở chỗ âm thanh nhỏ (khoảng -45 dB) để không cắt ngang thoại;
   - xử lý watermark/màu của từng clip TRƯỚC khi ghép nối, không xử lý lại sau khi đã ghép;
   - **nếu một clip Gemini dài hơn kịch bản (vd 20s thay vì 10s), phải xem HẾT nội dung (contact sheet toàn bộ clip, không chỉ đoạn đầu) rồi mới chọn đoạn nào đưa vào bản ghép — hành động chính (vd nhân vật mới xuất hiện, chào hỏi) có thể nằm ở nửa sau, không mặc định cắt lấy đoạn đầu**;
   - chuẩn âm lượng `loudnorm=I=-14:TP=-1.5:LRA=11` (chuẩn TikTok);
   - **bản đăng TikTok: CHỈ xuất 1080×1920** (`scale=1080:1920:flags=lanczos`, `crf 17`, `preset slow`), âm thanh `aac 192k`; render thẳng từ clip gốc 720×1280 lên 1080×1920 trong MỘT lần scale (không dựng bản 720 xem thử rồi phóng to lại, sẽ bị mờ do scale 2 lần);
   - làm nét nhẹ bằng `unsharp=5:5:0.8:5:5:0.0` khi ghép bản cuối;
   - không chèn chữ tiêu đề.
9. **Đăng TikTok**:
   - **Thời lượng mỗi video: chuẩn 70–90 giây.** Có thể dài tới 100–110 giây NẾU video kết ở một cú hook/cliffhanger thật mạnh (câu thoại gây tò mò, một tình huống bất ngờ) khiến người xem phải chờ phần sau — không kéo dài chỉ để nhét thêm clip. Cắt đúng chỗ chuyển clip, ưu tiên kết phần ở câu thoại tạo tò mò (xem mục 10);
   - file đăng: bản 1080×1920; đăng từ máy tính qua TikTok Studio (giữ độ nét, tải được ảnh bìa, hẹn giờ được);
   - ảnh bìa 1080×1920 có chữ tiêu đề (tên phim, tập, phần); đặt chữ ở **khoảng giữa khung hình theo chiều dọc** (vùng trống, không che mặt nhân vật) — không đặt sát mép trên/dưới;
   - caption: dòng đầu ghi "TÊN PHIM – Tập X | Phần Y", rồi 1–2 câu gợi tò mò/giật tít nhẹ, rồi hashtag; kèm bình luận ghim gợi người xem bình luận hoặc đoán tình tiết tiếp theo;
   - bật nhãn "Nội dung do AI tạo", đăng lúc 19h–21h;
   - video mới đăng ít lượt xem trong 1–2 giờ đầu là bình thường; **không xóa rồi đăng lại** (TikTok coi là trùng lặp). Sau vài giờ vẫn dưới 50 lượt xem thì xem TikTok Studio có báo "Không đủ điều kiện cho Dành cho bạn" không.
10. **Viết kịch bản hấp dẫn, giữ chân người xem** (cập nhật 17/11/2026, mục tiêu tăng view):
    - **Hook 3 giây đầu mỗi video**: clip mở đầu phải có hình ảnh hoặc câu thoại gây tò mò/bất ngờ ngay (một câu hỏi, một tình huống căng thẳng, một lời nói nửa chừng) — không mở đầu bằng cảnh tĩnh, không có kịch tính.
    - **Giữa phim**: nên có ít nhất 1 khúc mắc/hiểu lầm/bất ngờ nhỏ mỗi phần (không chỉ toàn cảnh êm đềm), xen 1 chi tiết gây cười hoặc đời thường dí dỏm để đổi nhịp cảm xúc, tránh kịch bản chỉ một tông cảm động từ đầu đến cuối.
    - **Kết mỗi video = cliffhanger**: dừng đúng lúc một nhân vật chuẩn bị nói điều quan trọng, một tin bất ngờ vừa đến, hoặc một câu hỏi chưa có lời đáp — để người xem phải bấm xem phần tiếp. **Ngoại lệ: clip cao trào/cliffhanger không nên nhồi thêm thoại phụ để "tăng tương tác" — giữ tối giản đúng 1 câu để không làm loãng cảm xúc.**
    - **Thoại**: ưu tiên câu ngắn, đời thường, có thể tăng số lượt thoại qua lại trong 1 clip 10 giây (2-3 lượt ngắn thay vì 1 câu dài) để tự nhiên và kịch tính hơn, miễn vẫn theo nguyên tắc 14 (1-2 hành động chính/clip).
    - **Nhân vật phụ mới**: có thể thêm nếu giúp tạo xung đột/bất ngờ hợp lý với cốt truyện, nhưng phải có hồ sơ nhân vật (ChatGPT) và câu mô tả cố định như nhân vật chính (xem mục 2, nguyên tắc 13) trước khi đưa vào prompt video. Nếu nhân vật chỉ xuất hiện đúng 1 cảnh, có thể tả thẳng ngoại hình trong prompt ảnh K, không cần tạo file hồ sơ riêng.
    - Trước khi áp dụng thay đổi lớn vào kịch bản đã duyệt hoặc đã làm ảnh/video, Claude đề xuất cụ thể và chờ anh Trương chốt — không tự sửa kịch bản gốc.

## 4. Nguyên tắc bắt buộc
1. Bối cảnh giữ nguyên theo ảnh bối cảnh. Lỗi đã gặp: bếp biến thành giếng, bàn thờ khác các khung cũ.
2. Góc rộng mặc định, chỉ quay cận khi cần chi tiết. **Nhân vật đang trong tư thế di chuyển (đi bộ, dắt/đẩy xe, bước tới) được phép quay lưng hoặc nghiêng mặt khỏi máy quay — đây là chuyển động tự nhiên, KHÔNG phải lỗi và không cần sửa lại cho thấy mặt bằng được; chỉ cần sửa khi nhân vật đứng yên/đối thoại mà không thấy mặt.**
3. Prompt Gemini luôn khóa máy (STATIC CAMERA), không dùng "push in". **Ngoại lệ duy nhất: cảnh chạy xe/di chuyển dùng TRACKING SHOT** (xem mục 3, bước 6).
4. Tỉ lệ thật, không vật lơ lửng, đường đi và bố cục hợp lý; chuyển động phải đúng vật lý (xe chạy theo hướng đầu xe, bánh quay, cảnh trôi khi chạy).
5. Trang phục cố định cho từng nhân vật. Đạo cụ đổi theo diễn biến, ví dụ bánh đang bóc ăn thì không còn trên bàn thờ.
6. **Nhân vật chưa rõ mặt ở khung đầu thì clip đó không được lộ mặt**, vì Gemini sẽ tự bịa mặt hoặc bịa thêm người. Cách xử lý: chỉ cho thấy ánh đèn xe hoặc nghe giọng, để mặt lộ ở clip sau có ảnh K đã duyệt.
7. Người chỉ có giọng (qua điện thoại) thì không bao giờ xuất hiện trong khung. Màn hình điện thoại luôn quay vào người cầm. Xem thêm nguyên tắc 16 về cách viết lệnh cho đúng cảnh gọi điện.
8. Cảnh đông người: người khác nhỏ, mờ, đội mũ bảo hiểm.
9. Cảnh trẻ em hoặc cảnh đêm: viết theo hướng ấm áp, gia đình. Tránh các từ "tối, bí ẩn, nấp", vì Gemini sẽ từ chối.
10. Cách sửa ảnh: "Giữ nguyên 100%… CHỈ thay…", mỗi lần 1–2 thay đổi, đính kèm đúng ảnh tham chiếu. Không đính kèm ảnh có bố cục khác. Sửa 2 lần chưa được thì mở chat mới.
11. Nhân vật dựa trên người thật phải xin phép người đó trước khi đăng.
12. **Không để nhân vật xuất hiện đột ngột** giữa hai clip cùng bối cảnh. Cách làm: lấy khung cuối của clip trước làm ảnh nền, nhờ ChatGPT thêm nhân vật đứng phía sau đang đi tới (cách khoảng 2 m, mặt nhìn rõ — để quá xa thì Gemini vẽ sai mặt), rồi prompt Gemini cho nhân vật bước vào. Hoặc thêm clip cầu nối (ví dụ nhân vật nhấc điện thoại). Cách rẻ nhất: chuyển cảnh mờ 0,8 giây. Trước khi loại một clip vì nghi "lỗi liên tục", kiểm tra kỹ — có thể đó là đoạn nối cần thiết chứ không phải cảnh thừa.
13. **Câu mô tả cố định của từng nhân vật** (ngoại hình + trang phục) phải chép NGUYÊN VĂN vào mọi prompt của phim, không viết lại hay rút gọn — Gemini/Flow dựng lại từ đầu mỗi lần tạo, viết lại câu mô tả là nguyên nhân chính làm nhân vật hoặc màu sắc lệch giữa các clip.
14. **Mỗi clip chỉ nên có 1–2 hành động chính**, không dồn nhiều chuyển động phức tạp vào một clip.
15. **Nhân vật không đi lùi, không lùi bước.** Khi đổi hướng hoặc rời khung, mô tả rõ hướng quay người/hướng đi (vd "turns around and walks toward the door"), không viết "steps back" hay để AI tự suy ra hướng — AI hay dựng chuyển động giật/sai tư thế khi lùi. Luôn ghi rõ trạng thái đứng/ngồi ở đầu và cuối hành động để các clip nối liền mạch, không bị gãy.
16. **Cảnh có từ 2 người trở lên cùng trong khung thay nhau nói (kể cả gọi điện thoại)**: BẮT BUỘC viết tách theo từng nửa (hoặc nhiều phần) thời gian rõ ràng trong prompt — ví dụ "First half (0–5s): ONLY [A] speaks... [B] (và [C] nếu có) keep mouth FULLY CLOSED AND STILL — no smiling with open mouth. Second half (5–10s): ONLY [B] speaks... [A] keep mouth fully closed." Không chỉ ghi chung 1 dòng "only the speaking character moves their lips" rồi liệt kê hết các câu thoại liền nhau — Gemini hay hiểu lầm và để NHIỀU người cùng mấp máy/cười mở miệng suốt clip thay vì đúng thay phiên từng người. Riêng cảnh điện thoại: người gọi không hiện diện, viết theo đúng mẫu "First half: [người cầm máy] mouth stays closed, listening... Second half: [người cầm máy] speaks...".
17. **Trước khi gửi prompt video cho Gemini, luôn gửi lại file ảnh K đã duyệt cho anh Trương xem lại lần cuối** (xác nhận phong cách, nhân vật) — không chỉ dựa vào việc đã duyệt trước đó bằng lời, vì ảnh K có thể đã lệch phong cách mà chưa ai để ý tới lúc duyệt ban đầu.
18. **Nhân vật vừa đi xe máy/phương tiện "về tới"/"vừa đến nơi"**: đầu xe (bánh trước, đèn pha) phải hướng THẲNG vào trong cảnh, cùng hướng di chuyển với nhân vật đang dắt/đẩy xe — không để ChatGPT vẽ xe nằm chéo ngang hoặc quay đầu ra ngoài như đã dừng đỗ sẵn từ trước, vì nhân vật đang trong động tác "vừa chạy vào" chứ không phải dắt xe đã đỗ.
19. **Giới hạn tối đa 2-3 nhân vật/khung hình** (rút kinh nghiệm từ dự án "Tết Về Bên Ông Bà", 25-26/11/2026): cảnh có 7 nhân vật cùng khung liên tục bị Gemini xử lý thành đứng hình/không chuyển động tự nhiên, thử nhiều cách sửa prompt và ảnh tham chiếu đều không dứt điểm. Mọi phim mới nên giữ tối đa 2-3 người/khung; đông người hơn thì chia nhỏ khung hình hoặc đổi góc máy.

## 5. Lỗi thường gặp và cách xử lý
| Lỗi | Cách xử lý |
|---|---|
| Máy quay trôi, bối cảnh "mọc" thêm | Khóa máy STATIC CAMERA, làm lại ảnh K góc rộng |
| Gemini bịa mặt, thừa người | Không cho lộ mặt ở clip đó; bỏ người khỏi khung đầu |
| Mặt nhân vật trôi sang kiểu người thật | Thêm dòng STYLE LOCK ở đầu prompt, chạy lại; nếu đã có STYLE LOCK mà vẫn trôi, mở chat Gemini mới/đổi tài khoản và viết mạnh hơn: "absolutely NOT realistic, NOT live-action, NOT photographic — flat stylized skin like a Pixar movie" |
| Nhân vật ở xa trong ảnh K bị vẽ sai mặt khi đi lại gần | Làm lại ảnh K cho nhân vật đứng gần hơn, mặt rõ; thêm mô tả dáng, mặt, tóc vào prompt |
| Giọng người qua điện thoại khớp vào miệng nhân vật đang thấy | Viết tách prompt theo 2 nửa thời gian (nghe im lặng → rồi mới nói), xem nguyên tắc 16; nếu vẫn sai: giữ âm thanh, bỏ đoạn hình mấp máy môi, để câu đó rơi vào đoạn nhân vật ngậm miệng nghe |
| Nhiều người cùng trong khung cùng mấp máy/cười mở miệng thay vì đúng thay phiên (không phải điện thoại) | Viết tách prompt theo từng nửa thời gian riêng cho mỗi người nói, ghi rõ người còn lại "mouth fully closed and still, no smiling with open mouth" — xem nguyên tắc 16 |
| Tư thế cầm điện thoại đổi giữa chừng clip (đang áp tai lại chuyển sang nhìn màn hình) | Ghi rõ "holds phone against ear for the entire clip, never lowering it or looking at its screen" |
| Gemini tự kéo dài video (10s thành 20-30s) và lẫn cảnh cũ | Thường do prompt dồn quá nhiều hành động nối tiếp (3-4 bước) cho 1 clip — rút gọn còn đúng 1-2 hành động/người (nguyên tắc 14); cũng kiểm tra có tải nhầm ảnh K cũ lên hoặc tạo tiếp trong chat Gemini đã dùng cho clip khác không — luôn mở chat mới cho mỗi clip. Khi ghép, xem hết nội dung clip dài trước khi chọn đoạn (xem mục 3, bước 8) |
| Gemini lặp lại nguyên đoạn thoại 2 lần trong 1 clip (thừa thời lượng so với kịch bản) | Không cần làm lại — khi ghép, cắt chỉ giữ 1 lượt thoại (đoạn đầu rõ nhất) |
| Xe chạy lùi, hoặc xe và cảnh đứng yên trong cảnh chạy | Dùng TRACKING SHOT thay STATIC CAMERA cho cảnh chạy xe |
| Xe đi cạnh nhau bị lệch thành đi ngang qua khung dọc 9:16 | Ghi rõ hướng tiến THẲNG về phía máy quay trong câu TRACKING SHOT, không chỉ nói chung chung |
| Nhân vật đi lùi/lùi bước bị giật, sai tư thế | Mô tả rõ hướng quay người/hướng đi, không viết "steps back" |
| Nhân vật/màu sắc lệch giữa các clip dù đã có STYLE LOCK | Kiểm tra có đang viết lại câu mô tả cố định không — phải chép nguyên văn, không rút gọn |
| Chỗ nối bị lệch khung | Clip có ảnh K lấy từ video trước thì chỉ xóa logo tại chỗ, không phóng to |
| Gemini từ chối (nghi trẻ em gặp nguy hiểm) | Viết lại theo hướng ấm áp, mở chat mới hoặc đổi tài khoản |
| ChatGPT chép bố cục ảnh tham chiếu | Chỉ đính kèm ảnh cùng bố cục |
| Flow báo "hoạt động bất thường" | Do tiện ích Chrome, mở bằng cửa sổ ẩn danh |
| Hết lượt Gemini | Chia đều 3 tài khoản, lượt được làm mới chiều và tối |
| Chữ/tên hãng thật in nổi trên xe máy (vd "WAVE") lộ rõ trong ảnh K | Sửa ảnh: xóa chữ, để vỏ xe trơn không chữ |
| Thiếu sót đạo cụ đã có ở clip trước (vd túi trứng, thùng quà) khi làm ảnh K clip sau | Luôn đối chiếu ảnh K mới với ảnh K/video gần nhất cùng nhân vật trước khi duyệt |
| Xe máy của nhân vật "vừa về tới" bị vẽ nằm chéo/quay đầu ra ngoài như đã đỗ sẵn | Sửa ảnh: xoay đầu xe hướng thẳng vào trong cảnh, cùng hướng dắt xe của nhân vật — xem nguyên tắc 18 |
| Chuyển cảnh (xfade) cắt ngang thoại chưa dứt câu | Đo âm lượng đoạn cuối mỗi clip trước khi ghép; nếu còn thoại sát tới cuối clip, rút ngắn thời lượng chuyển cảnh xuống 0,3 giây thay vì 0,8/0,4 giây mặc định |
| Nhầm tưởng nhân vật quay lưng/không thấy mặt lúc đang di chuyển là lỗi, yêu cầu sửa lại cho thấy mặt | Không phải lỗi — xem nguyên tắc 2, chỉ cần sửa khi nhân vật đứng yên/đối thoại mà không thấy mặt |
| Cảnh đông người (6-7 người trở lên) cùng khung bị đứng hình, không mấp máy/chuyển động tự nhiên dù đã sửa prompt/ảnh tham chiếu | Không có cách sửa dứt điểm đã kiểm chứng — giảm xuống tối đa 2-3 người/khung ngay từ khâu viết kịch bản và dựng ảnh K (xem nguyên tắc 19), không cố sửa tiếp bằng prompt khi đã thất bại 2 lần ở cùng cảnh |

## 6. Bắt đầu phim mới trong dự án "làm phim"
1. Mở dự án "làm phim" và tạo **chat mới** riêng cho phim đó.
2. Tin nhắn đầu tiên: tên phim, nhờ Claude đọc tài liệu "quy-trinh-lam-phim-chuan" và hồ sơ phim, rồi báo tiến độ.
3. Claude viết kịch bản bảng → anh Trương duyệt → làm hồ sơ nhân vật → bối cảnh → K → video → ghép → đăng.
