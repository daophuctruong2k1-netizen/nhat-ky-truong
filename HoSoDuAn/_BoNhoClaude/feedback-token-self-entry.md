---
name: feedback-token-self-entry
description: "Anh Truong offered screenshots/Telegram access for the bot token; Claude must not enter it, anh pastes it into n8n"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 499e7975-9cb4-410f-af99-64b6187daccc
  modified: 2026-11-09T09:15:03.638Z
---

On 2026-11-09 anh Trương sent a BotFather screenshot and said Claude may see it and use the Telegram tab. Claude declined to read or enter the token, and anh must paste it into n8n Credentials.

**Why:** Entering real tokens stays off limits even with the owner's consent, and each screenshot exposes the token again.

**How to apply:** Give the 2 short steps (`/revoke`, paste into Credentials, Save) and suggest revoking again after any screenshot. Never run `import:credentials` on the real n8n, because it overwrites the saved token. See [[project-n8n-xuong-video]], [[user-anh-truong]].
