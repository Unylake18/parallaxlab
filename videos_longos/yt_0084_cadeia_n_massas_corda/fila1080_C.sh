#!/bin/bash
# fila robusta (uma por vez, com 3 tentativas por lote): espera a fila B terminar para não passar de 2 renders 1080p ao mesmo tempo
cd "$(dirname "$0")"
true
for L in PB1 PB2 PB4 PB3; do
  for t in 1 2 3; do
    uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1
    if grep -q "^\[render\]" rl1080_$L.txt; then break; fi
    echo "tentativa $t falhou" >> rl1080_$L.tent
    sleep 60
  done
done
echo fim > fila1080_C.fim
