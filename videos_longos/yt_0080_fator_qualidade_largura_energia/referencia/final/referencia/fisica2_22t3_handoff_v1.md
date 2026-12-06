# HANDOFF v1 · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22t3_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.2** (`referencia/fisica2_22t3_narracao_v1_2.md`, igual à fala da proposta v1.2 §(b)); ela só marca gatilhos e tempos. A voz só vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0080` · **FÍSICA II · EP. 08** (2.2-T1 = yt_0078 · EP. 06; 2.2-T2 = yt_0079 · EP. 07). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **19:00** de fala (3.422 palavras a 3 palavras/s, 120 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js ortográfica**, a cordilheira ⟨P⟩(ω, b) do B4-2 (§3). A bancada e os ícones são 2D no Manim, como no kit do EP. 07. Gráficos, setas, rótulos e contas são Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0080_*`:
   - se não existe, crie `videos_longos/yt_0080_fator_qualidade_largura_energia/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0080_fator_qualidade_largura_energia/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não crie nada global**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit do **yt_0079** (EP. 07: bancada com motor e amortecedor em 12 cm/u, integrador RK4, painéis com cursor, caneta, coluna, cartão/selos, mini-cartão, montagem e QA). Se o yt_0079 ainda não tiver preview aprovado, use o yt_0078 e traga do yt_0079 só a bancada com motor. Para o laço Three.js ortográfico, `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/`. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_22t3_fator_qualidade_largura_energia_proposta_v1_2.md` §(b): âncoras, **fala v1.2**, **Tela**, **Coluna** e **Palco**. Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v1/`: **posição, tamanho e cor**. São 27 jpg 1920×1080, `00_folha_contato_v1.jpg` e o gerador `qa22t3.py` + `base22.py` (matplotlib em unidades do Manim; curvas pelas fórmulas exatas e pela EDO).
   - A bancada nos alvos é a geometria do kit; a cordilheira nos alvos é uma projeção matplotlib da mesma câmera do §3.
   - Se proposta e `qa22t3.py` divergirem numa posição, **vale o `qa22t3.py`** (lista no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_22t3.py` → `saida.txt` (sympy + scipy, **69/69**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v1.2 (= proposta §(b)) |
| Aparência e posição | alvos v1 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0080_fator_qualidade_largura_energia/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`P3D`**: a cordilheira em Three.js (§3), com `timeline.json`. Sai primeiro porque o PB4 depende dela.
   2. **`PB1`** (B1-1 a B1-6): calibra fundo, caneta, coluna em x = 0,6, a bancada viva, o medidor de energia, os painéis com cursor e o painel de potência. Alvos 06–11.
   3. **`PB2`** (B2-1 a B2-3): meia potência, zoom do eixo ω, água e ar, largura × tempo. Alvos 12–14.
   4. **`PB3`** (B3-1 a B3-4): reservatório, conta do Q, as três caras, "quando apropriado". Alvos 15–19.
   5. **`PB4`** (B4-1 a B4-4): lorentziana, cordilheira (camada do P3D), rádio, fichas. Alvos 20–25.
   6. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–05, 26 e 27.
   7. Por último: `montar.py`, `qa_emendas80.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento (lição do preview do EP. 06, que saiu com 68 % de tela parada):** movimento vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Bancada viva:** sempre que uma bancada estiver na tela, ela anda pela EDO `m ẍ + b ẋ + k x = k·D cos ωt` (suporte em `D cos ωt`) com os valores congelados (RK4, passo ≤ 1/240 s), em 1×, com o motor girando e o suporte indo e vindo. Motor parado (H1 tempo 1, B2-3.p1 em diante): oscilação livre amortecida.
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t (junto com o bloco quando a bancada está na tela), em 1× (0,5× se o período for curto). Curvas em ω (⟨P⟩, A) são traçadas por um cursor ω, da esquerda para a direita, no gatilho que as cria. A curva **nunca** está pronta no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (painel de potência do B1-6 ao B2-1, bancada) fica parado no mesmo lugar e não pisca.
   - Medidores de energia (B1-1, B1-5) e reservatório (B3-1) se mexem com a física (§4). Contadores sobem em tempo real.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, equilíbrio das bancadas e centros caem nos **cruzamentos inteiros** da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; mini-cartão `ENSINO MÉDIO` com texto ≥ 14 px; rótulos das fichas do B4-4 ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Você tem liberdade, e o pedido é que use, para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** bancada (motor, biela, mola, bloco, pistão, cilindro e líquido), ícones do R1, reservatório, fichas do B4-4 (suspensão, bancada, quartzo), diapasão do S2. Redesenhe com mais capricho: proporções, espessuras, cantos, detalhes de construção, profundidade sutil por tom (não por sombra).
- **Gráficos e cordilheira:** espessura e suavidade das curvas, preenchimentos, eixos, marcas, malha e material da superfície Three.js, a curva de transição da câmera.
- **Animação:** easing, ritmo dos cursores, entrada e saída dos palcos, o deslizar das fatias do reservatório, a troca de pergunta do H1. Tudo pode ficar mais fluido e mais bonito.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, desde que nada se sobreponha.

O que **não** muda com essa liberdade: a física e os números (EDO, curvas exatas, valores do §4), as origens e pisos do §4.1 na retícula, a coluna em x = 0,6, a paleta das grandezas, a ordem dos gatilhos, a conta inteira na caneta e a lista do §8. Liberdade de acabamento não é licença para efeito novo: nada de brilho, partícula, sombra projetada, reflexo, pulso ou câmera passeando. Registre no relatório o que você melhorou em relação aos alvos.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 19–20 min, 960×540, 15 fps) | `renders/v1/yt_0080_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js + `timeline.json` | `threejs/` e `renders/v1/cordilheira/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 27 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0080_fator_qualidade_largura_energia/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k80.py                   (kit: bancada com motor, amortecedor e líquido na cor do meio, em 12 cm/u e com escala s;
                            integrador RK4 forçado e livre; painel em t com cursor; painel ⟨P⟩(ω) com cursor ω e zoom;
                            medidor de energia; reservatório; caneta, coluna, cartão/selos, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB4, PS)
  threejs/                 (cena.html da cordilheira, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa80.py · qa_emendas80.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 08**
# FATOR DE QUALIDADE, LARGURA E ENERGIA
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.2 Oscilações amortecidas e forçadas
modulo: 2.2-T3 (teoria)
referencia: Moysés vol. 2 cap. 4 (§4.2(a), §4.4(b), §4.5); Sears vol. 2 cap. 13 (§13.7–13.8); Feynman vol. 1 §23-2, §24-1 (consulta)
3d_threejs: cordilheira ⟨P⟩(ω, b) no B4-2 (ortográfica; frente, lado, cima)
solido_3d: nenhum do arsenal Blender (superfície de função nova, sem ficha correspondente)
valores: m = 0,50 kg; k = 20 N/m; ω₀ = 6,325 rad/s; água b = 0,40 kg/s (Q = 7,91); ar b = 0,10 kg/s (Q = 31,6); D = 0,5 cm no H1, 2 cm no corpo
## Estado
(uma linha por lote)
```

## 3. Lote P3D: a cordilheira da ressonância em Three.js

**O que só o 3D mostra:** numa peça só, a família de picos (de frente), a altura caindo como 1/b (de lado) e as duas linhas de meia potência abrindo em cunha reta com b (de cima), que é Δω = b/m.

**Geometria (unidades de mundo = unidades do Manim):**
- Superfície z = ⟨P⟩(ω, b) com **D = 2 cm** (F₀ = 0,40 N): `⟨P⟩ = F₀² b / (2[(k/ω − mω)² + b²])`.
- Mapeamento: `X = (ω/ω₀ − 1)·7,5` (ω/ω₀ de 0,6 a 1,4 → X de −3 a 3); `Z = (b − 0,10)/1,9·4` (b de 0,10 a 2,0 kg/s → Z de 0 a 4, b "para dentro"); `Y = min(⟨P⟩, 0,25 W)/0,25·3` (**teto da régua = 0,25 W**, o mesmo do painel 2D; os picos com b < 0,32 kg/s ficam cortados no teto, um platô; legenda Manim `PICOS CORTADOS NO TETO` em GEO 14 px).
- Malha 81 × 39 no mínimo; ciano `#35D9FF` translúcido (opacidade ~0,22) com arestas finas ciano (~0,45); `MeshBasicMaterial`, sem luz.
- **Linhas de meia potência** em violeta `#9C8CFF` (tubo fino ou linha grossa ~2,5 px a 1080p) sobre a superfície: ω±(b) = (±b + √(b² + 4mk))/2m na altura ⟨P⟩ = F₀²/(4b), só onde essa altura cabe abaixo do teto. **Crista** em branco fino em ω = ω₀.
- Eixos: segmentos DIM `#8FA3C4` saindo de (−3, 0, 0): ω/ω₀ até X = 3,4; b até Z = 4,4; ⟨P⟩ até Y = 3,4. Rótulos (`ω/ω₀`, `b`, `⟨P⟩`) são Manim, presos às pontas pelo `timeline.json`.
- **Sem sombra, brilho, reflexo ou névoa.**

**Câmera (ortográfica; 1 u de mundo = 120 px × escala):**
1. **De frente** (B4-2.p1): azimute 0, elevação 20°, escala 1,0, origem (−3, 0, 0) do mundo projetada em (−6,6, −2,9) da tela (alvo 21).
2. **De lado** (B4-2.p2): azimute 90° (b da esquerda para a direita), elevação 17°, escala 1,15 (alvo 22).
3. **De cima** (B4-2.p3): elevação 90°, escala 1,0 (alvo 23); na vista de cima, a opacidade das faces cresce com a altura (0,08 + 0,55·Y/3), para a crista aparecer.
- Cada transição: 3 s, suave no começo e **parando seco** na posição; a câmera fica parada em cada vista até o gatilho seguinte. Nada de câmera passeando fora disso.
- Fundo transparente sobre o fundo da Física II; enquanto o 3D está na tela, a retícula sai em fade (padrão §1). A coluna (B4-2.1, B4-2.2) fica à direita, em Manim.
- **Na parada de cima**, o Manim desenha duas réguas `<->` brancas entre as linhas violeta, em b = 1,5 e b = 0,6 kg/s, com `Δω = 3,0 rad/s` e `Δω = 1,2 rad/s` em violeta à direita de cada régua (alvo 23). As réguas nascem da crista para fora.

**Render:** PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) das pontas dos três eixos e dos quatro pontos ω±(b) em b = 1,5 e 0,6. Rótulos e réguas do Manim ficam presos nesses pontos com erro ≤ 2 px (`alinhamento3d_v1.txt`).

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **Valores congelados:** m = 0,50 kg, k = 20 N/m (ω₀ = 6,325 rad/s, T₀ = 0,993 s). Água b = 0,40 kg/s (Q = 7,91, Δω = 0,80 rad/s, ω₋ = 5,937, ω₊ = 6,737, τ_E = 1,25 s); ar b = 0,10 kg/s (Q = 31,6, Δω = 0,20 rad/s, ω₋ = 6,225, ω₊ = 6,425, τ_E = 5,0 s). Curso do suporte: **D = 0,5 cm no H1** e **D = 2 cm do B1-1 em diante** (F₀ = 0,40 N; água: A(ω₀) = 15,81 cm, E = 0,250 J, P_máx = 0,200 W, perda por ciclo 0,199 J).
- **Bancada (kit do EP. 07, 12 cm por unidade, deslocamentos em escala real):** placa do suporte com face direita em x = −7,4; motor (disco violeta r = 0,4) em (−7,5, piso − 0,85) com biela; **bloco 0,8 × 0,8 u com equilíbrio em x = −5**; haste até o pistão em x = −1,5; **cilindro de x = −3 a 0**, preso ao chão. **Líquido na cor do meio:** ÁGUA `#6EC6FF` a 35 %, AR `#C9D6E3` a 22 %; rótulo `ÁGUA`/`AR` na cor do líquido em (−1,5, piso + 1,0) (no B1-1 embaixo do piso, (−1,5, piso − 0,35), porque o medidor ocupa o alto). Versão reduzida (S1): a bancada inteira escalada 0,5 a partir do ponto (ox, piso) com ox = −2,5, equilíbrio em x = −5.
- **H1:** duas bancadas empilhadas, **ÁGUA com piso y = 1 e AR com piso y = −2**, as duas com D = 0,5 cm. Pergunta do topo em y = 3,05, fixa no H.1–H.3; no H.4 vira a segunda pergunta por `TransformMatchingStrings`. Mostrador em caixa (x de 3 a 6, y de 1 a 2,2) com `SOLTAS DE 10 cm` / `8 IDAS E VOLTAS` (o número conta 0 → 8 em tempo real), `NO RITMO` / `CURSO 0,5 cm`, `5 % FORA DO RITMO` / `ω = 0,95 ω₀`. Linha da coluna centrada em (3,5, −0,8).
  - Tempo 1 (H.p1): os dois blocos partem de 10 cm parados, motor parado, oscilação livre pela EDO; régua laranja do pico atual sobre cada bloco (y = piso + 1,05, do equilíbrio para a direita) com o valor; no 8º pico: água 0,41 cm, ar 4,52 cm.
  - Tempo 2 (H.p2): motor liga e as duas bancadas começam **já no regime estacionário** (x(0), ẋ(0) do x_p): água 3,95 cm, ar 15,81 cm.
  - Tempo 3: ω = 0,95 ω₀, já no estacionário: água 3,23 cm com `82 %` ao lado da régua, ar 4,90 cm com `31 %`.
- **A1:** título (padrão do template) e retomada: painel A(ω) com origem (−3, −2), três curvas da família (b = 0,2; 0,4; 1,0 √(km)), nascendo da esquerda para a direita, sem números; `MENOS ATRITO: MAIS ALTO E MAIS FINO` em (0, −3,0).
- **R1:** cartão grande (x de −4,4 a 4,4, y de −1,5 a 2,6) com três linhas e ícones simples à esquerda (pico laranja, chama HEAT, dial branco); linha 3 em uma linha só. No R.4 entra o selo `ENSINO SUPERIOR` em (0, −2,3) e a pergunta em (0, −2,95); depois o cartão sai.
- **Mini-cartão `ENSINO MÉDIO`:** slot fixo no **canto inferior direito** (x de 5,3 a 7,0, topo em y = −2,3), com as linhas `AMPLITUDE MÁXIMA`, `ATRITO VIRA CALOR`, `RÁDIO: UMA FREQUÊNCIA`. Entra no gatilho do ✓ (B1-4.6: linha 2; B3-3.2: linha 1; B4-3.4: linha 3), fica ~3,5 s e sai. (A proposta dizia canto superior direito; lá ficam a marca d'água e o selo.)
- **B1-1:** bancada da água, piso y = 0, ω = ω₀, no estacionário desde o 1º quadro. Duas setas vivas sobre o bloco: `F` azul (y = 1,15, força da mola sobre o bloco, comprimento ∝ força do instante) e `−b v` HEAT (y = 1,65). Medidor de energia: barra branca em x = −1,2, de y = 1,0 a 2,6, preenchida com E(t)/E_máx; **no ritmo ela fica de pé** (E constante: correção da v1.2). Equação `m a + b v + k x = F` pequena no topo da coluna em (4,0, 3,05), com `a` verde `#3FE08B`; B1-1.4 voa dela e `−b v` atravessa a igualdade por glyph map. Chaves `MOTOR` (ciano) e `AMORTECEDOR` (HEAT) sob `F v` e `b v²` na B1-1.5.
- **B1-2:** painel cos²/sen² com origem **(−7, 0)** (t de 0 a 2 períodos em 6 u, 1 u vertical = 0,5), linha ½ tracejada; B1-2.p1: as sobras acima de ½ (violeta 22 %) descem e encaixam nos buracos (translação de meio período). Painel `sen ωt cos ωt` com origem **(−7, −2)**, áreas + e − em HEAT 20 %. (A proposta dizia (−7, −0,5).)
- **B1-3:** bancada da água piso y = 1, viva; véu HEAT sobre a água do cilindro com opacidade 15 % → 30 % (sem partícula); rótulo `ÁGUA ESQUENTANDO`. Painel `b v²` com origem **(−7, −3)** (2 períodos em 6 u; 1 u vertical = 0,2 W), traçado por cursor junto com o bloco; média ½ b ω² A² tracejada; `SEMPRE ≥ 0`.
- **B1-4:** a bancada sai. Triângulo dos ponteiros para **ω = 0,95 ω₀** (rótulo `FORA DO RITMO: ω = 0,95 ω₀` em (−7, 1,7)), vértice do ângulo em **(−7, −1)**, hipotenusa F₀ = 3 u: cateto horizontal (k − mω²)A azul-gelo, vertical bωA HEAT, hipotenusa F₀ azul, arco δ âmbar. B1-4.p1 desenha o triângulo lado a lado. Dois painéis pequenos com origem **(−7, −3)** e **(−3, −3)** (2,6 u cada): `F v` ciano (fica negativo um pedaço da volta) e `b v²` HEAT, traçados por cursor, com as médias tracejadas na mesma altura e `MESMA / MÉDIA` entre eles. `b ω A` voa do cateto para a B1-4.5.
- **B1-5:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em (−4, 3,05) no B1-5.p3. Painel **NO RITMO** com origem **(−7, 0)** (1 u = 0,5 s, 5,5 s de janela, 1 u vertical = 0,2 W): `F v` ciano grosso e `b v²` HEAT fino desenhando por cima (são a mesma curva). Painel **DEVAGAR (ω = 0,5 ω₀)** com origem **(−7, −2)** (1 u vertical = 0,04 W): `F v` com os trechos negativos em ciano 25 % e `O MOTOR PEGA DE VOLTA`. Medidores em x = −0,1: o de cima com altura total parada e, no B1-5.p2, dividido em cinética (ciano) e potencial (magenta `#EA63FF`) trocando de tamanho; o de baixo subindo e descendo.
- **B1-6:** painel ⟨P⟩(ω) com origem **(−7, −2)**: ω de 0 a 2ω₀ em 6 u (ω₀ em x = −4), ⟨P⟩ de 0 a 0,25 W em 4 u (marcas 0,10 e 0,20). B1-6.p1: a curva ciano da água nasce por cursor ω; durante ~2 s aparece atrás a A(ω) laranja fina normalizada (pico um tiquinho à esquerda, rótulo `PICO DA AMPLITUDE`) e some. Ponto branco no topo com `0,20 W`.
- **B2-1:** o mesmo painel; B2-1.p1 desenha a linha de meia potência (y = −0,4); os dois pontos violeta nascem nos cruzamentos e descem tracejados até o eixo; `ω₋`/`ω₊` acima dos pontos; chave violeta `Δω` embaixo do eixo.
- **B2-2:** **zoom do eixo ω** no início da âncora (1,5 s, sem mexer na origem): a janela passa a ω de 4,825 a 7,825 rad/s em 6 u (1 u = 0,5 rad/s), **ω₀ continua em x = −4**; marca `≈` na origem. A curva da água (pico em 3,2 u) se alarga junto. B2-2.p1: entra a curva do ar (`#C9D6E3`) por cursor ω, normalizada pela própria altura (mesmo pico de 3,2 u), com `CADA UMA NA PRÓPRIA ALTURA`; tracejados violeta nos quatro ω±; `5,94` e `6,74` sob o eixo. B2-2.p2: vertical âmbar tracejada em 0,95 ω₀ (x = −4,63) com `5 % FORA`.
- **B2-3:** selo em y = 3,05. Painel E(t) com origem **(−7, 0)** (1 u = 1 s, E/E₀ em 1,8 u): no B2-3.p1 o motor das duas bancadas desliga (texto `MOTOR DESLIGADO`) e as energias livres da água e do ar caem por cursor t (EDO livre, com o pequeno degrau de cada meio ciclo), envoltórias brancas tracejadas e^{−(b/m)t}; pontos violeta em τ_E (1,25 s e 5,0 s) a 37 %. Painel ⟨P⟩(ω) com zoom e origem **(−7, −3)**, as duas curvas na própria altura (1,8 u) e as faixas Δω = 0,80 e 0,20.
- **B3-1:** bancada da água piso y = 1, viva no ritmo. Reservatório: contorno branco x de −4,5 a −3,5, y de −3,4 a −1,2, nível branco fixo (`GUARDADA 0,25 J`). A cada volta do motor (contador `VOLTA n` em violeta), uma fatia ciano (0,5 × 1,52 u, isto é 0,20/0,25 do nível) desliza da esquerda (`MOTOR`) e uma fatia HEAT igual sai pela direita (`AMORTECEDOR`), em 0,9 s; legenda `0,20 J POR VOLTA ENTRA E SAI`. Sem partícula.
- **B3-2:** as duas bancadas do gancho (pisos 1 e −2, D = 2 cm, vivas) com as etiquetas `Q = 7,9` e `Q = 31,6` em moldura turquesa sobre o bloco (centro x = −4, y = piso + 1,35), nascendo na B3-2.5 e B3-2.6. O reservatório sai antes.
- **B3-3:** um palco por vez, o anterior sai inteiro antes do novo nascer. (1) ALTURA: A(ω) com origem **(−6, −3)** (ω de 0 a 2ω₀ em 5 u, ω₀ em x = −3,5; A em 1 u = 3,2 cm), marcas `A(0) = 2 cm` e `A(ω₀) = 15,8 cm`; etiqueta `ALTURA` + `Q` em moldura em (−1,2, 0,4). (2) LARGURA: o painel ⟨P⟩(ω) com zoom, mesma origem (−6, −3). (3) TEMPO: dois painéis livres com origem **(−6, 1)** (água) e **(−6, −2)** (ar), eixo em idas e voltas (1 u = 6,7 voltas), amplitude ±1,05 u, traçados por cursor; vertical violeta em n = Q com `4 %`; etiqueta `TEMPO` + `Q` em (−1,0, 2,75). Miniaturas de 1 u: ALTURA centrada em **(−7, −3)** e LARGURA em **(−7, −1)**.
- **B3-4:** selo em y = 3,05. Tabela em quatro colunas (centros x = −7,2; −5,5; −3,4; −1,5; cabeçalho em y = 2,15; linhas em 1,45; 0,85; 0,25; −0,35), B3-4.p1 nasce linha a linha; B3-4.p2 moldura turquesa na linha da água. Régua log de Q em y = −2, de x = −7 (Q = 0,3) a x = −1 (Q = 100), marcas `½ CRÍTICO`, `0,71 SEM PICO`, `ÁGUA 7,9`, `AR 31,6`; B3-4.p3 acende a faixa turquesa de Q = 10 a 100 com `Q GRANDE: TUDO BATE`.
- **B4-1:** painel do ar com origem **(−7, −2)**, eixo ω − ω₀ de −0,6 a +0,6 rad/s em 6 u (ω₀ em x = −4, 1 u = 0,2 rad/s), ⟨P⟩/P_máx em 3 u; a exata (ciano cheia, por cursor) e depois a lorentziana (branca tracejada) desenhando por cima; tracejados violeta em ω₀ ± b/2m; `ERRO NA MEIA POTÊNCIA: AR 0,8 % · ÁGUA 3,2 %` em (−4, −3,2).
- **B4-2:** §3.
- **B4-3:** régua do AM com eixo em y = 0, de x = −7 (900 kHz) a x = −1 (1.100 kHz), 1.000 kHz em x = −4; B4-3.p1 nasce com as 21 estações (tracinhos turquesa). Curvas de sintonia exatas `1/(1 + Q²(f/f₀ − f₀/f)²)` com pico 2,4 u: Q = 50 (ciano 55 %) e Q = 200 (ciano cheio), pontos brancos nas vizinhas (50 % e 6 %). Linha m → L, b → R, k → 1/C em y = −1,75 com ícones (bobina, resistor, capacitor) em y = −2,85.
- **B4-4:** selo em y = 3,05. Três fichas (x de −7,85 a −5,35; −5,15 a −2,65; −2,45 a 0,05; y de −2,35 a 2,2), cada uma com ícone 2D simples, o Q, uma régua log de 0,1 a 10⁵ com a marca turquesa e um mini x(t) laranja traçado por cursor: SUSPENSÃO (crítico, volta de uma vez), BANCADA COM ÁGUA (Q 7,9), QUARTZO 32.768 Hz (`Q ~ DEZENAS DE MILHARES`, sem número; B4-4.p1: a marca corre até 3·10⁴). Linha `PICO FINO ⇔ DEMORA PARA RESPONDER E PARA PARAR` em (0, −3,0). Coluna normal em x = 0,6.
- **S1:** as duas bancadas reduzidas (escala 0,5; pisos 2 e 0; equilíbrio em x = −5) com `Q = 7,9` e `Q = 31,6` em moldura turquesa (centro x = −1,2); painel ⟨P⟩ com zoom e origem **(−7, −3)**, as duas curvas e a chave Δω da água.
- **S2:** CTA em dois tempos (padrão). Depois a prévia: diapasão 2D centrado em x = −5 com `440 Hz · Q = 1.000`, painel com origem **(−2, −1)** e a oscilação com envoltória traçada por cursor, pergunta em y = 2,6 e 2,0, `RESPONDA NOS COMENTÁRIOS` em (0, −3,0) turquesa. Resposta nunca escrita nem dita.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Origem(s) / posição |
|---|---|
| H1 | bancadas com piso y = 1 (água) e y = −2 (ar), equilíbrio x = −5 |
| A1 | (−3, −2) |
| B1-1 | piso y = 0; medidor em x = −1,2, y de 1,0 a 2,6 |
| B1-2 | (−7, 0) e (−7, −2) |
| B1-3 | bancada piso y = 1; painel (−7, −3) |
| B1-4 | triângulo com vértice em (−7, −1); painéis (−7, −3) e (−3, −3); sem bancada |
| B1-5 | (−7, 0) e (−7, −2) |
| B1-6, B2-1 | (−7, −2) |
| B2-2 | (−7, −2) com zoom; ω₀ em x = −4 |
| B2-3 | (−7, 0) e (−7, −3) |
| B3-1 | bancada piso y = 1; reservatório centrado em x = −4 |
| B3-2 | bancadas piso y = 1 e y = −2 |
| B3-3 | (−6, −3); TEMPO em (−6, 1) e (−6, −2); miniaturas em (−7, −3) e (−7, −1) |
| B3-4 | régua em y = −2, de x = −7 a −1 |
| B4-1 | (−7, −2), ω₀ em x = −4 |
| B4-3 | régua em y = 0, de x = −7 a −1 |
| S1 | bancadas escala 0,5 pisos 2 e 0; painel (−7, −3) |
| S2 | painel (−2, −1); diapasão em x = −5 |

Outras divergências:
1. **Mini-cartão** no canto inferior direito (§4).
2. **Teto da cordilheira** em 0,25 W com picos cortados (§3); com o teto em 0,8 W da proposta, os picos de b grande sumiam no chão.
3. **B2-2 em diante:** eixo ω com zoom (a largura do ar ficaria com 11 px a 1080p na escala de 0 a 2ω₀).
4. **Sublinhas** (mesmo gatilho, a seguinte desce 0,75 u): B1-4.2 (`[cos ωt sen ωt · cos δ` / `− cos² ωt · sen δ]`), B1-5.5, B1-6.6, B2-2.5, B3-1.1 (`Q = 2π × ENERGIA GUARDADA` / `÷ ENERGIA PERDIDA POR CICLO`), B3-1.3, B3-3.1, B4-1.1. Outras linhas que passarem de x = 7,6 u em 1080p quebram também.
5. **H1:** coluna centrada em (3,5, −0,8); mostrador em caixa centrada em (4,5, 1,6).

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | tempo 1, depois do 8º pico (contador em 8) |
| 02 | H1 | tempo 2, no ritmo |
| 03 | H1 | tempo 3 com a pergunta já transformada (H.4) |
| 04 | A1 | retomada (título já no canto) |
| 05 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 06–11 | B1-1 a B1-6 | última linha da âncora (09 com o mini-cartão ✓ linha 2) |
| 12–14 | B2-1 a B2-3 | última linha |
| 15–16 | B3-1, B3-2 | última linha |
| 17 | B3-3 | palco ALTURA, B3-3.2 escrita, mini-cartão ✓ linha 1 |
| 18 | B3-3 | palco TEMPO, última linha |
| 19 | B3-4 | última linha, faixa acesa |
| 20 | B4-1 | última linha |
| 21–23 | B4-2 | paradas de frente, de lado e de cima (23 com as réguas) |
| 24 | B4-3 | última linha + mini-cartão ✓ linha 3 |
| 25 | B4-4 | última linha |
| 26 | S1 | as três linhas |
| 27 | S2 | prévia completa |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.1 → 1.5:** `E = ½mv² + ½kx²` → `dE/dt = m v a + k x v` → `v` sai como fator comum por glyph map → `m a + k x = F − b v` (voa da equação do topo; `−b v` atravessa a igualdade) → `dE/dt = F v − b v²`.
- **B1-2:** `cos² + sen² = 1` → médias iguais ⇒ ½ → `sen cos = ½ sen 2ωt` → média zero.
- **B1-3:** x → v (derivada escrita) → `b v²` → média com o ½ que voa da B1-2.2.
- **B1-4.1 → 4.6:** `F v` → seno da diferença aberto (duas sublinhas) → médias substituídas (`0 · cos δ − ½ · sen δ`) → `½ F₀ ω A sen δ` → `sen δ = bωA/F₀` (voa do triângulo) → `½ b ω² A² = ⟨b v²⟩` com F₀ riscado por glyph map.
- **B1-5.5:** as duas sublinhas, com `k = mω₀²` como chave antes do agrupamento.
- **B1-6.3 → 6.6:** substituição → divisão por ω² em cima e embaixo por glyph map (ω² desce dividindo o colchete) → `k/ω = mω ⇒ ω = ω₀` → `P_máx = F₀²/2b` → `= 0,40²/(2·0,40) = 0,20 W`.
- **B2-1.1 → 1.6:** `⟨P⟩ = P_máx/2` → frações cruzadas `2[(mω − k/ω)² + b²] = 4b²` → `(mω − k/ω)² = b² ⇒ mω − k/ω = ±b` → multiplicado por ω: `mω² ∓ bω − k = 0` → Bhaskara `ω± = (±b + √(b² + 4mk))/2m` → `Δω = 2b/2m = b/m`. O sinal de cima dá ω₊.
- **B2-2.1:** produto ω₊ω₋ com a diferença de quadrados escrita antes de `k/m = ω₀²`.
- **B2-3.1 → 3.4:** amplitude ∝ e^{−γt} → E ∝ amplitude² ∝ e^{−2γt} = e^{−(b/m)t} → τ_E = m/b → `(b/m)·(m/b) = 1`.
- **B3-1.3:** `⟨P⟩ · T = ½ b ω₀² A² · 2π/ω₀` (sublinha) `= π b ω₀ A²`; B3-1.4 e 1.5 com os números.
- **B3-2.1 → 2.4:** a fração inteira → `2π·½` com `π` vira 1 e `A²` riscado por glyph map → `Q = k/(bω₀)` → `k = mω₀² ⇒ Q = mω₀/b` → `Q = √(km)/b` → números da água (com `√10`) e do ar.
- **B3-3:** cada cara com a conta inteira (3.1 em duas sublinhas; 3.5 com `γ = ω₀/2Q` e `T₀ = 2π/ω₀` escritos antes do produto `= π`).
- **B3-4.1 → 4.3:** `γ/ω₀ = 1/(2Q)` → ω_d → ω_pico.
- **B4-1.1 → 1.3:** diferença de quadrados → chave `(ω₀ + ω)/ω ≈ 2` → lorentziana.
- **B4-3.4:** `Q = √(km)/b` → troca termo a termo por glyph map (m → L, b → R, k → 1/C) → `Q = (1/R)√(L/C)`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `m`, `b`, `k` da bancada (B1-1), `bωA` do triângulo (B1-4.5), `0,20 W` do topo da curva (B3-1.5), `15,8 cm` e `2 cm` das marcas do palco ALTURA (B3-3.2), `Δω` da chave (B3-3.3), `Δω = b/m` da B2-1.6 para a B4-2.2, `Δω · τ_E = 1` da B2-3.4 para a B4-4.1.

## 6. QA (rode `qa80.py`, `qa_emendas80.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; origens e equilíbrios conforme §4.1 (`grade_v1.txt`); nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 120 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | EDO por RK4 ≤ 1/240 s. H1: livres de 10 cm, no 8º pico água 0,41 cm e ar 4,52 cm; no ritmo (D = 0,5 cm) água 3,95 cm e ar 15,81 cm; em 0,95 ω₀ água 3,23 cm e ar 4,90 cm; ± 1 %. Corpo (D = 2 cm): A(ω₀) = 15,81 cm, E = 0,250 J constante no ritmo (variação < 0,5 %), ⟨F v⟩ = ⟨b v²⟩ = 0,200 W (± 1 %), F v ≡ b v² no ritmo (diferença < 1 %). Livre: τ_E 1,25 s e 5,0 s. Na bancada, no pico, nada encosta |
| 6 | Gráficos | pico de ⟨P⟩ exatamente em ω₀ (x = −4) e o de A um tiquinho à esquerda; ω± nos valores do §4 (± 0,005 rad/s); faixa do ar 4× mais estreita que a da água; zoom com ω₀ parado em x = −4; lorentziana e exata coincidindo no pico; curvas do rádio com 50 % e 6 % nas vizinhas; nenhuma curva cortada na borda do painel (a cordilheira é cortada só no teto, de propósito) |
| 7 | Movimento (`tela_parada_v1.txt`) | diff entre quadros: listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA) e o % de tela parada, que deve ficar **≤ 25 %**; toda curva traçada por cursor (nunca pronta no 1º quadro); bancada sempre andando quando está na tela |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0 (nenhum quadro com elementos das duas âncoras, exceto os que persistem); ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB4, PS; duração total no `montagem_v1.txt` |
| 9 | Three.js | mapeamento e teto do §3; linhas de meia potência sobre a superfície; três paradas secas; rótulos e réguas presos ≤ 2 px; custo por quadro registrado; sem sombra/brilho/reflexo |
| 10 | Ponte | cartão R1 com selo GEO; mini-cartão com ✓ turquesa na linha 2 (B1-4.6), linha 1 (B3-3.2) e linha 3 (B4-3.4); selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 no B1-5, B2-3, B3-4 e B4-4; nenhum livro na tela |
| 11 | Cores | x, A, D laranja; ω, ω₀, ω±, Δω, τ_E, T, v violeta; F, F₀ azul; k azul-gelo; m rosa; b, γ, perda, `b v²` HEAT (inclusive no expoente); ⟨P⟩, `F v`, P_máx ciano; a verde; E e Q brancos, Q em moldura turquesa; δ âmbar; ÁGUA `#6EC6FF`, AR `#C9D6E3`; potencial magenta `#EA63FF`; "sen" na tela |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos/unidades 16 px; mini-cartão e fichas ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 13 | Alvos | 27 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a cena Three.js (cordilheira: superfície nova, nada portado do arsenal), a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`; câmera em perspectiva na cordilheira.
- Animar o bloco com fórmula aproximada em vez da EDO; bancada em outra escala que não 12 cm/u.
- Número do Q do quartzo na tela; a resposta do desafio do S2 na tela ou na fala; "próximo vídeo" ou citação de vídeo que não está no ar.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; reescrever a fala.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 27 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
