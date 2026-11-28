---
name: mau-cau-lenh-mi
description: Khung lệnh chuẩn (template) để tạo video quảng cáo nhân vật Mi trên muse.ai — khóa nhân vật, cấm đổi góc máy, tư thế trung tính để ghép nối, quy tắc ánh sáng, tự chấm điểm
aliases: [khung lệnh Mi, mẫu prompt Mi, template quảng cáo Mi]
---

- Khung lệnh chuẩn dùng cho mọi video quảng cáo mới của nhân vật Mi (4 clip ~35 giây), gồm các phần cố định:
  I. KHÓA CỐ ĐỊNH NHÂN VẬT VÀ KHUNG HÌNH — dùng chung 1 ảnh tham chiếu Mi cho mọi clip; bắt buộc giữ nguyên khuôn mặt/dáng mắt mũi môi (da mặt mịn màng, KHÔNG nốt ruồi), tóc, trang phục, giọng gốc, vị trí đứng, tư thế chính diện, khoảng cách khung hình, bối cảnh; camera cố định như tripod, một góc trung cảnh duy nhất.
  - TUYỆT ĐỐI KHÔNG: di chuyển nhân vật, đổi mặt, đổi trang phục ngoài kịch bản, zoom/lia/đổi góc máy, chuyển cận mặt/toàn thân, đổi bối cảnh. Chỉ được đổi khẩu hình/biểu cảm/cử động tay nhẹ.
  II. QUY TẮC TẠO NHIỀU CLIP — mỗi clip, dùng chung 1 ảnh tham chiếu, không tự sáng tạo lại nhân vật; đầu và cuối mỗi clip giữ tư thế trung tính nhìn thẳng camera để dễ ghép nối; không hiệu ứng chuyển cảnh (trừ khi dùng phong cách "hành trình" cho phép chuyển cảnh mượt — xem bên dưới).
  III. KỊCH BẢN theo từng clip: biểu cảm & hành động (nội dung thay theo từng video/sản phẩm).
  IV. YÊU CẦU ÂM THANH/KHẨU HÌNH: muse.ai tự tạo giọng nói + khớp khẩu hình trực tiếp trong clip, không cần làm clip câm rồi lồng ElevenLabs riêng. Để nhân vật Mi mở miệng nói thoại thật trong từng clip. KHÓA GIỌNG: dùng ĐÚNG MỘT giọng nói xuyên suốt mọi clip — ghi rõ đặc điểm giọng (nữ, miền Bắc, nhẹ nhàng có năng lượng, tốc độ vừa phải, không đổi tông) trong câu lệnh của MỖI clip.
  V. THÔNG SỐ XUẤT: 9:16, độ phân giải cao nhất hỗ trợ, không hiệu ứng chuyển cảnh.
  VI. TỰ CHẤM ĐIỂM từng clip /10 (độ giống mặt, giọng, trang phục, camera, khẩu hình) trước khi báo hoàn tất.

## Ánh sáng
- Lấy độ sáng của Clip 1 làm chuẩn, chỉnh các clip sau sáng lại cho khớp Clip 1. Tông sáng, rõ, tươi, trẻ trung — không tối/xỉn/ngả nâu, không cần ép tông vàng ấm.
- Nếu nhân vật di chuyển gần cửa sổ/nguồn sáng khác trong khung hình: độ sáng trên mặt vẫn phải giữ đúng bằng Clip 1, không để ánh sáng cửa sổ làm mặt bị tối/ngược sáng (backlight).

## Biểu cảm & cử chỉ (công thức chuẩn, đã xác nhận hiệu quả)
"Biểu cảm: giữ gương mặt TƯƠI TẮN, THÂN THIỆN, TỰ NHIÊN, có sức sống, mắt sáng — KHÔNG đờ đẫn/căng cứng/vô cảm, nhưng cũng KHÔNG cười toe toét/cười to/cười liên tục nhiều khung hình giống diễn kịch. Mức cân bằng: như một người đang kể chuyện thật, hào hứng vừa phải, cảm xúc lên xuống tự nhiên theo nội dung, không giữ một biểu cảm suốt clip."

Sinh động chủ yếu đến từ CỬ CHỈ TAY + ÁNH MẮT (không phải nụ cười): mở lòng bàn tay hướng về camera khi trình bày luận điểm, chỉ tay nhẹ hoặc gật đầu nhấn mạnh từ khóa, đếm số khi liệt kê. Ánh mắt luôn nhìn thẳng camera, tự tin, chắc chắn.

Với clip có yếu tố cảm xúc/hài hước: "CHỈ hé cười/nhếch cười rất nhẹ trong 1 khoảnh khắc ngắn (1-2 giây) đúng lúc nói từ khóa, KHÔNG cười to, KHÔNG cười nhắm mắt, KHÔNG cười liên tục nhiều khung hình."

## Nhịp nói
"Giữ tốc độ nói Ở MỨC VỪA PHẢI, ỔN ĐỊNH, tự nhiên như người thật đang nói chuyện — KHÔNG cố tình nói chậm/kéo dài giọng để chờ hết giờ, KHÔNG nói nhanh gấp gáp. Kết thúc câu thoại đúng lúc, không bị cắt cảnh khi đang nói dở."
Nguyên tắc kiểm soát thời lượng: viết thoại NGẮN/vừa đủ cho khoảng thời lượng xin (không viết dài rồi trông chờ muse tự chậm lại để vừa khít) — đây là cách kiểm soát đáng tin cậy, không phải chỉnh tốc độ nói. Muse mặc định ~10s/clip nhưng thực tế render ngắn hơn ~25% — viết thoại ngắn, chia nhỏ ý thành nhiều clip thay vì nhồi dài.

## Nối cảnh & tính nhất quán
- Coi toàn bộ các clip như CÙNG MỘT LẦN QUAY LIÊN TỤC bị cắt thành nhiều đoạn, không phải tạo riêng từng clip rồi ghép.
- Giữ NGUYÊN 100% màu da, tông da, cân bằng trắng, nhiệt độ màu, độ sáng, độ tương phản, hướng ánh sáng giống hệt Clip 1 cho mọi clip sau.
- Đính kèm lại ĐÚNG bộ ảnh tham chiếu (nhân vật + trang phục + bối cảnh) cho TỪNG LẦN tạo clip riêng lẻ, không chỉ gửi 1 lần ở đầu.
- Trang phục/đầm cũng lấy Clip 1 làm chuẩn — có thể cắt khung hình từ Clip 1 làm ảnh tham chiếu bổ sung cho clip sau.
- Lỗi giọng ngẫu nhiên (đổi giọng giữa chừng 1 đoạn ngắn trong clip) khó chặn 100% qua prompt — nếu dính, tạo lại riêng clip đó.

## Phong cách quay "hành trình xây kênh" (nâng cấp, thay một phần khóa camera cứng ở trên)
Cho phép chuyển cảnh mượt giữa các clip, nhân vật có thể di chuyển/đi lại, camera kiểu gimbal cầm tay (như DJI Osmo Pocket 3) — mượt mà, theo sát nhân vật, không rung giật, cảm giác vlog chuyên nghiệp. Vẫn giữ: đồng nhất mặt/trang phục/bối cảnh qua các clip, đính kèm lại ảnh tham chiếu mỗi clip, biểu cảm tươi tắn tự nhiên, 1 giọng Bắc xuyên suốt. Độ dài video chuẩn: ~1 phút đến hơn 1 phút (5-8 clip x ~12-14s).

## Hậu kỳ
Chuẩn hóa âm lượng (loudnorm), LUÔN chỉ định `-ar 48000` khi encode lại audio (không để ffmpeg tự chọn sample rate mặc định — từng gây lỗi video không phát được trên điện thoại).

## Trang phục hiện tại (chuẩn, 23/11/2026 trở đi cho series "hành trình")
Váy quấn eo (wrap dress) màu cam đất (terracotta), cổ chữ V, ôm nhẹ eo, chân váy xòe nhẹ qua gối, vải mềm rũ, không họa tiết. Giày cao gót be/nude. Bối cảnh: không gian làm việc cá nhân ấm cúng — bàn gỗ, kệ sách, cửa sổ lấy ánh sáng tự nhiên.

(Lưu ý: video "Huấn luyện AI Agent" dùng bộ nhận diện RIÊNG — váy đen + McLaren 720S cam — theo yêu cầu đặc thù của video đó, không áp dụng cho các video "hành trình" khác.)

## Ranh giới đã giữ vững
Nhiều lần được yêu cầu đổi trang phục theo hướng "sexy/quyến rũ hơn" (kể cả áp lực gay gắt) — luôn từ chối, giữ hướng thanh lịch/chuyên nghiệp, đề xuất phương án thay thế phù hợp hình ảnh kênh chia sẻ kiến thức.
