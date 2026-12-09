import re, html
p = 'xl_raw/xl/worksheets/sheet1.xml'
d = open(p, encoding='utf-8').read()
prompt = open('../prompt/T1-C19_video.txt', encoding='utf-8').read().strip()
vals = {
 'C': 'Tiệm vàng - khu tủ kính',
 'D': 'Cô Bảy, Thanh, Hiếu',
 'E': 'Hai con sốc khi nghe mẹ nói "cháu ngoại" - Thanh hỏi có phải con của Mai, Hiếu bật ra câu trách, Cô Bảy hé lộ đứa nhỏ bệnh tim đã ba năm.',
 'F': 'Thanh sững người nhìn mẹ, tay rời khỏi vai Hiếu. Hiếu quay mặt về phía mẹ, lắc đầu một cái rồi cúi xuống. Cô Bảy cúi mắt, siết khăn tay, cuối clip ngẩng nhìn hai con, gật nhẹ.',
 'G': 'THANH (sững sờ, 0.5-3.2s): "Cháu ngoại? Con của Mai hả mẹ?"\nHIẾU (đau, 4.0-6.5s): "Em Mai có con hồi nào?"\nCÔ BẢY (nghẹn, 7.0-9.6s): "Ba năm rồi... thằng bé bệnh tim."\n(VIẾT LẠI 09/12/2026 - dòng gốc "Thanh hỏi bé Tôm là ai, sao mẹ lo viện phí" LỆCH MẠCH: tới C18 hai con chưa hề biết tên bé Tôm, mẹ mới chỉ nói "cháu ngoại của mẹ". C19 nay là phản ứng tức thì ngay sau câu đó, cùng địa điểm, 3 người. Thoại 19 từ chia 3 câu rải đều 10 giây theo luật 09/12.)',
 'H': 'khung cuoi video\\T1-C18.mp4 (trich ra scratch_c19\\c18_last.png). Cot cu ghi K06 la SAI - K06 khong phai canh nay. T1-C19 noi lien mach ngay sau T1-C18, cung dia diem "Tiem vang - khu tu kinh" nen dung khung cuoi C18 lam first frame. Sua 09/12/2026.',
 'I': 'dat',
 'J': prompt,
}
row = re.search(r'<row r="20".*?</row>', d, re.S).group(0)
new = row
for col, v in vals.items():
    esc = html.escape(v, quote=False).replace('\n', '&#10;')
    cell = '<c r="%s20" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (col, esc)
    new = re.sub(r'<c r="' + col + r'20"[^>]*>.*?</c>', lambda m: cell, new, flags=re.S)
d = d.replace(row, new)
open(p, 'w', encoding='utf-8').write(d)
print('done')
