#!/bin/bash
# handoff final · 540p15 de todos os lotes com o relógio da voz real (2 filas; refaz uma vez se cair)
cd "$(dirname "$0")"
export RODADA=final
fila() { for C in "$@"; do for k in 1 2; do ./render.sh $C >/dev/null 2>&1; [ -f media_$C/videos/cena/540p15/$C.mp4 ] && grep -aq "Rendered $C" log_$C.txt && ! grep -aq "Error:" log_$C.txt && break; done; echo "[540] $C $(tail -n 1 log_$C.txt)" >> renders/final/qa/fila540.txt; done; }
: > renders/final/qa/fila540.txt
fila PB2 PB4 PA PS &
fila PB3 PB1 PB5 PH &
wait
echo "[fim]" >> renders/final/qa/fila540.txt
