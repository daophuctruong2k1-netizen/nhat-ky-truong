---
name: feedback-cam-nen-video
description: "Anh Trương cấm nén giảm chất lượng video đăng/xem thử — gửi bản nguyên chất lượng, anh tự tải"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 64968b4e-32fb-4ce2-be17-a7ebcfdf2a41
  modified: 2026-12-08T09:55:13.027Z
---

Không bao giờ hạ CRF/bitrate hay giảm độ phân giải để "cho nhẹ dễ gửi qua điện thoại" nữa. File nặng bao nhiêu anh Trương cũng tự có cách tải — không phải việc của Claude phải nén bớt để lọt qua giới hạn gửi file.

**Why:** Khi ghép Tập 3 "Căn Nhà Chia Ba" (08/12/2026), Claude nhiều lần xuất bản xem thử bị nén mạnh (giảm độ phân giải + CRF cao) để gửi qua điện thoại — anh Trương tưởng bản đó là chất lượng thật nên liên tục phàn nàn "mờ thế", trong khi bản gốc/bản chuẩn thực ra đã đủ nét (đã soi bằng ảnh trích khung so sánh, không khác ảnh gốc Gemini). Việc tự ý nén để né giới hạn 30MB gây hiểu lầm nghiêm trọng và tốn nhiều vòng sửa đi sửa lại vô ích.

**How to apply:** Khi cần xuất video ghép/bản đăng — luôn xuất bản chuẩn không nén thêm (CRF thấp, giữ nguyên độ phân giải gốc hoặc độ phân giải anh yêu cầu, không tự ý hạ xuống). Nếu bản chuẩn quá nặng để gửi qua SendUserFile (giới hạn ~30MB cho remote/phone), nói thẳng: "file nặng X MB, vượt giới hạn gửi qua điện thoại, nó đang nằm ở đường dẫn Y, anh tự tải" — KHÔNG tự động tạo thêm bản "xem thử" nén nhẹ trừ khi anh Trương yêu cầu rõ ràng là muốn xem trước (và phải nói rõ đó chỉ là bản xem tạm, không đại diện chất lượng thật). Liên quan: [[feedback-no-extra-cost]].

**08/12/2026 — anh Trương nói thẳng "thất vọng" vì phải lặp lại yêu cầu nhiều lần trong cùng một việc (ghép video Tập 3) mới ra đúng ý.** Bài học thêm: trước khi báo "xong"/gửi kết quả, PHẢI tự kiểm tra bằng bằng chứng cụ thể (trích khung hình so sánh, ffprobe bitrate...) chứ không chỉ đoán qua lý thuyết hay số liệu gián tiếp — làm vậy ngay từ lần đầu để đỡ phải thử đi thử lại nhiều vòng tốn thời gian của anh. Khi anh lặp lại cùng một yêu cầu 2-3 lần nghĩa là lần trước làm sai hướng — dừng đoán, hỏi lại đúng 1 câu cho rõ rồi làm luôn, không được để anh phải nói y chang lần nữa.
