# -*- coding: utf-8 -*-
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
GOC=os.path.dirname(os.path.abspath(__file__))
yt=build("youtube","v3",credentials=Credentials.from_authorized_user_file(os.path.join(GOC,"token.json")))
ch=yt.channels().list(part="contentDetails,snippet,statistics",mine=True).execute()["items"][0]
print("KENH:", ch["snippet"]["title"], "| so video:", ch["statistics"].get("videoCount"))
up=ch["contentDetails"]["relatedPlaylists"]["uploads"]
r=yt.playlistItems().list(part="snippet,status",playlistId=up,maxResults=20).execute()
for it in r["items"]:
    s=it["snippet"]
    print("-", s["publishedAt"][:16].replace("T"," "), "|", s["resourceId"]["videoId"], "|", s["title"][:55])
