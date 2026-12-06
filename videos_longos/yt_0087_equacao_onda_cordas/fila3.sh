#!/bin/bash
cd "$(dirname "$0")"
until [ "$(grep -c '^PS rc' fila_log.txt)" -ge 2 ]; do sleep 20; done
bash fila.sh PB1 PB4 PB5
