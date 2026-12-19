# Giấy nhớ — phim Quê và Phố (cập nhật 18/12/2026)

## Đang làm gì
Quay lại toàn bộ phim sau khi sửa hai chỗ về hình.

## Đã sửa, đã kiểm bằng ảnh tĩnh, ĐẠT
1. `dungphim.py` — thêm bảng `DONG_THAT`: câu nào lời kể nhắc số người thì
   trên hình ra đúng chừng đó, xếp 5-6 hàng lùi dần, hàng xa mờ đi.
   Bỏ trần 18 người cũ.
2. `dien.py` dòng ~211 — sàn nét viền hạ xuống 0,85 khi người nhỏ (s < 0,42).
   Trước đây sàn cứng 2,4 làm cả đám đông đen thui.
3. `dungphim.py` — TẮT nền 3D (`_n3 = None`). Ảnh Blender trong `ba_chieu/`
   dựng hỏng: nhà trong suốt, cửa sổ bay ngoài tường, mặt đất là cỏ.
   Vẽ hoàn toàn bằng mã SVG như bản V4.

Ảnh kiểm: `soi_17.png` (200 người trong lớp), `soi_21.png` (100 người trên phố).
Bản lưu trước khi sửa: `dungphim_truoc_dam100.bak.py`.

## Đang chạy
`node quay_lo.js` — 9424 khung, 10 lô. Nhật ký ở `quay5.log`.
Quay xong lô nào xoá khung lô đó (bài học 36.750 tấm làm đầy ổ C).

## Làm tiếp sau khi quay xong
- Ghép tiếng vào, so độ dài: tiếng thật 349,9 giây.
- Gửi anh Trương xem. KHÔNG tự đăng.

## Luật phải nhớ
- Đăng YouTube bằng `XuongVideo/youtube/dangyoutube.py`, không điều khiển trình duyệt.
- Không xoá video đã có lượt xem.
- Chỉ đăng khi anh Trương bảo đăng.
