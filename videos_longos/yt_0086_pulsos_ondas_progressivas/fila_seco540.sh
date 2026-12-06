#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
rodar() { for L in "$@"; do uv run --no-sync python render_lote.py $L --seco > rs_$L.txt 2>&1; echo "SECO $L $(tail -n 1 rs_$L.txt | cut -c1-90)" >> fila_log.txt; done; }
rodar PA PB1 PB3 &
rodar PH PB2 PB4 PS &
wait
echo "SECO fila terminou" >> fila_log.txt
