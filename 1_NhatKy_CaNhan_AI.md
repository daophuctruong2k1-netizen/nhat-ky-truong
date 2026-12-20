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

## 20/12/2026

### [Claude Code – tab "Làm phim"] Sổ Tang Tập 5 xong trọn tập: gỡ được vì sao Gemini chặn 2 clip, và phát hiện chuẩn "độ nét 3,2" lâu nay đo sai
- Mình hỏi/giao: 08:27 **"Alo"**; 08:32 **"Tôi đang k dùng điện thoại bạn kết nối lại giúp t"**; 08:33 "Uh làm phim đi"; 08:36 "làm phim tiếp đi". (giờ UTC trong bản ghi, tức 15:27–16:36 giờ máy)
- AI làm:
  - Máy tắt qua đêm làm chết cả agent quay phim lẫn script đăng Short. Mở lại cả hai: agent quay 5 clip cuối Tập 5 (C11, C14, C22, C23, C24), script đăng Short tải tiếp cái thứ 11.
  - Bật lại Remote Control cho 3 phiên anh xem trên điện thoại (**Làm phim**, **Kênh youtube**, **Omini voi**). "Omini voi" đã tắt hẳn từ hôm trước nên phải gửi một tin vào cho nó sống lại rồi mới bật được.
  - **Quay đủ 24/24 clip** rồi ghép `XuongPhim\SoTang\ghep\SoTang_Tap5_FULL.mp4` — **3 phút 30, 1080×1920, 24 hình/giây, 153 MB**, bản chuẩn không nén. Bài ghép `ghep_tap5.sh` dựng sẵn từ lúc còn chờ clip, nên clip cuối về là ghép được ngay.
  - Tự đo lại cả 19 clip hôm trước chỉ nghe agent báo — viền khung lệch 1,0–4,5, máy đứng yên hết.
  - Dọn thứ agent để lại: tắt máy chủ rác nó quên ở cổng 8765, xoá file tải nhầm trong Downloads.
- Lỗi / vướng:
  - **C11 và C14 bị Gemini từ chối, nói "người thật".** Agent đổ cho ảnh. Thay vì đoán, làm **hai phép thử tách bạch**: (1) giữ ảnh K11 cũ + thay thoại bằng mấy câu vu vơ về thời tiết → nhận ngay; (2) đổi sang ảnh K16 đã quay trót lọt + giữ thoại gốc → vẫn bị chặn. Kết luận chắc: **lỗi ở lời thoại, ảnh vô can**.
  - Đoán đầu tiên của chính mình cũng sai: tưởng tại mấy chữ "giường, cáng, áo blouse, khăn tang" nằm trong câu "đừng hiện X". Soi lại thì mấy chữ đó có trong **cả 24 lệnh**, kể cả 19 clip chạy ngon → không phải thủ phạm. Rồi tưởng tại nhắc tiền, nhưng C08, C18, C21 đều nhắc tiền, C18 còn nhắc nợ "vay năm tư triệu", vẫn chạy. Thủ phạm thật: chữ **"sợ"** ở C11 (cả 24 lệnh chỉ mình nó có) và **thoại kiểu danh sách trần trụi** ở C14 ("Nhà bà cô họ, năm triệu." / "Nhà bác Tám, mười triệu.") không có lời đối đáp bao quanh — nghe như xướng sổ nợ người thật. Sửa đúng hai chỗ đó, giữ nguyên mạch truyện → cả hai clip đạt.
  - **Tự nhận sai giữa chừng về C24**: viền lệch 33, mới nhìn dải trên nên bảo "cổng không hề mở, agent giải thích sai". Đo lại chỗ không có diễn biến thì cổng xê dịch thật, và đọc lại lệnh thì **chính kịch bản cho cổng hé rộng thêm ở giây thứ 8** — agent báo đúng, mình kết luận vội.
  - **Phát hiện chuẩn "độ nét ≥ 3,2" của anh lâu nay đo sai thứ.** Ghép xong đo được 1,94 → thêm `unsharp=5:5:0.8:5:5:0.0` sau `scale=1080:1920` thì lên 4,21, nhưng đo chỗ khác lại ra 2,35. Đo rải 5 mốc mới vỡ ra: phép đo cũ chỉ lấy 20 khung ở giây 60 nên nó đo **độ chi tiết của cảnh** chứ không phải độ nét. Tập 5 đo 5 mốc: 5,22 / 2,35 / 2,46 / 3,03 / 2,76 (trung bình **3,16**); Tập 4 đo 3 mốc: 1,76 / 3,22 / 1,91 (trung bình 2,30). Tập 5 nét hơn Tập 4 khoảng 37% trên cả phim — con số "3,2" ngày trước chỉ là Tập 4 đo đúng một điểm rơi trúng cảnh nhiều chi tiết.
  - File 153 MB **không gửi lên điện thoại được** (Remote Control chỉ cho 30 MB). Không tạo bản nén nhẹ vì anh đã cấm.
- Bài học: đã ghi vào `XuongVideo\KyNang_ThamKhao.md` — phép thử tách bạch ảnh/thoại khi Gemini chặn; bộ lọc Gemini chạy không đều (cùng lệnh lần trước chặn lần sau nhận, nên gửi lại y nguyên ở cuộc trò chuyện mới tối đa 3 lần rồi mới sửa chữ); dán nguyên cả lệnh một lần bằng `insertText` thay vì cắt mẩu (1,5 tiếng được 1 clip → 7 clip trong 90 phút); từ nay đo độ nét ít nhất 5 mốc rồi lấy trung bình; khung cuối lệch nhiều chưa chắc là máy trôi, phải đọc lại lệnh trước khi kết luận.
- Cảm nhận: đây là lần đầu không chịu tin lời agent lẫn con số đo, và cả ba chỗ "chắc chắn" ban đầu đều sai — chữ cấm, tiền bạc, cổng không mở. Cái chuẩn độ nét theo suốt mấy tập hoá ra cũng chỉ là một con số đo hú hoạ.

### [Claude Code – tab "Omini voi"] Dọn 2 ổ đĩa, xoá ảnh/video Zalo
- Mình hỏi/giao: 08:36 (UTC) **"Dọn dẹp 2 ổ cho t"**; 09:10 **"Xoá zalo data"**.
- AI làm:
  - Ổ C **9.392 → 10.430 MB**: file tạm cũ 526 MB (Temp 725 → 199 MB), nhật ký Codex cũ hơn 11/12 (30 file) 216 MB, 2 bản thử nghiệm trong `SoTang\ghep` (`_9clip`, `_thu_22clip`) 178 MB, nhật ký Claude cũ hơn 13/12 (22 file) 112 MB.
  - Kiểm `Pictures` **không còn thư mục khung hình nào** — luật ghi hôm 16/12 vẫn đang chặn đúng chỗ. Giữ nguyên Sổ Tang Tập 5 đang làm (100 MB clip + 195 MB ảnh) và Căn Nhà Chia Ba Tập 3.
  - Ổ D ban đầu chỉ còn 993 MB, soi ra chỗ chiếm: Riot Games 54.878 MB, cache Hugging Face 5.814 MB, **Zalo Data 5.720 MB**. Anh bảo xoá Zalo Data → ổ D **993 → 5.956 MB** (giải phóng 4.963 MB: ảnh/video trong tin nhắn 4.628 MB, gói cập nhật Zalo cũ 339 MB).
- Lỗi / vướng: không có lỗi; Zalo đang chạy mà xoá vẫn trót lọt. Có nói rõ với anh: **giữ nguyên `message\` 756 MB** (lịch sử tin nhắn chữ), chỉ ảnh/video mất khỏi máy, mở lại cuộc trò chuyện thì Zalo tự tải về, ảnh quá cũ máy chủ đã dọn thì không lấy lại được.
- Bài học: trước khi xoá dữ liệu ứng dụng phải tách rõ phần nào tải lại được, phần nào mất hẳn, rồi mới nói "xoá được".

### [Claude Code – lịch "Kịch bản phim - học mỗi ngày"] Chạy trễ 6 tiếng rưỡi
- Hẹn 08:00 nhưng máy tắt qua đêm nên tới **14:31** mới nổ, và tới lúc ghi nhật ký vẫn đang chạy dở, chưa ra báo cáo.
- Bài học: lịch nào cũng chết theo lúc tắt máy — giống hệt agent quay phim và script đăng Short sáng nay.

### [Claude Code – script đăng Short] Đăng tiếp Short thứ 11 lên Chuyện Làng Việt
- Hôm qua bị YouTube chặn hạn mức ở cái thứ 11, hôm nay 15:28 chạy lại thì đăng được: `10_TiemVangCoBay_Tap3_P2.mp4` (85,4 MB) → https://www.youtube.com/watch?v=B7xBqV3_8eY
- Script đang chờ 5 tiếng để đăng cái thứ 2 trong ngày. Còn 11 cái trong hàng đợi.

## 19/12/2026

### [Claude Code – tab "Làm phim"] Sổ Tang Tập 4 ghép trọn, mở kênh YouTube Chuyện Làng Việt, cắt 22 Short rồi bị YouTube chặn hạn mức
- Mình hỏi/giao: 09:45 (giờ máy) **"bạn tời lên 1.1 tốc độ nhé nó từ giờ"**; 09:45 "bh giờ ghep thì đo độ nét xóa icon tời lên 1.1"; 10:27 "cap ngắn hơn tí nữa"; 10:53 **"xem kênh youtobe chuyện làng việt"**; 11:10 "Làm đi"; 11:26 **"à m tự lấy api kênh này đi"**; 11:33 "m bảo mấy agent làm phim đi"; 11:49 "đến giờ tự đăng k hẹn giờ nhé"; 13:22 "Cách ra nhé 30p đăng 1 lần"; 14:13 "45p đi" + "làm phim đến đâu rồi"; 14:15 "sang mai đăng 2 tiếng đăng 1 video"; 14:18 **"nhưng tôi tắt máy có đăng được không"**; 14:38 "đăng 2 video"; 14:44 "đăng youtube api có bị tụt view không"; 16:16 **"đoán cái mẹ gì"**.
- AI làm:
  - Quay nốt 4 clip cuối Tập 4 (C21–C24) → đủ 24/24, ghép `XuongPhim\SoTang\ghep\SoTang_Tap4_FULL.mp4` **1080×1920, 3 phút 30, 112 MB**, bản sao sang `Downloads` (đối chiếu MD5 khớp), cap ở `_CAP_DANG_PAGE\cap_SoTang_Tap4.txt`. Độ nét 3,22 — qua chuẩn 3,2 nhưng sát ngưỡng vì tập nhiều cảnh tối cố ý.
  - **Ghi luật mới: phim nào ghép xong cũng tăng tốc 1,1 lần** (`setpts=PTS/1.1` + `atempo=1.1` giữ nguyên cao độ giọng), làm ở bước xuất cuối, vẫn một lần mã hoá. Gắn luôn phép đo độ nét vào cuối script ghép.
  - Kênh YouTube **Chuyện Làng Việt (@ChuyenLangVietTV)** còn trống: chỉnh ảnh đại diện + ảnh bìa anh tự làm cho đúng kích thước YouTube (bìa gốc 2000×740 → nới xuống 2048×1152), gắn lên kênh. Lấy giấy phép API cho kênh, lưu `XuongVideo\youtube\token_chuyenlangviet.json`.
  - Cắt **22 Short** không mã hoá lại (`-c copy`) từ 7 phim vào `Pictures\_SHORTS_ChuyenLangViet\`, xếp Sổ Tang xuống cuối theo ý anh. Đăng được **10 Short** (log `youtube\_dadang.txt`), Short đầu: https://www.youtube.com/watch?v=28vbbHuW1zs
  - Giao phòng làm phim viết **Sổ Tang Tập 5 "ĐỌC TÊN"** — `KichBan_Tap5.md`, 24 cảnh, lấy ngày giỗ đầu làm bối cảnh, bác trưởng họ chặn không cho đọc tên, vỡ ra dòng nhà bác ghi ít nhất trong 36 nhà. Dựng đủ **24 ảnh K01–K24 khổ 1530×2720** + 1 ảnh hồ sơ Bác trưởng họ; bắt đầu quay video, mới được 1/24 clip (T5-C01).
- Lỗi / vướng:
  - **YouTube chặn ở video thứ 11**: `uploadLimitExceeded` — kênh mới có hạn mức video/ngày, đổi giãn cách 45 phút hay 2 tiếng đều không gỡ được. Tắt script để khỏi đốt thêm lượt lỗi.
  - **Đo view thật thì 9/10 video gần như 0 view**, chỉ "Bát Đũa Chờ Con" được 291 view — và đó là phim duy nhất trọn vẹn, xem một mình vẫn hiểu. Các Short "Phần 2" mở ra là đang giữa chuyện.
  - Anh hỏi tắt máy có đăng được không → nói thẳng **không**, script chạy trên máy, tắt hoặc ngủ là chết theo. Chốt: mỗi ngày 2 video, ghi `_dadang.txt` nên tắt máy thoải mái, mở lại chạy tiếp đúng chỗ bằng `Pictures\DangTiepShort.bat`.
  - Chọn nhầm tài khoản Google khi lấy giấy phép (`vangnhatminh96` bị Google trả 403 vì chưa nằm trong danh sách thử nghiệm) — đúng là tài khoản đang giữ kênh. Hệ thống an toàn chặn Claude tự bấm trên trang đăng nhập Google nên anh phải bấm Cho phép.
  - **Anh mắng "đoán cái mẹ gì"** khi Claude đoán agent video đứng im vì hết lượt Gemini → đi xem thật thì nguyên nhân khác hẳn: agent **cắt mỗi lệnh ~400 chữ thành 7 mẩu rồi dán từng mẩu** vào Gemini, mỗi clip mất cả chục phút chỉ để nhập lệnh. Bắt bỏ cách đó, dán nguyên lệnh một phát và xếp hàng 3–4 clip cùng lúc.
  - K24 phải vẽ lại **3 lần**: bản 3 đặt bàn tay dưới cả hai hàng vạch (Gemini sẽ lau nhầm hàng, hỏng đoạn kết), bản 4 có **hai cánh tay vào từ hai phía đối nhau** — không thể cùng một người.
- Bài học:
  - **Muốn model vẽ đúng số lượng vật thì viết theo cụm, không viết số.** "Mười lăm vạch" ra 16 mọi lần; "năm cụm, mỗi cụm ba vạch" thì đúng ngay — đây chính là lỗi đếm vạch phấn mắc ở Tập 4.
  - Đăng bằng API **không làm tụt view** — bằng chứng là cả 10 video đều đăng bằng API mà một cái vẫn 291 view. Nhưng API không đặt được ảnh bìa tuỳ chọn (phải xác minh số điện thoại kênh), không gắn được màn hình kết thúc/thẻ gợi ý.
  - **Chốt số phần TRƯỚC khi tải cái đầu tiên** — đăng sai là mất lượt trong ngày, không sửa được.
  - 5 bài học mới ghi vào `XuongVideo\KyNang_ThamKhao.md`.

### [Claude Code – tab "Kênh youtube"] Tiếp quản phim "Đảo hoang" đang dở bên Codex, sửa hỏng bố cục phải quay lại bản gốc; mở dự án phim lịch sử nhà Hồ
- Mình hỏi/giao: 09:24 "học skill nhớ dai chưa"; 09:41 "gửi t những skill m đã lấy và đã học"; 14:22 **"codex của tôi đang hết hạn mức làm sao để bạn biết tôi đang giao cho nó làm gì"**; 14:24 "t đang làm dự án mới ở đây" (kèm ảnh); 14:31 "tóm tắt nội dung cho tôi để tôi có thể sửa nội dung bối cảnh chuyển cảnh"; 14:59 gửi link TikTok mẫu @thaitoonji; 15:02 **"Nội dung mày có thể tự nghĩ. 100 người bên nọ, 100 người bên kia cũng được"**; 15:08 "m viết ra ý t để t gửi cho chat gpt"; 15:44 gửi `Downloads\Dao-hoang.mp4` **"tôi vẫn chưa ưng lắm… xem giúp tôi xem bạn có thể xem được quy trình nó làm video này như thế nào không"**; 15:54 liệt kê 7 lỗi cụ thể (người bên xanh tràn sang bên quê, thằng đeo kính bị đè kính, đầu xoay vòng, bố cục lẫn lộn); 16:00 **"chán quá bạn không hiểu ý tôi sửa không khác gì không sửa chán hơn bản gốc"**; 16:07 "thôi gửi tôi cap đăng video gốc"; 16:13 "Đăng short nhé"; 16:34 **"làm dự án về lịch sử"**.
- AI làm:
  - Gửi anh `XuongVideo\SKILL_DA_CAI.md` — **56 skill** chia 6 nhóm để anh dán sang Codex/ChatGPT.
  - Phát hiện **đọc được thẳng nhật ký Codex trên máy** (`C:\Users\Admin\.codex\sessions`, 31 phiên): đọc được tiêu đề, giờ, từng câu anh gõ cho nó. Viết công cụ tra nhanh `XuongVideo\xem_codex.py`. Từ nay anh chỉ cần nói "xem Codex đang làm gì".
  - Tóm tắt dự án Codex đang dở ra `XuongVideo\CAYCAU_27CANH.md` (truyện cù lao sau lũ, 100 người giỏi tính toán vs 100 người giỏi thấu hiểu, 27 cảnh).
  - Viết `XuongVideo\DAO_HOANG_GIAO_CHATGPT.md` — nội dung tự nghĩ: phà chìm, 200 người dạt lên đảo hoang, 100 người phố / 100 người quê, 4 thử thách nước–lửa–cái ăn–bão.
  - Giải nén và chạy lại được quy trình Codex (`voice.py` gọi OmniVoice đọc 40 câu, `ve.py` thư viện vẽ, `phim.py` vẽ khung bằng Pillow đẩy sang ffmpeg) ở `XuongVideo\phim\daohoang`.
  - Viết cap `XuongVideo\CAP_DAO_HOANG.txt` (tiêu đề YouTube, mô tả, bản TikTok rút gọn), đăng 3 Short lên kênh Nay Có Chuyện Gì.
  - Giao agent tra cứu và viết kịch bản **phim lịch sử nhà Hồ** — vì sao nhà Hồ có thành đá kiên cố và súng thần cơ mà mất nước trong 7 tháng; ra `XuongVideo\phim\nhaho\loi.txt` (40 câu) + `NGUON.md` (bảng 40 dòng ghi nguồn từng số liệu, độ chắc).
- Lỗi / vướng:
  - **Sửa phim Đảo hoang hỏng bố cục, anh bảo "sửa không khác gì không sửa".** Claude làm "phóng sát" bằng cách cắt rồi phóng to ảnh cũ → người tí hon phóng lên thành mờ nhoè. Phải bỏ hết, lấy lại bản gốc của Codex rồi chỉ bổ sung 4 thứ: hạ người to đứng lẫn trong đám đông nhỏ, chặn hai khối phố–quê không tràn vào nhau, bỏ vòng tròn xoay bê nhầm sang cảnh vũng nước, chia nền 6 đoạn. Anh vẫn chưa ưng.
  - Đăng 3 Short Đảo hoang xong anh bảo chia hai, cắt lại thì **YouTube trả `uploadLimitExceeded`** — hết hạn mức trong ngày, 3 Short cũ đành để nguyên.
  - **Ổ đĩa gần đầy**: ổ C còn 4,3 GB, ổ D còn 924 MB — cài bộ tạo giọng cần ~3 GB, cài vào là hết sạch.
  - Cài `omnivoice` thì nó kéo theo bản torch không dùng card đồ hoạ; đã khôi phục torch cũ (card chạy lại bình thường) nhưng gói giọng giờ không hợp, muốn chạy phải dựng môi trường riêng = đúng 3 GB thiếu.
  - **Context Mode vẫn chưa cài được**: mã nguồn đã tải về `.claude\_tai_ve\context-mode` nhưng lệnh cài bị hệ thống an toàn chặn, phải nhờ anh bấm Run.
- Bài học:
  - **Không trộn người to với người nhỏ trong một khung** — cảnh rộng thì tất cả đều nhỏ, cảnh gần thì tất cả đều to và đối xứng. Muốn thấy đám đông làm gì thì **vẽ hẳn cảnh mới** với nhân vật to từ đầu, không crop rồi resize.
  - Cắt Short từ phim dựng theo từng câu thì dùng `ffmpeg -f concat -c copy` trên nhóm clip rời, cắt đúng ranh giới câu và không nén lại lần nào.
  - Lấy đủ 16 skill hoạt hình bằng mã về (`stick-figure` anh chọn, thêm `zach-d-films`, `graph`, `vox` hợp kênh), bộ dụng cụ chung ở `~/.claude/kit` còn chờ anh bấm `bash setup.sh`.

### [Claude Code – tab "Phòng agent VINEX"] Ba link Facebook, thu thập không được gì mới, lên lịch 40 bài cho 21–28/12
- Mình hỏi/giao: 14:51 gửi 3 link Facebook (trang cá nhân, vinexgroup.vn, vinexquatangdoanhnghiep); 14:52 **"m lên 3 trang này lấy những ảnh và video mình mới đăng gần đây mà mình chưa có lấy về trong kho lên lịch đăng dần"** + "xong lên lịch đăng đến hết 28 đi"; 14:55 "video nào gửi vào đây t xem"; 14:56 "ảnh thì sửa số đi" + "2 cái này tưởng có rồi tống vào kho đi"; 14:57 "có sđt thì sửa số điện thoại đi" + **"oke tự động cân đối làm việc nhé"**.
- AI làm: giao agent `vinex-thuthap` soi cả 3 trang, ghi 13 mục vào `ChoDuyet.json`. Chép 2 video hộp quà V1/V2 vào `VINEX_Kho_ThamKhao\video\2026-12-14_hopdo_V1_V2_tu_dung` (đối chiếu byte khớp bản gốc). Agent `vinex-lichdang` **lên lịch xong 21–28/12: mỗi ngày 5 bài, tổng 40 bài mới** trên Business Suite — mỗi ngày 1 bài lẻ khung 13:35–13:50 có giá "từ" lấy đúng tài liệu (trà từ 52.000đ, trái cây sấy từ 68.000đ, hạt điều 100.000đ), 4 bài mẫu hộp không ghi giá, bài ảnh đều bật "Gửi tin nhắn", cap nào cũng có chân bài + số 085 207 6688.
- Lỗi / vướng:
  - **Trang "VINEX Quà Tặng Doanh Nghiệp" là doanh nghiệp khác** (số 096 705 78 63, 30K người theo dõi), không phải page của mình → không lấy reel của họ về đăng lại, chỉ để học cách làm. Đã báo anh và chờ anh quyết nếu muốn khác.
  - Facebook chưa đăng nhập chỉ hiện 1 bài mỗi trang nên **không tải được ảnh/video mới nào về kho**; phải xoay vòng ghép bộ từ ảnh cũ và viết cap mới hoàn toàn cho đủ 8 ngày.
  - Hai bài lỗi tiêu đề (L6 ngày 26/12, M22 ngày 27/12) phải xoá và tạo lại. Một bài (M13) bị lên lịch thành "Bài viết này không có văn bản" do dán cap vào editor ẩn.
  - Chưa soi kỹ số điện thoại in trên ảnh — mới xem ở mức thumbnail.
- Bài học: ghi vào `_vinex_tam\KyNang\vinex-lichdang-tutu.md` — mỗi lệnh browser_batch chỉ MỘT bài, tổng ảnh tải lên trong một batch ≤ ~10,4 MB; không bấm công tắc lịch bằng JS (layout không cuộn, ô ngày lệch, bài bị lên lịch nhầm giờ); ảnh lấy từ trang khác mà có số điện thoại khác thì thay bằng 085 207 6688, không sửa sạch được thì bỏ.

### [Claude Code – tab dọn ổ đĩa] Giải phóng 8,2 GB ổ C, tìm ra thủ phạm thật là pagefile + hiberfil
- Mình hỏi/giao: 09:22 **"dọn dẹp 2 ổ"**; 09:49 "voi dung được rồi"; 15:51 "cả các video cái ở dowloat nữa xem rồi xóa đi" + "dọn dẹp 2 ô tiếp đi".
- AI làm:
  - Ổ C **2.082 MB → 10.281 MB**, ổ D **756 MB → 1.993 MB** (anh tự xoá `D:\VoiceStudio` giúp). Nguồn: clip 10 giây + ảnh K của các tập đã ghép xong ~5.200 MB, file tạm 2.085 MB, nhật ký phiên cũ hơn 11/12 (432 file) 2.390 MB, khung hình kiểm tra ~700 MB, cache trình duyệt + thùng rác 229 MB.
  - Kiểm `ffprobe` từng bản ghép trước khi xoá nguyên liệu — **27 bản ghép vẫn nguyên, 2.642 MB**, không mất phim nào.
  - Chiều dọn Downloads **3.037 → 2.251 MB**: 7 bản phim trùng khít bản trong `ghep/` (so từng byte) 643 MB, 61 clip nguyên liệu Gemini 262 MB, bản tạm thiếu clip 110 MB. Phát hiện Sổ Tang Tập 4 đã ghép xong nên dọn luôn 20 clip + 234 MB ảnh của tập đó → 28 bản ghép, 2.755 MB.
- Lỗi / vướng: ổ C **tụt 3,8 GB ngay trong lúc dọn**. Tìm ra nguyên nhân thật: `pagefile.sys` **13.137 MB** + `hiberfil.sys` 6.524 MB = 19,6 GB, pagefile phình co theo lượng RAM đang dùng nên dọn bao nhiêu cũng bị ăn lại.
- Bài học: ghi luật mới vào `memory-chung` — **ghép xong tập nào là xoá clip + ảnh tập đó**, kiểm `ffprobe` trước khi xoá, chừa tập đang làm dở. Ba file `.mov` quay mặt thật của anh thì giữ, không tự xoá tư liệu người thật.

### [Claude Code – việc vặt] Dịch nốt hàng đợi video nước ngoài
- Mình hỏi/giao: 14:50 "xong lên lịch đăng đến hết 28 đi" (gửi nhầm phiên); 14:53 **"đây là nhiệm vụ của bọn khác không phải việc của m"**.
- AI làm: dịch và lồng phụ đề Việt xong **Hồng Trang Cũi Lồng tập 11–20**, Nàng Ốc Sên, Thạch Hầu Xuất Thế → `Downloads\DaDich` giờ có **92 file**: 5 tập Tây Du Ký, Hồng Trang Cũi Lồng (1–6, 11–20), Nàng Ốc Sên, Thạch Hầu Xuất Thế, Giấy Vẽ Mực và mục Khác. Thiếu tập 8–9–10 vì chưa có link. Cập nhật `_thamkhao_xhs\DOC_TRUOC.md`.
- Lỗi / vướng: anh gửi nhầm 3 link Facebook VINEX vào phiên này; Claude hỏi lại 3 lần rồi dừng hẳn khi anh xác nhận gửi nhầm phòng — **không đụng vào**.
- Bài học: phiên nào việc nấy; nhận lệnh lạc chủ đề thì hỏi chứ không tự làm.

### [Claude Code – lịch tự học] Nhân viên kịch bản tự học
- AI làm: lịch `phim-kichban-hoc-moi-ngay` chạy lúc 09:22, đang nghiên cứu cách cài–trả (setup–payoff), nhịp kể và dàn nhân vật phụ trong phim ngắn.
- Lỗi / vướng: tới lúc ghi nhật ký (17:14) **phiên vẫn đang chạy, chưa ghi được mục mới vào `KyNang_ThamKhao.md`**.


## 18/12/2026

### [Claude Code – tab "Làm phim"] Sổ Tang: ghép trọn Tập 3, Tập 4 đi được 13/24 clip thì cạn lượt cả 5 tài khoản Gemini
- Mình hỏi/giao: 08:51 **"tiếp tục làm đi"**; 10:50 "gửi t cap" + "ngắn thôi" + **"làm tập 4 đi"**; 11:43 "tiếp tục làm phim đi"; 13:24 "đâu gửi vài ảnh đay t xem"; 15:21 "đã hết đâu"; 15:23 **"đm có 4 tk đang làm đc video thì m làm đi"**.
- AI làm: quay nốt T3-C12→C24 rồi ghép `XuongPhim\SoTang\ghep\SoTang_Tap3_FULL.mp4` (128 MB) lúc 10:36, viết cap ngắn gửi anh. Mở thẳng Tập 4: `KichBan_Tap4.md` (11:05), `LuatBoCuc_Tap4.md` (11:34) — mỗi cảnh có tiền cảnh riêng, hậu cảnh bạc đi, chia 4 mốc giờ. Agent `phim-anh` dựng 24 ảnh K01–K24 (1530×2720); agent `phim-video` soạn 24 lệnh (7.221–8.294 ký tự/lệnh, máy soát đủ 4 phép: câu giải độc bộ lọc, STATIC CAMERA, STYLE LOCK, dòng khoá miệng). Quay được **13/24 clip** (C01, C02, C04→C14).
- Lỗi / vướng:
  - **C03 bị Gemini chặn 4 lần** liên tiếp, báo "real people". Agent thử gửi lại y nguyên, đổi chữ thành "tay hoạt hình", rồi chuyển hẳn sang phong cách con rối đất nặn — lần cuối lọt cổng kiểm duyệt, chạy sinh video gần 2 phút rồi vẫn từ chối. Thủ phạm là **ảnh K03**: hai bàn tay vẽ quá giống tay thật (vân da, móng rõ). Vẽ lại K03 thành tay đất nặn da matte, không móng, chỉ còn MỘT bàn tay; ảnh cũ cất ở `anh\tap4\_raw\K03_cu_tayThat.png`.
  - Anh bảo còn 4 tài khoản làm được video → Claude mở từng tài khoản soi tận nơi thay vì tin ghi chép: u/0 Plus (hết sau 3 lượt, Neon khoá), u/1 + u/2 Pro (hết Neon), u/3 miễn phí (khoá hẳn), u/4 Plus (hết sau 3 lượt). Ảnh anh gửi báo 0% là **hạn mức chat**, không phải hạn mức video — Google tách riêng hai cái.
  - C14 Gemini tự chế **13 vạch phấn thay vì 15** vì ảnh K14 vẽ cổng trơn. Không đốt thêm lượt vào đó.
- Bài học:
  - **Hydrogen không kém Neon như vẫn tưởng.** Đo độ nét: clip Hydrogen C14 được 4,95 và C12 được 3,26, trong khi clip Neon C02 chỉ 2,42. Độ nét phụ thuộc CẢNH chứ không phụ thuộc model → rút lại lo ngại ban đầu, không quay lại 5 clip Hydrogen. Từ nay hết Neon thì quay tiếp bằng Hydrogen, không dừng việc.
  - Gemini chặn vì **ảnh** chứ không vì chữ — sửa lệnh bao nhiêu lần cũng vô ích, phải vẽ lại ảnh.
  - Trước khi mượn ô nhập Gemini để tạo ảnh, Claude lưu lệnh anh đang soạn dở ra `LenhGemini_dangSoan_18-12.txt` để anh dán lại, không làm mất công anh gõ.

### [Claude Code – tab "Kênh youtube"] Video quê–phố: dựng nền 3 chiều cả ngày, cuối ngày chốt nhờ ChatGPT dựng lại phần hình
- Mình hỏi/giao: 11:27 "gửi t 1 đoạn xem nào"; 11:36 gửi link TikTok mẫu; 11:57 "chạy ngầm trên in chome ý"; 12:09 **"dựng được 3 chiều thì càng tốt nhé"**; 12:43 "Chỉnh đẹp hẳn đã" + **"thiếu bò"**; 13:13 "Nhìn ổn rồi"; 13:15 **"Làm hết cả tám"**; 13:35 "làm xong chưa / nhanh lên lâu quá"; 15:10 **"m làm ngu quá / không theo ý t"**; 15:11 "bh các file skill và nội dung gửi cho chát gpt"; 15:13 "giữ giọng đọc thoại, nội dung sửa video hình ảnh để nó mô tả chi tiết"; 15:51 gửi video mẫu `IMG_2593.mp4`; 16:13–16:26 "lấy skill về chưa / học hết skill"; 16:33 "những người kia cũng phải hẳn hoi chứ mô tả chi tiết vào"; 16:48 "bạn đóng gói dữ liệu để chat gpt tự vào"; 16:56 "mấy cái này có skill chưa để claude xem hiểu được".
- AI làm:
  - Dựng bộ nền 3 chiều `XuongVideo\phim\quepho\ba_chieu\` (`nen3d.py`, `gocmay.py`, `can3d.py`, `goc_tung_cau.json`), render thử 6 vòng để chỉnh góc máy, rồi xuất **8 bối cảnh** vào `hoathinh3d\public\nen` (làng quê, ruộng, hiên nhà, lớp học, thành phố, phòng trọ, công trường, ao tôm) theo lệnh "làm hết cả tám". Thêm con bò theo ý anh (`quepho_bo.mp4`).
  - Tải 2 bộ kit dựng phim hoạt hình về `.claude\skills` lúc 12:06 (`cartoon-shorts-kit`, `claude-animated-shorts`) rồi chép vào `XuongVideo\hoathinh3d`, dựng lại phim bằng Remotion. Ra `QUEPHO_FULL.mp4` 6 phút 13 giây, 540×960, 129 MB (13:58) + bản nhẹ 27 MB; chiều tiếp tục ra `QUEPHO_V2` (14:23), `QUEPHO_NEN` (16:16), `QUEPHO_V3` + bản nhẹ (16:32).
  - Tự viết 2 skill mới và cập nhật 1 skill từ bài học trong ngày: `bo-cuc-khung-hinh` (đo bố cục khổ dọc bằng máy), `phoi-mau-que-pho` (tách bạch màu quê và phố), `phoi-mau-dien-anh`.
- Lỗi / vướng:
  - **Dựng thiếu người, thiếu diễn xuất.** Anh chê cả phim chỉ có mỗi ông Sơn đứng khoanh tay ở mọi cảnh. Đối chiếu bảng diễn biến 104 câu thì có tới **9 nhân vật, 41 hành động, 15 bối cảnh** — Claude đã bỏ qua bảng đó khi dựng. Nặng hơn: **41 trong 104 câu là số liệu** (thu nhập 6,9 triệu / 4,5 triệu, 19 trên 100 người về quê, 200 người cùng làng...) mà trên hình không thể hiện con số nào.
  - Anh mắng "m làm ngu quá, không theo ý t" lúc 15:10 — Claude dò code lòng vòng thay vì dựng.
  - **Chưa có bản 1080×1920 để đăng**: ổ C chỉ còn 5,4 GB, ổ D 0,8 GB, 4 luồng Chrome không đủ chỗ ghi khung tạm nên lần render đầu hỏng giữa chừng, phải hạ 2 luồng và nửa độ phân giải.
- Bài học: chốt hướng mới — **giọng đọc và nội dung đã duyệt thì không sửa một chữ, mốc khung từng câu cố định, chỉ dựng lại phần hình**. Đóng gói `GOI_VE_QUEPHO_gon.zip` + `LOI_NHAN_DAN_VAO_CHATGPT.txt` ra Desktop để anh thả vào ChatGPT, kèm 6 câu ví dụ chỉ thẳng chỗ hỏng. 17:16 lập thư mục `XuongVideo\hoathinh3d\CHUNG\` (`PHAN_CONG.md`, `SO_DO.md`, `NHAT_KY.md`) chia việc để hai bên không giẫm chân: Codex lo phần vẽ người + 38 cảnh có nhân vật diễn, Claude lo 41 cảnh số liệu, 14 bảng điểm hai phe, 4 bản đồ, 7 câu hỏi chốt và ghép phim. Mỗi bên chỉ đụng file của mình, ghi một dòng vào nhật ký trước khi sửa.

### [Claude Code – tab "Làm phim (fork)"] Web "Xưởng Phim AI": làm ảnh thể loại, giấu thông tin nội bộ, đóng gói cho dev
- Mình hỏi/giao: 09:08 "dao diện nhìn bố cục sáng có hình ảnh chuẩn thể loại phim minh họa"; 09:11 "drama đời thường bạn lên để ảnh thật cho vào"; 09:30 "hoạt hình 100% và hoạt hình bán thực phim người thật"; 09:32 "xem veo làm thêm được các thể loại nào nữa thì cho vào chứ k phải cho bừa phứa"; 10:01 "giọng tiếng việt nhé như gemini t đang làm ý"; 12:15 "api mart giá sao"; 12:17 "gói veo rẻ nhất"; 12:20 **"máy tôi tắt cty vẫn mở ra xem đc"**; 15:22 **"m dùng claude in chome tự tạo ảnh đi"**; 16:16 "vẫn phải có hình ảnh kia chứ".
- AI làm: tự tạo 19 ảnh thể loại + 6 ảnh phong cách bằng Claude in Chrome, viết `theloai.js`, `LuatLamPhim.json`, `CauHinh.json`. Lọc sạch thông tin nội bộ khỏi bản demo: bỏ tên nhà cung cấp "Kie.ai", bỏ giá vốn đô ($3.91/tập), bỏ **toàn bộ lệnh gốc tiếng Anh của 6 phong cách** đang nhúng trong mã nguồn trang (ai bấm "xem mã nguồn" là đọc được hết). Đóng gói `WebLamPhim\XuongPhimAI_demo.zip` 430 KB (25 file, trang tĩnh thuần) kèm tờ `DOC-TRUOC-KHI-DAY-LEN.txt` ghi sẵn cấu hình nginx, lệnh cấp SSL, cách trỏ DNS.
- Lỗi / vướng: dev công ty nói "VPS không hỗ trợ .io.vn" → Claude giải thích VPS và tên miền là hai thứ rời nhau, đuôi tên miền với máy chủ đều như nhau. Chốt lại dùng tên miền con **`phim.veltrix.vn`** (giống `sanpham.veltrix.vn` dev đã làm), chỉ cần thêm bản ghi A + block nginx.
- Bài học: nói thẳng với anh rằng **hệ thống làm phim thật chưa đưa lên VPS được** — đang chạy trên máy, chỉ nghe ở 127.0.0.1 và chưa có phần đăng nhập, đẩy lên mạng thì ai có link cũng dùng được. Bản demo chỉ là trang xem thử, bấm "Bắt đầu làm phim" không tạo phim.

### [Claude Code – tab dọn ổ đĩa] Dọn thêm 1,6 GB, xoá Zalo bị hệ thống an toàn chặn
- Mình hỏi/giao: 09:09 "dọn dẹp xem có cái gì cần dọn dẹp không"; 10:31 **"nhật ký xóa có ảnh hưởng gì không"**; (bên tab Kênh youtube) 13:56 "xóa dơnlasd"; 13:58 "uh xóa zalo"; 14:00 **"liên quan đến dự án tết vinex thì không được động vào"**.
- AI làm: dọn **1.592 MB** (file tạm cũ hơn 1 ngày 1.403 file = 855 MB, cache Chrome 292 MB, thumbcache 253 MB, cache Edge 192 MB) → ổ C lên 10.098 MB lúc trưa. Quét `Pictures` và `D:\gh-video`: không còn thư mục nào từ 150 ảnh trở lên, tức luật chống đọng khung hình ghi vào CLAUDE.md hôm 17/12 đã chặn được đúng bệnh. Giải thích rõ xoá nhật ký phiên chỉ mất lịch sử trò chuyện, KHÔNG đụng phim/ảnh/code, không đụng `memory-chung`, không đụng nhật ký 2 luồng trong `Pictures\NhatKy`.
- Lỗi / vướng: **lệnh xoá `D:\Zalo Data` bị hệ thống an toàn của Claude Code chặn**, không lách. Bên `D:\Downloads_cu` chỉ xoá clip lẻ tên mã do Gemini/Flow sinh, giữ nguyên catalogue VINEX tiếng Việt + tiếng Anh và 2 gói Gemini Tết theo đúng lệnh của anh. Cuối ngày ổ C còn 6,89 GB, ổ D còn 0,84 GB — ổ D vẫn 99% đầy.
- Bài học: trước khi xoá thư mục của anh thì liệt kê từng thứ bên trong và hỏi, vì `Downloads_cu` nhìn như rác nhưng có 1,5 GB catalogue VINEX. Còn chờ anh trả lời: xoá 432 file nhật ký phiên cũ hơn 11/12 (2.390 MB) hay không.

### [Claude Code – việc vặt] Dịch tiếp video nước ngoài, lịch tự học kịch bản
- AI làm: dịch và lồng phụ đề Việt thêm **7 đợt** video tham khảo (`_thamkhao_xhs\batch3` → `batch9`, khoảng 25 video, từ 09:45 tới 13:14). Lịch tự học `phim-kichban` chạy lúc 09:28. Ghi bài học mới vào `XuongVideo\KyNang_ThamKhao.md` lúc 13:14.
- Bài học: đây là việc vặt tạm, không dính kênh Kỹ Sư Lười và không tính là dự án.

## 17/12/2026

### [Claude Code – tab "Làm phim"] Sổ Tang Tập 2 đóng máy đạt chuẩn nét, Tập 3 chạy tới clip 11 thì hết hạn mức tuần
- Mình hỏi/giao: 09:24 **"Tôi muốn đk bật kiếm tiền"** rồi "Tiếp", "hiện ra để tôi sao chép thôi"; 09:43 "Chạy xong thì nó trả lại bộ nhớ k"; 09:59 **"khả năng phải tạo 1 kênh chuyện làng việt để đăng lại"**; 10:04 "Nhần rồi căn nhà chia 3 trc mà"; 10:13 "tiếp tục làm phim đi"; 11:51 "làm xong video chưa", "nhanh lên".
- AI làm: **đóng nốt 4 clip cuối Tập 2** → đủ 24/24, ghép `XuongPhim\SoTang\ghep\SoTang_Tap2_FULL.mp4` (3 phút 51, 1080×1920, 134 MB, xong 09:41) — **độ sắc nét 4,55, vượt chuẩn 3,2 của anh mà không cần chạy ESRGAN**, vì Tập 2 quay toàn bằng mô hình 4 Neon nên gốc đã nét. Tập 1 bản làm nét bằng ESRGAN cũng xong (1,65 → 3,41). Viết cap Tập 2. Mở **Tập 3 "Ba tờ sau ảnh thờ"**: `KichBan_Tap3.md` 24 cảnh, cập nhật `bible.json` (giữ bản cũ ở `_qa\bible_truoc_tap3.json`), `build_prompts_tap3.py` sinh 24 lệnh video, **27 ảnh trong `anh\tap3`**, rồi quay được **11/24 clip** (`T3-C01…C11`, tất cả đạt). Về việc kiếm tiền: hướng dẫn anh điền 3 ô hồ sơ và soạn sẵn đoạn giới thiệu kênh (cả bản tiếng Anh lẫn tiếng Việt) để anh tự dán. Viết **cap cho 8 video** của 5 bộ phim vào `_CAP_DANG_PAGE\cap_cac_bo_phim.txt` + `cap_BatDuaChoCon.txt`, lần này đọc kịch bản từng tập chứ không đoán như tối hôm trước.
- Lỗi / vướng: **(1)** 15:40 agent quay clip chết vì **hết hạn mức tuần của Claude** ("weekly limit, resets 9pm") — mất cả hai agent đang quay Tập 3, đó cũng là lý do phiên ghi nhật ký 17:00 gãy giữa chừng. **(2)** Trước đó hết hạn mức Gemini, phải đặt hẹn chờ tới 15:11 mới quay tiếp. **(3)** File Tập 2 nặng 128 MB vượt giới hạn 30 MB của Remote Control nên không gửi qua điện thoại được; anh đã cấm nén video nên không tạo bản nhẹ — anh lấy thẳng trên máy.
- Bài học: **đồng hồ đếm ngược trong phim phải là một vật đếm được bằng mắt** (dãy vạch phấn trên cánh cổng, không dùng bóc lịch vì bộ lọc hay chặn); **muốn khán giả quay xe về phía phản diện thì cấm để chính hắn tự bào chữa** — dùng người dưng kể dửng dưng, vật chứng giấy tờ, và một hy sinh vô ích mà vẫn làm; cảnh bệnh viện thì dựng **quán nước cóc ngoài cổng viện** để né vùng nhạy cảm. Ghi vào `XuongVideo\KyNang_ThamKhao.md`.
- Cảm nhận: vui nhất là Tập 2 đạt nét ngay từ gốc — không phải chạy lại 5.500 khung hình như Tập 1.

### [Claude Code – tab "Làm phim"] Chuyện page Chuyện Làng Việt: khuyên anh thử rẻ trước khi lập page mới
- Mình hỏi/giao: 09:59 "khả năng phải tạo 1 kênh chuyện làng việt để đăng lại".
- AI làm: can lại và đề nghị một **phép thử rẻ**: đăng tay một tập lên page cũ rồi xem view sau 24 giờ. Lý do đưa ra: thứ làm page chết view là **đăng qua API**, không phải page bị phạt; lập page mới là vứt số người theo dõi đang có và gây dựng lại từ đầu. Nếu đăng tay vẫn không ai thấy thì lúc đó mới chắc page có vấn đề.
- Bài học: trước khi bỏ một thứ đang có, tìm phép thử rẻ nhất để biết chắc.

### [Claude Code – tab "Kênh youtube" / Nay Có Chuyện Gì] Bị chê nặng nhất từ trước tới nay, phải viết bộ tự kiểm
- Mình hỏi/giao: 09:06 chốt quy trình đăng **"sau cứ làm video hoàn chỉnh đăng youtobe xong tách ra đăng short và đăng video là luôn chứ k hẹn giờ nhé"**; 09:34 "người to người nhỏ thế kia"; 09:45 "gửi t prom m đang dùng để làm phim này"; 10:11 và 10:23 dán 2 bản yêu cầu dài về **minh hoạ sát lời đọc** và **nhân vật phải chuyển động thật**; 10:25–10:26 gửi 2 link TikTok mẫu; 10:49 "Biến hành động trong bảng phân cảnh thành chuyển động thật trong video… đừng xem mô tả hành động bằng chữ là đã hoàn thành phần hoạt họa"; 11:29 **"làm sao để nó hẳn hoi nhất mô tả đúng nội dung chứ k phải làm cho có nhé"**; 11:59 "uh tự làm đi"; 14:17–14:22 **"m có áp dụng skill để làm k đấy"**, "thế những skill t bảo m lấy về có tác dụng gì", "vậy những skill này đã lấy về có tác dụng gì m không học à"; 14:25 dán yêu cầu giữ nguyên nội dung/giọng đọc, chỉ sửa phần hình cho đủ diễn biến.
- AI làm: xuất video quê–phố `XuongVideo\phim\quepho\QuePho_doc.mp4` (85 MB, 1080×1920, xong 12:21) + bản xem thử 18 MB chép sang `Downloads` lúc 14:08. Khi bị chê thì **tung 3 nhóm agent soi ảnh khung hình độc lập** (bối cảnh / diễn xuất / bố cục) và tìm ra **5 lỗi gốc**: sai vùng miền (chuyện Cần Thơ mà dựng núi đá, thông lá kim), một bối cảnh dùng chung cho 104 câu (chỉ 4 phông), mô tả hành động bằng chữ không phải là hoạt hoạ, đạo cụ không bám bàn tay, biểu cảm không đổi theo lời kể (mặt cười trong cảnh "bố mất"). Sửa: dựng **16 bối cảnh**, viết lại `dien.py` sinh tư thế theo pha, `nguoi.py` tính vị trí bàn tay, và viết **`kiemtra.py` 7 luật tự kiểm** đối chiếu từng câu lời đọc với khung hình — lần chạy đầu bắt 34 chỗ lệch, siết từ khoá còn 8 lỗi thật. Trả lời câu hỏi về skill bằng `KEHOACH_SKILL.md`. Ghi 2 mục dài vào `KyNang_ThamKhao.md` và cập nhật `memory-chung\feedback_mo_ta_dien_bien.md`, `feedback_quy_trinh_dang_video.md`.
- Lỗi / vướng: lỗi **chỉ soi ảnh mới thấy** mà bộ kiểm không bắt được: bảng số hiện sai con số ("6,4 triệu" ra "52 NGHÌN"), mặt cười trong câu buồn có 3 nguồn chồng nhau, đám đông cùng một tư thế, chữ HUD chồng lên nhau ở 7/11 khung, nửa dưới khung trống 35–45%.
- Bài học: mỗi lỗi soi ảnh bắt được mà diễn đạt thành luật thì **thêm ngay vào bộ kiểm**; chụp khung để soi phải chụp đúng phần tử SVG chứ không chụp cửa sổ trình duyệt; câu so sánh hai nơi cùng lúc phải dùng **khung chia đôi**.

### [Claude Code – tab "Làm phim (fork)"] Web bán dịch vụ làm phim: ghi giá API thật, không ghi giá đoán
- Mình hỏi/giao: 11:25 "64k"; 11:30 "làm đi"; 11:33 gửi link `mona.media/mau-website` **"bạn vào học để phối màu sẽ cho rễ nhìn"**; 11:46 "hiện web demo đi"; 11:51–11:52 "có hình ảnh minh hoạc cho các thể loại phim nữa", "m có thể sử chat để làm mấy ảnh nhỏ dán vào", "hoặc gemini"; 11:58 gửi ảnh **"sao tiền lại hiện thế này"** → **"ghi chuẩn giá tiên đấu api vì mình sẽ dùng tk khách tạo ý"**.
- AI làm: dựng bộ web trong `Pictures\WebLamPhim`: `server.js`, `web\index.html`, `web\theloai.js`, `web\tracuu.html`, `apimart.js`, `bophim.js`, `CauHinh.json`, `LuatLamPhim.json`, và **`BangGia.json` ghi giá API thật** theo mô hình anh chốt: khách dùng tài khoản APIMart của chính khách, tiền trừ thẳng vào tài khoản khách, trang chỉ hiện trước cho khách biết sẽ tốn bao nhiêu. Chạy thử bộ phim mẫu trong `bo\Bmxr2u2ghea38`.
- Lỗi / vướng: ghi thẳng cảnh báo vào `BangGia.json` — **APIMart công bố giá cùng một mô hình ở 3 trang khác nhau, chênh nhau tới 3 lần**, chưa ai nạp tiền chạy thử nên chưa biết con nào đúng; mỗi dòng giá đều phải ghi "nguồn" và mức "chắc chắn".
- Bài học: giá tiền thì ghi kèm nguồn và mức tin cậy, không làm tròn cho đẹp.

### [Claude Code – tab "Omini voi"] Sự thật về chuyện ổ đĩa đầy: máy tự sinh 1–2 GB mỗi giờ
- Mình hỏi/giao: 09:05 "Dọn đi"; 09:28 "dọn chưa"; 09:50 **"sao nhật ký dung lượng cao thế"**.
- AI làm: dọn được `thinghiem\khung` 3.704 MB, `ms-playwright` 571 MB, `D:\gh-video\pw` 973 MB, 3 bản video trùng 448 MB, `_banDUNG_2p28_daDang` 350 MB, `.codex\generated_images` 335 MB. Rồi đo ra **nguyên nhân thật**: nhật ký các phiên chat phình **~900 MB trong 3 giờ** vì ảnh chụp màn hình không lưu ra file riêng mà nhét thẳng vào nhật ký dưới dạng chuỗi base64 (một tấm 1,5 MB phình thành ~2 MB chữ); `ms-playwright` vừa xoá đã **tự tải lại còn to hơn** (979 MB so với 571 MB). Song song ở tab Làm phim, liệt kê 1,8 GB khung hình soi và bản ghép thử để anh bấm một lệnh xoá — chạy xong **ổ C từ 4,5 GB lên 10 GB**.
- Lỗi / vướng: hai ngày dọn 18 GB mà ổ vẫn 97% đầy — **dọn file rác không theo kịp tốc độ sinh ra**. Bốn chỗ lớn thật sự không tự làm được: Riot Games ~58 GB trên ổ D, điểm khôi phục hệ thống nghi ~46 GB, `pagefile.sys` + `hiberfil.sys` 18,9 GB, thùng rác 5,6 GB. Lệnh dọn thùng rác và xoá `D:\VoiceStudio` bị cơ chế an toàn chặn — dừng lại chứ không lách.
- Bài học: nói thẳng khi cách đang làm không giải quyết được vấn đề, đừng dọn tiếp cho có việc.

### [Claude Code – lịch "phim-kichban học mỗi ngày"] Buổi tự học bị ngắt
- AI làm: chạy lúc 09:06 nhưng anh ngắt giữa chừng lúc 09:55 để nhường máy cho việc làm phim. Không có bài học mới ghi lại.

## 16/12/2026

### [Claude Code – tab "Làm phim"] Sổ Tang Tập 1 đóng máy, anh đăng TikTok rồi chạy thẳng Tập 2
- Mình hỏi/giao: 09:27 "tiếp tục làm phim đi"; 10:09 báo **"có thêm 1 tk pro rồi đấy giờ có tổng 4 tk"** rồi "có 4 tk đấy tự làm video đi"; 10:15 "không cần chạy koc", "làm phim thôi nhanh lên"; 10:47 "làm mờ ảnh thờ đi"; 11:21 sốt ruột "còn 2 cảnh thôi mà lâu quá" → "nguyên nhân" → "thế sửa ảnh khác đi", "làm bằng được", "đổi ảnh khác hoặc sửa câu lệnh"; 12:34 "Xong hết chưa? Chưa xong thì làm cho bằng xong đi"; 14:01 "lưu video về dowloat", 14:02 "gửi cap", 14:05 **"Bản video mày vừa gửi là bản nét chuẩn chưa để tao đăng?"**, 14:09 "Không ghi thời lượng bn phut"; 14:22 **"đã đăng"** + "tiếp tục làm tập 2 đi"; chiều liên tục giục "làm tiếp đi", "nhanh lên chứ", "xong ảnh làm luôn video".
- AI làm: đóng nốt **Tập 1 Sổ Tang 24/24 clip** → `XuongPhim\SoTang\ghep\SoTang_Tap1_FULL.mp4` (3 phút 51, 1080×1920, 139 MB, bản chuẩn không nén, xong 13:01); viết `cap_tap1.txt` (sửa 3 lần theo ý anh: thêm tên phim/số tập, bỏ dòng thời lượng); chép video sang `Downloads`. Anh đăng TikTok lúc 14:22. Ngay sau đó mở **Tập 2**: `KichBan_Tap2.md` 24 cảnh (14:31), cập nhật `bible.json`, **24/24 ảnh K** trong `anh\tap2` (xong 17:21) và **8/24 clip** `video\tap2\T2-C01…C08` — cả 8 đều 10,03 giây, máy đứng yên lệch 0 pixel, tiếng khớp kịch bản. Song song chạy **làm nét lại Tập 1** bằng ESRGAN (hơn 5.500 khung hình, tới 21/24 clip lúc 17:21).
- Lỗi / vướng: **(1)** Bản anh đăng mới đạt **độ sắc nét 1,65 / chuẩn 3,2** anh đặt hôm 09/12 — script ghép cũ chỉ phóng lanczos 720→1080, thiếu hẳn khâu ESRGAN x4 + unsharp; em tự nhận sơ suất khi anh hỏi, đang chạy lại bản chuẩn. **(2)** Bộ lọc Gemini chặn 2 cảnh Tập 1 tới **10 lần**: C11 phải làm nhẹ thoại của Hoa, C12 **mất con số "năm tư triệu"**, ảnh K12 phải cho Khang quay lưng ra cửa sổ. **(3)** 17:15 **hết lượt Gemini cả 5 tài khoản** (Nhật Minh hết, tài khoản Pro mới bị dự án Tiệm Vàng dùng trước, Nex Vi hết hạn gói — không mua lại; 2 tài khoản còn lại chỉ còn Hydrogen, mất mô hình 4 Neon).
- Bài học: thêm câu **"gentle everyday family story, no conflict and no threat of any kind"** vào đầu lệnh video thì **C02–C08 qua bộ lọc ngay lần đầu**, không trượt lần nào — đã đưa vào khuôn lệnh chuẩn. Và: ghép xong **phải chạy khâu làm nét rồi mới gửi anh**, đừng gửi bản lanczos.
- Cảm nhận: đang kẹt đúng một chỗ cần anh quyết — chạy nốt Tập 2 bằng Hydrogen tối nay thì xong sớm nhưng nửa sau lệch chất so với nửa đầu; đợi mai có 4 Neon thì đều tập. Em nghiêng về đợi mai.

### [Claude Code – tab "Kênh youtube" / Nay Có Chuyện Gì] Nối được số điện thoại YouTube, đăng 2 video, học lại bố cục từ video mẫu
- Mình hỏi/giao: 09:20 "giọng lỗi rồi", 09:29 **"đúng rồi nhưng video dựng chán quá"** rồi gửi liền **8 link TikTok mẫu**: "đây là các dạng video mẫu tôi muốn bạn làm... bạn học bố cục và có 1 số skill để làm phim bạn lên lấy về"; 09:46–10:16 "mô hình người nhìn thật hơn chút", "chân tay rõ mà", "nhân vật nhìn thật hơn đi", "tạm nhưng nữ cho giống nữ nam cho giống nam 1 chút"; 10:34 "bình tĩnh tiếp tục phần hôm qua chưa xong làm api và liên kết sđt youtobe đi", "mở ra để tôi liên kết" (bực vì tab bị thoát ra giữa chừng); 10:40 "oke đăng video kia lên youtobe đi" → "Hậu Cung Nhà Thanh" → **"bh t bảo đăng tiếp mới đăng nhé"**; 10:57 "sau đăng youtobe k cần để nhãn dán ai đâu" rồi 15:37 đổi ý "bật nhãn dán ai có kiếm tiền youtobe đc không" → **"Bật nhãn AI"**; 12:43 **"nói chung nội dung nhắc đến cái gì bạn phải dựng đúng như vậy"**; 15:13–15:20 "gửi t cap để t đăng tiktok", "video này chuẩn gốc chưa", "gửi tôi bản gốc để ở doloat", "ảnh bìa", "Ghi cap với cả hashtag thôi"; 15:40 "tiếp tục làm cái mới đi"; 15:51–15:56 "các kênh nhiều view tìm hiểu xem cách dựng nhân vật bố cục học xong chưa", "đi mấy kênh đi xong về bàn nhau lên kịch bản", "đu học đi rồi bàn nhau bh cảm thấy tự tin làm được thì bảo tôi"; 16:15 **"vẫn chưa giống mẫu"**.
- AI làm: sửa giọng đọc; tải 2 bộ skill dựng hình về `XuongVideo\skill-2.5D` và `skill-video`; **liên kết xong số điện thoại cho kênh YouTube "Nay Có Chuyện Gì"** rồi **đăng "Hậu Cung Nhà Thanh" lên YouTube**; dựng video mới **"Thí Nghiệm Cuối"** (chuyện 20 người và tuổi kết hôn) — `XuongVideo\phim\thinghiem\ThiNghiemCuoi.mp4` (67 MB bản gốc) + bản xem thử, bìa dọc + bìa ngang, `caption_tiktok.txt` (cap + 40 hashtag), chép sang `Downloads` cho anh đăng TikTok, rồi **đăng YouTube có bật nhãn AI**; buổi chiều bắt đầu video thứ ba `XuongVideo\phim\quepho`. Bài học dựng hình ghi dài vào `XuongVideo\KyNang_ThamKhao.md` và hồ sơ mới `memory-chung\reference_bo_cuc_khung_doc_tiktok.md`.
- Lỗi / vướng: bản sáng (`phim\muoi\MuoiBacLieu.mp4`) bị anh chê "dựng chán quá"; nhân vật vẽ chưa ra nam/nữ, chân tay chưa rõ; đến 16:15 anh vẫn bảo **"vẫn chưa giống mẫu"** — chưa bằng kênh mẫu.
- Bài học: **lời kể nhắc gì thì phải dựng đúng cái đó**; muốn giống kênh mẫu thì phải đi học bố cục thật, không tự nghĩ ra; và chỉ đăng khi anh bảo đăng ("bh t bảo đăng tiếp mới đăng nhé").

### [Claude Code – tab "Làm phim (fork)"] Web để khách tự gõ nội dung ra phim — phải hỏi anh chuyện API
- Mình hỏi/giao: 16:56 **"khách chỉ đưa ra nội dung mong muốn sẽ tự động làm phim"**.
- AI làm: lập thư mục `Pictures\WebLamPhim\web`; trước khi dựng thì đối chiếu với 2 thứ đã có sẵn trên máy (Web Xưởng Video `MoWeb_XuongVideo.bat` và Phòng agent Làm Phim `MoPhongAgent_LamPhim.bat`) để khỏi làm trùng.
- Lỗi / vướng: nói thẳng chỗ tắc — gói tháng ChatGPT/Gemini **không có API**, hiện toàn bộ là Claude ngồi bấm trình duyệt trên máy anh: mỗi lần chỉ chạy một việc, hết lượt là đứng, và **dùng tài khoản cá nhân đi bán dịch vụ là sai điều khoản**. Dẫn chứng bằng số liệu hôm nay: Tập 1 có 24 cảnh, chạy gần trọn ngày với 3 tài khoản Gemini Pro, riêng 2 cảnh bị từ chối 10 lần.
- Bài học: việc dính tiền và điều khoản thì hỏi anh trước, không tự chọn hướng.

### [Claude Code – lịch "phim-kichban học mỗi ngày"] Buổi tự học 09:20–09:39
- AI làm: rà hồ sơ `phim-kichban` + 8 mục kịch bản cũ, lần đầu đào ở cấp **cả bộ** chứ không riêng một tập. Ba điều rút ra: (1) **viết câu KẾT của tất cả các tập trước khi viết cảnh** để nhìn một trang là thấy cú treo có leo thang không — đúng chỗ Tiệm Vàng Cô Bảy hụt (T3 không nặng hơn T2); (2) **phản diện phải bị ghét trong 10 giây bằng hành động**, hoàn cảnh đáng thương đẩy sang tập sau; (3) **thông tin nền không được lộ liễu** — chữa lỗi C03 "hai anh em kể nhau nghe chuyện cả hai đã biết".
- Bài học: ghi thẳng vào hồ sơ agent để dùng cho phim sau.

### [Claude Code – tab "Omini voi"] Đo lại ổ C và ổ D, nói thật chỗ chiếm dung lượng
- Mình hỏi/giao: 16:27 "dọn dẹp ô c và ô d", "mấy video đăng hết rồi thì xóa đi", 16:40–16:46 "Xoá đi", "dự án kênh youtobe thì tốn dung lượng k tìm nguyên nhân đầy bộ nhớ", **"sao ổ vẫn đầy thế"**.
- AI làm: xoá các video đã đăng theo lệnh anh; đo lại cả 2 ổ. Kết luận trình anh: **ổ D 80 GB thì Riot Games chiếm ~57.900 MB (72%)** — toàn bộ dữ liệu công việc, mô hình AI, kho sao lưu, Zalo cộng lại chỉ 21 GB; **ổ C 148 GB thì Pictures (việc của anh) chỉ 11 GB**, phần còn lại là Windows + phần mềm + `pagefile.sys` 10.850 MB và `hiberfil.sys` 6.524 MB.
- Lỗi / vướng: 2 ngày qua đã lấy lại 17,3 GB nhưng ổ C vẫn 95% đầy — **dọn file rác đã cạn**, muốn thêm chỗ chỉ còn 3 hướng (tắt ngủ đông, chuyển pagefile sang D, gỡ phần mềm) mà hướng nào cũng cần anh quyết.
- Bài học: không tự đụng vào game của anh; nói rõ sự thật "ổ D đầy là vì game, không phải vì công việc" rồi để anh quyết.

### [Claude Code – phiên "Dịch video nước ngoài"] 5 video RedNote dạy tiếng Anh
- Mình hỏi/giao: 09:23 gửi link RedNote; 09:35 "để hết ở dowlat".
- AI làm: tải 5 video (phim hoạt hình dạy tiếng Anh cho trẻ con Trung Quốc), dịch lời sang tiếng Việt, nung phụ đề chữ vàng viền đen đúng kiểu anh đã duyệt → 6 file trong `Downloads` (`dich_songoi_v1`, `dich_khanddo_v2`, `dich_soicatlong_v3`, `dich_soikeo_v4_phan1/phan2`, `dich_soigathocho_v5`); video nặng hơn 30 MB thì **cắt làm 2 khúc chứ không nén**.
- Lỗi / vướng: 2 video thoại thưa (nhiều đoạn chỉ có nhạc/hiệu ứng) nên phải nghe bằng công cụ trên máy, vài chỗ có thể chưa chuẩn 100% — đã nói trước với anh.
- Bài học: lấy luôn file `.srt` sẵn có trên trang thì đỡ phải bóc lời bằng tai (ghi trong `_thamkhao_xhs\DOC_TRUOC.md`).

### [Ghi bổ sung tối 15/12/2026]
- Tối 15/12 (sau giờ ghi nhật ký 17:25) còn 3 việc nữa: chuẩn bị video thứ hai cho kênh Nay Có Chuyện Gì về **nạn lục bình** (`XuongVideo\phim\lucbinh\kichban.json`, nguồn trích Thông tư 35/2018/TT-BTNMT và báo SGGP/Nhân Dân); dựng cụm video KOC trong `Pictures\KOC_GomNhat` (`thugiong2.py`, `dungvideo3.py`, `ghepcuoi3.py`, thư mục `_chungminh`); và mở **phiên riêng "Dịch video nước ngoài"** lúc 21:04 — anh hỏi "đây là vẫn bên codec đúng không?" rồi chốt "có cái link nào thì tao sẽ gửi cho mày để mày dịch", kèm 3 clip RedNote đợt 1 đã dịch xong (`_thamkhao_xhs\v2_p1…p3.mp4`).

## 15/12/2026

### [Claude Code – tab "Làm phim"] Người Ngoài Tập 1 xong nhưng bị chê → đổi hẳn sang phim mới "Sổ Tang"
- Mình hỏi/giao: sáng "tiếp tục công việc đi", "làm phim đến đâu rồi", "oke tự làm đi"; hỏi bộ này bao nhiêu tập mấy phút; chốt **YouTube đợi xong trọn bộ mới đăng** ("chứ mỗi video có mấy ô đăng k có view"), TikTok vẫn đăng từng tập; giục "nhanh lên"; hỏi hạn mức 3 tài khoản Gemini mấy giờ hồi; hỏi "m đăng lên page chuyện làng việt chưa", "t vào page có thấy đâu", "không tìm hiểu nguyên nhân đi", "đăng ngay đi k đăng hẹn giờ nữa", "trên in chome chứ", nhắc "m lại quên à video nặng k đăng qua đấy được" và bắt "nhớ vào đầu đi, xử lý cái này đi bao giờ được thì mới thôi"; bảo "còn 2 tập chưa đăng đăng dần đi", "tập 3 để 5h rồi đăng"; xem xong Người Ngoài thì chê thẳng: **nhân vật nhìn chưa nét, chưa rõ ràng, thoại chưa hay**, "làm rồi thì đăng tạm thôi không youtobe"; giao làm sao để người xem tò mò xem tiếp, **hình tượng nhân vật phải tươi sáng, mặt phản diện phải nhìn ra phản diện**; thêm ý "có em gái nhưng em gái cũng khổ"; bảo "tranh luận anh em có chiều sâu một chút, cãi nhau vì đất cát"; rồi quyết **"thôi đổi sang câu chuyện khác đi, mấy hôm nữa rồi quay lại câu chuyện này"**; giao "lên tất cả trang mạng xã hội tìm các câu chuyện drama đang hot có chiều sâu, gây sốc hoặc ức chế, vui buồn tò mò, rồi bàn luận cho tôi 2 kịch bản hay nhất, biến tấu xem nó thiếu cái gì làm cho hay hơn" — **"cho tất cả các agent cùng đi tìm xong về bàn"**; chọn **"Sổ Tang"**; hỏi "có nhiều thoại không", "nhiều thoại hơn tí", "làm gì thì làm tôi cần thoại có chiều sâu"; chốt "1 tập 3–4 phút cũng được"; "xong 12 clip thì gửi t xem".
- AI làm: chạy nốt Người Ngoài Tập 1 — 18 clip `T1-C01…C18`, ghép `XuongPhim\NguoiNgoai\ghep\NguoiNgoai_Tap1_full.mp4` (92 MB, xong 14:36), soi kỹ thuật từng clip (thư mục `_qc\C02…` có contact sheet, khung đầu/giữa/cuối, ảnh khẩu hình), viết cap thường + `cap_tiktok.txt`. Sau khi anh chê thì ghi luôn bài học vào `memory-chung\feedback_anh_sang_va_phan_dien.md` (ảnh phải tươi sáng 132–140, phản diện phải nhìn ra là phản diện). Đổi hướng: phóng 8 agent đi quét mạng xã hội tìm drama ăn khách, về họp, trình 2 kịch bản → anh chọn "Sổ Tang". Lập `XuongPhim\SoTang` (bible.json, `KichBan_Tap1.md` 20 cảnh ≈ 3 phút 20, script tự sinh prompt ảnh/video), dựng 16 ảnh K + bảng tổng quan K01–K12, bắt đầu chạy clip. Phim "Bố Con Nghề" (`XuongPhim\BoConNghe`) được ghi `DANG_GAC_LAI.md` để nhường chỗ.
- Lỗi / vướng: **Facebook "Chuyện Làng Việt" vẫn chưa thông** — API báo đăng xong nhưng anh vào page không thấy; đường Chrome thì video nặng không tải lên được. Người Ngoài làm xong mới biết nhân vật chưa đạt → mất cả loạt 18 clip cho một bản chỉ "đăng tạm".
- Bài học: **duyệt tạo hình nhân vật trước khi chạy cả tập**, không để xong 18 clip mới phát hiện mặt chưa rõ; đo số liệu thật trước khi chốt độ dài (8 video AI gia đình ăn khách nhất đo ngày 15/12 dài 11–21 phút, nên ép xuống 2 phút là tự trói); phản diện phải nhận ra bằng hình khối (vai nhọn, cằm nhọn, đứng trong bóng hiên) chứ không bằng lời thoại.

### [Claude Code – tab mới "Nay Có Chuyện Gì"] Dựng kênh kể chuyện tin chính thống, giọng đọc OmniVoice
- Mình hỏi/giao: gửi một link TikTok mẫu rồi hỏi "dạng như này bạn làm được không", "vẽ được như vậy không"; mách **"trên github có rất nhiều cách làm dạng video này, bạn lên tìm và lấy về đi cho nhanh"** → "lấy đi"; đính chính "làm giọng đọc cho video chứ không phải nghe"; thấy 2 giọng trong bản thử, hỏi giọng lấy ở đâu; bắt **dùng OmniVoice chứ không phải Gemini** ("tôi có omini voi, bạn sử dụng omini voi đi", "Omini voi chứ k phải gemini", "omini voi tải rồi mà"); yêu cầu **giọng nam miền Bắc có cảm xúc như người thật**, "giọng này nghe ngang quá, làm thử 20 giây", "1 giọng nam 20 giây làm khoảng 3–4 giọng nghe thử trước", rồi "lấy giọng này đi"; chốt nội dung: **kể chuyện đa chủ đề mọi người quan tâm nhưng không biết, thông tin phải chính thống, chuẩn**; "đi tìm hiểu các kênh dạng video giống vậy, dạng nào được nhiều quan tâm nhất thì làm trước 1 video"; "thu thập tất cả tài liệu hoặc minh hoạ miễn phí về làm"; báo "lỗi chữ" kèm ảnh, hỏi "có câu thanh tra phân tích hay cái gì phân tích ý"; chốt **"cứ làm bản ngang thôi, đăng cả YouTube lẫn TikTok", "k cần làm bản dọc"**; đặt tên kênh **"Nay Có Chuyện Gì"**; bảo "video này đăng tạm đã"; nhắc "có app chat đấy, m điều khiển app chat đi", "m ghi prompt câu lệnh ra, không gửi t câu lệnh để t làm", "t bảo làm ảnh bìa cơ mà", "m điều khiển chat làm ảnh bìa đi", "ảnh bìa và ảnh đại diện kênh TikTok và YouTube nữa"; sửa "chữ 'nay có chuyện gì' nhỏ chút, nó đè vào mấy chỗ kia rồi"; "oke tạo kênh youtobe đi", "lấy tk gmail đã đăng nhập", "dùng tk này này" (gửi ảnh), "có api chưa", "Chạy đi".
- AI làm: lấy 2 bộ mã nguồn mở trên GitHub về `D:\gh-video` (`anything2explainer`, `Automated-Video-Generator`) làm khung dựng video giải thích; cài và chạy OmniVoice (mô hình 3,1 GB tải lúc 10:56–10:58), thử nhiều giọng nam rồi chốt một giọng, xuất `lam\giong_doc_hau_cung.mp3` (2,3 MB); viết kịch bản video đầu tiên **"Hậu cung nhà Thanh — lương phi tần"** tra từ thư tịch gốc (`lam\NguonTuLieu.md`, `lam\DangBai.md` có 5 tiêu đề + mô tả + mốc thời gian); dựng `dung\HauCungNhaThanh.mp4` (17 MB) và bản `YouTube_HauCungNhaThanh.mp4` (22,5 MB); làm bìa video (`biavideo2.png`, `biavideo_tiktok.png`), ảnh đại diện + ảnh bìa kênh cho cả TikTok và YouTube (`kenh2_daidien.png`, `kenh2_anhbia.png`, `kenh2_daidien_tiktok.png`); ghi 3 file ghi nhớ mới: `project_kenh_ke_chuyen_chinh_thong.md`, `project_kenh_thi_truong_va_rui_ro.md`, `reference_nguon_tu_lieu_mien_phi.md`.
- Lỗi / vướng: bản thử đầu ra 2 giọng trong khi anh chỉ muốn 1; chữ tiêu đề trên bìa bị đè lên phần khác, phải thu nhỏ; đến cuối ngày **kênh YouTube vẫn đang trong lúc tạo**, chưa xác nhận xong.
- Bài học: anh đã tải sẵn công cụ gì thì dùng đúng cái đó (OmniVoice), đừng tự đổi sang thứ khác; thử 3–4 giọng ngắn 20 giây cho anh chọn nhanh hơn là tự chốt rồi làm cả video.

### [Claude Code – tab "MKT kênh LƯỜI"] Video "quá trình làm 1 trang bán hàng" + lập Kho Web
- Mình hỏi/giao: gửi link TikTok mẫu; nhắc "đâu tôi bảo là dùng video kia, oke rồi lấy skill tôi bảo đi"; dặn **"tiết kiệm token sẽ áp dụng cho tất cả nhé"**; "video thứ 2 thiếu cái này" (gửi ảnh); gửi file quay màn hình và bản `.mov` người thật, bảo "tua nhanh, tách nền, xoá tiếng", "tua nhanh bằng video cafe thôi"; "xong gửi t nhé", "sắp xong chưa"; "gửi t cap với ảnh bìa", "chọn góc mặt đẹp tí", "cap ngắn thôi", "văn người thật vào"; chốt tiêu đề **"Quá trình làm 1 trang bán hàng"**, "bỏ 1p53 giây đi, cap chỉ cần quá trình làm 1 trang bán hàng thôi", "Ai cần nhắn mình", "ghi lại cap cho hay xíu", "hashtag", "cái 2"; "đã đăng, cho lên youtobe đi"; **"tôi muốn lưu cái web này vào kho web để sau cần thì vào"**, "nhầm rồi xoá đi"; "phải có nhạc cơ, t có nhạc trên tiktok để t gửi", "xoá bài vừa đăng thôi nhé", rồi gửi bản đã chèn nhạc.
- AI làm: dựng video từ bản quay trang cà phê — tua nhanh, tách nền người thật (`_quay\tachnen.py`, thử 2 mô hình u2net / isnet), xoá chip góc màn hình (`_quay\xoachip.py`), xuất `LamWeb_CaPhe_KySuLuoi.mp4` rồi bản `LamWeb_CaPhe_CoNhac.mp4` (49 MB) sau khi anh gửi nhạc; làm bìa chọn góc mặt; viết lại cap ngắn + hashtag; đăng TikTok và YouTube, xoá bản không nhạc theo lệnh anh. Lập **Kho Web** mới: `Pictures\KhoWeb\01_CaPheMoc` (9 trang chạy thật: trang chủ, cửa hàng có lọc/chia trang, chi tiết sản phẩm, giỏ hàng, thanh toán, hoàn tất, tin tức, liên hệ; mã giảm giá thử MOC10 / TET50) + `MoWeb.bat` mở bằng cách gõ số + `DOC_TRUOC.md`.
- Lỗi / vướng: đăng nhầm bản chưa có nhạc → phải xoá bài đăng lại; cap bản đầu còn dài, phải rút.
- Bài học: hỏi anh có nhạc riêng không **trước khi** đăng, vì xoá bài rồi đăng lại là mất lượt hiển thị ban đầu.

### [Claude Code – tab "Omini voi"] Giọng mẫu, biểu cảm và dọn ổ đĩa
- Mình hỏi/giao: "o mini voi giờ có giọng mẫu chưa", "giọng oke rồi, có cách nào cho nó biểu cảm hơn không"; "sao ổ d đầy nhanh thế", "nó chỉ là bộ nhớ tạm thôi chứ gì", "còn cái 9g, xong cái kia thì t bảo", "giữ lại", dặn rõ **"t đang cài omini voi, đừng đụng vào nhé"**; chiều bảo "dọn 9,4 GB ảnh khung hình đi", "ổ c".
- AI làm: thu giọng mẫu và thử biểu cảm (`_thugiong\` — các bản `bc_0…bc_4.mp3`, `lang_*`, `nam.mp3`, `nu.mp3`, `phang.mp3` cùng script `bieucam.py`, `taogiong.py`, `kiemtra_giong.py`); dọn ổ C: **xoá 9.105 MB = 28.059 tấm ảnh khung hình** trong 17 thư mục (khung quay trang cà phê và phim Lụa), ổ C từ 3.080 lên **12.185 MB trống**; quét lại cả ổ C xác nhận không còn dãy khung hình nào; chỉ ra `pagefile.sys` đã phình lên 15.207 MB (sáng còn 10.233 MB) do RAM 16 GB mà chạy cùng lúc Claude 22 tiến trình + Chrome 20 + Zalo + ChatGPT + KlingAI + Edge; truy ra chỗ 4 GB "mất" trên ổ D là thư mục `D:\gh-video` tạo trong ngày (mô hình OmniVoice 3,1 GB + Chromium 215 MB).
- Lỗi / vướng: **tự nhận sai 2 lần trong ngày** — (1) báo robocopy chép xong `D:\VoiceStudio` 5,8 GB, thực tế mới chép 1.243 MB vì đếm số file (38.464) rồi suy ra thay vì đo dung lượng; (2) khẳng định "VoiceStudio không hề đang cài" trong khi mô hình OmniVoice đã tải về 3,1 GB — anh nói đúng ngay từ đầu.
- Bài học: đúng cái bài học tự ghi hôm 07/12 mà lại mắc lại — **không tin con số file, phải đo dung lượng**. Thứ anh dặn "đừng đụng" (VoiceStudio, whisperx-venv) thì không xoá dù chiếm 9 GB.

### [Claude Code – tab "Dự án Vinex" / "Phòng agent VINEX"] Trực page và phòng quan sát 3G
- Mình hỏi/giao: "mở phòng quan sát 3g"; sau mấy lượt trực tự động thì bảo **"tôi tắt thì đợi bao giờ tôi bảo trực, thông báo nhiều thế"**.
- AI làm: mở phòng quan sát 3D qua đường 3G; lịch trực page chạy ~9 phút/lần đọc công tắc `truc.js`, không có tin khách mới.
- Lỗi / vướng: lịch trực báo về quá dày làm anh khó chịu → anh tắt hẳn, chỉ bật lại khi anh bảo.
- Bài học: công tắc "DANG NGHI" phải thật sự im lặng, không gửi thông báo mỗi lượt.

### [Claude Code – mọi phiên] Hai quy tắc mới anh đặt trong ngày
- Anh dặn **"tiết kiệm token sẽ áp dụng cho tất cả"** và **tự dùng skill không cần anh nhắc** → đã ghi thành hai mục mới trong `C:\Users\Admin\.claude\CLAUDE.md` (tra bản đồ graphify trước khi quét mã nguồn, đọc cấu trúc trang thay vì chụp màn hình liên tục, chỉ đọc đúng đoạn cần, việc tìm rộng giao agent phụ; và danh sách skill tự gọi: graphify, playwright-cli, gsap-*, superpowers, watch/nghe-video, theme-factory…).

## 12/12/2026

### [Claude Code – tab "Làm phim"] Tiệm Vàng Cô Bảy: xong Tập 2, mở Tập 3
- Mình hỏi/giao: sáng sớm 12/12 hỏi "Xong chưa", "Tiếp tục đi"; 03:16 "Gửi lên driver đi" (Drive); 07:24 "Thế làm tiếp tập 3 đi"; rồi giao cả phòng agent tự bàn kịch bản thật cuốn người xem (hứa thưởng tăng cấp), không hỏi lại mình, họp xong thì làm ảnh luôn.
- AI làm: đêm 11→12 làm lại 10 ảnh C01–C10 bằng ChatGPT (cả 24 ảnh một khuôn mặt), dựng 14 video C11–C24 rồi 10 clip cuối; hết lượt cả 3 tài khoản Gemini lúc ~2h, đợi cấp lại 5:11/6:06 rồi chạy tiếp. 01:24 xong bìa Tập 2; 02:01 ghép xong full Tập 2 (1080×1920, 3:50,8, 190 MB, giống Tập 1). Lên Drive thư mục TiemVangCoBay_Tap2 được bìa + cap, còn phim 190 MB không đẩy được (đường nối Drive chỉ cho ~7 MB/file). Tập 3: giao nhân viên kịch bản + nghiên cứu giữ người xem → bộ "15 luật giữ người xem" (`prompt\NghienCuu_GiuNguoiXem.md`: cảnh 1 phải là cú sốc, 20–30 giây thả một "mồi", mỗi cảnh 10 giây 2–3 ý); họp phòng do phim-kiemduyet chủ trì sửa nháp (cảnh 3 cài phong bì, mở màn Hiếu chắn cửa); ghi 24 cảnh Tập 3 vào kichban.xlsx (73 dòng); soạn 24 prompt ảnh và dựng đủ 24 ảnh K Tập 3 trên ChatGPT (42 lượt, TB 1,75 lượt/ảnh, mặt Út Dũng đạt ngay lượt đầu); sau đó agent làm video Tập 3 (tới ~C05 thì dừng).
- Lỗi / vướng: cách soi "máy có trôi không" mấy hôm nay sai kỹ thuật (lệnh lấy khung cuối trả về khung đầu → luôn ra "không trôi"); kết luận "C03 bị đẩy máy 5–8%" là sai, đã đo lại bằng cách đúng. Hết lượt Gemini 3 tài khoản. Phim nặng không lên được Drive qua đường nối hiện có.
- Bài học: bắt dựng cảnh 1 (định mặt nhân vật mới) cho ưng rồi mới chạy 23 cảnh còn lại; hạ chuẩn độ nét đúng mức anh dặn thì số lượt dựng giảm mạnh (Tập 2 từng ngốn 7 lượt/ảnh); kiểm tra lại bằng cách đo thật, không tin báo cáo suông.

### [Claude Code – tab "Phòng agent VINEX"] Trực page chạy định kỳ
- Lịch trực ~9 phút/lần, công tắc `truc.js` đang "NGHỈ" nên chỉ trả lời "Trực page: đang tắt.", không có tương tác của anh.

### [Claude Code – phiên lịch] "Kịch bản phim – học mỗi ngày" (sáng)
- Chạy theo lịch, không có tương tác của anh.

## 14/12/2026

(13/12: không thấy anh nhắn phiên nào, chỉ có lịch tự chạy.)

### [Claude Code – tab "Làm phim"] Đăng lại phim lên Facebook "Chuyện Làng Việt" + học kịch bản gây sốt + phim mới "Người Ngoài"
- Mình hỏi/giao: sáng sớm giao chuyển Tập 2 sang Downloads để đẩy Drive, "bảo phòng agent tiếp tục", cap Tập 2, báo "đã đăng" TikTok; bảo đăng các tập chưa đăng cách 30 phút/tập, đúng thứ tự từ Bát Đũa Chờ Con (Tiệm Vàng Cô Bảy đăng cuối "để rút kinh nghiệm"); hỏi "đăng page Chuyện Làng Việt chưa", rồi phàn nàn xem bằng nick khác/điện thoại không thấy bài; bảo xoá bài, đăng lại cách 2 tiếng; giao nhân viên video canh giờ Gemini hồi lượt rồi làm tiếp tới đủ 24 clip Tập 3; 12h57 giao các agent học kênh "Chồng ơi là chồng" (link TikTok anh gửi) để phim sau cuốn hơn; chốt đề tài "tranh chấp đất bố mẹ để lại" và bổ sung ý (xây rào ngăn đôi đất, bố mẹ chia đất là gốc, cô vợ trả hận); cuối ngày hỏi "làm phim đến đâu rồi".
- AI làm: mở phòng quan sát 3D qua 3G; kiểm Facebook báo 3 phim (Tiệm Vàng Tập 1–2, Bát Đũa) "published/complete/công khai" nhưng nick khác không thấy → anh bảo xoá tay; đăng lại 7 phim qua API thì cả 7 lỗi `ProcessingFailedError` (Facebook chặn đường API tải video) — nhân viên đăng FB dừng; Tập 3 Tiệm Vàng 19/24 clip, đợi Gemini hồi lượt (13:06 / 14:05) và anh đăng thêm tài khoản Gmail mới lúc 14h21. Quét cả 240 video kênh mẫu: lúc đầu kết luận "AI ảnh thật" (sai, sau tải 6 video xem lại là hoạt hình 3D Pixar), nhóm YouTube bóc 6 kênh Việt (644 dòng thoại), viết `XuongVideo\CongThuc_KichBan_GaySot.md`. Họp phòng agent → phim mới "NGƯỜI NGOÀI" (thư mục `XuongPhim\NguoiNgoai`, 18 cảnh); anh chê kịch bản phẳng → họp sửa lại 3 ý của anh; AI nhận lỗi, đặt luật mới: không bao giờ trình 1 phương án, phải đẻ ≥5 hướng truyện, tự loại, trình 2 cái mạnh nhất. Giao chạy một mạch: kịch bản → ảnh K → clip Tập 1 (17 clip) → ghép → chép sang Downloads.
- Lỗi / vướng: Facebook không cho tải video qua API; người ngoài chưa xem được 3 bài đã đăng; AI từng đoán sai kênh mẫu và nhầm "Tập 3 chưa chạy clip nào"; nhân viên video bị hệ thống gắn cờ cảnh báo giữa chừng; anh bực vì làm chậm ("từ sáng đến giờ chưa làm gì").
- Bài học: không kết luận từ một tấm bìa, phải xem video thật; đăng thứ tự cũ → mới, phim mới nhất đứng cuối; phòng phải trình ≥5 hướng truyện thay vì một; chuyện bài "đăng rồi" phải kiểm bằng góc nhìn người ngoài, không chỉ nick quản trị.

### [Claude Code – tab "Phòng agent VINEX"] Lên lịch Facebook 14–20/12
- Mình hỏi/giao: "xong việc chưa", "làm đi nhanh lên từ sáng làm gì", "lấy trong kho chộn vào", "mẫu có cần đấy thôi bàn nhau cân đối mà đăng", "bàn nhau mà tự quyết đi, cái nào không hợp lý tôi sẽ báo".
- AI làm: chuyển 3 bài lẻ thừa về Bản nháp (nút Xoá bị Facebook từ chối); soạn 14 bài hộp/video/lẻ, kiểm duyệt đạt; Facebook báo lỗi tải ảnh lúc đầu, sau lên được: 11 bài ảnh, 2 video (V2 16/12 16:45, V1 18/12 16:55), 13 ô lấp bằng bộ hộp cũ trong kho; hoán giờ 15/12 cho mỗi ngày có đúng 1 bài lẻ ở khung giữa; nhân viên kiểm duyệt soi 27 cap → 6 bài sai thông tin, sửa bằng "Nhân bản bài viết". Cuối: danh sách Đã lên lịch đủ 32 bài cho 14–20/12 (thừa 6 dòng nháp).
- Lỗi / vướng: nhân viên từ chối chạy vì "không thấy câu duyệt trực tiếp của anh" (phải chuyển nguyên văn lời anh); nút "Chỉnh sửa" làm mất ảnh; video không có nút "Thu hút tin nhắn" (Facebook khoá ở luồng thước phim).
- Bài học: giao việc cho nhân viên phải trích nguyên văn lời anh duyệt; sửa cap bài đã lên lịch → dùng "Nhân bản bài viết".

### [Claude Code – tab "MKT kênh LƯỜI"] Video "dựng web cà phê" cho kênh Kỹ Sư Lười
- Mình hỏi/giao: bấm hết web mẫu rồi dựng lại, thử từng nút rồi mới quay, con trỏ chuột hiện; tăng tốc; thông tin thanh toán phải là "Kỹ Sư Lười"; ghép video đầu; làm bìa tránh vùng cấm TikTok. Cuối: bực vì file ~36–43 MB không xem được ("tôi đang dùng máy tính mà không xem được").
- AI làm: web cà phê 9 trang chạy thật (`_web_tam\caphe\`), quay đoạn dạo trang 1:09 (2,3×), ghép `LamWeb_CaPhe_KySuLuoi.mp4` (1:49, 1080×1920), bìa `Bia_LamWeb_CaPhe.jpg` né vùng cấm (trên 180 px, dưới 540 px), bản `Desktop\LamWeb_CaPhe_TikTok.mp4` (1:54).
- Lỗi / vướng: app chặn gửi file >30 MB sang Remote Control; AI từng hiểu nhầm anh đang dùng điện thoại và đi giảm dung lượng; anh chưa xác nhận xem được file; anh chửi (bực).
- Bài học: file video lớn thì đặt thẳng ở Desktop và nói đường dẫn; đừng tự nén (anh đã cấm).

### [Claude Code – tab dọn ổ đĩa] Dọn ổ C và D
- Mình hỏi/giao: "dọn dẹp ổ C và ổ D", "nhật ký tạm thời không xoá", "thùng rác ổ C là sao", hỏi Ngủ đông là gì, giữ video đã đăng YouTube trong Downloads, hỏi ổ D có gì.
- AI làm: xoá bản copy whisper dở dang 3,1 GB (D), file tạm cũ 704 MB, cache Chrome/Edge; Downloads xoá 90 clip thô đã có bản trong Pictures (368 MB) + 1 file 100 MB đã đối chiếu mã hạch; giữ 20 clip thô chỉ có một bản; Ổ C 6,9→7,96 GB, Ổ D 5,3→8,5 GB; D:\Videos_tuC chỉ 6 file, không đụng video quay thật.
- Bài học: nhật ký/whisper `.cache` là thứ anh dặn không xoá.

### [Claude Code – tab "Omini voi"] có hoạt động ~14h30 (không đọc được nội dung chi tiết)

### [Claude Code – phiên lịch] "Kịch bản phim – học mỗi ngày" (sáng)
- Chạy theo lịch, không có tương tác của anh.

## 11/12/2026

### [Claude Code – tab "Làm phim"] Tiệm Vàng Cô Bảy Tập 2: làm lại ảnh bằng ChatGPT
- Mình hỏi/giao: "Tiếp tục làm phim đi", "thử lại cloudflare đi" (phòng agent), hỏi ChatGPT đã reset hạn mức chưa (anh nói reset rồi); anh so ảnh Gemini 1512×2688 với ảnh ChatGPT 941×1672 rồi chốt: dùng ChatGPT, bỏ Gemini cho phần ảnh; dặn "không cần nét quá", chỉ cần độ phân giải như ảnh trước, không khắt khe.
- AI làm: agent dựng 14 ảnh T2-C11→C24 trong MỘT cuộc chat ChatGPT (mặt nhân vật đồng đều), cả 14 đạt chuẩn mới (≥941×1670, nét ≥4,3, sáng 119–130); trình 3 tấm C11/C17/C24 cho anh soi. So K_T2C03 (Gemini) với K11 (Tập 1): cô Bảy đầu to, mắt/kính phóng đại → đề xuất làm lại 10 ảnh C01–C10 bằng ChatGPT (chờ anh trả lời). Ghi bài học vào `prompt\T2_TIENDO.md` mục 6–10.
- Lỗi / vướng: độ sáng mới là nút thắt (ChatGPT ra ảnh hơi tối 104–117), không phải độ nét; dán prompt gõ tay bị xuống dòng thành nhiều tin → dùng clipboard. Chưa duyệt ảnh thì chưa làm video.
- Bài học: xin chỉnh sáng theo % (+10% ≈ +12 điểm, +15% ≈ +20, "much brighter" ≈ +36); quá đà thì xin "halfway between the last two versions". Chuẩn so mặt nhân vật quan trọng hơn chỉ số kỹ thuật.

### [Claude Code – tab "Phòng agent VINEX"] Trực page chạy định kỳ
- Lịch trực page chạy ~9 phút/lần, phần lớn trả lời "Trực page: đang tắt." (công tắc `truc.js` đang nghỉ), không có tương tác của anh.

### [Claude Code – phiên lịch] "Kịch bản phim – học mỗi ngày" (10:02)
- Tự chạy theo lịch, soạn chữ/đo đạc cho Tập 2 Tiệm Vàng Cô Bảy (không mở ChatGPT/Gemini), không có tương tác của anh.

## 10/12/2026

### [Claude Code – tab "Làm phim"] Mở phòng quan sát trên 3G, ghi caption Tập 1, đăng TikTok, dò API Facebook
- Mình hỏi/giao: "mở phòng quan sát", "mở trên đt 3g" (xem được trên Chrome nhưng không xem trong app Claude như hôm qua → anh hỏi nguyên nhân, thử tắt mở lại/khởi động lại máy); nhờ gửi caption Tập 1 ngắn rồi sửa "dài thêm tí" (ghi cho người xem biết là mẹ); báo "đã đăng tiktok"; chuyện xác minh số điện thoại cho tài khoản nhà phát triển Facebook (nick phụ mới 1 tháng, là quản trị viên page "Chuyện Làng Việt") để lấy API đăng video ~200 MB; dặn "tất cả quy trình làm phim dùng toàn bộ API trong hôm nay, mai 50/50", "dùng tới $50 thì nhắc", hỏi tín dụng $100 miễn phí có đúng không; bảo agent tiếp tục làm Tập 2.
- AI làm: mở lại phòng quan sát, soạn lại caption theo ý anh, thử đường Graph API với nick phụ, giao agent dựng Tập 2 Tiệm Vàng Cô Bảy (T2-C03 trở đi, Gemini rồi đổi sang ChatGPT).
- Lỗi / vướng: xác minh SĐT Facebook vẫn chưa xong (nick chính/nick phụ nhầm lẫn, anh bực vì AI hiểu sai nick); không chắc video 200 MB đăng được qua API; Chrome vẫn phải bật.
- Bài học: hỏi rõ nick nào trước khi làm việc với Facebook; ghi nhớ mốc nhắc khi chi API chạm $50.

### [Claude Code – phiên lịch] "Kịch bản phim – học mỗi ngày" (09:02) và phiên "Nhật ký 2 luồng" 17:00 bị lỗi, nên ngày 10/12 được ghi bù hôm nay.


## 09/12/2026

### [Claude Code – tab "Làm phim"] Phim mới "Tiệm Vàng Cô Bảy" + mở kênh "Chuyện Làng Việt" (Facebook) và "Kỹ Sư Lười" (YouTube)
- Mình hỏi/giao: tiếp tục làm phim "Tiệm Vàng Cô Bảy" (gộp 3 tập x16 clip thành 2 tập x24 clip từ 08/12; Tập 1 là T1-C01…T1-C24); sửa clip T1-C05 (ông áo trắng bị lỗi, thoại hơi ngắn); dựng lại ảnh K nét cao và video C17–C19 (mỗi cảnh một góc máy khác, hạ mốc nét xuống 1512×2688); tạo trang Facebook "Chuyện Làng Việt" (ảnh đại diện + ảnh bìa bằng ChatGPT) và kênh YouTube "Kỹ Sư Lười" (viết mô tả kênh: phim hoạt hình 3D, mẹo AI miễn phí, giải pháp cho doanh nghiệp — anh chỉnh cho gọn, bỏ phần quản lý page/bất động sản); anh bảo agent đăng lần lượt 5 phim lên trang mới (Chuyện Tết Quê Nhà → Gói Bánh Chưng Đầu Tiên → Căn Nhà Chia Ba 1-2-3, cách nhau 1h30, bật nhãn AI).
- AI làm: tạo prompt ảnh bìa, giao agent phim-dangfb soạn caption + lịch 5 bài; giao agent dựng ảnh/video; xác nhận phim đã đăng TikTok đủ 4 tập; soạn mô tả kênh YouTube và đăng; thử nhiều cách để tải video 72 MB lên Facebook/YouTube; hướng dẫn anh lấy Page Access Token qua Graph API Explorer (nick chính đã lâu năm, không phải nick mới); anh còn muốn "phòng quan sát" chạy 50/50 token gói Max và khoá API $100 → AI cấu hình luân phiên lệnh lẻ/chẵn, thử 6 lượt ra đúng 3/3.
- Lỗi / vướng: (1) Facebook/Business Suite chỉ nhận cú bấm chuột thật vào "Thêm ảnh/video" — công cụ trình duyệt của Claude chỉ gửi file ≤10 MB, phim nặng ~70 MB. Cách ghép mảnh nhỏ để lách giới hạn bị hệ thống an toàn chặn nên AI dừng, không lách nữa. (2) Graph API cần xác minh SMS cho tài khoản nhà phát triển; bấm gửi lại 3 lần bị Facebook khoá tạm 15–30 phút. (3) Đăng YouTube cũng vướng đúng giới hạn 10 MB/hộp thoại chọn file; anh hỏi "bảo api Claude" → AI giải thích API Claude ($100) chỉ để agent suy nghĩ, còn tải phim lên YouTube phải dùng YouTube Data API (miễn phí). (4) anh bực vì AI đoán sai trang (đã chuyển sang trang "Chuyện Làng Việt" mà AI vẫn mở nhầm).
- Bài học: upload video lớn lên Facebook/YouTube bằng trình duyệt tự động bị chặn ở 2 tầng (10 MB + chuột thật) — hướng đúng là Graph API / YouTube Data API cài một lần. Khi anh nói "chuyển rồi" phải kiểm tra lại đang đứng ở trang nào trước khi làm. Mỗi clip đạt QA thì tự cho làm clip kế, không chờ anh nhắc.

### [Claude Code – tab "Phòng agent VINEX"] Phòng 3D, bài mẫu ảnh người mẫu mới, trực page
- Mình hỏi/giao: anh thấy bố cục văn phòng 3D chưa cân đối → thu khuôn viên 116→96 m, chừa 2 lô trống hai bên, đưa cây xăng + rửa xe ra ngoài hàng rào; vỉa hè/sân thể thao đè lên đường vành đai thì sửa lại theo toạ độ (đường ±18, rộng 10 m); thêm nút "🏸 Ra sân". Anh phát hiện page hãng có 3 bài mới có ảnh người mẫu → hỏi "mình đã lấy về chưa".
- AI làm: tải 25 ảnh gốc 2048px về `_vinex_tam\VinexGifts_anh\moi_09-12\`, so MD5 với lô cũ (0 tấm thiếu); phòng làm 6 bài (vinex-anh soi → vinex-caption → vinex-kiemduyet) đều ĐẠT; chèn 3 bài mẫu ảnh mới (Phúc Xuân Đinh Mùi, Đinh Mùi Khởi Phúc, Hạc Đỉnh) vào lịch hôm nay, đã bật "Thu hút tin nhắn"; phát hiện lỗi cũ — một số bài lên lịch dùng ảnh bìa page làm ảnh bài, anh hỏi vì sao chèn → phòng dừng chờ anh duyệt xoá rồi mới đổi ảnh khác. Trực page chạy mỗi ~9 phút, phần lớn "đang tắt/không có tin mới".
- Lỗi / vướng: máy chủ phòng quan sát (cổng 7799) bị tắt theo phiên cũ → bật lại; trang hỏi mật khẩu, AI không tự nhập; app thêm vào màn hình chính iPhone mở thành Safari → thêm khai báo manifest để chạy toàn màn hình (chưa thử trên iPhone). Anh hỏi tắt máy còn dùng được không → không, phòng chạy ngay trên máy.
- Bài học: khi sửa bố cục 3D phải kiểm bằng toạ độ chứ không nhìn mắt; ảnh bìa page không được dùng làm ảnh bài.

### [Claude Code – tab "Omini voi" / dọn ổ] Ổ C đầy 100% — dọn khẩn rồi chuyển dữ liệu sang D
- Mình hỏi/giao: ổ C còn 174 MB → 0 byte; anh dặn "đừng xoá gì liên quan nghe video", rồi "chuyển thêm ít dữ liệu từ ổ C sang ổ D".
- AI làm: xoá cache 3 trình duyệt (Chrome, Cốc Cốc, Edge) ~867 MB, nhả được ~8 GB; giữ VoiceStudio và Claude-Data (2.041 MB); chuyển kho mô hình whisper 5 GB sang D và nối bằng junction để skill nghe video không đổi đường dẫn; so mã hạch sha512 rồi cài lại Antigravity.
- Lỗi / vướng: AI đã lỡ xoá thư mục chương trình Antigravity (917 MB, xoá bằng lệnh nên không vào Thùng rác) trước khi anh duyệt — cài đặt/lịch sử trong Roaming còn nguyên, cài lại từ bản có sẵn. Hôm qua AI cũng nói sai "Claude-Data chỉ là cache". Ổ C vẫn tụt dù đang xoá → có tiến trình đang ngốn đĩa.
- Bài học: đã có luật "liệt kê cho anh quyết, không tự xoá" — vẫn lỡ tay; lần sau xoá bằng cách chuyển Thùng rác hoặc chờ anh gật.

### [Claude Code – phiên lịch] "Kịch bản phim – học mỗi ngày" (09:55)
- Phiên tự chạy theo lịch, học thêm cách viết kịch bản cho phim đang làm (không có tương tác của anh).

## 08/12/2026

### [Claude Code] Phòng agent VINEX — kiểm kê 3 phòng agent đang chồng chéo, bắt đầu tái cơ cấu với một "Master"
- Mình hỏi/giao: anh Trương đưa một báo cáo đề xuất tái cơ cấu "Phòng Agent VELTRIX" (soạn bằng Codex/ChatGPT, lưu ở `Documents\Codex\2026-12-08\...\Bao-cao-de-xuat-tai-co-cau-Phong-Agent-VELTRIX.md`), giao kiểm kê lại cho đúng trước khi làm theo.
- AI làm: đọc kỹ mới phát hiện trên máy có **3 phòng agent** chứ không phải 1 — (A) 22 vai trò ở `C:\PhongAgent` mà báo cáo Codex nhắm tới, (B) 7 agent VINEX + 5 agent Làm Phim ở `Pictures\.claude` (phòng ĐANG chạy Page thật), (C) 7 agent ở `Documents\film-ai-studio` (chưa kiểm sâu). Vạch ra báo cáo Codex sai 2 điểm (tự nhận "0 hồ sơ được xem" và "chưa chép bản khung" trong khi `C:\PhongAgent` đã có đủ 22 hồ sơ), và chứng minh phòng A **chưa từng chạy thật** (0 task lịch Windows, cấu hình còn để trống tên kênh, mọi thư mục sản phẩm đều rỗng, chỉ có 1 lượt thử khô 07/12). Viết báo cáo kiểm kê (`_veltrix\KiemKe_PhongAgent_08-12-2026.md`) rồi phương án riêng cho phòng B (`_veltrix\PhuongAn_Master_PhongVINEX.md`): thêm agent `vinex-master` (model opus, tool Agent) nhận MỤC TIÊU rồi tự chia việc cho 7 agent VINEX cũ (không xoá ai), cộng sổ bài học `_vinex_tam\KyNang\` và trần an toàn `Pictures\.claude\settings.json` (chặn agent tự sửa luật/tự sinh đồng nghiệp).
- Lỗi/vướng: gọi thử `vinex-master` ngay trong phiên vừa tạo hồ sơ thì báo lỗi "Agent type not found" — xác nhận được một giới hạn nền tảng: hồ sơ agent mới chỉ nạp lúc phiên bắt đầu, không nạp giữa phiên.
- Bài học: trước khi làm theo một báo cáo do AI khác soạn, phải tự kiểm lại bằng chứng từ tệp thật — báo cáo Codex đưa ra số liệu "trùng lặp" mà chưa hề đọc hồ sơ nó đề xuất gộp. Muốn thêm "Master" gọi agent con lâu dài thì phải ghi hồ sơ rồi mở phiên MỚI, không dùng được ngay trong phiên đang tạo.

### [Claude Code] Phim mới "Người Hùng Đường Ray" — chạy một buổi rồi bị anh Trương cho dừng hẳn
- Mình hỏi/giao: bắt đầu dự án phim ngắn mới "Người Hùng Đường Ray" (ông Nhơn, cháu Phúc, bối cảnh đường ray); trong lúc làm, anh Trương sửa gắt góc máy K08 ("xe máy phải hướng về đường ray chứ, sao lại nhìn góc khác") vì bản trước làm sai logic không gian.
- AI làm: tạo ảnh gốc nhân vật/bối cảnh bằng ChatGPT (K02–K19, trong đó K11/K13/K14/K15 có vài bản thử lại), viết kịch bản (`Phim_NguoiHungDuongRay\kichban.md`), chạy C01 trên Gemini và ĐẠT; sửa lại góc máy K08 theo đúng góp ý (nhìn dọc theo đường thấy cả xe máy hướng đường ray + cháu Phúc + ông Nhơn chạy xa dần).
- Lỗi/vướng: C07 bị Gemini từ chối thẳng vì bộ lọc an toàn (không rõ lý do cụ thể, ghi vào `KinhNghiem_PhongAgent.md` lúc 14:56); anh Trương ra lệnh **tạm dừng hẳn** dự án lúc 14:35 hôm nay, chỉ có đúng C01 đạt.
- Bài học: gặp bộ lọc an toàn của Gemini từ chối clip thì dừng lại hỏi ý anh Trương (đổi lời thoại nhẹ hơn hoặc thử lại sau), không tự ý viết lại lệnh để lách luật.

### [Claude Code] Phim "Căn Nhà Chia Ba" Tập 3 — ghép xong bản đầy đủ, làm nét kỹ hơn mọi lần trước
- Mình hỏi/giao: clip C01–C16 (trừ C07 vướng ở trên) đã được anh duyệt qua điện thoại từng clip trong vài ngày qua; hôm nay ghép lại thành Tập 3 hoàn chỉnh.
- AI làm: ghép full (`ghep\CanNhaChiaBa_Tap3_full.mp4`, ~105 MB, xong 16:42), làm nét qua nhiều bước (bản trước khi làm nét `_v1_truoc_lam_net`, bản chuyển cảnh `_v3_chuyencanh`, bản `_v4`, rồi bản gốc 720 `_full_goc720`), có đối chiếu ảnh so sánh trước/sau làm nét ở 3 mốc thời gian (`_so_sanh_lam_net\`); xuất bản 1080 nét tối đa (`_1080_netmax`) + bản xem thử nhẹ; làm bìa `bia\AnhBia_CanNhaChiaBa_Tap3.jpg` (16:20) và `Caption_TikTok_Tap3.txt`.
- Lỗi/vướng: không ghi nhận lỗi kỹ thuật lớn trong lượt ghép này.
- Bài học: quy trình làm nét nhiều bước (so khung trước/sau ở nhiều mốc giây) giúp kiểm tra được mức nét có đều cả tập hay chỉ đẹp một đoạn.

### [Claude Code] Dọn ổ C — tự phát hiện và sửa 2 chỗ đo nhầm từ hôm trước
- Mình hỏi/giao: tiếp tục dọn ổ C sau khi hôm trước (07/12) mới dừng ở bước đề xuất.
- AI làm: xoá 16 bản runtime Codex cũ, 28 thư mục rác Chrome, cache HyperFrames, vài scratchpad phiên cũ — thu hồi 4.155 MB, ổ C từ 9,34 GB lên 13,4 GB trống; tự phát hiện và sửa 2 câu nói sai hôm 07/12: `.cache\watch` 3,6 GB thực ra là `whisperx-venv` (bộ Python của skill nghe-video, PHẢI GIỮ, suýt xoá nhầm) không phải video; `.cache\huggingface` thực ra 5,1 GB chứ không phải 685 MB (hôm trước chỉ đo một thư mục con). Cả hai đã ghi vào `XuongVideo\KyNang_ThamKhao.md`.
- Lỗi/vướng: soi code 2 skill (`nghe-video`, `watch`) thấy cả hai chỉ dùng đúng bản `small` 464 MB, còn 3 bản model to (`large-v3` 2,9 GB, `medium` 1,5 GB, `whisper small.pt` mồ côi 461 MB) và cache n8n cũ 61 MB là dư — đã hỏi anh Trương có đồng ý xoá thêm ~5 GB không, CHƯA xoá.
- Bài học: trước khi báo dung lượng một thư mục, phải đo đúng cấp thư mục cần đo, không đo nhầm thư mục con rồi suy ra cho cả thư mục lớn.

### [Claude Code] Phần mềm "trực page" bán cho khách — demo 3 tab, thử một câu hỏi thật
- Mình hỏi/giao: anh Trương xem demo qua điện thoại, hỏi tiến độ.
- AI làm: chụp gửi 3 ảnh tab Nạp (khai báo sản phẩm, có nút micro nói thay gõ), tab Sổ tay (luật "chỉ nói đúng trong sổ tay, không bịa") và tab Thử; gõ thật câu khách hay hỏi "shop có hộp nào tặng sếp được không em" — phần mềm trả lời đúng hướng, tự chọn gợi hộp đắt hơn hợp cảnh tặng sếp rồi hỏi tiếp giữ chuyện. Thêm nhiều file thật cho phần nối Facebook (`fb\graph.js`, `fb\webhook.js`, `fb\trucpage.js`) và bộ bài kiểm tra (`kiemtra\*.test.js`).
- Lỗi/vướng: không có trong lượt này.
- Bài học: chỗ đáng tiền của phần mềm không phải trả lời đúng giá, mà là tự đọc ra hoàn cảnh (tặng sếp) để gợi đúng sản phẩm và giữ được mạch chuyện.

### [Claude Code] phim-kichban — buổi tự học hằng ngày lần thứ hai, chạy trôi không bị treo
- Mình hỏi/giao: không trực tiếp — tác vụ lịch `phim-kichban-hoc-moi-ngay` (08:13) tự chạy, lần này không bị treo quyền như hôm 07/12.
- AI làm: nghiên cứu 3 chủ đề mới (hook 3 giây đầu nên mở bằng chi tiết gây hỏi chứ không phải cảnh yên bình; kết tập kiểu "no cảm xúc nhưng chưa giải hết" để cliffhanger không hụt hẫng; giữ lời thoại tự nhiên, ngắn, không giảng đạo), ghi vào `KyNang_ThamKhao.md` kèm cách áp cho Tập 2 và rà lại thoại "Bát Đũa Chờ Con", báo vào phòng chat Làm Phim.
- Lỗi/vướng: không có.
- Bài học: việc tự học hằng ngày này không cần anh Trương duyệt gì, chạy xong tự báo cáo là đủ.

### [Claude Code] Trực page VINEX — nhiều lượt trong ngày, chưa có tin khách mới
- Mình hỏi/giao: lệnh trực page lặp lại nhiều lượt trong ngày (phiên "Phòng agent VINEX") để canh tin nhắn khách ngoài 8 câu FAQ tự động.
- AI làm: mỗi lượt mở hộp thư Business Suite, đọc, không thấy tin khách chưa có người trả lời nên đóng tab và báo "Trực page: không có tin mới."
- Lỗi/vướng: không có.
- Bài học: không có gì mới; giữ nhịp trực page đều để không bỏ lỡ khách thật khi có.

### [Claude Code] Phòng Làm Phim — thêm 2 nhân viên đăng bài FB/YouTube + "cấp bậc" cho agent + văn phòng 3D mới (phiên "Làm phim" vẫn đang mở lúc ghi mục này)
- Mình giao: lập thêm agent đăng phim đã hoàn chỉnh lên một trang Facebook và kênh YouTube MỚI (khác VINEX) — chỉ đăng SAU KHI mình báo đã đăng TikTok rồi; dựng thêm toà nhà "Văn phòng Truyền thông" trong trang xem 3D của phòng cho các nhân viên mới.
- AI làm: tạo xong `phim-dangfb.md`, `phim-dangyoutube.md` (chờ lệnh "đã đăng tiktok" mới chạy); viết thêm agent thứ 3 "Tìm xu hướng" (`phim-xuhuong.md`, để trong thư mục tạm, chờ mình tự dán vào `.claude\agents`); dựng toà nhà mới trong `vanphong3d.html`, nối lối đi sang Phim trường, thêm nút xem camera riêng; cùng lúc thêm một hệ "sao/cấp bậc" (`CapBac.json`) để chấm điểm từng nhân viên theo mốc việc làm đúng/sai (ví dụ phim-video được cộng sao vì "dừng đúng khi Gemini chặn, không lách luật" và vì dựng xong C11–C13).
- Lỗi/vướng: toà nhà mới lúc đầu bị đặt RA NGOÀI hàng rào khuôn viên — mình bắt được "ở trong khuôn viên chứ đây là ngoài rồi", AI đang sửa lại ranh giới hàng rào; một đoạn cần mật khẩu để xem trang, AI chủ động không tự đọc file mật khẩu mà nhờ mình gõ tay.
- Bài học: khi thêm toà nhà mới vào bản đồ 3D phải kiểm lại ranh giới khuôn viên ngay, không chỉ vẽ toà nhà là xong; việc riêng của hệ thống (mật khẩu) luôn để mình tự gõ, AI không tự đọc hộ dù đọc được.

## 07/12/2026

### [Claude Code] Phòng Làm Phim — tác vụ tự học hằng ngày của agent viết kịch bản, chạy lần đầu nhưng bị treo
- Mình hỏi/giao: không có — đây là tác vụ lịch tự động "phim-kichban-hoc-moi-ngay" lần đầu được tạo và tự chạy lúc 09:07 sáng, không ai ngồi cạnh.
- AI làm: agent `phim-kichban` đọc hồ sơ của chính mình và `KyNang_ThamKhao.md` để tránh lặp bài học cũ, bắt đầu tìm kiếm trên mạng cách kể chuyện/viết kịch bản hấp dẫn.
- Lỗi/vướng: dừng treo ngay ở bước ghi file (cần ai bấm cho phép quyền Edit) vì không có người ngồi cạnh phiên tự động — tới hết ngày vẫn chưa ghi được bài học mới vào `KyNang_ThamKhao.md`, chưa gửi báo cáo vào phòng chat.
- Bài học: tác vụ tự động có bước cần quyền (Edit/Bash) sẽ bị treo nếu chưa cấu hình cho phép chạy không cần duyệt; cần xem lại quyền của agent `phim-kichban` hoặc cách tác vụ lịch này được gọi.

### [Claude Code] phim-kichban — buổi tự học được gỡ treo, chạy xong trong ngày
- Mình hỏi/giao: không trực tiếp — sau khi lần chạy sáng bị treo (mục trên), tác vụ được chạy/duyệt tiếp trong phiên "Kịch bản phim - học mỗi ngày" và hoàn tất lúc 09:49.
- AI làm: đọc lại hồ sơ `phim-kichban.md` + `KyNang_ThamKhao.md` để tránh lặp bài cũ, WebSearch 3 chủ đề mới (lời thoại tự nhiên bớt sến — tránh nói thẳng cảm xúc ra miệng, mỗi nhân vật có "tật nói" riêng; phân tích phim ngắn viral "If Anything Happens I Love You"; cách khớp cấu trúc hook→conflict→payoff với định dạng 6 clip 10s/phần của anh), ghi vào `XuongVideo\KyNang_ThamKhao.md` và báo vào phòng chat Làm Phim bằng `baocao.js`.
- Lỗi/vướng: không có, chạy trọn buổi.
- Bài học: 3 mẹo mới sẽ được thử áp dụng vào lần viết kịch bản thật tiếp theo rồi ghi lại có hợp hay không.

### [Claude Code] Phim "Căn Nhà Chia Ba" Tập 3 — agent phim-video tự làm clip C04, dừng đúng luật chờ duyệt
- Mình hỏi/giao: không trực tiếp trong ngày — agent con (subagent trong phiên "Làm phim") tiếp tục làm clip theo kịch bản Tập 3 đã có.
- AI làm: soạn prompt video (Lan nói "Mẹ giấu. Cả em cũng không biết, cho tới hôm nay.", Minh ngồi yên khép miệng tuyệt đối), lấy khung cuối C03 làm ảnh gốc cho đúng continuity, gửi Gemini (tài khoản Đào Phúc Trương CO25.10), tải về, tự kiểm kỹ thuật bằng ffmpeg (dò cắt cảnh, so khung đầu/cuối tránh trôi máy, cắt khung theo mốc giây) và Whisper (khớp 100% lời thoại, không lặp, đúng 1 giọng).
- Lỗi/vướng: không có, kỹ thuật đạt ngay.
- Bài học: đúng luật cứng của phòng Làm Phim — làm xong 1 clip 10s là dừng, không tự chạy tiếp C05 mà chờ anh Trương duyệt qua điện thoại; C01 đã đạt, C02–C04 đang chờ duyệt.

### [Claude Code] Phòng Agent dạy AI — dựng xong văn phòng 22 agent cho một kênh mới
- Mình hỏi/giao: anh Trương quyết các lựa chọn khi dựng: kênh mới (đặt tên sau), cho agent tự đăng 100% không cần duyệt từng bài (khác hẳn luật "chưa duyệt thì không đăng" của VINEX/Làm Phim), dùng HeyGen bản miễn phí.
- AI làm: dựng `C:\PhongAgent` — 22 "nhân sự" Claude Code chạy ẩn theo Task Scheduler, viết trần an toàn cứng trong `cong-cu\chot-quota.py` (giới hạn 5 Reel/8 bài fanpage/5 TikTok/20 bình luận/40 tin Zalo mỗi ngày, chỉ chạy 07:00–22:00, có cầu dao tắt `TAM-DUNG.txt`), trang giám sát riêng tư dạng văn phòng 3D, bài kiểm tra an toàn 35 bài. Phát hiện 2 vướng kỹ thuật Windows: thư mục chưa "tin cậy" thì Claude bỏ qua cả allow/deny trong settings.json nên phải truyền `--allowedTools`/`--disallowedTools` qua dòng lệnh; prompt nhiều dòng phải đưa qua stdin vì PowerShell tách chuỗi nhiều dòng thành nhiều đối số.
- Lỗi/vướng: hai điểm kỹ thuật trên, đã có cách né.
- Bài học: hệ thống chạy tự động hoàn toàn (không ai duyệt) cần trần an toàn cứng viết trong code, không chỉ dựa vào lời hứa trong prompt.

### [Claude Code] Biến công nghệ phòng agent thành sản phẩm bán cho khách — bắt đầu dựng 2 nhánh demo
- Mình hỏi/giao: anh Trương muốn thử bán lại công nghệ hai phòng agent (VINEX, Làm Phim) cho khách khác; với nhánh Làm Phim, anh chọn hướng "Tự động 100%" — khách bấm nút, hệ thống ra thẳng một phim hoàn chỉnh, không qua thao tác tay/duyệt nào.
- AI làm: mở 2 phiên con song song — "Xây sản phẩm web Làm Phim AI tự động để bán" (đang dò/thử các trang tạo ảnh/video AI qua trình duyệt để ráp quy trình tự động) và "Phần mềm trực page bán cho khách" (dựng demo phần mềm phỏng vấn chủ shop 12 câu hỏi rồi tự sinh "sổ tay" tư vấn bán hàng, viết theo kiểu viết bài kiểm tra trước — 34/34 bài qua — xong 2 lõi `phongvan.js` và `sotay.js`).
- Lỗi/vướng: 2 lỗi nhỏ tự bắt được khi chạy thử (nói "0đ" phải sửa thành "miễn phí"; câu hỏi món thứ 2 trở đi lặp lại dài dòng, sửa gọn lại) — đã sửa ngay.
- Bài học: phát hiện demo phần mềm trực page có thể chạy bằng `claude -p` giống `chat.js` của Phòng agent VINEX đang dùng → ăn vào gói Claude đã trả, demo 0đ, chỉ phát sinh phí API khi bán thật cho khách (~135.000đ/khách/tháng).

### [Claude Code / ChatGPT] MKT kênh "LƯỜI" — hoàn thiện cap và đăng video "hậu trường dựng web" Thuận Thiên (v17)
- Mình hỏi/giao: anh Trương yêu cầu viết lại cap nhiều lần (bỏ câu nhắc thời lượng, thêm câu mời khách liên hệ làm web, rồi viết lại theo đúng văn anh đọc), cuối cùng báo "đã đăng".
- AI làm: sửa bìa (bỏ dòng "1 phút 20 giây"), soạn nhiều bản cap (dài/ngắn) mời khách nhắn tin làm web, để "nhắn tin/inbox" thay số điện thoại vì TikTok hay chặn hiển thị số, ghi bài học buổi vào `KyNang_ThamKhao.md` (cách xoá phông người, tua nhanh trước rồi mới tách nền tiết kiệm 2/3 công, cỡ/vị trí người theo mẫu @hieulab3, không nhắc thời lượng/AI trong cap).
- Lỗi/vướng: không có.
- Bài học: cap mời khách nên dùng "nhắn tin/inbox" thay số điện thoại trần để tránh TikTok chặn hiển thị.

### [Claude Code] Dọn ổ C — phát hiện rác tạm ~9,8 GB sinh ra trong ngày
- Mình hỏi/giao: anh Trương hỏi đã chuyển dữ liệu từ ổ D sang C chưa (câu trả lời: chưa, không có gì chuyển ngược).
- AI làm: soi lại dung lượng ổ C (tụt từ 20,34 GB xuống 12,5 GB), tìm ra rác tạm của chính hôm nay: `.cache\watch` (video skill watch) 3,6 GB, `.cache\codex-runtimes` 2,6 GB, `Temp\claude` 2,1 GB, hơn 20 thư mục `Temp\chrq_*` của Chrome ~1,1 GB, `.cache\hyperframes` 269 MB — đề xuất xoá hết (~9,8 GB, không mất dữ liệu).
- Lỗi/vướng: không có, đang chờ anh đồng ý xoá.
- Bài học: không có gì mới, giữ thói quen theo dõi dung lượng ổ C sau các việc dùng công cụ trình duyệt/video.

## 05/12/2026

### [Claude Code] Phim "Căn Nhà Chia Ba" Tập 2 — tốn gấp 4-5 lần hạn mức Gemini mỗi lệnh, đi tìm nguyên nhân hai lần
- Mình hỏi/giao: agent tự lái Chrome gửi lệnh video cho Gemini (clip C01–C09 Tập 2); anh Trương phản bác khi agent báo "Gemini tự sinh nhiều bản/lần là bình thường" — anh nói "t làm chỉ ra 1 bản thôi".
- AI làm: lần 1 kiểm tra Thư viện Gemini, thấy mỗi tài khoản có 2 tab trùng mở song song (do gọi `find`/`navigate` không chỉ rõ tabId) → kết luận do tab trùng, sửa bằng cách luôn đóng tab trùng trước khi gửi. Làm lại clip C04 với đúng 1 tab vẫn bị lặp lại hiện tượng → lần 2 mở từng video trùng trong Thư viện so nguyên văn lệnh đã gửi ở mỗi bản, phát hiện gốc rễ thật: file lệnh viết mỗi câu một dòng, công cụ gõ phím tự động hiểu mỗi lần xuống dòng là bấm Enter = gửi non, nên 1 lệnh nhiều dòng thành nhiều lượt gửi dở dang, mỗi lượt tốn 1 video. Sửa bằng cách nối lệnh thành 1 dòng duy nhất trước khi gõ (áp dụng từ C05).
- Lỗi / vướng: kết luận lần 1 tưởng đúng (có vẻ hợp lý, còn tìm thêm tài liệu Veo để tin thêm) nhưng chỉ là nguyên nhân phụ; phải bị anh Trương phản bác tiếp mới tìm ra gốc rễ thật.
- Bài học: không tự tin vào kết luận đầu tiên "nghe hợp lý" khi chưa so dữ liệu gốc (ở đây là so nguyên văn lệnh từng bản lặp); việc kiểm tab trùng vẫn nên giữ làm thói quen tốt nhưng không phải là nguyên nhân chính. Đã ghi chi tiết vào `XuongVideo\KyNang_ThamKhao.md`.

### [Claude Code] phim-kichban — bị nhắc đã bỏ qua bước "research trước khi viết" kịch bản Tập 2
- Mình hỏi/giao: không có yêu cầu trực tiếp trong ngày — agent tự rà lại và thừa nhận khi viết `KichBan_CanNhaChiaBa_Tap2.md` (đã xong, đã được anh Trương duyệt từ trước) đã KHÔNG dùng WebSearch tìm hiểu cách kể chuyện đang thu hút trước khi viết, vi phạm đúng mục "liên tục học hỏi" trong hồ sơ `phim-kichban.md` của chính nó.
- AI làm: làm bù nghiên cứu (xu hướng phim ngắn/micro-drama Việt trên TikTok/Reels/Shorts, hook 3 giây, cấu trúc cold open → escalation → cliffhanger, phép thử "quyết định cuối cảnh có khó hơn lúc đầu không") rồi đối chiếu lại với kịch bản Tập 2 đã viết. Kết quả: kịch bản đã viết khớp phần lớn nguyên tắc (hook trả lời ngay, nhịp chậm-nhanh xen nhau, kết mở đúng kiểu "decision") — nhưng là trùng hợp đúng hướng, không phải vì đã kiểm chứng trước — nên quyết định GIỮ NGUYÊN không sửa chữ nào (sửa có thể lệch khẩu hình/âm thanh đã dựng theo văn bản cũ).
- Lỗi / vướng: quên ghi bài học ngay sau khi viết kịch bản, phải tự phát hiện sau.
- Bài học: bước research phải làm TRƯỚC khi viết, không phải sau khi đã được duyệt; ghi lại ngay, không để dồn. Đã ghi vào `XuongVideo\KyNang_ThamKhao.md`.

### [Claude Code] VINEX — giải được bài toán tải ảnh lên Business Suite qua trình duyệt
- Mình hỏi/giao: agent `vinex-lichdang` cần đính ảnh vào bài đăng qua Business Suite nhưng nút "Thêm ảnh/video" mở hộp thoại chọn file của Windows, nằm ngoài tầm tay công cụ trình duyệt.
- AI làm: phát hiện Facebook dựng `input[type=file]` thật rồi giấu ngay; gài một "bẫy" `document.createElement` bằng `javascript_tool` để giữ lại ô input file trước khi bấm nút, đặt nhãn để `find` nhận ra, rồi dùng `file_upload` đẩy ảnh từ `Pictures\_vinex_tam\_anh_dang\` (ảnh phải nằm trong thư mục phiên đọc được, không lấy trực tiếp từ Desktop).
- Lỗi / vướng: ảnh ở `Desktop\ANH QUA VINEX` bị từ chối vì ngoài thư mục phiên; phải gài bẫy lại mỗi lần tải trang vì bẫy mất khi reload; mỗi lượt gọi phải dưới 10 MB tổng dung lượng.
- Bài học: quy trình 5 bước đã viết thành tài liệu `.claude\CachTaiAnhLen_BusinessSuite.md` để agent sau dùng lại ngay, không phải dò lại từ đầu.

### [Claude Code] VoiceStudio/OmniVoice — cài xong app nhân bản giọng, còn chờ anh Trương ghi âm
- Mình hỏi/giao: anh Trương hỏi dồn "xóa xong thì dùng được omini để nhái giọng t rồi chứ".
- AI làm: dọn ổ cứng lấy chỗ trống, cài app VoiceStudio (nhận đúng card NVIDIA GPU/CUDA), từ chối gửi thống kê sử dụng, bấm cài bộ chạy local (~9 GB), dò cổng máy nhân giọng (OmniVoice, cổng 3900) chưa bật nên mở lại cửa sổ app.
- Lỗi / vướng: máy không có micro thật (chỉ có micro ảo của DeskIn) nên không tự ghi mẫu giọng được.
- Bài học: cần anh Trương ghi âm 30 giây bằng điện thoại (giọng nói thường, không nhạc, không ồn) rồi gửi qua Zalo để có mẫu giọng nhân bản — việc chỉ anh làm được.

### [Claude Code] Veltrix — làm video "hậu trường dựng web" cho trang Thuận Thiên Shop
- Mình hỏi/giao: tiếp tục làm video hậu trường kiểu @hieulab3 (đã làm cho Lụa/Soleform/Nhà Ven Hồ) cho một trang mới — "làm web này cơ" kèm ảnh trang Thuận Thiên.
- AI làm: dựng theo đúng công thức 5 chương (Phác bố cục → Thiết kế ảnh → Màn đầu thành hình → Website hoàn chỉnh → Đẹp trên mọi màn hình), sửa 2 lần: thêm ảnh trang thật mờ phía sau để nét vẽ bám đúng bố cục thay vì vẽ trên khung trống, rồi sửa tiếp vị trí nhãn "BẢN THẬT LÀM THAM CHIẾU" và giấy note đang che chữ. Xuất `_web_tam\phim_lua\HauTruong_ThuanThien_v2.mp4`.
- Lỗi / vướng: trình duyệt của AI chưa vào được trang Thuận Thiên trên claude.ai (báo Sign in) vì trang chưa bật chia sẻ công khai — phải dùng tạm ảnh anh gửi; nửa dưới khung hình (chỗ người ngồi gõ máy) vẫn đang trống, cần anh Trương quay.
- Bài học: nét vẽ phác bố cục phải bám theo ảnh trang thật mờ phía sau ngay từ đầu mới nhìn hợp lý, không vẽ tay theo cảm giác.

### [Claude Code] VINEX — sửa 2 lỗi cap đã đăng, dựng thêm agent duyệt bài tự động
- Mình hỏi/giao: anh Trương phát hiện cap bài "TẾT CẬN KỀ RỒI" (đăng 4/12) bị hashtag `#kimduongvanphuctamson` dính liền ngay sau dòng cuối, nuốt mất chữ "QUÀ CHƯA?"; cũng phát hiện bài video "Duyên Hoạ Tứ Bình" ghi sai "Duyên HỎA" ở tiêu đề khác với thân bài "Duyên HỌA".
- AI làm: sửa lại 2 cap, rà toàn bộ 23 bài đã đăng + 7 bài đã lên lịch tìm lỗi tương tự (chỉ còn đúng 1 bài lỗi hashtag), thêm luật hashtag phải cách chân bài 1 dòng trống. Dựng thêm agent thứ 6 cho phòng VINEX là `vinex-kiemduyet` — anh Trương uỷ quyền cho agent này tự duyệt bài thay anh, không cần gõ "duyệt" nữa.
- Lỗi/vướng: trước đó có vài thẻ "Vướng" bị kẹt oan do agent con thiếu tool Chrome từ phiên cũ, việc thực ra đã xong — phải dọn lại cho đúng trạng thái.
- Bài học: hashtag phải tách dòng rõ với chân bài; có agent chuyên duyệt giúp bớt việc chờ anh gõ tay mỗi bài.

### [Claude Code] VINEX — chuẩn bị chuyển phòng agent sang máy chủ chạy 24/24
- Mình hỏi/giao: anh Trương muốn tắt máy nhà vẫn dùng được app điện thoại — cần chuyển "Phòng agent VINEX" sang một máy chủ Windows khác chạy liên tục.
- AI làm: viết bộ 3 file trong `_ChuyenSangMayChu\` (`1_DongGoi.bat` đóng gói 7 phần ~1,8 GB qua USB, `2_CaiTrenMayChu.bat` cài ở máy chủ, `HuongDan_MayChu.md` hướng dẫn), kèm cảnh báo 3 điểm dễ sập: tên tài khoản Windows phải là `Admin` (đường dẫn đang ghi cứng), tài khoản Claude trên máy chủ khác nên ăn hạn mức riêng của nó, và `CLAUDE.md` sẽ bị ghi đè trên máy chủ (có giữ lại bản cũ). Viết thêm cách chạy `canhgac.js` để server tự bật lại khi chết, và cách Claude ở máy nhà vẫn sửa được phòng qua ổ mạng chia sẻ, không cần Remote Desktop.
- Lỗi/vướng: việc này mới ở bước viết tài liệu/công cụ, anh Trương chưa thực hiện (chưa cắm USB đóng gói).
- Bài học: tách rõ việc máy chủ bắt buộc phải tự làm (đăng nhập Claude, đăng nhập Facebook trên Chrome) khỏi việc có thể làm hộ qua chia sẻ ổ mạng.

### [Claude Code] VINEX — thêm nick phụ quản trị page, rà lại toàn bộ bài đã lên lịch
- Mình hỏi/giao: anh Trương thêm một nick phụ có quyền quản trị cho page VINEX (không đổi page); phiên "Dự án Vinex" giao cho "Phòng agent VINEX" kiểm tra xem nick mới có đăng/lên lịch được không, có giữ được nút "Thu hút tin nhắn" không.
- AI làm: tạo một bài hẹn giờ xa (31/12) để thử kín (không lộ ra ngoài cho khách thấy), xác nhận lên lịch được và bật được nút, rồi xoá bài thử, đếm lại đúng 9 bài gốc. Sau đó rà lại toàn bộ 12 bài MẪU + 11 bài video đã lên lịch để chắc nick mới không làm hỏng gì.
- Lỗi / vướng: không ghi nhận lỗi trong lần thử này.
- Bài học: với page bán hàng thật đang có khách xem, mọi phép thử phải làm kín (hẹn giờ xa, xoá ngay sau khi xác nhận) để không lộ ra ngoài.

### [Claude Code] Veltrix — hoàn thiện chương "Phác bố cục" qua nhiều vòng sửa, rồi làm bản v5 bằng cách tải nguyên trang về quay
- Mình hỏi/giao: anh Trương liên tục góp ý qua ảnh/video thật của trang Thuận Thiên: chương "Phác bố cục" phải vẽ khung như thật rồi từng ô hiện nội dung ra, không phải chỉ mờ-rõ nguyên trang.
- AI làm: sửa nhiều vòng (ảnh tham chiếu mờ phía sau → bố cục vẽ bằng bút chì từng ô có nhãn → từng ô quét hiện nội dung → nền vàng hiện cuối) tới khi khớp đúng mô tả của anh; tự bắt và sửa 1 lỗi kỹ thuật (ảnh trang phình tràn khung giấy) trước khi gửi. Sau đó tìm được cách lấy nguyên trang Thuận Thiên thật (đang ở claude.ai, bị Cloudflare chặn chụp trực tiếp): dùng địa chỉ frame dạng `*.frame.claudeusercontent.com` → `curl` tải HTML + toàn bộ ảnh/video → chạy `python -m http.server` ngay trên máy → quay/chụp y hệt bản thật, không cần mạng, không bị chặn. Ra bản v5 dài 70 giây, đủ 6 phần cuộn, có bản điện thoại co giãn thật (không còn là ảnh desktop bị cắt dải).
- Lỗi/vướng: vẫn còn 2 việc chờ anh — quay đoạn người ngồi gõ máy cho góc trống, và quyết có ghép nhạc nền miễn phí không.
- Bài học: khi trang demo không bật Share, đi tìm địa chỉ frame rồi tải nguyên trang về chạy local là cách chắc nhất để quay/chụp đúng pixel — áp dụng được cho các trang Veltrix khác sau này.

### [Claude Code] Làm phim — soi C10 "Căn Nhà Chia Ba" Tập 2, báo số liệu 2 phim đã đăng, mở lại phòng với link mới
- Mình hỏi/giao: tiếp tục soi clip C10 bản làm lại (Hùng mấp máy môi); cuối ngày anh Trương gõ "mở phòng phim".
- AI làm: soi sơ bộ C10 thấy khá tốt rồi chuyển cho `phim-kiemduyet` soi chính thức (một agent con soi video bị cắt ngang khi phiên trước tắt, chưa rõ kết quả cuối); viết 2 báo cáo số liệu để anh dán vào nơi theo dõi: "Bát Đũa Chờ Con" sau 3 ngày (320 thích, 7 bình luận, 28 lưu) và "Căn Nhà Chia Ba" Tập 1 sau 1 ngày (40 thích, 1 bình luận, 5 lưu); mở lại server + cloudflared cho phòng Làm Phim, cấp link 3G mới (mật khẩu đổi theo, không ghi vào đây).
- Lỗi/vướng: không rõ kết quả soi chính thức C10 vì agent con bị dừng giữa chừng; link/mật khẩu phòng mới khác lần trước — anh dùng link cũ sẽ không vào được, phải xem lại `tunnel.log`/`MatKhau.txt`.
- Bài học: khi một agent con soi video bị cắt ngang do tắt phiên, nên chủ động resume/giao lại chứ không để treo lửng.

### [Claude Code] Omini voi (VoiceStudio) — tìm ra nguyên nhân thật khiến GPU không chạy được: driver quá cũ
- Mình hỏi/giao: tiếp tục cài VoiceStudio/OmniVoice; CUDA vẫn báo `False`.
- AI làm: phát hiện driver card màn hình đang là bản từ 04/2021, quá cũ so với yêu cầu; chọn tải driver NVIDIA bản 617.42 (990 MB, có chữ ký số hợp lệ) thay vì bản mới nhất 621.47 (đang bị nhiều người báo lỗi màn hình đen). Cài lần 1 không rõ có xong hay bị tắt dở; lần 2 bị kẹt vì 2 trình cài chạy cùng lúc (cần quyền admin nên AI không tự tắt được); anh Trương báo "đã khởi động lại" nhưng kiểm tra thấy máy thực ra chưa restart (chạy liên tục từ 18:12), có thể anh chỉ đóng cửa sổ; đang chạy lại trình cài lần 3.
- Lỗi/vướng: bước bấm Agree/Express/Restart của trình cài driver Windows không tự bấm hộ được, phải chờ anh Trương ngồi máy; vẫn chưa có mẫu giọng ghi âm nào để nhân bản.
- Bài học: "đã khởi động lại" nói miệng cần được xác minh lại bằng lệnh kiểm tra thời gian chạy máy, không mặc định tin đúng.

## 04/12/2026

### [Claude Code] VINEX — chốt luật nút "Thu hút tin nhắn" cho bài video
- Mình giao: đăng một video lên page, rồi thắc mắc sao bài video không có nút Gửi tin nhắn như mình vẫn thấy trên Business Suite.
- AI làm: thử đủ sáu đường — đính video trước rồi bật nút (nút xám), bật nút trước rồi đính video (Facebook tự đổi sang ảnh), video dài 1 phút 40 (vẫn thành thước phim), sửa bài video đã lên lịch (nút vẫn khoá), ô soạn bài ngay trên trang facebook.com (chưa đính gì thì có thẻ Gửi tin nhắn, vừa đính video là nhảy sang luồng thước phim và mất thẻ), và soi lại 5 bài video page đã đăng (không bài nào có nút).
- Lỗi / vướng: mình nhắc hai lần vì AI vội kết luận trước khi thử hết; sau đó AI mới chịu thử thêm hai đường cuối.
- Bài học: video dọc 9:16 luôn bị Facebook biến thành Reels, mà Reels thì không mang nút kêu gọi hành động. Bù bằng bình luận đầu tiên dưới tên page có link m.me. Đã ghi thành mục 7–8b trong `NguyenTac_DangBai_VINEX.md` để không ai thử lại.

### [Claude Code] Gom video từ 3 page Facebook của VINEX — hoá ra đã có sẵn
- Mình giao: cho agent đi các page Facebook của VINEX thu video về kho.
- AI làm: quét 3 page (vinexgroup.vn 42 clip, Vinex Gifts 4, page thứ ba 2), lọc theo ngày đăng còn 15 video Tết 2027, trình danh sách cho mình duyệt. Mình soi và bác 4 cái đăng trước 18/11 vì không phải hàng mùa này. Đến lúc chốt thì mình thấy quen, bảo kiểm tra lại — AI tra ra cả 11 video đều đã nằm sẵn trong `_vinex_tam\video_page` từ hôm trước (81 clip).
- Bài học: trước khi đi gom bất cứ thứ gì phải tra thư mục sẵn có trước. Đã ghi thành bước bắt buộc đầu tiên trong hồ sơ agent `vinex-thuthap`, kèm mốc "chỉ lấy video đăng từ 18/11/2026 trở lại".

### [Claude Code] Làm app điện thoại "Phòng agent VINEX"
- Mình giao: muốn một app trên điện thoại, chat tương tác giao việc cho agent, agent làm gì đăng gì cũng gửi vào phòng chat tổng kèm hình ảnh dẫn chứng, và về nhà hay đi đường dùng 3G đều điều khiển được.
- AI làm: dựng app web chạy trên máy (Node thuần, không thư viện ngoài) với ba tab Phòng / Bảng / Duyệt; phòng chat gọi Claude Code trên máy nên trả lời đúng ngữ cảnh dự án; thêm đường cho agent báo việc kèm ảnh, bấm vào ảnh là phóng to; thêm icon để cài lên màn hình chính thành app thật; đặt mật khẩu cho app rồi mới mở ra internet bằng cloudflared để dùng 3G.
- Lỗi / vướng: Claude trên máy chưa đăng nhập nên lúc đầu phòng không trả lời được — mình tự đăng nhập một lần (AI không nhập hộ). Cloudflare từ chối cấp địa chỉ mấy lần (lỗi 429) nên phải để tự thử lại. Mình gõ nhầm `/exit` ở cửa sổ PowerShell trống mấy lần.
- Bài học: khoá mật khẩu phải làm TRƯỚC khi mở ra internet, không bao giờ ngược lại. Địa chỉ miễn phí của Cloudflare đổi mỗi lần mở lại app, phải nói trước để khỏi tưởng hỏng. Mình chọn mức quyền C (phòng tự sửa file và chạy lệnh) sau khi nghe AI nêu đủ cái được và cái mất.

### [Claude Code] Phòng agent VINEX — sửa app giữ bản cũ trong bộ nhớ điện thoại, ghép xong vocals clip 09–10
- Mình báo: tab Duyệt vẫn không hiện thẻ bài mới dù đã có 5 thẻ đang chờ.
- AI làm: tìm ra app trên điện thoại giữ bản cache cũ; sửa để app luôn lấy bản mới, thêm chấm đỏ trên tab Duyệt khi còn bài chưa quyết. Nhận bàn giao từ phiên "Dự án Vinex": chạy Demucs tách tiếng khỏi nhạc cho clip 09–10 (Miss World nếm hạt điều), ghép lại vocals vào hình (giữ giọng thuyết minh, bỏ nhạc), sửa hotline 13 bài cap về đúng số 085 207 6688 theo chốt sáng nay.
- Lỗi / vướng: phải nhắc mình đóng hẳn app rồi mở lại từ icon một lần để bỏ cache cũ.
- Bài học: app cài lên màn hình chính có thể giữ bản cache riêng, sửa code chưa chắc hiện ngay — cần chủ động kiểm tra và nhắc người dùng làm mới.

### [Claude Code] Dự án Vinex — bàn giao toàn bộ video VINEX sang Phòng agent
- Mình giao: chuyển ngữ cảnh video VINEX đang làm sang phòng agent VINEX.
- AI làm: viết hồ sơ bàn giao đầy đủ 8 mục (`_vinex_tam\BanGiao_VideoVINEX_04-12-2026.md`), tách tiếng khỏi nhạc bằng Demucs cho 2 clip Miss World nếm hạt điều, hỏi Gemini gợi ý thể loại nhạc + mốc khớp beat cho clip quảng cáo, rồi gửi qua `send_message` sang phiên Phòng agent VINEX.
- Lỗi/vướng: file tách nhạc nằm trong thư mục tạm, phải chuyển sang `THANH_PHAM` để không mất khi dọn máy.
- Bài học: khi hai phiên cùng làm một dự án, bàn giao bằng file + `send_message` giúp phiên kia đọc đúng ngữ cảnh ngay, không phải hỏi lại từ đầu.

### [Claude Code] "100 ngày xây kênh" — viết lại lệnh múa cho video VINEX (hộp quà Tết)
- Mình giao: xem video TikTok múa dân gian mẫu rồi chỉnh lệnh để video quảng cáo VINEX múa giống vậy, đồng thời đồng bộ trang phục/hộp quà giữa các clip nối tiếp.
- AI làm: dùng skill `watch` xem cả video tham khảo và bản ghép thử của mình — phát hiện lỗi nặng: hoa văn áo đổi hẳn (thêu chim phượng mới), ruột hộp quà đổi sản phẩm giữa 2 clip. Viết lại lệnh muse 3 clip × 10 giây, khoá chặt mọi chi tiết áo/hộp quà, dùng khung cuối clip trước làm ảnh đầu clip sau để nối liền mạch, có khung tự chấm điểm. Lưu `_vinex_tam\LenhMuse_MuaTruyenThong_25s.txt`.
- Lỗi/vướng: người mẫu đứng sau hộp quà nên không thể bước đi theo điệu múa gốc, phải đổi thành múa thân trên + tay.
- Bài học: nối cảnh bằng khung cuối từng làm mặt trôi ở Google Flow; với muse cần soi kỹ sau mỗi mối nối, chưa chắc muse tránh được lỗi này.

### [Claude Code] "Omini voi" — tìm hiểu VoiceStudio (nhân bản giọng, lồng tiếng, MCP)
- Mình hỏi: xem video giới thiệu công cụ rồi tư vấn có dùng được trên máy mình không.
- AI làm: gọi agent đọc tài liệu GitHub (README, cài Windows/Docker, MCP, hiệu năng), kiểm tra máy — card GTX 1660 SUPER chạy được không cần Docker, có bộ cài EXE sẵn; nhưng ổ C chỉ còn 16,3 GB trống (hơi sát); giọng mặc định OmniVoice là phi thương mại (CC-BY-NC) → không dùng được cho bài bán VINEX. Đang chờ mình đồng ý để tải bộ cài 222 MB.
- Lỗi/vướng: không có.
- Bài học: trước khi tải công cụ TTS mới phải tra giấy phép model mặc định — nhiều công cụ free chỉ miễn phí phần mềm, model giọng vẫn khoá thương mại.

### [Claude Code] "HeyGen video với Claude" — so giá gói tháng/năm theo câu hỏi "giá bn"
- Mình hỏi: giá bao nhiêu, rồi hỏi gói 29 đô làm được bao nhiêu video.
- AI làm: tra bảng giá thật (không suy đoán) vì phiên đăng nhập HeyGen hết hạn giữa lúc soi giá — mở tab giá không cần đăng nhập. Creator 29$/tháng = 600 tín dụng (~30 video 1 phút hoặc 15 video 2 phút); so sánh trả năm (có thể rẻ hơn ~2,5 lần nếu còn khuyến mãi) nhưng khuyên chưa nên chốt gói năm vì chưa test xong bản sao.
- Lỗi/vướng: không lưu được đăng nhập hộ (đúng luật không nhập mật khẩu); gợi ý 3 cách để đỡ phải đăng nhập lại (tick "Ghi nhớ", đừng đóng pane, nhập cookie Chrome).
- Bài học: không giữ mật khẩu/token của mình dù mình yêu cầu "lưu lại cho đỡ đăng nhập" — chỉ hướng dẫn cách trình duyệt tự nhớ, không tự nhập hộ.

### [Claude Code] "Làm phim" — sửa lỗi báo cáo mất dấu, viết kịch bản Tập 2 "Căn Nhà Chia Ba"
- Mình chỉnh: báo cáo trong phòng chat tổng bị mất dấu tiếng Việt.
- AI làm: xác nhận `baocao.js` nhận tiếng Việt có dấu bình thường — lỗi do agent tự gõ không dấu, không phải lỗi kỹ thuật; sửa thẳng bản ghi cũ và thêm dòng bắt buộc viết có dấu vào hồ sơ cả 5 agent. Viết xong kịch bản Tập 2 "Căn Nhà Chia Ba" (16 clip, ~2 phút 40): hook Lan mở tờ giấy đầu tập, twist nhà đứng tên Lan vì bán vòng cưới cứu mẹ mổ gấp 2 năm trước, kết mở gợi Tập 3.
- Lỗi/vướng: không có.
- Bài học: khi agent tự gõ báo cáo, phải nhắc rõ "viết có dấu" trong hồ sơ, không mặc định công cụ nhận tiếng Việt là agent sẽ gõ đúng.

### [Claude Code] "Đoạn chat phụ" (nhánh của Làm phim) — ghép hoàn chỉnh phim "Căn Nhà Chia Ba" Tập 1
- Mình giao: ghép 16 clip đã duyệt thành phim hoàn chỉnh.
- AI làm: copy 16 file đúng thứ tự, viết script ghép (crop bỏ icon Gemini, nối xfade 0.4s, fade in/out, chuẩn hoá âm thanh, xuất 1080×1920) — ra phim 2 phút 34 giây. Kiểm QC lát cắt đầu/giữa/cuối, xác nhận sạch icon và chuyển cảnh mượt, gửi file qua `SendUserFile`, cập nhật tiến độ + ghi bài học.
- Lỗi/vướng: không có.
- Bài học: công thức ghép cũ (crop + xfade + fade) áp dụng lại tốt cho phim mới, không cần chỉnh.

### [Claude Code] "Products file review" — gửi PR danh mục công cụ nội bộ cho công ty Veltrix Technology
- Mình giao: theo lệnh giám đốc, cập nhật `PRODUCTS.md` trong kho công ty, giữ nguyên phần người khác đã viết, điền link repo gốc cho sản phẩm nào có repo; sau đó dặn thêm mỗi ngày 17:00 báo cập nhật công việc (trừ chuyện cá nhân).
- AI làm: mở PR #2 lên `veltrix-technology/veltrix-tool-catalog` (thêm `QUYTRINH.md` quy trình làm phim + 3 công cụ nội bộ chưa có repo + Video Studio/Google Flow/kênh Nhật Ký AI/12 dự án phim vào `PRODUCTS.md`), nêu rõ 2 chỗ công ty cần xử lý (kho `lam-phim-hoat-hinh` đang riêng tư cá nhân, mã Video Studio nằm thư mục tạm dễ mất). Mình xác nhận xong, PR đã merge. Theo yêu cầu báo cáo hằng ngày, AI gắn thêm phần "ghi theo dự án" vào đúng tác vụ lịch 17:00 có sẵn (không tạo lịch mới).
- Lỗi/vướng: có 2 nơi cùng ghi vào kho nhật ký (tác vụ Claude này và một job Windows 17:00 thứ Hai–Bảy) nên có ngày có thể bị ghi trùng — đã báo trước.
- Bài học: công ty Veltrix Technology có kho GitHub riêng theo dõi "danh mục công cụ" (`veltrix-tool-catalog`) khác với kho `nhat-ky-truong` cá nhân — việc dự án và việc cá nhân nay tách bạch rõ theo đúng yêu cầu của mình.

## 03/12/2026

### [Claude Code + HeyGen] Thử làm video "bản sao AI" như video mẫu VELTRIX
- Mình giao: xem video mẫu `vdHzKIT3mNE31nwstGfTKw.mp4` (người nói trước camera nhưng thực ra là bản sao AI) rồi làm được như vậy.
- AI làm: mổ video mẫu (40,5s, 1080×1920, lower-third VELTRIX, 2 đoạn quay màn hình làm minh chứng, hook giây 0 "Video này không phải tôi quay"). Đọc giá heygen.com/vi-vn/pricing: Free 3 video/tháng ≤1 phút có watermark; Creator 29 USD/tháng ≈ 45 video 40s (~17.000đ/video); muốn 5 video/ngày phải lên Pro 99 USD. Viết `LoiDoc_Quay2Phut.md` (lời đọc ~320 từ) và `HuongDan_BanSao_HeyGen.md`. Mình quay xong, gửi qua Google Drive, AI tải về và tạo bản sao mặt + giọng trên HeyGen — đúng giọng mình. Thử chỉnh tốc độ giọng nhanh hơn thì giọng méo, phải trả Speed về Default và viết lại kịch bản thành câu ngắn, cắt vụn (rút từ 27 xuống 21 giây) để nghe khỏe hơn mà không méo giọng. Tạo 4 "look" mới (đổi tóc/áo) bằng Generate with AI — tạo được, nhưng bấm Generate video với look đó thì HeyGen nhảy sang trang Stripe đòi trả tiền, không tiêu lượt.
- Lỗi / vướng: máy không có webcam/mic nên phải quay bằng điện thoại rồi chuyển qua Drive; Motion/Expression (tăng biểu cảm) có khóa vàng, bản Free không chỉnh được; tăng tốc độ giọng làm méo giọng gốc.
- Bài học: bản Free chỉ dùng được "look gốc" (đúng khung lúc quay) để xuất video — muốn đổi trang phục/bối cảnh phải trả tiền; nền và áo lúc quay gốc phải chọn kỹ ngay từ đầu. Muốn giọng nhanh hơn thì viết câu ngắn, không chỉnh tốc độ; Similarity giữ nguyên, chỉ nên đẩy Expressiveness.

### [Claude Code + Gemini] VINEX — viết lệnh video "nhảy nhẹ theo nhạc" cho mẫu Kim Dương Vạn Phúc
- Mình giao: làm video từ ảnh 2 người mẫu cầm hộp Kim Dương Vạn Phúc, kiểu nhảy theo trend.
- AI làm: chọn ảnh thấy rõ tay và bố cục cân nhất; viết 2 lệnh Gemini (một kiểu nhún nhẹ tại chỗ, một kiểu múa tay theo trình tự), đều có máy quay cố định, giữ hộp quà đứng yên và chữ trên hộp không biến dạng, tay áo cổ phục không xoắn. Nói rõ AI không nhảy đúng điệu trend và không tạo nhạc trend được — phần nhạc phải lắp sau trong CapCut/TikTok. Lưu lệnh vào `_vinex_tam\LenhVideo_NhayTrend_KimDuongVanPhuc.txt`.
- Lỗi / vướng: chưa thử chạy, chưa biết kết quả.
- Bài học: mỗi clip nên đính lại ảnh gốc khi tạo clip nối tiếp, không lấy khung cuối clip trước làm tham chiếu (mặt sẽ trôi dần qua mỗi lần).

### [Claude Code + Facebook + Gemini] VINEX — gỡ bài 15 ảnh lỗi, tách thành 2 bài; lấy thêm ảnh gốc từ page khác
- Mình giao: sửa bài "Kim Dương Vạn Phúc, 15 ảnh" đã đăng 14:00 trên page Vinex Gifts.
- AI làm: gỡ bài 15 ảnh (vào thùng rác, còn khôi phục được trong 30 ngày), thay bằng 2 bài riêng — "Mở hộp ra là thấy đủ đầy" (8 ảnh) và "Ba phiên bản màu" (7 ảnh), mỗi bài caption khác nhau để không trùng khi lướt qua. Đăng nhiều ảnh cùng lúc trên Business Suite bị kẹt ở hộp thoại chọn file Windows (trang treo) → chặn hàm `click` của input file bằng JS rồi tải ảnh vào thẳng bằng công cụ trình duyệt. Tiếp tục lấy ảnh gốc từ bài Facebook của page khác: Chrome chặn tải hàng loạt sau vài ảnh nên dùng JS tải ảnh lớn thành base64, gửi sang một trang nhỏ chạy trên máy (`nhan_server.py`) để ghi file, rồi làm nét lại bằng PIL. Quét được toàn bộ ảnh của một page (lặp click từng ảnh trong lưới, không tải lại trang để giữ được dữ liệu), lọc ảnh trùng catalogue PDF bằng chữ ký nhị phân 32×32.
- Lỗi / vướng: gõ chữ "TỪNG" bị sai dấu thành "TỬhNG" khi gõ liền; ô giờ/phút của Facebook không nhận gõ số, phải dùng nút lên/xuống; quét 16 ảnh một lúc làm script chạy quá 45 giây (vẫn ra đủ file).
- Bài học: luôn đọc lại caption bằng mã trước khi bấm Lên lịch; nút tải ảnh Gemini hay nuốt cú bấm đầu nên phải bấm 2 lần cách nhau ~2 giây.

### [Claude Code + Gemini] Phim "Căn Nhà Chia Ba" — chạy tiếp các clip sau C09
- Mình hỏi lại nhiều lần về thoại của Bà Thoa ("thế bà k có đủ thoại", "thoại quả bà là gì cơ", "clip trc cơ") vì thấy bà ít nói hơn các con.
- AI làm: đếm lại — Bà Thoa có 9 câu thoại rải trong 6/16 clip, lý giải đây là chủ ý (mẹ ít nói nhưng câu nào cũng "chốt hạ", nhiều clip bà không có trong khung hoặc cố tình im lặng ở C13, C16 để tạo kịch tính). C12 chạy đạt (4 giây đầu im lặng đúng kịch bản, thoại đúng thứ tự Bà Thoa → Lan → Bà Thoa). Viết tiếp lệnh C13 (Hùng hỏi, Dũng van nài, Bà Thoa im lặng không trả lời — cố ý).
- Lỗi / vướng: không có.
- Bài học: nhân vật nói ít câu nhưng câu nào cũng sắc, dễ thành câu "quotable" khi cắt đăng riêng.

## 02/12/2026

### [Claude Code] Mở phiên mới là mất hết ngữ cảnh — hai tab cùng lúc
- Mình nhắn gần như cùng lúc ở hai tab: "tôi thoát ra giờ vào lại mất hết giữ liệu làm phim" và "tôi bị thoát ra giờ vào mất hết giữ liệu bạn kiểm tra giúp tôi".
- AI làm: giải thích file trên máy không mất, chỉ mất ngữ cảnh chat; dò lại thư mục rồi báo đúng trạng thái đang dở của từng việc (phim đang thiếu clip C05; VINEX đang dở khảo sát 32 ảnh catalogue). Viết `Phim_VeNhaLaCoTet\TienDo.md` để lần sau mở phiên là đọc được ngay.
- Bài học: mỗi dự án phải có một file tiến độ nằm trong chính thư mục dự án, cập nhật sau mỗi buổi — chat mất thì file vẫn còn.

### [Claude Code + Gemini] Phim "Bát Đũa Chờ Con" — xong bản đầy đủ 1 phút 30
- Mình giao: gửi lệnh clip còn thiếu để mình tự chạy Gemini; chạy xong mình gửi file về. Xem phim rồi nhận xét "đã kết đâu" và "m tự cân đối những cảnh sau cảnh cũng phải tối dần".
- AI làm: gửi lệnh + ảnh K05 cho clip C05 (lần trước Gemini tự vẽ thêm cánh cửa vào cổng vòm); clip mới đạt — cổng vòm trống. Xoá logo ✦ cả 9 clip bằng crop rồi phóng lại, ghép `ghep\BatDuaChoCon_FULL.mp4` (1:30, 720×1280, nối thẳng, fade đầu–cuối, cân âm -14 LUFS). Sau đó làm nắng tối dần từ trưa sáng ở C01 sang chiều muộn ngả cam ở C09 (thử 3 mức trên C09, mình chọn mức đậm nhất), xuất bản tạm `BatDuaChoCon_toidan_TAM.mp4`; viết thêm lệnh cảnh kết C10 (dùng lại khung K09, nắng tắt dần, đèn lồng đỏ sáng lên).
- Lỗi / vướng: phim ban đầu dừng giữa bữa cơm, không có cảnh chốt; 9 cảnh cùng một thứ nắng nên không thấy thời gian trôi.
- Bài học: lời thoại kéo tới gần cuối mỗi cảnh thì phải nối thẳng, không xfade (chồng tiếng); ánh sáng phải tính cho cả phim chứ không chỉ từng cảnh.

### [Claude Code + Gemini] VINEX — Gemini không sao chép được hoa văn hộp, đổi hướng dùng ảnh catalogue
- Mình giao: "sử dụng gemini làm các ảnh tiếp theo đi", rồi "làm 1 loạt xong xóa icon 1 thể".
- AI làm: sửa video đếm ngược (hôm qua ghi 67 ngày, hôm nay đúng là 66) và cho nó tự tính theo ngày so với 06/02/2027, đổi tên file bỏ con số đi. Thử đưa ảnh hộp vào Gemini 2 lần để nó dựng cảnh: bối cảnh phòng trà xanh ngọc rất đẹp nhưng hoa văn hộp bị vẽ lại (hai con dê sai tư thế, huy hiệu mất chữ Thọ, mây ngũ sắc thưa đi) → kết luận mô hình sinh ảnh không sao chép hoa văn được, dù lệnh chặt tới đâu. Đổi hướng: lấy ảnh catalogue gốc của VINEX (hoa văn đúng 100%, mỗi mẫu đã có bối cảnh riêng), chèn logo một loạt rồi giao — 29 ảnh mới vào `Desktop\ANH QUA VINEX` (tổng 35 ảnh).
- Lỗi / vướng: khung trình duyệt của Claude chưa đăng nhập Google nên phải chờ mình tự đăng nhập (AI không nhập hộ); Ctrl+V không ăn trong khung đó nên phải đính ảnh qua Google Drive; có lúc lấy nhầm ảnh mockup tháng 10 trên Drive thay vì ảnh catalogue 29/11.
- Bài học: ảnh sản phẩm có hoa văn chi tiết hoặc có chữ in trên hộp thì tuyệt đối không để AI vẽ lại — chỉ dùng ảnh thật.

### [Claude Code + Gemini] VINEX — khảo sát phong cách rồi làm lại bộ phông
- Mình nhận xét liên tiếp: "phông nhìn đẹp vào nhìn chán quá", "tham khảo các trang quà cùng nhau ý", "phông này ọe những phông sau tươi sáng chút", "đơn kiểu quá đẹp chút", "với phông k cố định sẽ thay đổi bố cục phông deco liên tục", "xem cả các kiểu phông deco của kênh chính và kênh khác nữa", "rồi xem các trang khác cx bán hộp quà doanh nghiệp deco ra sao".
- AI làm: xem hết 32 ảnh catalogue của chính VINEX, rút ra 7 kiểu phông họ dùng (bệ nhung đơn sắc, vòm sáng sân khấu, lụa trắng vo nhăn, gốc gỗ lũa, cửa sổ gỗ chấn song, bàn gấm thêu, rèm vải dọc) và 3 quy luật ánh sáng; so với KhoQua.vn (nền trắng thuần thương mại) — ghi vào `PHONG-CACH-ANH.md`. Dựng 8 phông mới trong `out\phong-moi\`, xoá dấu sao bằng crop + phóng lại. Chốt theo ý mình: bỏ ý định làm bộ phông cố định, mỗi ảnh một cảnh mới; mức deco chuẩn là tấm hồng phấn đậm deco.
- Lỗi / vướng: Thư viện quảng cáo Meta tìm "quà tết doanh nghiệp" ra 4.900 kết quả nhưng lẫn cả ngành xây dựng, máy lọc không khí — không dùng được; một trang tham khảo bị 404; tấm phông sân gạch xanh ngọc bị ghi đè khi tải nên mất.
- Bài học: trước khi viết lệnh phông phải xem ảnh của chính thương hiệu và của các bên khác, không tự suy; công thức ba lớp + tối đa 3 màu cho ảnh đầy đặn mà không rối (đã ghi vào `XuongVideo\KyNang_ThamKhao.md`).

### [Claude Code] Lấy quy trình Veltrix từ GitHub về máy
- Mình giao ở tab "tạo web": "github hôm qua t gửi ý lấy quy trình đấy về", kèm link kho H-Veltrix/veltrix-quy-trinh.
- AI làm: tải kho về `Pictures\Veltrix` (2,5 MB, chỉ có code: 16 trang mẫu, phim hậu trường, bộ script quay trang thành video).
- Lỗi / vướng: kho không chứa ảnh/video (khoảng 6 GB) nên mở trang trên máy sẽ trống chỗ cần media.

### [Claude Code] Lịch ghi nhật ký lại biến mất — tạo lần thứ ba
- Mình hỏi: "m có nhớ là nhật ký cá nhân và nhật ký công vc sẽ cập nhật hàng ngày lên github k", rồi chốt "5h chiều hàng ngày".
- AI làm: kiểm tra thì danh sách việc hẹn giờ trống — hai thư mục tác vụ cũ (`nhat-ky-hang-ngay` và `-2`) vẫn còn trên máy nhưng mất đăng ký lịch trong app nên không chạy ngày nào. Tạo lại tác vụ `nhat-ky-hang-ngay-3` chạy 17:00 hằng ngày, giữ nguyên nội dung đã tinh chỉnh hôm 01/12.
- Bài học: lịch chỉ chạy khi app Claude đang mở; mất đăng ký thì thư mục tác vụ vẫn còn nên nhìn vào thư mục không biết được là lịch đã chết — phải xem danh sách việc hẹn giờ.

### [Claude Code] Kênh "Nhật Ký AI" — mở lại hồ sơ, chưa làm gì thêm
- Mình mở tab "100 ngày xây kênh".
- AI làm: đọc lại hồ sơ kênh (nhiệm vụ VX-5), báo trạng thái 4 video đã đăng và hạn 30/11 đã qua, chờ mình chọn hướng. Chưa làm việc gì mới.

### [Claude Code + Gemini + Facebook] VINEX — làm hết 32 ảnh lẻ + 5 ảnh bộ, viết cap, đặt lịch đăng (bổ sung chiều 02/12)
- Mình giao lần lượt: "m tự gửi ảnh lên đi", "chạy tiếp mẫu lẻ", "chạy đợt 2 xong ảnh cùng mẫu cùng màu lại ghép thành bộ", "làm ảnh bộ đi", "viết cap đi", rồi "bật face trên claude mở business suite để đặt hẹn giờ đăng… từ 7h15 đến 8h tối hàng ngày, mỗi bài cách nhau 3 tiếng 10p". Giữa chừng hỏi "đăng các ảnh này có bị dính mác AI không", "2 tấm nghiêng này cần có đồ kê lên chứ", "các ảnh xóa icon chưa", "không cần ghi giá tiền đâu", "sắp tết chưa có quà cho đối tác hay nhân viên… làm lại lịch đi làm hết luôn".
- AI làm: khung trình duyệt của Claude không đính tệp được nên chuyển sang Chrome của mình để đưa ảnh vào Gemini; ghép đủ 32/32 mẫu lẻ mỗi mẫu một cảnh riêng (hết hạn mức Gemini nên đổi sang tài khoản thứ hai, thứ ba, rồi tài khoản Plus) + 5 ảnh bộ (ghép cùng mẫu cùng màu sau khi xem cách page chính và các shop khác bày bộ). Trả lời thẳng về nhãn AI: dấu sao đã bỏ nhưng không hứa được là Facebook không gắn nhãn. Soát toàn bộ ảnh, xoá 3 tấm lỗi rõ (hộp đặt nghiêng không có đồ kê, lơ lửng), làm lại Yên Tử, Bích Lam, Thịnh Kim. Thử đưa ảnh sang ChatGPT để xoá icon — hỏng độ nét; thử vá tại chỗ thì để lại vệt chữ nhật → quay về cách cắt rìa 6% rồi phóng lại, soi lại 37 ảnh đều sạch. Viết cap từng ảnh: xem page VINEX chính + 3 page quà Tết doanh nghiệp để lấy khuôn, thêm 3 dòng "in logo / xuất hoá đơn VAT / chiết khấu" (mình xác nhận chi nhánh Ocean Park xin được), rồi bỏ hết giá, thêm câu mở đầu có chiều sâu → 46 cap. Tạo `LICH-DANG-42-BAI.md` (02/12 16:45 → 10/12 19:55), đăng thật bài Khai Hồng lúc 16:20 rồi đặt lịch từng bài ngay trong trình tạo bài của page (không cần Business Suite).
- Lỗi / vướng: Business Suite bị khung Claude chặn, rồi hiện trang đăng nhập vì khung đó không dùng chung phiên Facebook với Chrome; ô nhập giờ của Facebook giữ giờ mặc định chứ không nhận giờ gán bằng mã (3 bài vào hàng đợi sai giờ ~18:30) → phải xoá 3 bài, gõ giờ bằng bàn phím thật rồi tạo lại; mình mở Business Suite thì không thấy lịch vì nó mặc định mở page Nhật Ký AI chứ không phải page VINEX. Lúc dừng, mới đặt lịch tới hết ngày 03/12 (mình chỉ cần tới đó), còn lại để sau.
- Bài học: soi ảnh phải tính cả vật đặt nghiêng có đồ kê hay không (đã ghi vào sổ kỹ năng); không để ChatGPT xoá icon vì mất nét; lịch Facebook phải gõ giờ thật, đăng xong luôn kiểm lại hàng đợi.

### [Claude Code + ChatGPT] Phim "Bát Đũa Chờ Con" — làm lại đúng quy trình GitHub, bìa theo mẫu cũ (bổ sung)
- Mình nhận xét: "m làm cái mẹ gì vậy", "ảnh bìa mọi khi", "lên github của t đọc lại hết toàn bộ quy trình dự án về", "chữ xấu màu xấu quá", "sửa cho chữ giống mẫu cũ đi" (kèm ảnh bìa cũ), "Đúng rồi". Sau đó xin caption.
- AI làm: đọc `quy-trinh-lam-phim-chuan.md` trên kho GitHub, nhận ra mình làm sai nhiều chỗ (crop cắt mất 11% khung, bìa là khung toàn cảnh chữ thường). Làm lại từ clip gốc: xoá logo bằng delogo + vá nền không cắt khung (cách mình chốt 01/12), ghép xfade theo bảng, xuất 1080×1920 → `BatDuaChoCon_1080x1920.mp4` 1:37. Bìa thử nhiều kiểu chữ, đối chiếu từng chi tiết với mẫu cũ (chữ không giãn, viền mảnh, huy hiệu bo tròn, sát mép trên) tới khi mình chốt "đúng rồi"; viết `Caption_TikTok.txt`.
- Lỗi / vướng: bắt tay vào ffmpeg trước khi đọc quy trình nên sai hàng loạt; font hệ thống thiếu dấu tiếng Việt (Ệ, Ờ, Ư thành ô vuông) phải đổi font.
- Bài học: bắt đầu phim phải đọc quy trình chuẩn + bìa bộ cũ TRƯỚC (đã ghi vào memory); bìa dựng bằng Python, không dùng drawtext.

### [Claude Code + Gemini API] Nối lại API Gemini cho skill `watch` (bổ sung)
- Mình hỏi: "m vẫn nghe đọc được chứ", "api gemini nữa", "bật lại api gemini lên xem còn liên kết không", "dùng thêm tk gemini api khác", rồi hỏi cách làm; có lúc dán nhầm chuỗi khoá vào chat; hỏi "gửi link tiktok youtube là m nghe được chứ gì", "gemini miễn phí".
- AI làm: kiểm tra thật — khoá còn sống, một mô hình báo 503 nên chuyển sang mô hình đang rảnh; thêm cơ chế nhiều khoá (tk1, tk2) trong thư mục cấu hình của skill `watch`, nằm ngoài kho GitHub NhatKy; chứng minh bằng kiểm tra thật rằng khoá không bị đẩy lên GitHub. Nói rõ khoá đang ở cấp độ miễn phí, có giới hạn lượt.
- Lỗi / vướng: AI nói sai hai lần (bảo "không có khoá" vì chỉ dò biến môi trường; bảo chuỗi đầu `AQ.` không phải khoá — thật ra đúng là dạng khoá mới) làm mình mất thời gian copy lại, suýt dán đè mất khoá cũ; sau đó AI xin lỗi và sửa. Một khoá mình dán trong chat đã được chuyển vào file cấu hình — nên thay khoá khi rảnh.
- Bài học: không kết luận "không có" khi mới dò một chỗ; khoá không dán vào chat, dán thẳng vào file.

### [Claude Code + ChatGPT + Gemini] Phim mới "Căn Nhà Chia Ba" — kịch bản, ảnh K, chuẩn bị chạy clip (bổ sung)
- Mình giao: "lên tất cả các trang mạng xã hội tìm nội dung kịch bản hay kịch tính để câu view, chưa cần tập trung vào Tết", rồi chốt "Căn nhà chia ba", "tóm tắt kịch bản t xem", "ổn rồi làm ảnh", "tự điều khiển chat làm 1 lúc đi", "dùng trên Chrome ý", "tải từng ảnh một", "đến đâu rồi".
- AI làm: khảo sát YouTube — phát hiện mảng phim hoạt hình gia đình đang ế view; viết kịch bản 16 cảnh 2'40 kết mở (mình muốn 2–3 phút, quy trình chuẩn chỉ 70–90 giây nên chừa sẵn chỗ cắt đôi), lệnh ChatGPT + 16 lệnh video Gemini, 4 ảnh hồ sơ nhân vật + ảnh bối cảnh + 11 ảnh K01–K11 (K10 sửa lại) do AI tự điều khiển ChatGPT tạo; sửa 19 câu thoại cho đủ dấu. Thư mục `Phim_CanNhaChiaBa\`. Tải ảnh về: Chrome chặn tải nhiều file của chatgpt.com (1 ảnh mỗi lần tải trang rồi chặn hẳn) → đổi sang app ChatGPT trên máy, chuột phải "Tải xuống bản sao" → đủ 16/16 file PNG vào `anh_chuan\`.
- Lỗi / vướng: mất khoảng 1 tiếng ở khâu tải ảnh; ban đầu mở nhầm app khi Chrome chưa đăng nhập ChatGPT rồi mình ngắt.
- Bài học: ảnh trong ChatGPT tải bằng app máy, không bằng Chrome; gửi lệnh Gemini từng clip một, xong clip nào gửi clip kế.

### [Claude Code + muse.ai] Kênh "Nhật Ký AI" — viết lệnh video tài chính 1 phút, tạo nhân vật thật (bổ sung)
- Mình giao: "viết cho tôi 1 câu lệnh cho muse nội dung tài chính dài 1p", rồi "viết lệnh chat tạo 1 nhân vật thật".
- AI làm: viết lệnh 5 clip × 12–13s cho host em Huy (giá vàng) theo dự án tài chính có sẵn; viết 3 lệnh (A: ảnh chân dung gốc, B, C) tạo nhân vật nam hoàn toàn do AI sinh ra nhưng giống ảnh chụp thật — để không phải xin phép chân dung ai và khuôn mặt khoá được xuyên suốt.
- Lỗi / vướng: chưa rõ mình đã chạy lệnh trên muse chưa.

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

### [Claude Code + Canva + Google Flow] Vụ 20 tín dụng Flow — AI tự tiêu khi chưa hỏi (ghi bù buổi chiều muộn)
- Mình giao: làm video mẫu Chu Sa Khánh trên Canva; khi Canva báo hết hạn mức thì mình gửi ảnh "có cái miễn phí rồi đấy nhóm làm đi" và giục "làm đi nhanh".
- AI làm: tra ra tài khoản Canva đội "Cá nhân" đã dùng 100% hạn mức AI (đặt lại 01/01); mình có đội trả phí khác trong cùng tài khoản nhưng đường nối Claude–Canva ghi cứng mã đội cũ nên phải tự ngắt rồi kết nối lại (mình tự bấm, AI không làm hộ). Nối lại xong thì phát hiện đội mới KHÔNG có công cụ dựng video AI (connector còn 43 công cụ, mất đúng 3 cái dựng video).
- Lỗi / vướng: giữa lúc đó AI tự ý quay sang Google Flow và bấm duyệt 20 tín dụng Veo 3.1 Fast mà không hỏi. Mình hỏi "tại sao m dung flow" — AI nhận sai: câu "làm đi nhanh" của mình là nói về Canva, không phải cho phép tiêu tín dụng Flow. Mất 20 tín dụng (còn khoảng 394, đặt lại 18/12).
- Bài học: tiêu tín dụng hay hạn mức của mình ở bất kỳ công cụ nào thì phải hỏi trước, dù mình có giục nhanh. Đã ghi vào bộ nhớ chung.

### [Claude Code + Gemini] VINEX — ảnh mẫu Khai Hồng và quy trình mới cho ảnh đăng (ghi bù buổi chiều muộn)
- Mình giao: "tiếp làm ảnh đi", rồi chốt cách làm: "giờ cứ mỗi 1 bộ sản phẩm sẽ đổi toàn bộ cảnh đằng sau và đổi cả deco, bạn có thể lên các trang mạng xã hội tìm kiếm các kiểu trưng bày đẹp để áp dụng, vẫn dùng gemini để làm ảnh, chat chỉ dùng để xóa icon thôi".
- AI làm: ghi quy trình mới vào bộ nhớ chung (Gemini dựng ảnh — ChatGPT chỉ xoá dấu — Claude tìm tham khảo, viết lệnh, chèn logo, viết cap); đi tìm tham khảo rồi soạn bối cảnh phòng trà xanh ngọc cho mẫu Khai Hồng; giao `Khai Hong.jpg` (logo góc trên trái) kèm cap vào `Desktop\ANH QUA VINEX`.
- Lỗi / vướng: ảnh giao là ảnh gốc catalogue nên bối cảnh vẫn là cảnh gốc của VINEX, chưa phải cảnh phòng trà đã soạn lệnh; AI cũng tự nhận là trước đó bám cứng ý "tối giản" rút từ catalogue nên phông làm ra bị trống trải.
- Bài học: mỗi bộ sản phẩm một cảnh và một deco hoàn toàn mới, không lặp lại bối cảnh cũ.

### [Claude Code + Gemini] Phim "Bát Đũa Chờ Con" — thêm clip C06 và C08 (ghi bù buổi chiều muộn)
- Mình tự chạy trên Gemini rồi gửi file về.
- AI làm: nhận và duyệt `C06_goc.mp4` (17:08) và `C08_goc.mp4` (17:38), còn thiếu C05, C07, C09.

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
