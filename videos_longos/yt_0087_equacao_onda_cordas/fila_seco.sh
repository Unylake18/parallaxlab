#!/bin/bash
cd "$(dirname "$0")"
export RODADA=final PYTHONIOENCODING=utf-8
: > fila_seco_log.txt
for L in "$@"; do
  timeout 3000 uv run --no-sync python render_lote.py $L --seco > rs_$L.txt 2>&1
  echo "seco $L rc=$? $(grep -E 'deriva|estouro' log_seco_$L.txt | tr '\n' ' ')" >> fila_seco_log.txt
done
echo FIMSECO >> fila_seco_log.txt
