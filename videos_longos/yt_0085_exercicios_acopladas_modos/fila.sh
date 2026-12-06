#!/bin/bash
# yt_0085 · fila de render de lotes (uma por vez): ./fila.sh LOTE1 LOTE2 ...
cd "$(dirname "$0")"
for L in "$@"; do
  RODADA=v3 PYTHONIOENCODING=utf-8 timeout 7000 "K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe" render_lote.py $L > rl_$L.txt 2>&1
  echo "FIM exit=$?" >> rl_$L.txt
done
