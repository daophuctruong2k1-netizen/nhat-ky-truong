import os,hashlib,pathlib
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
os.environ['HF_HUB_OFFLINE']='1'
import numpy as np, soundfile as sf, torch
from omnivoice import OmniVoice
ref=Path('ref.wav')
reft='Làm vợ vua thì mỗi tháng được trả lương bao nhiêu?'
M='D:/gh-video/hf/hub/models--k2-fsa--OmniVoice/snapshots/3fc979d1cd72492cd679c5ac2611e0d7ac047ba1'
model=OmniVoice.from_pretrained(M,device_map='cuda:0',dtype=torch.float16)
Path('audio').mkdir(exist_ok=True)
for i,line in enumerate(Path('loi.txt').read_text('utf-8-sig').splitlines(),1):
 if not line.strip():continue
 target=Path(f'audio/{i:02d}.wav')
 if target.exists():continue
 torch.manual_seed(1)
 a=model.generate(text=line,ref_audio=str(ref),ref_text=reft,language="vi",num_step=16)[0]
 if hasattr(a,'detach'):a=a.detach().float().cpu().numpy()
 sf.write(target,np.squeeze(a),24000,subtype='PCM_16')
 print(i,flush=True)
