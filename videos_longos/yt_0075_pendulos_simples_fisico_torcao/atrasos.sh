#!/bin/bash
# yt_0075 · gatilhos em negrito com atraso fora de ±0,2 s numa passada (log_seco_<LOTE>.txt). uso: ./atrasos.sh LOTE
cd "$(dirname "$0")"
grep -B1 "^\[gatilho-b\]" "log_seco_$1.txt" | grep "^\[gatilho\]" | awk '{for(i=1;i<=NF;i++) if($i=="atraso"){v=$(i+1); gsub(/[s)]/,"",v); if (v+0>0.2 || v+0<-0.2) print}}'
grep -E "flash-total|largura|estouro|Traceback|Error" "log_seco_$1.txt" | head -5
