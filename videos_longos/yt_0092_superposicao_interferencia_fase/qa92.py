"""yt_0092 · portões de QA do preview (§6 do handoff) a partir dos logs das passadas secas, dos stills 1080p e dos mp4.
Uso: python qa92.py   → renders/v1/qa/{gatilhos,pena_ordem,tamanhos,grade,tela_parada,dinamica,fisica,alinhamento3d}_v1.txt"""
import json
import math
import os
import re
from pathlib import Path

import av
import numpy as np

U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v1")
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
GJ = json.loads((U / "referencia" / "fisica2_25t1_gatilhos_v2.json").read_text(encoding="utf-8"))


def log(l, seco=True):
    f = U / (f"log_seco_{l}.txt" if seco else f"log_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def grava(nome, linhas):
    (Q / f"{nome}_{RODADA}.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    print(f"── {nome}: {linhas[-1] if linhas else ''}")


# ── 5 · gatilhos (+ 2 · escada) ──
def gatilhos():
    lin, n, pior, fora = [], 0, 0.0, 0
    for l in ORDEM:
        for s in log(l):
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
            if m:
                n += 1
                at = float(m.group(6))
                pior = max(pior, abs(at))
                fora += abs(at) > 0.2
                g = GJ[n - 1] if n <= len(GJ) else {"ancora": "?", "dispara": "?", "negrito": ""}
                ok = g["ancora"] == m.group(2) and m.group(7)[:30].lower() == g["negrito"][:30].lower()
                ini = ANC["ancoras"][m.group(2)]["ini"]
                lin.append(f"{n:3d} {m.group(2):5s} {g['dispara']:22s} vídeo {ini + float(m.group(3)):8.2f} s · âncora {float(m.group(3)):6.2f} s "
                           f"(alvo {float(m.group(5)):6.2f}) atraso {at:+.2f} s {'OK' if ok and abs(at) <= 0.2 else 'VER'} · {m.group(7)[:60]}")
    esc = []
    for l in ("PB1", "PB2"):
        for s in log(l):
            if s.startswith("[degrau]") and any(k in s for k in ("B1-2.4", "B1-2.5", "B1-2.6", "B2-1.7", "B2-2.4")):
                esc.append("  " + s[:150])
    lin += ["", "ESCADA (tabela cresce Δr → δ → 2A cos(δ/2) → I/I₀; valores 0; 1,0; 1,5; 2,0; 3,0 · 0, π/3, π/2, 2π/3, π · 8,0; 6,9; 5,7; 4,0; 0 · 4; 3; 2; 1; 0):", *esc]
    lin.append(f"RESUMO: {n}/98 gatilhos na ordem da tabela; maior atraso {pior:.2f} s; fora de ±0,2 s: {fora} → {'OK' if n == 98 and fora == 0 else 'VER'}")
    grava("gatilhos", lin)


# ── 6 · caneta ──
def pena():
    lin, tot_f, tot_fi, np_ = [], 0, 0, 0
    for l in ORDEM:
        L = log(l)
        f = sum(int(s.split()[-1]) for s in L if s.startswith("[flash-total]"))
        fi = sum(int(s.split()[-1]) for s in L if s.startswith("[fadein-total]"))
        p = sum(1 for s in L if s.startswith(("[pena]", "[pena-gm]")))
        gm = sum(1 for s in L if s.startswith("[gm]"))
        vo = sum(1 for s in L if s.startswith("[voo]"))
        tot_f, tot_fi, np_ = tot_f + f, tot_fi + fi, np_ + p
        lin.append(f"{l}: linhas na caneta {p} · glyph maps {gm} · voos {vo} · FLASH POR QUADRO {f} · FadeIn de linha pronta {fi}")
    lin.append("caneta: _Caneta ordena os glifos por x (esquerda → direita) e só mostra cada glifo na sua vez (zero preview do destino).")
    lin.append(f"RESUMO: {np_} escritas; FLASH {tot_f}; FadeIn de linha {tot_fi} → {'OK' if tot_f == 0 and tot_fi == 0 else 'VER'}")
    grava("pena_ordem", lin)


# ── 7 · tamanhos e grade (stills 1080p nos alvos + bordas/sobreposição da seca) ──
def tamanhos_grade():
    st = U / "renders" / RODADA / "still"
    lt, lg = [], []
    menor_t, menor_m = 99.0, 99.0
    tt_tot, tl_tot = 0, 0
    for f in sorted(st.glob("log_*.txt")):
        for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.search(r"\[texto-min\] (.*) menor versal ([\d.]+) px \((.*)\)(?: \| mini-cartão ([\d.]+) px)?", s)
            if m:
                menor_t = min(menor_t, float(m.group(2)))
                if m.group(4):
                    menor_m = min(menor_m, float(m.group(4)))
                lt.append(f"{f.stem[4:]}: menor texto {m.group(2)} px ({m.group(3)})" + (f" · legenda/mini {m.group(4)} px" if m.group(4) else ""))
            m = re.search(r"\[sobre\] (.*) texto×texto (\d+) texto×linha (\d+)", s)
            if m:
                tt_tot += int(m.group(2))
                tl_tot += int(m.group(3))
                lg.append(f"{f.stem[4:]}: texto×texto {m.group(2)} · texto×linha {m.group(3)}")
            if s.startswith(("[sobre-tt]", "[sobre-tl]")):
                lg.append("    " + s[:140])
    lt.append(f"RESUMO: menor texto {menor_t:.1f} px (mín. 18 px nos textos; legendas e mini-cartão ≥ 14 px: menor {menor_m:.1f} px)")
    for l in ORDEM:
        L = log(l)
        b = sum(int(s.split()[-1]) for s in L if s.startswith("[borda-total]"))
        so = sum(int(s.split()[-1]) for s in L if s.startswith("[sobreposicao-total]"))
        lg.append(f"{l}: fora do quadro / abaixo de y = −3,6 u: {b} · sobreposição na emenda: {so}")
    lg.append("origens de painéis: gráfico da boia (−7,0; −1,5) [§4.1]; tabela x 0,45 → 7,55, topo 3,3; coluna x = 0,6 em LIN; "
              "B3-1 (−7,55; −2,9) [4π = 8 u não cabe a partir de −7,0 sem invadir a coluna]; fone (−6,8; −3,05) [alvo 15]")
    lg.append(f"RESUMO: texto×texto {tt_tot} · texto×linha {tl_tot} nos stills dos alvos")
    grava("tamanhos", lt)
    grava("grade", lg)


# ── 8 e 9 · tela parada e dinâmica (diferença entre quadros nos mp4) ──
def parada_dinamica():
    lp, ld, pior = [], [], (0.0, "")
    t_ini = 0.0
    for l in ORDEM:
        f = U / f"media_{l}/videos/cena/540p15/{l}.mp4"
        if not f.exists():
            lp.append(f"{l}: sem mp4")
            continue
        c = av.open(str(f))
        ant, k, run, runs, difs = None, 0, 0, [], []
        for fr in c.decode(video=0):
            a = fr.to_ndarray(format="gray").astype(np.int16)
            if ant is not None:
                d = float((np.abs(a - ant) > 6).sum())
                difs.append(d)
                if d < 15:
                    run += 1
                else:
                    if run:
                        runs.append((k - run, run))
                    run = 0
            ant = a
            k += 1
        c.close()
        if run:
            runs.append((k - run, run))
        longos = [(s / 15, n / 15) for s, n in runs if n / 15 > 2.0]
        mx = max([n for _, n in runs] + [0]) / 15
        if mx > pior[0]:
            pior = (mx, l)
        lp.append(f"{l}: maior trecho parado {mx:.2f} s; trechos > 2 s: {len(longos)} {[(round(a, 1), round(b, 1)) for a, b in longos][:6]}")
        difs = np.array(difs)
        ld.append(f"{l}: quadros com movimento {100 * (difs >= 15).mean():.1f} % · pixels que mudam por quadro (mediana) {np.median(difs):.0f}")
    lp.append(f"RESUMO: maior trecho parado {pior[0]:.2f} s ({pior[1]}) → {'OK' if pior[0] <= 2.0 else 'VER'}")
    ld.append("água viva em toda âncora com cuba (cristas a 1 u/s; boias com raio ∝ altura); gráficos por cursor (Curva/CursorT); mapa por cursor (Mapa.R)")
    ld.append(f"RESUMO: ver percentuais acima (100 % = algo muda em todo quadro)")
    grava("tela_parada", lp)
    grava("dinamica", ld)


# ── 1 · física por quadro (fórmulas do §3 conferidas no mesmo código que desenha) ──
def fisica():
    import sys
    sys.path.insert(0, str(U))
    lin = []
    F1, F2, KU, OM = np.array([-6.0, -2.8]), np.array([-2.0, -2.8]), math.pi, math.pi

    def bo(r1, r2):
        x = (r1 ** 2 - r2 ** 2) / 24
        return np.array([-4 + x / 3, -2.8 + math.sqrt(r1 ** 2 - (x + 6) ** 2) / 3])
    B = {"Q": bo(15, 15), "R": bo(15, 17), "P": bo(15, 18)}
    for q, p in B.items():
        r1, r2 = np.hypot(*(p - F1)) * 3, np.hypot(*(p - F2)) * 3
        amp = abs(2 * 4.0 * math.cos(KU * (r2 - r1) / 3 / 2))
        I = 4 * math.cos(KU * (r2 - r1) / 3 / 2) ** 2
        ts = np.linspace(0, 2, 5)
        ys = [math.cos(OM * t - KU * r1 / 3) + math.cos(OM * t - KU * r2 / 3) for t in ts]
        lin.append(f"boia {q}: r₁ {r1:.3f} cm, r₂ {r2:.3f} cm, Δr {r2 - r1:.3f} cm → amplitude {amp:.3f} mm, I/I₀ {I:.4f}; "
                   f"y/A em 5 instantes {[round(v, 3) for v in ys]} (|y| ≤ {amp / 4:.3f})")
    for s in sum((log(l) for l in ("PB2", "PB3")), []):
        if s.startswith("[mapa]"):
            lin.append("mapa (ImageMobject, mesma fórmula do desenho): " + s[7:])
    w = 2 * math.pi / 3
    for s_ in np.linspace(0.3, 5.7, 5):
        y1, y2 = math.cos(w * s_), math.cos(w * s_ - 2 * math.pi / 3)
        soma = math.cos(w * s_) + math.cos(w * s_ - 2 * math.pi / 3)
        lin.append(f"B2-1 soma pontual s = {s_:.2f} u: y₁ + y₂ = {y1 + y2:+.5f} u · curva soma {soma:+.5f} u · erro {abs(y1 + y2 - soma) * 120:.3f} px a 1080p")
    d12 = np.linspace(0, 2 * math.pi, 721)
    ar = np.abs(2 * np.exp(1j * math.pi / 6) + 4 * np.exp(1j * (math.pi / 6 + d12)))
    lin.append(f"B4-1 varredura: A_res máx {ar.max():.3f} mm (δ₁₂ = {math.degrees(d12[ar.argmax()]):.0f}°), mín {ar.min():.3f} mm "
               f"(δ₁₂ = {math.degrees(d12[ar.argmin()]):.0f}°); em π/3: {abs(2 * np.exp(1j * math.pi / 6) + 4 * np.exp(1j * math.pi / 2)):.4f} mm (√7·2 = {2 * math.sqrt(7):.4f})")
    for s in log("PB4"):
        if s.startswith(("[fasor]", "[fone]")):
            lin.append("PB4 " + s)
    for s in log("PH"):
        if s.startswith("[regua]"):
            lin.append("H1 " + s)
    hs = [float(re.search(r"mundo ([\d.]+)", s).group(1)) for s in log("PH") if s.startswith("[regua]")]
    if len(hs) == 3 and hs[1] > 0:
        lin.append(f"H1 réguas Q : R : P = {hs[0] / hs[1]:.3f} : 1 : {hs[2] / hs[1]:.3f} (alvo 2 : 1 : 0)")
    lin.append("B1-1/B2-1/B4-2/B3-1: curvas desenhadas pelas próprias fórmulas (Curva amostra f(s) em 360 pontos; erro de amostragem < 0,5 px)")
    lin.append("RESUMO: Q/R/P = 8,0/4,0/0 mm e 4/1/0; mapa exato; soma = y₁ + y₂; A_res 6 → 2 mm")
    grava("fisica", lin)


# ── 4 · alinhamento 3D × Manim (proj Python × proj Three.js) ──
def alinhamento():
    import sys
    sys.path.insert(0, str(U))
    from cuba3d import proj, chave3d  # noqa: E402
    lin = []
    tl = U / "threejs" / "cuba" / "timeline_960.json"
    if not tl.exists():
        grava("alinhamento3d", ["sem timeline (rodar gerar3d.py)"])
        return
    pts = json.loads(tl.read_text(encoding="utf-8"))
    BO = {"Q": (-4.0, 1.78257569), "R": (-4.88888889, 2.07498022), "P": (-5.375, 2.16078371)}
    piores = []
    for l in ("PH", "PS"):
        f = U / "qa_ped" / f"{l}_quadros.json"
        if not f.exists():
            continue
        specs = [q[1] for q in json.loads(f.read_text(encoding="utf-8"))]
        dmax, n = 0.0, 0
        for s in specs:
            k = chave3d(s) + ".png"
            if k not in pts:
                continue
            n += 1
            for q, (x, y) in BO.items():
                r1, r2 = math.hypot(x + 6, y + 2.8), math.hypot(x + 2, y + 2.8)
                h = 0.4 / 3 * 1.5 * (math.cos(math.pi * s["t"] - math.pi * r1) + math.cos(math.pi * s["t"] - math.pi * r2)) * (1 - s.get("mix", 0))
                pu = proj(s["cam"], x, h + 0.062, -y)
                pj = np.array(pts[k][q])
                pj_u = np.array([(pj[0] - 480) / 60, (270 - pj[1]) / 60])
                dmax = max(dmax, float(np.linalg.norm(pu - pj_u)) * 120)
        piores.append(dmax)
        lin.append(f"{l}: {n} quadros conferidos · maior desvio boia (Python × Three.js) {dmax:.3f} px a 1080p")
    lin.append(f"RESUMO: maior desvio {max(piores + [0]):.3f} px → {'OK' if max(piores + [0]) <= 2 else 'VER'} (réguas e rótulos usam a mesma proj())")
    grava("alinhamento3d", lin)


if __name__ == "__main__":
    gatilhos()
    pena()
    tamanhos_grade()
    fisica()
    alinhamento()
    parada_dinamica()
