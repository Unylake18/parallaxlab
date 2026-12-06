#!/bin/bash
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
P=../../.venv/Scripts/python.exe
$P montar.py 2>&1 | tail -1
$P qa_vazio.py 2>&1 | head -1
$P qa_emendas81.py 2>&1 | grep -c "OK (≤ 1 px)"
$P qa_montagem.py > /dev/null 2>&1
rm -f renders/still/*.png
timeout 6000 $P gera_comparacao.py 2>&1 | tail -2
$P align81.py 2>&1 | tail -2
$P qa81.py 2>&1 | tail -20
cat renders/v3/qa/tela_parada_v3.txt
