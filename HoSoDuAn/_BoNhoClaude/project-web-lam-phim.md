---
name: project-web-lam-phim
description: "Web xưởng phim AI bán cho khách ở WebLamPhim, cổng 7801, khách tự gắn khoá Kie.ai"
metadata:
  node_type: memory
  type: project
  originSessionId: 82543635-6a32-4c12-9bfd-ebb8de05778c
  modified: 2026-12-18T07:51:52.427Z
---

Trang làm phim AI cho khách trả tiền: `C:\Users\Admin\Pictures\WebLamPhim`, chạy `node server.js`, cổng 7801.

- Khách tự gắn khoá API Kie.ai của mình, tiền trừ thẳng vào tài khoản khách — anh Trương không ăn chênh lệch API.
- Giá chốt 18/12/2026: phim 3 phút (23 cảnh) = **101.660đ**, tối đa 117.000đ nếu phải chạy lại vài cảnh. Khách chọn được 1–20 tập, giá nhân lên.
- Giao diện 18/12/2026: hai cột, tông phòng chiếu (nền xanh mực, nhấn vàng đồng), chữ Lora + Be Vietnam Pro. Bản cũ giữ ở `web/index.html.bak`.
- Trang giới thiệu tĩnh (nộp công ty) ở `WebLamPhim\_gioithieu`, đang để trên claude.ai: https://claude.ai/artifact/K4X8yrmm9ZBHBJHqVo88En — ô liên hệ cuối trang còn trống, chờ anh cho tên công ty và số điện thoại.
- **Việc đang dở:** đưa trang giới thiệu lên Cloudflare Pages và gắn miền con **phim.veltrixpro.io.vn** (0đ — `veltrixpro.io.vn` đã chạy trên Cloudflare). Vướng ở bước `wrangler login`: anh Trương phải tự đăng nhập và bấm Allow. Hoãn sang sau 18/12/2026.
- `dash.cloudflare.com` bị chặn trong trình duyệt của Claude — phải làm bằng wrangler CLI.

Xem thêm [[feedback-no-extra-cost]].
