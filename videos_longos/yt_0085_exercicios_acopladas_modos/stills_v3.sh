#!/bin/bash
# stills 1920x1080 em cada marca (log_seco_<L>.txt): ./stills_v3.sh LOTE...
cd "$(dirname "$0")"
export RODADA=v3
for L in "$@"; do
  grep -h "^\[marca\]" log_seco_$L.txt | while read _ nome t; do
    tt=$(awk -v t="$t" 'BEGIN{printf "%.3f", t-0.002}')
    ./still.sh $L $tt $nome >> stills_v3_$$.log 2>&1
  done
done
echo FIM >> stills_v3_$$.log
