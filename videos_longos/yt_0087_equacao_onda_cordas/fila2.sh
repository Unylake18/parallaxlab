#!/bin/bash
cd "$(dirname "$0")"
until grep -q "^PB3 rc" fila_log.txt; do sleep 20; done
bash fila.sh PH PB1 PA PB2 PS PB4
