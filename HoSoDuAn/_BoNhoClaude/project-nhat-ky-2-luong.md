---
name: project-nhat-ky-2-luong
description: Anh Trương's 2-stream journal (personal AI interactions + work plan/result) in Pictures\NhatKy, pushed daily (17:00 task) to a private GitHub repo
metadata:
  type: project
---

Since 28/11/2026, anh Trương keeps a journal in `C:\Users\Admin\Pictures\NhatKy\` with two streams: `1_NhatKy_CaNhan_AI.md` (every interaction with AI, detailed) and `2_NhatKy_CongViec.md` (work done: plan → result → next, plus an open-items table). Entries before 28/11 were back-filled from project records.

**Why:** He wants a record of everything done with AI and a work log of plans vs. results, sent to GitHub every day.

**How to apply:** Scheduled task `nhat-ky-hang-ngay-3` (17:00 every day, recreated 02/12/2026 after the earlier registrations vanished from the app; stale folders `nhat-ky-hang-ngay` and `-2` in .claude\scheduled-tasks are leftovers with no schedule) writes both streams for missed days, snapshots text project docs into HoSoDuAn (secret-pattern files dropped), runs `DayLenGitHub.bat`. First connection: he runs `NoiGitHub.bat` himself (creates a private repo, signs in via Git Credential Manager) — never sign in or enter tokens for him. When he says "ghi nhật ký", append the current session now. Never write secrets or his email into the journal. Commits use placeholder identity "Truong <nhatky@local>". Remote: private repo `nhat-ky-truong` under GitHub user daophuctruong2k1-netizen (created and pushed 28/11/2026 from this machine via browser + git push; claude.ai writes into `chat/`, Code writes repo root). Git Credential Manager on this PC already has his GitHub login. Relates to [[project-nhat-ky-ai]] (different thing: that is the TikTok channel).
