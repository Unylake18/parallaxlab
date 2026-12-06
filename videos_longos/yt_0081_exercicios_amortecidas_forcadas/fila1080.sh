#!/bin/bash
# yt_0081 · fila 1080p30 (CRF 14 automático): ./fila1080.sh LOTE…
cd "$(dirname "$0")"
for L in "$@"; do
  echo "[fila] $L início $(date +%H:%M:%S)"
  "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote1080.py $L
  echo "[fila] $L fim $(date +%H:%M:%S) exit=$?"
done
