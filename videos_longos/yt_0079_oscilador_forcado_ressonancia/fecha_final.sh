#!/bin/bash
# final: preview dos lotes mexidos em grupos de três (relógio em renders/final/qa/cronometragem_final.txt)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=final
CR=renders/final/qa/cronometragem_final.txt
grupo() { echo "GRUPO $* INICIO $(date +%T)" >> $CR
  for L in "$@"; do ( timeout 1700 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1; echo "$L FIM $(date +%T) $(tail -n1 rl_$L.txt | cut -c1-120)" >> $CR ) & done
  wait; echo "GRUPO $* FIM $(date +%T)" >> $CR; }
grupo PH PA PB1
grupo PB2 PB3 PB4
grupo PB5 PS
echo TUDO_RENDER_FIM >> $CR
