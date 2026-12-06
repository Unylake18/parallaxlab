# HANDOFF v1 · yt_0074 · FÍSICA II · EP. 02 · Energia, fase e superposição de MHS · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_21t2_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** (refino externo já filtrado) e serve aqui só para estimar tempos. A voz só vem no handoff final, depois do preview aprovado. Os stills nativos 1920×1080 são a única exceção e servem só para o QA (§1).
> **Números provisórios:** `yt_0074` · **FÍSICA II · EP. 02**, combinados com o 2.1-T3 (pêndulos = `yt_0075` · EP. 03). Se o Kaio mudar, troque só o id, a pasta e o `EP. 02` da tela.
> **Duração:** ≈ **22:07** de fala (3.980 palavras a 3 p/s). É estimativa, **não** alvo. Não acelere a escrita, não tire degrau e não estique cena para chegar num número.
>
> Segundo vídeo da série Física II · Oscilações e Ondas. Ele herda o padrão do EP. 01:
> - fundo oficial 43 "fio de luz";
> - paleta;
> - ponte ensino médio → superior.
>
> Ele traz **duas cenas Three.js**: a hélice do tempo (B2-4) e o harmonógrafo (B3-6). Abertura curta: gancho + bem-vindos + retomada em uma frase. **Sem trailer.**

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. **O padrão da Física II já está no repositório?** Confira:
   - `assets/fisica2/fundo.py`;
   - `assets/fisica2/fundo_fisica2_1920x1080.png`;
   - a seção `## Série Física II · Oscilações e Ondas` em `docs/padrao_video_longo.md`.

   Esse registro é o lote P0 do EP. 01 (`yt_0073`).
   - Se os três existirem: **não refaça** o P0; só use.
   - Se faltar algum: aplique o **lote P0** do §3 antes de qualquer render.
3. Procure `videos_longos/yt_0074_*`:
   - não existe → crie (§2);
   - existe vazia → reutilize;
   - tem trabalho desta produção → continue dali;
   - tem trabalho de origem incerta → **não apague nem substitua**; relate e pare só a operação afetada.
4. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0074_energia_fase_superposicao_mhs/referencia/` só o que falta.
5. Se faltar um arquivo indispensável, aquela etapa fica bloqueada. Não recrie alvo nem trecho de narração por aproximação.

### 0.1 Fontes de verdade e precedência
1. **`AGENTS.md`:** ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", 3D em Three.js, CRF).
2. **Narração e proposta:** `referencia/fisica2_21t2_narracao_v1_1.md` + a proposta v1.1 §5. Elas dão:
   - as âncoras;
   - a fala;
   - a **Tela**;
   - a **Coluna**, com `[ensina]`/`[mecânica]` e o centro y de cada linha;
   - os gatilhos em **negrito**.

   Regra: 1 gatilho ↔ 1 linha da coluna, na ordem. No H1, A1, R1, B2-4 e S2 os negritos disparam textos, selos, cartões e o 3D.
3. **Alvos:** `referencia/quadros_alvo_v1/`, com 25 jpg 1920×1080, `00_folha_contato_v1.jpg` e o gerador `qa22.py` (matplotlib). Eles dão **posição, tamanho e cor**.
   - O `qa22.py` tem uma chave por alvo (`python3 qa22.py <saida> 07` gera só o 07). Os helpers ficam em unidades do Manim: `bancada`, `vet`, `eixos`, `curva`, `chave_h`/`chave_v`, `moldura`, `selo`, `cartao_em`, `barra` (barra de energia K/U), `fasor` e `plano_xy`.
   - Se a proposta e o `qa22.py` divergirem numa posição, **vale o `qa22.py`**. A lista das divergências conscientes está no §4.1.
   - O alvo fixa geometria e cor. As fontes e o traço são os do Manim: Space Grotesk para texto e MathTex para matemática.
   - Os alvos **14 e 23 são mocks 2D** dos quadros Three.js. Deles valem a composição, a posição na tela e o enquadramento final, não o render.
4. **Matemática:** a proposta v1.1 §2 e §5 (`referencia/fisica2_21t2_energia_fase_superposicao_proposta_v1_1.md`), com a conta inteira. Ela foi conferida em `referencia/verificacao/verifica_21t2.py` → `saida.txt` (sympy **77/77**).
5. **Padrão da série:** `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md` (fundo, paleta, cabeçalho, ponte, voz).
6. **Este handoff:** implementação, lotes, Three.js, restrições e QA.
7. **Unidades-base (§2):** só para portar infraestrutura.

**Precedência por assunto:**

| Assunto | Fonte |
|---|---|
| Matemática | proposta |
| O que se fala, a ordem e o momento | narração v1.1 |
| Aparência e posição | alvos |
| Procedimento, 3D e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Se houver conflito objetivo de matemática: preserve a proposta e a narração, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **Arquivos que você pode alterar:**
   - `videos_longos/yt_0074_energia_fase_superposicao_mhs/`;
   - os arquivos globais do lote **P0** (§3), **somente se** o P0 ainda não tiver sido aplicado pelo EP. 01.

   Nada mais fora disso.
2. **Escopo: o vídeo inteiro numa passada só**, lote a lote, nesta ordem. Cada lote começa quando o anterior passou no QA do §6.
   1. **`P0`** (condicional, §3). Sem render.
   2. **`PB1`** (B1-1 a B1-7) primeiro. Ele calibra:
      - o fundo como `background_image` e a retícula alinhada;
      - a caneta e a coluna em x = 0,6;
      - a bancada padrão;
      - a barra de energia;
      - o gráfico de energia × x;
      - os gráficos K(t) e U(t);
      - a volta do cartão `ENSINO MÉDIO` com ✓.

      Compare com os alvos 04–07 antes de seguir. Os alvos do lote são 04–10.
   3. **`PB2`** (B2-1 a B2-6), alvos 11–16:
      - a largada e o triângulo;
      - o quadrante;
      - o círculo de referência com as três projeções;
      - **a cena Three.js da hélice** (§4.4);
      - o plano de fase;
      - as duas bancadas defasadas.
   4. **`PB3`** (B3-1 a B3-6), alvos 17–23:
      - fasores;
      - lei dos cossenos;
      - batimentos;
      - a elipse com os dois círculos;
      - o círculo como dois MHS;
      - a grade de Lissajous;
      - **a cena Three.js do harmonógrafo** (§4.4).
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–03, 24 e 25.
   6. `montar.py`, `qa_emendas74.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte para a emenda ficar ≤ 1 px.

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PS.

   Se um lote for reprovado, corrija só esse lote. Se houver **bloqueio real** (por exemplo, o Three.js não roda na máquina), não simule evidência: entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o resultado do QA.
3. **Não invente.** Nada de efeito que não esteja escrito aqui: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando no Manim, fundo animado, bloom no Three.js.

   **Movimento permitido:**
   - os blocos oscilando em MHS exato, x = A cos(ωt + φ) com o tempo do vídeo, e a mola esticando junto;
   - setas crescendo (`GrowArrow`) e acompanhando o valor;
   - a divisa da barra de energia subindo e descendo com o bloco;
   - cursores e pontos andando nos gráficos;
   - ponteiros e fasores girando em ritmo constante;
   - o ponto deixando rastro (plano de fase, elipse, Lissajous);
   - a roda do H1 e o traço que desenha a figura 2:3;
   - o cartão `ENSINO MÉDIO` entrando, encolhendo para o canto e voltando;
   - as duas câmeras Three.js do §4.4, e só elas.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo v1 do mesmo instante, em resolução cheia.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 22:07, 960×540, 15 fps) | `renders/v1/yt_0074_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Cenas Three.js (quadros PNG + `timeline.json` + o mp4 da cena em 960×540) | `threejs/helice/`, `threejs/harmonografo/` |
| QA (relatórios do §6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas entre lotes | `renders/v1/qa/emendas_v1.jpg` + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Tamanhos, gatilhos, grade, ordem da caneta, sincronia, MHS, alinhamento 3D | `renders/v1/qa/tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `sincronia_v1.txt`, `mhs_v1.txt`, `threejs_alinhamento_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |
| Diff do P0 (só se aplicado agora) | `renders/v1/qa/p0_diff.txt` |

Os stills de comparação são **renderizados nativamente em 1920×1080**, pelo fluxo `still.sh` + `compara.py` da base. Para os alvos 14 e 23, o still é o quadro Three.js do mesmo instante em 1920×1080 com a camada Manim por cima. Isso não autoriza master nem vídeo 1080p.

`self.marca` é o estado estabilizado depois da última ação da âncora e antes da saída seguinte. A tabela do §4.2 dá o instante de cada alvo.

## 2. Criar a unidade

```
videos_longos/yt_0074_energia_fase_superposicao_mhs/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k74.py                   (kit: bancada, barra de energia, setas, gráficos, fasores, plano x–y, caneta, coluna, cartão/selos)
  cena.py                  (PH, PA, PB1, PB2, PB3, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  threejs/helice/          (cena, render por quadro, timeline.json)
  threejs/harmonografo/    (idem)
  montar.py · qa74.py · qa_emendas74.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só para portar infraestrutura; não altere nenhuma):**
- **O próprio EP. 01** (`videos_longos/yt_0073_*`), se já existir no seu checkout: kit da Física II (`k73.py`), fundo, cartão/selos, bancada.
  - Copie e renomeie para `k74.py`. Não edite o original.
- **Infraestrutura de longo:** o longo mais recente já fechado (yt_0070 ou yt_0069).
  - Copie e adapte: caneta glifo a glifo, coluna, gatilhos por palavra estimada, `montar.py`, `still.sh`, `compara.py`, `qa_montagem.py`, `qa_emendas`, `FLASH POR QUADRO`.
  - **Não** traga o fundo violeta, o `papel(ax)` do Cálculo como fundo nem a projeção oblíqua. A exceção é o painel do B1-4 (§4.3).
- **Three.js:** `videos_longos/yt_0015_momento_impulso/threejs/` e `videos_longos/yt_0016_sistemas_momento/threejs/`. Use-os como modelo de render por quadro com câmera controlada e de `timeline.json` (copie; não altere).
- **Vocabulário de física** (bancada, setas finas, cores da Mecânica): `videos_longos/yt_0025_momento_angular_corpo_rigido/`.

**Config:** `template/config_horizontal.py` (quadro 16 × 9 u, 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120`; `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6 (id, formato, disciplina, bloco, módulo, referência, série pública, abertura, perguntas, payoff, aplicações, `3d_threejs`, `solido_3d: nenhum do arsenal Blender`, fundo, física congelada, cores, gancho).
- Acrescente `## Estado`, com uma linha por lote.
- `Série pública: **FÍSICA II · EP. 02**`; `# ENERGIA, FASE E SUPERPOSIÇÃO DE MHS`.

## 3. Lote P0 (condicional): registrar o padrão da Física II

**Só se o §0.0 item 2 encontrou o padrão ausente.** Se o EP. 01 já aplicou, pule para o PB1 e escreva no relatório "P0 já aplicado pelo yt_0073".

Este handoff autoriza estas edições globais nesse caso. Ninguém mais deve estar editando `docs/` ou `assets/` ao mesmo tempo; se estiver, pare o P0 e relate.

1. **Asset do fundo:** copie para `assets/fisica2/`:
   - `referencia/padrao_fisica2/fundo_oficial/fundo_fisica2_1920x1080.png`;
   - `fundo_fisica2_960x540.png`;
   - `gerar_fundo.py`.

   Confira que a retícula do PNG 1920×1080 está em x = 960 ± 120n e y = 540 ± 120n, com erro ≤ 1 px. Grave a medição em `p0_diff.txt`.
2. **Helper:** `assets/fisica2/fundo.py` com `aplicar_fundo_fisica2(scene)`.
   - Ele põe `camera.background_image` no PNG da resolução do render: 1920 para ≥ 1080p, 960 para o preview.
   - Ele não desenha nada animado.
3. **`docs/padrao_video_longo.md`:** crie a seção `## Série Física II · Oscilações e Ondas (exceção de fundo)`, logo depois da seção Cálculo I–IV. Conteúdo, em resumo do `PADRAO_fisica2_oscilacoes_ondas_v1.md` §1–§3 (não cole o arquivo inteiro):
   - fundo 43 parado, nada abaixo de y = −3,6 u, eixos sobre a retícula;
   - paleta;
   - cabeçalho `OSCILAÇÕES E ONDAS · TÍTULO` e série pública `FÍSICA II · EP. NN · TÍTULO`;
   - ponte em 3 passos: cartão GEO, ✓ turquesa, selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`; nunca livro na tela nem na fala;
   - pronúncia: ômega, phi, lâmbda, gama; ξ nunca pronunciado;
   - T só para período; tensão é F_T;
   - 3D em Three.js só onde a câmera trabalha.
4. **`AGENTS.md`:** na lista "Consulte conforme necessidade", uma linha:

   > `docs/padrao_video_longo.md` seção "Série Física II · Oscilações e Ondas" + `assets/fisica2/` — fundo azul-petróleo com retícula, paleta e ponte ensino médio → superior; ler ao implementar qualquer longo dos módulos 2.1–2.6.
5. **Didática global:** é de outro handoff (`HANDOFF_registrar_didatica_global.md`, no zip só como referência). **Não aplique por aqui.** Se já tiver sido aplicado, só não o desfaça.

## 4. Gestos de tela (por âncora)

O que cada âncora faz está na proposta §5 (**Tela**). Aqui vão o alvo, o instante do alvo e o que costuma dar errado.

**Aparato padrão (igual ao EP. 01), em u do Manim:**

| Elemento | Posição e forma |
|---|---|
| Parede | aço em x = −6,8, de piso a piso + 1,8 |
| Piso | aço, y = 0,4 (ou o do alvo, §4.1), de x = −6,8 a −1,3 |
| Bloco | 1 × 1 u, preenchimento #2A3442, borda rosa, `m` rosa no centro; centro em x = −3,5 no equilíbrio |
| Equilíbrio | linha tracejada branca fina; `x = 0` **acima** da linha |
| Mola | 10 espiras da parede à face do bloco, esticando junto; `k` azul-gelo acima |
| Amplitude na tela | 1 u = 2 cm nas bancadas (nos gráficos de energia e no plano de fase, 1 u = 1 cm, como diz cada âncora) |
| Setas finas | x laranja em piso + 2,0; v violeta em piso + 2,5; F azul em piso − 0,5; rótulo sempre **além da ponta** |
| Barra de energia | x = −0,9, base y = 0,4, altura 2,4 u fixa, contorno branco; K ciano embaixo, U magenta em cima |
| Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` | acima da coluna, centro (3,4; 3,3) |
| Cartão `ENSINO MÉDIO` pequeno | (4,3 … 7,1; topo 3,45), salvo no B2-3 (§4.1) |

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Proposta | Alvo v1 | Por quê |
|---|---|---|---|
| H1 | roda com centro (−4,6; 1,2) | centro **(−4,6; 1,3)**; luz em três setinhas creme `#FFF3C4` com `LUZ`; bancada pequena com piso em y = −2,3, logo abaixo do trilho | a mesma linguagem do S2 do EP. 01; a linha branca liga pino, sombra e bloco na vertical |
| B1-1 | gráfico F × x com origem (−4,0; −1,0) | igual, e o bloco puxado até x = 1,5 u; o aparato fica com o piso em **0,4** | sem mudança de geometria; o eixo F termina em y = −3,0 |
| B1-4 | etiqueta `PONTOS DE RETORNO` | duas etiquetas pequenas `RETORNO` **acima** dos pontos (y = 0,3), e `−A`/`+A` logo acima do eixo, por fora das parábolas | embaixo do eixo (y = −3,2) não cabe nada: zona livre |
| B1-5 | eixo de x(t) em y = −0,8; K, U com eixo em y = −3,2 e picos de 1,6 u | x(t) em **y = −0,55** (pico 0,65 u); K, U com eixo em **y = −3,3** e picos de **1,5 u** | os dois gráficos se tocavam em y = −1,6 |
| B1-6 | o gráfico de energia do B1-4 volta pequeno, mais as três barras | **só as três barras** (x = 0, A/2, A), com legenda K/U ao lado | espaço; os números da coluna já fazem o papel do gráfico |
| B2-1 | aparato padrão | piso em **y = 1,3**; o triângulo fica embaixo, de (−5,0; −0,3) | o triângulo D5 precisa de 2 u de altura sem passar de −3,6 |
| B2-3 | cartão no canto superior direito | cartão em **(−7,5 … −4,7; topo 3,3)**, no canto superior **esquerdo**; trilho em y = −1,2; bancada pequena com piso em y = −3,3 | a linha B2-3.1 é longa e o cartão a cobriria |
| B2-5 | origem (−3,5; 0,0) | origem **(−3,5; −0,3)**; bancada pequena no canto superior esquerdo (piso 2,4); seta âmbar `HORÁRIO` no alto à direita do círculo | o círculo de 2,5 u e a bancada sem se tocar |
| B3-3 | faixa com os dois sinais finos acima da soma | os dois sinais finos **sobre o mesmo eixo** da soma, apagados (alpha 0,45); chave `1 s` **acima** da faixa (y = −0,9) | a chave embaixo passaria de −3,6 |
| B3-4 | origem (−3,5; 0,4) | origem **(−3,5; 0,1)**; círculo de referência do x acima (raio 0,64 u, centro y = 2,6), o do y à esquerda (raio 0,84 u, centro x = −6,5) | o círculo de cima não encosta no cabeçalho |
| S1 | quatro linhas centradas em 1,8 / 0,8 / −0,2 / −1,2 | igual | — |

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | depois do 3º gatilho: pino a 35°, sombra e bloco alinhados, figura 2:3 quase fechada (¾ do traço), `COINCIDÊNCIA?` |
| 02 | A1 | depois da retomada, antes de sumir |
| 03 | R1 | depois de R.5, antes de o cartão encolher |
| 04 | B1-1 | depois de B1-1.6, bloco parado em x = 1,5 u, cartão com ✓ |
| 05 | B1-2 | depois da moldura B1-2.7, bloco em x = +0,6 indo para a esquerda (barra K ≈ 0,64), cartão com ✓ |
| 06 | B1-3 | depois da moldura B1-3.6 |
| 07 | B1-4 | depois da moldura B1-4.6, bloco em x = +1,2 cm no gráfico (segmento U/K visível) |
| 08 | B1-5 | depois de B1-5.5, cursor em t = T/8 (primeiro K = U) |
| 09 | B1-6 | depois de B1-6.7 |
| 10 | B1-7 | depois de B1-7.2 |
| 11 | B2-1 | depois de B2-1.8, bloco na largada (x₀ = 0,75 u) com a seta v₀ |
| 12 | B2-2 | depois da moldura B2-2.7, com o fantasma riscado e a calculadora |
| 13 | B2-3 | depois da moldura B2-3.7, Q a 40°, as setas v e a e suas sombras, cartão com ✓ |
| 14 | B2-4 | mock: câmera no meio do giro (≈ 45°). **O alvo real é o quadro final de lado**, quando o Manim põe os eixos x(t): o rastro tem de coincidir com o cosseno do 2D (≤ 2 px) |
| 15 | B2-5 | depois da moldura B2-5.5: círculo novo de 2,5 cm cheio, o de 2 cm tracejado, ponto a −30° |
| 16 | B2-6 | 2º estado (Δφ = π/2): x₁ na ponta, x₂ no centro, selo do estado aceso, chave `T/4` entre os picos |
| 17 | B3-1 | depois da moldura B3-1.3 |
| 18 | B3-2 | depois de B3-2.7, com os três quadrinhos 7/5/1 |
| 19 | B3-3 | depois de B3-3.5 |
| 20 | B3-4 | construção do δ = π/4, depois de B3-4.6, com as 8 posições numeradas |
| 21 | B3-5 | depois da moldura B3-5.2 |
| 22 | B3-6 | parte (1), depois de B3-6.3, com os toques marcados na 1:2 de δ = π/2 |
| 23 | B3-6 | parte (2): mock do **quadro final** do harmonógrafo, câmera de cima, figura 2:3 encolhendo |
| 24 | S1 | depois de S.4 |
| 25 | S2 | prévia (2º tempo) |

### 4.3 Pontos de atenção por âncora
- **H1:**
  - A roda gira com ω de vídeo = 2π/2,0 s; o bloco da bancada pequena faz o mesmo MHS da sombra, com erro ≤ 1 px por quadro (`mhs_v1.txt`).
  - Sem cabeçalho e sem fórmula.
  - O traço laranja da figura 2:3 é x = 1,7 cos 2τ e y = 1,7 cos(3τ + π/4) em torno de (3,8; 0,2), desenhado por `Create`.
- **A1:** logo do repositório (`assets/branding/overlays/parallax_lab_logo_horizontal.png`, recortado no conteúdo); `FÍSICA II · EP. 02` em turquesa pequeno; a retomada nas cores das grandezas, com a caneta. Nada de "no vídeo anterior" na tela.
- **R1:**
  - O cartão é o `cartao_em(...)` do kit (do EP. 01, se existir), com cinco gatilhos.
  - Ele volta pequeno no B1-1.5, no B1-2.7 e no B2-3.7. O ✓ turquesa entra com a caneta.
- **B1-1:**
  - O F da linha B1-1.2 voa da reta do gráfico.
  - O triângulo magenta (alpha ≈ 0,38) cresce junto com o bloco até x = 1,5 u.
  - A primitiva usa colchete `[s²/2]₀ˣ` e a substituição dos limites aparece escrita (`x²/2 − 0`).
- **B1-2:**
  - A barra de energia tem a altura fixa. A divisa K/U fica em `1 − cos²(ωt + φ)` e anda com o bloco no mesmo quadro.
  - O glyph map da B1-2.6 põe ½kA² em evidência.
- **B1-3:** sem gráfico. O glyph map da B1-3.4 põe o v em evidência.
- **B1-4:**
  - O painel de energia × x tem escala vertical de 0,8 u por 0,010 J, que não cai na retícula do fundo. Desenhe a grade só dentro do painel, em #1A4A58 (como o `papel(ax, area=...)`), e só nesse painel.
  - O segmento vertical no x do bloco é magenta até a parábola e ciano até a reta E.
  - K(x) é uma parábola invertida ciano, **só entre −A e +A**.
- **B1-5:**
  - Eixo t com 1 u = T/4.
  - K e U se cruzam em E/2 nos instantes T/8 + n·T/4, com marquinhas brancas.
  - O cursor branco vertical cruza os dois gráficos.
- **B1-6:** as três barras (larg. 0,5 u, altura 1,6 u) mostram K = 1, ¾ e 0 da energia. As frações ficam escritas só na coluna e na fala; na barra é só a divisa.
- **B1-7:** a curva GEO tracejada da "mola real" (U + termo de 4ª ordem, endurecendo) coincide com a parábola no fundo. A faixa turquesa (alpha ≈ 0,09) marca |x| ≤ 1 u. Nenhuma fórmula da curva real na tela.
- **B2-1:**
  - O triângulo D5 nasce no gatilho B2-1.6, em escala 1 u = 1 cm.
  - O cateto v₀/ω desce (sinal de v₀ > 0 com φ < 0).
- **B2-2:**
  - O ângulo φ âmbar abre **para baixo** a partir do eixo (sentido horário).
  - A calculadora é um retângulo cinza com o texto `tan⁻¹(−4/3) = −53,1°`. Ela não é efeito: é conteúdo, sem brilho.
  - O fantasma do 2º quadrante (126,9°) entra tracejado e é riscado em vermelho-claro (`#FF5A5A`), duas linhas finas.
- **B2-3:**
  - Q gira **anti-horário**.
  - A sombra P no trilho (y = −1,2) e o bloco da bancada de baixo ficam com o mesmo x a cada quadro.
  - v_Q é tangente com |v_Q| ∝ ωA; a_Q aponta para o centro.
  - As sombras das setas ficam logo acima e logo abaixo do trilho.
- **B2-4:** cena Three.js (§4.4). Texto pequeno embaixo, no 2º gatilho: `DE FRENTE: CÍRCULO · DE LADO: COSSENO`.
- **B2-5:**
  - Escalas iguais nos dois eixos: o círculo é redondo, erro ≤ 1 px.
  - O ponto gira **horário**.
  - No B2-5.5 o círculo de 2 cm fica tracejado e nasce o de 2,5 cm.
- **B2-6:**
  - Os três estados ficam em sequência; um selo pequeno por estado (`Δφ = 0`, `Δφ = π/2`, `Δφ = π`), o ativo com borda âmbar.
  - x₂ adiantado: o pico de x₂ vem **antes** do de x₁ (curva deslocada para a esquerda) e o ponteiro de x₂ fica 90° à frente no sentido anti-horário.
- **B3-1:** o conjunto de fasores gira rígido. As três sombras no eixo horizontal e as três curvas embaixo, com a resultante mais grossa.
- **B3-2:**
  - Fasores parados em t = 0, X e Y tracejados, Δφ âmbar entre o prolongamento de A₁ e A₂.
  - Os três quadrinhos (A₁ = 3, A₂ = 4 na mesma escala) entram no gatilho B3-2.7.
  - B3-2.2 é a linha mais longa: confira x ≤ 7,6 u. No alvo, ela coube em tamanho 17. Se ficar pequena demais no Manim (altura < 80 % das outras), quebre em duas sublinhas com o mesmo gatilho.
- **B3-3:**
  - A faixa é um trecho de 1 s comprimido. Use 10 ciclos visíveis por sinal (9,5 e 10,5 no alvo), só para leitura; a razão real de 439/441 não é desenhada.
  - O envelope é tracejado laranja-escuro.
  - Os diapasões são um ícone 2D simples em aço.
- **B3-4:**
  - Os blocos pequenos oscilam em x (embaixo) e em y (à esquerda).
  - A sequência de δ é 0, π/4, π/2, 3π/4, π, com o valor âmbar no canto do plano.
  - A construção ponto a ponto com os dois círculos de referência e as 8 posições numeradas acontece no δ = π/4.
  - No δ = π/2, uma seta âmbar pequena mostra o sentido horário.
- **B3-5:** A = B = 1,6 u, δ = −π/2. O ponto desenha o círculo **anti-horário**; o círculo de referência do B2-3 aparece por cima, tracejado, coincidindo.
- **B3-6 (1):** a grade 3 × 3 é desenhada uma figura por vez (`Create`). As razões ficam em violeta à esquerda, os δ em âmbar em cima. Os toques (4 pontos brancos) e o quadrado tracejado ficam só na 1:2 de δ = π/2.
- **S1:** só a retícula; quatro linhas centradas, uma por gatilho.
- **S2:**
  - CTA padrão com `self.clear()`, sozinho.
  - Depois a prévia: o quadro final do harmonógrafo, pequeno, à esquerda (4,2 × 3,6 u), a seta `F` azul vertical para baixo com `GRAVIDADE`, a pergunta em duas linhas e o selo `PRÓXIMO VÍDEO: PÊNDULOS`.
  - A resposta não é dita, e nada de pêndulo com L, g ou fórmula.

### 4.4 Cenas Three.js

Siga o `AGENTS.md` ("3D: Three.js primeiro") e os modelos do yt_0015/yt_0016:
- render por quadro com câmera controlada;
- `timeline.json` com as coordenadas de tela dos pontos que o Manim prende;
- alinhamento 3D × Manim ≤ 2 px.

O Three.js dá o objeto; rótulos, valores e textos são do Manim. Sem bloom, sem sombra projetada, sem reflexo, sem partícula. Iluminação plana, materiais foscos, linhas nas cores da paleta.

**Fundo durante o 3D:**
- a cena Three.js renderiza com fundo transparente (ou o PNG da Física II por baixo, à sua escolha);
- a retícula do fundo faz fade para ~25 % enquanto o 3D está na tela e volta ao normal na transição para o 2D;
- é o único "fundo que muda" permitido, e é uma troca de opacidade, não animação.

**B2-4 · hélice do tempo**
- **Geometria:**
  - plano vertical translúcido (GEO, alpha ≤ 0,08) com o círculo de raio A (laranja, tracejado fino) e o ponteiro laranja;
  - o ponto Q (branco) gira com ω constante e avança ao longo do eixo do tempo, perpendicular ao plano;
  - o rastro laranja (tubo fino ou linha de 3 px a 1080p) forma a hélice, com duas voltas visíveis.
- **Câmera:**
  1. começa de frente, olhando ao longo do eixo do tempo (só o círculo aparece);
  2. gira 90° em ~6 s (easing suave nas pontas) até a vista lateral;
  3. **para exatamente** na vista lateral, no quadro em que o Manim põe os eixos x(t) por cima.
- **Transição para o 2D:** o rastro de lado tem de coincidir com `x(t) = A cos(ωt + φ)` desenhado pelo Manim na retícula (origem num cruzamento, 1 u = T/4), com erro ≤ 2 px. Depois disso, o 3D sai por corte e fica o 2D.
- **`timeline.json`:** por quadro, a posição de tela de Q, da ponta do ponteiro, do centro do círculo e de dois pontos do eixo t. O Manim prende neles `x`, `t`, `A` e `θ`.

**B3-6 · harmonógrafo**
- **Geometria:**
  - mesa simples (tampo aço #7A8696, pés finos), papel creme claro (`#E8E4D8`, fosco) e uma caneta (cilindro fino aço com ponta laranja);
  - o papel vai e vem numa direção e a caneta na outra, ω₁ : ω₂ = 2 : 3, δ = π/4;
  - amplitude com decaimento exponencial lento (só visual; a fala não fala de atrito como física);
  - o traço laranja fica no papel.
  - **Sem pêndulo, sem fio, sem L, sem g e sem fórmula de período.** Os dois movimentos são guias simples (trilhos), para não invadir o 2.1-T3.
- **Câmera:**
  1. começa em diagonal (≈ 35° acima do tampo);
  2. sobe até ficar exatamente de cima no fim;
  3. o quadro final tem a figura alinhada à mesma figura 2:3 desenhada pelo Manim em 2D (≤ 2 px), que é o quadro que o S2 reaproveita.
- **`timeline.json`:** por quadro, os 4 cantos do papel e a ponta da caneta na tela.

**Preview e custo:**
- no preview, renderize os quadros em 960×540 a 15 fps;
- renderize em 1920×1080 só o quadro de cada alvo (14 e 23) e o quadro de transição para medir o alinhamento;
- anote em `threejs_alinhamento_v1.txt` o custo por quadro e o erro em px.

## 5. Contas (o que a tela escreve, linha a linha)

Copiado da proposta v1.1 §5. Uma linha por gatilho, na ordem.
- O número entre parênteses é o centro y da linha na coluna (x = 0,6, alinhada à esquerda, até x ≤ 7,6).
- `[mecânica]`: a voz diz ação e resultado. `[ensina]`: a voz explica.
- Linha que passar de 7,6 u quebra em duas sublinhas com o mesmo gatilho. As candidatas são B3-2.2, B3-2.4, B3-2.5, B3-4.5 e B2-3.4.
- Pontuação depois de fórmula mora dentro do MathTex. ⇒, ×, ✔ e algarismos nunca vão em `Text`.
- "sen", nunca "sin", em toda a tela.

**H1 (sem coluna):** gatilho 1 = roda e bloco aparecem juntos com a linha branca; gatilho 2 = o papel e o traço 2:3 começam; gatilho 3 = `COINCIDÊNCIA?`.
**A1 (sem coluna):** os negritos disparam o logo, `FÍSICA II · EP. 02`, o título, `NESTE VÍDEO: …` e a linha da retomada `a = −ω² x  ⇒  x = A cos(ωt + φ)`.
**B2-4 (sem coluna):** gatilho 1 = a câmera começa a girar; gatilho 2 = `DE FRENTE: CÍRCULO · DE LADO: COSSENO`.
**S2 (sem coluna):** o negrito dispara a prévia (2º tempo).

**R1 · como você viu no ensino médio (ponte, passo 1)**
- R.1 `E_c = m v²/2` [ensina]
- R.2 `E_el = k x²/2` [ensina]
- R.3 `E_m = k A²/2 = CONSTANTE` [ensina]
- R.4 `MHS = PROJEÇÃO DO MCU` [ensina]
- R.5 `DE ONDE ISSO VEM?` (selo ENSINO SUPERIOR) [ensina]

**B1-1 · a energia guardada na mola**
- B1-1.1 `W_mola = ∫₀ˣ F ds` (2,5) [ensina]
- B1-1.2 `W_mola = ∫₀ˣ (−k s) ds` (F voa da reta) (1,75) [mecânica]
- B1-1.3 `W_mola = −k [s²/2]₀ˣ = −k (x²/2 − 0)` (1,0) [mecânica]
- B1-1.4 `U = −W_mola` (0,25) [ensina]
- B1-1.5 moldura: `U = ½ k x²` (−0,5) [mecânica]
- B1-1.6 `U = ÁREA DO TRIÂNGULO: ½ · x · k x` (−1,25) [ensina]

**B1-2 · a energia total não muda**
- B1-2.1 `E = K + U = ½ m v² + ½ k x²` (2,5) [ensina]
- B1-2.2 `x = A cos(ωt + φ),  v = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B1-2.3 `K = ½ m A² ω² sen²(ωt + φ)` (1,0) [mecânica]
- B1-2.4 `m ω² = k  ⇒  K = ½ k A² sen²(ωt + φ)` (0,25) [ensina]
- B1-2.5 `U = ½ k A² cos²(ωt + φ)` (−0,5) [mecânica]
- B1-2.6 `E = ½ k A² (sen² + cos²)` (glyph map: ½kA² em evidência) (−1,25) [mecânica]
- B1-2.7 moldura: `E = ½ k A²` (−2,0) [ensina]

**B1-3 · a conservação sai da própria equação (o que o ensino médio não mostra)**
- B1-3.1 `dE/dt = d/dt (½ m v² + ½ k x²)` (2,5) [ensina]
- B1-3.2 `= m v (dv/dt) + k x (dx/dt)` (1,75) [mecânica]
- B1-3.3 `= m v a + k x v` (1,0) [mecânica]
- B1-3.4 `= v (m a + k x)` (glyph map: v em evidência) (0,25) [mecânica]
- B1-3.5 `m a = −k x  ⇒  m a + k x = 0` (−0,5) [ensina]
- B1-3.6 moldura: `dE/dt = 0` (−1,25) [ensina]

**B1-4 · o gráfico da energia**
- B1-4.1 `U(x) = ½ k x²:  PARÁBOLA` (2,5) [ensina]
- B1-4.2 `K = E − U` (1,75) [ensina]
- B1-4.3 `K = 0  ⇒  ½ k x² = ½ k A²  ⇒  x = ±A` (1,0) [mecânica]
- B1-4.4 `½ m v² = ½ k A² − ½ k x²` (0,25) [mecânica]
- B1-4.5 `v² = (k/m)(A² − x²) = ω² (A² − x²)` (−0,5) [mecânica]
- B1-4.6 moldura: `v = ± ω √(A² − x²)` (−1,25) [ensina]

**B1-5 · cinética e potencial trocam duas vezes por período (o que o ensino médio não mostra)**
- B1-5.1 `sen² θ = (1 − cos 2θ)/2,  cos² θ = (1 + cos 2θ)/2` (2,5) [ensina]
- B1-5.2 `K = (E/2)(1 − cos 2θ)` (1,75) [mecânica]
- B1-5.3 `U = (E/2)(1 + cos 2θ)` (1,0) [mecânica]
- B1-5.4 `2θ = 2ωt + 2φ:  FREQUÊNCIA 2ω` (0,25) [ensina]
- B1-5.5 `MÉDIA: K̄ = Ū = E/2` (−0,5) [ensina]

**B1-6 · números**
- B1-6.1 `E = ½ · 200 · (0,020)²` (2,5) [mecânica]
- B1-6.2 `E = 100 · 0,000400 = 0,040 J` (1,75) [mecânica]
- B1-6.3 `v_máx = √(2E/m) = √(0,080 / 0,50) = √0,16 = 0,40 m/s` (1,0) [mecânica]
- B1-6.4 `x = 1,0 cm:  U = ½ · 200 · (0,010)² = 0,010 J` (0,25) [mecânica]
- B1-6.5 `K = 0,040 − 0,010 = 0,030 J` (−0,5) [mecânica]
- B1-6.6 `v = √(2 · 0,030 / 0,50) = √0,12 ≈ 0,35 m/s` (−1,25) [mecânica]
- B1-6.7 `K = U  ⇒  x = A/√2 ≈ 1,41 cm` (−2,0) [ensina]

**B1-7 · por que "pequenas" oscilações**
- B1-7.1 `HOOKE: VÁLIDA PARA DEFORMAÇÃO PEQUENA` (2,5) [ensina]
- B1-7.2 `AMPLITUDE PEQUENA ⇒ U ≈ ½ k x² ⇒ MHS` (1,75) [ensina]

**B2-1 · o caso geral: amplitude a partir da largada**
- B2-1.1 `x(0) = x₀,  v(0) = v₀` (2,5) [ensina]
- B2-1.2 `½ k x₀² + ½ m v₀² = ½ k A²` (1,75) [ensina]
- B2-1.3 `A² = x₀² + (m/k) v₀²` (glyph map: divide por ½k) (1,0) [mecânica]
- B2-1.4 moldura: `A = √(x₀² + v₀²/ω²)` (0,25) [ensina]
- B2-1.5 `x₀ = 0,015 m,  v₀/ω = 0,40/20 = 0,020 m` (−0,5) [mecânica]
- B2-1.6 `A² = 0,000225 + 0,000400 = 0,000625` (−1,25) [mecânica]
- B2-1.7 `A = 0,025 m = 2,5 cm` (−2,0) [mecânica]
- B2-1.8 `x(t) = x₀ cos ωt + (v₀/ω) sen ωt` (−2,75) [ensina]

**B2-2 · a fase pelo quadrante (o que o ensino médio não mostra)**
- B2-2.1 `x₀ = A cos φ,  v₀ = −A ω sen φ` (2,5) [ensina]
- B2-2.2 `cos φ = x₀/A = 0,015/0,025 = 0,6` (1,75) [mecânica]
- B2-2.3 `sen φ = −v₀/(Aω) = −0,020/0,025 = −0,8` (1,0) [mecânica]
- B2-2.4 `cos φ > 0,  sen φ < 0  ⇒  4º QUADRANTE` (0,25) [ensina]
- B2-2.5 `φ ≈ −0,927 rad ≈ −53,1°` (−0,5) [mecânica]
- B2-2.6 `tan φ = −v₀/(ω x₀) = −4/3: SÓ A TANGENTE NÃO DECIDE` (−1,25) [ensina]
- B2-2.7 moldura: `x(t) = 0,025 cos(20 t − 0,927)` (−2,0) [ensina]

**B2-3 · o círculo de referência (paga o gancho)**
- B2-3.1 `Q: MCU DE RAIO A,  θ = ω t + φ` (2,5) [ensina]
- B2-3.2 `Q = (A cos θ, A sen θ)` (1,75) [ensina]
- B2-3.3 `SOMBRA: x = A cos(ω t + φ)` (1,0) [mecânica]
- B2-3.4 `|v_Q| = ω A, TANGENTE  ⇒  SOMBRA: −ω A sen(ω t + φ) = v` (0,25) [mecânica]
- B2-3.5 `|a_Q| = ω² A, PARA O CENTRO` (−0,5) [ensina]
- B2-3.6 `SOMBRA: −ω² A cos(ω t + φ) = −ω² x = a` (−1,25) [mecânica]
- B2-3.7 moldura: `MHS = SOMBRA DO MCU;  φ = ÂNGULO EM t = 0` (−2,0) [ensina]

**B2-5 · o plano de fase: o raio é a energia (o que o ensino médio não mostra)**
- B2-5.1 `x = A cos θ,   v/ω = −A sen θ` (2,5) [mecânica]
- B2-5.2 `x² + (v/ω)² = A² (cos² θ + sen² θ) = A²` (1,75) [mecânica]
- B2-5.3 `CÍRCULO DE RAIO A, SENTIDO HORÁRIO` (1,0) [ensina]
- B2-5.4 `E = ½ k x² + ½ m v² = ½ k [x² + (v/ω)²]` (0,25) [mecânica]
- B2-5.5 moldura: `E = ½ k (RAIO)²` (−0,5) [ensina]
- B2-5.6 `NO PLANO (x, v): ELIPSE DE SEMIEIXOS A E ωA` (−1,25) [ensina]

**B2-6 · diferença de fase entre dois osciladores**
- B2-6.1 `x₁ = A cos(ω t + φ₁),  x₂ = A cos(ω t + φ₂)` (2,5) [ensina]
- B2-6.2 `Δφ = φ₂ − φ₁ = CONSTANTE` (1,75) [ensina]
- B2-6.3 `Δφ = 0: EM FASE` (1,0) [ensina]
- B2-6.4 `Δφ = π/2: QUADRATURA (T/4)` (0,25) [ensina]
- B2-6.5 `Δφ = π: OPOSIÇÃO,  x₂ = −x₁` (−0,5) [ensina]

**B3-1 · superposição: soma de ponteiros**
- B3-1.1 `x₁'' = −ω² x₁,  x₂'' = −ω² x₂` (2,5) [ensina]
- B3-1.2 `(x₁ + x₂)'' = −ω² (x₁ + x₂)` (1,75) [mecânica]
- B3-1.3 `SOMA DE MHS = SOMA DE PONTEIROS` (1,0) [ensina]

**B3-2 · amplitude da soma: a lei dos cossenos (o que o ensino médio não mostra)**
- B3-2.1 `x₁ + x₂ = A₁ cos(ωt + φ₁) + A₂ cos(ωt + φ₂)` (2,5) [ensina]
- B3-2.2 `= (A₁ cos φ₁ + A₂ cos φ₂) cos ωt − (A₁ sen φ₁ + A₂ sen φ₂) sen ωt` (1,75) [mecânica]
- B3-2.3 `= X cos ωt − Y sen ωt  =  A cos φ cos ωt − A sen φ sen ωt` (1,0) [mecânica]
- B3-2.4 `A cos φ = X,  A sen φ = Y  ⇒  A² = X² + Y²,  tan φ = Y/X` (0,25) [mecânica]
- B3-2.5 `A² = A₁² + A₂² + 2A₁A₂(cos φ₁ cos φ₂ + sen φ₁ sen φ₂)` (−0,5) [mecânica]
- B3-2.6 moldura: `A² = A₁² + A₂² + 2 A₁ A₂ cos(φ₂ − φ₁)` (−1,25) [ensina]
- B3-2.7 `3 e 4 cm:  Δφ = 0 → 7;   Δφ = π/2 → 5;   Δφ = π → 1` (−2,0) [mecânica]

**B3-3 · frequências próximas: batimentos**
- B3-3.1 `x = A cos ω₁t + A cos ω₂t` (2,5) [ensina]
- B3-3.2 `cos α + cos β = 2 cos((α − β)/2) cos((α + β)/2)` (α, β em âmbar: são ângulos; evita colidir com a da aceleração e b do amortecimento) (1,75) [ensina]
- B3-3.3 `x = 2A cos(Δω t/2) · cos(ω̄ t),  ω̄ = (ω₁ + ω₂)/2` (1,0) [mecânica]
- B3-3.4 `f_bat = |f₁ − f₂|` (0,25) [ensina]
- B3-3.5 `439 Hz e 441 Hz:  ω̄ → 440 Hz,  f_bat = 2 Hz` (−0,5) [mecânica]

**B3-4 · direções perpendiculares: a elipse**
- B3-4.1 `x = A cos ωt,   y = B cos(ωt + δ)` (2,5) [ensina]
- B3-4.2 `y/B = cos ωt cos δ − sen ωt sen δ` (1,75) [mecânica]
- B3-4.3 `y/B − (x/A) cos δ = −sen ωt sen δ` (1,0) [mecânica]
- B3-4.4 `(y/B − (x/A) cos δ)² = (1 − x²/A²) sen² δ` (0,25) [mecânica]
- B3-4.5 moldura: `x²/A² + y²/B² − 2xy cos δ/(AB) = sen² δ` (−0,5) [ensina]
- B3-4.6 `δ = 0: RETA;  δ = π/2: ELIPSE NOS EIXOS;  δ = π: RETA` (−1,25) [ensina]

**B3-5 · o círculo é a soma de dois MHS**
- B3-5.1 `A = B,  δ = −π/2:  y = A sen ωt` (2,5) [mecânica]
- B3-5.2 moldura: `x² + y² = A²:  MCU = DOIS MHS EM QUADRATURA` (1,75) [ensina]

**B3-6 · Lissajous e o harmonógrafo (Three.js)**
- B3-6.1 `x = A cos(ω₁ t),   y = B cos(ω₂ t + δ)` (2,5) [ensina]
- B3-6.2 `ω₁/ω₂ RACIONAL ⇒ A FIGURA FECHA` (1,75) [ensina]
- B3-6.3 `TOQUES NAS BORDAS: ω₂/ω₁ = 2/1` (1,0) [ensina]

**S1 · síntese**
- S.1 `ENERGIA: E = ½ k A²,  CONSTANTE` (1,8)
- S.2 `FASE: ω t + φ = ÂNGULO DO PONTEIRO` (0,8)
- S.3 `MHS = SOMBRA DO MCU` (−0,2)
- S.4 `SUPERPOSIÇÃO = SOMA DE PONTEIROS` (−1,2)

## 6. QA (rode `qa74.py`, `qa_emendas74.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo | `background_image` = PNG da Física II; nenhum fundo violeta ou espacial; retícula em x = 960 ± 120n px (1080p) com erro ≤ 1 px nos stills; nada abaixo de y = −3,6 u; única grade extra é a do painel do B1-4 |
| 2 | Gatilhos | 116 gatilhos ↔ linhas/eventos na ordem; `gatilhos_v1.txt` com o tempo estimado (3 p/s) de cada um; intervalos coerentes com 5–40 palavras |
| 3 | Caneta | toda linha nasce glifo a glifo, da esquerda para a direita, no seu gatilho; `FLASH POR QUADRO` = 0 eventos; nada de `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt`, em especial: B1-1.1→1.5 (colchete e limites substituídos); B1-2.4 (mω² = k antes de virar ½kA²); B1-3.2→3.6; B1-6.1→6.7 (fórmula antes de cada número); B2-1.5→1.7 (o 0,020 antes dos quadrados, o 0,000625 antes da raiz); B2-2.2→2.5 (cos e sen separados, quadrante antes do ângulo); B2-3.3/3.4/3.6; B3-2.1→2.6 (cosseno da soma aberto, comparação termo a termo); B3-4.2→4.5 |
| 5 | Glyph maps | B1-2.5→2.6 (½kA² em evidência), B1-3.3→3.4 (v em evidência), B2-1.2→1.3 (divide por ½k), B3-4.2→4.3 (o termo passa para o outro lado) |
| 6 | Ponte | cartão R1 com selo GEO e cinco gatilhos; ✓ turquesa exatamente em B1-1.5, B1-2.7 e B2-3.7; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em B1-3, B1-5, B2-2, B2-5 e B3-2; nenhum livro na tela |
| 7 | MHS (`mhs_v1.txt`) | posição de cada bloco = A cos(ωt + φ) a cada quadro, erro ≤ 1 px; H1 e B2-3: sombra e bloco com o mesmo x a cada quadro; B2-6: x₂ adiantado de T/4 exatos |
| 8 | Sincronia (`sincronia_v1.txt`) | bloco × barra (B1-2); bloco × segmento do gráfico de energia (B1-4); cursor × K, U (B1-5); Q × sombra × bloco (B2-3); ponto do plano de fase × bloco (B2-5); fasores × curvas (B2-6, B3-1, B3-3) |
| 9 | Sentidos | Q anti-horário (B2-3); ponto (x, v/ω) horário (B2-5); δ = π/2 horário (B3-4); δ = −π/2 anti-horário (B3-5) |
| 10 | Grade (`grade_v1.txt`) | origem dos eixos num cruzamento; 1 quadradinho = T/4 nos gráficos de tempo; energia × x com 1 u = 1 cm em x; plano de fase com o círculo redondo (≤ 1 px); K = U em T/8 + n·T/4 |
| 11 | Cores | K sempre ciano, U sempre magenta, E branco; componentes em laranja-claro #F2A65E e laranja-escuro #B8692E, resultante #D2823A mais grossa; φ, θ, Δφ, δ, α, β âmbar; k azul-gelo nunca no azul de F |
| 12 | Tamanhos (`tamanhos_v1.txt`) | altura do MathTex da coluna igual em todo o vídeo (± 2 %, salvo as sublinhas do §5, registradas); nenhuma linha além de x = 7,6 u; sobreposição seta × rótulo ≥ 12 px |
| 13 | Alvos | 25 comparações still × alvo; desvio de posição ≤ 0,1 u (12 px) nos elementos principais; diferenças de fonte e traço não contam; 14 e 23 comparados pela composição |
| 14 | Three.js (`threejs_alinhamento_v1.txt`) | hélice: câmera para na vista lateral no quadro da transição, rastro × cosseno do Manim ≤ 2 px; harmonógrafo: quadro final de cima, figura × 2D ≤ 2 px; rótulos do Manim presos pelo `timeline.json` ≤ 2 px; nenhum pêndulo, L, g ou fórmula; custo por quadro anotado |
| 15 | Emendas | entre lotes ≤ 1 px (`emendas_deslocamento_v1.txt`); ordem montada PH, PA, PB1, PB2, PB3, PS; duração total no `montagem_v1.txt` |
| 16 | P0 | aplicado agora → diff só nas linhas autorizadas (§3) + medição da retícula; já aplicado → "P0 já aplicado pelo yt_0073" |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada":
- arquivos alterados (unidade + P0, se houve);
- verificações e renders, com o resultado de cada portão do §6;
- caminho do preview, da prancha de alvos e dos relatórios;
- tempo de render por lote;
- **Three.js:** as duas cenas, resolução, custo por quadro, alinhamento medido (px) e o que faltou (no lugar do "Teste do arsenal");
- limitações reais e o que ficou pendente.

Inclua a saída do `git status --short` do início e do fim.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Fundo violeta, `papel(ax)` do Cálculo como fundo, retícula própria por cima da do fundo (fora o painel do B1-4), fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`; Three.js fora do B2-4 e do B3-6.
- Efeitos não escritos: brilho, bloom, pulso, partícula, sombra, reflexo, câmera passeando no Manim.
- Pêndulo de qualquer tipo (nem no harmonógrafo, nem no S2): é do vídeo seguinte.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela (é **sen**); letras soltas da proposta trocadas por outras (α, β no batimento são âmbar e não podem virar a, b).
- Livro citado na tela; "no vídeo anterior" na tela.
- Alterar outros vídeos (inclusive o yt_0073), `template/`, ou docs fora do §3.

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado (com as duas cenas Three.js no lugar);
- os 16 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 25 comparações com os alvos estiverem na prancha;
- o P0 estiver resolvido (aplicado com diff, ou registrado como já aplicado).

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
