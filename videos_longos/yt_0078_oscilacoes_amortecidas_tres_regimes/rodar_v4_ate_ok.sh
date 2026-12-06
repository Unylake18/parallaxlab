#!/bin/bash
# roda o lote até o log real mostrar "pedidos sem PNG: 0" (cena.html editado por outro fork no meio zera o 3D)
cd "$(dirname "$0")"
for L in "$@"; do
  for i in 1 2 3; do
    RODADA=v4 uv run --no-sync python render_lote.py $L > rl_v4_$L.txt 2>&1
    if grep -q "pedidos sem PNG: 0" log_$L.txt; then break; fi
    echo "[$L] tentativa $i com 3D vazio" >> rl_v4_tentativas.txt
  done
  cp media_$L/videos/cena/540p15/$L.mp4 renders/v4/$L.mp4
done
echo FIM > rl_v4_fim.txt
