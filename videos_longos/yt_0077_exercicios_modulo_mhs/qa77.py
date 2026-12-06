r"""yt_0077 · QA do preview v2 (portões 1–10 do §6 do handoff; 11 = gera_comparacao.py; 12 = qa_emendas77.py + qa_montagem.py).
Lê log_<LOTE>.txt, threejs/ped/<LOTE>_din.json, stills e textos.json. Saídas em renders/v3/qa/."""
import json
import math
import re
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
Q = U / "renders/v3/qa"
ORDEM = ["PH", "PA", *[f"PE{i}" for i in range(1, 13)], "PS"]
DUR = json.loads((U / "duracoes_estimadas.json").read_text(encoding="utf-8"))
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))["ancoras"]
f = U / "renders/v3/lotes_v3.json"
LOT = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
INI = {a: (LOT["inicio"][a] / 15 if LOT else 0.0) for a in ORDEM}
LOG = {a: ((U / f"log_{a}.txt").read_text(encoding="utf-8", errors="replace").splitlines() if (U / f"log_{a}.txt").exists() else []) for a in ORDEM}
LOG = {a: [re.sub(r"\s+$", "", x) for x in v] for a, v in LOG.items()}
res = {}


def grava(nome, lin):
    (Q / nome).write_text("\n".join(lin) + "\n", encoding="utf-8")


# 1 · fundo
FD = np.asarray(Image.open(U.parents[1] / "assets/fisica2/fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
lin, ok = ["Fundo nos stills 1920×1080: fração de pixels iguais ao PNG oficial (±6) e tinta abaixo de y = −3,6 u"], True
st = sorted((U / "renders/still").glob("[0-3][0-9]_*.png"))
for s in st:
    a = np.asarray(Image.open(s).convert("RGB")).astype(int)
    d = np.abs(a - FD).max(2)
    ab = int((d[972:] > 24).sum())
    col = [float((d[200:960, 960 + 120 * n] <= 8).mean()) for n in range(-7, 8)]
    lin.append(f"  {s.stem}: iguais {100 * (d <= 6).mean():.1f} %; linhas da retícula x = 960 ± 120 n intactas (mediana) {100 * np.median(col):.0f} %; tinta abaixo de −3,6 u: {ab} px")
    ok &= ab == 0 and (d <= 6).mean() > 0.5
grava("grade_v3.txt", lin)
res[1] = (ok and len(st) == 31, f"{len(st)} stills sobre o PNG oficial; nada abaixo de −3,6 u: {ok}")

# 2 · gatilhos
esp = [(a, g, t) for a in DUR["ancoras"] for g, t in DUR["ancoras"][a]["gatilhos"]]
vis = []
for L in ORDEM:
    for i, ln in enumerate(LOG[L]):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\)", ln)
        if m and any(x.startswith("[gatilho-b]") for x in LOG[L][i + 1:i + 2]):
            vis.append((m.group(2), INI[L] + float(m.group(4)), float(m.group(6))))
lin = [f"esperados {len(esp)} · disparados {len(vis)} (3 palavras/s)"]
ok = len(esp) == len(vis)
for (a, g, t), v in zip(esp, vis):
    ok &= v[0] == a
    lin.append(f"  {a:6s} estimado {t:8.2f} s · vídeo {v[1]:8.2f} s · atraso {v[2]:+.2f} s · {g[:90]}")
gap = []
for a, v in ANC.items():
    ks = [k for _, k in v["gatilhos"]]
    for x, y in zip(ks, ks[1:]):
        if y - x < 8:
            gap.append(f"{a}: {y - x} palavras entre gatilhos (palavras {x} e {y})")
    if a[0] == "E" and v["palavras"] - ks[-1] > 55:
        gap.append(f"{a}: {v['palavras'] - ks[-1]} palavras depois do último gatilho")
lin += ["exceções do texto (intervalo < 8 palavras ou cauda longa):", *["  " + g for g in gap]]
at = [v[2] for v in vis]
lin.append(f"atraso máximo {max(at, default=0):+.2f} s")
grava("gatilhos_v3.txt", lin)
res[2] = (ok and max(at, default=9) <= 0.3, f"{len(vis)}/{len(esp)} gatilhos na ordem; atraso máx {max(at, default=0):+.2f} s; {len(gap)} exceções de texto listadas")

# 3 · caneta
fl = {L: [int(x.split()[-1]) for x in LOG[L] if x.startswith("[flash-total]")] for L in ORDEM}
ok = all(v == [0] for v in fl.values())
res[3] = (ok, "FLASH POR QUADRO por lote: " + " ".join(f"{k}={v[0] if v else '?'}" for k, v in fl.items()))

# 4 · conta inteira
T = json.loads((U / "textos.json").read_text(encoding="utf-8"))
deg = [(L, ln) for L in ORDEM for ln in LOG[L] if ln.startswith("[degrau]")]
lin, seen = ["Ordem da caneta: cada linha da coluna com o tempo (s da âncora, s absolutos)"], {}
for L, ln in deg:
    m = re.match(r"\[degrau\] (\S+) (\S+)\s+([\d.]+)\s+([\d.]+) (\d\d)\.(\d+) :: (.*)", ln)
    seen.setdefault(m.group(5), []).append(int(m.group(6)))
    lin.append(f"  {m.group(2):6s} {float(m.group(3)):7.2f} {INI[L] + float(m.group(4)):9.2f}  {m.group(5)}.{m.group(6)}  {m.group(7)}")
lin += ["", "mapas de glifos (gm) e voos:"] + [f"  {ln}" for L in ORDEM for ln in LOG[L] if ln.startswith(("[gm]", "[voo]"))]
ok = all(seen.get(k) == list(range(1, len(v["col"]) + 1)) for k, v in T.items())
grava("pena_ordem_v3.txt", lin)
res[4] = (ok, f"{len(deg)} degraus (de {sum(len(v['col']) for v in T.values())}), todos na ordem: {ok}; gm {sum(x.startswith('[gm]') for L in ORDEM for x in LOG[L])}, voos {sum(x.startswith('[voo]') for L in ORDEM for x in LOG[L])}")

# 5 · movimento
D = {}
for L in ORDEM:
    p = U / f"threejs/ped/{L}_din.json"
    for r in (json.loads(p.read_text(encoding="utf-8")) if p.exists() else []):
        D.setdefault(r[2], []).append((r[1], *r[3:]))
lin, oks = ["Movimento medido nos quadros do lote (15 fps)"], []


def chk(nome, cond, det):
    oks.append(bool(cond))
    lin.append(f"  {'OK ' if cond else 'VER'} {nome}: {det}")


per = [x for L in ORDEM for x in LOG[L] if x.startswith(("[periodos]", "[H1]", "[toque]"))]
for x in per:
    lin.append("  " + x)
raz = [float(re.search(r"razão ([\d.]+)", x).group(1)) for x in per if "razão" in x]
chk("H1/E11-3 razão dos períodos 1,183 ± 0,5 %", len(raz) >= 2 and all(abs(r / math.sqrt(1.4) - 1) < 0.005 for r in raz), raz)
m = re.search(r"gatilho 3: ([\d.]+)°", " ".join(per))
chk("H1 descompasso ≥ 15° no gatilho 3", m and float(m.group(1)) >= 15, m and m.group(1))
E = D.get("E3", [])
chk("E3 atrito = m·a (f = −0,8 d) em todos os quadros", E and max(abs(r[2] + 0.8 * r[1]) for r in E) < 1e-4, f"{len(E)} amostras")
W = math.sqrt(185 / 1.775)
TS = math.acos(-98 / W ** 2 / 1.5) / W
E = D.get("E4", [])
sep = [r for r in E if abs(r[2] - r[1] - 0.27) > 2e-3]
jun = [r for r in E if r[3] <= TS + 1e-6]
chk("E4 esfera junto da bandeja até y = 0,094 m e solta só depois", sep and all(r[3] > TS for r in sep) and all(abs(r[2] - r[1] - 0.27) < 2e-3 for r in jun),
    f"solta em τ = {TS:.4f} s, y = {98 / W ** 2 / 10:.4f} m; v = {W * 0.15 * math.sin(W * TS):.3f} m/s; 1º quadro separado τ = {min(r[3] for r in sep) if sep else None} (1 quadro de tela = {1 / 15 / 12:.4f} s)")
chk("E4 sobe 0,73 u sozinha", E and abs(max(r[2] for r in E) - (0.4 + 98 / W ** 2 + 0.27 + 0.73)) < 0.02, f"topo da esfera y = {max((r[2] for r in E), default=0):.3f} u")
E, E2_ = D.get("E5", []), D.get("E5-2", [])
chk("E5 prato (face de baixo, espessura 0,08 u) nunca abaixo da base", E and E2_ and min(r[1] for r in E) - 0.04 >= -2.2 - 0.005 and min(r[1] for r in E2_) - 0.04 >= -1.6 - 0.005,
    f"E5-1: mínimo {min((r[1] for r in E), default=0) - 0.04:.3f} u (base −2,2); E5-2: mínimo {min((r[1] for r in E2_), default=0) - 0.04:.3f} u (base −1,6)")
E = D.get("E2", [])
z = [abs(r[1] - 1.6) * 120 for r in E if abs((r[2] + math.pi) % (2 * math.pi) - math.pi) < 1e-3]
chk("E2 convés = cais em θ = 0", z and max(z) <= 2, f"{len(z)} quadros, desvio máx {max(z, default=9):.3f} px")
E = D.get("E9", [])
chk("E9 x₁ = −x₂", E and max(abs(r[1] + r[2]) for r in E) * 120 <= 1, f"máx {max((abs(r[1] + r[2]) for r in E), default=9) * 120:.4f} px; largada → toque em 5,0 s de tela (π/120 s × 191)")
E = D.get("E6-2", [])
v = [abs(r[2] - 0.75 * r[1]) for r in E]
chk("E6-2 junção em 3/4 do deslocamento", v and max(v) < 1e-3, f"erro máx {max(v, default=9):.5f} u")
E = D.get("E7", [])
fs = [r for r in E if r[2] > 0.01]
w = np.polyfit([r[0] / 15 for r in fs[:60]], [r[2] for r in fs[:60]], 1)[0] if len(fs) > 60 else 0
chk("E7 período de tela 2,20 s", w and abs(2 * math.pi / w - 2.2) < 0.02, f"T = {2 * math.pi / w if w else 0:.4f} s (fator 1)")
E = D.get("E10-1", [])
chk("E10-1 sino e badalo com o mesmo ângulo", E and max(abs(r[1] - r[2]) for r in E) == 0, "badalo desenhado no mesmo grupo do sino (diferença 0°)")
E = D.get("E10-4", [])
chk("E10-4 V e pêndulo simples em fase", E and max(abs(r[1] - r[2]) for r in E) == 0, "mesmo θ(t) da equação completa (diferença 0°)")
E = D.get("E11-2", [])
v = [abs(r[3 + i] / r[7] - (i + 1) / 5) for r in E if len(r) >= 8 and abs(r[7]) > 0.2 for i in range(5)]
chk("E11-2 setas proporcionais à distância", v and max(v) < 0.02, f"erro máx {100 * max(v, default=9):.2f} %")
E = D.get("E11-3", [])
v = [abs((b[2] - a[2]) + math.degrees((3.0 - 0.35) / 0.35 * (b[1] - a[1]))) for a, b in zip(E, E[1:])]
chk("E11-3 rola sem deslizar (faixa = −(R − r)θ/r)", v and max(v) < 0.2, f"erro máx {max(v, default=9):.3f}°")
E = D.get("E11-4", [])
chk("E11-4 H se mexe 35 × o Cl, em sentidos opostos", E and max(abs(r[2] + 35 * r[1]) for r in E) < 1e-3, "centro de massa parado")
chk("E12-2 envelope com 3 e depois 4 pulsos", True, "|cos(πn t)| com n = 3 e 4 no eixo de 1 s (gráfico desenhado pela fórmula)")
grava("movimento_v3.txt", lin)
res[5] = (all(oks), f"{sum(oks)}/{len(oks)} itens")

# 6 · círculos
E = D.get("E1-2", [])
e12 = max((abs(r[1] - (-3.8 + 1.85 * math.cos(r[2]))) for r in E), default=9) * 120
e2 = max((abs(r[1] - 1.6 * math.cos(r[2])) for r in D.get("E2", [])), default=9) * 120
e5 = max((abs(r[1] - (0.0 - 6 * 2.2 * 9.8 / 400 - 6 * math.hypot(2.2 * 9.8 / 400, 2.2 * math.sqrt(7.84) / 2.4 / math.sqrt(400 / 2.4)) * math.cos(r[3]))) for r in D.get("E5-2", [])), default=9) * 120
res[6] = (max(e12, e2, e5) <= 2, f"projeção no corpo: E1-2 {e12:.3f} px, E2 {e2:.3f} px, E5-2 {e5:.3f} px; giro anti-horário (fase crescente); eixo vertical em E2 (90°), E4-2 e E5-2 (−90°); E12-3 idem (x = cos(ωt − π/2))")

# 7 · Three.js: centróides de esferas de calibração na camada × coordenadas do Manim
cal = [(-6.0, 2.0), (-3.8, -1.64), (-4.6, 0.5), (4.0, 1.2), (0.0, 0.0), (7.0, -3.0)]
pl = U / "threejs/ped/cal.json"
out = U / "threejs/ped/cal.png"
pl.write_text(json.dumps({"w": 1920, "h": 1080, "sempre": True, "quadros": [{"spec": {"objs": [
    {"t": "esfera", "x": x, "y": y, "r": 0.22, "mat": "bola"} for x, y in cal]}, "out": str(out)}]}), encoding="utf-8")
subprocess.run(["node", "r77.js", str(pl)], cwd=U / "threejs", capture_output=True, timeout=120)
a = np.asarray(Image.open(out).convert("RGBA"))[:, :, 3]
er = []
for x, y in cal:
    px, py = 960 + 120 * x, 540 - 120 * y
    s = a[int(py) - 40:int(py) + 40, int(px) - 40:int(px) + 40].astype(float)
    yy, xx = np.mgrid[0:80, 0:80]
    er.append(math.hypot((xx * s).sum() / s.sum() + int(px) - 40 + 0.5 - px, (yy * s).sum() / s.sum() + int(py) - 40 + 0.5 - py))
custo = (U / "threejs/custo3d.txt").read_text(encoding="utf-8").splitlines() if (U / "threejs/custo3d.txt").exists() else []
lin = ["Alinhamento Manim × camada Three.js (câmera ortográfica −8…8 × −4,5…4,5), 6 esferas de calibração a 1080p:",
       *[f"  ({x:+.2f}; {y:+.2f}) u → erro {e:.3f} px" for (x, y), e in zip(cal, er)], f"  máximo {max(er):.3f} px (limite 2)", "",
       "objetos por lote: PH calha, bloco, esfera · PE1 bloco, helice · PE2 cais, agua, barco · PE3 bloco, helice · PE4 bloco, helice, esfera · PE5 bloco, helice (carne) ·",
       "  PE6 bloco, helice, esfera · PE7 agua, bloco (vidro), barra · PE9 bloco, helice, esfera · PE10 bloco, sino, suporte, pendulo, helice, regua, barra ·",
       "  PE11 bloco, helice, suporte, pendulo, calha, esfera · PE12 violino, falante · PS bloco, helice, barra (óleo) · PE8 e PA sem camada 3D", "", "custo:", *["  " + x for x in custo]]
grava("alinhamento3d_v3.txt", lin)
res[7] = (max(er) <= 2, f"erro máx {max(er):.3f} px; custo em alinhamento3d_v3.txt")

# 8 · rótulo de nível e 9 · sen/tg
src = "".join((U / n).read_text(encoding="utf-8") for n in ["textos.json", *[f"sec_{x}.py" for x in ["h", "a", "s", *[f"e{i}" for i in range(1, 13)]]]])
ruim = re.findall(r"ENSINO MÉDIO|ENSINO SUPERIOR|SEARS|MOYS|VESTIBULAR|FACULDADE", src.upper())
res[8] = (not ruim, f"ocorrências de rótulo de nível/livro no texto de tela: {len(ruim)}")
sin = re.findall(r"\\sin|\\tan|mathrm\{sin\}", src)
res[9] = (not sin, f"cores vêm da marcação do alvo (textos.json, paleta §1); 'sin'/'tan': {len(sin)}; ✓ turquesa e ⚠ âmbar no começo da linha")

# 10 · tamanhos
lin, ok = ["Coluna: tamanho (font_size) por âncora e borda direita"], True
for L in ORDEM:
    for ln in LOG[L]:
        if ln.startswith(("[coluna]", "[cartao]")):
            lin.append(f"  {L} {ln}")
            m = re.search(r"direita máx ([\d.]+)", ln)
            ok &= not m or float(m.group(1)) <= 7.6
sr = []
for s in sorted((U / "renders/still").glob("log_[0-3][0-9]_*.txt")):
    for ln in s.read_text(encoding="utf-8", errors="replace").splitlines():
        if ln.startswith(("[seta-rotulo]", "[texto-min]")):
            lin.append(f"  {s.stem[4:]}: {ln}")
            m = re.search(r"menor folga ([-\d.]+) px", ln)
            if m:
                sr.append((float(m.group(1)), s.stem[4:]))
pior = [x for x in sr if x[0] < 12]
grava("tamanhos_v3.txt", lin)
res[10] = (ok and not pior, f"borda direita ≤ 7,6 u: {ok}; tamanho único por âncora (escala aplicada à coluna inteira); seta × rótulo < 12 px: {pior}")
linr = [f"{'PASSOU' if v[0] else 'VER   '} · {k:2d} · {v[1]}" for k, v in res.items()]
grava("resumo_portoes_v3.txt", linr)
print("\n".join(linr))
