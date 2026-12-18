# -*- coding: utf-8 -*-
"""Dung phim 'Co dat khong nghe vs Co nghe khong nha' — ban DOC 1080x1920 (TikTok / Shorts)."""
import io, json, math, random, sys
sys.path.insert(0, '.')
import canh, nguoi, hud, hoso, dien, hanhdong, thoigian
from bang import *

KB = json.load(io.open('kichban.json', encoding='utf-8'))
try:
    DAI = json.load(io.open('dodai.json', encoding='utf-8'))
except FileNotFoundError:
    DAI = {}
NGHI = 0.26                      # khoang lang giua hai cau

# ---------------------------------------------------------------- bo cuc
# dao cu ve TRUOC nguoi (nam sau lung): bang den, cua cuon, tam son, xe may, ban
DAO_CU_NEN = {'viet_bang', 'keo_cua', 'quet_son', 'van_oc', 'goi_banh'}

# hanh dong chay MOT LUOT theo tien do cau (con lai lap theo chu ky)
MOT_LUOT = {'xoe_tay', 'quay_nguoi', 'cui_mat', 'nguoc_nhin', 'om_dau', 'chi_tay',
            'keo_cua', 'keo_thung', 'treo_day', 'be_thung', 'xep_hang', 'quet_son',
            'trong_cay', 'voc_nuoc', 'dua_hang', 'dang_tay', 'cam_co', 'dem_tien'}

PHA = 7                       # so tu the sinh cho mot hanh dong

def dat_nguoi(x, y, c, ma=None, mat='thuong', j=0, dx=None, huong=1, **them):
    """Ve mot nguoi. dx = kieu dien xuat trong dien.DIEN -> sinh PHA tu the,
       JS doi tu the theo thoi gian nen nhan vat that su cu dong."""
    if not dx or dx not in dien.DIEN:
        t = hoso.ve_tham_so(ma, mat, **them) if ma else them
        g = nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)
        return (f'<g class="ng" data-x="{x:.0f}" data-y="{y:.0f}" data-p="{j}">{g}</g>')

    ham = dien.DIEN[dx]
    khung = []
    for i in range(PHA):
        pha_p = i / (PHA - 1)
        t = dict(hoso.ve_tham_so(ma, mat, **them)) if ma else dict(them)
        t.update(ham(pha_p))
        dc = dien.dao_cu(dx, x, y, c, pha_p, huong)
        than = nguoi.bong(x, y, c) + nguoi.ve(x, y, c, **t)
        khung.append('<g class="ph" style="display:none">'
                     + ((dc + than) if dx in DAO_CU_NEN else (than + dc))
                     + '</g>')
    lap = 0 if dx in MOT_LUOT else 1
    return (f'<g class="ng" data-x="{x:.0f}" data-y="{y:.0f}" data-p="{j}" '
            f'data-n="{PHA}" data-lap="{lap}">{"".join(khung)}</g>')

def quan_chung(x_tam, rong, y, c, n, seed, hang=3, ten_canh='lang_que'):
    """Dam dong GOM CUM (khong dan deu), hang sau nho hon va cao hon."""
    random.seed(seed)
    g, moi = '', max(1, n // hang)
    for h in range(hang - 1, -1, -1):
        tren, duoi = canh.DAT_DUNG[ten_canh]
        yy = max(tren + 2, min(duoi - 2, y - h * c * 0.19))   # luon trong vung dat
        t = max(0.0, min(1.0, (yy - tren) / max(1.0, duoi - tren)))
        cc = (H * 0.17 + (H * 0.40 - H * 0.17) * t) * 0.78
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

def co_sau(ten_canh, y_chan, k=1.0):
    """Chieu cao nguoi theo DO SAU. Hai nguoi dung canh nhau phai gan bang nhau.
       O duong chan troi nguoi cao 15% khung, o day khung cao 46%."""
    tren, duoi = canh.DAT_DUNG[ten_canh]
    t = max(0.0, min(1.0, (y_chan - tren) / max(1.0, duoi - tren)))
    return (H * 0.17 + (H * 0.40 - H * 0.17) * t) * k

def dung_canh(c, k):
    """Sinh nhom nhan vat cho mot cau, theo bang hanh dong trong hanhdong.HD.
       Tra ve (svg, co_may_quay, tam_x, boi_canh)."""
    hd = hanhdong.HD.get(c['so'])
    bc = (hd[0] if hd and hd[0] else c['canh'])
    ds = hd[1] if hd else []
    dam = c['dam']
    g = ''

    if not ds:                                  # ---- canh khong co nhan vat
        if dam:
            y = chan(bc, 0.36)
            g += quan_chung(W*.50, W*.92, y, co_sau(bc, y), max(dam, 6), 800+k, 3, bc)
        g += thoigian.so_trong_canh(c['chu'], H * 0.115)
        g += thoigian.tien_canh(bc, seed=c['so'])
        return g, 'xa', int(W*.5), bc

    # dam dong lam nen, dung sau nhan vat chinh
    if dam >= 6:
        yq = chan(bc, 0.24)
        g += quan_chung(W*.52, W*.86, yq, co_sau(bc, yq), min(dam, 18), 500+k, 3, bc)

    g += thoigian.vat_dem(bc, c['nam'], chan(bc, 0.30), seed=c['so'])
    mt = thoigian.bieu_cam(c['chu'])          # mat phai hop voi cai dang ke
    n = len(ds)
    ten_co_mat = []
    if n == 1:
        vi_tri = [(W*0.50, 0.52)]
    elif n == 2:
        vi_tri = [(W*0.32, 0.46), (W*0.68, 0.40)]
    else:
        vi_tri = [(W*0.24, 0.50), (W*0.52, 0.42), (W*0.80, 0.36)]

    for i, (ma, dx) in enumerate(ds[:3]):
        x, ph = vi_tri[i]
        y  = chan(bc, ph)
        cc = co_sau(bc, y, 1.04 if n == 1 else 1.0)
        if dx and dx.startswith(('ngoi_', 'van_oc_ngoi')):
            y = y - cc * 0.24          # ngoi tren ghe xe lan, khong dung duoi dat
        canh.kiem_dat(bc, y, f"cau {c['so']} nhan vat {ma}")
        huong = 1 if x <= W*0.5 else -1
        if ma in hoso.HS:
            g += dat_nguoi(x, y, cc, ma, mt, j=i, dx=dx, huong=huong)
            # moi moc nam doi mot thu nhin thay duoc tren nguoi
            g += thoigian.dau_vet(ma, hoso.HS[ma]['phe'], c['nam'], x, y, cc)
            if ma == 'son':        # dep to ong va ba cho — nhac thang trong loi ke
                g += thoigian.dep_to_ong(x, y, cc, 3)
            # bien ten ha theo do cui cua nhan vat, khong treo lo lung
            ten_co_mat.append(hoso.HS[ma]['ten'].upper())
            cui0 = dien.DIEN[dx](0.5).get('cui', 0) if dx in dien.DIEN else 0
            ha = abs(cui0) / 90.0 * cc * 0.30
            g += nguoi.bien_ten(hoso.HS[ma]['ten'], x, y - ha, cc)
        else:
            g += dat_nguoi(x, y, cc, None, j=i, dx=dx, huong=huong,
                           mat=mt, **hanhdong.VAI_PHU[ma])

    g += thoigian.so_trong_canh(c['chu'], H * 0.115)
    g += thoigian.tien_canh(bc, seed=c['so'])
    co = 'vua' if n == 1 else 'xa'   # may tinh, khung rong, thay du boi canh
    if (c.get('the') or '').strip().upper() in ten_co_mat:
        c['the'] = ''
    return g, co, int(vi_tri[0][0] if n == 1 else W*0.5), bc

# ---------------------------------------------------------------- lap canh
moc, canh_js, t = [], [], 0.0
for k, c in enumerate(KB):
    i  = f"c{c['so']:03d}"
    dc = DAI.get(i, max(1.5, len(c['chu'].split()) * 0.30))
    svg, co, tam, bc = dung_canh(c, k)
    canh_js.append(dict(bd=round(t, 3), kt=round(t + dc, 3), canh=bc,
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
  const xd = (c.co === 'xa') ? 540 : (540 + (c.tam - 540) * 0.70);
  const tz = truoc ? (ZOOM[truoc.co] || 1.20) : zd;
  const tx = truoc ? ((truoc.co === 'xa') ? 540 : (540 + (truoc.tam - 540) * 0.70)) : xd;
  const r  = Math.min(1, Math.max(0, (t - c.bd + 0.26) / 0.70));
  const e  = r < .5 ? 4*r*r*r : 1 - Math.pow(-2*r + 2, 3) / 2;
  const zoom = tz + (zd - tz) * e, camx = tx + (xd - tx) * e;
  const camy = 1080 + (c.co === 'gan' ? -26 : (c.co === 'vua' ? -10 : 0));
  Q('may').setAttribute('transform',
    'translate(540 960) scale(' + zoom.toFixed(4) + ') '
    + 'translate(' + (-camx).toFixed(1) + ' ' + (-camy).toFixed(1) + ')');

  // ===== NGUOI CU DONG THAT: doi tu the theo thoi gian =====
  const kp = Q('nv_' + k);
  const dai_cau = Math.max(0.5, c.kt - c.bd);
  if (kp) kp.querySelectorAll('.ng').forEach(g => {
    const x = +g.dataset.x, y = +g.dataset.y, p = +g.dataset.p;
    const n = +(g.dataset.n || 0);

    if (n > 1) {
      // nhan vat CO HANH DONG: chon tu the theo pha
      let u;
      if (g.dataset.lap === '1') {
        // hanh dong lap: mot chu ky 1.25s, di len roi xuong cho muot
        const chu_ky = 1.25;
        const v = ((t - c.bd + p * 0.17) % chu_ky) / chu_ky;
        u = v < 0.5 ? v * 2 : (1 - v) * 2;
      } else {
        // hanh dong mot luot: chay dung mot lan theo tien do cau
        u = Math.min(1, Math.max(0, (t - c.bd) / (dai_cau * 0.78)));
      }
      const i = Math.min(n - 1, Math.max(0, Math.round(u * (n - 1))));
      const ds = g.querySelectorAll('.ph');
      for (let q = 0; q < ds.length; q++)
        ds[q].style.display = (q === i) ? '' : 'none';
      // nguoi dang lam viec thi chi tho nhe, khong nhun nhay
      const tho = 1 + Math.sin(t * 2.0 + p) * 0.006;
      g.setAttribute('transform',
        'translate(' + x + ' ' + y + ') scale(1 ' + tho.toFixed(4) + ') '
        + 'translate(' + (-x) + ' ' + (-y) + ')');
      return;
    }

    // quan chung dung cho: nhun, nghieng, tho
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
 <rect x="0" y="{int(H*0.74)}" width="{W}" height="{int(H*0.26)}" fill="url(#mo)"/>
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
