# LUẬT BỐ CỤC & BỐI CẢNH — áp dụng từ Tập 4 trở đi
Lý do: anh Trương chê "bối cảnh ở quê nhìn chán". Đo 4 khung Tập 3 bằng do_bo_cuc.py: 14 lỗi.
Ba lỗi gốc, lặp ở gần như mọi khung.

## Lỗi 1 — BA LỚP CÙNG MỘT ĐỘ BÃO HOÀ (lỗi nặng nhất, khung nào cũng dính)
Hậu cảnh không lùi ra sau, nên khung phẳng như tranh dán.
SỬA, bắt buộc mọi cảnh ngoài trời:
- Hậu cảnh: bão hoà THẤP HƠN trung cảnh 0,10–0,18 và SÁNG HƠN 8–15 đơn vị (xa thì bạc đi, hơi mờ sương).
- Trung cảnh (nhân vật/vật chính): nét nhất, bão hoà cao nhất.
- Tiền cảnh: TỐI HƠN trung cảnh 18–30 đơn vị, nhoè nhẹ.

## Lỗi 2 — KHÔNG CÓ LỚP TIỀN CẢNH THẬT
Cái mà máy đo tưởng là tiền cảnh chỉ là cái gáy người đứng che 33–42% khung. Đó không phải chiều sâu, đó là bị che.
SỬA:
- Mỗi cảnh NGOÀI TRỜI phải có ít nhất 1 vật tiền cảnh thật ở mép khung, chiếm 8–18% diện tích:
  tàu lá chuối, cành xoan, mép mái ngói, song cửa gỗ, dây phơi, cọc rào tre, quai chum, vành nón treo.
- Cảnh quay sau gáy (over-shoulder): CẢ TẬP NHIỀU NHẤT 3 CẢNH. Tập 3 dùng tới 5/12 khung em soi được — đó là lý do nhìn đơn điệu.

## Lỗi 3 — LÀNG KHÔNG CÓ SỰ SỐNG, GIỜ GIẤC KHÔNG ĐỔI
24 cảnh cùng một buổi trưa nắng gắt, trời xanh không mây, sân gạch trống trơn.
SỬA A — hậu cảnh phải có đời sống (KHÔNG thêm người vào khung, giữ luật tối đa 2 người):
  mái ngói nhà hàng xóm nhô sau tường, ngọn tre, mặt ao loé nắng, đống rơm, xe đạp dựng tường,
  dây phơi áo, chum nước, chuồng gà, luống rau, khói bếp mỏng, cột điện bê tông, đường dây võng.
SỬA B — chia giờ trong ngày theo 15 ngày đếm ngược, KHÔNG để cả tập một giờ:
  - sáng sớm sương (ánh lạnh 5500K, bóng dài về tây, trời trắng sữa)
  - trưa gắt (như Tập 3 — chỉ dùng cho 1/4 số cảnh)
  - chiều vàng (3200K, bóng dài về đông, tường ngả cam)
  - chạng vạng (trời tím xám, đèn vàng trong nhà hắt ra, ngoài trời còn sáng mờ)
  - đêm (đèn sợi đốt vàng một nguồn, ngoài cửa tối xanh)
  Mỗi mốc trên ít nhất 3 cảnh.

## Lỗi 4 — 10 CẢNH ĐỒ VẬT ĐỀU TRÊN MỘT MẶT BÀN GỖ TRƠN
Nửa tập là giấy nằm trên cùng một mảng gỗ nâu, cùng một hướng nắng. Nhìn như chụp lại một chỗ.
SỬA: mỗi cảnh cận đồ vật đổi MẶT NỀN và HƯỚNG SÁNG:
  chiếu cói, sân gạch đỏ, bậc thềm xi măng, nắp chum sành, yên xe máy, bệ cổng gạch,
  mặt bàn gỗ (nhiều nhất 3 cảnh), lòng nón lá, vạt áo, mặt ghế nhựa đỏ.

## Lỗi 5 — ĐƯỜNG CHÂN TRỜI CHIA ĐÔI KHUNG
Khung đo được chân trời ở y=915 — đúng dải cấm.
SỬA: chân trời ở y=634 (trời rộng, cô độc) HOẶC y=1286 (đất kể chuyện). CẤM dải y 860–1060.

## Số phải đạt (đo bằng do_bo_cuc.py, khung 1080x1920)
- Mắt nhân vật ở x=356 hoặc 724 (±43), y=634 hoặc 1286 (±77). Cảnh thờ cúng đối xứng thì x=540±11.
- Mặt nhân vật nằm trọn trong hộp an toàn x 60–910, y 190–1430.
- Trọng tâm thị giác x trong 454–626.
- Ít nhất 3 cỡ cảnh trong tập; hai cảnh liền nhau chênh ≥20% chiều cao nhân vật.
- Chân trời nghiêng dưới 0,8°.

## Quy trình bắt buộc
Dựng xong 24 ảnh → chạy `python do_bo_cuc.py anh/tap4/K*.png` → cảnh nào báo lỗi thì dựng lại → đo lại tới khi sạch.
