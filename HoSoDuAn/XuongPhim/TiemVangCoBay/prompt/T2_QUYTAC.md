# TIỆM VÀNG CÔ BẢY – TẬP 2: quy tắc cho agent (chủ trì: Claude chính, uỷ quyền duyệt 08/12/2026)
Tập 1 ĐÃ XONG, đã đăng — KHÔNG đụng T1-*, K01..K11, K_C*_new, ghep\TiemVangCoBay_Tap1_*.
Kịch bản 24 cảnh T2-C01..T2-C24 nằm trong kichban.xlsx (cột prompt_video_san, hanh_dong, thoai...). Đọc bible.json + NguyenTac_LamPhim_PhongAgent.md.
Mạch: cuối Tập 1 Cô Bảy nói nửa chừng "Người đó từng gọi mẹ là mẹ", Hiếu tái mặt "Mẹ, mẹ đừng nói nữa" – cha bé Tom từng ở trong nhà, Hiếu đã biết từ trước. Tập 2 phải tiếp đúng mạch này.
## ẢNH (phim-anh, qua ChatGPT)
- Mỗi cảnh MỘT ảnh K mới: anh\K_T2C<NN>_new.png, PNG >= 1512x2688, nét >= 6.0, sáng 119-130, và bash C:/Users/Admin/Pictures/XuongVideo/kiemanh.sh <ảnh> phải exit 0. Dán nguyên kết quả cổng kiểm vào báo cáo.
- Prompt PHẢI có: "DEEP FOCUS - razor-sharp front to back, no bokeh, as if rendered with a very small aperture".
- Độ sáng lệch ±10-15 mỗi lần tạo → dò 2-4 lượt cho tới khi vào 119-130. Khung nhiều mảng trắng thì đổi bố cục.
- Mỗi cảnh một góc máy khác nhau (cận / qua vai / trung / thấp / cao...), khác cảnh liền trước.
- CẤM để AI vẽ chữ tiếng Việt (từng sai "CO BAY","TIEM VANG"). Cần chữ thì ghép sau bằng ffmpeg drawtext. Ảnh nên tránh có biển/chữ rõ.
- CẤM cắt khung video làm ảnh. Tham chiếu mặt/trang phục: K11.png, K_T2C01_new.png; bối cảnh: K01.png và các K_C*_new cùng địa điểm.
- ChatGPT: "Giữ nguyên 100%... CHỈ thay..." khi sửa; sửa 2 lần không được thì mở chat mới.
## VIDEO (phim-video, qua Gemini)
- Mỗi clip dùng đúng ảnh K của cảnh đó (đã qua kiemanh.sh). Lưu video\T2-C<NN>.mp4, 720x1280 gốc Gemini.
- Chọn mô hình CAO NHẤT dùng được: thử "Phân tích sâu hơn"; nếu đòi nâng gói 489k thì bấm "Để sau" và chọn mức có tên cao nhất còn lại (vd "Trợ giúp hằng ngày"). CẤM để "Tự động". Mỗi cuộc chat mới chọn lại. Báo mức đã dùng.
- Prompt video theo prompt_video_san trong kichban.xlsx (đã có STYLE LOCK, STATIC CAMERA, khẩu hình). KHÔNG nâng gói trả tiền.
- Đo nét: ffmpeg -v info -ss 1 -i FILE -frames:v 20 -vf "scale=720:1280,convolution='0 -1 0 -1 4 -1 0 -1 0':'0 -1 0 -1 4 -1 0 -1 0':'0 -1 0 -1 4 -1 0 -1 0',signalstats,metadata=print:key=lavfi.signalstats.YAVG" -f null - 2>&1 | sed -n 's/.*YAVG=\([0-9.]*\).*/\1/p'  → trung bình >= 3.2. Đo sáng: bỏ convolution → 115-130.
- Dưới chuẩn → DỰNG LẠI trên Gemini từ ảnh mới. CẤM ESRGAN/unsharp vá clip, CẤM lấy khung clip trước.
- Soi: cắt cảnh, máy trôi, lip-sync, chữ cháy, mặt/trang phục khớp bible.
- Hết hạn mức → đổi tài khoản Gemini (3 tài khoản); hết cả 3 → đọc giờ cấp lại, ghi vào báo cáo, CHỜ rồi làm tiếp. KHÔNG bỏ việc, KHÔNG báo thất bại.
## CHUNG
- Cập nhật trangthai.json (anh/video: khoá "T2-C<NN>"/"K_T2C<NN>_new" = "dat") và cột trang_thai trong kichban.xlsx (sao lưu trước khi ghi; không ghi nếu Excel đang mở khoá file → ghi vào trangthai.json thôi).
- Không ghi token/mật khẩu. Không nén video.
