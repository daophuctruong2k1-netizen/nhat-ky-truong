# -*- coding: utf-8 -*-
"""Dang phim len YouTube bang YouTube Data API v3. Mien phi.

Cach dung:
  python dangyoutube.py <duong_dan_video> <file_thongtin.json>

file_thongtin.json:
{
  "tieu_de": "...",
  "mo_ta": "...",
  "tu_khoa": ["phim ngan", "hoat hinh"],
  "che_do": "public",          # public | unlisted | private
  "tre_em": false,             # true neu la noi dung danh cho tre em
  "noi_dung_ai": true          # gan nhan noi dung tong hop/thay doi bang AI
}

Lan chay dau tien se mo trinh duyet de anh Truong dang nhap Google mot lan.
Sau do token luu o token.json, nhung lan sau khong hoi nua.
"""
import json
import os
import sys

from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

GOC = os.path.dirname(os.path.abspath(__file__))
FILE_BIMAT = os.path.join(GOC, "client_secret.json")
FILE_TOKEN = os.path.join(GOC, "token.json")
PHAM_VI = ["https://www.googleapis.com/auth/youtube.upload",
           "https://www.googleapis.com/auth/youtube"]


def lay_dich_vu(kenh=None):
    """kenh=None -> token.json (Ky Su Luoi).
    kenh='naycochuyengi' -> token_naycochuyengi.json."""
    global FILE_TOKEN
    if kenh:
        FILE_TOKEN = os.path.join(GOC, "token_%s.json" % kenh)
    cred = None
    if os.path.exists(FILE_TOKEN):
        cred = Credentials.from_authorized_user_file(FILE_TOKEN, PHAM_VI)
    if not cred or not cred.valid:
        if cred and cred.expired and cred.refresh_token:
            cred.refresh(Request())
        else:
            if not os.path.exists(FILE_BIMAT):
                print("THIEU FILE: " + FILE_BIMAT)
                print("Can tai client_secret.json tu Google Cloud Console ve day.")
                sys.exit(2)
            flow = InstalledAppFlow.from_client_secrets_file(FILE_BIMAT, PHAM_VI)
            print(">>> Dang mo trinh duyet de dang nhap Google. Anh Truong chon tai khoan"
                  " daophuctruong2k1@gmail.com roi bam Cho phep.")
            cred = flow.run_local_server(port=0, prompt="consent")
        with open(FILE_TOKEN, "w", encoding="utf-8") as f:
            f.write(cred.to_json())
        print("Da luu token, lan sau khong hoi nua.")
    return build("youtube", "v3", credentials=cred)


def dang(duong_dan, tt):
    if not os.path.exists(duong_dan):
        print("KHONG CO FILE: " + duong_dan)
        sys.exit(1)

    yt = lay_dich_vu(tt.get("kenh"))

    than = {
        "snippet": {
            "title": tt["tieu_de"][:100],
            "description": tt.get("mo_ta", "")[:5000],
            "tags": tt.get("tu_khoa", [])[:30],
            "categoryId": str(tt.get("the_loai", 1)),  # 1 = Film & Animation
            "defaultLanguage": "vi",
            "defaultAudioLanguage": "vi",
        },
        "status": {
            "privacyStatus": tt.get("che_do", "private"),
            "selfDeclaredMadeForKids": bool(tt.get("tre_em", False)),
            "containsSyntheticMedia": bool(tt.get("noi_dung_ai", True)),
        },
    }

    co = os.path.getsize(duong_dan)
    print("Dang tai len: %s (%.1f MB)" % (os.path.basename(duong_dan), co / 1048576.0))

    media = MediaFileUpload(duong_dan, chunksize=4 * 1024 * 1024, resumable=True,
                            mimetype="video/*")
    yeu_cau = yt.videos().insert(part="snippet,status", body=than, media_body=media)

    phan_hoi = None
    phan_tram_cu = -1
    while phan_hoi is None:
        trang_thai, phan_hoi = yeu_cau.next_chunk()
        if trang_thai:
            pt = int(trang_thai.progress() * 100)
            if pt != phan_tram_cu and pt % 10 == 0:
                print("  ... %d%%" % pt)
                phan_tram_cu = pt

    ma = phan_hoi["id"]
    print("XONG. Ma video: " + ma)
    print("Duong dan: https://www.youtube.com/watch?v=" + ma)

    anh_bia = tt.get("anh_bia")
    if anh_bia and os.path.exists(anh_bia):
        yt.thumbnails().set(videoId=ma, media_body=MediaFileUpload(anh_bia)).execute()
        print("Da dat anh bia.")

    return ma


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[2], "r", encoding="utf-8") as f:
        thong_tin = json.load(f)
    dang(sys.argv[1], thong_tin)
