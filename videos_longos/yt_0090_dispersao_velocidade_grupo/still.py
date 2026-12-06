"""yt_0090 · still nativo 1920×1080 de um lote no instante t (s do lote). Uso: python still.py LOTE t nome"""
import os
import shutil
import subprocess
import sys
from pathlib import Path

U = Path(__file__).resolve().parent
lote, t_str = sys.argv[1], f"{float(sys.argv[2]) - 0.002:.4f}"          # a marca é impressa com 3 casas e pode ficar 0,3 ms ACIMA do quadro: sem o −0,002 o still sai um play depois
nome = sys.argv[3] if len(sys.argv) > 3 else f"{lote}_{t_str}"
still_dir = U / "renders" / os.environ.get("RODADA", "v1") / "still"
still_dir.mkdir(parents=True, exist_ok=True)
media_dir = U / f"media_still_{nome}"
(media_dir / "Tex").mkdir(parents=True, exist_ok=True)
for svg in list(U.glob(f"media_{lote}/Tex/*.svg")):
    dst = media_dir / "Tex" / svg.name
    if not dst.exists():
        shutil.copy2(svg, dst)
env = dict(os.environ, PYTHONIOENCODING="utf-8", STILL=t_str, MEDIA_DIR=str(media_dir), RODADA=os.environ.get("RODADA", "v1"))
with open(still_dir / f"log_{nome}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run([sys.executable, "-m", "manim", "-r", "1920,1080", "--fps", "15", "--progress_bar", "none",
                        "--disable_caching", "-s", "cena.py", lote], cwd=U, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=3600)
imgs = sorted((media_dir / "images" / "cena").glob("*.png"))
if r.returncode == 0 and imgs:
    shutil.copy2(imgs[0], still_dir / f"{nome}.png")
    shutil.rmtree(media_dir, ignore_errors=True)
    print(f"{nome} ok")
else:
    print(f"{nome} FALHOU")
    print((still_dir / f"log_{nome}.txt").read_text(encoding="utf-8", errors="replace")[-1500:])
    sys.exit(1)
