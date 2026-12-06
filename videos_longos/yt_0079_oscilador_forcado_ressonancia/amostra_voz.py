"""yt_0079 · amostra de 3 trechos (gama/ômega zero, decimais, 439 Hz) antes da geração completa. Chave só do ambiente."""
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
    "a_lhopital": "[thoughtful] No ritmo exato, em cima e embaixo dá zero, uma indeterminação que a regra de L'Hôpital resolve. Então deriva em relação à frequência do motor os dois, em cima e embaixo, e toma o limite.",
    "b_gama": "[thoughtful] Cancela o ômega e arruma: o pico fica na raiz de ômega zero ao quadrado menos duas vezes gama ao quadrado, onde gama é o b sobre dois m, a medida do amortecimento.",
    "c_decimais": "[thoughtful] Na nossa bancada, seis vírgula três centímetros por segundo a mais, sem parar. [thoughtful] Na nossa bancada, quinze vírgula oito centímetros: aquele bloco enlouquecido do começo.",
    "d_delta": "[thoughtful] Na nossa bancada, devagar, o atraso é de dois graus e meio; rápido, de cento e setenta e seis graus. O deslocamento fica atrasado de um ângulo qualquer. Na tela, esse ângulo é o delta.",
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
