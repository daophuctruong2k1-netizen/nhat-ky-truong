@echo off
chcp 65001 >nul
title Xuong Video AI
cd /d "%~dp0"
:menu
echo.
echo ================= XUONG VIDEO AI =================
echo  1. Tao prompt anh + video tu kich ban (mien phi)
echo  2. Kiem tra 1 video Gemini (mien phi)
echo  3. Ghep cac clip trong 1 thu muc (mien phi)
echo  4. Chia phim thanh nhieu phan TikTok (mien phi)
echo  5. Tao anh bia TikTok (mien phi)
echo  6. TU DONG tao anh + video qua API (TON PHI, can khoa API)
echo  0. Thoat
set "c="
set /p c=Chon so: 
if "%c%"=="1" goto m1
if "%c%"=="2" goto m2
if "%c%"=="3" goto m3
if "%c%"=="4" goto m4
if "%c%"=="5" goto m5
if "%c%"=="6" goto m6
if "%c%"=="0" exit /b
goto menu
:m1
set /p p=Keo tha THU MUC PHIM vao day roi Enter: 
python xuong.py prompt %p%
goto menu
:m2
set /p p=Keo tha FILE VIDEO vao day roi Enter: 
python xuong.py kiemtra %p%
goto menu
:m3
set /p p=Keo tha THU MUC CLIP: 
set /p o=Duong dan file ket qua (vd C:\Users\Admin\Pictures\Phan5.mp4): 
python xuong.py ghep %p% "%o%"
goto menu
:m4
set /p p=Keo tha FILE PHIM: 
set /p n=Chia thanh may phan: 
python xuong.py chia %p% %n%
goto menu
:m5
set /p p=Keo tha FILE VIDEO: 
set /p g=Lay khung o giay thu: 
set /p s=Ten series: 
set /p b=Nhan (vd TAP 1 - PHAN 4/4): 
set /p l1=Dong tieu de 1: 
set /p l2=Dong tieu de 2: 
python xuong.py bia %p% %g% "%s%" "%b%" "%l1%" "%l2%"
goto menu
:m6
set /p p=Keo tha THU MUC PHIM: 
set /p a=Tu clip (vd T1-C02): 
set /p z=Den clip: 
python xuong.py tudong %p% %a% %z%
goto menu
