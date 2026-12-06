#!/bin/bash
# yt_0085 · fila de render 1080p30 (uma por vez): ./fila1080.sh LOTE1 LOTE2 ...
cd "$(dirname "$0")"
for L in "$@"; do
  PYTHONIOENCODING=utf-8 timeout 21000 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote1080.py $L > rl1080_$L.txt 2>&1
  echo "FIM exit=$?" >> rl1080_$L.txt
done
