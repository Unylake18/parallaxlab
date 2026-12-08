Série pública: **FÍSICA II · EP. 19**

# EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS

```
id: yt_0091
formato: longo_horizontal
situacao: entregue 2026-12-07
natureza: exercicios_integradores
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 5 problemas P1, P2, P4, P8, P9 e cap. 6 P9; Sears vol. 2 cap. 15: 15.3, 15.8, 15.9, 15.12, 15.17, 15.20 (+Q15.12), 15.22, 15.26, 15.40, 15.51, 15.52, 15.58, 15.63, 15.66; dado externo: profundidade do oceano ≈ 5 km. Livros só na descrição, nunca na tela nem na fala.
3d_threejs: nenhum (palcos 2D ortográficos no Manim; a corda pendurada do H1/E5 e a cuba do E10-1 ficaram em 2D porque os alvos já resolvem a leitura)
solido_3d: nenhum do arsenal Blender
fala: referencia/fisica2_24e1_narracao_v2.md; âncoras estimadas a 3 p/s (ancoras.json): 33 âncoras, 154 gatilhos, 6.923 palavras, 38:44,18
```

## Convenções registradas
- Kit: `k91.py` / `u91.py` / `x91.py` copiados do k85/u85/x85 (yt_0085) sem a camada Three.js; `c91.py` = aparatos 2D novos
  (corda de contas viva, mão, suporte, poste, teto, haste com anel, bloco, cronômetro, formiga, diapasão, boia, cartão DADOS do
  handoff, objeto `Viva`); `fis91.py` = física exata de cada âncora (autoteste 12/12: `python fis91.py`).
- Cartão DADOS: x −7,4…−0,5, topo em y = −2,55; com 3 linhas o topo sobe para a base não passar de −3,58 (portão 1).
- A Space Grotesk não tem Λ, λ, ω, μ: título do E3-1 por extenso (`VELOCIDADE, COMPRIMENTO DE ONDA E FREQUÊNCIA`); gregos sempre em MathTex.

## Estado
(uma linha por lote; preview silencioso 960×540 / 15 fps, rodada v1)
- PH (H1) · render 337 s (seco 128 + Manim 209) · QA ok (flash 0, borda 0, caixa 0); alvo 01.
- PA (A1, H2) · render 483 s · QA ok (1ª rodada reprovada: título em 2 linhas e etiqueta fora da tela; corrigido); alvos 02–03.
- PE1 (E1-1…E4-2) · render 2472 s (seco 447 + Manim 2025) · QA ok depois de 3 rodadas (FLASH do rótulo do bloco, seta da mão fora da tela, linhas longas, 6 caixas encostadas); alvos 04–11.
- PE2 (E5-1…E7-2) · render 1293 s · QA ok (FadeIn do anel trocado); alvos 12–17.
- PE3 (E8-1…E10-3) · render 1316 s · QA ok (rótulos do E10-3 reposicionados; ANTES = título do E7-2 na emenda); alvos 18–24.
- PE4 (E11-1…E13-2) · render 438 s (re-render) · QA ok (cartão DADOS com linha 0,04 u mais baixa; marcas do espectro ≥ 14 px; ANTES na emenda); alvos 25–31.
- PS (S1, S2) · render 693 s · QA ok; alvos 32–33.
- 06/12 · montagem v1: renders/v1/yt_0091_preview_v1_540p15.mp4 (34.868 quadros = 38:44,53; estimativa 38:44,18); emendas 6/6 sem deslocamento, Q-VAZIO 0; 13/13 portões (renders/v1/qa/resumo_portoes_v1.txt). Pendências: 11 trechos parados de 6–15 s no início de exercícios (12,8 % de tela parada no total) e 4 gatilhos com atraso de 0,47–0,80 s.
- 06/12 · rodada v2 (delta da avaliação do Produção, itens 1–14): origens dos gráficos em cruzamentos inteiros, palcos alinhados (topo em y = 2,5), aparato vivo desde o 1º segundo, defeitos pontuais de PE1–PE4 e S1, 4 gatilhos reencostados (atraso máx. +0,27 s). Renders: PE1 3009 s · PE2 1840 s · PE3 920 s (última rodada) · PE4 1683 s · PS 566 s. Montagem: renders/v2/yt_0091_preview_v2_540p15.mp4 (34.868 quadros = 38:44,53); emendas 6/6 sem deslocamento, Q-VAZIO 0; 13/13 portões; 33/33 comparações com os alvos; tela parada 4,3 %, nenhum trecho ≥ 6 s.
- **Desvio da tabela §4.1 do handoff (regra da avaliação v1, item 1):** origem de eixo em x inteiro e y inteiro. E1-1 (−7; +1 e −1), E1-2 (−7; 0), E2-2 (−3; −1), E3-2 (−6; −1), E5-2 (−4; −1; corda com escala 0,7 u/m), E7-1 (−7; −1 e −3; −1), E8-1 (−7; −1), E10-3 (−7; −1), E12-1 (−7; −1), E12-2 (−7; 0), E13-1 (−7; −2). Larguras 5,5 u (E1-2) e 3,6 u (E3-2) mantidas porque λ do gráfico depende delas. E10-2: palco cresceu ≈ 1,2× (não 1,5×).
- 07/12 · FINAL: voz ElevenLabs v4 (narração v3, 117 parágrafos, 42.078 caracteres; WAV 40:13,92 = 2413,92 s, 3 % abaixo da estimativa de 41:36), alinhamento e transcrição fora da máquina (rede bloqueada aqui); âncoras pela voz (154/154 gatilhos, atraso máx. +0,20 s); 8 microcorreções do handoff final; render 1080p30 por lote (PH 349 s · PA 845 s · PS 552 s · PE4 3889 s · PE2 4351 s · PE3 4953 s · PE1 5591 s); master renders/final/yt_0091_master_1080p30.mp4 (CRF 14.0, 72.418 quadros = 2413,93 s, vídeo×WAV 0,33 quadro); legenda.srt (644 faixas, ≤ 2 linhas × 42). QA em renders/final/qa/resumo_final.txt. Pendências: gate 17 (faixa y 290–490 vazia em A1 e S2, cartões de título e CTA) e um trecho parado de 4,0 s em A1.
