# HANDOFF v2 · yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância · PREVIEW v2 (silencioso)

> Handoff para o **Claude Code** no repositório. Leia este arquivo, o `AGENTS.md` e, para tudo o que **não** mudou, o `fisica2_22t2_handoff_v1.md` (no zip, em `referencia/`). Este v2 só diz o que mudar e por quê.
> **Fase aberta: preview v2, silencioso, 960×540 / 15 fps.** Sem voz, SRT, 1080p, master, entrega, commit, branch nem push.
> **Unidade:** `videos_longos/yt_0079_oscilador_forcado_ressonancia/` **já existe** (preview v1 montado em `renders/v1/`). Continue nela; **não recrie**. Rode `git status --short` e guarde a saída. Grave o v2 em `renders/v2/` e **não** apague o v1.
> **Narração:** a mesma v1.1. Não mexa na fala nem nos gatilhos (112). Se uma cena trocar de lugar, o gatilho continua o mesmo.

## 0. Por que existe o v2 (avaliação do preview v1, 2026-12-02)
O v1 passou nos 13 portões, mas o Kaio reprovou o desenho: "melhorar muito as representações do 3D, tudo alinhado na grade, sem poluir, legível, sem sobreposição". O arquivo `fisica2_22t2_avaliacao_preview_v1.md` (no zip) tem o quadro a quadro. Resumo do que reprovou:
1. Bancada e motor só na metade esquerda; disco do motor **cortado na borda esquerda** (58 s).
2. Gráficos baixos (~35 % da altura), eixos sem padrão (B4-3 sem marcas, B4-4 com marcas cobertas pela curva).
3. **B4-4:** rótulo `SEM ATRITO` fixo enquanto a curva muda de significado; curva desenhada duas vezes; conclusão vermelha antes da prova.
4. **B5-1:** a caixa da máquina continua inclinada a 1.200 rpm, contra "inércia manda, calma".
5. **B5-2 (taça, o 3D que o Kaio apontou):** pequena (180 px), vazada e chapada; a deformação prometida não se vê; linha-guia diagonal de ~400 px; "rachado" é um zigue-zague solto no meio do vidro.
6. Texto do cartão `ENSINO MÉDIO` com ~12 px; ícones do B5-3 de tamanhos diferentes e rótulos que mudam de linha durante a cena.
7. **Tela parada:** o portão 7 do próprio QA do v1 deu FALHOU (critério pixels 13,7 %; critério 2 fps 33,9 %, 32 trechos ≥ 4 s). A justificativa "há movimento numa área pequena" não basta: na tela a cena parece parada.

## 0.1 Liberdade de acabamento (leia antes dos alvos)
Os alvos v2 (`referencia/quadros_alvo_v2/`) são feitos em matplotlib e **fixam o quê, onde e de que cor**, não o acabamento. **Você tem liberdade para fazer algo top e bonito** em todas as representações:
- **Livre:** o desenho dos objetos e ícones (carro, alto-falante, rádio, ponte, bancada, motor com biela, máquina de lavar, balanço com a mão, taça), a espessura e a elegância das curvas, a malha, o material e a espessura de parede do 3D (translúcido, sem arame denso), o easing e a fluidez, o acabamento dos cantos, e ajustes finos de até **0,3 u** de posição.
- **Travado:** a física e os números (EDO, valores congelados); as **origens e centros na retícula** (cruzamentos inteiros) da tabela §2; a coluna da conta; a paleta; os gatilhos; a conta inteira na caneta; e a proibição de efeitos novos (brilho, pulso, partícula, sombra projetada, reflexo, estilhaço, câmera passeando; veja o §6).
- Se o seu acabamento ficar melhor que o alvo, **faça o seu**; se ficar pior, siga o alvo. No relatório, liste **o que você melhorou** em cada cena.

## 1. Regras novas (valem para o vídeo todo)
1. **Legibilidade:** nenhum texto abaixo de **24 px a 1080p** (12 px no preview de 540p); marcas e números de eixo, **20 px**. Nunca reduzir texto por escala: linha longa quebra em sublinha com o mesmo gatilho. O cartão `ENSINO MÉDIO` tem linhas de 24 px e etiqueta de 20 px.
2. **Eixos com padrão:** toda curva temporal tem marcas e números no eixo t, unidade `s` sob a seta, número **acima** da curva (halo escuro de 5 px na cor do fundo) e sem cobrir nem ser cobrido por traço. `ticks_t()` do `qa22t2.py` mostra o desenho. Eixo A(ω) e δ(ω) sem número (curva esquemática) levam só o ω₀ marcado.
3. **Palco grande:** o objeto principal de cada âncora ocupa o espaço do alvo (bancada de −7,4 a 0,6; gráficos de 13,3 u de largura; taça com 4 u de altura). Nenhum elemento a menos de **0,5 u** da borda do quadro.
4. **Um rótulo por curva, na cor da curva**, e a conclusão só depois da curva que a prova.
5. **Tela parada (portão 7 reescrito):** reporte os **dois** critérios (pixels e 2 fps). Meta: critério 2 ≤ **20 %** e nenhum trecho de 2 fps ≥ 4 s parado em cena de gráfico ou bancada. Cena de conta (coluna na caneta) conta como movimento enquanto a caneta escreve; depois da última linha, o palco precisa **andar** (bancada oscilando, cursor correndo, ponteiros girando, mostrador do motor). Liste cada trecho ≥ 4 s com o motivo.
6. **Emendas:** como no v1 (sai tudo, depois entra; o que persiste fica parado). Verifique também por prancha de ±0,5 s e **olhe**.

## 2. O que muda, cena a cena (alvos em `referencia/quadros_alvo_v2/`; a coluna "Origem" substitui a do §4.1 do v1)
**Bancada (todas as cenas):** mesma física e 12 cm/u, deslocada **+0,5 u**: face do suporte em −6,9 (curso ±0,17 u), equilíbrio do bloco em x = −4,5, haste até o pistão, **cilindro de −2,5 a 0,5**, motor (disco violeta r = 0,4) com centro em **(−7,0; piso − 0,85)**, borda a 0,6 u do quadro. Na cena com **coluna ao lado, a coluna passa a x = 1,0** (era 0,6): B1-1, B2-1, B3-1, B3-4. Cada linha da coluna encolhe só o necessário para a borda direita ficar em x ≤ 7,6 (nunca abaixo de 20 pt no alvo; se precisar, quebre em duas linhas).

| Alvo | Âncora | Mudança | Origem / posições |
|---|---|---|---|
| 01, 02 | H1 | gráfico em **13,8 u** de largura, 1 u = ⅓ s (janela de 4,5 s); legenda `BLOCO` e `MÃO` na linha acima do gráfico (y = −0,55), não nas pontas; régua e mostrador deslocados; texto em x = 3,0 | painel (−7, −2); equilíbrio x = −4,5, piso y = 1; mostrador (5, 1,55) |
| 05 | B1-1 | bancada +0,5; setas e rótulos acompanham; coluna em x = 1,0 | equilíbrio x = −4,5, piso 0 |
| 07 | B2-1 | idem; `k/m = ω₀²` passa para baixo da coluna (x = 1,0, y = −2,1); legenda em (−4,5, −0,7) | equilíbrio x = −4,5, piso 0 |
| 09 | B2-3 | marcas 1 a 6 s no eixo; legenda `1 u = 20 cm` em (−5,4; 1,45) | (−7, −1) |
| 10 | B3-1 | o diagrama **precisa ficar do tamanho do alvo** (a seta kA de 4,6 u; o triângulo ×4 com a base de ~3,5 u); no v1 ele saiu menor. Coluna em x = 1,0 | ponteiros (−7, −1); triângulo em (−5, −3); piso y = 1 |
| 11, 14 | B3-2, B3-5 | mini-cartão `ENSINO MÉDIO` passa para o **canto superior esquerdo** (x de −7 a −3,9, topo em y = 3,5), linhas de 24 px; no B3-5 a legenda `ATRITO EXAGERADO…` vai para x = −1,4 | (−7, −3) |
| 13 | B3-4 | balanço **de verdade**: pés em A, assento, criança e **a mão que empurra a favor da velocidade** com `F`; `v` pela frente. Legenda das três curvas (`v`, `F`) acima do painel | painel (−7, −2); balanço em (4,6; −0,4) |
| 16 | B4-2 | marcas do eixo t (5 a 25 s) e a régua `37 % · 14 % · 5 % · 2 %` em linha **separada**, mais baixa (sem traço vermelho sobreposto aos números) | (−7, 0) |
| 17 | B4-3 | marcas 2 a 12 s; o texto `COMEÇO: 6,3 cm/s, COMO SEM ATRITO` em **um** MathTex/Text só (sem espaço antes da vírgula); `15,8 cm` acima da linha, em x ≈ 4 | (−7, 0) |
| 18 | B4-4 | **dois painéis**: `SEM ATRITO` (batimento puro, laranja claro `#F2A65E`) em cima e `COM ATRITO` (laranja `#D2823A`, com as linhas tracejadas do estacionário) embaixo, **cada um traçado uma vez só**, na ordem da fala; sem fantasma cinza; marcas 5 a 25 s embaixo; as duas frases só depois da curva que as prova | painéis (−7, 1) e (−7, −1), meia altura 0,85 u, 1 u = 6,7 cm |
| 19 | B5-1 | máquina **maior**, de frente: caixa 4 × 4,2 u, faixa de comandos no topo, tambor r = 1,25 com a carga, molas sob a caixa; a **caixa só treme perto do ω₀** e fica **praticamente parada** a 1.200 rpm (só o miolo gira) | caixa de (−7, −2,7) a (−3, 1,5); tambor (−5, −1); gráfico (1, −3) |
| 20 | B5-2 | **taça no dobro do tamanho** (4 u de altura), borda a (−4, 1); **vista de cima fixa** ao lado (anel em repouso tracejado + anel deformado de 2 lóbulos, ε ≈ 0,14 no alvo, o real é 0,06) com ponto violeta no lóbulo; gráfico estreito com ponto violeta no pico; **sem linha-guia longa** (o ponto violeta liga os dois por cor); trinca só no último gatilho, saindo da borda | taça eixo x = −4; anel (0, 1) R = 1; gráfico (2, −3); coluna em x = 2,0 |
| 21 | B5-3 | quatro ícones **do mesmo tamanho** (caixa 2,8 × 2 u), nome colorido (22 pt) e frase (19 pt) em linhas **fixas** (y = −0,1 e −0,7) durante toda a cena; mini-cartão no centro embaixo | ícones em x = −6, −2, 2, 6 (y de 0,3 a 2,3) |
| 23 | S2 | pergunta mais alta (y = 3,0), eixo com ω₀ marcado, cartão `PRÓXIMO VÍDEO` mais baixo (y = −3,3) | (−3, −2) |

Os alvos 03, 04, 06, 08, 12, 15 e 22 **não mudam** (valem os da v1.1); o `qa22t2.py` v2 os regera iguais.

## 3. 3D e camadas Three.js (o ponto do Kaio)
- **Câmera ortográfica** nos aparatos, **perspectiva só na taça**. Sem arame denso e sem hastes-guia. Superfícies translúcidas **com espessura de parede visível** (a taça precisa parecer vidro, não contorno).
- **Taça:** 4 u de altura (pé em y = −3, borda em y = 1), borda com raio 1,32 u. Vista de cima nos primeiros segundos (a borda é um círculo que vira elipse), depois gira até 35° e para seco (como no v1 §3). O **anel da vista de cima** é Manim ou Three.js ortográfico: o importante é que o leitor **veja a deformação** (círculo vs. elipse). Medidas: `timeline.json` com o centro da borda e os lóbulos; erro ≤ 2 px.
- **Máquina de lavar e ícones do B5-3:** Three.js ortográfico, mesma altura de ícone, material chapado liso, sem sombra. A rotação do tambor é o único movimento dentro da máquina; a caixa só se move perto do pico.
- **Bancada:** ortográfica; o motor gira e o suporte vai e vem pela EDO (já é a regra do v1 §0.2.4).

## 4. QA e relatório
Rode os mesmos 13 portões do v1 §6 com estas mudanças:
- **Portão 7:** os dois critérios (§1.5). **Portão 12:** texto ≥ 24 px; marcas ≥ 20 px; nenhuma coisa a menos de 0,5 u da borda; **portão 13:** 23 comparações com os alvos v2 (desvio ≤ 0,3 u).
- **Novo portão 14 (legibilidade):** prancha com os 23 quadros a **960×540 em resolução cheia**; nenhum texto ilegível; nenhum rótulo sobre curva, seta ou outro rótulo; ticks sem corte.
- **Novo portão 15 (rótulo × curva):** em B4-4, B5-1 e B5-2, cada rótulo está ao lado da curva que ele nomeia, e a conclusão aparece depois da prova (tempos no `gatilhos_v2.txt`).
- Arquivos: `renders/v2/yt_0079_preview_v2_540p15.mp4` e `renders/v2/qa/*_v2.txt` com **sufixo v2** (o v1 ficou com o mesmo nome do mp4 "v2" que o Kaio mandou, que era cópia do v1; não repita isso: confira o MD5 contra o v1 antes de empacotar e diga no relatório).
- **Relatório (AGENTS.md):** arquivos alterados; resultado de cada portão; caminhos; tempo de render por lote (só re-renderize os lotes afetados: PH, PB1, PB2 (B2-1 e B2-3), PB3 (B3-1, B3-2, B3-4, B3-5), PB4 (B4-2, B4-3, B4-4), PB5, PS); **o que você melhorou além do alvo** (§0.1); custo por quadro e alinhamento da taça; limitações reais.

## 5. Lotes a re-renderizar
`PH` (H1), `PB1` (B1-1), `PB2` (B2-1, B2-3), `PB3` (B3-1, B3-2, B3-4, B3-5), `PB4` (B4-2, B4-3, B4-4), `PB5` (B5-1, B5-2, B5-3 e a taça em `P3D`), `PS` (S2). `PA` e os trechos que não mudam (A1, R1, B1-3, B2-2, B3-3, B4-1, S1) **não** são re-renderizados, só a bancada deslocada em cenas que a têm. Cada `fim_*()` que mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

## 6. O que não fazer
Tudo do §8 do v1, e ainda: efeitos novos (brilho, pulso, partícula, sombra, reflexo, estilhaço, câmera passeando); texto menor que 24 px por "caber"; linha-guia longa atravessando a tela; rótulo fixo que a curva contradiz; voz, SRT, 1080p, master, entrega, commit, push.

## 7. Condição de parada
Pare quando o preview v2 inteiro estiver montado em `renders/v2/`, os 15 portões tiverem resultado, as 23 comparações e a prancha 960×540 estiverem prontas e o relatório do §4 estiver entregue. A voz e o 1080p só vêm no HANDOFF FINAL, depois que o Kaio aprovar o v2.
