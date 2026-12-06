#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v2
./fila_render.sh PB1
for par in "PB1 132.4 08_B1-2_referencial" "PB1 187.467 09_B1-3_sentido"; do set -- $par; T=$(grep "^\[marca\] $3" log_PB1.txt | awk '{print $3}'); uv run --no-sync python still.py $1 $T $3 > log_still_$3.txt 2>&1; done
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
uv run --no-sync python qa_emendas86.py > log_emendas.txt 2>&1
uv run --no-sync python qa_montagem.py > log_qam.txt 2>&1
uv run --no-sync python compara.py > log_cmp.txt 2>&1
uv run --no-sync python qa86.py > log_qa86.txt 2>&1
uv run --no-sync python qa_v2.py > log_qav2.txt 2>&1
echo "fecha2 terminou" >> fila_log.txt
