# TIEN DO ANH TAP 2 (cap nhat 11/12/2026)

| Canh | File | Kich thuoc | Net | Sang | Trang thai |
|---|---|---|---|---|---|
| T2-C01 | K_T2C01_new.png | 941x1672 | 8.18 | 121.5 | DAT (ChatGPT lam lai 11/12, 1 luot) |
| T2-C02 | K_T2C02_new.png | 941x1672 | 6.83 | 125.7 | DAT (ChatGPT lam lai, 1 luot) |
| T2-C03 | K_T2C03_new.png | 941x1670 | 4.81 | 124.6 | DAT (ChatGPT lam lai, 4 luot) |
| T2-C04 | K_T2C04_new.png | 941x1670 | 6.45 | 125.2 | DAT (ChatGPT lam lai, 4 luot) |
| T2-C05 | K_T2C05_new.png | 941x1672 | 5.64 | 123.5 | DAT (ChatGPT lam lai, 3 luot) |
| T2-C06 | K_T2C06_new.png | 941x1672 | 7.14 | 121.7 | DAT (ChatGPT lam lai, 2 luot) |
| T2-C07 | K_T2C07_new.png | 941x1672 | 6.56 | 127.3 | DAT (ChatGPT lam lai, 2 luot) |
| T2-C08 | K_T2C08_new.png | 941x1672 | 5.57 | 120.7 | DAT (ChatGPT lam lai, 1 luot) |
| T2-C09 | K_T2C09_new.png | 941x1670 | 5.07 | 126.1 | DAT (ChatGPT lam lai, 5 luot) |
| T2-C10 | K_T2C10_new.png | 941x1672 | 5.66 | 122.8 | DAT (ChatGPT lam lai, 1 luot) |
| T2-C11 | K_T2C11_new.png | 941x1672 | 8.16 | 126.6 | DAT (ChatGPT, 1 luot) |
| T2-C12 | K_T2C12_new.png | 941x1671 | 5.96 | 120.9 | DAT (ChatGPT, 3 luot) |
| T2-C13 | K_T2C13_new.png | 941x1671 | 4.59 | 123.1 | DAT (ChatGPT, 1 luot) |
| T2-C14 | K_T2C14_new.png | 941x1672 | 6.61 | 119.6 | DAT (ChatGPT, 1 luot) |
| T2-C15 | K_T2C15_new.png | 941x1671 | 5.41 | 121.6 | DAT (ChatGPT, 2 luot) |
| T2-C16 | K_T2C16_new.png | 942x1670 | 10.00 | 124.7 | DAT (ChatGPT, 3 luot) |
| T2-C17 | K_T2C17_new.png | 941x1670 | 7.62 | 127.5 | DAT (ChatGPT, 2 luot) |
| T2-C18 | K_T2C18_new.png | 941x1672 | 5.91 | 127.9 | DAT (ChatGPT, 2 luot) |
| T2-C19 | K_T2C19_new.png | 941x1672 | 8.00 | 126.5 | DAT (ChatGPT, 1 luot) |
| T2-C20 | K_T2C20_new.png | 941x1671 | 7.69 | 125.0 | DAT (ChatGPT, 4 luot) |
| T2-C21 | K_T2C21_new.png | 941x1671 | 6.35 | 124.0 | DAT (ChatGPT, 1 luot) |
| T2-C22 | K_T2C22_new.png | 941x1670 | 6.18 | 124.0 | DAT (ChatGPT, 3 luot) |
| T2-C23 | K_T2C23_new.png | 942x1670 | 6.31 | 122.2 | DAT (ChatGPT, 1 luot) |
| T2-C24 | K_T2C24_new.png | 942x1670 | 5.32 | 123.8 | DAT (ChatGPT, 4 luot) |

Tat ca deu chay `bash XuongVideo/kiemanh.sh <anh>` thoat ma 0.

## BAI HOC QUAN TRONG (11/12/2026)

1. [DA HUY BO NGAY 11/12/2026 - xem muc 6 ben duoi] **ChatGPT KHONG dung duoc de dung anh K nua.** Tai khoan hien tai xuat anh doc 9:16 toi da
   **941x1672** - duoi moc 1512x2688. Da kiem chung: tai tu khung chat va tai tu Thu vien ra file
   GIONG HET NHAU tung byte, va `img.naturalWidth` trong trang cung la 941. Khong phai anh xem truoc.
   Lightbox chi co "Thay doi kich thuoc" theo ti le (1:1, 3:4, 9:16, 4:3, 16:9), khong co phong to.
   => **Dung Gemini (gemini.google.com) de dung anh K**: xuat thang 1512x2688, khong can ESRGAN/unsharp.
   Mo hinh cao nhat dung duoc la "Tro giup hang ngay" (4 Hydrogen); "Phan tich sau hon" (4 Neon) bi khoa,
   doi nang goi nen khong dung.

2. **Cong thuc cho prompt anh Gemini** (them vao cuoi prompt goc, thay cho phan LIGHTING cu):
   - "Generate exactly ONE new vertical 9:16 portrait image at 2K resolution, at least 1512x2688 pixels."
   - RENDER REQUIREMENTS: bright sunlit daytime interior, strong daylight, light cream walls,
     honey-toned light wood, every shadow lifted, no dark corners, nothing dark brown or black,
     overall mid-tone average about 126 out of 255, bright and airy, no blown-out pure white.
   - EXTREME SHARPNESS AND TEXTURE: razor-sharp micro-contrast on every edge, dense high-frequency
     detail across the entire frame, wood grain, lace threads, fabric weave, individual hair strands,
     patterned tiled floor with grout lines, shelves crammed with small objects, crisp specular glints
     - absolutely no large flat smooth areas anywhere, no blur, no haze.
   - Giu nguyen dong "DEEP FOCUS - razor-sharp front to back, no bokeh..." cua prompt goc.

3. **Do net phu thuoc BO CUC, khong phai loi dien dat.** Khung nhieu mang tron (tuong tron, ao tron,
   canh ket sat son phang, san nha trong) luon do 4.4-5.6. Khung co tien canh day vat nho (bo am chen,
   khay vang, hop do nghe, giay to + khan ren, gach bong) de dat 6.5-8.9.
   Canh T2-C07 phai dung lai 3 lan vi canh ket sat xanh chiem nua khung => phai doi bo cuc:
   dua ket ra goc nho, lay khay vang tren mat kinh lam tien canh.

4. **Do sang phai do 2-3 luot.** Mot lan yeu cau "sang hon 10%" chi nhich ~0.5 diem. Cau chu hieu qua:
   "Still too dark... make it a bright sunlit midday interior, far brighter than this version,
   light cream walls, lift every shadow, nothing dark brown or black, mid-tone average about 126 of 255".
   Lam net truoc roi lam sang sau thi giu duoc ca hai; lam nguoc lai thuong mat net.

5. **Nut tai anh trong Gemini**: la icon mui ten xuong o goc phai tren anh, chu thich
   "Tai anh co kich thuoc day du xuong". Bam lech sang trai se mo trinh "Chinh sua hinh anh"
   (thoat bang nut mui ten trai goc trai tren). Sau khi bam phai doi ~6-8 giay roi moi kiem thu muc
   Downloads; `ls -t` doi khi tra ve file cu vi file moi dang ghi - dung `ls -lat` doc dong dau.

## CAP NHAT 11/12/2026 - QUAY LAI CHATGPT

6. **Anh Truong chot: dung ChatGPT, bo Gemini cho phan anh.** Anh xem K02 (ChatGPT 941x1672)
   canh K_T2C03_new (Gemini 1512x2688) va chon ChatGPT: anh Gemini "nhin hoat hinh qua, mat nhan vat
   khong giong lam". Dung vay: K_T2C03_new co dau Co Bay to qua kho nguoi, mat/kinh phong dai kieu
   biem hoa, khac han Co Bay trong K11.png cua Tap 1. => 10 anh T2C01-C10 dung Gemini nen tinh lam lai.

7. **Chuan moi (da sua trong kiemanh.sh):** kich thuoc >= 941x1670, do net >= 4,3, do sang 119-130.
   Uu tien so mot la MAT NHAN VAT giong bible/Tap 1, khong phai so do.

8. **Quy trinh nhanh da chay duoc cho C11-C24 (14/14 dat):**
   - Mot cuoc chat ChatGPT duy nhat cho ca loat => mat nhan vat on dinh giua cac canh.
     Chi dinh kem anh tham chieu khi DOI BOI CANH (K11+K01 cho tiem vang, K05 cho ban che tac,
     K06 cho phong khach sau tiem).
   - Dan prompt bang CLIPBOARD (cat file.txt | clip.exe roi Ctrl+V trong trinh duyet) - khong go tay,
     tranh loi xuong dong thanh nhieu tin nhan.
   - Them vao cuoi moi prompt goc: khoi FOREGROUND DETAIL (tien canh day vat nho theo boi canh),
     cau "BRIGHT DAYLIT..." va cau khoa ti le: "Keep the character faces, proportions and
     head-to-body ratio EXACTLY like the attached reference render: natural realistic human
     proportions in a Pixar-style 3D render, NOT caricature, NOT oversized heads, NOT oversized eyes."
   - **Tai anh:** bam nut chia se (icon mui ten len o goc PHAI DUOI anh) -> hop thoai "Chia se hinh anh"
     -> bam icon mui ten XUONG o hang nut duoi (toa do ~866,564 o khung 1568x733) -> Esc.
     Neu lo bam vao anh thi mo trinh "Chinh sua": nut tai o goc phai TREN (~1414,20), dong bang (~1546,20).

9. **Do sang la thu phai do nhieu luot nhat (khong phai do net).** ChatGPT ra anh thuong hoi toi
   (104-117) voi canh nhieu go nau/ao nau. Cach hieu qua: giu nguyen 100% roi xin doi DUY NHAT do phoi sang
   theo PHAN TRAM cu the. Quy doi thuc do: xin +10% ~ +12 diem, +15% ~ +20 diem, "much brighter" ~ +36 diem.
   Qua da thi xin lui "halfway between the last two versions" - rat an, 2 lan deu trung dich.
   Canh sang sau khi da dat net thi GIU NGUYEN net (khong mat net nhu lo ngai truoc day).

10. **Do net khong con la nut that voi nguong 4,3.** 14/14 canh dat net ngay luot dau (4,59-10,89).
    Khoi FOREGROUND DETAIL van nen giu vi no keo net len 6-10 mien phi.

## TIEN DO VIDEO TAP 2 (11/12/2026, phim-video)

| Clip | Do net | Do sang | Thoi luong | So luot | Ghi chu |
|---|---|---|---|---|---|
| T2-C11 | 6.60 | 126.4 | 10.03s | 3 | 2 luot dau Gemini bao loi may chu |
| T2-C12 | 5.15 | 119.9 | 10.03s | 2 | 1 luot loi may chu |
| T2-C13 | 3.65 | 124.9 | 10.03s | 3 | luot 1 loi; luot 2 kinh cua Thanh bien mat roi hien lai -> sua lenh "giu kinh nguyen tren mat" |
| T2-C14 | 5.70 | 119.8 | 10.03s | 1 | dat ngay |
| T2-C15 | 4.94 | 120.4 | 10.03s | 2 | 1 luot loi may chu |
| T2-C16 | 8.30 | 122.2 | 10.03s | 2 | may day vao rat nhe; ban lam lai bi het han muc |
| T2-C17 | 5.92 | 126.2 | 10.03s | 1 | goc cao, khong thay khau hinh |
| T2-C18 | 5.07 | 126.1 | 10.03s | 2 | 1 luot loi may chu |
| T2-C19 | 6.75 | 125.2 | 10.03s | 1 | dat ngay |
| T2-C20..C24 | - | - | - | 0 | CHUA LAM - het han muc video ca 4 tai khoan |

Tat ca: 720x1280 goc Gemini, khong nen lai, khong cat canh (scene>0.2 = 0 frame),
nen dau/cuoi trung nhau (may khong troi, tru C16 day vao rat nhe), lip-sync dung vai.

## BAI HOC LAM VIDEO GEMINI (11/12/2026)

1. **Loi "I encountered an error" / "I'm having a hard time" la LOI MAY CHU, khong phai loi lenh.**
   Gemini doi khi tra ve "I'm sorry, I'm experiencing unusually high traffic right now generating
   videos and am at full capacity". Cach chua: DAN LAI NGUYEN LENH DO vao chinh cuoc chat day
   (anh K da nam trong lich su chat nen KHONG can dinh kem lai) roi gui. Hau het lan 2 la chay.
   KHONG can doi tai khoan, KHONG can sua lenh.

2. **Chon cong cu "Tao video" TRUOC khi gui tin nhan dau tien.** Neu chat da co tin nhan roi moi
   bam "Tao video" thi Gemini hoi "Bat dau mot cuoc tro chuyen moi?" va MAT anh da tai len.

3. **Thu tu dung cho moi clip:** Cuoc tro chuyen moi -> "+" -> Tao video -> doi ti le sang **Doc (9:16)**
   (mac dinh la Ngang!) -> tai anh K len -> dan lenh (1 dong, dung `tr -d '\r\n' < file | clip.exe`
   roi Ctrl+V) -> bam nut gui. Quen doi "Doc" la ra video ngang.

4. **Nut tai video**: tim bang `find "Tai video xuong"` roi bam theo ref - bam theo toa do rat de
   trung vao khung video va tai nham file khac.

5. **Han muc video rieng voi han muc chat.** Khi het, muc "Tao video" trong menu "+" bi **lam mo**
   (disabled) - do la dau hieu nhan biet, khong co thong bao ro rang. Moi tai khoan lam duoc
   khoang 4-5 video/ngay.

6. **Gio cap lai han muc (xem o gemini.google.com/u/N/usage):**
   - u/2 Minh Nhat: 0:11 | u/1 Nhat Minh: 1:06 | u/0 Dao Phuc Truong CO25.10: 2:05
   - u/3 Nox Vi: goi Pro DA HET HAN, muc "Tao video" bi khoa doi nang cap -> khong dung duoc.

7. **Mo hinh**: u/1 Nhat Minh co "Phan tich sau hon" (4 Neon). u/0 va u/2 bi khoa Neon (489k/thang)
   -> dung "Tro giup hang ngay" (4 Hydrogen). Chat luong video khong khac biet ro giua 2 muc.

8. **Loi hay gap cua Gemini khi dung lenh co hanh dong "thao kinh":** kinh bien mat roi hien lai
   dot ngot. Cach chua: bo hanh dong thao kinh, ghi ro "KEEPS HIS GLASSES ON ... never removes,
   touches or holds his glasses, the glasses never disappear or reappear".


## CAP NHAT 11/12/2026 (toi) - LAM LAI 10 ANH T2-C01..C10 BANG CHATGPT

11. **Anh Truong che ban Gemini "nhin hoat hinh qua, mat nhan vat khong giong" -> da dung lai ca 10 canh
    tren ChatGPT trong MOT cuoc chat duy nhat.** Ban Gemini cu giu lai ten `K_T2C0N_gemini_cu.png`.
    Mat Co Bay / Hieu / Thanh gio khop voi loat C11-C24 va K11 cua Tap 1, het kieu dau to mat to.
12. **Lenh dung lai nam o `prompt\v2\T2-C0N_anh_v2.txt`** (1 dong, da ghep san khoi FOREGROUND DETAIL +
    cau BRIGHT DAYLIT + cau khoa ti le "NOT caricature, NOT oversized heads, NOT oversized eyes").
    C02 truoc khong co file lenh anh -> da soan moi (qua vai Hieu nhin Thanh, 3 nguoi).
13. **Anh tham chieu phai thu nho truoc khi dinh kem**: K11/K01/K05/K06/K07 goc 6-8 MB vuot gioi han
    10 MB cua file_upload khi gui nhieu file. Da tao ban 900px trong `_ref_tam\ref_*.jpg` (~300 KB).
14. **Nut tai anh an toan nhat: bam vao anh de mo trinh xem roi bam mui ten tai o goc PHAI TREN (~1412,18),
    thoat bang Esc.** KHONG dung nut chia se duoi anh: hang nut trong hop thoai "Chia se hinh anh" la
    X / LinkedIn / Reddit / tai xuong - bam lech mot nac la mo trang dang nhap LinkedIn (da dinh mot lan).
15. **Do sang van la nut that**: 6/10 canh phai do them 1-4 luot. Quy doi do duoc lan nay:
    +6% ~ +7 diem, +10% ~ +12, +11% ~ +19, +14% ~ +18, -4% ~ -10, -12% ~ -24.
    Canh nhieu giay trang/hong (C09) nhay nhat, phai do 5 luot.

### Bo sung C20-C24 (12/12/2026)
| Clip | Net | Sang | Luot | Ghi chu |
|---|---|---|---|---|
| T2-C20 | 6.60 | 122.9 | 1 | dat |
| T2-C21 | 4.79 | 123.9 | 1 | dat |
| T2-C22 | 5.62 | 122.8 | 2 | 1 luot loi may chu |
| T2-C23 | 4.24 | 116.7 | 2 | luot 1 may day vao ro; luot 2 da sieu chat camera lock, con troi rat nhe |
| T2-C24 | 5.02 | 122.6 | 3 | luot 1 loi may chu; luot 2 kinh Thanh bien mat o khung cuoi; luot 3 them GLASSES LOCK -> dat |

### Bai hoc them (12/12/2026)
9. Loi "kinh bien mat" KHONG chi xay ra khi kich ban co dong tac thao kinh. Canh nao co nhan vat deo kinh deu phai them cau GLASSES LOCK: "<Ten> KEEPS HIS GLASSES ON HIS FACE for the entire 10 seconds - never removes/touches/lowers them, the glasses never disappear, fade out or reappear; clearly visible on his nose in every single frame including the very last frame."
10. Chong may troi: boc prompt bang 1 cau dau "ABSOLUTELY LOCKED-OFF TRIPOD CAMERA... first frame and last frame must be identical in framing, scale and background position." + 1 cau cuoi "FINAL REMINDER: zero camera motion... only the people move." Giam troi ro ret nhung khong triet de 100%.
11. Cach do may troi bang so: trich khung dau + khung cuoi, crop mot vung chi co NEN (goc tren), blend=all_mode=difference + signalstats YAVG. Phai crop vung khong co nguoi, neu khong so do vo nghia.

### Bo sung T2-C01..C04 (12/12/2026, rang sang)
| Clip | Net | Sang | Thoi luong | Luot | Ghi chu |
|---|---|---|---|---|---|
| T2-C01 | 6.82 | 120.7 | 10.03s | 7 (6 loi Neon + 1 chay) | khau hinh dung vai, may khong troi |
| T2-C02 | 5.83 | 124.5 | 10.03s | 1 | Thanh giu kinh ca clip, Co Bay dung im |
| T2-C03 | 4.37 | 124.0 | 10.03s | 1 | DAT nhung may DAY VAO rat nhe (~5-8%), xem lai neu con luot |
| T2-C04 | 5.72 | 122.6 | 10.03s | 1 | khung dau/cuoi trung khit, ca hai giu kinh |

### Bai hoc moi (12/12/2026)
12. **QUAN TRONG - loi "I seem to be encountering an error" lap lai KHONG dut la do MO HINH, khong phai het han muc.**
    u/1 bao loi 6 lan lien tiep voi mo hinh "Phan tich sau hon" (4 Neon). Doi sang "Tro giup hang ngay"
    (4 Hydrogen) trong CUNG cuoc chat -> chay ngay lan dau. Dau hieu phan biet voi het han muc:
    het han muc thi muc "Tao video" trong menu "+" bi LAM MO; con loi mo hinh thi muc do van bat duoc.
    => Tu nay gap loi 2 lan lien tiep thi DOI MO HINH truoc, dung doi tai khoan ngay.
13. **Do may troi bang khung dau/cuoi phai NHIN MAT, khong tin con so.** Cong thuc crop dai tren/trai/phai
    cho T2-C03 ra 2.0-9.3 (rat "dep") nhung ghep anh dau-cuoi canh nhau thi thay ro may day vao.
    Cach dung: `ffmpeg -i first.png -i last.png -filter_complex "[0]scale=400:-1[a];[1]scale=400:-1[b];[a][b]hstack=2"`
    roi NHIN. Con so chi dung de bat cac ca troi manh (>30).
14. **Da them khoi "NO ZOOM TEST"** vao cuoi lenh C04-C10 (bat Gemini tu so khung dau voi khung cuoi).
    C04 lam sau khi them khoi nay: khung dau/cuoi trung khit hoan toan.
15. **Khong gan GLASSES LOCK cho nhan vat khong deo kinh trong anh K do** (vi du Co Bay trong C02/C07)
    - de tranh Gemini "ve them" kinh. Phai mo anh K ra xem truoc khi viet khoi khoa kinh.

### Bo sung T2-C05..C10 (12/12/2026, sang) - TAP 2 DU 24/24
| Clip | Net | Sang | Thoi luong | Luot | Ghi chu |
|---|---|---|---|---|---|
| T2-C05 | 4.92 | 121.3 | 10.03s | 2 | luot 1 may day vao ro; luot 2 (lenh v3) nen khoa chat |
| T2-C06 | 6.11 | 119.4 | 10.03s | 1 | dat ngay, khau hinh Thanh/Co Bay dung vai |
| T2-C07 | 5.78 | 124.2 | 10.03s | 4 | ca kho nhat: 3 luot dau deu day vao ~10%; luot 4 dung "Negative prompt:" moi khoa duoc |
| T2-C08 | 4.92 | 118.5 | 10.03s | 1 | dat ngay (sang 118.5, hoi thap nhung trong nguong video) |
| T2-C09 | 4.49 | 125.1 | 10.03s | 2 | luot 1 loi may chu ("I'm having a hard time..."), dan lai la chay |
| T2-C10 | 4.93 | 120.6 | 10.03s | 1 | dat ngay |

Tat ca: 720x1280 goc Gemini, khong nen lai, cat_canh = 0, kinh nhan vat khong bien mat,
khau hinh dung nguoi noi (nguoi im khep mieng hoan toan).
Tong luot dung sang 12/12: u/2 = 3, u/1 = 4, u/0 = 3 (u/0 het han muc luc 8h45).

### Bai hoc moi (12/12/2026, sang)
16. **LOI DO LUONG NGHIEM TRONG DA SUA: `-sseof -0.12` tra ve KHUNG DAU, khong phai khung cuoi.**
    Dung `-ss $(DUR-0.10)` moi lay dung khung cuoi. Truoc khi sua, moi phep so "nen dau/cuoi"
    deu la so khung dau voi chinh no => luon ket luan "khong troi". Da sua trong `XuongVideo\kiemvideo.sh`.
17. **Cong cu moi `XuongVideo\kiemvideo.sh <video> <thumuc_qc>`**: in net/sang/thoi luong/cat canh,
    xuat `dau_giua_cuoi.png` (3 khung dau-giua-cuoi canh nhau) va `sheet.png`.
18. **CACH SOI MAY TROI DUNG: cat mot O CHI CO NEN (goc tren, khong co nguoi) o khung dau va khung cuoi
    roi ghep canh nhau.** So 3 khung ca nguoi lan nen rat de nham: nhan vat NGHIENG NGUOI VE PHIA MAY
    lam ho to len, nhin qua tuong may day vao nhung nen van dung yen (C05 luot 2, C08, C09, C10 deu vay).
19. **Chi so phu tro `XuongVideo\dozoom.py <dau> <cuoi> <x> <y> <w> <h>`**: lay "sai lech" tren o nen.
    Thuc do 12/12: <= 8 la may dung yen; >= 15 la troi that. (Phan uoc luong % phong to khong dang tin,
    chi dung con so sai lech.) Van phai nhin mat de chot.
20. **Chong may troi - thu tu hieu qua tu thap den cao:**
    a. Khoi "NO ZOOM TEST" (da co trong v2) - KHONG du cho canh can/goc thap.
    b. Them cau "FIXED CCTV SECURITY CAMERA..." + "CRITICAL ANTI-ZOOM RULE..." (v3) - cuu duoc C05,
       nhung C07 van troi.
    c. Coi khung hinh la mot buc anh in ("STILL PHOTOGRAPH THAT COMES ALIVE", v4) - C07 van troi.
    d. **Dat dong `Negative prompt: dolly in, push in, zoom in, zoom, camera move, moving camera,
       crane shot, handheld, parallax, reframing.` NGAY DAU LENH (v5) - cach duy nhat khoa duoc C07.**
    => Tu nay moi lenh video nen mo dau bang dong Negative prompt nay.
21. **Canh de troi nhat la can canh / goc thap co vat lon chiem khung** (C07: ket sat goc thap).
    Canh trung canh 2 nguoi dung ban (C06, C10) gan nhu khong bao gio troi.
22. **Preview trong khung chat Gemini hien thi theo khung NGANG** du video la doc. Dung nhin preview
    de ket luan sai ti le - tai file ve roi `ffprobe` moi chac.

### Lam lai T2-C03 (12/12/2026, 1 luot u/1)
Do lai bang phuong phap dung (khung cuoi lay o DUR-0.10, o nen dai tren 720x110):
- Ban cu T2-C03.mp4  : sai lech 2.29  | net 4.40 | sang 122.6
- Ban moi (lenh v5)  : sai lech 2.14  | net 4.35 | sang 122.6
=> HAI BAN GAN NHU Y HET, ca hai deu KHONG troi. Ket luan "C03 may day vao 5-8%" ghi dem 11/12
   la SAI, do loi `-sseof` lay nham khung (bai hoc 16). Giu nguyen ban cu T2-C03.mp4 (net nhinh hon);
   ban moi luu lam du phong o `video\T2-C03_lamlai_12-12.mp4`, anh so sanh o
   `video\_qcT2-C03\sosanh_cu_moi.png`.
