r"""yt_0077 · QA novo do handoff v3 (§5): Q-GRADE, Q-SETA-CORPO, Q-SOBRE (medidos em pixel nos stills 1080p, a partir de
renders/still/<marca>_geo.json + PNG da camada 3D) e Q-ARTEFATO (no preview montado). Saída: renders/v3/qa/qa_v3.txt."""
import json
import math
from pathlib import Path

import av
import numpy as np
from PIL import Image
from scipy import ndimage as nd

U = Path(__file__).resolve().parent
Q = U / "renders/v3/qa"
Q.mkdir(parents=True, exist_ok=True)
NOVOS = ["01_H1_bolinha_rola", "04_E1-1_lendo_equacao", "05_E1-2_instante", "06_E2_barco", "07_E3_bloquinho", "08_E4-1_esfera_onde",
         "09_E4-2_esfera_quando", "10_E5-1_queda_colisao", "11_E5-2_novo_equilibrio", "13_E6-2_serie_cortada", "19_E10-1_sino",
         "21_E10-3_regua", "23_E11-1_atalho"]
TODOS = sorted(p.name[:-9] for p in (U / "renders/still").glob("*_geo.json"))
lin, res = [], {}


def carrega(nome):
    g = json.loads((U / "renders/still" / f"{nome}_geo.json").read_text(encoding="utf-8"))
    corpo = np.zeros((1080, 1920), bool)
    if g["png3d"] and Path(g["png3d"]).exists():
        corpo = np.asarray(Image.open(g["png3d"]).convert("RGBA"))[:, :, 3] > 100
    return g, corpo


def borda(mask):
    return mask ^ nd.binary_erosion(mask, iterations=1)


# ── Q-GRADE ─────────────────────────────────────────────────────────────────────────────────────────────
lin.append("Q-GRADE · cantos de parede/piso/teto/suporte (objetos 3D estruturais) e centros de círculo, em múltiplos de 0,5 u (60 px) ± 1 px")
fal = 0
for n in NOVOS:
    g, _ = carrega(n)
    itens = []
    for o in g["objs3d"]:
        if o.get("t") == "bloco" and o.get("mat") in (None, "acoesc", "madeira"):
            x, y, w, h = o["x"], o["y"], o["w"], o["h"]
            if h >= w:          # parede: base e face
                itens += [("parede base y", y - h / 2), ("parede x", x + w / 2 if x < -6 else x - w / 2)]
            else:               # piso / teto / base: topo e começo
                itens += [("piso/teto y", y + h / 2 if y < 0 else y - h / 2)]
        elif o.get("t") == "suporte":
            itens += [("suporte y", o["y"]), ("suporte x", o["x"])]
    for c in g["contornos"]:
        if c["tipo"] == "Circle" and c["raio_px"] > 60:
            itens += [("círculo cx", (c["centro"][0] - 960) / 120), ("círculo cy", (540 - c["centro"][1]) / 120)]
    ruins = [(k, v) for k, v in itens if abs(v * 120 - round(v * 2) * 60) > 1.0]
    fal += len(ruins)
    lin.append(f"  {n}: {len(itens)} medidas; fora da grade: " + (", ".join(f"{k} = {v:+.3f} u" for k, v in ruins) or "nenhuma"))
res["Q-GRADE"] = (fal == 0, f"{fal} medidas fora da grade nos 13 alvos novos")

# ── Q-SETA-CORPO e Q-SOBRE (todos os stills) ───────────────────────────────────────────────────────────────
lin.append("\nQ-SETA-CORPO · distância (px a 1080p) da cauda de cada seta ao corpo mais próximo (camada 3D ou contorno rosa); limite 42 px (0,35 u).")
lin.append("  excluídas: eixos (traço ≤ 2,7), ponteiros de círculo de referência (cauda no centro de um círculo) e fasores com cauda comum")
lin_s = ["\nQ-SOBRE · folga (px a 1080p) entre cada rótulo fora da coluna e a borda mais próxima de sólido 3D, contorno ou tracejado; limite 24 px"]
nset, nsob, ruins_s, ruins_o = 0, 0, [], []
for n in TODOS:
    g, corpo = carrega(n)
    cont = np.zeros_like(corpo)
    for c in g["contornos"]:
        cx, cy, r = c["centro"][0], c["centro"][1], c["raio_px"]
        yy, xx = np.ogrid[:1080, :1920]
        if c["tipo"] == "Circle":
            cont |= np.abs(np.hypot(xx - cx, yy - cy) - r) < 1.5
    alvo = corpo | nd.binary_fill_holes(cont)
    dt_c = nd.distance_transform_edt(~alvo) if alvo.any() else np.full(corpo.shape, 1e9)
    centros = [c["centro"] for c in g["contornos"] if c["tipo"] == "Circle" and c["raio_px"] > 60]
    caudas = [s["cauda"] for s in g["setas"]]
    for s in g["setas"]:
        tx, ty = s["cauda"]
        comp = math.hypot(s["ponta"][0] - tx, s["ponta"][1] - ty)
        if s["w"] <= 2.7 or any(math.hypot(tx - a, ty - b) < 5 for a, b in centros) or sum(math.hypot(tx - a, ty - b) < 5 for a, b in caudas) >= 2:
            continue
        if not (0 <= int(ty) < 1080 and 0 <= int(tx) < 1920):
            continue
        d = float(dt_c[int(ty), int(tx)])
        nset += 1
        if d > 42 or comp < 55:
            ruins_s.append(f"{n}: seta em ({tx:.0f}, {ty:.0f}) a {d:.0f} px do corpo, comprimento {comp / 120:.2f} u")
    # bordas para o Q-SOBRE
    bd = borda(corpo) | cont
    for tr in g["tracejados"]:
        for x, y in tr:
            if 0 <= int(y) < 1080 and 0 <= int(x) < 1920:
                bd[int(y), int(x)] = True
    if not bd.any():
        continue
    dt_b = nd.distance_transform_edt(~bd)
    for r in g["rotulos"]:
        x0, y1_, x1, y0_ = r["caixa"]          # caixa em px: (x min, y max px do ponto de baixo) …
        xa, xb_ = int(max(0, min(x0, x1))), int(min(1919, max(x0, x1)))
        ya, yb_ = int(max(0, min(y0_, y1_))), int(min(1079, max(y0_, y1_)))
        if xb_ <= xa or yb_ <= ya:
            continue
        folga = float(dt_b[ya:yb_ + 1, xa:xb_ + 1].min())
        nsob += 1
        if folga < 24:
            ruins_o.append((folga, f"{n}: '{r['txt']}' a {folga:.0f} px de uma borda"))
lin += [f"  {x}" for x in ruins_s] or ["  nenhuma falha"]
lin.append(f"  {nset} setas medidas; {len(ruins_s)} fora do limite")
res["Q-SETA-CORPO"] = (not ruins_s, f"{nset} setas medidas em {len(TODOS)} stills; {len(ruins_s)} fora (≤ 0,35 u do corpo, ≥ 0,5 u)")
lin += lin_s + [f"  {t}" for _, t in sorted(ruins_o)] + [f"  {nsob} rótulos medidos; {len(ruins_o)} abaixo de 24 px"]
res["Q-SOBRE"] = (not ruins_o, f"{nsob} rótulos medidos; {len(ruins_o)} com folga < 24 px (mínima {min([f for f, _ in ruins_o], default=99):.0f} px)")

# ── Q-ARTEFATO (preview montado, 540p) ─────────────────────────────────────────────────────────────────────
lin.append("\nQ-ARTEFATO · componentes isolados de tinta com área < 400 px² (1080p) no palco, nas janelas de limpeza")
lot = json.loads((U / "renders/v3/lotes_v3.json").read_text(encoding="utf-8"))
F1 = np.asarray(Image.open(U.parents[1] / "assets/fisica2/fundo_fisica2_960x540.png").convert("L")).astype(np.int16)
jan = {"PH → PA": lot["inicio"]["PA"], "PE11 → PE12": lot["inicio"]["PE12"]}
c = av.open(str(U / "renders/v3/yt_0077_preview_v3_540p15.mp4"))
frames = {}
alvo_q = {q for q0 in jan.values() for q in range(q0 - 22, q0 + 23)}
for i, f in enumerate(c.decode(video=0)):
    if i in alvo_q:
        frames[i] = f.to_ndarray(format="gray").astype(np.int16)
    if i > max(alvo_q):
        break
c.close()
tot = 0
for nome, q0 in jan.items():
    piores = []
    for q in range(q0 - 22, q0 + 23):
        m = np.abs(frames[q] - F1) > 40
        m[:int(270 - 3.45 * 60), :] = False
        m[:60, 800:] = False
        viz = nd.binary_dilation(m, iterations=12)
        lab, k = nd.label(viz)
        if k:
            areas = nd.sum(m, lab, range(1, k + 1)) * 4          # tinta (px² a 1080p) de cada grupo isolado
            peq = int(((areas < 400) & (areas >= 8)).sum())
            piores.append((peq, q))
    mx = max(piores, default=(0, q0))
    tot += mx[0]
    lin.append(f"  {nome} (quadros {q0 - 22}–{q0 + 22}): até {mx[0]} componentes pequenos num quadro (quadro {mx[1]}, {mx[1] / 15:.2f} s)")
res["Q-ARTEFATO"] = (tot == 0, f"componentes < 400 px² nas duas janelas: {tot}")
cab = [f"{'PASSOU' if v[0] else 'VER   '} · {k:13s} · {v[1]}" for k, v in res.items()]
(Q / "qa_v3.txt").write_text("\n".join(cab) + "\n\n" + "\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(cab))
