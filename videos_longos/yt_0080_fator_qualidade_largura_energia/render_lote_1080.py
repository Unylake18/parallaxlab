"""yt_0080 · executa um lote completo de render FINAL 1920×1080 / 30 fps (CRF 14 automático):
passada seca (SO_AUDITORIA=1) → ped3d.py (960x540) → passada real Manim.
Uso: python render_lote.py LOTE"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

U = Path(__file__).resolve().parent
PY = sys.executable
lote = sys.argv[1]
rodada = os.environ.get("RODADA", "final")

media_dir = U / f"media1080_{lote}"
(media_dir / "Tex").mkdir(parents=True, exist_ok=True)
# Reaproveitar cache de SVGs LaTeX entre lotes (incluindo media/Tex)
for svg in list(U.glob("media/Tex/*.svg")) + list(U.glob("media_*/Tex/*.svg")):
    dst = media_dir / "Tex" / svg.name
    if not dst.exists():
        try:
            shutil.copy2(svg, dst)
        except OSError:
            pass

env_base = os.environ.copy()
env_base["PYTHONIOENCODING"] = "utf-8"
env_base["PYTHONUNBUFFERED"] = "1"
env_base["RODADA"] = rodada
env_base["FPS_RENDER"] = "30"
env_base["MEDIA_DIR"] = str(media_dir)

t0 = time.time()
env_seco = dict(env_base, SO_AUDITORIA="1")
with open(U / f"log1080_seco_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run(
        [PY, "-m", "manim", "-r", "1920,1080", "--fps", "30", "--progress_bar", "none", "--dry_run", "--disable_caching", "cena.py", lote],
        cwd=U, env=env_seco, stdout=f, stderr=subprocess.STDOUT, timeout=3600,
    )
if r.returncode != 0:
    print(f"[ERRO seco {lote}] exit={r.returncode}")
    print((U / f"log1080_seco_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-1200:])
    sys.exit(r.returncode)
t1 = time.time()

with open(U / f"log1080_3d_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run([PY, "ped3d.py", lote, "1920x1080"], cwd=U, env=env_base, stdout=f, stderr=subprocess.STDOUT, timeout=3600)
if r.returncode != 0:
    print(f"[ERRO 3d {lote}] exit={r.returncode}")
    print((U / f"log1080_3d_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-1200:])
    sys.exit(r.returncode)
t2 = time.time()

with open(U / f"log1080_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run(
        [PY, "-m", "manim", "-r", "1920,1080", "--fps", "30", "--progress_bar", "none", "--disable_caching", "cena.py", lote],
        cwd=U, env=env_base, stdout=f, stderr=subprocess.STDOUT, timeout=5400,
    )
if r.returncode != 0:
    print(f"[ERRO manim {lote}] exit={r.returncode}")
    print((U / f"log1080_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-1200:])
    sys.exit(r.returncode)
t3 = time.time()

resumo = f"[render] {lote} seco {t1 - t0:.1f}s · 3d {t2 - t1:.1f}s · manim {t3 - t2:.1f}s · total {t3 - t0:.1f}s"
with open(U / f"log1080_{lote}.txt", "a", encoding="utf-8") as f:
    f.write(resumo + "\n")
print(resumo)
for ln in (U / f"log1080_{lote}.txt").read_text(encoding="utf-8", errors="replace").splitlines()[-8:]:
    if ln.startswith(("[flash-total]", "[fadein-total]", "[borda-total]", "[sobreposicao]", "[sobreposicao-total]", "[tempo]", "[3d]", "[deriva]")):
        print(" ", ln)
