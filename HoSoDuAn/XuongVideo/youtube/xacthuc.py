# -*- coding: utf-8 -*-
"""Chi lay token mot lan. In ra duong dan de anh Truong tu mo neu trinh duyet khong tu bat."""
import os, sys
from google_auth_oauthlib.flow import InstalledAppFlow

GOC = os.path.dirname(os.path.abspath(__file__))
PHAM_VI = ["https://www.googleapis.com/auth/youtube.upload",
           "https://www.googleapis.com/auth/youtube"]

flow = InstalledAppFlow.from_client_secrets_file(os.path.join(GOC, "client_secret.json"), PHAM_VI)
cred = flow.run_local_server(port=8711, open_browser=False, prompt="consent",
                             authorization_prompt_message="MO LINK NAY:\n{url}\n",
                             success_message="Xong roi. Anh Truong dong tab nay duoc.")
with open(os.path.join(GOC, "token.json"), "w", encoding="utf-8") as f:
    f.write(cred.to_json())
print("DA LUU TOKEN")
