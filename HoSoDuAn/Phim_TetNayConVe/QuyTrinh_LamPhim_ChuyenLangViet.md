# Quy trình làm phim hoạt hình AI – kênh Chuyện Làng Việt

Quy trình chuẩn rút ra từ Tập 1 "Chuyện Tết Quê Nhà" (31 clip, đã đăng TikTok). Áp dụng cho mọi phim mới trong dự án "làm phim".

## 1. Công cụ và vai trò
| Công cụ | Việc làm | Chi phí/tháng |
|---|---|---|
| ChatGPT | Tạo ảnh hồ sơ nhân vật, ảnh bối cảnh trống, keyframe (ảnh K) | ~130.000đ |
| Gemini (3 tài khoản) | Biến ảnh K thành video ~10 giây có thoại và tiếng | ~230.000đ |
| Claude | Viết kịch bản và prompt, duyệt ảnh và video, ghép phim bằng ffmpeg, caption và ảnh bìa | ~600.000đ |
| CapCut | Chỉnh sửa thêm khi cần | ~60.000đ |

Tổng khoảng 1.020.000đ/tháng, tương đương 15.000–27.000đ cho mỗi phút phim.
Google Flow (Veo 3.1 Lite): đã thử, nhân vật bị mất nét nên chỉ để dự phòng. Có thể thử bản Omni 1.2 Flash kết hợp mục "Nhân vật" của Flow.

## 2. Thư mục chuẩn cho mỗi phim
```
C:\Users\Admin\Pictures\<TenPhim>\
  KichBan_<TenPhim>.xlsx        kịch bản + nhân vật + địa điểm + đạo cụ + prompt
  GuiChatGPT_<TenPhim>.txt      Phần A dán 1 lần + Phần B từng khung
  Prompt_ChatGPT_<TenPhim>.txt  prompt đầy đủ từng ảnh (dự phòng)
  anh_chuan\                    HoSo_*.png, BoiCanh_*.png, K đã duyệt
  video\  ghep\                 clip Gemini, bản ghép
```

## 3. Các bước sản xuất
1. **Kịch bản dạng bảng.** Mỗi dòng là 1 clip khoảng 10 giây, mỗi phần 6 clip. Các cột: ma_clip, phan, dia_diem, nhan_vat, mo_ta_canh (khung đầu, góc rộng), hanh_dong (tiếng Anh, không chuyển động máy), thoai (mỗi người 1 dòng, tối đa 2–3 câu ngắn), anh_tham_chieu, trang_thai, prompt_video_san. Đi kèm danh sách nhân vật, địa điểm (ghi cả những thứ KHÔNG có), đạo cụ.
2. **Hồ sơ nhân vật** (ChatGPT): bảng tham chiếu gồm toàn thân nhìn thẳng, nhìn nghiêng, nhìn sau, và 3 biểu cảm. Lưu tên `HoSo_<Ten>.png`. Nếu ảnh ra khác mô tả mà vẫn đẹp, sửa mô tả theo ảnh.
3. **Ảnh bối cảnh trống** (không người) cho từng địa điểm. Đính kèm một bối cảnh đã duyệt để giữ cùng phong cách. Lưu tên `BoiCanh_<DiaDiem>.png`.
4. **Keyframe (ảnh K)**, đính kèm theo thứ tự: ảnh K trước cùng địa điểm, rồi ảnh bối cảnh, rồi hồ sơ các nhân vật có trong cảnh. Prompt luôn có:
   - "GIỮ NGUYÊN Y HỆT ẢNH K trước: địa điểm, góc máy, hướng nhìn, vị trí mọi đồ vật, ánh sáng, trang phục; chỉ cách vài giây"
   - "CHỈ THAY ĐỔI: …"
   - trang phục cố định của từng nhân vật, những thứ KHÔNG có, LƯU Ý riêng của cảnh
5. **Duyệt ảnh K (Claude)** theo 5 bước:
   1. bối cảnh so với MỌI khung cũ cùng địa điểm, lấy khung gần nhất làm chuẩn;
   2. đồ vật đúng diễn biến;
   3. trang phục và giày dép;
   4. mặt nhân vật so với hồ sơ;
   5. góc rộng, tỉ lệ, bóng đổ, không vật lơ lửng.
6. **Video Gemini**: tải ảnh K lên, dán prompt tiếng Anh. Mẫu prompt:
   ```
   Use the uploaded image as the FIRST FRAME. Keep [characters] exactly as in this frame for the whole video: same faces, hair and clothing ([outfits]). No outfit changes, no other people. Stylized 3D animation, vertical 9:16, [light]. STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic).
   [hanh_dong]
   [Nhân vật]: "[thoại tiếng Việt]"
   Natural lip-sync in Vietnamese, northern accent. [giọng từng người]. Ambient: [âm thanh nền]. No music, no subtitles, no text.
   ```
7. **Duyệt video (Claude)**: xem ảnh tổng hợp khung hình (contact sheet) và dò chỗ cắt cảnh để kiểm tra máy có trôi không, có thừa người không, mặt có đúng không, có đúng kịch bản không. Anh Trương nghe phần thoại.
8. **Ghép (Claude, ffmpeg)**:
   - bỏ logo bằng `scale=822:1460,crop=720:1280:51:0`;
   - chuyển cảnh `xfade` 0,4 giây và `acrossfade` 0,4 giây;
   - mờ vào và mờ ra 0,6 giây ở đầu, cuối;
   - xuất `libx264 crf 20`, âm thanh `aac 192k`;
   - không chèn chữ tiêu đề.
9. **Đăng TikTok**:
   - chia video thành phần 60–80 giây, cắt đúng chỗ chuyển clip;
   - ảnh bìa 1080×1920, chữ đặt trong vùng giữa 3:4, không che mặt nhân vật;
   - viết caption, hashtag, bình luận ghim;
   - bật nhãn "Nội dung do AI tạo", đăng lúc 19h–21h.

## 4. Nguyên tắc bắt buộc
1. Bối cảnh giữ nguyên theo ảnh bối cảnh. Lỗi đã gặp: bếp biến thành giếng, bàn thờ khác các khung cũ.
2. Góc rộng mặc định, chỉ quay cận khi cần chi tiết.
3. Prompt Gemini luôn khóa máy (STATIC CAMERA), không dùng "push in".
4. Tỉ lệ thật, không vật lơ lửng, đường đi và bố cục hợp lý.
5. Trang phục cố định cho từng nhân vật. Đạo cụ đổi theo diễn biến, ví dụ bánh đang bóc ăn thì không còn trên bàn thờ.
6. **Nhân vật chưa rõ mặt ở khung đầu thì clip đó không được lộ mặt**, vì Gemini sẽ tự bịa mặt hoặc bịa thêm người. Cách xử lý: chỉ cho thấy ánh đèn xe hoặc nghe giọng, để mặt lộ ở clip sau có ảnh K đã duyệt.
7. Người chỉ có giọng (qua điện thoại) thì không bao giờ xuất hiện trong khung. Màn hình điện thoại luôn quay vào người cầm.
8. Cảnh đông người: người khác nhỏ, mờ, đội mũ bảo hiểm.
9. Cảnh trẻ em hoặc cảnh đêm: viết theo hướng ấm áp, gia đình. Tránh các từ "tối, bí ẩn, nấp", vì Gemini sẽ từ chối.
10. Cách sửa ảnh: "Giữ nguyên 100%… CHỈ thay…", mỗi lần 1–2 thay đổi, đính kèm đúng ảnh tham chiếu. Không đính kèm ảnh có bố cục khác. Sửa 2 lần chưa được thì mở chat mới.
11. Nhân vật dựa trên người thật phải xin phép người đó trước khi đăng.

## 5. Lỗi thường gặp và cách xử lý
| Lỗi | Cách xử lý |
|---|---|
| Máy quay trôi, bối cảnh "mọc" thêm | Khóa máy STATIC CAMERA, làm lại ảnh K góc rộng |
| Gemini bịa mặt, thừa người | Không cho lộ mặt ở clip đó; bỏ người khỏi khung đầu |
| Gemini từ chối (nghi trẻ em gặp nguy hiểm) | Viết lại theo hướng ấm áp, mở chat mới hoặc đổi tài khoản |
| ChatGPT chép bố cục ảnh tham chiếu | Chỉ đính kèm ảnh cùng bố cục |
| Flow báo "hoạt động bất thường" | Do tiện ích Chrome, mở bằng cửa sổ ẩn danh |
| Hết lượt Gemini | Chia đều 3 tài khoản, lượt được làm mới chiều và tối |

## 6. Bắt đầu phim mới trong dự án "làm phim"
1. Mở dự án "làm phim" và tạo **chat mới** riêng cho phim đó.
2. Tin nhắn đầu tiên: tên phim, nhờ Claude đọc tài liệu "quy-trinh-lam-phim-chuan" và hồ sơ phim, rồi báo tiến độ.
3. Claude viết kịch bản bảng → anh Trương duyệt → làm hồ sơ nhân vật → bối cảnh → K → video → ghép → đăng.
