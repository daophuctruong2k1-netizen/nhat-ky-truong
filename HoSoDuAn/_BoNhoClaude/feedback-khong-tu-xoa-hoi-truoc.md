---
name: feedback-khong-tu-xoa-hoi-truoc
description: Dọn ổ đĩa — không xoá thứ Claude cần để nghe video; cần xoá gì thì liệt kê cho anh Trương quyết
metadata:
  type: feedback
---

Khi dọn ổ đĩa: **không được xoá bất cứ thứ gì Claude cần để nghe/hiểu video** (mô hình whisper, `whisperx-venv`, kho huggingface). Mọi thứ khác muốn xoá thì **liệt kê ra cho anh Trương quyết**, đừng tự xoá.

**Why:** anh Trương dặn 09/12/2026 "những thứ để cho Claude không nghe được thì không xoá, cần xoá cái gì thì bảo tôi". Skill `nghe-video` và `watch` là công cụ chính để phân tích video tham khảo — mất là phải tải lại hàng GB. Trước đó Claude đã suýt xoá `whisperx-venv` 3,6 GB vì đọc tên thư mục `.cache\watch` rồi đoán là video tải về.

**How to apply:** đo xong thì trình bảng "cái gì — bao nhiêu MB — vì sao dư — xoá rồi mất gì", rồi dừng chờ anh trả lời. Ngoại lệ tự xoá được: rác tạm thuần (`Temp\chrq_*`, cache trình duyệt, bản `.previous-*` của runtime, scratchpad phiên cũ). Xem thêm [[feedback-kiem-tra-truoc-khi-xoa]].

**Cập nhật 14/12/2026 — những thứ anh Trương đã chốt là KHÔNG xoá:**
- **Nhật ký phiên chat** `.claude\projects\*.jsonl` (4.084 MB) — anh nói "nhật ký tạm thời không xoá". Đừng đề xuất lại.
- **VoiceStudio** (app + runtime ~6.700 MB) và **`AppData\Local\Claude-Data`** (2.041 MB) — anh chốt giữ 09/12. Riêng Claude-Data: README trong đó ghi rõ ĐỪNG XOÁ (chứa cài đặt, đăng nhập, tác vụ Cowork); muốn giảm thì anh tự vào Claude → Settings → This computer → System → Storage.
- **Antigravity** — Claude đã lỡ xoá 917 MB file chương trình ngày 09/12 rồi anh mới nhắn "không xoá". Cài đặt + lịch sử còn ở `AppData\Roaming\Antigravity`, bản cài còn ở `antigravity-updater\pending\Antigravity-x64.exe`.
- **`D:\Riot Games`** 54.805 MB — anh đang chơi, không đụng.
- **`XuongPhim\TiemVangCoBay`** — phim đang làm, suýt bị xoá nhầm vì tên nhìn như kho thử.

**Bài học cách làm:** 09/12 Claude vừa trình bảng vừa xoá luôn 4 mục trong cùng một lượt → mất Antigravity. Từ nay trình bảng xong thì DỪNG, chờ anh trả lời.
- **Thùng rác ổ C** (5.596 MB ngày 14/12) — anh nói "không xoá cái này". Đừng đề xuất dọn Thùng rác nữa.
- **Ngủ đông / `hiberfil.sys`** (6.524 MB) — anh chưa duyệt `powercfg /h off`. Lưu ý khi tư vấn: tắt ngủ đông thì MẤT LUÔN Khởi động nhanh (Fast Startup), máy khởi động chậm hơn 5–15 giây.

**14/12/2026 — cách phân loại Downloads (anh Trương chốt):** giữ video hoàn chỉnh đã đăng YouTube đang chờ đăng page; clip lẻ thì bỏ. NHƯNG phải băm mã hạch đối chiếu với `Pictures` trước: lần này 90/110 clip `gemini_generated_video_*` có bản trong thư mục phim (xoá được), **20 clip chỉ tồn tại ở Downloads** — xoá theo tên là mất bản duy nhất.

Cũng phải trích khung hình (`ffmpeg -ss 60 -frames:v 1`) trước khi gọi file tên ngẫu nhiên là rác: 3 file tưởng rác (`d72f9c64….mov`, `5f1e4877….mov`, `IMG_2067.mp4`, tổng 451 MB) hoá ra là **quay thật** — người ngồi văn phòng và sơ đồ mặt bằng dự án, không có bản thứ hai.

**Đã xoá trên D 14/12:** 2 bản ghi màn hình Xbox Game Bar tháng 9 (`Videos_tuC\Videos\2026-09-0[78] *.mp4`, 69 và 61 phút, 5.693 MB). Anh dặn giữ `Captures\Claude 2026-12-03 20-15-39.mp4`.
- **`D:\Claude-SaoLuu-TaiKhoanCu`** (1.266 MB, gồm 31 bản xuất Video Studio 902 MB) — anh chốt giữ 14/12.
- **2 catalogue VINEX trong `D:\Downloads_cu`** (`Catalogue Vinex - VIE.pdf` 748 MB + `- ENG.pdf` 721 MB) — anh chốt giữ 14/12, agent `vinex-anh` dùng bóc ảnh sản phẩm.
