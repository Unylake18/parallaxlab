"""yt_0081 · amostra de 3 trechos (gama/ômega zero, decimais, 439 Hz) antes da geração completa. Chave só do ambiente."""
import os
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
T = {
    "a_gama_omega0": "[thoughtful] Segunda: compare as duas taxas, gama e ômega zero. Gama menor que ômega zero, o oscilador balança apagando; igual, é o crítico; maior, ele escorre sem balançar.",
    "b_decimais": "[curious] Ele chega no deslocamento máximo, três vírgula sessenta e oito metros, exatamente um segundo depois. [thoughtful] Somando o comprimento natural, o topo do cubo fica a dois vírgula quinze metros do teto.",
    "c_439hz": "[curious] Um clipe de papel preso num dos braços do segundo. Ele fica um pouquinho mais pesado e cai para quatrocentos e trinta e nove hertz, uma diferença de um quarto de por cento. [short pause] O segundo quase não responde.",
}
pasta = AQUI / "audio" / "amostra"
pasta.mkdir(parents=True, exist_ok=True)
for k, txt in T.items():
    mp3 = G.sintetizar(chave, VOZ, MODELO, FMT, txt, "", "", None)
    (pasta / f"{k}.mp3").write_bytes(mp3)
    pcm = G.decodificar_mp3(mp3)
    with wave.open(str(pasta / f"{k}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(44100)
        w.writeframes(pcm)
    print(k, f"{len(pcm) / 2 / 44100:.2f} s", flush=True)
