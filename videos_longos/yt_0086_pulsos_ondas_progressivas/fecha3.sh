#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v2
( for L in PH PA PB1 PB2; do uv run --no-sync python render_lote.py $L --seco > rs_$L.txt 2>&1; done ) &
./fila_render.sh PB3 PB4 PS
wait
for par in "PA 04_A1_mapa_modulo" "PB3 17_B3-4_mina" "PB3 18_B3-5_bloco" "PB4 19_B4-1_conta_e_onda" "PS 22_S2_cta"; do
  set -- $par
  T=$(grep "^\[marca\] $2" log_$1.txt | awk '{print $3}')
  uv run --no-sync python still.py $1 $T $2 > log_still_$2.txt 2>&1
done
uv run --no-sync python montar.py v2 > log_montar.txt 2>&1
uv run --no-sync python qa_emendas86.py > log_emendas.txt 2>&1
uv run --no-sync python qa_montagem.py > log_qam.txt 2>&1
uv run --no-sync python compara.py > log_cmp.txt 2>&1
uv run --no-sync python qa86.py > log_qa86.txt 2>&1
uv run --no-sync python qa_v2.py > log_qav2.txt 2>&1
echo "fecha3 terminou" >> fila_log.txt
