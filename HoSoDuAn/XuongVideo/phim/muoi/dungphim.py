# -*- coding: utf-8 -*-
"""Doc kichban.json + dodai.json -> sinh phim.html tu chua.
Lan sau doi kich ban la xong, khong phai sua tay.
"""
import json, os, io
import thuvien as T

D = os.path.dirname(os.path.abspath(__file__))
kb = json.load(open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
dai = json.load(open(os.path.join(D, 'dodai.json'), encoding='utf-8'))

NGHI = 0.34        # giay nghi giua hai cau
DAU = 0.7          # giay im lang dau phim
FPS = 30

# ---- tinh moc thoi gian tung canh tu DO DAI THAT cua file giong ----
moc = []
t = DAU
for c in kb['canh']:
    d = dai[c['id']]
    moc.append({'id': c['id'], 'bd': round(t, 3), 'kt': round(t + d, 3),
                'tu': c['tu'], 'loi': c['loi'], 'canh': c['canh']})
    t += d + NGHI
TONG = round(t + 0.5, 2)

# ================================================================ dao cu moi canh
# moi canh: (svg dao cu, x nhan vat, scale nhan vat, tu the tay, vat cam tay)
NET = T.NET

def canh_svg(ten):
    """(svg_nen_canh, x_nv, scale_nv, tuthe, svg_de_len_nv).
    He toa do: chan troi y=380, dat tu y=470. Nhan vat dung chan o y=500.
    Dao cu dat quanh y=470..540 cho dung mat dat."""
    chung = (T.phong_canh_bien(1) + T.hang_go_muoi(492)
             + T.may(250, 120, 1.0) + T.may(900, 86, .78) + T.may(1620, 196, .62))

    if ten == 'ruong_nang':
        return (chung + T.mattroi(1340, 128, 62, gat=True),
                1220, 0.31, 'che_nang', '')
    if ten == 'dong_muoi':
        return (chung + T.mattroi(1380, 120, 52)
                + T.dong_muoi_bat(960, 484, 1.2) + T.dong_muoi_bat(1270, 502, .82),
                520, 0.32, 'chi_tay', '')
    if ten == 'o_ruong':
        return (chung + T.mattroi(1430, 112, 46),
                170, 0.30, 'khoanh_tay', '')
    if ten == 'gio':
        return (chung + T.mattroi(1390, 118, 50)
                + T.cay_dua(1460, 460, .78) + T.gio_thoi(700, 286, 1.15),
                320, 0.31, 'giu_non', '')
    if ten == 'cong_nuoc':
        return (chung + T.mattroi(1420, 124, 46)
                + T.cong_nuoc(1120, 333, 1.0),
                520, 0.31, 'chi_tay', '')
    if ten == 'cao_muoi':
        return (chung + T.mattroi(1370, 120, 56, gat=True) + T.dong_muoi_bat(1250, 494, .78),
                600, 0.36, 'cam_cao', T.cai_cao(706, 338, -22, 1.55))
    if ten == 'ganh':
        return (chung + T.mattroi(1400, 122, 48)
                + T.dong_muoi_bat(1290, 492, .86),
                660, 0.36, 'ganh', T.don_ganh(636, 325, .5, -5))
    if ten == 'can_mat':
        return (T.phong_canh_bien(0) + T.hang_go_muoi(492) + T.mattroi(1330, 126, 68, gat=True),
                700, .95, 'met', '')
    if ten == 'thuong_lai':
        return (chung + T.mattroi(1420, 124, 46)
                + T.dong_muoi_bat(800, 502, .78) + T.tien(1190, 270, 1.05),
                480, 0.33, 'xoe_tay', '')
    if ten == 'bao_nhap':
        return (chung + T.mattroi(1430, 118, 44)
                + T.bao_muoi(1060, 507, 1.05, 'NHẬP') + T.bao_muoi(1320, 518, .86, 'NHẬP'),
                520, 0.32, 'chi_tay', '')
    if ten == 'bang_disan':
        return (chung + T.mattroi(1440, 112, 44)
                + T.tam_bang(1130, 265, 1.05, 'DI SẢN'),
                600, 0.33, 'gio_tay', '')
    if ten == 'lo_spa':
        return (chung + T.mattroi(1430, 118, 44)
                + T.lo_spa(1070, 440, 1.25) + T.lo_spa(1280, 458, .95) + T.dong_muoi_bat(800, 505, .7),
                540, 0.32, 'chi_tay', '')
    if ten == 'le_hoi':
        return (chung + T.mattroi(1410, 118, 50)
                + T.co_hoi(1120, 455, .96) + T.co_hoi(1370, 466, .78)
                + T.dong_muoi_bat(760, 502, .86),
                440, 0.32, 'gio_tay', '')
    return (chung, 800, 0.34, 'dung', '')


# ================================================================ nhan vat co khop
NHANVAT = '''
<g id="nv">
  <g id="chanT" transform="translate(-32 -186)">
    <rect x="-25" y="0" width="50" height="104" rx="23" fill="#3f6fa8" stroke="#15110c" stroke-width="7"/>
    <g id="ongT" transform="translate(0 100)">
      <rect x="-24" y="0" width="48" height="92" rx="22" fill="#3f6fa8" stroke="#15110c" stroke-width="7"/>
      <ellipse cx="2" cy="98" rx="34" ry="16" fill="#4a3526" stroke="#15110c" stroke-width="7"/>
    </g>
  </g>
  <g id="chanP" transform="translate(32 -186)">
    <rect x="-25" y="0" width="50" height="104" rx="23" fill="#4a7cb8" stroke="#15110c" stroke-width="7"/>
    <g id="ongP" transform="translate(0 100)">
      <rect x="-24" y="0" width="48" height="92" rx="22" fill="#4a7cb8" stroke="#15110c" stroke-width="7"/>
      <ellipse cx="2" cy="98" rx="34" ry="16" fill="#5b4230" stroke="#15110c" stroke-width="7"/>
    </g>
  </g>
  <g id="than" transform="translate(0 -170)">
    <g id="tayT" transform="translate(-80 -152)">
      <rect x="-18" y="-14" width="36" height="88" rx="17" fill="#2f8f6b" stroke="#15110c" stroke-width="7"/>
      <g id="cangT" transform="translate(0 72)">
        <rect x="-17" y="-10" width="34" height="80" rx="16" fill="#2f8f6b" stroke="#15110c" stroke-width="7"/>
        <circle id="banT" cx="0" cy="76" r="23" fill="#f0c097" stroke="#15110c" stroke-width="7"/>
      </g>
    </g>
    <path d="M-60 -160 Q0 -180 60 -160 L70 -26 Q0 -2 -70 -26 Z"
          fill="#34a37a" stroke="#15110c" stroke-width="8" stroke-linejoin="round"/>
    <path d="M-30 -172 L0 -132 L30 -172" fill="#2b8766" stroke="#15110c" stroke-width="7" stroke-linejoin="round"/>
    <path d="M0 -130 L0 -28" fill="none" stroke="#15110c" stroke-width="5" stroke-linecap="round" opacity=".55"/>
    <path d="M32 -112 h28 v26 h-28 z" fill="none" stroke="#15110c" stroke-width="5" stroke-linejoin="round" opacity=".6"/>
    <g id="tayP" transform="translate(80 -152)">
      <rect x="-18" y="-14" width="36" height="88" rx="17" fill="#3cb489" stroke="#15110c" stroke-width="7"/>
      <g id="cangP" transform="translate(0 72)">
        <rect x="-17" y="-10" width="34" height="80" rx="16" fill="#3cb489" stroke="#15110c" stroke-width="7"/>
        <circle id="banP" cx="0" cy="76" r="23" fill="#ffd4ab" stroke="#15110c" stroke-width="7"/>
      </g>
    </g>
    <g id="dau" transform="translate(0 -178)">
      <rect x="-15" y="-6" width="30" height="30" fill="#f3c9a0" stroke="#15110c" stroke-width="7"/>
      <circle cx="-76" cy="-44" r="16" fill="#f0c097" stroke="#15110c" stroke-width="7"/>
      <circle cx="76" cy="-44" r="16" fill="#f0c097" stroke="#15110c" stroke-width="7"/>
      <ellipse cx="0" cy="-52" rx="74" ry="72" fill="#ffd4ab" stroke="#15110c" stroke-width="8"/>
      <path d="M-78 -62 Q-84 -126 -14 -140 Q62 -148 78 -86
               Q74 -112 36 -116 Q10 -94 -22 -100 Q-54 -102 -62 -72 Z"
            fill="#2a1d14" stroke="#15110c" stroke-width="7" stroke-linejoin="round"/>
      <path d="M-20 -138 q10 -26 30 -18 q-14 4 -16 20 z" fill="#2a1d14" stroke="#15110c" stroke-width="6"/>
      <g id="may">
        <path d="M-52 -82 q20 -14 40 -4" fill="none" stroke="#2a1d14" stroke-width="9" stroke-linecap="round"/>
        <path d="M13 -89 q20 -11 40 3" fill="none" stroke="#2a1d14" stroke-width="9" stroke-linecap="round"/>
      </g>
      <g id="mat">
        <ellipse cx="-29" cy="-50" rx="18.5" ry="23" fill="#f4f2ea" stroke="#15110c" stroke-width="6"/>
        <ellipse cx="31" cy="-50" rx="18.5" ry="23" fill="#f4f2ea" stroke="#15110c" stroke-width="6"/>
        <ellipse id="matT" cx="-27" cy="-47" rx="12.5" ry="16" fill="#241a12"/>
        <ellipse id="matP" cx="33" cy="-47" rx="12.5" ry="16" fill="#241a12"/>
        <circle cx="-33" cy="-56" r="5.8" fill="#f7fbff"/>
        <circle cx="29"  cy="-53" r="4.9" fill="#f7fbff"/>
        <circle cx="-23" cy="-40" r="2.6" fill="#fff" opacity=".45"/>
        <circle cx="39"  cy="-42" r="2.1" fill="#fff" opacity=".4"/>
        <path d="M-50 -66 q19 -10 38 -2" fill="none" stroke="#15110c" stroke-width="6" stroke-linecap="round"/>
        <path d="M17 -69 q19 -8 38 2" fill="none" stroke="#15110c" stroke-width="5" stroke-linecap="round"/>
      </g>
      <g id="matnham" opacity="0">
        <path d="M-50 -46 q19 -16 38 0" fill="none" stroke="#15110c" stroke-width="8" stroke-linecap="round"/>
        <path d="M16 -46 q19 -16 38 0" fill="none" stroke="#15110c" stroke-width="8" stroke-linecap="round"/>
      </g>
      <path d="M0 -34 q7 6 -2 9" fill="none" stroke="#c98a5e" stroke-width="5" stroke-linecap="round"/>
      <ellipse cx="-54" cy="-20" rx="19" ry="12" fill="#ff8e8e" opacity=".55"/>
      <ellipse cx="56"  cy="-20" rx="19" ry="12" fill="#ff8e8e" opacity=".55"/>
      <g id="mieng">
        <path class="kh" id="kh_A" d="M-22 -16 q22 16 44 -2" fill="none" stroke="#15110c" stroke-width="8"
              stroke-linecap="round" transform="translate(-11 0)"/>
        <ellipse class="kh" id="kh_B" cx="0" cy="-8" rx="17" ry="11" fill="#9e3a3a" stroke="#15110c" stroke-width="7"/>
        <ellipse class="kh" id="kh_C" cx="0" cy="-6" rx="22" ry="18" fill="#9e3a3a" stroke="#15110c" stroke-width="7"/>
        <g class="kh" id="kh_D">
          <ellipse cx="0" cy="-2" rx="25" ry="27" fill="#8c2f2f" stroke="#15110c" stroke-width="7"/>
          <ellipse cx="0" cy="14" rx="15" ry="9" fill="#e2726f"/>
        </g>
        <rect class="kh" id="kh_E" x="-26" y="-14" width="52" height="16" rx="8" fill="#9e3a3a" stroke="#15110c" stroke-width="7"/>
        <g class="kh" id="kh_F">
          <path d="M-32 -16 q32 34 64 0 z" fill="#8c2f2f" stroke="#15110c" stroke-width="7" stroke-linejoin="round"/>
          <path d="M-26 -14 h52 v9 h-52 z" fill="#fffdf7"/>
        </g>
      </g>
    </g>
  </g>
  <!-- vat cam tay phai, gan theo ban tay -->
  <g id="vatcam" opacity="0"></g>
</g>'''

# ================================================================ sinh HTML
canh_html = []
tren_html = []
for i, m in enumerate(moc):
    svg, xnv, snv, tuthe, truoc = canh_svg(m['canh'])
    canh_html.append(f'''<g class="canh" id="canh{i}" style="opacity:0">
    {T.nen_bien()}
    {svg}
  </g>''')
    tren_html.append(f'<g class="tren" id="tren{i}" style="opacity:0">{truoc}</g>')

canh_js = ',\n '.join(
    "{{bd:{bd},kt:{kt},tu:{tu},loi:{loi},x:{x},s:{s},tt:{tt}}}".format(
        bd=m['bd'], kt=m['kt'], tu=json.dumps(m['tu'], ensure_ascii=False),
        loi=json.dumps(m['loi'], ensure_ascii=False),
        x=canh_svg(m['canh'])[1], s=canh_svg(m['canh'])[2],
        tt=json.dumps(canh_svg(m['canh'])[3]))
    for m in moc)

HTML = f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><title>{kb['ten']}</title>
<style>
  @font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Black.ttf') format('truetype');font-weight:900}}
  @font-face{{font-family:BVP;src:url('../fonts/BeVietnamPro-Bold.ttf') format('truetype');font-weight:700}}
  *{{margin:0;padding:0;box-sizing:border-box}}
  html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
  #san{{position:relative;width:1920px;height:1080px}}
  svg{{position:absolute;inset:0;width:1920px;height:1080px}}
  #tukhoa{{position:absolute;left:0;right:0;text-align:center;font-family:BVP,sans-serif;
    font-weight:900;font-size:92px;color:#f5c518;-webkit-text-stroke:14px #4a2d10;
    paint-order:stroke fill;text-transform:uppercase;top:46px;letter-spacing:1px}}
  #phude{{position:absolute;left:8%;right:8%;text-align:center;font-family:BVP,sans-serif;
    font-weight:700;font-size:52px;color:#fff;-webkit-text-stroke:9px #15110c;
    paint-order:stroke fill;top:70%;line-height:1.22}}
</style></head>
<body><div id="san">
  <svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
    <g id="camera">
      {chr(10).join(canh_html)}
      <g id="troi_dong">
        <g id="may_a">{T.may(250, 120, 1.0) + T.may(900, 86, .78) + T.may(1620, 196, .62)}</g>
        <g id="may_b">{T.may(-320, 150, .86) + T.may(520, 70, .6) + T.may(1240, 172, .9)}</g>
        <g id="chim_a">{T.chim(560, 146, 1.0) + T.chim(640, 172, .78)}</g>
        <g id="chim_b">{T.chim(1210, 130, .86) + T.chim(1290, 158, .68)}</g>
      </g>
      {NHANVAT}
      {chr(10).join(tren_html)}
    </g>
  </svg>
  <div id="tukhoa"></div>
  <div id="phude"></div>
</div>

<script>
const FPS = {FPS}, DAI = {TONG};
const CANH = [
 {canh_js}
];
const Q = id => document.getElementById(id);
const kep=(v,a,b)=>v<a?a:v>b?b:v;
const nhay=(t,a,b)=>kep((t-a)/(b-a),0,1);
const mem=u=>u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
const bat=u=>1-Math.pow(1-u,3);
const tron=(a,b,u)=>a+(b-a)*u;
const KH=['A','B','C','D','E','F'];

/* tu the tay: [vaiTrai, vaiPhai, cangTrai, cangPhai] do, theo quy uoc
   duong = dua chi duoi sang TRAI, am = sang PHAI */
const TUTHE = {{
  dung:      [  8, -12,  10, -14],
  chi_tay:   [ 14, -92,  12, -30],
  che_nang:  [ 12,-128,  14, -74],
  khoanh_tay:[ 62, -62,  54, -54],
  giu_non:   [118,-118,  40, -40],
  cam_cao:   [ 48, -54,  26, -22],
  ganh:      [126, -30,  34, -16],
  met:       [ 10, -16,  12, -18],
  xoe_tay:   [ 84, -84,  38, -38],
  gio_tay:   [ 20,-136,  14, -48]
}};

function seek(t){{
  /* ---- chon canh ---- */
  let i = 0;
  for (let k = 0; k < CANH.length; k++) if (t >= CANH[k].bd - 0.17) i = k;
  const c = CANH[i];
  for (let k = 0; k < CANH.length; k++) {{ Q('canh'+k).style.opacity = (k === i) ? 1 : 0;
    const tr = Q('tren'+k); if (tr) tr.style.opacity = (k === i) ? 1 : 0; }}

  /* ---- camera: moi canh day nhe vao / troi ngang, chong cam giac dung hinh ---- */
  const dai_c = c.kt - c.bd + 0.34;
  const u = kep((t - c.bd + 0.17) / dai_c, 0, 1);
  const huong = (i % 2 === 0) ? 1 : -1;
  const zoom = 1 + 0.045 * u;                  // day vao cham
  const panX = huong * 16 * (u - 0.5);
  Q('camera').setAttribute('transform',
    `translate(${{(800 - 800*zoom - panX).toFixed(1)}} ${{(560 - 560*zoom).toFixed(1)}}) scale(${{zoom.toFixed(4)}})`);

  /* ---- nhan vat: vi tri, co, nhun theo nhip ---- */
  const vao = bat(nhay(t, c.bd - 0.3, c.bd + 0.32));
  const nhun = Math.sin(t * 2.4) * 2.2;
  const bay = (1 - vao) * 44 * huong;
  Q('nv').setAttribute('transform',
    `translate(${{(c.x + bay).toFixed(1)}} ${{(591 + nhun).toFixed(1)}}) scale(${{c.s}})`);

  /* ---- tay: chuyen muot tu tu the canh truoc sang tu the canh nay ---- */
  const tt = TUTHE[c.tt] || TUTHE.dung;
  const tt0 = TUTHE[(CANH[i-1]||c).tt] || TUTHE.dung;
  const w = mem(nhay(t, c.bd - 0.26, c.bd + 0.42));
  const g = k => tron(tt0[k], tt[k], w);
  Q('tayT').setAttribute('transform',  `translate(-80 -152) rotate(${{g(0).toFixed(1)}})`);
  Q('tayP').setAttribute('transform',  `translate(80 -152) rotate(${{g(1).toFixed(1)}})`);
  Q('cangT').setAttribute('transform', `translate(0 72) rotate(${{g(2).toFixed(1)}})`);
  Q('cangP').setAttribute('transform', `translate(0 72) rotate(${{g(3).toFixed(1)}})`);

  /* ---- dau: gat nhe theo cau noi ---- */
  const dangNoi = (t >= c.bd && t <= c.kt);
  const gat = dangNoi ? Math.sin((t - c.bd) * 3.1) * 2.4 : 0;
  Q('dau').setAttribute('transform', `translate(0 -178) rotate(${{(gat - 1.6).toFixed(1)}})`);

  /* ---- chop mat: 6 khung moi 4,6 giay ---- */
  const nham = (t % 4.6) > 4.4;
  Q('mat').style.opacity     = nham ? 0 : 1;
  Q('matnham').style.opacity = nham ? 1 : 0;

  /* ---- mieng: chay khi dang noi ---- */
  let kh = 'A';
  if (dangNoi) {{
    const n = Math.floor((t - c.bd) * 7.5);
    kh = KH[[1,3,2,4,2,5,3,1,4,2][n % 10]];
  }}
  KH.forEach(k => Q('kh_'+k).style.opacity = (k === kh) ? 1 : 0);

  /* ---- tu khoa: hien giua cau, nay len ---- */
  const tk = Q('tukhoa');
  const hienTu = dangNoi && t > c.bd + 0.45;
  tk.textContent = hienTu ? c.tu : '';
  const uT = nhay(t, c.bd + 0.45, c.bd + 0.72);
  tk.style.transform = `scale(${{(0.8 + 0.2 * bat(uT)).toFixed(3)}})`;
  tk.style.opacity = hienTu ? nhay(t, c.bd + 0.45, c.bd + 0.6) : 0;

  /* ---- nen song: may troi, chim bay, song nhap nho ---- */
  Q('may_a').setAttribute('transform', `translate(${{((t * 7) % 2200 - 300).toFixed(1)}} 0)`);
  Q('may_b').setAttribute('transform', `translate(${{((t * 4.2 + 900) % 2200 - 300).toFixed(1)}} ${{(Math.sin(t*0.5)*3).toFixed(1)}})`);
  Q('chim_a').setAttribute('transform',
    `translate(${{((t * 54) % 2300 - 500).toFixed(1)}} ${{(Math.sin(t * 1.6) * 9).toFixed(1)}})`);
  Q('chim_b').setAttribute('transform',
    `translate(${{(1700 - (t * 38) % 2300).toFixed(1)}} ${{(Math.sin(t * 1.3 + 2) * 7).toFixed(1)}})`);

  /* ---- phu de: chay theo loi, moi lan vai chu, to vang dung tu khoa ---- */
  const pd = Q('phude');
  if (dangNoi) {{
    const tu = c.loi.split(' ');
    const phan = Math.max(1, Math.ceil(tu.length / 3));
    const k = Math.min(2, Math.floor((t - c.bd) / (c.kt - c.bd) * 3));
    const doan = tu.slice(k * phan, (k + 1) * phan).join(' ');
    const nhan = c.tu.toLowerCase().split(' ');
    pd.innerHTML = doan.split(' ').map(w =>
      nhan.some(n => w.toLowerCase().replace(/[.,!?]/g,'') === n)
        ? '<span style="color:#f5c518">' + w + '</span>' : w).join(' ');
    pd.style.opacity = 1;
  }} else {{ pd.style.opacity = 0; }}
}}

const ts = new URLSearchParams(location.search);
if (ts.get('render') === null) {{
  let t0 = null;
  const chay = ts2 => {{
    if (t0 === null) t0 = ts2;
    seek(((ts2 - t0) / 1000) % DAI);
    requestAnimationFrame(chay);
  }};
  requestAnimationFrame(chay);
}} else {{ seek(0); }}
window.seek = seek; window.DAI = DAI; window.FPS = FPS;
</script></body></html>'''

io.open(os.path.join(D, 'phim.html'), 'w', encoding='utf-8').write(HTML)
print('sinh xong phim.html |', len(moc), 'canh | dai', TONG, 'giay |', int(TONG * FPS), 'khung')
for m in moc:
    print('  ', m['id'], f"{m['bd']:6.2f} -> {m['kt']:6.2f}", m['tu'])
