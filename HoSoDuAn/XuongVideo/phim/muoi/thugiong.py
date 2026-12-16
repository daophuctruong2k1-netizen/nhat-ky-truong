# -*- coding: utf-8 -*-
# Tao CUNG MOT CAU bang 2 che do khac nhau de biet mau cu dung che do nao
import soundfile as sf, os
from vieneu import Vieneu
CAU = "Trời càng nắng gắt, diêm dân càng được mùa."
for ten, kw in [('v3turbo', {}), ('standard_v2', {'mode': 'standard', 'gguf_filename': None})]:
    try:
        t = Vieneu(backbone_device='cpu', codec_device='cpu', **kw)
        v = t.get_preset_voice('Hải Đăng')
        sf.write(f'thu_{ten}.wav', t.infer(CAU, voice=v), 24000)
        print(ten, 'XONG')
        del t
    except Exception as e:
        print(ten, 'LOI:', str(e)[:160])
