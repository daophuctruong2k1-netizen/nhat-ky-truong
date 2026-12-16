#!/usr/bin/env bash
# Gom tài liệu dự án (chữ, không ảnh/video, không log) vào NhatKy/HoSoDuAn
SRC=/c/Users/Admin/Pictures
DST=/c/Users/Admin/Pictures/NhatKy/HoSoDuAn
rm -rf "$DST"; mkdir -p "$DST"
cd "$SRC"
cp CLAUDE.md "$DST/"
for d in lam-phim-hoat-hinh nhat-ky-ai-project/nhat-ky-ai-project Phim2_CanhDaoCuaBa Phim_GoiBanhChungDauTien Phim_TetNayConVe Phim_VeNhaLaCoTet XuongPhim XuongVideo XuongVideoAI_Tool; do
  [ -d "$d" ] || continue
  find "$d" \( -name node_modules -o -name _tam -o -name _kq -o -name 'fscan*' -o -name '.git' \
      -o -name '*venv*' -o -name 'skill-2.5D' -o -name 'skill-video' -o -name 'site-packages' \
      -o -name '_raw' -o -name 'khung' -o -name '_kh' \) -prune -o -type f \
    \( -name '*.md' -o -name '*.txt' -o -name '*.json' -o -name '*.js' -o -name '*.py' -o -name '*.html' -o -name '*.bat' \) \
    -size -500k ! -name 'config.json' ! -name '*log*.txt' -print | while read -r f; do
      mkdir -p "$DST/$(dirname "$f")"; cp "$f" "$DST/$f"; done
done
# Bộ nhớ Claude (quy tắc làm việc)
mkdir -p "$DST/_BoNhoClaude"; cp /c/Users/Admin/.claude/projects/C--Users-Admin-Pictures/memory/*.md "$DST/_BoNhoClaude/"
# Chặn bí mật: file nào có dạng token/khoá thì bỏ khỏi gói
grep -rlE 'EAA[A-Za-z0-9]{50,}|ya29\.[A-Za-z0-9_-]{20,}|1//[A-Za-z0-9_-]{30,}|[0-9]{8,10}:[A-Za-z0-9_-]{35}|sk-[A-Za-z0-9_-]{20,}|AIza[0-9A-Za-z_-]{35}|AQ\.[A-Za-z0-9_.-]{30,}|ghp_[A-Za-z0-9]{30,}|(api[_-]?key|token|password|secret)"?\s*[:=]\s*"[^"<> ]{12,}' "$DST" | while read -r f; do echo "BO (nghi co bi mat): $f"; rm -f "$f"; done
echo "So file: $(find "$DST" -type f | wc -l)  Dung luong: $(du -sh "$DST" | cut -f1)"
