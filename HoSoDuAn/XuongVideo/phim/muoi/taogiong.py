# Tao giong cho tung cau trong kich ban, roi do do dai THAT bang so frame WAV.
# Chay bang venv rieng: C:\Users\Admin\Pictures\XuongVideo\giongviet-venv
import json, os, sys, wave
import soundfile as sf
from vieneu import Vieneu

D = os.path.dirname(os.path.abspath(__file__))
kb = json.load(open(os.path.join(D, 'kichban.json'), encoding='utf-8'))
raGiong = os.path.join(D, 'giong')
os.makedirs(raGiong, exist_ok=True)

tts = Vieneu(backbone_device='cpu', codec_device='cpu')
ten = kb['giong']
# get_preset_voice nhan TEN GON ('Hai Dang'), khong phai dong mo ta co dau sao
print('dung giong:', ten)
voice = tts.get_preset_voice(ten)

dai = {}
for c in kb['canh']:
    f = os.path.join(raGiong, c['id'] + '.wav')
    if not os.path.exists(f):
        wav = tts.infer(c['loi'], voice=voice)
        sf.write(f, wav, tts.sample_rate)   # KHONG ghi cung: v3turbo la 48000 Hz
    w = wave.open(f); giay = w.getnframes() / w.getframerate(); w.close()
    dai[c['id']] = round(giay, 3)
    print(c['id'], dai[c['id']], 'giay |', c['loi'][:38])

json.dump(dai, open(os.path.join(D, 'dodai.json'), 'w'), indent=1)
print('TONG LOI NOI:', round(sum(dai.values()), 2), 'giay')
