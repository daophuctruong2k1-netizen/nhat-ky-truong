# -*- coding: utf-8 -*-
"""Chuyen kichban_doc.md thanh danh sach canh co day du thuoc tinh."""
import io, re, json, sys
sys.path.insert(0, '.')
from hoso import tim_nhan_vat, HS

# cau so -> (nam, ten chuong). Ap dung tu cau do tro di.
MOC = {1: (0, 'LUẬT CHƠI'), 8: (1, 'NĂM THỨ NHẤT'), 17: (3, 'CHÍN NGƯỜI BỎ CUỘC'),
       25: (7, 'SÔNG ĐỔI DÒNG'), 37: (10, 'SƠN KHÔNG CHỊU BỎ'),
       47: (12, 'KẺ GỤC CỨU NGƯỜI ĐỨNG'), 56: (15, 'CÁI GIÁ CỦA PHE PHỐ'),
       64: (17, 'TRANG PHÁ LUẬT'), 72: (20, 'GẶP LẠI'),
       86: (20, 'AI THẮNG AI THUA'), 92: (20, 'CHÍN NGƯỜI'),
       99: (20, 'BÀI HỌC'), 109: (20, 'KẾT')}

# cau so -> ti so hien tren bang diem, giu den khi doi
DIEM = {1: None, 15: (74, 31), 24: (76, 48), 35: (41, 69), 46: (45, 71),
        55: (62, 70), 63: (68, 67), 84: (69, 68), 107: (69, 69)}

# cau so -> boi canh, giu den khi doi
BOI_CANH = {1: 'lang_que', 8: 'thanh_pho', 10: 'lang_que', 17: 'thanh_pho',
            22: 'ven_song', 25: 'ven_song', 32: 'thanh_pho', 37: 'ven_song',
            47: 'lang_que', 56: 'thanh_pho', 64: 'thanh_pho', 69: 'lang_que',
            72: 'lang_que', 86: 'lang_que', 92: 'ruong', 99: 'lang_que',
            109: 'lang_que'}

# cau nao la cau hoi dung lai hoi khan gia (chu to giua khung)
CAU_HOI = {7, 25, 72, 109, 110}
# cau nao co dam dong lon (canh tap the)
DAM_LON = {1, 2, 3, 4, 73, 74, 77, 78}

def doc():
    t = io.open('kichban_doc.md', encoding='utf-8').read()
    cau = []
    for d in t.split('\n'):
        m = re.match(r'^(\d+)\. (.+)$', d.strip())
        if m:
            cau.append((int(m.group(1)), re.sub(r'\*\*(.+?)\*\*', r'\1', m.group(2))))
    return cau

def dung():
    cau = doc()
    nam, chuong, diem, bc = 0, 'LUẬT CHƠI', None, 'lang_que'
    ra = []
    for so, chu in cau:
        if so in MOC:      nam, chuong = MOC[so]
        if so in DIEM:     diem = DIEM[so]
        if so in BOI_CANH: bc = BOI_CANH[so]
        dv = tim_nhan_vat(chu)
        # dam dong: canh tap the thi dong, canh co nhan vat ten thi vang
        if so in DAM_LON:  dam = 14
        elif dv:           dam = 4 if len(dv) == 1 else 0
        else:              dam = 9
        ra.append(dict(so=so, chu=chu, nam=nam, chuong=chuong, canh=bc,
                       diem=diem, dien=dv, dam=dam,
                       cau_hoi=so in CAU_HOI,
                       the=HS[dv[0]]['ten'] if len(dv) == 1 and dam <= 4 else ''))
    return ra

if __name__ == '__main__':
    c = dung()
    io.open('kichban.json', 'w', encoding='utf-8').write(
        json.dumps(c, ensure_ascii=False, indent=1))
    print(f'{len(c)} canh')
    print('boi canh:', {b: sum(1 for x in c if x["canh"] == b) for b in
                        ('lang_que','ven_song','thanh_pho','ruong')})
    print('co nhan vat ten:', sum(1 for x in c if x['dien']),
          '| dam dong lon:', sum(1 for x in c if x['dam'] >= 14),
          '| cau hoi:', sum(1 for x in c if x['cau_hoi']))
    print('nhan vat xuat hien:', {m: sum(1 for x in c if m in x['dien']) for m in HS})
