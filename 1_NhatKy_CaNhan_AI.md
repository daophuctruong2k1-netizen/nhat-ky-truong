# Luồng 1 – Nhật ký cá nhân: mọi tương tác với AI

Mẫu mỗi mục:
```
### [Công cụ] Việc / câu hỏi
- Mình hỏi/giao:
- AI làm:
- Lỗi / vướng:
- Bài học:
- Cảm nhận (tuỳ):
```

---

## 01/12/2026

### [Claude Code] Lịch ghi nhật ký bị mất khi đổi tài khoản
- Mình nhắc: "hàng ngày vẫn chuyển nhật ký lên github đấy nhé", và nói rõ 2 luồng nhật ký phải là "nói chuyện ngữ cảnh", không phải chỉ liệt kê file; thêm ý buổi tối mình tắt máy nên đừng chạy ban đêm.
- AI làm: kiểm tra thì thấy tác vụ nhật ký chỉ còn đăng ký ở tài khoản Claude cũ nên từ sáng 30/11 tới giờ chưa chạy lần nào; tạo lại lịch (đầu tiên 22:02, sau đổi sang 17:02 hằng ngày cho khớp giờ mình còn mở máy); viết lại lệnh của lịch để bắt buộc kể mạch trò chuyện ở cả 2 luồng và quét mọi phiên còn tồn tại; ghi vào bộ nhớ chung là buổi tối mình tắt máy.
- Lỗi / vướng: lịch chạy 17h thì việc làm sau 17h chưa vào nhật ký ngay — lần chạy hôm sau phải ghi bổ sung vào mục của ngày hôm trước.
- Phát hiện: đang có HAI nơi ghi nhật ký cùng đẩy về một kho GitHub — tác vụ Windows GhiNhatKyTuDong ghi ở `Documents\github-backup\nhat-ky-truong`, còn lịch Claude ghi ở `Pictures\NhatKy`. Hai bên đều kéo bản mới trước khi đẩy nên chưa mất dữ liệu, nhưng dễ ghi trùng một ngày.
- Bài học: lịch và tác vụ gắn với tài khoản Claude, đổi tài khoản là mất — sau khi đổi tài khoản phải kiểm lại toàn bộ lịch.

### [Claude Code + Gemini + ChatGPT + Canva] Dự án VINEX: ảnh đăng, cap và 3 video Tết
- Mình giao: soạn bài và ảnh theo phong cách page chính vinexgroup.vn; ghép hộp quà vào phông cho đẹp; xoá icon Gemini; chèn logo công ty góc trên bên trái; rồi làm video.
- AI làm: dùng Gemini (mở trong trình duyệt Claude) dựng phông đỏ sơn mài và phông kem, ghép hộp, thêm deco; xoá icon bằng cách điều khiển app ChatGPT; lưu ảnh hoàn chỉnh vào `Desktop\ANH QUA VINEX` (5 ảnh mẫu hộp + 2 phông nền Gemini); viết cap cho ảnh và 3 cap video; dựng 3 video — 1 bản 36 giây ghép thẻ chữ và 2 clip 15 giây làm trên Canva — rồi gỡ hết tiếng theo đúng ý mình.
- Lỗi / vướng: mình phải nhắc nhiều lần — "m k tự ghép ảnh nữa m k có gu thẩm mỹ" (bỏ hẳn việc Claude tự ghép bằng mã, mọi việc ghép đẩy sang Gemini), "bh t bảo xóa thì xóa k tự ý cắt ảnh", phải lấy ảnh gốc chưa chỉnh sửa, quên chèn logo mấy lần, có lúc gửi lại ảnh còn nhoè. Gemini báo quá tải giữa buổi. Lúc tìm nhạc mình bắt dùng đúng skill nghe đã cài.
- Bài học: đã chốt thành 3 quy tắc ghi vào bộ nhớ chung — không tự ghép ảnh bằng mã; thư mục ANH QUA VINEX chỉ chứa ảnh đã hoàn chỉnh; ảnh đăng bán phải xoá dấu AI, làm nét, dùng ảnh gốc mới nhất và không cắt mất sản phẩm.

### [Claude Code + Gemini] Phim "Về Nhà Là Có Tết" — làm clip C01 đến C06
- Mình giao: gửi lần lượt ảnh K và câu lệnh để mình tự chạy trên Gemini, duyệt từng clip; nửa buổi đổi yêu cầu "xóa cho hết logo không cắt gì hết".
- AI làm: duyệt xong K09 (đủ bộ K01–K09), viết 9 lệnh video C01_video.txt đến C09_video.txt (khoá phong cách, máy quay tĩnh, thoại tách nửa thời gian, người không nói ngậm miệng); soi từng clip mình tải về; dùng công cụ nghe nghe.py dò lại lời thoại (c01 đến c05b-ketqua.txt); đổi cách xoá logo từ "cắt khung rồi phóng lại" sang delogo cộng dán vá một mảng thảm cùng hàng, giữ nguyên 720×1280.
- Lỗi / vướng: C05 chạy lần 1 bị cổng gỗ tự khép lại giữa clip (các clip khác cổng luôn mở) nên thêm câu khoá "cổng luôn mở"; lần 2 mình gửi trùng đúng file cũ (cùng dung lượng, cùng mã kiểm tra) nên vẫn lỗi; C04 máy nghe ra "mỗi năm" thay vì "mọi năm", chờ mình nghe lại.
- Bài học: so mã kiểm tra file trước khi phân tích, đỡ mất công soi lại một clip cũ; lỗi dựng cảnh của Gemini phải chữa bằng câu khoá trong lệnh, không chữa được ở bản dựng.

### [Claude Code] Gói quy trình Veltrix thành skill
- Mình giao: vào kho GitHub H-Veltrix/veltrix-quy-trinh "lấy hết skill về cho t", đọc hết.
- AI làm: đọc toàn bộ kho (trang mẫu, script, phim hậu trường) rồi đóng thành skill `veltrix-quy-trinh`: SKILL.md 8 bước, 4 file hướng dẫn chi tiết, 12 trang mẫu và 61 script. Chi phí 0đ.
- Bài học: script gốc trong kho xoá logo bằng delogo (làm mờ), còn mình vẫn làm bằng crop rồi phóng lại — khi gói thành skill phải sửa cho khớp cách mình làm, không chép nguyên bản cũ.

## 30/11/2026
### [Claude Code] Công cụ nghe video ra chữ + lịch tự ghi nhật ký
- Mình giao: kéo kho nhật ký từ GitHub về, làm cho Claude "nghe" được video, lưu thành skill, và tự cập nhật nhật ký 17h hằng ngày trừ Chủ Nhật.
- AI làm: dựng `_congcu/nghe-video/nghe.py` chạy faster-whisper trên máy (0đ), nghe trọn lời thoại `mi-skillmcp-v6.mp4`; đóng 3 skill dùng được ở mọi phiên (`nghe-video`, `kenh-nhat-ky-ai`, `mau-cau-lenh-mi`); tạo `_congcu/GhiNhatKy.ps1` + tác vụ Windows `GhiNhatKyTuDong` chạy 17h thứ 2–thứ 7.
- Lỗi / vướng: 3 lỗi liên tiếp mới chạy được — thư mục tạm của phiên dài quá giới hạn Windows ("File name too long"); bản `av` trên máy không khớp faster-whisper (`metadata_errors`); cửa sổ lệnh không in được tiếng Việt có dấu.
- Phát hiện: bản `mi-skillmcp-v6.mp4` có một câu lạ ở giây 0 ("Và đó chính là lúc MCP xuất hiện...") không nằm trong kịch bản, đẩy hook thật xuống giây thứ 5 — trái quy tắc hook 2–3 giây đầu. Chưa kiểm tra bản v11 đã đăng.
- Bài học: nghe video ra chữ không cần Whisper API trả phí, nhưng phải chạy từ thư mục có đường dẫn ngắn và phải đọc tiếng bằng ffmpeg rồi đưa mảng số vào mô hình, không đưa đường dẫn file. Kiến thức lâu dài nên để ở skill cấp người dùng, vì bộ nhớ chỉ sống trong một phiên.

### [Claude Code] Tự làm lại quy trình thật cho video "tự làm AI Avatar"
- Mình giao: xem video TikTok mẫu (kênh ai.v.code, 3 bước ChatGPT→Google Flow→tab video), thu thập/làm lại minh hoạ giống hệt, nhưng khi phát hiện ảnh demo đầu có thể trùng mặt người thật thì yêu cầu làm lại bằng chính tài khoản của mình, "y hết như video hướng dẫn nhưng của mình thôi".
- AI làm: ghép + đồng bộ sáng da/nét 8 clip avatar có sẵn; dựng 2 bản minh hoạ (lấy đoạn từ video mẫu, rồi chỉnh vị trí/kích thước theo yêu cầu); sau đó tự thao tác thật trên Google Flow (đã đăng nhập sẵn): tạo nhân vật "Minh" bằng mô tả chữ (tránh phải tải ảnh qua hộp thoại hệ điều hành không tự động hoá được), tạo giọng tuỳ chỉnh, gõ `@Minh` + kịch bản + chọn 9:16, xin duyệt trước khi bấm tốn 15 tín dụng.
- Lỗi / vướng: không tự động hoá được hộp thoại chọn file của Windows và không được tự mở server cục bộ (bị chặn vì lý do an toàn) → né bằng cách dùng ô mô tả nhân vật bằng chữ thay vì tải ảnh.
- Bài học: Google Flow cho tạo nhân vật thẳng từ mô tả chữ, không bắt buộc phải có ảnh — cách này nhanh hơn và né được giới hạn tự động hoá file-upload.

### [Claude Code] Chuyển dữ liệu từ tài khoản Claude cũ + kéo kho GitHub về máy
- Mình giao: trước kia mình dùng Claude ở một tài khoản khác, giờ muốn chuyển hết sang tài khoản này, "tất tần tật từ ngữ cảnh đến dự án skill đã cài"; rồi "lên GITHUB tl của tôi lấy hết nhật ký dự liệu và các dự án về".
- AI làm: nhập file xuất bộ nhớ (zip tải từ tài khoản cũ) thành bộ nhớ dùng chung; tải 2 kho GitHub về `Documents\github-backup` và đối chiếu bằng mã SHA của GitHub để chắc là đủ (nhat-ky-truong 10 commit, lam-phim-hoat-hinh 2 commit); chép 7 dự án bên claude.ai về `Documents\Claude-SaoLuu-TaiKhoanCu`.
- Lỗi / vướng: 7 dự án đó chỉ nằm dưới dạng file trên máy, CHƯA tạo lại trong tài khoản Claude mới nên mở claude.ai không thấy gì; mình hỏi nối hết các trình kết nối thì AI từ chối tự đăng nhập/cấp quyền thay mình và khuyên không nối hết (danh sách hơn 14 nghìn cái, phần lớn không dùng).
- Bài học: đổi tài khoản thì file kéo về được, còn dự án và lịch bên trong tài khoản phải tạo lại tay; việc đăng nhập và cấp quyền luôn phải do mình tự bấm.

### [Claude Code] Cài 5 skill dùng chung từ 2 video TikTok
- Mình giao: gửi 2 link TikTok, "lấy 4 skill này về", rồi "ap dung hết 5 skill này cho tất cả các dự án".
- AI làm: xem video bằng skill watch, soi 5 skill xem có mã lạ không rồi cài vào thư mục skill chung (brainstorming, writing-plans, test-driven-development, theme-factory, web-design-guidelines; frontend-design máy đã có nên bỏ); thêm quy tắc dùng đúng lúc vào CLAUDE.md để phiên nào cũng tự áp. Chiều cài thêm huashu-design. Tất cả 0đ.
- Bài học: skill để ở thư mục chung thì mọi dự án dùng được, không phải nhắc lại từng phiên.

### [Claude Code] Nối lại ngữ cảnh phim rồi sửa dòng khoá nhân vật Mẹ Tâm
- Mình giao: mở phiên mới ở thư mục Pictures và hỏi nói sao để phiên mới hiện đủ dữ liệu phim đang làm.
- AI làm: lần ra phim đang dở thật là "Về Nhà Là Có Tết" (không phải "Gói Bánh Chưng Đầu Tiên" như phiên cũ nói); phát hiện dòng khoá Mẹ Tâm còn ghi "áo bông mỏng màu xanh rêu" trong khi ảnh đã duyệt là tím than và khăn nâu — chính chỗ này làm ChatGPT vẽ sai màu; xin phép rồi sửa hồ sơ phim và file hồ sơ nhân vật; ghi mục "TRẠNG THÁI HIỆN TẠI" ở cuối hồ sơ để tab mới chỉ cần một câu là tiếp được.
- Bài học: hồ sơ nhân vật lệch với ảnh đã duyệt là nguồn lỗi âm thầm — mỗi lần duyệt ảnh mới phải sửa lại dòng khoá ngay.

### [Claude Code + nghiên cứu web] Kịch bản mới "Cành Đào Của Bà" cho kênh Chuyện Làng Việt
- Mình giao: "làm phim đây nhé", dự án mới trên kênh Chuyện Làng Việt.
- AI làm: chạy song song 2 luồng nghiên cứu (quét kênh hoạt hình Tết/làng quê đang lên, và học cách viết thoại có chiều sâu từ MV, TVC Tết), rồi viết kịch bản 58 giây "Cành Đào Của Bà" (ông Sáu, bé Mai, phong cách tranh khắc gỗ, màu đỏ hoa đào chỉ hiện ở cao trào), sửa lại 3 chỗ sau khi có số liệu thật.
- Phát hiện: ngách hoạt hình làng quê Bắc Bộ đã có cả cụm kênh mới mở 1–2 tháng chạy rất đều — vẫn còn khoảng trống nhưng không còn trống hẳn.
- Bài học: thủ pháp mạnh nhất trong thoại Tết là để trẻ con hỏi câu người lớn không dám hỏi.

### [Claude Code + Facebook + Gemini] Dựng nền trang Facebook VINEX
- Mình giao: trang mới tạo 25 ngày chưa đủ tuổi để đổi tên, nên lấy trang cá nhân cũ hơn 600 người theo dõi đổi thành trang bán hàng; "m đổi tên trang cho t"; rồi làm ảnh bìa dựa theo một trang mẫu mình gửi.
- AI làm: hướng dẫn và tự thao tác trên trình duyệt Claude — bật chế độ chuyên nghiệp, đổi tên thành "VINEX - Quà tặng Ocean Park" (khoá 60 ngày), đặt logo tròn, dựng ảnh bìa 1640×856, điền tiểu sử, địa chỉ Ocean Park 2 Hưng Yên, liên kết vinexgroup.vn và 2 dịch vụ; đóng gói BAN-GIAO-TRANG-FACEBOOK.md để sang tab khác làm tiếp.
- Lỗi / vướng: ảnh bìa Claude tự dựng bị mình nhận xét "vẫn đơn điệu chưa chuyên nghiệp lắm" nên phải chuyển sang skill huashu-design, rồi cuối cùng là Gemini/ChatGPT dựng ảnh thật và xoá icon Gemini sau đó.
- Bài học: ảnh bán hàng thì không dùng ảnh Claude tự dựng bằng mã — để Gemini/ChatGPT làm từ ảnh gốc, Claude chỉ lo nguyên liệu, lệnh và xử lý hậu kỳ.

### [Claude Code + nghiên cứu web] Nghiên cứu đối thủ và dựng kho nội dung bán quà Tết VINEX
- Mình giao: "giờ toi muốn phát triển trang này để bán quà tết bạn hãy tìm hiểu phân tích và lên quy trình cho tôi"; lúc AI muốn đăng bài ngay thì mình gạt lại vì chưa phân tích xong, và chốt cách làm "mỗi bộ sản phẩm đăng phải có câu chuyện".
- AI làm: đếm tương tác thật từng bài của 6 trang cùng nghề, tra Thư viện Quảng cáo Meta (một đối thủ khoảng 170 mẫu, cả thị trường khoảng 340 mẫu đang chạy); viết mã bóc 2 catalogue (32 bộ quà và bảng giá lẻ từ 26.000đ đến 520.000đ); tải 15 ảnh mockup và 39 ảnh lẻ; viết 26 bài; ra 4 tài liệu KE-HOACH-BAN-QUA-TET.md, HOC-TU-DOI-THU.md, LICH-DANG-DAN.md, CAC-BUOC-XAY-DUNG.md kèm báo cáo ngày.
- Phát hiện: có trang 31.000 người theo dõi mà mỗi bài chỉ 1–2 lượt thích — số người theo dõi không nói được gì, phải đếm tương tác thật.
- Bài học: nghiên cứu trước, đăng sau; rút được 7 quy luật viết bài có số liệu chứng minh thì bài mới có cơ sở.

## 28/11/2026

### [Claude Code] Đóng gói nhật ký
- Mình giao: nhật ký 2 luồng (cá nhân – mọi thứ với AI; công việc – kế hoạch/kết quả), hằng ngày Claude gửi lên GitHub.
- AI làm: tạo thư mục `NhatKy`, 2 file nhật ký, ghi bù từ 09/11; kho git + file tự đẩy lên GitHub + lịch chạy hằng ngày.
- Bài học: nhật ký cá nhân để kho GitHub **riêng tư**.

### [Google Flow] Tạo nhân vật AI mặt thật "trương"
- Mình làm: lập tài khoản Flow (chỉ cho kênh cá nhân), tạo nhân vật `@trương` bằng mặt mình, giọng "Charon tuỳ chỉnh" nam miền Bắc.
- Claude làm: viết kịch bản gốc video "tạo AI avatar miễn phí" (8 clip ~10s), chốt bối cảnh phòng làm việc đêm + áo polo tối.
- Lỗi / vướng:
  - Đan tay trước bụng → tay lệch tỉ lệ.
  - Quay nghiêng 3/4 → mặt lệch (má tròn, lông mày dày).
  - Dùng khung cuối clip trước làm ảnh tham chiếu → mặt trôi dần qua các clip.
  - Đúng công thức vẫn có lần lệch mặt ngẫu nhiên; bàn/decor cũng trôi.
  - Đứng trước bàn thay vì ngồi; có video hơi tối mặt.
- Bài học: mặt dựa vào `@trương` + câu khoá 100% mặt, góc trực diện; bối cảnh thì đính kèm ảnh khung cuối; mỗi clip tạo 2–3 lần chọn bản tốt nhất. Chốt khuôn prompt rút gọn, chỉ thay phần thoại.

### [Claude Code + muse.ai] Video Mi "Skill và MCP là gì" – bản cuối
- AI làm: ghép 10 giây đầu bản gốc + thân bài đã dựng Video Studio; dò từng khung hình xoá các khung chớp cảnh lỗi 0,1–0,3s; làm thêm bản v12 có minh hoạ.
- Bài học: lỗi chớp cảnh rất ngắn, phải trích từng khung mới thấy.

### [Claude Code + ChatGPT + Gemini] Phim hoạt hình mới "Gói Bánh Chưng Đầu Tiên" (18 clip)
- Mình giao: làm phim ngắn hoạt hình mới, nhân vật Ông Thìn + Bống, bối cảnh hiên nhà.
- AI làm: dùng computer-use điều khiển ChatGPT tạo hồ sơ nhân vật + bối cảnh + 18 ảnh K, Gemini tạo 18 clip, ffmpeg ghép 3 phần + bản FULL.
- Bài học: quy trình làm phim ngắn độc lập (không qua khung n8n/bible.json) vẫn chạy trôi bằng computer-use điều khiển trực tiếp ChatGPT.
- Việc tiếp: chờ anh duyệt kịch bản Phần 4 "Món Quà Giấu Kỹ" (thêm nhân vật Bà Xoan, cần làm hồ sơ mới).

### [Claude Code] Nghiên cứu kịch bản mới + viết "Bát Đũa Chờ Con"
- AI làm: nghiên cứu diện rộng kênh phim ngắn AI + MV "Về Nhà Là Có Tết" (8,3 triệu view) + trend quốc tế "gặp lại chính mình hồi nhỏ"; đề xuất 3 kịch bản mới; viết kịch bản đầy đủ "Bát Đũa Chờ Con" (Mẹ Tâm/Cô Lành/Hoài, 9 clip), chờ anh duyệt.
- Bài học: bám đúng trend Tết đang hot nhất (đoàn viên) để tăng khả năng viral, nhưng đổi tên phim/câu thoại kết khác MV tham khảo để tránh trùng.

### [Google Flow + Claude Code] Thử tạo video rap "xe bay" bằng mặt thật @trương
- Mình hỏi: lấy giọng thật của mình vào Flow được không; muốn làm video kiểu quảng cáo Vikki Digital Bank (rap cạnh siêu xe bay) bằng mặt mình.
- AI làm: xác nhận Flow không có nút ghi âm/khoá giọng thật (chỉ giọng AI dựng sẵn); dùng skill `watch` phân tích video TikTok Vikki; cảnh báo bản quyền thương hiệu/bài hát, đổi sang nhạc không lời; viết prompt `@me` thay nhân vật; viết quy trình riêng `QuyTrinh_VideoNhacMatThat.md` (7 bước, dùng Wan2.2-Animate chế độ Move, chưa chạy thử).
- Lỗi/vướng: clip Flow bị báo "vi phạm chính sách" khi câu lệnh ép quá mạnh "bắt buộc giữ nguyên 100% khuôn mặt, không đổi má/hàm/cằm" — nghi bộ lọc chống deepfake; câu CTA "để lại bình luận, mình gửi tận tay" cũng nghi bị chặn vì giống mời thu thập thông tin.
- Bài học: câu lệnh Flow không nên ép khuôn mặt bằng từ tuyệt đối ("bắt buộc", "100%") và tránh lời kêu gọi để lại thông tin cá nhân kiểu mời chào — dễ bị chặn chính sách, nên viết tự nhiên hơn.

### [Claude Code] Cập nhật KyNang_ThamKhao.md — nghiên cứu Seedance/Wan2.2-Animate + kỹ thuật đồng bộ màu da
- AI làm: tra nguồn mở (slopcore, seedance2-skill, awesome-seedance) làm MV theo nhịp; cài skill `seedance-prompt-en` (0đ); đo + chỉnh độ sáng da bằng ffmpeg (signalstats + eq) để đồng bộ 8 clip avatar @trương (lệch từ ~70–134 giảm còn ~106–116).
- Bài học: máy card 4 GB VRAM không chạy được Wan2.2-Animate cục bộ, phải dùng bản web (Hugging Face Space, có hàng chờ).

## 27/11/2026
### [Claude Code] Video Studio
- Vướng: mất dấu thư mục máy chủ Video Studio (nằm trong thư mục tạm của phiên cũ) → phải dò lại bằng PowerShell.
- Bài học: công cụ quan trọng không nên để trong thư mục tạm.

## 26/11/2026
### [Claude.ai → Claude Code] Chuyển hồ sơ kênh Nhật Ký AI sang máy
- Mình làm: tải gói `nhat-ky-ai-project.zip` từ dự án claude.ai, giải nén vào `Pictures`.
- Quyết định: trang phục + bối cảnh của Mi đổi theo từng video; ranh giới cứng: luôn thanh lịch, không hướng "sexy".
- Giao vai: Claude Code lo việc tìm/phân tích video viral (skill `watch`, yt-dlp), Claude.ai chỉ nhận báo cáo.
- Bài học: không cần Whisper API trả phí, skill `watch` làm được 0đ.

## 21/11/2026
### [Claude.ai] Đổi hướng kênh
- Quyết định: kênh không bán quần áo nữa; Mi là chủ kênh kể hành trình xây kênh bằng AI. Tên kênh "Nhật Ký AI". Giọng + khẩu hình tạo thẳng bằng muse.ai.

## 20/11/2026
- Quy tắc caption: chỉ video đầu ngày nhắc "Ngày X"/"100 ngày".

## 14/11/2026
### [Claude Code] Trang web Xưởng Video trên máy
- AI làm: web 127.0.0.1:7788 dùng chung dữ liệu với bot Telegram (xem prompt, tải lên, duyệt, ghép).

## 11/11/2026
### [Claude Code] Quy trình tối ưu + giao việc "tự cải thiện"
- Mình giao: mỗi lần duyệt/sửa/ghép, Claude tự ghi bài học vào `KyNang_ThamKhao.md` và tự sửa bot.
- AI làm: quy trình 9 bước, hồ sơ phim mới "Chú chó chờ cổng", bot xuất bản 1080×1920.

## 09/11/2026
### [Claude Code] Cài n8n + bot Telegram
- Vướng: Node 26 không chạy được n8n; gỡ bằng quyền admin thất bại; token bot lộ qua ảnh chụp.
- AI làm: cài Node 22 portable + n8n 2.35.7, bot @XuongVideoAI_bot, WF1–WF6 (0đ).
- Bài học: không gửi token qua chat/ảnh; tự dán token vào n8n.

### [ChatGPT + Gemini + Claude] Phim "Chuyện Tết Quê Nhà" Tập 1
- Bài học lớn: giữ nguyên bối cảnh; duyệt ảnh so mọi khung cũ cùng địa điểm; góc rộng; prompt Gemini luôn có STATIC CAMERA; sửa ảnh 1–2 thay đổi/lần; sửa 2 lần chưa được thì mở chat mới.
