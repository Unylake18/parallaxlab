#!/bin/bash
# yt_0074 final: render 1920×1080 @ 30 fps de um lote (CRF 14 pelo template/qualidade.py). Os quadros Three.js 1920×1080 a 30 fps ficam em threejs/<cena>/q1080.
# uso: ./render1080.sh LOTE   Saída: media1080_<L>/videos/cena/1080p30/<L>.mp4 e log1080_<L>.txt
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 FPS_RENDER=30 RODADA=final PYTHONUNBUFFERED=1
C=$1
mkdir -p "media1080_$C/Tex"
cp -n media_*/Tex/*.svg "media1080_$C/Tex/" 2>/dev/null || true
T0=$(date +%s)
MEDIA_DIR="$PWD/media1080_$C" timeout 14400 "$PY" -m manim -r 1920,1080 --fps 30 --progress_bar none --disable_caching cena.py $C > "log1080_$C.txt" 2>&1
echo "[render1080] $C $(( $(date +%s) - T0 ))s" >> "log1080_$C.txt"
tail -2 "log1080_$C.txt"
