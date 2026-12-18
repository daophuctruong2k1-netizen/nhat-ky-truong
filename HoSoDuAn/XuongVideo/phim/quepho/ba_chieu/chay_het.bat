@echo off
cd /d "C:\Users\Admin\Pictures\XuongVideo\phim\quepho\ba_chieu"
for %%t in (lang_que thanh_pho ruong ven_song dau_cau quan_hanh hien_nha phong_tro ao_chet) do (
  "D:\blender\blender-4.5.9-windows-x64\blender.exe" -b -P nen3d.py -- %%t doc toan,trung,ben_hong,tren_xuong,toan_cao
)
echo HET > doc\_xong.txt
