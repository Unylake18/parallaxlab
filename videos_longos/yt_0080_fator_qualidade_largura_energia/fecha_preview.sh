#!/bin/bash
# remonta o preview v5 e roda o QA completo (rodada atual em $RODADA)
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1 RODADA=${RODADA:-v5}
P="uv run --project ../.."
$P python montar.py $RODADA | tail -1
for s in qa_emendas80 qa_vazio qa_montagem; do $P python $s.py > /dev/null 2>&1; done
$P python gera_comparacao.py "$@" > renders/$RODADA/qa/log_comparacao_fecha.txt 2>&1
$P python qa_troca_texto.py > /dev/null 2>&1
$P python qa80.py > renders/$RODADA/qa/log_qa80.txt 2>&1
grep -E "^ ?[0-9]+ " renders/$RODADA/qa/log_qa80.txt | cut -c1-170
head -1 renders/$RODADA/qa/troca_texto_v5.txt
cat renders/still/log_*.txt | grep -E "^\[sobre-t" | cut -c1-150
