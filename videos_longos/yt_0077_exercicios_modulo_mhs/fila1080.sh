#!/bin/bash
# yt_0077 final · 1080p30 (CRF 14 automático): 1) passadas secas em ordem (gravam estados/<L>.json a 30 fps e os pedidos 3D);
# 2) r77.js 1920×1080 de todos os pedidos; 3) passadas reais em 3 filas paralelas (só leem os estados já gravados). Se uma passada real cair
# (MemoryError), a fila repete uma vez.
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
LOG=renders/final/qa/fila1080.txt; : > $LOG
for C in PH PA PE1 PE2 PE3 PE4 PE5 PE6 PE7 PE8 PE9 PE10 PE11 PE12 PS; do
  mkdir -p "media1080_$C/Tex"; cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
  T0=$(date +%s)
  SO_AUDITORIA=1 MEDIA_DIR="$PWD/media1080_$C" timeout 7200 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --dry_run --disable_caching cena.py $C > "log1080_seco_$C.txt" 2>&1
  echo "[seco] $C $(( $(date +%s) - T0 ))s $(grep -c '^\[estouro\]' log1080_seco_$C.txt) estouros $(grep '\[tempo\]' log1080_seco_$C.txt)" >> $LOG
done
for C in PH PA PE1 PE2 PE3 PE4 PE5 PE6 PE7 PE8 PE9 PE10 PE11 PE12 PS; do
  T0=$(date +%s); "$PY" ped3d.py $C 1920x1080 > "log1080_3d_$C.txt" 2>&1
  echo "[3d] $C $(( $(date +%s) - T0 ))s $(head -1 log1080_3d_$C.txt)" >> $LOG
done
real() {
  for C in "$@"; do
    for k in 1 2; do
      T0=$(date +%s)
      MEDIA_DIR="$PWD/media1080_$C" timeout 21600 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --disable_caching cena.py $C > "log1080_$C.txt" 2>&1
      ok=$(grep -c "File ready at\|\[tempo\] total" "log1080_$C.txt")
      echo "[real] $C tentativa $k $(( $(date +%s) - T0 ))s ok=$ok $(grep '\[3d\].*sem PNG' log1080_$C.txt)" >> $LOG
      [ -f "media1080_$C/videos/cena/1080p30/$C.mp4" ] && ! grep -q Traceback "log1080_$C.txt" && break
    done
  done
}
real PE10 PE11 PE3 &
real PE12 PE8 PE1 PE6 PH &
real PE4 PE5 PE9 PE7 PS PA PE2 &
wait
echo "[fim] $(date)" >> $LOG
