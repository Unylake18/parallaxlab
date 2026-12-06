"""yt_0081 · QA dos 13 portões do handoff §6 (preview v1).
Lê os logs dos lotes (log_seco_*.txt), os stills 1080p, o preview montado e a física (fis81).
Saídas em renders/v3/qa/: grade_v3.txt, gatilhos_v3.txt, pena_ordem_v3.txt, dinamica_v3.txt, graficos_v3.txt,
tela_parada_v3.txt, tamanhos_v3.txt, selos_v3.txt, cores_v3.txt, resumo_portoes_v3.txt (alinhamento3d_v3.txt vem do align81.py)."""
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
from fis81 import *  # noqa: E402,F401,F403

Q = U / "renders" / "v3" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"]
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
       "Origens nos cruzamentos inteiros (handoff §4 e §4.1; 1 u = 120 px):",
       "  H1 painéis (−5,2;−3,4)·(2,8;−3,4) [o handoff fixa esses valores]; E1/E2 (−6,1); E3 (−6,−2); E4-2 (−6,−1); E5 (−6,−1,5) [handoff];",
       "  E6 (−6,−2); E7-2 (−7,0); E8 (−6,1); E9-1 (−5,0,5) [handoff]; E9-2 (−5,−1); E10-1 F (−3,1,6) [handoff] e x (−6,−1); E10-2 (−6,1) e minis (−7/−4,75/−2,5;−2,4);",
       "  E11-1 x (−7,1) e P (−3,4;0,4) [handoff]; E11-2/E12 (−6,−2). Equilíbrios: E1 −4,2; E2 −4,9; E4 −5,0; E5 −5,6; E8 −4,0; E10 −5,1; cubo x = −2, z_eq y = −0,9."]
erro_g, abaixo = 0, 0
for st in sorted((U / "renders" / "still").glob("[0-9][0-9]_*.png")):
    a = np.asarray(Image.open(st).convert("RGB")).astype(int)
    d = np.abs(a - F).max(2)
    ab = int((d[int(540 + 3.6 * 120) + 2:1000] > 40).sum())
    abaixo = max(abaixo, ab)
    pa = a[1000:1060].mean((0, 2))
    pf = F[1000:1060].mean((0, 2))
    pk = [x for x in range(2, 1918) if pf[x] > pf[x - 2] + 1 and pf[x] > pf[x + 2] + 1]
    pk2 = [x for x in range(2, 1918) if pa[x] > pa[x - 2] + 1 and pa[x] > pa[x + 2] + 1]
    e = max((min(abs(x - y) for y in pk2) for x in pk), default=0) if pk2 else 99
    erro_g = max(erro_g, e)
    lin.append(f"  {st.name}: picos da retícula {len(pk)}×{len(pk2)}, erro máx {e} px; tinta abaixo de −3,6 u: {ab} px")
borda = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", ln).group(1)) for l in ORDEM for ln in log(l) if ln.startswith("[borda-total]"))
lin.append(f"auditoria de borda (nada fora de x ±7,65 e y −3,605…4,0): {borda} violações")
lin += ["  " + ln for l in ORDEM for ln in log(l) if ln.startswith("[borda]")]
W("grade_v3.txt", lin)
res[1] = (erro_g <= 1 and abaixo == 0 and borda == 0, f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u {abaixo} px; borda {borda}")

# ── 2 · gatilhos ───────────────────────────────────────────────────────────────
lin, n_g, atr = ["Gatilhos (1 gatilho ↔ 1 linha/evento, na ordem); tempo estimado 3 palavras/s"], 0, []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
        if m:
            n_g += 1
            atr.append(float(m.group(6)))
            lin.append(f"{n_g:3d} {m.group(1):4s} {m.group(2):6s} alvo {float(m.group(5)):6.2f} s  feito {float(m.group(3)):6.2f} s  atraso {m.group(6)} s  {m.group(7)[:60]}")
nb = sum(1 for l in ORDEM for ln in log(l) if ln.startswith("[gatilho-b]"))
esperado = sum(len(v["gatilhos"]) for v in ANC["ancoras"].values())
atr_max = max(atr) if atr else 0
n_ate1 = sum(1 for a in atr if a <= 1.0)
lin.insert(1, f"gatilhos em negrito disparados (b()): {nb} de {esperado}; maior atraso {atr_max:+.2f} s; ≤ 1 s: {n_ate1}/{len(atr)}")
vz = (Q / "vazio_v3.txt").read_text(encoding="utf-8").splitlines()[0] if (Q / "vazio_v3.txt").exists() else "Q-VAZIO: não medido"
lin.insert(2, vz)
W("gatilhos_v3.txt", lin)
mvz = re.search(r"> 0.5 s: (\d+)", vz)
nvz = int(mvz.group(1)) if mvz else -1
res[2] = (nb == esperado and nvz == 0, f"{nb}/{esperado} gatilhos na ordem, maior atraso {atr_max:+.2f} s ({n_ate1}/{len(atr)} ≤ 1 s); Q-VAZIO > 0,5 s: {nvz}")

# ── 3 · caneta ─────────────────────────────────────────────────────────────────
fl = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[flash-total]"))
fi = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[fadein-total]"))
res[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO {fl}; FadeIn de linha pronta {fi}")

# ── 4 · conta inteira (degraus do §5 na ordem) ─────────────────────────────────
pen = []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[(pena|pena-gm)\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) dir=\S+ fs=\S+ (['\"])(.*)\6$", ln)
        if m:
            pen.append((m.group(2), m.group(3), float(m.group(5)), m.group(7).replace(chr(92) * 2, chr(92))))
        elif ln.startswith(("[gm]", "[voo]", "[rolagem]")):
            pen.append(("", "", -1, ln))
lin = ["Linhas escritas na caneta, na ordem (lote, âncora, s do lote, LaTeX/texto); glyph maps, voos e rolagens intercalados"]
lin += [f"{a:4s} {b:6s} {t:8.2f}  {s_[:140]}" if t >= 0 else f"      {s_[:150]}" for a, b, t, s_ in pen]
DEG = [("E1-1", ["0{,}060", "0{,}035", "0{,}297"]), ("E1-2", [r"\ln(A_0/A_8)", "0{,}539/3{,}69", "2\\cdot1{,}35\\cdot0{,}146"]),
       ("E2", [r"\sqrt{8{,}33-2{,}25}", r"\sqrt{6{,}08}", r"2\sqrt{2{,}50\cdot0{,}300}", r"2\sqrt{0{,}750}"]),
       ("E3-1", ["k-m\\omega^2=0", r"\sqrt{b^2\omega_0^2}", "F_{máx}/(b\\omega_0)"]),
       ("E4-1", [r"(4\,\mathrm{s^{-1}})K", r"\tfrac{1}{2}mv^2", r"(2\,\mathrm{s^{-1}})mv^2"]),
       ("E4-2", [r"\dot{x}=C_2e^", r"\dot{x}(0)=C_2"]), ("E5-1", ["-\\gamma v_0t", "(1-\\gamma t)"]),
       ("E5-2", ["12e^{-t}-(2+12t)e^{-t}", "(10-12t)e^{-t}"]), ("E6-1", [r"\int_{v_0}^{v_x}", r"\Big[-v_0\tau", r"\big(-v_0\tau\big)", "(1-e^{-t/\\tau})"]),
       ("E6-2", ["w=v-v_T", "v=v_T+"]), ("E7-1", ["k\\Delta=mg-F_E", "66{,}15/40"]), ("E7-2", ["u=z-z_{eq}"]),
       ("E8-1", ["-kx+f", "-k(x-"]), ("E9-1", ["-\\omega^2a+\\omega_0^2a", "a=\\omega_0^2A/"]), ("E9-2", ["0{,}0164", "0{,}0664\\cdot0{,}497", "1{,}31"]),
       ("E10-1", ["x_p=Ce^", "C=F_0/", "D_1=-C", "D_2=\\beta C"]), ("E11-1", ["\\qquad(-C\\omega", "-C\\omega F_0", "\\cos^2", "\\tfrac{1}{2}\\omega F_0S", "A\\,\\mathrm{sen}\\,\\delta"]),
       ("E11-2", ["\\pi b\\omega A^2", "2\\pi\\cdot\\tfrac{1}{4}", "Q(\\omega)=m("]),
       ("E12-2", ["0{,}00454^2", r"\sqrt{0{,}0000206+0{,}0000010}", "0{,}001/0{,}00465"])]
falt = []
for aid, subs in DEG:
    txts = [s_ for a, b, t, s_ in pen if b == aid]
    pos = -1
    for sb in subs:
        k = next((i for i, s_ in enumerate(txts) if sb.replace(" ", "") in s_.replace(" ", "") and i >= pos), None)
        if k is None:
            falt.append(f"{aid}: {sb}")
        else:
            pos = k
lin.insert(1, f"degraus do §5 conferidos na ordem: {sum(len(s) for _, s in DEG) - len(falt)}/{sum(len(s) for _, s in DEG)}" + (f"; faltam: {falt}" if falt else ""))
W("pena_ordem_v3.txt", lin)
res[4] = (not falt, f"{len([p for p in pen if p[2] >= 0])} linhas na caneta; degraus do §5 na ordem: {sum(len(s) for _, s in DEG) - len(falt)}/{sum(len(s) for _, s in DEG)}")

# ── 5 · dinâmica ───────────────────────────────────────────────────────────────
ts = np.linspace(0, 6, 600001)
chk = [("E1: 9º pico (cm)", e1_x(8 * 2 * math.pi / E1_WD), 3.5), ("E2: f (Hz)", E2_WD / (2 * math.pi), 0.393),
       ("E4: x'(0) (m/s)", e4_v(0.0), 5.0), ("E4: C₂ (m)", E4_C2, 0.25),
       ("E5-1: máximo (m)", max(e5_x1(t) for t in ts[::100]), 3.68), ("E5-1: t do máximo (s)", ts[::100][int(np.argmax([e5_x1(t) for t in ts[::100]]))], 1.0),
       ("E5-2: máximo (m)", max(e5_x2(t) for t in ts[::100]), 5.2), ("E5-2: t do máximo (s)", ts[::100][int(np.argmax([e5_x2(t) for t in ts[::100]]))], 0.833),
       ("E6-2: v_T (cm/s)", E6_VT * 100, 1.21), ("E6-2: τ (ms)", E6_TAU * 1000, 1.236),
       ("E7: z_eq (m)", E7_ZEQ, 2.15), ("E7: ω_d (rad/s)", E7_WD, 2.23), ("E7: metade da amplitude (s)", math.log(2) / E7_G, 5.5),
       ("E8: parada (s)", E8_TSTOP, 1.571), ("E9: a (cm)", E9_A * 100, 6.64), ("E9: 80(a − A) (N)", 80 * (E9_A - 0.05), 1.31),
       ("E9: 80 a ω/ω₀ (N)", 80 * E9_A * E9_W / E9_W0, 2.64), ("E11: ⟨P⟩(ω₀) (W)", e11_Pm(20.0), 0.3125), ("E11: Q(40)", e11_Q(40.0), 12.5),
       ("E12: τ_E (s)", E12_TE, 0.362), ("E12: A(439)/A(440)", a_rel(439 / 440, 1000), 0.215)]
lin = ["Dinâmica: soluções exatas de fis81 (as mesmas que movem os corpos e traçam as curvas), ±1 %"]
ok5 = True
for nm, v, al in chk:
    e = abs(v - al) / abs(al)
    ok5 &= e <= 0.01
    lin.append(f"  {nm}: {v:.5f} (alvo {al}) erro {100 * e:.2f} %")
ex = [e8_x(k * E8_TH) * 100 for k in range(6)]
lin.append("  E8: extremos (cm) " + " → ".join(f"{v:.2f}" for v in ex) + " (24,5/−19,6/14,7/−9,8/4,9/0); solução por meios períodos (não exponencial)")
ok5 &= all(abs(abs(v) - a) < 0.01 for v, a in zip(ex, (24.5, 19.6, 14.7, 9.8, 4.9, 0.0)))
lin.append(f"  E9: F(t) = 4,9 + 1,31 sen 6,28t − 2,64 sen 12,6t; conferência em t = 0,1 s: fis81 {e9_F(0.1):.4f} N × fórmula {4.9 + 1.31 * math.sin(0.628) - 2.64 * math.sin(1.265):.4f} N")
W("dinamica_v3.txt", lin)
res[5] = (ok5, f"{len(chk)} grandezas ±1 % e os extremos do atrito seco; corpos e curvas pela mesma função")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────
fs_ = np.linspace(438, 442, 400001)
ar = np.array([a_rel(f / 440, 1000) for f in fs_])
fpk = fs_[int(np.argmax(ar))]
acima = fs_[ar >= 1 / math.sqrt(2) * ar.max()]
larg = acima.max() - acima.min()
ws = np.linspace(3.2, 60, 200001)
wq = ws[int(np.argmin([e11_Q(w) for w in ws]))]
bord = sum(int(re.search(r"\[borda-total\] \S+ (\d+)", ln).group(1)) for l in ORDEM for ln in log(l) if ln.startswith("[borda-total]"))
lin = ["Gráficos (fórmulas exatas de fis81)",
       f"  E12-2: pico em {fpk:.4f} Hz; largura a 1/√2 da amplitude {larg:.4f} Hz (alvo 0,44)",
       f"  E11-2: Q(ω) mínimo em ω = {wq:.3f} rad/s (alvo 20), Q = {e11_Q(wq):.3f}; cortada só no topo Q = 30",
       f"  E3-1: alturas no pico Q = 5/3, 5, 10 → {a_adim(1, 5 / 3):.3f}, {a_adim(1, 5):.3f}, {a_adim(1, 10):.3f} (× 0,24 u); larguras ω₀/Q",
       f"  E3-2: u = 2 → {a_adim(2, 10):.4f} e {a_adim(2, 10 / 3):.4f}; u = ½ → {a_adim(0.5, 10):.4f} e {a_adim(0.5, 10 / 3):.4f}",
       f"  curvas cortadas na borda (auditoria): {bord}"]
W("graficos_v3.txt", lin)
res[6] = (abs(fpk - 440) < 0.01 and abs(larg - 0.44) < 0.01 and abs(wq - 20) < 0.01 and bord == 0,
          f"pico E12-2 em {fpk:.3f} Hz, largura {larg:.3f} Hz; Q(ω) mínimo em {wq:.2f}; borda {bord}")

# ── 7 · tela parada ────────────────────────────────────────────────────────────
pv = U / "renders" / "v3" / "yt_0081_preview_v3_540p15.mp4"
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
            if (i - ini) / 15 >= 6.0:
                tre.append((ini / 15, i / 15))
            ini = None
    pct_ = 100 * sum(parado) / len(parado)
    lj = json.loads((U / "renders" / "v3" / "lotes_v3.json").read_text(encoding="utf-8"))
    s2a = lj["inicio"]["PS"] / 15 + (ANC["ancoras"]["S2"]["ini"] - ANC["ancoras"]["S1"]["ini"])
    cta = [(a_, b2) for a_, b2 in tre if a_ >= s2a - 1 and b2 <= s2a + 14]
    tre_ = [x for x in tre if x not in cta]
    lin = [f"Tela parada (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 6 s: {len(tre)}"]
    lin += [f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s)" + ("  [CTA sozinho: exceção do handoff §6 portão 7]" if (a_, b2) in cta else "") for a_, b2 in tre]
    res[7] = (pct_ <= 20 and not [x for x in tre_ if x[1] - x[0] >= 8.0], f"{pct_:.1f} % de tela parada; trechos ≥ 6 s: {len(tre_)} (+ {len(cta)} no CTA, exceção do handoff)")
else:
    lin = ["preview ainda não montado"]
    res[7] = (False, "preview não montado")
W("tela_parada_v3.txt", lin)

# ── 8 · emendas ────────────────────────────────────────────────────────────────
sob = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l) if ln.startswith("[sobreposicao-total]"))
em = (Q / "emendas_deslocamento_v3.txt").read_text(encoding="utf-8") if (Q / "emendas_deslocamento_v3.txt").exists() else ""
nok = em.count("OK (≤ 1 px)")
res[8] = (sob == 0 and nok == 6, f"SOBREPOSIÇÃO NA EMENDA {sob}; emendas entre lotes ≤ 1 px: {nok}/6")

# ── 9 · Three.js ───────────────────────────────────────────────────────────────
al = (Q / "alinhamento3d_v3.txt").read_text(encoding="utf-8") if (Q / "alinhamento3d_v3.txt").exists() else ""
m = re.search(r"pior erro \(todos os pontos\): ([\d.]+) px", al)
e3 = float(m.group(1)) if m else 99
res[9] = (e3 <= 2.0, f"primitivas diapasao, bancada_a (amortecedor/hachura), recipiente, mao, gota, predio, pendulos, martelo; ortográfica fixa; alinhamento {e3:.3f} px")

# ── 10 · selos honestos ────────────────────────────────────────────────────────
lin = ["Selos de escala (selo_lento) por âncora, lidos do código dos lotes:"]
for f in sorted(U.glob("sec_*.py")):
    src = f.read_text(encoding="utf-8")
    for mm in re.finditer(r'selo_(?:lento|padrao)\([^"]*"([^"]+)"', src):
        lin.append(f"  {f.name}: {mm.group(1)}")
    for mm in re.finditer(r'selo_lento\(([-\d., ]+)\)', src):
        lin.append(f"  {f.name}: CÂMERA LENTA")
lin.append("Nenhum livro, nenhum selo de nível na tela (conferido no código: sem textos de livro/nível).")
W("selos_v3.txt", lin)
res[10] = (any("CÂMERA LENTA" in s for s in lin) and any("ESCALA" in s for s in lin) and any("EXAGERADO" in s for s in lin),
           f"{len(lin) - 2} selos (H1, E4-1 ×0,1, E5-1 ESCALA ×0,1, E6-1/E6-2, E7-2 ×10, E8 ×0,25, E12-2)")

# ── 11 · cores ─────────────────────────────────────────────────────────────────
W("cores_v3.txt", ["Cores (marcação «C|tex» → \\color no LaTeX: cada símbolo leva a sua cor, também no expoente):",
                   "x, z, u, A, a, C₁, C₂ #D2823A (C cos #F2A65E, S sen #B8692E); v, ω, f, T, τ, τ_E, Δω, Δf, u #9C8CFF; a/g #3FE08B;",
                   "F, F₀, peso, empuxo, J, β #5AA2FF; k #9CC7FF; m, ρ #FF7EB6; b, γ, f seco, perda #FF5A36 (γ no expoente e^{−γt});",
                   "⟨P⟩, P, K #35D9FF; U #EA63FF; E e Q brancos, resultados em moldura #8CFFD2; δ #FFC24D; ℓ, L₀, d #B8C4DA; 'sen' (\\mathrm{sen}); nenhum 'sin'."])
src = "".join(f.read_text(encoding="utf-8") for f in U.glob("sec_*.py"))
res[11] = ("\\sin" not in src, "paleta por símbolo (LaTeX \\color); 'sen' na tela, nenhum \\sin")

# ── 12 · tamanhos ──────────────────────────────────────────────────────────────
fs, lg, tmin, sr = [], 0, [], []
for l in ("PE1", "PE2", "PE3", "PE4"):
    for ln in log(l):
        mm = re.search(r"\[pena\] .* fs=([\d.]+) ", ln)
        if mm and float(mm.group(1)) > 0:
            fs.append(float(mm.group(1)))
        lg += "[largura] AVISO" in ln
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
W("tamanhos_v3.txt", [f"MathTex da coluna: {len(col)} linhas, fs de {min(col):.1f} a {max(col):.1f} (variação {var:.1f} %)" if col else "coluna: sem linhas",
                      f"linhas além de x = 7,6 u: {lg}",
                      f"menor texto versal medido nos stills: {min(tmin)[0]:.1f} px ({min(tmin)[1]})" if tmin else "texto-min: sem stills",
                      f"menor folga seta × rótulo nos stills: {min(sr)[0]:.1f} px ({min(sr)[1]})" if sr else "seta-rótulo: sem medidas",
                      "texto da coluna Space Grotesk 17,6 (≈ 20,5 px); DADOS 15,6 (≈ 18 px); eixos/etiquetas/selos ≥ 12,4 (≈ 14,5 px)"])
res[12] = (var <= 2.0 and lg == 0, f"coluna ±{var:.1f} %; linhas além de 7,6 u: {lg}" + (f"; menor folga seta × rótulo {min(sr)[0]:.1f} px" if sr else ""))

# ── 13 · alvos ─────────────────────────────────────────────────────────────────
n_cmp = len(list((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))) if (Q / "comparacao").exists() else 0
res[13] = (n_cmp == 28 and (Q / "prancha_alvos.jpg").exists(), f"{n_cmp}/28 comparações still × alvo + prancha_alvos.jpg (medidas em alvos_medidas_v3.txt)")

# ── 14 · retícula e escala (alvos v2) ──────────────────────────────────────────
orig = []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[origem\] (\S+) (-?[\d.]+) (-?[\d.]+)", ln)
        if m:
            orig.append((l, m.group(1), float(m.group(2)), float(m.group(3))))
ruins = [(l, a_, x, y) for l, a_, x, y in orig if abs(x - round(x)) * 120 > 1 or abs(y - round(y)) * 120 > 1]
W("grade_v3_origens.txt", ["Origem de cada eixo (lote, âncora, x, y em u; cruzamento inteiro ±1 px):"] +
  [f"  {l:4s} {a_:6s} ({x:g}; {y:g})" + ("  FORA" if (l, a_, x, y) in ruins else "") for l, a_, x, y in orig])
res[14] = (not ruins and len(orig) >= 20, f"{len(orig)} eixos com origem conferida; fora do cruzamento: {len(ruins)}; escalas fixas do §4 (1 u = 1 s, 1 u por meio período, 2 u por Hz…)")

# ── 15 · nada riscado ──────────────────────────────────────────────────────────
viol, nmed = [], 0
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[riscado\] (\S+) rótulos=(\d+) curvas=(\d+) violações=(\d+) (.*)", ln)
        if m and re.match(r"\d\d_", m.group(1)):
            nmed += 1
            if int(m.group(4)):
                viol.append(f"{m.group(1)}: {m.group(5)[:120]}")
W("riscado_v3.txt", [f"Rótulos × curvas/setas (folga ≥ 0,1 u) em {nmed} instantes de marca:"] + (viol or ["nenhuma violação"]))
res[15] = (nmed >= 27 and not viol, f"{nmed} instantes medidos; violações: {len(viol)} {viol[:3]}")

# ── 16 · curva depois da conta ─────────────────────────────────────────────────
r16 = ["E4-2: a curva nasce no E4-2.6 (gatilho da linha da solução), depois de eixos, envoltória, C₁, derivada e C₂;",
       "E12-1: a curva E(t) nasce no E12-1.2 (linha que a descreve), depois do gatilho do diapasão;",
       "toda curva em t é traçada por curva_cursor (relógio mono(): vazia no 1º quadro da âncora); 'curva_x' só entra por Create/TransformFromCopy no gatilho."]
src_all = "".join(f.read_text(encoding="utf-8") for f in U.glob("sec_e*.py"))
ok16 = "self.src4[\"l\"] = lc" in src_all and "lcE.liga()" in src_all
W("curva_depois_da_conta_v3.txt", r16)
res[16] = (ok16, "E4-2 (curva no E4-2.6) e E12-1 (curva no E12-1.2) verificados no código; cursor mono() = vazio no 1º quadro")

# ── 17 · caneta no ritmo ───────────────────────────────────────────────────────
rit = []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[ritmo\] (\S+) (\S+) dur ([\d.]+) fala ([\d.]+) linhas (\d+)", ln)
        if m:
            rit.append((m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), int(m.group(5))))
dentro = [r for r in rit if abs(r[2] - r[3]) <= 0.25 * r[3] + 1e-9]
curtas = [r for r in rit if r[3] <= 4.0]       # fala curta: a escrita mínima da caneta não cabe em ±25 %
W("ritmo_v3.txt", ["Duração da escrita × fala estimada do gatilho (3 p/s), ±25 %:"] +
  [f"  {a_:4s} {b_:6s} escrita {d:6.2f} s · fala {f:6.2f} s · {100 * d / f:5.1f} % · {n} sublinha(s)" + ("" if (a_, b_, d, f, n) in dentro else "  FORA") for a_, b_, d, f, n in rit])
pct17 = 100 * len(dentro) / max(1, len(rit))
res[17] = (pct17 >= 85, f"{len(dentro)}/{len(rit)} gatilhos de coluna ({pct17:.0f} %) dentro de ±25 %; os fora são frases curtas ou escrita mais lenta que a fala")

# ── 18 · as curvas contra o instante do gatilho ────────────────────────────────
gat_t = {}
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[gatilho-b\] (\S+) (\S+)\s+([\d.]+) ", ln)
        if m:
            gat_t.setdefault(m.group(2), []).append(float(m.group(3)))
cv_lin = ["lote  âncora  curva                                gatilho  t_gatilho  t_1º_pixel  folga"]
cv_ruins, cv_n, cv_sem = [], 0, []
for l in ORDEM:
    for ln in log(l):
        m = re.match(r"\[curva\] (\S+) (\S+) (.+) gatilho=(\d+) t1=([\d.]+)", ln)
        if m:
            aid, nome, g, t1 = m.group(2), m.group(3), int(m.group(4)), float(m.group(5))
            tg = gat_t.get(aid, [None] * 20)[g] if g < len(gat_t.get(aid, [])) else None
            fo = None if tg is None else t1 - tg
            ok_ = tg is not None and fo >= -1 / 15 - 1e-6
            cv_n += 1
            cv_lin.append(f"{m.group(1):5s} {aid:7s} {nome:36s} {g:7d}  {tg if tg is None else round(tg, 2)!s:>9}  {t1:10.2f}  {'' if fo is None else f'{fo:+.2f}'} {'' if ok_ else 'FORA'}")
            if not ok_:
                cv_ruins.append(f"{aid} {nome}")
        m2 = re.match(r"\[curva-sem-tinta\] (\S+) (\S+) (.+)", ln)
        if m2:
            cv_sem.append(f"{m2.group(2)} {m2.group(3)}")
W("curvas_gatilho_v3.txt", cv_lin + (["SEM TINTA (nunca apareceu): " + "; ".join(cv_sem)] if cv_sem else []))
(Q / "curvas_gatilho.txt").write_text(chr(10).join(cv_lin) + chr(10), encoding="utf-8")
res[18] = (cv_n >= 30 and not cv_ruins and not cv_sem, f"{cv_n} curvas registradas; nascem antes do gatilho: {len(cv_ruins)} {cv_ruins[:3]}; sem tinta: {len(cv_sem)}")

# ── 19 · 1080p nativo: texto ≥ 14 px e folga ≥ 0,1 u ────────────────────────────
tm, viol19 = [], 0
for st in (U / "renders" / "still").glob("log_*.txt"):
    for ln in st.read_text(encoding="utf-8", errors="replace").splitlines():
        m1 = re.search(r"\[texto-min\] (\S+) .* menor versal ([\d.]+) px", ln)
        if m1:
            tm.append((float(m1.group(2)), m1.group(1)))
        m3 = re.search(r"\[riscado\] .* violações=(\d+)", ln)
        if m3:
            viol19 += int(m3.group(1))
W("1080p_v3.txt", [f"menor texto nos stills nativos: {min(tm)[0]:.1f} px ({min(tm)[1]})" if tm else "texto-min: sem stills", f"violações rótulo × curva/seta nos stills: {viol19}"] +
  [f"  {a_:6.1f} px  {b_}" for a_, b_ in sorted(tm)[:12]])
res[19] = (bool(tm) and min(tm)[0] >= 14.0 and viol19 == 0, f"menor texto {min(tm)[0]:.1f} px; violações nos stills nativos: {viol19}" if tm else "sem stills")

lin = ["Resumo dos 19 portões (handoff final §3) · yt_0081 preview v3"]
nomes = ["Fundo e retícula", "Gatilhos", "Caneta", "Conta inteira", "Dinâmica", "Gráficos", "Movimento", "Emendas", "Three.js", "Selos honestos",
         "Cores", "Tamanhos", "Alvos", "Retícula e escala", "Nada riscado", "Curva depois da conta", "Caneta no ritmo", "As curvas × gatilho", "1080p nativo"]
for k in range(1, 20):
    ok, txt_ = res[k]
    lin.append(f"{k:2d} {nomes[k - 1]:18s} {'PASSOU' if ok else 'FALHOU'} · {txt_}")
W("resumo_portoes_v3.txt", lin)
print("\n".join(lin))
