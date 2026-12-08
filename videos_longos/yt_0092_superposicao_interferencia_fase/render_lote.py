"""yt_0092 · executa um lote completo de preview 960×540 / 15 fps: passada seca (SO_AUDITORIA=1, só QA) → passada real.
Uso: python render_lote.py LOTE   (v3: sem camada Three.js; RODADA=v2 grava em renders/v2)"""
import os
import shutil
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import time
from pathlib import Path

U = Path(__file__).resolve().parent
PY = sys.executable
lote = sys.argv[1]
so_seco = "--seco" in sys.argv
rodada = os.environ.get("RODADA", "v1")
media_dir = U / f"media_{lote}"
(media_dir / "Tex").mkdir(parents=True, exist_ok=True)
for svg in list(U.glob("media/Tex/*.svg")) + list(U.glob("media_*/Tex/*.svg")):
    dst = media_dir / "Tex" / svg.name
    if not dst.exists():
        try:
            shutil.copy2(svg, dst)
        except OSError:
            pass
env = os.environ.copy()
env.update(PYTHONIOENCODING="utf-8", PYTHONUNBUFFERED="1", RODADA=rodada, MEDIA_DIR=str(media_dir))
t0 = time.time()
so_real = "--real" in sys.argv
with open(U / f"log_seco_{lote}.txt" if not so_real else U / "nul_seco.txt", "w", encoding="utf-8") as f:
    pr = subprocess.Popen([PY, "-c", "pass"] if so_real else [PY, "-m", "manim", "-r", "960,540", "--fps", "15", "--progress_bar", "none", "--dry_run",
                        "--disable_caching", "cena.py", lote], cwd=U, env=dict(env, SO_AUDITORIA="1"), stdout=f,
                       stderr=subprocess.STDOUT)
    (U / f"pid_{lote}.txt").write_text(str(pr.pid))
    r = pr
    r.wait(timeout=7200)
if r.returncode != 0:
    print(f"[ERRO seco {lote}]")
    print((U / f"log_seco_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-2500:])
    sys.exit(1)
t1 = time.time()
for ln in (U / f"log_seco_{lote}.txt").read_text(encoding="utf-8", errors="replace").splitlines():
    if ln.startswith(("[flash-total]", "[fadein-total]", "[borda-total]", "[sobreposicao-total]", "[tempo]", "[deriva]",
                      "[largura]", "[estouro]", "[gatilho-sem-frase]", "[Fm] AVISO", "[borda]", "[sobreposicao]")):
        print(" ", ln)
print(f"[seco] {lote} {t1 - t0:.1f}s")
if so_seco:
    sys.exit(0)
with open(U / f"log_{lote}.txt", "w", encoding="utf-8") as f:
    pr = subprocess.Popen([PY, "-m", "manim", "-r", "960,540", "--fps", "15", "--progress_bar", "none", "--disable_caching",
                        "cena.py", lote], cwd=U, env=env, stdout=f, stderr=subprocess.STDOUT)
    (U / f"pid_{lote}.txt").write_text(str(pr.pid))
    r = pr
    r.wait(timeout=7200)
if r.returncode != 0:
    print(f"[ERRO manim {lote}]")
    print((U / f"log_{lote}.txt").read_text(encoding="utf-8", errors="replace")[-2500:])
    sys.exit(1)
t2 = time.time()
resumo = f"[render] {lote} seco {t1 - t0:.1f}s · manim {t2 - t1:.1f}s · total {t2 - t0:.1f}s"
with open(U / f"log_{lote}.txt", "a", encoding="utf-8") as f:
    f.write(resumo + "\n")
print(resumo)
