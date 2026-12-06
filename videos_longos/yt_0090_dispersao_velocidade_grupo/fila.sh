#!/bin/sh
# yt_0090 · fila de render 540p15 (seco + real), um lote por vez
for L in "$@"; do
  timeout 5400 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1
done
