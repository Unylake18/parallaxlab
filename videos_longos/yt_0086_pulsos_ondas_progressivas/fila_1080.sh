#!/bin/bash
# 1080p30 final: duas filas em série (PA→PB1→PB3, PH→PB2→PB4→PS); PB3 só entra depois do ok do 540p (arquivo ok_pb3)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 FPS3D=30
rodar() { for L in "$@"; do
  if [ "$L" = "PB3" ]; then until [ -f ok_pb3 ]; do sleep 20; done; fi
  for k in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl1080_$L.txt; then break; fi
    sleep 90
  done
  echo "F1080 $(tail -n 1 rl1080_$L.txt)" >> fila_log.txt
done; }
rodar PA PB1 PB3 &
rodar PH PB2 PB4 PS &
wait
echo "F1080 fila terminou" >> fila_log.txt
