# -*- coding: utf-8 -*-
"""Ảnh bìa TikTok theo ĐÚNG mẫu cũ của anh Trương (Chuyện Tết Quê Nhà / Chuyện Làng Việt).
Chạy:  python bia/lam_bia.py      (trước đó trích khung nền ra bia/_nen.png)
Sửa 4 dòng chữ ở cuối file cho phim khác.
"""
from PIL import Image, ImageDraw, ImageFont

BD = 'C:/Windows/Fonts/arialbd.ttf'   # Arial Bold — đủ dấu tiếng Việt, đúng nét mẫu cũ
# KHÔNG dùng ariblk.ttf (Arial Black) hay georgiab.ttf: thiếu Ệ Ờ Ư Ợ → ô vuông
# KHÔNG dùng seguibl.ttf: nét hẹp, không giống mẫu cũ
VANG=(247,227,168); DO=(176,26,20); DO_VIEN=(138,22,16); TRANG=(255,255,255); DEN=(0,0,0)

def lam_bia(nen, ra, ten_kenh, ten_phim, cau_hook, mo_ta):
    im=Image.open(nen).convert('RGB'); d=ImageDraw.Draw(im)
    def ve(t,f,y,fill,stroke,sw,shadow=4):
        x=(im.width-d.textlength(t,font=f))/2
        if shadow: d.text((x,y+shadow),t,font=f,fill=DEN,stroke_width=sw,stroke_fill=DEN)
        d.text((x,y),t,font=f,fill=fill,stroke_width=sw,stroke_fill=stroke)
    def vua(t,co_max,le):                      # tự thu nhỏ cho vừa lề hai bên
        s=co_max
        while s>40 and d.textlength(t,font=ImageFont.truetype(BD,s))>im.width-2*le: s-=2
        return ImageFont.truetype(BD,s)
    # 1. tên kênh — sát mép trên, vàng kem viền đỏ nâu MẢNH (5), bóng đen nhẹ
    f1=vua(ten_kenh,78,90);  ve(ten_kenh,f1,86,VANG,DO_VIEN,5)
    # 2. tên phim / tập — huy hiệu nền đỏ BO TRÒN, chữ vàng kem, không viền không bóng
    f2=vua(ten_phim,56,200); tw=d.textlength(ten_phim,font=f2); by=212
    d.rounded_rectangle([(im.width-tw)/2-46,by-16,(im.width+tw)/2+46,by+f2.size+24],radius=34,fill=DO)
    ve(ten_phim,f2,by,VANG,DO,0,shadow=0)
    # 3. câu thoại hook — lớn nhất, vàng kem viền đen 6
    f3=vua(cau_hook,112,80); ve(cau_hook,f3,1372,VANG,DEN,6)
    # 4. 1–2 dòng mô tả — trắng viền đen 5
    f4=ImageFont.truetype(BD,60)
    for i,dong in enumerate(mo_ta): ve(dong,f4,1522+i*76,TRANG,DEN,5)
    im.save(ra,quality=94); print('Da luu',ra)

if __name__=='__main__':
    lam_bia('bia/_nen.png','bia/AnhBia_BatDuaChoCon.jpg',
            'CHUYỆN LÀNG VIỆT','BÁT ĐŨA CHỜ CON','DƯ CŨNG ĐƯỢC...',
            ['Biết đâu năm nay nó về','Mẹ vẫn dọn dư một bộ bát đũa'])
