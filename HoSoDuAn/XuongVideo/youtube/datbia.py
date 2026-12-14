# -*- coding: utf-8 -*-
import os,sys
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
GOC=os.path.dirname(os.path.abspath(__file__))
yt=build("youtube","v3",credentials=Credentials.from_authorized_user_file(os.path.join(GOC,"token.json")))
ma, bia = sys.argv[1], sys.argv[2]
yt.thumbnails().set(videoId=ma, media_body=MediaFileUpload(bia)).execute()
print("DA DAT ANH BIA cho", ma)
