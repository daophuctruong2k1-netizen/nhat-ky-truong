# Quy trình làm phim AI tối ưu – bản 11/11/2026

Dành cho anh Trương. Giữ nguyên bộ công cụ đang trả (Claude, ChatGPT, Gemini 3 tài khoản, CapCut) và bot @XuongVideoAI_bot. **Không thêm chi phí.**
Nguồn: khoảng 50 video YouTube và bài viết về làm phim AI bằng Claude/agent/skill (danh sách ở cuối). Nội dung lấy từ tên, mô tả, mục lục video và bài viết, chưa xem hết từng video.

Ký hiệu: ✅ đã làm được trong quy trình hiện tại · 🆕 bước mới, cần thử 1 lần trước khi dùng chính thức

---

## Tổng quan 9 bước

| # | Bước | Ai làm | Mới? |
|---|---|---|---|
| 0 | Nghiên cứu video mẫu → "công thức kênh" | Anh tải video, Claude phân tích | 🆕 |
| 1 | Kịch bản bảng + câu mở đầu + bảng màu (moodboard) | Claude viết, anh duyệt | 🆕 một phần |
| 2 | Hồ sơ nhân vật + bối cảnh trống, cất trong **ChatGPT Project** | ChatGPT, anh duyệt | 🆕 một phần |
| 3 | **Storyboard 6 ô cho cả phần** trong 1 ảnh | ChatGPT, anh duyệt cả phần 1 lần | 🆕 |
| 4 | Ảnh K từng clip theo ô storyboard | ChatGPT | 🆕 một phần |
| 5 | Duyệt ảnh K theo loạt | Claude + anh bấm Duyệt trên bot | ✅ |
| 6 | Video Gemini, 3 tài khoản chạy song song | Anh | ✅ |
| 7 | Duyệt video, ghép | Bot + Claude | ✅ |
| 8 | Đăng, đo số liệu sau 48 giờ, ghi bài học | Anh + Claude | 🆕 |

---

## Bước 0 – Nghiên cứu trước khi viết (🆕)

Học từ video "How to Make Viral Animated Shorts Using Claude": cho Claude xem 20 video của một kênh thành công, đo từng khung hình, rút ra "style bible" và công thức kịch bản (câu mở đầu chỉ 1 câu).

Cách làm 0đ:
1. Anh chọn 10–20 video ngắn **cùng thể loại** đang được xem nhiều (phim AI Việt, hoạt hình gia đình, cổ tích).
2. Lưu về thư mục `C:\Users\Admin\Pictures\NghienCuu\<chu_de>\` (nút Lưu video của TikTok, hoặc ghi màn hình).
3. Nhắn Claude: **"phân tích thư mục NghienCuu\<chu_de>"**.
4. Claude dùng ffmpeg đo: độ dài từng cảnh, số cảnh/phút, 3 giây đầu có gì, góc máy, màu, chữ trên màn hình, nhịp thoại; rồi viết `CongThuc_<chu_de>.md`.

Chỉ để học cách kể, **không chép** nhân vật, hình ảnh hay câu chuyện của người khác.

## Bước 1 – Kịch bản

- Như cũ: mỗi dòng 1 clip ~10 giây, 6 clip/phần, đủ các cột của bot.
- 🆕 **Câu mở đầu 1 câu** (clip 1, giây 0–3): một câu hỏi hoặc tình huống gây tò mò. Ví dụ "Mẹ ơi, năm nay mẹ có về không?".
- 🆕 **Moodboard trong bible.json**: thêm 1 dòng `"bangMau"` mô tả màu chủ đạo, ánh sáng, không khí (vd "ấm vàng, chiều đông, hơi sương"). ChatGPT dùng cho mọi ảnh để cả phim cùng tông.

## Bước 2 – Hồ sơ và bối cảnh trong ChatGPT Project (🆕 cách cất)

- Như cũ: hồ sơ toàn thân thẳng/nghiêng/sau + 3 biểu cảm; bối cảnh trống không người.
- 🆕 Tạo **1 Project trong ChatGPT cho mỗi phim**, tải hồ sơ + bối cảnh đã duyệt vào phần tệp của Project, dán nguyên tắc phim vào phần hướng dẫn. Mọi chat tạo ảnh của phim mở trong Project đó → không phải đính kèm lại từng lần, ít quên ảnh tham chiếu.
- Vẫn giữ nguyên tắc: không đính kèm ảnh có bố cục khác vào chat đang tạo khung.

## Bước 3 – Storyboard 6 ô cho cả phần (🆕, quan trọng nhất)

Học từ các video storyboard-first (Jack vs. AI, Creative Pad Media, Shot Builder): vẽ cả chuỗi cảnh trong **một ảnh** để các khung đồng nhất với nhau, duyệt cả phần trong 1 lần thay vì phát hiện lệch ở clip thứ 5.

Dán vào ChatGPT (trong Project của phim):
```
Tạo 1 ảnh STORYBOARD gồm 6 ô (2 cột x 3 hàng), mỗi ô là khung dọc 9:16, đánh số nhỏ 1-6 ở góc trên trái.
Mỗi ô là khung hình ĐẦU TIÊN của một clip theo 6 dòng kịch bản dưới đây.
Dùng đúng nhân vật theo ảnh hồ sơ và đúng bối cảnh theo ảnh bối cảnh trong dự án.
Góc rộng, thấy nhân vật từ đầu đến chân; cùng phong cách 3D, cùng ánh sáng, cùng tông màu.
Bối cảnh giữ nguyên giữa các ô cùng địa điểm. Không có chữ nào khác ngoài số ô.

1. ...
2. ...
(dán cột mo_ta_canh của 6 clip)
```
Anh duyệt: bố cục từng ô, vị trí nhân vật, đồ vật đúng diễn biến. Sửa ô nào thì "Giữ nguyên 100% các ô khác, CHỈ sửa ô số N: …".

## Bước 4 – Ảnh K từ storyboard

```
Dùng Ô SỐ N của storyboard làm bố cục. Tạo 1 ảnh 9:16 chất lượng cao:
giữ đúng vị trí, tư thế, góc máy như ô N; nhân vật đúng ảnh hồ sơ; bối cảnh đúng ảnh bối cảnh. Xoá số ô.
```
- Clip nối tiếp liền mạch: vẫn ưu tiên lấy khung cuối video trước làm ảnh K (✅ đã có).
- Cần đặt nhân vật thật chính xác: phác người que bằng Paint trên ảnh bối cảnh (xem KyNang_ThamKhao.md).

## Bước 5–7 – Duyệt, video, ghép (✅ giữ nguyên)

- Bot: `/prompt`, `/clip`, gửi `K..`/`clip..`, nút Duyệt/Làm lại, `/ghep`, `/tiendo`.
- Prompt video đã có STYLE LOCK + "chỉ người nói mấp máy môi".
- Gửi 3 clip cho 3 tài khoản Gemini cùng lúc.
- Claude duyệt theo loạt: nhắn "kiểm tra hết ảnh đang chờ duyệt".

## Bước 8 – Đăng và học từ số liệu (🆕)

- Đăng 19h–21h, bật nhãn nội dung AI, file 1080×1920.
- Sau 48 giờ: anh chụp màn hình TikTok Studio (lượt xem, tỉ lệ xem hết, điểm người xem bỏ đi) gửi Claude.
- Claude ghi bài học vào `KyNang_ThamKhao.md`: cảnh nào giữ người xem, cảnh nào làm họ thoát → áp dụng cho phim sau.

---

## Không áp dụng (tốn phí hoặc rủi ro)

| Cách | Lý do |
|---|---|
| Higgsfield, Seedance qua FAL/Kie, Sora 2 API, Nano Banana Pro qua API, Topview | Trả phí theo lượt, ngoài các gói đang trả |
| Cho Claude điều khiển trình duyệt bấm tạo trên Google Flow/Gemini | Dễ hỏng, có rủi ro tài khoản |
| Dựng 3D bằng three.js/Blender thay cho video AI | Hay nhưng rất tốn công học; máy GTX 1660 SUPER render chậm |
| Gemini Gems tự viết prompt | Bot đã làm việc này; có thể dùng Gem để góp ý kịch bản nếu anh muốn |

---

## Đoạn đề xuất dán vào skill "lam-phim-hoat-hinh-ai" (CHỈ dán sau khi đã thử Bước 3 thấy tốt)

```
## 3b. Storyboard trước keyframe (thêm sau bước 3)
- Mỗi phần: tạo 1 ảnh storyboard 6 ô (2x3, mỗi ô 9:16, đánh số 1-6) theo cột mo_ta_canh, trong ChatGPT Project của phim (đã chứa hồ sơ + bối cảnh). Anh Trương duyệt cả phần trước.
- Ảnh K: "Dùng Ô SỐ N của storyboard làm bố cục… xoá số ô". Clip nối tiếp vẫn ưu tiên khung cuối video trước.
- Kịch bản: clip 1 mở bằng một câu gây tò mò trong 3 giây đầu. bible có "bangMau" (màu, ánh sáng, không khí).
- Sau khi đăng 48 giờ: đọc TikTok Studio, ghi bài học vào KyNang_ThamKhao.md.
```

---

## Nguồn đã tham khảo

YouTube:
- Mr omi – How to Make Viral Animated Shorts Using Claude (922K lượt xem): https://www.youtube.com/watch?v=OtbLL6OBNE4
- Mr omi – Ultra-Realistic 3D Animated Shorts Using Claude: https://www.youtube.com/watch?v=_fIoJ_ywGfY
- FRMWRKD – ONE SKILL that turns anything into an AI film studio: https://www.youtube.com/watch?v=mUI8tyE8ivQ
- AI Madame – Gemini Workflow to Automate Cinematic Storyboards: https://www.youtube.com/watch?v=tDBJ0xjZ1QY
- Jack Vs. AI – Turn a Storyboard into a Full AI Video: https://www.youtube.com/watch?v=Is4wgEpPMJQ
- Thịnh Học AI – Quy trình làm phim AI Drama: https://www.youtube.com/watch?v=oSz_1SQBfQ4
- Hồn Thiêng Sử Việt – Quy trình phim lịch sử bằng AI: https://www.youtube.com/watch?v=72BWClLn6rU
- Hoang Labz – Nhân vật đồng nhất Veo 3 & Gemini: https://www.youtube.com/watch?v=98oStq979Q8
- Weekend Build – Claude AI tạo phim hoạt hình: https://www.youtube.com/watch?v=m1VnBjkKIqo
- Mira AI – AI Filmmaking Team With Claude: https://www.youtube.com/watch?v=LW3lzgyTezk

Bài viết:
- https://mindstudio.ai/blog/ai-one-person-short-film-production-workflow
- https://mindstudio.ai/blog/ai-film-production-workflow-claude-code-mcp
- https://creativeclaw.co/blog/storyboard-to-video-claude
- https://dev.to/manoranjan_xuseen/why-ai-generated-videos-look-disjointed-and-the-claude-code-skill-i-built-to-fix-it-32g
- https://learnwithhasan.com/guide/consistent-ai-characters-visual-stories/
- https://discuss.google.dev/t/how-to-use-gemini-image-for-veo-character-consistency-doogler-edition/259879
- https://artlist.io/blog/consistent-character-ai/
- https://aividpipeline.com/blog/best-agent-skills-video-production-2026
