#!/bin/bash
cd "$(dirname "$0")"
export RODADA=v2
: > fila_log.txt
bash fila.sh PH PA PB1 PB2 PB3 PB4 PB5 PS
NPAR=3 PYTHONIOENCODING=utf-8 timeout 6000 uv run --no-sync python stills_alvos.py > log_stills_v2.txt 2>&1
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_emendas87.py > log_emendas.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_montagem.py > log_qamont.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa87.py > log_qa87.txt 2>&1
echo FIM9 >> fila_log.txt
