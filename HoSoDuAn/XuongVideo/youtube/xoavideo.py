# -*- coding: utf-8 -*-
import os, sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

GOC = os.path.dirname(os.path.abspath(__file__))
cred = Credentials.from_authorized_user_file(os.path.join(GOC, "token.json"))
yt = build("youtube", "v3", credentials=cred)
ma = sys.argv[1]
r = yt.videos().list(part="snippet,contentDetails", id=ma).execute()
if not r["items"]:
    print("KHONG TIM THAY", ma); sys.exit(1)
it = r["items"][0]
print("Sap xoa:", it["snippet"]["title"], "|", it["contentDetails"]["duration"])
yt.videos().delete(id=ma).execute()
print("DA XOA", ma)
