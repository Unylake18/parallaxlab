#!/bin/bash
# fechamento: re-render PB2 (540 e 1080 em paralelo) → montagens → master → stills PB2 → QA → emendas
cd /k/PycharmProjects/manim-fisica/videos_longos/yt_0089_reflexao_transmissao_ondas_2d
export RODADA=final PYTHONIOENCODING=utf-8
( timeout 9000 uv run --no-sync python render_lote1080.py PB2 > rl1080_PB2.txt 2>&1 ) &
( timeout 6000 uv run --no-sync python render_lote.py PB2 > rl_PB2.txt 2>&1 ) &
wait
uv run --no-sync python montar_final.py 540 > renders/final/log_montar_540.txt 2>&1
uv run --no-sync python montar_final.py 1080 > renders/final/log_montar_1080.txt 2>&1
U=videos_longos/yt_0089_reflexao_transmissao_ondas_2d
( cd /k/PycharmProjects/manim-fisica
  uv run --no-sync python videos/montar_master.py $U/renders/final/yt_0089_sem_audio_1080p30.mp4 $U/audio/narracao_v3.wav $U/renders/final/yt_0089_master_1080p30.mp4 > $U/renders/final/log_master.txt 2>&1
  uv run --no-sync python videos/montar_master.py $U/renders/final/yt_0089_sem_audio_540p15.mp4 $U/audio/narracao_v3.wav $U/renders/final/yt_0089_preview_com_voz_540p15.mp4 >> $U/renders/final/log_master.txt 2>&1 )
cp renders/final/yt_0089_sem_audio_540p15.mp4 renders/final/yt_0089_preview_final_540p15.mp4
NPAR=2 uv run --no-sync python stills_alvos.py PB2 > log_stills_fim.txt 2>&1
uv run --no-sync python qa_emendas89.py > /dev/null 2>&1
uv run --no-sync python qa89.py > /dev/null 2>&1
uv run --no-sync python qa_final89.py > /dev/null 2>&1
echo FIMFECHA > fim_fecha.txt
