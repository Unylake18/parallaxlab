"""yt_0073 · stills 1920×1080 nativos no instante de cada `self.marca` (lido dos logs dos lotes) + comparação lado a lado com o alvo v1.
Saídas: renders/still/<marca>.png, renders/v3/qa/comparacao_v3/NN_<cena>.jpg, prancha_alvos.jpg e alvos_medidas_v1.txt.
uso: python gera_comparacao.py [--sem-stills]"""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

U = Path(__file__).resolve().parent
RODADA = "final"
ALV = U / "referencia" / "quadros_alvo_v3"
ALV2 = U / "referencia" / "quadros_alvo_v2"          # trailer (02_00–02_12) continua o do v2
Q = U / "renders" / RODADA / "qa"
CMP = Q / "comparacao_final"
CMP.mkdir(parents=True, exist_ok=True)
ORDEM = ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]
FUNDO = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_1920x1080.png").convert("RGB")).astype(int)


def marcas():
    out = []
    for l in ORDEM:
        for ln in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
            m = re.match(r"\[marca\] (\S+) ([\d.]+)", ln)
            if m and re.match(r"\d\d[a-z]?_", m.group(1)):
                t = float(m.group(2))
                if "vinheta" in m.group(1):
                    t -= 0.07                      # último quadro da vinheta, antes do corte seco
                out.append((l, m.group(1), round(t, 3)))
    return out


def alvo_de(nome):
    if "vinheta" in nome:
        return next(ALV2.glob(nome[:5] + "_*.jpg"))
    return ALV / f"{nome}.jpg"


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
        def roda(x):
            l, n, t = x
            r = subprocess.run(["bash", "./still.sh", l, f"{t:.3f}", n], cwd=U, capture_output=True, text=True)
            return r.stdout.strip()
        so = next((a.split("=", 1)[1].split(",") for a in sys.argv if a.startswith("--lotes=")), None)
        with ThreadPoolExecutor(2) as ex:
            for r in ex.map(roda, [m for m in ms if so is None or m[0] in so]):
                print(r, flush=True)
    med, thumbs = [], []
    for l, n, t in ms:
        st = U / "renders" / f"still_{RODADA}" / f"{n}.png"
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
    # par 34: a folha do trailer (02_00) × a folha montada com os 12 stills das vinhetas, na mesma grade 4 × 3
    vs = sorted((U / "renders" / f"still_{RODADA}").glob("02_[01][0-9]_vinheta.png"))
    if len(vs) == 12:
        fo = Image.new("RGB", (2560, 1080))
        for i, v in enumerate(vs):
            fo.paste(Image.open(v).convert("RGB").resize((640, 360)), ((i % 4) * 640, (i // 4) * 360))
        fst = U / "renders" / f"still_{RODADA}" / "02_00_folha_trailer.png"
        fo.save(fst)
        saida = CMP / "02_00_folha_trailer.jpg"
        subprocess.run([sys.executable, str(U / "compara.py"), str(fst), str(ALV2 / "02_00_folha_trailer.jpg"), str(saida), "PH folha das 12 vinhetas"], check=True)
        thumbs.append(("02_00_folha_trailer", Image.open(saida)))
        med.append("02_00_folha_trailer (PH): folha 4 × 3 dos 12 stills das vinhetas × folha do trailer (conferência visual)")
    thumbs = sorted(thumbs, key=lambda x: (x[0][:2], x[0][2:3] if x[0][2:3].isalpha() else "", x[0]))
    (Q / "alvos_medidas_final.txt").write_text(
        "Comparação still × alvo v3 (caixas da tinta fora do fundo; fontes e traço diferem, então as bordas são indicativas;\n"
        "a conferência principal é visual, lado a lado, em renders/v3/qa/comparacao_v3/)\n\n" + "\n".join(med) + "\n", encoding="utf-8")
    w, h, cols = 960, 280, 2
    rows = (len(thumbs) + cols - 1) // cols
    pr = Image.new("RGB", (cols * w, rows * h), (6, 6, 6))
    for i, (n, im) in enumerate(thumbs):
        pr.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    pr.save(Q / "prancha_final.jpg", quality=86)
    print(f"[comparacao] {len(thumbs)} pares; prancha {pr.size}")


if __name__ == "__main__":
    main()
