#!/bin/bash
# yt_0074 · preview 960×540 / 15 fps por lote. uso: ./render.sh LOTE
cd "$(dirname "$0")"
PY="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=${RODADA:-v1} PYTHONUNBUFFERED=1
C=$1; shift
mkdir -p "media_$C/Tex"
cp -n media_*/Tex/*.svg "media_$C/Tex/" 2>/dev/null || true
T0=$(date +%s)
MEDIA_DIR="$PWD/media_$C" timeout 3600 "$PY" -m manim -r 960,540 --fps 15 --progress_bar none --disable_caching "$@" cena.py $C > "log_$C.txt" 2>&1
echo "[render] $C $(( $(date +%s) - T0 ))s" >> "log_$C.txt"
tail -2 "log_$C.txt"
