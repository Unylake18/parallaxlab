#!/bin/bash
# 1080p30 final: duas filas em série (A: PH PB1 PB4 → PB3 · B: PB2 PA PS → PB5); PB3 e PB5 só entram depois do FIMRE (540p ok)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
: > fila_1080_log.txt
rodar() { for L in "$@"; do
  if [ "$L" = "PB3" ] || [ "$L" = "PB5" ]; then until grep -q "^FIMRE" fila_log.txt; do sleep 20; done; fi
  for k in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl1080_$L.txt; then break; fi
    sleep 90
  done
  echo "F1080 $(tail -n 1 rl1080_$L.txt)" >> fila_1080_log.txt
done; }
rodar PH PB1 PB4 PB3 &
rodar PB2 PA PS PB5 &
wait
echo "F1080 fila terminou" >> fila_1080_log.txt
