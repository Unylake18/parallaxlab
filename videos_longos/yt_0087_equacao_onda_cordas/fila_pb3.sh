#!/bin/bash
cd "$(dirname "$0")"
export RODADA=final PYTHONIOENCODING=utf-8
timeout 3500 uv run --no-sync python render_lote.py PB3 > rl_PB3.txt 2>&1
echo "PB3 540 rc=$? $(tail -1 rl_PB3.txt)" > fila_pb3_log.txt
timeout 5000 uv run --no-sync python render_lote1080.py PB3 > rl1080_PB3.txt 2>&1
echo "PB3 1080 rc=$? $(tail -1 rl1080_PB3.txt)" >> fila_pb3_log.txt
echo FIMPB3 >> fila_pb3_log.txt
