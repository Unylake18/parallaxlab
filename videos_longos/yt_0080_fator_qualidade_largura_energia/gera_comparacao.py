"""yt_0080 · stills 1920×1080 nativos no instante de cada `self.marca` (lido dos logs dos lotes) + comparação lado a lado com o alvo v1.
Saídas: renders/still/<marca>.png, renders/v1/qa/comparacao/NN_<cena>.jpg, prancha_alvos.jpg e alvos_medidas_v2.txt.
Uso: python gera_comparacao.py [--sem-stills] [LOTE ou NN ...]"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
ALV = U / "referencia" / "quadros_alvo_v1"
ALV2 = U / "referencia" / "v2" / "quadros_alvo_v2"
Q = U / "renders" / "v5" / "qa"
CMP = Q / "comparacao"
CMP.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PS"]
FUNDO = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)
FUNDO2 = np.asarray(Image.open(U / "fundo_sem_reticula_1920x1080.png").convert("RGB")).astype(int)


def marcas():
    out = []
    for l in ORDEM:
        p = U / f"log_seco_{l}.txt"
        if not p.exists():
            p = U / f"log_{l}.txt"
        if not p.exists():
            continue
        for ln in p.read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\[marca\] (\S+) ([\d.]+)", ln)
            if m and re.match(r"\d\d_", m.group(1)):
                out.append((l, m.group(1), round(float(m.group(2)), 3)))
    return out


def alvo_de(nome):
    if nome[:2] in ("21", "22", "23"):
        if nome[:2] == "21":
            return next(ALV2.glob("21_*_v2.jpg"))
        return next((U / "referencia" / "v3" / "quadros_alvo_v3").glob(nome[:2] + "_*_v3.jpg"))
    f = ALV / f"{nome}.jpg"
    if f.exists():
        return f
    return next(ALV.glob(nome[:3] + "*.jpg"))


def tinta(a):
    ai = a.astype(int)
    return np.minimum(np.abs(ai - FUNDO).max(2), np.abs(ai - FUNDO2).max(2)) > 40


def caixa(m, x0, x1, y0=150, y1=972):
    sub = m[y0:y1, x0:x1]
    ys, xs = np.nonzero(sub)
    if len(xs) < 50:
        return None
    return (x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()), y0 + int(ys.max()))


def main():
    filtros = [a for a in sys.argv[1:] if a != "--sem-stills"]
    ms = [m for m in marcas() if not filtros or m[0] in filtros or m[1][:2] in filtros]
    if "--sem-stills" not in sys.argv:
        def roda(x):
            l, n, t = x
            r = subprocess.run([sys.executable, str(U / "still.py"), l, f"{t:.3f}", n], cwd=U, capture_output=True, text=True)
            return (r.stdout + r.stderr).strip()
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
        ta_, tb_ = tinta(a), tinta(b)
        lin = [f"{n} ({l}, t = {t:.2f} s)"]
        for nome, x0, x1 in (("palco (x < 960 px)", 0, 960), ("coluna (x ≥ 960 px)", 960, 1920)):
            ca, cb = caixa(ta_, x0, x1), caixa(tb_, x0, x1)
            if ca and cb:
                d = [abs(p - q) / 120 for p, q in zip(ca, cb)]
                lin.append(
                    f"   {nome}: caixa still {ca} × alvo {cb}; desvio bordas (u) "
                    f"esq {d[0]:.2f} topo {d[1]:.2f} dir {d[2]:.2f} base {d[3]:.2f}"
                )
        abaixo = ta_[int(540 + 3.6 * 120):, :]
        lin.append(f"   tinta abaixo de y = −3,6 u: {int(abaixo.sum())} px")
        med.append("\n".join(lin))
        thumbs.append((n, Image.open(saida)))

    if not filtros:
        (Q / "alvos_medidas_v2.txt").write_text(
            "Comparação still × alvo v1 (caixas da tinta fora do fundo; conferência visual em renders/v1/qa/comparacao/)\n\n"
            + "\n".join(med) + "\n",
            encoding="utf-8",
        )
        w, h, cols = 960, 280, 2
        rows = (len(thumbs) + cols - 1) // cols
        pr = Image.new("RGB", (cols * w, rows * h), (6, 6, 6))
        for i, (_, im) in enumerate(thumbs):
            pr.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
        pr.save(Q / "prancha_alvos.jpg", quality=86)
        print(f"[comparacao] {len(thumbs)} pares; prancha {pr.size}")
    else:
        print(f"[comparacao] {len(thumbs)} pares gerados para {filtros}")


if __name__ == "__main__":
    main()
