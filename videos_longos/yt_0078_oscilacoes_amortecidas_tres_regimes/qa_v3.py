"""yt_0078 · QA v3 de movimento e de caneta × fala.
Uso: RODADA=v3 python qa_v3.py [LOTE ...]   (lê renders/v3/LOTE.mp4 e log_LOTE.txt; grava renders/v3/qa/)
 - movimento_v3.txt: fração de tela parada por lote (diff entre quadros a 240×135 cinza, limiar 0,02/255 médio) e
   trechos > 6 s sem pixel mudando (portões 13 e 17).
 - pena_ritmo_v3.txt: para cada gatilho escrito com esc_fala: t_pena real × 0,65·dur (portão 18).
"""
import json
import os
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v3")
R = U / "renders" / RODADA
Q = R / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
FPS = 15
LIM = 0.02
MAXPARADO = 6.0


def movimento(lote):
    f = R / f"{lote}.mp4"
    c = av.open(str(f))
    prev, mov = None, []
    for fr in c.decode(video=0):
        g = np.asarray(fr.to_image().convert("L").resize((240, 135), Image.BILINEAR), dtype=np.float32)
        if prev is not None:
            mov.append(float(np.abs(g - prev).mean()) > LIM)
        prev = g
    c.close()
    mov = np.array(mov)
    n = len(mov)
    parado = (~mov).sum() / FPS
    trechos, i = [], 0
    while i < n:
        if not mov[i]:
            j = i
            while j < n and not mov[j]:
                j += 1
            if (j - i) / FPS > MAXPARADO:
                trechos.append((i / FPS, j / FPS))
            i = j
        else:
            i += 1
    return n / FPS, parado, trechos


def ritmo(lote):
    f = U / f"log_{lote}.txt"
    if not f.exists():
        return []
    out = []
    for ln in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[pena-ritmo\] (\S+) (\S+) g(\d+) dur=([\d.]+) t_pena=([\d.]+) ritmo=(\S+)", ln)
        if m:
            out.append((m.group(1), m.group(2), int(m.group(3)), float(m.group(4)), float(m.group(5))))
    return out


if __name__ == "__main__":
    lotes = [a for a in sys.argv[1:] if a in ORDEM] or ORDEM
    linhas, tot_d, tot_p = [], 0.0, 0.0
    for L in lotes:
        if not (R / f"{L}.mp4").exists():
            linhas.append(f"{L}: sem {R / (L + '.mp4')}")
            continue
        d, p, tr = movimento(L)
        tot_d += d
        tot_p += p
        linhas.append(f"{L}: {d:7.2f} s · parado {p:7.2f} s = {100 * p / d:5.1f} % · trechos > {MAXPARADO:.0f} s: {len(tr)}")
        for a, b in tr:
            linhas.append(f"    {a:7.2f}–{b:7.2f} s ({b - a:5.2f} s)  motivo: ?")
    if tot_d:
        linhas.append(f"TOTAL {tot_d:.2f} s · parado {tot_p:.2f} s = {100 * tot_p / tot_d:.1f} % (meta ≤ 25 %)")
    (Q / "movimento_v3.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print("\n".join(linhas))

    rl, bad = [], 0
    for L in lotes:
        ag = {}
        for lote, aid, g, dur, tp in ritmo(L):
            a_ = ag.setdefault((aid, g), [dur, 0.0])
            a_[1] += tp                      # várias sublinhas no mesmo gatilho: soma dos tempos de escrita
        for (aid, g), (dur, tp) in ag.items():
            alvo = min(7.0, max(0.8, 0.65 * dur))
            ok = abs(tp - alvo) <= 0.15 * alvo + 1e-6
            bad += not ok
            rl.append(f"{aid}.{g}: dur {dur:5.2f} s · t_pena {tp:5.2f} s · alvo {alvo:5.2f} s · {'OK' if ok else 'FORA'}")
    rl.append(f"gatilhos com esc_fala: {len(rl)} · fora da tolerância ±15 %: {bad}")
    (Q / "pena_ritmo_v3.txt").write_text("\n".join(rl) + "\n", encoding="utf-8")
    print(rl[-1])
