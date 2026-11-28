---
name: project-n8n-xuong-video
description: "n8n install status for the Xuong Video AI automation (Node 22 portable, startup quirk, pending cleanup)"
metadata:
  node_type: memory
  type: project
  originSessionId: 499e7975-9cb4-410f-af99-64b6187daccc
  modified: 2026-11-09T04:22:22.480Z
---

As of 2026-11-09, n8n 2.35.7 runs on portable Node 22 via `C:\Users\Admin\Pictures\ChayN8N_Node22.bat` (port 5678). First start: /healthz returned ok about 60s in, but / and /rest/* gave 404 for roughly another minute before the UI appeared.

**Why:** Node 26 in Program Files cannot run n8n, so the portable install is the only working one.

**How to apply:** Do not treat an early 404 on / as a failure; poll /rest/settings. Cleanup of the broken n8n in %APPDATA%\npm and old .bat/log files (CaiDatN8N.bat, CaiN8N_KhongAdmin.bat, SuaNode22.bat, old logs) was promised only after n8n is confirmed stable. See [[user-anh-truong]].
