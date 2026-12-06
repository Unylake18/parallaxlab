"""yt_0080 (blocos do gerador do yt_0077): legenda.srt separada (longo: sem vídeo legendado). Blocos de até 2 linhas × 42 caracteres, 2 a 5 s.
Formas faladas → escritas: "ômega zero" → ω₀, "ômega" → ω, "gama" → γ, "pi" → π, "a eme" → AM (só na voz é "a eme").
Tempo do WAV = tempo do vídeo (a voz começa no quadro 0). uso: python gerar_srt.py → legenda.srt."""
import json
import re
from pathlib import Path

U = Path(__file__).resolve().parent
W = json.loads((U / "alinhamento_palavras.json").read_text(encoding="utf-8"))
L, MAXC, DMIN, DMAX = 42, 84, 2.0, 5.0
TROCA = {"ômega": "ω", "gama": "γ", "pi": "π"}


def _limpa(w):
    m = re.fullmatch(r"(\W*)(\w+)(\W*)", w)
    return m.groups() if m else ("", w, "")


W2 = []
for i, w in enumerate(W):
    if w.get("skip"):
        continue
    pre, core, pos = _limpa(w["word"])
    low = core.lower()
    nxt = _limpa(W[i + 1]["word"])[1].lower() if i + 1 < len(W) else ""
    if low in ("ômega", "gama") and nxt == "zero":
        W2.append(dict(w, word=pre + TROCA[low] + "₀" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low == "a" and nxt == "eme":
        W2.append(dict(w, word=pre + "AM" + _limpa(W[i + 1]["word"])[2], end=W[i + 1]["end"]))
        W[i + 1] = dict(W[i + 1], skip=True)
        continue
    if low in TROCA:
        W2.append(dict(w, word=pre + TROCA[low] + pos))
        continue
    W2.append(w)
W = W2


def duas_linhas(t):
    if len(t) <= L:
        return [t]
    p = t.split()
    melhor = None
    for i in range(1, len(p)):
        a, b = " ".join(p[:i]), " ".join(p[i:])
        if len(a) <= L and len(b) <= L:
            c = abs(len(a) - len(b)) - (6 if a[-1] in ",.:;?!…" else 0)
            if melhor is None or c < melhor[0]:
                melhor = (c, [a, b])
    return melhor[1] if melhor else None


blocos, cur = [], []
for i, w in enumerate(W):
    if cur:
        txt = " ".join(x["word"] for x in cur + [w])
        dur = w["end"] - cur[0]["start"]
        ultimo = cur[-1]["word"]
        d0 = cur[-1]["end"] - cur[0]["start"]
        fecha = (len(txt) > MAXC or duas_linhas(txt) is None or dur > DMAX
                 or (ultimo[-1] in ".?!…" and d0 >= DMIN)
                 or (ultimo[-1] in ",:;" and d0 >= DMIN and len(" ".join(x["word"] for x in cur)) > 45))
        if fecha:
            blocos.append(cur)
            cur = []
    cur.append(w)
blocos.append(cur)

srt, durs, maior = [], [], 0
for k, b in enumerate(blocos):
    ini = b[0]["start"]
    prox = blocos[k + 1][0]["start"] if k + 1 < len(blocos) else max(b[-1]["end"] + 1.0, ini + DMIN + 0.1)
    fim = min(prox - 0.04, max(b[-1]["end"] + 0.25, ini + DMIN))
    linhas = duas_linhas(" ".join(x["word"] for x in b))
    maior = max(maior, *map(len, linhas))
    durs.append(fim - ini)
    ts = lambda s: (lambda m: f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}")(int(round(s * 1000)))
    srt.append(f"{k + 1}\n{ts(ini)} --> {ts(fim)}\n" + "\n".join(linhas) + "\n")
(U / "legenda.srt").write_text("\n".join(srt), encoding="utf-8")
fora = [i + 1 for i, d in enumerate(durs) if d < DMIN - 0.01 or d > DMAX + 0.3]

