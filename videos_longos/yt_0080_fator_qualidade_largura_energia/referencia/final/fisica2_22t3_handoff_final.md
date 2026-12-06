# HANDOFF FINAL · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia
## microcorreções de tela v4 + voz da narração v1.4 + sincronia real + 1080p + master + entrega

> Para o **Claude Code** no repositório. O Kaio viu o preview v3 e a tela está aprovada com as 8 microcorreções do §2. A narração **v1.4** já passou pelo refino (Gemini e GPT, filtrado e conferido com a física) e **não muda**. Esta é a rodada **final, tudo de uma vez**: correções, preview de conferência, voz, sincronia, 1080p, master, legenda e entrega.
> **Leia o `AGENTS.md` primeiro.** Onde este arquivo e o `AGENTS.md` divergirem, vale o `AGENTS.md`.
> **Precedência no zip:** este handoff > `handoff_v3` > `handoff_v2` > `handoff_v1`. Alvos: `quadros_alvo_v3` (lado e cima) sobre `quadros_alvo_v2` (frente) sobre `quadros_alvo_v1` (os demais). Fala: **`fisica2_22t3_narracao_v1_4.md`** (22 âncoras, **120 gatilhos**, ≈ 20:51 a 3 p/s: estimativa, não alvo). Tela, coluna e matemática: proposta v1.2 e os handoffs anteriores. Avaliação desta rodada: `fisica2_22t3_avaliacao_preview_v3.md`.
> **Número:** `yt_0080` · **FÍSICA II · EP. 08** (provisório; se o Kaio mudar, troque só o nome da pasta e a ficha).
> "Sempre completo": não corte âncora, não tire degrau de conta, não acelere a escrita para caber.
> Não faça commit, branch nem push, salvo se o Kaio pedir.

---

## 0. Estado inicial
1. `git status --short`; guarde a saída. Preserve tudo (não apague `renders/v1`, `v2`, `v3`).
2. Reutilize `videos_longos/yt_0080_fator_qualidade_largura_energia/`, onde está o preview v3. Saída desta rodada: `renders/v4/` (conferência) e `renders/final/`.
3. Descompacte o zip **fora** do repositório, sem executar nada. Copie para `referencia/` só o que faltar. O preview v3 é a base: **não refaça o que não mudou**.
4. Fundo "fio de luz" nº 43, caneta, coluna em x = +0,6, mini-cartão e camada Three.js ortográfica: **os mesmos da v3**.

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação)
| Fase | O que | Saída |
|---|---|---|
| F1 | Microcorreções do §2 e troca dos gatilhos para os literais da v1.4 (§2.3) | cenas corrigidas |
| F2 | Preview 540p **só dos lotes mexidos** (PH? não; PA, PB2, PB3, PB4) + `montar.py` + QA do §3 | `renders/v4/qa/` e stills 1080p dos pontos alterados |
| F3 | Voz da narração v1.4 (§4) | WAV contínuo + marcas dos 120 gatilhos |
| F4 | Sincronia real: a tela segue a voz (§4.3), tempos por gatilho **medidos** | `ritmo_gatilhos.json` |
| F5 | Render 1080p (CRF 14 automático) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final (§5) e entrega com `uv run python videos/entregar.py yt_0080` (se não aceitar `yt_`, relate e siga `docs/entregas.md`) | pasta em `entregas/` |
Se F2 reprovar em algum portão, corrija **antes** de gastar voz. Se travar numa fase, pare nela e relate.

---

## 2. Correções de tela (F1)
### 2.1 P1: obrigatórias
| # | Onde | Problema (v3) | Correção e aceite |
|---|---|---|---|
| P1-1 | B4-2 **de lado** | `b = 0,40 (água)` (x ≈ 590–765 px, y ≈ 620) está **em cima** de `CRISTA ∝ 1/b` (x ≈ 670–850, y ≈ 638), durante toda a vista | Mova `CRISTA ∝ 1/b` para o vazio à direita (x ≈ 880 px, y ≈ 700), ≥ 0,2 u de qualquer curva; ou suba o rótulo da água ≥ 0,4 u. Aceite: nenhum texto sobre outro texto (medido por pixel, still 22 e quadros ao redor de 955 s) |
| P1-2 | B4-2 **de lado** | rótulo do marcador `b = 1,12` flutua 0,4 u acima do ponto | Cole ao ponto (≤ 0,3 u) e acompanhe o ponto enquanto ele anda, ≥ 0,2 u acima da crista |
| P1-3 | B4-2 **de frente** | eixo ⟨P⟩ (3 u de altura) e eixo b (profundidade, 5 u × sen 32°) caem na mesma vertical (x = 240 px); `⟨P⟩` e `b` ficam no topo da mesma linha | Separe: **ticks de b em régua à direita** (x ≈ 985–1040 px, na altura da base de cada perfil: 2,0 · 1,2 · 0,8 · 0,4 · 0,2 · 0,1, laranja-vermelho 14 px, fio de ≤ 0,3 u até a ponta direita do perfil) e título `b` acima do perfil do fundo; o eixo vertical da esquerda fica **só** de ⟨P⟩ com a marca `0,80 W`. O rótulo do marcador `b = x,xx` passa para a **esquerda** do eixo ⟨P⟩ (x ≈ 100–230 px) na altura do marcador. Alinhamento 3D × Manim ≤ 2 px |
| P1-4 | B4-2 **giro** (≈ 950 s) | no giro de câmera o rótulo `b = 0,11 · ⟨P⟩ = 0,73 W` fica parado e sobre o `⟨P⟩` | Esconda os rótulos do marcador durante cada giro (fade 0,3 s antes, volta 0,3 s após a parada) ou prenda-os ao ponto pelo `timeline.json` a cada quadro. Aceite: nenhum rótulo sobre rótulo em nenhum quadro do giro |
| P1-5 | A1 | `MAIS ATRITO` aponta para a curva mais baixa por um fio que **cruza a curva do meio**, e a do meio fica sem nome | Rotule as três por fios que não cruzam outra curva: `MENOS ATRITO` (alta), `ATRITO MÉDIO` (meio) e, só se a fala nomear, a baixa `MUITO ATRITO`. Gráfico centrado no eixo x = 0 (vazio simétrico lê melhor) ou, se mantiver o quadrante esquerdo, o vazio da direita deve ter função na fala |
| P1-6 | B4-4 | as ondas dos cartões são minúsculas (≈ 40 px) e encostam no rótulo de baixo | Área da onda ≥ 0,7 u de altura, ≥ 0,25 u de folga do rótulo; traçadas por cursor na fala |
| P1-7 | B2-1 | seta dupla de Δω ≈ 45 px, fina; `ω₀` colado ao pontilhado | Cabeças ≥ 8 px, traço ≥ 2 px; `ω₀` ≥ 0,15 u dos pontilhados |
### 2.2 P2: acabamento
Nenhum trecho de 2D com sobreposição de texto sobre texto ou linha (Q-SOBRE, §3). Revise B2-2, B3-1 e B4-3 nesse critério (estavam sem violação na v3; apenas confirme).
### 2.3 Gatilhos para a voz
A fala da preview era a v1.2. Troque os literais dos 120 `self.gat("…")` pelos trechos em **negrito** da v1.4, **mesma ordem e mesma contagem (120)**, uma âncora por vez. Se um literal novo mudar o ponto de disparo (ex.: B3-4 agora começa com "Agora olha o título aí em cima"), o evento de palco continua o mesmo; só o texto-gatilho muda. Nenhuma linha de coluna ou evento de palco novo ou removido. Conferência: `gatilhos_v4.txt` com 120/120.
### 2.4 Liberdade de acabamento
Os alvos fixam o quê, onde e de que cor; o acabamento é livre. Dentro destes limites, deixe o resultado **bonito e profissional**: easing e fluidez, espessuras, espaçamentos, desenho dos objetos e ícones, ajustes de até ~0,3 u. **Travados:** física e números, origens na retícula, coluna, paleta das grandezas, gatilhos, textos, ordem, conta inteira na caneta. **Proibido:** brilho, pulso, partícula, sombra, reflexo, ponto-rastro correndo, câmera passeando, elemento novo sem causa física. Diga no relatório o que melhorou.

---

## 3. QA da conferência (F2)
1. Os 13 portões da v3 (todos devem seguir passando; o de movimento pela política do v3: sem limiar de % de pixels, com a razão de cada trecho ≥ 4 s listada).
2. **Q-TROCA-TEXTO:** em nenhuma troca de legenda, rótulo ou linha existe um quadro com o texto antigo e o novo ao mesmo tempo. Prancha `troca_texto_v4.jpg`: 3 quadros por troca em **todas** as âncoras.
3. **Q-SOBRE:** nenhum texto cortado ou coberto por curva, seta, guia ou outro texto, medido por pixel; liste os casos entre 12 e 24 px. Confira B4-2 (três vistas e o giro), A1, B2-1, B4-3, B4-4.
4. **Q-VAZIO** ≤ 0,5 s.
5. Emenda entre lotes ≤ 1 px; alinhamento 3D × Manim ≤ 2 px (`alinhamento3d_v4.txt`).
6. Quadros do preview ao lado dos alvos nas cenas alteradas, no relatório.

---

## 4. Voz (F3 e F4)
Use a skill `gerar-narracao` e o `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags `[ ]` em inglês, uma por trecho. Se o ambiente não tiver a voz, relate e **pare na F2**; não substitua por outra voz.
### 4.1 Texto
Texto = **`fisica2_22t3_narracao_v1_4.md`** (22 âncoras). Gatilhos = trechos em **negrito**, literais, na ordem (120). **Não reescreva a fala.** Se uma frase sair estranha na voz, relate o trecho e a grafia que testou; não improvise.
### 4.2 Pronúncia
Letras latinas como na tela; ω = "ômega"; γ = "gama"; π = "pi"; nenhum "téta" nem ξ nesta narração. A fala quase não usa letra solta: "fator de qualidade", "constante de amortecimento", "constante da mola". Há **uma** letra, no B3-1 ("pela letra Q"), e "rádio a eme" no B4-3. Antes de gerar tudo, faça **uma amostra curta** de 5 trechos e confira: (1) "ômega zero ao quadrado"; (2) decimais "zero vírgula oito radiano por segundo" e "um vírgula vinte e cinco segundo"; (3) "pela letra Q" (B3-1); (4) "rádio a eme" (B4-3); (5) "pico de Breit-Wigner" (B4-1). Se "Breit-Wigner" ou "a eme" saírem estranhos, teste uma grafia fonética alternativa (por exemplo "Brait-Vigner"), diga qual usou e por quê, e siga.
### 4.3 Sincronia
- **WAV contínuo:** a cena segue a voz; **nunca** silêncio inserido e **nunca** corte por âncora.
- Atraso de cada gatilho ≤ **0,2 s**. Se a voz ficar mais longa que a animação, **estenda a espera da tela** (laço de física, cursor mais lento), não acelere a caneta.
- **Regenere `ritmo_gatilhos.json` com as durações reais do áudio** (o do preview foi estimado a 3 p/s). A caneta ocupa a fala: `t_pena = clamp(0,65 · dur, 0,8 s, 7,0 s)`, começando no início do gatilho; o resto é cursor/laço; curvas em ω ou t são traçadas em câmera lenta ao longo da fala que as descreve. Sem pulso, brilho ou ponto-rastro para "mexer a tela".
- Reporte a duração real da voz e a diferença para ≈ 20:51 (3 p/s).

---

## 5. Render, master, legenda e entrega (F5–F7)
- **1080p** pelo template (CRF 14 automático, H.264, yuv420p). Master = render com a voz colada **sem recompressão** (`videos/montar_master.py` ou o fluxo dos longos anteriores). Confira `crf=14.0` no stream (comando do `AGENTS.md`).
- Longo: **legenda `.srt` separada**, sem legendado embutido; gere do texto e da temporização reais da voz; sem emojis; a sigla AM pode aparecer escrita "AM" na legenda ("a eme" só na voz).
- QA final: os portões do §3 sobre o render final, mais: nenhum quadro com tinta fora de x ±7,65 e y −3,6…4,0; sem debug/índices; áudio sem clipping e sem silêncio > 1,2 s fora das pausas previstas; duração do master = duração da voz ± 0,1 s.
- Entrega: `uv run python videos/entregar.py yt_0080`; informe o caminho em `entregas/`. Série/EP/assunto: `FÍSICA II · EP. 08`, "Fator de qualidade, largura e energia" (ficha). **Não** rode `limpar_rastro.py` nem apague nada: o Kaio aprova a versão antes.
- Capas: não gere (o Kaio faz no gerador de capas).

## 6. Restrições que continuam valendo
Sem efeito visual novo; 3D = camada Three.js **ortográfica** (nada de Blender, nada de `ThreeDScene`); fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; origens em cruzamento inteiro; conta inteira na tela; caneta glifo a glifo, nada de FadeIn de linha pronta; sem numeração interna de módulo na tela ou na fala; sem rótulo de nível; sem livro nem autor citados; sem "próximo vídeo" (o S2 não o cita).

## 7. Relatório (uma vez, no fim, em pt-BR)
Arquivos alterados; resultado de cada portão com os números (incluindo Q-TROCA-TEXTO e Q-SOBRE); quadros do preview ao lado dos alvos; amostra de voz e pronúncia (o que foi testado, o que ficou); duração real da voz e do master; `crf=` conferido; caminho da pasta em `entregas/`; custo por quadro da camada Three.js; o que melhorou no acabamento; o que faltou ou não pôde ser verificado. Inclua o `git status --short` do início e do fim. Depois **pare**: sem nova fase, sem publicação.
