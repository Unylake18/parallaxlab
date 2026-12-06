"""yt_0077 · stills 1920×1080 nativos no instante de cada `self.marca` (lido dos logs dos lotes) + comparação lado a lado com o alvo v2.
Saídas: renders/still/<marca>.png, renders/v4/qa/comparacao/NN_<cena>.jpg, prancha_alvos.jpg e alvos_medidas_v4.txt.
uso: python gera_comparacao.py [--sem-stills]"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
ALV = U / "referencia" / "quadros_alvo_v2"
Q = U / "renders" / "v4" / "qa"
CMP = Q / "comparacao"
CMP.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", *[f"PE{i}" for i in range(1, 13)], "PS"]
FUNDO = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)


def marcas():
    out = []
    for l in ORDEM:
        for ln in ((U / f"log_seco_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines() if (U / f"log_seco_{l}.txt").exists() else []):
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
    v4 = U / "referencia" / "final" / "quadros_alvo_v4" / f"{nome}.jpg"
    if v4.exists():
        return v4
    v3 = U / "referencia" / "v3" / "quadros_alvo_v3" / f"{nome}.jpg"
    return v3 if v3.exists() else ALV / f"{nome}.jpg"


def tinta(a):
    return np.abs(a.astype(int) - FUNDO).max(2) > 40


def caixa(m, x0, x1, y0=150, y1=972):
    sub = m[y0:y1, x0:x1]
    ys, xs = np.nonzero(sub)
    if len(xs) < 50:
        return None
    return (x0 + xs.min(), y0 + ys.min(), x0 + xs.max(), y0 + ys.max())


def main():
    ms = [m for m in marcas() if not [a for a in sys.argv[1:] if a[0] == "P" or a[:2].isdigit()] or m[0] in sys.argv or m[1][:2] in sys.argv]
    if "--sem-stills" not in sys.argv:
        def roda(x):
            l, n, t = x
            r = subprocess.run(["bash", "./still.sh", l, f"{t:.3f}", n], cwd=U, capture_output=True, text=True)
            return r.stdout.strip()
        with ThreadPoolExecutor(2) as ex:
            for r in ex.map(roda, ms):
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
    (Q / "alvos_medidas_v4.txt").write_text(
        "Comparação still × alvo (v3 nos 13 refeitos, v2 nos demais) (caixas da tinta fora do fundo; fontes e traço diferem, então as bordas são indicativas;\n"
        "a conferência principal é visual, lado a lado, em renders/v4/qa/comparacao/)\n\n" + "\n".join(med) + "\n", encoding="utf-8")
    w, h, cols = 960, 280, 2
    rows = (len(thumbs) + cols - 1) // cols
    pr = Image.new("RGB", (cols * w, rows * h), (6, 6, 6))
    for i, (n, im) in enumerate(thumbs):
        pr.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    pr.save(Q / "prancha_alvos.jpg", quality=86)
    print(f"[comparacao] {len(thumbs)} pares; prancha {pr.size}")


if __name__ == "__main__":
    main()
