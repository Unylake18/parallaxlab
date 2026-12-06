"""yt_0086 · stills 1920×1080 dos beats corrigidos (handoff final), a partir dos [marca] do log SECO (ou real, se existir)."""
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

U = Path(__file__).resolve().parent
ALVO = {"09_B1-3_sentido": "PB1", "10_B1-4_historia_mao": "PB1", "11_B2-1_slinky": "PB2", "16_B3-3_raiz": "PB3", "17_B3-4_mina": "PB3",
        "18_B3-5_bloco": "PB3", "19_B4-1_conta_e_onda": "PB4", "20_B4-2_corda_20m": "PB4"}
pedidos = sys.argv[1:] or list(ALVO)
marcas = []
for nome in pedidos:
    l = ALVO[nome]
    for pref in ("log_", "log_seco_"):
        p = U / f"{pref}{l}.txt"
        if not p.exists():
            continue
        m = [re.match(r"\[marca\] (\S+) ([\d.]+)", s) for s in p.read_text(encoding="utf-8", errors="replace").splitlines()]
        m = [x for x in m if x and x.group(1) == nome]
        if m:
            marcas.append((l, nome, float(m[-1].group(2))))
            break


def um(it):
    l, nome, t = it
    r = subprocess.run([sys.executable, "still.py", l, f"{t:.3f}", "F_" + nome], cwd=U, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return nome, r.returncode, (r.stdout + r.stderr)[-300:]


with ThreadPoolExecutor(2) as ex:
    for nome, rc, out in ex.map(um, marcas):
        print(nome, "ok" if rc == 0 else "FALHOU " + out)
