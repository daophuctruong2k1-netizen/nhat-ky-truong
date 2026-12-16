# -*- coding: utf-8 -*-
"""Dung phim 'Co dat khong nghe vs Co nghe khong nha' — ban ngang 1600x900."""
import io, json, math, random, sys
sys.path.insert(0, '.')
import canh, nguoi, hud, hoso
from bang import *

KB = json.load(io.open('kichban.json', encoding='utf-8'))
try:
    DAI = json.load(io.open('dodai.json', encoding='utf-8'))
except FileNotFoundError:
    DAI = {}
NGHI = 0.26                      # khoang lang giua hai cau

# ---------------------------------------------------------------- bo cuc
def dat_nguoi(x, y, c, ma=None, mat='thuong', j=0, **them):
    """Ve mot nguoi, co kiem tra dung tren dat. ma=None -> nguoi quan chung."""
    t = hoso.ve_tham_so(ma, mat, **them) if ma else them
    g = nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)
    return (f'<g class="ng" data-x="{x:.0f}" data-y="{y:.0f}" data-p="{j}">{g}</g>')

def quan_chung(x_tam, rong, y, c, n, seed, hang=3, ten_canh='lang_que'):
    """Dam dong GOM CUM (khong dan deu), hang sau nho hon va cao hon."""
    random.seed(seed)
    g, moi = '', max(1, n // hang)
    for h in range(hang - 1, -1, -1):
        k  = 1.0 - h * 0.12
        cc, yy = c * k, y - h * c * 0.17
        canh.kiem_dat(ten_canh, yy, f'dam dong hang {h}')
        buoc = rong / max(1, moi)
        x0 = x_tam - rong / 2 + (buoc * .5 if h % 2 else 0)
        for i in range(moi):
            g += dat_nguoi(x0 + i * buoc + random.randint(-14, 14), yy, cc,
                j=h * 10 + i,
                da=random.randint(0, 2), ao=random.randint(0, 9),
                quan=random.randint(0, 2), toc=random.randint(0, 2),
                kieu_toc=random.choice(['ngan','ngan','dai','mu','non','bui']),
                giay=random.randint(0, 2),
                mat=random.choice(['cuoi','cuoi','thuong']),
                hoa_van=random.choice(['','','soc','cham']),
                tay_T=(random.randint(10, 24), 12),
                tay_P=(random.choice([14, 20, 118]), 12))
    return g

# cao do chan theo tung canh (lay tu DAT_DUNG, chua le)
def chan(ten_canh, phan=0.92):
    tren, duoi = canh.DAT_DUNG[ten_canh]
    return tren + (duoi - tren) * phan

def dung_canh(c, k):
    """Sinh nhom nhan vat cho mot cau. Tra ve (svg, co_may_quay, tam_x)."""
    bc, dv, dam = c['canh'], c['dien'], c['dam']
    g = ''
    if dam >= 14:                               # ---- kieu A: canh tap the
        y = chan(bc, 0.26)
        g += quan_chung(700, 800, y, CAO_DAM * .70, dam, 500 + k, 3, bc)
        yb = chan(bc, 0.46)
        g += dat_nguoi(1545, yb, H * .44, j=99, da=0, ao=1, quan=0, toc=0,
                       kieu_toc='ngan', mat='cuoi', hoa_van='soc',
                       tay_T=(16, 10), tay_P=(16, 10))
        return g, 'xa', 800
    if len(dv) >= 2:                            # ---- kieu C: hai nguoi can canh
        if dam: g += quan_chung(1235, 360, chan(bc, .12), CAO_DAM * .44, dam, 600 + k, 2, bc)
        for i, ma in enumerate(dv[:2]):
            x  = (520, 900)[i]
            y  = chan(bc, (0.44, 0.33)[i])
            cc = CAO_CHINH * (0.76, 0.66)[i]
            g += dat_nguoi(x, y, cc, ma, 'thuong', j=i)
            g += nguoi.bien_ten(hoso.HS[ma]['ten'], x, y, cc)
        return g, 'vua', 720
    if len(dv) == 1:                            # ---- mot nhan vat + nhom nho
        ma = dv[0]
        if dam: g += quan_chung(1250, 370, chan(bc, .13), CAO_DAM * .45, dam, 700 + k, 2, bc)
        x, y, cc = 520, chan(bc, 0.42), CAO_CHINH * 0.82
        g += dat_nguoi(x, y, cc, ma, 'thuong', j=0)   # ten da nam o the goc trai
        return g, 'vua', 700
    # ---- khong ai co ten: dam dong vua, canh rong
    g += quan_chung(800, 940, chan(bc, 0.24), CAO_DAM * .60, max(dam, 6), 800 + k, 3, bc)
    return g, 'xa', 800

# ---------------------------------------------------------------- lap canh
moc, canh_js, t = [], [], 0.0
for k, c in enumerate(KB):
    i  = f"c{c['so']:03d}"
    dc = DAI.get(i, max(1.5, len(c['chu'].split()) * 0.30))
    svg, co, tam = dung_canh(c, k)
    canh_js.append(dict(bd=round(t, 3), kt=round(t + dc, 3), canh=c['canh'],
                        co=co, tam=tam, nam=c['nam'], chuong=c['chuong'],
                        diem=c['diem'], chu=c['chu'], the=c['the'],
                        hoi=c['cau_hoi']))
    moc.append(f'<g id="nv_{k}" style="display:none">{svg}</g>')
    t += dc + NGHI
TONG = round(t, 2)

boi_canh = ''.join(f'<g id="bc_{n}" style="display:none">{f()}</g>'
                   for n, f in canh.CANH.items())

# ---------------------------------------------------------------- trang HTML
JS = """
const C = CANH_JS, TONG = TONG_GIAY;
const Q = i => document.getElementById(i);
let bc_hien = null, nv_hien = -1;

function esc(s){ return s.replace(/&/g,'&amp;').replace(/</g,'&lt;'); }

function seek(t){
  let k = -1;
  for (let i = 0; i < C.length; i++) if (t >= C[i].bd - 0.26 && t < C[i].kt + 0.20) { k = i; break; }
  if (k < 0) { for (let i = C.length - 1; i >= 0; i--) if (t >= C[i].bd) { k = i; break; } }
  if (k < 0) k = 0;
  const c = C[k], truoc = k > 0 ? C[k-1] : null;

  if (bc_hien !== c.canh) {
    document.querySelectorAll('[id^=bc_]').forEach(g => g.style.display = 'none');
    const g = Q('bc_' + c.canh); if (g) g.style.display = '';
    bc_hien = c.canh;
  }
  if (nv_hien !== k) {
    document.querySelectorAll('[id^=nv_]').forEach(g => g.style.display = 'none');
    const g = Q('nv_' + k); if (g) g.style.display = '';
    nv_hien = k;
    Q('lop_chu').innerHTML = HUD(c);
  }

  // ===== MAY QUAY: dung yen trong cau, chuyen muot 0.7s khi sang cau moi =====
  const ZOOM = { xa: 1.03, vua: 1.12, gan: 1.30 };
  const zd = ZOOM[c.co] || 1.20;
  const xd = (c.co === 'xa') ? 800 : (800 + (c.tam - 800) * 0.70);
  const tz = truoc ? (ZOOM[truoc.co] || 1.20) : zd;
  const tx = truoc ? ((truoc.co === 'xa') ? 800 : (800 + (truoc.tam - 800) * 0.70)) : xd;
  const r  = Math.min(1, Math.max(0, (t - c.bd + 0.26) / 0.70));
  const e  = r < .5 ? 4*r*r*r : 1 - Math.pow(-2*r + 2, 3) / 2;
  const zoom = tz + (zd - tz) * e, camx = tx + (xd - tx) * e;
  const camy = 404 + (c.co === 'gan' ? -26 : (c.co === 'vua' ? -10 : 0));
  Q('may').setAttribute('transform',
    'translate(800 450) scale(' + zoom.toFixed(4) + ') '
    + 'translate(' + (-camx).toFixed(1) + ' ' + (-camy).toFixed(1) + ')');

  // ===== NGUOI TU CU DONG: nhun, nghieng, tho =====
  const kp = Q('nv_' + k);
  if (kp) kp.querySelectorAll('.ng').forEach(g => {
    const x = +g.dataset.x, y = +g.dataset.y, p = +g.dataset.p;
    const f = t * 2.1 + p * 1.9;
    const nhun = Math.sin(f) * 3.2 + Math.sin(f * 2.3) * 1.4;
    const ngh  = Math.sin(f * 0.72 + p) * 1.3;
    const tho  = 1 + Math.sin(f * 1.05) * 0.011;
    g.setAttribute('transform',
      'translate(' + x + ' ' + y + ') rotate(' + ngh.toFixed(3) + ') '
      + 'scale(1 ' + tho.toFixed(4) + ') '
      + 'translate(' + (-x) + ' ' + (-y + nhun).toFixed(2) + ')');
  });

  // ===== CHU: hien dan trong 0.3s dau cau =====
  const hc = Math.min(1, Math.max(0, (t - c.bd) / 0.30));
  Q('lop_chu').setAttribute('opacity', hc.toFixed(3));
}
window.seek = seek; window.TONG = TONG;
"""

def js_hud():
    """Ham JS sinh HUD cho tung cau — chay trong trinh duyet."""
    return """
function HUD(c){
  let s = '';
  if (c.nam > 0) s += DONG_HO(c.nam, c.chuong);
  if (c.diem)    s += BANG_DIEM(c.diem[0], c.diem[1]);
  if (c.the)     s += THE(c.the);
  s += PHU_DE(c.chu, c.hoi);
  return s;
}"""

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Que vs Pho</title>
<style>
@font-face{{font-family:BVP;src:url("../fonts/BeVietnamPro-Black.ttf")}}
html,body{{margin:0;background:#000}}
#san{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
</style></head><body><div id="san">
<svg id="khung" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
 <g id="may">{boi_canh}<g id="moi">{''.join(moc)}</g></g>
 <defs><linearGradient id="mo" x1="0" y1="0" x2="0" y2="1">
   <stop offset="0" stop-color="#17120C" stop-opacity="0"/>
   <stop offset="0.45" stop-color="#17120C" stop-opacity=".30"/>
   <stop offset="1" stop-color="#17120C" stop-opacity=".60"/></linearGradient></defs>
 <rect x="0" y="672" width="1600" height="228" fill="url(#mo)"/>
 <g id="lop_chu"></g>
</svg></div>
<script>
{js_hud()}
{hud.JS_HUD}
{JS.replace('CANH_JS', json.dumps(canh_js, ensure_ascii=False)).replace('TONG_GIAY', str(TONG))}
</script></body></html>"""

io.open('phim.html', 'w', encoding='utf-8').write(html)
print(f'{len(KB)} canh | {TONG:.1f} giay = {TONG/60:.2f} phut | '
      f'{len(html)/1024/1024:.1f} MB')
print('do dai that:', 'CO' if DAI else 'CHUA (dung uoc luong)')
