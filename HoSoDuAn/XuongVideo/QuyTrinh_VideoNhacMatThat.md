# Quy trình: Video nhạc kiểu "Vikki xe bay" bằng mặt thật của anh Trương

Tham chiếu gốc: video quảng cáo Vikki Digital Bank (https://vt.tiktok.com/ZSsAXBdwh/) — 27 giây, 2 người rap cạnh Lamborghini gắn cánh drone, cắt cảnh theo nhịp nhạc, 2 bối cảnh xen kẽ (ngày/đêm). Soi khung hình + thẻ kỹ thuật (4:3, 24fps, cánh drone lúc có lúc mất) → đoán làm bằng **Seedance 2.x**. Bài học gốc: `KyNang_ThamKhao.md` (mục 28/11/2026).

Đây là quy trình để **anh Trương tự làm bằng mặt mình**, bối cảnh tự chọn, không cần công cụ trả phí mới ngoài những gì đã có (ChatGPT, CapCut) + 1 công cụ web miễn phí.

---

## 0. Quyết định trước khi bắt đầu (anh chọn)

| Việc cần chọn | Phương án |
|---|---|
| Nhạc | Bài hát/đoạn nhạc 15–30 giây, chọn đoạn có nhịp (beat) rõ. Ưu tiên nhạc trong thư viện TikTok để khỏi bị tắt tiếng. |
| Số người | 1 mình anh, hay thêm 1 người nữa (người đó phải đồng ý cho dùng mặt). |
| Bối cảnh (2 cái, xen kẽ) | Ví dụ: sân bóng đêm + phố ngày (như gốc), hoặc tự chọn: sân thượng hoàng hôn, đường làng, bãi biển, gara xe, sân khấu neon... |
| Vật trung tâm | Xe gắn cánh drone (như gốc) hoặc vật khác (xe máy độ, mô tô bay...). **Không dùng logo thương hiệu/ngân hàng thật.** |
| Cách lấy chuyển động | **Cách 1 — tự quay** (khẩu hình chuẩn nhất, khuyên dùng) hoặc **Cách 2 — lấy động tác từ video mẫu có sẵn** (nhanh hơn, khẩu hình không phải của chính anh). |

---

## 1. Chuẩn bị nhạc

1. Cắt đoạn nhạc 15–27 giây bằng CapCut hoặc ffmpeg.
2. Ghi lại lời (nếu có) và ước lượng BPM (tốc độ nhạc) — có thể dùng skill `watch` nghe + đọc transcript để xác định nhịp mạnh rơi vào giây nào.
3. Ghi ra danh sách **mốc nhịp mạnh** (ví dụ: 0.6s, 1.2s, 1.8s...) — đây là các điểm sẽ đặt cú cắt cảnh.

## 2. Lấy chuyển động (chọn 1 trong 2 cách)

### Cách 1 — Tự quay (khuyên dùng)
1. Quay bằng điện thoại, nền trơn, đủ sáng, toàn thân hoặc nửa người.
2. Vừa nghe nhạc vừa nhép lời + làm động tác: chỉ tay vào ống kính, khoanh tay, lắc vai, đưa tay che ống kính (để làm điểm chuyển cảnh).
3. Quay 5–6 đoạn ngắn (5–10 giây/đoạn), mỗi đoạn một kiểu động tác khác nhau, **ăn khớp đúng câu nhạc tương ứng**.
4. Nếu làm cho 2 người: mỗi người quay riêng, có đoạn chỉ 1 người, có đoạn cả 2 (quay cùng khung hoặc ghép sau).

### Cách 2 — Lấy động tác từ video mẫu
1. Chọn video mẫu có động tác muốn copy (có thể là chính video Vikki, hoặc video nhảy/rap khác cùng nhịp).
2. Cắt video mẫu thành từng đoạn khớp mốc nhịp ở bước 1.
3. Dùng các đoạn này làm "video tham chiếu chuyển động" ở bước 4.

## 3. Làm ảnh bối cảnh (ChatGPT — đã có trong gói)

1. Chọn 1 ảnh mặt anh rõ nét, ánh sáng đều, biểu cảm trung tính làm ảnh gốc.
2. Với **mỗi bối cảnh** đã chọn ở bước 0, gửi ChatGPT:

   ```
   Giữ nguyên 100% khuôn mặt, tóc, vóc dáng người trong ảnh đính kèm.
   CHỈ thay bối cảnh thành: [mô tả bối cảnh, ví dụ: đứng cạnh một chiếc
   siêu xe thể thao màu trắng có gắn 2 cánh máy bay kim loại ở sân bóng
   cỏ nhân tạo ban đêm, đèn pha sân bóng, góc rộng thấy toàn thân].
   Trang phục: [mô tả trang phục cố định, ví dụ: áo polo xanh, quần âu đen].
   Góc máy: góc rộng, thấy từ đầu đến chân, ống kính hơi phồng kiểu mắt cá.
   Không chỉnh sửa khuôn mặt.
   ```
3. Làm 2 ảnh (2 bối cảnh) × số người tham gia. Dùng đúng quy tắc sửa ảnh ở mục 1.8 của CLAUDE.md: 1–2 thay đổi/lần, sửa 2 lần chưa được thì mở chat mới.
4. Duyệt ảnh: so trang phục, tỉ lệ người/vật, ánh sáng có hợp bối cảnh ngày/đêm không.

## 4. Ghép chuyển động vào ảnh bối cảnh (miễn phí trên web)

Dùng **Wan2.2-Animate** (mã nguồn mở, không chạy được trên máy anh vì card chỉ 4 GB VRAM — dùng bản web):
- Hugging Face Space: `huggingface.co/spaces/Wan-AI/Wan2.2-Animate`
- Hoặc `wan.video`, ModelScope Studio.

Với mỗi bối cảnh:
1. Tải ảnh bối cảnh (bước 3) + đoạn video chuyển động tương ứng (bước 2).
2. Chọn chế độ **Move/Animate** (chuyển động từ video áp lên ảnh, bối cảnh giữ theo ảnh) — **không chọn Replace/Mix** (chế độ đó giữ bối cảnh của video gốc, không phải ảnh mới của anh).
3. Chạy, tải video kết quả về, đặt tên theo quy ước `canh<N>_<boicanh>.mp4`.
4. Lặp lại cho từng đoạn × từng bối cảnh.

Dự phòng nếu Wan quá tải/xếp hàng lâu: Kling Motion Control (có lượt dùng miễn phí mỗi ngày) làm việc tương tự, thao tác xem skill tham khảo video YouTube đã lưu ở `KyNang_ThamKhao.md`.

**Lưu ý:** Seedance 2.0 chặn ảnh mặt người thật — không dùng Seedance cho bước này (chỉ dùng Seedance cho nhân vật hoạt hình 3D của các phim khác).

## 5. Dựng theo nhịp (ffmpeg / CapCut)

Theo đúng công thức đã rút ra từ video gốc:
1. **Cắt xen kẽ 2 bối cảnh theo mốc nhịp mạnh** (bước 1), mỗi cảnh ~1–2 giây.
2. Mở đầu: móc 3 giây đầu — khung chớp nhanh gây tò mò, rồi cắt ngay sang cảnh nhân vật chỉ tay sát ống kính.
3. Đổi cỡ cảnh liên tục: cực cận (mặt) ↔ cực rộng (toàn bối cảnh) ↔ trung cảnh.
4. Dùng động tác "tay che ống kính" đã quay ở bước 2 làm điểm chuyển cảnh mượt (whip/transition).
5. Kết thúc bằng một hành động dứt khoát (không fade dài): 2 người quay nhìn nhau, hoặc 1 cú chỉ tay cuối.
6. Ghép bằng ffmpeg (xfade 0.3–0.4s giữa các cảnh cắt cứng theo nhịp — có thể bỏ xfade nếu muốn cắt cứng y như video gốc) hoặc trực tiếp trên CapCut cho nhanh.

## 6. Kiểm tra trước khi đăng

- [ ] Mặt anh nhất quán giữa các cảnh (không méo, không lệch bối cảnh khác ảnh đã duyệt).
- [ ] Khẩu hình/động tác khớp nhạc ở từng điểm cắt.
- [ ] Không có logo/thương hiệu thật nào xuất hiện.
- [ ] Trang phục nhất quán theo từng bối cảnh đã chốt ở bước 0.
- [ ] Độ dài 15–30 giây, xuất dọc 9:16 nếu đăng TikTok.

## 7. Sau khi làm xong

Ghi lại vào `KyNang_ThamKhao.md`: công cụ nào dùng thật (Wan hay Kling), có vướng hàng chờ/giới hạn lượt không, chất lượng khẩu hình cách 1 so với cách 2, thời gian làm thực tế — để lần sau chọn đúng cách nhanh hơn.
