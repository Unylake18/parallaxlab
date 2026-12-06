#!/bin/bash
cd "$(dirname "$0")"
for L in PB1 PB4 PB3 PS; do uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1; done
echo fim > fila1080_B.fim
