"""Transcreve áudio (ogg/opus/mp3/wav/m4a) para texto em português.

Uso:
    uv run --python 3.12 --with faster-whisper python transcribe.py <audio> [modelo]

Saída: segmentos com timestamp no stdout + transcrição completa em /tmp/transcricao.txt

Notas:
- Decodifica o áudio com o ffmpeg do sistema (evita incompatibilidade faster-whisper/PyAV).
- Roda em CPU (int8).
"""
import subprocess
import sys

import numpy as np


def ffmpeg_decode(path, sampling_rate=16000):
    cmd = [
        "ffmpeg", "-v", "error", "-i", path,
        "-ac", "1", "-ar", str(sampling_rate), "-f", "wav", "-",
    ]
    out = subprocess.run(cmd, capture_output=True, check=True).stdout
    data = out[44:]  # pula o cabeçalho WAV de 44 bytes
    return np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0


import faster_whisper.transcribe as _fwt  # noqa: E402

_fwt.decode_audio = ffmpeg_decode

from faster_whisper import WhisperModel  # noqa: E402

audio = sys.argv[1]
model_name = sys.argv[2] if len(sys.argv) > 2 else "small"

model = WhisperModel(model_name, device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="pt", beam_size=5)

print(f"IDIOMA: {info.language} (prob={info.language_probability:.2f})")
print(f"DURACAO: {info.duration:.1f}s")
print("=" * 60)

full = []
for s in segments:
    line = f"[{s.start:.1f}-{s.end:.1f}] {s.text.strip()}"
    print(line)
    full.append(line)

with open("/tmp/transcricao.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(full))
