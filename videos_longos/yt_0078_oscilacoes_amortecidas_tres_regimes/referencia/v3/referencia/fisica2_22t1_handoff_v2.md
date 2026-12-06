# HANDOFF v2 · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes · PREVIEW v2

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22t1_handoff_v2_completo.zip`.
> **Fase aberta: preview silencioso v2, 960×540 / 15 fps.** É uma rodada de **correção** sobre o preview v1 que já existe na unidade. Não faça voz, SRT, 1080p, master, entrega, commit, branch nem push. A única exceção são os stills nativos 1920×1080, que servem só para o QA (§7).
> **A narração v1.1 não muda.** Continuam os mesmos 100 gatilhos. As contas que faltavam entram como **sublinhas no mesmo gatilho** da linha-mãe.
> **O que motivou a v2:** a avaliação `fisica2_22t1_avaliacao_preview_v1.md`, que vai no zip. Leia essa avaliação inteira antes de começar. Este handoff diz **como** corrigir e **como provar** que corrigiu.
> **Fonte de posição:** `quadros_alvo_v2/` (24 jpg + `00_folha_contato_v2.jpg` + `qa22t1.py`/`base22.py`). Os `quadros_alvo_v1_1` ficam **revogados**.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Trabalhe em `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/`, onde está o preview v1 (`cena.py`, `k78.py`, `threejs/`, `renders/v1/`).
   - **Não apague** `renders/v1/`.
   - A v2 sai em `renders/v2/`.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `referencia/` só:
   - `fisica2_22t1_handoff_v2.md`;
   - `fisica2_22t1_avaliacao_preview_v1.md`;
   - a pasta `quadros_alvo_v2/`.
4. Kit, fundo, caneta, coluna, cartão e camada Three.js ortográfica: **os mesmos da v1**. Só mude o que este handoff manda.

### 0.1 Fontes de verdade e precedência

| Assunto | Fonte |
|---|---|
| Matemática | proposta v1.1 §2 (`verificacao/saida.txt`, 50/50) |
| Fala, ordem e momento | proposta v1.1 §5 = `fisica2_22t1_narracao_v1_1.md` (não muda) |
| Aparência e posição | **`quadros_alvo_v2/qa22t1.py`** (vale sobre a proposta e sobre a v1) |
| O que está errado na v1 | `fisica2_22t1_avaliacao_preview_v1.md` (A1–A12, B1–B7, C1–C14, D, E) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

- Os aparatos nos alvos (bancadas, carro, motor) são 2D chapado só como referência de posição e escala. No vídeo eles são a camada Three.js ortográfica do kit.
- A espiral nos alvos 19–21 é ortográfica exata (19 e 20) e um esboço ortográfico do funil (21).
- Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare só a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só a unidade yt_0078. Nada global.
2. **Ordem dos lotes:**
   1. `P3D`: espiral ortográfica, com os três líquidos (§3).
   2. `PB1`, `PB2`, `PB3`, `PB4`, `PB5`.
   3. `PH`, `PA`, `PS`.
   4. Montagem e QA.

   Lote sem mudança visual não é re-renderizado. Pela lista abaixo, porém, todos mudam.

   Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de brilho, pulso, partícula, sombra, reflexo, respingo, câmera passeando ou fundo animado. A v2 pede **mais movimento**, mas só o movimento que vem **da física ou de um gatilho** (§2). Palco "vivo" sem causa não conta.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos ao lado do alvo v2 do mesmo instante, em resolução cheia.
5. **Retícula manda** (§1). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p, com estas exceções:
   - eixos e unidades: 14–16 px;
   - mini-cartão: 14 px.

   Linha longa quebra em sublinha com o mesmo gatilho. Não encolha por escala.

## 1. Grade: todas as origens em cruzamento inteiro

1 u = 120 px. As linhas da retícula ficam em x = 960 ± 120n px e y = 540 ± 120n px. Os valores abaixo **substituem** os da proposta (o erro na proposta era meu).

| Âncora | Origem / centro | Escala |
|---|---|---|
| H1 | pisos y = **2 / 0 / −2**; equilíbrio x = **−2**; cilindros de x = −0,6 a 2,6; paredes iguais | 10 cm = 1,2 u |
| B1-1 a B1-3 e B3-1 (bancada única da **água**) | piso y = **−3**; equilíbrio x = **−5**; bloco 0,8 u; cilindro de x = −3,6 a −1,6; parede em x = −7,4 | 10 cm = 1,2 u |
| B1-3 E(t) | **(−7, 0)** | 1 s = 2 u; 0,10 J = 2 u; barra K/U em x de −0,9 a −0,5, base y = −3 |
| B3-1 | **(−7, 1)** | 1 s = 1 u; 10 cm = 1,6 u |
| B3-2 | centro **(−6, −2)**, **R = 3** | |
| B3-3 | **(−7, 1)** | 1 s = 2 u; 10 cm = 1,6 u |
| B3-4 | **(−7, 1)** e **(−7, −3)** | 1 s = 1 u; A₀ = E₀ = 1,6 u |
| B3-5 | **(−7, 0)** | 1 s = 1 u; 10 cm = 2,2 u |
| B4-1, B4-2 | **(−7, −3)**; bancada pequena com piso y = **1**, equilíbrio x = **−5** | 10 cm = 3 u; B4-1: 1 s = 1 u; B4-2: 1 s = 2 u |
| B4-3 | **(−7, −1)** | 1 s = 0,55 u (0 a 12 s); 10 cm = 2 u |
| B4-4 | estrada y = **−2** | |
| B5-1, de lado | **(−5, 0)** | 1 s = 1,5 u; 10 cm = 2 u |
| B5-1, de frente | **(0, 0)** | 10 cm = 2 u nos dois eixos |
| B5-2 | **(−3, 0)**, **R = 2** | colisão das raízes em **(−5, 0)** |
| R1 | cartão de x −4 a 4, y −1,5 a 2,5 | |
| Mini-cartão | slot x 4,2 a 7,6, y 2,0 a 3,2 | texto 14 px |
| Mini-gráficos (B2-2, B4-4, S1) | largura 1,75 u, **folga ≥ 0,5 u** entre a seta de um e o eixo do vizinho | |

- **Marcas do eixo t** ficam no eixo, com o número logo abaixo dele, nunca presas à borda do painel. Os picos da água caem em t inteiro (T_d ≈ 1 s).
- A **retícula continua ligada no B5-1**: com câmera ortográfica, as vistas de lado e de frente caem nela.
- Relatório `grade_v2.txt`: para cada linha da tabela, a coordenada medida no still em px e o desvio até o cruzamento (≤ 1 px).

## 2. Movimento e emendas (a queixa principal)

**Meta medida:** a tela parada cai de 68 % para **≤ 25 %** do vídeo. Nenhum trecho passa de **6 s** sem pixel mudando, exceto o congelamento do H1 (que é a pergunta). Mede com o mesmo método do `qa/` da v1: diferença entre quadros a 240×135 em cinza, limiar 2/255. O resultado vai em `movimento_v2.txt`, com a lista dos trechos > 6 s.

1. **Emenda sem sobreposição** (portão novo `SOBREPOSIÇÃO NA EMENDA`).
   - Entre âncoras, o que sai sai inteiro em FadeOut de 0,4 s, e só depois o novo entra.
   - O que continua igual (bancada da água no B1, eixos) fica parado no mesmo pixel e não pisca.
   - QA: em cada emenda, nenhum quadro tem elementos das duas âncoras ao mesmo tempo, exceto os que persistem. Prancha `emendas_v2.jpg` com 3 quadros por emenda (antes, meio, depois).
2. **Gráfico nasce junto com o tempo.** Todo x(t) ou E(t) que vem de uma bancada é traçado por um cursor t, sincronizado com o bloco:
   - B1-3: E(t), barra K/U e bloco juntos, em 1×.
   - B3-1: água, em 1×.
   - B3-3: a partida `v₀ = 0`, depois a partida `v₀ = 40 cm/s`.
   - B4-1: mel, em 1×.
   - B4-2: óleo, em 0,5×.

   A curva **nunca** está pronta no primeiro quadro da âncora. Quando a fala volta ao mesmo gráfico num gatilho, o cursor pode repassar.
3. **B4-3 corre de verdade.**
   - As três bancadas pequenas no topo esquerdo (alvo 17) soltam juntas no B4-3.1.
   - Um cursor t vai de 0 a 12 s em tempo real e traça as três curvas nas cores dos líquidos.
   - Cada tempo do placar se escreve no instante em que a curva entra de vez na faixa: óleo 1,05 s, mel 5,7 s, água 11,5 s. Junto, aparece um triângulo no eixo t, na cor do líquido.
   - A turquesa (83 %) entra sozinha depois, no B4-3.5, junto com a lupa.
4. **H1 em câmera lenta.** A física roda a **0,25×** do gatilho "Agora solta" até o gatilho "Então, qual deles para primeiro?": 2,1 s de física viram ≈ 8,4 s de tela. O cronômetro mostra o tempo físico e congela no gatilho da pergunta.
5. **B5-1:** o tubo se desenha em ≈ 6 s, junto com "olhando de lado…". O giro de 90° leva 4 s e para seco.
6. **B1-1:** as setas v e F_b ficam ligadas o tempo todo enquanto o bloco se mexe.
   - v fica presa no centro do bloco; F_b fica presa na haste, perto do pistão.
   - O comprimento é proporcional a |v|, e as duas zeram nos extremos.
7. **B3-2:** o ponto desliza uma vez no B3-2.2 (Pitágoras) e outra no B3-2.5 (γ → ω₀).
8. **B5-2:** as raízes andam com o cursor γ na barra, que varre 0 → 4 ω₀. Ver o mapa no §4.

## 3. Lote P3D: espiral de fase ortográfica com os três líquidos

Substitui o §3 do handoff v1.

- **Câmera ortográfica do começo ao fim**, inclusive no giro e no recuo. Nada de perspectiva.
- **Curvas:** as três bancadas do vídeo, t de 0 a **6 s**, x₀ = 10 cm, v₀ = 0, integradas pela EDO.

  | Líquido | Cor | Espessura | γ |
  |---|---|---|---|
  | água | `#6EC6FF` | principal, a mais grossa | 0,40 s⁻¹ = 0,063 ω₀ (6 voltas visíveis) |
  | óleo | `#F2D16B` | | crítico |
  | mel | `#C97A2B` | | 25 s⁻¹ = 3,95 ω₀ |

  O eixo do meio é **v/ω₀**, para a espiral da água ficar redonda.
- **Vista de lado (alvo 19):**
  - origem (−5, 0), 1 s = 1,5 u, 10 cm = 2 u;
  - a curva da água coincide com um painel Manim nessas escalas, com desvio ≤ 2 px (`alinhamento3d_v2.txt`);
  - no B5-1.1 só a água se desenha, em ≈ 6 s;
  - rodapé `DE LADO: x(t)`, com x(t) em MathTex.
- **Giro de 90° (B5-1.2):** em torno do eixo x, **sem roll**, em 4 s, parando seco na vista de frente.
- **Vista de frente (alvo 20):**
  - origem (0, 0); x na vertical e v/ω₀ na horizontal, 10 cm = 2 u nos dois;
  - no B5-1.4 entram o óleo e o mel, que vão direto para o centro;
  - rótulos `ÁGUA`, `ÓLEO`, `MEL` junto das curvas, na cor de cada uma.
- **Recuo para três-quartos (B5-1.5, alvo 21):** ortográfico. Entra a hélice fantasma do MHS sem freio, GEO a 25 %, só de 0 a 6 s e só nesse passo. A câmera para no fim.
- **Legenda** no canto superior direito, uma linha por líquido, em Manim (ver alvo):
  - `ÁGUA: γ = 0,063 ω₀`
  - `ÓLEO: γ = ω₀`
  - `MEL: γ = 3,95 ω₀`
- **Título:** `A ESPIRAL DE FASE`. O nome da ferramenta **nunca** vai para a tela.
- **Material:** sem luz ou com luz plana. Sem sombra, brilho, reflexo ou partícula.
- **Render:** PNG por quadro com alfa. Grave o custo por quadro. O `timeline.json` traz, por quadro, a origem, as pontas dos eixos e o ponto atual de cada curva.

## 4. Correções por âncora (aplicar tudo; detalhe na avaliação)

**H1 (alvos 01–02)**
- Pisos 2 / 0 / −2, paredes iguais, líquido na cor de cada um (35 %). Rótulos `ÁGUA` / `ÓLEO` / `MEL` em x = 3,6, na cor do líquido.
- Tirar os riscos ciano e o rastro laranja.
- Antes de soltar: uma **cota `10 cm`** com seta dupla do equilíbrio até o centro do bloco, em cada bancada, no gatilho "os mesmos dez centímetros". A legenda de baixo é `SÓ MUDA O LÍQUIDO`.
- Física em 0,25× (§2.4). Congela aos 2,1 s.
- Só uma pergunta, embaixo, no gatilho dela: `QUAL DELES PARA PRIMEIRO?`. Nada no topo.

**A1 (03)**
- O título fica acima (y ≥ 0,2). A bancada sem amortecedor fica embaixo, com piso −3.
- Nada fantasma atrás do título.

**R1 (04)**
- Cartão de x −4 a 4. Tirar a linha `COMO VOCÊ VIU NO ENSINO MÉDIO` de dentro do cartão (o título da cena já diz isso).
- Ícones claros:
  - curva amortecida;
  - **barrinha K+U que encolhe** (três barras);
  - **carro pequeno**.
- O cartão sai em FadeOut no fim do R1 e só volta como mini-cartão no B1-3.5.

**B1-1 (05)**
- Bancada única da água (§1). O bloco é opaco e cobre a tracejada do equilíbrio.
- `b` fica à direita do cilindro.
- A moldura do zoom fica **acima do cilindro** (x −4 a 0, y −1,2 a 1,8), ligada ao pistão por duas linhas finas.
- Setas sempre ligadas (§2.6).

**B1-2 (06)**
- Tirar `ω₀` e `γ` que flutuavam sobre a bancada. A balancinha γ × ω₀ fica acima, em (−4, 0 a 1).
- Setas `−kx` e `−bẋ` acima da bancada.

**B1-3 (07)**
- E(t) com origem (−7, 0), traçado por cursor junto com o bloco e a barra K/U (§2.2). Pontinhos laranja nos instantes de v = 0.
- A tracejada do equilíbrio fica só junto do bloco.
- Coluna começando em y = 1,5. Mini-cartão no slot, com ✓ na linha 2.

**B2-1 (08)**
- O `r` de `r REAL, NEGATIVO` e de `r COM PARTE IMAGINÁRIA` vai em MathTex.

**B2-2 (09)**
- Degraus do §5. A árvore e os mini-gráficos ficam abaixo à esquerda, com folga de 0,5 u entre eles.

**B3-1 (10)**
- Origem (−7, 1). Curva traçada por cursor, junto com a bancada da água (piso −3).
- Rótulos `+Ae^{−γt}` e `−Ae^{−γt}` junto da envoltória.

**B3-2 (11)**
- Centro (−6, −2), R = 3.
- Catetos rotulados no próprio triângulo: `γ` HEAT embaixo, `ω_d` violeta ao lado, `ω₀` na hipotenusa.
- Marcas `ÁGUA` (0,063) e `0,2 ω₀`.

**B3-3 (12)**
- Origem (−7, 1). A segunda curva é **tracejada e mais clara** (X1).
- Rótulos `v₀ = 0` e `v₀ = 40 cm/s` **na ponta de cada curva**, na cor dela.
- Tangentes iniciais curtas.
- O `x` do eixo não encosta em nada.

**B3-4 (13)**
- Origens (−7, 1) e (−7, −3).
- Rótulos `A₀/e` e `E₀/e` em MathTex. `τ = 2,5 s` e `τ_E = 1,25 s` em MathTex violeta.
- A energia instantânea fica a 45 %, visível por baixo da média.

**B3-5 (14)**
- Origem (−7, 0). Em vez dos retângulos, um **segmento vertical fino com seta dupla** ao lado de cada pico, rotulado `x_n` e `x_{n+1}`.
- `T_d` como régua entre os dois picos.
- Contador `1 · 0,67 · 0,45 · 0,30 …`.

**B4-1 (15)**
- Origem (−7, −3) e bancada do mel com piso 1. Curva traçada por cursor.
- O modo lento tracejado HEAT fica por baixo, com o rótulo `LENTA: C₁e^{−0,81t}` acima da curva.
- **Janela `PRIMEIROS 0,1 s`** em x −4 a −1, y −1,2 a 0,2:
  - t de 0 a 0,1 s e x de 9,0 a 10,2 cm;
  - a soma cheia e o termo lento tracejado, recortados na janela;
  - legenda abaixo: `RÁPIDA: C₂e^{−49t} SÓ ARREDONDA A LARGADA`.

**B4-2 (16)**
- Origem (−7, −3) e bancada do óleo com piso 1. Fatores tracejados: a reta `0,10(1 + 6,32t)` branca e `e^{−6,32t}` HEAT.
- `β → 0:` na linha do limite. `(DUPLA)` na fonte da coluna.

**B4-3 (17)**
- Origem (−7, −1). Mini-bancadas no topo à esquerda (x −7,2 a −3,2, y 1,45 a 2,7), com o nome do líquido à direita de cada uma.
- **Lupa** com centro (−2, 0,55), R ≈ 0,95:
  - ×10 em x: 1 mm = 0,2 u;
  - faixa ±1 mm sombreada;
  - **retângulo de origem** no trecho t de 0,4 a 1,4 s do eixo;
  - duas linhas finas que **não** cruzam a legenda `LUPA ×10 · FAIXA ±1 mm`.
- Placar à direita em x = 0,6, nas cores dos líquidos, na ordem de chegada. A coluna fica logo abaixo, de y −0,4 a −2,45.
- Aspa certa: `“PAROU”`.

**B4-4 (18)**
- Carro com as **rodas dentro dos para-lamas**: a carroceria fica na altura do cubo da roda, e mola e amortecedor ficam dentro do arco.
- O carro **anda** da esquerda para a direita, e cada roda sobe ao passar na lombada. A carroceria segue a EDO com excitação de base, nos parâmetros do Sears 13.6.
- Três passes, um por regime. No 3º (duro demais) há **duas lombadas** seguidas.
- Mini-gráficos `GASTO` / `NO PONTO` / `DURO DEMAIS` com folga de 0,5 u entre eles.

**B5-1 (19–21):** ver §3.

**B5-2 (22)**
- Origem (−3, 0), R = 2.
- Rótulos dos eixos:
  - `PARTE REAL = −γ: APAGA` (HEAT) **abaixo** do eixo real, à esquerda;
  - `PARTE IMAGINÁRIA = ±ω_d: OSCILA` (violeta) no alto.
- Triângulo tracejado do ponto até os eixos, rotulado `γ` e `ω_d`: é o mesmo do B3-2.
- Marcas `ÁGUA` (no alto do círculo), `ÓLEO` (na colisão em (−5, 0)) e `MEL` (raiz lenta perto da origem), rótulos acima dos pontos e sem encostar em nada.
- Barra γ de 0 a 4 ω₀ em y = −3, de x −7 a −1, com marcas `ÁGUA 0,06`, `ÓLEO 1` e `MEL 3,95` nas cores dos líquidos. O cursor anda nela.

**S1 (23)**
- Os três mini-gráficos nas cores dos líquidos, com o nome do regime e do líquido embaixo.

**S2 (24)**
- O motor fica **à esquerda** e puxa o **suporte móvel da mola**, como no 2.2-T2:
  - disco violeta com pino branco;
  - biela de aço até o suporte sobre roletes;
  - amortecedor de óleo preso ao chão, à direita.
- O motor **nunca** empurra a parede do amortecedor.
- `E SE ALGUÉM EMPURRAR?` e o selo `PRÓXIMO VÍDEO: OSCILADOR FORÇADO`.

**Em todas as âncoras**
- **Kerning do I em Space Grotesk.** Hoje sai "ENSI NO", "LÍQUI DO", "AAMPLITUDE".
  - Teste: `Text(..., font_size=48)` escalado depois, e `disable_ligatures=True`.
  - Recorte 1:1 de "ENSINO MÉDIO", "LÍQUIDO" e "PRIMEIRO" em `kerning_v2.jpg`.
- **Cores por líquido** (ÁGUA `#6EC6FF`, ÓLEO `#F2D16B`, MEL `#C97A2B`, 83 % turquesa) em H1, B4-3, B5-1, B5-2 e S1. Nas cenas de um líquido só, x continua laranja e o líquido do cilindro usa a cor dele.
- **Mini-cartão `ENSINO MÉDIO`:** slot x 4,2 a 7,6, y 2,0 a 3,2, texto 14 px, ✓ turquesa. Nunca passa de x = 7,6.

## 5. Contas: degraus que entram na v2 (sublinhas do mesmo gatilho)

As linhas completas estão em `quadros_alvo_v2/qa22t1.py`. A ordem é a de cima para baixo.

- **B2-2.2:**
  - `r = (−2γ ± √(4γ² − 4ω₀²))/2`
  - `√(4γ² − 4ω₀²) = 2√(γ² − ω₀²)`
  - `r = (−2γ ± 2√(γ² − ω₀²))/2`
  - `r = −γ ± √(γ² − ω₀²)` (o 2 cancela por glyph map)
- **B2-2.5:**
  - `γ = ω₀ ⇒ b/2m = √(k/m)`
  - `b_c = 2m√(k/m) = 2√(km)`
- **B3-1.2:**
  - `γ < ω₀ ⇒ γ² − ω₀² < 0`
  - `√(γ² − ω₀²) = √(−(ω₀² − γ²)) = i√(ω₀² − γ²)`
  - `r = −γ ± iω_d`
- **B3-1.5:**
  - `e^{iθ} = cos θ + i sen θ`
  - `e^{rt} = e^{−γt} e^{±iω_d t}`
  - depois `x(t)`
- **B3-2.3:**
  - `ω₀² = k/m = 20/0,50 = 40`
  - `γ = b/2m = 0,40/1,0 = 0,40 ⇒ γ² = 0,16`
  - `ÁGUA: ω_d = √(40 − 0,16) = 6,312 rad/s`
  - `ω₀ = 6,325 rad/s: 0,2 % MAIS LENTO`
- **B3-4.5:** `ENERGIA: τ_E = 1/(2γ) = 1/0,80 = 1,25 s`
- **B3-5.3:**
  - `T_d = 2π/ω_d = 2π/6,312 = 0,996 s`
  - depois `ÁGUA: δ = 0,40 · 0,996 = 0,398`
  - depois `e^{−0,398} = 0,67`
- **B3-5.5:**
  - `ln 2/δ = 0,693/0,398 = 1,7`
  - `METADE EM 1,7 OSCILAÇÕES` (plural)
- **B4-1.4:** `MEL: γ = b/2m = 25/1,0 = 25 s⁻¹` → `β = √(625 − 40) = 24,19 s⁻¹`
- **B4-1.5:**
  - `r₁ = −(25 − 24,19) = −0,81 s⁻¹`
  - `r₂ = −(25 + 24,19) = −49,2 s⁻¹`
- **B4-1.6:**
  - `γ ≫ ω₀: γ − β ≈ ω₀²/2γ`
  - `40/50 = 0,80 s⁻¹ ≈ 0,81`
- **B4-2.2:**
  - `β → 0: (e^{βt} − e^{−βt})/2β → t`
  - sublinha `EQUAÇÃO LINEAR: COMBINAÇÃO DE SOLUÇÕES É SOLUÇÃO`
- **B4-2.5:**
  - `ÓLEO: x₀ = 0,10 m, v₀ = 0, γ = 6,32 s⁻¹`
  - `x = (0,10 + 0,632t)e^{−6,32t}`
  - `x = 0,10(1 + 6,32t)e^{−6,32t}`

Conferência dos números: 0,40 · 0,996 = 0,398; e^{−0,398} = 0,672; 0,693/0,398 = 1,74; √585 = 24,19; 40/50 = 0,80; 0,10 · 6,32 = 0,632; 2π/6,312 = 0,9955.

Regras de escrita (sem mudança):
- **Caneta:** glifo a glifo, traço finíssimo.
- **Glyph map** onde a avaliação marca.
- **Voo** (`TransformFromCopy`) para termos que vêm do desenho.
- Coluna em x = 0,6. **Altura do MathTex igual** em todas as âncoras (± 2 %). Quando uma âncora ganha linhas, o passo vertical diminui (≥ 0,62 u); a fonte não encolhe.

## 6. Instantes dos alvos (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | antes de soltar, com as três cotas `10 cm` e `SÓ MUDA O LÍQUIDO` |
| 02 | H1 | congelado aos 2,1 s, com `QUAL DELES PARA PRIMEIRO?` |
| 03 | A1 | título completo |
| 04 | R1 | cartão + selo `ENSINO SUPERIOR` |
| 05–18 | B1-1 a B4-4 | última linha de cada âncora (07, 10 e 18 com o mini-cartão ✓; 18 com o carro saindo da lombada) |
| 19 | B5-1 | de lado, água inteira |
| 20 | B5-1 | de frente, três curvas |
| 21 | B5-1 | funil, câmera recuada |
| 22 | B5-2 | raízes a γ = 0,75 ω₀, última linha |
| 23 | S1 | as duas fórmulas e a regra dos sinais |
| 24 | S2 | pergunta + motor + cartão `PRÓXIMO VÍDEO` |

## 7. QA (portões da v1 + 4 novos) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | igual à v1; **todas as origens da tabela do §1 em cruzamento inteiro** (`grade_v2.txt`, ≤ 1 px); retícula ligada também no B5-1 |
| 2 | Gatilhos | 100 gatilhos na ordem; sublinhas novas listadas junto da linha-mãe (`gatilhos_v2.txt`) |
| 3 | Caneta | `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 com o tempo em `pena_ordem_v2.txt` |
| 5 | Dinâmica | igual à v1 (1,05 / 5,7 / 11,5 / 0,66 s ± 1 %; zero da água em 0,26 s; razão 0,67). **Mais:** H1 a 0,25× (2,1 s físicos em 8,4 ± 0,3 s de tela); carro passando a lombada com a roda subindo |
| 6 | Gráficos | nenhuma curva nasce pronta (prancha `nascimento_v2.jpg`: primeiro quadro de cada âncora com gráfico); B4-3 correndo em tempo real, com placar no instante da chegada; marcas do eixo t no eixo |
| 7 | Three.js | **ortográfica**; três líquidos; giro sem roll; vista de lado ≤ 2 px do painel Manim; sem `(THREE.JS)` na tela; custo por quadro |
| 8 | Ponte | mini-cartão no slot novo, texto 14 px, sem passar de x = 7,6; selo em B2-2, B3-2, B4-3, B5-2 |
| 9 | Cores | grandezas iguais à v1; **líquidos com as cores do §4** onde há mais de um |
| 10 | Tamanhos | igual à v1; texto ≥ 18 px, exceto eixos (14–16 px) e mini-cartão (14 px) |
| 11 | Alvos v2 | 24 comparações still × alvo v2; desvio ≤ 0,1 u nos elementos principais |
| 12 | Emendas | ≤ 1 px entre lotes; ordem PH, PA, PB1–PB5, PS |
| **13** | **Tela parada** | `movimento_v2.txt`: fração parada ≤ 25 %; trechos > 6 s listados, e só o congelamento do H1 pode passar disso |
| **14** | **Sobreposição na emenda** | `emendas_v2.jpg`: nenhum quadro misturando duas âncoras, exceto o que persiste |
| **15** | **Kerning** | `kerning_v2.jpg` sem buraco depois do I |
| **16** | **Sobreposição de rótulos** | varredura das 24 comparações: nenhum texto cortado por curva, seta ou outro texto (lista em `sobreposicao_v2.txt`) |

## 8. O que entregar

| Saída | Caminho |
|---|---|
| Preview v2 inteiro, silencioso (960×540, 15 fps) | `renders/v2/yt_0078_preview_v2_540p15.mp4` |
| QA e relatórios | `renders/v2/qa/` (os da v1 com sufixo `_v2` + `movimento_v2.txt`, `emendas_v2.jpg`, `kerning_v2.jpg`, `nascimento_v2.jpg`, `sobreposicao_v2.txt`) |
| Comparações | `renders/v2/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos_v2.jpg` |
| Zip para o Kaio avaliar | `renders/v2/yt_0078_v2_revisao.zip`, com: preview, `ancoras.json`, `qa/`, stills 1080p dos 24 alvos, a prancha e este relatório. **Fora** de `entregas/` |

## 9. Relatório obrigatório (no fim, uma vez)

Siga o `AGENTS.md`, "Escopo e parada":
- arquivos alterados;
- resultado de cada um dos 16 portões;
- caminhos do preview, da prancha e do zip;
- tempo de render por lote;
- limitações reais.

No lugar do "Teste do arsenal": a cena Three.js (espiral ortográfica, três líquidos, geometria nova), as camadas ortográficas, a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou. Inclua o `git status --short` do início e do fim.

## 10. O que não fazer

- Voz, SRT, 1080p, master, entrega, commit, branch ou push.
- Edição global; mexer em outras unidades; apagar `renders/v1/`.
- Reescrever a fala ou mudar o número de gatilhos.
- Câmera em perspectiva; `ThreeDScene`; Blender.
- Movimento sem causa física ou de gatilho; efeitos não escritos.
- Força externa, ressonância ou Q na tela.
- Nome de ferramenta na tela; "sin" na tela; livro citado na tela.

## 11. Condição de parada

Pare quando o preview v2 inteiro estiver montado, os 16 portões tiverem resultado (passou, ou falhou com o motivo) e o zip de revisão estiver pronto. Entregue o relatório do §9. A voz só entra no HANDOFF FINAL, depois que o Kaio aprovar a v2.
