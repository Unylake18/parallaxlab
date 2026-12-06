# HANDOFF PREVIEW v2 · yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md`, na unidade `videos_longos/yt_0086_pulsos_ondas_progressivas/` (já existe, com o preview v1) e no zip `fisica2_24t1_handoff_preview_v2.zip`.
>
> **Fase aberta:** **preview v2 silencioso, 960×540 a 15 fps**, mais stills nativos 1920×1080 só para o QA.
>
> **Fora desta fase:** voz, SRT, 1080p final, master, entrega, commit, branch e push.
>
> **Narração:** continua a **v2** (`referencia/fisica2_24t1_narracao_v2.md`, 99 gatilhos, ≈ 18:48). **Nenhuma palavra muda.**
>
> **O que esta rodada faz:** corrige o preview v1 conforme a avaliação do Kaio, focada em cinco frentes:
> - o **3D do slinky**, que é o item principal;
> - o **movimento** (tela parada ≥ 6 s);
> - os **degraus de conta** que faltaram;
> - a **grade**;
> - as **sobreposições**.
>
> **Gabarito novo:** `referencia/quadros_alvo_v3/` (22 jpg + `qa24t1_v3.py` + `base24.py`). Ele substitui os alvos v2 em tudo o que mudou. A avaliação completa, com os quadros do v1, está em `referencia/avaliacao_preview_v1/` e `fisica2_24t1_avaliacao_preview_v1.md`.

---

## 0. Como trabalhar

1. **Estado inicial:**
   - rode `git status --short` e guarde a saída para o relatório;
   - preserve tudo;
   - trabalhe **só** dentro de `videos_longos/yt_0086_pulsos_ondas_progressivas/`;
   - descompacte o zip **fora** do repositório e copie para `referencia/` só as pastas novas (`quadros_alvo_v3/`, `avaliacao_preview_v1/`) e os dois `.md`;
   - não execute nada do pacote. A exceção é o `qa24t1_v3.py`, se você quiser regerar os alvos para conferência; ele só escreve numa pasta de saída que você escolhe.
2. **Precedência:**
   1. `AGENTS.md`;
   2. proposta v2 §(c), para a matemática (sympy 55/55);
   3. narração v2, para fala, ordem e gatilhos;
   4. **este handoff mais os alvos v3**, para aparência e posição;
   5. o handoff v2 anterior, em tudo o que este não muda (kit, lotes, montagem e portões).
3. **O que manter do v1:** fundo, cabeçalho, caneta, coluna em x = 0,6 u, corda de contas, montagem, gatilhos (99/99, atraso ≤ 0,5 s) e emendas entre lotes (estão limpas). Corrija por cima do código do v1; não recomece do zero.
4. **Ordem dos lotes nesta rodada:**
   1. **PB2** (B2-1 slinky e B2-2);
   2. **PB3**;
   3. **PB4**;
   4. **PB1**;
   5. **PH**, **PA** e **PS**;
   6. por último, a montagem, `qa_emendas86.py` e `qa_montagem.py`.

   Todos os lotes mudam. Se um `fim_*()` mudar, re-renderize o lote seguinte.
5. **Unidades:** 1 u = 120 px a 1080p, com a origem no centro (x_px = 960 + 120·x; y_px = 540 − 120·y). As linhas da grade do fundo estão nos **inteiros**. "Na grade" quer dizer bordas, origens e eixos em inteiros, e passo de painel de 0,5 u a partir de uma origem inteira.

---

## 1. B2-1 · slinky em Three.js (prioridade 1)

### 1.1 Projeção (o que resolve o "chapado")
**Planta oblíqua:** câmera ortográfica olhando **de cima** (eixo −z), com o **cisalhamento da altura**:

```
X_tela = x + KX·z        Y_tela = y + KY·z        KX = 0,45   KY = 0,30
x: ao longo da mola · y: lateral, no plano da mesa · z: altura acima da mesa (tudo em u)
```

- Isso dá três coisas:
  - a **mesa (z = 0) cai 1:1 na grade**;
  - o **deslocamento transversal (lateral na mesa) fica vertical na tela**, como na corda "vista de cima" do vídeo inteiro;
  - cada espira (círculo no plano y–z) vira uma **elipse aberta**, e a mola se lê como hélice.
- **Implementação:** livre. Pode ser um cisalhamento na matriz de projeção da câmera, relativo ao plano da mesa, ou um `Group` com `matrix` de cisalhamento; neste caso, cuide das normais. O que importa é o mapeamento acima, com erro ≤ 2 px.
- Câmera **parada**, sem perspectiva.

### 1.2 Geometria e material
- **Mola de 2,0 m = 6 u:**
  - repouso de x = −7 a x = −1;
  - **44 espiras**, raio da espira 0,26 u e arame com ~3 px de espessura a 1080p;
  - aço fosco claro (#AEB9C8), luz de cima à esquerda, de modo que **a metade de cima de cada espira fique clara e a de baixo, escura** (#4E5A68 no alvo);
  - sem reflexo especular e sem sombra projetada.
- **Espira pintada:** a **22ª**, turquesa #2EE6D0, mais grossa, com repouso em **x = −4**, sobre uma linha da grade.
- **Duas mesas, desenhadas pelo Manim** (atrás do PNG do Three.js), **na grade:**
  - em cima, `TRANSVERSAL`: x de −7 a 0, y de 1 a 3, repouso em y = 2;
  - embaixo, `LONGITUDINAL`: x de −7 a 0, y de −3 a −1, repouso em y = −2;
  - plano #0C2631 com opacidade ~0,55, borda GEO #B8C4DA de 1 px e linha de repouso tracejada bem apagada;
  - etiqueta pequena (11 px, GEO) no canto de cima à esquerda de cada mesa.
- **Mão:** a mesma caixinha da corda de contas (borda GEO e trilho), presa à 1ª espira em x = −7, seguindo y(0, t) em cima e u(0, t) embaixo pelo `timeline.json`.

### 1.3 Física dos pulsos (fórmula exata a cada quadro)

| Mesa | Pulso |
|---|---|
| **Transversal** | **y = A_t b²/(b² + (x_m − v t − c)²)**, com A_t = 0,20 m, b = 0,30 m, v = 1,0 m/s; 3 u por metro, também na altura |
| **Longitudinal** | **u = A_l b²/(b² + (x_m − v t − c)²)**, com A_l = 0,25 m, ao longo da mola |

- Com esse u, o espaçamento varia cerca de ±50 %. **A frente (direita, ∂u/∂x < 0) fica bem apertada e a de trás (esquerda), bem folgada.**
- **Pulso sempre em cena.** Em cada mesa, um novo pulso nasce da mão logo que o anterior sai do trecho visível. **Sem reflexo visível:** se precisar, prolongue a mola até x = 0. Nenhuma mesa fica sem pulso por mais de ~1 s.
- **No quadro do alvo:**
  - pulso centrado em x_m = 1,0 m, na espira pintada;
  - em cima, a espira sobe 0,60 u;
  - embaixo, ela avança 0,75 u.

### 1.4 Rótulos do Manim presos ao `timeline.json` (≤ 2 px)
- **Em cima:**
  - seta laranja `y`, vertical, da linha de repouso (y = 2) até o centro da espira pintada, por cima dela;
  - o rótulo `y` fica **acima da mesa** (y ≈ 3,1), fora da mola;
  - seta violeta `v` sobre o trecho reto à frente do pulso (y ≈ 2,65).
- **Embaixo:**
  - risquinho branco de **repouso** em x = −4;
  - seta laranja `u`, horizontal, do repouso até a espira (y ≈ −2,6), com o rótulo `u` embaixo;
  - **chaves** sobre as regiões, na faixa y ≈ −1,45, com os rótulos `RAREFAÇÃO` (atrás) e `COMPRESSÃO` (frente) acompanhando as regiões reais (sinal de ∂u/∂x);
  - seta `v` à direita das chaves.
- **Quantas setas por mola:** nenhuma seta fura a mola, exceto a `y`, que é a medida. No máximo 2 setas por mola.

### 1.5 Coluna e cartão (B2-1)
- Linhas **alinhadas às mesas**:
  - `TRANSVERSAL: DESLOCAMENTO ⊥ PROPAGAÇÃO` em y = 2,5;
  - `LONGITUDINAL: DESLOCAMENTO ∥ PROPAGAÇÃO` em y = −1,5;
  - `u(x, t) = f(x − v t)` em y = −2,25.
- **Mini-cartão `ENSINO MÉDIO`:**
  - escala 0,82, canto de cima à esquerda em (0,6; 0,85), no vão entre as duas linhas;
  - título do cartão em branco com ≥ 14 px reais;
  - ✓ na linha 2 no 3º gatilho.
- **Gatilhos (mesmos 4 da narração v2):**
  1. mesa de cima e pulsos transversais, mais a 1ª linha;
  2. mesa de baixo e pulsos longitudinais, mais a 2ª linha;
  3. seta `u`, chaves e ✓ do cartão;
  4. linha `u(x, t)`.

### 1.6 Recibo do 3D (vai no relatório)
- Resolução e custo por quadro.
- Erro medido entre o `timeline.json` e os rótulos (px).
- **Mesa na grade:** erro das quatro bordas em px.
- **Espaçamento das espiras:** mínimo e máximo, em px.
- **Maior intervalo sem pulso em cada mesa:** em segundos.
- **Prancha a cada 2 s** de todo o B2-1.

---

## 2. Movimento (portão 7)
Regra: **nenhum trecho ≥ 6 s com a tela parada**, fora do título e do CTA. Os congelamentos pedidos são **curtos**: 1,0 s, 2,0 s, 1,2 s e 1,7 s, como no handoff v2.

- **B3-3, a rampa viva (o que mais pesa):**
  - durante todo o B3-3, a mão sobe com v_y constante e o bico P corre com v;
  - a rampa **cresce do zero até v t = 1,2 m** em ~2,4 s, segura 0,6 s e recomeça; o triângulo laranja e as setas v_y crescem junto;
  - o triângulo das forças fica **fixo**, porque as forças são constantes;
  - congelamento só no gatilho "Congela e repara", por 1,2 s.
  - Didática: os triângulos são semelhantes em qualquer instante, e o laço mostra que a razão v_y t / v t não depende de t.
- **B2-2:**
  - os pacotes P e S só param na estação;
  - na linha de conferência, os números **`24` e `14` voam** das marcas de chegada do sismógrafo (`TransformFromCopy`) para a conta, e a caneta segue o ritmo da fala.
- **B3-4:** um pulso sobe a corda em laço até o fim da cena; cada subida leva ~3 s de vídeo.
- **B4-1:** a **1ª linha da coluna sai no 1º gatilho**; no v1 ela saía em +18,5 s.
- **Trocas de título dentro do lote:** o título velho sai inteiro antes de o novo começar, com ≥ 0,2 s de intervalo. No v1 eles se sobrepuseram em 276 s, 407 s e 594 s.

---

## 3. Correções cena a cena (alvo v3 de cada uma)

Coordenadas em u. Onde a correção diz **"mesmo gatilho"**, a linha nova é escrita pela caneta logo depois da anterior, dentro do mesmo gatilho da narração v2, como encadeamento da conta.

| Cena (alvo) | Correção |
|---|---|
| **H1** (01, 02) | Corda em y = 1,0; régua em y = 0; mão em x = −7; cronômetro em (6,0; 3,0). A chave de 15 cm vira **cota dupla laranja na vertical da conta turquesa**, do repouso até a base da conta, com `15 cm` centrado acima da conta |
| **A1 retomada** (05) | Fila **centrada**: contas em x = −4…4, de 1 em 1, com a 1ª puxada; frase em y = −2,0 |
| **R1** (06) | Título do cartão `ENSINO MÉDIO` em **branco, 20 px**, com fio separador; cartão de x −5 a 5 e de y −2 a 3 |
| **B1-1** (07) | Corda em y = 2. **Painéis na grade:** FOTO com origem (−7, −3), x de 0 a 2 m a 1,5 u/m; FILME com origem (−3, −3), t de 0 a 3 s a 1 u/s; passo de 0,5 u. **Ligação:** ponto turquesa no FOTO (x = 1,0 m) e no FILME (t = 1,0 s), com tracejado vertical; títulos `FOTO (t = 1,0 s)` e `FILME (x = 1,0 m)` |
| **B1-2** (08) | **Apaga a conta turquesa** ao entrar. Conta laranja e rótulo `A/2` em x = 1,8 m (no último gatilho). A última linha começa por `t = 1,0 s:`, sem "·" solto |
| **B1-3** (09) | Sem conta turquesa. A corcova da miniatura **não pinta a linha de base**. O ✗ fica colado à corcova, em (−3,3; −1,3) |
| **B1-4** (10) | `DESCIDA`/`TRÁS` em **âmbar #FFC24D**, no gráfico, na corda, na chave de 1,0 m e na linha da coluna; `SUBIDA`/`FRENTE` em turquesa. Painel com origem (−7, −3) |
| **B2-1** (11) | §1 inteiro |
| **B2-2** (12) | Esquema em y = 1,75: estrela em x = −7, estação em x = −1, chave `d = 84 km` em y = 0,75. Quadro final com **P (traços) acima da linha e S (onda) abaixo, na estação**. Sismógrafo com origem (−7, −2), painel de y −3 a −1 e 0,2 u/s; rótulos 0/10/20/30; **chegadas 14 e 24 em violeta, com tracejado vertical**; chave Δt = 10 s acima do painel. Na última linha, `24` e `14` em violeta (voam, §2) |
| **B3-1** (13) | **Fim da cena:** depois do terceiro pulso, uma **corrida das três cordas largando juntas**, parada em **t = 1,0 s** (cronômetro único no topo); picos em 1,0 / 2,0 / 0,5 m; setas `v` acima dos picos **com comprimento ∝ v** (0,5 / 1,0 / 0,25 u). Fazer na fala "Isso faz todo sentido físico…", que não tem gatilho. Os cronômetros por corda dos gatilhos anteriores (2,0 / 1,0 / 4,0 s) continuam como no v1. À direita de cada corda: `F_T, μ` e `v = …`. Coluna em x = 3,6: `FORMA E TAMANHO NÃO MUDAM v`, `4× F_T → 2× v`, `4× μ → v/2` |
| **B3-2** (14) | Nova linha 3, `[√(F_T/μ)] = √(m²/s²) = m/s`, no **mesmo gatilho** da linha 2, na fala "A raiz disso é metro por segundo" |
| **B3-3** (15, 16) | Mão em x = −6, corda em y = 1,0 (Lm = 2,0 m). A **cota v_y t** é uma seta dupla violeta em x = −6,75, com o rótulo à esquerda; sem colchetes em L cruzando o trilho. Triângulo das forças com origem (−6, −2,75). Coluna com passo de **0,65**, nove linhas (alvo 16). **Linha 1:** `F_y/F_T = v_y t / v t = v_y/v`, com os t cortados ali mesmo (`TransformByGlyphMap`). **Depois da igualdade impulso = momento:** riscos no v_y e no t, depois `F_T/v = μ v`, depois `v² = F_T/μ`, tudo no **mesmo gatilho** ("o v y corta dos dois lados…"). Mini-cartão em (−2,7; −1,2). Rampa viva (§2) |
| **B3-4** (17) | Poço com paredes em x = −6 e x = −2, viga em y = 3, caixa no fundo em y = −3. Rótulo `CORDA: m_c = 2,00 kg`. Chave `L = 80,0 m` à direita. Cronômetro em (−0,4; −2,5), longe da viga. Linhas: `μ = m_c/L = 2,00/80,0 = 0,0250 kg/m` e `t = L/v = 80,0/88,5 = 0,904 s ≈ 0,90 s ✓`. Pulso em laço (§2) |
| **B3-5** (18) | Polia com centro em (−2,25; 1,75) e raio 0,25; fio horizontal em y = 2. Tanque de x −3 a −1 e de y −3 a −1. Bloco de x −2,5 a −1,5 e de y −1,8 a −0,6 (2/3 submerso). **F′_T ao lado do fio** (x = −1,75), não em cima dele; **P dentro do tanque**, terminando ≥ 0,15 u acima do fundo; E maior, com o rótulo fora do bloco; `ρ_água` dentro da água, embaixo à direita. **Contas:** as linhas `F_T = ρVg` e `F′_T = ρVg − ρ_água(2/3)Vg` ficam **sem riscos**. Nova linha `F′_T/F_T = (ρVg − ρ_água(2/3)Vg)/(ρVg)`, **com os riscos de V e g nela**, seguida de `= 1 − (2/3)ρ_água/ρ = 0,955² = 0,912`, no mesmo gatilho ("Dividindo uma tensão pela outra…") |
| **B4-1** (19) | Corda em y = 1. **A tangente** (±0,55 u) toca a conta do ponto de inclinação máxima, marcada com ponto turquesa; essa conta fica **sem seta**, e a tangente não cruza nenhuma seta. Rótulo `∂y/∂x` **abaixo** da tangente. Nova linha `|f′|máx = 9A/(8√3 b) = 0,325` antes de `MÁXIMO: v_y = 1,0 m/s · 0,325 = 0,33 m/s`, as duas no mesmo gatilho. 1ª linha no 1º gatilho (§2) |
| **B4-2** (20) | **Restaurar as três primeiras linhas da coluna** que faltaram no v1: `μ = 2/20 = 0,100 kg/m`, `v = √(10/0,100) = √100 = 10,0 m/s` e `MÃO: SOBE A 0,20 m/s POR 0,5 s · DESCE A 0,10 m/s POR 1,0 s`, nos seus gatilhos. **O pulso é um triângulo de segmentos retos** (y = mão2(1,7 − x/10)), não uma curva. Corda em y = 2; régua em y = 1; `ALTURA AMPLIADA 20×` embaixo da régua; rótulos 2/12/17 m em y = 3,3. Setas: para cima em 13,5 / 15 / 16,5 m e para baixo em 4 / 7 / 10 m, **as de cima com o dobro do comprimento das de baixo**. Painel da mão com origem (−7, −3), 2 u/s, e cursor violeta em t = 1,7 s |
| **S1** (21) | Linhas em y = 2,0 / 0,5 / −1,0; ícones à esquerda em x ≈ −5, com o pulso ganhando uma setinha `v` |
| **S2** (22) | **Corda pendurada no teto** em x = −4: teto em y = 3, contas de 0,25 em 0,25, um pulso lateral subindo e a seta `v ?` violeta. Textos centrados em x = 2,5. Nada encosta na borda |

---

## 4. Liberdade de acabamento (faça algo top e bonito)
Os alvos v3 são uma amostra em matplotlib e fixam **o quê, onde e de que cor**.

**O acabamento é seu:**
- material, luz e espessura da mola;
- o desenho da mão, do poço, da polia, do tanque e dos ícones;
- easing e fluidez dos laços;
- ajustes finos de até ~0,3 u para respirar melhor.

**Ficam travados:**
- a física e os números;
- origens, bordas e eixos na grade;
- a coluna em x = 0,6 (x = 3,6 no B3-1);
- a paleta;
- os 99 gatilhos e a narração v2;
- a conta inteira na caneta, glifo a glifo;
- a proibição de efeitos novos (brilho, partícula, sombra, reflexo, pulso de luz, câmera passeando).

No relatório, liste o que você melhorou além dos alvos.

---

## 5. QA desta rodada
Rode os portões do handoff v2 e mais estes:

| # | Portão | Critério |
|---|---|---|
| 7 | Movimento | nenhum trecho parado ≥ 6 s; liste todos os ≥ 4 s com a causa |
| 10 | Grade | mesas do B2-1, painéis (B1-1, B1-4, B2-2, B4-2), tanque e poço com bordas em múltiplos de 120 px (±2 px); relatório com as coordenadas medidas |
| 11 | Sobreposição | nenhuma seta cruzando rótulo, conta ou outra seta (≥ 12 px **medidos em pixel**); conferir em especial B2-1, B3-3, B3-5, B4-1 e B4-2 |
| 12 | Conta inteira | lista dos degraus de B3-2, B3-3, B3-5, B4-1 e B4-2, com o tempo de cada um, batendo com os alvos 14, 16, 18, 19 e 20 |
| 13 | Títulos | nenhuma troca de título com sobreposição (prancha de ±0,5 s em cada troca) |
| 14 | 3D | o recibo do §1.6 |

**Entregáveis:**
- `yt_0086_preview_v2_540p15.mp4`;
- os 22 stills 1920×1080 com a comparação lado a lado com os alvos v3;
- a prancha das emendas **internas** (todas as trocas de cena);
- a prancha a cada 2 s do B2-1;
- os relatórios dos portões;
- **zip para o Kaio** com tudo isso (fora de `entregas/`).

## 6. Não fazer
- Voz, SRT, 1080p, master, `entregar.py`, commit, branch, push.
- Mudar a narração, os gatilhos ou a ordem.
- 3D fora do slinky; `ThreeDScene`, Blender, `Solido3D`.
- Efeitos não escritos.
- Mexer em arquivos globais ou em outras unidades (yt_0084, yt_0087).

## 7. Parada e relatório
Siga o `AGENTS.md`, "Escopo e parada". O relatório traz:
- os arquivos alterados;
- os portões com os resultados;
- os caminhos do preview, das pranchas e do zip;
- o tempo de render por lote;
- o recibo do 3D;
- o que você melhorou além dos alvos;
- as limitações reais;
- o `git status --short` do início e do fim.

Depois, **pare**: a próxima fase (refino da narração e HANDOFF FINAL) só começa depois que o Kaio avaliar o preview v2.
