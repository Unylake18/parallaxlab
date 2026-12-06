"""yt_0085 · tomadas curtas de teste antes do WAV inteiro: kappa, ômega, téta, delta, beta, alfa, pi, k, c, u, w, N, A, K, milijoules, micrômetros. Chave só do ambiente.
Gera audio/amostra/*.wav e transcreve cada um (ElevenLabs speech-to-text) para conferir as palavras. Uso: uv run --no-sync python amostra_voz.py"""
import json
import os
import re
import sys
import uuid
import urllib.request
import wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "videos"))
import gerar_voz_elevenlabs as G  # noqa: E402

VOZ, MODELO, FMT = "qw7jgPZWOKrl10GsjQ82", "eleven_v4", "mp3_44100_192"
chave = os.environ.get("ELEVENLABS_API_KEY")
if not chave:
    sys.exit("Defina ELEVENLABS_API_KEY no ambiente.")
texto = (AQUI / "narracao_tags.md").read_text(encoding="utf-8").split("## Texto corrido (para gravação)")[1]


def frase(*chaves):
    """Primeira frase (com a tag do parágrafo) que contém todas as chaves."""
    for par in [p.strip() for p in texto.split("\n\n") if p.strip()]:
        tag = re.match(r"^(\[[^\]]*\])", par)
        for s in re.split(r"(?<=[.?!:])\s+", par):
            if all(c.lower() in s.lower() for c in chaves):
                return (tag.group(1) + " " if tag and not s.startswith("[") else "") + s
    sys.exit(f"sem frase com {chaves}")


def junta(*chs):
    """frases (cada uma com as suas chaves) numa tomada só: a tag do 1º parágrafo no começo, sem tags nas demais"""
    fs = [frase(*c) for c in chs]
    return " ".join([fs[0]] + [re.sub(r"^\[[^\]]*\]\s*", "", f) for f in fs[1:]])


T = {"a_kappa_omega": junta(("duas vezes kappa",), ("Procurando a frequência ômega",)),
     "b_teta_delta_c": junta(("O ângulo téta",), ("Aqui delta é a desafinação",)),
     "c_alfa_beta_pi": junta(("alfa vezes z um mais beta",), ("dez vezes o seno de n pi",)),
     "d_k_u_w": junta(("de constante k",), ("variação da distância entre eles, u",), ("u e w",)),
     "e_N_A_K": junta(("número de contas N cresce",), ("Chamando de K",), ("amplitude inicial A de cinco",)),
     "f_unidades": junta(("Somando as três molas",), ("quatro vírgula vinte e seis micrômetros",))}
pasta = AQUI / "audio" / "amostra"
pasta.mkdir(parents=True, exist_ok=True)


def stt(wav_bytes):
    b = uuid.uuid4().hex
    campos = {"model_id": "scribe_v1", "language_code": "por"}
    corpo = b"".join([f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n'.encode() + v.encode() + b"\r\n" for k, v in campos.items()]) + \
        f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode() + wav_bytes + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=corpo, method="POST",
                                 headers={"xi-api-key": chave, "Content-Type": f"multipart/form-data; boundary={b}"})
    return json.loads(urllib.request.urlopen(req, timeout=300).read()).get("text", "")


for k, txt in T.items():
    print(k, "|", txt[:200], flush=True)
    mp3 = G.sintetizar(chave, VOZ, MODELO, FMT, txt, "", "", None)
    pcm = G.decodificar_mp3(mp3)
    arq = pasta / f"{k}.wav"
    with wave.open(str(arq), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(pcm)
    print("  ", f"{len(pcm) / 2 / 44100:.2f} s | transcrição:", stt(arq.read_bytes()), flush=True)
