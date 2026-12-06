#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
: > fila_1080b_log.txt
rodar() { for L in "$@"; do
  for k in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl1080_$L.txt; then break; fi
    sleep 60
  done
  echo "F1080b $(tail -n 1 rl1080_$L.txt)" >> fila_1080b_log.txt
done; }
rodar PB2 &
rodar PB1 PA &
wait
echo "F1080b fila terminou" >> fila_1080b_log.txt
