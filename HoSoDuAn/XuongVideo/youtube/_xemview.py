import io,json
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
cr=Credentials.from_authorized_user_file("token_chuyenlangviet.json")
yt=build("youtube","v3",credentials=cr)
ids="28vbbHuW1zs,nnTvgSVGhH0,lOxQLgxmLnA,sfsYoiod4CE,_N5VjBQ9p_s,faYfYBQChxE,6Z4sSrcYowc,7VYXG8JglOk,oOKqMcnmgCc,GB7YOpkjlwM"
r=yt.videos().list(part="snippet,statistics",id=ids).execute()
out=[]
for v in r["items"]:
    s=v["statistics"]
    out.append("%-6s like %-4s | %s" % (s.get("viewCount","0"), s.get("likeCount","0"), v["snippet"]["title"][:48]))
io.open("_view.txt","w",encoding="utf-8").write("\n".join(out))
