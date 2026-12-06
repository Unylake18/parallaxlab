#!/bin/bash
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export PYTHONIOENCODING=utf-8 RODADA=v2
n0=$1
while [ $(grep -c "^FIM$" fila_log.txt) -le $n0 ]; do sleep 10; done
uv run --no-sync python montar.py v2 > log_montar_v2.txt 2>&1
uv run --no-sync python qa_montagem.py > /dev/null 2>&1
uv run --no-sync python qa_emendas89.py > /dev/null 2>&1
NPAR=2 uv run --no-sync python stills_alvos.py PB2 > log_stills_v2b.txt 2>&1
uv run --no-sync python qa89.py > log_qa_v2.txt 2>&1

echo FECHADO >> log_qa_v2.txt
