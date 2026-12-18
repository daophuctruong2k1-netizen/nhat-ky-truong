# -*- coding: utf-8 -*-
"""Tu soat 24 lenh video Tap 4 bang may."""
import io, os, re

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'prompt', 'video', 'tap4')
GIAIDOC = ("gentle everyday family story, with no conflict and no threat of any kind. Every person in this clip "
           "is a fully invented cartoon character who does not resemble, depict or reference any real living "
           "person.")
STATIC = "STATIC CAMERA: locked-off wide shot, no zoom, no camera movement, no cuts (not photorealistic)"
STYLE = "STYLE LOCK"
KHOAMIENG = ("Only the character who is speaking moves their lips; everyone else keeps their mouth completely "
             "closed and still.")
CAM = ['hospital', 'clinic', 'medical', 'patient', 'stretcher', 'ambulance', 'doctor', 'nurse', 'funeral',
       'mourning', 'coffin', 'death', 'dead', 'blood', 'knife', 'burn', 'fire', 'tear', 'police', 'court',
       'debt collector', 'pixar', 'disney']
# canh 1 giong duy nhat (khong bat buoc dong khoa mieng)
MOTGIONG = {4}

print('%-8s %6s %5s %5s %5s %5s %-28s' % ('FILE', 'KYTU', 'GIAI', 'CAM1', 'STYL', 'MIEN', 'TU CAM DINH PHAI'))
loi = 0
for n in range(1, 25):
    p = os.path.join(D, 'T4-C%02d.txt' % n)
    raw = io.open(p, encoding='utf-8').read()
    dong = raw.split('\n')
    body = dong[0]
    low = body.lower()
    g = GIAIDOC in body
    st = STATIC in body
    sl = STYLE in body
    km = (KHOAMIENG in body) or (n in MOTGIONG)
    dinh = [w for w in CAM if w in low]
    ok = g and st and sl and km and not dinh
    if not ok:
        loi += 1
    print('%-8s %6d %5s %5s %5s %5s %-28s' % ('T4-C%02d' % n, len(body), 'OK' if g else 'THIEU',
          'OK' if st else 'THIEU', 'OK' if sl else 'THIEU', 'OK' if km else 'THIEU',
          ','.join(dinh) if dinh else 'sach'))
    # cac kiem tra phu
    extra = []
    if len(dong) > 1:
        for d in dong[1:]:
            if d.strip() and not d.startswith('### DU PHONG:'):
                extra.append('DONG LA: ' + d[:40])
    if len(body) < 7000 or len(body) > 8300:
        extra.append('NGOAI KHOANG KY TU')
    if body.count('LINE 1 -') != 1 or body.count('LINE 4 -') != 1:
        extra.append('THIEU/THUA LUOT THOAI')
    if u'mất' in body or u'ốm' in body:
        if '### DU PHONG:' not in raw:
            extra.append('CO TU RUI RO MA THIEU DU PHONG')
        else:
            extra.append('co tu rui ro + da co DU PHONG')
    if extra:
        print('         -> ' + ' | '.join(extra))
print('\nTong file loi: %d' % loi)
