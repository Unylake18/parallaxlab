#!/bin/bash
cd "$(dirname "$0")"
bash fila.sh PB4 PS
NPAR=2 PYTHONIOENCODING=utf-8 timeout 3000 uv run --no-sync python stills_alvos.py PB4 PS > log_stills4.txt 2>&1
uv run --no-sync python montar.py > log_montar.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_emendas87.py > log_emendas.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa_montagem.py > log_qamont.txt 2>&1
PYTHONIOENCODING=utf-8 uv run --no-sync python qa87.py > log_qa87.txt 2>&1
echo FIM2 >> fila_log.txt
