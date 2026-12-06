#!/bin/bash
# renderiza os lotes pedidos em sequência (repete uma vez se faltar o mp4). uso: ./fila.sh NOME LOTE…
cd "$(dirname "$0")"; N=$1; shift; : > fila_$N.txt
for L in "$@"; do for k in 1 2; do rm -f media_$L/videos/cena/540p15/$L.mp4; ./render.sh $L >> fila_$N.txt 2>&1; [ -f media_$L/videos/cena/540p15/$L.mp4 ] && break; done; done
