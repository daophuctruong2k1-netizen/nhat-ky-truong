# -*- coding: utf-8 -*-
import os,sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
GOC=os.path.dirname(os.path.abspath(__file__))
yt=build("youtube","v3",credentials=Credentials.from_authorized_user_file(os.path.join(GOC,"token.json")))
r=yt.videos().list(part="snippet,status,contentDetails",id=sys.argv[1]).execute()
if not r["items"]: print("KHONG THAY"); sys.exit(1)
i=r["items"][0]
print("Tieu de :", i["snippet"]["title"])
print("Thoi luong:", i["contentDetails"]["duration"])
print("Che do  :", i["status"]["privacyStatus"])
print("Link    : https://www.youtube.com/watch?v="+sys.argv[1])
