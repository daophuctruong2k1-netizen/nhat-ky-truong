# Xưởng Video AI – bộ quy trình sản xuất tự động

Bộ công cụ biến quy trình làm phim hoạt hình AI (theo tài liệu "quy-trinh-lam-phim-chuan") thành lệnh tự động, chạy trên máy anh Trương.

## 1. Ba mức tự động
| Mức | Ai làm gì | Chi phí thêm |
|---|---|---|
| **Mức 1 – Bán tự động** (dùng ngay) | Claude viết kịch bản → **công cụ tự sinh prompt** ảnh và video cho từng clip → anh tạo ảnh trên ChatGPT, video trên Gemini (gói tháng) → **công cụ tự kiểm tra video, ghép, chia phần, làm ảnh bìa** | 0đ |
| **Mức 2 – Tự động qua API** (khi có khoá API) | Công cụ tự gọi OpenAI tạo ảnh K, tự gọi Gemini API tạo video, tự kiểm tra kỹ thuật; **dừng chờ anh duyệt** sau mỗi ảnh và mỗi video | Theo lượt (xem mục 5) |
| **Mức 3 – Điều khiển qua Telegram** (n8n) | Gõ lệnh trong bot @XuongVideoAI_bot, n8n gọi công cụ này rồi gửi ảnh, video về để duyệt bằng nút | Như mức 2 |

Duyệt mặt nhân vật, trang phục, thoại vẫn cần người xem (anh hoặc Claude). Công cụ chỉ kiểm tra được phần kỹ thuật: cắt cảnh, máy trôi, độ dài.

## 2. Cài đặt (1 lần)
1. Chép thư mục `XuongVideoAI_Tool` vào `C:\Users\Admin\Pictures\`.
2. Bấm đúp **CaiDat.bat**. File này cài Python, ffmpeg và thư viện bằng winget. Hoặc nhờ Claude Code: *"Chạy CaiDat.bat trong XuongVideoAI_Tool và kiểm tra python, ffmpeg đã chạy chưa"*.
3. Chỉ khi dùng mức 2: mở `config.json`, dán khoá API vào `openai_api_key` và `gemini_api_key`. **Không gửi khoá qua chat hay ảnh chụp.**

## 3. Dùng hằng ngày (mức 1)
Bấm đúp **XuongVideoAI.bat** để mở menu:
1. **Tạo prompt**: kéo thả thư mục phim (có `KichBan_*.xlsx`). Công cụ tạo thư mục `prompt\` gồm `Tx_Kxx_anh.txt` (ghi sẵn ảnh cần đính kèm) và `Tx-Cxx_video.txt`, đồng thời điền cột `prompt_video_san` trong file kịch bản.
2. **Kiểm tra video**: kéo thả file video Gemini. Công cụ tạo ảnh tổng quan, báo chỗ cắt cảnh và độ lệch hậu cảnh (trên 25 thì nghi máy trôi).
3. **Ghép**: kéo thả thư mục chứa clip, đặt tên clip theo thứ tự `01.mp4, 02.mp4…`. Công cụ bỏ logo Gemini, chuyển cảnh mờ 0,4 giây, mờ vào và mờ ra 0,6 giây ở đầu, cuối.
4. **Chia phần TikTok**: chia phim thành N phần, ưu tiên cắt ở chỗ chuyển cảnh.
5. **Ảnh bìa**: chọn giây lấy khung hình, nhập tên series, nhãn tập/phần và 2 dòng tiêu đề. Công cụ ra ảnh 1080×1920, chữ ở nửa dưới, kèm bản không chữ.

## 4. Chế độ tự động qua API (mức 2)
Chọn mục 6, nhập thư mục phim, clip bắt đầu và clip kết thúc. Với mỗi clip, công cụ chạy:
1. Chưa có ảnh K thì gọi OpenAI tạo ảnh vào `cho_duyet\`, rồi **dừng**. Anh xem ảnh, đạt thì chép vào `anh_chuan\` và bấm Enter.
2. Gọi Gemini API tạo video vào `video\`.
3. Tự kiểm tra kỹ thuật, rồi **dừng** để anh xem video.

Tên mô hình đặt trong `config.json` (`model_anh`, `model_video`), đổi được khi Google hoặc OpenAI ra bản mới. Phần API chưa chạy thử vì chưa có khoá. Lần đầu dùng, nên nhờ Claude Code chạy thử với 1 clip.

## 5. Chi phí ước tính mức 2 (giá công bố, cần kiểm tra lại trước khi nạp tiền)
- Video Gemini API: Veo 3.1 Fast khoảng 0,10 USD/giây ở 720p, tức khoảng 0,8 USD cho 1 clip 8 giây. Không có gói miễn phí.
- Ảnh OpenAI gpt-image-2 chất lượng cao: khoảng 0,13–0,21 USD/ảnh.
- **Một phút phim (6 clip), tính cả làm lại: khoảng 10 USD, tức khoảng 250.000đ.** Mức 1 chỉ tốn khoảng 15.000–27.000đ.
→ Mức 2 nên dùng cho **dự án khách hàng** (tính vào báo giá). Phim của kênh vẫn làm mức 1.

## 6. Kết nối n8n + Telegram (mức 3, bước sau)
Trong n8n, mỗi lệnh Telegram gọi node **Execute Command**:
- `/prompt <phim>` chạy `python C:\Users\Admin\Pictures\XuongVideoAI_Tool\xuong.py prompt <phim>`, rồi gửi các file txt về chat.
- Gửi video kèm ghi chú `clip27` thì lưu vào `video\`, chạy `kiemtra`, gửi ảnh tổng quan kèm nút Duyệt / Làm lại.
- `/ghep <thư mục>` chạy `ghep`, rồi gửi file mp4 về.

Nhờ Claude Code dựng: *"Đọc HuongDan_XuongVideoAI.md mục 6, dựng workflow n8n cho bot Telegram"*.

## 7. Phân vai
- **Claude (chat hoặc Claude Code):** viết kịch bản dạng bảng, duyệt ảnh và video bằng mắt, sửa prompt, chạy và sửa công cụ này.
- **ChatGPT, Gemini (gói tháng):** chỉ dùng để tạo ảnh và video ở mức 1. Hai công cụ này không chạy được lệnh trên máy anh, nên không tự động hóa được qua ChatGPT.
