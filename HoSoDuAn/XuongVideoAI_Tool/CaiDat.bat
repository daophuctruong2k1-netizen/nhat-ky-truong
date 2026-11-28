@echo off
chcp 65001 >nul
title Cai dat Xuong Video AI
echo === Cai Python va ffmpeg (can mang, chi lam 1 lan) ===
where python >nul 2>nul || winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
where ffmpeg >nul 2>nul || winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
echo === Cai thu vien Python ===
python -m pip install --upgrade openpyxl pillow openai google-genai
if not exist "%~dp0config.json" copy "%~dp0config.example.json" "%~dp0config.json"
echo.
echo XONG. Dong cua so nay, mo lai may (hoac mo cua so moi) roi chay XuongVideoAI.bat
pause
