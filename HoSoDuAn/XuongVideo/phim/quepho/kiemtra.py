# -*- coding: utf-8 -*-
"""BO KIEM TUNG CAU: loi doc nhac gi thi trong khung BAT BUOC phai co cai do.
Chay truoc moi lan quay. Cau nao lech la bao ra, khong duoc bo qua."""
import io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hanhdong, dien, hoso, thoigian

D = os.path.dirname(os.path.abspath(__file__))
KB = json.load(io.open(os.path.join(D, 'kichban.json'), encoding='utf-8'))

# ------------------------------------------------ 1. NGUOI duoc nhac ten
TEN = {'sơn': 'son', 'hạnh': 'hanh', 'lài': 'lai',
       'trang': 'trang', 'kiên': 'kien', 'đạt': 'dat'}

# ------------------------------------------------ 2. VIEC LAM -> kieu dien xuat
# loi doc nhac viec nay thi nhan vat phai dang lam dung viec do
VIEC = [
    (('đào ao', 'cuốc', 'đào'),                 {'cuoc_dat'}),
    (('mở quán', 'mở lại', 'mở cửa hàng'),      {'keo_cua'}),
    (('mở tiệm',),                              {'keo_cua', 'van_oc', 'van_oc_ngoi'}),
    (('bán thuê', 'bán vỉa hè', 'xếp hàng', 'lên kệ'),
                                                {'xep_hang', 'dua_hang', 'keo_cua',
                                                 'quay_video'}),
    (('quay video', 'quay clip', 'livestream'), {'quay_video'}),
    (('gói bánh', 'bánh tét', 'lá chuối'),      {'goi_banh', 'chat_la',
                                                 'quay_video'}),
    (('bốc hàng', 'kho hàng', 'bê thùng', 'vác'), {'be_thung', 'xep_hang'}),
    (('giàn giáo', 'công trình', 'thợ xây'),    {'leo_giao', 'nga_giao'}),
    (('ngã giàn giáo', 'gãy đốt sống', 'tai nạn'), {'nga_giao', 'om_nguc'}),
    (('xe lăn',),                               {'ngoi_xe_lan', 'van_oc_ngoi'}),
    (('sửa xe', 'vặn ốc', 'thay nhớt'),         {'van_oc', 'van_oc_ngoi'}),
    (('dạy học', 'lớp ba', 'học trò', 'cô giáo'), {'viet_bang'}),
    (('tôm chết', 'chết trắng', 'vớt'),         {'vot_tom'}),
    # 'ban con bo cuoi cung' = da ban roi -> trong khung KHONG duoc con bo
    (('dắt bò', 'con bò cuối cùng bán', 'nuôi bò'), {'dat_bo'}),
    (('gọi điện', 'điện thoại', 'nhận tin', 'gọi cho'), {'nghe_dien_thoai'}),
    (('đếm tiền', 'trả nợ', 'xấp tiền'),        {'dem_tien'}),
    (('trồng cây', 'cây giống', 'trồng chuối'), {'trong_cay'}),
    (('quét sơn', 'quét vôi'),                  {'quet_son'}),
    (('xách túi', 'vali', 'hành lý'),           {'xach_tui'}),
    (('kéo thùng',),                            {'keo_thung', 'be_thung'}),
]
# tu khoa chi ap dung khi di kem dong tu, tranh bao nham
CHI_KHI = {'sơn': 'quét sơn', 'tiền': None, 'kéo': None, 'bảng': None}

# ------------------------------------------------ 3. NOI CHON -> boi canh
NOI = [
    (('kho hàng', 'bốc hàng'),              {'kho_hang'}),
    (('công trình', 'giàn giáo', 'công trường'), {'cong_truong'}),
    (('phòng trọ', 'xóm trọ', 'trọ'),       {'phong_tro'}),
    (('lớp ba', 'trường học', 'học trò', 'bảng đen'), {'lop_hoc'}),
    (('quán', 'tạp hoá', 'tạp hóa', 'cửa hàng'), {'quan_hanh'}),
    (('ao tôm', 'ao mặn', 'ao chết', 'đào ao', 'nuôi tôm'),
                                            {'ao_tom', 'ao_chet', 'vuon_chuoi'}),
    (('chuồng bò',),                        {'chuong_bo', 'lang_que'}),
    (('đầu cầu', 'cây cầu', 'qua cầu'),     {'dau_cau', 'tiem_sua_xe'}),
    (('ruộng', 'cây lúa', 'gặt'),           {'ruong'}),
    (('tiệm sửa xe', 'sửa xe'),             {'tiem_sua_xe'}),
    (('sài gòn', 'bình dương', 'thành thị', 'ở thành phố'),
                                            {'thanh_pho', 'phong_tro', 'kho_hang',
                                             'cong_truong', 'lang_que'}),
    (('vườn chuối',),                       {'vuon_chuoi'}),
]


# kieu dien xuat chi hop o nhung noi nay — vd co giao viet bang giua ao la SAI
NOI_HOP = {
    # chi giu chat nhung kieu KHONG THE lam o noi khac.
    # 'viet_bang' nay la ghi len BANG GO dung duoc nhieu noi, nen khong chat.
    'vot_tom':      {'ao_tom', 'ao_chet'},
    'cuoc_dat':     {'ao_tom', 'ao_chet', 'ruong', 'vuon_chuoi', 'lang_que'},
    'leo_giao':     {'cong_truong', 'thanh_pho'},
    'nga_giao':     {'cong_truong'},
    'van_oc_ngoi':  {'tiem_sua_xe', 'dau_cau', 'lang_que'},
    'keo_cua':      {'quan_hanh', 'tiem_sua_xe', 'thanh_pho', 'kho_hang'},
    'goi_banh':     {'quan_hanh', 'hien_nha', 'lang_que'},
    'chat_la':      {'vuon_chuoi', 'quan_hanh', 'hien_nha'},
    'trong_cay':    {'vuon_chuoi', 'ruong', 'ao_chet', 'lang_que'},
    'dat_bo':       {'lang_que', 'chuong_bo', 'ruong'},
    'ngoi_xe_lan':  {'tiem_sua_xe', 'dau_cau', 'hien_nha', 'lang_que'},
    'voc_nuoc':     {'ao_tom', 'ao_chet', 'ruong', 'dau_cau', 'vuon_chuoi'},
    'leo_giao ':    {'cong_truong'},
}


def _co(cau, tu):
    """Khop theo RANH GIOI TU de khong bao nham:
       'ao' khong duoc khop trong 'lao dong', 'bao nhieu', 'tao'."""
    return re.search(r'(?<![\w\u00C0-\u1EF9])' + re.escape(tu)
                     + r'(?![\w\u00C0-\u1EF9])', cau) is not None


def kiem_mot_cau(c):
    """Tra ve danh sach loi cua mot cau."""
    so, chu = c['so'], c['chu']
    low = chu.lower()
    hd = hanhdong.HD.get(so)
    loi = []
    if not hd:
        return [f'cau {so}: KHONG co trong bang hanh dong']
    bc, ds = hd[0], hd[1]
    cac_kieu = {k for t in ds for k in (t[1] if isinstance(t[1], (list, tuple)) else [t[1]])}
    cac_ma = {t[0] for t in ds}
    bc_co = set(bc) if isinstance(bc, (list, tuple)) else {bc}

    # --- 1. nguoi duoc nhac ten phai co mat ---
    # 'son lai', 'quet son' la dong tu, khong phai ten nguoi Son
    low_ten = low
    for cum in ('sơn lại', 'quét sơn', 'sơn mới', 'nước sơn'):
        low_ten = low_ten.replace(cum, '')
    for ten, ma in TEN.items():
        if re.search(r'\b' + ten + r'\b', low_ten) and ma not in cac_ma:
            # tru truong hop ten dung lam dinh ngu (vd "quán của Hạnh")
            loi.append(f'cau {so}: loi doc nhac "{ten}" nhung {ma} khong co trong khung')

    # --- 2. viec lam phai dung kieu dien xuat ---
    for tu_khoa, kieu_hop in VIEC:
        for tu in tu_khoa:
            if tu in CHI_KHI:
                thay_the = CHI_KHI[tu]
                if thay_the is None or thay_the not in low:
                    continue
            if _co(low, tu):
                if not (cac_kieu & kieu_hop):
                    loi.append(f'cau {so}: nhac "{tu}" nhung dang dien '
                               f'{sorted(cac_kieu)} — nen la {sorted(kieu_hop)}')
                break

    # --- 3. noi chon phai dung boi canh ---
    for tu_khoa, bc_hop in NOI:
        for tu in tu_khoa:
            if _co(low, tu):
                if not (bc_co & bc_hop):
                    loi.append(f'cau {so}: nhac "{tu}" nhung boi canh la '
                               f'"{bc}" — nen la {sorted(bc_hop)}')
                break

    # --- 4. cau co so phai co bang so trong khung ---
    # bo moc nam truoc khi xet: 'nam hai nghin hai muoi tu' khong phai so lieu
    khong_nam = re.sub(r'năm\s+hai\s+(?:nghìn|ngàn)(?:\s+(?:không|một|mốt|hai|ba|'
                       r'bốn|tư|năm|lăm|sáu|bảy|tám|chín|mười|mươi|linh))*', ' ',
                       low)
    khong_nam = re.sub(r'(?:19|20)\d\d', ' ', khong_nam)
    co_so = bool(re.search(r'\d', khong_nam)) or bool(re.search(
        r'(một|hai|ba|bốn|năm|sáu|bảy|tám|chín|mười|mươi|trăm|nghìn|triệu)\s*'
        r'(triệu|nghìn|phần trăm|người|con|hộ)', khong_nam))
    if co_so and not thoigian.so_trong_canh(chu, 400):
        loi.append(f'cau {so}: co so lieu trong loi doc nhung khung KHONG hien so')

    # --- 5. bieu cam phai hop ---
    mt = thoigian.bieu_cam(chu)
    nang = ('mất', 'chết', 'gãy', 'liệm', 'tang', 'ngã')
    if any(t in low for t in nang) and mt != 'buon':
        loi.append(f'cau {so}: tin nang nhung mat la "{mt}"')

    # --- 4b. bang so KHONG duoc hien moc nam (2019, 2024...) ---
    bang = thoigian.so_trong_canh(chu, 400)
    for v in re.findall(r'>([0-9,]+)<', bang):
        if re.fullmatch(r'(19|20)\d\d', v):
            loi.append(f'cau {so}: bang so hien MOC NAM "{v}", khong phai so lieu')

    # --- 4c. 'nam thu N' trong loi phai khop moc nam tren HUD ---
    m = re.search(r'năm thứ ([a-zA-Z\u00C0-\u1EF9\s]+?)[:,.]', low)
    if m:
        tu = m.group(1).replace('nhất', 'một').strip()
        n_noi = thoigian._doc_so(tu)[0]
        if n_noi and int(n_noi) != c['nam']:
            loi.append(f'cau {so}: loi noi "nam thu {n_noi}" nhung HUD '
                       f'hien nam {c["nam"]}')

    # --- 5b. kieu dien xuat phai hop voi noi chon ---
    for t in ds:
        for kieu in (t[1] if isinstance(t[1], (list, tuple)) else [t[1]]):
            hop = NOI_HOP.get(kieu)
            if hop and not (bc_co & hop):
                loi.append(f'cau {so}: dien "{kieu}" o "{bc}" — chi hop o {sorted(hop)}')

    # --- 6. khung khong duoc rong khong ---
    if not ds and not c.get('dam'):
        loi.append(f'cau {so}: khung KHONG co nguoi va KHONG co dam dong')
    return loi


def chay():
    tat_ca = []
    for c in KB:
        tat_ca += kiem_mot_cau(c)
    return tat_ca


if __name__ == '__main__':
    loi = chay()
    print(f'=== KIEM 104 CAU: {len(loi)} cho lech ===')
    for l in loi:
        print(' -', l)
