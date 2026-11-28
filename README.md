# Nhật ký của anh Trương – 2 luồng

Kho GitHub chung (PRIVATE): **`nhat-ky-truong`** – https://github.com/daophuctruong2k1-netizen/nhat-ky-truong

| File | Ghi gì | Ai ghi |
|---|---|---|
| `1_NhatKy_CaNhan_AI.md` | **Chi tiết cá nhân**: mọi lần tương tác với AI (Claude, ChatGPT, Gemini, Flow, muse.ai...): hỏi gì, AI làm gì, lỗi gặp, bài học, cảm nhận | Claude tự ghi cuối mỗi phiên; anh thêm tay tuỳ ý |
| `2_NhatKy_CongViec.md` | **Công việc**: việc đã làm được, mỗi việc có **Kế hoạch → Kết quả → Việc tiếp** | Claude tự ghi khi xong 1 việc; anh thêm tay tuỳ ý |

## Quy ước ghi
- Mới nhất ở **trên cùng**, mỗi ngày 1 mục `## dd/mm/yyyy`.
- Luồng 1: ghi kỹ, kể cả lần thử hỏng. Luồng 2: chỉ ghi việc có kết quả đo được (file, video đã đăng, công cụ chạy được).
- KHÔNG ghi token, mật khẩu, mã API, số tài khoản vào nhật ký (kho GitHub để chế độ riêng tư nhưng vẫn không ghi).
- Phần trước 28/11/2026 là **ghi bù** từ hồ sơ dự án (CLAUDE.md, project-log, bộ nhớ Claude), không phải chép đủ từng cuộc trò chuyện.

## Gửi lên GitHub (3 ngày/lần)
- `DayLenGitHub.bat`: gom thay đổi → commit → đẩy lên kho riêng tư trên GitHub.
- Lịch Claude "Nhật ký → GitHub" chạy **3 ngày/lần lúc 22:00**. Không có gì mới thì bỏ qua.
- Kết quả lần chạy gần nhất: `_log_day.txt` (không đẩy lên GitHub).

## Gộp 2 nguồn trong cùng kho
- **Claude Code (máy anh)**: ghi `1_NhatKy_CaNhan_AI.md`, `2_NhatKy_CongViec.md`, `HoSoDuAn/` ở thư mục gốc.
- **Claude.ai (chat)**: ghi vào thư mục `chat/` cùng 2 tên file đó, không sửa file ở thư mục gốc → hai bên không đè nhau.
- Trước khi đẩy, máy luôn kéo bản mới nhất về (`git pull --rebase`) nên phần của claude.ai được giữ.

## Muốn Claude ghi
- **"ghi nhật ký"** → Claude ghi phiên hiện tại vào cả 2 luồng.
- **"tổng kết tuần"** → Claude đọc luồng 2, tóm tắt kế hoạch / kết quả / việc trễ.

## Gói hồ sơ dự án (`HoSoDuAn\`)
Mỗi lần đẩy, `_congcu/gom_hoso.sh` chép lại toàn bộ tài liệu chữ của các dự án (CLAUDE.md, kịch bản, prompt, quy trình, mã bot/web, bộ nhớ Claude). Không chép ảnh, video, log; file nào nghi có token/khoá bị loại khỏi gói.
