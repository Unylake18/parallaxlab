#!/bin/bash
cd "$(dirname "$0")"
until [ "$(grep -c '^PB1 rc' fila_log.txt)" -ge 3 ]; do sleep 15; done
bash fila.sh PB4 PS
