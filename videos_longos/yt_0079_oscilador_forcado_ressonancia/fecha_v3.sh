#!/bin/bash
# v3: lotes em grupos de três (relógio por etapa em renders/v3/qa/cronometragem_v3.txt)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 RODADA=v3
CR=renders/v3/qa/cronometragem_v3.txt
grupo() { echo "GRUPO $* INICIO $(date +%T)" >> $CR
  for L in "$@"; do ( timeout 1700 uv run --no-sync python render_lote.py $L > rl_$L.txt 2>&1; echo "$L FIM $(date +%T) $(tail -n1 rl_$L.txt | cut -c1-120)" >> $CR ) & done
  wait; echo "GRUPO $* FIM $(date +%T)" >> $CR; }
grupo PH PB1 PB2
grupo PB3 PB4 PB5
grupo PS
echo TUDO_RENDER_FIM >> $CR
