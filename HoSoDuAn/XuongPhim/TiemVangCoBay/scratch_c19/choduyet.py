import json
p = r'C:\Users\Admin\Pictures\PhongAgent_LamPhim\ChoDuyet.json'
d = json.load(open(p, encoding='utf-8'))
d['muc'] = [m for m in d.get('muc', []) if m.get('id') != 'video-TiemVangCoBay-T1-C19']
d['muc'].append({
    "id": "video-TiemVangCoBay-T1-C19",
    "loai": "video",
    "phim": "TiemVangCoBay",
    "nguoithat": "",
    "vi": "T1-C19 - Tiem vang khu tu kinh, 3 nguoi. Thanh: 'Chau ngoai? Con cua Mai ha me?' / Hieu: 'Em Mai co con hoi nao?' / Co Bay: 'Ba nam roi... thang be benh tim.' QA dat: 0 cat canh, khong troi may (YAVG 1.6), 3 nguoi suot clip, khong chu chay len hinh, khau hinh dung vai, whisper small+medium khop 100% ca 3 cau. Agent tu duyet theo uy quyen 08/12.",
    "link": r"C:\Users\Admin\Pictures\XuongPhim\TiemVangCoBay\video\T1-C19.mp4",
    "trangthai": "duyet"
})
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(d['muc']))
