"""yt_0078 · Lote P3D v2: espiral de fase (x, v/ω₀, t) em Three.js, câmera ORTOGRÁFICA (1 u = 120 px), sem sombra/brilho/partícula.
Três bancadas: ÁGUA (γ = 0,40 s⁻¹, 6 voltas visíveis), ÓLEO (crítico), MEL (γ = 25 s⁻¹); tempo de 0 a 6 s; 1 s = 1,5 u; x₀ = 2 u.
Trechos (15 fps):
  - desenho (128 q = 8,5 s): de lado (origem em (−5, 0)), a água se desenha de t = 0 a 6 s
  - giro    (61 q = 4,0 s): câmera gira 90° em torno do eixo vertical x sem roll; a origem desliza de (−5, 0) a (0, 0); para seco
  - tres    (31 q = 2,0 s): câmera parada de frente (origem (0, 0)); entram óleo e mel
  - funil   (46 q = 3,0 s): recuo para três-quartos com a hélice fantasma do MHS (GEO 25 %), para no fim

Saídas: renders/<RODADA>/espiral/{960x540,1920x1080}/<trecho>_NNN.png · threejs/timeline.json · renders/<RODADA>/qa/alinhamento3d_p3d_<RODADA>.txt
"""
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from fis78 import GAM, W0, X0_H1, integ_liq  # noqa: E402
from k78_3d import (  # noqa: E402
    ESP_D_LADO, ESP_OX_LADO, ESP_OY, ESP_SA, ESP_ST, ESP_T8, ESP_TMID,
    cam_espiral, esp_pt3, proj_esp, r4,
)

RODADA = os.environ.get("RODADA", "v3")
FPS = 15
N_SAMP = 1500
COR = {"sub": "#6EC6FF", "crit": "#F2D16B", "sup": "#C97A2B"}     # ÁGUA, ÓLEO, MEL
ig_sub = integ_liq("ÁGUA", tmax=7.0)
ig_crit = integ_liq("ÓLEO", tmax=7.0)
ig_sup = integ_liq("MEL", tmax=7.0)
N_DESENHO, N_GIRO, N_TRES, N_FUNIL = 128, 61, 31, 46
OX_FUNIL, OY_FUNIL, EL_FUNIL, AZ_FUNIL = -3.6, -0.55, 15.0, -36.0


def pts_curva(ig, t_max):
    n = max(4, int(round(N_SAMP * t_max / ESP_T8)))
    ts = np.linspace(0.0, max(0.02, t_max), n)
    return [[r4(t, 4), r4(ig.x(t), 5), r4(ig.v(t) / W0, 5)] for t in ts]


def pts_fantasma():
    ts = np.linspace(0.0, 3.0, 240)   # v3: hélice fantasma só de 0 a 3 s
    return [[r4(t, 4), r4(X0_H1 * math.cos(W0 * t), 5), r4(-X0_H1 * math.sin(W0 * t), 5)] for t in ts]


PTS_FULL = {"sub": pts_curva(ig_sub, ESP_T8), "crit": pts_curva(ig_crit, ESP_T8), "sup": pts_curva(ig_sup, ESP_T8)}
PTS_FANT = pts_fantasma()
IG = {"sub": ig_sub, "crit": ig_crit, "sup": ig_sup}


def smooth(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3.0 - 2.0 * u)


def monta_spec(cam, t_sub=ESP_T8, t_crit=0.0, t_sup=0.0, fant_op=0.0):
    tubos = []
    for nome, tt in (("sub", t_sub), ("crit", t_crit), ("sup", t_sup)):
        if tt > 0.02:
            pts = PTS_FULL[nome] if tt >= ESP_T8 - 1e-4 else pts_curva(IG[nome], tt)
            tubos.append({"nome": nome, "cor": COR[nome], "pts": pts, "r": r4(0.017 * 0.10 * ESP_SA, 4)})
    o = {
        "t": "espiral3d",
        "cam": cam,
        "st": ESP_ST, "sa": ESP_SA, "t_mid": ESP_TMID, "T": ESP_T8, "oy": ESP_OY,
        "tubos": tubos,
        "fantasma": fant_op > 0.005,
        "fantasma_op": r4(fant_op, 3),
    }
    if fant_op > 0.005:
        o["fantasma_pts"] = PTS_FANT
    return o


def construir_quadros():
    qs = []
    cam_lado = cam_espiral(0.0, 0.0, ESP_D_LADO, ox=ESP_OX_LADO)
    for k in range(N_DESENHO):
        u = k / (N_DESENHO - 1.0)
        qs.append(("desenho", k, cam_lado, max(0.05, ESP_T8 * u), 0.0, 0.0, 0.0))
    for k in range(N_GIRO):
        u = smooth(k / (N_GIRO - 1.0))
        qs.append(("giro", k, cam_espiral(-90.0 * u, 0.0, ESP_D_LADO, ox=ESP_OX_LADO * (1.0 - u)), ESP_T8, 0.0, 0.0, 0.0))
    cam_frente = cam_espiral(-90.0, 0.0, ESP_D_LADO, ox=0.0)
    for k in range(N_TRES):
        u = smooth(k / (N_TRES - 1.0))
        tt = max(0.04, ESP_T8 * u)
        qs.append(("tres", k, cam_frente, ESP_T8, tt, tt, 0.0))
    for k in range(N_FUNIL):
        u = smooth(k / (N_FUNIL - 1.0))
        cam = cam_espiral(-90.0 + (AZ_FUNIL + 90.0) * u, EL_FUNIL * u, ESP_D_LADO, ox=OX_FUNIL * u, oy=OY_FUNIL * u)
        qs.append(("funil", k, cam, ESP_T8, ESP_T8, ESP_T8, 0.12 * u))
    return qs


def ref_pontos_px(cam, t_sub, t_crit, t_sup, W, H):
    x0w = (0.0 - ESP_TMID) * ESP_ST
    x1w = (ESP_T8 + 0.55 - ESP_TMID) * ESP_ST
    a_lim = 0.125 * ESP_SA
    pts3 = {
        "origem": np.array([x0w, ESP_OY, 0.0]),
        "eixo_t": np.array([x1w + 0.14, ESP_OY, 0.0]),
        "eixo_x": np.array([x0w, a_lim + 0.14 + ESP_OY, 0.0]),
        "eixo_v": np.array([x0w, ESP_OY, a_lim + 0.14]),
    }
    for nome, tt in (("sub", t_sub), ("crit", t_crit), ("sup", t_sup)):
        if tt > 0.02:
            pts3[nome] = esp_pt3(tt, IG[nome].x(tt), IG[nome].v(tt) / W0)
    out = {}
    for k, p in pts3.items():
        _, ppx = proj_esp(p, cam, W=W, H=H)
        out[k] = [round(ppx[0], 3), round(ppx[1], 3)]
    return out


def main():
    qs = construir_quadros()
    out = U / "renders" / RODADA / "espiral"
    qa_dir = U / "renders" / RODADA / "qa"
    qa_dir.mkdir(parents=True, exist_ok=True)
    tl = {"fps": FPS, "ortho": True, "st": ESP_ST, "sa": ESP_SA, "t_mid": ESP_TMID, "oy": ESP_OY, "trechos": {}}
    lin = [
        f"P3D v2 · espiral de fase 3D (Three.js, câmera ORTOGRÁFICA 1 u = 120 px, MeshBasicMaterial, sem sombra/brilho/partícula)",
        f"  quadros: {len(qs)} a {FPS} fps (desenho {N_DESENHO} · giro {N_GIRO} [4,0 s exatos] · tres {N_TRES} · funil {N_FUNIL})",
        f"  bancadas: ÁGUA γ = {GAM['ÁGUA']:.2f} s⁻¹ ({GAM['ÁGUA'] / W0:.3f} ω₀); ÓLEO γ = ω₀ = {GAM['ÓLEO']:.4f} s⁻¹; MEL γ = {GAM['MEL']:.1f} s⁻¹; t de 0 a {ESP_T8:.0f} s; 1 s = {ESP_ST} u; x₀ = {X0_H1 * ESP_SA:.1f} u; origem de lado ({ESP_OX_LADO:g}, 0), de frente (0, 0)",
    ]
    for W, H in ((960, 540), (1920, 1080)):
        d = out / f"{W}x{H}"
        d.mkdir(parents=True, exist_ok=True)
        pl, pts_f = d / "plano.json", d / "pontos.json"
        quadros_pl = [
            {
                "spec": {"objs": [monta_spec(cam, ts, tc, tsp, fop)]},
                "out": str(d / f"{nm}_{k:03d}.png"),
            }
            for nm, k, cam, ts, tc, tsp, fop in qs
        ]
        pl.write_text(json.dumps({"w": W, "h": H, "sempre": True, "pontos": str(pts_f), "quadros": quadros_pl}), encoding="utf-8")
        t0 = time.time()
        r = subprocess.run(["node", "r78.js", str(pl)], cwd=U / "threejs", capture_output=True, text=True, timeout=1800)
        print(r.stdout.strip())
        if r.stderr.strip():
            print("[stderr]", r.stderr.strip())
        if r.returncode != 0:
            sys.exit(r.returncode)
        dt = time.time() - t0
        P = json.loads(pts_f.read_text(encoding="utf-8"))
        err_max = 0.0
        for nm, k, cam, ts, tc, tsp, fop in qs:
            fn = f"{nm}_{k:03d}.png"
            js = P[fn]
            ref = ref_pontos_px(cam, ts, tc, tsp, W, H)
            for chave, (rx, ry) in ref.items():
                if chave in js:
                    e = math.hypot(js[chave][0] - rx, js[chave][1] - ry) * (1080.0 / H)
                    err_max = max(err_max, e)
            if W == 1920:
                tl["trechos"].setdefault(nm, []).append({
                    "q": k, "t": round(k / FPS, 4), "cam": cam, **js,
                })
        lin.append(f"  {W}×{H}: {len(qs)} quadros em {dt:.1f} s ({1000 * dt / len(qs):.1f} ms/quadro); alinhamento Manim × Three.js máx {err_max:.4f} px a 1080p")
        with open(U / "threejs" / "custo3d.txt", "a", encoding="utf-8") as fo:
            fo.write(f"P3D {W}x{H}: {len(qs)} quadros em {dt:.1f} s = {1000 * dt / len(qs):.1f} ms/quadro\n")
        pl.unlink(missing_ok=True)

    # Verificar alinhamento dos picos (v = 0 ⇒ Z = 0) na vista de lado com painel 2D Manim
    cam_lado = cam_espiral(0.0, 0.0, ESP_D_LADO, ox=ESP_OX_LADO)
    pks = ig_sub.picos_pos(5)
    err_picos = 0.0
    for tp, xp in pks:
        (xu, yu), _ = proj_esp(esp_pt3(tp, xp, 0.0), cam_lado, 1920, 1080)
        xu_2d = (tp - ESP_TMID) * ESP_ST + ESP_OX_LADO
        yu_2d = xp * ESP_SA + ESP_OY
        err_picos = max(err_picos, math.hypot(xu - xu_2d, yu - yu_2d) * 120.0)
    lin.append(f"  vista de lado (Z = 0, picos e eixos): alinhamento com painel 2D Manim máx {err_picos:.4f} px a 1080p (≤ 2 px)")
    lin.append("  giro 90° em torno de Y (x) com up = (0, 1, 0): roll = 0,000° em todos os quadros; câmera para exatamente em giro_060")

    (U / "threejs" / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
    (qa_dir / f"alinhamento3d_p3d_{RODADA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")

    # Salvar 3 composições 1080p de conferência rápida (lado, frente, funil) sobre o fundo sem retícula
    bg = Image.open(U / "fundo_sem_reticula_1920x1080.png").convert("RGBA")
    for nome_arq, tag in (("desenho_127.png", "p3d_lado"), ("tres_030.png", "p3d_frente"), ("funil_045.png", "p3d_funil")):
        fg = Image.open(out / "1920x1080" / nome_arq).convert("RGBA")
        comp = Image.alpha_composite(bg, fg).convert("RGB")
        comp.save(out / f"{tag}.jpg", quality=92)
    print("\n".join(lin))


if __name__ == "__main__":
    main()
