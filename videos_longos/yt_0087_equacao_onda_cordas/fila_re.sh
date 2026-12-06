#!/bin/bash
cd "$(dirname "$0")"
export RODADA=final PYTHONIOENCODING=utf-8
: > fila_log.txt
bash fila.sh PB3 PB5
NPAR=2 timeout 6000 uv run --no-sync python stills_alvos.py PB3 PB5 > log_stills_final.txt 2>&1
uv run --no-sync python montar_final.py 540 > log_montar_final540.txt 2>&1
uv run --no-sync python qa_emendas87.py > log_emendas_final.txt 2>&1
uv run --no-sync python qa_montagem.py > log_qamont_final.txt 2>&1
uv run --no-sync python qa87.py > log_qa87_final.txt 2>&1
uv run --no-sync python qa_final87.py > log_qa_final87.txt 2>&1
echo FIMRE >> fila_log.txt
