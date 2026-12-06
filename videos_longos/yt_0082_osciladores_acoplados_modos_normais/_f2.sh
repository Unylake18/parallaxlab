export RODADA=v2 PYTHONIOENCODING=utf-8
for l in PB4 PB1 PS; do uv run python render_lote.py $l > _real_$l.txt 2>&1; done
echo FIM > _f2.fim
