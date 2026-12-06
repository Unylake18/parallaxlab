"""yt_0080 final · Q-TROCA-TEXTO: nenhuma troca de texto mostra o antigo e o novo ao mesmo tempo (título do canto, por pixel no preview).
Para cada [canto] com título anterior: máscara do texto antigo (quadro antes da troca) e do novo (quadro depois); em cada quadro da janela mede a fração
de cada máscara (exclusiva) ainda/já acesa. Falha se ambas > 12 % no mesmo quadro. Prancha troca_texto_v5.jpg: 3 quadros por troca (antes, meio, depois).
Saída: renders/v5/qa/troca_texto_v5.txt e troca_texto_v5.jpg."""
import json
import re
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
R = U / "renders" / "v5"
Q = R / "qa"
ini = json.loads((R / "lotes_v5.json").read_text(encoding="utf-8"))["inicio"]
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
eventos = []
for l in ORDEM:
    for ln in (U / f"log_seco_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[canto\] (\S+) (\S+) ([\d.]+) (.*)", ln)
        if m:
            eventos.append((l, m.group(2), ini[l] / 15 + float(m.group(3)), m.group(4)))
c = av.open(str(R / "yt_0080_preview_v5_540p15.mp4"))
need = {}
for _, _, t, _ in eventos:
    for k in range(int((t - 1.2) * 15), int((t + 0.5) * 15) + 1):
        need[k] = None
fr = {}
for i, f in enumerate(c.decode(video=0)):
    if i in need:
        fr[i] = np.asarray(f.to_image().convert("L"), dtype=float)
    if i > max(need):
        break
Y0, Y1, X0, X1 = 33, 58, 15, 500
lin, falhas, prancha = [], 0, []
for n, (l, a, t, nome) in enumerate(eventos):
    k_fim = round(t * 15)
    g = lambda k: fr[k][Y0:Y1, X0:X1]       # noqa: E731
    antes = g(max(min(fr), k_fim - 18))
    depois = g(k_fim + 3)
    bg = np.median(depois)
    old, new = antes > bg + 60, depois > bg + 60
    if old.sum() < 40 or new.sum() < 40:
        lin.append(f"{n:2d} {l} {a} t={t:7.2f} '{nome[:30]}': primeiro título ou sem máscara (sem troca)")
        continue
    ex_old, ex_new = old & ~new, new & ~old
    pior = 0.0
    for k in range(k_fim - 18, k_fim + 4):
        if k not in fr:
            continue
        x = g(k)
        po = (x[ex_old] > bg + 60).mean() if ex_old.sum() else 0.0
        pn = (x[ex_new] > bg + 60).mean() if ex_new.sum() else 0.0
        pior = max(pior, min(po, pn))
        if 'DBG' in __import__('os').environ and a == 'B3-3':
            print(k - k_fim, round(po, 2), round(pn, 2))
    ok = pior <= 0.12
    falhas += 0 if ok else 1
    lin.append(f"{n:2d} {l} {a} t={t:7.2f} '{nome[:30]}': pior coexistência antigo×novo {pior * 100:4.1f} %  {'OK' if ok else 'FALHA'}")
    ks = [k_fim - 18, k_fim - 8, k_fim + 3]
    prancha.append((f"{a} {nome[:24]}", [Image.fromarray(fr[k].astype("uint8")[0:90, 0:540]).convert("RGB") for k in ks]))
saida = [f"Q-TROCA-TEXTO · {len(eventos)} títulos, {falhas} falhas (coexistência > 12 %)"] + lin
(Q / "troca_texto_v5.txt").write_text("\n".join(saida) + "\n", encoding="utf-8")
if prancha:
    W, H = 540, 90
    im = Image.new("RGB", (W * 3, (H + 14) * len(prancha)), (10, 20, 30))
    d = ImageDraw.Draw(im)
    for j, (nm, tri) in enumerate(prancha):
        d.text((4, j * (H + 14) + 1), nm, fill=(200, 220, 255))
        for i, t_ in enumerate(tri):
            im.paste(t_, (i * W, j * (H + 14) + 14))
    im.save(Q / "troca_texto_v5.jpg", quality=88)
print("\n".join(saida))
