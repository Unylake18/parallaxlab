#!/bin/bash
# preview 540p15 com a voz real (ancoras.json real): duas filas em paralelo (PA→PB1→PB3 e PH→PB2→PB4→PS)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
rodar() { for L in "$@"; do
  for k in 1 2 3; do
    uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1
    if grep -q "^\[render\] $L" rl_$L.txt; then break; fi
    sleep 90
  done
  echo "F540 $(tail -n 1 rl_$L.txt)" >> fila_log.txt
done; }
rodar PA PB1 PB3 &
rodar PH PB2 PB4 PS &
wait
echo "F540 fila terminou" >> fila_log.txt
