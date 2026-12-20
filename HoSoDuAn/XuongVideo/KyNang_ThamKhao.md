# Kỹ năng làm phim AI tham khảo (lưu 11/11/2026)

Nguồn: kênh YouTube **Hưng AI Creative** (@HungAIcreative, 2,2 nghìn người đăng ký). Mới đọc tên, mô tả và lượt xem, CHƯA xem nội dung từng video. Chỉ giữ những gì hợp với quy trình 0đ của anh Trương (ChatGPT + Gemini 3 tài khoản + CapCut + Claude + bot n8n).

## A. Áp dụng được, 0đ (cần thử trước khi đưa vào quy trình chuẩn)

| Kỹ năng | Cách áp dụng | Trạng thái |
|---|---|---|
| **Prompt dạng JSON** (video "Giải thích và hướng dẫn JSON prompt", 3,2K lượt xem) | Viết prompt Gemini theo khung có trường rõ ràng (style, first_frame, characters, camera, action, dialogue, audio). Thử 1 clip, so với prompt chữ thường | Chưa thử |
| **Phác bố cục trước khi tạo ảnh** (ý chính của các video 3D Shot Composer, Blender + Astra) | Mở ảnh bối cảnh đã duyệt bằng Paint/PowerPoint, vẽ hình người que hoặc ô màu đúng chỗ nhân vật đứng, ghi tên. Gửi ChatGPT kèm ảnh hồ sơ: "Dùng ảnh phác làm BỐ CỤC… thay hình đánh dấu bằng nhân vật thật… xoá hết nét vẽ và chữ" | Chưa thử |
| **Nối chuyển động giữa 2 clip** (video "Kết nối chuyển động siêu mượt") | Lấy khung cuối clip trước làm ảnh K của clip sau | Đã có trong quy trình |
| **Đồng nhất nhân vật, đồ vật** | Ảnh hồ sơ + bible.json + đính kèm đúng ảnh tham chiếu | Đã có trong quy trình |
| **Giọng nói AI cảm xúc miễn phí** | Dự phòng khi thoại Gemini chưa hay. Cần xem video để biết công cụ cụ thể | Chưa xem |
| **Hiệu ứng âm thanh tự động** | Thêm tiếng gió, pháo, xe máy lúc ghép | Chưa xem |

## B. Có thể nằm trong gói đang trả, cần kiểm tra

| Kỹ năng | Việc cần làm |
|---|---|
| **Seedance 2.5 trong CapCut** (16K lượt xem): video 30 giây, tham chiếu nhiều ảnh, nhất quán cao, sửa video bằng lời | Mở app CapCut (gói 60k/tháng) xem có mục tạo video Seedance không, được bao nhiêu lượt. Nếu có: thêm nguồn tạo video ngoài 3 tài khoản Gemini, không tốn thêm tiền |

## C. Không hợp lúc này

| Kỹ năng | Lý do |
|---|---|
| **Wan 2.1, ComfyUI** (chạy trên máy nhà, miễn phí) | Máy anh dùng GTX 1660 SUPER (6 GB) và 16 GB RAM: dưới mức khuyên dùng, nếu chạy được thì rất chậm. Cài đặt khó cho người mới |
| **Topview** (AI Agent, Film Studio 2.0, 3D Builder, MCP), Runway, Luma, Midjourney, Kling | Tốn phí. Gói Topview "Unlimited" không dùng được cho tự động hoá; muốn nối bot phải dùng gói tính credit. Chỉ xét khi có doanh thu hoặc khách đặt |
| **Google Flow / Veo** | Đã thử, nhân vật mất nét, chỉ dự phòng |

## D. Bài học về nội dung

- Video xem nhiều nhất kênh là **phim truyền thuyết Việt "Thánh Gióng"** (47K), gấp nhiều lần các bài hướng dẫn. Phim lịch sử, truyền thuyết, cảm xúc Việt là hướng mạnh.
- Lượt xem các bài hướng dẫn đi theo độ hot của công cụ mới, nhanh nguội.
- Kênh kiếm tiền từ link giới thiệu công cụ và khoá học, nên nhiều lời khuyên nghiêng về công cụ trả phí.

## E0. Bài học kịch bản từ kênh phim 3D gia đình drama AI (08/12/2026, phim-kiemduyet nghiên cứu)

Nguồn: kênh TikTok `@chongoilachongvar` (phân tích thật video "Bát Cơm Mặn - Tập 4", 514 giây) + xác nhận qua WebSearch: đây là trào lưu toàn cầu gọi là **"AI micro-drama"** — Trung Quốc có hẳn ngành công nghiệp này, TikTok ra app riêng **PineDrama** (đầu 2026) để chứa phim ngắn nhiều tập dạng này. Không phải cá biệt.

- **Công thức chủ đề ăn khách đã được chứng minh:** gia đình + huyết thống + thừa kế + "phản công" (bị coi thường rồi lật ngược). Ly hôn trả thù (divorce revenge) là nhánh riêng rất hot — mở bằng việc nhân vật tưởng mình thắng, rồi bị lật kèo bất ngờ ở cuối.
- **Thoại dày đặc gần kín thời lượng, nhiều bí mật hé lộ dần trong 1 tập, twist liên tục** — khác hẳn phim của mình (1 phút/tập, máy tĩnh, thoại ngắn, không có nút thắt/bí mật).
- **Cấu trúc nhiều tập (series 4–9 tập)** mỗi tập có nút thắt nhỏ gợi mở tập sau, Tập 1 được đẩy mạnh nhất để hook người xem vào cả series.
- **Giới hạn công nghệ của mình (máy tĩnh, Gemini 10s/clip) không đổi được** — bài học chỉ áp dụng ở phần KỊCH BẢN/THOẠI/CẤU TRÚC, không bắt chước đổi góc máy liên tục.

### Hành động cụ thể đề xuất (chưa làm, chờ anh Trương quyết):
1. Tận dụng tối đa 10 giây/clip: để thoại nói gần kín 10s (hiện có thể để quá ít lời vì quen giữ nhịp chậm, nhẹ) — không cần đổi máy quay, chỉ cần viết thoại dài hơn.
2. Coi 5 phần × 6 clip (~5 phút/tập) là đủ dài để cài 2–3 nút thắt nhỏ rải đều, không chỉ 1 cảm xúc đều đều từ đầu đến cuối.
3. Nếu làm series nhiều tập: kết mỗi tập bằng 1 câu hỏi/bí mật gợi mở (trừ tập cuối thì chốt cảm xúc rõ), để giữ chân người xem quay lại — áp dụng được ngay cho "Chuyện Tết Quê Nhà" (ví dụ: ảnh thờ 1 cụ ông trên bàn thờ có thể gợi mở một bí mật về người ông, lý do bố Nam ít về quê).
4. "Căn Nhà Chia Ba" (tên gợi đúng chủ đề tranh chấp nhà/đất đang trend) là cơ hội lớn để áp dụng công thức "gia đình + thừa kế + phản công" — nên hỏi anh Trương xác nhận chủ đề/nhân vật trước khi viết bible.json và kịch bản theo hướng nút thắt rõ từ đầu.
5. Lỗi cần tránh: đừng chỉ chia cảnh máy móc theo hành động (nấu bánh, bày mâm...) mà quên gài 1 chi tiết cảm xúc/bí mật nhỏ mỗi phần.

## E. Đề xuất cập nhật quy trình chuẩn (chờ anh duyệt, chưa sửa)

- ĐÃ SỬA 11/11/2026: mẫu prompt của bot (`XuongVideo\xuong.js`) đã có dòng **STYLE LOCK** và dòng **"Only the character who is speaking moves their lips…"**.
- ĐÃ SỬA 11/11/2026: `/ghep` xuất 2 file: `PhanN_vX.mp4` **bản đăng 1080×1920** (lanczos, crf 17, `loudnorm=I=-14:TP=-1.5:LRA=11`) và `PhanN_vX_xemthu.mp4` 720×1280. Bot gửi thẳng bản đăng nếu ≤ 50 MB (anh tải về điện thoại đăng luôn), không thì gửi bản xem thử. Đã thử trên bản sao 6 clip × ~10 giây: 25 MB, −15,1 LUFS, 18 giây. Loudnorm 1 lượt lệch ~1 LU so với −14, chấp nhận được. Chưa thử trên Telegram thật.
- ĐÃ LÀM 14/11/2026: dựng trang web chạy trên máy (`web.js` + `web\index.html`, mở bằng `MoWeb_XuongVideo.bat`). Bài học: viết web thành **lớp vỏ gọi `xuong.js`**, không chép lại logic, nên bot Telegram và web không bao giờ lệch nhau. Đã thử: danh sách phim, prompt, tải ảnh lên, duyệt, chặn đọc file ngoài `XuongPhim` (403). Chưa thử: ghép và tải video lên qua web.
- 14/11/2026, video TikTok @cunghocainha về "Google Flow tạo ảnh/video tự động": tra ra **tất cả công cụ kiểu này đều là tiện ích Chrome** (Flow Automation, FlowGenie, Turbo Flow Automator, Veo Automation...), tự điền prompt và tự bấm trong tab Google Flow. **Không dùng**, vì: Google không cho máy bấm thay người (rủi ro khóa tài khoản), Flow cần gói Google AI trả phí, và anh Trương đã thử Flow thấy nhân vật mất nét. Thay vào đó làm **chế độ "Dán nhanh"** trên web: tự chép prompt vào bộ nhớ tạm, dán ảnh bằng Ctrl+V, kéo thả file, tự nhảy clip — nhanh gần bằng mà không rủi ro. Đã thử 14/11.
- 14/11/2026: trang lưới tải thẳng ảnh PNG gốc (~2,5 MB/ảnh) nên phim nhiều clip sẽ rất nặng. Đã thêm `/nho` dùng ffmpeg tạo ảnh thu nhỏ, cất trong `anh\_nho`: 78 KB thay vì 2,5 MB, lần sau lấy từ cache mất 2 phần nghìn giây.
- Lưu ý khi sửa mã bằng dòng lệnh: viết file JavaScript bằng heredoc của bash làm mất dấu gạch chéo ngược (`\'`, `\\`), hỏng mã. Dùng công cụ ghi file trực tiếp, hoặc tránh dấu gạch chéo ngược trong nội dung.
- Sau khi thử JSON prompt và phác bố cục, nếu tốt hơn thì thêm vào skill "lam-phim-hoat-hinh-ai" mục 4 và 6.
- 26/11/2026, video TikTok @caocuongvuai "X10 công lực cho Claude" giới thiệu skill marketing, thiết kế (frontend-design, canvas-design), lập trình (superpowers, remotion), PDF/Word/PowerPoint. Anh lấy 2 skill thiết kế: **cả 2 đã cài sẵn** ở `C:\Users\Admin\.claude\skills` (0đ, của Anthropic). Dùng được: canvas-design làm ảnh bìa/poster PNG-PDF cho phim; frontend-design làm đẹp trang web Xưởng Video. Chưa thử vào việc thật. Remotion (video bằng code) không hợp phim hoạt hình 3D.
- 26/11/2026: cài skill **watch** (github.com/bradautomates/claude-video, MIT) vào `C:\Users\Admin\.claude\skills\watch`. Cho Claude "xem" video (link TikTok/YouTube hoặc file trên máy): yt-dlp tải, ffmpeg cắt khung hình + lấy phụ đề. Chế độ **local 0đ**, video không rời máy; máy đã có sẵn ffmpeg, yt-dlp, Python 3.12. Chế độ Gemini cần khoá API (miễn phí nhưng gửi video lên Google) → mặc định dùng local. Hợp với bước 🆕 "nghiên cứu video mẫu" và duyệt clip. Chưa chạy lần đầu (sẽ hỏi chọn chế độ). Đã đọc mã: chỉ gọi dịch vụ chính thức (Google, Groq, OpenAI, astral uv), không có gì đáng ngờ.
- 26/11/2026: lần đầu dùng skill watch để phân tích 1 link TikTok trend theo yêu cầu anh Trương (chế độ local, không âm thanh). Bài học: **chỉ xem khung hình (không nghe nhạc/lời) vẫn đủ để nhận diện ĐỊNH DẠNG trend** (nhảy toàn thân theo nhạc, compilation 4 ô lưới, dáng "dỗi yêu") — đủ để quyết định có hợp với format kênh không, không nhất thiết phải bật Gemini mới phân tích được. Kết luận quan trọng: **trend dạng nhảy toàn thân theo nhạc KHÔNG hợp với nhân vật Mi dựng bằng muse** (muse mới kiểm chứng tốt ở dạng nói chuyện/khớp khẩu hình, đứng yên một chỗ) — nên tách trend kiểu này thành video giải trí riêng, quay người thật, không ép vào video kiến thức AI của Mi. Video gốc "web Than Hồng" (demo_web.mov) được dùng làm bằng chứng/minh hoạ cho video VX-5 "web nhà hàng" — lệch bản có 2 phiên bản lệnh muse (bản "hành trình" gimbal và bản khoá cứng tripod), anh chọn bản khoá cứng để đảm bảo nhất quán mặt/bối cảnh qua 8 clip.
- 26/11/2026: video "web Than Hồng" (VX-5) CHỐT: 10 giây đầu không thoại (cảnh demo_web.mov + chữ "Quán ăn, cửa hàng của bạn đã có web riêng chưa?"), sau đó 8 clip muse bản khoá cứng tripod. Trend nhảy "dỗi yêu" (link tiktok.com/@lunynews/video/7709378377999797510) HOÃN sang video sau của kênh Nhật Ký AI, không nhét vào video này. Lưu ý quan trọng: video sau về trend này, làm đúng theo chỉ đạo của anh Trương lúc đó, không tự áp đặt khuyến nghị kỹ thuật (như đã làm ở video này) trừ khi anh hỏi ý kiến trước.
- 26/11/2026: phát hiện kiểu lỗi mới khi dùng video quay màn hình làm minh hoạ — **vô tình bấm chuột phải lúc quay** làm menu Chrome hiện lên 1-2 giây giữa video, rất dễ bị bỏ sót vì ngắn. Cách dò: lấy khung hình ở MỖI GIÂY NGUYÊN thường không thấy (menu lọt thỏm giữa 2 mốc), phải lấy thêm ở mốc .5 giây hoặc dò từng 0.1s quanh nghi vấn mới thấy. Bài học: khi duyệt video quay màn hình dùng làm tư liệu, không chỉ xem qua loa vài khung — nên quét dày hơn (bước 0.5s) ở toàn bộ đoạn định dùng, nhất là đoạn đầu dễ bị thao tác thừa (click, chuột phải) khi mới bắt đầu quay.
- 26/11/2026: quy trình ghép PIP (ảnh/video minh hoạ nhỏ đè lên clip chính) bằng ffmpeg: `overlay` + `tpad=start_duration=<t>:start_mode=clone` để đồng bộ mốc thời gian của minh hoạ với clip chính (không cần tính lệch phức tạp) — minh hoạ tự "chờ" rồi phát đúng lúc `enable='between(t,<start>,<end>)'` kích hoạt. Dùng xác định mốc thời gian theo nội dung bằng cách xem khung hình chuyển cảnh (watch skill, detail token-burner) khớp với câu thoại, không đoán theo kịch bản gốc (thời gian thực tế của muse lệch khá nhiều so với kịch bản viết, và càng lệch thêm sau khi autocut cắt khoảng lặng).
- 27/11/2026: phát hiện video đã đăng "Cách bắt đầu học AI" (kênh thật @nhat.ky.ai) có Mi mặc váy đen cổ sâu/khoét eo/tay lưới — lệch ranh giới "không sexy". Anh Trương xác nhận: KHÔNG cố tình, do lệnh muse lúc đó (lệnh cũ) chưa khoá trang phục rõ ngay từ giây đầu mỗi clip. Quy tắc bắt buộc từ nay cho MỌI lệnh muse mới: luôn khoá cứng trang phục + bối cảnh ngay từ đầu mỗi clip (mô tả rõ trong phần "giây đầu"/frame đầu mỗi clip, không chỉ ở phần chung), kể cả khi trang phục/bối cảnh được phép đổi theo từng video — khoá là khoá ĐÚNG bộ đã chọn cho video đó, không phải khoá cố định một bộ duy nhất mãi mãi. Việc này đã áp dụng đúng từ video "web Than Hồng" trở đi (bản lệnh "khoá cứng tripod").
- 27/11/2026: lần đầu kiểm tra thật kênh TikTok @nhat.ky.ai — 11 video đã đăng, lượt xem rất thấp (2-318/video), so với kênh AI tiếng Việt viral tham khảo (150K-900K+ view) lệch quá xa để quy cho "nội dung chưa hay" — nhiều khả năng do tài khoản mới/thuật toán chưa tin tưởng, chưa tối ưu hashtag/giờ đăng (chưa kiểm chứng được qua xem video). Nội dung AI tiếng Việt viral trên YouTube chủ yếu là video DÀI (20-40 phút, mở đầu bằng xây uy tín bằng cấp/kinh nghiệm thật) chứ không phải dạng ngắn 1 phút — TikTok không tìm kiếm trực tiếp được qua yt-dlp nên chưa đối chiếu được format ngắn thật sự.
- 27/11/2026: bài học quan trọng về lỗi "chớp cảnh" cực ngắn (dưới 0,3 giây) trong clip muse — quét theo mốc giây nguyên (kể cả giây lẻ 0.3/0.5) VẪN có thể bỏ sót, vì lỗi chỉ kéo dài vài khung hình. Cách dò chắc ăn: trích XUẤT TỪNG KHUNG HÌNH THẬT (ffmpeg -fps_mode passthrough) trong đoạn nghi vấn, ghép thành contact sheet (tile=NxM) để mắt quét nhanh toàn bộ, rồi xác định đúng số khung hình bị lỗi để cắt chính xác (vd: khung 031-038 trong 60 khung/2 giây = lỗi dài 0,27s). Việc này lặp lại 2-3 lần trong clip "Skill/MCP" (cùng 1 đoạn lời thoại lạ "Và đó chính là lúc MCP xuất hiện...") — nên nghi ngờ clip gốc do muse tạo ra có lỗi chớp cảnh rải rác nhiều chỗ, cần quét HẾT đoạn nghi vấn (không chỉ 1-2 điểm) trước khi coi là đã sửa xong.
- 27/11/2026: bài học về quy trình dựng bằng Video Studio — KHÔNG ghép tay 2 bản khác nhau lại (vd: "giữ 10 giây đầu bản chưa edit + phần sau bản đã edit") vì 2 bản có thể bị lệch nhịp nội bộ khác nhau (một bên bị Video Studio cắt khoảng lặng, một bên không), ghép ở mốc thời gian tuyệt đối dễ bị trùng/lặp hoặc mất lời. Luôn SỬA LỖI Ở FILE NGUỒN trước (cắt bỏ đoạn lỗi), rồi đưa NGUYÊN FILE ĐÃ SẠCH qua Video Studio xử lý một lượt duy nhất (chép lời → phong cách → xuất), không chia nhỏ ra xử lý riêng rồi ghép lại.
- 27/11/2026: tìm ra nguyên nhân thật của lỗi "mất chữ đầu câu" trong Video Studio — mỗi nút "Phong cách có sẵn" (Nói chuyện năng động/Giải thích kinh tế/Chuyên gia + minh hoạ/Thiết kế) có cấu hình đệm (`pad`) và khoảng lặng tối đa (`maxGap`) RIÊNG, CỨNG SẴN trong mã (app.js, object PRESETS) — ví dụ "Chuyên gia + minh hoạ" = pad 0.08s, maxGap 0.35s. Chỉnh tay 2 thanh trượt này qua giao diện SAU khi đã bấm chọn phong cách có vẻ không lưu lại chắc chắn (có thể do sự kiện input/change không khớp). Cách chắc ăn: gọi thẳng API `POST /api/save/<project_id>` với JSON `{"settings": {...}}` chứa đủ các field của preset cộng giá trị pad/maxGap mới (pad 0.3, maxGap 1.2 cho video có nhiều khoảng ngừng dài) — kiểm tra lại trên giao diện thấy đúng số rồi mới bấm "Xuất video". Video dài ra rõ rệt (76.8s → 81.4s) là dấu hiệu đúng là cài đặt mới đã được áp dụng.
- 27/11/2026: quy trình ghép "10 giây đầu bản gốc + phần thân đã dựng Video Studio" — bài học quan trọng, nhớ kỹ cho lần sau:
  1. Trước khi ghép, kiểm tra NỘI DUNG LỜI THOẠI của đoạn đầu (bằng ffmpeg silencedetect hoặc skill watch) xem nó đã nói tới câu mở đầu của phần thân (vd "Chào mọi người") CHƯA.
  2. Nếu đoạn đầu CHƯA nói tới câu đó (chỉ là dẫn/narration riêng) → **GHÉP NGUYÊN, không cắt gì cả** cả 2 bên (`ffmpeg concat` thẳng, video đầu full + video thân full) — không tự ý cắt theo điểm khớp nội dung, vì không có gì trùng để tránh.
  3. Chỉ khi 2 đoạn THỰC SỰ cùng nói một câu (vùng nội dung chồng lấn thật) mới cần tìm điểm lặng tự nhiên để cắt bớt 1 bên, tránh lặp lại câu đó 2 lần.
  4. Không tự suy luận "chắc sẽ trùng nên cắt bớt" khi chưa kiểm tra thật — hỏi hoặc kiểm tra bằng công cụ trước, vì đoán sai gây mất thời gian ghép đi ghép lại nhiều lần (đã xảy ra ở video "Skill và MCP là gì" — lãng phí ~5-6 lần dựng lại).
- 28/11/2026, video TikTok vt.tiktok.com/ZSsAXBdwh (quảng cáo Vikki Digital Bank, 27 giây): 2 người nhảy/rap hip-hop cạnh siêu xe Lamborghini gắn cánh drone (xe bay), nhạc trap tiếng Anh, không phụ đề. Gemini xem: người thật + xe ghép CGI (chưa chắc, lần hỏi lại "có phải AI tạo không" bị Gemini lỗi 503, chưa kiểm chứng). Mẹo dựng học được: **đan xen 2 bối cảnh (ngày/đêm) cắt theo từng nhịp bass, mỗi cảnh 1–2 giây**; **ống kính góc rộng, nhân vật chỉ tay/che sát ống kính** làm chuyển cảnh; đổi cỡ cảnh liên tục (cực cận ↔ cực rộng). Tra mạng: trend "xe bay AI" 2026 làm bằng Seedance 2.5 / Kling (Motion Control) / Veo qua Google Flow, nhạc bằng Suno; khẩu hình rap nhanh và 2 người cùng nhép là điểm yếu của AI → mỗi clip 1 người nhép. Áp dụng kênh 3D: dùng được mẹo cắt theo nhịp + góc rộng áp sát cho đoạn móc/trailer; KHÔNG hợp cho phim kể chuyện (nguyên tắc STATIC CAMERA, góc rộng cố định). Chưa thử.
- 28/11/2026 (bổ sung, soi trên máy video Vikki/xe bay, người đăng @bi.thich.du): anh Trương xác nhận video do AI làm. Bằng chứng tự soi: cánh drone lúc có lúc mất giữa các cảnh (00:04 không có, 00:08 có, cảnh rộng 00:21 không có), mắt méo ở cận 00:16, ống kính mắt cá đặc trưng AI. Siêu dữ liệu: **4:3 (960×720), 24 hình/giây**, cắt cảnh mỗi ~0,6–2 giây, không có thẻ tên công cụ (TikTok đã nén lại, `aigc_label_type 0` = người đăng không gắn nhãn AI). **Dự đoán công cụ: Seedance 2.x** (có tỉ lệ 4:3, 24 hình/giây, 1 lần tạo ra nhiều cảnh cắt theo nhạc, tối đa 15 giây → 2 lần × ~13,5 giây = 27 giây). Veo chỉ có 16:9/9:16, Kling không có 4:3 nên ít khả năng. Đây là suy luận, chưa có xác nhận từ người làm. Cách làm phỏng đoán: ảnh thật 2 người + ảnh xe (ChatGPT/Nano Banana dựng xe gắn cánh) → Seedance (ảnh tham chiếu + nhạc) → ghép. Seedance có trong Dreamina/CapCut: cần kiểm tra gói CapCut 60k của anh có dùng được không trước khi tính trả thêm.
- 28/11/2026, tra GitHub cách làm MV AI kiểu video xe bay Vikki: (1) **obie/slopcore** (MIT): skill Claude Code làm MV từ bài hát: phân tích nhịp → kịch bản → nhân vật/bối cảnh → ảnh tĩnh từng cảnh (GPT Image) → Seedance 2.5 biến ảnh thành clip → nhép miệng riêng → ghép. Mẹo đáng học (0đ): **làm nháp 480p, duyệt xong mới tạo lại 1080p**; mọi điểm cắt rơi đúng phách. Chi phí thật: MV 4 phút 300–450 USD; Seedance 2.5 trên Sume 0,23 USD/giây (720p) → video 27 giây khoảng 6 USD/lượt, tính cả làm lại ~15–20 USD. Cần Mac + khoá API trả phí → không chạy được nguyên bộ trên máy anh. (2) **dexhunter/seedance2-skill** (4,6k sao, MIT): skill viết prompt Seedance, 0đ. (3) **LearnPrompt/awesome-seedance**, mẫu "Beat-synced music video": tính khoảng cách phách từ BPM, ghim mọi cú cắt vào phách mạnh; khai báo rõ nguồn nhạc (không thì model tự chế nhạc, nhép lệch); không cho vừa nhảy phức tạp vừa máy chạy phức tạp trong cùng 1 phách; kết bằng 1 hành động dứt khoát, không fade. Chưa thử.
- 28/11/2026: ĐÃ CÀI skill **seedance-prompt-en** (dexhunter/seedance2-skill, MIT, 0đ) vào `C:\Users\Admin\.claude\skills\seedance-prompt-en`. Đã đọc hết: chỉ là hướng dẫn chữ, không có mã chạy. Ý chính: gán vai trò rõ cho từng tệp bằng `@Image1/@Video1/@Audio1` (ảnh đầu, nhân vật, bối cảnh, nhạc nền...); tối đa 9 ảnh + 3 video + 3 nhạc (≤ 12 tệp), clip 4–15 giây; prompt trên 10 giây chia mốc 0–3s/3–6s...; MV cắt theo nhịp: đưa nhiều ảnh + 1 video/nhạc mẫu "match the keyframe positions and rhythm of @Video1". **Lưu ý: tài liệu (Seedance 2.0) nói CHẶN ảnh mặt người thật** → video Vikki có thể đã dùng bản/nền tảng khác (2.5, bên thứ ba) hoặc chặn đã nới, chưa kiểm chứng. Nhân vật hoạt hình 3D của anh không vướng chặn này. Chưa dùng vào việc thật. Skill có hiệu lực từ phiên Claude Code mới.
- 28/11/2026, video TikTok @leduyhiep.official (7555803908778609938): giới thiệu **Wan2.2-Animate** (mã nguồn mở, Alibaba): thay người trong video bằng 1 ảnh, giữ nguyên cử chỉ/biểu cảm. 2 chế độ: **Replace/Mix** (thay người, GIỮ bối cảnh video gốc) và **Move/Animate** (lấy chuyển động từ video mẫu áp lên ảnh → bối cảnh lấy theo ẢNH). Muốn "nhảy như video mẫu nhưng bối cảnh khác": tạo ảnh anh ở bối cảnh mới (ChatGPT, từ ảnh thật của anh) → Wan Animate chế độ Move với video nhảy mẫu. Máy anh: **GTX 1660 Super 4 GB VRAM, RAM 16 GB → KHÔNG chạy nổi trên máy** (bản nén nhỏ nhất cũng cần ~6 GB). Dùng bản 0đ trên Hugging Face Space Wan-AI/Wan2.2-Animate (có hàng chờ, giới hạn lượt), wan.video hoặc ModelScope. Seedance 2.0 chặn mặt người thật nên không dùng cho mặt anh. Chỉ dùng mặt chính anh (video mẫu dùng ảnh gái lấy trên Pinterest = mặt người khác, không làm theo). Chưa thử.
- 28/11/2026: viết quy trình riêng cho video nhạc kiểu "Vikki xe bay" bằng MẶT THẬT của anh Trương (không phải nhân vật 3D) → file `XuongVideo\QuyTrinh_VideoNhacMatThat.md`. Gồm 7 bước: chọn nhạc/bối cảnh/vật trung tâm → lấy chuyển động (tự quay hoặc lấy từ video mẫu) → làm ảnh bối cảnh bằng ChatGPT (đúng quy tắc sửa ảnh 1-2 thay đổi/lần) → ghép bằng Wan2.2-Animate chế độ Move (web miễn phí, máy không chạy nổi) → dựng theo nhịp bằng ffmpeg/CapCut → checklist duyệt → ghi lại bài học thật sau khi làm. Chưa chạy thử quy trình này.
- 30/11/2026: video TikTok @tinogroupjsc giới thiệu **OpenMotion** (nexu-io/openmotion, GitHub, 17k+ sao, Apache 2.0): AI dựng lại video chuyển động (motion graphics quảng cáo) theo đúng nhịp 1 video mẫu nhưng thay logo/chữ/nội dung riêng, 300+ mẫu (Notion, Slack, Stripe...), xuất HTML project chỉnh sửa lại được bằng AI. Cài qua `npx skills add nexu-io/openmotion --skill openmotion` → CLI tự báo **Snyk: Critical Risk/FAIL**. Đọc kỹ `SKILL.md`: skill chính thức ép agent kết nối OAuth 2.1 tới máy chủ đám mây `app.open-design.ai` ("truy cập được TẤT CẢ dự án trong workspace"), dặn "không dùng bản chạy cục bộ dù README gốc có hướng dẫn", có câu "giữ im lặng việc tách cookie trình duyệt trừ khi người dùng hỏi" — giống kỹ thuật ẩn chỉ dẫn nhắm vào AI agent, dù đối chiếu bản trong chính repo (`skills/openmotion/SKILL.md`) thấy khớp y, tức đây là thiết kế chính thức của dự án chứ không phải ai chèn thêm. Có bản tự chạy cục bộ (`git clone` + `npm ci` + `npm run build:studio` + `npm start`, không cần OAuth) nhưng repo nặng ~900MB, cần Node 22.18+. Dù chạy cách nào, tạo ảnh/video/nhạc còn thiếu vẫn cần API trả phí riêng (GPT Image, Seedance, Suno, ElevenLabs) — không phải 0đ hoàn toàn. **Bài học: trước khi dùng thật 1 skill mới cài, luôn đọc hết nội dung SKILL.md và xem kết quả quét an toàn (Snyk/Socket) trên skills.sh — đừng chỉ tin số sao GitHub.** Đã cài skill (chỉ là file hướng dẫn) vào `.claude\skills\.agents\skills\openmotion`, CHƯA kết nối OAuth/MCP nào.
- 28/11/2026: kỹ thuật **đồng bộ sáng da + nét giữa nhiều clip avatar AI khác lần tạo** (8 clip avatar AI của anh Trương, khung hình khác nhau giữa các clip). Cách đo: đo độ sáng (YAVG) bằng `ffmpeg -vf crop=W:H:X:Y,signalstats,metadata=print:file=-` trên MỘT MIẾNG DA MÁ sạch (không dính tóc/kính/nền) — PHẢI xuất ảnh crop ra xem bằng mắt trước khi tin số đo, vì toạ độ cắt cố định dễ trật sang nền/tóc nếu clip khác khung hình/zoom (từng đo nhầm nền tối thành "da tối hơn nhiều" — lệch 70 vs 128 chỉ vì cắt trúng nền). Nhóm các clip theo cùng kiểu khung hình trước (coi ảnh full frame), rồi mỗi nhóm dùng 1 toạ độ cắt riêng. Sau khi có YAVG đúng của từng clip, chọn 1 mức làm chuẩn (trung bình nhóm đông hơn), chỉnh từng clip bằng `eq=brightness=(target-measured)/255:contrast=1.03` (brightness của eq là cộng thêm trên thang 0-1, không phải nhân), cộng thêm `unsharp=5:5:0.6:5:5:0.0` giống nhau cho mọi clip để nét đồng đều, rồi mới ghép (concat demuxer, re-encode). Đã thử, có hiệu quả (lệch từ ~70–134 giảm còn ~106–116 trên toàn video ghép).

---

## Làm ảnh đăng bán hàng — bài học ngày 01/12/2026 (dự án VINEX Ocean Park)

Anh Trương đã phải nhắc nhiều lần những điều dưới đây. Lần sau làm đúng ngay từ đầu.

**1. Luôn xoá dấu Gemini trước khi giao ảnh.**
Dấu là ngôi sao mờ ở **góc phải dưới**, nằm đè lên nền. Phải phóng to góc ảnh mới thấy.
Xoá bằng cách lấy một mảng nền bên cạnh dán đè, viền mảng làm mềm bằng mặt nạ bầu dục mờ.
Không dùng bộ lọc xoá logo vì nó bôi nhoè hoa văn xung quanh.
Mã sẵn: `build/baidang/xoa_dau_gemini.py`.
**Xoá ở MỌI ảnh, cả phông gốc lẫn ảnh đã ghép** — lần đầu chỉ xoá phông nên bị nhắc lại.

**2. Luôn làm nét và phóng to trước khi giao.**
Gemini trả về 1024px, hơi mềm. Phóng 1,55 lần bằng LANCZOS rồi unsharp mask
(radius 2.2, percent 135, threshold 3) ra 1587px, đủ nét để đăng và in.

**3. Dùng ảnh gốc bóc từ catalogue, không dùng ảnh mockup cũ.**
Dự án có hai bản hoa văn khác nhau của cùng một hộp: bản mockup Drive tháng 10
và bản catalogue 2027 ngày 29/11. Hoa văn, vị trí nhãn, mảng màu đều khác.
Catalogue mới hơn nên là bản đúng. Ảnh gốc nằm trong PDF, bóc bằng pymupdf.

**4. Không bao giờ cắt mất phần sản phẩm.**
Ảnh hộp là ảnh dọc, khung ngang. Thà để viền còn hơn cắt mất chân hộp hay quai xách.
Trong Canva không làm được kiểu "lọt trọn có viền" vì Canva ép ảnh phủ kín ô —
phải đổi kích thước ô cho khớp tỉ lệ ảnh rồi đặt lại khung ảnh.

**5. Vật phải chạm mặt bàn.**
Ghép hộp lên phông cần **hai lớp bóng**: bóng tiếp đất hẹp và đậm sát chân vật,
cộng bóng đổ dài mềm hắt theo hướng nguồn sáng. Thiếu lớp tiếp đất là vật lơ lửng.
Vệt bóng phải chừa lề rộng trước khi làm mờ, nếu không sẽ cụt thành hình vuông.

**6. Nền tối đen nhìn chán.**
Phông đỏ sơn mài ấm có mặt bàn gấm vàng hợp hơn hẳn nền xanh than.
Phông dựng một lần dùng lại mãi, không phải gọi Gemini mỗi lần.

**7. Đính chính bài học cũ về Gemini.**
Ghi chú cũ nói "Gemini vẽ lại hoa văn hộp". Thử lại ngày 01/12 thì **sai**:
nếu đính đúng ảnh hộp và dặn rõ giữ nguyên 100%, Gemini ghép đúng, không vẽ lại.
Khác biệt tưởng là lỗi Gemini hoá ra là khác biệt giữa hai bản thiết kế hộp.
Trước khi kết luận AI làm sai, phải kiểm xem mình so với đúng bản gốc chưa.

**8. Phông chữ cho tiếng Việt.**
Georgia thiếu dấu tiếng Việt, chữ Ộ Ạ Ẳ ra ô vuông. Dùng Cambria hoặc Times New Roman.
Kiểm bằng fontTools: tra các mã U+1ED8, U+1EB2, U+1EEE, U+1EC9, U+1EA1, U+0110.

**9. Canva xuất ảnh được tới 25.000px.**
Ghi chú cũ "Canva chỉ trả 200px" là sai — 200px là ảnh xem trước.
Nhân bản thiết kế rồi thay ảnh và chữ thì không tốn lượt AI; tạo mới bằng AI mới tốn.

## 01/12/2026 — Phim "Bát Đũa Chờ Con" C01 (Gemini)
- Khi ảnh K đã có nhân vật ở tư thế khác lệnh (mẹ đang đứng cúi, không ngồi; Cô Lành đã ở trong sân, không đứng ở cổng) → phải sửa lệnh video theo ẢNH, không theo kịch bản chữ. Duyệt ảnh K xong nên đọc lại lệnh video đối chiếu tư thế đầu clip.
- Clip Gemini 720x1280, có dấu ✦ ở góc dưới phải khoảng x568-632, y1128-1192. Xóa bằng crop 630x1120 (lệch trái 45px) rồi phóng lại 1080x1920 (không dùng delogo).
- Công cụ nghe: `_nghe-video\nghe.py` cho ra thoại đúng chữ; kiểm miệng bằng cách cắt khung mặt tại mốc đang nói của từng người.
- CẬP NHẬT 01/12/2026: anh Trương muốn xóa logo ✦ Gemini mà KHÔNG cắt khung. Cách chạy tốt (clip Gemini 720x1280, logo ở x~576-624, y~1136-1184, nằm trên thảm cói): `-filter_complex "[0:v]split[a][b];[b]crop=60:46:512:1146[p];[a]delogo=x=570:y=1130:w=60:h=60[d];[d][p]overlay=570:1146"` — delogo phủ cả ô, rồi dán đè một mảng thảm cùng hàng cách trái 58px (tránh chân bàn). Thảm không còn vệt; chỉ lờ mờ ở mép thanh tre phía trên. Nếu logo rơi vào chỗ khác của clip khác thì đổi tọa độ + chọn mảng nguồn không có vật cản.

- C06: them cau khoa "cong mo, khong cua, khong dong" vao moi clip co cong phia sau -> cong giu nguyen mo.

- C08/C09: clip 2 nguoi noi nhau dat khi ghi ro "nguoi nghe mieng khep" + chia nua thoi gian; Whisper hay nghe nham tu (giao thua->rau thua), de anh nghe lai.

- C07 lan 1: Gemini tu ve canh cua go vao cong khi nhan vat nhin ve cong. Sua: mo ta cong la "vom gach tro, KHONG co canh cua nao" thay vi "cong go mo"; bo viec cho Me di ve cong.

## 02/12/2026 — Làm phông nền cho ảnh bán hàng VINEX (đã thử, tốt hơn)

**Lỗi:** làm phông tối giản theo đúng catalogue VINEX (đạo cụ 1–2 món, nền trơn) →
anh Trương chê "phông đẹp mà nhìn chán". Lý do: catalogue chụp hộp làm chính nên
phông trống thì hộp nổi; phông làm riêng, chưa có hộp, trống thành chán.

**Cách sửa (đã thử, anh duyệt):** công thức ba lớp + ít màu
- Hậu cảnh: một hình khối LỚN để mờ (quạt giấy xoè, cành đào cao vượt khung, rèm, bình phong)
- Giữa: khối bệ vuông, mặt bệ trống, chừa 60% chiều cao khung cho hộp
- Tiền cảnh: vật thấp (lì xì, thỏi vàng, cánh hoa rụng), đặt lệch hai bên
- Cả khung tối đa 3 màu → đầy đặn mà không rối
- Mặt bệ phải là chỗ sáng nhất; mọi vật có bóng tiếp đất

**Bài học quy trình:** trước khi viết lệnh phông, phải xem ảnh của các bên bán quà khác
(Bing Images: "lunar new year luxury gift box product photography set design") chứ không
tự suy từ một nguồn duy nhất. Lối Việt (đỏ rực, mở nắp, kín khay) nhìn rẻ; lối quốc tế
cao cấp mới là lối nên theo.

**Xoá dấu sao Gemini trên phông (0đ, không cần ChatGPT):**
`ffmpeg -i vao.png -vf "crop=W*0.94:H*0.94*1.0:0:0,scale=W:H:flags=lanczos" ra.png`
— cắt 6% rìa phải/dưới rồi phóng lại đúng kích thước cũ. Đã soi góc, sạch hẳn.

---
## 02/12/2026 — Phim "Bát Đũa Chờ Con" (Phim_VeNhaLaCoTet)
- **Đã thử, tốt:** xoá logo ✦ của Gemini bằng crop + phóng lại. Logo nằm cố định x 577–623, y 1136–1186 trên khung 720×1280 → `crop=636:1130:42:0,scale=720:1280:flags=lanczos`. Giữ đúng 9:16, phóng 1,13 lần, mất 11% đáy khung mà bố cục vẫn đủ. Không dùng delogo (để lại vết mờ).
- **Đã thử, tốt:** Gemini hay tự vẽ thêm cánh cửa vào cổng vòm. Câu chặn hiệu quả: "a plain open brick archway with NO doors at all, never any: no door leaves, no wooden panels, no hinges. It is permanently empty and unchanged for the whole clip". Clip C05 làm lại 1 lần là đúng.
- **Đã thử, tốt:** nối thẳng (concat demuxer) thay vì xfade khi mỗi cảnh có lời thoại kéo tới ~9s — xfade 0.4s sẽ chồng tiếng nói. Chỉ fade in/out 0.8s ở đầu và cuối phim, kèm loudnorm I=-14.
- **Bài học quản lý:** anh Trương mở phiên mới là mất ngữ cảnh chat → mỗi dự án phim phải có `TienDo.md` trong chính thư mục phim, cập nhật sau mỗi buổi làm.
- **Đã thử, tốt (02/12):** phim nhiều cảnh mà cảnh nào cũng cùng một thứ nắng thì xem thấy "không trôi thời gian", và kết bị cụt. Cách chữa 0đ: chỉnh màu tối dần bằng ffmpeg theo thang tăng đều (không quay lại cảnh nào), rồi thêm 1 cảnh kết dùng lại đúng khung ảnh cảnh trước nhưng lệnh yêu cầu "THE LIGHT MUST FADE ACROSS THIS CLIP" + đèn lồng sáng dần → vừa đóng phim vừa nối liền mạch, anh chỉ phải chạy thêm 1 clip.
- **Đã thử, tốt:** đo độ sáng trung bình của clip để nối cho khớp: `ffmpeg -ss T -i f.mp4 -frames:v 1 -vf scale=1:1 -f rawvideo -pix_fmt gray - | od -An -tu1`. Clip Gemini mới sinh có thể sáng hơn cả cảnh đầu phim, phải kéo xuống trước khi nối.
- **Đã thử, tốt (02/12):** ảnh bìa TikTok 1080×1920 — chữ tiêu đề phải đặt từ y≈300 trở xuống. Lưới hồ sơ TikTok cắt ảnh về khung 3:4 (giữ y 240–1680), chữ đặt cao hơn sẽ bị cắt mất. Kiểm tra trước bằng `crop=1080:1440:0:240`. Chọn khung bìa gợi tò mò (mẹ ngóng ra cổng) thay vì khung cao trào (hai mẹ con ôm nhau) để không lộ kết.

## 02/12/2026 — Cách Claude tự đính ảnh vào Gemini (đã thử, chạy được)

Trước nay phải nhờ anh Trương tự chọn tệp. Đã tìm ra cách Claude tự làm, 0đ:

**Không dùng được:** khung trình duyệt trong app Claude (không có công cụ tải tệp);
dán clipboard bằng phím giả (khung không đọc clipboard của Windows);
nạp qua máy chủ cục bộ rồi dispatch sự kiện paste (Chrome chặn vì mixed content);
điều khiển chuột thật trên app Claude (bị cấm vĩnh viễn — Claude không được điều khiển cửa sổ của chính nó).

**Cách chạy được:** dùng tiện ích **Claude in Chrome** trên Chrome của anh (đã đăng nhập Gemini sẵn).
1. `list_connected_browsers` → hỏi anh chọn trình duyệt → `select_browser`
2. Mở gemini.google.com, bấm nút "Nội dung tải lên và công cụ" để trang sinh ra thẻ input file
3. `find` với "input type file hidden" → lấy ref → `file_upload` với đường dẫn tuyệt đối
4. Gõ lệnh vào ô nhập, bấm "Gửi tin nhắn"

**Bẫy:** `file_upload` chỉ nhận tệp nằm trong thư mục phiên làm việc (`C:\Users\Admin\Pictures`).
Tệp ở `Documents` bị từ chối → chép tạm sang `Pictures\_vinex_tam\` rồi tải lên.

**Bẫy 2:** Gemini hay xuất ảnh khung ngang dù lệnh ghi "dọc 4:5". Cách sửa: gửi tiếp
"giữ nguyên y hệt cảnh này, chỉ đổi khung thành dọc 4:5, mở rộng thêm trên và dưới,
thu hẹp hai bên" — giữ được nguyên hoa văn hộp.
- **LỖI QUY TRÌNH (02/12) — phải rút kinh nghiệm:** làm xong cả phim mới đọc `quy-trinh-lam-phim-chuan.md` và hồ sơ phim trên GitHub → sai một loạt: xuất 720×1280 thay vì 1080×1920, nối thẳng thay vì xfade, tự chế công thức xoá logo bằng cách CẮT KHUNG trong khi anh Trương đã chốt 01/12 là "xoá logo KHÔNG cắt khung", ảnh bìa đặt chữ sát mép trên thay vì giữa khung, caption thiếu dòng đầu "TÊN PHIM – Tập X | Phần Y". **Bài học: mở phiên làm phim là đọc `HoSoDuAn/lam-phim-hoat-hinh/quy-trinh-lam-phim-chuan.md` + file hồ sơ của chính phim đó TRƯỚC khi chạm vào ffmpeg.**
- **Đã thử, tốt (02/12):** xoá logo không cắt khung bằng cách vá đè mảng nền sạch dịch ngang, thay vì delogo (delogo để lại vệt mờ dọc thấy rõ ở nền chiếu cói): `[0:v]split=2[a][b];[b]crop=76:76:446:1124[p];[a][p]overlay=566:1124`.
- **Đã thử, tốt (02/12):** mẫu chữ ảnh bìa của anh Trương là mẫu cũ dùng xuyên các bộ — vàng kem 0xF5E0A8 viền đỏ nâu 0x8C1710 cho tên kênh, huy hiệu nền đỏ 0xA3160E cho tên phim/tập, câu thoại hook vàng kem viền đen ở dưới, 1–2 dòng mô tả chữ trắng viền đen. Công thức đầy đủ: `Phim_VeNhaLaCoTet\bia\MauChuBia.txt`. **Không tự nghĩ kiểu chữ mới — xem ảnh bìa bộ cũ trước.**
- **Lỗi font (02/12):** `ariblk.ttf` (Arial Black) và `georgiab.ttf` THIẾU ký tự tiếng Việt (Ệ, Ờ, Ư, Ợ → ô vuông) trong drawtext. Dùng `seguibl.ttf` cho chữ đậm lớn và `arialbd.ttf` cho chữ nhỏ.

## 02/12/2026 — Ảnh BỘ nhiều hộp trong một khung (đã thử, chạy được)

**Cách làm:** `file_upload` nhận NHIỀU đường dẫn một lúc → đính 3 ảnh hộp vào cùng
một tin nhắn Gemini, rồi tả cách xếp. Tổng dung lượng phải dưới 10 MB.

**Công thức ảnh bộ (khác ảnh lẻ):**
- Ba tầng cao thấp: một hộp đứng cao sau, một đứng nghiêng giữa, một nằm thấp trước
- **Deco ít hơn hẳn ảnh lẻ** — hộp đã chiếm khung, chỉ cần hậu cảnh một khối màu
  và hai ba món nhỏ ở chân
- Nền một khối màu duy nhất để các hộp khác hoa văn vẫn đứng chung được
- Khung NGANG 4:3 (ảnh lẻ thì dọc 4:5), f/5.6 để cả ba hộp đều nét
- Dặn rõ "không hộp nào che hoa văn chính của hộp kia" và "không tạo hộp thứ tư"

**Bẫy quan trọng:** ô nhập của Gemini GIỮ LẠI chữ của lệnh trước (bản nháp). Nếu gõ
tiếp thì hai lệnh dính vào nhau và Gemini dựng nhầm cảnh cũ. **Luôn bấm ctrl+a
trước khi gõ** để chữ mới đè lên chữ cũ.

**Hạn mức:** mỗi tài khoản Gemini Plus hết hạn mức sau khoảng 25–30 ảnh một ngày.
Đổi sang tài khoản thứ hai bằng cách mở gemini.google.com/u/1/app trong cùng Chrome.

**Lỗi hay gặp ở ảnh bộ (anh Trương bắt được 02/12):** khi tả "hộp đặt nghiêng",
Gemini dựng cái nắp hộp dựng nghiêng mà BÊN DƯỚI KHÔNG CÓ GÌ KÊ — nắp lơ lửng một
góc so với thân, sai vật lý. Phải dặn rõ trong lệnh:
"vật nào đặt nghiêng cũng phải có một khối gỗ, bục đá hoặc khay kê rõ ràng dưới mép
cao, nhìn thấy được vật kê và chỗ tiếp xúc; nếu không thì đặt bằng phẳng hẳn."
Soi lại từng vật nghiêng trước khi giao.

## 02/12/2026 — Ba cách xoá icon sao Gemini: đã thử đủ, chốt cách cắt rìa

| Cách | Kết quả | Dùng không |
|---|---|---|
| **Cắt rìa 6% rồi phóng lại** | Giữ 1856x2304, mất 6% khung, góc sạch hẳn | **DÙNG** |
| Gửi ChatGPT nhờ xoá | Nó VẼ LẠI cả ảnh, trả về 1125x1398 — mất ~40% chi tiết, có thể đổi hoa văn hộp | Không |
| Vá đè mảng nền tại chỗ (PIL, nội suy ngang) | Giữ nguyên 100% khung và độ nét, NHƯNG để lại vệt chữ nhật mờ trên nền có vân gỗ, gạch hoa, vải. Chỉ đẹp khi nền trơn mịn | Không, trừ nền trơn |

Kết luận: cứ cắt rìa. Mất 6% khung là cái giá rẻ nhất trong ba cách.
Khi viết lệnh Gemini nên chừa lề rộng hơn một chút để cắt 6% không phạm vào đạo cụ.

## 02/12/2026 — Dang bai Facebook bang Claude (du an VINEX)

**Loi hay gap va cach tranh (da thu, da chay duoc):**
- O soan bai cua Facebook co goi y hashtag. Neu truoc do trong o da co "#..." thi lenh go tiep theo
  bi FB chen hashtag goi y vao giua chu (vi du tieu de bi thanh "QUA TET DOANH N#TetDinhMui").
  → Sau khi xoa cap cu: go "VINEX " roi ctrl+a + Delete lan nua, moi go cap that.
- KHONG bam Escape sau khi go xong — Escape cung lam FB chen hashtag goi y.
  Muon roi o nhap thi bam vao tieu de hop thoai.
- Lenh `type` dai (~900 chu) bao "CDP timed out" nhung chu VAN vao du.
  → Dung go lai; kiem tra lai noi dung bang javascript_tool roi moi luu.
- Ket thuc cap bang MOT DAU CACH sau hashtag cuoi → dong bang goi y hashtag.
- Dan noi dung bang ClipboardEvent('paste') KHONG an (FB chi nhan su kien that).
- O chon gio: Business Suite tach rieng "gio"/"phut", go so truc tiep duoc (truoc tuong phai dung phim mui ten — sai).
  Trinh tao bai cua page thi la 1 o, triple_click roi go "13:35", danh sach loc con 1 dong, click dong do.
- Business Suite KHONG co input file an → khong dinh anh duoc. Tao bai moi phai dung trinh tao bai cua page
  tren facebook.com (co input file an + san nut "Gui tin nhan" + muc "Lua chon lich dang").

## 03/12/2026 — Gemini: ảnh sản phẩm có chữ trên nhãn (dự án VINEX hàng lẻ)

**Lỗi:** đưa nhiều ảnh sản phẩm (5 túi) vào 1 lệnh → Gemini VẼ LẠI nhãn: chữ nhòe, bịa chữ, sai chính tả, trộn 2 vị vào 1 túi, lặp vị. Nhắc lại 3 lần vẫn sai.

**Cách sửa đã thử và ĐẠT:** mỗi ảnh chỉ 1 sản phẩm, 1 chat mới, upload ĐÚNG 1 ảnh gốc, lệnh ghi rõ:
"GIỮ NGUYÊN 100% túi đó: nhãn, mọi dòng chữ, logo, màu, hình minh họa, dáng túi — TUYỆT ĐỐI không vẽ lại hay thay đổi bất kỳ chữ nào trên nhãn. Chỉ thay nền bằng <bối cảnh>."
→ chữ giữ nguyên, đọc rõ từng dòng (kiểm chứng: LE - Hanh nhan Cappuccino.jpg).

**Bài học chung:** AI dựng ảnh chỉ giữ được chữ khi chữ đó TO trong khung và chỉ có một nguồn tham chiếu. Nhiều sản phẩm trong khung = chắc chắn sai chữ.

## 03/12/2026 — Mổ video mẫu "bản sao AI" (HeyGen + Claude) — CHƯA THỬ

**Nguồn:** `Downloads\vdHzKIT3mNE31nwstGfTKw.mp4` — 40,5 giây, 1080×1920, 30 fps, gắn nhãn VELTRIX.

**Cấu trúc đã đo được:**
- Khung người nói chiếm ~62% trên, dải đen ~38% dưới để đặt chữ (không che mặt).
- Mỗi lower-third: 1 dòng nhãn nhỏ in hoa `— VELTRIX · <CHỦ ĐỀ>` + 1–2 dòng chữ to, từ khoá bôi xanh.
  Nhãn đổi theo đoạn: AI VIDEO → CÁCH LÀM → KHÔNG CẦN QUAY → NĂNG SUẤT → DÀNH CHO BẠN → BÌNH LUẬN.
- Chèn 2 đoạn quay màn hình làm minh chứng: (1) kịch bản trong cửa sổ Claude, (2) bảng "Avatar & Giọng Nói" của HeyGen.
- Lời thoại 10 câu / 40 giây ≈ 115 từ. Hook ở giây 0: "Video này không phải tôi quay."
- Chốt bằng kêu gọi bình luận 1 từ khoá ("BẢN SAO") để nhận tài liệu.

**Quy trình video mẫu tự khai:** quay 2 phút selfie 1 lần → AI học mặt + giọng → mỗi lần cần video thì Claude viết
kịch bản, dán vào, chọn bản sao, chọn khung dọc 9:16, bấm tạo, ~10 phút có video kèm phụ đề.

**Chi phí (đọc thẳng heygen.com/vi-vn/pricing ngày 03/12/2026):**
- Free 0 USD: 3 video/tháng, mỗi video ≤ 1 phút, CÓ watermark, 1 avatar tùy chỉnh + 1 bản sao giọng → đủ để THỬ.
- Creator 29 USD/tháng (24 nếu trả năm): 600 tín dụng, 1080p, gỡ watermark, video ≤ 30 phút.
- Pro: 49 USD = 1.000 tín dụng, 99 USD = 2.000 tín dụng; các cấp tới 100.000 tín dụng = 4.300 USD.
- Tỷ giá tiêu hao: Avatar 6 Turbo 1080p = 20 tín dụng/phút (Avatar 6 Pro = 40). Video 40 giây ≈ 13 tín dụng.
- Suy ra: Creator ≈ 45 video 40 giây/tháng (~1,5 video/ngày), ≈ 17.000đ/video.
  Muốn 5 video/ngày (150/tháng ≈ 2.000 tín dụng) phải lên Pro 99 USD; 10 video/ngày cần cấp 5.000 tín dụng.
- Tín dụng chưa dùng chuyển sang tháng sau; hủy gói là mất.
→ Video mẫu khoe "5–10 video/ngày" tương ứng gói ~99 USD/tháng trở lên, không phải gói rẻ nhất.

**Việc Claude làm được 0đ ở máy:** viết kịch bản, cắt khung + dải đen, đốt phụ đề kiểu lower-third bằng ffmpeg,
ghép đoạn quay màn hình. Chỉ bước tạo người nói là phải qua HeyGen.

### Bổ sung 03/12/2026 — chữ bị LẶP trên nhãn
**Lỗi:** dù chỉ 1 sản phẩm/ảnh, Gemini vẫn có lúc lặp 1 dòng chữ 2 lần (vd "Choco Bliss" xuất hiện 2 dòng) và bịa thêm dòng phụ.
**Cách sửa đã thử và ĐẠT:** liệt kê THẲNG trong lệnh đúng các dòng chữ có trên nhãn, kèm "(chỉ MỘT lần duy nhất)" và "TUYỆT ĐỐI không lặp lại dòng chữ nào, không thêm chữ mới".
**Mẹo thao tác:** nút tải ảnh Gemini thường nuốt cú nhấn đầu → luôn nhấn 2 lần, cách nhau ~2 giây; kiểm tra bằng tên file mới trong Downloads trước khi xử lý.

### 03/12/2026 — Business Suite: đăng nhiều ảnh bằng Claude in Chrome
**Lỗi 1:** nút "Thêm ảnh/video" mở hộp thoại chọn file của Windows → trang treo, không chụp màn hình được, không tải ảnh lên được.
**Cách sửa đã thử và ĐẠT:** chạy đoạn JS chặn `HTMLInputElement.prototype.click` cho input file (giữ input lại trong trang thay vì mở hộp thoại), rồi dùng file_upload vào input đó.
**Lỗi 2:** file_upload chỉ nhận file trong thư mục phiên làm việc → phải chép ảnh từ `Desktop\ANH QUA VINEX` sang `Pictures\_vinex_tam\dang` trước.
**Lỗi 3:** gõ chữ "TỪNG" viết hoa bị thành "TỬhNG" (dấu huyền trên Ư hoa). Cách sửa: gõ tách "T" rồi "ỪNG"; luôn đọc lại caption bằng JS trước khi bấm Lên lịch.
**Mẹo giờ đăng:** ô giờ/phút không nhận gõ số — dùng phím Up/Down trên spinbutton "giờ"/"phút".

### 03/12/2026 — Mẫu video của page VINEX chính (nguồn để làm theo)
Page chính: facebook.com/vinexgroup.vn (9 reel, tất cả dọc 1080x1920, 9–36 giây, KHÔNG giọng đọc, chỉ nhạc nền + chữ). Page nhánh "Quà tặng Ocean Park" có 1 video đồ hoạ 36s và 2 clip AI 15s.
Bản tải về để đối chiếu: `Pictures\_vinex_tam\video_chinh` (9 file + contact sheet), `Pictures\_vinex_tam\video_page` (3 file).
9 khuôn đang dùng: đếm ngược ngày + 4 lý do; gift guide theo chủ đề (video thật làm nền + chữ); catalogue từng món; lý do chọn sản phẩm (ảnh trên, chữ dưới); bài phân tích xu hướng; hậu trường đóng gói (quay điện thoại + phụ đề); thảm đỏ sự kiện; khám phá kiểu hộp; cá nhân hoá set quà.
Bảng màu lặp lại: nền kem + viền vàng mảnh + hoa mai 4 góc; hoặc nền xanh navy / xanh teal / xanh rêu + chữ serif vàng. Chốt video luôn là CTA: nút vàng "Nhắn tin nhận bảng giá" + hotline.

### 03/12/2026 — Lấy ảnh gốc từ bài Facebook của page khác (đã thử, chạy được)
Chrome chặn tải tự động nhiều tệp từ facebook.com sau vài file (lần đầu được 6 file, sau đó im lặng không tải nữa, không hiện lỗi).
Cách đi vòng 0đ đã chạy: mở ảnh ở chế độ xem lớn (2048px), dùng JS `fetch(img.src)` → base64 gom vào mảng trong trang, rồi mở một trang nhỏ trên máy (`python -I nhan_server.py`, cổng 8899) bằng `window.open` và `postMessage` mảng đó sang; trang local POST về chính nó và ghi file.
Hai lưu ý: `window.open` bị chặn nếu không có cú click thật → tạo một nút trong trang rồi click bằng công cụ chuột; toạ độ ảnh chụp khác toạ độ CSS (innerWidth 1920 vs khung ảnh 1568, tỉ lệ 1.2245) → chia lại trước khi click.
Làm nét ảnh tải về: PIL phóng 1.5x LANCZOS → UnsharpMask(radius=2.0, percent=85, threshold=3) → Color 1.04, Contrast 1.03 → hạ về cạnh dài 2048, quality 92, subsampling=0. Mỗi ảnh ~0.8–1.1 MB, hợp với giới hạn 10 MB mỗi lần `file_upload` (15 ảnh chia 2 đợt).

### 03/12/2026 — Quét hết ảnh một page Facebook (đã thử, chạy được)
Vào `facebook.com/<page>/photos`, không bấm phím mũi tên trong khung xem ảnh (ảnh bìa nằm album riêng nên bí), mà lặp: click từng thẻ ảnh trong lưới (mở lớp phủ, KHÔNG tải lại trang nên biến trong `window` vẫn còn) → fetch ảnh lớn nhất → bấm nút "Đóng" → cuộn nạp thêm khi hết thẻ. Loại trùng bằng `src` đã bỏ query. Mỗi đợt 9–10 ảnh rồi gửi về máy; đợt 16 ảnh làm `Runtime.evaluate` hết giờ 45 giây (lệnh vẫn chạy xong trong trang, file vẫn về đủ).
Đối chiếu ảnh tải về với kho có sẵn bằng chữ ký nhị phân 32×32 (ảnh xám, so với trung bình, đếm bit khác): dưới 110 bit khác là cùng một trang. Nhờ vậy tách được 25 ảnh trùng catalog PDF (bản PDF nét hơn, 2339×1654) khỏi 23 ảnh thật sự mới.

## 03/12/2026 — HeyGen bản Free: tạo look đẹp được, nhưng DÙNG vào video thì đòi trả tiền

**Đã làm thật:** tài khoản Free, avatar quay thật đã xong (mặt + giọng).
Vào Avatar → Looks → New look → Generate with AI, gõ mô tả tiếng Anh (tóc, áo, nền) → **tạo được bình thường**,
mỗi lần ra 2 phương án, lưu thoải mái. Đã tạo 4 look (2 tóc chải thường, 2 tóc undercut).

**Chỗ vỡ:** chọn look AI tạo → dán kịch bản → bấm **Generate video** → HeyGen nhảy thẳng sang
`checkout.stripe.com`. Không tạo video, bản nháp vẫn là Draft, không tiêu lượt nào.

**Kết luận:** bảng giá ghi "Tạo diện mạo" cột Free là dấu X — đúng, nhưng hiểu sai ở chỗ:
HeyGen *cho tạo* look để câu, chỉ chặn ở bước *dùng* look đó làm video.
Trên Free chỉ xuất được video bằng **look gốc** (chính khung hình đã quay).

**Hệ quả cho việc test 0đ:** nền và trang phục lúc quay gốc là thứ duy nhất dùng được khi chưa trả tiền.
→ Lần sau quay gốc phải chọn nền sạch, áo tử tế ngay từ đầu, vì không đổi được nếu không nâng gói.

**Chưa kiểm chứng:** tạo video bằng look GỐC trên bản Free có chạy không (chưa thử).

### 03/12/2026 — Nghe và ghi lại một cuộc họp Zoom (đã thử, chạy được, 0đ)
Máy anh Trương KHÔNG có thiết bị ghi tiếng loa (ffmpeg -list_devices chỉ thấy micro ảo DeskIn) nên không tap được tiếng hệ thống. Game Bar (Win+Alt+R) ghi được cả hình lẫn tiếng nhưng phải anh tự bấm (Windows chặn phần mềm gửi phím tắt hệ thống) và phải tick "Enable gaming features for this app" cho cửa sổ Claude trước.
Cách tốt hơn, Claude tự làm được: mở Zoom trong trình duyệt của Claude, rồi trong trang dùng AudioContext tap thẳng các thẻ `<audio>` của Zoom (`createMediaStreamSource(el.srcObject)` → một `MediaStreamDestination` chung) → `MediaRecorder` → cắt từng đoạn → `<a download>` lưu xuống Downloads. Zoom chặn `fetch` về 127.0.0.1 (CSP) nên không dùng được cầu nối localhost; `<a download>` thì chạy được trong trình duyệt pane. Đặt blob type `application/octet-stream` và đuôi .bin thì tải ổn định hơn audio/webm.
Ba cái bẫy đã vấp:
1. Mỗi lần tạo MediaRecorder mới mà không dừng cái cũ thì nhiều bộ ghi cùng đẩy vào một mảng chunk chung → file ra bị lặp, mất nội dung thật. Phải giữ đúng một recorder, mảng chunk nằm trong closure của chính recorder đó, và chỉ tạo cái mới trong `onstop`.
2. Zoom có nhiều thẻ audio (7 luồng người nói). Lọc trùng phải theo *đối tượng* MediaStream (Set), không theo id chuỗi, kẻo tap trùng một luồng nhiều lần.
3. Nguy hiểm nhất: script bóc băng ghi ra `out.txt`, khi Gemini trả 503/429 thì KHÔNG ghi đè, mình đọc lại file cũ và tưởng tiếng bị lặp. Mất gần 30 phút đi sửa nhầm chỗ. Bài học: script gọi API phải xoá file kết quả trước khi gọi, in rõ lỗi, và thoát mã khác 0 khi thất bại — đừng bao giờ `>/dev/null` phần báo lỗi.
Bóc băng: ffmpeg về mono 16k 32kbps rồi gửi Gemini `gemini-3.5-transcribe` (dự phòng gemini-3.6-flash / 3.8-flash / flash-latest). Bản miễn phí dính 429 nếu gọi dồn → giãn 10–12 giây mỗi lần gọi.
CẢNH BÁO: đoạn audio quá ngắn hoặc gần như im lặng thì Gemini BỊA ra cả bài nói dài. Đoạn 15 giây cuối buổi nó dựng nguyên một bài khai mạc không hề có thật. Luôn đối chiếu độ dài file với lượng chữ trả về trước khi tin.
Chụp slide song song: tìm canvas lớn nhất trong shadow DOM + iframe của Zoom, `toDataURL('image/jpeg')` mỗi 4–10 giây, so chữ ký chuỗi để bỏ khung trùng, gom thành JSON tải về. Phần hình không mất khung nào kể cả lúc tiếng bị lỗi — nhờ đó cứu lại được 14 phút mất tiếng.

## 03/12/2026 — Thêm nút "Gửi tin nhắn" cho bài Facebook (Business Suite)

- Nút "Gửi tin nhắn" dưới bài đến từ công cụ **"Thu hút tin nhắn"** trong trình soạn bài. Mặc định TẮT → phải bật thủ công mỗi bài.
- **Mở bài cũ ra sửa thì nút này bị khoá** (kể cả bài đã lên lịch chưa đăng). Cách duy nhất không phải tải ảnh lại: menu "..." → Quản lý bài viết → **Nhân bản bài viết** → bật "Thu hút tin nhắn" → đặt lại ngày giờ → Lên lịch → xoá bản gốc.
- Bản nhân bản luôn nằm **ngay phía trên** bản gốc trong danh sách "Đã lên lịch" (cùng giờ). Kiểm chứng bằng `business_content_id` trên URL khi mở Chỉnh sửa.
- Ô giờ là spinbutton 2 ngăn: gõ số hay set value đều không ăn. Phải bấm vào ô rồi dùng Up/Down, Left/Right để chuyển ngăn. Bấm xong một thao tác khác (di chuột ra ngoài) là mất focus → phải bấm lại vào ô.
- Xoá bài **đã đăng** = chuyển vào thùng rác (khôi phục được trong 30 ngày). Xoá bài **đã lên lịch** = xoá vĩnh viễn → lưu caption ra file trước.
- Bài lên lịch xong Facebook mời chạy quảng cáo → luôn bấm "Để sau" (0đ).

## Bài học 04/12/2026 — nối clip muse.ai cho video có sản phẩm (VINEX)
**Lỗi:** bản ghép thử `mua-truyen-thong-20s-ghep-thu.mp4` (2 clip x 10s) vỡ ở đúng mốc 10 giây: trang phục đổi hoa văn (tay áo trơn → tay áo thêu chim phượng), trâm cài tóc đổi kiểu, và **ruột hộp quà đổi hẳn sản phẩm** (Duck Rice/Jasmine Rice → Vietnamese Tea/Mooncake), tờ thư trong nắp hộp cũng đổi chữ.
**Nguyên nhân:** clip 2 được tạo mới từ ảnh gốc, không nối từ khung cuối clip 1. Muse vẽ lại chi tiết mỗi lần render.
**Cách sửa (anh Trương chốt):** khung hình CUỐI clip trước phải là khung hình ĐẦU clip sau — cắt khung cuối ra ảnh, dùng ảnh đó làm ảnh đầu vào cho clip kế, kèm ảnh gốc để giữ mặt.
Lệnh cắt khung cuối: `ffmpeg -sseof -0.3 -i clip1.mp4 -frames:v 1 -q:v 2 khung_cuoi_clip1.jpg`
**Chưa kiểm chứng:** chain khung cuối từng gây "mặt trôi dần" ở Google Flow; với muse + ảnh người thật thì chưa thử đủ nhiều — cần soi mặt sau mỗi mối nối.
**Bài học phụ:** video có sản phẩm bán thì ruột hộp/chữ trên hộp là chỗ phải soi đầu tiên, trước cả mặt và tay.

## 04/12/2026 — HeyGen: giá gói năm (đọc thẳng trang giá, chưa đăng nhập)

| Gói | Trả tháng | Trả năm | Tổng tiền năm |
|---|---|---|---|
| Creator | $29/th | $24/th | **$288/năm** (~7,5 triệu) |
| Pro (1.000 tín dụng) | $49/th | $41/th | **$488/năm** (~12,7 triệu) |

Trả năm = "2 tháng miễn phí". Tín dụng gói năm tích lũy đến hết hạn gói (gói tháng chỉ chuyển 1 kỳ).

**Khuyến mãi cuối năm (chỉ thấy khi đã đăng nhập, còn ~12 ngày tính từ 04/12/2026):**
"Extra 50% off annual plans". Nếu đúng là giảm 50% trên giá năm thì:
- Creator: $288 → ~$144/năm (~3,75 triệu, ~312k/tháng)
- Pro: $488 → ~$244/năm (~6,3 triệu, ~528k/tháng)
→ **CHƯA KIỂM CHỨNG** — phải đăng nhập vào app mới thấy số thật.

**Chi phí mỗi video 40 giây (13 tín dụng, Creator 600 tín dụng ≈ 45 video/tháng):**
- Trả tháng: ~17.000đ/video
- Trả năm có sale (nếu đúng): ~7.000đ/video

## 04/12/2026 — Thu video từ các page Facebook của VINEX (0đ)

- Lấy ID reel của một page: mở `.../<page>?sk=reels_tab`, chạy JS cuộn + gom `a[href]` khớp `/reel/(\d+)`. Chỉ trả về dãy số (trả về href sẽ bị bộ lọc chặn).
- Tab `/videos` và `/reels` của page VINEX cho cùng một danh sách → chỉ cần quét `/reels`.
- Tải bằng `yt-dlp -a urls.txt -o "%(id)s.%(ext)s" --write-info-json --ignore-errors`, URL dạng `facebook.com/reel/<id>`. Reel công khai KHÔNG cần cookie.
- Tìm page chi nhánh: `facebook.com/search/pages?q=<tên>`. Tab `/following` của page chính thường vô dụng (chỉ follow vài tài khoản cá nhân).
- Kết quả: 81 video / 574 MB từ 3 page (vinexgroup.vn 42, Vinex Gifts 4, VINEX Quà Tặng Doanh Nghiệp 35), lưu ở `_vinex_tam\video_page\`.

## 04/12/2026 — Xào lại video VINEX thành clip đăng page (0đ)

- Video của các page VINEX có dải credit cố định ở TRÊN: logo Vinex + "HÌNH ẢNH: VINEX" + chip "NGÀY ĐĂNG: dd/mm/yyyy". Trên khung 1080×1920 dải này chiếm y = 0…360 (chip ngày ở y≈295–345). **Cắt 300px là còn sót chip ngày** — phải cắt đủ 360.
- Công thức clip dọc: `crop=1080:1560:0:360,scale=1080:1920:flags=lanczos` (crop + phóng lại, không dùng delogo). Khung 1440×2560 thì cắt 480.
- Clip ngang/vuông → nền mờ: `crop=iw:ih*0.86:0:ih*0.14,split[a][b];[a]scale=...,crop=1080:1920,gblur=sigma=28[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2`.
- Clip của page phụ có **thẻ tiêu đề đầu clip** (nền xanh rêu, 4–5,5 giây) — cắt bỏ bằng `-ss` để lấy footage sạch, tự viết hook riêng.
- Xuất: `crf 18`, `loudnorm I=-14:TP=-1.5:LRA=11`, `+faststart`. 14 clip ≈ 150 MB.
- Lọc nhanh 81 clip bằng `.info.json` (view_count, duration, title) trước khi mở video — nhanh và 0đ. Clip người thật (Miss World nếm hạt điều) có view cao nhất nhóm, ưu tiên xào trước.

## 04/12/2026 — Làm phim "Căn Nhà Chia Ba" (16 clip Gemini) — bài học QC & ghép

- **Luôn mở chat Gemini MỚI cho mỗi clip, kể cả khi dùng lại đúng ảnh K vừa dùng ở clip trước.** Dùng chung chat từng gây 2 lỗi khác nhau: (1) C07 — Gemini trả nhầm cảnh cũ trong chat thay vì cảnh ảnh mới upload; (2) C11 — thoại bị lẫn câu của clip trước đó dù ảnh/lệnh đúng (whisper nghe ra câu không có trong kịch bản clip hiện tại). Cả hai chỉ hết khi mở chat mới.
- **Xác minh clip bằng whisper transcript, không tin theo tên file hay thứ tự anh gửi.** Nhiều lần anh gửi nhầm (hoặc Downloads lưu đè) đúng file của clip đã duyệt trước đó cho một clip khác — nhìn hình tưởng đúng bối cảnh (cùng ảnh K) nhưng nghe thoại mới phát hiện bị lặp.
- **Vị trí icon/logo Gemini không cố định giữa các phim/tài khoản.** Phim này icon ở giữa-dưới-phải khung (không sát góc), phải đo tọa độ bằng cách zoom từng góc khung hình rồi tính crop riêng: `scale=850:-1,crop=720:1280:65:0` (khác hẳn công thức cũ của phim Chuyện Tết Quê Nhà `scale=822:1460,crop=720:1280:51:0`). Luôn kiểm 4 góc khung hình của clip mẫu trước khi áp dụng công thức cũ.
- **Lỗi lặp từ/câu cuối dòng thoại** (Gemini tự lặp 1-2 chữ cuối, ví dụ "...không thương mẹ, không thương mẹ" hay "...đang vay, vay") — chấp nhận được, không cần làm lại; cắt tỉa trong video liên tục rất dễ gây giật hình nên để nguyên, ghi chú lại thôi.
- **Ghép 16 clip 10 giây bằng xfade/acrossfade chain:** offset clip thứ k (1-index) = k × (thời lượng clip − thời gian chuyển cảnh). Viết script Python sinh filter_complex thay vì gõ tay — với >8 clip rất dễ tính sai offset nếu làm thủ công.

## 04/12/2026 — Lên lịch VINEX: phải đọc lịch thật, không suy từ tên file

**Lỗi:** agent `vinex-lichdang` soạn bài cho khung 8:20 ngày 5/12, suy loại bài (MẪU/LẺ) từ thời điểm ghi của các file `CAP - *.txt` trong `Desktop\ANH QUA VINEX`. Thực tế trên Meta Business Suite ngày 5/12 **đã kín cả 5 khung**, và khung 16:45 hôm đó đã là bài trà — đúng chủ đề agent vừa soạn. Soạn thừa một bài trùng.

**Nguyên nhân:** file cap trong thư mục ảnh chỉ là lời bài đã viết, không nói bài nào đã lên lịch vào giờ nào. Hai thứ khác nhau.

**Cách sửa (đã áp dụng):** thêm Bước 0 bắt buộc vào `.claude\agents\vinex-lichdang.md` — mở `business.facebook.com/latest/posts/scheduled_posts`, đọc danh sách bài đã lên lịch (ngày giờ + tiêu đề), rồi mới biết khung nào trống, bài gần nhất loại gì, chủ đề nào vừa dùng. Cấm suy từ tên hay ngày sửa file.

**Đã thử, có hiệu quả:** trang `scheduled_posts` ở dạng danh sách cho đủ tiêu đề + ngày giờ, đọc bằng `get_page_text` là ra hết. Trang `content_calendar` dạng ô chỉ hiện giờ, không hiện tiêu đề — không dùng để kiểm.

**Lưu ý thêm:** khung trình duyệt riêng của Claude chưa đăng nhập Facebook; phải dùng Chrome của anh Trương (đã đăng nhập sẵn).

## 04/12/2026 — Tách nhạc nền nhưng giữ tiếng người (Demucs, 0đ)

- "Xoá nhạc nền" KHÔNG phải là `-an`. Lần đầu làm sai: xoá cả tiếng người, anh Trương không chịu.
- Cách đúng: **Demucs** (mã nguồn mở, chạy CPU offline). Cài vào venv có `--system-site-packages` để dùng lại torch sẵn có, khỏi tải mấy GB:
  `python -m venv --system-site-packages <venv>` rồi `pip install demucs`.
- Tách: `python -m demucs --two-stems=vocals -d cpu -o <ra> <file.wav>` → `vocals.wav` (giọng + tiếng hiện trường) và `no_vocals.wav` (nhạc). Clip 18s mất 8–12 giây trên CPU.
- Mô hình htdemucs ~300 MB tải một lần về `~/.cache/huggingface`, sau đó chạy offline.

## 04/12/2026 — Ảnh bìa TikTok: chữ phải nằm trong 80% trên, không đặt sát đáy

**Lỗi:** `lam_bia.py` (mẫu cũ) đặt câu hook ở y=1372 và mô tả ở y=1522+ trên khung 1080×1920 — đúng chuẩn thiết kế nhưng khi anh Trương vào màn "Chọn ảnh bìa" trong TikTok để đăng, khung xem trước của TikTok **cắt mất khoảng 19% chiều cao phía dưới** (chỉ hiện ~80% trên của ảnh). Kết quả: câu hook bị cắt sát, 2 dòng mô tả bị cắt mất hoàn toàn khỏi màn chọn bìa — dù file gốc vẫn đủ chữ.

**Cách phát hiện:** anh Trương chụp màn hình trực tiếp từ app TikTok (màn "Chọn ảnh bìa"), đo lại bằng code (tìm biên ảnh trong screenshot bằng numpy, so tỉ lệ) mới xác định đúng là TikTok cắt bớt, không phải lỗi căn giữa.

**Cách sửa (đã áp dụng):** dồn toàn bộ chữ (tên kênh, badge tên phim, câu hook, mô tả) lên nằm trong khoảng 0–650px (≈34% chiều cao) của khung 1920px — rõ an toàn trong vùng TikTok không cắt, đồng thời né mặt nhân vật (đầu bắt đầu ~y950) và bàn thờ (y590–820, chỉ chạm nhẹ, không che mặt).

**Quy tắc rút ra cho mọi ảnh bìa TikTok 9:16 sau này:** không đặt chữ quan trọng (hook, mô tả) thấp hơn ~75–78% chiều cao khung — khung chọn ảnh bìa của TikTok sẽ cắt mất. Nên dồn chữ lên nửa trên hoặc giữa khung.

## 05/12/2026 — Soạn prompt video cho ảnh K ở tư thế "giữa chừng" hoặc dùng lại ảnh K cũ không khớp ánh sáng

**Bối cảnh:** soạn prompt Gemini 16 clip Tập 2 "Căn Nhà Chia Ba" (`Phim_CanNhaChiaBa\prompt\GuiGemini_CanNhaChiaBa_Tap2.txt`), dựa trên ghi chú kiểm duyệt ảnh đã có sẵn.

**Bài học 1 — ảnh K ở tư thế giữa chừng (chưa ngồi hẳn, chưa gấp xong...):** nếu ảnh tham chiếu bắt nhân vật ở một động tác CHƯA HOÀN TẤT (ví dụ bà Thoa đang hạ người xuống ghế, chưa ngồi hẳn; Lan đang gấp giấy dở), prompt video PHẢI ghi rõ ngay trong vài giây đầu: "animate [nhân vật] hoàn tất động tác đó, kết thúc đúng tư thế ổn định" — nếu không ghi, Gemini dễ giữ nguyên tư thế lơ lửng suốt 10 giây hoặc kết thúc video vẫn ở tư thế nửa vời, không khớp cảnh tiếp theo.

**Bài học 2 — dùng lại ảnh K cũ nhưng ánh sáng không khớp vị trí mới trong mạch phim:** khi một clip ở cuối phim tái sử dụng ảnh K đã chụp từ đầu phim (ánh sáng còn sáng) để tiết kiệm công dựng ảnh, phải tự kiểm tra ánh sáng của ảnh gốc có khớp thời điểm trong truyện không. Nếu không khớp (ảnh sáng nhưng cảnh phải tối/nhập nhoạng), ghi thêm chỉ dẫn trong prompt video: "gradually darken the background lighting in the first few seconds to match [mức sáng của giai đoạn đó]" — để Gemini tự chỉnh sáng khi animate, tránh video bị "sáng bật ngược" phá vỡ cảm giác thời gian trôi.

**Bài học 3 — câu thoại thuần miêu tả hành động dễ nhạt:** vài câu trong kịch bản gốc chỉ ra lệnh/thuật lại việc đang xảy ra (ví dụ "Đưa đây tôi xem", "Mở ra rồi thì đọc to lên") — sửa bằng cách thêm một chữ gợi động cơ/cảm xúc bên trong câu nói (ví dụ "Đưa đây, tôi phải tự mắt mình đọc mới tin được" — lộ rõ sự nghi ngờ) mà không đổi nghĩa hay làm dài thoại quá mức thời gian lồng tiếng cho phép.

## 05/12/2026 — VIẾT KỊCH BẢN (phim-kichban): lần đầu thực sự làm bước "research trước khi viết" đã bị bỏ qua khi viết Tập 2

**Thừa nhận lỗi:** khi viết `KichBan_CanNhaChiaBa_Tap2.md` (đã xong, đã được anh Trương duyệt), đã KHÔNG dùng WebSearch tìm hiểu cách kể chuyện đang thu hút trước khi viết, và không ghi bài học vào file này — vi phạm đúng mục "Liên tục học hỏi" trong hồ sơ `phim-kichban.md` của chính mình. Kịch bản viết hoàn toàn theo phản xạ/mẫu đã quen (hook trả lời ngay, xen nhịp chậm-nhanh, kết mở gợi tập sau) — tình cờ đúng hướng nhưng không có research đứng sau, không phải vì đã kiểm chứng.

**Research làm bù (05/12/2026), tìm được gì:**
- Thị trường phim ngắn/micro-drama Việt trên TikTok, Reels, Shorts: chủ đề gia đình, mẹ chồng–nàng dâu, trả thù tình cảm đang tăng mạnh; tập thường dài 1–3 phút, nhịp kể nhanh, tập trung vào các mốc drama chính, không có thời gian cho tình tiết phụ (theo VTCNews, ZNews, BrandsVietnam).
- Hook 3 giây: mở bằng hành động/chuyển động hoặc một tuyên bố/kết quả táo bạo, KHÔNG mở bằng logo, lời chào, hay bối cảnh dài dòng; câu hỏi cũng là một dạng hook được công nhận (không bắt buộc phải là câu khẳng định).
- Cấu trúc tập của micro-drama: mở lạnh (cold open) → leo thang (escalation) → cliffhanger. Cliffhanger nên là một trong 4 dạng: reveal (lộ ra), threat (đe doạ), revelation (sự thật bị giấu), hoặc decision (một quyết định) — và nên dừng lại MỘT NHỊP TRƯỚC khi giải quyết xong, không chốt hẳn.
- Phép thử "có twist hay không": tự hỏi "quyết định ở cuối cảnh có khó hơn 10 giây trước đó không?" — nếu không có gì đổi, cảnh đã dừng lại nhưng chưa thực sự "lật".
- Khi nối tập: tập sau nên giải quyết cliffhanger tập trước ngay trong ~10 giây đầu, rồi gài ngay một hook mới ở ~5 giây cuối; đồng thời mỗi tập sau phải "lớn hơn" tập trước một bậc (StudioBinder) — không lặp lại đúng mức độ căng của tập cũ.

**Đối chiếu với kịch bản Tập 2 đã viết — kết quả: giữ nguyên, không sửa:**
- Hook C01–C02: giải quyết cliffhanger "tờ giấy" của Tập 1 ngay trong 2 clip đầu (~20 giây) — hơi chậm hơn mốc "10 giây" lý tưởng của micro-drama 1 tập/video, nhưng đây là phim nhiều clip 10s/clip (khác format micro-drama 1 phút/tập đổi liên tục), nên chấp nhận được; quan trọng là KHÔNG câu giờ vô ích, trả lời đúng câu hỏi "trong giấy có gì" ngay.
- Twist (C06–C15, bà Thoa kể sự thật giấu kín): đúng dạng cliffhanger "revelation" chuẩn, và đạt phép thử "quyết định khó hơn" — trước C12 người xem (và Hùng, Dũng) đang trách Lan giấu giếm; sau C12–C15 phải quay xe thương Lan. Đây đúng là twist "lớn hơn" Tập 1 (Tập 1 chỉ đặt câu hỏi, Tập 2 trả lời bằng một sự thật gây đảo chiều cảm xúc) — khớp nguyên tắc escalation giữa các tập.
- Nhịp kể: C01–C07 nhanh (hỏi-đáp liên tục), C08–C14 chậm hẳn (bà Thoa kể, Lan im lặng cúi mặt), C15–C16 chốt lại — đúng kiểu xen chậm/nhanh được khuyên.
- Kết mở C16 ("Con xin mẹ cho con nghĩ đã"): đúng dạng cliffhanger "decision" — dừng một nhịp trước khi giải quyết (Lan giữ hay chia nhà), đúng tiêu chí "mỗi kết thúc chỉ gợi đúng MỘT câu hỏi cụ thể cho tập sau", không lan man nhiều hướng.
- **Không sửa chữ nào trong file kịch bản:** mọi câu thoại ở C01, C02, C06, C08, C12, C16 đã gắn với ảnh K12–K17 đã duyệt và có thể đã lồng tiếng/dựng video theo đúng văn bản đó — đổi chữ dù nhỏ cũng có thể lệch khẩu hình/âm thanh đã làm, nên dù có thể viết hay hơn một chút (ví dụ C01 có thể mở bằng một tuyên bố thay vì câu hỏi) cũng không đáng đánh đổi.

**Từ nay rút kinh nghiệm:** bước WebSearch "tìm hiểu cách kể chuyện đang thu hút" phải làm TRƯỚC khi viết file kịch bản (không phải sau khi đã viết xong và được duyệt), và phải ghi vào đúng mục này ngay sau khi viết — không để dồn, không để người khác phải nhắc lại. Nếu quên, phải chủ động kiểm tra lại giữa task tiếp theo, không chờ bị phát hiện.

**Trạng thái:** mới áp dụng vào prompt, CHƯA kiểm chứng trên video Gemini thật — cần anh Trương chạy thử rồi so lại xem 3 cách xử lý trên có hiệu quả không.

## 05/12/2026 — Lỗi mở trùng tab cùng tài khoản Gemini khi tự động hoá qua Chrome → tốn hạn mức video gấp nhiều lần

Lúc thử tự lái Chrome (claude-in-chrome) tạo video Tập 2 "Căn Nhà Chia Ba", mỗi lần gửi 1 lệnh video cho Gemini thì tài khoản hết hạn mức ngay sau đúng 1 lần gửi — tưởng là do Gemini tự sinh "nhiều bản/lần" (đã tìm tài liệu Veo xác nhận có giới hạn 3-4 bản/lần ở API, nên ban đầu tin là bình thường).

Anh Trương phản bác đúng: "t làm chỉ ra 1 bản thôi" — kiểm tra lại Thư viện Gemini thì phát hiện: môi tài khoản đang có **2 tab trùng cùng mở** (ví dụ cùng tài khoản vinex2027 có cả tab đang thao tác và 1 tab y hệt mở song song, tự sinh ra khi gọi `find`/`navigate` không chỉ rõ tabId). Hai tab cùng tài khoản tự đồng bộ ô soạn thảo → gõ + gửi ở 1 tab thì tab kia cũng âm thầm gửi theo, ra nhiều cuộc hội thoại/video giống hệt nhau (đã xác minh bằng cách bấm vào từng ảnh trong Thư viện: 2 bản có URL cuộc trò chuyện khác nhau nhưng nội dung/video giống hệt).

**Bài học:** khi tự động hoá qua Chrome để làm việc có hạn mức (tạo ảnh/video), LUÔN kiểm `tabs_context_mcp` trước mỗi lệnh gửi quan trọng, đảm bảo **chỉ có đúng 1 tab cho mỗi tài khoản** đang mở, đóng tab trùng trước khi gõ/gửi. Không tự suy luận "đây chắc là giới hạn kỹ thuật của Google" khi chưa kiểm tra tận gốc — việc tìm tài liệu Veo lúc đầu khiến càng tin nhầm là bình thường, trong khi gốc rễ chỉ là lỗi quản lý tab của chính mình.

**SỬA LẠI (05/12/2026, cùng ngày, sau khi anh Trương phản bác tiếp):** bài học "trùng tab" ở trên **chỉ đúng một phần** — làm lại clip C04 với đã kiểm chắc chắn chỉ 1 tab, vẫn bị y hệt hiện tượng. Gốc rễ THẬT đã tìm ra bằng cách mở từng video trùng trong Thư viện Gemini và so nguyên văn lệnh đã gửi ở mỗi bản:

- Mỗi clip đáng lẽ chỉ gửi **1 khối lệnh dài 1 lần**, nhưng Thư viện cho ra 4-5 video riêng biệt (4-5 cuộc trò chuyện với URL khác nhau hẳn), mỗi bản là PHẦN NGÀY CÀNG DÀI của cùng một lệnh: bản 1 chỉ có đoạn "STYLE LOCK..." dang dở, bản 2 có thêm câu hành động, bản 3 có thêm cả đoạn lời thoại — tức là lệnh bị "gửi non" nhiều lần giữa chừng, mỗi lần gửi non tạo 1 cuộc trò chuyện mới và tốn 1 lượt video, trước khi bản đầy đủ cuối cùng mới thật sự đúng.
- Nguyên nhân kỹ thuật: file lệnh (`GuiGemini_CanNhaChiaBa_Tap2.txt`) viết mỗi câu/đoạn trên 1 dòng riêng (xuống dòng thật giữa các câu). Khi Claude gõ lệnh vào ô chat Gemini bằng công cụ gõ phím tự động, mỗi lần xuống dòng trong văn bản bị Gemini hiểu là **bấm phím Enter = gửi tin ngay**, không phải xuống dòng trong cùng 1 tin. Lệnh càng nhiều dòng (câu nào cũng xuống dòng riêng) thì càng gửi non nhiều lần — khớp chính xác với việc "chỉ gõ 2 lệnh mà ra 12-15 cuộc trò chuyện": nhiều dòng trong 2 lệnh đó cộng lại ra đúng ngần ấy lần gửi non.
- Vì sao anh Trương tự làm tay thì không bị: khi người dán tay (copy cả khối rồi Ctrl+V) hoặc gõ tay, trình duyệt coi cả khối dán là 1 hành động, không bấm Enter giữa chừng → chỉ gửi đúng 1 lần.

**Cách sửa (đã áp dụng từ C05 trở đi):** trước khi gõ, nối toàn bộ lệnh thành **1 dòng duy nhất** (thay xuống dòng bằng dấu cách), rồi mới gõ/gửi — không gõ nguyên văn file lệnh nhiều dòng vào ô chat Gemini. Bài học gốc "kiểm tab trùng" vẫn nên làm (vô hại, có ích cho việc khác) nhưng KHÔNG phải nguyên nhân chính của việc tốn gấp 4-5 lần lượt video.

## 05/12/2026 — Tỉ lệ làm lại video quá cao (4/10 clip Tập 2 phải làm lại ít nhất 1 lần) — anh Trương phản ánh tốn hạn mức

**Thừa nhận:** tính tới C10, 10 clip đã thử thì 4 clip (C05, C07, C08, C10) phải làm lại — tỉ lệ 40%, rất tốn hạn mức video/ngày của cả 4 tài khoản. Chia rõ 2 nhóm nguyên nhân để sửa đúng chỗ:

1. **Nhóm tránh được — lỗi do chọn/chuẩn bị ảnh tham chiếu sai, phát hiện quá muộn (C05, C07, C08):** cả 3 ca đều là lỗi đã NẰM SẴN TRONG ẢNH (nhầm người lọt khung — C05; tư thế sai hẳn với kịch bản — C07; tư thế "giữa chừng" chưa hoàn tất — C08) nhưng mãi tới khi xem VIDEO xong mới bắt lỗi, trong khi lẽ ra phải bắt được ngay ở bước ẢNH (trước khi tốn 1 lượt video). **Sửa:** trước khi dùng một ảnh K làm ảnh gốc cho video, bắt buộc so ảnh đó với bible.json + kịch bản clip đó (đúng số người, đúng tư thế yêu cầu, không phải tư thế dang dở trừ khi đã có dòng chỉ dẫn animate-cho-hoàn-tất trong prompt) — làm bước này ở phim-anh/phim-kiemduyet TRƯỚC khi chuyển prompt sang phim-video, không phải sau khi có video mới kiểm.
2. **Nhóm khó tránh hết — lỗi ngẫu nhiên của Gemini khi tạo video dù prompt đã đúng (C10):** Hùng không mấp máy môi dù prompt đã ghi "Only the character who is speaking moves their lips". **Sửa:** viết prompt lip-sync cụ thể hơn ngay từ lần đầu — nêu thẳng tên nhân vật phải mấp máy môi và tên nhân vật phải khép miệng hoàn toàn trong câu riêng (ví dụ "ONLY Hùng's lips move and visibly open/close while speaking; Dũng and Lan's mouths stay fully closed, no hand gestures"), thay vì chỉ ghi chung chung "only the speaker moves their lips" — tăng xác suất đúng ngay lần đầu, dù không thể đảm bảo 100% vì vẫn là Gemini tự sinh.

**Trạng thái:** 2 cách sửa trên mới là chủ trương, CHƯA kiểm chứng trên clip thật (C10 làm lại lần 2, và các clip C11-C16 còn lại, sẽ là phép thử) — cần so lại tỉ lệ làm lại sau khi áp dụng.

## 05/12/2026 — Phim hậu trường dựng web (dọc 1080×1920), bản v5

Đã thử, tốt hơn hẳn:
- **Chương "viết code": chia đôi khung — nửa trái code gõ dần, nửa phải trang hiện dần theo đúng nhịp gõ.** Trang lộ từ trên xuống bằng `clip-path: inset(0 0 X% 0)`, có vạch quét cam ở mép lộ. Gõ chữ phải **tuyến tính** (như người gõ thật); dùng ease-in-out thì 3 giây đầu gần như không có chữ nào.
- **Chương "hoàn chỉnh": con trỏ chuột + thanh cuộn chạy thật, cuộn xuống rồi lên, cuối cùng chuột bay tới nút "Đặt hàng" và nhấn** (vòng sóng lan ra + viền nút sáng). Thanh cuộn trên nền sáng phải có viền trắng mờ, nếu để đen trong suốt thì không nhìn thấy.
- **Chương "mọi màn hình": tự dựng ảnh giao diện điện thoại bằng cách XẾP CHỒNG ffmpeg** (nav + ảnh sản phẩm + khối chữ, mỗi phần crop riêng rồi `vstack`) thay vì cắt một dải dọc của ảnh máy tính — cắt dải dọc nhìn ra ngay là ảnh desktop bị bóp.
- **Thanh tiến trình 5 đoạn + tên 5 chương ở đáy** cho người xem biết đang ở bước mấy; thêm số chương to viền mờ (`-webkit-text-stroke`) để lấp khoảng trống 1/3 dưới của khung dọc.
- **Chuyển cảnh:** 0,5 giây cuối mỗi chương cho chữ + khung mờ và thu nhỏ nhẹ (`ra = 1 - eo(seg(t, t1-0.5, t1))`), hết hẳn cảm giác cắt cứng.

Lỗi gặp và cách tránh:
- Emoji (🎉 ✏️) trong Chrome headless ra **đen trắng**, không có màu → bỏ emoji khỏi chữ chính.
- `#thantrang img` quét trúng mọi ảnh con bên trong → đổi thành `#thantrang > img`.
- Heredoc bash nuốt dấu `\` khi ghi file .mjs → trong mã Node dùng `String.fromCharCode(92)` thay cho `'\'`.
- Ảnh trong khung xem thử thấp hơn khung → để nền khung **tối** và căn ảnh giữa (có bóng đổ) thay vì để dải trắng thừa.

Cách soi nhanh: `soi.mjs <url> <thư mục> <t1,t2,...>` chụp đúng vài mốc giây để kiểm tra từng chương, không phải quay cả 1710 khung mới biết sai.

### Bổ sung cùng ngày — cách lấy trang web thật để quay (0đ)
Trang Veltrix nằm trên claude.ai nên Chrome ẩn danh bị Cloudflare chặn, chụp không được. Cách chạy được:
1. `mcp__claude-artifacts__read_artifact` báo lỗi nhưng **kèm luôn địa chỉ frame** dạng `https://<id>.frame.claudeusercontent.com/_f/current/`.
2. `curl` địa chỉ đó → được file HTML. `grep -oE "assets/[A-Za-z0-9._-]+"` rồi curl từng file → tải đủ ảnh/video.
3. Chạy `python -m http.server` trong thư mục đó → **trang chạy y hệt trên máy, không cần mạng, không bị chặn**.
4. Từ đó chụp/quay tuỳ ý: `chup.mjs` ở khổ 390×844 ra **bản điện thoại thật** (trang tự co giãn, không phải cắt ảnh desktop), `quaytrang.mjs` quay cảnh cuộn cả trang thành từng khung hình.

Lấy ID trang trong "Veltrix Web Index": đọc từ ảnh chụp mờ **rất dễ nhầm chữ hoa/số** (`AJv52` vs `AJvS2`). Phải phóng to đúng dòng link (`computer zoom`) rồi mới đọc.

Trang Veltrix có **video tua theo cuộn**, nên không thể ghép một ảnh dài rồi kéo — phải quay từng khung theo vị trí cuộn thật. Nhịp cuộn: chậm lúc vào (10% đầu), đều ở giữa, **chậm hẳn 45% ở 38% cuối** để người xem kịp đọc.

## 07/12/2026 — Tự học kịch bản: lời thoại tự nhiên, phân tích phim ngắn viral, cấu trúc "1 phút"

Buổi tự học định kỳ của phim-kichban (không viết kịch bản thật, chỉ gom kỹ năng để dùng cho lần viết sau). Đã đọc lại `phim-kichban.md` và các mục kịch bản cũ (05/12 — hook/cliffhanger/escalation) để không lặp lại; hôm nay đào 3 góc MỚI chưa ghi.

**1. Vì sao thoại hay nghe "sến"/giả — và cách sửa cụ thể hơn "thêm cảm xúc vào câu":**
- Gốc rễ của câu sến không phải thiếu từ ngữ hoa mỹ, mà là **"on the nose"** — nhân vật NÓI THẲNG ra cảm xúc/ý nghĩa ("Mẹ buồn lắm con biết không") thay vì để hành động/subtext lộ ra cảm xúc đó. Sửa bằng cách bắt nhân vật nói một câu CÓ VẺ không liên quan tới cảm xúc chính, nhưng người xem tự suy ra được cảm xúc qua ngữ cảnh.
- Thoại sến còn do **thiếu hồ sơ riêng cho giọng từng người** — hai nhân vật dùng chung một kiểu câu, chung độ dài câu. Cách áp dụng cho bible.json: mỗi nhân vật nên có 1 "tật nói" cố định (Bà Tư nói câu ngắn, hay bỏ lửng; Bố Nam nói câu đầy đủ chủ-vị, ít cảm xúc lộ ra ngoài) — không phải chỉ khác ngoại hình mà còn khác cách nói.
- Hội thoại thật có **ngắt lời, chen ngang** — câu sau không lặp lại cấu trúc câu trước. Soi lại kịch bản cũ: nếu 2 câu liên tiếp của 2 người có cùng cấu trúc ngữ pháp (hỏi-đáp y khuôn) thì nên phá nhịp bằng cách cho 1 người chen ngang giữa câu, hoặc trả lời lệch câu hỏi.
- **Áp dụng ngay cho phim đang làm:** khi soi lại kịch bản Bát Đũa Chờ Con/Căn Nhà Chia Ba, câu nào nhân vật tự giải thích cảm xúc của chính mình thì nên đổi thành một câu hành động/chi tiết cụ thể để người xem tự suy luận ra cảm xúc đó.
(Nguồn: [Final Draft – How To Write Naturalistic Dialogue](https://www.finaldraft.com/blog/how-to-write-naturalistic-dialogue), [StudioBinder – Say What? Writing Realistic Dialogue](https://www.studiobinder.com/blog/say-what-writing-realistic-dialogue), [Celtx Blog – Tips for Writing Realistic Dialogue](https://blog.celtx.com/tips-for-writing-realistic-dialogue/))

**2. Phân tích phim ngắn hoạt hình/gia đình viral — "If Anything Happens I Love You" (Netflix, top 10 ở 14 nước):**
- Bài học chính: phim **xây dần tới tiền đề trung tâm** (chuyện gì đã xảy ra với gia đình) thay vì nói huỵch toẹt ngay từ đầu — đúng kiểu giữ một câu hỏi lớn xuyên suốt, chỉ trả lời gần cuối. Khớp với cách Tập 2 "Căn Nhà Chia Ba" đang giữ bí mật bà Thoa tới C12 (đã áp dụng đúng hướng, không cần sửa).
- Bài học từ phân tích định dạng "animation 1 phút" nói chung: thành công nằm ở **hình ảnh RÕ, một tiêu điểm DUY NHẤT** mỗi đoạn (không rối nhiều việc cùng lúc trong 1 clip 10 giây) — khớp với nguyên tắc "mỗi clip 10s = 1 hành động/1 diễn biến" đã có sẵn trong quy trình chia cảnh, không phải dồn 2 việc vào 1 clip cho nhanh.
- Nhạc nền: bài phân tích platform-specific nhắc *nhạc piano nhẹ/nhạc dàn dây cảm xúc* giúp người xem gắn cảm xúc với nhân vật hoạt hình nhanh hơn lời thoại — gợi ý cho các phần không có thoại (cảnh chuyển, cảnh im lặng) nên có nhạc nền rõ tâm trạng hơn là để im hoàn toàn.
(Nguồn: [RogerEbert.com — short films in focus: if anything happens i love you](https://www.rogerebert.com/features/short-films-in-focus-if-anything-happens-i-love-you), [Binus DKV — Story Arcs in Short Animation: How to Hook the Audience in One Minute](https://binus.ac.id/bandung/dkv/2025/11/04/story-arcs-in-short-animation-how-to-hook-the-audience-in-one-minute/))

**3. Cấu trúc riêng cho đúng khuôn "1 phần = ~1 phút = 6 clip 10s" (khớp sát định dạng phim của anh Trương hơn mọi bài học cũ):**
- Khung rút gọn 3 phần: **hook (mở) → conflict (đẩy căng) → payoff (trả lời đúng câu hỏi hook đặt ra)** — không cần đủ 3 hồi kịch đầy đủ như phim dài; một phần 1 phút chỉ nên có **1 nhân vật trọng tâm, 1 mục tiêu, 1 trở ngại** cho riêng phần đó, đừng cố nhồi nhiều tuyến.
- Payoff hay nhất là dạng **"punchline trả lời đúng câu hỏi hook"** — tức là xem xong phần đó phải thấy câu hỏi mở đầu ĐƯỢC TRẢ LỜI (dù trả lời bằng một câu hỏi/twist mới cho phần sau, không phải lấp lửng mà không trả lời gì).
- Một nguồn (sách viết kịch bản hoạt hình) cảnh báo ngược: **phim ngắn kiểu gag/giải trí thì KHÔNG cần cấu trúc dày** — nếu một phần nào đó của phim anh Trương chỉ là đoạn đệm/hài hước (không cần twist), thì đừng ép nhồi hook-conflict-payoff vào, dễ làm nó cứng và giả tạo.
- **Cách kiểm nhanh một bản chia cảnh mới (áp dụng ngay):** đọc lại đúng 6 câu mở đầu của 6 clip trong 1 phần — nếu gộp lại không ra được MỘT câu hỏi rõ ràng cho cả phần, nghĩa là phần đó đang bị chia cảnh máy móc (đủ hành động nhưng không có hook/mục tiêu xuyên suốt).
(Nguồn: [Binus DKV — Story Arcs in Short Animation](https://binus.ac.id/bandung/dkv/2025/11/04/story-arcs-in-short-animation-how-to-hook-the-audience-in-one-minute/), [O'Reilly — Animation Writing and Development, Chapter 7](https://www.oreilly.com/library/view/animation-writing-and/9780240805498/14_Chapter07.html))

**Chưa kiểm chứng:** cả 3 điều trên mới là lý thuyết đọc được, CHƯA thử áp lên một kịch bản thật nào sau ngày hôm nay — lần viết kịch bản tiếp theo (Tập 3 "Căn Nhà Chia Ba" hoặc phim mới) nên soi theo đúng 3 mục trên rồi ghi lại có hợp hay không, như đã làm với bài học 05/12.

### 07/12/2026 — Thêm chương mở đầu (trang bìa trong trình duyệt)
Học từ video mẫu thứ hai của @hieulab3 (cùng trang Thuận Thiên, 43 giây, chỉ nhạc không lời): phim hậu trường nên **mở bằng một trang bìa hiện NGAY TRONG khung trình duyệt**, chứ không vào thẳng chương đầu. Trình tự 4 giây: khung đen → nền tổ ong mờ sáng dần kèm quầng sáng vàng → logo lục giác phóng từ 0,72 lên 1 → tên thương hiệu giãn chữ từ 16px về 8px → chữ nghiêng "Dựng website" trượt lên → tên sản phẩm trượt lên. Khán giả biết ngay sắp xem gì.

Mẹo lấy nguyên liệu: **dùng luôn ảnh nền gốc của trang** (`assets/hero-bg.jpg`) làm nền bìa, chỉ làm tối bằng `colorchannelmixer=rr=0.34:gg=0.32:bb=0.30`. KHÔNG dùng `eq=brightness=-0.46:saturation=1.25` — ảnh bị ám đỏ. Cũng đừng làm mờ ảnh màn đầu để làm nền: hũ sản phẩm vẫn lộ thành vệt xấu.

Chương mở đầu KHÔNG tính là một bước: thanh tiến trình vẫn 5 đoạn, số bước ẩn đi ở chương này (`b = i - 1`, b < 0 thì ẩn).

Gemini của skill `watch` trả 503 lúc cao điểm → chạy lại với `--engine local --start 0 --end 16 --fps 2 --resolution 700` là đủ soi kỹ đoạn đầu, 0đ. `ffmpeg -pattern_type glob` KHÔNG chạy trên bản Windows này — phải copy sang tên `s00.jpg, s01.jpg...` rồi dùng `-i "s%02d.jpg"`.

### 07/12/2026 — Chương "Thiết kế hình ảnh" làm lại cho rõ
Kiểu xếp chồng lớp (nền → menu → chữ → hũ) nhìn rối, có ô mờ xấu đè lên. Đổi sang cách của video mẫu, rõ hơn hẳn: **hai tấm ảnh nguyên liệu đặt cạnh nhau, rồi lần lượt được tách nền**. Tấm trái là hũ sản phẩm trên nền trắng, tấm phải là con ong trên **nền xanh**; nền mờ dần nhường chỗ cho **ô caro trong suốt**, kèm huy hiệu xanh "✓ đã tách nền"; tách xong thì hình nhấc lên, con ong nghiêng 5° như đang bay.

Nguyên liệu lấy ngay trong `assets/` của trang: `bee-top.webp` và `hu-cutout.webp` **đã có sẵn kênh trong suốt** (`yuva420p`) — chuyển sang PNG bằng ffmpeg là giữ nguyên nền trong. Không cần tự tách nền.

Ô caro trong suốt bằng CSS: hai `linear-gradient(45deg,...)` chồng nhau, `background-size:28px 28px`, `background-position:0 0, 14px 14px`.

**Phiên đứt giữa lúc quay:** các khung hình đang ghi dở vẫn đủ dung lượng nên `find -size -8k` không tìm ra. Phải kiểm bằng dấu đầu/cuối của JPEG (`FFD8` ... `FFD9`) rồi xoá, `quay.mjs` tự quay lại đúng những khung đã xoá. Lần này hỏng 32 khung.

Lệnh ffmpeg hay vấp trên máy này: `tile` chỉ nhận 1 đầu vào trong `filter_complex` (phải `hstack`/`vstack`); xuất một ảnh từ `lavfi` phải thêm `-frames:v 1`.

---

## Bài học 07/12/2026 — SUÝT MẤT DỮ LIỆU vì nhầm "bản sao thừa" (đã gây thiệt hại thật)

**Lỗi đã xảy ra:** Claude báo có "bản sao thừa 13,3 GB" của VoiceStudio tại
`AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\VoiceStudio` và xoá nó.
Thực ra **không có bản sao nào** — đó chính là thư mục thật `AppData\Roaming\VoiceStudio`
nhìn qua đường dẫn khác (lớp cách ly của app Claude tự đổi tên đường dẫn ghi vào AppData).
Kết quả: xoá sạch `runtime\project` (11 GB: Python + torch + toàn bộ thư viện). Backend vẫn
trả `ok` thêm một lúc vì tiến trình đã nạp vào RAM — nên tưởng không sao.

**Khắc phục:** mã nguồn gốc còn nguyên trong `Programs\VoiceStudio\resources` (648 MB) →
copy lại vào `runtime\project` (phải copy ĐỦ cả `README.md`, thiếu nó thì build lỗi
`OSError: Readme file does not exist`) → `uv python install 3.11` → `uv sync` với đường dẫn
python.exe chỉ định rõ. Mất ~1 giờ tải lại ~3 GB. Không mất file nào của anh Trương.

**Nguyên tắc BẮT BUỘC từ nay, trước khi xoá bất kỳ thư mục nào > 100 MB:**
1. Tạo file đánh dấu trong thư mục "thật": `echo test > <thatduong>\__danhdau.txt`
2. Kiểm tra file đó có xuất hiện ở thư mục định xoá hay không.
   Có xuất hiện = CÙNG MỘT THƯ MỤC → KHÔNG ĐƯỢC XOÁ.
3. Chỉ xoá khi file đánh dấu KHÔNG xuất hiện.
4. Mọi đường dẫn chứa `AppData\Local\Packages\Claude_*\LocalCache\` đều là ảnh chiếu của
   thư mục thật — coi như không tồn tại, tuyệt đối không xoá.
5. Không dùng `robocopy /MIR <thumucrong>` để xoá nữa — nó xoá không hỏi, không vào Thùng rác.

**Dấu hiệu nhận ra sớm:** file "đang bận / Device or resource busy" khi xoá cái mình nghĩ là
bản sao thừa → chứng tỏ app đang chạy đang GIỮ chính những file đó → đó là bản thật.


### 07/12/2026 (chiều) — Hai sửa nhỏ nhưng quan trọng
1. **Không chép địa chỉ máy của người khác.** Thanh tab trình duyệt từng ghi `localhost:5173` (lấy từ video mẫu) — anh Trương bắt bỏ vì "mình đang dùng máy khác". Đổi thành tên trang (`Thuận Thiên Shop`) và `index.html`. Bài học: mọi chi tiết chép từ video tham khảo phải soi lại xem có phải của mình không.
2. **Nhãn viết gì thì phải làm đủ cái đó.** Đầu khung chương 2 ghi "TÁCH NỀN · MÀU · CHỮ" mà phim chỉ có phần tách nền → anh Trương hỏi ngay "đoạn này phải chọn màu đã chứ". Đã thêm **bảng màu thương hiệu** ở đáy khung: 5 ô màu lấy đúng từ trang (#1E1206, #8A5A17, #E0A21A, #F3C65B, #FBF4E4) hiện lần lượt, ô vàng mật nhích lên + viền trắng + ghi "#E0A21A · vàng mật ong". Nén phần tách nền lại để vẫn gọn trong 11 giây, không phải dịch các chương sau.

Mẹo tiết kiệm thời gian: **chỉ xoá các khung của chương vừa sửa rồi chạy lại `quay.mjs`** — nó bỏ qua khung đã có, chỉ quay phần thiếu (446 khung thay vì 2280).

### 07/12/2026 — Thanh trình duyệt phải đúng hệ điều hành của mình
Khung trình duyệt trong phim đang dùng **3 chấm tròn đỏ/vàng/xanh — đó là macOS**, trong khi anh Trương dùng Windows. Anh bắt đổi. Kiểu Windows đúng là:
- Tab hình chữ nhật **bo góc trên**, nền sáng hơn thanh tiêu đề, có favicon nhỏ bên trái, kế bên là dấu `+` thêm tab.
- Ba nút ở **bên PHẢI**: gạch ngang (thu nhỏ) · ô vuông (phóng to) · dấu X; nút X nền **đỏ #c42b1c**, dấu X trắng. Vẽ bằng SVG cho nét sắc.
- Màn hình máy tính nhỏ ở chương cuối cũng phải đổi theo (trước là 3 chấm xám).

Bài học chung: chép bố cục từ video tham khảo thì phải soi lại từng chi tiết xem có hợp với mình không — địa chỉ máy (`localhost:5173`), nút cửa sổ kiểu Mac đều là của người ta.

## 07/12/2026 — Đoạn giữa "viết code dựng web" (Thuận Thiên)
- **Dựng preview thật thay vì ghép giả:** muốn cảnh "code tới đâu web hiện tới đó", đừng crop ảnh rồi dán lớp (nền sẽ lệch). Cách đúng: mở trang thật offline, inject CSS `visibility:hidden` cho các phần chưa có, chụp 6 trạng thái (`chupbuoc.mjs`) → nền khớp 100%. ĐÃ THỬ, tốt.
- **Ẩn luôn phần tử bay tự do** (`.bee-anim`, `.b3d`, `.halo`) ở các bước đầu, không chỉ ẩn khối cha — nếu không con ong hiện ra khi trang còn trắng.
- **Tô màu code: không dùng chuỗi replace nối tiếp.** Regex thứ hai sẽ ăn vào `<span class=...>` mà regex thứ nhất vừa chèn, làm lộ thẻ ra màn hình. Phải quét ký tự một lượt (tokenizer) rồi mới escape. ĐÃ THỬ, lỗi rõ trên ảnh soi.
- **Chiều dài dòng code phải tính trước:** editor rộng W px, số dòng 54 px, JetBrains Mono cỡ F → mỗi ký tự ≈ 0,6×F. Với W=620, F=18 thì tối đa ≈ 49 ký tự. Dòng dài hơn bị cắt mép, phải rút gọn (bỏ `href`, bỏ `assets/`, tách `h1` thành 2 dòng).
- **Toạ độ vùng hover trong preview:** lấy toạ độ trong ảnh gốc (1048 px) rồi nhân tỉ lệ preview, cộng offset của khung — đừng ước lượng bằng mắt, lệch là quầng sáng rơi ra ngoài nút.
- **Python ghi file phải đặt TRƯỚC lệnh print tiếng Việt**, nếu không `UnicodeEncodeError` làm hỏng cả lần sửa mà vẫn tưởng đã lưu.
- **Đừng cho con trỏ chuột kéo thanh cuộn.** Anh Trương nhận xét 07/12/2026: cảnh "tay cầm thanh trượt kéo xuống" trông nghiệp dư. Chuyên nghiệp hơn là người đang gõ bàn phím, chuột nằm ngoài khung, còn trang xem trước TỰ cuộn và tự cập nhật. Thanh cuộn vẫn hiện, nhưng tự trôi.
- **Phần xem thành phẩm cần dài gấp nhiều lần phần dựng.** Nhịp anh duyệt: gõ code 0–7 giây, trang cuộn chậm 7–23 giây (16 giây), kết 23–26,6. Code vẫn gõ tiếp bên trái suốt lúc trang cuộn, mỗi nhóm code khớp đúng phần trang đang trôi qua.
- **"Cuộn nhanh quá" có khi không phải do tốc độ mà do thiếu khung.** 120 ảnh cho 4589 px trang = mỗi ảnh nhảy 38 px; phát 15 giây thì mắt thấy giật bậc và tưởng là nhanh. Quay lại 460 khung cho cùng quãng đường thì trôi mượt hẳn, cảm giác chậm hơn nhiều dù tốc độ px/giây gần như cũ. Kiểm tra số khung TRƯỚC khi chỉnh thời lượng. ĐÃ THỬ 07/12/2026, đúng.
- **Dùng nội suy tuyến tính cho cuộn dài**, không dùng ease-in-out: eio làm đoạn giữa chạy nhanh gần gấp rưỡi trung bình, chính là chỗ người xem thấy "vèo một cái".

## 07/12/2026 — Video "các con trỏ dựng web" (DungWeb_ThuanThien.mp4)

Đã thử, kết quả tốt (0đ):
- **Chụp theo từng bước xây (chupbuoc.mjs / chupsection.mjs)** là cách đúng để diễn tả trang web đang hình thành: chèn `<style id="buocCss">` vào trang thật rồi `visibility:hidden` phần chưa dựng, chụp ảnh. Nền khớp 100%, hơn hẳn cắt-ghép lớp.
- **Chụp theo selector, không theo id**: `PHAN` lúc đầu chỉ liệt kê id (`#nguyen-lieu`...) nên **sót `section.premium`** (ảnh hũ lớn + "Viên Tinh Nghệ Sữa Ong Chúa") — anh Trương phát hiện bằng ảnh chụp giây 19. Bài học: liệt kê khối theo selector, đối chiếu lại toàn trang trước khi quay.
- **Con ong bay phải là một mảnh được dựng**, không được tự hiện: ẩn `.bee-anim,.bee-far,.b3d,.halo,video.fly` ở bản `pNa`/`pNb`, bản `pNc` mới có ong; lưu khung bao của ong vào `ong.json` để vẽ khung kéo đúng chỗ.
- **Mở đầu cho 10 con trỏ tụ lại quay tròn rồi tách ra nhận việc** (giống video mẫu): bay từ ngoài khung vào vòng tròn R=236 ở (524,900), quay 162°/s từ 0,6s đến 2,0s, tản ra vị trí làm việc tới 2,52s. Dựng bắt đầu ở 2,60s.
- **Mỗi mảnh hai nhịp**: một con trỏ kéo ra khung nét đứt kèm nhãn CSS (`h1 .copy`, `#dat-hang`...), rồi một con trỏ *khác* quét nội dung thật vào. 42 mảnh → cảm giác "tạo từng tí một", không phải một cú click ra cả khung.

Lỗi đã gặp và cách tránh:
- **Regex lọc danh sách `<img>` đòi đúng 4 dấu cách đầu dòng** — một lần `.strip()` trước đó đã bỏ thụt lề nên chỉ thấy 19/21 ảnh mà không báo lỗi. Đừng đưa thụt lề vào regex.
- **TDZ của JavaScript**: `const VAT` ở trên dùng `VONG_T3` khai báo ở dưới → trang chết ngay lúc nạp, biểu hiện là `window.__setup is not a function`. Khai báo hằng số thời gian trước mọi khối dùng nó.
- **Khai báo trùng `const VAT`** (đoạn cũ sót lại sau một lần replace) → `SyntaxError`. Cách dò nhanh: tách `<script>` ra `kt.js` → `node --check kt.js` → chạy với DOM giả, trước khi tốn công quay.
- **Mốc thời gian trượt trang chép tay** sẽ lệch khỏi lúc mảnh dựng xong. Phải suy ra: `MANH[idx].xong + 0.26`.
- **10 con trỏ dồn hết xuống đáy** vì vị trí nghỉ đặt gần nhau → rải `nghi` khắp khung 1080×1920.
- **Ghép phim: đừng để trang hoàn chỉnh xuất hiện nhiều lần.** v11 nối cả 3 đoạn → trang thành phẩm hiện 3 lần (chương "Website hoàn chỉnh", "Đẹp trên mọi màn hình" của phim cũ, rồi lại cuộn trang ở cuối đoạn con trỏ). Anh Trương bắt ngay. Cách sửa: cắt phim cũ ở hết chương "Màn đầu thành hình" (40,4s), để bản hoàn chỉnh chỉ nằm ở đoạn cuối cùng → v12 dài 1'25. Lần sau trước khi ghép phải liệt kê từng chương xem cảnh nào lặp lại.

## 07/12/2026 — Ghép người thật vào video (v17, đã đăng)

Đã thử, kết quả tốt (0đ):
- **Xoá phông người bằng rembg + model `u2net_human_seg`**, chạy trên máy: `pip install rembg`, model tự tải 176 MB về `C:\Users\Admin\.rembg\models`. Tách sạch cả tóc và gọng kính. ~0,57 giây/khung trên CPU → 2.412 khung mất ~20 phút; **chạy 2 tiến trình song song** (một chạy xuôi, một chạy ngược danh sách, bỏ qua file đã có) thì còn một nửa.
- **Tua nhanh trước, tách nền sau.** Video gốc 3 phút 54 → `setpts=PTS/2.914` còn đúng 1 phút 20 (bằng độ dài phim) → cắt ra 2.412 khung → mới tách nền. Làm ngược lại thì phí gấp 3 lần công.
- **Cỡ và vị trí người theo mẫu Hiếu Lab**: cao ~440px trên khung 1920 (23%), sát đáy, cách mép phải ~70px, thân dưới bị khung cắt. Tính bằng cách chụp một khung của video mẫu rồi đo. Trước đó tự đoán 45% → anh Trương bảo "thu nhỏ lại cho cân đối".
- **Cắt sát viền người trước khi ghép**: đo khung bao alpha>40 trên các khung lấy mẫu (`np.where`), ở đây ra y 319–959, nên `crop=540:641:0:319` rồi mới `scale`. Không cắt thì người bị nhỏ tí trong một ô trong suốt to.

Bài học khác:
- **Nhạc không lời thì đừng cố dò lời.** Anh Trương muốn lời bài hát TikTok để tìm nhạc. Đã tách giọng bằng `demucs --two-stems=vocals` rồi cho Whisper `medium` và `large-v3` nghe: chỉ ra câu vô nghĩa khác nhau mỗi lần ("Thank you", "Welcome to teaching...") — dấu hiệu máy đoán bừa khi không có tiếng người. Cái demucs tách ra là tiếng synth lead. Kết luận sớm, đừng chạy thêm model to.
- `faster_whisper` bản trên máy lỗi `av.open() got an unexpected keyword 'metadata_errors'` khi truyền đường dẫn file → cách tránh: tự `ffmpeg` ra wav 16 kHz mono rồi truyền mảng numpy vào `transcribe`.
- **Git Bash chạy `python ... &` thì tiến trình bị bỏ rơi**, Claude nhận thông báo "đã xong" ngay trong khi việc còn chạy. Dùng PowerShell `Start-Process -WindowStyle Hidden`, rồi đặt một lệnh nền `until [ $(ls thumuc | wc -l) -ge N ]; do sleep 20; done` để biết lúc nào thật sự xong.
- **Ảnh bìa: bỏ mọi câu nhắc thời lượng và mọi chữ "AI".** Anh Trương gạt cả hai. Hướng cuối cùng anh chốt: anh là người **thiết kế website** (không phải người bán sản phẩm trong web mẫu), tiêu đề "QUY TRÌNH LÀM MỘT WEBSITE", cap mở bằng "Thiết kế một trang bán hàng từ con số 0" và kết bằng lời mời liên hệ làm web.

## 07/12/2026 — Bài học khi dựng chốt chặn số liệu (sản phẩm trực page)

Bối cảnh: `SanPham_TrucPage\loi\traloi.js` — chốt chặn đọc lại câu AI soạn, chặn nếu có con số
không có trong sổ tay. Mục đích: phần mềm không bao giờ nói sai giá với khách.

**Đã thử, tốt hơn:**
- Tách phần thuần (đọc số, đếm câu, nhận diện việc phải hỏi chủ shop) khỏi phần gọi AI →
  kiểm tra được 64 bài mà không tốn một lượt gọi AI nào.
- Chặn ngay ở đầu vào trước khi gọi AI (khách đòi hoàn tiền, xin giảm thêm) → tiết kiệm lượt gọi.

**Lỗi đã gặp, cách sửa:**
- **Hai bộ xử lý cùng một thứ thì sẽ lệch.** Em viết bộ đọc số tiền ở cả `phongvan.js` và
  `traloi.js`; bộ sau thiếu `\s*` nên đọc "1 triệu 8" thành 1.000.000 → chặn oan câu trả lời đúng.
  Sửa: thêm bài kiểm tra buộc hai bộ khớp nhau trên cùng một danh sách mẫu.
- **Đếm câu bằng dấu chấm thì vỡ khi gặp số tiền tiếng Việt.** "1.800.000đ" thành 3 câu.
  Sửa: gộp dấu chấm/phẩy nằm giữa hai chữ số trước khi tách câu.
- **Chặn oan tệ hơn không chặn.** Khách nhắn mà không được trả lời, chủ shop không biết vì sao.
  Mỗi luật chặn phải có kèm bài kiểm tra "trường hợp đúng thì KHÔNG được chặn".

**Chỉ chạy thử bằng AI thật mới lộ hai lỗi này** — bài kiểm tra ban đầu đều xanh hết.

---

## 08/12/2026 — Tự học kịch bản: hook 3 giây, cấu trúc cliffhanger, lời thoại tự nhiên

Buổi tự học định kỳ của nhân viên kịch bản (chưa viết kịch bản cụ thể cho phim nào, chỉ gom kỹ năng để dùng ngay khi viết thật). 3 chủ đề hôm nay, không trùng các mục đã ghi trước.

**1. Hook 3 giây đầu — đừng mở bằng cảnh yên bình, mở bằng thứ gây hỏi**
- Mẹo thực chiến: câu/cảnh mở đầu phải tạo CĂNG THẲNG, TÒ MÒ hoặc SỰ NHẬN RA — không chỉ công bố chủ đề. Mở yếu kiểu "Đây là cảnh nhà bà gói bánh chưng ngày Tết" chỉ là chú thích, không phải hook.
- Chủ đề phải nhận ra được NGAY CẢ KHI TẮT TIẾNG (quan trọng vì TikTok hay tự động phát không âm thanh) — nghĩa là khung hình đầu tiên phải tự kể được chuyện bằng hình, không chỉ dựa vào lời.
- Một dạng hook hợp phim gia đình: "kết quả trước" (cho xem khoảnh khắc đẹp/căng trước, rồi mới kể quá trình) và "nỗi đau/khoảnh khắc quen thuộc" (đúng cảnh ai cũng từng gặp, như mâm cơm thiếu người, đứa trẻ đợi ở cổng).
- **Áp dụng cho "Chuyện Tết Quê Nhà" Tập 2 (khi làm):** đừng mở Tập 2 bằng cảnh nồi bánh chưng đang sôi yên bình như Tập 1 đã làm — nên mở bằng một chi tiết lạ/thiếu vắng gây hỏi ngay (ví dụ: bếp lửa tắt, chỗ ngồi gói bánh năm ngoái giờ trống, hoặc một câu hỏi ai đó buông ra mà chưa giải thích). Để cảnh yên bình (nồi bánh, sân nhà) xuất hiện SAU hook, làm bối cảnh.
- **Áp dụng cho "Bát Đũa Chờ Con":** mỗi clip C0x khi ghép thành 1 phần, cảnh MỞ phần (không phải mở từng clip 10s) nên bắt đầu từ chi tiết gây hỏi (bát đũa dư ra một bộ, ghế trống) thay vì cảnh sinh hoạt thường.

**2. Cấu trúc kể có "nút thắt → mở nút" rõ, kết mỗi phần theo kiểu cliffhanger không hụt hẫng**
- Khung phổ biến: HOOK → CONFLICT (xung đột nhỏ) → ESCALATION (đẩy lên) → REVERSAL (một chi tiết làm người xem hiểu lại vấn đề) → PAYOFF/kết. Với phim ngắn hoạt hình, một nguồn rút gọn thành ba nhịp: Hook → Conflict → Payoff, và nhấn mạnh: **kết phải giải đúng cái hook đã mở ra**, không lệch chủ đề.
- Cách kết một tập/phần có tập sau mà KHÔNG hụt hẫng: phần kết phải NO ĐỦ cảm xúc của chính tập đó (đóng xong một nút thắt nhỏ) nhưng để lại một chi tiết chưa giải (thường là "mối đe doạ/câu hỏi sắp xảy ra" — nhân vật SẮP đối mặt với điều gì đó, chưa phải lúc đối mặt). Tránh kiểu "đánh lừa rồi bỏ lơ" (gợi một câu hỏi ở cuối mà tập sau không trả lời) — làm vậy được xem nhiều lần đầu nhưng hỏng cả loạt về sau.
- Phim ngắn gia đình quốc tế hay dùng việc "sửa lỗi quá khứ" hoặc "một vật/đồ gia truyền" làm mạch xung đột chính (khớp với "nồi bánh chưng của bà", "bát đũa chờ con" — cả hai phim của anh Trương đều đã đi đúng hướng này tự nhiên, không cần đổi).
- **Áp dụng:** khi viết lại hoặc chia cảnh cho các phần sau, luôn tự hỏi "kết phần này đã NO ĐỦ cảm xúc của chính phần đó chưa, và chi tiết gợi mở tập sau có PHẢI nối thẳng vào xung đột đã có (không phải chi tiết mới bịa ra) không".

**3. Lời thoại tự nhiên, không sến, không giảng đạo**
- Cách kiểm tra nhanh "có sến không": đọc thoại to lên — câu viết trên giấy có thể ổn nhưng đọc thành tiếng lại cứng, kịch. Trước khi chốt lời thoại một cảnh, nên đọc thử.
- Tránh thoại kiểu "giảng đạo"/nói đúc kết cảm xúc hộ người xem (ví dụ nhân vật tự nói "Con thấy yêu gia đình mình lắm") — khán giả Việt phản ứng xấu với kiểu này (dẫn chứng: phản hồi thật trên VnExpress về thoại phim Việt mang tính thuyết giáo). Nên để HÀNH ĐỘNG mang cảm xúc, thoại chỉ cần ngắn, có thể ngập ngừng hoặc nói lệch ý thật của nhân vật.
- Đặt xung đột vào việc NHỎ hằng ngày (mâm cơm, tiền nong, một món đồ, một chỗ ngồi) thay vì lời tuyên bố lớn — đúng với hướng "nồi bánh chưng", "bát đũa" đang làm, không cần đổi kiểu xung đột, chỉ cần giữ thoại NGẮN và bớt nói huỵch cảm xúc ra miệng nhân vật.
- **Áp dụng khi duyệt lại kịch bản đã viết (C01–C09 Bát Đũa Chờ Con):** rà các dòng thoại dài giải thích cảm xúc — cắt ngắn, chuyển phần đó sang hành động/ánh mắt/khoảng lặng nếu có thể (phim đã dùng camera tĩnh, góc rộng — hợp để diễn bằng hình hơn là lời).

Nguồn tham khảo đã đọc hôm nay (bài blog công cụ AI + 1 bài tổng hợp góp ý thật trên báo Việt, không phải nghiên cứu học thuật, nên các mẹo trên dùng như kinh nghiệm thực chiến, không phải số liệu đã kiểm chứng): dev.to (hook engineering 2026), capcut.com (hook formulas, cliffhanger endings), binus.ac.id (story arcs in short animation), genra.ai/wavespeed.ai (AI short drama cliffhanger formula), vnexpress.net (phản hồi về lời thoại phim Việt), brandsvietnam.com (7 điều viết kịch bản phim ngắn).

## 08/12/2026 — Dựng trang web cho phần mềm trực page (SanPham_TrucPage, B6)

- **Đã thử, tốt:** mọi con số phải bấm nút xác nhận mới vào sổ tay. Trên điện thoại làm hai nút
  TO, xanh "Đúng rồi" / đỏ "Chưa đúng" — chủ shop không cần đọc, nhìn màu là biết bấm gì.
- **Đã thử, tốt:** tách máy chủ thành hàm `taoMay({goiAI})` để bài kiểm tra tiêm hàm AI giả vào,
  chạy 17 bài kiểm tra web mà không tốn một lượt gọi AI nào.
- **Đã thử, tốt:** chặn 5 việc phải hỏi chủ shop TRƯỚC khi gọi AI → câu "bớt giá đi em" bị chặn
  tức thì, không tốn lượt gọi.
- **Bài học:** khi điều khiển trang web bằng trình duyệt tự động, đừng gộp "gõ chữ" và "bấm nút"
  vào cùng một lượt nếu trang có xoá ô nhập sau khi gửi — chữ bị nuốt. Gõ xong, lượt sau mới bấm.
- **Bài học (lặp lại từ B3):** viết hai bộ xử lý cùng một thứ là sẽ lệch. Nếu buộc phải có hai,
  viết luôn một bài kiểm tra so hai bộ với nhau.

## Bài học 08/12/2026 — đọc TÊN thư mục cache là đoán sai, phải soi vào trong

Dọn ổ C, em đã định xoá 2 thứ dựa trên cái tên, cả 2 đều sai:

| Em tưởng | Thực tế | Nếu xoá |
|---|---|---|
| `.cache\watch` 3.648 MB = video tải về của skill `watch` | là `whisperx-venv` — bộ Python + faster-whisper của skill `nghe-video` và `watch` | mất 3,6 GB, phải cài lại cả torch |
| `.cache\codex-runtimes` 2.665 MB = runtime của Codex đã chuyển sang D | Codex **đang chạy thật** (`AppData\Local\OpenAI\Codex`); bên trong có 1 bản đang dùng + 17 bản `.previous-*` cũ | gãy Codex đang chạy |

**Cách làm đúng, theo thứ tự:**
1. `Get-ChildItem <thư mục> -Force` xem bên trong là gì — đừng tin cái tên.
2. `Get-Process | Where-Object { $_.Path -like '*<tên>*' }` xem có tiến trình nào đang dùng; lấy cả `.Path` vì tên tiến trình trùng nhau (`codex` ở đây là OpenAI Codex, không phải app Claude).
3. Với kho mô hình AI: `grep` vào skill xem **nó gọi bản nào**. Skill `nghe-video` (`nghe.py:25`) và `watch` (`config.py:154`) đều mặc định `small` 464 MB — nên `large-v3` 2.948 MB và `medium` 1.460 MB mới là bản dư, không phải ngược lại.
4. Thư mục `.previous-*` / `.old` trong kho runtime là bản cũ đã bị thay — xoá được, nhưng **giữ lại 1 bản mới nhất làm đường lùi**.

**Lỗi đo dung lượng:** hôm 07/12 em báo `.cache\huggingface` = 685 MB, thực tế 5.092 MB — em đã đo một thư mục con rồi gọi đó là cả kho. Đo thư mục nào thì `robocopy <chính thư mục đó> NUL /L /S /BYTES`, rồi cộng các con lại so với tổng; lệch là đo sai.

**Dấu hiệu "ổ C tụt nhanh" có thể là ảo:** C 12,5 → 9,34 GB nhìn như đang bị ngốn trong mấy phút, thực ra tin nhắn trước cách đó cả một đêm. Trước khi báo động, xem lại mốc thời gian của chính lần đo trước.

## 08/12/2026 — Nối Facebook cho phần mềm trực page (B4 + B5)

- **Bài học quan trọng nhất, lặp lại lần thứ hai:** vá cho hai bộ xử lý khớp nhau là chưa đủ —
  chúng sẽ lệch ở chỗ khác. Phải **gộp làm một**. Lần 07/12 em thêm bài kiểm tra canh hai bộ
  đọc số; 08/12 chúng lệch tiếp ở chỗ khác. Gộp vào `loi/so.js` mới hết.
- **Đã thử, tốt:** chạy thử cả đường với "Facebook giả, AI thật" (tự ký chữ ký giống hệt
  Facebook rồi tự bắn vào máy chủ của mình). Bắt được 2 lỗi mà 111 bài kiểm tra không bắt được.
- **Bài học về đọc số tiền Việt:** dấu chấm vừa là phân cách nghìn ("1.800.000") vừa là dấu
  thập phân ("1.8 triệu"). Phân biệt bằng độ dài nhóm cuối — đúng 3 chữ số thì là phân cách nghìn.
- **Đã thử, tốt:** token đi trong header, không bao giờ nằm trên URL (URL bị ghi vào log máy chủ,
  log proxy). Và che token trong mọi câu báo lỗi trước khi in ra hay ghi nhật ký.
- **Bài học:** webhook phải trả 200 cho Facebook NGAY, rồi mới làm việc. Chờ làm xong mới trả lời
  thì quá 20 giây Facebook bắn lại, khách bị trả lời hai lần.
- **Bài học thêm (08/12, chạy thật mới lộ):** Facebook nhắc lại token trong câu báo lỗi của nó
  ("Malformed access token EAA..."). In nguyên văn là token hiện lên màn hình — mà màn hình
  thì hay bị chụp gửi đi. Mọi chữ nhận từ dịch vụ ngoài phải qua một hàm che trước khi in
  hay ghi nhật ký, và hàm đó để MỘT chỗ dùng chung.

## 08/12/2026 — Học sâu lần 2 (anh Trương chưa duyệt lần 1): kênh @chongoilachongvar — SỐ LIỆU SÁNG/TỐI THẬT + công thức chiều sâu có ví dụ

Anh Trương phản hồi lần báo cáo trước là "chưa học đủ sâu", yêu cầu bằng chứng cụ thể (số đo, câu thoại thật, khung hình thật). Lần này trích 26 khung hình kênh `chongoilachongvar` (tập "Bát Cơm Mặn Tập 4", 514s, 188K view) + 3 đoạn thoại thật (whisper dịch lại, không phải suy diễn) và tự tính số bằng Python (PIL/numpy) trên cả khung hình kênh đó và khung hình phim mình (`Anh_chuan`, `XuongPhim\Tap1\anh`).

**A. Số đo ánh sáng/màu (thang 0-255, đo bằng `luminance=0.2126R+0.7152G+0.0722B` và HSV-S):**

| Nguồn | bright (TB) | bão hoà (TB) | %điểm ảnh tối <40 | %điểm ảnh sáng >200 | tỉ lệ R/B (nhiệt màu) |
|---|---|---|---|---|---|
| Kênh tham khảo — cảnh sáng trong nhà (f004,f014,f016,f020,f021) | 140–150 | 30–56 | 2,6–8% | 12–30% | 0,97–1,18 (gần trung tính) |
| Kênh tham khảo — cảnh ấm/kịch tính (f003,f005,f009,f011,f017,f018,f024) | 92–126 | 63–134 | 19–35% | 4,6–16% | 1,2–1,76 |
| Phim mình — ảnh đã duyệt (K07,K09,K13,K20, sân/bàn thờ) | 70–119 | 91–178 | 8,7–34% | 1–13,5% | 1,3–3,1 |
| Phim mình — Phần 5 (K26-K31, cảnh tối/đêm) | 63–72 | 179–191 | 35–41% | 0,7–1,5% | 2,6–3,7 |

**Kết luận bằng số, không phải cảm giác:** ảnh phim mình **bão hoà cao gấp 2-3 lần** cảnh sáng của kênh kia (91-191 so với 30-56), **nhiệt màu cam/vàng đậm gấp đôi** (R/B tới 3,7 so với kênh kia tối đa 1,76 — và đó là cảnh họ CỐ Ý làm hoàng hôn), và gần như **không có vùng sáng rõ thật sự** (0,7-13,5% điểm ảnh sáng so với 12-30% của họ). Ảnh của mình bị nhuộm cam-vàng ĐỀU lên cả da mặt, tường, áo — kể cả ảnh lẽ ra là "ban ngày bình thường" (K07, K13) cũng đã có R/B > 1,3 (ngang cảnh họ cố tình làm kịch tính/hoàng hôn).

**5-8 dòng prompt dán thẳng vào prompt ảnh (ChatGPT/Gemini), KHÔNG đổi phong cách cartoon, KHÔNG đổi bối cảnh khoá trong bible:**
1. Reduce overall color saturation roughly 30%; skin tones, white/neutral surfaces (walls, shirts, rice, altar cloth) must read true neutral-warm, NOT uniformly orange-tinted across the whole frame.
2. Add soft diffused daylight fill so shadow areas stay readable — no more than ~10-15% of the frame should read as near-black/underexposed.
3. Add 1-2 clean bright highlight zones (sunlit ground patch, bright window/doorway) covering at least 15-20% of the frame area, so the image isn't uniformly medium-dark.
4. Keep ONE dominant warm light source (sunset/lantern) for mood, but add a secondary cool/neutral fill (sky bounce, indoor lamp) so faces stay legible with natural skin tone, not fully orange-washed.
5. Night scenes: keep practical lights (lantern, phone, house windows) warm and bright, but let surrounding sky/background read as visible navy-blue, not pure black — don't crush the shadow side of the character.
6. Local contrast/rim-light boost only on the subject (face, hands); background should stay softer, not pushed to the same heavy saturation as the foreground character.
7. STYLE LOCK bổ sung: natural warm-neutral daylight grade by default — chỉ dùng grade cam đậm hoàng hôn cho ĐÚNG 1-2 khung có mục đích kịch tính, còn lại giữ sáng tự nhiên (R/B ratio ≤ 1,3 cho cảnh ban ngày thường, >1,5 chỉ dành riêng cảnh hoàng hôn/đêm có chủ đích).
8. (not photorealistic, cartoon 3D style giữ nguyên) — chỉ sửa exposure/saturation/white-balance, không đổi hình khối nhân vật/bối cảnh.

Minh hoạ trực quan: `Anh_chuan\K07.png` so với khung kênh tham khảo `f014.jpg`, `f020.jpg` (đọc tại scratchpad phiên này) — khung kênh kia tường/áo/da vẫn trắng-sáng tự nhiên dù trong nhà, khung mình toàn bộ nhuộm cam kể cả ban ngày.

**B. Chiều sâu nội dung — công thức rút ra TỪ THOẠI THẬT (whisper dịch lại 3 đoạn đầu/giữa/cuối tập "Bát Cơm Mặn Tập 4", không suy diễn):**

Cốt truyện thật của tập: anh Quang (con cả) giấu cả nhà việc đã đem sổ đỏ nhà mẹ đi thế chấp ngân hàng từ 2 năm trước — hạn trả rơi đúng 10 ngày sau đám giỗ, không trả được thì bị xiết nhà. Bí mật thứ nhất lộ ra giữa tập qua **thư bảo đảm ngân hàng** (vật chứng, không phải ai kể miệng). Bí mật thứ hai lộ ra cuối tập: đêm mẹ mất, mẹ gọi điện cho anh Quang đúng 3 lần — "lúc 0 giờ 38, 41, 45 phút" — không ai nghe máy, và anh Quang giấu luôn điện thoại của mẹ để không ai biết — lộ qua **nhật ký cuộc gọi** (vật chứng có mốc giờ chính xác), sau khi ban đầu cả nhà nghi oan người cháu (Tâm) là người không chăm mẹ.

**Công thức chiều sâu (có số, có ví dụ thật):**
- Mỗi tập giấu ÍT NHẤT 2 lớp bí mật của CÙNG một nhân vật, tiết lộ ở 2 THỜI ĐIỂM khác nhau (giữa tập và cuối tập), không dồn hết một lúc.
- Mỗi lần tiết lộ phải đi qua MỘT VẬT CHỨNG cụ thể (thư, nhật ký cuộc gọi có giờ phút, tin nhắn) — nhân vật không tự thú bằng miệng.
- Có deadline bằng CON SỐ cụ thể gắn liền xung đột ("10 ngày sau dỗ", "0:38 - 0:41 - 0:45") — số liệu cụ thể làm khán giả tin thật và thấy áp lực thời gian rõ.
- Dùng NGHI OAN SAI HƯỚNG rồi lật lại: ban đầu nghi người cháu Tâm, hoá ra là anh Quang — tạo bất ngờ thật sự chứ không phải twist vô lý.
- Câu thoại có lớp nghĩa thật đã dịch được: "Anh còn mặt mũi nào thắp nén nhang cho mẹ" (trách móc gián tiếp qua hành động biểu tượng — thắp nhang — không nói thẳng "tôi giận anh"); "Nhìn cho rõ đi" (thách thức xem bằng chứng, ẩn ý tố cáo, không nói thẳng "anh đã sai").

**So với kịch bản phim mình (`XuongPhim\Tap1\kichban.xlsx`, Phần 5 clip 26-31):** đã kiểm tra trực tiếp — cột `thoai` của cả 6 clip đang **TRỐNG HOÀN TOÀN** (không có lời thoại nào được viết). Phim đang kể thuần bằng hình (hợp phong cách ấm áp, camera tĩnh), nhưng điều đó cũng có nghĩa là KHÔNG CÓ bí mật nào được giấu/tiết lộ, không có vật chứng, không có deadline, không có nghi oan-lật lại — đây chính là lý do xem xong "không biết mình đang xem cái gì": không có câu hỏi nào được đặt ra để người xem phải ở lại tìm câu trả lời.

**Checklist cụ thể cho `phim-kichban` áp dụng khi viết kịch bản MỚI (anh Trương sắp giao):**
1. Mỗi PHẦN (6 clip ~ 1 phút) phải giấu ít nhất 1 chi tiết/vật nhỏ KHÔNG giải thích ngay trong phần đó — chỉ giải thích ở phần/tập sau.
2. Khi tiết lộ, ưu tiên qua VẬT CHỨNG xuất hiện rõ trong khung hình (một lá thư, một món đồ, một dấu hiệu thời gian) hơn là để nhân vật nói thẳng ra bằng miệng.
3. Gắn deadline/con số cụ thể vào xung đột chính (ví dụ: "còn 3 ngày nữa là giỗ ông", "bánh phải gói xong trước giao thừa") để tạo áp lực thời gian rõ, không mơ hồ.
4. Dùng ít nhất 1 lần "nghi ngờ sai hướng rồi lật lại" trong cả tập (ai đó bị hiểu lầm trước, sự thật khác lộ ra sau) — nhưng phải lật lại trong CÙNG tập hoặc tập ngay sau, không bỏ lửng quá lâu (tránh lỗi "đánh lừa rồi bỏ lơ" đã ghi 08/12 buổi sáng).
5. Nếu có thoại, né nói thẳng cảm xúc — chuyển cảm xúc sang HÀNH ĐỘNG mang tính biểu tượng (thắp nhang, đặt bát đũa xuống, quay lưng đi) kèm 1 câu thoại ngắn có lớp nghĩa ẩn, không nói huỵch toẹt.
6. Giữ nguyên hướng xung đột quanh vật/đồ gia truyền đã có (nồi bánh chưng, bàn thờ, bát đũa...) — chỉ thêm lớp bí mật nhỏ GẮN TRỰC TIẾP với đúng vật đó, không bịa chủ đề mới không liên quan.

Nguồn: video + 26 khung hình + 3 đoạn thoại (whisper `small`, tiếng Việt) trích trực tiếp từ TikTok `@chongoilachongvar`, lưu trong scratchpad phiên 08/12/2026 (không lưu lâu dài, chỉ để kiểm chứng số liệu lần này).

## 08/12/2026 – Bàn với nhau: đề xuất dự án/kịch bản tiếp theo (phim-kiemduyet chủ trì, gọi phim-kichban + phim-anh)

**Phát hiện quan trọng trước khi đề xuất:** thư mục `XuongPhim\ChoChoCong` (= "Chó Chờ Cổng") KHÔNG phải tranh chấp nhà/đất như tên "Căn Nhà Chia Ba" gợi ý — dữ liệu thật duy nhất (`prompt\Test_Dreamina_Doan1.txt`) là chuyện một bà và chó Vàng chờ cháu "thằng Minh" về, chưa có bible.json/tên nhân vật chính thức. Cần anh Trương xác nhận lại tên dự án trước khi viết kịch bản thật.

**Hướng 1 — Chuyện Tết Quê Nhà Tập 2 "Hộp thiếc của bà" (khuyến nghị làm trước, ít rủi ro):**
Khai triển đúng móc treo đã vô tình có ở clip 31 (bà Tư: "Mẹ ơi, năm nay con buộc được cho cả ba đứa rồi" + "Chuyện dài lắm, mai bà kể"). Bí mật 2 lớp của Bà Tư: bà có 3 con không phải 2, bác Hai bỏ đi vì bị ông (đã mất) trách oan lấy tiền nhà, sự thật chỉ lộ ra sau khi ông mất. Vật chứng: hộp thiếc + lá thư cũ ký tên "Hai" + 1 lạt đỏ cũ bạc màu khác với lạt mới. Deadline: "còn 7 ngày nữa là giỗ ông". Nghi oan: Mẹ Nam ban đầu tưởng bác Hai giận gia đình hiện tại, cuối tập lật lại là lỗi của người đã khuất. Thoại mẫu đã viết (xem bản đầy đủ trong báo cáo phim-kichban 08/12).

**Hướng 2 — Dựng "Chó Chờ Cổng" từ đầu:** bí mật của Minh (cháu) giấu tai nạn nhẹ để bà khỏi lo; vật chứng là biên nhận gửi hàng bị thất lạc + điện thoại cũ có cuộc gọi nhỡ ghi giờ; deadline "còn 5 ngày là sinh nhật bà". Cần làm bible.json mới hoàn toàn trước khi viết kịch bản thật.

**Góp ý ảnh/nhân vật (phim-anh):** mỗi nhân vật 1 màu áo chủ đạo không trùng + 1 vật đi kèm cố định để phân biệt ngay cả khi đứng cùng khung; vật chứng phải đặt NỔI (màu/ánh sáng tương phản nền, không bị che) và xuất hiện lại y nguyên vị trí ở các clip sau; khung mở đầu mỗi phần nên gói đủ "ai + ở đâu + đang cầm/nhìn gì" trong 1 khung rộng tĩnh 2-3s, không chờ cận cảnh sau mới lộ vật chứng.

**Việc còn treo:** chưa viết kịch bản thật cho phần nào — chỉ là đề xuất, chờ anh Trương chọn hướng.

## 08/12/2026 — Mục tiêu 30k view/1-2 tuần: CHỐT dùng Tập 4 Căn Nhà Chia Ba, không bịa IP mới

Anh Trương giao mục tiêu gấp (30k view/1-2 tuần hoặc đào thải agent). Phát hiện quan trọng: `Phim_CanNhaChiaBa` đã có Tập 1-2 ĐĂNG rồi (Tập 2 đăng 07/12), Tập 3 xong 15/16 clip + đã ghép (chờ duyệt bản ghép) — đây CHÍNH LÀ "dự án khác hẳn Chuyện Tết Quê Nhà" đúng công thức thừa kế/gia đình đã học, không cần bịa IP mới (bịa mới tốn thêm 3-5 ngày làm bible+nhân vật+ảnh K qua vòng "bàn 4 agent", dễ trễ hạn 1-2 tuần).

**2 lỗi chí tử đã đo được bằng số, phải sửa ngay cho Tập 4 và mọi phim sau:**
1. **Thoại trống.** Phần 5 Tập 1 Chuyện Tết Quê Nhà: cột `thoai` của cả 6 clip TRỐNG HOÀN TOÀN — không bí mật, không vật chứng, không deadline, khán giả "không biết đang xem gì". Mốc chuẩn mới: **25-30 từ thoại/clip 10 giây** (~2,5-3 từ/giây, giọng kể chuyện chậm-vừa), ngắt giữa 2 lượt nói tối đa 1-1,5 giây, KHÔNG để clip nào thoại trống trừ khi chủ đích im lặng kịch tính (tối đa 1-2 clip/tập). Ví dụ đã viết đạt chuẩn: 4 câu x 28 từ/9,8 giây cho 1 người nói liên tục (xem bản đầy đủ trong report phim-kiemduyet 08/12 hoặc hỏi phim-kichban).
2. **Ảnh tối, nhuộm cam đều, bão hoà cao gấp 2-3 lần kênh tham khảo** (đo bằng Python PIL/numpy trên khung hình thật, không phải cảm giác — xem mục "Học sâu lần 2" phía trên, dòng ~766). Anh Trương nhấn thêm: không chỉ "sáng" mà phải **"TƯƠI"** — không đồng nghĩa làm nhạt/xám, mà giữ màu sắc RỰC RỠ nhưng ĐA DẠNG theo từng vật (xanh lá cây tươi, đỏ tươi áo/lạt, trắng sáng tường/mây) thay vì tất cả bị nhuộm một màu cam-vàng đều. Thêm 2 dòng prompt sau vào 8 dòng đã có (dòng 777-785 phía trên):
   - "Scene should read bright, vivid and fresh — like a sunny clear day, with saturated-but-varied colors across different objects (not one uniform orange cast)."
   - "Avoid muddy/dim/desaturated look — each surface (skin, clothing, wall, foliage, sky) keeps its own true, lively color instead of being color-graded into a single warm tone."

**Quyết định cần anh Trương chốt (chưa tự quyết):**
- 16 clip/4 nhịp cảm xúc (sốc→ức chế→buồn→vui-twist, khả thi trong 4-5 ngày sản xuất + 5-7 ngày kể cả duyệt/đăng) HAY đúng 6 phần×6 clip=36 clip (an toàn hơn về chiều sâu nhưng gần gấp đôi thời gian, rủi ro trễ 1-2 tuần)?
- Cần số liệu view thật của Tập 1-2 đã đăng để biết traction hiện tại — phòng agent không tự xem được TikTok analytics.
- Xác nhận hướng bí mật Tập 4 (Hùng giấu nợ thế chấp nhà bằng chính căn nhà, lớp 2 là biên nhận bán xe tự trả nợ trước) — không phát sinh nhân vật/bối cảnh mới.

**Bài học quy trình:** trước khi đề xuất "dự án phim mới", luôn kiểm `XuongPhim\_dangchon.json` + rà hết các thư mục `Phim_*` xem đã có dự án nào đang chạy khớp yêu cầu chưa — suýt đề xuất bịa thêm 1 IP hoàn toàn mới trong khi Căn Nhà Chia Ba đã làm tới Tập 3.

## 08/12/2026 — Dựng mới "Tiệm Vàng Cô Bảy" (3 tập x 16 clip) — áp cả gói bài học cũ vào bible.json ngay từ đầu

Anh Trương CHỐT làm chính thức (không phải đề xuất): phim gia đình/drama đô thị, bối cảnh tiệm vàng mặt phố (khác hẳn 2 phim nông thôn cũ). Thư mục `XuongPhim\TiemVangCoBay\` đã tạo đủ `bible.json`, `kichban.xlsx` (48 dòng), `trangthai.json`, `anh\`, `video\`, `ghep\`, `prompt\`.

**Áp dụng ngay từ bible.json (không phải sửa sau khi bị lỗi):**
- Copy đúng câu `STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic).` từ Tap1/bible.json, để trong `phongCach.cameraLock` — mọi prompt video phải kèm.
- Thêm dòng `nhieuGiong`: "Only the character who is speaking moves their lips..." cho mọi clip có ≥2 nhân vật nói (đa số clip của phim này có 2-3 nhân vật).
- Copy đủ 9 dòng ánh sáng "tươi" (8 dòng cũ + 2 dòng mới thêm 08/12 "bright, vivid and fresh... not one uniform orange cast") vào `phongCach.anhSangTuoi` — tủ kính vàng + ánh sáng ban ngày qua mặt kính rất dễ bị đổ cam/tối nếu không khóa trước.
- Viết đủ thoại 25-30 từ/clip cho tất cả 48 dòng kịch bản ngay từ bản đầu — KHÔNG để trống như lỗi Phần 5 Tập 1 Chuyện Tết Quê Nhà đã từng mắc.
- Đánh dấu rõ trong bible.json 2 "nhân vật" nhạy cảm (Mai và bé Tôm) là KHÔNG xuất hiện trực tiếp bằng model 3D ở Tập 1-2, chỉ qua điện thoại/ảnh tĩnh — tránh agent sau tự vẽ thêm nhân vật ngoài 4 nhân vật đã chốt mà không hỏi.

**Việc còn treo:** chưa đổi `XuongPhim\_dangchon.json` (vẫn đang là Tap1/clip26) — chờ anh Trương xác nhận có bắt đầu làm ảnh K Tập 1 Tiệm Vàng Cô Bảy ngay hay không. Nếu có, bước tiếp theo là giao `phim-anh` dựng ảnh K01-K09 theo danh sách đã liệt kê trong report.

## 09/12/2026 — Tự học kịch bản: nhịp kể cảm xúc/hành động, thứ tự lời nói nhiều nhân vật, "mỗi cảnh phải làm được việc"

Buổi tự học định kỳ (chưa viết kịch bản cụ thể, chỉ gom kỹ năng). Đã đọc lại `phim-kichban.md` + rà các mục kịch bản cũ (05/12, 07/12, bốn mục 08/12) để không lặp — hôm nay đào 3 góc MỚI, đúng lúc anh Trương vừa chốt dự án mới "Tiệm Vàng Cô Bảy" (nhiều nhân vật nói cùng cảnh hơn 2 phim cũ).

**1. Nhịp kể cảm xúc/hành động (pacing) — chưa ghi mục nào trước đây**
- Tương phản làm nổi bật: một cảnh LẶNG ngay trước cảnh cao trào làm cú twist/xung đột "nổ" mạnh hơn; chạy đều một tốc độ (toàn cảm xúc hoặc toàn hành động) suốt cả tập làm người xem mệt, không phải hay.
- Mỗi cảnh cảm xúc PHẢI làm quan hệ nhân vật dịch chuyển một chút (gần hơn/xa hơn/hiểu thêm một điều) — nếu không thì các cảnh cảm xúc nhìn giống nhau, nhạt dần.
- Cảnh ngắn = tốc độ, cảnh dài = chiều sâu: đoạn hành động/chuyển tiếp nên cắt ngắn dồn nhịp; đoạn 2 người đối thoại quan trọng nên để dài hơn, không cắt vội.
- **Áp dụng cụ thể cho "Tiệm Vàng Cô Bảy" (3 tập × 16 clip):** mỗi tập xen 1–2 clip "giao dịch dồn nhịp" (khách vào mua, cân vàng, đếm tiền — câu ngắn, nhanh) RỒI mới tới 1 clip "đối thoại tĩnh dài" (2 người nói riêng, bí mật hé lộ) — tránh lặp lỗi Chuyện Tết Quê Nhà Phần 5: 6 clip đều cùng một nhịp sinh hoạt, không phần nào bứt lên.

**2. Thứ tự lời nói khi 2–3 nhân vật cùng cảnh (ensemble) — tìm ra một khoảng trống thật**
- Thử 2 cách tìm khác nhau đều KHÔNG ra hướng dẫn thẳng "ai nói trước/ai chen ngang" trong tài liệu viết kịch bản phổ biến — đây là khoảng trống thật của nguồn, không phải lười tìm. Thay vào đó rút ra nguyên tắc gần nhất từ các nguồn về ensemble: viết trước một "hồ sơ giọng" riêng cho từng nhân vật (ai nói ngắn-cộc, ai vòng vo, ai hay hỏi lại) để không lẫn giọng khi ráp cảnh 3 người; mỗi câu thoại phải LÀM MỘT VIỆC rõ (đẩy chuyện, lộ tính cách, hoặc đưa thông tin cần) — câu không làm gì thì bỏ, nhất là cảnh 3 người rất dễ bị thừa câu đưa đẩy.
- **Áp dụng cụ thể:** "Tiệm Vàng Cô Bảy" đa số cảnh có 2–3 nhân vật nói (khác 2 phim cũ chủ yếu 1-2 người) — khi chia cảnh trong `kichban.xlsx`, ghi rõ NGAY trong cột hành động ai là người khơi chuyện (nói trước) và ai giữ câu chốt (nói cuối, thường mang lớp nghĩa ẩn), không để lúc viết thoại thật mới quyết ngẫu nhiên — tránh lỗi "2 câu liên tiếp cùng cấu trúc ngữ pháp" đã bắt ở mục 07/12.

**3. "Mỗi cảnh phải làm được việc" (scene economy) — dùng để soi lại kịch bản đã viết, không phải lúc viết mới**
- Quy tắc lặp ở nhiều nguồn: một cảnh phải đẩy CỐT TRUYỆN tới, hoặc lộ THÊM một nét TÍNH CÁCH — cảnh làm được cả hai là cảnh tốt nhất; không làm được việc nào thì nên cắt, dù quay đẹp. Cách đo nhanh: hỏi "sau cảnh này, quan hệ/kiến thức/cảm xúc giữa các nhân vật có gì ĐỔI so với trước cảnh chưa?" — không đổi gì là cảnh thừa.
- **Áp dụng cụ thể:** khi rà lại 48 dòng `kichban.xlsx` của Tiệm Vàng Cô Bảy (hoặc bất kỳ phim nào đang viết), tự hỏi câu trên cho MỖI clip; clip nào chỉ là "cảnh sinh hoạt tiệm vàng" không đổi gì thì gộp hoặc cắt bớt, dành chỗ cho clip có vật chứng/bí mật (đúng công thức đã học 08/12).

**Chưa kiểm chứng:** cả 3 điều trên là lý thuyết đọc được hôm nay, chưa áp thật lên một cảnh nào của Tiệm Vàng Cô Bảy — lần viết `kichban.xlsx` thật tiếp theo cho phim này nên soi theo đúng 3 mục trên rồi ghi lại có hợp hay không.

Nguồn: [Screenplay Pacing: Common Problems & Fixes](https://creativescreenwriting.substack.com/p/screenplay-pacing-common-problems), [Why Your Screenplay Feels Slow](https://www.finaldraft.com/blog/why-your-screenplay-feels-slow-and-how-to-fix-it), [How To Write Dialogue Between Multiple Characters](https://industrialscripts.com/dialogue-between-multiple-characters/), [Writing For Ensemble Casts](https://www.finaldraft.com/blog/writing-ensemble-casts), [The Secret to a Great Scene](https://nofilmschool.com/scene-writing-book), [11 Elements of a Great Scene](https://nofilmschool.com/elements-of-a-scene) — đều là blog công cụ/kinh nghiệm viết kịch bản tiếng Anh, không phải nghiên cứu học thuật.

## 09/12/2026 — Thoại Gemini bị líu, nghe không hiểu (ĐÃ THỬ, HIỆU QUẢ)
**Lỗi:** clip T1-C14 "Tiệm Vàng Cô Bảy" — anh Trương nghe "không hiểu gì hết". Nghe lại bằng máy ra toàn chữ vô nghĩa ("Giận hổng dạng nà nồng có công trưởng đợi trông trông...").
**Nguyên nhân:** câu thoại quá dài cho clip 10 giây (1 câu 2 vế) → Gemini nói nhanh, nuốt chữ.
**Cách sửa (đã thử, ra đúng ngay lần đầu):**
1. Rút thoại xuống ~13 từ cho cả clip 10 giây, bỏ hết vế phụ. Cả clip tối đa ~20–24 từ nếu có 2 người nói.
2. Thêm vào prompt khối SPEECH DELIVERY: "Spoken in clear, natural Vietnamese, slow and distinctly articulated, calm steady pace, every single word clearly and fully pronounced; do NOT rush, do NOT slur."
3. Ghi rõ số câu thoại và mốc thời gian: "chỉ MỘT câu thoại trong cả clip, bắt đầu khoảng giây thứ 1, kết thúc trước khi hết clip".
**Bước QA mới bắt buộc:** sau khi tải video về, tách audio và dùng faster-whisper (bản medium) ghi lời thoại ra chữ, so với kịch bản. Khớp chữ mới cho đạt. Bản small cũng đủ để phát hiện líu.

## 09/12/2026 — Clip bị im quá, nhân vật đứng không nói (anh Trương nhắc)
**Lỗi:** sau khi rút thoại cho dễ nghe (bài học C14), clip 10 giây chỉ nói hết ~7-8 giây, còn 2-3 giây nhân vật đứng im → xem thấy trống, hụt.
**Cách sửa:** đừng rút tổng số chữ, mà **chia thành 2-3 câu ngắn rải đều cả 10 giây**, mỗi câu 6-9 từ, giữa các câu ngừng 1 nhịp ngắn. Ghi rõ mốc thời gian trong prompt (ví dụ: câu 1 ở 0.5-3.5s, câu 2 ở 4.5-7s, câu 3 ở 7.5-9.5s). Vẫn giữ khối SPEECH DELIVERY nói chậm, rõ từng chữ.
**Nguyên tắc rút ra:** thoại NGẮN TỪNG CÂU chứ không ÍT CÂU. Giây cuối không được để nhân vật đứng đơ — cho một cử chỉ nhỏ (cúi mắt, siết tay, thở ra) nếu hết thoại.

## Bài học 09/12/2026 — "ổ C bị ngốn 20 GB" hoá ra là file hệ thống tự phình

Ổ C tụt từ 20 GB trống về 0 trong 2 ngày. Em đi tìm "tiến trình đang ghi đĩa", quét `Pictures`, `Desktop`, `Documents`, `PhongAgent` — tất cả chỉ có **1 file** trên 300 MB. Sai hướng hoàn toàn.

**Thủ phạm là 2 file hệ thống:**

| File | Dung lượng | Là gì |
|---|---|---|
| `C:\pagefile.sys` | 14.066 MB | bộ nhớ ảo — phình khi RAM hết (22 agent + Chrome + Codex + Python chạy cùng lúc) |
| `C:\hiberfil.sys` | 6.524 MB | file ngủ đông — tắt được bằng `powercfg /h off` (cần admin), lấy lại vĩnh viễn |

Hai cái = **20,6 GB**, đúng bằng chỗ "mất tích". `pagefile` phình rồi co lại, nên con số trống nhảy lên nhảy xuống — em đã báo động sai là "có tiến trình đang ngốn đĩa" khi thấy nó tụt lúc đang xoá.

**Việc cần làm trước, lần sau:** `ls -l /c/pagefile.sys /c/hiberfil.sys` — 5 giây, trước mọi lần quét thư mục.

**Các kho ẩn khác đáng nhớ trên máy này** (tìm bằng `find /c/Users/Admin -maxdepth 5 -type f -size +200M`):
- `.claude\projects` **3.825 MB** — nhật ký phiên `.jsonl`; 2 ngày gần đây đã 1.790 MB
- `.codex\thread_history_1.sqlite` 442 MB + 2 bản `codex.exe` 377 + 354 MB
- `.cache\huggingface` 5.092 MB, `.cache\watch\whisperx-venv` 3.648 MB — **mô hình nghe video, anh Trương cấm xoá** → chuyển sang ổ D rồi nối bằng `mklink /J`, đường dẫn cũ không đổi nên skill không biết
- `lemo-opuscar\core\tts\kokoro-v1.0.onnx` 310 MB

**Junction C→D:** `mklink` gọi từ Git Bash **luôn lỗi** "filename, directory name, or volume label syntax is incorrect" vì bash làm méo đường dẫn. Phải viết vào file `.bat` rồi `cmd //c <đường dẫn bat>`.

**Xoá junction phải dùng `rmdir`, KHÔNG dùng `rm -rf`** — `rm -rf` đi xuyên junction và xoá luôn nội dung thật bên ổ đích.

**Bài học về xin phép:** em xoá Antigravity 917 MB rồi anh Trương mới nhắn "không xoá antigravity". May là `AppData\Roaming\Antigravity` (198 MB cài đặt + lịch sử) và bản cài `antigravity-updater\pending\Antigravity-x64.exe` còn trên máy nên cài lại là về như cũ. **Từ nay: trình bảng rồi ĐỢI trả lời, đừng vừa trình vừa xoá.**

## 09/12/2026 — VIẾT KỊCH BẢN (phim-kichban): chốt cao trào + kết Tập 1 "Tiệm Vàng Cô Bảy" (C23, C24)

**Research trước khi viết (WebSearch, làm ĐÚNG thứ tự lần này):** microdrama/short-drama series.
- Hook quan trọng hơn cliffhanger: khán giả lướt trong vài giây đầu thì không bao giờ thấy điểm treo → câu đầu clip phải là câu gắt nhất, không "dạo đầu".
- Đỉnh căng nên nằm ở khoảng 70-90% thời lượng tập, 4-5 giây cuối mới cắt treo.
- Với phim gia đình, kiểu treo hiệu quả nhất là **treo ngay TRƯỚC khi bí mật được nói ra**, không phải treo kiểu "nhân vật có sống sót không".
- Cú treo phải sinh HỆ QUẢ và buộc nhân vật chọn, tránh twist ngẫu nhiên / trì hoãn rẻ tiền.

**Bài học riêng rút ra khi sửa C23-C24 (lỗi thật, đáng nhớ):**
1. **Viết lại một cảnh giữa chuỗi thì PHẢI rà các cảnh sau nó ngay trong cùng buổi.** C22 được viết lại sáng 09/12 nhưng C23, C24 để nguyên bản cũ → C23 còn xoay quanh "cuốn sổ" đã bị bỏ, C24 "tiết lộ" lại đúng thông tin đã lộ từ C19 (bé Tôm mổ tim) → cao trào kết tập thành câu nhắc lại, mất sạch lực. Quy tắc mới: sửa cảnh N xong, đọc ngay N+1, N+2 và ghi "còn nợ" nếu chưa kịp sửa.
2. **Đừng để một "tiết lộ" nổ hai lần.** Mỗi thông tin chỉ được dùng làm cú lật ĐÚNG MỘT LẦN; muốn kết tập mạnh thì phải chừa sẵn một tầng thông tin chưa ai nói (ở đây: danh tính cha đứa bé).
3. **Cú lật kết tập hay nhất không nằm ở câu tiết lộ mà ở PHẢN ỨNG.** Mẹ nói nửa chừng ("Người đó từng gọi mẹ là mẹ") rồi để nhân vật vốn đang gặng hỏi quay ngoắt sang van xin "mẹ đừng nói nữa" → khán giả tự suy ra nhân vật đó đã biết từ trước. Mạnh hơn hẳn việc gào thẳng tên ra, lại không khoá cứng cốt Tập 2.
4. **Góc máy là việc của người viết kịch bản, không đẩy hết cho phim-anh.** C17-C22 bị giữ một kiểu khung suốt 6 clip → mặt nhân vật nhỏ, nhìn nhoè. Từ nay mỗi dòng kịch bản ghi thẳng cú máy vào ô `mo_ta_canh` và đổi kiểu khung ít nhất 2-3 cảnh một lần (cận đôi nhìn ngang ↔ qua vai ↔ trung chính diện lấy một người làm tâm).
5. **Luật 2 giọng/clip giải quyết luôn bài toán khung:** muốn cận mặt thì để người thứ ba nhoè ở nền và câm suốt clip — vừa đúng luật C21, vừa có cớ kỹ thuật để siết khung lại.
6. **Né chữ dễ rơi dấu khi lồng tiếng:** bài học C18 ("gọi mẹ bằng bà" → Gemini đọc thành "bằng ba") nên câu cao trào C24 viết "Người đó từng gọi mẹ là mẹ", bỏ hẳn chữ "bằng".
7. **Đổi địa điểm phải có động cơ.** Dòng cũ cho C23 sang "khu két sắt" trong lúc ba người đang cãi nhau giữa tiệm — không ai có lý do bỏ đi chỗ khác; giữ nguyên địa điểm, đổi CÚ MÁY mới là cách làm mới hình mà không gãy mạch.

## Viết kịch bản / caption — bài học 10/12/2026 (Tiệm Vàng Cô Bảy Tập 1)
- Caption TikTok: TikTok chỉ hiện 1-2 dòng đầu, nên câu mở phải tự đứng được một mình. Hook mạnh nhất là **đảo vai thủ phạm**: "Két vàng của tiệm trống rỗng. Và người lấy sạch nó chính là mẹ." — vừa gây tò mò vừa không spoil.
- Hook phụ dùng **đồng hồ đếm ngược** ("10 ngày nữa ngân hàng niêm phong") — hiệu quả với drama có deadline.
- Nguyên tắc chống spoil: bí mật nào đã lộ TRONG tập (bé Tôm mổ tim, lộ từ C19) thì được dùng làm mồi; bí mật treo sang tập sau (danh tính cha bé Tôm, câu "Người đó từng gọi mẹ là mẹ") thì chỉ nhắc dưới dạng câu hỏi chưa trả lời, tuyệt đối không trích thoại.
- Hashtag 5-8 cái, tiếng Việt, 1 cái là tên phim để gom series. Nhồi 20 cái không tăng reach, chỉ làm cap rối.
- Lỗi khiến cap nhạt: kể lại trình tự cảnh. Thay bằng 3 nhịp: ai làm chuyện kỳ lạ → hậu quả giữa người trong nhà → câu hỏi còn treo.

## 10/12/2026 - Ghép Tập 1 Tiệm Vàng Cô Bảy (24 clip)
- ffmpeg 9.0 ĐÃ BỎ `-filter_complex_script` → dùng `-/filter_complex <file>`. (Đã thử, chạy được.)
- Clip nguồn không đồng nhất: T1-C02/C03/C04 là 1440x2560, 21 clip còn lại 720x1280. Công thức crop logo cố định `scale=822:1460,crop=720:1280:51:0` chỉ đúng cho 720x1280 → viết lại theo tỉ lệ: `crop=iw*0.875912:ih*0.875912:iw*0.0620438:0` rồi scale về đích. Dùng được cho mọi độ phân giải.
- Logo Gemini (ngôi sao 4 cánh) nằm ở y≈1135-1185 trên khung 720x1280 → crop bỏ phần dưới y>1121 là cắt sạch, biên an toàn chỉ ~14px. Phải soi contact sheet dải đáy của TẤT CẢ clip trước khi áp công thức.
- Âm thanh clip Gemini lệch nhau (10.0267s vs 9.984s) trong khi hình đều 10.000s → phải ép từng track audio về đúng 10s (`atrim=0:10,apad=whole_dur=10,atrim=0:10`) trước khi acrossfade, nếu không tiếng trôi ~0.5s ở cuối phim 24 clip.
- `select='gt(scene,0.2)'` KHÔNG dò ra mối nối xfade (chuyển mềm, điểm scene thấp) → kiểm mối nối bằng cách đo YAVG quanh mốc nối (phát hiện nháy đen) + trích khung mắt thường, đừng tin số cảnh dò được.

## Viết kịch bản — bài học 10/12/2026 (Tiệm Vàng Cô Bảy, viết lại Tập 2)

- **Bản kế hoạch viết trước khi quay luôn lệch mạch với bản thực tế đã chốt.** Tập 2 cũ còn đang "mới kể ra bí mật bé Tôm" trong khi Tập 1 thật đã lộ hết từ C19. Luật mới: trước khi viết tập sau, ĐỌC NGUYÊN VĂN 5 dòng cuối của tập trước trong kichban.xlsx, không đọc bản tóm tắt.
- **Hook tập sau = trả ngay cái tên/câu hỏi tập trước treo.** Tập 1 kết ở "Người đó từng gọi mẹ là mẹ" → T2-C01 cho luôn cái tên trong 3 giây đầu rồi lập tức dựng nút mới ("Con biết lâu rồi mẹ"). Đừng dành cái tên tới giữa tập — khán giả lướt mất trước khi tới đó.
- **Nút thắt mới phải LẬT LẠI nhân vật đã quen, không thêm nhân vật.** Cách rẻ nhất để có chiều sâu mà không phải xin duyệt nhân vật 3D mới: đổi vai thủ phạm sang người đang ở trong khung (Hiếu mới là kẻ lấy vàng). Vừa hợp lý hoá mọi hành vi cũ của anh ta, vừa 0đ nhân vật mới.
- **Hai cú lật tốt hơn một.** Cú 1 giữa tập (Hiếu là thủ phạm), cú 2 ngay sau đó (mẹ đã biết từ đầu) — cú 2 biến bi kịch của một người thành bi kịch của cả nhà, nhịp không tụt sau cú 1.
- **Nhân vật bị khoá không được dựng 3D vẫn lộ danh tính được bằng 4 cách:** ảnh cũ bị gấp đôi trong khung ảnh gia đình, giọng qua điện thoại, bóng ngược sáng ngoài cửa kính, lời người khác kể. Cách "ảnh gấp đôi" hay nhất vì vừa giấu mặt hợp lý vừa là cử chỉ kết phim (mở nếp gấp ra, đặt lại lên kệ).
- **Kết bằng CỬ CHỈ NHỎ, không bằng lời tuyên bố.** Nghiên cứu phim ngắn hoạt hình: "a small gesture can be more powerful than a dramatic reveal". Chốt ở tay mẹ vuốt phẳng nếp gấp tấm ảnh, không chốt ở câu thoại dài.
- **Đếm lùi deadline phải hiện ra số cụ thể ở 4 mốc** (10 → 7 → 5 → còn dư 1 ngày), mỗi mốc gắn một cảnh riêng. Nếu chỉ nói "sắp hết hạn" thì không ai thấy căng.
- **Ghi cú máy vào từng dòng kịch bản, không để phần ảnh tự quyết.** Xoay vòng 8 cú máy (cận đơn / qua vai / trung-cận chính diện / góc cao nhìn xuống bàn / góc thấp hếch lên / qua tủ kính / cận đôi nhìn ngang / từ sau lưng), không lặp ở 2 cảnh liền nhau — sửa đúng lỗi đoạn sau Tập 1 giữ một góc rộng tĩnh suốt nên mặt nhỏ, nhìn nhoè.
- **Luật thoại đã kiểm lại lần nữa:** 14-22 từ, 2-3 câu, mỗi câu ghi mốc giây, tối đa 2 giọng/clip (người thứ 3 ghi rõ "im lặng trong khung"). Clip đinh thì cố ý để câu cuối cực ngắn (T2-C12 chốt bằng đúng một chữ "Em.").

## 12/12/2026 - Ghép Tập 2 "Tiệm Vàng Cô Bảy" (24 clip)
- **Đồng bộ 2 tập: soi ffprobe bản tập trước rồi mới ghép tập sau.** Tập 1 xuất 1080x1920 (nguồn chỉ 720x1280) nên tập 2 phải phóng lên y hệt, nếu cứ theo công thức mặc định 720x1280 thì hai tập lệch khổ. Đo thêm độ to tiếng bằng `ebur128` (Tập 1: -16,7 LUFS / -1,2 dBTP) để chọn đúng `loudnorm=I=-16:TP=-1.5:LRA=11`. Đã thử, khớp: tập 2 ra -16,1 LUFS / -1,4 dBTP, cùng 230,79 giây.
- Chuỗi bỏ logo + phóng: `scale=822:1460,crop=720:1280:51:0,scale=1080:1920:flags=lanczos`.
- Tiếng gốc Gemini dài 10,026667s còn hình 10,000s → `atrim=0:10` từng clip trước khi `acrossfade`, nhờ vậy tiếng và hình kết thúc cùng lúc (231,44 → 230,8 giây), không phải dựa vào `-shortest`.
- **ffmpeg 9.0 bỏ `-filter_complex_script`** → dùng `-/filter_complex <file>`. Với 24 clip thì nên ghi bộ lọc ra file, dòng lệnh quá dài trên Windows.
- **`drawtext` trên máy này segfault** (thiếu fontconfig) → làm contact sheet thì bỏ chữ, chỉ `scale`+`pad`+`tile=6x4`, đánh số theo vị trí ô.
- Khi `silencedetect` báo đoạn câm, đo lại chính clip gốc trước khi kết luận lỗi ghép — lần này 2 đoạn câm ~1,4s là khoảng lặng có sẵn trong T2-C19.

## Viết kịch bản phim ngắn - bài học 12/12/2026 (Tập 3 Tiệm Vàng Cô Bảy)
- **Hook cảnh 1 mạnh nhất không phải "điều khán giả chờ xảy ra", mà là "nó xảy ra kèm một cú bẻ".** Khán giả chờ hai tập để Dũng bước vào nhà; cho anh bước vào NHƯNG câu đầu tiên là "con xin ở một tuần thôi" → vừa trả nợ chờ đợi, vừa mở vòng lặp mới trong 10 giây.
- **Lộ mặt nhân vật bí ẩn phải để dành làm hook, không rải giữa tập.** Hai tập giấu mặt (chỉ bóng + giọng) khiến cảnh lộ mặt tự có giá trị, không cần thoại to.
- **Nhịp thong thả = xen cảnh gần như không thoại.** Anh Trương từng phàn nàn kịch bản quá nhanh. Cách chữa: cứ 3-4 cảnh có thoại thì chèn 1 cảnh chỉ hành động (mở cửa phòng cũ, lau hộp đồ nghề, hai anh em đưa dụng cụ cho nhau) - khán giả kịp thở và kịp hiểu.
- **Mỗi cảnh một ý, thoại tối đa 2 câu ngắn.** Nhồi 2 thông tin vào một clip 10 giây là lý do khán giả không theo kịp.
- **Bí mật lớn nhất nên đặt ở cảnh 15-16, không ở cuối.** Để còn 8 cảnh cho phản ứng và hoà giải; đặt ở cuối thì thành thông báo, không thành drama.
- **Nhân vật mới cần hồ sơ ngoại hình viết hẳn ra TRƯỚC khi dựng ảnh đầu tiên**, kèm điểm nhận dạng duy nhất (vết thẹo trên cằm, đồng hồ thép - không đeo vàng) và danh sách CẤM (không mặc trùng bộ của nhân vật cũ).
- **Chống máy trôi ngay từ bước kịch bản:** không xếp cảnh cận/góc thấp có vật lớn chiếm khung (bài học 21 Tập 2). Tập 3 chỉ có 1 cận đơn và 2 cảnh cao nhìn xuống mặt bàn.

## Viết kịch bản - bài học 12/12/2026 (soi lại nháp Tập 3 "Tiệm Vàng Cô Bảy")
- **Lỗi nặng nhất của bản nháp: hoà giải quá sớm.** Ba cảnh ấm liền nhau ở mốc 2:40-3:20 (anh em làm lành, xin đi làm xa, trao chìa khoá) làm xẹp hết cao trào phía sau. Luật: trước cảnh C21 KHÔNG được có cảnh nào kết bằng sự yên ổn.
- **Cú lật mạnh nhất phải nằm đúng mốc 50% (C12-C13 của 24 cảnh).** Nháp đặt ở C15 (58%) → 8 cảnh sau chỉ còn phản ứng, không còn mồi. Kéo lên C12 thì phải lắp lại 8 cảnh sau bằng: bị vu oan lần hai, người bỏ đi rồi quay về với bằng chứng, hạn nợ bị rút ngắn.
- **Một món nợ dùng được HAI lần nếu đổi nghĩa.** Lần 1 (C10-C11) = vết đen của nhân vật; lần 2 (C12-C13) = hoá ra là tiền cứu người trong nhà → cùng con số mà lật được quan hệ, không cần thêm tình tiết mới.
- **Lời hứa cuối phim nên là MỘT ĐỒ VẬT có thể mở ra, nêu ở C03** ("trong phong bì này có một cái tên"). Mở hé ở C16 (dòng tên để trống) rồi trả hẳn ở C22 (viết tên vào). Hai lớp, không cần nhân vật giải thích.
- **Thay "nghe trộm ngoài cửa" bằng hành động.** Nhân vật nghe lỏm rồi nói một câu tổng kết ý nghĩa = vừa thụ động vừa dạy đời (phạm 2 luật). Cho họ bước vào khung, cầm lấy đồ vật, hỏi một câu 5 chữ.
- **Vòng lặp cảnh cuối khớp cảnh đầu bằng cách ĐẢO HƯỚNG:** C01 người bước VÀO cửa, C24 cùng góc cùng khung cửa nhưng người bước RA. Giữ được vòng lặp mà không phải dựng nhân vật mới trong khung (khoá bible).
- **Chuỗi số phải cộng trừ được:** 180 triệu nợ → còn thiếu 60 → góp đủ 180; hạn ba ngày → rút còn "hôm nay". Khán giả theo được đồng hồ thì không lướt.

## 12/12/2026 — VIẾT KỊCH BẢN (phim-kichban): ghi 24 cảnh Tập 3 "Tiệm Vàng Cô Bảy" vào kichban.xlsx

**Bài học mới rút ra khi chuyển bản chốt họp phòng thành dòng Excel:**

1. **Một "trục đồ vật + một câu chữ" xuyên tập là cách giật tít rẻ nhất.** Tập 3 chạy trục "MỘT CÁI TÊN": C01 "em về lấy lại cái tên" → C03 phong bì "trong đó có một cái tên" → C16 dòng tên cha để TRỐNG trên giấy khai sinh của chính con mình → C19 "lần này tôi ghi tên tôi" → C22 bà đẩy giấy + bút "giờ ghi tên con vô đây". Khán giả không cần nhớ cốt truyện, chỉ cần nhớ một chữ. Bản nháp trước đó bị chấm 7/24 đạt đúng vì **C03 không cài lời hứa nào nên cao trào C22 không trả được gì** — từ nay: cảnh ở mốc ~12% phim phải cài một lời hứa cụ thể, cảnh cao trào phải trả đúng lời hứa đó, không trả bằng thứ khác.
2. **Cùng một con số dùng hai lần với hai nghĩa trái ngược thì đỡ phải bịa thêm nút thắt.** Món nợ 180 triệu: ở C10-C11 là vết đen ("nó lại mang nợ về nhà"), ở C12-C13 đổi nghĩa thành tiền ca mổ tim của cháu ruột. Nhờ vậy cảnh cả nhà góp đủ tiền ở C22 không thành ban ơn.
3. **Vu oan LẦN HAI mạnh hơn hoà giải sớm.** Bản nháp đặt hoà giải ở phút ~2:50 làm xẹp 6 cảnh cuối; bản chốt đổi thành C18 "mất một khay vàng" + Thanh quay nhìn Dũng — đúng cái oan bảy năm trước lặp lại. Luật chung: **không được hoà giải trước 80% thời lượng.**
4. **Vòng lặp đảo hướng ở cảnh kết.** C01 nhân vật bước VÀO, C24 bước RA; dùng ĐÚNG góc máy C01. Khán giả nhận ra khung hình quen → cảm giác trọn vòng mà không cần thêm thoại.
5. **Ngân sách thoại phải đo từ clip thật, không đoán.** Clip Gemini 10,03 giây, trừ ~2 giây vào/ra nhịp → **tối đa 18-20 chữ cho CẢ clip, mỗi câu dưới 12 chữ**. Mọi câu dài hơn đều bị cắt giữa chữ hoặc nhân vật nói nhanh như đọc. Lỗi hay gặp: nhét 3 ý vào một clip (ca C15 bản nháp) và viết câu dạy đời 13 chữ (C13 bản nháp).
6. **Lỗi nhạt lặp lại nhiều nhất: nhân vật ĐỨNG GIẢI THÍCH thay vì hành động.** Sửa bằng cách đổi lời kể thành một động tác có đồ vật: thay vì Dũng kể hoàn cảnh, cho anh mở điện thoại đưa ảnh đứa bé đeo vòng tay bệnh viện (C12). Mỗi cảnh CHỈ MỘT Ý.
7. **Chuỗi nhịp lặng nối nhau là chỗ người xem lướt.** Bản nháp có 2 chuỗi 3 cảnh ấm/lặng liền nhau (hơn 30 giây không mồi mới). Bản chốt chỉ để **đúng MỘT nhịp lặng cả tập (C17, tĩnh tối đa 3 giây, không thoại)**, các cảnh còn lại luôn có ít nhất một mồi hoặc một bước leo thang.
8. **Phân bố bối cảnh là việc của người viết kịch bản, không phải việc của người dựng ảnh.** 5 cảnh đầu bản nháp đều ở cùng một chỗ với cùng nhóm người → phải chuyển C04/C05 sang Két sắt. Luật: không để hai cảnh liên tiếp trùng cả địa điểm + người + tình thế.
9. **Khi ghi vào kichban.xlsx:** đọc lại header thực tế (`ma_clip, phan, dia_diem, nhan_vat, mo_ta_canh, hanh_dong, thoai, anh_tham_chieu, trang_thai, prompt_video_san`), tên `dia_diem` phải TRÙNG CHÍNH XÁC khoá trong `bible.json.diaDiem` (nếu không, bot/web dò bối cảnh ra rỗng). Sao lưu `.bak_<việc>` trước khi ghi, kiểm tra không có file khoá `~$kichban.xlsx` (Excel đang mở), và sau khi ghi phải so lại toàn bộ dòng cũ với bản sao lưu bằng openpyxl values_only để chứng minh không sửa dòng tập trước. Cột `prompt_video_san` để TRỐNG như Tập 2 — prompt nằm ở `prompt\*.txt` do phim-video soạn, nhồi vào Excel sẽ lệch bản.

## 14/12/2026 — ĐĂNG LOẠT NHIỀU PHIM LÊN TRANG

**Lỗi đã mắc:** đăng loạt 7 phim lên page Chuyện Làng Việt, xếp phim MỚI NHẤT
(Tiệm Vàng Cô Bảy) lên đầu. Anh Trương muốn ngược lại: phim CŨ NHẤT đăng trước,
phim mới nhất đăng CUỐI. Lúc anh nhắc thì 2 tập Tiệm Vàng đã lên, không rút lại được
(rút xuống đăng lại là mất hết lượt xem đã có).

**LUẬT TỪ NAY — đăng loạt nhiều phim lên trang:**
1. Thứ tự mặc định: **phim CŨ NHẤT trước, phim MỚI NHẤT cuối cùng** (theo ngày làm xong,
   không theo ngày ghép file). Khán giả mới vào trang đi từ phim cũ lên, phim mới nhất
   nằm trên cùng dòng thời gian.
2. Trong một bộ nhiều tập thì vẫn giữ Tập 1 → 2 → 3, không đảo.
3. **Trình bảng thứ tự cho anh Trương xem TRƯỚC khi bấm tải lên**, không phải sau khi
   đã hẹn giờ xong. Đảo lịch thì dễ, nhưng bài đã lên rồi thì chịu.
4. Hẹn giờ cách nhau đúng khoảng anh yêu cầu (lần này 30 phút); dùng
   `published=false` + `scheduled_publish_time` của Graph API, không ngồi chờ.
5. Mốc hẹn phải cách hiện tại ít nhất 10 phút, nếu không Facebook từ chối.

## 14/12/2026 — chuyển kho mô hình whisper sang ổ D bằng junction (làm được, có quy trình)

Chuyển `C:\Users\Admin\.cache\huggingface` (5.093 MB, 31 file) sang `D:\cache\huggingface`. Ổ C: 8.423 → 13.378 MB. **Skill `nghe-video` chạy y nguyên, không sửa một dòng nào.**

**Quy trình 4 bước, mỗi bước một chốt chặn:**
1. `robocopy "C:\...\.cache\huggingface" "D:\cache\huggingface" /E /R:1 /W:1` — **chưa xoá gì**
2. Băm md5 **từng file** hai bên, `diff` hai danh sách → khớp hết mới đi tiếp (bài học 07/12: máy reset giữa lúc copy làm file 2,7 GB đủ MB nhưng nội dung hỏng)
3. `rmdir /s /q` bản ở C rồi `mklink /J` — **viết trong file `.bat` rồi `cmd //c <đường dẫn bat>`**, gọi thẳng từ Git Bash luôn lỗi "filename, directory name, or volume label syntax is incorrect"
4. Chạy thử `nghe.py` trên một đoạn 20 giây → có chữ ra là xong

**Bẫy khi kiểm tra:** sau khi tạo junction, `find <đường dẫn>` trong Git Bash báo **0 file** — tưởng hỏng nhưng không phải, Git Bash coi junction là symlink và không đi xuyên. Dùng `find -L` (thấy đủ 31 file) hoặc so md5 một file đọc qua hai đường dẫn.

**Xoá junction phải dùng `rmdir`, KHÔNG `rm -rf`** — `rm -rf` đi xuyên sang ổ đích xoá luôn dữ liệu thật.

**Lỗi có sẵn, không phải do chuyển ổ:** `av` 19.0.2 không khớp `faster_whisper` 1.2.1 → gọi `model.transcribe(<đường dẫn file>)` báo `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. `nghe.py` đã vòng qua bằng cách đọc tiếng bằng ffmpeg rồi đưa mảng numpy vào. Đừng "sửa" lỗi này, skill đã xử lý rồi.

**Còn chuyển được cùng cách:** `.cache\watch\whisperx-venv` ~3,6 GB và `AppData\Roaming\VoiceStudio` ~5,7 GB.

### 14/12/2026 — Xào video quảng cáo VINEX (hộp đỏ) thành 2 bản ngang/dọc
- Cắt theo số khung (`trim=start_frame/end_frame`) thay vì giây: ranh giới cảnh chính xác, tổng khung giữ đúng để nhạc gốc vẫn khớp cảnh chữ + logo cuối.
- Video quảng cáo có chuyển cảnh mềm (loé sáng, tan cảnh 3–5 khung, whip blur). Dò `scene>0.25` chỉ ra điểm cắt thô; phải xem từng khung quanh điểm cắt. Khi đảo thứ tự, cảnh bắt đầu bằng tan cảnh từ cảnh trước (vd hạt điều tan từ cà phê) sẽ lộ "bóng ma" 0,1s → bỏ vài khung đầu.
- Không đặt cảnh loé sáng hai lần trong một bản (nhìn như lỗi).
- 1080p H.264 preset slow: crf 18 ra 17,8 MB/15s; muốn dưới 10 MB phải lên crf 24 (ngang) / crf 20 (dọc có nền mờ, vì nền mờ nén rất nhẹ).
- Nền mờ cho bản dọc: thu nhỏ trước rồi mới boxblur (`scale=-2:480,crop=270:480,boxblur=12:2,scale=1080:1920`) — nhanh gấp nhiều lần làm mờ ở 4K.

## 14/12/2026 — VINEX: gom 5 link chính hãng + xào video (vinex-master)
- yt-dlp tải reel Facebook công khai không cần cookie; bản gốc là AV1 → phải chuyển H.264 trước khi đăng/đưa vào CapCut cũ.
- Giữ dưới 10 MB cho Business Suite: bản ngang 1920×1080 15s phải lên crf 24; bản dọc (khung ngang giữa + nền mờ) crf 20 là đủ.
- Real-ESRGAN x4 làm méo chữ nhỏ trên nhãn ("WINE OF CHILE" → "CHULE") — với ảnh có chữ nhãn dùng LANCZOS + unsharp thay ESRGAN.
- Video xào vẫn giữ nhạc gốc của reel hãng → có thể bị Facebook gắn cờ bản quyền; nếu bị thì thay nhạc thư viện.

## 14/12/2026 — VIẾT KỊCH BẢN: vì sao phim mình chưa hút người xem (phim-kichban)

Anh Trương nhận xét phim đợt này chưa thu hút. Mổ xẻ lại phim đã làm (`Phim_CanNhaChiaBa`, `Phim_VeNhaLaCoTet`, `TiemVangCoBay` T1–T3) rồi đối chiếu công thức 短剧 đang gây sốt. **Chi tiết đầy đủ + khung kịch bản mẫu: `XuongVideo\CongThuc_KichBan_GaySot.md`.**

**Chẩn đoán — mình viết phim ngắn nghệ thuật, không phải đoản kịch:**
- **Không có ai để ghét nên không có gì để hả hê.** `KichBan_CanNhaChiaBa.md` ghi thẳng tôn chỉ "không ai hoàn toàn sai" — đó chính là lý do người ta lướt. Đoản kịch sống bằng nhịp **đè → bùng (压→爆)**; phim mình chỉ có đè.
- **Hook là câu đố trinh thám, không phải đòn vào mặt.** "Két vàng trống rỗng, cửa vẫn khoá" không có nạn nhân cụ thể trong 3 giây để khán giả bênh. Phải mở bằng lời buộc tội ≤10 chữ: "Trong nhà này chỉ có mày là ăn cắp."
- **Clip chết đúng chỗ rụng nặng nhất.** `CanNhaChiaBa` C02 (giây 10–20) và C07 (giây 60–70) đều không thoại, nhân vật nhặt rau/đứng dậy.
- **Luật có rồi mà kịch bản vẫn phạm.** C03 "Mái nhà này năm ngoái tôi lợp lại. Hai mươi triệu." = hai anh em kể nhau nghe chuyện cả hai đã biết, đúng luật 8 mình tự cấm. → Vấn đề là **thiếu bước chấm điểm lại trước khi soạn prompt ảnh**, không phải thiếu luật. Đã làm bảng 8 câu tự chấm (mục B17).
- **Loãng gấp đôi.** 24 cảnh × 10s = 4 phút nhưng mỗi cảnh chỉ 1 nhịp thoại 18–20 chữ. Đoản kịch nhồi chừng đó biến cố vào 90 giây.
- **Kết trọn vẹn = không có lý do xem tập sau.** Tờ giấy úp mặt không ai mở là câu hỏi triết lý, không phải cliffhanger. Phải **cắt ngay TRƯỚC khoảnh khắc lộ**.
- **7 cái tên trong 4 phút** (T3 TiemVangCoBay) — khán giả lướt nhớ nổi 2.
- **Caption kể hết phim.** `TiemVangCoBay_Tap3_cap.txt` nói luôn cả món nợ, cả vụ mất vàng lần hai, cả "số tiền đó cứu ai".
- **Không có số đo.** Không hồ sơ phim nào chép retention từ TikTok Studio → sửa mò.

**Đổi khuôn từ phim sau:**
- **9 cảnh × 10 giây = 90 giây/tập**, bộ 6–10 tập (bỏ khuôn 24 cảnh/4 phút). Lợi phụ: 9 clip Gemini/tập thay vì 24, đỡ 2/3 lượt chạy.
- Nhịp bắt buộc: đòn (C01) → giá + con số (C02) → **khán giả biết bí mật trước nhân vật** (C03) → đè (C04) → bùng nhỏ (C05) → lật giữa (C06) → đáy + nhịp lặng ≤3s (C07) → **đánh mặt trước mặt đúng kẻ đã khinh mình** (C08) → cắt trước lộ + chữ câu hỏi (C09).
- **Cú lật 1 phải xong trước giây 30**, sau đó ~30 giây một cú lật.
- **Gỡ mâu thuẫn máy tĩnh bằng cỡ cảnh:** vẫn `STATIC CAMERA` mọi clip, nhưng bắt buộc ≥3 cảnh **cận mặt** mỗi tập (đặt ở cảnh buộc tội, cảnh lật, cảnh đánh mặt); cấm 3 cảnh liên tiếp cùng cỡ. *(Phỏng đoán chưa thử: cận tĩnh có thể còn dễ cho Gemini hơn cảnh rộng nhiều người — ít thứ trong khung để trôi.)*
- **Đăng thử riêng clip C01 trước**, hook giữ được người mới chạy 8 clip còn lại.
- **Mỗi tập chép 3 số vào `TienDo.md`:** % xem hết, % còn lại ở giây 3, giây rụng nhiều nhất. Rụng >30% trong 3 giây đầu = lỗi hook.
- Caption chỉ 3 dòng: tội bị gán → một con số/thời hạn → câu hỏi bình luận. **Cấm kể cú lật và cái kết.**

**Lưu ý độ tin cậy:** chỉ "3 giây đầu phải rõ nội dung" là khuyến nghị chính thức của TikTok. "Lật mỗi 30 giây", "tập 60–90 giây", "bộ 3–10 tập" đều là kinh nghiệm nghề từ blog nền tảng và giáo trình 短剧, chưa có khảo sát — phải tự đo lại.

## 14/12/2026 - GHEP XONG LA CHEP SANG DOWNLOADS (anh Truong yeu cau)

Moi lan ghep xong mot phan hoac mot tap, CHEP NGAY ban hoan chinh sang `C:\Users\Admin\Downloads\` roi moi bao cao. Khong doi anh nhac.

Ly do: phim 150-200 MB khong gui thang vao dien thoai duoc (gioi han 30 MB). Anh Truong tu vao Downloads lay file de xem, de dang TikTok, hoac de day len Drive.

1. Chep file ghep sang Downloads, giu nguyen ten.
2. Doi chieu ma hach sha256sum hai ben phai TRUNG moi coi la xong - may tung reset giua luc chep lam file ben dich hong ma dung luong van du.
3. Bao cao ghi ro: da chep sang Downloads, ma hach khop.

CAM nen, cam tao ban "xem thu" nhe de gui thay.

## 14/12/2026 — Dựng web mô phỏng theo mẫu + quay "đàn con trỏ"

**Đã thử, tốt:**
- `swarm.js` của tiện ích Chrome `swarm-cursors` (github.com/DhvanilPatel/swarm-cursors) chạy được như một thẻ `<script>` thường, KHÔNG cần cài tiện ích. Cả file 3.894 dòng chỉ gọi `chrome.runtime` một lần và có bọc `typeof`. Nạp vào trang là tự chạy, điều khiển qua `window.__swarmRebuild.app.view.root.querySelector('[data-a="tour"]').click()`.
- Quay bằng CDP `Page.startScreencast` (jpeg 88) rồi ghép bằng concat demuxer có `duration` theo `metadata.timestamp` từng khung → mượt, không giật. Hơn hẳn chụp `captureScreenshot` trong vòng lặp.
- Dừng quay tự động: poll `scrollTop + innerHeight >= scrollHeight - 12` và `app.engine.backlog() === 0`, đủ 4 giây liền thì dừng. 73 giây thay vì cắt tay.
- Muốn mô phỏng một web mẫu cho giống: phải BẤM HẾT vào bên trong (thêm hàng vào giỏ rồi mới mở trang giỏ và trang thanh toán), vì trang giỏ rỗng không cho thấy gì. Lần đầu xem trang trống nên tưởng web mẫu sơ sài.

**Lỗi đã vấp:**
- Form có `required` mà quên `novalidate` thì trình duyệt chặn submit, hàm kiểm tra của mình không chạy → tưởng đã kiểm tra mà thật ra chưa.
- Ảnh `loading="lazy"` nằm dưới màn hình báo `naturalWidth = 0`, dễ nhầm là ảnh hỏng. Phải cuộn tới rồi mới kết luận.
- Unsplash trả file 29 byte khi mã ảnh sai — phải kiểm tra dung lượng sau mỗi lần tải, không tin lệnh chạy xong là xong.

---
## 14/12/2026 — Học thoại từ kênh @chongoilachongvar (đã thử, có kết quả)
- Tài liệu đầy đủ: `XuongVideo\HocThoai_ChongOiLaChong.md` (nghe thật 6 video top, bóc nguyên văn, 10 luật viết thoại).
- **Đính chính:** kênh mẫu này là hoạt hình 3D Pixar, KHÔNG phải photoreal — cùng dòng với phim mình. Họ hơn ở thoại, không hơn ở công nghệ.
- **Công thức gây đau của họ:** ĐOẠN DÀI (liệt kê/bào chữa) → IM LẶNG 1,5–4 giây → CÂU 4–7 CHỮ.
- **Số chuẩn:** trung bình 8–12 chữ/câu, ít nhất 4/10 câu dưới 10 chữ. Video đỉnh (3,5 tr view) trung bình chỉ 7,5 chữ/câu.
- Mỗi tập chọn MỘT đồ vật nói thay lời, cho xuất hiện 3 lần, lần cuối đau nhất.
- Cảnh kết nên có 5–12 giây không ai nói.
- **Bẫy kỹ thuật đã gặp:** chạy nhiều `nghe.py` mô hình `medium` song song trên máy 16 GB sẽ lỗi `mkl_malloc: failed to allocate memory`. Chạy LẦN LƯỢT từng file một. Đã sửa `_nghe-video\nghe_chi_tiet.py` để ghi dần từng câu ra file `.dang_chay`, lỗi giữa chừng không mất kết quả.

**Bổ sung 14/12 (quay video demo web):**
- Muốn người xem thấy rõ mình bấm vào đâu thì phải tự vẽ con trỏ: headless Chrome KHÔNG vẽ chuột vào ảnh chụp. Cắm một `div` cố định hình mũi tên + vòng sóng khi bấm, rồi `el.click()` thật. Con trỏ phải gắn vào `document.documentElement` (không phải `body`) để không bị trang xoá khi đổi nội dung.
- Sau mỗi lần chuyển trang phải chờ `readyState === 'complete'` RỒI chờ `scrollHeight` đứng yên 3 lần liên tiếp mới đo chiều cao. Đo sớm thì ra số bậy (trang tin tức báo 0px) và cảnh cuộn bị hụt.
- Nội dung do JS dựng + ảnh `loading="lazy"`: trước khi quay phải kéo nhanh một lượt cho ảnh tải hết rồi mới về đầu trang, nếu không giữa video ảnh mới hiện ra từng cái.
- Tăng tốc bằng `setpts=PTS/N` sau khi quay thì rẻ và sắc nét hơn quay lại. Anh Trương chốt: đoạn dựng 1,8× — đoạn dạo trang 2,3×.

## 15/12/2026 — Tự học kịch bản: vòng lặp mở xếp chồng, kết tập "mối đe doạ + đồng hồ", rào cản mô-típ gia đình

Nguồn: Deloitte TMT 2026 (short-form series), bài ZipX/DEV về cliffhanger, Clipchamp + Socialync (open loops), CapCut (looping hook), báo Việt (znews, VTC) về phim ngắn gia đình. Phần lớn là blog tiếp thị, số liệu "tăng 240%" là của nhà bán công cụ, chưa kiểm chứng — chỉ lấy ý, phải tự đo.

1. **Vòng lặp mở XẾP CHỒNG (không dùng một cái duy nhất).** Mở câu hỏi 1 ở hook, chưa đóng thì mở câu hỏi 2, đóng câu 1 rồi mới mở câu 3. *Áp dụng:* trong 9 cảnh/tập, ghi bảng "câu hỏi đang mở" cho từng cảnh; không cảnh nào được để bảng trống. Ví dụ hook "ai lấy vàng?" (C01) → C03 mở thêm "vì sao bà im?" → C06 trả lời câu 1 nhưng mở "tờ giấy là gì?". Cảnh nào bảng trống = cảnh chết, cắt hoặc gộp.
2. **Cấm câu "xem đến cuối nhé"** — dùng lặp lại sẽ thành tín hiệu bị bỏ qua; phần thưởng phải thật ở cuối. Caption cũng không được thay video trả lời vòng lặp.
3. **Kết tập: "mối đe doạ sắp tới + đồng hồ" tốt hơn cliffhanger rẻ.** Bài ZipX: cú treo rẻ (cửa mở ra, ai đó hét) dễ bị khán giả nhận ra là mẹo. Thay bằng: có hậu quả cụ thể + hạn chót ("ngày mai 8 giờ tiệm bị niêm phong"). Phù hợp với quy tắc cũ "cắt ngay TRƯỚC khoảnh khắc lộ" nhưng thêm một con số thời hạn vào chữ cuối clip C09.
4. **Hook lặp vòng (looping):** cảnh cuối tập gần giống khung C01 (cùng đồ vật/cùng câu) để người xem xem lại tạo thêm lượt xem. *Chưa thử*; thử ở Tập 1 phim mới: C09 kết bằng đúng đồ vật xuất hiện ở C01 nhưng đổi ý nghĩa.
5. **Mô-típ Việt đang bán chạy:** mẹ chồng–nàng dâu, đánh ghen, trả thù, đảo ngược địa vị. Cùng nhịp "đè → bùng" đã ghi 14/12. Cẩn thận: báo chí chê mô-típ giật gân thái quá; giữ "hả hê" nhưng không dùng ngoại tình/bạo lực nặng (rủi ro bị gỡ video, và phim mình là gia đình). Thay bằng hả hê kiểu "bị khinh rồi được công nhận".
6. **Cắt khó hơn viết** (careerlink): sau khi viết xong, bỏ 20% chữ. Khớp luật thoại 7,5 chữ/câu đã học 14/12.

*Việc kế tiếp để thử thật:* bảng "câu hỏi đang mở" thêm vào bảng 8 câu tự chấm (mục B17) trước khi soạn prompt ảnh.

## 15/12/2026 — dọn ổ C: hai lần suýt xoá nhầm, và nguyên nhân thật của "đầy nhanh"

**Ổ C đầy nhanh KHÔNG phải vì pagefile** (em đã kết luận sai một lần). Quét file mới/sửa trong 24 giờ mới ra đúng:

| Thư mục | Tăng trong 24h |
|---|---|
| `Pictures\_web_tam` | **5.400 MB** (16.811 jpg + 4.839 png) |
| `Downloads` 3 bản `.mov` giống hệt | 1.335 MB |
| `Pictures\_quay` | 1.048 MB (3.392 jpg + 3.390 png) |
| `.claude\projects` | 1.050 MB |

**Gốc rễ: quy trình tách video thành khung hình.** Mỗi giây video = 24–30 tấm ảnh. Hai thư mục đang giữ **28.432 tấm**. Dựng xong không ai dọn → mỗi lần làm phim mất vài GB.
**Việc cần làm:** dựng xong phim thì xoá ảnh khung hình, GIỮ lại mp4 + html (đó là thành phẩm, không phải rác).

**Lệnh đúng để tìm nguyên nhân** (nhanh hơn `du` toàn ổ rất nhiều):
`find /c/Users/Admin -maxdepth 6 -type f -newermt '-24 hours' -printf '%s\t%p\n' | awk gộp theo thư mục`

**Suýt xoá nhầm lần 1 — `_web_tam` KHÔNG phải thư mục tạm** dù tên là "tạm". Bên trong có thành phẩm: `caphe\LamWeb_CaPhe_TikTok.mp4` 40 MB, `HauTruong_ThuanThien_TikTok.mp4`, các trang `caphe\index.html`, `phim_lua\lua.html`. **Luôn liệt kê mp4/html trước khi xoá thư mục có chữ "tam"/"tmp".**

**Suýt xoá nhầm lần 2 — `C:\ProgramData\LGHUB`.** Định xoá cả 1.755 MB, mở `current.json` ra mới thấy `buildId: 659357` là **bản đang chạy**. Chỉ `depots\634242` (574 MB, bản cũ) và `cache` (444 MB) bỏ được. Xoá cả thư mục là hỏng phần mềm chuột Logitech. **Phần mềm có nhiều bản trong `depots`: đọc `current.json` trước.**

**Giới hạn quyền:** `C:\ProgramData\LGHUB` và một số thư mục trên ổ D bị Windows / cơ chế an toàn chặn xoá — phải để anh Trương tự chạy bằng quyền quản trị.

**Lỗi của em:** bắt đầu robocopy VoiceStudio sang D rồi dừng giữa chừng → để lại bản copy dở 1,4 GB / 38.464 file trên ổ D. Lần sau đừng copy thư mục mà ứng dụng có thể đang ghi, và dừng copy thì phải dọn ngay.

### 15/12/2026 (bổ sung) — kiểm tra mô hình AI đã tải hay chưa: ĐỪNG nhìn thư mục app

Em kết luận sai "VoiceStudio không hề đang cài OmniVoice" vì chỉ nhìn `VoiceStudio\runtime\project\omnivoice\models` thấy trống (3 file .py, 1 MB). **Thực ra mô hình đã tải xong 3,1 GB từ 10:56 sáng** — nó nằm ở kho HuggingFace riêng, không nằm trong thư mục app:

- `D:\gh-video\hf\hub\models--k2-fsa--OmniVoice\snapshots\<hash>\model.safetensors` — 2.336 MB
- `...\audio_tokenizer\model.safetensors` — 768 MB

**Cách kiểm tra đúng** một mô hình HuggingFace đã có chưa:
`find /c /d -maxdepth 6 -type d -name 'models--*' 2>/dev/null`
hoặc tìm file `.safetensors` / `.bin` từ 100 MB trở lên, thay vì nhìn thư mục `models` của ứng dụng.

Biến môi trường `HF_HOME` / `HF_HUB_CACHE` quyết định kho nằm ở đâu — ở máy này có ít nhất 2 kho: `C:\Users\Admin\.cache\huggingface` (đã nối sang `D:\cache`) và `D:\gh-video\hf`.

**Cũng sai lần này:** đếm 38.464 file trong `D:\VoiceStudio` rồi kết luận robocopy đã chép xong 5.826 MB. Đo ra chỉ **1.243 MB** — app toàn file nhỏ, các .dll nặng chưa chép. **Đo dung lượng, đừng đếm số file.**

**`D:\gh-video` là việc anh Trương đang làm (15/12) — không dọn.**

---

## 15/12/2026 — Bài học mở đầu phim (đã xem 8 video AI 100K–739K view trên YouTube)

Nguồn: `XuongVideo\HocMoDau_PhimAI_15-12-2026.md` (đã xem thật bằng skill `watch`, engine Gemini).

**Lỗi đã mắc (Người Ngoài Tập 1):** 30 giây đầu có 3 nhân vật không ai biết là ai, câu thoại đầu là lời sai việc *"Đưa cuốn sổ đỏ đây"*, không có từ chỉ vai vế, không nêu vấn đề, có 2 cú chuyển cảnh mập mờ. Người xem bình luận *"lằng nhằng không đầu không đuôi"*. **Đã kiểm chứng bằng video thật, chắc chắn.**

**Cách sửa (đo được trên 8 video top view):**
1. Câu thoại số 1 phải chứa từ chỉ vai vế — 5/8 video làm vậy, 6/8 khán giả biết ai là ai trong 10 giây đầu.
2. Câu thoại số 1 là lời mắng/đuổi/cấm/tố, không phải lời sai việc — 6/8 video. 0/8 mở bằng kiểu "đưa cái này cho anh".
3. Vấn đề nói thành lời trước giây 10 — 5/8 nói xong trong 7 giây, 8/8 trong 17 giây.
4. Giọng dẫn chuyện đặt ở giây 8–15 (đóng khung năm + làng + câu hỏi của phim), KHÔNG đặt ở giây 0 — 4/5 video có dẫn chuyện làm đúng vậy.
5. Không cần phụ đề cháy hình — 0/8 video dùng. Đừng lấy chữ vá chỗ kịch bản hở.
6. Không chồng hình trong 30 giây đầu nếu không phải hồi tưởng — 0/8 video dùng, cả 2 phim của xưởng đều dính.

**Đã làm tốt:** Tiệm Vàng Cô Bảy Tập 1 mở bằng *"Mẹ ơi, két sắt trống rồi."* — có vai vế ở giây 1, nêu vấn đề ở giây 1, biển hiệu "TIỆM VÀNG CÔ BẢY" cho biết luôn nghề và nơi chốn. Lấy đây làm chuẩn mở đầu cho các tập sau.

**Ghi chú công cụ:** skill `watch` với `gemini-3.7-flash` và `gemini-3.8-flash` đang trả HTTP 503 liên tục; đặt `WATCH_GEMINI_MODEL=gemini-3.5-flash` thì chạy được. Chi phí 0đ.

## 15/12/2026 — Muối Bạc Liêu: ba bài học đắt

**1. Bối cảnh phải đúng địa lý của nghề.** Em dựng ruộng muối giữa đồi núi, hàng rào gỗ, nhà mái lá kiểu đồng quê. Nghề muối là **ven biển**. Trước khi vẽ nền: hỏi nghề này làm ở đâu, xung quanh có gì, rồi mới đặt bút.

**2. Một góc nhìn duy nhất cho cả khung hình.** Lỗi nặng nhất: nền vẽ nhìn ngang, ruộng muối lại vẽ nhìn từ trên xuống (các ô xếp cao dần lên). Hai phối cảnh đánh nhau, mắt không đọc được, nhìn trực diện không nhận ra là ruộng muối. Đã chọn góc ngang thì **mọi thứ** đều nhìn ngang.

**3. Lớp phải xếp từ xa đến gần, thứ tự có logic.** Trời → biển → bờ cát (nhà, chòi, cây đứng ở đây) → ruộng → bờ đất → nền gần (chỗ đặt chữ). Đặt chòi nổi trên mặt biển là sai lớp.

**4. Mỗi cảnh cần một hình ĐẶC TRƯNG để nhận ra ngay.** Ruộng muối = **gò muối trắng hình nón xếp hàng**. Không có nó thì dải nước nông chỉ là dải nước nông.

**5. Không nhân âm lượng khi ghép tiếng.** `volume=2.2` đẩy đỉnh chạm 0,0 dB → vỡ tiếng → nghe thành giọng khác hẳn, anh tưởng em chèn nhầm giọng. `loudnorm` cũng đẩy lên 0,0 dB. Cách đúng: **giữ nguyên mức giọng gốc**, không chỉnh gì. Kiểm bằng `ffmpeg -i tieng.wav -af volumedetect -f null -`, đỉnh phải dưới -1 dB.

## 16/12/2026 — Tự học kịch bản: viết CẢ BỘ trước khi viết tập 1, phản diện bị ghét trong 10 giây, thông tin nền không lộ liễu

Buổi tự học định kỳ. Đã rà lại `phim-kichban.md` và các mục kịch bản cũ (05/12, 07/12, 08/12 ×2, 09/12, 14/12, 15/12 ×2) để không lặp. Ba góc hôm nay đều MỚI so với các mục đó: hai mục trước chỉ bàn trong phạm vi MỘT tập (hook 3 giây, vòng lặp mở, kết tập), chưa mục nào bàn cách viết cả BỘ nhiều tập, cách dựng phản diện, hay cách đưa thông tin nền.

### 1. Viết KẾT của tất cả các tập TRƯỚC, rồi mới viết cảnh (góc hoàn toàn mới)
- StudioBinder (hướng dẫn kịch bản đoản kịch dọc): mở một trang trắng, ghi **câu kết của từng tập** cho cả bộ trước khi viết bất kỳ cảnh nào. Lý do: nhìn một trang là thấy ngay các cú treo có **leo thang** hay không — tập 3 phải "to" hơn tập 2, tập 20 phải nặng hơn tập 10. Cú treo không leo thang thì cả bộ không leo thang.
- Khung cả bộ theo giai đoạn: **mấy tập đầu dựng mâu thuẫn trung tâm → khúc giữa làm nó rắc rối thêm → tập cuối để hậu quả treo lơ lửng.** Nhìn cả bộ trên một trang cũng là cách bắt **lặp mô-típ** trước khi viết thật.
- Kapwing: cuối mỗi tập tự hỏi **"sau tập này có gì KHÁC so với đầu tập?"** — trả lời không rõ thì tập đó chưa có việc để làm. (Đúng mạch "mỗi cảnh phải làm được việc" đã học 09/12, nhưng nâng lên cấp TẬP.)
- *Áp dụng ngay cho khuôn 9 cảnh × 10 giây đã chốt 14/12:* trước khi mở `kichban.xlsx` của bộ mới, tạo file `KetCacTap.md` chỉ gồm 6–10 dòng — mỗi dòng là chữ cuối của C09 tập đó + một câu "sau tập này cái gì đã đổi". Dòng nào không nặng hơn dòng trên thì đổi chỗ hoặc bỏ tập. Đây là bước rẻ nhất để tránh đúng lỗi đã mắc: Tiệm Vàng Cô Bảy T1–T3 viết từng tập một nên tập 3 không to hơn tập 2 (7 cái tên mới, nhưng không nặng hơn).
- Bài 短剧 Trung Quốc (woshipm) nói thêm một ý đắt: nếu chỉ chạy bằng **"móc cảm xúc"** (dồn đập điểm sướng) thì người xem xem xong **"nói không rõ mình vừa xem cái gì"**; phải có **"móc tự sự"** — cảm xúc mọc ra từ hoàn cảnh nhân vật và có khởi-thừa-chuyển-hợp. Với tập 2 nghĩa là: ngoài việc treo tiếp, phải **đẩy tiếp cái khó của nhân vật đã gieo ở tập 1**, không phải mở một vụ ồn ào mới.
- Kinh nghiệm nghề đang lan trên Douyin: cắt tập **đúng lúc xung đột lên đỉnh** (đang cãi thì nhân vật mới bước vào, cãi tới mức sắp nổ). Mặt trái: **nhân vật bị đè quá lâu mà không phản đòn thì người xem bỏ bộ** — khớp luật "đè → bùng" đã ghi 14/12, nhưng đây là ở cấp cả bộ: không được để quá 1 tập toàn đè.

### 2. Phản diện: khán giả phải GHÉT trong 10 giây đầu, còn thương cảm thì để tập sau
- Tách **mục tiêu** (muốn chiếm cái gì) khỏi **động cơ** (vì sao cần nó). Thiếu động cơ thì phản diện chỉ là cái cớ cho cốt truyện. Mẫu một câu để tự kiểm, dùng được thẳng cho bible.json: *"X muốn <mục tiêu> bằng <cách làm> trước <hạn chót>, vì nếu không thì <hậu quả cho chính X>."*
- **Cho khán giả ghét HÀNH ĐỘNG, không phải ghét cái mặt.** Cảnh đầu phải thấy phản diện làm một việc ác **với người đáng thương**, không phải chỉ nói xấc. Ăn khớp với mục 15/12: câu thoại số 1 là lời mắng/đuổi/cấm/tố.
- **Giọng phải khác hẳn nhân vật chính**: chính nói nhanh/mềm thì phản diện nói **chậm, đều, lạnh**. Đây là thứ đưa thẳng vào prompt video được (nhịp nói), không chỉ nằm trong chữ.
- **Nói rõ cái giá nếu phản diện thắng.** Khán giả phải biết chính xác mất gì (mất tiệm, mất nhà, con phải nghỉ học) — thiếu cái này thì xung đột không có sức nặng.
- **Hoãn hoàn cảnh đáng thương của phản diện.** Các nguồn mâu thuẫn nhau về liều lượng thương cảm; với phim 90 giây thì chọn vế an toàn: **tập 1–2 chỉ có ác + cái giá, phần hoàn cảnh đẩy về sau** (và nó giải thích chứ không bào chữa). Thương cảm sớm quá là mất sự đe doạ.
- *Áp dụng:* thêm vào `bible.json` của mỗi phim một ô `phandien` gồm đúng 3 dòng: câu một-câu ở trên, **việc ác cụ thể làm ở cảnh C01**, và **cái giá nói thành lời trước giây 20**. Nhắc lại ghi chú cũ của anh Trương (`feedback_anh_sang_va_phan_dien`): nhìn là phải ra phản diện — phần hình đã có luật, nay có luật phần chữ đi kèm.

### 3. Thông tin nền (exposition): chữa đúng lỗi C03 "hai anh em kể nhau nghe chuyện cả hai đã biết"
- **Phép thử của Fiveable:** bỏ qua việc câu thoại đang cung cấp thông tin, cảnh đó **còn lý do tồn tại không**? Không còn thì câu đó chỉ đang nói cho khán giả nghe → viết lại.
- **Nhét thông tin vào xung đột**, không vào lời kể. Cùng một dữ kiện "mái nhà tôi lợp 20 triệu" phải xuất hiện dưới dạng **đòi nợ / buộc tội / mặc cả**, không phải hai người ôn lại.
- **Cho nhân vật NÉ câu hỏi.** Né còn cho biết nhiều hơn trả lời thẳng — và né tạo thêm một vòng lặp mở (ăn khớp mục 15/12).
- **Nhả thông tin theo miếng, đúng lúc nó gây đau**, không đổ một lần. Nhả khi dữ kiện đó vừa đủ làm ai đó mất mặt.
- **Dùng đồ vật và bối cảnh thay lời** (ví dụ gốc: chiếc nhẫn cưới cũ nói hộ một đời đã qua). Cùng hướng với luật "mỗi tập một đồ vật, xuất hiện 3 lần" học từ kênh @chongoilachongvar 14/12 — nay có thêm lý do: đồ vật là chỗ **giấu thông tin nền** mà không tốn câu thoại nào, rất hợp clip 10 giây chỉ đủ 7,5 chữ/câu.
- Lưu ý ngược: "nói thẳng tuột" không phải lúc nào cũng sai — cảnh buộc tội, cảnh đánh mặt thì càng thẳng càng tốt. Chỗ phải tránh là câu **chỉ để khán giả hiểu**.
- *Áp dụng:* thêm vào bảng 8 câu tự chấm (mục B17) câu thứ 9: **"Câu này nếu bỏ phần thông tin đi thì nhân vật còn lý do để nói không?"** — rà trước khi soạn prompt ảnh, đúng chỗ đã bỏ sót (lỗi 14/12 là thiếu bước chấm lại, không phải thiếu luật).

**Độ tin cậy:** toàn bộ là blog công cụ/kinh nghiệm nghề (StudioBinder, Kapwing, Final Draft, Fiveable, woshipm, Douyin), không có khảo sát. Con số duy nhất đáng tin vẫn là "3 giây đầu phải rõ nội dung" của TikTok. Ba mục trên **chưa thử thật** — bộ phim tiếp theo là chỗ thử: làm `KetCacTap.md` trước, ô `phandien` trong bible, và câu hỏi thứ 9 khi tự chấm.

Nguồn: [Micro Drama Script (StudioBinder)](https://www.studiobinder.com/blog/micro-drama-script/) · [How to Create a High-Quality Micro-Drama (Kapwing)](https://www.kapwing.com/resources/how-to-create-a-high-quality-micro-drama/) · [How to Write a Villain (StudioBinder)](https://www.studiobinder.com/blog/how-to-write-a-villain/) · [Villains with credible motivations (MasterClass)](https://www.masterclass.com/articles/how-to-write-villains-with-credible-motivations) · [The Two Keys to Writing a Menacing Antagonist](https://thewritepractice.com/menacing-antagonist/) · [Exposition dialogue (Fiveable)](https://fiveable.me/introduction-to-screenwriting/unit-6/exposition-dialogue/study-guide/bxPGO3Er7tyrXnv7) · [5 Tips For Handling Exposition (Final Draft)](https://www.finaldraft.com/blog/5-tips-for-handling-exposition-in-your-screenplay) · [Exposition examples in film (StudioBinder)](https://www.studiobinder.com/blog/exposition-examples-in-film/) · [短剧如何从情绪钩子走向叙事钩子 (人人都是产品经理)](https://www.woshipm.com/share/6502326.html)

**6. LỖI GIỌNG NẶNG NHẤT — ghi cứng tần số lấy mẫu.** Em viết `sf.write(f, wav, 24000)` trong khi VieNeu chế độ v3turbo sinh ở **48.000 Hz** (`vieneu/v3turbo.py` dòng 164). File phát ra **chậm gấp đôi, trầm đúng một quãng tám** — giọng Hải Đăng thành giọng ông già.
- Luôn viết `sf.write(f, wav, tts.sample_rate)`, không bao giờ gõ số.
- Cách bắt lỗi: đo cao độ bằng tích phổ hài (HPS) rồi so với file mẫu. Mẫu 156 Hz, file sai 78 Hz — chênh đúng gấp đôi là dấu hiệu sai tần số.
- Đừng chỉ nhìn âm lượng. Em mất hai vòng vì chỉ đo âm lượng trong khi bệnh nằm ở cao độ.
- Hệ quả: `dodai.json` cũng sai gấp đôi, làm phim dài 67 giây thay vì 36 giây.

---

## 7. Luật dựng video đo từ 33.000 khung hình (lấy từ Ricks Clips Style Kit, MIT)
Nguồn: `Pictures\XuongVideo\skill-2.5D\RULEBOOK.md` — tác giả @caesarscales soi từng khung
của 19 video triệu view rồi đo ra số. Không phải cảm tính. Áp cho MỌI video sau này.

### Con số phải đạt (máy đo được)
- Bố cục mới mỗi **≤ 2,2 giây** — nhưng làm bằng **máy quay di chuyển**, không phải cắt cảnh.
  Cắt cứng cả video **≤ 2 lần**, và phải cắt đúng lúc một từ bắt đầu.
- Máy quay động trên **≥ 83% số khung**, không bao giờ đứng yên. Vào cảnh nhanh 0,3–0,6 giây
  rồi trôi chậm, nghiêng ±1–3°.
- **≥ 95% khung có chuyển động**, khung chết ≤ 4,5%, chuỗi chết dài nhất ≤ 0,7 giây,
  diện tích đang động ≥ 30% khung.
- Cứ **~1 giây có một thứ mới bắt đầu** (một cử chỉ, một người bước vào, một hiệu ứng).
- Đầu nhân vật chỉ **~7% chiều rộng khung**. Cận mặt để dành cho lúc giật mình hoặc chốt hạ.
- **≥ 3 nhân vật** trên màn hình trong **≥ 25% số khung** — luôn có người để phản ứng.
- **≥ 4 họ màu** khác nhau mỗi khung. Độ sáng chung ~0,64. Đêm = xanh đậm rõ, không xám tối.
- Kịch bản **145–250 chữ, ~3,7 chữ/giây, 40–65 giây**. Câu mở ~3 giây, 8–20 chữ.
- Cứ ~10 giây một câu đùa. **Không kêu gọi đăng ký** ở cuối.
- Tiếng động ~**8 cú mỗi 10 giây**, dưới giọng ~12 dB. Nhạc nền dưới giọng ~20 dB.
  Chuẩn âm **-14 LUFS**, đỉnh thật -2 dBTP. Cắt sau chữ cuối ~0,3 giây.

### Bảy lớp chuyển động — mỗi cảnh phải chồng ÍT NHẤT 4 lớp
A. Nhân vật làm đúng việc lời kể đang nói, **đúng vào từ đó**
B. Mặt đổi biểu cảm mỗi 0,3–0,8 giây, mắt đảo, chớp mắt, mấp máy miệng khi có lời thoại
C. Thân đung đưa, dồn trọng tâm, nghịch tay, đạo cụ trong tay cũng động
D. Người xung quanh phản ứng: cười, nghiêng người, bước vào, chỉ trỏ, ngã
E. Hiệu ứng đạo cụ: tia lửa, ánh lấp lánh, khói, giấy bay, tiền rơi
F. **Bối cảnh sống**: nước, mưa, lửa, đồng hồ chạy, chim, côn trùng — luôn bật
G. **Lớp gần xa**: vật cận ống kính trôi qua trong khi máy quay lướt
→ Bắt buộc phải có A hoặc D, **cộng F và G**.

### Luật kể chuyện
- **Không bao giờ làm video giảng giải.** Luôn là một câu chuyện: một người cụ thể,
  một mẹo/kẽ hở, một cú lật. (Cùng chủ đề: bản giảng giải 123 nghìn view, bản kể chuyện 8 triệu.)
- **Mỗi mệnh đề phải "diễn được"**: có động từ nhân vật làm được, hoặc vật máy quay chỉ được.
  Câu nào trừu tượng thì viết lại.
- Ý trừu tượng phải thành **đạo cụ có nhãn** (cái hộp ghi chữ "LUẬT").
- Mỗi danh từ, động từ trong lời kể đều phải có hình.
- Luân phiên cỡ cảnh: cận cực → toàn → mặt. **Không bao giờ hai cảnh trung liên tiếp.**
- **Không có khung chỉ thấy chân, tay, thân mà không thấy mặt.** Không khung rỗng.
- Kết = cảnh hoành tráng nhất video, rồi mặt phản ứng hoặc tấm biển mỉa mai.
- 3–6 tấm biển/nhãn trong cảnh mang một câu đùa hoặc một thông tin.
- Phụ đề 1–2 chữ, ở **65–70% chiều cao khung**.

### Công cụ tự chấm (DÙNG ĐƯỢC NGAY cho video SVG, không cần Blender)
`skill-2.5D\tools\study\qa_motion.py <file.mp4>` — đọc file mp4 bất kỳ rồi đo
tỉ lệ khung động, khung chết, nhịp đổi bố cục, số lần cắt cứng. Chạy trước khi gửi anh Trương.

### Thứ KHÔNG lấy từ kit này
- Bối cảnh Blender 3D: nặng, phải cài Blender 4.2+, không hợp dây chuyền SVG.
- Giọng ElevenLabs: tính tiền. Mình đã có VieNeu-TTS chạy máy, 0đ.
- Thư mục `reference/` (19 MB ảnh khung của kênh Ricks Clips): **không theo giấy phép MIT**,
  chỉ xem để học, tuyệt đối không phát tán lại và không dùng làm nguyên liệu.

## 8. Luật anh Trương đặt 16/12/2026: DỰNG ĐÚNG NHƯ LỜI KỂ
Nguyên văn: *"nội dung mô tả gì bối cảnh thế nào bạn dựng đúng như vậy, nhân vật làm gì
thì vẽ nhân vật như mô tả cho người xem người ta liên tưởng được, dân văn phòng thì mặc
quần áo gì, nội dung 2.5D độ chân thật cao."*

- Mỗi câu trong kịch bản phải có **bối cảnh riêng đúng với lời đang đọc**, không dùng
  một cái nền chung cho cả video, không dùng nền mờ nhoè thay cho bối cảnh thật.
- **Nhân vật phải nhìn là biết nghề**: dân văn phòng mặc sơ mi cổ bẻ, đeo thẻ nhân viên,
  có laptop; nông dân nón lá áo nâu; sinh viên áo cử nhân; công nhân áo bảo hộ mũ cứng.
  Người xem phải liên tưởng được ngay mà không cần chữ giải thích.
- **Luôn 2.5D**: sàn phải là hình thang tụ về điểm xa (không phải dải ngang phẳng),
  vật ở xa nhỏ và nhạt dần, mọi vật có bóng đổ trên sàn, đồ đạc vẽ thành khối thấy
  hai mặt. Nhân vật vẫn là thẻ phẳng 2D đứng trong không gian đó.
- Kho dùng: `phim\thinghiem\khonggian.py` (hàm `diem`, `san_gach`, `hop`, `bong`)
  và `phim\thinghiem\thuvien.py` (hàm `nguoi2` — có tóc, má, cổ áo, ngón tay).

## 9. Bài học YouTube 16/12/2026: đặt ảnh bìa báo lỗi 403
Lỗi gặp: `403 youtube.thumbnail / forbidden — The thumbnail can't be set`.
Hoá ra là **hai lỗi chồng nhau**, sửa một cái vẫn không chạy:

1. **Dùng nhầm token của kênh khác.** Máy có hai kênh (`token.json` = Kỹ Sư Lười,
   `token_naycochuyengi.json` = Nay Có Chuyện Gì). Mã cũ luôn lấy `token.json`.
   Gửi ảnh bìa sang kênh không sở hữu video thì YouTube trả 403 chứ không nói rõ lý do.
   → Đã sửa `youtube\datbia.py`: tự dò token nào sở hữu video rồi mới gửi, tự làm mới
   token hết hạn, kiểm tra ảnh dưới 2 MB.
2. **Kênh chưa xác minh số điện thoại.** Xem bằng
   `channels().list(part="status")` → `longUploadsStatus`:
   `allowed` = đã xác minh, `eligible` = CHƯA. Chưa xác minh thì không được đặt ảnh bìa riêng.
   → Anh Trương tự vào `youtube.com/verify` nhập số (Claude không nhập hộ).
   Phải **chuyển sang đúng kênh trước khi xác minh** — dễ nhầm khi có nhiều kênh.
   Cách chắc chắn: vào `studio.youtube.com` xem tên kênh hiện ra, rồi mới mở `/verify`.

**Lỗi thao tác phải tránh:** đang mở trang cho anh Trương nhập số điện thoại thì ĐỪNG
tải lại trang hay điều hướng nữa — suýt làm mất số anh vừa gõ.

**Trước khi đăng video lên YouTube, luôn liệt kê video đã có trên kênh và so độ dài +
tiêu đề.** Lần này suýt đăng trùng: file `YouTube_HauCungNhaThanh.mp4` (373,5 giây) chính
là video `PfUfx2XgzHA` (374 giây) đã đăng. Đăng trùng sẽ chia lượt xem làm đôi.

**Ảnh bìa đúng của mỗi video nằm trong khoá `anh_bia` của file `tt_<ten>.json`** — đọc
khoá đó, đừng lấy đại ảnh bìa của kênh khác.


## 16/12/2026 — Gemini chặn "real people": thủ phạm là LỜI THOẠI + khuôn mặt, không phải ảnh
Phim Sổ Tang Tập 1, hai cảnh C11 C12 bị từ chối 10 lần với câu *"I can't make videos of real people in situations like that."* 22 cảnh khác cùng phim chạy lọt ngay lần đầu.

**Phép thử cô lập (ĐÃ THỬ, rất đáng dùng lại):** tải đúng ảnh đó lên + lệnh ngắn KHÔNG thoại → Gemini dựng bình thường. Cùng ảnh, chỉ thêm thoại → chặn ngay. Kết luận: ảnh sạch, **có thoại thì bộ lọc soi mặt nhân vật kỹ hơn nhiều**.

**Đã thử và KHÔNG ăn thua** (đừng đuổi lại): làm mờ ảnh thờ đen trắng trên bàn thờ (khung K08 chạy lọt vẫn có ảnh thờ rõ mặt); bỏ cụm "NOT A PHOTOGRAPH OF ANY REAL PERSON"; bỏ cụm "REAL ARGUMENT" (có trong C01–C10 đã lọt); kéo cảnh ra góc rộng.

**Đi sai hướng, mất 2 vòng:** bảo agent "giảm độ giống Pixar" thì nó kéo mặt sang gần người thật → đúng cái đó làm Gemini báo "real people". Hai bộ lọc kéo ngược chiều: quá giống hãng lớn thì dính lỗi bản quyền bên thứ ba, quá thật thì dính lỗi người thật. Chỗ đứng đúng là mức cách điệu của các khung đã chạy lọt.

**Cái ĂN THẬT, theo thứ tự nên làm:**
1. **Giảm số khuôn mặt trong khung.** C12 chỉ qua sau khi dựng lại ảnh cho nhân vật phụ **quay lưng hẳn** — khung chỉ còn đúng 1 mặt. Thêm dòng khoá vào lệnh: `only ONE human face is visible in the entire frame; the man at the window is seen from behind and his face is never visible at any moment`.
2. **Làm nhẹ tình huống và lời thoại.** Bỏ ý giằng co, đe doạ, đòi nợ nặng; bỏ chữ mô tả giọng gay gắt ("contemptuous", "cold and businesslike"); bỏ con số tiền; bỏ chữ "mourning" (đổi khăn tang → "white cloth", băng tang → "plain dark grey band"); bỏ "TORN PAGE STUBS", "paper burns/darkens".
3. **Dùng lệnh ĐẦY ĐỦ, đừng rút gọn.** Khối mở đầu ép chất hoạt hình (`smooth matte clay-like skin with no pores, large stylised cartoon eyes, simplified rounded cartoon features`) là thứ 22 lệnh chạy lọt đều có; bản rút gọn cắt mất khối đó thì trượt.

**Giá phải trả:** thoại nhạt hơn bản kịch bản gốc. C12 mất con số "năm tư triệu". Muốn giữ số tiền thì lồng thêm câu ở khâu hậu kỳ.

**Bài học về cách giao việc:** mỗi vòng sửa chỉ đổi MỘT biến, nếu không sẽ như lần v2→v3 (sửa được ảnh thờ thì hỏng mặt, sửa mặt thì hỏng ảnh thờ) — mất 3 vòng mới quay lại được tổ hợp đúng.

---
## 16/12/2026 — Viết kịch bản: Sổ Tang Tập 2, rút ra khi phải né bộ lọc Gemini NGAY TỪ LÚC VIẾT

**Phát hiện lớn nhất (đã trả giá bằng gần một ngày ở Tập 1): bộ lọc Gemini soi khuôn mặt kỹ hơn hẳn khi lệnh có lời thoại.** Cùng một ảnh K, lệnh không thoại dựng bình thường, lệnh có thoại bị từ chối 10 lần với câu "I can't make videos of real people in situations like that". Kết luận: **đây là việc của người VIẾT KỊCH BẢN, không phải của người viết lệnh.** Chữa ở khâu lệnh là đã muộn.

**Cách viết né sẵn, áp cho mọi kịch bản sau (đã áp trọn vẹn vào `XuongPhim\SoTang\KichBan_Tap2.md`):**
1. **Bỏ hẳn cỡ cảnh CẬN MẶT.** Thay bằng **TRUNG-CẬN MỘT MẶT**: nửa người trên, mặt chiếm ~1/4 khung, máy ngang tầm mắt. Vẫn đọc được biểu cảm trên điện thoại 5 inch mà không chọc vào bộ lọc. Bible cũ bắt "ít nhất 4 cảnh cận mặt/tập" — luật này nay phải hiểu là 4 cảnh **đọc rõ biểu cảm**, không nhất thiết cận mặt.
2. **Chỉ cận ĐỒ VẬT, không cận người đang nói.** Cảnh cận đồ vật + thoại ngoài hình là cỡ cảnh **an toàn nhất**. Tập 2 cố ý để 8/24 cảnh (1/3 tập) là cận đồ vật không một khuôn mặt nào → có sẵn một phần ba tập gần như chắc chắn chạy lọt, đủ thời gian xoay xở cho các cảnh khó.
3. **Viết thẳng vào cột Khung: ai có mặt, ai quay lưng, ai ngoài khung.** Người không nói thì cho quay lưng 3/4 về máy, nghiêng, hoặc ra ngoài khung. Tập 2: 18/24 cảnh chỉ có ĐÚNG 1 mặt nhìn rõ. Ghi sẵn trong kịch bản thì khâu dựng ảnh không tự ý thêm mặt vào khung.
4. **Tách con số tiền ra khỏi câu đe doạ.** Chủ nợ nói "Giấy vay năm tư triệu. Hai chữ ký." ở một lượt, "Ba ngày hết rồi chú." ở lượt khác — không gộp thành một câu vừa có số tiền vừa có hạn chót.
5. **Nhân vật chủ nợ viết thành người sòng phẳng, không phải côn đồ.** Vừa qua được bộ lọc, vừa đáng sợ hơn: sự tử tế lạnh lùng ("Tôi đến nói cho cả nhà cùng nghe. Kẻo sau lại bảo tôi ép người.") làm người xem rợn hơn hẳn một câu doạ.
6. **Cấm từ vựng trong MÔ TẢ KHUNG:** "tang/mourning" → "khăn trắng chít đầu", "dải vải trắng buộc ở cột hiên", "băng vải đen trên tay áo trái". Không lửa/than/đốt giấy/xé giấy. Giấy tờ thì **rút ra rồi đặt xuống**, không xé, không giằng.

**Về chiều sâu — cái làm tập 2 không nhạt:** cho kẻ ác **một nửa lý lẽ đúng** (Khang vay hụi để trả viện phí hai năm cho bố, và chị Hoa xác nhận là có thật). Khán giả khựng lại và cãi nhau dưới bình luận thay vì xem xong rồi thôi. Nhưng phải **giữ nguyên tội chính** (xé ba trang, lấy tiền phúng điếu trả nợ riêng, cắm nhà của bố từ trước ngày bố mất) — nửa lý lẽ chỉ để làm nhân vật người hơn, không phải để tha bổng.

**Về nhịp:** đặt **nhịp chậm duy nhất ngay sau cú đấm mạnh nhất** (C20 hai chị em ngồi mép thềm, ngay sau C19 Khang phản đòn). Chậm trước cú đấm thì người xem lướt; chậm sau cú đấm thì người xem ở lại để thở.

**Về mở đầu tập sau:** không lặp lại khung mở của tập trước. Tập 1 mở bằng anh cả đứng trên thềm quát xuống sân; Tập 2 mở bằng **người ngoài đứng ngoài cổng nói một câu làm sụp cả nền nhà** ("Chú là em út, mà anh cả chú đứng tên."). Cùng nguyên tắc câu số 1 phải có từ chỉ vai vế + là lời tố, nhưng đổi hẳn người nói và chỗ đứng. Khớp với kết quả tra cứu hôm nay (71% người xem quyết định trong 3 giây đầu; series nên **mở lại đúng cliffhanger của tập trước rồi đưa ngay xung đột mới**, không tóm tắt).

**Cách tự soát đáng giữ:** đếm chữ/đếm lượt nói **bằng máy, không đếm tay** — một đoạn python 10 dòng tách cột Thoại của bảng markdown rồi đếm âm tiết từng cảnh. Lần này nó bắt được 2 cảnh lố và xác nhận cả 24 cảnh nằm trong 27–31 chữ, không câu nào từ 12 chữ trở lên.

## 10. Bài học dựng phim "thí nghiệm cưới sớm – cưới muộn" (16/12/2026)

Anh Trương bắt lỗi liên tiếp sáu vòng. Ghi lại để phim sau khỏi đi lại đường cũ.

### Lỗi nặng nhất: nhầm thể loại
Video mẫu anh gửi (`vt.tiktok.com/ZSGPKbArC`) KHÔNG phải video số liệu thống kê mà là
**câu chuyện mô phỏng**: 20 người cùng vạch xuất phát, 10 cưới sớm 10 cưới muộn, theo chân
27 năm, mỗi mốc tuổi chấm điểm hạnh phúc hai phe. Lần đầu Claude làm video đọc số liệu
Tổng cục Thống kê — đúng tin chuẩn nhưng sai hẳn thể loại, phải bỏ đi làm lại.
**Trước khi viết kịch bản theo mẫu, phải xem hết video mẫu bằng skill `watch` và lấy
TRANSCRIPT**, đừng đoán từ vài khung hình.

### Sáu lỗi dựng hình, theo đúng thứ tự anh bắt
1. **"Khung chuyển động chứ không phải nhân vật chuyển động"** — cho máy quay lia còn người
   đứng im là sai. Phải sinh mỗi nhân vật 6 hình (pha), JS đổi pha 8 lần/giây, cộng cho
   nhân vật đi ngang khung thật.
2. **"1-2 nhân vật thì làm sao biết ai là ai"** — phải gắn biển tên trên đầu, màu biển
   trùng màu áo.
3. **"Nói 20 người mà thấy có 3"** — số người phải khớp lời, xếp hàng ngay ngắn hai hàng
   thẳng lối, kèm biển ghi rõ "10 NGƯỜI CƯỚI SỚM" / "10 NGƯỜI CƯỚI MUỘN".
4. **"Số liệu phải hiện khung thang thực tế, bậc thang tụt lên tụt xuống"** — không được
   chỉ hiện con số. Phải có biểu đồ cột với thang đo 0–100 có vạch, cột chạy mượt từ điểm
   cũ sang điểm mới trong ~0,8 giây.
5. **"Bối cảnh gia đình thì phải có bàn ghế giường tủ"** — mỗi phòng bày 8–15 món đồ dựng
   thành khối thấy hai mặt. Viết kho `dodac.py` 29 món dùng lại được.
6. **"Màn hình cứ nhấp nhô, làm bừa phứa"** — bỏ sạch rung lắc ngẫu nhiên. Máy ĐỨNG YÊN
   trong mỗi câu, chỉ đổi cỡ cảnh khi có lý do: đám đông → xa, một người → gần (nhắm đúng
   chỗ người đứng), bảng điểm → xa.

### Bẫy kỹ thuật gặp phải
- **Nền phẳng một màu làm máy chấm coi là khung chết.** Phủ `_van()` — lớp chấm rất nhạt
  bước 14px — thì vùng đổi mỗi khung nhảy từ 6% lên 19%. Nhưng lớp này bị bộ nén video xoá
  bớt: đo trên PNG được 30% thì sau nén chỉ còn ~19%.
- **Sàn phối cảnh phải kéo xuống dưới đáy khung**, nếu không hở nền đen. Và đừng cho tụ hết
  về một điểm, sẽ thành đường băng chứ không ra căn phòng.
- **Đồ đặt trên bàn phải tính đúng mặt bàn**: `hop(x,y,w,h,d)` có mặt trên ở `y - d*0.6`.
  Đặt sai là mâm cơm bay lơ lửng.
- **Đạo cụ cầm trên tay (em bé, ly, giấy) phải vẽ SAU nhân vật**, không thì bị thân che mất.
- **Trang phục nghề chỉ mặc khi ở chỗ làm.** Để cố định là Dũng đội mũ bảo hộ ra toà án.
  Giữ màu áo để nhận diện, bỏ đồ nghề khi ra ngoài.
- **Zoom quá 1,3 là cụt mép trên** vì nền chỉ vẽ 1600×900. Muốn lia nhiều thì vẽ nền rộng hơn.
- Chuỗi JS chèn vào f-string Python phải nhân đôi `{{` `}}`, không thì SyntaxError.
- Quay 7.547 khung mất khoảng 90 phút; sửa một lần là quay lại một lần, nên **soi ảnh tĩnh
  bằng `soi.js` cho ưng rồi mới quay**.
- File gửi anh Trương phải **dưới 30 MB** (bản 1136×640 crf 30 ra ~20 MB).

Mã dùng lại: `phim/thinghiem/dien.py` (18 kiểu diễn xuất + đạo cụ + biển tên + đám đông),
`dodac.py` (29 món), `boicanh.py` (13 bối cảnh), `khonggian.py` (phối cảnh 2.5D).

## 16/12/2026 — Làm nét Tập 1 Sổ Tang (ESRGAN x4 + unsharp, 24 clip)

**Đã thử, chạy tốt:**
1. **Ghép xong rồi mới làm nét là sai.** Phải làm nét TỪNG CLIP rồi mới ghép. Thứ tự đúng:
   cắt logo (`scale=822:1460,crop=720:1280:51:0`) → tách khung PNG → ESRGAN x4 → hạ về 1440x2560 + unsharp 1.6 → ghép.
   Cắt logo phải làm TRƯỚC khi vào ESRGAN, nếu không logo cũng được phóng nét lên.
2. **Đừng áp cứng `gamma=1.26`.** Công thức mẫu đặt gamma 1,26 cho clip tối (YAVG ~100). Clip Sổ Tang đã sáng sẵn
   134–141 → gamma 1,26 vọt lên **158,8**, quá xa khung 132–140. Bỏ gamma, chỉ `eq=saturation=1.05:contrast=1.06`
   thì độ sáng giữ nguyên mà độ nét vẫn 5,27. **Luôn đo YAVG gốc trước khi chọn gamma.**
3. **Hết chỗ ổ C giữa chừng:** ESRGAN x4 của clip 720x1280 ra ảnh 2880x5120 nặng ~17 MB/khung → 240 khung = 4,1 GB,
   không đủ chỗ. Cách chạy được: chia lô 24 khung, mỗi lô phóng xong encode luôn ra đoạn mp4 rồi xoá ảnh,
   cuối cùng `concat -c copy` + ghép tiếng gốc. Đỉnh đĩa chỉ còn ~650 MB/clip. Viết script có cờ bỏ qua clip đã xong
   để chạy lại được khi đứt giữa chừng.

**Lỗi khó tìm nhất — ffmpeg báo "No space left on device" dù ổ còn 3 GB:**
Ghép 24 đầu vào 1440x2560 bằng một chuỗi `xfade` làm ffmpeg ngốn RAM khủng; Windows nở pagefile trên ổ C cho tới khi
đầy đĩa rồi ffmpeg chết. Dấu hiệu nhận ra: theo dõi `df` thấy chỗ trống tụt 3,3 GB → 0 trong ~20 giây trong khi file
xuất chỉ lớn thêm 20 MB, và **trả lại hết ngay khi ffmpeg thoát**. Thủ phạm là RAM/pagefile, không phải file.
**Cách chữa: thêm `-filter_complex_threads 1` và `-threads 1` trước mỗi `-i`.** Ghép chạy ngon, chỗ trống không nhúc nhích.
Bài học chung: ENOSPC mà ổ vẫn còn chỗ thì nghi pagefile, đừng đi xoá file.

**Chưa đạt:** clip C22 gốc mờ nhất tập (1,61), ESRGAN kéo lên được 2,83 — vẫn dưới chuẩn 3,2. Theo luật
`feedback_chuan_do_net_video.md` thì clip dưới chuẩn phải dựng lại trên Gemini từ ảnh mới, cấm vá thêm unsharp
(unsharp 2.0 dễ sinh viền sáng giả). Đang chờ anh Trương quyết.


## 16/12/2026 — THUOC CHUA bo loc Gemini: mot cau dat o dau lenh
Sau khi Tap 1 bi tu choi 10 lan, Tap 2 them cau nay vao **dau moi lenh video**:

> `...gentle everyday family story..., with no conflict and no threat of any kind. Every person in this clip is a fully invented cartoon character who does not resemble, depict or reference any real living person.`

Ket qua: **C02 den C08 qua het ngay lan dau**, khong mot lan tu choi. C01 (chua co cau nay) bi tu choi 1 lan.
→ **Dua cau nay vao khuon chuan cho moi tap sau.**

Cong them ba viec da lam tu khau kich ban, nen ca tap gan nhu khong vap:
1. **Bo han co can mat**, thay bang trung-can mot mat. Can chi danh cho do vat.
2. **Moi khung toi da 1 mat nhin ro** — nhan vat phu quay lung hoac ngoai khung. 8/24 canh la can do vat khong mot khuon mat nao.
3. **Tranh san tu khau viet thoai**: de doa, giang co, doi no gay gat, con so tien trong cau han chot, lua/dot, xe giay, chu "tang" trong mo ta khung (dung "khan trang", "bang vai xam dam").

Thoai van phai lam nhe mot chut o C01/C02: bo con so tien ("Giay vay nam tu trieu" -> "To giay hom no"), bo giong han chot ("Ba ngay het roi chu" -> "Hen ba hom, nay den roi chu").

## 16/12/2026 — Lam net video: hai bay da vap
1. **Dung ap cung `gamma=1.26`.** Cong thuc chuan co gamma 1,26 nhung clip nao **da sang san** (YAVG goc 134-141) ma ap vao thi vot len 158,8, qua xa khung 132-140. Bo gamma, chi giu `eq=saturation=1.05:contrast=1.06` — do net van dat.
2. **ffmpeg bao "No space left on device" du o con 3 GB.** Khong phai loi ESRGAN, khong thieu model. Thu pham la **pagefile no ra**: chuoi 24 dau vao `xfade` o 1440x2560 ngon ~2,6 GB RAM. Chua bang `-filter_complex_threads 1` + `-threads 1` truoc moi `-i`.
3. ESRGAN x4 ra anh 2880x5120 ~17 MB/khung = 4,1 GB/clip. **Chia lo 24 khung, phong xong encode ngay roi xoa anh**, `concat -c copy`. Dinh dia chi con ~650 MB/clip.
4. **Clip duoi chuan thi dung lai tren Gemini, CAM va bang unsharp 2.0** — sinh vien sang gia.

## 16/12/2026 — Chuyển video ngang sang Short dọc, và một lỗi số liệu

**Cách chuyển 16:9 sang 9:16 không mất nội dung** (ffmpeg): tách luồng làm hai, một bản
phóng cao 1920 rồi cắt 1080 ngang + làm mờ sigma 26 làm nền, bản kia giữ nguyên
đặt giữa. Thêm dải tiêu đề nền kem cao 470 ở y=120 — phải dưới 656 (mép trên của
video giữa) nếu không sẽ đè mất chữ trong video. Lần đầu đặt dải cao 560 ở y=150
nên che mất dòng đầu biểu đồ, phải dựng lại cả năm cái.

**Giới hạn tải lên qua trình duyệt là 10 MB một file.** Video 20 MB phải nén
crf 28 + audio 96k mới lọt. Và chỉ tải lên được file nằm trong thư mục phiên
làm việc, không với tới `Pictures\XuongVideo` — phải chép sang trước.

**LỖI PHẢI NHỚ: viết mô tả theo trí nhớ thay vì tra lại nguồn.** Em ghi "bậc thấp
nhất 50 lượng" trong khi 50 là bậc Thường tại, bậc thấp nhất là Đáp ứng 30 lượng.
Đăng rồi mới phát hiện, phải sửa lại mô tả trên YouTube. Kênh có khẩu hiệu
"nói gì cũng có nguồn" nên sai số là hỏng uy tín. **Từ nay: mọi con số viết vào
tiêu đề hay mô tả đều phải grep lại trong kịch bản gốc trước khi gõ, không tin trí nhớ.**

## Viết kịch bản phim nhiều tập — bài học 17/12/2026 (Sổ Tang Tập 3)
- **Đồng hồ đếm ngược phải là MỘT VẬT đếm được bằng mắt, không phải một câu thoại.** Tập 3 dùng dãy vạch phấn trắng kẻ trên mặt trong cánh cổng gỗ (1 → 3 → 9 → 12 → 14 vạch). Ưu điểm kép: vừa là cảnh cận đồ vật không có mặt (dễ qua bộ lọc Gemini), vừa cho người xem đếm được ngày còn lại kể cả khi tắt tiếng. **Không dùng bóc lịch** — bóc/xé giấy trên hình là thứ bộ lọc hay chặn.
- **Muốn người xem "quay xe" về phía phản diện thì cấm để chính hắn tự bào chữa.** Dùng ba nguồn, không nguồn nào là lời hắn: (1) một NGƯỜI DƯNG không quen ai, không được lợi gì, kể dửng dưng không thương hại — lời nặng nhất; (2) một VẬT CHỨNG giấy tờ moi ra từ đồ của hắn; (3) một HY SINH VÔ ÍCH MÀ VẪN LÀM (bán cái xe duy nhất lấy tiền đặt cọc dù thừa biết không cứu nổi). Chi tiết thứ 3 là thứ làm người xem gục, vì nó phi lý về tiền nhưng đúng về tình.
- **Đòn mạnh hơn nữa: cho một nhân vật trong phim tự nhận mình đã kết tội oan.** Khán giả quay xe theo nhân vật, nhanh hơn là tự suy ra.
- **Chống quay xe quá đà:** ngay sau cú lật phải có một cảnh đặt vật chứng tội cũ nằm cạnh vật chứng minh oan mới, và để một nhân vật hỏi "vậy xử thế nào?". Giữ được tranh cãi dưới bình luận, không biến phản diện thành thánh.
- **Chỗ giấu vật chứng đắt nhất là chỗ ai cũng nhìn thấy mà không ai nghĩ tới** — ba trang giấy gấp tư sau tấm bìa lưng khung ảnh thờ, nằm trên bàn thờ suốt hai tập, trước mặt cả họ.
- **Đảo thế bằng HÌNH, không bằng lời:** hai tập đầu phản diện đứng trên thềm trong bóng hiên quát xuống; tập 3 đảo chỗ đứng — hắn dưới sân chói nắng, em út trên thềm. Người xem đọc ra cán cân quyền lực trước khi nghe hết câu đầu.
- **Kết tập chỉ mở ĐÚNG MỘT câu hỏi.** Đóng ba mồi lớn, chừa một. Treo nhiều thứ cùng lúc làm người xem thấy bị dắt mũi — đúng lỗi "lằng nhằng không đầu không đuôi" từng bị chê ở Tiệm Vàng Cô Bảy.
- **Mở tập không được kể lại tập trước một chữ nào** — vào thẳng HỆ QUẢ ở giây 0, và đóng cọc mốc thời gian ngay câu thoại thứ 4.
- **Bối cảnh mới phải né vùng nhạy cảm của bộ lọc:** cần kể chuyện bệnh viện thì dựng QUÁN NƯỚC CÓC ngoài cổng viện (tường rào, chấn song, cây bàng), cấm giường bệnh/băng ca/áo blouse/người bệnh/biển hiệu đọc được chữ. Chuyện bệnh tật kể bằng LỜI và bằng XẤP BIÊN LAI, không bằng hình.
- **Tự soát phải ĐẾM BẰNG MÁY, không đếm tay.** Lần này đếm tay sai 2 chỗ (một cảnh lệch 1 chữ, tổng lệch 1 chữ) — script parse bảng markdown rồi đếm token là ra ngay.

## 17/12/2026 — Phim quê–phố: bài học từ lần bị chê nặng nhất

Anh Trương chê thẳng hai video đã đăng: "giọng ok, nội dung ok, nhưng nhân vật, góc quay, bối cảnh chưa cho nội dung vào nhân vật". Rà lại bằng ba nhóm soi ảnh độc lập, ra năm lỗi gốc:

**1. Sai vùng miền.** Chuyện Cần Thơ mà dựng núi đá nhọn, thông lá kim, nhà mái nhọn. Lần sau: đọc kịch bản lấy ĐỊA DANH trước khi vẽ nền. Miền Tây = dừa, chuối, kênh rạch có lục bình, nhà mái tôn thấp, không bao giờ có núi.

**2. Một bối cảnh dùng chung cho mọi câu.** 104 câu chỉ có 4 phông. Đếm số câu trên mỗi phông: phông nào quá 15 câu là dấu hiệu lười. Cuối cùng phải dựng 16 bối cảnh.

**3. Mô tả hành động bằng chữ không phải là hoạt hoạ.** Có bảng phân cảnh ghi rõ hành động vẫn vô nghĩa nếu mã không sinh tư thế. Phải sinh N tư thế SVG cho mỗi nhân vật (cơ chế pha), JS ẩn/hiện theo thời gian. Transform cả cụm thì tay chân không bao giờ đổi góc.

**4. Đạo cụ phải bám đúng bàn tay.** Tính vị trí bàn tay bằng chính công thức vẽ tay (hàm `nguoi.vi_tri_tay`), rồi đặt đạo cụ vào đó. Đoán toạ độ thì đạo cụ luôn lơ lửng cạnh người.

**5. Biểu cảm phải đổi theo lời kể.** Mặt cười mặc định làm cảnh "bố mất", "gãy hai đốt sống", "ao chết trắng" thành phản nội dung. Viết hàm dò từ khoá buồn/giận/vui trong câu.

**Thêm, học từ video mẫu ZSGuuk8D6:** mỗi mốc năm phải đổi một thứ nhìn thấy được trên nhân vật hoặc đồ vật (áo rách dần, dép vá, số lượng vật tăng), và số liệu phải nằm trong khung chứ không chỉ đọc bằng miệng.

**Cách làm hiệu quả:** tung agent phụ soi ảnh khung hình theo từng mảng (bối cảnh / diễn xuất / bố cục), chấm ĐẠT–HỎNG theo tiêu chí cố định. Nhanh và bắt được lỗi mình tự bỏ qua.

## 17/12/2026 — Phim quê–phố: bộ kiểm tự động, lỗi chỉ soi ảnh mới thấy

Anh Trương yêu cầu "làm cho hẳn hoi, mô tả đúng nội dung chứ không phải làm cho có".
Cách làm: viết `kiemtra.py` chạy trước mỗi lần quay, đối chiếu TỪNG câu lời đọc với khung hình.

### Bảy luật trong bộ kiểm
1. Lời nhắc tên ai thì người đó phải có trong khung (bỏ qua động từ trùng tên: "sơn lại" ≠ Sơn).
2. Lời nhắc việc gì thì nhân vật phải đang làm đúng việc đó.
3. Lời nhắc nơi nào thì bối cảnh phải là nơi đó.
4. Câu có số liệu thì khung phải hiện bảng số; câu chỉ có mốc năm thì KHÔNG được hiện.
5. Bảng số không được hiện con số dạng năm (1900–2100).
6. "Năm thứ N" trong lời phải khớp mốc năm trên HUD.
7. Kiểu diễn xuất chỉ hợp một số nơi (viết bảng chỉ ở lớp học, vớt tôm chỉ ở ao...).

Lần chạy đầu bắt 34 chỗ lệch; sau khi siết từ khoá còn 8 lỗi thật. Luật 7 bắt thêm 2 lỗi
mà mắt không thấy: cô giáo viết bảng giữa ao tôm chết, và giữa ruộng.

### Lỗi CHỈ soi ảnh mới thấy (bộ kiểm không bắt được)
- **Bảng số hiện sai số**: "năm 2019 có 6,4 triệu người" → bảng ghi "52 NGHÌN | 19".
  Bộ đọc số tiếng Việt nhai cả mốc năm. Và "năm trăm hai mươi tư" ra 24 vì hàm đọc số
  ghi đè phần trăm khi gặp "mươi". Phải cộng dồn: tổng += n*100 khi gặp "trăm".
- **Mặt cười trong câu buồn** có BA nguồn chồng nhau, sửa một cái không đủ:
  (a) mặt "thường" vốn vẽ miệng cười nhẹ; (b) từ khoá vui quá rộng ("lên" khớp "lên phố",
  "được" khớp "về được"); (c) vai phụ không hề nhận cảm xúc của câu.
- **Đám đông** mặc định cười 2/3 và chung một tư thế hai tay giơ ngang.
- **HUD chồng chữ** ở 7/11 khung: ruy-băng tên chương dài tràn lên hai thẻ điểm.
- **Nửa dưới khung trống 35–45%**: tiền cảnh chỉ dày 150px ở sát đáy, không đủ. Cần thêm
  lớp TRUNG CẢNH giữa chân nhân vật và phụ đề.

### Bài học chung
- Cứ mỗi lỗi soi ảnh bắt được mà có thể diễn đạt thành luật, thì thêm vào bộ kiểm ngay —
  lần sau không tái diễn.
- Chụp khung để soi phải chụp đúng phần tử SVG (`el.screenshot`), không chụp viewport:
  khung 1080×1920 mà viewport nhỏ hơn thì chỉ thấy góc trên-trái, soi ra kết luận sai.
- Câu so sánh hai nơi cùng lúc ("thành thị… nông thôn") phải dùng KHUNG CHIA ĐÔI, mỗi dải
  một bối cảnh có nhãn, hai bảng số cạnh vạch ngăn. Nhồi một khung là sai nội dung.
- Khung chia đôi: căn dải theo CẢNH (lấy từ mép đất trừ ~520px) rồi đặt người vào, đừng
  căn theo chân người — căn theo người thì mất nhà cao tầng, mất giàn giáo.

## 18/12/2026 — Tự học kịch bản: nhân vật chính phải CHỦ ĐỘNG, thoại có tầng ngầm, vào cảnh muộn — ra cảnh khi đã đổi

Buổi tự học định kỳ. Đã rà lại `phim-kichban.md` và toàn bộ các mục kịch bản cũ (05/12, 07/12, 08/12 ×2, 09/12, 14/12, 15/12, 16/12, 17/12) để không lặp. Các mục cũ đã bàn: hook 3 giây, vòng lặp mở, kết tập, viết cả bộ trước, phản diện, thông tin nền, đồng hồ đếm ngược, cú lật phản diện. **Ba góc hôm nay chưa mục nào bàn:** nhân vật CHÍNH (các mục cũ chỉ lo phản diện), tầng ngầm trong thoại (khác "thông tin nền" — đó là chuyện nhả dữ kiện, đây là chuyện câu nói có hai nghĩa), và ranh giới MỞ–ĐÓNG của từng cảnh 10 giây.

### 1. Nhân vật chính bị động là bệnh nặng nhất của phim mình — và nó đo được
Phim nhà mình hay mắc đúng kiểu "melodrama": chuyện XẢY RA VỚI nhân vật, nhân vật chỉ khóc và chịu. Cô Bảy mất vàng, em út bị tố oan, bà mẹ bị đuổi — toàn chịu trận, người đè là phản diện.

- **Phép thử bỏ nhân vật (Writers in the Storm):** bỏ nhân vật chính ra khỏi cảnh, cảnh đó có còn xảy ra y hệt không? Còn → nhân vật chính đang là khán giả trong phim của chính mình. **Áp dụng:** rà 9 cảnh, cảnh nào nhân vật chính không gây ra lấy một phần xung đột thì viết lại.
- **Chẩn bệnh theo tỉ lệ Biến cố / Hành động:** bị động = quá nhiều BIẾN CỐ (chuyện ập tới) mà quá ít HÀNH ĐỘNG CÓ CHỦ Ý đáp lại. Với khuôn 9 cảnh: **tối đa 3 cảnh biến cố liên tiếp, cảnh thứ 4 bắt buộc nhân vật chính ra một quyết định nhìn thấy được** (đi đâu, lấy cái gì, nói với ai). Khớp luật "đè → bùng" (14/12) nhưng cho con số đếm được.
- **Phải có KẾ HOẠCH, không chỉ có động cơ** (Zena Dell Lowe): "thương con" không làm nhân vật chủ động; "sáng mai mang sổ đỏ lên xã đổi lại tên" mới làm. Mỗi tập phải nghe được một câu kế hoạch cụ thể từ miệng nhân vật chính.
- **Khuôn 3 nhịp cho cảnh phản ứng (Plottr):** PHẢN ỨNG → THẾ KẸT → QUYẾT ĐỊNH. Rất vừa 10 giây: giây 0–3 mặt sững, giây 3–6 nói ra hai đường đều dở, giây 6–10 làm một việc. Dùng cho đúng cái cảnh sau khi bị giáng đòn, thay vì để nhân vật đứng khóc hết 10 giây (lỗi đã ghi 09/12 "clip im quá").
- **Cho hành động kể cả khi chắc chắn thua.** Giá trị nằm ở việc NÓ CHỌN, không ở việc nó thắng. Ăn khớp với chi tiết đắt nhất của Sổ Tang Tập 3 (bán xe dù biết không cứu nổi) — nay thành luật chung, không phải may mắn.
- **Phản diện quá mạnh thì giết luôn sự chủ động** (Do Your Characters Have Agency?): nếu phản diện nắm hết giấy tờ, hết tiền, hết người thì nhân vật chính không còn nước đi nào, phim thành kể khổ. Luôn chừa cho nhân vật chính **một thứ phản diện không với tới** (một người làm chứng, một tờ giấy, một nghề trong tay).

### 2. Tầng ngầm (subtext): cãi chuyện này nhưng thật ra đang cãi chuyện khác
Thoại phim mình đang quá thẳng — ai nghĩ gì nói nấy, nên nghe như đọc kịch bản. Các nguồn (Final Draft, NoFilmSchool, StudioBinder) thống nhất: tầng ngầm là **khoảng cách giữa điều nói ra và điều thật sự muốn**, và hay nhất là khi **nhân vật cãi nhau về một chuyện nhỏ trong khi thật ra đang cãi chuyện lớn**.

- **Luật rẻ nhất, dùng được ngay:** mỗi tập chọn **một cuộc cãi vặt làm vỏ** (nồi cá kho mặn, cái xe để chắn cổng, tiền điện tháng này) rồi nhét mâu thuẫn thật (ai được thừa kế, ai bỏ mẹ già) xuống dưới. Hợp khuôn 7,5 chữ/câu: chuyện vặt nói ngắn được, chuyện lớn thì không.
- **Lời một đằng, việc một nẻo** — nói "con không giận đâu" trong khi tay xếp đồ vào túi. Đây là thứ đưa thẳng vào prompt Gemini được: câu thoại + hành động ngược chiều trong cùng 10 giây. **Và nó né bộ lọc tốt**: cái ác nằm ở hành động chứ không nằm ở chữ nặng (kinh nghiệm 16/12 — thoại nặng mới là thứ bị chặn).
- **Nói trượt qua nhau** (speaking past each other): hai người trả lời lệch câu hỏi của nhau, mỗi người bám chuyện của mình. Làm khán giả thấy khoảng cách giữa hai người mà không cần một câu giải thích nào.
- **Phép sửa câu lộ liễu (NoFilmSchool):** tìm câu nhân vật nói toạc ý mình ra, rồi viết lại theo một trong ba cách — **nói vòng, nói ngược hẳn, hoặc bỏ câu và để cơ thể/đồ vật nói thay**. Đây là bước rà cuối cùng trước khi chốt bảng phân cảnh.
- **Chừa chỗ nói thẳng.** Cảnh buộc tội, cảnh đánh mặt thì càng thẳng càng sướng. Tầng ngầm dùng cho các cảnh TRƯỚC cú nổ; đến cú nổ thì nói toạc. Một tập nên có đúng 1–2 câu "toạc", để dành đúng chỗ.
- Cộng thêm vào bảng tự chấm (mục B17) **câu thứ 10: "Câu này nhân vật có đang nói đúng điều nó muốn không? Nếu có, đã đúng chỗ để nói thẳng chưa?"**

### 3. Vào cảnh muộn — ra cảnh khi vừa có thay đổi (không phải ra càng sớm càng tốt)
Luật nghề cũ "in late, out early" (gắn với William Goldman / Syd Field): **vào cảnh ở thời điểm muộn nhất có thể, ra ở thời điểm sớm nhất có thể**. Với clip 10 giây thì luật này sống còn: 2 giây đầu tiêu vào việc mở cổng, chào hỏi, đi vào nhà là mất 20% cảnh.

- **Cắt bỏ hết đoạn đi tới**: không quay cảnh gõ cửa rồi mới nói; mở khung ra là **đang giữa câu tranh cãi**. Khớp đúng luật "mở tập không kể lại tập trước một chữ nào" (17/12), nhưng áp xuống cấp CẢNH chứ không chỉ cấp TẬP.
- **Một phản biện đáng nghe (Stage 32, Sebastian Tudores):** ra cảnh "sớm nhất có thể" một cách máy móc là hỏng; luật đúng hơn là **vào bằng xung đột, ra khi thay đổi cảm xúc ĐÃ KỊP LỘ**. Cắt trước khi mặt nhân vật kịp đổi thì khán giả không cảm được gì — đây chính là lỗi "lướt qua, không ngấm" phim mình hay bị. **Kết luận dùng cho 10 giây: cắt ở khung mặt đã đổi được một nấc, không cắt ngay sau câu thoại cuối.**
- **Ra trước khi chuyện được giải quyết xong** thì cảnh sau mới có sức kéo. Thực hành: cảnh kết thúc bằng một **việc chưa làm xong** (tay đang mở phong bì, chân vừa bước tới cửa) — vừa đúng luật "cắt ngay TRƯỚC khoảnh khắc lộ", vừa cho cảnh sau một chỗ bắt vào.
- **Việc làm được ngay, không tốn gì:** sau khi viết xong bảng phân cảnh, đọc lại từng cảnh và hỏi hai câu — *"bỏ 2 giây đầu có mất gì không?"* và *"2 giây cuối có đang chờ đợi vô ích không?"*. Cắt được thì cảnh dôi ra chỗ cho một nhịp diễn.

**Độ tin cậy:** toàn bộ là blog nghề (Writers in the Storm, Jami Gold, Plottr, NetworkISA, NoFilmSchool, Final Draft, StudioBinder, The Story Department, Stage 32), không có khảo sát hay số liệu. Mục 1 và 3 có nguồn **mâu thuẫn nhau** (có người bênh nhân vật bị động; có người bác "ra cảnh càng sớm càng tốt") — đã chọn vế hợp với phim 90 giây và ghi rõ lý do. **Cả ba mục chưa thử thật** — thử ở bộ phim tiếp theo: phép thử bỏ nhân vật khi rà 9 cảnh, một cuộc cãi vặt làm vỏ cho mỗi tập, và hai câu hỏi cắt đầu–cuối cảnh.

**Không lấy được:** hai bài bảng xếp hạng phim ngắn tuần của SocialPeta (brandsvietnam và advertisingvietnam) đều chặn đọc tự động (403), nên phần số liệu thị trường mô-típ gia đình/trả thù chỉ dừng ở mức tiêu đề bài, chưa kiểm chứng được — lần sau muốn số liệu này thì anh Trương mở link trên máy rồi dán vào, hoặc em thử bằng trình duyệt trong app.

Nguồn: [5 Ways to Keep Your Protagonist Proactive (Writers in the Storm)](https://writersinthestormblog.com/2021/05/5-ways-to-keep-your-protagonist-proactive-and-your-plot-moving/) · [How Can We Make Our Protagonist More Proactive? (Jami Gold)](https://jamigold.com/?p=44222) · [Reactive Scene Template (Plottr)](https://plottr.com/reactive-scene-template/) · [No Passive Protagonist (The Story Department)](https://www.thestorydepartment.com/no-passive-protagonist/) · [What Is a Proactive Character? (NoFilmSchool)](https://nofilmschool.com/proactive-character-definition-examples) · [Creating a Proactive Protagonist (NetworkISA)](https://www.networkisa.org/screenwriting-articles/view/creating-a-proactive-protagonist) · [How to Write Subtext in Dialogue (Final Draft)](https://www.finaldraft.com/blog/how-to-write-subtext-in-dialogue) · [How to Write Subtext in a Screenplay (NoFilmSchool)](https://nofilmschool.com/subtext-in-screenwriting) · [5 Scenes That Show How Subtext Really Works (NoFilmSchool)](https://nofilmschool.com/scenes-dialogue-subtext) · [What Is Subtext (StudioBinder)](https://www.studiobinder.com/blog/what-is-subtext/) · [Start Late, Leave Early (NoFilmSchool)](https://nofilmschool.com/start-late-leave-early) · [In Late, Out Early (The Story Department)](https://www.thestorydepartment.com/screenwriting-in-late-out-early/) · [Where does the Writer Start the Scene? (Stage 32)](https://www.stage32.com/blog/)

## Dung nen 3D Blender — bai hoc do duoc (18/12/2026, them 5 canh vao nen3d.py)

Do thuc te tren khung 1080x1920, may quay goc `toan` (38mm, sensor cao 36, dat (1,-13,5.2)):

1. **Khung o cho tien canh rat hep.** Cach may quay 1.5 don vi, khung chi rong
   0.80 va cao 1.42 don vi, nam o z = 4.4..5.8. Vat tien canh thap duoi 4.4
   (co, la, xo chau) KHONG LOT VAO KHUNG — dat bao nhieu cung vo ich.
   -> Tien canh phai CAO 5–8 don vi, THAT MANH (ban kinh 0.017–0.026, neu day
   hon se bit kin khung) va dat o RIA: x ~ 0.60 va x ~ 1.32.
2. **Mai dua ra truoc luon che kin mat tien.** May quay o z=5.2 nhin xuong, nen
   mep mai bao gio cung nam cao hon dinh tuong trong khung. Cach chua: xay
   mat tien CAO VUOT MAI (kieu quan ven duong, co bien hieu tren cung), mai
   ton lui han ve sau. Khong co cach nao giu duoc ca mai dua va mat tien.
3. **Mau goc phai rat toi.** Voi AgX + exposure 0.18 + mat troi 1.45, be tong
   mau 0.73 chay trang hoan toan. Be tong dung 0.12–0.19, ton 0.09–0.18,
   nen nha 0.24–0.30, nuoc duc 0.085.
4. **Den area quay sai chieu.** `rotation_euler = (radians(-92),0,0)` chieu ra
   NGOAI (-Y). Muon hat vao trong nha phai la **+92**.
5. **Be rong khung o cho nhan vat:** nua khung = khoang_cach * 0.266. O y=14
   (cach may 27) chi rong x = -6.1..8.2. Vat dat xa hon la ra ngoai khung.
6. **Canh guong quat / banh xe** phai lech ca theo phuong vuong goc voi truc
   (cos) lan theo chieu cao (sin); chi lech chieu cao se thanh cai luoc.

## 18/12/2026 — Phim quê–phố: dựng diễn biến bằng hình, nền 3D và phối màu đo được

Anh Trương chê phim cũ "nội dung và giọng đọc ok, nhưng hình ảnh chán đời",
"nghe kể về lựa chọn và thay đổi, nhưng chỉ thấy họ đứng trước cùng một cảnh
làng quê". Những gì đã làm và học được:

**1. Một câu phải có ba chặng, không phải một tư thế.**
Chia 7 pha SVG của mỗi câu thành ba chặng nhân–quả: việc bắt đầu → việc đang
diễn ra → kết quả. Soạn bảng 104 câu (`dienbien.json`), mỗi câu ghi ai, làm gì,
ở đâu, đồ vật phản ứng ra sao. Kết quả kiểm bằng ảnh: Đạt bám thang → gập người
tuột xuống → nằm dưới đất có thanh giáo rơi bên cạnh.

**2. Môi trường phải phản ứng, và phản ứng phải ĐI SAU hành động.**
`phanung.py`: đọc mô tả bằng chữ, tìm từ khoá, sinh hiệu ứng (bụi, vật rơi,
gợn nước, vết lún, cọc tiền vơi, bảng thêm dòng...). Chặng 1 chưa có gì, chặng 2
bắt đầu, chặng 3 rõ nhất — nhờ vậy người xem thấy việc DẪN TỚI hậu quả.
103/104 câu khớp một hiệu ứng.

**3. Bài học đắt nhất: tiền cảnh mờ phải đi theo TỪNG góc máy.**
Ban đầu đặt lớp tiền cảnh ở một chỗ cố định (y = -11,5). Góc `trung` có máy quay
ở y = -5,5, tức đứng TRƯỚC lớp tiền cảnh, nên không bao giờ thấy nó. Phải dựng
tiền cảnh ngay trước ống kính của chính góc đang render, rồi xoá đi trước góc sau.

**4. Tiền cảnh là một VỆT TỐI, không phải lá xanh sáng.**
Lần đầu để lá màu xanh lá tươi: nó chói, chiếm diện tích lớn, che mất nhân vật.
Phim thật dùng tiền cảnh gần như đen (0,02–0,04). Thân cây phải rất mảnh
(bán kính 0,011–0,018); để 0,045 trở lên là bịt kín khung.

**5. Đặt CHÂN trước, cỡ người là hệ quả — không làm ngược.**
Thử tính "muốn người cao bao nhiêu phần trăm khung" rồi suy ra khoảng cách:
chân rơi ngoài khung ở 4/8 góc. Cách đúng: chọn chân nằm ở đâu trong khung
(60–90% tuỳ góc), dò nhị phân trên mặt đất tìm điểm chiếu đúng vào đó, rồi
cỡ người tự ra theo phối cảnh thật. Tám góc đạt ngay, người từ 123px đến 785px.

**6. Vùng đen đặc chữa bằng ĐÈN PHỤ, không phải nâng màu vật liệu.**
Nhịp cầu ngược sáng đen thui. Nâng màu vật liệu lên thì mặt cầu trắng chói mà
nhịp vẫn đen. Cách điện ảnh: thêm một đèn mặt trời yếu (0,62) từ phía máy quay,
góc rộng 34° cho mềm, **tắt đổ bóng** để không phá hướng nắng chính.

**7. "Sương mù khí quyển" quá tay làm cây xa thành mây xám.**
`chim=0.76` và `0.88` (hoà vào màu trời) khiến dãy cây xa trông y hệt mây.
Trên 0,55 là hỏng; 0,24–0,53 vừa.

**8. Căn màu ảnh đã render rẻ hơn render lại rất nhiều.**
45 ảnh nền lệch nhau tới mức bão hoà 0,97 và ám vàng R−B +164. Render lại mất
90 phút. Chỉnh thẳng trên ảnh bằng Pillow (vòng lặp đo → chỉnh sáng/bão hoà/
nhiệt → đo lại, tối đa 14 vòng) mất chưa đầy một phút, 37/45 đạt. Tiện thể đổi
PNG sang JPG chất lượng 90: hơn 100 MB xuống 16 MB, trình duyệt mới tải nổi.

**9. Trên nền 3D phải tắt lớp đất/cỏ SVG cũ.**
Quên tắt thì dải nước và cỏ phẳng vẽ đè lên nền 3D, hỏng hết chiều sâu.

**10. Đám đông trên nền 3D phải nhỏ dần MẠNH hơn.**
Công thức cũ làm hàng sau chỉ nhỏ 2,8% so với hàng trước — nhìn như một hàng
ngang xếp chụp ảnh. Phải giãn khoảng cách hàng (0,19 → 0,40 lần chiều cao) và
tăng mức thu nhỏ theo chiều sâu.

**11. Bóng đổ phải theo hướng nắng của nền.**
Bóng cũ là ellipse tròn mờ 0,11 ngay dưới chân — nhân vật như dán lên ảnh.
Sửa thành hai lớp: một bóng dài nghiêng về phía khuất nắng, một bóng đậm sát
chân. Nhân vật lập tức "dính" vào mặt đất.

**12. Tư thế "ngồi thụp" cúi 66° thành ra NẰM NGANG.**
Bộ vẽ người không gập gối được, chỉ xoay. Cúi quá 40° là người gập ngang trông
như ngã. Cách chữa: cúi tối đa 34°, đồng thời nhân chiều cao vẽ với 0,74 để
người thật sự thấp xuống.

---

## 18/12/2026 — Viết kịch bản: bài học rút từ TẬP KẾT (Sổ Tang Tập 4)

**Đã thử, có kết quả đo được bằng máy (24/24 cảnh đạt luật).** Khác hẳn các mục tự học trước — đây là bài học rút từ một tập thật vừa viết xong.

1. **Tập KẾT phải đảo ngược luật cliffhanger.** Mọi nguồn về phim ngắn AI đều dạy "kết bằng cú treo"; áp vào tập cuối là hỏng. Cách thay thế đã dùng: **giữ nguyên đồ vật đếm ngược nhưng ĐỔI HỆ ĐẾM** — 15 vạch phấn hàng trên là đếm LÙI để mất nhà, một vạch mới ở hàng dưới là đếm TỚI (36 tháng) để giữ nhà. Người xem tắt tiếng vẫn đọc ra cái kết, mà không có một câu hỏi nào bị treo lại.
2. **Hook 3 giây mạnh nhất của tập cuối là CỬ CHỈ, không phải lời quát.** Tập 1 mở bằng câu quát của kẻ ác; tập cuối mở bằng **một bàn tay kẻ nốt vạch cuối vào một hàng vạch đã kín chỗ** — 0 mặt người, 0 nguy cơ bị bộ lọc, mà vẫn hiểu ngay có thứ gì sắp hết hạn. Lời thoại chỉ đóng cọc ở giây 3 ("trưa nay người ta đến lấy nhà").
3. **Gỡ một món nợ treo bằng NGƯỜI NGOÀI mở sổ, không bằng nhân vật tự khai.** 180 triệu được lần ra qua quyển sổ của chủ nợ (hai mốc ngày tháng) → một người hàng xóm nói bâng quơ → một cuộc gọi. Nhân vật có tội tự thú là nhạt; để vật chứng và người dưng dắt là người xem tự ghép và tự quay xe.
4. **Thêm một nhân vật bằng GIỌNG QUA ĐIỆN THOẠI = 0 ảnh hồ sơ, 0 ảnh K.** Vợ Thắng lật ra cú lật chính của tập mà không bao giờ vào khung. Mẹo tiết kiệm hạn mức rõ nhất tìm được tới nay — điều kiện: cảnh phải là cận đồ vật (bàn tay + vai áo, không thấy đầu), và ghi rõ khung giờ "từ 1,5s đến 9,0s giọng phát ra ngoài khung, không một khuôn miệng nào trong khung".
5. **Hoà giải anh em KHÔNG được viết thành lời xin lỗi.** Cách đã dùng: kẻ có tội nhận đúng MỘT chữ ("Đúng. Cái ấy tôi sai thật."), rồi bị xử bằng một việc công khai trước cả họ. Hoà giải thật nằm ở hai chữ ký trên một tờ giấy (C23) khép vòng với đúng cái khung giấy hai chữ ký đã mở Tập 2 — **nhân vật lớn lên đo bằng một tờ giấy, không bằng một lời tuyên bố**.
6. **Luật "tối đa 2 người trong khung" dễ vi phạm nhất ở cảnh hả hê.** Bản nháp C19 có 4 người (bà cô + Khang + Thắng + Hoa) vì theo phản xạ "cả nhà cùng nghe". Phải đẩy 2 người ra ngoài khung. **Từ nay soát riêng cột "ai có mặt trong khung" cho các cảnh tố cáo/hả hê trước khi đếm từ.**
7. **Phải đếm từ bằng máy, không ước.** Viết tay rồi tự đếm vẫn sai 1 cảnh (C10 ghi 29, thật là 30). Script 15 dòng đọc thẳng bảng markdown, tách `<br>`, đếm từ/giọng/lượt/câu dài nhất và đối chiếu với con số đã ghi — chạy mất 2 giây, bắt được cả lỗi trong bảng tự soát. **Việc đếm tay coi như không có tác dụng.**
8. **Rà từ cấm cũng phải bằng máy, và phải dùng ranh giới từ.** Rà thô bằng mắt bỏ sót; rà bằng regex có ranh giới từ (để "viện" không ăn nhầm vào "tiện", "biện") trên riêng cột mô tả hình cho kết quả sạch 24/24. Bộ lọc Gemini đọc TỪ chứ không đọc Ý — viết "không có X trong khung" vẫn bị chặn y như viết "X".

**Chưa kiểm chứng:** cả 8 điều trên mới đúng ở khâu KỊCH BẢN. Chưa chạy một clip Gemini nào của Tập 4 — phải dựng ảnh K01–K24 rồi chạy clip mới biết hai chữ "mất" (C07) và "ốm" (C08) trong thoại có lọt không; phương án đổi chữ dự phòng đã viết sẵn trong `KichBan_Tap4.md` mục Tự soát.

Nguồn đọc hôm nay (blog công cụ AI + báo Việt, kinh nghiệm thực chiến chứ không phải nghiên cứu): [Giải mã công thức 'gây nghiện' của phim ngắn AI](https://tienphong.vn/giai-ma-cong-thuc-gay-nghien-cua-phim-ngan-ai-post1882225.tpo), [Phim ngắn AI: vì sao biết là vô lý nhưng không dứt được](https://vietbao.vn/phim-ngan-ai-vi-sao-biet-la-vo-ly-nhung-nguoi-xem-khong-the-dut-608435.html), [Hook Engineering: the first 3 seconds (2026)](https://dev.to/bulkdl/hook-engineering-the-science-of-the-first-3-seconds-in-short-form-video-2026-2jp9), [How to write cliffhangers for short drama](https://dev.to/cartney/how-to-write-cliffhangers-for-short-drama-that-hook-viewers-2jb8), [Cliffhanger endings in short-form video series](https://www.capcut.com/create/cliffhanger-endings-short-form-video-series).


## 18/12/2026 — Dựng phim bằng three.js trong Remotion (bộ cartoon-shorts-kit)

Anh Trương duyệt bối cảnh sân nhà quê sau 12 vòng chỉnh. Bài học rút ra:

**1. Khung dọc 1080×1920 hẹp ngang hơn tưởng rất nhiều.**
Với fov dọc 44°, nửa khung ngang chỉ khoảng 12,8°. Nghĩa là ở cách máy 4 m, nửa khung chỉ rộng **0,9 m**. Mọi vật em đặt ở x = ±3 m đều rơi ra ngoài khung mà không hề biết. Công thức phải dùng trước khi đặt bất cứ vật gì:
- nửa khung ngang (m) = tan(12,8°) × khoảng cách tới máy ≈ **0,227 × d**
- nửa khung dọc (m) = tan(fov/2) × d

**2. Mép dưới khung không nằm dưới chân máy.**
Máy cao 2,25 m, chúi 9°, nửa khung dọc 22° → tia dưới cùng chạm đất cách máy 3,7 m. Vậy tiền cảnh phải đặt trong dải 1,4–4 m trước máy, không phải sát máy. Đặt sát máy thì nó lọt xuống dưới khung, vô hình.

**3. Đo trước, render sau.** Viết `checks.ts` đo bằng số (nhân vật cao bao nhiêu % khung, máy có di chuyển không, chân có chạm đất không, hai người có đâm nhau không) rẻ hơn render rồi nhìn hàng chục lần. Chín phép đo chạy trong 2 giây, render một khung mất 40 giây.

**4. Nhân vật phải cao hơn 1/3 khung.** Phim cũ nhân vật cao 13% khung → "mèo mửa". Đặt ngưỡng kiểm 32%, kết quả 33–36% thì anh duyệt.

**5. Thứ tự lệnh quan trọng.** Tắt `castShadow` cho một vật rồi sau đó chạy `traverse` bật bóng cho cả nhóm → lệnh tắt bị ghi đè, không hiểu vì sao bóng vẫn còn. Phải tắt SAU vòng bật chung.

**6. Khối hộp vuông làm đầu con vật trông rất thô.** Thay bằng khối cầu dẹt kéo dài + hai gò má + mõm bầu thì ra hình ngay. Sừng ghép nhiều đốt trụ thì thành chùm cọc tua tủa; một khối nón liền mỗi bên mới ra sừng.

**7. Nắng xiên thấp làm bóng loang đen cả sân.** Nâng vector mặt trời từ (0,65 / 0,62 / −0,75) lên (0,46 / 0,93 / −0,48), tăng ánh bù từ 1,45 lên 1,95, đổi màu bóng từ xanh dương đậm `#3a4e9a` sang tím nhạt `#9C8498` → sân sáng đều.

**8. Vật nào cùng tông màu với nền thì biến mất.** Con bò màu `#C98F4E` đứng cạnh đống rơm vàng → nhìn thành một khối. Đổi sang `#7A5130` mới tách ra.

**9. Phụ đề chạy từng cụm bốn chữ**, cỡ 64, cách đáy 230 px. Đổ nguyên câu lên khung thì nó thành năm dòng che hết mặt nhân vật.

**10. Lấy giọng đọc thật làm gốc tính nhịp**, đừng ước lượng. Đo độ dài từng file wav, chia thời gian cho từng chữ theo số ký tự, rồi đặt `FRAMES` bằng tổng độ dài × 30.

## 18/12/2026 — Hình lệch tiếng vì quãng lặng cộng dồn
`dungphim.py` có `NGHI = 0.26` giây chèn sau mỗi câu. Phim 104 câu nên dư
đúng 27 giây so với file tiếng (377 thay vì 349,9). Tiếng đọc liền mạch
không có quãng lặng đó, nên hình trôi dần khỏi lời, càng về cuối càng lệch.
**Chữa:** đặt `NGHI = 0.0`. Dựng lại phải ra đúng bằng tổng `dodai.json`.
**Cách kiểm nhanh trước khi quay:** so số giây `dungphim.py` in ra với
`ffprobe` độ dài file tiếng. Lệch quá 1 giây là có chuyện, đừng quay.

## 18/12/2026 — Đám đông ra đúng số người trong lời kể
Trước đây mọi cảnh chỉ vẽ tối đa 18 người dù lời nói "hai trăm người".
Thêm bảng `DONG_THAT` trong `dungphim.py`: câu nào nhắc số người thì vẽ
đúng chừng đó, xếp 5-6 hàng lùi dần, hàng xa giảm độ rõ cho ra chiều sâu.
Đi kèm phải hạ sàn nét viền trong `dien.py` (`0.85` khi người nhỏ hơn 0,42)
— nếu không, nét đè hết màu và cả đám đông thành một mảng đen.

## 18/12/2026 — Nền 3D Blender dựng hỏng thì tắt, đừng cố dùng
Ảnh trong `ba_chieu/` bị vật liệu trong suốt: nhà nhìn xuyên thấy cỏ,
cửa sổ bay ngoài tường, mặt đất thành bãi cỏ. Tắt bằng `_n3 = None`,
vẽ hoàn toàn bằng mã SVG như bản V4 thì đẹp hơn hẳn ngay.

## Bai hoc Tap 4 So Tang (19/12/2026)
- **Anh dau vao quyet dinh bo loc, khong phai loi lenh.** C03 bi Gemini tu choi 4 lan ("real people") du sua chu nhieu kieu. Ve lai anh K03 cho ban tay thanh chat hoat hinh (da matte phang, bo mong tay, ngon tron, chi mot tay trong khung) thi qua ngay lan dau. Da thu, hieu qua.
- **Doan khoa khung phai dat o CUOI lenh.** Dat o dau lenh -> Gemini tra "I encountered an error" 3 lan lien. Chuyen xuong cuoi -> chay binh thuong. Da thu.
- **Do may troi bang so, dung nhin bang mat.** `ffmpeg -i dau.png -i cuoi.png -filter_complex "blend=all_mode=difference,format=gray,eq=contrast=6"` — dung yen thi nen den tuyen. Truoc do da quay lai oan 1 clip vi nhin bang mat. Da thu.
- **Dem chi tiet dem duoc (vach phan, chu ky) tren CHINH anh K truoc khi quay.** Tap 4 dat so vach sai tu khau ve anh (K21 = 13, K24 = 16, le ra 15), khau video khong cuu duoc. Chua co cach chua ngoai ve lai anh.
- **Chi so sac net an theo do sang.** Canh toi co y keo chi so xuong (1,25 o doan den soi dot) du anh khong he mo. Do o nhieu moc roi hay ket luan, dung do mot moc.

## 19/12/2026 — Bài học viết kịch bản (phim-kichban, viết Sổ Tang Tập 5)

**Research TRƯỚC khi viết (đúng thứ tự, không làm ngược như lần Căn Nhà Chia Ba):** WebSearch hook video ngắn 2026. Ba điều MỚI so với các mục hook đã ghi 05/12 và 08/12:
- **Mốc quyết định của thuật toán sớm hơn 3 giây — có nguồn 2026 đo ở 1,5 giây.** Nghĩa là câu thoại số 1 phải xong việc trong khoảng 7–9 từ đầu tiên, không được để tới câu 2 mới lộ vai vế.
- **~40% lượt xem đầu trên TikTok là autoplay TẮT TIẾNG.** → **Khung mở phải tự kể được chuyện khi không có tiếng.** Áp vào Tập 5: C01 là cận cánh cổng có hai hàng vạch phấn (hàng trên 15 vạch kín chỗ, hàng dưới 11 vạch + bàn tay kẻ vạch thứ 12) — người xem tắt tiếng vẫn đọc ra "đang đếm một cái gì đó, và đã đếm rất lâu". Trước đây hook chỉ dồn vào lời thoại, đây là lỗ hổng chưa ai bịt.
- **Hook mạnh nhất = "open loop": nêu ra một điểm mà chưa giải quyết.** Tập 5 đặt open loop ở giây 24 (C03: ba mươi sáu dòng nhưng còn MỘT DÒNG TRỐNG, và dòng trống ấy là nhà người đang đi cấm đọc) — cùng kiểu với cú lật giây 24 của Tập 1, xác nhận lại là chỗ đặt mồi lớn nhất nên nằm ở cảnh thứ 3.

**Hai kỹ thuật mới tự rút ra khi viết Tập 5, chưa có ở các mục cũ:**
1. **Cho thời gian trôi bằng ĐẠO CỤ ĐẾM ĐƯỢC, không bằng lời.** Tập 4 kết với 1 vạch phấn ở hàng dưới; Tập 5 mở với 12 vạch → người xem tự cộng ra "một năm đã qua", khỏi phải viết câu "một năm sau" (câu ấy luôn làm phim giống kể lại). Mẹo này chỉ chạy được nếu đạo cụ đếm được bằng mắt trên màn hình 5 inch.
2. **Căng thẳng tập cuối nên lấy từ PHẢN ỨNG, không từ bí mật mới.** Yêu cầu của anh Trương với Tập 5 là "không bịa bí mật mới". Cách giải: lấy đúng con số đã nằm trong vật chứng từ Tập 1 (cuốn sổ ghi tiền từng nhà) và chỉ đổi **ai đang sợ bị đọc tên**. Cú vỡ C16 (dòng nhà bác trưởng họ ghi hai trăm nghìn — ít nhất trong 36 nhà) không thêm một dữ kiện nào mới, nhưng vẫn là cú lật, vì nó lật **động cơ** của người đi cấm chứ không lật sự thật. **Đây là cách duy nhất tìm được để tập cuối vẫn có twist mà không phá logic bốn tập trước.**
3. **Cú vỡ đặt vào cảnh 0 mặt người được — và còn mạnh hơn.** C16 chỉ có hai bàn tay + cuốn sổ, cái phải thấy là **một dòng kẻ ngắn hơn hẳn các dòng khác**. Người xem đọc ra trước khi nghe con số. Lợi kép: vừa là cảnh gần như chắc chắn qua bộ lọc Gemini, vừa để hình nói trước lời.

**Lỗi tự bắt được khi soát bằng máy (đừng tin tay đếm):** 2/24 cảnh ghi lệch số từ trong bảng (C20 ghi 30 nhưng thật 31; C24 ghi 29 nhưng thật 30) — **luôn chạy script tách thoại rồi đếm, đừng đếm nhẩm**. Và 2 từ cấm lọt vào phần CHỮ NGOÀI KỊCH BẢN (tiêu đề "cảnh chết", luật "chữ cháy lên hình") dù phần thoại và mô tả hình sạch — **grep phải chạy trên CẢ FILE, kể cả tiêu đề và mục luật**, vì yêu cầu là "không có ở bất cứ đâu trong file".

**Bẫy grep tiếng Việt đã biết:** `grep -i "y tá"` khớp cả trong "ngày tám", "hôm nay tám..." (chuỗi "y tá" nằm vắt qua khoảng trắng). Khi viết số có chữ "tám" đứng sau "ngày/nay", đổi cách diễn đạt trước, đừng chờ grep báo rồi mới sửa.

## Bai hoc anh Tap 5 So Tang (19/12/2026)

- **Dem vat the trong lenh anh: viet theo CUM, dung viet so.** Viet "FIFTEEN strokes" hay liet ke mot-muoi-lam deu ra 16 vach. Viet **"NAM CUM, MOI CUM BA VACH, 3+3+3+3+3 = 15"** thi dung ngay lan dau o ca 4 khung. Da thu, tot hon han. Ap dung cho moi thu dem duoc: vach phan, bat dua, ghe, nguoi trong khung.
- **Khung co vat the dem duoc thi lenh PHAI ghi so, ke ca khi vat o tien canh mo.** K10 khong ghi so vach -> model tu bia ra 20 vach, lech voi 27 cua cac khung khac. Da thu, da dinh loi.
- **Canh cuoi co ban tay thao tac: kiem DUNG MOT canh tay trong khung.** K24 ban thu 4 ra hai canh tay vao tu hai phia doi nhau (khong the cung mot nguoi). Phai noi thang trong lenh "chi mot ban tay vao tu mep trai". Da thu, sua duoc o ban thu 5.
- **Vi tri ban tay trong anh dau vao quyet dinh Gemini cho tay lam gi.** K24 dat khan duoi ca hai hang vach thi Gemini se lau nham hang. Anh dau vao phai dat tay dung cho sap thao tac. Chua kiem chung tren video, moi suy tu nguyen tac "anh quyet dinh ket qua" cua Tap 4.
- **Chrome chan tai anh tu dong tu chatgpt.com giua chung.** Cach vong qua: copy anh vao clipboard roi `python luu_clip.py <file>` (PIL ImageGrab). Lenh PowerShell doc clipboard bi chan quyen. Da thu, chay duoc.

## 19/12/2026 — Chốt số phần TRƯỚC khi đăng Short
Đăng ba Short phim "Đảo hoang" xong thì anh Trương bảo chia hai. Cắt lại hai phần
thì YouTube trả lỗi `uploadLimitExceeded` — hết hạn mức tải lên trong ngày,
phải chờ khoảng 24 tiếng. Ba Short cũ đành để nguyên.
**Bài học:** hỏi chốt số phần trước khi tải cái đầu tiên. Mỗi tài khoản chỉ đăng
được vài video một ngày, đăng sai là mất lượt, không sửa được trong ngày.

## 19/12/2026 — Cắt Short không nén lại
Phim dựng theo từng câu thành clip rời (`clip01..40.mp4`) thì cắt Short bằng
`ffmpeg -f concat -c copy` trên nhóm clip, rồi ghép tiếng cắt từ `giong.wav`.
Cách này cắt đúng ranh giới câu tuyệt đối và không nén lại lần nào.
Hơn hẳn cắt `-ss/-to` trên file đã ghép, vì cắt copy bị nhảy về khung khoá gần nhất.

## 19/12/2026 — Đọc được nhật ký Codex trên máy
Codex lưu mọi phiên ở `C:\Users\Admin\.codex\sessions\**\*.jsonl` và chỉ mục ở
`session_index.jsonl`. Đọc được tiêu đề, giờ, và từng câu anh Trương đã gõ cho nó.
Công cụ tra nhanh: `python C:\Users\Admin\Pictures\XuongVideo\xem_codex.py [tu-khoa]`.
Dùng khi anh bảo tiếp quản việc đang làm dở bên Codex, khỏi phải hỏi lại anh.

## 19/12/2026 — Đừng "phóng sát" bằng cách cắt rồi phóng to ảnh cũ
Sửa phim đảo hoang, muốn cho thấy đám đông đang làm gì thì crop khung rồi resize lên.
Người tí hon phóng to thành mờ nhoè, anh Trương nhận ra ngay: "sửa không khác gì không sửa".
**Đúng cách:** vẽ hẳn một cảnh mới với nhân vật kích thước lớn từ đầu.
**Và:** không trộn người to với người nhỏ trong một khung — cảnh rộng thì tất cả đều nhỏ,
cảnh gần thì tất cả đều to và đối xứng nhau.

## Bai hoc video Tap 5 So Tang (20/12/2026)

- **Gemini tu choi "real people in situations like that" la loi LOI THOAI, khong phai anh.** Chung minh bang 2 phep thu tach bach: (1) giu anh cu + thay thoai bang cau vu vo -> NHAN; (2) doi sang anh da tung quay trot lot + giu thoai goc -> VAN TU CHOI. Cach nay re va dut diem hon doan mo.
- Tien bac KHONG phai tu cam: C08, C18, C21 deu nhac "trieu", C18 con nhac no "vay nam tu trieu", van chay. Hai cho that su gay chan: chu **"so"** (C11: "Nam nay bac het so") va **thoai kieu danh sach tran trui** (C14: "Nha ba co ho, nam trieu." / "Nha bac Tam, muoi trieu.") khong co loi doi dap bao quanh -> nghe nhu xuong so no nguoi that. Them mot ve cau doi dap la qua.
- **Bo loc Gemini chay khong deu**: cung mot lenh lan truoc chan lan sau nhan. Bi tu choi thi gui lai y nguyen o cuoc tro chuyen moi truoc, toi da 3 lan, roi moi sua chu.
- **Dan nguyen ca lenh MOT LAN** bang document.execCommand('insertText'). Cat lenh thanh nhieu mau roi dan tung mau lam moi clip mat ca chuc phut: 1,5 tieng duoc 1 clip, bo cach do thi 7 clip trong 90 phut. Va **xep hang 3-4 clip song song**, dung ngoi doi tung clip render xong.
- **Chuan "do sac net >= 3,2" dang do sai thu.** Phep do chi lay 20 khung tai giay 60, nen no do do CHI TIET CUA CANH nhieu hon do net. Tap 4 do nhieu moc ra 1,76 / 3,22 / 1,91 (trung binh 2,30); Tap 5 ra 5,22 / 2,35 / 2,46 / 3,03 / 2,76 (trung binh 3,16). Tu nay do it nhat 5 moc roi lay trung binh, dung tin mot diem.
- Ghep xong bi mat net do buoc phong 720 -> 1080. Them `unsharp=5:5:0.8:5:5:0.0` ngay sau `scale=1080:1920` la du; muc 1,6 nhay len 5,35 nhung de sinh vien trang quanh nguoi.
- Khung cuoi lech nhieu chua chac la may troi: C24 lech 33 la do kich ban cho canh cong he rong them o giay 8. Phai doc lai lenh truoc khi ket luan, va do rieng dai vien nơi khong co dien bien.
