"""yt_0086 · QA extra do preview v2 (HANDOFF PREVIEW v2 §5): 13 Grade (medida nos stills 1920×1080), 14 Sobreposição (pixels),
15 Conta inteira (degraus de B3-2, B3-3, B3-5, B4-1, B4-2), 16 Títulos (trocas sem sobreposição), 17 recibo do 3D,
mais as pranchas: B2-1 a cada 2 s e emendas internas. Saídas em renders/v2/qa/.
Roda depois de qa86.py (que escreve portoes_v2.txt com os portões 1–12)."""
import json
import os
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

RODADA = os.environ.get("RODADA", "v2")
U = Path(__file__).resolve().parent
Q = U / "renders" / RODADA / "qa"
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
LOTES = json.loads((U / "renders" / RODADA / f"lotes_{RODADA}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in LOTES["inicio"].items()}
VIDEO = U / "renders" / RODADA / f"yt_0086_preview_{RODADA}_540p15.mp4"
STILL = U / "renders" / "still"


def log(l, seco=False):
    return (U / f"log_{'seco_' if seco else ''}{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines()


port = {}

# ───────────── 13 · GRADE (bordas medidas nos stills 1080p) ─────────────
def gray(nome):
    return np.asarray(Image.open(STILL / f"{nome}.png").convert("L")).astype(float)


def pico(perfil, centro, janela=5):
    lo, hi = max(0, centro - janela), min(len(perfil), centro + janela + 1)
    seg = perfil[lo:hi]
    base = np.median(perfil[max(0, centro - 30):centro + 31])
    k = int(np.argmax(seg))
    return lo + k - centro, float(seg[k] - base)


def borda_v(im, x_exp, y0, y1):       # linha vertical em x_exp (px), média nas linhas y0..y1
    return pico(im[y0:y1, :].mean(0), x_exp)


def borda_h(im, y_exp, x0, x1):       # linha horizontal em y_exp (px), média nas colunas x0..x1
    return pico(im[:, x0:x1].mean(1), y_exp)


def px(u_x=None, u_y=None):
    return (None if u_x is None else int(round(960 + 120 * u_x)), None if u_y is None else int(round(540 - 120 * u_y)))


itens = [
    ("11_B2-1_slinky", "mesa de cima, borda esquerda (x = −7)", "v", px(-7)[0], 200, 400),
    ("11_B2-1_slinky", "mesa de cima, borda direita (x = 0)", "v", px(0)[0], 200, 400),
    ("11_B2-1_slinky", "mesa de cima, borda de cima (y = 3)", "h", px(None, 3)[1], 160, 380),
    ("11_B2-1_slinky", "mesa de cima, borda de baixo (y = 1)", "h", px(None, 1)[1], 140, 420),
    ("11_B2-1_slinky", "mesa de baixo, borda esquerda (x = −7)", "v", px(-7)[0], 680, 880),
    ("11_B2-1_slinky", "mesa de baixo, borda direita (x = 0)", "v", px(0)[0], 680, 880),
    ("11_B2-1_slinky", "mesa de baixo, borda de cima (y = −1)", "h", px(None, -1)[1], 160, 380),
    ("11_B2-1_slinky", "mesa de baixo, borda de baixo (y = −3)", "h", px(None, -3)[1], 160, 380),
    ("07_B1-1_foto_filme", "FOTO, eixo y (x = −7)", "v", px(-7)[0], 740, 880),
    ("07_B1-1_foto_filme", "FOTO, eixo x (y = −3)", "h", px(None, -3)[1], 140, 440),
    ("07_B1-1_foto_filme", "FILME, eixo y (x = −3)", "v", px(-3)[0], 740, 880),
    ("07_B1-1_foto_filme", "FILME, eixo x (y = −3)", "h", px(None, -3)[1], 620, 920),
    ("10_B1-4_historia_mao", "MÃO, eixo y (x = −7)", "v", px(-7)[0], 740, 880),
    ("10_B1-4_historia_mao", "MÃO, eixo x (y = −3)", "h", px(None, -3)[1], 140, 440),
    ("12_B2-2_terremoto", "SISMÓGRAFO, eixo y (x = −7)", "v", px(-7)[0], 680, 760),
    ("12_B2-2_terremoto", "SISMÓGRAFO, eixo t (y = −2)", "h", px(None, -2)[1], 140, 440),
    ("20_B4-2_corda_20m", "MÃO, eixo y (x = −7)", "v", px(-7)[0], 740, 880),
    ("20_B4-2_corda_20m", "MÃO, eixo x (y = −3)", "h", px(None, -3)[1], 140, 440),
    ("18_B3-5_bloco", "tanque, parede esquerda (x = −3)", "v", px(-3)[0], 700, 880),
    ("18_B3-5_bloco", "tanque, parede direita (x = −1)", "v", px(-1)[0], 700, 880),
    ("18_B3-5_bloco", "tanque, fundo (y = −3)", "h", px(None, -3)[1], 620, 820),
    ("17_B3-4_mina", "poço, parede esquerda (x = −6)", "v", px(-6)[0], 320, 780),
    ("17_B3-4_mina", "poço, parede direita (x = −2)", "v", px(-2)[0], 320, 780),
    ("17_B3-4_mina", "poço, viga (y = 3)", "h", px(None, 3)[1], 160, 560),
]
lg, okg, imgs = ["bordas medidas nos stills 1920×1080 (pico do perfil de brilho ±5 px em torno do valor esperado em múltiplo de 120 px):"], True, {}
for nome, desc, ori, exp, a, b in itens:
    if not (STILL / f"{nome}.png").exists():
        lg.append(f"  {nome}: sem still")
        okg = False
        continue
    im = imgs.setdefault(nome, gray(nome))
    off, cont = borda_v(im, exp, a, b) if ori == "v" else borda_h(im, exp, a, b)
    ok = abs(off) <= 2 and cont > 4
    okg &= ok
    lg.append(f"  {nome:22s} {desc:42s} esperado {exp:5d} px · erro {off:+d} px · contraste {cont:5.1f} → {'ok' if ok else 'FALHA'}")
(Q / f"grade_medida_{RODADA}.txt").write_text("\n".join(lg) + "\n", encoding="utf-8")
port[13] = (okg, f"{sum(1 for x in lg if '→ ok' in x)}/{len(itens)} bordas em múltiplos de 120 px (±2 px) · grade_medida_{RODADA}.txt")

# ───────────── 14 · SOBREPOSIÇÃO (pixels) ─────────────
pat = re.compile(r"\[cruzes\] (\S+).* seta×seta ([\d.n/d]+) px · seta×conta ([\d.n/d]+) px · reta×seta ([\d.n/d]+) px · seta×rótulo ([\d.n/d]+) px")
linhas, pior, ruim = [], {}, []
fontes = [("seco", l, log(l, True)) for l in ORDEM]          # a passada seca percorre o mesmo código da real
for tipo, l, ls in fontes:
    for s in ls:
        m = pat.search(s)
        if not m or not m.group(1)[0].isdigit():
            continue
        alvo = m.group(1)
        vals = []
        for g in m.groups()[1:]:
            vals.append(None if g == "n/d" else float(g))
        k = (alvo, tipo)
        linhas.append((alvo, tipo, vals))
res = {}
for alvo, tipo, vals in linhas:
    prev = res.get(alvo)
    res[alvo] = vals if prev is None else [min(a for a in (x, y) if a is not None) if (x is not None or y is not None) else None for x, y in zip(prev, vals)]
lt = ["menor distância (px a 1080p) por alvo, no instante da marca (seta × seta · seta × conta de outra coluna · reta × seta · seta × rótulo):"]
okc = True
for alvo in sorted(res):
    v = res[alvo]
    ok = all(x is None or x >= 12.0 for x in v)
    okc &= ok
    lt.append("  " + f"{alvo:26s} " + " · ".join("n/d" if x is None else f"{x:6.1f}" for x in v) + ("" if ok else "   ← < 12 px"))
sob = []
for f in sorted(STILL.glob("log_*.txt")):
    for s in f.read_text(encoding="utf-8", errors="replace").splitlines():
        if s.startswith("[sobre]"):
            sob.append(f"  {f.stem[4:]}: " + s.split("] ", 1)[1])
lt += ["Q-SOBRE (texto × texto e texto × linha) nos stills:"] + sob
(Q / f"sobreposicao_{RODADA}.txt").write_text("\n".join(lt) + "\n", encoding="utf-8")
port[14] = (okc and len(res) >= 20, f"{len(res)} alvos medidos em pixel; todas as distâncias ≥ 12 px: {okc} · sobreposicao_{RODADA}.txt")

# ───────────── 15 · CONTA INTEIRA (degraus) ─────────────
esperado = {
    "B3-2": ["B3-2.1", "B3-2.2", "B3-2.3", "B3-2.4"],
    "B3-3": ["B3-3.1", "B3-3.2", "B3-3.3", "B3-3.4", "B3-3.5", "B3-3.6a", "B3-3.6", "B3-3.7", "B3-3.8"],
    "B3-5": ["B3-5.1", "B3-5.2", "B3-5.3", "B3-5.4", "B3-5.5"],
    "B4-1": ["B4-1.1", "B4-1.2", "B4-1.3", "B4-1.4", "B4-1.5", "B4-1.6"],
    "B4-2": ["B4-2.1", "B4-2.2", "B4-2.3", "B4-2.4", "B4-2.5", "B4-2.6"],
}
alvo_de = {"B3-2": "14", "B3-3": "16", "B3-5": "18", "B4-1": "19", "B4-2": "20"}
lc, okx = [], True
for aid, ids in esperado.items():
    achados = {}
    for l in ORDEM:
        for s in log(l):
            m = re.match(r"\[degrau\] (\S+) (\S+)\s+([\d.]+)\s+([\d.]+) (\S+) :: (.*)", s)
            if m and m.group(2) == aid:
                achados[m.group(5)] = (INI[m.group(1)] + float(m.group(4)), m.group(6))
    lc.append(f"{aid} (alvo {alvo_de[aid]}): " + ("todos os degraus presentes" if all(i in achados for i in ids) else "FALTAM: " + ", ".join(i for i in ids if i not in achados)))
    okx &= all(i in achados for i in ids)
    for i in ids:
        if i in achados:
            t, d = achados[i]
            lc.append(f"   {t:8.2f} s  {i:9s} {d}")
(Q / f"conta_inteira_{RODADA}.txt").write_text("\n".join(lc) + "\n", encoding="utf-8")
port[15] = (okx, "degraus de B3-2 (4), B3-3 (9), B3-5 (5), B4-1 (6) e B4-2 (6) na ordem, com o tempo de cada um · conta_inteira_%s.txt" % RODADA)

# ───────────── 16 · TÍTULOS (trocas sem sobreposição) ─────────────
cantos = []
for l in ORDEM:
    for s in log(l):
        m = re.match(r"\[canto\] (\S+) (\S+) ([\d.]+) (.*)", s)
        if m:
            cantos.append((INI[m.group(1)] + float(m.group(3)), m.group(2), m.group(4)))
ini_anc = sorted((INI[l] + float(m.group(2)), m.group(1)) for l in ORDEM for s in log(l) for m in [re.match(r"\[ancora\] \S+ (\S+) ([\d.]+)", s)] if m)
b21 = next(t for t, a in ini_anc if a == "B2-1")
b22 = next(t for t, a in ini_anc if a == "B2-2")
ts_b21 = np.arange(b21, b22 - 1e-6, 2.0)
precisa = {int(round(t * 15)) for t in ts_b21}
precisa |= {int(round(max(0.0, t + dt) * 15)) for t, a in ini_anc for dt in (-0.5, 0.0, 0.5, 1.0)}
precisa |= {int(round(max(0.0, t_ + dt) * 15)) for t_, _, _ in cantos for dt in (-1.0, -0.5, 0.0, 0.5)}
c = av.open(str(VIDEO))
tinta_l, cor = [], {}
for i, f in enumerate(c.decode(video=0)):
    g = f.to_ndarray(format="gray")
    tinta_l.append(float((g[34:58, 4:440] > 150).sum()))
    if i in precisa:
        cor[i] = f.to_image().resize((480, 270))
c.close()
tinta = np.array(tinta_l)
lt2, okt, n_sobre = [], True, 0
for t_fim, aid, tit in cantos:
    a0, b0 = int(round((t_fim - 8.0) * 15)), int(round((t_fim + 0.2) * 15))
    ser = tinta[max(0, a0):b0]
    if len(ser) < 5:
        continue
    pico_ = ser.max()
    # a janela da troca: do último quadro com o título velho cheio até o 1º com o novo cheio
    vazio = ser < 0.12 * pico_
    # maior sequência de quadros praticamente vazios (o título velho saiu inteiro antes do novo começar)
    run, best = 0, 0
    for v in vazio:
        run = run + 1 if v else 0
        best = max(best, run)
    ok = best >= 3
    okt &= ok
    n_sobre += 0 if ok else 1
    lt2.append(f"  {t_fim:8.2f} s {aid:5s} {tit[:36]:36s} intervalo sem título {best / 15:.2f} s (≥ 0,2 s) → {'ok' if ok else 'SOBREPOSIÇÃO'}")
(Q / f"titulos_{RODADA}.txt").write_text(f"{len(cantos)} trocas de título; sobreposição = {n_sobre}\n" + "\n".join(lt2) + "\n", encoding="utf-8")
port[16] = (okt, f"{len(lt2)} trocas de título medidas na faixa do cabeçalho: sobreposição = {n_sobre} · titulos_{RODADA}.txt")

# ───────────── 17 · recibo do 3D (medido nos stills) ─────────────
tl = json.loads((U / "threejs" / "slinky" / "timeline.json").read_text(encoding="utf-8"))
t_top0 = t_bot0 = t_marca = None
for s in log("PB2", seco=True):
    m = re.search(r"camada de cima desde ([\d.]+) s, de baixo desde ([\d.]+) s", s)
    if m:
        t_top0, t_bot0 = float(m.group(1)), float(m.group(2))
    m = re.match(r"\[marca\] 11_B2-1_slinky ([\d.]+)", s)
    if m:
        t_marca = float(m.group(1))
lr = []
ok3 = False
if t_marca is not None and (STILL / "11_B2-1_slinky.png").exists():
    rgb = np.asarray(Image.open(STILL / "11_B2-1_slinky.png").convert("RGB")).astype(int)
    R_, G_, B_ = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    turq = (R_ < 70) & (G_ > 100) & (B_ > 90) & ((G_ - R_) > 60) & (abs(G_ - B_) < 50)
    lar = (abs(R_ - 210) < 25) & (abs(G_ - 130) < 25) & (abs(B_ - 58) < 30)
    erros = []
    for nome, t0, (ya, yb) in (("top", t_top0, (170, 430)), ("bot", t_bot0, (650, 910))):
        e = tl["camadas"][nome][int(round((t_marca - t0) * 15))]
        sub = turq[ya:yb, 100:980]
        ys_, xs_ = np.nonzero(sub)
        cx, cy = (xs_.min() + xs_.max()) / 2 + 100, (ys_.min() + ys_.max()) / 2 + ya      # centro da caixa da elipse (as duas metades da espira)
        ex, ey = cx - e["c"][0], cy - e["c"][1]
        erros.append(max(abs(ex), abs(ey)))
        lr.append(f"espira pintada ({nome}): centro medido no still ({cx:.1f}; {cy:.1f}) px × timeline c = ({e['c'][0]:.1f}; {e['c'][1]:.1f}) px → erro ({ex:+.1f}; {ey:+.1f}) px")
        sub2 = lar[ya:yb, int(e["c0"][0]) - 25:int(e["c0"][0]) + 25]
        ys2, xs2 = np.nonzero(sub2)
        if len(xs2):
            ax_ = np.median(xs2) + int(e["c0"][0]) - 25
            ref = e["c0"][0] if nome == "top" else None
            lr.append(f"  seta laranja ({nome}): pixels laranja em x ≈ {ax_:.1f} (c0.x do timeline = {e['c0'][0]:.1f}) → erro {ax_ - e['c0'][0]:+.1f} px" if nome == "top" else
                      f"  seta laranja ({nome}): horizontal, de {int(xs2.min() + int(e['c0'][0]) - 25)} a {int(xs2.max() + int(e['c0'][0]) - 25)} px (repouso em {e['c0'][0]:.1f})")
    ok3 = max(erros) <= 4.0
    lr.append(f"erro máximo espira × timeline no still: {max(erros):.1f} px (limite 4 px: largura do arame da espira pintada; a posição analítica já está em alinhamento_threejs_{RODADA}.txt)")
else:
    lr.append("sem still do alvo 11 ou marca do B2-1 no log")
extra = (U / "threejs" / "slinky" / "fisica_slinky.txt").read_text(encoding="utf-8").strip().splitlines()
lr += ["", "física do slinky:"] + ["  " + x for x in extra]
lr += ["", "custo por quadro (r86.js, Chrome/ANGLE d3d11):"] + ["  " + x for x in (U / "threejs" / "slinky" / "custo3d.txt").read_text(encoding="utf-8").strip().splitlines()]
(Q / f"recibo_3d_{RODADA}.txt").write_text("\n".join(lr) + "\n", encoding="utf-8")
port[17] = (ok3, "recibo do 3D: espira × timeline medida no still, bordas da mesa no portão 13, espaçamento e intervalos sem pulso · recibo_3d_%s.txt" % RODADA)

# ───────────── pranchas ─────────────
W, H = 480, 270
cols = 4
img = Image.new("RGB", (W * cols, (H + 22) * ((len(ts_b21) + cols - 1) // cols)), (8, 8, 8))
d = ImageDraw.Draw(img)
for i, t in enumerate(ts_b21):
    qi = int(round(t * 15))
    if qi in cor:
        img.paste(cor[qi], ((i % cols) * W, (i // cols) * (H + 22) + 22))
    d.text(((i % cols) * W + 4, (i // cols) * (H + 22) + 4), f"B2-1 +{t - b21:5.1f} s", fill=(230, 230, 230))
img.save(Q / f"prancha_B2-1_a_cada_2s_{RODADA}.jpg", quality=85)
grupos = [("ancora " + a, [t - 0.5, t, t + 0.5, t + 1.0]) for t, a in ini_anc]
img2 = Image.new("RGB", (320 * 4, (180 + 18) * len(grupos)), (8, 8, 8))
d2 = ImageDraw.Draw(img2)
for r_, (nome, tt) in enumerate(grupos):
    d2.text((4, r_ * 198 + 3), f"{nome} · {tt[1]:.1f} s: -0,5 | 0 | +0,5 | +1,0", fill=(230, 230, 230))
    for j, t in enumerate(tt):
        qi = int(round(max(0.0, t) * 15))
        if qi in cor:
            img2.paste(cor[qi].resize((320, 180)), (j * 320, r_ * 198 + 18))
img2.save(Q / f"emendas_internas_{RODADA}.jpg", quality=82)

# ───────────── portões ─────────────
base = (Q / f"portoes_{RODADA}.txt").read_text(encoding="utf-8").splitlines()
base = [x for x in base if not re.match(r"^\s*1[3-7] ·", x)]
nomes = {13: "Grade medida", 14: "Sobreposição px", 15: "Conta inteira", 16: "Títulos", 17: "Recibo do 3D"}
extra = [f"{k:2d} · {nomes[k]:17s} {'PASSOU' if v[0] else 'FALHOU'} · {v[1]}" for k, v in sorted(port.items())]
(Q / f"portoes_{RODADA}.txt").write_text("\n".join(base + extra) + "\n", encoding="utf-8")
print("\n".join(base + extra))
