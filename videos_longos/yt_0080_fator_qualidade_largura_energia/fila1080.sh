#!/bin/bash
# yt_0080 · fila sequencial de lotes FINAIS 1920x1080 / 30 fps. Uso: ./fila1080.sh LOTE...
cd "$(dirname "$0")"
for L in "$@"; do
  PYTHONIOENCODING=utf-8 timeout 14400 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote_1080.py $L > rl1080_$L.txt 2>&1
  echo "$L exit=$? $(tail -1 rl1080_$L.txt | head -c 220)"
done
