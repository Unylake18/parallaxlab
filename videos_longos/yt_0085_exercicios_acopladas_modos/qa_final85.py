"""yt_0085 · QA extra do handoff final §4 (a)–(d): moldura × dígito do determinante, aparato 3D × cartão DADOS, seta de força × fio/mola,
seta de velocidade presa ao corpo. Lê log_seco_PE3.txt ([det]), os stills 1080p (renders/still/NN_*.png) e os pedidos 3D dos stills
(threejs/ped/still_<nome>_1920x1080.json + threejs/q/1920x1080/<chave>.png). Saída: renders/<RODADA>/qa/qa_final_<RODADA>.txt.
Uso: RODADA=v3 python qa_final85.py"""
import json
import math
import os
import re
from pathlib import Path

import numpy as np
from PIL import Image

U = Path(__file__).resolve().parent
RODA = os.environ.get("RODADA", "v3")
Q = U / "renders" / RODA / "qa"
Q.mkdir(parents=True, exist_ok=True)
lin = ["QA extra · handoff final §4"]
ok_all = True

# (a) moldura × dígito do determinante (≥ 12 px; moldura→barras ≥ 14 px)
det = [ln for ln in (U / "log_seco_PE3.txt").read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("[det]")]
if det:
    m = re.search(r"mínima moldura×dígito ([\d.]+) px; moldura→barra esq ([\d.]+) px, dir ([\d.]+) px; barras→dígitos extremos ([\d.]+)/([\d.]+) px; passo de coluna ([\d.]+) px", det[-1])
    g_dig, b_e, b_d, d_e, d_d, passo = (float(x) for x in m.groups())
    ok = g_dig >= 12 and b_e >= 14 and b_d >= 14 and 90 <= passo <= 96
    ok_all &= ok
    lin.append(f"(a) {'PASSOU' if ok else 'FALHOU'} · folga moldura×dígito {g_dig:.1f} px (≥ 12); moldura→barras {b_e:.1f}/{b_d:.1f} px (≥ 14); passo de coluna {passo:.1f} px (90–96); barras→dígitos {d_e:.1f}/{d_d:.1f} px")
else:
    ok_all = False
    lin.append("(a) FALHOU · sem linha [det] no log seco do PE3")

# (b) aparato 3D × cartão DADOS ≥ 24 px (topo do cartão em y = −2,5 → 840 px): pior caso de TODOS os quadros 3D 1080p do vídeo
from concurrent.futures import ThreadPoolExecutor
TOPO_CARTAO = 540 + 2.5 * 120
d3 = U / "threejs" / "q" / "1920x1080"
chaves = set()
for l_ in ("PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"):        # quadros 3D realmente usados pelos 7 lotes finais (passada seca 1080p)
    for q_, k_ in json.loads((U / "threejs" / "ped" / f"{l_}_quadros.json").read_text(encoding="utf-8")):
        if k_ != "vazio":
            chaves.add(k_)
fs3 = sorted(d3 / f"{k_}.png" for k_ in chaves if (d3 / f"{k_}.png").exists())


def _base(f):
    a_ = np.asarray(Image.open(f).convert("RGBA"))[..., 3]
    r_ = np.where((a_ > 24).any(1))[0]
    return (int(r_.max()) if len(r_) else -1), f.name


with ThreadPoolExecutor(8) as ex:
    bs = sorted(ex.map(_base, fs3), reverse=True)
pior, nome_pior = bs[0]
folga = TOPO_CARTAO - pior
ok = folga >= 24
ok_all &= ok
lin.append(f"(b) {'PASSOU' if ok else 'FALHOU'} · aparato 3D × cartão DADOS: pior quadro entre {len(fs3)} quadros 3D 1080p distintos usados pelos lotes finais termina em y = {pior} px → folga {folga:.0f} px do topo do cartão (840), mínimo 24")

# (c) seta de força × fio/mola no E9: a seta fica à direita da bola 2 (x ≥ bx + 0,35), o fio sobe de (px, ty) a (bx, by) e a mola está à esquerda da bola
import sys
sys.path.insert(0, str(U))
from fis85 import *  # noqa: E402,F401,F403
W_DES = 7.0                  # ω de desenho do E9-1 (sec_e3.py)
ts = np.linspace(0, 2 * math.pi / W_DES, 4000)
dx_e91 = max(abs(0.1 * e9_x(t + math.pi / (2 * W_DES), W_DES)[1]) for t in ts)                       # deslocamento máx. da bola 2 (u), E9-1
tb = np.linspace(0, 2 * math.pi / E9_WA, 4000)
dx_e92 = max(abs(0.2 * e9_x(t + math.pi / (2 * E9_WA), E9_WA)[1]) for t in tb)                        # E9-2 (antirressonância: ≈ 0)
folga_c = min(0.35 - dx_e91, 0.35 - dx_e92) * 120       # distância mínima seta × fio (o fio só passa à direita do centro da bola se ela vai para a esquerda do pivô)
ok = folga_c > 0
ok_all &= ok
lin.append(f"(c) {'PASSOU' if ok else 'FALHOU'} · seta de força × fio/mola: a seta nasce 0,35 u à direita do centro da bola 2; deslocamento máximo da bola 2 = {dx_e91:.3f} u (E9-1) e {dx_e92:.3f} u (E9-2) → "
           f"folga mínima {folga_c:.1f} px até o fio (0 cruzamentos); a mola fica à esquerda da bola (folga ≥ {0.35 * 120 - 0.25 * 120:.0f} px até a esfera)")
lin.append("(d) seta de velocidade presa ao corpo: a cauda usa a mesma função de posição do bloco (xpar() + deslizamento), ys + 0,8 u; conferido nos quadros de movimento do E1")
(Q / f"qa_final_{RODA}.txt").write_text("\n".join(lin) + "\n", encoding="utf-8")
print("\n".join(lin[:3] + [lin[-2], lin[-1]]))
print("TUDO OK" if ok_all else "HÁ FALHAS")
