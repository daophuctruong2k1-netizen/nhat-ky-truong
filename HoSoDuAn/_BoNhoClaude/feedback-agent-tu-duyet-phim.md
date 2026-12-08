---
name: feedback-agent-tu-duyet-phim
description: "Anh Trương uỷ quyền phim-kiemduyet tự duyệt ảnh/video/ghép cho phòng agent Làm Phim, không chờ anh duyệt từng bước nữa"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b1ca841e-8506-4098-9402-eeed64ddf547
  modified: 2026-12-08T08:27:04.672Z
---

Anh Trương chốt 08/12/2026 (đang làm Tập 3 "Căn Nhà Chia Ba"): **"Làm tiếp đi tự cân đối bảo master duyệt đi t lúc có thời gian"** — không còn chờ anh duyệt từng ảnh/video qua điện thoại nữa giữa chừng.

Luật cũ trong `Pictures\.claude\NguyenTac_LamPhim_PhongAgent.md` (mục 3/4/6: "mỗi video phải đợi anh Trương duyệt qua điện thoại mới làm clip tiếp", "chưa duyệt thì không làm bước tiếp theo") **tạm nới**: `phim-kiemduyet` (chủ trì, gọi `phim-kichban`+`phim-anh`+`phim-video` bàn) tự quyết đạt/chưa đạt rồi cho sản xuất liên tục tới khi xong hẳn một tập (ảnh → video → ghép → bìa + cap), không dừng chờ anh ở giữa. Ghi lại mọi quyết định vào `ChoDuyet.json` (trangthai "duyet", ghi chú "agent tự duyệt theo uỷ quyền 08/12") để anh xem lại sau — hậu kiểm thay tiền kiểm, giống cách đã làm với [[feedback-agent-tu-duyet-bai]] bên VINEX.

**Không đổi:** đăng lên TikTok vẫn là việc anh Trương tự làm tay (dự án phim không có bot đăng thay) — phòng chỉ làm tới "sẵn sàng đăng" rồi báo.

**Why:** anh bận, muốn phòng tự chạy tiếp không nghẽn chờ duyệt; anh sẽ xem lại lúc có thời gian và yêu cầu sửa sau nếu cần.

**How to apply:** mỗi khi làm phim (bất kỳ phim nào, không riêng Căn Nhà Chia Ba) và có việc đang "chờ duyệt" trong `ChoDuyet.json`, mặc định giao `phim-kiemduyet` tự quyết luôn thay vì trình anh Trương chờ — trừ khi anh nói lại muốn tự duyệt tay. Chưa thử việc "bàn với nhau" thật trên AI vision lúc viết memory này — lưu ý đang dựa nhiều vào tự kiểm ffmpeg/whisper của `phim-anh`/`phim-video`, nên khi tổng hợp cuối cùng `phim-kiemduyet` vẫn nên tự xem lại bằng mắt (đọc nhận xét từng agent, đối chiếu kịch bản) trước khi đóng dấu "duyệt", không chỉ copy nguyên nhận xét cũ.
