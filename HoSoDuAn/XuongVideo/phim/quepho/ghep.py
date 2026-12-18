# -*- coding: utf-8 -*-
"""Noi cac doan da quay + long giong doc -> MP4 doc hoan chinh."""
import io, json, os, subprocess, glob
D = os.path.dirname(os.path.abspath(__file__))
NGHI = 0.26

kb  = json.load(io.open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
dai = json.load(io.open(os.path.join(D, 'dodai.json'), encoding='utf-8'))

def chay(a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# 1. noi giong doc, chen khoang lang giua cac cau
# file im lang de xen giua cac cau — neu khong hinh va tieng se lech dan
sr = subprocess.run(['ffprobe','-v','error','-show_entries','stream=sample_rate',
                     '-of','csv=p=0', os.path.join(D,'giong','c001.wav')],
                    capture_output=True, text=True).stdout.strip().split(',')[0]
lang = os.path.join(D, 'lang.wav')
chay(['ffmpeg','-y','-f','lavfi','-i',f'anullsrc=r={sr}:cl=mono',
      '-t',str(NGHI),'-c:a','pcm_s16le', lang])

lst = os.path.join(D, 'ds_giong.txt')
with io.open(lst, 'w', encoding='utf-8') as f:
    for c in kb:
        i = f"c{c['so']:03d}"
        f.write(f"file '{os.path.join(D,'giong',i+'.wav')}'\n".replace('\\', '/'))
        f.write(f"file '{lang}'\n".replace('\\', '/'))
tieng = os.path.join(D, 'tieng.wav')
chay(['ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-c:a','pcm_s16le',tieng])
g = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
                    '-of','csv=p=0',tieng], capture_output=True, text=True).stdout.strip()
print(f'  tieng dai {float(g):.1f} giay')
print('giong doc: xong')

# 2. noi cac doan hinh
ds = sorted(glob.glob(os.path.join(D, 'doan', 'd*.mp4')))
if not ds: raise SystemExit('chua co doan nao trong thu muc doan/')
lst2 = os.path.join(D, 'ds_doan.txt')
with io.open(lst2, 'w', encoding='utf-8') as f:
    for p in ds: f.write(f"file '{p}'\n".replace('\\', '/'))
hinh = os.path.join(D, 'hinh_noi.mp4')
chay(['ffmpeg','-y','-f','concat','-safe','0','-i',lst2,'-c','copy',hinh])
print(f'noi {len(ds)} doan hinh: xong')

# 3. hinh + tieng -> ban hoan chinh
ra = os.path.join(D, 'QuePho_doc.mp4')
chay(['ffmpeg','-y','-i',hinh,'-i',tieng,'-map','0:v','-map','1:a',
      '-c:v','copy','-c:a','aac','-b:a','160k','-shortest',
      '-movflags','+faststart', ra])
os.remove(hinh)
g = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration',
                    '-of','csv=p=0',ra], capture_output=True, text=True).stdout.strip()
print(f'XONG: {ra}  {float(g):.0f} giay = {float(g)/60:.2f} phut  '
      f'{os.path.getsize(ra)/1048576:.0f} MB')
