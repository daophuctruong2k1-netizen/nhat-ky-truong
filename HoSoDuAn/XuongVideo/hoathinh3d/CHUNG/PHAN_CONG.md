# Dự án chung: phim "Dòng người bỏ quê đã chậm lại"

Hai bên cùng làm: **Claude** (chạy trong Claude Code trên máy) và **Codex** (ChatGPT).

Thư mục dự án: `C:\Users\Admin\Pictures\XuongVideo\hoathinh3d`

## Luật chung, cả hai bên phải theo

1. **KHÔNG ai được sửa giọng đọc, lời thoại, nội dung.** Đã duyệt.
   File tiếng: `public/tieng_full.wav`. Mốc khung từng câu: `shorts/quepho/loi104.json`.
2. Chỉ dựng lại phần hình.
3. Trước khi sửa file nào, ghi vào `NHAT_KY.md` — tên mình, file mình đang sửa.
   Thấy bên kia đang giữ file đó thì làm việc khác, đừng sửa cùng lúc.
4. Sửa xong chạy `npm run typecheck`. Không sạch thì chưa được coi là xong.
5. Dựng xong cảnh nào thì render một ảnh tĩnh của cảnh đó, để vào `CHUNG/kiem/`,
   đặt tên `cau_<số>.png`. Bên kia nhìn ảnh là duyệt được, khỏi phải chạy lại.

## Chia việc, không chồng lấn

| Việc | Ai làm | File được đụng |
|---|---|---|
| Vẽ người: dáng, tư thế, nét mặt, quần áo | Codex | `shorts/quepho2/nguoi.tsx` |
| Vẽ đồ vật, con vật | Codex | `shorts/quepho2/vat.tsx` |
| 38 cảnh loại `nguoi` | Codex | `shorts/quepho2/canh_nguoi.tsx` |
| 41 cảnh loại `so` (con số, lô người) | Claude | `shorts/quepho2/canh_so.tsx` |
| 14 cảnh loại `bang` (bảng điểm hai phe) | Claude | `shorts/quepho2/canh_bang.tsx` |
| 4 cảnh loại `bando` | Claude | `shorts/quepho2/canh_bando.tsx` |
| 7 cảnh loại `hoi` | Claude | `shorts/quepho2/canh_hoi.tsx` |
| Ghép cả phim, phụ đề, tiếng | Claude | `shorts/quepho2/Phim2.tsx` |
| Nền vẽ thêm | Codex | `public/nen/` |

Bảng phân cảnh đủ 104 câu: `shorts/quepho/phancanh.json`.
Mỗi câu đã ghi sẵn loại, tả cảnh phải vẽ, chữ hiện trên khung, mốc khung.

## Giao diện giữa hai bên

Mỗi file cảnh xuất ra một hàm duy nhất, nhận cùng một bộ tham số:

```tsx
export const CanhSo: React.FC<{ cau: Cau; F: number }> = ({ cau, F }) => ...
```

`cau` là một phần tử của `phancanh.json`. `F` là số khung hiện tại.
Hàm trả về nội dung nằm trong một `<svg viewBox="0 0 1080 1920">`.
Không ai tự dựng `AbsoluteFill` hay đặt nền — phần đó `Phim2.tsx` lo.

## Màu và bố cục

Theo `CHUNG/SO_DO.md`. Cả hai bên dùng chung, không ai tự đổi.
