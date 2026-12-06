# HANDOFF v3 · yt_0083 · FÍSICA II · EP. 11 · Batimento como troca de energia · PREVIEW (rodada 2)

> Para o **Claude Code**. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23t2_handoff_v3_completo.zip`.
> **O que é:** correção do preview v1 (já rodado e avaliado: `referencia/fisica2_23t2_avaliacao_preview_v1.md`). Física, álgebra, caneta, cores, retícula e emendas estão certas e **não mudam**. A rodada é de **composição, uso da tela e didática**, com o Wilberforce (3D) refeito.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Sem voz, SRT, 1080p de entrega, master, commit, branch ou push. Stills nativos 1920×1080 só para QA.
> **Base:** o handoff v2 (`referencia/fisica2_23t2_handoff_v2.md`) continua valendo em tudo o que este documento não altera (regras §0, kit, retícula §4.1, lotes, QA §6). Esta é uma lista de **mudanças**.
> **Saída nova:** `renders/v2/` (não apague `renders/v1/`). Narração segue a **v2** (só gatilhos).

## 0. Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os alvos v3 fixam **o quê, onde, de que tamanho e de que cor**; não o acabamento. Use a liberdade para deixar tudo mais bonito e mais legível: desenho de molas (a mola fraca com espiras mais finas e numerosas), blocos, barras, ponteiros, pêndulos, diapasões, prédio, hélice, massa e braços do Wilberforce; espessura e suavidade das curvas; easing; ritmo dos cursores; respiros de até 0,3 u. **Não muda:** física e números, paredes/equilíbrios/origens na retícula, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira. **Proibido:** efeito novo (brilho, pulso, partícula, sombra, reflexo, rastro, câmera passeando).

## 1. Regras novas desta rodada (valem em todo o vídeo)
1. **Aproveitamento da tela.** Nenhuma região de 6 × 3 u fica vazia por mais de 3 s enquanto a fala corre (medir por script, §4). Onde há coluna de conta à direita, o lado esquerdo tem **palco vivo** desde o 1º gatilho.
2. **Escala mínima.** Bancada: 1,0× (paredes −7 e 0) com coluna; 1,4× centrada sem coluna; miniaturas ≥ 0,6× (4,2 u). Pêndulos 1,5×. Texto ≥ **16 px a 1080p** (rótulos de eixo, legendas, selos), sem exceção; texto de fala/conta como já era.
3. **Palco nasce com a fala.** Eixos e painéis só aparecem junto com a primeira curva; curvas por cursor em 1×, sem escala que muda no meio, sem laço, sem reinício.
4. **Tela parada:** zero trechos ≥ 4 s (exceto o CTA do S2). Se a conta ocupa o fim da âncora, a bancada viva, o cursor ou os ponteiros continuam andando pela física.
5. **Limpeza de emenda:** o palco anterior sai inteiro antes do novo (sem restos órfãos: B1-1).

## 2. Mudanças por âncora (alvos em `referencia/quadros_alvo_v3/`; o que não está aqui segue os alvos v2)

| Âncora | Mudança | Alvo |
|---|---|---|
| **H1** | Bancada 1,4× centrada (paredes ±4,9 u, piso −0,5). Passo 1: mola do meio **FORTE** (aço, 9 espiras), blocos andam juntos, "MOLA DO MEIO FORTE: OS DOIS BLOCOS VIRAM UM SÓ". Passo 2: a mola **troca** (a forte sai, a fraca KM de 16 espiras entra) e o bloco 1 é solto. **Soltar no gatilho 3 (≈ 15 s)** para que t = 6,7 s caia em ≈ 21,7 s; o relógio sobe em tempo real. | 01a, 01b, 02 |
| **A1** | Duas bancadas a 0,8× (5,6 u cada) entrando junto com a fala dos modos; ω₁ e ω₂ em 28 px. | 03 |
| **R1** | Cartão 9 × 3,5 u; diapasões 0,95 u; curva do batimento 0,9 u; selo ENSINO SUPERIOR 20 px. | 04 |
| **B1-1** | Sem restos do passo anterior; seta A 0,25 u acima do rótulo "1". Resto como v2 (alvo 05). | v2 |
| **B1-3** | Ponteiros **em cadeia** (ponta de um na origem do outro); soma (A₁) e diferença (A₂) como diagonais, comprimentos legíveis. t virtual 0 → 6,654 s espalhado em **≥ 45 s** (≤ 0,35 volta/s); caneta ocupando a âncora até ≥ 80 %. | v2 07 (ajustado) |
| **B1-5** | Cursor **monótono** 0 → 9 s, sem reinício nem laço; a faixa amarela de 6,654 s nasce quando o cursor passa por ela. | v2 09 |
| **B1-6** | Chaves em y = 0,6; "PASSAGEM"/"E A VOLTA" 16 px a 0,3 u acima da chave (nada sobre o eixo). | v2 10 |
| **B2-1** | E₁ e E₂ nascem desde o gatilho 1 com o cursor; E total ao lado de E₁ + E₂. | v2 11 |
| **B2-3** | Eixo de 7 u fixo desde o início (sem mudança de escala); E₁(t), E₂(t) por cursor. | v2 13 |
| **B3-1** | P₂(t) = F₂v₂ sob a bancada, por cursor (escala 15 mW ↔ 0,9 u); F₂ e v₂ de 1 u com rótulo fora da seta. | 14 |
| **B3-2** | Bancada a 0,6× (4,2 u) no alto ou retirada; gráficos x₁, x₂, v₂ como v2. | v2 15 |
| **B3-3** | Eixos nascem com a 1ª curva. Faixas: "ANTES: O 2 ESTÁ 90° ATRÁS DO 1" e "DEPOIS: O 1 ESTÁ 90° ATRÁS DO 2" (16 px, uma de cada lado da passagem). | v2 16 |
| **B3-4** | Palco da esquerda desde o gatilho 1: bancada viva + barras + E₂(t) com a **tangente** correndo (= potência). As 3 molas só em "Três molas do meio". | 17 |
| **B3-5** | Bancadas 0,9× (paredes −7 e 0), pisos 0,5 e −2,5; legenda de massa e "SIMULAÇÃO" 16 px. | v2 18 (ajustado) |
| **B4-1** | Pêndulos 1,5× (suporte y = 3; bolas em x = −5 e −2; ℓ = 4 u) oscilando pela solução exata da bancada. | 19 |
| **B4-2** | Curva do SOM por cursor (439 e 441 Hz, batimento de 2 Hz); bancada 0,6×; rótulos ≥ 16 px. | v2 20 (ajustado) |
| **B4-3** | Wilberforce refeito (§3). | 21a, 21b, 21c |
| **B4-4** | Prédio: barras 0,4 × 2,4 u; a legenda só começa depois da linha anterior terminar. | v2 22 |
| **S1/S2** | Sem mudança estrutural; texto do cartão ≥ 18 px. | v2 |

## 3. Wilberforce (único 3D, Three.js) · refazer
Física e RK4 do v2 §3 não mudam (giro máx. 243°; z(0) = −6 cm). Muda o **desenho e a câmera**:
1. **Câmera ortográfica fixa** (nada de perspectiva); vista levemente de cima só o bastante para a elipse do disco (≈ 14°). Origem e escala iguais em todas as tomadas.
2. **Tudo em cruzamentos inteiros da retícula** (1 u = 120 px): suporte em y = 3 de x = −5 a −1; eixo da mola em x = −3; massa em repouso em y = 0; piso em y = −3 com marcas de 1 u; eixo do giro tracejado fino. Nada abaixo de y = −3,6.
3. **Mola helicoidal legível:** 6 voltas visíveis, passo ≥ 60 px, raio 0,45 u; metade de trás mais fraca (alpha ≈ 0,35) e a da frente cheia.
4. **Braços:** barra de 4 u (±2 u) com a **ponta de um braço em ANG #FFC24D** (marca de cor) e a outra em GEO; **referência fixa de 0°** (traço tracejado ANG de x = −1 a −0,4 com "0°"); arco de ângulo ANG fino acompanhando o giro e crescendo.
5. **Barras SOBE E DESCE / GIRA** (timeline.json) **junto do objeto** (x = −7 e −6,1; altura 3 u, rótulos 13→**16 px**), mesmo quadro (0 de atraso).
6. **Dois modos como hélices reais** (alvo 21c): lado a lado, modo 1 só sobe e desce (seta FC), modo 2 só gira (arco ANG). Cada miniatura com 4 u de largura, não menores.
7. Fade do 3D para o 2D no S/B4-4 como na v2. QA: massa a 0 px do alvo, alinhamento ≤ 2 px, `alinhamento3d_v2.txt`.

## 4. QA desta rodada (`renders/v2/qa/`)
Os 13 portões do v2 continuam, com estas mudanças:
- **12 · Tamanhos:** menor texto ≥ **16 px** (falha se < 16).
- **7 · Movimento:** **zero** trechos parados ≥ 4 s (exceto CTA); listar os ≥ 2 s.
- **14 · Aproveitamento da tela (novo):** por script, grade de 6 × 3 u; nenhuma célula sem pixel ≠ fundo por > 3 s de fala (ignorando o CTA); relatório `aproveitamento_v2.txt`.
- **15 · Palco nasce (novo):** nenhum eixo aparece antes da 1ª curva; nenhum cursor reinicia; nenhuma curva pronta no 1º quadro.
- **13 · Alvos:** comparar still × alvo para os alvos v3 (01a, 01b, 02, 03, 04, 14, 17, 19, 21a, 21b, 21c) e para os v2 das âncoras ajustadas.
- Prancha de **emendas** ±0,5 s e **pranchas do Wilberforce** (repouso, ~1/4, ~1/2, 3/4, volta).

## 5. Escopo, lotes e parada
- Só a unidade `videos_longos/yt_0083_batimento_troca_energia/`. Não altere o que a rodada não pede.
- Re-renderize só os lotes afetados, nesta ordem: `P3D` → `PH` → `PA` → `PB1` (B1-1, B1-3, B1-5, B1-6) → `PB2` (B2-1, B2-3) → `PB3` → `PB4` → montagem (S1/S2 reaproveitados). Ao mudar um `fim_*()`, re-renderize o lote seguinte (emenda ≤ 1 px).
- **Relatório de entrega obrigatório** (AGENTS.md): arquivos alterados, verificações com resultado, caminho do preview `renders/v2/yt_0083_preview_v2_540p15.mp4`, as cenas Three.js e o alinhamento medido, pendências reais.
- **Pare** aí. Sem voz, sem 1080p de entrega, sem commit.
