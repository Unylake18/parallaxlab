"""yt_0083 · P3D · pêndulo de Wilberforce: física (RK4, h = 1/240 s), planos de render Three.js e timeline.json.
Física (números de desenho; não vão para a tela nem para a fala):
  m z̈ = −k z − (ε/2) θ,  I θ̈ = −δ θ − (ε/2) z;  m = 0,5 kg, k = 8 N/m, I = 1,0e−4 kg·m², δ = 1,6e−3 N·m, ε = 0,0267 N.
  z(0) = −6 cm, θ(0) = 0, parados. Modos: u = √m z, w = √I θ; modo 1 u = w, modo 2 u = −w (amplitude 3 cm).
Sequências a 15 fps (quadro f ↔ t = f/15):
  principal: 0,8 s de puxão (equilíbrio → −6 cm, suave) + física τ = t − 0,8 até 34 s;
  modos: duas miniaturas (escala 0,62) em modo puro, rastro de hélice (2 períodos) na ponta de um braço.
Uso: python wil83.py [960|1920] [f0 f1]   → threejs/ped/*.json, renders/v1/wilberforce/<res>/…, threejs/timeline.json"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np

import os
U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v2")
M, K, I_, DEL, EPS = 0.5, 8.0, 1.0e-4, 1.6e-3, 0.0267
Z0 = -0.06
FPS = int(os.environ.get("FPS3D", "15"))           # 15 (preview 540p15) ou 30 (1080p30)
SUF = "" if FPS == 15 else f"_{FPS}"
T_PUXA = 0.8
T_PRIN = 60.0
T_MODOS = 40.0
U_M = 0.8 / 0.06            # m → u: 6 cm = 0,8 u (escala de desenho do Wilberforce)


def rk4(z0, th0, tmax, h=1 / 240):
    n = int(math.ceil(tmax / h))
    h = tmax / n
    Y = np.empty((n + 1, 4))
    Y[0] = (z0, th0, 0.0, 0.0)

    def f(y):
        return np.array([y[2], y[3], (-K * y[0] - EPS / 2 * y[1]) / M, (-DEL * y[1] - EPS / 2 * y[0]) / I_])
    y = Y[0].copy()
    for i in range(n):
        k1 = f(y); k2 = f(y + h / 2 * k1); k3 = f(y + h / 2 * k2); k4 = f(y + h * k3)
        y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        Y[i + 1] = y
    return np.linspace(0, tmax, n + 1), Y, h


def energias(Y):
    e0 = 0.5 * K * Z0 ** 2
    esd = (0.5 * K * Y[:, 0] ** 2 + 0.5 * M * Y[:, 2] ** 2) / e0
    egi = (0.5 * DEL * Y[:, 1] ** 2 + 0.5 * I_ * Y[:, 3] ** 2) / e0
    return esd, egi


def suave(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def principal():
    T, Y, h = rk4(Z0, 0.0, T_PRIN - T_PUXA + 0.5)
    esd, egi = energias(Y)
    nq = int(T_PRIN * FPS) + 1
    out = []
    for f in range(nq):
        t = f / FPS
        if t < T_PUXA:
            z, th, a, b = Z0 * suave(t / T_PUXA), 0.0, 0.0, 0.0
            e1 = suave(t / T_PUXA) ** 2
            e2 = 0.0
            tau = None
        else:
            tau = t - T_PUXA
            j = int(round(tau / h))
            z, th = Y[j, 0], Y[j, 1]
            e1, e2 = esd[j], egi[j]
        out.append({"f": f, "t": round(t, 4), "tau": None if tau is None else round(tau, 4), "z_cm": round(z * 100, 4),
                    "th_rad": round(float(th), 5), "th_grau": round(math.degrees(th), 3),
                    "E_sobe_desce": round(float(min(1, max(0, e1))), 5), "E_gira": round(float(min(1, max(0, e2))), 5),
                    "E_sd_bruto": round(float(e1), 5), "E_gi_bruto": round(float(e2), 5),
                    "z_u": round(z * U_M, 5), "spec": {"cena": "principal", "z": z * U_M, "th": float(th)}})
    return out, (T, Y, h, esd, egi)


def modos():
    c = EPS / (2 * math.sqrt(M * I_))
    wa, wb = math.sqrt(K / M + c), math.sqrt(K / M - c)     # modo 1 (u = w) e modo 2 (u = −w)
    a_z = 0.025
    a_th = math.sqrt(M / I_) * a_z
    nq = int(T_MODOS * FPS) + 1
    out = []
    for f in range(nq):
        t = f / FPS
        ms = []
        for w, sg in ((wa, 1), (wb, -1)):
            z = a_z * math.cos(w * t)
            th = sg * a_th * math.cos(w * t)
            ms.append({"z": z * U_M, "th": th})
        out.append({"f": f, "t": round(t, 4), "spec": {"cena": "modos", "modos": ms}})
    return out, (wa, wb, a_th)


def plano(seq, nome, res, f0=0, f1=None):
    w, h = (1920, 1080) if res == 1920 else (960, 540)
    d = U / "renders" / RODADA / "wilberforce" / f"{nome}_{w}x{h}{SUF}"
    qs = [{"spec": q["spec"], "out": str(d / f"f{q['f']:04d}.png")} for q in seq[f0:f1]]
    ped = U / "threejs" / "ped"
    ped.mkdir(parents=True, exist_ok=True)
    arq = ped / f"{nome}_{w}x{h}{SUF}_{f0}_{f1}.json"
    arq.write_text(json.dumps({"w": w, "h": h, "quadros": qs, "pontos": str(ped / f"pts_{nome}_{w}x{h}{SUF}_{f0}_{f1}.json")}), encoding="utf-8")
    return arq


if __name__ == "__main__":
    res = int(sys.argv[1]) if len(sys.argv) > 1 else 960
    rng = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, None)
    seqp, (T, Y, h, esd, egi) = principal()
    seqm, (wa, wb, a_th) = modos()
    # resumo físico (dinâmica)
    j66 = int(round(6.6 / h))
    jmx = int(np.argmax(np.abs(Y[: int(round(10 / h)), 1])))
    jv = int(round(13.3 / h))
    rel = [
        f"Wilberforce RK4 h = {h:.5f} s; z0 = {Z0 * 100:.1f} cm; ω(sobe-desce) = {math.sqrt(K / M):.3f}, ω(giro) = {math.sqrt(DEL / I_):.3f} rad/s",
        f"modos: ω₁ = {wa:.4f}, ω₂ = {wb:.4f}, Δω = {wa - wb:.4f} rad/s; giro do modo puro (3 cm) = {math.degrees(a_th):.1f}°",
        f"energia do sobe-desce mínima em 0–10 s: {esd[: int(round(10 / h))].min() * 100:.3f} % em t = {T[int(np.argmin(esd[: int(round(10 / h))]))]:.2f} s",
        f"giro máximo em 0–10 s: {math.degrees(abs(Y[jmx, 1])):.1f}° em t = {T[jmx]:.2f} s; energia do giro máx. {egi[: int(round(10 / h))].max() * 100:.3f} %",
        f"em 13,3 s: sobe-desce {esd[jv] * 100:.2f} %, giro {egi[jv] * 100:.2f} %; máx. de (E_sd + E_gi) − 1 = {(esd + egi).max() * 100 - 100:.3f} % (folga do acoplamento, barras limitadas a [0, 1])",
    ]
    (U / "renders" / RODADA / "qa").mkdir(parents=True, exist_ok=True)
    (U / "threejs" / "fisica_wilberforce.txt").write_text("\n".join(rel) + "\n", encoding="utf-8")
    print("\n".join(rel))
    if res == 0:
        sys.exit(0)
    planos = [plano(seqp, "principal", res, *rng), plano(seqm, "modos", res, *rng)]
    for p in planos:
        r_ = subprocess.run(["node", "r83.js", str(p)], cwd=U / "threejs", capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(r_.stdout[-600:], r_.stderr[-600:])
        with open(U / "threejs" / "custo3d.txt", "a", encoding="utf-8") as fh:
            fh.write(r_.stdout.strip().splitlines()[-1] + "\n" if r_.stdout.strip() else f"{p.name}: FALHOU\n")
    # timeline.json (sempre da sequência principal; pontos de tela do último render)
    pts_arq = sorted((U / "threejs" / "ped").glob(f"pts_principal_1920x1080{SUF}_*.json")) or sorted((U / "threejs" / "ped").glob(f"pts_principal_*{SUF}_*.json"))
    pts = {}
    for a in pts_arq:
        pts.update(json.loads(a.read_text(encoding="utf-8")))
    tl = []
    for q in seqp:
        e = {k: v for k, v in q.items() if k != "spec"}
        p = pts.get(f"f{q['f']:04d}.png")
        if p:
            e["px_massa"] = p.get("massa")
            e["px_porcas"] = p.get("porcas")
            e["px_base"] = p.get("base")
        tl.append(e)
    (U / "threejs" / f"timeline{SUF}.json").write_text(json.dumps({"fps": FPS, "t_puxa": T_PUXA, "quadros": tl,
                                                              "modos": {"w1": wa, "w2": wb, "giro_grau": math.degrees(a_th)}},
                                                             ensure_ascii=False), encoding="utf-8")
    ptm_arq = sorted((U / "threejs" / "ped").glob(f"pts_modos_1920x1080{SUF}_*.json")) or sorted((U / "threejs" / "ped").glob(f"pts_modos_*{SUF}_*.json"))
    ptm = {}
    for a in ptm_arq:
        ptm.update(json.loads(a.read_text(encoding="utf-8")))
    tm = []
    for q in seqm:
        p = ptm.get(f"f{q['f']:04d}.png")
        e = {"f": q["f"], "t": q["t"], "modos": [{"z_u": m["z"], "th_rad": m["th"]} for m in q["spec"]["modos"]]}
        if p and p.get("modos"):
            for mm, pp in zip(e["modos"], p["modos"]):
                mm["px_massa"], mm["px_ponta"] = pp["massa"], pp["ponta"]
        tm.append(e)
    (U / "threejs" / f"timeline_modos{SUF}.json").write_text(json.dumps({"fps": FPS, "quadros": tm}, ensure_ascii=False), encoding="utf-8")
    print("timeline", len(tl), "modos", len(tm))
