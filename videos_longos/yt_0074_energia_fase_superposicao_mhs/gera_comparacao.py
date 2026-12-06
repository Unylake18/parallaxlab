"""yt_0074 · stills 1920×1080 nativos no instante de cada `self.marca` (lido dos logs dos lotes) + comparação lado a lado com o alvo v1.
Saídas: renders/still/<marca>.png, renders/v1/qa/comparacao/NN_<cena>.jpg, prancha_alvos.jpg e alvos_medidas_v1.txt.
uso: python gera_comparacao.py [--sem-stills]"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
import os
RODADA = os.environ.get("RODADA", "v1")
ALV = U / "referencia" / "quadros_alvo_v2"
Q = U / "renders" / RODADA / "qa"
CMP = Q / "comparacao"
CMP.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PS"]
SO = [a for a in sys.argv[1:] if a in ORDEM]
FUNDO = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)


def marcas():
    out = []
    for l in ORDEM:
        if not (U / f"log_{l}.txt").exists():
            continue
        for ln in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\[marca\] (\S+) ([\d.]+)", ln)
            if m and re.match(r"\d\d_", m.group(1)):
                t = float(m.group(2))
                if "vinheta" in m.group(1):
                    t -= 0.07                      # último quadro da vinheta, antes do corte seco
                out.append((l, m.group(1), round(t, 3)))
    return out


def alvo_de(nome):
    if "vinheta" in nome:
        return next(ALV.glob(nome[:5] + "_*.jpg"))
    return next(ALV.glob(nome[:3] + "*.jpg"))


def tinta(a):
    return np.abs(a.astype(int) - FUNDO).max(2) > 40


def caixa(m, x0, x1, y0=150, y1=972):
    sub = m[y0:y1, x0:x1]
    ys, xs = np.nonzero(sub)
    if len(xs) < 50:
        return None
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max())


def main():
    ms = marcas()
    if "--sem-stills" not in sys.argv:
        ms_st = [x for x in ms if not SO or x[0] in SO]
        def roda(x):
            l, n, t = x
            r = subprocess.run(["bash", "./still.sh", l, f"{t:.3f}", n], cwd=U, capture_output=True, text=True)
            return r.stdout.strip()
        with ThreadPoolExecutor(4) as ex:
            for r in ex.map(roda, ms_st):
                print(r, flush=True)
    med, thumbs = [], []
    for l, n, t in ms:
        st = U / "renders" / "still" / f"{n}.png"
        al = alvo_de(n)
        if not st.exists():
            med.append(f"{n}: SEM STILL")
            continue
        saida = CMP / f"{n}.jpg"
        subprocess.run([sys.executable, str(U / "compara.py"), str(st), str(al), str(saida), f"{l} t={t:.2f} s"], check=True)
        a = np.asarray(Image.open(st).convert("RGB").resize((1920, 1080)))
        b = np.asarray(Image.open(al).convert("RGB").resize((1920, 1080)))
        ta, tb = tinta(a), tinta(b)
        lin = [f"{n} ({l}, t = {t:.2f} s)"]
        for nome, x0, x1 in (("palco (x < 960 px)", 0, 960), ("coluna (x ≥ 960 px)", 960, 1920)):
            ca, cb = caixa(ta, x0, x1), caixa(tb, x0, x1)
            if ca and cb:
                d = [abs(p - q) / 120 for p, q in zip(ca, cb)]
                lin.append(f"   {nome}: caixa da tinta still {ca} × alvo {cb}; desvio das bordas (u) "
                           f"esq {d[0]:.2f} topo {d[1]:.2f} dir {d[2]:.2f} base {d[3]:.2f}")
        abaixo = ta[int(540 + 3.6 * 120):, :]
        lin.append(f"   tinta abaixo de y = −3,6 u: {int(abaixo.sum())} px")
        med.append("\n".join(lin))
        thumbs.append((n, Image.open(saida)))
    (Q / "alvos_medidas_v1.txt").write_text(
        "Comparação still × alvo v1 (caixas da tinta fora do fundo; fontes e traço diferem, então as bordas são indicativas;\n"
        "a conferência principal é visual, lado a lado, em renders/v1/qa/comparacao/)\n\n" + "\n".join(med) + "\n", encoding="utf-8")
    w, h, cols = 960, 280, 2
    rows = (len(thumbs) + cols - 1) // cols
    pr = Image.new("RGB", (cols * w, rows * h), (6, 6, 6))
    for i, (n, im) in enumerate(thumbs):
        pr.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    pr.save(Q / "prancha_alvos.jpg", quality=86)
    print(f"[comparacao] {len(thumbs)} pares; prancha {pr.size}")


if __name__ == "__main__":
    main()
