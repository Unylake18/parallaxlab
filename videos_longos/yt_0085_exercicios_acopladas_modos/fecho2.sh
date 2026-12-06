#!/bin/bash
cd "$(dirname "$0")"
P="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=v1
./fila.sh PE3
$P gera_comparacao.py 20 24 25 > log_cmp_fecho2.txt 2>&1
$P gera_comparacao.py --sem-stills >> log_cmp_fecho2.txt 2>&1
$P montar.py v1 > log_montar.txt 2>&1
$P qa_emendas85.py > log_emendas.txt 2>&1
$P qa_montagem.py > log_qam.txt 2>&1
$P qa_vazio.py renders/v1/yt_0085_preview_v1_540p15.mp4 v1 > log_vazio.txt 2>&1
$P qa85.py > log_qa85.txt 2>&1
echo FECHO_OK >> log_qa85.txt
