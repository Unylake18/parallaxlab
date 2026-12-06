"""yt_0074 · parâmetros e relógio das duas cenas Three.js, a partir de ../ancoras.json (fala estimada).
O relógio local de cada cena começa no início da âncora (quadro 0 = primeiro quadro da âncora, 15 fps).
Saídas: helice/timeline.json + timeline.js, harmonografo/timeline.json + timeline.js."""
import json
import math
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ANC = json.loads((AQUI.parent / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
import os
FPS, LEAD = int(os.environ.get("FPS_RENDER", "15")), 0.15


def t_frase(aid, frase):
    fala = ANC[aid]["fala"].split()
    alvo = re.findall(r"\w+", frase.lower())
    k = next(i for i in range(len(fala)) if fala[i:i + len(alvo)] == alvo)
    return round(max(0.0, ANC[aid]["t"][k] - LEAD) * FPS) / FPS


def grava(nome, tl):
    d = AQUI / nome
    d.mkdir(exist_ok=True)
    (d / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")
    (d / "timeline.js").write_text("window.TL = " + json.dumps(tl, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(nome, {k: v for k, v in tl.items() if not isinstance(v, (list, dict))})


# ── hélice (B2-4), v2 ──────────────────────────────────────────────────────────────────────────────────
# Q percorre 4 voltas de passo 2,4 u a ω constante, de "Deixa o ponteiro girando" até o corte para o 2D.
# Câmera: de frente até "Agora vai girando a câmera"; 3 s até a oblíqua (elevação 25°, azimute 35°); parada 3 s; 3 s até a vista lateral; parada.
s_mov = t_frase("B2-4", "Deixa o ponteiro girando")
s_rot = t_frase("B2-4", "Agora vai girando a câmera para o lado")
s_obl = s_rot + 3.0
s_obl_fim = s_obl + 3.0
s_stop = s_obl_fim + 3.0
s_fim = s_stop + 0.8                     # Q chega ao fim da 4ª volta um pouco depois da parada lateral (corte para o 2D)
T = round((s_fim - s_mov) / 4, 6)        # período de vídeo de uma volta (s)
grava("helice", {"fps": FPS, "T": T, "A": 1.2, "P": 2.4, "voltas": 4, "ox": -3.0, "oy": -1.0, "zw": -3.7, "piso_y": -3.0,
                 "s_mov": s_mov, "s_rot": s_rot, "s_obl": round(s_obl, 4), "s_obl_fim": round(s_obl_fim, 4), "s_stop": round(s_stop, 4), "s_fim": round(s_fim, 4),
                 "el_obl": 25.0, "az_obl": 35.0, "q_obl_meio": round((s_obl + 1.5) * FPS), "q_stop": round(s_stop * FPS), "n_quadros": round(s_fim * FPS) + 2 * FPS})

# ── harmonógrafo (B3-6, parte 2), v2 ──────────────────────────────────────────────────────────────────────
# papel (prancheta 6 × 4 u, cantos em inteiros) só em x; caneta só em y; razão 2 : 3, δ = π/4; decaimento só visual (≤ 6 laços).
# Câmera: diagonal (35° acima do tampo) → de cima em 3 s, logo no começo; parada até o fim.
s_ini = t_frase("B3-6", "E é isso que o harmonógrafo faz")
dur_anc = ANC["B3-6"]["dur"]
s_fim = round((dur_anc - 1.6) * FPS) / FPS          # quadro final ~1,6 s antes do fim da âncora
tau_end = 11.75 * math.pi                            # 2τ = 23,5π ⇒ cos 2τ = 0: o papel termina centrado; 5,9 repetições da figura
grava("harmonografo", {"fps": FPS, "s_ini": s_ini, "s_fim": s_fim, "s_cam0": round(s_ini + 1.0, 4), "s_cam1": round(s_ini + 4.0, 4),
                       "q_fim": round(s_fim * FPS), "q_cima": round((s_ini + 4.0) * FPS), "n_quadros": round(s_fim * FPS) + 3 * FPS, "tau_end": tau_end,
                       "ax": 2.5, "ay": 1.5, "cx": 0.0, "cy": 0.0, "decai": 14.0, "delta": math.pi / 4, "papel": [-3.0, -2.0, 3.0, 2.0],
                       "mesa": [-6.0, -3.0, 6.0, 3.0], "el0": 35.0})
