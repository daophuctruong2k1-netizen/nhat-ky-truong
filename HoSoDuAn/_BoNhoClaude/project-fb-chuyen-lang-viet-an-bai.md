---
name: project-fb-chuyen-lang-viet-an-bai
description: Page Chuyen Lang Viet - bai dang khong hien voi nguoi ngoai, dang dieu tra, chua xong
metadata:
  type: project
---

**Van de chua giai quyet (tu 14/12/2026):** page Facebook "Chuyen Lang Viet" (chuyen.lang.viet.2026, id 1508124689051307) dang phim len thi **nguoi ngoai KHONG xem duoc**, du Facebook bao thanh cong.

**Da chung minh bang thuc nghiem 15/12** (mo bang trinh duyet CHUA DANG NHAP, cung luc cung may):
- Reel cu dang tay 09/12 `/reel/4748494352073976/` → CHAY BINH THUONG
- 6 reel dang bang Graph API + hen gio → TRANG XOA, khong bao gio tai
- 1 reel dang bang Graph API DANG THANG khong hen gio `/reel/1509966297901247/` → CUNG TRANG XOA
- Tab Reels cong khai cua page chi hien DUNG 1 reel: cai dang tay
→ **Khong phai do hen gio.**

**Moi chi so API cua reel chay duoc va reel hong GIONG HET NHAU**: privacy=EVERYONE, published=True, is_hidden=False, video_status=ready, publishing_phase=complete, content_category=LIFESTYLE. Facebook khong bao loi gi — lang le khong phan phoi.

**Manh moi chua kiem chung (do 15/12):** file dang tay THANH CONG nhe hon han:
- ChuyenTetQueNha_Tap1_Full.mp4 = **69 MB / 289 giay** (~1,9 Mbps) → XEM DUOC
- TiemVangCoBay Tap1/2/3 = **161-189 MB / 230 giay** (~6,6 Mbps) → KHONG XEM DUOC
File chay duoc DAI HON ma NHE HON 3 lan. Nghi van: loi o dung luong/bitrate chu khong phai o API.

**Rang buoc:** phim nang KHONG dang qua giao dien Business Suite duoc (anh Truong nhac 15/12) → bat buoc dung Graph API. Va anh Truong **CAM nen video** ([[feedback-cam-nen-video]]).

**Phep thu quyet dinh chua lam:** dang chinh file 69 MB da chay duoc BANG API. Hien cong khai → loi o file. Khong hien → loi o API.

**Anh Truong yeu cau 15/12: xu ly bang duoc, khong bo giua chung.**
Khoa page o `XuongVideo\facebook\khoa.json` — KHONG BAO GIO dua len GitHub, khong in ra. Lien quan: [[project-facebook-chuyen-lang-viet]]

## ĐÃ CHỮA XONG 15/12/2026

Nguyên nhân: app Facebook "Chuyện Làng Việt" (id 1211911224707465) còn ở chế độ phát triển
("Chưa đăng") vì thiếu URL chính sách quyền riêng tư. App chưa đăng thì mọi nội dung đăng
qua API chỉ người có vai trò trong app mới thấy — Facebook không báo lỗi gì.

Cách chữa (0đ):
1. Trang chính sách: `Pictures\XuongVideo\facebook\trang_rieng_tu\index.html`
   → repo PUBLIC `daophuctruong2k1-netizen/chuyen-lang-viet-chinh-sach`, GitHub Pages:
   https://daophuctruong2k1-netizen.github.io/chuyen-lang-viet-chinh-sach/
2. Dán link vào Cài đặt ứng dụng → Thông tin cơ bản → URL chính sách quyền riêng tư → Lưu.
3. Đăng → bấm "Đăng" → app chuyển sang "Đã đăng".

Kết quả kiểm bằng trình duyệt CHƯA đăng nhập: các reel trước đây trắng xoá nay phát bình
thường (1770581584691983 Tiệm Vàng T1, 2703866553401834 Bát Đũa Chờ Con). Không phải xoá
đăng lại — bài cũ tự hiện. Đã xoá 2 bài thử trùng (1509966297901247, 29454607340869728).

**Bài học:** đăng video lên page bằng Graph API thì app PHẢI ở trạng thái "Đã đăng", nếu không
mọi bài đều ẩn với người ngoài mà không có thông báo lỗi nào.
