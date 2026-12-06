#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
(uv run --no-sync python render_lote.py PB1 > rl_PB1.txt 2>&1; echo "PB1 540 $(tail -n 1 rl_PB1.txt | cut -c1-100)" >> fila_log.txt) &
(uv run --no-sync python render_lote1080.py PB1 > rl1080_PB1.txt 2>&1; echo "PB1 1080 $(tail -n 1 rl1080_PB1.txt | cut -c1-100)" >> fila_log.txt) &
wait
echo "PB1 refeito terminou" >> fila_log.txt
