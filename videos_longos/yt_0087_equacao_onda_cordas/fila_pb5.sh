#!/bin/bash
cd "$(dirname "$0")"
export RODADA=final PYTHONIOENCODING=utf-8
timeout 3500 uv run --no-sync python render_lote.py PB5 > rl_PB5.txt 2>&1
echo "PB5 540 rc=$? $(tail -1 rl_PB5.txt)" > fila_pb5_log.txt
timeout 3500 uv run --no-sync python render_lote1080.py PB5 > rl1080_PB5.txt 2>&1
echo "PB5 1080 rc=$? $(tail -1 rl1080_PB5.txt)" >> fila_pb5_log.txt
echo FIMPB5 >> fila_pb5_log.txt
