Série pública: **FÍSICA II · EP. 12**

# CADEIA DE N MASSAS E A CORDA

```
id: yt_0084
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T3 (teoria)
referencia: Moysés vol. 2 §4.6 (p. 88–94), §5.7 (p. 114–115); Sears vol. 2 §15.8 (Ex. 15.7); Feynman vol. 1 §49-4, §49-5 (consulta)
3d_threejs: nenhuma (cadeia, corda e painéis são 2D)
solido_3d: nenhum do arsenal Blender (cadeia e corda são 2D por natureza)
valores: bancada m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m (ω = 4,0 e 8,0 rad/s); corda F_T = 2,0 N, μ = 2,0 kg/m, L = 1,0 m (v = 1,0 m/s); N = 3: a = 0,25 m, m = 0,50 kg, ω₀ = 4,0 rad/s, ω = 3,06 / 5,66 / 7,39 rad/s
fala: referencia/referencia/fisica2_23t3_narracao_v2.md (116 gatilhos, 4.001 palavras); âncoras estimadas a 3 p/s (ancoras.json, 22:24,68)
kit: k84.py (cópia do k83) + p84.py (cadeia RK4, corda viva, plano de configuração, painel ω × n, matrizes, glyph map automático)
```

## Estado

- Fase aberta: **preview silencioso v1** (960×540 / 15 fps + stills 1920×1080 só para QA). Sem voz, SRT, 1080p, master, entrega.
- Padrão Física II: já existente no repositório (`assets/fisica2/fundo.py`); nada global criado. Bancada: Banc do k83 (mesma geometria do yt_0082), copiada.
- PB2 (B2-1…B2-5): seco 97 s · manim 584 s; QA limpo (flash 0, FadeIn 0, borda 0, sobreposição 0); alvos 11–15 conferidos.
- PB1 (B1-1…B1-4): seco 58 s · manim 484 s; QA limpo; alvos 06–10 conferidos.
- PB3 (B3-1…B3-4): seco 44 s · manim 379 s; QA limpo; alvos 16–19 conferidos (v1.1: seno do B3-2 balança com cos ω₁t).
- PB4 (B4-1…B4-4): seco 59 s · manim 446 s; QA limpo; alvos 20–23 conferidos.
- PH · PA · PS: manim 113 s · 150 s · 145 s; QA limpo; alvos 01–05, 24, 25 conferidos.
- Montagem v1 (03/12): `renders/v1/yt_0084_preview_v1_540p15.mp4` (22:24,73; estimativa 22:24,68); emendas 0 px (6/6). QA v1: 12/12 portões (`renders/v1/qa/portoes_v1.txt`).

### Preview v2 (04/12) — rodada de correções do handoff `handoff_preview_v2`
- Lotes re-renderizados: PB2 (seco 85 s · manim 604 s), PB3 (62 · 466), PB4 (81 · 562), PA (50 · 231), PH (50 · 197), PS (36 · 216); PB1 inalterado (copiado do v1, 0 px de emenda).
- Montagem v2: `renders/v2/yt_0084_preview_v2_540p15.mp4` (22:24,73); emendas 0 px (6/6); QA v2: `renders/v2/qa/portoes_v2.txt` (12/12), `comeco_v2.txt/jpg` (começo de âncora), 25 comparações com os alvos v3 em `renders/v2/qa/comparacao`.
- Mudanças: B2-1 lupa = foto congelada da mesma corda (círculo + chamadas), corda volta a andar ao fechar; B2-5 gesto do puxão (seta PUXA 4 cm, fantasma, solta) e barras α em moldura própria; B3-2 rótulos sobre placa abaixo do eixo, SOMA DAS VIZINHAS, seno respirando (0,8 + 0,2 cos ω₁t); R1 cartão mais alto e violão inteiro dentro; B4-1 anel turquesa e π violeta; B4-3 moldura junto da 1ª linha, contrabaixo de traço novo e maior com chamada; B4-4 mini-cartão 0,65, fichas mais altas, TETO sem seta; S1 linhas mais espaçadas; S2 corda e pulso desde o 1º quadro; A1 bancada em fase logo após o título + textos à direita; H1 corda e mostrador no 1º quadro.

### Final (04/12) — handoff final: 12 correções + voz + sync + 1080p
- Correções 1–12 aplicadas (B2-5 gesto com soltura; painel ω×n com arco N = 3 contínuo B3-4 → B4-1; palco centralizado que desliza no B3-1/B3-2; vetor y em barras vivas no B2-2/B2-3; bancada 0,8 do B1-1 ao B1-4 com painel x(t); molduras junto do 1º conteúdo; B3-2 redesenhado; rótulo da lupa à esquerda; rótulo `a` afastado; faixas do H1 no N = 7; S1 espaçado; QA com alvos v3).
- Voz: narração v3 (4.471 palavras), ElevenLabs v4, voz qw7jgPZWOKrl10GsjQ82, WAV `audio/narracao_final.wav` 1402,80 s (23:22,8; razão voz/estimativa 0,934). "capa" saiu como "kappa" no STT; legenda escreve "kappa". Alinhamento forçado: 4.473/4.473 palavras, 116/116 gatilhos, atraso máximo +0,20 s.
- Render 1080p30 (CRF 14.0): PH 873 s · PA 976 s · PB1 2786 s · PB2 3218 s · PB3 2226 s · PB4 2511 s · PS 971 s. Master `renders/yt_0084_master_1080p30.mp4` (1402,67 s de vídeo × 1402,80 s de áudio). Legenda `legenda.srt` (374 blocos).
- QA (`renders/v3/qa/portoes_v3.txt`): 12 portões do handoff base + 15 e 16 passam; 13 (começo de âncora) falha só no S1 (metade direita vazia por desenho). 14 (moldura vazia ≤ 0,3 s) não foi medido por script.
