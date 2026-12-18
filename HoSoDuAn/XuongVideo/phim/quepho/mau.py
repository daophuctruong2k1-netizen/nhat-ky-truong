# -*- coding: utf-8 -*-
"""Phoi mau theo doan truyen — moi chuong mot nhiet mau rieng.
Theo skill phoi-mau-dien-anh: ca phim KHONG duoc mot mau.
Dat: sang 132-142, bao hoa 0.40-0.55, R-B tach theo cam xuc.
"""

# chuong -> (nhan_R, nhan_G, nhan_B, bu_sang, bao_hoa, vi_sao)
MAU_CHUONG = {
    'LUẬT CHƠI': (1.0259, 1.0116, 0.9828, +0.0013, 1.0655),
    'NĂM THỨ NHẤT': (1.0115, 1.0076, 0.9946, -0.0047, 1.0303),
    'CHÍN NGƯỜI BỎ CUỘC': (0.9915, 0.9985, 1.0176, -0.0271, 1.0277),
    'SÔNG ĐỔI DÒNG': (0.9988, 1.0015, 1.0103, -0.0069, 1.0222),
    'SƠN KHÔNG CHỊU BỎ': (1.0041, 1.0058, 1.0076, +0.004, 1.0655),
    'KẺ GỤC CỨU NGƯỜI ĐỨNG': (0.9864, 0.997, 1.0227, -0.0127, 0.9876),
    'CÁI GIÁ CỦA PHE PHỐ': (0.9906, 0.9985, 1.0185, -0.0042, 1.0264),
    'TRANG PHÁ LUẬT': (1.0248, 1.0087, 0.9898, +0.033, 1.0577),
    'GẶP LẠI': (1.0533, 1.0175, 0.9612, +0.0139, 1.136),
    'AI THẮNG AI THUA': (1.006, 1.003, 1.0015, -0.0025, 1.038),
    'CHÍN NGƯỜI': (1.0242, 1.0116, 0.9875, +0.002, 1.0894),
    'BÀI HỌC': (1.0413, 1.0146, 0.9732, +0.0059, 1.0908),
}
VI_SAO = {
    'LUẬT CHƠI': 'nang am',
    'NĂM THỨ NHẤT': 'hoi am',
    'CHÍN NGƯỜI BỎ CUỘC': 'mau rut bot',
    'SÔNG ĐỔI DÒNG': 'gan trung tinh',
    'SƠN KHÔNG CHỊU BỎ': 'con am',
    'KẺ GỤC CỨU NGƯỜI ĐỨNG': 'lanh nhat',
    'CÁI GIÁ CỦA PHE PHỐ': 'be tong',
    'TRANG PHÁ LUẬT': 'mau quay lai',
    'GẶP LẠI': 'AM NHAT phim',
    'AI THẮNG AI THUA': 'trung tinh',
    'CHÍN NGƯỜI': 'diem lai tung nguoi',
    'BÀI HỌC': 'am',
}

# tu khoa trong cau thang ca chuong — canh rieng le co mau rieng
RIENG = (
    (('bốn giờ sáng', 'chưa sáng'),        (0.88, 0.94, 1.18, -0.22, 0.80)),
    (('bụi mịn', 'ô nhiễm', 'khói'),       (1.16, 1.08, 0.86, -0.02, 0.72)),
    (('chết', 'mất trắng', 'phá sản'),     (0.95, 0.97, 1.08, -0.06, 0.82)),
    (('tôm chết', 'ao chết', 'nhiễm mặn'), (0.98, 1.00, 1.05, -0.05, 0.86)),
)

def _ma_tran(r, g, b, bu, bh):
    """feColorMatrix: nhan tung kenh, bu sang, roi keo bao hoa."""
    # buoc 1: can bang mau + bu sang
    # buoc 2: bao hoa quanh diem xam (luminance 0.2126/0.7152/0.0722)
    lr, lg, lb = 0.2126, 0.7152, 0.0722
    def hang(k, nhan):
        # kenh k sau khi keo bao hoa bh
        o = [lr * (1 - bh), lg * (1 - bh), lb * (1 - bh)]
        o[k] += bh
        return [f'{v * nhan:.4f}' for v in o]
    s = []
    for k, nhan in enumerate((r, g, b)):
        s.append(' '.join(hang(k, nhan)) + f' 0 {bu:.4f}')
    s.append('0 0 0 1 0')
    return ' '.join(s)

def _ten(x):
    """Ten chuong -> id dung duoc trong SVG."""
    import unicodedata, re
    k = unicodedata.normalize('NFD', x)
    k = ''.join(c for c in k if unicodedata.category(c) != 'Mn')
    k = k.replace('\u0111', 'd').replace('\u0110', 'D')
    return re.sub(r'[^A-Za-z0-9]+', '_', k).strip('_').lower()

def id_cau(chuong, cau=''):
    """Cau nay dung bang mau nao -> tra ve id cua filter."""
    low = cau.lower()
    for tu, _ in RIENG:
        if any(x in low for x in tu):
            return 'g_' + _ten(tu[0])
    return 'g_' + _ten(chuong)

# ---- loc theo NOI CHON cho canh ve bang SVG ------------------------------
# Nen 3D da duoc can mau theo bang; canh SVG thi chua, nen phai keo ve cung
# mot he mau, khong thi phim cho thi xanh mat cho thi do ruc.
NOI = {
    'pho': (0.950, 0.982, 1.070, +0.028, 1.06),   # lanh di, van co sac
    'que': (1.028, 1.020, 0.978, +0.008, 1.10),   # am nhe, giu TUOI
    # Canh TRONG NHA toan go nau + da nguoi nau -> tu no da am vang nang.
    # Phai keo lanh han lai, khong thi ca khung mot mau nau.
    'nha': (0.958, 0.986, 1.062, +0.004, 1.34),
}
BEN_NOI = {'thanh_pho': 'pho', 'phong_tro': 'pho', 'kho_hang': 'pho',
           'cong_truong': 'pho', 'tiem_sua_xe': 'pho', 'ao_chet': 'pho',
           'lop_hoc': 'nha', 'chuong_bo': 'nha', 'quan_hanh': 'nha',
           'hien_nha': 'que',
           'lang_que': 'que', 'ven_song': 'que', 'ruong': 'que',
           'ao_tom': 'que', 'vuon_chuoi': 'que',
           'dau_cau': 'que'}

def loc_noi(bc):
    """Ten bo loc noi chon cho mot boi canh SVG, hoac '' neu khong co."""
    return 'n_' + BEN_NOI[bc] if isinstance(bc, str) and bc in BEN_NOI else ''

def _loc_noi_tat_ca():
    return ''.join(f'<filter id="n_{k}" color-interpolation-filters="sRGB">'
                   f'<feColorMatrix type="matrix" values="{_ma_tran(*v)}"/>'
                   f'</filter>' for k, v in NOI.items())

def tat_ca_loc():
    """Sinh MOI the <filter> mot lan, de trong <defs>. JS chi viec doi id."""
    ra = []
    for ch, (r, g, b, bu, bh) in MAU_CHUONG.items():
        ra.append(f'<filter id="g_{_ten(ch)}" color-interpolation-filters="sRGB">'
                  f'<feColorMatrix type="matrix" values="{_ma_tran(r,g,b,bu,bh)}"/>'
                  f'</filter>')
    for tu, (r, g, b, bu, bh) in RIENG:
        ra.append(f'<filter id="g_{_ten(tu[0])}" color-interpolation-filters="sRGB">'
                  f'<feColorMatrix type="matrix" values="{_ma_tran(r,g,b,bu,bh)}"/>'
                  f'</filter>')
    return _loc_noi_tat_ca() + ''.join(ra)

if __name__ == '__main__':
    import io, json, collections
    kb = json.load(io.open('kichban.json', encoding='utf-8'))
    d = collections.Counter(c['chuong'] for c in kb)
    print('MAU TUNG CHUONG (R-B cang lech cang khac nhau):')
    for ch, n in d.items():
        r, g, b, bu, bh, vs = MAU_CHUONG.get(ch, (1, 1, 1, 0, 1))
        print(f'  {ch:24s} {n:3d} cau  R-B {(r-b)*100:+6.1f}  bao hoa x{bh:.2f}  {vs}')
    rb = [(MAU_CHUONG[c][0] - MAU_CHUONG[c][2]) * 100 for c in d if c in MAU_CHUONG]
    print(f'\nChenh lech R-B giua cac chuong: {max(rb)-min(rb):.0f} diem')
