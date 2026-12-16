# -*- coding: utf-8 -*-
"""Ho so 6 nhan vat chinh — ngoai hinh KHONG DOI suot phim."""

# ao: chi so trong bang AO | quan: QUAN | toc: TOC | da: DA
HS = {
  'son':   dict(ten='SƠN AO TÔM',   phe='que', da=2, ao=5, quan=2, toc=0,
                kieu_toc='mu',  giay=0, hoa_van='',     mo_ta='vay 600 triệu đào ao'),
  'hanh':  dict(ten='HẠNH TẠP HOÁ', phe='que', da=0, ao=0, quan=0, toc=1,
                kieu_toc='dai', giay=1, hoa_van='cham', mo_ta='bán từ gói muối đến cuộn chỉ'),
  'lai':   dict(ten='CÔ LÀI',       phe='que', da=1, ao=6, quan=0, toc=2,
                kieu_toc='bui', giay=1, hoa_van='',     mo_ta='dạy lớp ba, lương 3,2 triệu'),
  'trang': dict(ten='TRANG',        phe='pho', da=0, ao=8, quan=0, toc=0,
                kieu_toc='bui', giay=1, hoa_van='soc',  mo_ta='bán vỉa hè, tháng đầu lỗ 4 triệu'),
  'kien':  dict(ten='KIÊN KHO HÀNG',phe='pho', da=1, ao=4, quan=0, toc=0,
                kieu_toc='ngan',giay=0, hoa_van='',     mo_ta='quản 12 người bốc hàng'),
  'dat':   dict(ten='ĐẠT ĐẦU CẦU',  phe='pho', da=2, ao=2, quan=1, toc=0,
                kieu_toc='ngan',giay=0, hoa_van='soc',  mo_ta='làm công trình, ngã giàn giáo'),
}

def ve_tham_so(ma, mat='thuong', **them):
    """Tra ve dict tham so cho nguoi.ve(), giu dung ngoai hinh nhan vat."""
    h = HS[ma]
    t = dict(da=h['da'], ao=h['ao'], quan=h['quan'], toc=h['toc'],
             kieu_toc=h['kieu_toc'], giay=h['giay'], hoa_van=h['hoa_van'], mat=mat)
    t.update(them)
    return t

# tu khoa trong loi ke -> ma nhan vat
TU_KHOA = {'sơn': 'son', 'hạnh': 'hanh', 'lài': 'lai',
           'trang': 'trang', 'kiên': 'kien', 'đạt': 'dat'}

def tim_nhan_vat(cau):
    """Tim nhan vat duoc nhac den trong cau, theo thu tu xuat hien."""
    c = cau.lower()
    thay = [(c.index(k), m) for k, m in TU_KHOA.items() if k in c]
    return [m for _, m in sorted(thay)]
