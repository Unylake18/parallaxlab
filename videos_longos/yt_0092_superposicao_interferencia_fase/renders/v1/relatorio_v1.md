# Relatório · yt_0092 · FÍSICA II · EP. 20 · preview v1 (handoff v2)

## 1. Estado inicial e arquivos
`git status --short` inicial: `M AGENTS.md`, `M docs/roteiro_voz_elevenlabs_v4.md`, `M videos/entregas_registro.json`, `?? docs/livros/` e QA não rastreado do `vid_0031`. Nada disso foi tocado.
`main` local estava 74 commits atrás do `origin/main` (onde estão yt_0073–yt_0090 e `assets/fisica2/`). Não atualizei o checkout: o fast-forward sobrescreveria arquivos locais não rastreados (logs do yt_0026 e outros). Li os vídeos de Física II direto do `origin/main` (`git archive` para fora do repositório) e copiei o fundo da série para `fundo92/` dentro da unidade.

Criado (só dentro de `videos_longos/yt_0092_superposicao_interferencia_fase/`): `ficha.md`, `referencia/` (pacote do zip), `fundo92/`, `k92.py` (núcleo do kit do EP. 17), `a92.py` (aparato), `cuba3d.py`, `sec_h/a/b1/b2/b3/b4/s.py`, `cena.py`, `ancoras.json`, `gerar_ancoras.py`, `render_lote.py`, `gerar3d.py`, `fila_ps.sh`, `still.py`, `compara.py`, `quadros.py`, `montar.py`, `qa92.py`, `qa_emendas92.py`, `qa_montagem.py`, `threejs/cuba/` (`cena.html`, `r92.js`, `out_540/`, `out_1080/`, `timeline_960.json`), `media_*`, `renders/v1/`.

## 2. Lotes e portões
Tempos de render na ficha (seção Estado). Portões (`renders/v1/qa/`):
1. **Física** (`fisica_v1.txt`): Q/R/P = 8,000/4,000/0 mm e I/I₀ = 4/1/0; mapa nas boias 4,0000/1,0000/0,0000 (B3-2: 0/3/4); réguas do H1 2,000 : 1 : 0; soma = y₁ + y₂ com erro 0,000 px; B4-1 A_res 5,2915 mm, 70,89°, varredura 6,000 → 2,000 mm; fone 1,58 % e 138,2 %, cruza 100 % em 8,33 kHz. **OK**
2. **Escada**: Δr → δ → 2A cos(δ/2) → I/I₀, cada célula na caneta no seu gatilho. **OK**
3. **Mapa e hipérboles**: mapa pela fórmula exata, 1 px por pixel; hipérboles são Δr = const exatas, recortadas na cuba (erro só de amostragem do pixel, ≤ 0,5 px). **OK**
4. **Alinhamento 3D × Manim**: 716 quadros (PH 619, PS 97), desvio máximo 0,000 px (a câmera é calculada em Python e enviada ao Three.js; a mesma projeção prende réguas e rótulos). **OK**
5. **Gatilhos**: 98/98 na ordem da tabela, maior atraso 0,07 s. **OK**
6. **Caneta**: 247 escritas, FLASH 0, FadeIn de linha 0. **OK**
7. **Tamanhos e grade**: nada fora do quadro nem abaixo de −3,6 u; tabela × coluna sem sobreposição. **Parcial**: rótulos de desenho entre 16,4 e 17,5 px (AJUDA, F₂ ATRASADA, selo, 1 λ = 1 VOLTA, legendas de frase). Tratei como legenda (≥ 14 px; o menor tem 14,0 px). Contagens texto×linha (17) são rótulos sobre pílula escura em cima do mapa e das cristas. As 6 de texto×texto do B2-2 são falso positivo: o mesmo objeto contado duas vezes.
8. **Tela parada**: maior trecho 1,27 s. **OK**
9. **Dinâmica**: há movimento em 97–100 % dos quadros de cada lote. **OK**
10. **Emendas**: deslocamento 0 px nas 6 emendas, sem quadro preto. **OK**
11. **Comparação**: 17 pares em `qa/comparacao/` + `qa/prancha_alvos.jpg`.
12. **Montagem**: 17:32,33 = estimativa 3 p/s; 960×540, 15 fps, sem áudio. **OK**

## 3. Saídas
Preview: `renders/v1/yt_0092_preview_v1_540p15.mp4` (38 MB). QA: `renders/v1/qa/`. Stills 1080p: `renders/v1/still/`.

## 4. Three.js
Cuba (campo de altura, altura ampliada 1,5×, sem queda 1/√r), três boias de cortiça com aro âmbar, pinos que sobem e descem. 960×540: ~160 ms/quadro (619 + 97 estados); 1080p: 259 ms/quadro (stills). Alinhamento 0,000 px. Do EP. 17 reaproveitei a estrutura `cena.html` + `r89.js` (render por quadro com Playwright) e a Camada3D. A câmera agora vem pronta no spec.

## 5. Técnica por âncora e acabamento (§0.3)
- **H1 (3D)**: câmera 26° → 34°, não 18° → mais: a 18° as boias ficam escondidas atrás das cristas. Réguas e rótulos do Manim presos pela projeção.
- **S1 (3D → 2D)**: a cuba do gancho volta, sobe até a vista de cima exata e a água se dissolve no mapa de intensidade. Troca para o mapa 2D sem salto.
- **Resto em 2D**, com água viva (cristas a 1 u/s, vales tracejados) nas cubas. As boias "sobem" pelo raio aparente e por uma sombra de contato.
- Gráficos em modo osciloscópio depois do cursor (o tempo continua). Fileira de cinco boias no B2-2. Ponto âmbar que varre δ no B3-1 ("média ao longo das franjas"). Áreas do B3-1 que giram 180° e caem exatamente nos vales. Segmento λ que enrola no anel. Relógio de fase com leitura viva. Mapa em resolução cheia com cristas por cima. Retrato de Young. Alto-falantes. Fio com contas sobre a soma. Triângulo que varre uma volta com leitura de A_res.

## 6. Pendências e decisões a confirmar
- Rótulos de 16–17,5 px (portão 7) e texto sobre linhas do mapa, que ficou com pílula.
- B3-1: 0 a 4π com 1 u = π/2 ocupa 8 u. Ficou com origem em (−7,55; −2,9), fora do cruzamento inteiro, para não invadir a coluna.
- B4-2: o gráfico do fone ficou embaixo **à esquerda** (alvo 15). A tabela do §4.1 diz "à direita", mas ali está a coluna cheia.
- B3-2: não reabri a tabela com δ = kΔr + π; a conta fica na coluna. Texto corrigido para "O ANTIRRUÍDO DO FONE É ISSO" (a proposta diz "A ANTIRRUÍDO").
- R1: o mini-cartão no canto ficou com escala 0,72 (texto ≥ 14 px), cobrindo parte do desenho das frentes.
- B2-3: os valores 2,0 e 3,0 voam de pílulas com a conta (17,0 − 15,0 e 18,0 − 15,0) dentro da cuba, não de segmentos desenhados.
- S2: a pulsação da boia é esquemática no gráfico (prévia). A água usa a diferença de 2 %.
- Não feito, por ser outra fase: voz, SRT, 1080p, master, entrega, commit.
