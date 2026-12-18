# -*- coding: utf-8 -*-
"""Chu va bang bieu tren khung, theo so do Dao Gia Dinh + Petri Planet."""
from bang import *

def dong_ho(nam, tong=20, nhan=''):
    """Vien thuoc 225x52 bo tron han, tam x=540, mep tren y=25. Dan co dinh suot video."""
    t = f'NĂM {nam} / {tong}'
    w, h = max(225, len(t) * 17 + 70), 52
    x, y = W/2 - w/2, 25
    s = (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h}" rx="{h/2}" '
         f'fill="#EFBF42" stroke="#3A2A16" stroke-width="5"/>'
         f'<text x="{W/2:.0f}" y="{y+h*0.70:.0f}" text-anchor="middle" '
         f'font-family="BVP,sans-serif" font-size="34" fill="#3A2A16">{t}</text>')
    if nhan:   # ruy-bang ten chuong ngay duoi
        wn = len(nhan) * 19 + 64
        s += (f'<path d="M{W/2-wn/2:.0f},{y+h+10} h{wn:.0f} l-16,19 l16,19 h-{wn:.0f} '
              f'l16,-19 Z" fill="#8A5A2A" stroke="#3A2A16" stroke-width="4"/>'
              f'<text x="{W/2:.0f}" y="{y+h+36:.0f}" text-anchor="middle" '
              f'font-family="BVP,sans-serif" font-size="26" fill="#F7E6C8">{nhan}</text>')
    return s

def phu_de(chu):
    """Cap-height 46px, trang, vien #2B2118 day 10px, day chu cach day khung 68px."""
    return (f'<text x="{W/2:.0f}" y="832" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="58" fill="#FFFFFF" stroke="#2B2118" stroke-width="10" '
            f'paint-order="stroke" stroke-linejoin="round">{chu.upper()}</text>')

def tieu_de_phe(ten, giua_x, y=135):
    return (f'<text x="{giua_x:.0f}" y="{y}" text-anchor="middle" font-family="BVP,sans-serif" '
            f'font-size="72" fill="#F9E05E" stroke="{VIEN}" stroke-width="11" '
            f'paint-order="stroke" stroke-linejoin="round">{ten}</text>')

def chia_phe(trai='#263A68', phai='#4B6231'):
    """Chia doi khung bang mot duong cheo thang, phan biet bang MAU."""
    return (f'<path d="M0,0 L{W*.5:.0f},0 L{W*.42:.0f},{H} L0,{H} Z" fill="{trai}"/>'
            f'<path d="M{W*.5:.0f},0 L{W},0 L{W},{H} L{W*.42:.0f},{H} Z" fill="{phai}"/>')

def chip_tong_ket(tieu_de, muc, x=None, y=200, cot=5):
    """Luoi chip xanh/do — mon trong dat tien nhat ma de dung nhat.
       muc = [(nhan, True/False), ...]"""
    o, kc = 126, 12
    hang = (len(muc) + cot - 1) // cot
    w = cot * o + (cot - 1) * kc + 56
    h = hang * 76 + (hang - 1) * kc + 128
    x = x if x is not None else W/2 - w/2
    g = [f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{h:.0f}" rx="18" '
         f'fill="#FFFFFF" stroke="{VIEN}" stroke-width="5"/>',
         f'<text x="{x+w/2:.0f}" y="{y+62}" text-anchor="middle" font-family="BVP,sans-serif" '
         f'font-size="44" fill="{VIEN}">{tieu_de}</text>']
    for i, (nhan, tot) in enumerate(muc):
        cx = x + 28 + (i % cot) * (o + kc)
        cy = y + 92 + (i // cot) * (76 + kc)
        g.append(f'<rect x="{cx:.0f}" y="{cy}" width="{o}" height="76" rx="12" '
                 f'fill="{"#3FA06A" if tot else "#C14E37"}" stroke="{VIEN}" '
                 f'stroke-width="4"/>'
                 f'<text x="{cx+o/2:.0f}" y="{cy+50}" text-anchor="middle" '
                 f'font-family="BVP,sans-serif" font-size="30" fill="#FFFFFF">{nhan}</text>')
    return ''.join(g)

def the_nhan_vat(ten, mo_ta, nam='', x=40, y=None):
    """The giay da goc duoi trai — bien dam dong vo danh thanh con nguoi co ten."""
    y = y if y is not None else H - 300
    w = max(len(mo_ta) * 15 + 60, len(ten) * 24 + 60)
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="132" rx="14" fill="#F7EFD9" '
            f'stroke="{VIEN}" stroke-width="5"/>'
            + (f'<text x="{x+26}" y="{y+36}" font-family="BVP,sans-serif" font-size="24" '
               f'fill="#8A6A3A">{nam}</text>' if nam else '')
            + f'<text x="{x+26}" y="{y+78}" font-family="BVP,sans-serif" font-size="40" '
              f'fill="{VIEN}">{ten}</text>'
              f'<text x="{x+26}" y="{y+114}" font-family="BVP,sans-serif" font-size="25" '
              f'fill="#5A4A38">{mo_ta}</text>')


# ===================================================================
# Ban JS cua cac ham tren — chay trong trinh duyet vi HUD doi theo tung cau.
# ===================================================================
JS_HUD = r"""
function _esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;'); }

function DONG_HO(nam, chuong){
  const t = 'NĂM ' + nam + ' / 20';
  const w = Math.max(225, t.length * 17 + 70), h = 52, x = 540 - w/2, y = 25;
  let s = '<rect x="'+x.toFixed(0)+'" y="'+y+'" width="'+w.toFixed(0)+'" height="'+h
        + '" rx="'+(h/2)+'" fill="#EFBF42" stroke="#3A2A16" stroke-width="5"/>'
        + '<text x="540" y="'+(y+h*0.70).toFixed(0)+'" text-anchor="middle" '
        + 'font-family="BVP,sans-serif" font-size="34" fill="#3A2A16">'+t+'</text>';
  if (chuong){
    const wn = Math.min(400, chuong.length * 17 + 52);
    s += '<path d="M'+(540-wn/2).toFixed(0)+','+(y+h+10)+' h'+wn.toFixed(0)
       + ' l-16,19 l16,19 h-'+wn.toFixed(0)+' l16,-19 Z" fill="#8A5A2A" '
       + 'stroke="#3A2A16" stroke-width="4"/>'
       + '<text x="540" y="'+(y+h+36)+'" text-anchor="middle" '
       + 'font-family="BVP,sans-serif" font-size="'
       + (chuong.length > 18 ? 21 : 25) + '" fill="#F7E6C8">'+_esc(chuong)+'</text>';
  }
  return s;
}

// Bang diem hai phe: hai the o hai mep tren, mau rieng tung phe
function BANG_DIEM(que, pho){
  function the(x, nhan, diem, nen){
    return '<rect x="'+x+'" y="26" width="282" height="86" rx="16" fill="'+nen+'" '
         + 'stroke="#231F20" stroke-width="5"/>'
         + '<text x="'+(x+18)+'" y="58" font-family="BVP,sans-serif" font-size="25" '
         + 'fill="#F3EBDA">'+nhan+'</text>'
         + '<text x="'+(x+264)+'" y="100" text-anchor="end" font-family="BVP,sans-serif" '
         + 'font-size="52" fill="#FFFFFF">'+diem+'</text>';
  }
  const dan = (que > pho) ? 0 : (pho > que ? 1 : -1);
  let s = the(16, 'Ở LẠI QUÊ', que, '#4B6231') + the(782, 'LÊN THÀNH PHỐ', pho, '#263A68');
  if (dan >= 0){   // mui ten chi phe dang dan
    const x = dan ? 752 : 304;
    s += '<path d="M'+x+',124 l24,-15 l24,15 Z" fill="#F9E05E" stroke="#231F20" '
       + 'stroke-width="3" stroke-linejoin="round"/>';
  }
  return s;
}

// The nhan vat goc duoi trai — gan ten cho nguoi dang noi toi
function THE(ten){
  const w = ten.length * 24 + 56;
  return '<rect x="40" y="596" width="'+w.toFixed(0)+'" height="62" rx="14" '
       + 'fill="#F7EFD9" stroke="#231F20" stroke-width="5"/>'
       + '<text x="66" y="639" font-family="BVP,sans-serif" font-size="36" '
       + 'fill="#231F20">'+_esc(ten)+'</text>';
}

// Phu de: cau hoi thi to hon va mau vang, de nguoi xem dung lai suy nghi
function PHU_DE(chu, hoi){
  const t = _esc(chu).toUpperCase();
  // tu dong xuong dong khi cau dai
  const dong = [];
  if (t.length <= 30) dong.push(t);
  else {
    const tu = t.split(' '); let d = '';
    for (const w of tu){
      if ((d + ' ' + w).trim().length > 29){ dong.push(d.trim()); d = w; }
      else d += ' ' + w;
    }
    if (d.trim()) dong.push(d.trim());
  }
  const co = hoi ? 56 : (dong.length > 3 ? 44 : (dong.length > 2 ? 48 : 54));
  const mau = hoi ? '#F9E05E' : '#FFFFFF';
  const y0 = 1856 - (dong.length - 1) * (co + 10);
  let s = '<rect x="0" y="' + (y0 - co - 8) + '" width="1080" height="'
        + (dong.length * (co + 14) + 26) + '" fill="#121010" opacity="0.62"/>';
  dong.forEach(function(d, i){
    s += '<text x="540" y="'+(y0 + i*(co+14))+'" text-anchor="middle" '
       + 'font-family="BVP,sans-serif" font-size="'+co+'" fill="'+mau+'" '
       + 'stroke="#2B2118" stroke-width="10" paint-order="stroke" '
       + 'stroke-linejoin="round">'+d+'</text>';
  });
  return s;
}
"""
