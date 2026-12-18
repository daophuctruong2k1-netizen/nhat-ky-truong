# Phim quê–phố được làm bằng gì

Không có prompt. Không gọi AI sinh hình. Mọi khung hình do mã trên máy vẽ ra.

## Dây chuyền 5 khâu

1. `kichban.json` — 104 câu, mỗi câu ghi: lời đọc, bối cảnh nào, ai xuất hiện,
   bao nhiêu người, số liệu hiện lên màn hình.
2. `canh.py` — vẽ bối cảnh bằng SVG (trời, núi, nhà, cây, lối mòn, cỏ).
3. `nguoi.py` + `hoso.py` — vẽ nhân vật, mỗi người một bộ da/áo/quần/tóc.
4. `dungphim.py` — ghép tất cả thành `phim.html`, kèm mã chạy thời gian.
5. `quay_lo.js` — mở trang đó, tua từng khung, chụp, ghép thành MP4.

## Các con số đang dùng

**Khung hình** 1080×1920, 25 hình một giây.
**Đường chân trời** ở 38% chiều cao — khổ dọc nên trời ít, đất nhiều.
**Chiều cao người** chỉ phụ thuộc chân đứng ở đâu: sát chân trời 11% khung,
xuống đáy khung 30%, ở giữa thì nội suy. Nhân vật chính nhỉnh hơn 4–6%.
Đây là chỗ hỏng hôm nay: trước đó gán theo vai trò nên hai người đứng cạnh
nhau chênh gần gấp đôi.
**Phụ đề** ngắt dòng ở 23 ký tự, cỡ chữ 50–60, đáy chữ ở y=1636
(chừa chỗ cho nút bấm của TikTok).
**Nét viền** 5,6 cho vật chính, 4,6 cho vật xa, 2,8 cho chi tiết nhỏ.
**Giọng đọc** VieNeu-TTS, giọng "Hải Đăng", chạy trên máy.

## Hai luật tự đặt sau khi vấp

- Quay theo lô 40 giây, ghép xong xoá khung ngay. Có lần để nguyên
  36.750 khung = 12,8 GB làm đầy ổ C.
- Mọi con số viết vào tiêu đề hay mô tả phải tra lại kịch bản gốc trước khi gõ.
  Hôm nay đã viết nhầm "bậc thấp nhất 50 lượng" trong khi đúng là 30.

## Nếu muốn đổi

- Bối cảnh khác → sửa `canh.py`, thêm hàm vào `CANH`.
- Người to nhỏ → sửa hàm `co_sau` trong `dungphim.py`.
- Chữ to nhỏ, vị trí → sửa `PHU_DE` trong `hud.py`.
- Màu → sửa `bang.py`.
