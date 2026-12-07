"""yt_0091 · gera still nativo 1920×1080 de um lote no instante t (s do lote).
Uso: python still.py LOTE t [nome]"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

U = Path(__file__).resolve().parent
PY = sys.executable
lote = sys.argv[1]
t_str = sys.argv[2]
nome = sys.argv[3] if len(sys.argv) > 3 else f"{lote}_{t_str}"
rodada = os.environ.get("RODADA", "v1")

still_dir = U / "renders" / "still"
still_dir.mkdir(parents=True, exist_ok=True)
media_dir = U / f"media_still_{nome}"
(media_dir / "Tex").mkdir(parents=True, exist_ok=True)
for svg in list(U.glob("media/Tex/*.svg")) + list(U.glob("media_*/Tex/*.svg")):
    dst = media_dir / "Tex" / svg.name
    if not dst.exists():
        try:
            shutil.copy2(svg, dst)
        except OSError:
            pass

env = os.environ.copy()
env["PYTHONIOENCODING"] = "utf-8"
env["RODADA"] = rodada
env["PED_TAG"] = f"still_{nome}"
env["STILL"] = t_str
env["MEDIA_DIR"] = str(media_dir)

for passo in (1, 2):
    with open(still_dir / f"log_{nome}.txt", "w", encoding="utf-8") as f:
        r = subprocess.run(
            [PY, "-m", "manim", "-r", "1920,1080", "--fps", "15", "--progress_bar", "none", "--disable_caching", "-s", "cena.py", lote],
            cwd=U, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=1800,
        )
    if r.returncode != 0:
        print(f"[ERRO still {nome} p{passo}]")
        print((still_dir / f"log_{nome}.txt").read_text(encoding="utf-8", errors="replace")[-1000:])
        sys.exit(r.returncode)
    break

imgs = sorted((media_dir / "images" / "cena").glob("*.png"))
if imgs:
    shutil.copy2(imgs[0], still_dir / f"{nome}.png")
    shutil.rmtree(media_dir, ignore_errors=True)
    print(f"{nome} ok")
else:
    print(f"{nome} SEM PNG")
    sys.exit(1)
