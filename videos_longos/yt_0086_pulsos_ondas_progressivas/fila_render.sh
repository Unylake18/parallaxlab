#!/bin/bash
# fila de renders 540p15 em série; repete até 3 vezes em caso de MemoryError
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
for L in "$@"; do
  for k in 1 2 3; do
    uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl_$L.txt; then break; fi
    sleep 90
  done
  tail -n 1 rl_$L.txt >> fila_log.txt
done
echo "fila $* terminou" >> fila_log.txt
