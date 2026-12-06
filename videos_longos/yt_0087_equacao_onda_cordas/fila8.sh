#!/bin/bash
cd "$(dirname "$0")"
export RODADA=v2
until grep -q "^PB2 rc" fila_log.txt; do sleep 15; done
NPAR=3 PYTHONIOENCODING=utf-8 timeout 6000 uv run --no-sync python stills_alvos.py > log_stills_v2.txt 2>&1
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_emendas87.py > log_emendas.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_montagem.py > log_qamont.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa87.py > log_qa87.txt 2>&1
echo FIM8 >> fila_log.txt
