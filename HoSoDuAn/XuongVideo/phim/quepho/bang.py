# -*- coding: utf-8 -*-
"""Bang mau + hang so. Khung DOC 1080x1920 cho TikTok / Shorts."""
W, H = 1080, 1920
VIEN = '#231F20'

N_CHINH = 5.6
N_XA    = 4.6
N_NHO   = 2.8

CHAN_TROI = H * 0.38       # 730 — kho doc: troi it hon, dat rong hon

# nguoi: cao 50% khung khi dung mot minh, 33% khi trong dam dong
CAO_CHINH = H * 0.30       # 576 — nguoi dung mot minh
CAO_DAM   = H * 0.20       # 384 — nguoi trong dam dong
Y_CHAN    = H * 0.80       # 1536

TROI_NGAY = ('#A1D7F1', '#C1E4F1', '#E6FDFF')
TROI_KHO  = ('#F2D390', '#F4DCA0', '#F7E3AE')
TROI_CHIEU= ('#F2C58A', '#F4D39C', '#F7E3AE')
TROI_DEM  = ('#2A3A5C', '#3C4F77', '#5A6B93')

MAY='#FFFFFF'
NUI,NUI_TOI,NUI_SAU='#9CBBD0','#7F95A8','#A8C4D6'
CO,CO_SANG,CO_TOI='#83BE58','#7FC66A','#6F9D53'
TAN,TAN_TOI,THAN='#68C149','#4E9B36','#8B5F39'
NUOC='#45A1D8'
DAT,DAT_KHO,BUN='#CCA96F','#B69A6B','#846945'
VIA_HE,KE_GACH='#EBE4CA','#DCD2B4'
TUONG,KINH,VOM,TRANH='#F5F4E7','#B9D3DD','#ECC94B','#D3B962'
MAT_TROI,QUANG,MAT_TRANG='#FCD758','#FDE9A0','#F5F3E0'

# --- mau nguoi, do that tu Dao Gia Dinh ---
DA   = ['#FBCDA6', '#C98B5E', '#8B5A3C']
TOC  = ['#201E1F', '#5A3A26', '#D9CFC0']
AO   = ['#7C609B', '#E8503A', '#F2A03D', '#2A231E', '#2C638B', '#7E8B52', '#F2EFE6',
        '#3E8E8E', '#C14E8E', '#4A7FB5']
QUAN = ['#2A396D', '#4A3728', '#555B60']
GIAY = ['#4E3A2F', '#F5F5F5', '#D94A32']
MA_HONG = '#F2A08C'

BAC = {'gan': 1.00, 'giua': 0.78, 'xa': 0.62}

def hex_toi(mau, k=0.80):
    r, g, b = (int(mau[i:i+2], 16) for i in (1, 3, 5))
    return '#%02x%02x%02x' % (int(r*k), int(g*k), int(b*k))
