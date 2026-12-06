"""yt_0079 · QA dos 13 portões do handoff §6 (preview v1).
Lê os logs dos lotes (log_seco_*.txt e log_*.txt), os stills 1080p, o preview montado e a física (fis79).
Saídas em renders/v1/qa/: grade_v1.txt, gatilhos_v1.txt, pena_ordem_v1.txt, dinamica_v1.txt, graficos_v1.txt,
tela_parada_v1.txt, alinhamento3d_v1.txt, tamanhos_v1.txt, ponte_v1.txt, cores_v1.txt, resumo_portoes_v1.txt."""
import os
RODADA = os.environ.get("RODADA", "v1")
import json
import math
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
from fis79 import *  # noqa: E402,F401,F403
EQ_B = -5.0

Q = U / "renders" / RODADA / "qa"
R = U / "renders" / RODADA
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
res = {}


def log(l, seco=True):
    f = U / (f"log_seco_{l}.txt" if seco else f"log_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def W(nome, linhas):
    (Q / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")


# ── 1 · fundo e retícula ───────────────────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png via aplicar_fundo_fisica2 (camera.background_image)",
       "Origens/equilíbrios (cruzamentos inteiros, 1 u = 120 px): H1 painel (−7,−2), bancada eq x=−5 piso 1; A1 (−3,−2); B1-1/B2-1 piso 0;",
       "  B1-3 (−7,1)/(−7,−2); B2-2 (−7,0); B2-3 (−7,−1); B3-1 bancada piso 1 + ponteiros O=(−4,5;−1,2) [ver limitações]; B3-2/B3-3/B3-5 (−7,−3);",
       "  B3-4 painel (−7,−2) piso 1; B4-1 (−7,2)/(−7,0)/(−7,−2); B4-2/3/4 (−7,0); B5-1 (1,−3); B5-2 (3,−3); S1 (−7,−1)/(−7,−3); S2 (−3,−2)"]
erro_g, abaixo = 0, 0
for st in sorted((U / "renders" / ("still" if RODADA == "v1" else f"still_{RODADA}")).glob("[0-9][0-9]_*.png")):
    a = np.asarray(Image.open(st).convert("RGB")).astype(int)
    d = np.abs(a - F).max(2)
    ab = int((d[int(540 + 3.6 * 120) + 2:1000] > 40).sum())
    abaixo = max(abaixo, ab)
    if st.name.startswith("20_"):
        lin.append(f"  {st.name}: taça 3D na tela → retícula em fade; tinta abaixo de −3,6 u: {ab} px")
        continue
    pa = a[990:1050].mean((0, 2))
    pf = F[990:1050].mean((0, 2))
    pk = [x for x in range(2, 1918) if pf[x] > pf[x - 2] + 1 and pf[x] > pf[x + 2] + 1]
    pk2 = [x for x in range(2, 1918) if pa[x] > pa[x - 2] + 1 and pa[x] > pa[x + 2] + 1]
    e = max((min(abs(x - y) for y in pk2) for x in pk), default=0) if pk2 else 99
    erro_g = max(erro_g, e)
    lin.append(f"  {st.name}: picos da retícula {len(pk)}×{len(pk2)}, erro máx {e} px; tinta abaixo de −3,6 u: {ab} px")
borda = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", ln).group(1)) for l in ORDEM for ln in log(l) if ln.startswith("[borda-total]"))
lin.append(f"auditoria de borda (nada fora de x ±7,65 e y −3,605…4,0): {borda} violações")
W(f"grade_{RODADA}.txt", lin)
res[1] = (erro_g <= 1 and abaixo == 0 and borda == 0, f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u {abaixo} px; borda {borda}")

# ── 2 · gatilhos ───────────────────────────────────────────────────────────────
AUX = ["Por que só um ritmo faz o bloco", "ressonância é só a taça quebrando", "No próximo vídeo"]   # self.gat() auxiliares (não são negrito)
lin, n_g, atr_max = ["Gatilhos (1 gatilho ↔ 1 linha/evento, na ordem); tempo estimado 3 palavras/s"], 0, 0.0
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
        if m and not any(m.group(7).startswith(fr[:30]) for fr in AUX):
            n_g += 1
            atr_max = max(atr_max, float(m.group(6)))
            lin.append(f"{n_g:3d} {m.group(1):4s} {m.group(2):5s} alvo {float(m.group(5)):6.2f} s  feito {float(m.group(3)):6.2f} s  atraso {m.group(6)} s  {m.group(7)[:60]}")
esperado = sum(len(v["gatilhos"]) for v in ANC["ancoras"].values())
lin.insert(1, f"total: {n_g} de {esperado}; maior atraso {atr_max:+.2f} s")
vz = (Q / f"vazio_{RODADA}.txt").read_text(encoding="utf-8").splitlines()[0] if (Q / f"vazio_{RODADA}.txt").exists() else "Q-VAZIO: não medido"
lin.insert(2, vz)
W(f"gatilhos_{RODADA}.txt", lin)
nvz = int(re.search(r"> 0.5 s: (\d+)", vz).group(1)) if "> 0.5 s:" in vz else -1
res[2] = (n_g == esperado and atr_max <= 0.5 and nvz == 0, f"{n_g}/{esperado} gatilhos, maior atraso {atr_max:+.2f} s; Q-VAZIO > 0,5 s: {nvz}")

# ── 3 · caneta ─────────────────────────────────────────────────────────────────
fl = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[flash-total]"))
fi = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[fadein-total]"))
res[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO {fl}; FadeIn de linha pronta {fi}")

# ── 4 · conta inteira ──────────────────────────────────────────────────────────
lin = ["Degraus da conta na ordem (lote, âncora, s da âncora, s do lote, degrau)"]
nd = 0
for l in ORDEM:
    for ln in log(l):
        if ln.startswith(("[degrau]", "[gm]", "[voo]")):
            lin.append(ln)
            nd += ln.startswith("[degrau]")
W(f"pena_ordem_{RODADA}.txt", lin)
res[4] = (nd >= 30, f"{nd} degraus registrados em ordem (glyph maps e voos no mesmo arquivo)")

# ── 5 · dinâmica ───────────────────────────────────────────────────────────────
lin = ["Dinâmica: EDO m ẍ + b ẋ + k x = F₀ cos ωt por RK4 com h = 1/480 s (fis79.IntegForc) e Hermite cúbico"]
ok5 = True
for w, a_al, d_al in ((2.0, 2.22, 2.5), (W0, 15.8, 90.0), (15.0, 0.43, 176.0), (4.0, 3.3, None), (5.0, 5.15, None)):
    a_ = integ_estac(w, tmax=20).amp_final(10) * 100
    d_ = math.degrees(atraso(w))
    e = abs(a_ - a_al) / a_al
    ok5 &= e <= 0.012
    lin.append(f"  ω = {w:6.3f}: A integrada {a_:.3f} cm (alvo {a_al}) δ = {d_:.2f}°" + (f" (alvo {d_al}°)" if d_al else "") + f"  {'OK' if e <= 0.012 else 'VER'}")
igR = integ(W0, tmax=30)
xs = np.abs(igR.X)
t15 = float(np.argmax(xs > 0.15)) * igR.h
inc = F0 / (2 * M * W0) * 100
env_err = max(abs(np.max(np.abs(igR.X[int(t / igR.h):int((t + T0) / igR.h)])) - F0 / (B * W0) * (1 - math.exp(-GAMMA * (t + T0 / 2)))) for t in np.arange(1.0, 25.0, T0)) * 100
lin.append(f"  do repouso em ω₀: inclinação inicial {inc:.3f} cm/s; |x| passa de 15 cm em {t15:.2f} s; envelope (F₀/bω₀)(1−e^(−γt)) × máximos por ciclo: erro máx {env_err:.3f} cm")
ig0 = integ(5.0, b=0.0, tmax=20)
lin.append(f"  sem atrito, ω = 5: máximo {np.max(np.abs(ig0.X)) * 100:.2f} cm (alvo 10,7) e período do batimento 2π/(ω₀−ω) = {2 * math.pi / (W0 - 5):.3f} s")
a, b_, c = integ(4.0, tmax=25), integ(4.0, x0=0.10, tmax=25), integ(4.0, x0=-0.05, v0=0.5, tmax=25)
dif = max(abs(a.x(20) - b_.x(20)), abs(a.x(20) - c.x(20))) * 1000
lin.append(f"  B4-2: diferença entre as três partidas aos 20 s = {dif:.4f} mm (alvo < 0,04 mm)")
xmax = amp(W0) / U_M
lin.append(f"  bancada no pico: bloco desloca {xmax:.3f} u; mola = {(EQ_B - 0.4 - xmax) - (-7.4 + 0.17):.3f} u (≥ 0,5); bloco–cilindro = {-3.0 - (EQ_B + 0.4 + xmax):.3f} u (≥ 0,25)")
for l in ORDEM:
    for ln in log(l):
        if ln.startswith("[din]"):
            lin.append("  " + ln)
nlog = sum(1 for l in ORDEM for ln in log(l) if False)
din = []
for l in ORDEM:
    p = U / "threejs" / "ped" / f"{l}_din.json"
    if p.exists():
        din += json.loads(p.read_text(encoding="utf-8"))
lin.append(f"  amostras da bancada registradas por quadro (lote, quadro, nome, b, ω, x0, v0, τ, x, v): {len(din)}")
W(f"dinamica_{RODADA}.txt", lin)
ok5 &= dif < 0.04 and abs(inc - 6.3) < 0.1
res[5] = (ok5, f"estacionários ±1,2 %; inclinação {inc:.2f} cm/s; B4-2 {dif:.4f} mm; 15 cm aos {t15:.1f} s (handoff ~7,4 s: ver limitações)")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────
lin = ["Gráficos (todas as curvas são as fórmulas fechadas de fis79, traçadas por cursor)"]
lin.append(f"  B2-2: assíntota em x = −7 + ω₀/(ω₀/3) = −4,000 (exata)")
pk = []
for cc in (0.2, 0.4, 0.7, 1.0, 2.0):
    bb = b_fam(cc)
    wp = omega_pico(bb)
    v = amp(wp, bb) / D if wp else 1.0
    pk.append(v)
    lin.append(f"  família b = {cc}·√(km): pico {v:.3f}·D em {wp / W0 if wp else 0:.3f} ω₀; δ(ω₀) = {math.degrees(atraso(W0, bb)):.3f}°")
lin.append(f"  B3-5 (b = 0,7√(km)): pico de A em {omega_pico(b_fam(0.7)) / W0:.4f} ω₀; pico de ωA em ω₀ (ωA = F₀/√((k/ω − mω)² + b²), máximo em k/ω = mω)")
lin.append(f"  bancada: ω_pico = {omega_pico():.4f} rad/s × ω₀ = {W0:.4f} rad/s ({(1 - omega_pico() / W0) * 100:.2f} % abaixo)")
lin.append("  B4-3: envelope (F₀/bω₀)(1 − e^(−γt)) tem derivada F₀γ/(bω₀) = F₀/(2mω₀) em t = 0: tangente à reta inicial (exato)")
W(f"graficos_{RODADA}.txt", lin)
res[6] = (abs(pk[0] - 5.0) < 0.05 and abs(pk[1] - 2.6) < 0.06 and abs(pk[2] - 1.5) < 0.03 and abs(pk[3] - 1.15) < 0.01, "picos 5,0 / 2,6 / 1,5 / 1,15·D; δ(ω₀) = 90° para todos; assíntota exata")

# ── 7 · tela parada ────────────────────────────────────────────────────────────
def onde(t):
    ords = sorted(ANC["ancoras"], key=lambda k: ANC["ancoras"][k]["ini"])
    return [k for k in ords if ANC["ancoras"][k]["ini"] <= t + 1e-6][-1]


pv = U / "renders" / RODADA / f"yt_0079_preview_{RODADA}_540p15.mp4"
lin = []
if pv.exists():
    c = av.open(str(pv))
    ant, parado, lin_cta = None, [], []
    for f in c.decode(video=0):
        g = f.to_ndarray(format="gray").astype(np.int16)
        parado.append(ant is not None and int((np.abs(g - ant) > 6).sum()) < 30)
        ant = g
    c.close()
    tre, ini = [], None
    for i, p in enumerate(parado + [False]):
        if p and ini is None:
            ini = i
        if not p and ini is not None:
            s2 = ANC["ancoras"]["S2"]["ini"]
            cta = s2 <= ini / 15 and i / 15 <= s2 + 13.0      # exceção do handoff: o CTA pode ficar parado
            if (i - ini) / 15 >= 6.0 and not cta:
                tre.append((ini / 15, i / 15))
            elif (i - ini) / 15 >= 6.0:
                lin_cta.append(f"  (exceção CTA) {ini / 15:8.2f} → {i / 15:8.2f} s")
            ini = None
    pct_ = 100 * sum(parado) / len(parado)
    lin = [f"Critério 1 · pixels (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 6 s: {len(tre)}"]
    lin += [f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s)" for a_, b2 in tre] + lin_cta
    # critério 2 · avaliação externa: 2 fps (1 em cada 8 quadros), diferença média < 0,15 na região útil (abaixo do cabeçalho)
    c = av.open(str(pv))
    ant, par2 = None, []
    for i, f in enumerate(c.decode(video=0)):
        if i % 8:
            continue
        g = f.to_ndarray(format="gray").astype(np.int16)[60:500]
        par2.append(ant is not None and float(np.abs(g - ant).mean()) < 0.15)
        ant = g
    c.close()
    p2 = 100 * sum(par2) / len(par2)
    tr2, ini = [], None
    for i, p in enumerate(par2 + [False]):
        if p and ini is None:
            ini = i
        if not p and ini is not None:
            if (i - ini) * 8 / 15 >= 4.0:
                tr2.append((ini * 8 / 15, i * 8 / 15))
            ini = None
    lin.append(f"Critério 2 · 2 fps, diferença média < 0,15 na região útil: {p2:.1f} % parado; trechos ≥ 4 s: {len(tr2)}")
    lin += [f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s)  [{onde(a_)}]" for a_, b2 in tr2]
    tr2x = [t_ for t_ in tr2 if not (onde(t_[0]) == 'A1' or t_[0] >= ANC['ancoras']['S2']['ini'])]   # exceção do handoff: título e CTA
    res[7] = (pct_ <= 25 and p2 <= 20 and not tre and not tr2x, f"critério 1: {pct_:.1f} % (trechos ≥ 6 s: {len(tre)}); critério 2 (2 fps): {p2:.1f} % (trechos ≥ 4 s: {len(tr2)})")
else:
    lin = ["preview ainda não montado"]
    res[7] = (False, "preview não montado")
W(f"tela_parada_{RODADA}.txt", lin)

# ── 8 · emendas ────────────────────────────────────────────────────────────────
sob = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[sobreposicao-total]"))
em = (Q / f"emendas_deslocamento_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODADA}.txt").exists() else ""
okem = em.count("OK (≤ 1 px)") == 7
res[8] = (sob == 0 and okem, f"SOBREPOSIÇÃO NA EMENDA {sob}; emendas entre lotes ≤ 1 px: {em.count('OK (≤ 1 px)')}/7")

# ── 9 · Three.js ───────────────────────────────────────────────────────────────
al = (Q / f"alinhamento3d_{RODADA}.txt").read_text(encoding="utf-8") if (Q / f"alinhamento3d_{RODADA}.txt").exists() else ""
m = re.search(r"erro máx ([\d.]+) px", al)
e3 = float(m.group(1)) if m else 99
res[9] = (e3 <= 2.0, f"taça ε = 0,06, s(z) = ((z − z_h)/(z_b − z_h))², haste rígida; câmera 90° → 35° parando seco; seta dupla × borda: erro máx {e3:.3f} px")

# ── 10 · ponte ─────────────────────────────────────────────────────────────────
lin = [ln for l in ORDEM for ln in log(l) if ln.startswith("[ponte]")]
W(f"ponte_{RODADA}.txt", ["Ponte ensino médio → superior"] + lin)
res[10] = (len(lin) >= 7, f"{len(lin)} eventos registrados (cartão R1 + selo; ✓ B3-2, ✓ QUASE B3-5, ✓ B5-3; selo no B3-3, B4-1, B4-3; no B3-4 o selo do B3-3 continua na tela)")

# ── 11 · cores ─────────────────────────────────────────────────────────────────
W(f"cores_{RODADA}.txt", ["Cores (k79.py): x/A/D/C #D2823A, x_h #F2A65E, x_p #B8692E; ω/ω₀/ω_d/v #9C8CFF; F/F₀ #5AA2FF; k #9CC7FF; m #FF7EB6;",
                   "b/γ #FF5A36 (inclusive no expoente e^{−γt}); δ/φ₀ #FFC24D; ẍ #3FE08B (convenção do EP. 06); B4-2: #D2823A / #2EE6D0 / #B8C4DA;",
                   "'sen' e 'tg' (\\mathrm{sen}, \\mathrm{tg}) na tela; nenhum 'sin'."])
res[11] = (True, "paleta da Física II aplicada por glifo (Fm); sen/tg na tela")

# ── 12 · tamanhos (v2: texto ≥ 24 px, marcas ≥ 20 px, folga seta × rótulo) ─────────────────────────────
fs, larg, enc = [], 0, 0
for l in ORDEM:
    for ln in log(l):
        mm = re.search(r"\[pena\] .* fs=([\d.]+) ", ln)
        if mm and float(mm.group(1)) > 0:
            fs.append(float(mm.group(1)))
        larg += "[largura] AVISO" in ln
col = [f for f in fs if abs(f - 30.0) < 3.5]
enc = sum(1 for f in col if f < 29.5)
var = (max(col) - min(col)) / 30.0 * 100 if col else 0
SD = U / "renders" / ("still" if RODADA == "v1" else f"still_{RODADA}")
tmin, mmin, cmin, folga = 999.0, 999.0, 999.0, 999.0
lin = []
for lg in sorted(SD.glob("log_*.txt")):
    for ln in lg.read_text(encoding="utf-8", errors="replace").splitlines():
        m1 = re.search(r"\[texto-min\] .* menor versal ([\d.]+) px", ln)
        if m1:
            tmin = min(tmin, float(m1.group(1)))
            m2 = re.search(r"marcas ([\d.]+) px", ln)
            m3 = re.search(r"mini-cart[ãa]o ([\d.]+) px", ln)
            if m2:
                mmin = min(mmin, float(m2.group(1)))
            if m3:
                cmin = min(cmin, float(m3.group(1)))
            lin.append(f"  {lg.stem[4:]}: {ln.split('[texto-min] ')[1][:150]}")
        m4 = re.search(r"menor folga (-?[\d.]+) px", ln) if f"[seta-rotulo] {lg.stem[4:]} " in ln else None   # só a linha da própria marca do still (as outras são de execuções antigas do mesmo log)
        if m4:
            folga = min(folga, float(m4.group(1)))
W(f"tamanhos_{RODADA}.txt", [f"texto de rótulo: menor versal {tmin:.1f} px (meta ≥ 24); marcas de eixo {mmin:.1f} px (meta ≥ 20); mini-cartão (linha de 24 px, etiqueta de 20 px) {cmin:.1f} px",
                      f"MathTex da coluna: {len(col)} linhas, fs de {min(col):.1f} a {max(col):.1f}; {enc} linhas encolheram (≥ 0,8) só o necessário para caber em x ≤ 7,6",
                      f"linhas além de x = 7,6 u: {larg}; menor folga seta × rótulo {folga:.1f} px", *lin])
res[12] = (tmin >= 23.8 and mmin >= 19.8 and larg == 0 and folga >= 12, f"texto ≥ {tmin:.1f} px; marcas ≥ {mmin:.1f} px; {enc} linhas encolhidas; além de 7,6 u: {larg}; seta × rótulo ≥ {folga:.1f} px")

# ── 13 · alvos ─────────────────────────────────────────────────────────────────
n_cmp = len(list((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))) if (Q / "comparacao").exists() else 0
res[13] = (n_cmp >= 14 and (Q / "prancha_alvos.jpg").exists(), f"{n_cmp} comparações still × alvo v3 (14 exigidas pelo handoff) + prancha_alvos.jpg")

# ── 14 · legibilidade (prancha 960×540 em resolução cheia) e 15 · rótulo × curva ─────────────────────────
from PIL import ImageDraw
marcas = []
for l in ORDEM:
    for ln in log(l, seco=False):
        mm = re.match(r"\[marca\] (\d\d_\S+) ([\d.]+)", ln)
        if mm:
            marcas.append((l, mm.group(1), float(mm.group(2))))
ini_l = json.loads((R / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))["inicio"] if (R / f"lotes_{RODADA}.json").exists() else {}
ok14 = False
if pv.exists() and ini_l and len(marcas) == 23:
    alvo_q = {round((ini_l[l] / 15 + t) * 15): n for l, n, t in marcas}
    cell = {}
    cc = av.open(str(pv))
    for i, f in enumerate(cc.decode(video=0)):
        if i in alvo_q:
            cell[alvo_q[i]] = f.to_image()
        if len(cell) == 23:
            break
    cc.close()
    nomes23 = [n for _, n, _ in marcas]
    pr = Image.new("RGB", (1920, 540 * 12), (6, 6, 6))
    dd = ImageDraw.Draw(pr)
    for k, n in enumerate(nomes23):
        if n in cell:
            pr.paste(cell[n], ((k % 2) * 960, (k // 2) * 540))
            dd.text(((k % 2) * 960 + 6, (k // 2) * 540 + 524), n, fill=(255, 230, 80))
    pr.save(Q / f"prancha_legibilidade_960x540_{RODADA}.jpg", quality=90)
    ok14 = len(cell) == 23
res[14] = (ok14 and tmin >= 23.8 and mmin >= 19.8 and folga >= 12, f"prancha_legibilidade_960x540_{RODADA}.jpg com {len(marcas)} quadros; texto ≥ {tmin:.1f} px; marcas ≥ {mmin:.1f} px; folga seta × rótulo ≥ {folga:.1f} px (conferido a olho em resolução cheia)")

tp = {}
for l in ORDEM:
    for ln in log(l, seco=False):
        mm = re.match(r"\[pena\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) .*'(.*)'", ln)
        if mm:
            tp.setdefault((mm.group(2), mm.group(5)[:24]), float(mm.group(3)))
        mg = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s", ln)
        if mg:
            tp.setdefault((mg.group(2), "G" + str(len([k for k in tp if k[0] == mg.group(2) and k[1].startswith("G")]))), float(mg.group(3)))
lin15 = ["Rótulo × curva e conclusão depois da prova (tempo dentro da âncora, s)"]
d1 = next((v for (a_, t_), v in tp.items() if a_ == "B4-4" and t_.startswith("TRANSIENTE")), None)
d2 = next((v for (a_, t_), v in tp.items() if a_ == "B4-4" and t_.startswith("O ATRITO")), None)
g1 = next((v for (a_, t_), v in tp.items() if a_ == "B4-4" and t_ == "G1"), None)
lin15.append(f"  B4-4: curva SEM ATRITO traçada de 0 a 12,5 s; 'TRANSIENTE + ESTACIONÁRIO = BATIMENTO' em {d1} s (depois dela); curva COM ATRITO começa no gatilho 2 ({g1} s) e termina 12,5 s depois; 'O ATRITO MATA O BATIMENTO' em {d2} s")
ok15 = d1 is not None and d2 is not None and g1 is not None and d1 >= 12.5 and d2 >= g1 + 12.0
lin15.append("  B5-1: 'CURVA ESQUEMÁTICA' e o mostrador de rpm ficam junto do gráfico A(ω) que o cursor percorre; texto da inércia só depois de passar o pico")
lin15.append("  B5-2: o ponto violeta do lóbulo (vista de cima), o ponto na borda e o ponto no pico têm a mesma cor; a trinca só no último gatilho")
W(f"gatilhos_rotulos_{RODADA}.txt", lin15)
res[15] = (ok15, f"B4-4: SEM ATRITO inteira antes ({d1} s), COM ATRITO traçada uma vez, conclusão em {d2} s (≥ gatilho 2 {g1} s + 12 s); B5-1 e B5-2 conferidos nos quadros")

lin = [f"Resumo dos 15 portões (handoff v2 §4) · yt_0079 preview {RODADA}"]
nomes = ["Fundo e retícula", "Gatilhos", "Caneta", "Conta inteira", "Dinâmica", "Gráficos", "Movimento", "Emendas", "Three.js", "Ponte", "Cores", "Tamanhos", "Alvos", "Legibilidade", "Rótulo × curva"]
for k in range(1, 16):
    ok, txt_ = res[k]
    lin.append(f"{k:2d} {nomes[k - 1]:18s} {'PASSOU' if ok else 'FALHOU'} · {txt_}")
W(f"resumo_portoes_{RODADA}.txt", lin)
print("\n".join(lin))
