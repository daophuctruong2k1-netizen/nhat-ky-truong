# Nghiên cứu: TẠO HÌNH NHÂN VẬT cho phim hoạt hình 3D dọc (15/12/2026)

Người làm: agent `phim-anh`. Góc nghiên cứu: **chỉ phần HÌNH** (tạo hình nhân vật, màu, ánh sáng,
bố cục khung). Không đụng drama/cốt truyện (4 agent khác lo).

Cách tìm: WebSearch không có trong phiên này (ToolSearch không tìm thấy), DuckDuckGo/Mojeek/Ecosia
chặn truy vấn tự động từ mạng này → dùng `curl` qua **Brave Search** + tải thẳng bài gốc.
Nguồn đã đọc: dreamfarmstudios.com (shape language, ví dụ phim *Up*), pixune.com (staging),
blog.cg-wire.com, vsquad.art, leylinepro.net, renderedgestudio.com, characters.biz,
diva-portal.org (luận văn "Visual Design of the Villainous and the Heroic"),
screenweaver.ai + premiumbeat.com + chrisbrejon.com (ánh sáng phản diện),
animation.binus.ac.id + beverlyboy.com + oakparktalon.org (xu hướng màu 2026).

---

## 1. SHAPE LANGUAGE — luật "2 giây nhìn ra kẻ xấu"

Nguyên tắc gốc Disney/Pixar, mọi nguồn đều nói giống nhau:

| Hình khối chủ đạo | Đọc ra | Dùng cho |
|---|---|---|
| **Tròn / bầu** | hiền, ấm, vô hại, đáng ôm | chính diện, trẻ con, người bị hắt hủi |
| **Vuông / chữ nhật** | vững, cứng đầu, đáng tin, bảo thủ | người lớn trụ cột, ông già gàn (Carl trong *Up*) |
| **Tam giác / nhọn** | hung hăng, nham hiểm, nguy hiểm | **phản diện** |

Chi tiết áp dụng được ngay (ghép thành câu lệnh):
- Phản diện: **vai nhọn xuôi xuống**, cằm nhọn, mặt hình tam giác ngược (trán rộng – cằm hẹp),
  lông mày xếch, mắt hẹp dài, môi mỏng, tóc/búi tóc có góc nhọn, cổ dài.
- Mở rộng shape language sang **quần áo và đồ vật**, không chỉ khuôn mặt: cổ áo nhọn, vai áo
  có cạnh, khăn/áo có nếp gãy góc, guốc/dép cứng cạnh, túi xách vuông cạnh sắc. (renderedgestudio:
  "khiên tròn của hero vs giáp gai của villain", "kính gọng vuông của thầy").
- Chính diện: khối tròn chồng khối tròn, **không có cạnh nhọn nào trên người**, viền ngoài mềm,
  vai tròn xuôi, má đầy.
- David Colman (nhà thiết kế nhân vật đoạt Emmy): **dáng người + bóng viền (silhouette) truyền
  cảm xúc mạnh hơn nét mặt**. → Trong prompt phải tả dáng trước, mặt sau.
- Mẹo chống "nhân vật nào cũng giống nhau": trộn hình nhưng **giữ 1 hình chủ đạo ~70%**.
  Ví dụ phản diện thân tam giác + mắt tròn to = kiểu khó đoán, nham hiểm (pixune).
- Phép thử nhanh: tô đen cả nhân vật thành bóng. Nếu không đoán được ai hiền ai ác → thiết kế hỏng.

## 2. NHÂN VẬT KHÓ / BỊ HẮT HỦI — làm sao thương ngay

Từ các nghiên cứu về empathy trong thiết kế nhân vật (Springer/ResearchGate, John K "Big Eyes",
cg-wire "Appeal principle"):
- **Mắt to hơn tỉ lệ thật, tròng mắt ướt, con ngươi to** → kéo cảm xúc người xem. Mắt là "vector"
  của sự đồng cảm, mắt chiếm phần lớn khuôn mặt thì biểu cảm nhỏ cũng đọc được trên điện thoại.
- **Nhỏ hơn người khác trong khung**: thấp hơn, gầy hơn, chân tay mảnh, vai so lại.
- **Tư thế rụt**: vai khép vào trong, cằm hơi cúi, hai tay ôm trước bụng hoặc nắm vạt áo.
- Quần áo: **mềm, cũ, màu nhạt/bạc**, không họa tiết sắc cạnh; vải rủ, nhăn tự nhiên.
- "What is beautiful is good" (halo effect): chính diện nên gọn gàng, cân đối, da sáng — người
  xem tự gán phẩm chất tốt. Đừng cho nhân vật tốt vết sẹo/mụn/nét lệch (nguồn: dreamfarmstudios).

## 3. MÀU & ĐỘ SÁNG — trả lời đúng chỗ anh Trương chê "chưa nét, chưa tươi sáng"

Xu hướng 2026 (beverlyboy, oakparktalon, binus): rạp và mạng đang **quay lại bảng màu sáng rực**
sau thời kỳ phim xám xịt. Ba dòng đang chạy: *bold high-saturation* · *moody desaturated* ·
*naturalistic*. Nội dung kể chuyện gia đình trên điện thoại hợp dòng **high-saturation, high-key**.

Con số và cách làm:
- **Sáng tổng thể (YAVG) 132–140** theo mốc anh Trương chốt (không còn 119–127 như cũ).
- **Bão hòa đẩy nhẹ ở midtone, không đẩy toàn cục** — "reds pop, golds glow, da người giữ tự nhiên"
  (weareonetake). Trong ảnh: nắng rõ, tường/sân sáng, áo đỏ/vàng bắt mắt.
- **"Lifted blacks"** (trydemotion, 2026): nâng điểm đen 5–10 thay vì bệt đen → ảnh nhìn "thoáng",
  không nặng. Hợp đúng lời dặn "không bệt đen" trong bible.
- **Không crush bóng, không cháy trắng**: giữ chi tiết trong vùng tối và vùng sáng nhất.
- **Bảng màu hẹp, chia vai rõ** (visualsandbox): mỗi phe một nhóm màu. Phe chính diện = ấm
  (nâu đất, đỏ gạch, vàng rơm, kem). Phe phản diện = **lạnh hoặc tối hẳn** (xanh đen, tím than,
  xám chì, đen). Nền giữ trung tính để nhân vật nổi.
- Nhân vật quan trọng nhất trong khung phải là chỗ **tương phản cao nhất** (sáng nhất hoặc bão hòa
  nhất) — đó là cách mắt người xem tự tìm (pixune: "visual hierarchy qua kích thước, tương phản,
  độ bão hòa").
- Độ nét: giữ nguyên chuẩn cũ — ảnh K ≥ 1512×2688, mỗi cảnh một ảnh K mới, **cấm trích khung clip
  trước**; clip đo độ sắc nét ≥ 3,2 (xem `feedback_chuan_do_net_video.md`).

## 4. ÁNH SÁNG PHÂN BIỆT PHE

| | Chính diện / người bị hắt hủi | Phản diện |
|---|---|---|
| Hướng đèn chính | chếch trên 30–45°, **mềm, rộng** | **trên đỉnh đầu dốc xuống** hoặc **từ dưới hắt lên** |
| Mắt | có đốm sáng (catchlight), rõ tròng | **hõm mắt chìm trong bóng**, mất catchlight |
| Tỉ lệ sáng/tối | thấp (1:2), ít bóng gắt | **cao (low-key)**, bóng gắt, nửa mặt tối |
| Viền (rim light) | ấm, mảnh | **lạnh, mạnh**, tách hẳn khỏi nền |
| Màu đèn | ấm 3200–4500K | lạnh/xanh, hoặc lửa 2000K hắt ngược |

- Đèn trên đỉnh dốc xuống "ném mắt vào bóng tối và lộ hình sọ của khuôn mặt" (PremiumBeat) — rẻ,
  hiệu quả, không cần đổi thiết kế nhân vật.
- Đèn hắt từ dưới: "đảo ngược mọi bóng đổ mà não mong đợi… cách nhanh nhất để khuôn mặt đọc ra là
  SAI" (AIM Previz, screenweaver). Dùng tiết kiệm, cảnh cao trào.
- "Shatner light" (Chris Brejon): một vệt sáng ngang vắt qua mắt, phần còn lại tối — dùng cho cú
  cận phản diện.
- **Lưu ý cho phim của mình:** anh Trương muốn ảnh TƯƠI SÁNG. → Không low-key cả khung. Giữ nền và
  sân sáng 132–140, chỉ **đặt phản diện vào vùng sáng thấp hơn trong cùng khung** (đứng trong bóng
  hiên, bóng cây, bóng cửa). Vậy vừa sáng vừa nhìn ra kẻ xấu.

## 5. STAGING — để người xem tự hiểu ai lớn ai nhỏ trong nhà

Từ pixune, leylinepro, animotionsstudio, cg-wire, vsquad:
- **Giữa khung = quan trọng; mép khung = yếu thế.** "Nhân vật ở giữa khung tự nhiên được coi là
  quan trọng hơn người đứng ở mép" (leylinepro). → Người bị hắt hủi đặt lệch sát mép, một phần
  thân bị vật thể che.
- **Góc máy quyết định địa vị, không cần lời thoại**: góc cao nhìn xuống = yếu đuối, cô độc; góc
  thấp nhìn lên = quyền lực (vsquad). Mẹo Pride Rock trong *The Lion King*: cho kẻ có quyền đứng
  trên bậc/thềm cao, người yếu thế đứng dưới sân.
- **Chiều sâu phân tầng**: kẻ quyền lực ở tiền cảnh, to; người yếu thế lùi vào trung/hậu cảnh,
  nhỏ (sophiekokogate: "đặt phản diện ở trung/hậu cảnh để lập thứ bậc").
- **Khoảng âm (negative space)**: để nhân vật cô đơn một mình giữa khoảng trống rộng; cả nhà túm
  một cụm bên kia khung → khoảng trống giữa hai bên kể chuyện thay lời.
- **Đường dẫn mắt** (hàng cột hiên, mép chiếu, lối đi, mái ngói) chỉ về mặt nhân vật chính.
- **Tam giác hàm ý**: khối tam giác trong bố cục mang cảm giác đe dọa/động (ví dụ Maleficent xuất
  hiện trong *Sleeping Beauty*) → xếp 2–3 người phe xấu thành hình tam giác chụm vào nạn nhân.
- Vẫn giữ luật cũ của xưởng: **góc rộng mặc định, thấy nhân vật từ đầu đến chân**, máy tĩnh.

---

## 6. KHỐI CHỮ DÁN THẲNG VÀO LỆNH ChatGPT (bản nháp dùng ngay)

**Phản diện:**
> `[Tên]`: triangular build, sharp angular features — pointed sloping shoulders, narrow pointed
> chin, inverted-triangle face, thin high-arched eyebrows, narrow elongated eyes, thin lips, cold
> gaze that does not smile with the eyes; posture closed and upright with chin slightly raised,
> arms folded or hands clasped low; clothing in cool dark tones (ink blue / charcoal / deep plum)
> with crisp angular collar and shoulder seams; stands in the shaded part of the courtyard, key
> light slightly from above so the eye sockets fall into shadow, thin cool rim light separating
> them from the background.

**Chính diện / người bị hắt hủi:**
> `[Tên]`: rounded soft build, no sharp edges anywhere, round sloping shoulders, full cheeks,
> large round eyes with visible wet catchlight; smaller and slightly shorter than the others in
> frame, shoulders drawn in, chin slightly lowered, hands holding the hem of the shirt; soft worn
> clothing in warm faded tones (cream, clay brown, straw yellow); lit by a soft warm key from
> 40 degrees above, shadow ratio low, no harsh shadow on the face.

**Khối màu/độ sáng (gắn vào MỌI lệnh ảnh):**
> Bright cheerful daylight grade, overall brightness lifted (average luma about 132–140 of 255),
> midtone saturation pushed slightly so reds and golds pop while skin stays natural, lifted blacks
> (no crushed shadows), no blown highlights, no global yellow-orange cast, walls and courtyard
> clearly sunlit, narrow palette: warm earth tones for the family, cool dark tones for the
> antagonist, neutral background so characters read first.

**Khối bố cục:**
> Locked-off wide shot, full body head to toe, 9:16 vertical. The character with power stands
> nearer the camera on the raised step, larger in frame and on a third line; the mistreated
> character is pushed to the edge of the frame, smaller, partly overlapped by a foreground object,
> with empty negative space between them. Eye-line of the verandah posts leads to the main
> character's face. Consistent shadow direction, correct scale, nothing floating.

---

## 7. Bài học rút ra cho xưởng

1. Chỉ cần đổi **hình khối + tông màu trang phục + hướng đèn** là người xem phân biệt được phe —
   không cần thay đổi nội dung kịch bản.
2. "Tươi sáng" và "phản diện dễ nhận ra" **không mâu thuẫn**: giữ nền sáng, đẩy phản diện vào vùng
   tối cục bộ trong cùng khung.
3. Nên viết sẵn 3 khối chữ (phản diện / chính diện / màu-sáng) vào `bible.json` của mỗi phim, dán
   nguyên vào lệnh ChatGPT ngay lần đầu — đừng nhắc dần từng lượt (phí lượt, ChatGPT dao động).
4. Phép thử bóng viền (tô đen silhouette) là cách kiểm tra ảnh K rẻ nhất trước khi làm video.
