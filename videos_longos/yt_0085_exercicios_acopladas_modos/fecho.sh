#!/bin/bash
# yt_0085 · fecho do preview v1: stills que mudaram, prancha, montagem e QA
cd "$(dirname "$0")"
P="K:/PycharmProjects/manim-fisica/.venv/Scripts/python.exe"
export PYTHONIOENCODING=utf-8 RODADA=v1
$P gera_comparacao.py PE3 PA PS > log_cmp_fecho.txt 2>&1
$P gera_comparacao.py --sem-stills >> log_cmp_fecho.txt 2>&1
$P montar.py v1 > log_montar.txt 2>&1
$P qa_emendas85.py > log_emendas.txt 2>&1
$P qa_montagem.py > log_qam.txt 2>&1
$P qa_vazio.py renders/v1/yt_0085_preview_v1_540p15.mp4 v1 > log_vazio.txt 2>&1
$P qa85.py > log_qa85.txt 2>&1
echo FECHO_OK >> log_qa85.txt
