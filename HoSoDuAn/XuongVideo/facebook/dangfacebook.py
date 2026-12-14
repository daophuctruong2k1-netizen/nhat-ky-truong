# -*- coding: utf-8 -*-
"""Dang video len trang Facebook "Chuyen Lang Viet" bang Graph API (tai nhieu manh, file nang bao nhieu cung duoc).

Dung:  python dangfacebook.py <video.mp4> <thongtin.json>

thongtin.json:
{
  "tieu_de": "...",
  "mo_ta":   "...",          # chinh la cap
  "la_reels": true           # true = dang Reels (doc 9:16), false = video thuong
}

Khoa luu o khoa.json cung thu muc:
{ "page_id": "...", "page_token": "..." }
"""
import json, os, sys, io
import urllib.request, urllib.parse

GOC = os.path.dirname(os.path.abspath(__file__))
API = "https://graph.facebook.com/v21.0"

def doc_khoa():
    p = os.path.join(GOC, "khoa.json")
    if not os.path.exists(p):
        print("THIEU khoa.json — chua co page_id va page_token."); sys.exit(2)
    k = json.load(io.open(p, encoding="utf-8"))
    if not k.get("page_id") or not k.get("page_token"):
        print("khoa.json thieu page_id hoac page_token."); sys.exit(2)
    return k

def goi(url, data=None, raw=None, headers=None):
    if raw is not None:
        req = urllib.request.Request(url, data=raw, headers=headers or {})
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode(data or {}).encode())
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        print("LOI FACEBOOK:", e.read().decode()[:600]); sys.exit(1)

def dang_reels(k, video, mo_ta):
    # 1. Khoi tao
    r = goi(f"{API}/{k['page_id']}/video_reels",
            {"upload_phase": "start", "access_token": k["page_token"]})
    vid = r["video_id"]
    print("Ma video:", vid)
    # 2. Tai len
    co = os.path.getsize(video)
    print(f"Dang tai len: {os.path.basename(video)} ({co/1048576:.1f} MB)")
    with open(video, "rb") as f:
        goi(f"https://rupload.facebook.com/video-upload/v21.0/{vid}",
            raw=f.read(),
            headers={"Authorization": "OAuth " + k["page_token"],
                     "offset": "0", "file_size": str(co)})
    # 3. Dang
    goi(f"{API}/{k['page_id']}/video_reels",
        {"upload_phase": "finish", "video_id": vid,
         "video_state": "PUBLISHED", "description": mo_ta,
         "access_token": k["page_token"]})
    return vid

def dang_video(k, video, tieu_de, mo_ta):
    co = os.path.getsize(video)
    print(f"Dang tai len: {os.path.basename(video)} ({co/1048576:.1f} MB)")
    r = goi(f"{API}/{k['page_id']}/videos",
            {"upload_phase": "start", "file_size": str(co), "access_token": k["page_token"]})
    sid, vid = r["upload_session_id"], r["video_id"]
    dau, cuoi = int(r["start_offset"]), int(r["end_offset"])
    with open(video, "rb") as f:
        while dau < cuoi:
            f.seek(dau); manh = f.read(cuoi - dau)
            ranh = "--manh"
            than = (f"--{ranh}\r\nContent-Disposition: form-data; name=\"upload_phase\"\r\n\r\ntransfer\r\n"
                    f"--{ranh}\r\nContent-Disposition: form-data; name=\"upload_session_id\"\r\n\r\n{sid}\r\n"
                    f"--{ranh}\r\nContent-Disposition: form-data; name=\"start_offset\"\r\n\r\n{dau}\r\n"
                    f"--{ranh}\r\nContent-Disposition: form-data; name=\"access_token\"\r\n\r\n{k['page_token']}\r\n"
                    f"--{ranh}\r\nContent-Disposition: form-data; name=\"video_file_chunk\"; filename=\"c\"\r\n"
                    f"Content-Type: application/octet-stream\r\n\r\n").encode() + manh + f"\r\n--{ranh}--\r\n".encode()
            r = goi(f"{API}/{k['page_id']}/videos", raw=than,
                    headers={"Content-Type": f"multipart/form-data; boundary={ranh}"})
            dau, cuoi = int(r["start_offset"]), int(r["end_offset"])
            print(f"  ... {dau*100//co}%")
    goi(f"{API}/{k['page_id']}/videos",
        {"upload_phase": "finish", "upload_session_id": sid,
         "title": tieu_de, "description": mo_ta, "access_token": k["page_token"]})
    return vid

def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    video, tt_p = sys.argv[1], sys.argv[2]
    if not os.path.exists(video):
        print("KHONG THAY VIDEO:", video); sys.exit(2)
    tt = json.load(io.open(tt_p, encoding="utf-8"))
    k = doc_khoa()
    if tt.get("la_reels", True):
        vid = dang_reels(k, video, tt.get("mo_ta", ""))
    else:
        vid = dang_video(k, video, tt.get("tieu_de", ""), tt.get("mo_ta", ""))
    print("XONG. Ma video:", vid)
    print("Duong dan: https://www.facebook.com/" + str(vid))

main()
