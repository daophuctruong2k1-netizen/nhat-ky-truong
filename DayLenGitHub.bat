@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ===== %date% %time% ===== > _log_day.txt
git remote get-url origin >nul 2>&1 || (echo Chua noi kho GitHub. Chay NoiGitHub.bat truoc. >> _log_day.txt & exit /b 1)
"C:\Program Files\Git\bin\bash.exe" _congcu/gom_hoso.sh >> _log_day.txt 2>&1
git add -A >> _log_day.txt 2>&1
git diff --cached --quiet && (echo Khong co gi moi. >> _log_day.txt) || git commit -m "Nhat ky %date%" >> _log_day.txt 2>&1
git pull --rebase -X theirs origin main >> _log_day.txt 2>&1
git push -u origin main >> _log_day.txt 2>&1 && (echo DA DAY LEN GITHUB. >> _log_day.txt) || (echo LOI khi day len GitHub. >> _log_day.txt & exit /b 1)
