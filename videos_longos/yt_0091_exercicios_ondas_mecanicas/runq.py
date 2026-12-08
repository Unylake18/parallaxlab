"""yt_0091 · fila: no máximo 2 processos pesados (Manim) ao mesmo tempo na máquina (16 GB).
Uso: python runq.py <comando...>   (espera uma vaga, roda, libera)."""
import os
import subprocess
import sys
import time
from pathlib import Path

L = Path(__file__).resolve().parent / ".fila"
L.mkdir(exist_ok=True)
vaga = None
while vaga is None:
    for i in (0, 1):
        f = L / f"vaga{i}"
        try:
            if f.exists() and time.time() - f.stat().st_mtime > 7200:      # trava velha (> 2 h): processo morreu
                f.unlink()
            fd = os.open(f, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            vaga = f
            break
        except FileExistsError:
            continue
    if vaga is None:
        time.sleep(20)
try:
    sys.exit(subprocess.call(sys.argv[1:]))
finally:
    vaga.unlink(missing_ok=True)
