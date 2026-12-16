# -*- coding: utf-8 -*-
"""Bo GOC MAY da chieu. Moi goc co MOT viec rieng trong mach truyen.
Dung chung cho ca Blender (render nen) va JS (chon nen theo cau).

Toa do: nhan vat dung quanh (0, 10..16, 0). Truc Y huong ra xa may quay.
"""

# ten -> (nhin_vao, dat_may, ong_kinh_mm, khau_do, khoang_lay_net, viec)
GOC = {
 'toan_cao': ((0, 18, 2.0), (0, -16, 13.5), 34, 2.8, 26.0,
              'Mo chuong, cho thay ca vung. Dung khi noi ve so dong, quy mo.'),
 'toan':     ((0, 14, 3.0), (1, -13, 5.2), 38, 1.6, 17.0,
              'Ke chuyen thuong, thay ca nguoi lan boi canh.'),
 'trung':    ((0, 11, 3.6), (0.6, -5.5, 4.4), 48, 1.5, 13.0,
              'Mot hoac hai nhan vat, nua nguoi tro len. Khung mac dinh.'),
 'can':      ((0, 10, 4.4), (0.4, -1.0, 4.9), 72, 1.4, 9.4,
              'Cao trao cam xuc. Mat chiem phan lon khung.'),
 'thap':     ((0, 12, 4.2), (0, -6.0, 0.95), 44, 1.6, 15.0,
              'Nhin NGUOC LEN: nhan vat manh len, thang, dung day.'),
 'tren_xuong':((0, 13, 0.4), (0, -4.5, 15.5), 40, 2.2, 17.5,
              'Nhin TU TREN XUONG: nhan vat nho be, bi dan ep, that bai.'),
 'ben_hong': ((0, 12, 3.0), (-13.5, 2.0, 4.6), 52, 1.6, 15.5,
              'Nhin ngang tu ben: hai phe doi dau, so sanh.'),
 'xa_mo':    ((0, 30, 4.0), (0, -8, 7.0), 85, 1.3, 34.0,
              'Ong tele: nen bep lai, hau canh mo nhoe. Dung cho cau ket, suy ngam.'),
}

# cau trong kich ban thuoc loai nao -> goc may nao
def chon_goc(c, truoc=None):
    """c la mot muc trong kichban.json. Tra ve ten goc may."""
    chu, dv, dam = c['chu'].lower(), c['dien'], c['dam']
    nam, so = c['nam'], c['so']

    if c.get('cau_hoi'):                       return 'can'
    if dam >= 14:                              return 'toan_cao'
    if so <= 7:                                return 'toan_cao'      # luat choi
    if any(t in chu for t in ('chết', 'mất', 'gãy', 'sập', 'ngã', 'bỏ cuộc',
                              'không ai', 'một mình', 'lỗ', 'nợ')):
        return 'tren_xuong'                                           # bi dan ep
    if any(t in chu for t in ('sống được', 'trả nợ', 'thắng', 'hết nợ', 'đứng dậy',
                              'cứu', 'duy nhất', 'khoẻ nhất', 'ngủ ngon')):
        return 'thap'                                                 # dung day
    if c.get('diem') and ('điểm' in chu or 'tỉ số' in chu):
        return 'ben_hong'                                             # so hai phe
    if len(dv) >= 2:                           return 'trung'
    if so >= 99:                               return 'xa_mo'         # doan bai hoc
    if len(dv) == 1:                           return 'trung' if (so % 3) else 'can'
    return 'toan'

def khong_lap(day):
    """Khong de hai cau lien nhau dung cung mot goc qua 2 lan.
       Day la luat chong 'moi khung deu giong nhau'."""
    ra, dem = [], 0
    for i, g in enumerate(day):
        if i and g == ra[-1]:
            dem += 1
            if dem >= 2:                       # da lap 2 lan roi -> doi
                g = {'toan': 'trung', 'trung': 'toan', 'can': 'trung',
                     'toan_cao': 'toan', 'thap': 'trung',
                     'tren_xuong': 'toan', 'ben_hong': 'trung',
                     'xa_mo': 'trung'}[g]
                dem = 0
        else:
            dem = 0
        ra.append(g)
    return ra

if __name__ == '__main__':
    import io, json, sys, collections
    kb = json.load(io.open('../kichban.json', encoding='utf-8'))
    day = khong_lap([chon_goc(c) for c in kb])
    d = collections.Counter(day)
    print('PHAN BO GOC MAY:')
    for g, n in d.most_common():
        print(f'  {g:12s} {n:3d} cau  {n*100//len(day):2d}%   {GOC[g][5][:48]}')
    doi = sum(1 for i in range(1, len(day)) if day[i] != day[i-1])
    print(f'\nDoi goc {doi} lan / {len(day)} cau  = cu {len(day)/max(1,doi):.1f} cau mot lan')
    json.dump(day, io.open('goc_tung_cau.json', 'w'), indent=0)
