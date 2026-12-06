Série pública: **FÍSICA II · EP. 13**

# EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS

```
id: yt_0085
formato: longo_horizontal
natureza: exercicios_integradores
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Oscilações acopladas e modos normais
modulo: 2.3-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 4, problemas 14–18 (gabarito com erros de digitação no P.16, P.17 e P.18; a tela usa a versão correta) e §4.6, §5.7; Sears vol. 2, Q13.7 e Exercício 15.40, §15.8, §16.7; Feynman vol. 1 §49-4, §49-5 (consulta); dados medidos do CO₂ (2349, 1285/1388 e 667 cm⁻¹). Livros só na descrição, nunca na tela nem na fala.
3d_threejs: camada ortográfica por quadro dos aparatos (bancada de três molas, carrinhos no trilho, pêndulos acoplados, massas penduradas, fio de contas, corda de piano, moléculas N₂/O₂/CO₂); nenhuma cena com câmera
solido_3d: nenhum do arsenal Blender (primitivas simples)
fala: referencia/fisica2_23e1_narracao_v1_1.md; âncoras estimadas a 3 p/s (ancoras.json): 25 âncoras, 159 gatilhos, 5.315 palavras, 29:44,17
```

## Convenções registradas
- Números só de desenho (não aparecem como dado): ω₁ = 4 e ω₂ = 8 rad/s no E3-1; ω = 7 rad/s no E9-1 (rótulo GEO).
- Coluna em MathTex 27 (≈ 23 px a 1080p) e Space Grotesk 16,5 (≈ 19 px), constantes no vídeo todo; linha que passa de x = 7,6 quebra em sublinha com o mesmo gatilho; rolagem na 9ª sublinha (ficam as 3 últimas).
- Cartão DADOS de duas linhas com altura 1,0 (1,25 levaria a base a y = −3,85, abaixo do limite −3,6 do portão 1).

## Estado
- **Handoff final (05/12) — correções v3 + voz + sync + 1080p30:** voz ElevenLabs v4 (`audio/narracao_v1_2.wav`, 32:04,4 = 1924,4 s, 5930 palavras, narração v1.2 em `referencia/`), 159/159 gatilhos pelo alinhamento forçado (`alinhamento_palavras.json` → `ancoras.json` reais), 7 lotes 1080p30 CRF 14 (`render_lote1080.py`, `fila1080.sh`), `montar_final.py` (carimbos reescalados por lote, sem recodificar) → `renders/final/yt_0085_master_1080p30.mp4` + `legenda.srt`. As 18 correções do §2 aplicadas (determinante com linha 1/coluna 1 a 35 %, moldura só no menor 3×3; setas de força e velocidade presas aos corpos; frações empilhadas; barras do E2-2; ondas separadas do E10-3; kit 3D oblíquo 0,25 u com esfera Lambert; H1 com a pergunta fixa; A1 em x = 120…1800; H2 centrado; envoltória do E4-1; `f₁`/`n = 24` do E8-1; `CM` no E1). QA em `renders/v3/qa/` (`qa_final_v3.txt`, `resumo_portoes_v3.txt`). Backup da 1ª rodada de lotes em `renders/final_rodada1/`.
- **Rodada v2 (handoff v2, correção do preview) — 04/12:** `renders/v2/yt_0085_preview_v2_540p15.mp4` (29:44,67; 26.770 quadros); 18/18 portões (`renders/v2/qa/resumo_portoes_v2.txt`): grade 0,5 u (bolas y = 1,2 e origem (−7, −1,5) do E4-2 fixadas no §2 do handoff), sobreposição 0, fantasma 3D 0, contraste mín. 3,6 : 1, tela parada 3,5 %, A1 sem trecho ≥ 6 s. Kit único de mola (8 espiras; o fio afina quando a mola comprime além do passo), blocos #0B2A36 com aro rosa, hachura do teto no Manim. 25/25 comparações em `renders/v2/qa/comparacao` (alvos 13, 14, 15, 16, 22 do `quadros_alvo_v2`). Zip: `renders/v2/yt_0085_preview_v2_avaliacao.zip`. Backups v1: `*_v1.py`, `threejs/cena_v1.html`.
- Fase anterior: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/`).
- Kit: portado do yt_0081 (k81 → k85, u81 → u85, k81_3d → k85_3d, render_lote/ped3d/still/compara) + `x85.py` (bancada, pêndulos, plano de configuração, cartão DADOS, rolagem, moldura de equação partida, linha alta da matriz 4×4) + `fis85.py` (soluções exatas e RK4).
- P3D: `threejs/cena.html` novo (Lambert, vista fixa de 6°, plano z = 0 = quadro do Manim): linha (bancada/carrinhos), pendulos, penduradas, contas, piano, molecula, martelo. Alinhamento medido no pixel do aro rosa ≤ 0,58 px (`align85.py`).
- Lotes (540p15, render final v1; seco · 3D · Manim): PH 119 s · PA 365 s · PE1 893 s · PE2 1141 s · PE3 908 s · PE4 803 s · PS 349 s. 3D: 27.010 quadros a 540p, ≈ 30 ms/quadro.
- Montagem v1: `renders/v1/yt_0085_preview_v1_540p15.mp4` (26.770 quadros = 29:44,67); emendas 6/6 sem deslocamento; Q-VAZIO 0.
- QA (`qa85.py` → `renders/v1/qa/resumo_portoes_v1.txt`): 13/13 portões; tela parada 4,9 % (trechos ≥ 6 s só na abertura A1 e no CTA); 159 gatilhos, atraso máx +0,13 s; 25/25 comparações em `renders/v1/qa/comparacao` + `prancha_alvos.jpg`.
- Desvios registrados: cartão DADOS de 2 linhas com 1,0 u de altura (limite −3,6 u); bancada do E2-2 fica em y = 1,3 (continuidade com o E2-1; alvo 1,4); E1 o par sai antes do fim da âncora (borda do trilho); E3-1 v e E9 rótulos ajustados ≤ 0,3 u; S1 ganhou miniatura viva da troca do E4 (portão 7, a proposta pedia miniaturas); H1 a pergunta antiga vira a nova aos 2 s e desce no H.3 (voo); S2 ω₀ do pulso escolhido para ele voltar a 1/3 do fio no quadro final; E6-1 a substituição β = (2 − s)α é um voo (não glyph map).
- Armadilhas: a Space Grotesk não tem ω nem μ (sai quadrado) → rótulo misto `selo_lm`; deepcopy do FadeOut falha se o mobject guardar a cena/Rel (guardar só lambdas); STILL .3f pega o play seguinte (gera_comparacao usa t − 0,002); 3 processos Manim em paralelo dão MemoryError (no máximo 2 filas).
