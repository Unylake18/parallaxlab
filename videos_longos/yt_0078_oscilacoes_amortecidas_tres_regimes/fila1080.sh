#!/bin/bash
# yt_0078 final · 1080p30 (CRF 14 automático): 1) passadas secas 1080p30 (estados + pedidos 3D); 2) ped3d 1920x1080 de todos os lotes;
# 3) passadas reais em 3 filas paralelas. Se uma passada real cair, a fila repete uma vez.
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
mkdir -p renders/final/qa
LOG=renders/final/qa/fila1080.txt; : > $LOG
LOTES="PH PA PB1 PB2 PB3 PB4 PB5 PS"
for C in $LOTES; do
  mkdir -p "media1080_$C/Tex"; cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
  T0=$(date +%s)
  SO_AUDITORIA=1 MEDIA_DIR="$PWD/media1080_$C" timeout 7200 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --dry_run --disable_caching cena.py $C > "log1080_seco_$C.txt" 2>&1
  echo "[seco] $C $(( $(date +%s) - T0 ))s $(grep -c '^\[estouro\]' log1080_seco_$C.txt) estouros $(grep '\[tempo\]' log1080_seco_$C.txt)" >> $LOG
done
for C in $LOTES; do
  T0=$(date +%s); "$PY" ped3d.py $C 1920x1080 > "log1080_3d_$C.txt" 2>&1
  echo "[3d] $C $(( $(date +%s) - T0 ))s $(head -1 log1080_3d_$C.txt)" >> $LOG
done
real() {
  for C in "$@"; do
    for k in 1 2; do
      T0=$(date +%s)
      MEDIA_DIR="$PWD/media1080_$C" timeout 21600 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --disable_caching cena.py $C > "log1080_$C.txt" 2>&1
      echo "[real] $C tentativa $k $(( $(date +%s) - T0 ))s $(grep '\[3d\].*sem PNG' log1080_$C.txt)" >> $LOG
      [ -f "media1080_$C/videos/cena/1080p30/$C.mp4" ] && ! grep -q Traceback "log1080_$C.txt" && break
    done
  done
}
real PB3 PS PA &
real PB4 PB5 PH &
real PB1 PB2 &
wait
echo "[fila] FIM" >> $LOG
