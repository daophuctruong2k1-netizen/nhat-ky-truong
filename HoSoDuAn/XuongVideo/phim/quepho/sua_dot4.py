# -*- coding: utf-8 -*-
"""Dot 4: luat kiem moc nam, va lay du CA HAI so trong cau so sanh."""
import io

# -------- 1. kiemtra.py: 'nam thu N' phai khop moc nam tren HUD
p = "kiemtra.py"
s = io.open(p, encoding="utf-8").read()
luat = (
    "    # --- 4c. 'nam thu N' trong loi phai khop moc nam tren HUD ---\n"
    "    m = re.search(r'n\u0103m th\u1ee9 ([a-zA-Z\\u00C0-\\u1EF9\\s]+?)[:,.]', low)\n"
    "    if m:\n"
    "        tu = m.group(1).replace('nh\u1ea5t', 'm\u1ed9t').strip()\n"
    "        n_noi = thoigian._doc_so(tu)[0]\n"
    "        if n_noi and int(n_noi) != c['nam']:\n"
    "            loi.append(f'cau {so}: loi noi \"nam thu {n_noi}\" nhung HUD '\n"
    "                       f'hien nam {c[\"nam\"]}')\n"
    "\n"
    "    # --- 5b. kieu dien xuat phai hop voi noi chon ---")
s = s.replace("    # --- 5b. kieu dien xuat phai hop voi noi chon ---", luat)
io.open(p, "w", encoding="utf-8").write(s)

# -------- 2. thoigian.py: cau co HAI so so sanh thi phai hien CA HAI
p = "thoigian.py"
s = io.open(p, encoding="utf-8").read()
# 've duoc mot tram bay muoi tu nguoi' — 've duoc' dang bi coi la cum thua
s = s.replace(
    "        if not dv and len(cum.split()) < 2:\n"
    "            continue                      # bo so le loi ('mot', 'hai'...) khong co don vi",
    "        if not dv and len(cum.split()) < 3:\n"
    "            continue        # bo so le loi, nhung giu cum dai ('mot tram bay muoi tu')")
io.open(p, "w", encoding="utf-8").write(s)
print("xong dot 4")
