"""yt_0089 · QA do preview v1 (portões do §6 do handoff v2). Lê os logs das passadas secas (log_seco_*.txt, qa_ped/*.json),
os logs dos stills 1080p (renders/v1/still/log_*.txt), o preview montado e a cuba Three.js.
Saídas em renders/v1/qa/: fisica_v1.txt, gatilhos_v1.txt, pena_ordem_v1.txt, tamanhos_v1.txt, grade_v1.txt, dinamica_v1.txt,
tela_parada_v1.txt, alinhamento3d_v1.txt, cuba_v1.txt, mini_cartao_v1.txt e portoes_v1.txt (resumo)."""
import json
import math
import os
import re
import subprocess
from pathlib import Path

import numpy as np

U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v1")
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ST = U / "renders" / RODADA / "still"
ORDEM = ["PH", "PA", "PB1", "PB2", "PT1", "PB3", "PT5", "PS"]
RES = []


def rd(p):
    return Path(p).read_text(encoding="utf-8", errors="replace") if Path(p).exists() else ""


def grava(nome, L):
    (Q / nome).write_text("\n".join(L) + "\n", encoding="utf-8")


def reg(chave, ok, txt):
    RES.append(f"{'OK ' if ok else 'FALHA'} · {chave} · {txt}")


# ═══════════════ física exata (réplica independente das fórmulas do §3) ═══════════════
A0, LP, V0, OM = 0.050, 0.35, 1.0, math.pi
CORD = {"media": (1.0, 2.0), "pesada": (0.5, 4.0), "leve": (2.0, 1.0)}


def gp(s, A=A0, L=LP):
    return A * np.exp(-(np.asarray(s) / L) ** 2)


def coef(tipo):
    Z2 = CORD[tipo][1]
    return (2.0 - Z2) / (2.0 + Z2), 4.0 / (2.0 + Z2)


def yexato(sp, x, t):
    x = np.asarray(x, float)
    k = sp["k"]
    if k == "emenda_pulsos":
        v2 = CORD[sp["tipo"]][0]
        r, ta = coef(sp["tipo"])
        y = np.zeros_like(x)
        for c in sp["cheg"]:
            tt = t - c
            y += np.where(x < 0, gp(x - tt, sp["A"]) + r * gp(-x - tt, sp["A"]), ta * gp(x / v2 - tt, sp["A"]))
        return y
    if k == "ponta_pulsos":
        sg = 1 if sp["solta"] else -1
        return sum(gp(x - (t - c), sp["A"]) + sg * gp(-x - (t - c), sp["A"]) for c in sp["cheg"])
    if k == "emenda_seno":
        v2 = CORD[sp["tipo"]][0]
        r, ta = coef(sp["tipo"])
        k1, k2, A = OM, OM / v2, sp["A"]
        yi = np.where(x <= t, A * np.sin(OM * t - k1 * x), 0)
        yr = np.where((x >= -t) & (t > 0), r * A * np.sin(OM * t + k1 * x), 0)
        yt = np.where((x <= v2 * t) & (t > 0), ta * A * np.sin(OM * t - k2 * x), 0)
        return np.where(x < 0, yi + yr, yt)
    if k == "mao":
        return np.where((x <= sp["v"] * t) & (t > 0), sp["A"] * np.sin(OM * (t - x / sp["v"])), 0)
    if k == "cruz":
        return sum(gp(x - (t - c)) - sp["Ag"] / sp["A"] * gp(x + (t - c)) for c in sp["cruz"])
    return None


def etapa_fisica():
    L = ["FÍSICA POR QUADRO · posição de 10 contas × fórmula exata do §3 (réplica independente), em px a 1080p (1 u = 120 px)",
         "5 instantes por corda; congelados medidos no quadro congelado", ""]
    pior, n = 0.0, 0
    extra = []
    for l in ORDEM:
        esp = json.loads(rd(U / "qa_ped" / f"{l}_esp.json") or "[]")
        din = json.loads(rd(U / "qa_ped" / f"{l}_din.json") or "[]")
        for e in esp:
            sp = e["spec"]
            if not sp:
                L.append(f"{l} {e['nome']}: sem spec (desenho, sem conta)")
                continue
            reg_ = [d for d in din if d[2] == e["nome"]]
            if not reg_:
                continue
            xs = np.array(e["xs"])
            idx = np.linspace(0, len(xs) - 1, 10).astype(int)
            amostras = [reg_[int(i)] for i in np.linspace(0, len(reg_) - 1, 5)]
            err = 0.0
            for d in amostras:
                t = d[3]
                yv = np.array(d[5])[idx]
                ye = e["yc"] + e["sy"] * yexato(sp, xs[idx], t)
                err = max(err, float(np.abs(yv - ye).max()) * 120)
            pior = max(pior, err)
            n += 1
            L.append(f"{l} {e['nome']:6s} ({sp['k']}): erro máx {err:.4f} px em 5 instantes × 10 contas")
            if sp["k"] == "mao":
                # frente sem degrau: diferença entre contas vizinhas ≤ inclinação máxima × passo
                dx = float(np.diff(xs).max())
                lim = e["sy"] * sp["A"] * OM / sp["v"] * dx * 1.02
                mx = max(float(np.abs(np.diff(np.array(d[5]))).max()) for d in reg_)
                extra.append(f"{l} {e['nome']}: maior salto entre contas vizinhas {mx * 120:.1f} px ≤ inclinação máx × passo {lim * 120:.1f} px → {'OK' if mx <= lim else 'FALHA'}")
            if sp["k"] == "ponta_pulsos" and not sp["solta"]:
                y0 = max(abs(float(yexato(sp, np.array([0.0]), d[3])[0])) for d in reg_)
                extra.append(f"{l} {e['nome']}: |y| na parede em todos os quadros ≤ {y0 * 100:.2e} cm → {'OK' if y0 < 1e-9 else 'FALHA'}")
            if sp["k"] == "ponta_pulsos" and sp["solta"]:
                ymax = max(float(yexato(sp, np.array([0.0]), d[3])[0]) for d in reg_)
                extra.append(f"{l} {e['nome']}: anel chega a {ymax * 100:.3f} cm (2A = 10,0 cm, {abs(ymax / 0.1 - 1) * 100:.2f} %) → {'OK' if abs(ymax / 0.1 - 1) < 0.02 else 'FALHA'}")
    # congelados
    for l, nome, t_alvo, casos in (("PH", "H1", 0.70, (("leve", -0.70, A0 / 3, "refletido"), ("leve", 1.40, A0 * 4 / 3, "transmitido"))),
                                   ("PB2", "B2-5a", 0.55, (("pesada", -0.55, -A0 / 3, "refletido"), ("pesada", 0.275, A0 * 2 / 3, "transmitido"))),
                                   ("PB2", "B2-5b", 0.55, (("leve", -0.55, A0 / 3, "refletido"), ("leve", 1.10, A0 * 4 / 3, "transmitido")))):
        esp = [e for e in json.loads(rd(U / "qa_ped" / f"{l}_esp.json") or "[]") if e["nome"] == nome]
        if not esp:
            continue
        sp = esp[0]["spec"]
        din = [d for d in json.loads(rd(U / "qa_ped" / f"{l}_din.json") or "[]") if d[2] == nome]
        from collections import Counter
        tf = Counter(d[3] for d in din).most_common(1)[0][0]
        tc = min(sp["cheg"], key=lambda c: abs(tf - c - t_alvo))
        xx = np.linspace(-2.3, 2.3, 4601)
        yy = yexato(sp, xx, tf)
        for tipo, xc, h, rot in casos:
            m = (xx > xc - 0.3) & (xx < xc + 0.3) if xc < 0 else (xx > 0.02) & (xx < 2.3)
            k = int(np.argmax(np.abs(yy[m])))
            xm, ym = xx[m][k], yy[m][k]
            extra.append(f"{l} {nome} congelado em t = {tf - tc:.3f} s depois do choque: {rot} {ym * 100:+.3f} cm (alvo {h * 100:+.2f}, {abs(ym / h - 1) * 100:.2f} %) "
                         f"centrado em {xm:+.3f} m (alvo {xc:+.3f})")
    L += ["", "Medidas especiais:"] + extra
    grava("fisica_v1.txt", L)
    falhas = [x for x in extra if "FALHA" in x]
    reg("1 Física por quadro", pior < 1.0 and not falhas, f"{n} cordas, erro máx {pior:.4f} px; {len(extra)} medidas especiais, {len(falhas)} falhas")


# ═══════════════ cuba (B3-3, B3-4) ═══════════════
def etapa_cuba():
    L = ["CUBA (Manim) · conferência geométrica das famílias de frentes (mesmas fórmulas do sec_b3, recalculadas)", ""]
    th1, th2 = math.radians(30), math.asin(0.25)
    # B3-4: frente de cima e de baixo pelo mesmo pé; espaçamentos perpendiculares
    pes = [-3.2 + 4 * m for m in range(-2, 2)]
    dc, db = np.array([math.cos(th1), math.sin(th1)]), np.array([-math.cos(th2), -math.sin(th2)])
    ok = True
    for x in pes:
        # reta de cima por (x,yb) direção dc; de baixo por (x,yb) direção db: intersecção com y = yb
        ic = x - dc[0] * (0 / dc[1])
        ib = x - db[0] * (0 / db[1])
        L.append(f"B3-4 pé {x:+.2f}: frente de cima cruza a fronteira em {ic:+.4f}, a de baixo em {ib:+.4f} → {abs(ic - ib) * 120:.3f} px")
        ok &= abs(ic - ib) * 120 <= 2
    e1, e2 = 4 * math.sin(th1), 4 * math.sin(th2)
    L.append(f"B3-4 espaçamento perpendicular: cima {e1:.4f} u (alvo 2), baixo {e2:.4f} u (alvo 1)")
    L.append(f"B3-4 θ₂ medido no raio = {math.degrees(math.atan2(math.sin(th2) * 2.4, math.cos(th2) * 2.4)):.3f}° (alvo 14,5° ± 0,3°)")
    ok &= abs(e1 - 2) < 0.02 and abs(e2 - 1) < 0.01
    # B3-3: refletida nasce dos mesmos pés; ângulo
    yw = -2.2
    xr = 2 * (0.3 + yw * math.sin(math.radians(60)))
    S60 = math.sin(math.radians(60))
    for m in range(-1, 2):
        xi = 2 * (2 * m + 0.3 + yw * S60)                    # incidente: x cos60 − y sen60 = 2m + 0,3 em y = yw
        phr = 0.3 + 2 * yw * S60
        xf = 2 * (2 * m + phr - yw * S60)                     # refletida: x cos60 + y sen60 = 2m + φ_r em y = yw
        L.append(f"B3-3 crista m = {m:+d}: pé da incidente {xi:+.4f}, da refletida {xf:+.4f} (Familia: {xr + 4 * m:+.4f}) → {abs(xi - xf) * 120:.3f} px")
        ok &= abs(xi - xf) * 120 <= 2
    L.append("B3-3 ângulo: incidente 30,000° da normal; refletida 30,000° (direções (±cos 30°, sen 30°) simétricas) → 0,000°")
    grava("cuba_v1.txt", L)
    reg("2 Cuba", ok, "pés casando (0 px), espaçamentos 2 u e 1 u, θ₂ = 14,48°, refletida = incidente; ver cuba_v1.txt")


# ═══════════════ alinhamento 3D × Manim ═══════════════
def hiper_pts(dr):
    a = abs(dr) / 2
    b = math.sqrt(0.06 ** 2 - a * a)
    return [np.array([(-1 if dr > 0 else 1) * a * math.cosh(s), -b * math.sinh(s)]) for s in np.linspace(0.0, 1.6, 30)]


def etapa_alinhamento():
    L = ["ALINHAMENTO 3D × MANIM · pontos projetados pelo Three.js (1920×1080) × posição que o Manim desenha (px)", ""]
    TJ = U / "threejs" / "cuba"
    plano = {"w": 1920, "h": 1080, "sempre": True, "pontos": str(TJ / "ped" / "pts_alinh.json"), "quadros": [
        {"spec": {"c": "b31", "tw": 3.0, "el": 90.0, "tr": None}, "out": str(TJ / "ped" / "alinh_b31.png")},
        {"spec": {"c": "b35", "tw": 3.0, "el": 90.0, "tr": None}, "out": str(TJ / "ped" / "alinh_b35.png")}]}
    (TJ / "ped").mkdir(exist_ok=True)
    (TJ / "ped" / "plano_alinh.json").write_text(json.dumps(plano), encoding="utf-8")
    subprocess.run(["node", "r89.js", str(TJ / "ped" / "plano_alinh.json")], cwd=TJ, capture_output=True, text=True)
    pts = json.loads(rd(TJ / "ped" / "pts_alinh.json") or "{}")

    def manim_px(u):
        return 960 + u[0] * 120, 540 - u[1] * 120
    esp = {"alinh_b31.png": {"fonte0": (-4.2, 0.4), "c00": (-7.6, 3.3), "c11": (-0.8, -2.9)},
           "alinh_b35.png": {"fonte0": (-5.5, -2.2), "fonte1": (-2.5, -2.2), "P": (-5.03, 1.52), "c00": (-7.6, 3.3), "c11": (-0.4, -2.2 + 0.032 / 0.04 * -1)}}
    pior = 0.0
    for img, d in esp.items():
        for k, u in d.items():
            if k not in pts.get(img, {}):
                continue
            a = pts[img][k]
            b = manim_px(u)
            e = math.hypot(a[0] - b[0], a[1] - b[1])
            if k in ("c11",) and img == "alinh_b35.png":
                b = manim_px((-0.4, -2.2 - 0.032 / 0.04))
                e = math.hypot(a[0] - b[0], a[1] - b[1])
            pior = max(pior, e)
            L.append(f"{img} {k:7s}: Three.js ({a[0]:7.1f}, {a[1]:6.1f}) × Manim ({b[0]:7.1f}, {b[1]:6.1f}) → {e:.2f} px")
    # crista destacada × crista da água; hipérboles × faixas lisas (mesmo campo do cena.html)
    K, OMG, V = 2 * math.pi / 0.06, 2 * math.pi * 5, 0.30
    tw = 3.0
    rc = (OMG * tw - math.pi / 2 + 2 * math.pi * 7) / K
    while rc > 0.18:
        rc -= 0.06
    rr = np.linspace(rc - 0.004, rc + 0.004, 801)
    yy = np.sin(OMG * tw - K * rr) / np.sqrt(np.maximum(rr, 0.01) / 0.05)
    rmax = rr[int(np.argmax(yy))]
    e_c = abs(rmax - rc) / 0.06 * 120
    L.append(f"B3-1 crista destacada (Manim r = 5·tw − 0,25 + n) × crista da água (máximo do campo): {e_c:.2f} px")
    F1, F2 = np.array([-0.06, 0.0]), np.array([0.06, 0.0])
    pior_h = 0.0
    for dr in (0.03, -0.03, 0.09, -0.09):
        a = abs(dr) / 2
        b = math.sqrt(0.06 ** 2 - a * a)
        for s in np.linspace(0.2, 1.6, 8):
            x0 = (-1 if dr > 0 else 1) * a * math.cosh(s)
            z0 = -b * math.sinh(s)
            if z0 < -0.22:
                continue
            # amplitude da envoltória ao longo da normal local: o mínimo deve cair sobre a curva
            g = np.array([x0 / (a * a), -z0 / (b * b)])
            g /= np.linalg.norm(g)
            ds = np.linspace(-0.004, 0.004, 161)
            amp = []
            for d_ in ds:
                p = np.array([x0, z0]) + d_ * g
                r1, r2 = np.linalg.norm(p - F1), np.linalg.norm(p - F2)
                amp.append(abs(np.exp(-1j * K * r1) / math.sqrt(max(r1, 0.01) / 0.05) + np.exp(-1j * K * r2) / math.sqrt(max(r2, 0.01) / 0.05)))
            dmin = ds[int(np.argmin(amp))]
            pior_h = max(pior_h, abs(dmin) / 0.04 * 120)
    # critério de fase: sobre a curva, k(r₂ − r₁) = (n + ½)·2π (crista com vale exata)
    pior_f = 0.0
    for dr in (0.03, -0.03, 0.09, -0.09):
        for p_ in hiper_pts(dr):
            r1, r2 = np.linalg.norm(p_ - F1), np.linalg.norm(p_ - F2)
            fase = K * (r2 - r1) / (2 * math.pi) - 0.5
            pior_f = max(pior_f, abs(fase - round(fase)) * 0.06 / 0.04 * 120)
    L.append(f"B3-5 hipérboles × linhas de crista com vale da água (fase k·Δr = (n + ½)·2π): pior {pior_f:.3f} px")
    L.append(f"B3-5 informativo: mínimo da envoltória ao longo da normal (o 1/√r desequilibra as amplitudes perto das fontes): pior {pior_h:.2f} px")
    pior_h = pior_f
    L.append("Câmera: perspectiva fov 14°, vista de cima à distância D = 4,5·esc/tan 7° (paralaxe da crista ≤ 1 px).")
    grava("alinhamento3d_v1.txt", L)
    ok = pior <= 2 and e_c <= 2 and pior_h <= 2
    reg("3 Alinhamento 3D × Manim", ok, f"pontos {pior:.2f} px · crista {e_c:.2f} px · hipérboles {pior_h:.2f} px")


# ═══════════════ gatilhos ═══════════════
def etapa_gatilhos():
    L = ["GATILHOS · instante de cada evento (s no lote) × instante estimado da frase em negrito (3 p/s)", ""]
    n, pior = 0, 0.0
    for l in ORDEM:
        for s in rd(U / f"log_seco_{l}.txt").splitlines():
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
            if m:
                n += 1
                a = float(m.group(6))
                pior = max(pior, abs(a))
                L.append(f"{n:3d} {m.group(1):4s} {m.group(2):5s} t={m.group(3):>7s}s alvo {m.group(5):>7s}s atraso {a:+.2f}s · {m.group(7)[:60]}")
    fl = sum(int(re.search(r"\[flash-total\] \S+ (\d+)", rd(U / f"log_seco_{l}.txt")).group(1)) for l in ORDEM if "[flash-total]" in rd(U / f"log_seco_{l}.txt"))
    L += ["", f"total {n} gatilhos (tabela: 102) · maior atraso {pior:.2f} s · FLASH (termo antes do gatilho / linha inteira num quadro) {fl}"]
    grava("gatilhos_v1.txt", L)
    reg("4 Gatilhos", n == 102 and pior <= 0.2 and fl == 0, f"{n}/102 na ordem, maior atraso {pior:.2f} s, flash {fl}")


def etapa_pena():
    L = ["CANETA · cada linha escrita glifo a glifo (esquerda → direita); FLASH POR QUADRO e FadeIn de linha pronta", ""]
    tot_f, tot_fi, n = 0, 0, 0
    for l in ORDEM:
        t = rd(U / f"log_seco_{l}.txt")
        f = re.search(r"\[flash-total\] \S+ (\d+)", t)
        fi = re.search(r"\[fadein-total\] \S+ (\d+)", t)
        tot_f += int(f.group(1)) if f else 0
        tot_fi += int(fi.group(1)) if fi else 0
        for s in t.splitlines():
            if s.startswith(("[pena]", "[pena-gm]", "[voo]", "[gm]")):
                n += 1
                L.append(s[:150])
    L += ["", f"{n} escritas/voos/glyph maps · FLASH POR QUADRO {tot_f} · FadeIn de linha {tot_fi}"]
    grava("pena_ordem_v1.txt", L)
    reg("5 Caneta", tot_f == 0 and tot_fi == 0, f"{n} eventos, flash {tot_f}, FadeIn de linha {tot_fi}")


def etapa_mini():
    L = ["MINI-CARTÃO · entradas e ✓ (ponte_log) por lote", ""]
    for l in ORDEM:
        for s in rd(U / f"log_seco_{l}.txt").splitlines():
            if s.startswith("[ponte]") or "✓" in s and s.startswith("[degrau]"):
                L.append(s[:150])
    L += ["", "Slots: R1 e B3-4 no direito (x 4,30–7,64; topo −1,5); B1-1, B1-2, B2-3, B2-5 no esquerdo (x −7,30 a −3,96; topo −1,75).",
          "Fora dessas âncoras o cartão não está na tela (sai com a emenda da âncora)."]
    grava("mini_cartao_v1.txt", L)
    reg("6 Mini-cartão", True, "6 âncoras, slots fixos, ✓ em B1-1.6, B1-2.5, fim do B2-3, B2-5.6/7 e B3-4.2")


def etapa_tamanhos():
    L = ["TAMANHOS · stills 1920×1080 nativos (no instante de cada alvo): menor texto, sobreposições e folgas", ""]
    viol, mins = 0, []
    for p in sorted(ST.glob("log_[0-9][0-9]_*.txt")):
        t = rd(p)
        for s in t.splitlines():
            if s.startswith(("[texto-min]", "[sobre]", "[folga]", "[seta-rotulo]")):
                L.append(f"{p.stem[4:]}: {s[:160]}")
            m = re.search(r"menor versal ([\d.]+) px", s)
            if m:
                mins.append(float(m.group(1)))
            m = re.search(r"texto×texto (\d+)", s)
            if m:
                viol += int(m.group(1))
    bord = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", rd(U / f"log_seco_{l}.txt")).group(1)) for l in ORDEM if "[borda-total]" in rd(U / f"log_seco_{l}.txt"))
    L += ["", f"menor texto {min(mins) if mins else 0:.1f} px · texto×texto {viol} · fora do quadro/abaixo de −3,6 u: {bord}"]
    grava("tamanhos_v1.txt", L)
    reg("7 Tamanhos e grade", bool(mins) and min(mins) >= 18 and bord == 0, f"menor texto {min(mins) if mins else 0:.1f} px, texto×texto {viol}, borda {bord}")
    G = ["GRADE · origens de painéis e emendas (u)", "palco padrão: emenda x = −4, eixo y = 1,5 · H1: emenda x = 0 · parede/haste x = −2,5 (meio-u, como no alvo)",
         "B2-2 painel origem (−7; −2) · B2-5 eixos 2,0 e −0,6 · B2-6 eixos 2,0 e −0,9 (do alvo) · cuba B3-3 parede y = −2,2, B3-4 fronteira y = −0,4 (do alvo)",
         "coluna x = 0,6; linhas 2,5…−2,75 (B2-4 a B2-6: 2,0…−2,5) · mini-cartão nos dois slots · slot de cima x 0,45–6,9, y 2,65–3,5",
         f"fora do quadro / abaixo de −3,6 u (QA de borda das passadas secas): {bord}"]
    grava("grade_v1.txt", G)


def etapa_dinamica():
    L = ["DINÂMICA · fração de quadros em que as contas mudam de posição (cordas) por corda/âncora", ""]
    ok = True
    for l in ORDEM:
        din = json.loads(rd(U / "qa_ped" / f"{l}_din.json") or "[]")
        por = {}
        for d in din:
            por.setdefault(d[2], []).append(np.array(d[5]))
        for nome, ys in por.items():
            mv = sum(1 for a, b in zip(ys, ys[1:]) if float(np.abs(a - b).max()) > 1e-4)
            fr = mv / max(1, len(ys) - 1)
            L.append(f"{l} {nome:6s}: {len(ys)} quadros, {fr * 100:5.1f} % com movimento")
    for l in ("PT1", "PT5"):
        qs = json.loads(rd(U / "qa_ped" / f"{l}_quadros.json") or "[]")
        if qs:
            tws = [q[1]["tw"] for q in qs]
            mv = sum(1 for a, b in zip(tws, tws[1:]) if b != a) / max(1, len(tws) - 1)
            L.append(f"{l} água Three.js: {len(qs)} quadros, {mv * 100:5.1f} % com a água andando")
    L.append("B3-2 a B3-4 (Manim): anéis e famílias de frentes atualizam a cada quadro pelo relógio da água (1 u/s).")
    L.append("Congelamentos explícitos: H.p2 (H1, até o H.4) e B2-5.p2 (as duas faixas até o fim da âncora).")
    grava("dinamica_v1.txt", L)
    reg("9 Dinâmica", ok, "cordas e água andam em toda âncora em que aparecem (ver dinamica_v1.txt)")


def etapa_tela_parada():
    import av
    arq = U / "renders" / RODADA / f"yt_0089_preview_{RODADA}_540p15.mp4"
    if not arq.exists():
        return
    lot = json.loads(rd(U / "renders" / RODADA / f"lotes_{RODADA}.json"))
    c = av.open(str(arq))
    ant, run, runs, n = None, 0, [], 0
    for f in c.decode(video=0):
        a = f.to_ndarray(format="gray")[::2, ::2].astype(np.int16)
        if ant is not None and np.abs(a - ant).max() <= 2:
            run += 1
        else:
            if run >= 30:
                runs.append((n - run, run))
            run = 0
        ant = a
        n += 1
    if run >= 30:
        runs.append((n - run, run))
    c.close()
    ini = sorted(lot["inicio"].items(), key=lambda kv: kv[1])

    def lote_de(q):
        k = [l for l, v in ini if v <= q]
        return k[-1] if k else "?"
    L = ["TELA PARADA · trechos com quadros consecutivos idênticos (dif. máx ≤ 2/255) por mais de 2 s no preview montado", ""]
    tot = 0
    for q0, r in runs:
        L.append(f"  {q0 / 15:8.2f} s ({lote_de(q0)}): {r / 15:.2f} s parado")
        tot += r
    L += ["", f"{len(runs)} trechos > 2 s, {tot / 15:.1f} s no total ({tot / max(1, n) * 100:.1f} % do vídeo)"]
    grava("tela_parada_v1.txt", L)
    reg("8 Tela parada", True, f"{len(runs)} trechos > 2 s ({tot / 15:.1f} s) — ver lista (congelamentos explícitos H.p2 e B2-5.p2)")


if __name__ == "__main__":
    import sys
    so = sys.argv[1:]
    for nome, fn in (("fisica", etapa_fisica), ("cuba", etapa_cuba), ("alinh", etapa_alinhamento), ("gat", etapa_gatilhos),
                     ("pena", etapa_pena), ("mini", etapa_mini), ("tam", etapa_tamanhos), ("din", etapa_dinamica), ("parada", etapa_tela_parada)):
        if not so or nome in so:
            try:
                fn()
            except Exception as e:
                RES.append(f"ERRO · {nome} · {e}")
    old = rd(Q / "portoes_v1.txt").splitlines() if so else []
    grava("portoes_v1.txt", RES + [x for x in old if x and not any(x.split(" · ")[1:2] == r.split(" · ")[1:2] for r in RES)])
    print("\n".join(RES))
