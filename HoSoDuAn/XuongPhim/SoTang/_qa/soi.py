# -*- coding: utf-8 -*-
import sys, subprocess, os, io, json
sys.stdout.reconfigure(encoding="utf-8")
v=sys.argv[1]; code=os.path.splitext(os.path.basename(v))[0]
out=r"C:/Users/Admin/Pictures/XuongPhim/SoTang/_qa/tap2"
os.makedirs(out,exist_ok=True)
def run(a): return subprocess.run(a,capture_output=True,text=True,encoding='utf-8',errors='replace')
# scene cuts
r=run(["ffmpeg","-v","error","-i",v,"-vf","select='gt(scene,0.3)',showinfo","-f","null","-"])
cuts=[l for l in r.stderr.splitlines() if "pts_time" in l]
print("CUTS:",len(cuts))
for l in cuts[:5]: print("  ",l.split("pts_time:")[1].split()[0])
# contact sheet
run(["ffmpeg","-v","error","-i",v,"-vf","fps=1,scale=180:-1,tile=5x2","-frames:v","1",out+"/"+code+"_sheet.png","-y"])
# first/last frame compare
run(["ffmpeg","-v","error","-ss","0.2","-i",v,"-frames:v","1",out+"/"+code+"_f0.png","-y"])
run(["ffmpeg","-v","error","-ss","9.6","-i",v,"-frames:v","1",out+"/"+code+"_f9.png","-y"])
r=run(["ffmpeg","-i",out+"/"+code+"_f0.png","-i",out+"/"+code+"_f9.png","-lavfi","psnr","-f","null","-"])
print("DRIFT:", [l for l in r.stderr.splitlines() if "PSNR" in l])
# transcript
from faster_whisper import WhisperModel
run(["ffmpeg","-v","error","-i",v,"-ar","16000","-ac","1",out+"/"+code+".wav","-y"])
m=WhisperModel("small",device="cpu",compute_type="int8")
import wave,numpy as np
w=wave.open(out+"/"+code+".wav","rb");pcm=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768.0
segs,_=m.transcribe(pcm,language="vi")
for s in segs: print("  %.1f-%.1f %s"%(s.start,s.end,s.text.strip()))
