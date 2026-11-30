# Nghe video/audio ra chu (tieng Viet), chay hoan toan tren may, khong ton phi.
# Dung: python -I nghe.py <file-hoac-video> <file-ket-qua.txt> [ngon-ngu]
#
# Luu y: doc audio bang ffmpeg roi dua thang mang so vao Whisper,
# vi ban `av` tren may khong tuong thich voi decode_audio cua faster-whisper.

import subprocess
import sys
import pathlib

import numpy as np
from faster_whisper import WhisperModel

nguon = pathlib.Path(sys.argv[1])
ketQua = pathlib.Path(sys.argv[2])
ngonNgu = sys.argv[3] if len(sys.argv) > 3 else "vi"

raw = subprocess.run(
    ["ffmpeg", "-nostdin", "-i", str(nguon),
     "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
    check=True, capture_output=True,
).stdout
audio = np.frombuffer(raw, dtype=np.float32)

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language=ngonNgu, vad_filter=True)

dong = [f"# {nguon.name}",
        f"(ngon ngu: {info.language}, dai {len(audio) / 16000:.0f}s)",
        ""]
for s in segments:
    dong.append(f"[{int(s.start) // 60:02d}:{int(s.start) % 60:02d}] {s.text.strip()}")

ketQua.write_text("\n".join(dong), encoding="utf-8")

# Cua so lenh Windows mac dinh khong in duoc tieng Viet co dau -> in bang utf-8
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
print("\n".join(dong))
