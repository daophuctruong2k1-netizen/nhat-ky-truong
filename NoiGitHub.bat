@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo  Noi thu muc NhatKy voi kho GitHub (lam 1 lan duy nhat)
echo  1. Dung kho nhat ky da tao ben claude.ai (hoac tao moi PRIVATE tai https://github.com/new)
echo  2. Chep dia chi kho, dang: https://github.com/TEN_ANH/nhat-ky.git
echo.
set /p URL= Dan dia chi kho vao day roi Enter: 
git remote remove origin >nul 2>&1
git remote add origin %URL%
echo.
echo  Dang day len lan dau... Neu hien cua so dang nhap GitHub, anh tu dang nhap.
git pull --rebase --allow-unrelated-histories -X theirs origin main
git push -u origin main
echo.
pause
