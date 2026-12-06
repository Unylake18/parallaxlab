"""Transcreve as amostras de voz (scribe_v1) para conferir a pronúncia sem ouvir."""
import json, os, re, sys, uuid, urllib.request
from pathlib import Path
P = Path(__file__).resolve().parent
for f in sorted((P / "audio" / "amostra").glob("*.wav")):
    b = uuid.uuid4().hex
    corpo = (f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v1\r\n--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\npor\r\n'
             f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n').encode() + f.read_bytes() + f'\r\n--{b}--\r\n'.encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=corpo, method="POST", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"], "Content-Type": f"multipart/form-data; boundary={b}"})
    r = json.loads(urllib.request.urlopen(req, timeout=300).read())
    print(f.stem, "|", r["text"])
