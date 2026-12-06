"""yt_0085 · lote completo em 1920×1080 / 30 fps (CRF 14 automático pelo template): passada seca (SO_AUDITORIA=1, QA + pedidos 3D)
→ ped3d.py (Three.js 1920x1080) → passada real Manim.
Uso: python render_lote1080.py LOTE [--seco]   (--seco para depois da passada seca)"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
U = Path(__file__).resolve().parent
PY = sys.executable
lote = sys.argv[1]
so_seco = "--seco" in sys.argv
media_dir = U / f"media1080_{lote}"
(media_dir / "Tex").mkdir(parents=True, exist_ok=True)
for svg in list(U.glob("media/Tex/*.svg")) + list(U.glob("media_*/Tex/*.svg")):
    dst = media_dir / "Tex" / svg.name
    if not dst.exists():
        try:
            shutil.copy2(svg, dst)
        except OSError:
            pass
env = os.environ.copy()
env.update(PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1", RODADA="v3", MEDIA_DIR=str(media_dir), FPS_RENDER="30")
t0 = time.time()
with open(U / f"log1080_seco_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run([PY, "-m", "manim", "-r", "1920,1080", "--fps", "30", "--progress_bar", "none", "--dry_run",
                        "--disable_caching", "cena.py", lote], cwd=U, env=dict(env, SO_AUDITORIA="1"), stdout=f,
                       stderr=subprocess.STDOUT, timeout=7200)
if r.returncode != 0:
    print(f"[ERRO seco {lote}]")
    print((U / f"log1080_seco_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-2500:])
    sys.exit(1)
t1 = time.time()
for ln in (U / f"log1080_seco_{lote}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
    if ln.startswith(("[flash-total]", "[fadein-total]", "[borda-total]", "[sobreposicao-total]", "[caixa-total]", "[tempo]", "[deriva]",
                      "[largura]", "[estouro]", "[gatilho-sem-frase]", "[Fm] AVISO")):
        print(" ", ln)
print(f"[seco] {lote} {t1 - t0:.1f}s")
if so_seco:
    sys.exit(0)
with open(U / f"log1080_3d_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run([PY, "ped3d.py", lote, "1920x1080"], cwd=U, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=14400)
if r.returncode != 0:
    print(f"[ERRO 3d {lote}]")
    print((U / f"log1080_3d_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-1500:])
    sys.exit(1)
t2 = time.time()
with open(U / f"log1080_{lote}.txt", "w", encoding="utf-8") as f:
    r = subprocess.run([PY, "-m", "manim", "-r", "1920,1080", "--fps", "30", "--progress_bar", "none", "--disable_caching",
                        "cena.py", lote], cwd=U, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=21600)
if r.returncode != 0:
    print(f"[ERRO manim {lote}]")
    print((U / f"log1080_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-2500:])
    sys.exit(1)
t3 = time.time()
resumo = f"[render] {lote} seco {t1 - t0:.1f}s · 3d {t2 - t1:.1f}s · manim {t3 - t2:.1f}s · total {t3 - t0:.1f}s"
with open(U / f"log1080_{lote}.txt", "a", encoding="utf-8") as f:
    f.write(resumo + "\n")
print(resumo)
