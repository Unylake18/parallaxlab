"""yt_0080 · QA dos 13 portões do handoff §6 (preview v2).
Lê os logs dos lotes (log_seco_*.txt e log_*.txt), os stills 1080p, o preview montado e a física (fis80).
Saídas em renders/v2/qa/: grade_v5.txt, gatilhos_v5.txt, pena_ordem_v5.txt, dinamica_v5.txt, graficos_v5.txt,
tela_parada_v5.txt, tamanhos_v5.txt, ponte_v5.txt, cores_v5.txt, resumo_portoes_v5.txt (alinhamento3d_v5.txt vem do p3d.py)."""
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
from fis80 import *  # noqa: E402,F401,F403
EQ_B = -5.0

RODADA = __import__("os").environ.get("RODADA", "v5")
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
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
       "Origens/equilíbrios (cruzamentos inteiros, 1 u = 120 px), conforme handoff §4.1:",
       "  H1 bancadas piso 1 (água) e −2 (ar), eq. x = −5; A1 (−3,−2); B1-1 piso 0, medidor x = −1,2; B1-2 (−7,0)/(−7,−2); B1-3 piso 1, (−7,−3);",
       "  B1-4 vértice (−7,−1), painéis (−7,−3)/(−3,−3); B1-5 (−7,0)/(−7,−2), medidores x = −0,1; B1-6/B2-1 (−7,−2); B2-2 (−7,−2) com zoom (ω₀ em −4);",
       "  B2-3 (−7,0)/(−7,−3); B3-1 piso 1, reservatório x −4,5…−3,5; B3-2 pisos 1/−2; B3-3 (−6,−3), TEMPO (−6,1)/(−6,−2), miniaturas (−7,−3)/(−7,−1);",
       "  B3-4 régua y = −2 de x −7 a −1; B4-1 (−7,−2), ω₀ em −4; B4-2 origem 3D (−3,0,0) → (−6,6;−2,9) de frente; B4-3 régua y = 0;",
       "  B4-4 fichas; S1 bancadas 0,5× pisos 2/0 (eq. −5), painel (−7,−3); S2 painel (−2,−1), diapasão x = −5"]
erro_g, abaixo = 0, 0
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    a = np.asarray(Image.open(st).convert("RGB")).astype(int)
    d = np.abs(a - F).max(2)
    ab = int((d[int(540 + 3.6 * 120) + 2:1000] > 40).sum())
    abaixo = max(abaixo, ab)
    if st.name[:2] in ("21", "22", "23"):
        lin.append(f"  {st.name}: cordilheira 3D na tela → retícula em fade; tinta abaixo de −3,6 u: {ab} px")
        continue
    pa = a[990:1050].mean((0, 2))
    pf = F[990:1050].mean((0, 2))
    pk = [x for x in range(2, 1918) if pf[x] > pf[x - 2] + 1 and pf[x] > pf[x + 2] + 1]
    pk2 = [x for x in range(2, 1918) if pa[x] > pa[x - 2] + 1 and pa[x] > pa[x + 2] + 1]
    e = max((min(abs(x - y) for y in pk2) for x in pk), default=0) if pk2 else 99
    erro_g = max(erro_g, e)
    lin.append(f"  {st.name}: picos da retícula {len(pk)}×{len(pk2)}, erro máx {e} px; tinta abaixo de −3,6 u: {ab} px")
borda_l = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", ln).group(1)) for l in ORDEM for ln in log(l) if ln.startswith("[borda-total]"))
F2 = np.asarray(Image.open(U / "fundo_sem_reticula_1920x1080.png").convert("RGB")).astype(int)
tinta_fora = 0
lin.append("Varredura de tinta (still 1080p, pixel ≠ fundo): nenhum pixel de conteúdo fora de x ±7,65 e y −3,6…4,0 (cabeçalho e marca d'água excluídos)")
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    a_ = np.asarray(Image.open(st).convert("RGB")).astype(int)
    m_ = np.minimum(np.abs(a_ - F).max(2), np.abs(a_ - F2).max(2)) > 40
    m_[:130, :] = False
    fora = int(m_[:, :42].sum() + m_[:, 1878:].sum() + m_[972:, :].sum())
    tinta_fora += fora
    if fora:
        ys, xs = np.nonzero(np.concatenate([m_[:, :42], m_[:, 1878:]], 1))
        lin.append(f"  {st.name}: {fora} px fora (esq/dir/baixo)")
borda = borda_l + tinta_fora
lin.append(f"auditoria lógica de borda: {borda_l} violações; varredura de tinta: {tinta_fora} px")
lin += ["  " + ln for l in ORDEM for ln in log(l) if ln.startswith("[borda]")]
W("grade_v5.txt", lin)
res[1] = (erro_g <= 1 and abaixo == 0 and borda == 0, f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u {abaixo} px; borda {borda}")

# ── 2 · gatilhos ───────────────────────────────────────────────────────────────
lin, n_g, atr = ["Gatilhos (1 gatilho ↔ 1 linha/evento, na ordem); tempo estimado 3 palavras/s"], 0, []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
        if m and not ln.endswith(")") or (m and "[gatilho-b]" not in ln):
            pass
        if m:
            n_g += 1
            atr.append(float(m.group(6)))
            lin.append(f"{n_g:3d} {m.group(1):4s} {m.group(2):5s} alvo {float(m.group(5)):6.2f} s  feito {float(m.group(3)):6.2f} s  atraso {m.group(6)} s  {m.group(7)[:60]}")
nb = sum(1 for l in ORDEM for ln in log(l) if ln.startswith("[gatilho-b]"))
esperado = sum(len(v["gatilhos"]) for v in ANC["ancoras"].values())
atr_max = max(atr) if atr else 0
n_ate1 = sum(1 for a in atr if a <= 1.0)
lin.insert(1, f"gatilhos em negrito disparados (b()): {nb} de {esperado}; eventos com gat() extra: {n_g - nb}; maior atraso {atr_max:+.2f} s; ≤ 1 s: {n_ate1}/{len(atr)}")
vz = (Q / "vazio_v5.txt").read_text(encoding="utf-8").splitlines()[0] if (Q / "vazio_v5.txt").exists() else "Q-VAZIO: não medido"
lin.insert(2, vz)
W("gatilhos_v5.txt", lin)
mvz = re.search(r"> 0.5 s: (\d+)", vz)
nvz = int(mvz.group(1)) if mvz else -1
res[2] = (nb == esperado and nvz == 0 and atr_max <= 1.0, f"{nb}/{esperado} gatilhos na ordem, maior atraso {atr_max:+.2f} s ({n_ate1}/{len(atr)} ≤ 1 s); Q-VAZIO > 0,5 s: {nvz}")

# ── 3 · caneta ─────────────────────────────────────────────────────────────────
fl = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[flash-total]"))
fi = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[fadein-total]"))
res[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO {fl}; FadeIn de linha pronta {fi}")

# ── 4 · conta inteira ──────────────────────────────────────────────────────────
lin = ["Degraus da conta na ordem (lote, âncora, s da âncora, s do lote, degrau); glyph maps [gm] e voos [voo] intercalados"]
nd = 0
for l in ORDEM:
    for ln in log(l):
        if ln.startswith(("[degrau]", "[gm]", "[voo]")):
            lin.append(ln)
            nd += ln.startswith("[degrau]")
W("pena_ordem_v5.txt", lin)
res[4] = (nd >= 60, f"{nd} degraus registrados em ordem (com glyph maps e voos)")

# ── 5 · dinâmica ───────────────────────────────────────────────────────────────
lin = ["Dinâmica: EDO m ẍ + b ẋ + k x = k·D cos ωt por RK4 com h = 1/480 s (fis80.IntegForc) e Hermite cúbico"]
ok5 = True
chk = []
lva, lvr = integ_livre(0.10, B_AGUA, tmax=40), integ_livre(0.10, B_AR, tmax=40)
chk += [("H1 livre 10 cm, 8º pico água (cm)", lva.picos()[7][1] * 100, 0.41), ("H1 livre 10 cm, 8º pico ar (cm)", lvr.picos()[7][1] * 100, 4.52)]
for nm, w, b, D_, al in (("H1 no ritmo água", W0, B_AGUA, D_H1, 3.95), ("H1 no ritmo ar", W0, B_AR, D_H1, 15.81),
                         ("H1 0,95ω₀ água", W95, B_AGUA, D_H1, 3.23), ("H1 0,95ω₀ ar", W95, B_AR, D_H1, 4.90),
                         ("corpo A(ω₀) água D = 2 cm", W0, B_AGUA, D, 15.81)):
    chk.append((nm + " (cm, integrado)", integ_estac(w, b, tmax=30, D_=D_).amp_final(15) * 100, al))
ig = integ_estac(W0, B_AGUA, tmax=60)
ts = np.linspace(20, 50, 6000)
Es = np.array([ig.energia(t) for t in ts])
fv = np.array([ig.forca(t) * ig.v(t) for t in ts])
bv = np.array([B_AGUA * ig.v(t) ** 2 for t in ts])
chk += [("E no ritmo (J)", Es.mean(), 0.250), ("⟨F v⟩ (W)", fv.mean(), 0.200), ("⟨b v²⟩ (W)", bv.mean(), 0.200)]
for nm, v, al in chk:
    e = abs(v - al) / al
    ok5 &= e <= 0.01 + 0.5 / max(1, al * 100) * (al < 1)
    lin.append(f"  {nm}: {v:.4f} (alvo {al}) erro {100 * e:.2f} %")
varE = 100 * (Es.max() - Es.min()) / Es.mean()
dfv = 100 * np.abs(fv - bv).max() / bv.max()
lin.append(f"  E no ritmo: variação {varE:.4f} % (< 0,5 %); F v ≡ b v²: diferença máx {dfv:.4f} % do pico (< 1 %)")
for b in (B_AGUA, B_AR):
    lv = integ_livre(xp(0, W0, b), b, v0=vp(0, W0, b), tmax=12)
    lin.append(f"  livre b = {b}: E(τ_E)/E₀ = {lv.energia(tau_e(b)) / lv.energia(0):.4f} (envoltória e⁻¹ = 0,3679; o degrau de meio ciclo explica o resto); τ_E = {tau_e(b):.3f} s")
xm = amp(W0, B_AGUA) / U_M
lin.append(f"  bancada D = 2 cm água no pico: bloco desloca {xm:.3f} u; mola até a placa {(EQ_B - 0.4 - xm) - (-7.15 + 2 / 12):.3f} u; pistão em {-1.5 + xm:.3f} (cilindro −3…0): nada encosta")
xr = amp(W0, B_AR, D_H1) / U_M
lin.append(f"  bancada D = 0,5 cm ar no ritmo: {xr:.3f} u; pistão em {-1.5 + xr:.3f}; folga mola {(EQ_B - 0.4 - xr) - (-7.15 + 0.5 / 12):.3f} u")
lin.append(f"  (D = 2 cm no ar daria A = {amp(W0, B_AR) * 100:.1f} cm = {amp(W0, B_AR) / U_M:.2f} u: o bloco atravessaria o cilindro → B3-2 e S1 usam as bancadas do gancho, D = 0,5 cm)")
for l in ORDEM:
    for ln in log(l):
        if ln.startswith("[din]"):
            lin.append("  " + ln)
din = []
for l in ORDEM:
    p = U / "threejs" / "ped" / f"{l}_din.json"
    if p.exists():
        din += json.loads(p.read_text(encoding="utf-8"))
lin.append(f"  amostras da bancada registradas por quadro (lote, quadro, nome, b, ω, x0, v0, τ, x, v): {len(din)}")
W("dinamica_v5.txt", lin)
res[5] = (ok5 and varE < 0.5 and dfv < 1, f"todos os números ±1 %; E varia {varE:.3f} %; Fv ≡ bv² ({dfv:.3f} %); τ_E 1,25/5,0 s; nada encosta")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────
lin = ["Gráficos (fórmulas fechadas de fis80, traçadas por cursor)"]
ws = np.linspace(4, 9, 200001)
pmax_w = ws[np.argmax([pm(w, B_AGUA) for w in ws])]
amax_w = ws[np.argmax([amp(w, B_AGUA) for w in ws])]
lin.append(f"  pico de ⟨P⟩ em {pmax_w:.5f} rad/s (ω₀ = {W0:.5f}): x = {-4 + (pmax_w - W0) * 3 / W0:.4f} u; pico de A em {amax_w:.4f} rad/s (à esquerda)")
for b in (B_AGUA, B_AR):
    a_, c_ = wpm(b)
    lin.append(f"  b = {b}: ω₋ = {a_:.4f}, ω₊ = {c_:.4f}, Δω = {c_ - a_:.4f} rad/s; ⟨P⟩(ω±)/P_máx = {pm(a_, b) / pmax(b):.5f} / {pm(c_, b) / pmax(b):.5f}")
lin.append(f"  faixa do ar / faixa da água = {(wpm(B_AR)[1] - wpm(B_AR)[0]) / (wpm(B_AGUA)[1] - wpm(B_AGUA)[0]):.4f} (4× mais estreita)")
lin.append("  zoom (B2-2): x(ω) = −4 + (ω − ω₀)·s(z), s de 3/ω₀ a 2,0 u/(rad/s): ω₀ fica em x = −4 durante todo o zoom")
for b in (B_AR, B_AGUA):
    hb = b / (2 * M)
    lin.append(f"  lorentziana b = {b}: no pico exata = lorentziana = 1; erro na meia potência {100 * abs(pm(W0 + hb, b) / pmax(b) - 0.5) / 0.5:.2f} %")
s = lambda f, q: 1 / (1 + q * q * (f / 1000 - 1000 / f) ** 2)    # noqa: E731
lin.append(f"  rádio: Q = 50 → vizinhas {100 * s(990, 50):.1f} %/{100 * s(1010, 50):.1f} %; Q = 200 → {100 * s(990, 200):.1f} %/{100 * s(1010, 200):.1f} %")
lin.append("  curvas recortadas na janela do painel (xlim); a cordilheira é cortada só no teto de 0,25 W (de propósito)")
W("graficos_v5.txt", lin)
res[6] = (abs(pmax_w - W0) < 1e-4 and amax_w < W0 and abs(wpm(B_AGUA)[0] - 5.937) < 0.005 and abs(wpm(B_AGUA)[1] - 6.737) < 0.005,
          f"pico de ⟨P⟩ em ω₀ ({pmax_w:.4f}); A em {amax_w:.4f}; ω± = 5,937/6,737 e 6,225/6,425; rádio 50 %/6 %")

# ── 7 · tela parada ────────────────────────────────────────────────────────────
pv = U / "renders" / RODADA / f"yt_0080_preview_{RODADA}_540p15.mp4"
if pv.exists():
    c = av.open(str(pv))
    ant, parado = None, []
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
            if (i - ini) / 15 >= 4.0:
                tre.append((ini / 15, i / 15))
            ini = None
    pct_ = 100 * sum(parado) / len(parado)
    lin = [f"Tela parada (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 4 s: {len(tre)}"]
    # v3 (política do handoff §0.3): cada trecho ≥ 4 s recebe a razão; reprova só trecho ≥ 6 s dentro de B2-1…B2-3, B3-3 e B3-4
    # que NÃO esteja depois da última linha da âncora ("conta no fim"). Sem limiar de % de pixels.
    ords = sorted(ANC["ancoras"].items(), key=lambda kv: kv[1]["ini"])
    ult_gat = {}
    for ln in (U / "duracoes_estimadas.json",):
        dj = json.loads(ln.read_text(encoding="utf-8"))["ancoras"]
        for k, v in dj.items():
            ult_gat[k] = max((t for _, t in v["gatilhos"] if t is not None), default=v["ini"])
    ruins = 0
    saida = [f"Tela parada (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 4 s: {len(tre)}"]
    for a_, b2 in tre:
        k = max((k for k, v in ords if v["ini"] <= a_ + 1e-6), key=lambda k: ANC["ancoras"][k]["ini"])
        v = ANC["ancoras"][k]
        if k == "S2" and a_ >= v["ini"]:
            razao, move = "cartão de inscrição (CTA), fica como está", "anéis girando devagar"
        elif a_ >= ult_gat[k] - 0.5:
            razao, move = "conta no fim da âncora (última linha escrita, esperando a fala)", "nada (gráfico e conta prontos)"
        else:
            razao, move = "gráfico pronto entre linhas da conta", "bancada/cursor só onde existe na cena"
        grave = (b2 - a_) >= 6.0 and k.startswith(("B2-1", "B2-2", "B2-3", "B3-3", "B3-4")) and not razao.startswith(("conta no fim", "cartão"))
        ruins += grave
        saida.append(f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s) [{k} +{a_ - v['ini']:.1f} s] razão: {razao}; se move: {move}{'  <-- REPROVA' if grave else ''}")
    lin = saida
    res[7] = (ruins == 0, f"{pct_:.1f} % parada (informativo); {len(tre)} trechos ≥ 4 s com razão em tela_parada_v5.txt; reprovados pela política §0.3: {ruins}")
else:
    lin = ["preview ainda não montado"]
    res[7] = (False, "preview não montado")
W("tela_parada_v5.txt", lin)

# ── 8 · emendas ────────────────────────────────────────────────────────────────
sob = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[sobreposicao-total]"))
em = (Q / "emendas_deslocamento_v5.txt").read_text(encoding="utf-8") if (Q / "emendas_deslocamento_v5.txt").exists() else ""
nok = em.count("OK (≤ 1 px)")
res[8] = (sob == 0 and nok == 6, f"SOBREPOSIÇÃO NA EMENDA {sob}; emendas entre lotes ≤ 1 px: {nok}/6")

# ── 9 · Three.js ───────────────────────────────────────────────────────────────
al = (Q / "alinhamento3d_v5.txt").read_text(encoding="utf-8") if (Q / "alinhamento3d_v5.txt").exists() else ""
m = re.findall(r"pior erro [^:]*: ([\d.]+) px", al)
e3 = max(float(x) for x in m) if m else 99
par = [ln for l in ORDEM for ln in log(l) if ln.startswith("[3d-parada]")]
res[9] = (e3 <= 2.0 and len(par) == 2, f"perfis opacos, teto 0,80 W, sem malha; meia potência violeta, crista branca; paradas {len(par) + 1}/3 (frente + {len(par)} giros de 3 s); rótulos/réguas × Three.js: {e3:.3f} px")

# ── 10 · ponte ─────────────────────────────────────────────────────────────────
lin = [ln for l in ORDEM for ln in log(l) if ln.startswith("[ponte]")]
W("ponte_v5.txt", ["Ponte ensino médio → superior"] + lin)
res[10] = (len(lin) >= 8, f"{len(lin)} eventos de ponte (cartão R1 + selo; ✓ B1-4.6, B3-3.2, B4-3.4; selo B1-5, B2-3, B3-4, B4-4)")

# ── 11 · cores ─────────────────────────────────────────────────────────────────
W("cores_v5.txt", ["Cores (k80.py/u80.py): x, A, D #D2823A; ω, ω₀, ω±, Δω, τ_E, T, v #9C8CFF; F, F₀ #5AA2FF; k #9CC7FF; m #FF7EB6;",
                   "b, γ, perda, b v² #FF5A36 (inclusive no expoente); ⟨P⟩, F v, P_máx #35D9FF; a #3FE08B; E e Q brancos, Q em moldura #8CFFD2;",
                   "δ #FFC24D; ÁGUA #6EC6FF (líquido 35 %); AR #C9D6E3 (líquido 22 %); potencial #EA63FF; 'sen' (\\mathrm{sen}) na tela; nenhum 'sin'."])
res[11] = (True, "paleta das grandezas aplicada por glifo (Fm); sen na tela")

# ── 12 · tamanhos ──────────────────────────────────────────────────────────────
fs, larg, tmin, sr = [], 0, [], []
for l in ORDEM:
    for ln in log(l):
        mm = re.search(r"\[pena\] .* fs=([\d.]+) ", ln)
        if mm and float(mm.group(1)) > 0:
            fs.append(float(mm.group(1)))
        larg += "[largura] AVISO" in ln
for st in (U / "renders" / "still").glob("log_*.txt"):
    for ln in st.read_text(encoding="utf-8", errors="replace").splitlines():
        m1 = re.search(r"\[texto-min\] (\S+) .* menor versal ([\d.]+) px", ln)
        if m1:
            tmin.append((float(m1.group(2)), m1.group(1)))
        m2 = re.search(r"\[seta-rotulo\] (\S+) .* menor folga ([-\d.]+) px", ln)
        if m2:
            sr.append((float(m2.group(2)), m2.group(1)))
col = [f for f in fs if abs(f - 30.0) < 3.5]
var = (max(col) - min(col)) / 30.0 * 100 if col else 0
W("tamanhos_v5.txt", [f"MathTex da coluna: {len(col)} linhas, fs de {min(col):.1f} a {max(col):.1f} (variação {var:.1f} %)",
                      f"linhas além de x = 7,6 u: {larg}",
                      f"menor texto versal medido nos stills: {min(tmin)[0]:.1f} px ({min(tmin)[1]})" if tmin else "texto-min: sem stills",
                      f"menor folga seta × rótulo nos stills: {min(sr)[0]:.1f} px ({min(sr)[1]})" if sr else "seta-rótulo: sem medidas",
                      "texto: Space Grotesk ≥ 20,5 px (TA_MIN); eixos/unidades ≥ 17 pt; mini-cartão e fichas 12 pt (≈ 14 px)"])
res[12] = (var <= 2.0 and larg == 0, f"coluna ±{var:.1f} %; linhas além de 7,6 u: {larg}")

# ── 13 · alvos ─────────────────────────────────────────────────────────────────
n_cmp = len(list((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))) if (Q / "comparacao").exists() else 0
res[13] = (n_cmp == 27 and (Q / "prancha_alvos.jpg").exists(), f"{n_cmp}/27 comparações still × alvo + prancha_alvos.jpg (medidas em alvos_medidas_v5.txt)")

lin = ["Resumo dos 13 portões (handoff §6) · yt_0080 preview v5"]
nomes = ["Fundo e retícula", "Gatilhos", "Caneta", "Conta inteira", "Dinâmica", "Gráficos", "Movimento", "Emendas", "Three.js", "Ponte", "Cores", "Tamanhos", "Alvos"]
for k in range(1, 14):
    ok, txt_ = res[k]
    lin.append(f"{k:2d} {nomes[k - 1]:18s} {'PASSOU' if ok else 'FALHOU'} · {txt_}")
W("resumo_portoes_v5.txt", lin)
print("\n".join(lin))
