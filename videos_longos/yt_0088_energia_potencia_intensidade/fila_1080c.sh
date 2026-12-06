#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
: > fila_1080c_log.txt
rodar() { for L in "$@"; do
  for k in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl1080_$L.txt; then break; fi
    sleep 60
  done
  echo "F1080c $(tail -n 1 rl1080_$L.txt)" >> fila_1080c_log.txt
done; }
until [ "$(wc -l < fila_log.txt)" -ge 3 ]; do sleep 10; done
rodar PB2 PA &
rodar PB1 PB3 &
wait
echo "F1080c fila terminou" >> fila_1080c_log.txt
