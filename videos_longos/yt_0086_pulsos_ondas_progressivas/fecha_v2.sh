#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v2
# 1) espera o PB3 (fila) e renderiza o PA
until [ "$(grep -c 'terminou' fila_log.txt)" -ge 3 ]; do sleep 20; done
./fila_render.sh PA
# 2) espera os stills dos alvos
until grep -q "^prancha" log_stills_v2.txt 2>/dev/null; do sleep 20; done
# 3) remonta, emendas, still do R1 (código novo) e comparações
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
uv run --no-sync python qa_emendas86.py > log_emendas.txt 2>&1
uv run --no-sync python qa_montagem.py > log_qam.txt 2>&1
T=$(grep "^\[marca\] 06_" log_PA.txt | awk '{print $3}')
uv run --no-sync python still.py PA $T 06_R1_ensino_medio > log_still06.txt 2>&1
uv run --no-sync python compara.py 06_R1_ensino_medio > log_cmp06.txt 2>&1
# 4) QA completo
uv run --no-sync python qa86.py > log_qa86.txt 2>&1
uv run --no-sync python qa_v2.py > log_qav2.txt 2>&1
echo "fecha_v2 terminou" >> fila_log.txt
