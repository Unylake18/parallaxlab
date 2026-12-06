#!/bin/bash
# refaz stills selecionados (nomes de marca) com o código final: ./stills_sel.sh 04_E1_carrinhos 10_E4-2_energia ...
cd "$(dirname "$0")"
export RODADA=v3
for n in "$@"; do
  linha=$(grep -h "^\[marca\] $n " log_seco_P*.txt | head -1)
  lote=$(grep -l "^\[marca\] $n " log_seco_P*.txt | head -1 | sed -E 's/log_seco_(P[A-Z0-9]+)\.txt/\1/')
  t=$(echo "$linha" | awk '{printf "%.3f", $3-0.002}')
  ./still.sh $lote $t $n >> stills_sel2.log 2>&1
done
echo FIM >> stills_sel2.log
