"""yt_0082 · amostra de 3 trechos (ômega um/dois, decimais, Ar₂) antes da geração completa. Chave só do ambiente."""
import os
import re
import sys
import wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "videos"))
import gerar_voz_elevenlabs as G  # noqa: E402

VOZ, MODELO, FMT = "qw7jgPZWOKrl10GsjQ82", "eleven_v4", "mp3_44100_192"
chave = os.environ.get("ELEVENLABS_API_KEY")
if not chave:
    sys.exit("Defina ELEVENLABS_API_KEY no ambiente.")
paras = [p.strip() for p in (AQUI / "narracao_tags.md").read_text(encoding="utf-8").split("## Texto corrido (para gravação)")[1].split("\n\n") if p.strip()]


def acha(*chaves):
    for p in paras:
        if all(c in p for c in chaves):
            return p
    sys.exit(f"sem parágrafo com {chaves}")


T = {"a_omega": acha("ômega um", "raiz"), "b_decimais": acha("um vírgula cinquenta e sete segundo, e esse ritmo"), "c_ar2": acha("seis vírgula seis vezes dez à menos vinte e seis")}
pasta = AQUI / "audio" / "amostra"
pasta.mkdir(parents=True, exist_ok=True)
for k, txt in T.items():
    print(k, "|", txt[:160], flush=True)
    mp3 = G.sintetizar(chave, VOZ, MODELO, FMT, txt, "", "", None)
    (pasta / f"{k}.mp3").write_bytes(mp3)
    pcm = G.decodificar_mp3(mp3)
    with wave.open(str(pasta / f"{k}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(pcm)
    print(k, f"{len(pcm) / 2 / 44100:.2f} s", flush=True)
