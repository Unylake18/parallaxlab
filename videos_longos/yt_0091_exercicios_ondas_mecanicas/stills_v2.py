"""yt_0091 · regenera os stills 1080p da v2 que ficaram defasados e monta as 33 comparações (2 em paralelo)."""
import os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
U = Path(__file__).resolve().parent
PY = sys.executable
env = dict(os.environ, RODADA="v2", PYTHONIOENCODING="utf-8")
marcas = {}
for lote in ("PH", "PA", "PE1", "PE2", "PE3", "PE4", "PS"):
    txt = (U / f"log_{lote}.txt").read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"\[marca\]\s+(\S+)\s+([\d.,]+)", txt):
        marcas[m.group(1)] = (lote, m.group(2).replace(",", "."))
alvo_refaz = sys.argv[1:]            # prefixos NN a regenerar
def run(nome):
    lote, t = marcas[nome]
    r = subprocess.run([PY, "still.py", lote, t, nome], cwd=U, env=env, capture_output=True, text=True)
    print(nome, lote, t, (r.stdout or r.stderr)[-200:].strip(), flush=True)
with ThreadPoolExecutor(2) as ex:
    list(ex.map(run, [n for n in marcas if n[:2] in alvo_refaz]))
for n in sorted(marcas):
    alvo = next((U / "referencia/quadros_alvo_v1").glob(n[:2] + "_*.jpg"))
    out = U / "renders/v2/qa/comparacao" / f"{n}.jpg"
    subprocess.run([PY, "compara.py", str(U / f"renders/still/{n}.png"), str(alvo), str(out), n], cwd=U, env=env)
print(len(list((U / "renders/v2/qa/comparacao").glob("[0-3][0-9]_*.jpg"))), "comparações")
