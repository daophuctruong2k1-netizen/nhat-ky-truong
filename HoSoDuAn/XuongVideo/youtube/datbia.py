# -*- coding: utf-8 -*-
"""Dat anh bia cho video YouTube.
Tu tim dung token cua kenh so huu video -> khong con dat nham kenh.
    python datbia.py <ma_video> <duong_dan_anh>
"""
import os, sys, glob, json
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

GOC = os.path.dirname(os.path.abspath(__file__))

def nap(f):
    c = Credentials.from_authorized_user_file(f)
    if not c.valid and c.refresh_token:
        c.refresh(Request())
        open(f, 'w', encoding='utf-8').write(c.to_json())   # luu lai token da lam moi
    return c

def main():
    if len(sys.argv) < 3:
        print("Dung: python datbia.py <ma_video> <duong_dan_anh>"); sys.exit(1)
    ma, bia = sys.argv[1], sys.argv[2]
    if not os.path.isfile(bia):
        print("KHONG THAY ANH:", bia); sys.exit(1)
    co = os.path.getsize(bia)
    if co > 2 * 1024 * 1024:
        print(f"ANH QUA NANG {co/1048576:.1f} MB — YouTube chi nhan toi da 2 MB"); sys.exit(1)

    cac_token = sorted(glob.glob(os.path.join(GOC, 'token*.json')))
    chu = None
    for f in cac_token:                      # tim kenh NAO so huu video nay
        try:
            yt = build("youtube", "v3", credentials=nap(f))
            r = yt.channels().list(part="snippet,status", mine=True).execute()["items"][0]
            v = yt.videos().list(part="snippet", id=ma).execute().get("items", [])
            if v and v[0]["snippet"]["channelId"] == r["id"]:
                chu = (f, yt, r); break
        except Exception:
            continue
    if not chu:
        print("KHONG TIM THAY token nao so huu video", ma)
        print("Cac token dang co:", ", ".join(os.path.basename(x) for x in cac_token)); sys.exit(1)

    f, yt, kenh = chu
    xac_minh = kenh["status"].get("longUploadsStatus")
    print(f"Kenh so huu : {kenh['snippet']['title']}  (token: {os.path.basename(f)})")
    print(f"Xac minh SDT: {xac_minh}", "-> DA xac minh" if xac_minh == "allowed" else "-> CHUA xac minh")
    if xac_minh != "allowed":
        print()
        print("  Kenh nay CHUA xac minh so dien thoai nen YouTube khong cho dat anh bia rieng.")
        print("  Anh Truong tu lam (Claude khong nhap SDT ho):")
        print("    1. Mo  https://www.youtube.com/verify")
        print(f"    2. Dang nhap dung kenh \"{kenh['snippet']['title']}\"")
        print("    3. Chon Viet Nam, nhap so dien thoai, nhan ma qua tin nhan, nhap ma")
        print("    4. Xong thi bao em, em chay lai lenh nay")
        sys.exit(2)
    try:
        yt.thumbnails().set(videoId=ma, media_body=MediaFileUpload(bia)).execute()
        print("DA DAT ANH BIA cho", ma)
    except HttpError as e:
        print("LOI khi dat anh bia:", str(e)[:300]); sys.exit(1)

main()
