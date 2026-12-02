# Luồng 1 (claude.ai) – Nhật ký cá nhân: mọi tương tác với AI

Ghi từ các phiên chat trên claude.ai (web/app). Bản ở thư mục gốc là của Claude Code trên máy anh Trương — không sửa, không đè.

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

### [Claude.ai] Chốt quy tắc ghi nhật ký hằng ngày vào thư mục chat/
- Mình giao: từ giờ mỗi ngày, cuối buổi nói chuyện thì ghi nhật ký vào kho riêng tư `nhat-ky-truong`, chỉ ghi trong thư mục `chat/` — file 1 là nhật ký cá nhân kể theo mạch trò chuyện (hỏi gì, ngữ cảnh ra sao, cảm nhận và quyết định), file 2 là nhật ký công việc mỗi việc 3 dòng Kế hoạch → Kết quả → Việc tiếp kèm dấu trạng thái. Kèm 6 quy tắc: mỗi ngày một mục tiêu đề `## dd/mm/2026`, đọc file trước để không tạo mục trùng ngày, ngày mới nằm trên, không ghi thông tin bí mật, gọi mình là "anh Trương" và viết tiếng Việt, chỉ commit vào nhánh `main` và không sửa ngày cũ. Nói "ghi nhật ký" là ghi ngay, thiếu ngày nào thì ghi bù.
- AI làm: kết nối kho, đọc 2 file trong `chat/` để xác nhận trạng thái (mục mới nhất lúc đó là 30/11, ngày mới nằm trên), xác nhận không chạm file ở gốc kho; kiểm tra danh sách lịch tự động và phát hiện lịch 3 ngày/lần trước đây không còn trên tài khoản này nên đã nêu lại để mình quyết; hỏi thêm về ngày 29/11 không có mục.
- Lỗi / vướng: lịch tự động cũ đã mất theo tài khoản cũ, nên việc ghi hiện phụ thuộc vào cuối mỗi buổi hoặc mình nhắc.
- Bài học: quy trình nào phụ thuộc vào lịch tự động thì khi đổi tài khoản phải kiểm tra lại, vì lịch không đi theo.

## 30/11/2026

### [Claude.ai] Hoàn thiện quy tắc ghi nhật ký
- Mình giao: mặc định ghi mọi cuộc chat vào cả 2 luồng, trừ khi mình nói rõ trong cuộc đó là "cá nhân thôi"/"đừng lưu công việc" thì bỏ qua luồng công việc; cuộc trò chuyện nào mình xoá thì khỏi ghi; rồi yêu cầu đóng gói toàn bộ lên nhật ký trước khi chuyển tài khoản.
- AI làm: cập nhật lịch tự động 3 ngày/lần với 2 quy tắc trên, lưu lại vào bộ nhớ dự án; quét các cuộc chat gần đây (claude.ai) để ghi bù phần còn thiếu, đẩy lên GitHub ngay theo yêu cầu thay vì chờ lịch.
- Bài học: cuộc chat đang mở (phiên hiện tại) không hiện trong danh sách "recent chats" — chỉ ghi được sau khi phiên kết thúc/được lưu, nên muốn chắc ăn trước khi đổi tài khoản thì nên nhờ ghi tay ngay trong phiên.

## 28/11/2026

### [Claude.ai] Tạo ảnh mẫu khuôn mặt (character reference) cho nhân vật Flow "trương"
- Mình hỏi/giao: nhờ viết lệnh ChatGPT để từ ảnh thật tạo "character reference sheet" 3 góc (chính diện, nghiêng 3/4 trái/phải) dùng làm ảnh tham chiếu khi tạo video bằng Google Flow; sau đó chỉnh khi mặt ra chưa giống, rồi mô tả thêm tính cách/phong cách nhân vật.
- AI làm: soạn lệnh ChatGPT tạo ảnh mẫu 3 góc (nền xám trơn, ánh sáng đều, không cách điệu); khi mặt ra thon/góc cạnh hơn ảnh gốc, soạn lệnh sửa (khuôn mặt đầy đặn hơn, hàm bo mềm, gò má thấp) kèm so sánh ảnh gốc; góp ý ảnh selfie cận quá gần bị méo góc rộng nên cần ảnh chụp xa hơn; viết mô tả tính cách nhân vật "trương" (nam ~25 tuổi, hơi gầy, điềm tĩnh, chân thành) làm prompt tham khảo.
- Lỗi / vướng: ảnh AI tạo ra ban đầu mặt thon/góc cạnh hơn ảnh gốc; ảnh selfie cận mặt bị méo do góc rộng, dễ làm AI học sai tỉ lệ mặt; không fetch được link TikTok tham khảo (TikTok chặn truy cập tự động); mình xin "bê nguyên nội dung video" của người khác.
- Bài học: nên chụp ảnh tham chiếu cách xa (~1m) thay vì selfie cận để tránh méo góc rộng; khi sửa ảnh AI, đính kèm cả ảnh gốc để so khớp sẽ chính xác hơn; không sao chép nguyên video của người khác (vi phạm bản quyền) — thay vào đó phân tích công thức (hook, nhịp kể, kiểu twist) rồi viết kịch bản mới theo đúng công thức đó.

## 28/11/2026

### [Claude.ai] Thiết lập nhánh nhật ký bên claude.ai
- Mình giao: đóng gói 2 luồng nhật ký (cá nhân – mọi tương tác AI; công việc – kế hoạch/kết quả), đóng gói và đẩy GitHub định kỳ.
- AI làm: hỏi rõ anh muốn lưu dạng gì, tần suất bao lâu; cố tạo repo GitHub mới nhưng phiên chat không có quyền tạo repo mới (chỉ thao tác được trên repo đã kết nối sẵn) → anh tự tạo repo `nhat-ky-truong` trên GitHub, giao lại tên; kết nối repo, phát hiện Claude Code trên máy anh đã dựng sẵn toàn bộ hệ thống (README, 2 file nhật ký gốc, hồ sơ dự án, file .bat tự đẩy GitHub 3 ngày/lần); tạo thư mục `chat/` riêng để ghi từ claude.ai, không đụng file gốc.
- Lỗi / vướng: thử `gh repo create` nhiều cách đều bị chặn vì phiên chat chỉ thao tác trên repo đã cấu hình sẵn, không tạo repo mới được.
- Bài học: khi cần repo mới, nhờ anh Trương tạo tay trên github.com rồi gửi tên lại là nhanh nhất; hai bên (Claude Code máy anh + Claude.ai) dùng chung 1 kho nhưng tách thư mục để không đè nhau.
