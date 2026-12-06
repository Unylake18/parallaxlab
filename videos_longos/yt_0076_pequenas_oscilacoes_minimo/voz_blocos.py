"""yt_0076 final (copiado do yt_0074): a mesma síntese do videos/gerar_voz_elevenlabs.py (mesmos blocos, voz, modelo e formato), mas guardando o mp3 de cada
bloco em audio/blocos/ (um bloco já pago não é pedido de novo) e repetindo só o bloco que falhou por erro de rede (até 4 tentativas).
A chave vem só de ELEVENLABS_API_KEY no ambiente; nunca é gravada.
uso: uv run --no-sync python voz_blocos.py audio/narracao_v1.wav"""
import os
import sys
import time
import urllib.error
import wave
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "videos"))
import gerar_voz_elevenlabs as G  # noqa: E402

VOZ, MODELO, FMT = "qw7jgPZWOKrl10GsjQ82", "eleven_v4", "mp3_44100_192"
chave = os.environ.get("ELEVENLABS_API_KEY")
if not chave:
    sys.exit("Defina ELEVENLABS_API_KEY no ambiente.")
partes = G.blocos(G.extrair((AQUI / "narracao_tags.md").read_text(encoding="utf-8"), "## Texto corrido (para gravação)"), 4500)
print(f"{len(partes)} bloco(s): {[len(b) for b in partes]} caracteres", flush=True)
pasta = AQUI / "audio" / "blocos"
pasta.mkdir(parents=True, exist_ok=True)
pcm = b""
for i, b in enumerate(partes):
    arq = pasta / f"bloco_{i + 1}.mp3"
    if not arq.is_file():
        for k in range(4):
            try:
                print(f"bloco {i + 1}/{len(partes)} tentativa {k + 1} ...", flush=True)
                arq.write_bytes(G.sintetizar(chave, VOZ, MODELO, FMT, b, "", "", None))
                break
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                print(f"  falha de rede: {type(e).__name__}; nova tentativa em 30 s", flush=True)
                time.sleep(30)
        else:
            sys.exit(f"bloco {i + 1}: 4 falhas de rede")
    else:
        print(f"bloco {i + 1}/{len(partes)} já em disco", flush=True)
    pcm += G.decodificar_mp3(arq.read_bytes())
saida = AQUI / sys.argv[1]
with wave.open(str(saida), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(G.TAXAS[FMT])
    w.writeframes(pcm)
print(f"{saida.name}: {len(pcm) / 2 / G.TAXAS[FMT]:.1f} s")
