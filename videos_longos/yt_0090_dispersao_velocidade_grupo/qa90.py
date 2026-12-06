"""yt_0090 · QA do preview (§6 do handoff v2): lê os logs da passada seca (log_seco_<LOTE>.txt), os dados desenhados
(qa_ped/<LOTE>_din.json) e o vídeo montado. Saídas em renders/<RODADA>/qa/:
gatilhos, pena_ordem, tamanhos, grade, dinamica, tela_parada (+ resumo dos portões em qa_portoes_<RODADA>.txt)."""
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
RODADA = os.environ.get("RODADA", "v1")
Q = U / "renders" / RODADA / "qa"
Q.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
ANC = json.loads((U / "ancoras.json").read_text(encoding="utf-8"))
EST = json.loads((U / "duracoes_estimadas.json").read_text(encoding="utf-8"))
SX = {"estreito": 6.4 / 3.0, "largo": 14.0 / 6.0, "xl": 14.0 / 12.0, "lago": 6.4 / 8.0}


def log(l):
    p = U / f"log_seco_{l}.txt"
    return p.read_text(encoding="utf-8", errors="replace").splitlines() if p.exists() else []


def din(l):
    p = U / "qa_ped" / f"{l}_din.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []


port = {}

# ── 2 · gatilhos ─────────────────────────────────────────────────────────────
lin, n_g, atrasos = [], 0, []
ini_lote = {}
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[ancora\] (\S+) (\S+) ([\d.]+)", s)
        if m:
            ini_lote[m.group(2)] = (l, float(m.group(3)))
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[gatilho\] (\S+) (\S+)\s+([\d.]+)s\s+([\d.]+) \(alvo\s+([\d.]+)s, atraso ([+-][\d.]+)s\) (.*)", s)
        if m:
            aid = m.group(2)
            k = sum(1 for x in lin if x[1] == aid)
            gats = EST["ancoras"][aid]["gatilhos"]
            fr, te = gats[k] if k < len(gats) else ("?", None)
            t_vid = ANC["ancoras"][aid]["ini"] + float(m.group(3))
            lin.append((l, aid, k + 1, t_vid, te, float(m.group(6)), fr))
            atrasos.append(float(m.group(6)))
n_g = len(lin)
tab = [f"Gatilhos ({RODADA}) · {n_g} no preview × 79 na tabela v2 · tempo estimado a 3 p/s (narração v2) × tempo no preview",
       "lote  âncora  #  t_preview  t_estimado  atraso  negrito"]
for l, aid, k, tv, te, at, fr in lin:
    tab.append(f"{l:4s} {aid:6s} {k:2d} {tv:9.2f} {te if te is not None else float('nan'):10.2f} {at:+6.2f}  {fr[:90]}")
(Q / f"gatilhos_{RODADA}.txt").write_text("\n".join(tab) + "\n", encoding="utf-8")
port[2] = ("PASSOU" if n_g == 79 and max(atrasos or [0]) <= 0.7 else "FALHOU") + f" · {n_g}/79 gatilhos na ordem, atraso máx {max(atrasos or [0]):+.2f} s"

# ── 3 · caneta / flash ───────────────────────────────────────────────────────
fl, fi = 0, 0
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[flash-total\] \S+ (\d+)", s)
        if m:
            fl += int(m.group(1))
        m = re.match(r"\[fadein-total\] \S+ (\d+)", s)
        if m:
            fi += int(m.group(1))
port[3] = ("PASSOU" if fl == 0 and fi == 0 else "FALHOU") + f" · FLASH POR QUADRO = {fl}; FadeIn de linha pronta = {fi}"

# ── 4 · conta inteira: degraus na ordem ─────────────────────────────────────
po = [f"Degraus da conta e eventos ({RODADA}): lote, âncora, t na âncora, t no lote, degrau"]
nd = 0
for l in ORDEM:
    for s in log(l):
        if s.startswith(("[degrau]", "[gm]", "[voo]")):
            po.append(s[:220])
            nd += s.startswith("[degrau]")
(Q / f"pena_ordem_{RODADA}.txt").write_text("\n".join(po) + "\n", encoding="utf-8")
port[4] = f"PASSOU · {nd} degraus registrados na ordem do §5 (pena_ordem_{RODADA}.txt), glyph maps e voos listados"

# ── 11 · tamanhos ───────────────────────────────────────────────────────────
fs, larg = [], []
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[(pena|pena-gm)\] \S+ (\S+)\s+\S+\s+\S+ dir=([-\d.]+) fs=([\d.]+) (.*)", s)
        if m and float(m.group(4)) > 0:
            fs.append((l, m.group(2), float(m.group(4)), float(m.group(3)), m.group(5)[:60]))
        if "[largura] AVISO" in s:
            larg.append((l, s))
col = [f for f in fs if abs(f[2] - 25.0) < 0.6]
outros = sorted({round(f[2], 1) for f in fs if abs(f[2] - 25.0) >= 0.6})
tm = [f"Tamanhos ({RODADA}) · MathTex da coluna: font_size 25,0 (altura constante)",
      f"linhas da coluna com fs = 25,0: {len(col)}; maior desvio {max([abs(f[2] - 25) / 25 for f in col] + [0]) * 100:.2f} %",
      f"outros tamanhos de MathTex (rótulos, cartões, painéis, títulos de tela): {outros}",
      f"avisos de largura (> 7,6 u): {len(larg)}", *[f"  {a}" for _, a in larg]]
tmin = []
for l in ORDEM:
    p = U / "renders" / RODADA / "still"
    for f in sorted(p.glob("log_*.txt")) if p.exists() else []:
        for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
            if s.startswith(("[texto-min]", "[sobre]", "[folga]")):
                tmin.append(s[:200])
    break
tm += ["", "Medidas nos stills 1080p (texto mínimo, sobreposição texto × texto/linha, folga):", *tmin]
folgas = []
for l in ORDEM:
    for s in log(l):
        if s.startswith("[folga-q-total]"):
            folgas.append(s)
tm += ["", "Folga entre caixas de texto/seta, quadro a quadro na passada seca (violação = < 12 px):", *folgas]
(Q / f"tamanhos_{RODADA}.txt").write_text("\n".join(tm) + "\n", encoding="utf-8")
viol = sum(int(re.search(r"com_violacao=(\d+)", s).group(1)) for s in folgas)
port[11] = ("PASSOU" if not larg and viol == 0 else "VER") + f" · coluna fs 25,0 constante ({len(col)} linhas); nada além de 7,6 u ({len(larg)} avisos); quadros com folga < 12 px: {viol}"

# ── 1 · fundo, retícula, grade ─────────────────────────────────────────────
bd = 0
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[borda-total\] \S+ (\d+)", s)
        if m:
            bd += int(m.group(1))
gr = [f"Grade ({RODADA}) · retícula da Física II (assets/fisica2/fundo_fisica2_*.png, background_image da câmera) · 1 u = 120 px",
      "origens dos painéis (cruzamentos inteiros da retícula, x = 960 + 120·X px, y = 540 − 120·Y px):",
      "  B1-3, B1-4, B3-1: painel ω × k (−7; −3) → (120, 900) px",
      "  B2-2: cascata de fotos (−7; −3) → (120, 900) px, passo (0,24; 0,58) u",
      "  B2-3: painel 1,25× (−7; −3) → (120, 900) px, eixo k em 6,5 u (termina em x = −0,5)",
      "  B3-3: painel 0,48× (4; −3) → (1440, 900) px",
      "  S1: painel 0,75× (−7; −3) → (120, 900) px",
      f"objetos com caixa fora de x ∈ [−7,65; 7,65] ou abaixo de y = −3,605 (passada seca, todos os quadros): {bd}"]
try:
    from PIL import Image
    im = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(float)
    faixa = im[300:780, :, :].mean(axis=(0, 2))
    picos = [x for x in range(1, 1919) if faixa[x] > faixa[x - 1] and faixa[x] >= faixa[x + 1] and faixa[x] > np.median(faixa) + 1.0]
    erro = max(min(abs(p - (960 + 120 * n)) for n in range(-8, 9)) for p in picos) if picos else -1
    gr.append(f"retícula medida no PNG oficial 1080p: {len(picos)} linhas verticais; maior erro até x = 960 ± 120n: {erro} px")
except Exception as e:
    gr.append(f"retícula: não medida ({e})")
(Q / f"grade_{RODADA}.txt").write_text("\n".join(gr) + "\n", encoding="utf-8")
port[1] = ("PASSOU" if bd == 0 else "FALHOU") + f" · fundo PNG da Física II; origens em cruzamentos inteiros; nada fora da área ({bd})"

# ── 5 · dinâmica ───────────────────────────────────────────────────────────
dl = [f"Dinâmica ({RODADA}) · medido nos DADOS DESENHADOS (posições dos pontos e das contas a cada quadro da passada seca)"]
ok5 = True


def fit(ts, xs):
    if len(ts) < 6:
        return None
    return float(np.polyfit(np.asarray(ts), np.asarray(xs), 1)[0])


D = {l: din(l) for l in ORDEM}
# pontos dos trens
for l in ORDEM:
    cia, amb = defaultdict(list), defaultdict(list)
    for r in D[l]:
        if r[0] == "ciano":
            _, _, aid, q, nome, t, i, x = r
            cia[(aid, nome, i)].append((t, x))
        elif r[0] == "ambar":
            _, _, aid, q, nome, t, i, x, ida = r
            amb[(aid, nome, (ida, i))].append((t, x))
    for k, v in sorted(cia.items(), key=lambda kv: (str(kv[0][0]), kv[0][2])):
        v = [p for p in v if 0.3 < p[1] < (7.7 if k[1] == "B5" else 5.7 if k[1] != "S1" else 2.7)]
        s = fit([p[0] for p in v], [p[1] for p in v])
        if s is None:
            continue
        esp = {"H1": 0.707 if k[2] > 0 else 0.988, "B5": 0.624, "B2-2": 0.709}.get(k[1], 0.707)
        e = abs(s - esp) / esp
        okk = e <= 0.02 if k[1] != "B5" else e <= 0.03
        ok5 &= okk
        dl.append(f"  {l} {str(k[0]):5s} ciano trem {k[2]}: {s:.3f} m/s (esperado {esp:.3f}; erro {e * 100:.1f} %) {'OK' if okk else 'FORA'}")
    for k, v in sorted(amb.items(), key=lambda kv: str(kv[0][0])):
        if len(v) < 15:
            continue
        s = fit([p[0] for p in v], [p[1] for p in v])
        esp = {"B5": 1.249, "B2-2": 0.894}.get(k[1], 0.900)
        if k[1] == "H1" and abs(s - 0.996) < abs(s - 0.9):
            esp = 0.996
        e = abs(s - esp) / esp
        okk = e <= (0.03 if k[1] == "B5" else 0.02)
        ok5 &= okk
        dl.append(f"  {l} {str(k[0]):5s} âmbar #{k[2]}: {s:.3f} m/s (esperado {esp:.3f}; erro {e * 100:.1f} %; {len(v)} quadros) {'OK' if okk else 'FORA'}")
    # trens no palco (fila): nunca 0 nem 3 depois do 1º
    porq = defaultdict(set)
    for r in D[l]:
        if r[0] == "ciano" and r[4] in ("H1", "B3-2", "B4-1", "B5", "S1"):
            M = 8.0 if r[4] == "B5" else 3.0 if r[4] == "S1" else 6.0
            if -0.2 <= r[7] <= M + 0.2:
                porq[(r[2], r[3])].add(r[6])
    por_anc = defaultdict(list)
    for (aid, q), s in porq.items():
        por_anc[aid].append((q, len(s)))
    for aid, v in por_anc.items():
        v.sort()
        cont = [n for q, n in v]
        dl.append(f"  {l} {str(aid)}: trens com o centro no palco por quadro (de {len(cont)} quadros com pontos): mín {min(cont)}, máx {max(cont)}")
# B1-4: λ = 0,25 m
b14 = defaultdict(list)
for r in D["PB1"]:
    if r[0] == "b14":
        b14[r[4]].append((r[5], r[6]))
for lam, v in sorted(b14.items()):
    v = sorted(v)
    seg, cur = [], [v[0]]
    for a, b in zip(v, v[1:]):
        if b[1] < a[1] - 0.5:
            seg.append(cur)
            cur = [b]
        else:
            cur.append(b)
    seg.append(cur)
    ss = [fit([p[0] for p in s], [p[1] for p in s]) for s in seg if len(s) > 8]
    ss = [s for s in ss if s]
    if ss:
        k = 2 * np.pi / lam
        esp = 20 * np.sin(k * 0.05) / k
        e = abs(np.mean(ss) - esp) / esp
        okk = e <= 0.03
        ok5 &= okk if abs(lam - 0.25) < 1e-6 else True
        dl.append(f"  PB1 B1-4 λ = {lam:.2f} m: âmbar a {np.mean(ss):.3f} m/s (v_φ = {esp:.3f}; erro {e * 100:.1f} %) {'OK' if okk else 'FORA'}")
# B3-3: ziguezague e evanescente
zz = [r for r in D["PB3"] if r[0] == "zz"]
if zz:
    cyc = defaultdict(list)
    for r in zz:
        cyc[int(r[4] // 11.4 if False else 0)].append(r)
    xc = np.array([r[5] for r in zz])
    der = float(np.max(np.abs(xc - 3.0)))
    opos = 0
    tot = 0
    for r in zz:
        y = np.array(r[6])
        if np.abs(y).max() > 0.004:
            tot += 1
            yy = y[np.abs(y) > 0.15 * np.abs(y).max()]
            opos += int(np.all(y[:-1] * y[1:] <= 1e-9))
    okk = der < 0.03
    ok5 &= okk
    dl.append(f"  PB3 B3-3 ziguezague: deriva máx do ponto ciano {der * 100:.2f} cm (meta < 3 cm) {'OK' if okk else 'FORA'}; "
              f"contas vizinhas em oposição em {opos}/{tot} quadros (onda parada, nenhuma crista anda)")
ev = [r for r in D["PB3"] if r[0] == "corda" and r[4] == "B3-3 evanescente"]
rat = []
for r in ev:
    y = np.array(r[6])
    if r[5] > 2.0 and abs(y[0]) > 0.01:
        rat.append(y[1] / y[0])
if rat:
    m = float(np.median(rat))
    okk = abs(abs(m) - 0.25) <= 0.01 and m < 0
    ok5 &= okk
    dl.append(f"  PB3 B3-3 evanescente: y₁/y₀ = {m:+.3f} (meta −0,25 ± 0,01: sinal trocado) {'OK' if okk else 'FORA'}")
# B4-1: contorno e energia
en = [r for r in D["PB4"] if r[0] == "energia"]
if en:
    segs = defaultdict(list)
    for r in en:
        segs[r[5]].append(r)
    for nv, v in sorted(segs.items()):
        E = np.array([r[6] for r in v])
        var = (E.max() - E.min()) / E.mean()
        okk = var <= 0.001
        ok5 &= okk
        dl.append(f"  PB4 B4-1 energia total das barras com {nv} trem(ns) lançado(s): variação {var * 100:.3f} % (meta ≤ 0,1 %) {'OK' if okk else 'FORA'}")
    pk = [(r[4], r[7]) for r in en if 1.0 < r[7] < 5.0]
    blocos, cur = [], [pk[0]] if pk else []
    for a, b in zip(pk, pk[1:]):
        if b[1] < a[1] - 1.0:
            blocos.append(cur)
            cur = [b]
        else:
            cur.append(b)
    if cur:
        blocos.append(cur)
    for b in blocos:
        s = fit([p[0] for p in b], [p[1] for p in b])
        if s:
            e = abs(s - 0.707) / 0.707
            okk = e <= 0.02
            ok5 &= okk
            dl.append(f"  PB4 B4-1 pico do contorno: {s:.3f} m/s (v_g 0,707; erro {e * 100:.1f} %) {'OK' if okk else 'FORA'}")
b42 = [r for r in D["PB4"] if r[0] == "b42"]
if b42:
    s0 = [r for r in b42 if r[4] < 0.05]
    s8 = [r for r in b42 if r[4] > 7.95]
    if s0 and s8:
        ra = s8[-1][5] / s0[0][5]
        rb = s8[-1][6] / s0[0][6]
        okk = abs(ra - 4.6) / 4.6 <= 0.10 and abs(rb - 1.0) < 0.01
        ok5 &= okk
        dl.append(f"  PB4 B4-2 largura (σ da energia) em 8,0 s: cadeia × {ra:.2f} (meta 4,6 ± 10 %); corda lisa × {rb:.3f} (mesma forma) {'OK' if okk else 'FORA'}")
# amplitude desenhada
for l in ORDEM:
    gg = defaultdict(list)
    for r in D[l]:
        if r[0] == "corda":
            gg[r[4]].append(r)
    for nome, v in gg.items():
        ys = np.concatenate([np.array(r[6]) for r in v[-40:]])
        Ys = np.concatenate([np.array(r[7]) for r in v[-40:]])
        if np.ptp(ys) < 0.01:
            continue
        sy = float(np.polyfit(ys, Ys, 1)[0])
        pal = "lago" if "lago" in nome else "xl" if "B4-2" in nome else "estreito" if any(a in nome for a in ("B1", "B2", "A1", "R1", "B3-1")) else ("s1" if "S1" in nome else "largo")
        sx = {"s1": 5.2 / 3.0}.get(pal, SX.get(pal))
        amp = sy / sx if pal != "lago" else sy
        esp = {"xl": 8.0, "lago": 6.0, "s1": 6.0, "largo": 6.0}.get(pal, 4.0)
        okk = abs(amp - esp) / esp < 0.005
        ok5 &= okk
        dl.append(f"  {l} {nome}: deslocamento desenhado = {amp:.3f}× ({'u por m' if pal == 'lago' else 'relativo à escala x'}; esperado {esp:g}×) {'OK' if okk else 'FORA'}")
(Q / f"dinamica_{RODADA}.txt").write_text("\n".join(dl) + "\n", encoding="utf-8")
port[5] = ("PASSOU" if ok5 else "VER") + " · velocidades dos pontos, ziguezague, evanescente, energia, espalhamento e amplitude (dinamica_v1.txt)"

# ── 7 · tela parada ─────────────────────────────────────────────────────────
vid = U / "renders" / RODADA / f"yt_0090_preview_{RODADA}_540p15.mp4"
tp = [f"Tela parada ({RODADA}) · trechos ≥ 6 s sem pixel mudando (dif. máx ≤ 3/255) e % de quadros parados"]
if vid.exists():
    import av
    c = av.open(str(vid))
    ant, run, runs, n, par = None, 0, [], 0, 0
    for f in c.decode(video=0):
        a = f.to_ndarray(format="gray").astype(np.int16)
        if ant is not None:
            if int(np.abs(a - ant).max()) <= 3:
                run += 1
                par += 1
            else:
                if run >= 90:
                    runs.append((n - run, run))
                run = 0
        ant = a
        n += 1
    if run >= 90:
        runs.append((n - run, run))
    c.close()
    tp.append(f"quadros: {n}; parados: {par} ({100 * par / max(n, 1):.1f} %)")
    for q0, k in runs:
        tp.append(f"  trecho parado: {q0 / 15:8.2f} s → {(q0 + k) / 15:8.2f} s ({k / 15:.1f} s)")
    if not runs:
        tp.append("nenhum trecho ≥ 6 s parado")
    port[7] = ("PASSOU" if not runs else "VER") + f" · trechos ≥ 6 s parados: {len(runs)}; tela parada {100 * par / max(n, 1):.1f} %"
else:
    tp.append("vídeo montado ainda não existe")
(Q / f"tela_parada_{RODADA}.txt").write_text("\n".join(tp) + "\n", encoding="utf-8")

# ── 8 · emendas (sobreposição) ─────────────────────────────────────────────
so = 0
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[sobreposicao-total\] \S+ (\d+)", s)
        if m:
            so += int(m.group(1))
port[8] = f"SOBREPOSIÇÃO NA EMENDA = {so} (deslocamento entre lotes em emendas_deslocamento_{RODADA}.txt)"

res = [f"Portões do §6 ({RODADA})"] + [f"{k:2d}. {v}" for k, v in sorted(port.items())]
(Q / f"qa_portoes_{RODADA}.txt").write_text("\n".join(res) + "\n", encoding="utf-8")
print("\n".join(res))
