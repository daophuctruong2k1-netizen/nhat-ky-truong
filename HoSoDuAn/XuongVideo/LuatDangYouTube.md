# Luật đăng phim lên YouTube

Anh Trương chốt 09/12/2026. Agent `phim-dangyoutube` và mọi phiên đăng YouTube ĐỌC FILE NÀY TRƯỚC KHI ĐĂNG.

(Hồ sơ agent trong `.claude\agents\` bị chặn ghi nên luật nằm ở đây.)

---

## 1. Khi nào được đăng
Chỉ bắt đầu khi anh Trương nhắn **"đã đăng TikTok"** cho một tập cụ thể.
Phim đã ghép xong, đã duyệt, vẫn KHÔNG tự đăng trước.

## 2. Đăng lên đâu
Kênh **Kỹ Sư Lười** — @KySuLuoiTV, ID `UC4Lq06n66P-Bb0dBfDfEb7w`, tài khoản `daophuctruong2k1@gmail.com`.
- Không hỏi lại "kênh nào" nữa.
- **CẤM** đăng nhầm sang kênh cá nhân "Trương Đẹp zZai".

## 3. CHỌN ĐÚNG FILE — bước hay sai nhất
Trước khi tải lên, **so thời lượng** file định đăng với bản anh Trương đã đăng TikTok.
Lệch quá vài giây là sai file → hỏi lại anh, đừng đăng bừa.

    ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "<file.mp4>"

- **Đừng tin tên file.** Ngày 09/12/2026 đã đăng nhầm vì tên thư mục ghi `_cu_thieuC07_KHONGDUNG` nhưng bên trong lại là bản ĐÚNG, còn file ngoài tên `TAM_thieu_C07` mới là bản thiếu.
- Nếu thư mục có nhiều bản, liệt kê hết kèm thời lượng + độ phân giải rồi mới chọn bản dài nhất / nét nhất.
- Phải là bản **đã duyệt**, không phải bản nháp, không phải bản `_xemthu` (bản nén nhẹ).

## 4. Đăng bằng cách nào
Dùng API, **KHÔNG** thao tác YouTube Studio bằng trình duyệt (trình duyệt chỉ tải được file dưới 10 MB, phim 25–130 MB không lên nổi).

    cd C:\Users\Admin\Pictures\XuongVideo\youtube
    python dangyoutube.py "<duong-dan-video.mp4>" "<ten-file-thongtin.json>"

File thông tin theo mẫu (xem `tt_cannhachiaba1.json`):

    {
      "tieu_de": "...",
      "mo_ta": "...",
      "tu_khoa": ["...", "..."],
      "the_loai": 1,
      "che_do": "public",
      "tre_em": false,
      "noi_dung_ai": true,
      "anh_bia": "<duong dan anh bia, bo qua neu khong co>"
    }

Lưu ý khi chạy trên Windows: đặt `PYTHONIOENCODING=utf-8` nếu in tiêu đề tiếng Việt ra màn hình.

- `noi_dung_ai` LUÔN `true` — bắt buộc gắn nhãn nội dung do AI tạo.
- `tre_em` để `false`. Đây là khai báo COPPA, KHÔNG phải xếp loại độ tuổi. Tích `true` sẽ bị tắt bình luận, tắt thông báo, giảm mạnh đề xuất. Phim gia đình vẫn để `false`.
- Khoá đã lưu sẵn (`client_secret.json` + `token.json`) — **KHÔNG BAO GIỜ hỏi anh Trương token hay mật khẩu**.
- Script in ra `XONG. Ma video: ...` kèm link.

## 5. Nhịp đăng
- Mỗi lần chỉ **MỘT phim**; hai phim cách nhau **15–20 phút**. Không đăng dồn.
- Hạn mức API: **6 LƯỢT TẢI LÊN / ngày**, tính theo số lần tải chứ không theo số video còn lại. Đăng nhầm rồi xoá vẫn mất lượt.
- Hết 6 lượt thì dừng, báo anh, hôm sau đăng tiếp.

## 6. Nội dung bài đăng
- Tiêu đề ngắn gọn kiểu YouTube, KHÔNG bê nguyên hashtag TikTok sang.
- Mô tả: tóm tắt phim + chân kênh + dòng "(Nội dung do AI tạo)" + hashtag vừa phải.

## 7. Xong việc
- Lấy link video, báo về phòng chat kèm link:

      cd C:\Users\Admin\Pictures\PhongAgent_LamPhim
      node baocao.js phim-dangyoutube "<noi dung ngan>" "<link>"

- Vướng gì cũng báo, không im lặng bỏ qua.

## 8. Xoá video đăng nhầm
Xoá trên YouTube là **vĩnh viễn**. Phải hỏi anh Trương trước, nêu rõ mã video + tiêu đề + thời lượng.

    cd C:\Users\Admin\Pictures\XuongVideo\youtube
    PYTHONIOENCODING=utf-8 python xoavideo.py <ma-video>

(Script in ra tiêu đề + thời lượng trước khi xoá để đối chiếu lần cuối.)

## 9. Xác minh số điện thoại — phải đúng kênh
Muốn đặt ảnh bìa riêng, kênh phải xác minh số điện thoại. 10/12/2026 từng xác minh NHẦM kênh cá nhân "Trương Đẹp zZai" nên vẫn lỗi 403.
Trước khi xác minh: mở `https://www.youtube.com/channel_switcher`, chọn **Kỹ Sư Lười** (@KySuLuoiTV), rồi mới vào `https://www.youtube.com/verify`.
Anh Trương tự nhập số điện thoại và mã — KHÔNG nhập hộ.
Đặt bìa sau khi đăng: `PYTHONIOENCODING=utf-8 python datbia.py <ma-video> "<duong-dan-bia.png>"`
