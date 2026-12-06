"""yt_0073 final · aceites de M1 e M3 medidos quadro a quadro no vídeo montado (540p15).
M1: para cada caixa (A1 ENSINO MÉDIO, A1 ENSINO SUPERIOR, R1 cartão, S2 PRÓXIMO VÍDEO): 1º quadro com o contorno e 1º quadro com glifo
    dentro (tinta na faixa da borda × tinta no miolo); a caixa nunca pode nascer antes.
M3: em cada troca de título (log "[canto] … (corte seco)"): nos 10 quadros em volta, a faixa do título é sempre igual ao título velho ou ao
    novo (nunca mistura), e a tinta do desenho velho que não existe no novo some no quadro do corte.
uso: python qa_micro.py RODADA   → renders/<RODADA>/qa/micro_<RODADA>.txt"""
import json
import re
import sys
from pathlib import Path

import av
import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
RD = sys.argv[1] if len(sys.argv) > 1 else "voz"
R = U / "renders" / RD
lotes = json.loads((R / f"lotes_{RD}.json").read_text(encoding="utf-8"))
INI = {k: v / 15 for k, v in lotes["inicio"].items()}


class _Q(dict):
    """quadros sob demanda: lista os índices pedidos, decodifica uma vez só os necessários."""
    def __init__(self):
        super().__init__()
        self.pedidos = set()


F = _Q()


def carrega(qs):
    c = av.open(str(R / f"yt_0073_preview_{RD}_540p15.mp4"))
    for i, f in enumerate(c.decode(video=0)):
        if i in qs:
            F[i] = f.to_ndarray(format="rgb24").astype(np.int16)
        if i > max(qs):
            break
    c.close()


NQ = lotes["quadros"]
fundo = np.asarray(Image.open(U.parents[1] / "assets" / "fisica2" / "fundo_fisica2_960x540.png").convert("RGB")).astype(np.int16)
px = lambda x, y: (int(round(480 + 60 * x)), int(round(270 - 60 * y)))
tinta = lambda a: np.abs(a - fundo).max(2) > 45
out = []

# ── tempos ──
caixas = []
for l in ("PA", "PS"):
    for ln in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[m1\] (\S+) (.*?) nascem juntos em ([\d.]+)", ln)
        if m:
            caixas.append((m.group(1) + " " + m.group(2), INI[l] + float(m.group(3))))
lps = (U / "log_PS.txt").read_text(encoding="utf-8", errors="replace")
m_s2 = re.search(r"\[gatilho\] PS S2\s+\S+\s+([\d.]+) \(alvo.*no próximo vídeo", lps)
cortes = []
for l in ["PH", "PA", "PB1", "PB2", "PB3", "PB4", "PB5", "PS"]:
    for ln in (U / f"log_{l}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\[canto\] \S+ (\S+) ([\d.]+) (.*) \(corte seco\)", ln)
        if m:
            cortes.append((l, m.group(1), m.group(3), int(round((INI[l] + float(m.group(2))) * 15))))
qs = set()
for _, t in caixas:
    qs |= set(range(int(t * 15) - 8, int(t * 15) + 32))
if m_s2:
    t_s2 = INI["PS"] + float(m_s2.group(1))
    qs |= set(range(int(t_s2 * 15) - 5, int(t_s2 * 15) + 40))
for *_, q in cortes:
    qs |= set(range(q - 6, q + 12))
carrega({q for q in qs if 0 <= q < NQ})
geo = {"ENSINO MÉDIO": (-4.5, -1.25, -1.5, -0.75), "ENSINO SUPERIOR": (0, -1.25, 3.5, -0.75), "cartão": (-5, -3, 3, 2.5)}
tl = {l: INI[l] for l in INI}
for nome, t in caixas:
    k = next(v for k_, v in geo.items() if k_ in nome)
    x0, y1 = px(k[0], k[3])
    x1, y0 = px(k[2], k[1])
    q0 = int(t * 15) - 8
    bor = in_ = None
    for q in range(q0, q0 + 40):
        tq = tinta(F[q])
        borda = tq[y1 - 2:y1 + 3, x0 + 10:x1 - 10].sum() + tq[y0 - 2:y0 + 3, x0 + 10:x1 - 10].sum()
        miolo = (F[q][y1 + 6:y0 - 5, x0 + 6:x1 - 6].max(2) > 150).sum()      # glifo = pixel claro (o preenchimento escuro da caixa não conta)
        if bor is None and borda > 8:
            bor = q
        if in_ is None and miolo > 3:
            in_ = q
    ok = bor is not None and in_ is not None and bor >= in_
    out.append(f"M1 {nome:38s} contorno nasce no quadro {bor} ({bor / 15:.2f} s); 1º glifo no quadro {in_} ({in_ / 15:.2f} s) → {'OK' if ok else 'VER'}")
# S2: caixa PRÓXIMO VÍDEO (x −0,5…6,5; y −2,5…−1,5)
if m_s2:
    t = t_s2
    x0, y1 = px(-0.5, -1.5)
    x1, y0 = px(6.5, -2.5)
    bor = in_ = None
    for q in range(int(t * 15) - 5, int(t * 15) + 40):
        tq = tinta(F[q])
        if bor is None and tq[y1 - 2:y1 + 3, x0 + 10:x1 - 10].sum() > 8:
            bor = q
        if in_ is None and (F[q][y1 + 6:y0 - 5, x0 + 6:x1 - 6].max(2) > 150).sum() > 3:
            in_ = q
    out.append(f"M1 S2 caixa PRÓXIMO VÍDEO                    contorno no quadro {bor}; 1º glifo no quadro {in_} → {'OK' if bor is not None and in_ is not None and bor >= in_ else 'VER'}")

# ── M3 ──
# a faixa do título: x 0…420 px, y 40…58 px a 540p
ruins = 0
for l, aid, tit, q in cortes:
    if q < 6 or q + 12 >= NQ:
        continue
    velho, novo = F[q - 1][38:60, 5:420], F[q + 10][38:60, 5:420]
    mist = []
    for k in range(q - 5, q + 6):
        a = F[k][38:60, 5:420]
        dv, dn = np.abs(a - velho).mean(), np.abs(a - novo).mean()
        if min(dv, dn) > 2.0:
            mist.append(k)
    # resquício: tinta do quadro q−1 (palco) que não existe em q+10 tem de sumir a partir de q
    tv, tn = tinta(F[q - 1]), tinta(F[q + 10])
    so_velho = tv & ~tn
    so_velho[:65, :] = False
    resto = [int((tinta(F[k]) & so_velho).sum()) for k in range(q, q + 6)]
    ok = not mist and max(resto) <= 30
    ruins += not ok
    out.append(f"M3 {l:4s} {aid:5s} quadro {q} ({q / 15:7.2f} s) → «{tit}»: quadros com título misturado {mist}; tinta velha nos 6 quadros seguintes {resto} → {'OK' if ok else 'VER'}")
cab = [f"Aceites M1/M3 medidos no vídeo {RD} (540p15)", f"M1: {sum(1 for x in out if x.startswith('M1') and x.endswith('OK'))}/{sum(1 for x in out if x.startswith('M1'))} caixas OK",
       f"M3: {len(cortes)} trocas de título por corte seco; {ruins} a ver", ""]
(R / "qa").mkdir(parents=True, exist_ok=True)
(R / "qa" / f"micro_{RD}.txt").write_text("\n".join(cab + out) + "\n", encoding="utf-8")
print("\n".join(cab + [x for x in out if not x.endswith("OK")][:20]))
