#!/bin/bash
cd "$(dirname "$0")"
export RODADA=final PYTHONIOENCODING=utf-8
: > fila_log.txt
bash fila.sh PH PA PB1 PB2 PB3 PB4 PB5 PS
mkdir -p renders/final/qa
NPAR=3 timeout 6000 uv run --no-sync python stills_alvos.py > log_stills_final.txt 2>&1
uv run --no-sync python montar_final.py 540 > log_montar_final540.txt 2>&1
echo FIM540 >> fila_log.txt
