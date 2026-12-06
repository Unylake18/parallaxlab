#!/bin/bash
# fila de lotes (um por vez): uso bash fila.sh PH PA ...
cd "$(dirname "$0")"
for L in "$@"; do
  timeout 3500 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1
  echo "$L rc=$? $(tail -1 rl_$L.txt)" >> fila_log.txt
done
