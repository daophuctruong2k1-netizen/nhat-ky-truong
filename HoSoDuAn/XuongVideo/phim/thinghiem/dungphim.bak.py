# -*- coding: utf-8 -*-
"""Dung phim: sinh HTML co ham seek(t). Moi khung la ham thuan cua thoi gian."""
import json, io, math, hoso, boicanh as BC, khonggian as K

D = json.load(open('kichban.json', encoding='utf-8'))
DAI = json.load(open('dodai.json'))
NGHI = 0.26                       # khoang lang giua hai cau

# ---- dan dien vien rieng cho phim nay (luat: moi phim mot dan) ----
DAN = hoso.tao_dan('thinghiem', [
    ('nam',   dict(gioi='nam', tuoi='tre', nghe='vanphong', ten='NAM',   ao='#4a7fa8')),
    ('thuy',  dict(gioi='nu',  tuoi='tre', nghe='noitro',   ten='THUÝ',  ao='#c98a9a')),
    ('dung',  dict(gioi='nam', tuoi='tre', nghe='congnhan', ten='DŨNG',  ao='#d9822b')),
    ('bao',   dict(gioi='nam', tuoi='tre', nghe='sinhvien', ten='BẢO',   ao='#3f8560')),
    ('quyen', dict(gioi='nu',  tuoi='tre', nghe='vanphong', ten='QUYÊN', ao='#e8eef4')),
    ('tu',    dict(gioi='nam', tuoi='tre', nghe='doanhnhan',ten='TÚ',    ao='#333a47')),
])
TEN2MA = {'Nam': 'nam', 'Thuý': 'thuy', 'Dũng': 'dung', 'Bảo': 'bao', 'Quyên': 'quyen', 'Tú': 'tu'}

def ai_trong_cau(loi):
    return [m for t, m in TEN2MA.items() if t in loi] or []

# ---- moc thoi gian ----
moc, t = [], 0.6
for c in D['canh']:
    d = DAI[c['id']]
    moc.append({'bd': round(t, 3), 'kt': round(t + d, 3), **c})
    t += d + NGHI
TONG = round(t + 0.9, 2)

# ---- sinh cac lop ----
lop_bc = ''.join(f'<g id="bc_{k}" style="display:none">{f(0)}</g>' for k, f in BC.BOI_CANH.items())

# nhan vat: moi cau mot nhom, dat theo chieu sau khac nhau
TU_THE = [dict(net_mat='thuong', tay_T=24, tay_P=18), dict(net_mat='cuoi', tay_T=18, tay_P=28, buoc=10),
          dict(net_mat='buon', tay_T=20, tay_P=22), dict(net_mat='cuoi', tay_T=30, tay_P=14, nghieng=-3),
          dict(net_mat='thuong', tay_T=16, tay_P=32, buoc=14), dict(net_mat='la', tay_T=40, tay_P=42)]
CHO = [(60, .26), (580, .05), (1100, .07), (1500, .28), (800, .02)]

lop_nv = ''
for i, m in enumerate(moc):
    ai = ai_trong_cau(m['loi'])
    DONG = ('bua_com', 'dam_cuoi', 'giang_duong', 'van_phong', 'truong_hoc', 'cong_vien')
    if m['boi_canh'] != 'bang_diem':
        if not ai:
            ai = [list(DAN)[i % 6]]
        if m['boi_canh'] in DONG:                 # canh dong nguoi: them nguoi phan ung
            them = [k for k in DAN if k not in ai]
            ai = ai + them[i % max(1, len(them)):][:2] + them[:max(0, 3 - len(ai) - 2)]
        ai = list(dict.fromkeys(ai))
    g = ''
    if m['boi_canh'] == 'bang_diem':
        # man cham diem: hai phe dung duoi hai the, khong de khung trong
        for ma, xs, z in (('nam', 300, .06), ('thuy', 470, .02), ('dung', 180, .10),
                          ('bao', 1300, .06), ('quyen', 1130, .02), ('tu', 1430, .10)):
            x, y = K.diem(xs, z); s = (1 - z * .74) * .80
            tt = TU_THE[(i + xs) % len(TU_THE)]
            g += (f'<g opacity=".97">{K.bong(x, y+4, 54*s)}'
                  f'{hoso.ve(DAN[ma], x, y, s, **tt)}</g>')
        lop_nv += f'<g id="nv_{i}" style="display:none">{g}</g>'
        continue
    for j, ma in enumerate(ai[:3]):
        xs, z = CHO[j % len(CHO)]
        x, y = K.diem(xs, z)
        s = (1 - z * .74) * .92
        tt = TU_THE[(i + j) % len(TU_THE)]
        g += (f'<g opacity="{1 - z*.2:.2f}">{K.bong(x, y+4, 56*s)}'
              f'{hoso.voan(DAN[ma], x, y, s)}{hoso.ve(DAN[ma], x, y, s, **tt)}</g>')
    lop_nv += f'<g id="nv_{i}" style="display:none">{g}</g>'

canh_js = json.dumps([{k: m[k] for k in ('bd','kt','loi','tu','moc','diem_som','diem_muon','boi_canh')}
                      for m in moc], ensure_ascii=False)

HTML = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf')}}
html,body{{margin:0;background:#000}}
#san{{width:1600px;height:900px;position:relative;overflow:hidden;background:#000}}
#tukhoa{{position:absolute;left:0;right:0;text-align:center;font-family:BVP,sans-serif;
 font-size:62px;color:#f5c518;-webkit-text-stroke:12px #3a2208;paint-order:stroke;top:26px;
 letter-spacing:.5px}}
#moc{{position:absolute;left:0;right:0;text-align:center;top:144px;font-family:BVP,sans-serif;
 font-size:0}}
#moc span{{display:inline-block;background:#15110c;color:#f5c518;border:4px solid #f5c518;
 border-radius:14px;padding:8px 24px;font-size:31px}}
#phude{{position:absolute;left:8%;right:8%;text-align:center;font-family:BVP,sans-serif;
 font-size:43px;color:#fff;-webkit-text-stroke:9px #15110c;paint-order:stroke;top:83%;line-height:1.26}}
.the{{position:absolute;top:290px;width:306px;border:7px solid #fff;border-radius:22px;
 font-family:BVP,sans-serif;text-align:center;color:#fff;padding:12px 0 16px;
 box-shadow:9px 9px 0 #00000055}}
#the_som{{left:40px;background:#d4504f}} #the_muon{{right:40px;background:#3f7fb5}}
.the .n{{font-size:27px;display:block}} .the .d{{font-size:58px;display:block;margin-top:2px}}
#nguon{{position:absolute;left:0;right:0;bottom:16px;text-align:center;font-family:BVP,sans-serif;
 font-size:19px;color:#fff;opacity:.5}}
</style></head><body><div id="san">
<svg id="sv" viewBox="0 0 1600 900" width="1600" height="900">
<g id="may">{lop_bc}{lop_nv}</g>
</svg>
<div id="tukhoa"></div><div id="moc"></div>
<div id="the_som" class="the" style="display:none"><span class="n">CƯỚI SỚM</span><span class="d"></span></div>
<div id="the_muon" class="the" style="display:none"><span class="n">CƯỚI MUỘN</span><span class="d"></span></div>
<div id="phude"></div>
<div id="nguon">Câu chuyện mô phỏng · nhân vật hư cấu</div>
</div>
<script>
const C = {canh_js}, TONG = {TONG};
const Q = i => document.getElementById(i);
let bc_hien = null, nv_hien = -1;

function seek(t){{
  let k = -1;
  for (let i = 0; i < C.length; i++) if (t >= C[i].bd - 0.3 && t < C[i].kt + 0.22) {{ k = i; break; }}
  if (k < 0) {{ for (let i = C.length - 1; i >= 0; i--) if (t >= C[i].bd) {{ k = i; break; }} }}
  if (k < 0) k = 0;
  const c = C[k];

  // --- boi canh: chi doi khi sang canh khac loai
  if (bc_hien !== c.boi_canh) {{
    document.querySelectorAll('[id^=bc_]').forEach(g => g.style.display = 'none');
    const g = Q('bc_' + c.boi_canh); if (g) g.style.display = '';
    bc_hien = c.boi_canh;
  }}
  if (nv_hien !== k) {{
    document.querySelectorAll('[id^=nv_]').forEach(g => g.style.display = 'none');
    const g = Q('nv_' + k); if (g) g.style.display = '';
    nv_hien = k;
  }}

  // --- MAY QUAY khong bao gio dung: vao nhanh roi troi cham + nghieng nhe
  const u = Math.min(1, Math.max(0, (t - c.bd + 0.3) / (c.kt - c.bd + 0.52)));
  const e = 1 - Math.pow(1 - Math.min(1, u * 2.6), 3);          // 0.3-0.6s vao canh
  const huong = (k % 4 < 2) ? 1 : -1;
  const zoom = 1.045 + 0.055 * (1 - e) + 0.022 * u;
  const dx = huong * (34 * (1 - e) - 15 * u);
  const dy = 11 * (1 - e) - 7 * u;
  const xoay = huong * (1.5 * (1 - e) + 0.9 * Math.sin(t * 0.52));
  const rung = Math.sin(t * 9.3) * 0.5 + Math.sin(t * 5.1) * 0.35;
  Q('may').setAttribute('transform',
    `translate(800 450) rotate(${{xoay.toFixed(3)}}) scale(${{zoom.toFixed(4)}}) `
    + `translate(${{(-800 + dx + rung).toFixed(1)}} ${{(-450 + dy).toFixed(1)}})`);

  // --- TU KHOA: bat vao dau cau
  const tk = Q('tukhoa');
  if (c.tu) {{
    const a = Math.min(1, (t - c.bd + 0.26) / 0.3);
    tk.textContent = c.tu;
    tk.style.opacity = a.toFixed(2);
    tk.style.transform = `scale(${{(0.9 + 0.1 * a).toFixed(3)}})`;
  }} else tk.textContent = '';

  // --- NHAN MOC
  const mo = Q('moc');
  mo.innerHTML = c.moc ? '<span>' + c.moc + '</span>' : '';

  // --- THE DIEM hai ben
  for (const [id, v] of [['the_som', c.diem_som], ['the_muon', c.diem_muon]]) {{
    const el = Q(id);
    if (v) {{ el.style.display = ''; el.querySelector('.d').textContent = v; }}
    else el.style.display = 'none';
  }}

  // --- PHU DE: hien dan theo loi dang doc, to vang tu khoa
  const pd = Q('phude');
  const tu = c.loi.split(' ');
  const r = Math.min(1, Math.max(0, (t - c.bd) / Math.max(0.3, c.kt - c.bd)));
  const n = Math.max(1, Math.ceil(tu.length * Math.min(1, r * 1.12 + 0.06)));
  const nhan = (c.tu || '').toLowerCase().replace(/[^a-zà-ỹ0-9, ]/gi, '').split(' ').filter(w => w.length > 1);
  pd.innerHTML = tu.slice(0, n).map(w => {{
    const s = w.toLowerCase().replace(/[.,!?:]/g, '');
    return nhan.some(x => s === x) ? '<span style="color:#f5c518">' + w + '</span>' : w;
  }}).join(' ');
}}
window.seek = seek; window.FPS = 30; window.DAI = TONG; seek(0);
</script></body></html>'''
io.open('phim.html', 'w', encoding='utf-8').write(HTML)
json.dump({'tong': TONG, 'so_canh': len(moc)}, open('thongtin.json', 'w'))
print(f"{len(moc)} canh · dai {TONG} giay ({TONG/60:.1f} phut) · {round(len(HTML)/1024)} KB")
