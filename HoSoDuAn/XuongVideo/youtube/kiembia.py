# -*- coding: utf-8 -*-
import os,sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
GOC=os.path.dirname(os.path.abspath(__file__))
yt=build("youtube","v3",credentials=Credentials.from_authorized_user_file(os.path.join(GOC,"token.json")))
r=yt.videos().list(part="snippet,status",id=sys.argv[1]).execute()["items"][0]
t=r["snippet"]["thumbnails"]
print("Tieu de:", r["snippet"]["title"])
print("Cac co anh bia co san:", ", ".join(sorted(t.keys())))
print("Anh bia lon nhat:", t.get("maxres",t.get("standard",t.get("high")))["url"][:95])
