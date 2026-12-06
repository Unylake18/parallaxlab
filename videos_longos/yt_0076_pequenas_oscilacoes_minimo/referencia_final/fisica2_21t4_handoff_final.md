# HANDOFF FINAL · yt_0076 · FÍSICA II · EP. 04 · 2.1-T4 (microcorreções + voz + 1080p + entrega)

Narração v1.2 fechada (refino Gemini conferido). EP. 04 CONFIRMADO pelo Kaio (2026-11-30). M8 decidido: NÃO exagerar.

## Etapa 1 · microcorreções de tela (preview 540p só dos beats afetados)
Referência: `fisica2_21t4_avaliacao_preview_v2.md` (M1–M8). Regras gerais da v2 continuam: nada cortado, texto ≥ 20 px, FadeIn de linha pronta = 0, sem efeitos novos.
M1 ampliar gráficos e descer eixo (B1-1, B1-2, B1-3, B2-1, B4-1, B4-2, B5-1); M2 caixa do R1; M3 LJ maior; M4 "COMPRIMENTO NATURAL"; M5 rótulo do pêndulo no arame; M6 arco de φ; M7 painéis ligados às janelas; M8 AFM (conforme decisão do Kaio).
Portão: reprocessar os mesmos QA da v2 (nada cortado, vazio, FadeIn, texto mínimo, 3D × Manim ≤ 2 px) só nos beats alterados e conferir quadros 1 a 1 nesses trechos.

### Detalhe das correções (coordenadas em unidades Manim, 1 u = 120 px a 1080p; evidência em `evidencias_preview_v2/NNNNs.jpg`)
- **M1** (0120–0300 s, 0750–0800 s, 0990–1020 s): no preview o eixo x desses gráficos fica em y ≈ −2,0 e nada ocupa y < −2,5. Mover a origem do gráfico para y ≈ −3,0 e ampliar o gráfico ~1,25× (largura final ≤ x = −0,8; altura até y = +2,4), mantendo a origem em cruzamento da retícula. Coluna de fórmulas intacta. Aceite: bounding box do gráfico ocupa y de −3,2 a +2,4 e nada abaixo de −3,6.
- **M2** (0075–0105 s, `evidencias_preview_v2/0075s.jpg`): o cartão do R1 tem conteúdo só na metade superior. Reduzir a altura do cartão para envolver as três linhas com 0,5 u de folga, centrado em y ≈ 0,5.
- **M3** (0750–0800 s): poço de LJ com r de 0,85 R₀ a 2 R₀ ocupando x de −7,0 a −0,8; no B4-2 inset de zoom 1,3× maior.
- **M4** (0555–0570 s): "COMPRIMENTO NATURAL" à direita da mola (x ≥ mola + 0,4 u), abaixo do tracejado, ≥ 8 px de qualquer linha da coluna.
- **M5** (0465 s): rótulo "PÊNDULO DE COMPRIMENTO R" ≥ 8 px do tracejado do pêndulo (deslocar o rótulo para a direita).
- **M6** (0675 s): arco amarelo e rótulo de φ no lado oposto à base da haste, sem tocar a barra.
- **M7** (0390–0405 s): tracejado fino de cada janela (×4, ×16) ao seu painel; curva da esquerda ~1,3× maior, dentro do quadro.
- **M8** (1095–1125 s): DECIDIDO, não exagerar a diferença. Desenho fiel; só distinguir as curvas por cor e espessura (haste tracejada azul-gelo, haste + superfície branca contínua) e manter as legendas "HASTE" e "HASTE + SUPERFÍCIE" com a cor da respectiva curva.
Quadro 735 s (≤ 0,5 s de palco vazio na troca B3-4 → B4-1): se for simples, desenhar o palco novo antes de trocar o título.

## Etapa 2 · voz
Texto: `fisica2_21t4_narracao_v1_2_final.md` (está dentro do zip, pasta `texto/`). Use a skill de narração do projeto (voz e modelo fixos, WAV contínuo, a cena segue a voz, nunca silêncio inserido nem corte por âncora; atraso ≤ 0,2 s). Orçar ~3 palavras/s (a narração v1.2 tem 3.572 palavras, ≈ 19:50). Gerar a narração completa direto, sem teste prévio para o Kaio ouvir. Pronúncia: téta, ômega, phi, lâmbda, gama; nunca ξ. A tela mostra a álgebra inteira; a voz conversa, sem ler número por número. Não citar vídeo não publicado.

## Etapa 3 · master 1080p
Render final CRF 14 (template/qualidade.py), master com a voz colada sem recompressão, legenda .srt separada (longo).

## Etapa 4 · entrega
`uv run python videos/entregar.py yt_0076` (pasta em `entregas/`: master, legenda, capa, audio/, texto/, manifesto, número 0076 no fim dos nomes). Não limpar rastro até a aprovação do Kaio.

## Relatório de entrega obrigatório
Arquivos alterados, QA de cada etapa, duração do master, CRF conferido, caminho em `entregas/`, pendências. Pare ao concluir.
