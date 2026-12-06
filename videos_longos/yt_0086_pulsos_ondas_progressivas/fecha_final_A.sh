#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
for L in PB1 PB2 PB3 PB4; do
  uv run --no-sync python render_lote.py $L --seco > rs_$L.txt 2>&1
  echo "seco $L rc=$? $(tail -1 rs_$L.txt)" >> fila_log.txt
done
uv run --no-sync python stills_final.py > log_stills_final.txt 2>&1
echo "fecha_final_A terminou" >> fila_log.txt
