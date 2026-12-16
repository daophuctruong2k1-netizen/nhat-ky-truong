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

CHO = [(300, .20), (900, .05), (1340, .16), (640, .26), (1100, .02)]

# ---- moc thoi gian ----
moc, t = [], 0.6
for c in D['canh']:
    d = DAI[c['id']]
    dv_ = c.get("dien") or []
    if dv_:
        xs_ = [K.diem(CHO[j % len(CHO)][0], CHO[j % len(CHO)][1])[0] for j in range(len(dv_[:3]))]
        tam_ = sum(xs_) / len(xs_)
    else:
        tam_ = 800
    moc.append({'bd': round(t, 3), 'kt': round(t + d, 3), 'tam': round(tam_), **c})
    t += d + NGHI
TONG = round(t + 0.9, 2)

# ---- sinh cac lop ----
lop_bc = ''.join(f'<g id="bc_{k}" style="display:none">{f(0)}</g>' for k, f in BC.BOI_CANH.items())

# ===== NHAN VAT DIEN XUAT: moi cau mot khung dung voi loi, 6 pha tu cu dong =====
import dien
PHA = 6

lop_nv = ''
for i, m in enumerate(moc):
    dv = m.get('dien') or []
    dam = m.get('dam') or 0
    # --- dam dong ve 1 lop (JS lam cho nhun), nhan vat chinh ve 6 pha ---
    nen = ''
    if dam:
        if dam >= 20:          # hai phe: 10 ben trai, 10 ben phai
            nen += dien.dam_dong(dam // 2, 60, 700, 712, .44,
                                 ['#4a7fa8','#6f9ec4','#c98a9a','#d9822b'], 0,
                                 nhan='10 NGƯỜI CƯỚI SỚM', mau_nhan='#d4504f')
            nen += dien.dam_dong(dam - dam // 2, 900, 1540, 712, .44,
                                 ['#3f8560','#5fa882','#333a47','#7b6ea8'], 7,
                                 nhan='10 NGƯỜI CƯỚI MUỘN', mau_nhan='#3f7fb5')
        else:
            nen += dien.dam_dong(dam, 120, 1480, 718, .47, ['#b08858','#8a9bb0','#c08a7a','#7f9a72'], 3)
    pha_html = []
    for ph in range(PHA):
        p = ph / PHA
        g = ''
        BD = m['boi_canh'] == 'bang_diem'
        for j, (ma, hd) in enumerate(dv[:3]):
            if BD:                      # man cham diem: dung han hai mep, to ro, co ten
                x, y, s = (232, 742, 1.26) if j == 0 else (1368, 742, 1.26)
            else:
                xs, z = CHO[j % len(CHO)]
                x, y = K.diem(xs, z)
                s = (1 - z * .74) * 1.16
            tt = dien.DIEN.get(hd, dien.DIEN['dung'])(p + j * .3)
            tt.pop('khuyu_P2', None)
            TRUOC = ('be_con', 'ru_con', 'nang_ly', 'ky_giay', 'kem_con')  # cam tren tay
            g += (f'<g class="dv" data-j="{j}" data-hd="{hd}">'
                  + K.bong(x, y + 3, 58 * s)
                  + ('' if hd in TRUOC else dien.dao_cu(hd, x, y, s, p))
                  + hoso.voan(DAN[ma], x, y, s)
                  + hoso.ve(DAN[ma], x, y, s, **tt)
                  + (dien.dao_cu(hd, x, y, s, p) if hd in TRUOC else '')
                  + dien.bang_ten(DAN[ma].get('ten', ''), x, y, s, DAN[ma].get('ao', '#1d2733'))
                  + (dien.bien_phe('PHE CƯỚI SỚM' if j == 0 else 'PHE CƯỚI MUỘN', x, y,
                                   '#d4504f' if j == 0 else '#3f7fb5') if BD else '')
                  + '</g>')
        pha_html.append(f'<g class="ph" style="display:{"" if ph == 0 else "none"}">{g}</g>')
    bong = ''
    lop_nv += (f'<g id="nv_{i}" style="display:none">'
               f'<g class="ng" data-x="800" data-y="700" data-p="{i%5}">{nen}</g>'
               f'{bong}{"".join(pha_html)}</g>')

canh_js = json.dumps([{k: m[k] for k in ('bd','kt','loi','tu','moc','diem_som','diem_muon','boi_canh','co','tam')}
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
<g id="may"><g id="cu" opacity="0"></g><g id="moi">{lop_bc}{lop_nv}</g></g>
</svg>
<svg id="bui" viewBox="0 0 1600 900" width="1600" height="900"
 style="position:absolute;inset:0;pointer-events:none"></svg>
<div id="sang" style="position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none"></div>
<div id="tukhoa"></div><div id="moc"></div>
<svg id="bieudo" viewBox="0 0 1600 900" width="1600" height="900"
 style="position:absolute;inset:0;pointer-events:none;display:none">
 <rect x="556" y="236" width="488" height="492" rx="16" fill="#ffffff" opacity=".62"
  stroke="#9fb8cc" stroke-width="4"/>
 <g id="thang"></g>
 <rect id="c_som"  x="628" width="132" rx="8" fill="#d4504f" stroke="#1d2733" stroke-width="6"/>
 <rect id="c_muon" x="840" width="132" rx="8" fill="#3f7fb5" stroke="#1d2733" stroke-width="6"/>
 <rect x="604" y="640" width="180" height="36" rx="18" fill="#d4504f" stroke="#fff" stroke-width="4"/>
 <text x="694" y="666" text-anchor="middle" font-family="BVP,sans-serif" font-size="23"
  fill="#fff">CƯỚI SỚM</text>
 <rect x="816" y="640" width="180" height="36" rx="18" fill="#3f7fb5" stroke="#fff" stroke-width="4"/>
 <text x="906" y="666" text-anchor="middle" font-family="BVP,sans-serif" font-size="23"
  fill="#fff">CƯỚI MUỘN</text>
 <text id="s_som"  x="694" text-anchor="middle" font-family="BVP,sans-serif" font-size="54"
  fill="#fff" stroke="#1d2733" stroke-width="9" paint-order="stroke"></text>
 <text id="s_muon" x="906" text-anchor="middle" font-family="BVP,sans-serif" font-size="54"
  fill="#fff" stroke="#1d2733" stroke-width="9" paint-order="stroke"></text>
</svg>
<div id="phude"></div>
<div id="nguon">Câu chuyện mô phỏng · nhân vật hư cấu</div>
</div>
<script>
const C = {canh_js}, TONG = {TONG};
const DAY = 632, CAO = 348;   // chan va chieu cao thang do
const Q = i => document.getElementById(i);
let bc_hien = null, nv_hien = -1;

function seek(t){{
  let k = -1;
  for (let i = 0; i < C.length; i++) if (t >= C[i].bd - 0.3 && t < C[i].kt + 0.22) {{ k = i; break; }}
  if (k < 0) {{ for (let i = C.length - 1; i >= 0; i--) if (t >= C[i].bd) {{ k = i; break; }} }}
  if (k < 0) k = 0;
  const c = C[k];
  const truoc = k > 0 ? C[k-1] : null;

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
  // nhan vat tu cu dong: doi pha 8 hinh/giay nhu hoat hinh ve tay
  const kp = Q('nv_' + k);
  if (kp) {{
    const ph = kp.querySelectorAll(':scope > .ph');
    const sel = Math.floor(t * 8) % ph.length;
    ph.forEach((g, n) => g.style.display = (n === sel) ? '' : 'none');
    // ... va DI CHUYEN that trong khung, khong dung mot cho
    const dc = Math.max(0.6, c.kt - c.bd);
    const w  = Math.min(1, Math.max(0, (t - c.bd) / dc));
    kp.querySelectorAll('.dv').forEach(g => {{
      const j = +g.dataset.j, hd = g.dataset.hd;
      const xa = (c.boi_canh === 'bang_diem') ? 0
               : (hd === 'buoc_di' || hd === 'keo_vali' || hd === 'nam_tay') ? 430
               : (hd === 'cai_nhau' || hd === 'om_nhau') ? 110
               : (hd === 'ngoi_guc' || hd === 'ky_giay' || hd === 'lam_viec') ? 48 : 215;
      const chieu = (j % 2) ? -1 : 1;
      const dix = chieu * xa * (w - 0.5) + Math.sin(t * 0.8 + j) * 3;
      const diy = Math.abs(Math.sin(t * 3.4 + j * 1.3)) * -4 + Math.sin(w * 3.14) * 5;
      g.setAttribute('transform', `translate(${{dix.toFixed(1)}} ${{diy.toFixed(1)}})`);
    }});
  }}

  // ===== MAY QUAY CO CHU DICH: dung yen trong cau, chuyen muot khi doi co canh =====
  const ZOOM = {{ xa: 1.06, vua: 1.30, gan: 1.62 }};
  if (c.boi_canh === 'bang_diem') {{ }}   // man cham diem: luon co 'xa', dung yen
  const zdich = ZOOM[c.co] || 1.22;
  const xdich = (c.co === 'xa') ? 800 : (800 + (c.tam - 800) * 0.72);
  // co va tam cua cau TRUOC -> chuyen muot sang cau nay trong 0.7s dau
  const tz = truoc ? (ZOOM[truoc.co] || 1.22) : zdich;
  const tx = truoc ? ((truoc.co === 'xa') ? 800 : (800 + (truoc.tam - 800) * 0.72)) : xdich;
  const rc = Math.min(1, Math.max(0, (t - c.bd + 0.3) / 0.70));
  const ec = rc < .5 ? 4*rc*rc*rc : 1 - Math.pow(-2*rc + 2, 3) / 2;       // vao - ra deu muot
  const zoom = tz + (zdich - tz) * ec;
  const camx = tx + (xdich - tx) * ec;
  // chi troi RAT nhe trong cau de khung khong chet han (3% chieu rong)
  const u2 = Math.min(1, Math.max(0, (t - c.bd) / Math.max(0.6, c.kt - c.bd)));
  const troi = 0;  // may quay DUNG YEN han trong moi cau (anh Truong 16/12)

  const camy = 450 + (c.co === 'gan' ? -46 : (c.co === 'vua' ? -18 : 0));
  Q('may').setAttribute('transform',
    `translate(800 450) scale(${{zoom.toFixed(4)}}) `
    + `translate(${{(-camx + troi).toFixed(1)}} ${{(-camy).toFixed(1)}})`);

  // ===== NHAN VAT CU DONG: nhun, lac, do nguoi =====
  document.querySelectorAll('#moi .ng').forEach(g => {{
    if (g.closest('[id^=nv_]').style.display === 'none') return;
    const x = +g.dataset.x, y = +g.dataset.y, p = +g.dataset.p;
    const f = t * 2.15 + p * 1.9;
    const nhun = Math.sin(f) * 3.4 + Math.sin(f * 2.3) * 1.5;
    const nghieng = Math.sin(f * 0.72 + p) * 1.35;
    const tho = 1 + Math.sin(f * 1.05) * 0.011;
    g.setAttribute('transform',
      `translate(${{x}} ${{y}}) rotate(${{nghieng.toFixed(3)}}) scale(1 ${{tho.toFixed(4)}}) `
      + `translate(${{-x}} ${{(-y + nhun).toFixed(2)}})`);
  }});

  // ===== CHUYEN CANH MEM: canh vua doi thi lam mo chong 0.4s =====
  const sg = Q('sang');
  if (truoc && truoc.boi_canh !== c.boi_canh) {{
    const r = (t - c.bd + 0.3) / 0.42;
    sg.style.opacity = (r > 0 && r < 1) ? (0.62 * (1 - Math.abs(r * 2 - 1))).toFixed(3) : 0;
  }} else sg.style.opacity = 0;

  const tk = Q('tukhoa');
  if (c.tu) {{
    const a = Math.min(1, (t - c.bd + 0.26) / 0.3);
    tk.textContent = c.tu;
    tk.style.opacity = a.toFixed(2);
    const n = 1 + 0.016 * Math.sin(t * 3.6);
    tk.style.transform = `scale(${{((0.88 + 0.12 * a) * n).toFixed(4)}})`;
  }} else tk.textContent = '';

  Q('moc').innerHTML = c.moc ? '<span>' + c.moc + '</span>' : '';

  // ===== BIEU DO COT: thang do that, cot chay tu diem cu sang diem moi =====
  const bd = Q('bieudo');
  if (c.diem_som && c.diem_muon) {{
    bd.style.display = '';
    if (!Q('thang').childNodes.length) {{
      let h = '';
      for (let v = 0; v <= 80; v += 20) {{
        const yy = DAY - v * CAO / 100;
        h += `<line x1="600" y1="${{yy}}" x2="1004" y2="${{yy}}" stroke="#9fb3c4" stroke-width="3"`
           + ` stroke-dasharray="10 8"/>`
           + `<text x="586" y="${{yy + 9}}" text-anchor="end" font-family="BVP,sans-serif"`
           + ` font-size="22" fill="#5d7488">${{v}}</text>`;
      }}
      h += `<line x1="600" y1="${{DAY}}" x2="1004" y2="${{DAY}}" stroke="#1d2733" stroke-width="6"/>`;
      Q('thang').innerHTML = h;
    }}
    // tim diem o moc truoc de cot CHAY chu khong nhay
    let cu_s = c.diem_som, cu_m = c.diem_muon;
    for (let i = k - 1; i >= 0; i--) {{
      if (C[i].diem_som && C[i].diem_som !== c.diem_som) {{ cu_s = C[i].diem_som; cu_m = C[i].diem_muon; break; }}
      if (C[i].diem_som && i === 0) break;
    }}
    const r2 = Math.min(1, Math.max(0, (t - c.bd) / 0.85));
    const e2 = 1 - Math.pow(1 - r2, 3);
    const vs = (+cu_s) + ((+c.diem_som) - (+cu_s)) * e2;
    const vm = (+cu_m) + ((+c.diem_muon) - (+cu_m)) * e2;
    for (const [idc, ids, v] of [['c_som', 's_som', vs], ['c_muon', 's_muon', vm]]) {{
      const hh = v * CAO / 100;
      Q(idc).setAttribute('y', (DAY - hh).toFixed(1));
      Q(idc).setAttribute('height', hh.toFixed(1));
      Q(ids).setAttribute('y', (DAY - hh - 18).toFixed(1));
      Q(ids).textContent = Math.round(v);
    }}
  }} else bd.style.display = 'none';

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
(function(){{ const s = Q('bui'); let h = '';
   for (let i = 0; i < 54; i++) h += '<circle r="' + (2 + (i % 4) * 1.7) + '" fill="#ffffff" opacity=".4"/>';
   s.innerHTML = h; }})();
const BUI = [...Q('bui').children];
function veBui(t){{ BUI.forEach(function(o, i){{
  o.setAttribute('cx', ((i * 211 + t * (11 + i % 7 * 6)) % 1700 - 50).toFixed(1));
  o.setAttribute('cy', ((i * 149 + t * (7 + i % 5 * 5)) % 1000 - 50).toFixed(1));
  o.setAttribute('opacity', (0.16 + 0.3 * (0.5 + 0.5 * Math.sin(t * 1.7 + i))).toFixed(3));
}}); }}
const _s = seek;
function seek2(t){{ _s(t); veBui(t); }}
window.seek = seek2; window.FPS = 30; window.DAI = TONG; seek(0);
</script></body></html>'''
io.open('phim.html', 'w', encoding='utf-8').write(HTML)
json.dump({'tong': TONG, 'so_canh': len(moc)}, open('thongtin.json', 'w'))
print(f"{len(moc)} canh · dai {TONG} giay ({TONG/60:.1f} phut) · {round(len(HTML)/1024)} KB")
