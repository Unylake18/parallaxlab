#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v2
./fila_render.sh PB3
T=$(grep "^\[marca\] 17_" log_PB3.txt | awk '{print $3}')
uv run --no-sync python still.py PB3 $T 17_B3-4_mina > log_still_17.txt 2>&1
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
uv run --no-sync python qa_emendas86.py > log_emendas.txt 2>&1
uv run --no-sync python qa_montagem.py > log_qam.txt 2>&1
uv run --no-sync python compara.py > log_cmp.txt 2>&1
uv run --no-sync python qa86.py > log_qa86.txt 2>&1
uv run --no-sync python qa_v2.py > log_qav2.txt 2>&1
echo "fecha4 terminou" >> fila_log.txt
