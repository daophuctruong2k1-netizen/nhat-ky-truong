# -*- coding: utf-8 -*-
"""Phoi mau theo doan truyen — moi chuong mot nhiet mau rieng.
Theo skill phoi-mau-dien-anh: ca phim KHONG duoc mot mau.
Dat: sang 132-142, bao hoa 0.40-0.55, R-B tach theo cam xuc.
"""

# chuong -> (nhan_R, nhan_G, nhan_B, bu_sang, bao_hoa, vi_sao)
MAU_CHUONG = {
    'LUẬT CHƠI': (1.089, 1.040, 0.941, +0.004, 1.225),
    'NĂM THỨ NHẤT': (1.076, 1.050, 0.964, -0.026, 1.200),
    'CHÍN NGƯỜI BỎ CUỘC': (0.944, 0.990, 1.116, -0.149, 1.183),
    'SÔNG ĐỔI DÒNG': (0.992, 1.010, 1.068, -0.038, 1.147),
    'SƠN KHÔNG CHỊU BỎ': (1.014, 1.020, 1.026, +0.012, 1.225),
    'KẺ GỤC CỨU NGƯỜI ĐỨNG': (0.910, 0.980, 1.150, -0.070, 0.918),
    'CÁI GIÁ CỦA PHE PHỐ': (0.938, 0.990, 1.122, -0.023, 1.174),
    'TRANG PHÁ LUẬT': (1.085, 1.030, 0.965, +0.100, 1.198),
    'GẶP LẠI': (1.183, 1.060, 0.867, +0.042, 1.467),
    'AI THẮNG AI THUA': (1.040, 1.020, 1.010, -0.014, 1.251),
    'CHÍN NGƯỜI': (1.083, 1.040, 0.957, +0.006, 1.307),
    'BÀI HỌC': (1.142, 1.050, 0.908, +0.018, 1.312),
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
    return ''.join(ra)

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
