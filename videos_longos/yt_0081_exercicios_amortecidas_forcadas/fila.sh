#!/bin/bash
# yt_0081 · fila de render real (seco → 3D → Manim) de uma lista de lotes, um por vez. Uso: ./fila.sh L1 L2 ...
cd "$(dirname "$0")"
for L in "$@"; do
  echo "[fila] $L início $(date +%H:%M:%S)"
  PYTHONIOENCODING=utf-8 timeout 7200 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote.py $L > rl_$L.txt 2>&1
  echo "[fila] $L fim $(date +%H:%M:%S) exit=$?"; tail -1 rl_$L.txt
done
