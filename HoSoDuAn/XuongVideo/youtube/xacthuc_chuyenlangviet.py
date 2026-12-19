# -*- coding: utf-8 -*-
"""Lay giay phep rieng cho kenh Chuyen Lang Viet.
Luu vao token_chuyenlangviet.json, KHONG dong vao token.json cua kenh Ky Su Luoi."""
import os
from google_auth_oauthlib.flow import InstalledAppFlow

GOC = os.path.dirname(os.path.abspath(__file__))
PHAM_VI = ["https://www.googleapis.com/auth/youtube.upload",
           "https://www.googleapis.com/auth/youtube"]
DICH = os.path.join(GOC, "token_chuyenlangviet.json")

flow = InstalledAppFlow.from_client_secrets_file(
    os.path.join(GOC, "client_secret.json"), PHAM_VI)
cred = flow.run_local_server(
    port=8713, open_browser=False, prompt="consent",
    authorization_prompt_message="MO LINK NAY:\n{url}\n",
    success_message="Xong roi. Anh Truong dong tab nay duoc.")
with open(DICH, "w", encoding="utf-8") as f:
    f.write(cred.to_json())
print("DA LUU TOKEN:", DICH)
