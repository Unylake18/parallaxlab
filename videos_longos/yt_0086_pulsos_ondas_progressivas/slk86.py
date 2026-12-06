"""yt_0086 · B2-1 · slinky Three.js v2 (planta oblíqua): física das duas molas, planos de render por quadro e timeline.json.
Transversal (mesa de cima): y(x, t) = Σ h(t − T_k − x/v), pulso de referência A_t = 0,20 m, b = 0,30 m, v = 1,0 m/s, um pulso
novo a cada P = 2,4 s (o pico passa pela mão em T_k = 1,5 + P k s). Longitudinal (mesa de baixo): u(x, t) igual, com
A_l = 0,25 m, ao longo da mola (na frente do pico ∂u/∂x < 0: COMPRESSÃO; atrás ∂u/∂x > 0: RAREFAÇÃO).
Uso: python slk86.py [960|1920]  → renders/v1/slinky/<camada>_<res>/fNNNN.png, threejs/slinky/timeline.json"""
import json
import math
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v1")
FPS = int(os.environ.get("FPS3D", "15"))
SUF = "" if FPS == 15 else f"_{FPS}"
B, V, P = 0.30, 1.0, 2.4
A_T, A_L = 0.20, 0.25
S1, S2 = 6.5 * B, 11.0 * B
T_TOP, T_BOT = 66.0, 50.0          # duração das sequências (s)
T_FIRST = 1.0                      # o 1º pico passa pela mão em t = 1,0 s
XS = np.linspace(0.0, 2.0, 161)
PINT = 22                          # espira pintada (repouso em x = −4)


def ss(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * (3 - 2 * u)


def h(tau, A):
    s = -V * np.asarray(tau, float)
    return A * B * B / (B * B + s * s) * ss((S2 - s) / (S2 - S1)) * ss((s + S2) / (S2 - S1))


def T0s(tmax):
    return [T_FIRST + P * k for k in range(int((tmax + 4) / P) + 2)]


def desl(t, A, tmax):
    y = np.zeros_like(XS)
    for T0 in T0s(tmax):
        y += h(t - T0 - XS / V, A)
    return y


def picos(t, tmax):
    """posições (m) dos picos dentro da mola em t."""
    return [V * (t - T0) for T0 in T0s(tmax) if 0.0 <= V * (t - T0) <= 2.0]


def seq(nome, tmax, longit, A):
    out = []
    for f in range(int(tmax * FPS) + 1):
        t = f / FPS
        d = desl(t, A, tmax)
        pk = picos(t, tmax)
        p = max(pk) if pk else None
        q = None
        if p is not None:
            q = [max(0.02, p - 0.65), max(0.02, p - 0.03), min(1.98, p + 0.03), min(1.98, p + 0.65)] if longit else [p]
        out.append({"f": f, "t": round(t, 4), "pk_m": None if p is None else round(p, 4), "h0": round(float(d[0]) * 3.0, 5),
                    "spec": {nome: {"d": [round(float(v), 5) for v in d], "longit": longit, "pint": PINT, "pk": p, "q": q}}})
    return out


def plano(sq, nome, res):
    w, h_ = (1920, 1080) if res == 1920 else (960, 540)
    d = U / "renders" / "v1" / "slinky" / f"{nome}_{w}x{h_}{SUF}"
    qs = [{"spec": q["spec"], "out": str(d / f"f{q['f']:04d}.png")} for q in sq]
    ped = U / "threejs" / "slinky" / "ped"
    ped.mkdir(parents=True, exist_ok=True)
    arq = ped / f"{nome}_{w}x{h_}{SUF}.json"
    arq.write_text(json.dumps({"w": w, "h": h_, "quadros": qs, "pontos": str(ped / f"pts_{nome}_{w}x{h_}{SUF}.json")}), encoding="utf-8")
    return arq


if __name__ == "__main__":
    res = int(sys.argv[1]) if len(sys.argv) > 1 else 960
    st, sb = seq("top", T_TOP, False, A_T), seq("bot", T_BOT, True, A_L)
    xs = XS
    rel = []
    T0 = T_FIRST
    y = desl(T0 + 1.0, A_T, T_TOP)
    rel.append(f"transversal, pico em 1,0 m: y máx {y.max():.4f} m ({3 * y.max():.3f} u), pico em {xs[np.argmax(y)]:.3f} m")
    u = desl(T0 + 1.0, A_L, T_BOT)
    du = np.gradient(u, xs)
    kp = int(np.argmax(u))
    esp = (6.0 / 44) * (1 + 1.0 * du)             # u de x por espira (3 u/m · 2 m/44 · (1 + du/dx_m)) → ver qa
    rel.append(f"longitudinal, pico em 1,0 m: u máx {u.max():.4f} m ({3 * u.max():.3f} u); ∂u/∂x mín {du.min():+.3f} em {xs[np.argmin(du)]:.3f} m "
               f"({'COMPRESSÃO à direita (frente)' if xs[np.argmin(du)] > xs[kp] else 'ERRO'}); máx {du.max():+.3f} em {xs[np.argmax(du)]:.3f} m "
               f"({'RAREFAÇÃO à esquerda (atrás)' if xs[np.argmax(du)] < xs[kp] else 'ERRO'})")
    rel.append(f"espaçamento das espiras no instante do alvo: mínimo {esp.min() * 120:.2f} px, máximo {esp.max() * 120:.2f} px (repouso {6.0 / 44 * 120:.2f} px)")
    (U / "threejs" / "slinky" / "fisica_slinky.txt").write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("\n".join(rel))
    # maior intervalo sem pico dentro de cada mesa
    for nome, tmax in (("top", T_TOP), ("bot", T_BOT)):
        sem, mx, ini = False, 0.0, 0.0
        for f in range(int(tmax * FPS) + 1):
            t = f / FPS
            tem = bool(picos(t, tmax))
            if not tem and not sem:
                sem, ini = True, t
            if tem and sem:
                sem = False
                mx = max(mx, t - ini)
        with open(U / "threejs" / "slinky" / "fisica_slinky.txt", "a", encoding="utf-8") as fh:
            fh.write(f"maior intervalo sem pico dentro da mola ({nome}): {mx:.2f} s (período {P} s)\n")
    if res:
        for sq, nome in ((st, "top"), (sb, "bot")):
            p = plano(sq, nome, res)
            r_ = subprocess.run(["node", "r86.js", str(p)], cwd=U / "threejs" / "slinky", capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(r_.stdout[-300:], r_.stderr[-800:])
            with open(U / "threejs" / "slinky" / "custo3d.txt", "a", encoding="utf-8") as fh:
                fh.write((r_.stdout.strip().splitlines() or [f"{p.name}: FALHOU"])[-1] + "\n")
    tl = {"fps": FPS, "T_first": T_FIRST, "P": P, "u_m": 3.0, "camadas": {}}
    for sq, nome in ((st, "top"), (sb, "bot")):
        arqs = sorted((U / "threejs" / "slinky" / "ped").glob(f"pts_{nome}_1920x1080{SUF}.json")) or \
            sorted((U / "threejs" / "slinky" / "ped").glob(f"pts_{nome}_*{SUF}.json"))
        pts = json.loads(arqs[0].read_text(encoding="utf-8")) if arqs else {}
        qq = []
        for q in sq:
            e = {"f": q["f"], "t": q["t"], "pk_m": q["pk_m"], "h0": q["h0"]}
            p = pts.get(f"f{q['f']:04d}.png", {}).get(nome)
            if p:
                e.update({k: p[k] for k in p})
            qq.append(e)
        tl["camadas"][nome] = qq
    (U / "threejs" / "slinky" / f"timeline{SUF}.json").write_text(json.dumps(tl), encoding="utf-8")
    print("timeline", {k: len(v) for k, v in tl["camadas"].items()})
