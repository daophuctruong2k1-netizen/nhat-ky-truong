# Kế hoạch: dự án phim tự động bằng AI agent, tối ưu chi phí (11/11/2026)

Agent = Claude Code (app này) + bot @XuongVideoAI_bot + n8n. Claude và n8n đã nằm trong gói đang trả, **không tốn thêm**.
Chỉ phần "bấm tạo ảnh/video" là tốn tiền nếu muốn tự động 100%, vì phải gọi API trả theo lượt.

Tỉ giá tạm tính: 1 USD ≈ 26.000đ. Giá API lấy từ các trang so sánh tháng 9–11/2026, **phải xem lại trang giá chính thức trước khi nạp tiền**.

---

## Giá tham khảo (1 clip 10 giây, 720p)

| Dịch vụ | Giá/giây | 1 clip 10 giây | Có tiếng/thoại? |
|---|---|---|---|
| Grok Imagine Video 1.5 Lite | ~0,03 USD | ~7.800đ | cần kiểm tra |
| **Veo 3.1 Lite (Google Gemini API)** | ~0,05 USD | **~13.000đ** | có |
| Kling 2.6 Pro | ~0,07 USD | ~18.000đ | không, phải lồng tiếng riêng |
| Wan 3.0 | ~0,08–0,10 USD | ~21–26.000đ | cần kiểm tra |
| Veo 3.1 (bản thường) | ~0,40 USD | ~104.000đ | có |
| Ảnh Nano Banana 2.1 (Gemini API, 1K) | – | **~900đ / ảnh** | – |

→ Ảnh rẻ hơn video khoảng 15 lần. **Nguyên tắc tiết kiệm số 1: duyệt ảnh thật kỹ trước khi tạo video.**

## Chi phí 1 tập 5 phút (30 clip, mỗi clip trung bình chạy 2 lần)

| Cách làm | Chi phí thêm / tập |
|---|---|
| A. Bán tự động (như Tập 1): agent làm hết, anh bấm tạo trên Gemini app | **0đ** |
| B. Lai: dùng hết lượt 3 tài khoản Gemini trước, API chỉ chạy clip còn thiếu (~30%) | **~250.000đ** |
| C. Tự động 100% bằng Veo 3.1 Lite + Nano Banana | **~850.000đ** |

---

## Lộ trình

### Giai đoạn 1 – Agent bán tự động (bắt đầu ngay, 0đ)
Làm phim mới **XaQue** theo `QuyTrinh_ToiUu.md`. Anh nhắn: "Làm phim XaQue: …". Claude tự làm:
1. Kịch bản bảng + câu mở đầu + bảng màu → anh duyệt.
2. `/phimmoi`, điền `bible.json`, `kichban.xlsx`.
3. Prompt hồ sơ nhân vật, bối cảnh, storyboard 6 ô, ảnh K (giao bằng file).
4. Duyệt ảnh, viết câu sửa; prompt video chia sẵn cho 3 tài khoản.
5. Kiểm tra video, ghép 1080×1920, caption.

Anh chỉ: dán prompt → tải file về → gửi bot → bấm Duyệt. Mục tiêu: đo xem mỗi tập anh mất bao nhiêu giờ bấm tay.

### Giai đoạn 2 – Thử API (chỉ khi anh đồng ý, nạp thử ~5 USD ≈ 130.000đ)
- Chọn **Google Gemini API** (1 tài khoản, ảnh + video cùng chỗ, cùng họ với Gemini anh đã quen).
- **Anh tự** tạo tài khoản, nạp tiền, đặt **giới hạn chi tiêu tháng**, tự dán API key vào Credentials của n8n (Claude không nhập hộ).
- Claude viết lệnh thử: 3 ảnh + 3 clip của phim XaQue → so với bản làm bằng Gemini app (mặt, thoại tiếng Việt, máy có trôi không).
- Ghi kết quả vào `KyNang_ThamKhao.md`. Không đạt thì dừng, chỉ mất 5 USD.

### Giai đoạn 3 – Bot tự động (WF8, chỉ khi giai đoạn 2 đạt)
Lệnh mới `/chaytudong <phần>`:
1. Claude/bot tạo prompt → **API tạo ảnh K** → gửi Telegram → **anh bấm Duyệt** (bắt buộc, chặn tiền video vô ích).
2. Ảnh đạt → **API tạo video** → bot tự kiểm tra (contact sheet, cắt cảnh, máy trôi) → gửi anh duyệt.
3. Đủ 6 clip → tự ghép → gửi bản đăng.
- Chế độ **lai** (cách B): trước khi gọi API, bot hỏi "Còn lượt Gemini app không?". Còn thì gửi prompt cho anh như cũ; hết thì mới gọi API.
- Bot đếm tiền đã tiêu trong tháng, chạm giới hạn thì tự dừng và báo.

### Giai đoạn 4 – Mở rộng
- Dùng cách C cho **dự án khách** (tính phí khách ≥ 3 lần chi phí API).
- Cho kênh riêng: chỉ chuyển sang B/C khi kênh có thu nhập đủ trả.

---

## 7 nguyên tắc tối ưu chi phí
1. Duyệt ảnh trước, video sau (ảnh ~900đ, video ~13.000đ).
2. Storyboard 6 ô trong 1 ảnh → sai bố cục phát hiện sớm, rẻ.
3. Tạo 720p rồi phóng lên 1080×1920 khi ghép (bot đã làm), không trả tiền bản 1080p.
4. Dùng hết lượt 3 tài khoản Gemini app trước, API là dự phòng.
5. Prompt chuẩn (STYLE LOCK, STATIC CAMERA, 1 người nói) → ít phải chạy lại.
6. Luôn đặt giới hạn chi tiêu trên trang của dịch vụ API.
7. Mỗi lần đổi dịch vụ: thử 3 clip trước, không nạp nhiều.

## Ai làm gì
| Việc | Claude | Anh |
|---|---|---|
| Tạo tài khoản, nạp tiền, dán API key | ❌ không làm hộ | ✅ |
| Viết code WF8, prompt, kiểm tra, ghép | ✅ | – |
| Duyệt ảnh/video cuối cùng | gợi ý | ✅ quyết định |

Nguồn giá: fal.ai (best image-to-video APIs 2026), teamday.ai (fal.ai pricing Nov 2026; AI video models Sept 2026), atlascloud.ai (cheapest video API 2026), modelslab.com (Kling 3.0 vs Veo 3.1), activepieces.com và benchlm.ai (Nano Banana pricing).
