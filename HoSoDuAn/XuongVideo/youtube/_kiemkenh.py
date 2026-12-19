# -*- coding: utf-8 -*-
import os, io
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
GOC = os.path.dirname(os.path.abspath(__file__))
cred = Credentials.from_authorized_user_file(os.path.join(GOC, "token_chuyenlangviet.json"))
yt = build("youtube", "v3", credentials=cred)
r = yt.channels().list(part="snippet", mine=True).execute()
it = r["items"][0]
with io.open(os.path.join(GOC, "_kiemkenh.txt"), "w", encoding="utf-8") as f:
    f.write(it["id"] + "\n" + it["snippet"]["title"] + "\n")
