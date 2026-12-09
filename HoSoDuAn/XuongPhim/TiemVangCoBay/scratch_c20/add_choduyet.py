import json
p = r'C:\Users\Admin\Pictures\PhongAgent_LamPhim\ChoDuyet.json'
d = json.load(open(p, encoding='utf-8'))
d['muc'] = [m for m in d['muc'] if m.get('id') != 'video-TiemVangCoBay-T1-C20']
d['muc'].append({
    'id': 'video-TiemVangCoBay-T1-C20',
    'loai': 'video',
    'phim': 'TiemVangCoBay',
    'nguoithat': 'Khong - agent tu soi va tu duyet theo uy quyen 09/12/2026',
    'vi': 'T1-C20: THANH "Ba nam roi... sao me im lang vay?" / HIEU "Sao em Mai khong dua chau ve?" / CO BAY "Mai cam me ke, no co ly do." QA dat: khong cat canh, khung cuoi trung khung dau, khau hinh dung vai, whisper small+medium khop 100%% loi thoai.',
    'link': r'C:\Users\Admin\Pictures\XuongPhim\TiemVangCoBay\video\T1-C20.mp4',
    'trangthai': 'duyet',
})
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(d['muc']))
