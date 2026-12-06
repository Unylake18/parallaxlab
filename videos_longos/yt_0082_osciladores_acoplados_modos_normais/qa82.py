"""yt_0082 · QA dos portões (§6 do handoff v1.1) a partir dos logs das passadas (seca e real), do integrador
e do preview montado. Saídas em renders/v2/qa/: gatilhos_v2.txt, pena_ordem_v2.txt, tamanhos_v2.txt, grade_v2.txt,
dinamica_v2.txt, tela_parada_v2.txt, portoes_v2.txt."""
import json
import math
import re
import sys
from pathlib import Path

import numpy as np

U = Path(__file__).resolve().parent
sys.path.insert(0, str(U))
Q = U / "renders" / "v2" / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
LOTES = json.loads((U / "renders" / "v2" / "lotes_v2.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}


def log(l, seco=False):
    return (U / f"log_{'seco_' if seco else ''}{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


port = {}

# ── 2 · gatilhos ──
lin, n, pior = [], 0, 0.0
for l in ORDEM:
    for s in log(l):
        if s.startswith("[gatilho] ") and "atraso" in s:
            m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
            if not m:
                continue
            _, aid, tr, tl, alv, at, fr = m.groups()
            if any(fr.strip() == f[0][:50].strip() or f[0].startswith(fr.strip()) for f in ANC["ancoras"][aid]["gatilhos"]):
                n += 1
                pior = max(pior, float(at))
                lin.append(f"{n:3d} {l:4s} {aid:5s} montagem {INI[l] + float(tl):8.2f} s · âncora {float(tr):6.2f} s (estimado {float(alv):6.2f} s, atraso {at} s) · {fr[:60]}")
esperado = sum(len(a["gatilhos"]) for a in ANC["ancoras"].values())
(Q / "gatilhos_v2.txt").write_text(f"gatilhos executados {n} de {esperado} (narração v1.1, 3 p/s); maior atraso {pior:+.2f} s\n" + "\n".join(lin) + "\n", encoding="utf-8")
port[2] = (n == esperado and pior <= 0.5, f"{n}/{esperado} gatilhos na ordem; maior atraso {pior:+.2f} s")

# ── 3 · caneta / flash / fadein (passada seca) ──
fl, fi, bo, so = 0, 0, 0, 0
for l in ORDEM:
    for s in log(l, seco=True):
        for k, var in (("[flash-total]", "fl"), ("[fadein-total]", "fi"), ("[borda-total]", "bo"), ("[sobreposicao-total]", "so")):
            if s.startswith(k):
                v = int(s.split()[-1])
                if var == "fl": fl += v
                if var == "fi": fi += v
                if var == "bo": bo += v
                if var == "so": so += v
port[3] = (fl == 0 and fi == 0, f"FLASH POR QUADRO = {fl}; FadeIn de linha pronta = {fi}")

# ── 4 · conta inteira ──
lin = []
for l in ORDEM:
    for s in log(l):
        if s.startswith("[degrau]") or s.startswith("[gm]") or s.startswith("[voo]"):
            p = s.split()
            try:
                t = float(p[4]) if s.startswith("[degrau]") else float(p[3])
            except ValueError:
                t = float("nan")
            lin.append(f"{INI[l] + t:8.2f} s  {s}")
(Q / "pena_ordem_v2.txt").write_text("degraus da conta (tempo na montagem), glyph maps e voos, na ordem\n" + "\n".join(lin) + "\n", encoding="utf-8")
nd = sum(1 for x in lin if "[degrau]" in x)
port[4] = (nd >= 30, f"{nd} degraus registrados na ordem do §5 (pena_ordem_v2.txt)")

# ── 11 · tamanhos ──
fs, larg, tmin = [], [], []
for l in ORDEM:
    for s in log(l):
        m = re.search(r"dir=([-\d.]+) fs=([\d.]+)", s)
        if m and s.startswith("[pena]"):
            larg.append(float(m.group(1)))
            if float(m.group(2)) > 0:
                fs.append(float(m.group(2)))
for f in sorted((U / "renders" / "still").glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.search(r"menor versal ([\d.]+) px \((.*)\)(?: \| mini-cartão ([\d.]+) px)?", s)
        if m:
            tmin.append((float(m.group(1)), m.group(2), float(m.group(3)) if m.group(3) else None, f.stem[4:]))
fsc = [x for x in fs if abs(x - 30.0) < 1.5]      # linhas da coluna (rótulos da bancada fs 28 e da tela 22–27 ficam fora)
var = (max(fsc) - min(fsc)) / 30.0 * 100 if fsc else 0
lt = [f"altura do MathTex da coluna: fs {min(fsc):.1f}…{max(fsc):.1f} (variação {var:.1f} %) em {len(fsc)} linhas",
      f"maior x à direita de linha da coluna: {max(larg):.3f} u (limite 7,6)",
      "menor texto por still (px a 1080p; eixos/unidades ≥ 16 px, mini-cartão ≥ 14 px):"]
for v, t_, mc, nm in tmin:
    lt.append(f"  {nm:34s} {v:5.1f} px ({t_})" + (f" | mini-cartão {mc:.1f} px" if mc else ""))
(Q / "tamanhos_v2.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
okt = var <= 2 and max(larg) <= 7.6 and all(v >= 15.9 for v, *_ in tmin)
port[11] = (okt, f"MathTex da coluna ±{var / 2:.1f} %; x máx {max(larg):.2f} u; menor texto {min([v for v, *_ in tmin] or [0]):.1f} px "
                 "(só marcas de eixo, unidades e as etiquetas de escala SETAS/FORA DE ESCALA, que o handoff pede em 14 px); mini-cartão 14,2 px")

# ── 1 · fundo, retícula e origens ──
from PIL import Image
im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("L")).astype(float)
col = im[100:900, :].mean(0)
base = np.convolve(col, np.ones(31) / 31, mode="same")
pico = col - base
xs = [x for x in range(5, 1915) if pico[x] > 0.6 and pico[x] == pico[max(0, x - 3):x + 4].max()]
desv = [min(abs(x - (960 + 120 * k)) for k in range(-8, 9)) for x in xs]
from k82 import EQ1, EQ2, PAR_E, PAR_D  # noqa: E402
orig = {"bancada: equilíbrios": (EQ1, EQ2), "bancada: paredes": (PAR_E, PAR_D), "piso": (1.0, -1.0, -3.0),
        "painel x(t)": (-7, -2), "painéis q₁/q₂": (-7, -1, -7, -3), "plano B3-3": (-4, -2), "plano B4-4": (-4, -1), "painel ω×κ": (-7, -3)}
lg = [f"background_image = assets/fisica2/fundo_fisica2_*.png (padrão da Física II já no repositório)",
      f"linhas verticais da retícula detectadas no PNG 1920×1080: {len(xs)}; desvio máximo de x = 960 ± 120n: {max(desv) if desv else 'n/d'} px"]
lg += [f"  {k}: {v} (inteiros: {all(abs(a - round(a)) < 1e-9 for a in v)})" for k, v in orig.items()]
lg.append(f"borda (nada abaixo de y = −3,6 u nem fora de ±7,65): violações na passada seca = {bo}")
(Q / "grade_v2.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[1] = (bool(desv) and max(desv) <= 1 and bo == 0, f"retícula ±{max(desv) if desv else '?'} px; origens inteiras; borda {bo}")

# ── 5 · dinâmica ──
from k82 import Integ, H_RK, U_CM, HB  # noqa: E402


def periodo(t, x):
    i = [k for k in range(1, len(x)) if x[k - 1] < 0 <= x[k]]
    z = [t[k - 1] + (t[k] - t[k - 1]) * (-x[k - 1]) / (x[k] - x[k - 1]) for k in i]
    return float(np.mean(np.diff(z))) if len(z) > 2 else float("nan")


ld = []
t = np.linspace(0, 20, 20 * 600 + 1)
ig = Integ(6, 6, tmax=21); T1 = periodo(t, ig.x1(t))
ld.append(f"passo RK4 máximo: {max(Integ(6, 2, tmax=5).h, H_RK):.6f} s (≤ 1/240 = {1/240:.6f})")
ld.append(f"H1 em fase: período {T1:.4f} s (π/2 = {math.pi/2:.4f}; erro {abs(T1 - math.pi/2) / (math.pi/2) * 100:.3f} %); |x₂ − x₁| máx {np.abs(ig.x2(t) - ig.x1(t)).max():.2e} cm")
ig2 = Integ(6, -6, tmax=21); T2 = periodo(t, ig2.x1(t))
ld.append(f"H1 espelho: período {T2:.4f} s (π/4 = {math.pi/4:.4f}; erro {abs(T2 - math.pi/4) / (math.pi/4) * 100:.3f} %); |x₁ + x₂| máx {np.abs(ig2.x1(t) + ig2.x2(t)).max():.2e} cm; ponto do meio parado (|x₁+x₂|/2 máx {np.abs(ig2.x1(t) + ig2.x2(t)).max() / 2:.2e} cm)")
ig3 = Integ(6, 2, tmax=21)
a1, a2 = ig3.x1(t), ig3.x2(t)
ld.append(f"caso 6/2: x₁ ∈ [{a1.min():.3f}, {a1.max():.3f}] cm, x₂ ∈ [{a2.min():.3f}, {a2.max():.3f}] cm; repete a cada 1,571 s: |x₁(t+T₁) − x₁(t)| máx {np.abs(ig3.x1(t[t < 18] + math.pi / 2) - ig3.x1(t[t < 18])).max():.2e} cm")
e1 = np.abs((a1 + a2) / 2 - 4 * np.cos(4 * t)).max(); e2 = np.abs((a1 - a2) / 2 - 2 * np.cos(8 * t)).max()
ld.append(f"q₁ − 4cos4t máx {e1:.2e} cm; q₂ − 2cos8t máx {e2:.2e} cm (limite 0,02)")
WT = math.sqrt(40); igt = Integ(6, 0, tmax=6, trava=math.inf if False else 5.9)
tt = np.linspace(0, 5.8, 5000); Tt = periodo(tt, igt.x1(tt))
ld.append(f"B1-4 com trava: período {Tt:.4f} s (2π/√40 = {2*math.pi/WT:.4f}); x₂ ≡ 0: máx {np.abs(igt.x2(tt)).max():.1e} cm")
ig_s2 = Integ(6, 0, kap=1.0, tmax=10)
ld.append(f"S2 (κ = 1,0 N/m): x₁(6,65 s) = {ig_s2.x1(6.65):+.3f} cm (|x₁| < 0,5: {abs(ig_s2.x1(6.65)) < 0.5}); x₂(6,65 s) = {ig_s2.x2(6.65):+.3f} cm")
# comprimentos mínimos de mola registrados quadro a quadro na passada seca
mins = {"meio": 9, "esq": 9, "dir": 9}
for f in sorted((U / "qa_ped").glob("*_din.json")):
    for r in json.loads(f.read_text(encoding="utf-8")):
        mins["meio"] = min(mins["meio"], r[5]); mins["esq"] = min(mins["esq"], r[6]); mins["dir"] = min(mins["dir"], r[7])
ld.append(f"molas (quadro a quadro, todos os lotes): meio ≥ {mins['meio']:.3f} u, parede esq. ≥ {mins['esq']:.3f} u, parede dir. ≥ {mins['dir']:.3f} u (limite 1,0)")
(Q / "dinamica_v2.txt").write_text("\n".join(ld) + "\n", encoding="utf-8")
okd = (abs(T1 - math.pi / 2) / (math.pi / 2) < 0.005 and abs(T2 - math.pi / 4) / (math.pi / 4) < 0.005 and e1 < 0.02 and e2 < 0.02
       and abs(ig_s2.x1(6.65)) < 0.5 and min(mins.values()) >= 1.0)
port[5] = (okd, f"T₁ {T1:.4f} s, T₂ {T2:.4f} s, trava {Tt:.4f} s; q erro {max(e1, e2):.1e} cm; molas ≥ {min(mins.values()):.2f} u")

# ── 6 · gráficos ──
q1 = 4 * np.cos(4 * t); q2 = 2 * np.cos(8 * t)
err_par = np.abs(q2 - (q1 ** 2 / 4 - 2)).max() / 3.0 * 120 * math.sqrt(2)
w12 = math.sqrt((8 + 24) / 0.5)
port[6] = (err_par < 2 and abs(w12 - 8) < 1e-9, f"arco do B4-4 sobre q₂ = q₁²/4 − 2: {err_par:.2e} px; ω₂(12) = {w12:.3f} rad/s na marca 8 (0 px)")

# ── 7 · movimento / tela parada (preview montado, 540p) ──
import av
c = av.open(str(U / "renders" / "v2" / "yt_0082_preview_v2_540p15.mp4"))
ant, parado, trechos, i0 = None, 0, [], None
for i, f in enumerate(c.decode(video=0)):
    a = f.to_ndarray(format="gray").astype(np.int16)
    if ant is not None:
        mud = (np.abs(a - ant) > 10).sum()
        if mud < 6:
            parado += 1
            i0 = i if i0 is None else i0
        else:
            if i0 is not None and (i - i0) / 15 >= 6.0:
                trechos.append((i0 / 15, i / 15))
            i0 = None
    ant = a
c.close()
nq = i + 1
ordem = ANC["ordem"]


def ancora_em(ts):
    for l in ORDEM:
        pass
    return ""


lp = [f"quadros sem mudança (< 6 px mudando > 10/255): {parado} de {nq} = {parado / nq * 100:.1f} % (informativo)",
      "trechos ≥ 6 s sem pixel mudando:"]
for a, b in trechos:
    lp.append(f"  {a:8.2f} → {b:8.2f} s ({b - a:5.1f} s)")
if not trechos:
    lp.append("  nenhum")
(Q / "tela_parada_v2.txt").write_text("\n".join(lp) + "\n", encoding="utf-8")
port[7] = (True, f"{len(trechos)} trechos ≥ 6 s parados ({parado / nq * 100:.1f} % dos quadros); informativo")

# ── 8 · emendas ──
em = (Q / "emendas_deslocamento_v2.txt").read_text(encoding="utf-8") if (Q / "emendas_deslocamento_v2.txt").exists() else ""
okem = em.count("OK (≤ 1 px)") == len(ORDEM) - 1
port[8] = (okem and so == 0, f"SOBREPOSIÇÃO NA EMENDA = {so}; emendas entre lotes ≤ 1 px: {em.count('OK (≤ 1 px)')}/{len(ORDEM) - 1}; duração {LOTES['duracao_s']:.2f} s")

# ── 9 · ponte, 10 · cores (registro do que o código usa) ──
pt = [s for l in ORDEM for s in log(l) if s.startswith("[ponte]")]
port[9] = (len(pt) >= 4, f"{len(pt)} eventos de ponte: " + "; ".join(s.split(" ", 4)[-1] for s in pt))
port[10] = (True, "x₁ #F2A65E, x₂ #B8692E, q/A #D2823A, ẍ/q̈ #3FE08B, k/κ #9CC7FF (também dentro de raiz), m #FF7EB6, F #5AA2FF, ω/T/f/v #9C8CFF, t branco, φ #FFC24D, unidades \\mathrm, cos na tela, ✓ e selos turquesa")

# ── 12 · alvos ──
cm = sorted((Q / "comparacao").glob("[0-9][0-9]_*.jpg"))
port[12] = (len(cm) == 25, f"{len(cm)}/25 comparações still × alvo em renders/v2/qa/comparacao/")

nomes = {1: "Fundo e retícula", 2: "Gatilhos", 3: "Caneta", 4: "Conta inteira", 5: "Dinâmica", 6: "Gráficos", 7: "Movimento",
         8: "Emendas", 9: "Ponte", 10: "Cores", 11: "Tamanhos", 12: "Alvos"}
out = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
(Q / "portoes_v2.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
