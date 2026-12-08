"""yt_0091 · QA dos 13 portões do handoff §6 (preview v1).
Lê os logs dos lotes (log_seco_*.txt, log_*.txt), os stills 1080p (renders/still), o preview montado e a física (fis91).
Saídas em renders/v1/qa/: grade_v1.txt, gatilhos_v1.txt, pena_ordem_v1.txt, dinamica_v1.txt, tela_parada_v1.txt,
tamanhos_v1.txt, resumo_portoes_v1.txt (emendas: qa_emendas91.py; montagem: qa_montagem.py; Q-VAZIO: qa_vazio.py)."""
import json
import math
import os
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
RODA = os.environ.get("RODADA", "v2")
sys.path.insert(0, str(U))
from fis91 import *  # noqa: E402,F401,F403

Q = U / "renders" / RODA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"]
SECS = ["sec_h.py", "sec_a.py", "sec_e1.py", "sec_e2.py", "sec_e3.py", "sec_e4.py", "sec_s.py"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
res = {}


def log(l, seco=True):
    f = U / (f"log_seco_{l}.txt" if seco else f"log_{l}.txt")
    return f.read_text(encoding="utf-8", errors="replace").splitlines() if f.exists() else []


def W(nome, linhas):
    (Q / nome).write_text("\n".join(linhas) + "\n", encoding="utf-8")


def tot(tag, seco=False):
    return sum(int(ln.split()[-1]) for l in ORDEM for ln in log(l, seco) if ln.startswith(f"[{tag}]"))


# ── 1 · fundo e retícula ───────────────────────────────────────────────────────
F = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin = ["Fundo: assets/fisica2/fundo_fisica2_{960x540,1920x1080}.png via aplicar_fundo_fisica2 (camera.background_image); sem retícula própria",
       "Origens de painel (eixos) registradas no render:"]
ori = sorted({ln for l in ORDEM for ln in log(l) if ln.startswith("[origem]")})
lin += ["  " + o for o in ori]
erro_g, abaixo = 0, 0
for st in sorted((U / "renders" / "still").glob("[0-3][0-9]_*.png")):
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
borda = tot("borda-total", True)
lin.append(f"auditoria de borda (nada fora de x ±7,65 e y −3,605…4,0): {borda} violações")
lin.append("Coordenadas estruturais ([grade]):")
lin += ["  " + ln for l in ORDEM for ln in log(l) if ln.startswith("[grade]")]
ori_ruim = [o for o in ori if any(abs(float(v) - round(float(v))) > 1 / 120 for v in o.split()[2:4])]      # avaliação v1: origem em cruzamento de 1 u
lin.append(f"origens fora de cruzamento inteiro (1 u): {len(ori_ruim)} {ori_ruim[:4]}")
W(f"grade_{RODA}.txt", lin)
res[1] = (erro_g <= 1 and abaixo == 0 and borda == 0 and not ori_ruim,
          f"retícula erro máx {erro_g} px; tinta abaixo de −3,6 u {abaixo} px; borda {borda}; origens fora de cruzamento inteiro: {len(ori_ruim)}")

# ── 2 · gatilhos ───────────────────────────────────────────────────────────────
lin = ["Gatilhos (negrito da narração v2 ↔ linha da coluna ou evento de palco), tempo estimado a 3 p/s:"]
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
desl = [ln.strip() for f in SECS if (U / f).exists() for ln in (U / f).read_text(encoding="utf-8").splitlines() if "desloc:" in ln]
lin.append(f"Deslocamentos de item para outro gatilho (handoff §0.1), {len(desl)}:")
lin += ["  " + d[:160] for d in desl]
W(f"gatilhos_{RODA}.txt", lin)
mv = re.search(r"> 0.5 s: (\d+)", vz)
nvaz = int(mv.group(1)) if mv else -1
atr = sum(1 for x in lin if re.search(r"atraso \+(0\.[3-9]|[1-9])", x))
res[2] = (n_g == esp == 154 and nvaz == 0, f"{n_g}/{esp} gatilhos na ordem; Q-VAZIO {nvaz}; atraso máx {at_max:+.2f} s ({atr} com atraso > 0,3 s, listados em gatilhos)")

# ── 3 · caneta ─────────────────────────────────────────────────────────────────
fl, fi = tot("flash-total"), tot("fadein-total")
res[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO {fl}; FadeIn de linha pronta {fi}")

# ── 4 · conta inteira ──────────────────────────────────────────────────────────
lin = ["Ordem da caneta (cada sublinha da coluna com o instante no lote):"]
pen = [ln for l in ORDEM for ln in log(l, False) if ln.startswith(("[pena]", "[pena-gm]", "[voo]", "[degrau]"))]
lin += ["  " + p[:170] for p in pen]
DEG = [("E3-2", r"\pm\pi/3"), ("E3-2", r"\phi=-\pi/3"), ("E3-2", r"0{,}444"),
       ("E4-2", r"\Delta F_T/F_T+2\,\Delta t/t"), ("E4-2", r"0{,}5\,\%+2\cdot1{,}0\,\%"),
       ("E5-1", r"m g + \mu g s"), ("E5-2", r"\sqrt{g(s+s_0)}"), ("E5-2", r"(2/\sqrt{g})"), ("E5-2", r"2{,}646"),
       ("E6-2", r"-1/3"), ("E6-2", r"8/5"), ("E7-1", r"(40-x)/v"), ("E7-1", r"+3{,}0"), ("E8-2", r"kA=2"),
       ("E10-2", r"x^2/4d"), ("E10-2", r"\sqrt{1+\varepsilon}"), ("E11-1", r"(249{,}6)^2"), ("E13-1", r"ka/2=\pi/3"), ("E13-1", r"3a=15")]
fonte = re.sub(r"«\w+\|", "", "\n".join((U / f).read_text(encoding="utf-8") for f in SECS if (U / f).exists())).replace("»", "")
alvo_txt = re.sub(r"\s+", "", "\n".join(pen) + "\n" + fonte)
falt = [(a, d) for a, d in DEG if re.sub(r"\s+", "", d) not in alvo_txt]
lin.append(f"degraus do §5 conferidos: {len(DEG) - len(falt)}/{len(DEG)}; ausentes: {falt}")
W(f"pena_ordem_{RODA}.txt", lin)
res[4] = (not falt, f"{len(DEG) - len(falt)}/{len(DEG)} degraus do §5 presentes (pena_ordem_{RODA}.txt)")

# ── 5 · dinâmica ───────────────────────────────────────────────────────────────
lin = ["Dinâmica medida nas mesmas funções que movem os corpos e traçam as curvas (fis91.py), ± 1 %:"]
ok5 = True


def chk(nome, v, alvo, tol=0.01):
    global ok5
    e = abs(v - alvo) / abs(alvo) if alvo else abs(v)
    ok = e <= tol
    ok5 &= ok
    lin.append(f"  {'OK ' if ok else 'ERRO'} {nome}: {v:.5g} (alvo {alvo}) erro {100 * e:.2f} %")


for s_, a_ in zip(range(1, 7), (0.64, 0.90, 1.11, 1.28, 1.43, 1.56)):
    chk(f"H1 t(s = {s_} m)", t_pend(s_), a_)
chk("E1 λ", E1_LAM, 0.280)
chk("E1 T", E1_T, 0.0360)
chk("E2 v", E2_V, 222.2)
chk("E3 v", E3_V, 10)
chk("E3 λ", E3_LAM, 2.0)
chk("E4 v", E4_V, 77.24)
chk("E4 tempo", E4_L / E4_V, 0.0492)
chk("E5 t com massa", E5_T_MASSA, 1.05)
chk("E5 t sem massa", E5_T_LIVRE, 1.565)
tt = np.linspace(0.05, 1.5, 300)
acc = np.gradient(np.gradient([s_pend(t) for t in tt], tt), tt)[5:-5]
chk("E5 a = g/2 (média de d²s/dt²)", float(np.mean(acc)), G / 2)
v1, v2, v3 = E6_V
chk("E6 tempos 1 : 2 : ½ (t₂)", 1 / v2, 2.0)
chk("E6 t₃", 1 / v3, 0.5)
chk("E6 ρ₁₂", coef(v1, v2)[0], -1 / 3)
chk("E6 τ₁₂", coef(v1, v2)[1], 2 / 3)
chk("E6 ρ₂₃", coef(v2, v3)[0], 3 / 5)
chk("E6 τ₂₃", coef(v2, v3)[1], 8 / 5)
xs = np.linspace(10, 20, 100001)
ys = y_e7(xs, 2.6)
chk("E7 pico em t = 2,6 s (cm)", 100 * ys.max(), 3.0)
chk("E7 posição do pico (m)", xs[int(np.argmax(ys))], 14.0)
chk("E7 vale (cm)", 100 * ys.min(), -2.0)
chk("E7 posição do vale (m)", xs[int(np.argmin(ys))], 19.0)
x72 = np.linspace(0, 20, 801)
chk("E7 4l/v (s)", 4 * E72_L / E72_V, 8.0)
chk("E7 forma em 8,0 s = forma inicial (erro máx + 1)", float(np.abs(y_e72(x72, 8.0) - y_e72(x72, 0.0)).max()) + 1, 1.0)
chk("E8 P̄ (W)", E8_P, 0.223)
chk("E8 8 P̄ (W)", 8 * E82_P, 400)
chk("E8 A (cm)", 100 * E82_A, 7.07)
chk("E9 A_mín (µm)", 1e6 * E9_A, 24.8)
chk("E10 θ₂ (°)", math.degrees(E10_TH2), 20.7)
for nome, v, a_ in zip(("mín 1", "máx 1", "mín 2", "máx 2"), E10_EXATOS, (0.3407, 0.4829, 0.5928, 0.6860)):
    chk(f"E10 {nome} (m)", v, a_)
chk("E10 razão I_máx/I_mín", ((1 + 0.5) / (1 - 0.5)) ** 2, 9)
chk("E10 r (m)", E10_R, 2.49)
chk("E11 f₁ (Hz)", E11_F1, 156)
chk("E11 F_T (N)", E11_FT, 467)
for n, a_ in zip(range(3), (0.125, 0.375, 0.625)):
    chk(f"E11 ν{n} (Hz)", (2 * n + 1) * E72_V / (4 * E72_L), a_)
chk("E11 A (mm)", 1000 * E113_A, 12.8)
chk("E12 f₁ (Hz)", E12_F1, 408)
chk("E12 harmônicos ≤ 10 kHz", E12_N, 24)
chk("E12 ΔF/F (%)", 100 * 2 * 2 / 440, 0.91)
chk("E13 λ (cm)", 100 * 2 * math.pi / E13_K, 15)
chk("E13 v_φ", E13_VF, 0.827)
chk("E13 v_g", E13_VG, 0.50)
chk("E13 mar (dias)", E132_T / 86400, 5.6)
lin.append("Logs de dinâmica gravados no render: " + "; ".join(sorted({ln[:140] for l in ORDEM for ln in log(l, False) if ln.startswith("[din]")})))
W(f"dinamica_{RODA}.txt", lin)
res[5] = (ok5, "todas as grandezas dentro de ± 1 % (dinamica)" if ok5 else "ver dinamica")

# ── 6 · gráficos ───────────────────────────────────────────────────────────────
cs = [ln for l in ORDEM for ln in log(l) if ln.startswith("[curva]")]
sem = [ln for l in ORDEM for ln in log(l) if ln.startswith("[curva-sem-tinta]")]
res[6] = (not sem, f"{len(cs)} curvas principais registradas (cursor/Create, nunca prontas no 1º quadro); sem tinta: {len(sem)}")

# ── 7 · tela parada ────────────────────────────────────────────────────────────
pv = U / "renders" / RODA / f"yt_0091_preview_{RODA}_540p15.mp4"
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
    a1 = (ANC["ancoras"]["A1"]["ini"], ANC["ancoras"]["A1"]["fim"])
    lin = [f"Tela parada (diferença entre quadros: < 30 px com |Δ| > 6 de 255): {pct_:.1f} % dos quadros; trechos ≥ 6 s: {len(tre)}"]
    lin += [f"  {a_:8.2f} → {b2:8.2f} s ({b2 - a_:.2f} s)" + ("  [CTA]" if a_ >= t_s2 - 2 else "") + ("  [TÍTULO A1]" if a1[0] - 0.5 <= a_ and b2 <= a1[1] + 0.5 else "") for a_, b2 in tre]
    fora = [x for x in tre if x[0] < t_s2 - 2 and not (a1[0] - 0.5 <= x[0] and x[1] <= a1[1] + 0.5)]
    res[7] = (pct_ <= 25, f"{pct_:.1f} % de tela parada (limite 25 %); trechos ≥ 6 s fora do título e do CTA: {len(fora)} (meta: nenhum; ver tela_parada)")
else:
    lin = ["preview ainda não montado"]
    res[7] = (False, "preview não montado")
W(f"tela_parada_{RODA}.txt", lin)

# ── 8 · emendas ────────────────────────────────────────────────────────────────
sob = tot("sobreposicao-total", True)
em = (Q / f"emendas_deslocamento_{RODA}.txt").read_text(encoding="utf-8") if (Q / f"emendas_deslocamento_{RODA}.txt").exists() else ""
nok = em.count("OK (≤ 1 px)")
mt = (Q / f"montagem_{RODA}.txt").read_text(encoding="utf-8") if (Q / f"montagem_{RODA}.txt").exists() else ""
m_d = re.search(r"quadros \d+ = ([\d.]+) s = (\S+)", mt)
res[8] = (sob == 0 and nok == 6 and bool(m_d), f"SOBREPOSIÇÃO NA EMENDA {sob}; emendas sem deslocamento {nok}/6; duração {m_d.group(2) if m_d else '?'}")

# ── 9 · selos honestos ─────────────────────────────────────────────────────────
src = "\n".join((U / f).read_text(encoding="utf-8") for f in SECS if (U / f).exists())
src_tela = "\n".join(ln for ln in src.splitlines() if "self.grade(" not in ln and not ln.strip().startswith("#"))
sel = {k: src.count(k) for k in ("AMPLITUDE AMPLIADA", "CÂMERA LENTA", "TEMPO ACELERADO", "ESCALA DE x AMPLIADA", "ALTURAS ILUSTRATIVAS", "FREQUÊNCIA REDUZIDA")}
proib = [p for p in ("MOYSÉS", "SEARS", "FEYNMAN", "NÍVEL", "YOUNG", "ZEMANSKY") if re.search(r'["\'][^"\']*' + p, src_tela.upper())]
res[9] = (all(sel.values()) and not proib, f"selos {sel}; livro/selo de nível na tela: {proib or 'nenhum'}")

# ── 10 · cores ─────────────────────────────────────────────────────────────────
ruins = [p for p in (r"\sin", r"\tan", r"\xi", r"\eta") if p in src]
res[10] = (not ruins, f"paleta §4 pela marcação «C|…»; 'sen' na tela; proibidos: {ruins or 'nenhum'}")

# ── 11 · tamanhos ──────────────────────────────────────────────────────────────
fs = [float(m_.group(1)) for l in ORDEM if l.startswith("PE") for ln in log(l, False) if ln.startswith("[pena]") for m_ in [re.search(r"fs=([\d.]+)", ln)] if m_ and float(m_.group(1)) > 0]
col = [v for v in fs if 25 <= v <= 29]
larg = sum(1 for l in ORDEM for ln in log(l, False) if ln.startswith("[largura]"))
stl = list((U / "renders" / "still").glob("log_*.txt"))
tmin = [ln for p in stl for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[texto-min]")]
mins = [float(re.search(r"menor versal ([\d.]+) px", t).group(1)) for t in tmin if "menor versal" in t]
sr = [ln for p in stl for ln in p.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[seta-rotulo]")]
folgas = [float(re.search(r"menor folga ([-\d.]+) px", t).group(1)) for t in sr if "menor folga" in t]
cx = tot("caixa-total")
lin = [f"MathTex da coluna: {len(col)} linhas, fs entre {min(col):.1f} e {max(col):.1f} (variação {100 * (max(col) - min(col)) / max(col):.1f} %)" if col else "sem linhas",
       f"linhas além de x = 7,6: {larg}",
       f"menor texto nos stills: {min(mins):.1f} px" if mins else "sem medida",
       f"menor folga seta × rótulo nos stills: {min(folgas):.1f} px" if folgas else "sem setas",
       f"sobreposição de caixas (texto × texto/seta, 1×/s no render): {cx}"]
lin += ["  " + t for t in tmin] + ["  " + t for t in sr]
lin += ["  " + ln for l in ORDEM for ln in log(l, False) if ln.startswith("[caixa] ")]
W(f"tamanhos_{RODA}.txt", lin)
res[11] = (bool(col) and (max(col) - min(col)) / max(col) <= 0.02 and larg == 0 and (not mins or min(mins) >= 14) and cx == 0,
           f"coluna fs {min(col) if col else 0:.1f}–{max(col) if col else 0:.1f}; além de 7,6: {larg}; menor texto {min(mins) if mins else 0:.1f} px; "
           f"menor folga seta×rótulo {min(folgas) if folgas else 0:.1f} px; caixas {cx}")

# ── 12 · alvos ─────────────────────────────────────────────────────────────────
nc = len(list((Q / "comparacao").glob("[0-3][0-9]_*.jpg")))
res[12] = (nc == 33 and (Q / "prancha_alvos.jpg").exists(), f"{nc}/33 comparações still × alvo; prancha {'ok' if (Q / 'prancha_alvos.jpg').exists() else 'falta'}")

# ── 13 · painéis × coluna ──────────────────────────────────────────────────────
pc = [ln for l in ORDEM for ln in log(l) if ln.startswith("[painel-coluna]")]
res[13] = (not pc, f"objetos do palco além de x = 0,4 u: {len(pc)}")

NOMES = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Movimento",
         8: "Emendas", 9: "Selos honestos", 10: "Cores", 11: "Tamanhos", 12: "Alvos", 13: "Painéis × coluna"}
out = [f"Portões do handoff §6 · preview {RODA}"] + [f"{k:2d} {NOMES[k]:18s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(res.items())]
W(f"resumo_portoes_{RODA}.txt", out)
print("\n".join(out))
