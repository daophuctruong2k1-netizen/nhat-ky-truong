---
name: reference-cong-cu-lam-net-esrgan
description: Công cụ làm nét ảnh/video Real-ESRGAN duy nhất trên máy nằm ở D:\vinex-ai\esrgan
metadata:
  type: reference
---

Công cụ làm nét ảnh và video: `D:\vinex-ai\esrgan\realesrgan-ncnn-vulkan.exe` (chạy bằng GPU Vulkan, không cần Python), model ở `D:\vinex-ai\esrgan\models\` — `realesrgan-x4plus.bin` (ảnh thường), `realesrgan-x4plus-anime.bin`, `realesr-animevideov3-x2/x3/x4.bin` (video).

**Đây là bản DUY NHẤT trên máy** (đã quét cả ổ C và D ngày 07/12/2026, không có .onnx hay EDSR_x4.pb nào khác). Dùng cho: làm nét ảnh đăng bán VINEX (việc bắt buộc, xem [[feedback-lam-anh-dang-ban-hang]]) và skill `veltrix-quy-trinh`.

**Đừng xoá thư mục này.** Ngày 07/12/2026 đã xoá 11,7 GB trong `D:\vinex-ai` (pylib, hf, pipcache — môi trường Stable Diffusion không còn dùng từ 01/12, xem [[feedback-khong-tu-ghep-anh]]) nhưng cố ý giữ lại `esrgan` 51 MB vì lý do trên. Xem [[feedback-kiem-tra-truoc-khi-xoa]].
