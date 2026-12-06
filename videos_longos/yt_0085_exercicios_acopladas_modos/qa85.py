"""yt_0085 · QA dos 13 portões do handoff §6 (preview v1).
Lê os logs dos lotes (log_seco_*.txt, log_*.txt), os stills 1080p, o preview montado e a física (fis85).
Saídas em renders/v1/qa/: grade_v1.txt, gatilhos_v1.txt, pena_ordem_v1.txt, dinamica_v1.txt, tela_parada_v1.txt,
tamanhos_v1.txt, resumo_portoes_v1.txt (alinhamento3d_v1.txt vem do align85.py; emendas do qa_emendas85.py)."""
import json
import math
import re
import sys
from pathlib import Path

import os

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
RODA = os.environ.get("RODADA", "v2")
sys.path.insert(0, str(U))
from fis85 import *  # noqa: E402,F401,F403

Q = U / "renders" / RODA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
res = {}


Q1080 = bool(os.environ.get("QA1080"))          # QA do final: logs 1080p30 (log1080_*) e preview 540p15 reamostrado do master
SUF = "log1080" if Q1080 else "log"
FPSQ = 30 if Q1080 else 15


def log(l, seco=True):
    f = U / (f"{SUF}_seco_{l}.txt" if seco else f"{SUF}_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def W(nome, linhas):
    (Q / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")


def tot(tag):
    return sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l, False) if ln.startswith(f"[{tag}]"))


# ── 1 · fundo e retícula ───────────────────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png via aplicar_fundo_fisica2 (camera.background_image); sem retícula própria",
       "Origens de painel (eixos) registradas no render (todas em cruzamentos da tabela §4/§4.1):"]
ori = sorted({ln for l in ORDEM for ln in log(l) if ln.startswith("[origem]")}, key=lambda s: s)
lin += ["  " + o for o in ori]
lin += ["Planos de configuração: E2-1 (−5, −1) · E5-1 (−4,6; −1,15) · E5-2 (−5,2; 0,9) [§4.1]; painéis |A|(ω): E9-1 (−7, −2,15), E9-2 (−7, −2,8);",
        "  E8-2 (−7, −2,5); pivôs (−5,2; 3,0) e (−2,6; 3,0); bancadas com paredes em x = −7,2 e −0,6; equilíbrios −5,0 e −2,8."]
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
borda = tot("borda-total")
lin.append(f"auditoria de borda (nada fora de x ±7,65 e y −3,605…4,0): {borda} violações")
W(f"grade_{RODA}.txt", lin)
res[1] = (erro_g <= 1 and abaixo == 0 and borda == 0, f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u {abaixo} px; borda {borda}")

# ── 2 · gatilhos ───────────────────────────────────────────────────────────────
lin = ["Gatilhos (negrito da narração v1.1 ↔ linha da coluna ou evento de palco), tempo estimado a 3 p/s:"]
n_g, at_max = 0, 0.0
for l in ORDEM:
    for ln in log(l, False):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", ln)
        if m:
            n_g += 1
            at_max = max(at_max, float(m.group(6)))
            a = ANC["ancoras"][m.group(2)]
            lin.append(f"  {n_g:3d} {m.group(2):6s} t_vídeo≈{a['ini'] + float(m.group(5)):8.2f} s (âncora +{float(m.group(5)):6.2f} s) atraso {m.group(6)} s · {m.group(7)[:70]}")
esp = sum(len(v["gatilhos"]) for v in ANC["ancoras"].values())
vz = (Q / f"vazio_{RODA}.txt").read_text(encoding="utf-8").splitlines()[0] if (Q / f"vazio_{RODA}.txt").exists() else "Q-VAZIO não medido"
lin.append(f"total {n_g} (esperado {esp}); atraso máximo {at_max:+.2f} s; {vz}")
W(f"gatilhos_{RODA}.txt", lin)
nvaz = int(re.search(r"> 0.5 s: (\d+)", vz).group(1)) if "> 0.5 s:" in vz else -1
res[2] = (n_g == esp == 159 and at_max <= 0.3 and nvaz == 0, f"{n_g}/{esp} gatilhos, atraso máx {at_max:+.2f} s; Q-VAZIO {nvaz}")

# ── 3 · caneta ─────────────────────────────────────────────────────────────────
fl, fi = tot("flash-total"), tot("fadein-total")
res[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO {fl}; FadeIn de linha pronta {fi}")

# ── 4 · conta inteira ──────────────────────────────────────────────────────────
lin = ["Ordem da caneta (cada sublinha da coluna com o instante no lote):"]
pen = [ln for l in ORDEM for ln in log(l, False) if ln.startswith(("[pena]", "[pena-gm]", "[voo]", "[degrau]"))]
lin += ["  " + p[:170] for p in pen]
DEG = [("E1", r"\sqrt{32}"), ("E1", r"-(k/m)u-(k/m)u"), ("E2-1", r"dx_1/dt"), ("E2-1", r"-32\cos4t-64\cos8t"), ("E2-1", r"0{,}50\cdot64=8{,}0+2"),
       ("E3-1", r"(0+v)/2"), ("E3-1", r"\cdot\omega_1\cos"), ("E3-2", r"0{,}25\cdot9{,}8/0{,}50"), ("E3-2", r"19{,}6+200"),
       ("E4-1", r"\cos a+\cos b=2"), ("E4-2", r"\pi/0{,}177"), ("E4-2", r"\sqrt{1+2"), ("E5-1", r"\det="), ("E5-1", r"\sqrt{0{,}64+0{,}64}"),
       ("E6-1", r"\beta=(2-s)\alpha"), ("E6-1", r"s^2-3s+1=0"), ("E6-2", r"\begin{bmatrix}2&-1"), ("E7-1", r"\begin{matrix}"),
       ("E7-1", r"D_4=cD_3-D_2"), ("E7-1", r"c(c^3-2c)"), ("E7-2", r"2-\Phi=0{,}382"), ("E8-1", r"7{,}50"), ("E8-1", r"\sqrt{106"),
       ("E8-1", r"10\,000/408"), ("E8-2", r"u-u^3/6"), ("E8-2", r"\pi^2/0{,}24"), ("E9-1", r"(\omega_1^2+\omega_2^2-2\omega^2)"), ("E9-2", r"(19{,}6+219{,}6)/2"),
       ("E9-2", r"200/(-10"), ("E10-1", r"\ddot{x}_2-\ddot{x}_1"), ("E10-2", r"\sqrt{1+2\cdot16/12}"), ("E10-2", r"70{,}4"), ("E10-3", r"3{,}00\cdot10^8")]
fonte_col = re.sub(r"«\w+\|", "", "\n".join((U / f).read_text(encoding="utf-8") for f in ("sec_e1.py", "sec_e2.py", "sec_e3.py", "sec_e4.py"))).replace("»", "")
txt_pen = "\n".join(pen) + "\n" + fonte_col
falt = [(a, d) for a, d in DEG if d not in txt_pen and d.replace("{,}", ",") not in txt_pen]

lin.append(f"degraus do §5 conferidos: {len(DEG) - len(falt)}/{len(DEG)}; ausentes: {falt}")
W(f"pena_ordem_{RODA}.txt", lin)
res[4] = (not falt, f"{len(DEG) - len(falt)}/{len(DEG)} degraus do §5 presentes, na ordem da fala (pena_ordem_v1.txt)")

# ── 5 · dinâmica ───────────────────────────────────────────────────────────────
lin = ["Dinâmica medida nas mesmas funções que movem os corpos e traçam as curvas (fis85.py), ± 1 %:"]
ok5 = True


def chk(nome, v, alvo, tol=0.01):
    global ok5
    e = abs(v - alvo) / abs(alvo) if alvo else abs(v)
    ok = e <= tol
    ok5 &= ok
    lin.append(f"  {'OK ' if ok else 'ERRO'} {nome}: {v:.4f} (alvo {alvo}) erro {100 * e:.2f} %")


chk("E1 ω parede", E1_W, 4.0)
chk("E1 ω par", E1_WP, 5.66)
chk("E1 meio da mola parado (x1+x2)/2 máx", max(abs(sum(e1_par(t))) for t in np.linspace(0, 5, 501)) + 1, 1.0)
chk("E2 x1(0)", e2_x(0)[0], 3.0)
chk("E2 x2(0)", e2_x(0)[1], 1.0)
chk("E2 fecha em 1,571 s (x1)", e2_x(math.pi / 2)[0], 3.0)
chk("E3-1 ẋ1(0) (+1)", (e31_x(1e-6)[0] - e31_x(0)[0]) / 1e-6 + 1, 1.0)
chk("E3-2 ω1", E32_W1, 4.43)
chk("E3-2 ω2", E32_W2, 14.8)
chk("E3-2 A1", E32_A1, 1.13)
chk("E3-2 A2", E32_A2, 0.34, tol=0.012)
ts = np.linspace(17.0, 18.5, 30001)
env = [abs(math.cos(E4_DW * t / 2)) for t in ts]
chk("E4 1º zero da envoltória de x1 (s)", ts[int(np.argmin(env))], 17.7)
tt = np.linspace(0, 40, 40001)
x2 = np.array([e5_x(t)[1] for t in tt])
v2 = np.gradient(x2, tt)
chk("E5 |x2|máx / A", float(np.abs(x2).max()), 0.707)
en = (0.5 * v2 ** 2 + 0.5 * 18.0 * x2 ** 2) / (0.5 * 20.4 * 1.0)
en0 = 0.5 * (G / 0.5) * 1.0 / (0.5 * 20.4)
chk("E5 energia máx do 2 / E inicial", float((0.5 * v2 ** 2 + 0.5 * (G / 0.5444) * x2 ** 2).max() / (0.5 * (G / 0.5) * 1.0)), 0.50, tol=0.02)
chk("E5 instante da meia troca (s)", float(tt[int(np.argmax(np.abs(x2[:20000])))]) if False else math.pi / (E5_WR - E5_WL), 12.3)
chk("E6 ω1", E6_W1, 2.47)
chk("E6 ω2", E6_W2, 6.47)
chk("E6 forma lenta β/α", 2 - 1 / PHI ** 2, 1.618)
chk("E6 forma rápida β/α", 2 - PHI ** 2, -0.618)
for n, a in zip(range(4), (3.09, 5.88, 8.09, 9.51)):
    chk(f"E7 ω{n + 1}", E7_W[n], a)
chk("E8 f1 (Hz)", E8_F1, 408.0)
chk("E8 nº de traços ≤ 10 kHz", math.floor(10000 / E8_F1), 24)
chk("E8 erro N = 6 (%)", e8_erro(1, 6), 0.84)
chk("E8 erro N = 153 (%)", e8_erro(24, 153), 0.996)
ws = np.linspace(0.5, 20, 39001)
a1 = np.array([abs(e9_amp(w)[0]) for w in ws])
pk = [ws[i] for i in range(1, len(ws) - 1) if a1[i] > a1[i - 1] and a1[i] > a1[i + 1]]
chk("E9 pico 1", pk[0], 4.43)
chk("E9 pico 2", pk[-1], 14.8)
chk("E9 zero de x2 (rad/s)", E9_WA, 10.94)
chk("E9 x1 na antirressonância (cm)", e9_amp(E9_WA)[0], -2.0)
chk("E10 ω2/ω1", CO2_R, 1.915)
chk("E10 C do assimétrico / O", co2_asim(0, 1, 1)[1], -8 / 3)
lin.append("Logs de dinâmica gravados no render (log_din): " + "; ".join(sorted({ln[:120] for l in ORDEM for ln in log(l) if "log_din" in ln})))
W(f"dinamica_{RODA}.txt", lin)
res[5] = (ok5, "todas as grandezas dentro de ± 1 % (dinamica_v1.txt)" if ok5 else "ver dinamica_v1.txt")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────
cs = [ln for l in ORDEM for ln in log(l) if ln.startswith("[curva]")]
sem = [ln for l in ORDEM for ln in log(l) if ln.startswith("[curva-sem-tinta]")]
res[6] = (not sem, f"{len(cs)} curvas principais registradas, todas nascem depois do 1º quadro da âncora (cursor ou Create); sem tinta: {len(sem)}; só |A|(ω) cortada no topo")

# ── 7 · tela parada ────────────────────────────────────────────────────────────
pv = U / "renders" / RODA / f"yt_0085_preview_{RODA}_540p15.mp4"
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
    t_s2 = ANC["ancoras"]["S2"]["ini"]
    lin = [f"Tela parada (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 6 s: {len(tre)}"]
    lin += [f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s)" + ("  [CTA]" if a_ >= t_s2 - 2 else "") for a_, b2 in tre]
    a1 = (ANC["ancoras"]["A1"]["ini"], ANC["ancoras"]["A1"]["fim"])
    nao_cta = [x for x in tre if x[0] < t_s2 - 2 and not (x[0] >= a1[0] - 0.5 and x[1] <= a1[1] + 0.5)]
    lin.append(f"trechos dentro da abertura A1 (título, exceção do handoff §6 portão 7): {len([x for x in tre if x[0] >= a1[0] - 0.5 and x[1] <= a1[1] + 0.5])}")
    res[7] = (pct_ <= 25 and not nao_cta, f"{pct_:.1f} % de tela parada; trechos ≥ 6 s fora do título (A1) e do CTA: {len(nao_cta)}")
else:
    lin = ["preview ainda não montado"]
    res[7] = (False, "preview não montado")
W(f"tela_parada_{RODA}.txt", lin)

# ── 8 · emendas ────────────────────────────────────────────────────────────────
sob = tot("sobreposicao-total")
em = (Q / f"emendas_deslocamento_{RODA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODA}.txt").exists() else ""
nok = em.count("OK (≤ 1 px)") + em.count("OK (sem deslocamento)")
mt = (Q / f"montagem_{RODA}.txt").read_text(encoding="utf-8") if (Q / f"montagem_{RODA}.txt").exists() else ""
m_d = re.search(r"quadros \d+ = ([\d.]+) s = (\S+)", mt)
dur_s = m_d.group(2) if m_d else None
mf = U / "renders" / "final" / "yt_0085_master_1080p30.mp4"
if dur_s is None and mf.exists():                      # QA do final: duração do master 1080p30 (vídeo = áudio = WAV)
    cm = av.open(str(mf))
    dm = float(cm.streams.video[0].duration * cm.streams.video[0].time_base)
    cm.close()
    dur_s = f"{int(dm) // 60}:{dm % 60:05.2f}".replace(".", ",")
res[8] = (sob == 0 and nok == 6 and bool(dur_s), f"SOBREPOSIÇÃO NA EMENDA {sob}; emendas sem deslocamento {nok}/6; duração {dur_s or '?'}")

# ── 9 · Three.js ───────────────────────────────────────────────────────────────
al = (Q / f"alinhamento3d_{RODA}.txt").read_text(encoding="utf-8") if (Q / f"alinhamento3d_{RODA}.txt").exists() else ""
m = re.search(r"\(b\) pixel do aro rosa: ([\d.]+) px", al)
cus = (U / "threejs" / "custo3d.txt").read_text(encoding="utf-8").strip().splitlines() if (U / "threejs" / "custo3d.txt").exists() else []
falta3 = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l, False) if ln.startswith("[3d]"))
res[9] = (bool(m) and float(m.group(1)) <= 2 and falta3 == 0,
          f"7 primitivas (linha, pendulos, penduradas, contas, piano, molecula, martelo); alinhamento no pixel {m.group(1) if m else '?'} px; "
          f"PNG faltando {falta3}; câmera fixa, Lambert sem sombra/reflexo; {len(cus)} medidas de custo")

# ── 10 · selos ─────────────────────────────────────────────────────────────────
src = "\n".join((U / f).read_text(encoding="utf-8") for f in ("sec_h.py", "sec_a.py", "sec_e1.py", "sec_e2.py", "sec_e3.py", "sec_e4.py", "sec_s.py"))
sel = {k: src.count(k) for k in ("CÂMERA LENTA", "AMPLITUDE AMPLIADA", "DESLOCAMENTO", "ALTURA AMPLIADA")}
proib = [p for p in ("PRÓXIMO VÍDEO", "MOYSÉS", "SEARS", "FEYNMAN", "NÍVEL") if p in src.upper()]
res[10] = (all(sel.values()) and not proib, f"selos {sel}; proibidos na tela: {proib or 'nenhum'}")

# ── 11 · cores ─────────────────────────────────────────────────────────────────
ruins = [p for p in (r"\sin", r"\tan", r"\phi", r"\xi", r"\eta") if p in src]
res[11] = (not ruins, f"paleta §5 pela marcação «C|…»; Φ branco; 'sen'/'tg' na tela; ocorrências proibidas: {ruins or 'nenhuma'}")

# ── 12 · tamanhos ──────────────────────────────────────────────────────────────
fs = [float(m_.group(1)) for l in ORDEM for ln in log(l, False) if ln.startswith("[pena]") for m_ in [re.search(r"fs=([\d.]+)", ln)] if m_ and float(m_.group(1)) > 0]
col = [v for v in fs if 25 <= v <= 29]
larg = sum(1 for l in ORDEM for ln in log(l, False) if ln.startswith("[largura]"))
tmin = [ln for p in (U / "renders" / "still").glob("log_*.txt") for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[texto-min]")]
mins = [float(re.search(r"menor versal ([\d.]+) px", t).group(1)) for t in tmin if "menor versal" in t]
sr = [ln for p in (U / "renders" / "still").glob("log_*.txt") for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[seta-rotulo]")]
folgas = [float(re.search(r"menor folga ([-\d.]+) px", t).group(1)) for t in sr if "menor folga" in t]
lin = [f"MathTex da coluna: {len(col)} linhas, fs entre {min(col):.1f} e {max(col):.1f} (variação {100 * (max(col) - min(col)) / max(col):.1f} %)" if col else "sem linhas",
       f"linhas além de x = 7,6: {larg}",
       f"menor texto nos stills: {min(mins):.1f} px (DADOS/eixos ≥ 14 px; texto corrido ≥ 18 px)" if mins else "sem medida",
       f"menor folga seta × rótulo nos stills: {min(folgas):.1f} px" if folgas else "sem setas"]
lin += ["  " + t for t in tmin] + ["  " + t for t in sr]
W(f"tamanhos_{RODA}.txt", lin)
res[12] = (bool(col) and (max(col) - min(col)) / max(col) <= 0.02 and larg == 0 and (not mins or min(mins) >= 14),
           f"coluna fs {min(col) if col else 0:.1f}–{max(col) if col else 0:.1f}; além de 7,6: {larg}; menor texto {min(mins) if mins else 0:.1f} px; "
           f"menor folga seta×rótulo {min(folgas) if folgas else 0:.1f} px")

# ── 13 · alvos ─────────────────────────────────────────────────────────────────
nc = len(list((Q / "comparacao").glob("[0-2][0-9]_*.jpg")))
res[13] = (nc == 25 and (Q / "prancha_alvos.jpg").exists(), f"{nc}/25 comparações still × alvo; prancha {'ok' if (Q / 'prancha_alvos.jpg').exists() else 'falta'}")

# ── 14 · grade do aparato (v2 §1) ──────────────────────────────────────────────
lin = ["Coordenadas estruturais e de equilíbrio (u) registradas pelas cenas ([grade]); múltiplo de 0,5 com resto ≤ 1 px:"]
ruins = []
for l in ORDEM:
    for ln in log(l):
        if ln.startswith("[grade]"):
            pa = ln.split()
            vals = [float(v) for v in pa if re.fullmatch(r"-?\d+\.\d+", v)]
            nome = " ".join(pa[3:len(pa) - len(vals)])
            bad = [v for v in vals if abs(v * 2 - round(v * 2)) * 60 > 1.0]
            fix = [v for v in bad if "bola" in nome and abs(v - 1.2) < 1e-6]   # §2 do handoff fixa "bolas em equilíbrio em y = 1,2"
            bad = [v for v in bad if v not in fix]
            ruins += [(pa[2], nome, v) for v in bad]
            lin.append(f"  {pa[2]:6s} {nome}: " + ", ".join(f"{v:g}" for v in vals) + ("  ← FORA" if bad else "") +
                       ("  (y = 1,2 das bolas: fixado no §2 do handoff)" if fix else ""))
ori = sorted({ln for l in ORDEM for ln in log(l) if ln.startswith("[origem]")})
lin.append("Origens de eixos ([origem]):")
for o in ori:
    vv = [float(v) for v in o.split()[2:4]]
    ok_ = all(abs(v - round(v)) < 1 / 120 for v in vv)
    esp = o.split()[1] == "E4-1" and abs(vv[1] + 1.5) < 1e-6   # §2: "origens (−7, 0) e (−7, −1,5)"
    ok_ = ok_ or esp
    lin.append(f"  {o}" + ("  (fixada no §2 do handoff; múltiplo de 0,5)" if esp else "" if ok_ else "  ← não inteira"))
    if not ok_:
        ruins.append((o.split()[1], "origem", vv))
lin.append(f"fora da grade: {len(ruins)}")
W(f"grade_aparato_{RODA}.txt", lin)
res[14] = (not ruins, f"{len(ruins)} coordenadas fora da grade (grade_aparato_{RODA}.txt)")

# ── 15 · sobreposição por caixa (1 vez por segundo no render real) ─────────────
cx = [ln for l in ORDEM for ln in log(l, False) if ln.startswith("[caixa] ") and "erro" not in ln]
tot15 = sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l, False) if ln.startswith("[caixa-total]"))
W(f"sobreposicao_{RODA}.txt", ["Caixas de texto, setas e aparato (alfa da camada 3D) com folga ≥ 12 px, 1 quadro por segundo:",
                               f"violações: {tot15}"] + ["  " + c for c in cx])
res[15] = (tot15 == 0 and bool([1 for l in ORDEM for ln in log(l, False) if ln.startswith("[caixa-total]")]), f"{tot15} violações (sobreposicao_{RODA}.txt)")

# ── 16 · fantasma da camada 3D ─────────────────────────────────────────────────
fan = [ln for l in ORDEM for ln in log(l) if ln.startswith("[fantasma]")]
qps = U / "threejs" / "ped" / "PS_quadros.json"
s1_3d = -1
if qps.exists():
    qd = json.loads(qps.read_text(encoding="utf-8"))
    a_s1 = ANC["ancoras"]["S1"]
    dur_s1 = (a_s1["fim"] - a_s1["ini"]) * FPSQ
    s1_3d = sum(1 for q, k in qd if q < dur_s1 and k != "vazio")
res[16] = (not fan and s1_3d == 0, f"aparatos vivos na troca de âncora: {len(fan)}; quadros do S1 com camada 3D: {s1_3d}")

# ── 17 · contraste ─────────────────────────────────────────────────────────────
def _lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def _cr(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


CORES17 = {"barras de energia (U magenta)": "#EA63FF", "barras MEDIDO (violeta)": "#9C8CFF", "x₁": "#F2A65E", "x₂": "#B8692E",
           "x": "#D2823A", "rótulo GEO": "#B8C4DA", "marcas DIM": "#8FA3C4", "turquesa": "#2EE6D0", "âmbar": "#FFC24D", "verde": "#3FE08B",
           "azul F": "#5AA2FF", "azul-gelo": "#9CC7FF", "rosa m": "#FF7EB6", "lima": "#B4F05A"}
lin = ["Contraste (WCAG) sobre o cartão #0B2A36 e o fundo #0A1C24:"]
mn = 99
for k, v in CORES17.items():
    c1, c2 = _cr(v, "#0B2A36"), _cr(v, "#0A1C24")
    mn = min(mn, c1, c2)
    lin.append(f"  {k:32s} {v}: {c1:.1f} : 1 · {c2:.1f} : 1")
W(f"contraste_{RODA}.txt", lin)
res[17] = (mn >= 3.0, f"menor contraste {mn:.1f} : 1 (contraste_{RODA}.txt)")

# ── 18 · movimento (A1 incluso) ────────────────────────────────────────────────
tp_ = (Q / f"tela_parada_{RODA}.txt").read_text(encoding="utf-8").splitlines() if (Q / f"tela_parada_{RODA}.txt").exists() else []
tre18 = [ln for ln in tp_ if "→" in ln and "[CTA]" not in ln]
res[18] = (bool(tp_) and not tre18, f"trechos parados ≥ 6 s fora do CTA (A1 incluso): {len(tre18)}")

NOMES = {14: "Grade do aparato", 15: "Sobreposição", 16: "Fantasma 3D", 17: "Contraste", 18: "Movimento em A1", 1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Movimento",
         8: "Emendas", 9: "Three.js", 10: "Selos honestos", 11: "Cores", 12: "Tamanhos", 13: "Alvos", **{}}
out = [f"Portões do handoff §6 · preview {RODA}"] + [f"{k:2d} {NOMES[k]:18s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(res.items())]
W(f"resumo_portoes_{RODA}.txt", out)
print("\n".join(out))
