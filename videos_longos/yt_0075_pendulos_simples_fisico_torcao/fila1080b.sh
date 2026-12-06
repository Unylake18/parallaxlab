#!/bin/bash
# yt_0075 final · 1080p30 (CRF 14 automático): 1) passadas secas em ordem (gravam estados/<L>.json a 30 fps e os pedidos 3D);
# 2) r75.js 1920×1080 de todos os pedidos; 3) passadas reais em 2 filas paralelas (só leem os estados já gravados). Se uma passada real cair
# (MemoryError), a fila repete uma vez.
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
LOG=renders/final/qa/fila1080.txt; echo "[retomada em PB5 após correção do zero a 30 fps]" >> $LOG
for C in ${SECOS:-PB5 PS}; do
  mkdir -p "media1080_$C/Tex"; cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
  T0=$(date +%s)
  SO_AUDITORIA=1 MEDIA_DIR="$PWD/media1080_$C" timeout 7200 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --dry_run --disable_caching cena.py $C > "log1080_seco_$C.txt" 2>&1
  echo "[seco] $C $(( $(date +%s) - T0 ))s $(grep -c '^\[estouro\]' log1080_seco_$C.txt) estouros $(grep '\[tempo\]' log1080_seco_$C.txt)" >> $LOG
done
for C in PH PA PB1 PB2 PB3 PB4 PB5 PS; do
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
real PB4 PB1 PH PS &
real PB2 PB5 PB3 PA &
wait
echo "[fim] $(date)" >> $LOG
