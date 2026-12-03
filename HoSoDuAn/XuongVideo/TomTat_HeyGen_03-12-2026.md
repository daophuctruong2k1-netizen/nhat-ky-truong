# Tóm tắt: làm video bằng bản sao AI (HeyGen + Claude) — 03/12/2026

## Việc đang làm
Anh Trương muốn làm được loại video như video mẫu `vdHzKIT3mNE31nwstGfTKw.mp4`:
người thật nói trước camera, nhưng thực ra là bản sao AI, không phải quay thật.

## Video mẫu — đã mổ xong
- 40,5 giây, 1080×1920, 30 fps, gắn nhãn VELTRIX.
- Người nói chiếm 62% trên khung, dải đen 38% dưới để đặt chữ (không che mặt).
- Lower-third: dòng nhãn nhỏ in hoa `— VELTRIX · <CHỦ ĐỀ>` + 1–2 dòng to, từ khóa bôi xanh.
- Chèn 2 đoạn quay màn hình làm minh chứng: kịch bản trong Claude, bảng Avatar & Giọng Nói của HeyGen.
- Lời thoại 10 câu, ~115 từ. Hook giây 0: "Video này không phải tôi quay." Chốt: bình luận "BẢN SAO".

## Cách làm — chia việc
| Bước | Ai | Phí |
|---|---|---|
| Quay 2 phút selfie (MỘT LẦN duy nhất) | anh Trương | 0 |
| Đọc câu đồng ý HeyGen đưa ra | anh Trương | 0 |
| Tạo bản sao mặt + giọng | HeyGen | xem dưới |
| Viết kịch bản, bấm nút trên HeyGen, tải video về | Claude (điều khiển trình duyệt) | 0 |
| Cắt khung, đốt phụ đề Veltrix, ghép b-roll | Claude, ffmpeg trên máy | 0 |

## Chi phí HeyGen (đọc thẳng heygen.com/vi-vn/pricing ngày 03/12/2026)
- **Free 0đ**: 3 video/tháng, mỗi video ≤ 1 phút, CÓ watermark, 1 bản sao mặt + 1 bản sao giọng.
- **Creator 29 USD/th**: 600 tín dụng, 1080p, gỡ watermark, video ≤ 30 phút.
- **Pro**: 49 USD = 1.000 tín dụng; 99 USD = 2.000 tín dụng.
- Tiêu hao: Avatar 6 Turbo 1080p = **20 tín dụng/phút**. Video 40 giây ≈ 13 tín dụng ≈ **17.000đ**.
- Creator ≈ 45 video 40 giây/tháng. Muốn 5 video/ngày phải lên Pro 99 USD.
- **Quyết định: test bản Free trước, đạt mới trả tiền.**

## Những điều đã chốt
- **Đổi trang phục/bối cảnh về sau**: HeyGen có "Tạo diện mạo" (Generate Looks), tối đa 500 look/avatar.
  Nhưng **bản Free KHÔNG có** tính năng này — chỉ từ Creator. Lúc quay gốc: không mũ, không kính.
- **Đừng dùng ảnh ChatGPT vẽ lại mặt** — mặt lệch, ghép với bản quay thật thành hai người.
- **Tiếng Việt**: web `app.heygen.com` trên máy tính CÓ tiếng Việt. App điện thoại KHÔNG (chỉ EN/PT/ES).
- **Máy tính anh Trương không có webcam và mic** → quay bằng điện thoại, chép file sang máy.
  Chép qua **Google Drive** (không có cáp USB). Tuyệt đối không gửi qua Zalo/Messenger dạng video (bị nén).
- Câu đồng ý cũng quay bằng điện thoại được, rồi tải lên.
- Đoạn quay tối thiểu 15–30 giây theo tài liệu HeyGen, nhưng nên quay đủ 2 phút cho giọng giống hơn.

## Trạng thái lúc dừng
- Đã mở `app.heygen.com` trong khung trình duyệt; anh Trương đang tự đăng nhập bằng Google.
- **Chưa quay video.** Đây là việc kế tiếp.

## Việc kế tiếp
1. Anh Trương quay 2 phút theo lời đọc đã soạn + quay câu đồng ý (lấy chữ từ HeyGen).
2. Tải lên Google Drive → Claude lấy về máy.
3. Claude tải lên HeyGen, tạo bản sao.
4. Claude viết kịch bản 40 giây (CHƯA chốt dùng cho ngành nào: VINEX bán hàng / dịch vụ web Veltrix / kênh Nhật Ký AI).
5. Tạo video, tải về, cắt khung, đốt phụ đề, ghép thành phẩm.

## File đã tạo trong phiên này
- `XuongVideo\HuongDan_BanSao_HeyGen.md` — hướng dẫn đầy đủ: dùng ở đâu, các bước bấm, cách quay, kế hoạch 3 lượt free.
- `XuongVideo\LoiDoc_Quay2Phut.md` — lời đọc ~320 từ cho đoạn quay 2 phút.
- `XuongVideo\KyNang_ThamKhao.md` — đã thêm mục mổ video mẫu + số liệu chi phí.
