#!/bin/bash
cd "$(dirname "$0")"
for L in PB2 PH PA; do uv run --no-sync python render_lote1080.py $L > rl1080_$L.txt 2>&1; done
echo fim > fila1080_A.fim
