#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v2
for L in PB1 PB3; do timeout 3000 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1 & done
wait
for L in PB1 PB3; do echo "$L $(tail -n1 rl_$L.txt | cut -c1-120) | $(grep -h '\[flash-total\]\|\[fadein-total\]\|\[borda-total\]\|\[sobreposicao-total\]' log_$L.txt | tr '\n' ' ') marcas=$(grep -c '^\[marca\] [0-9][0-9]_' log_$L.txt)"; done
timeout 900 uv run --no-sync python montar.py v2 | tail -1
timeout 600 uv run --no-sync python qa_vazio.py renders/v2/yt_0079_preview_v2_540p15.mp4 v2 | head -1
timeout 900 uv run --no-sync python qa_emendas79.py | grep -c OK
timeout 600 uv run --no-sync python qa_montagem.py > /dev/null
timeout 240 uv run --no-sync python align79.py | head -1
timeout 1500 uv run --no-sync python gera_comparacao.py 05 10 > /dev/null 2>&1
timeout 600 uv run --no-sync python gera_comparacao.py --sem-stills > /dev/null 2>&1
timeout 900 uv run --no-sync python qa79.py | cut -c1-300
md5sum renders/v1/yt_0079_preview_v1_540p15.mp4 renders/v2/yt_0079_preview_v2_540p15.mp4 | cut -c1-34
timeout 1200 uv run --no-sync python zip_gpt.py
echo FECHADO
