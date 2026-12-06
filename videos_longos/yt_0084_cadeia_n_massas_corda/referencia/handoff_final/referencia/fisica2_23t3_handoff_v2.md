# HANDOFF v2 · yt_0084 · FÍSICA II · EP. 12 · Cadeia de N massas e a corda · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23t3_handoff_v2_completo.zip`. **Esta v2 substitui a v1** (que não chegou a rodar): mesma fase, mesmos lotes, com o refino do Kaio já incorporado na proposta, na narração e nos alvos (lista na proposta §(g)). Se você já tinha começado pela v1, refaça só o que o §4.3 muda.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v2** (`referencia/fisica2_23t3_narracao_v2.md`, igual à fala da proposta v2 §(b)); ela só marca gatilhos e tempos. A voz só vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0084` · **FÍSICA II · EP. 12** (provisórios; irmãos: 2.3-T1 = yt_0082 · EP. 10, 2.3-T2 = yt_0083 · EP. 11). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **22:13** de fala (3.999 palavras a 3 palavras/s, 116 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **nenhuma cena Three.js.** Cadeia de contas, corda, matrizes e painéis são 2D no Manim (padrão da série §5: "cadeia de massas" e "corda" ficam no 2D).

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0084_*`:
   - se não existe, crie `videos_longos/yt_0084_cadeia_n_massas_corda/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0084_cadeia_n_massas_corda/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não crie nada global**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit mais recente da Física II que já tenha preview (yt_0080 → yt_0079 → yt_0078, nessa preferência): caneta, coluna, cartão/selos, mini-cartão, painéis com cursor, montagem e QA. **A bancada longitudinal de duas massas** vem do **yt_0082** (EP. 10, 2.3-T1) se ele já existir no repositório (mesma geometria do §4); se não existir, desenhe-a aqui pela geometria do §4. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF).
2. `referencia/fisica2_23t3_cadeia_N_massas_corda_proposta_v2.md` §(b): âncoras, **fala v2**, **Tela**, **Coluna** e **Palco**. Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. São 25 jpg 1920×1080, `00_folha_contato_v2.jpg` e o gerador `qa23t3.py` + `base23.py` (matplotlib em unidades do Manim; contas pelas fórmulas exatas e pela EDO da cadeia).
   - Se proposta e `qa23t3.py` divergirem numa posição, **vale o `qa23t3.py`** (lista no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex). Matrizes nos alvos são desenhadas à mão; no Manim use `Matrix`/`MathTex` com `bmatrix`.
4. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_23t3.py` → `saida.txt` (sympy + numpy + scipy, **104/104**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v2 (= proposta §(b)) |
| Aparência e posição | alvos v2 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0084_cadeia_n_massas_corda/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB2`** (B2-1 a B2-5): calibra fundo, caneta, coluna em x = 0,6, a **corda de contas viva** (EDO da cadeia), matrizes 3 × 3 e mini-painéis em t. Alvos 11–15.
   2. **`PB1`** (B1-1 a B1-4): bancada longitudinal viva, plano de configuração com a seta da aceleração, determinante 2 × 2. Alvos 06–10.
   3. **`PB3`** (B3-1 a B3-4): senos amostrados, teste do seno, pontas, painel ω × n. Alvos 16–19.
   4. **`PB4`** (B4-1 a B4-4): encher a corda (N = 3 → 47), limite, ponte, fichas. Alvos 20–23.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–05, 24 e 25.
   6. Por último: `montar.py`, `qa_emendas84.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento (lição dos previews do EP. 06–08):** movimento vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva:** sempre que a corda de contas estiver na tela ela anda pela EDO da cadeia `m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})`, pontas fixas, RK4 com passo ≤ 1/240 s, em 1×, no modo que a âncora pede (condição inicial = vetor do modo × 4 cm, velocidade zero) ou na condição inicial do palco (B2-5: meio puxado 4 cm; S2: pulso perto da ponta). **No B2-2 e no B2-3 ela não fica parada:** anda numa mistura dos três modos (0,45·v₁ + 0,30·v₂ com fase 1 rad + 0,15·v₃ com fase 2 rad, normalizados como no alvo, amplitude total ≤ 0,5 u), pela fórmula exata. Desenho com **altura ampliada 3×** (§4).
   - **Bancada viva:** a bancada longitudinal anda pela solução exata (soma dos modos) com 1 u = 12 cm.
   - **Gráfico nasce com o tempo ou com o cursor:** curvas em t traçadas por cursor t junto com as contas; arcos ω × n traçados por cursor n da esquerda para a direita, no gatilho que os cria; senos contínuos traçados da ponta esquerda à direita. Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (corda, painel ω × n do B3-4 ao B4-4, plano do B1-2 ao B1-4) fica parado no mesmo lugar e não pisca.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** suportes, fio, origens e centros caem nos valores do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; mini-cartão ≥ 14 px; legenda `ALTURA AMPLIADA 3×` 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Você tem liberdade, e o pedido é que use, para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** contas (pequeno brilho de tom na borda, sem sombra), fio, suportes, bancada (molas, blocos, paredes), ícones do R1, contrabaixo do B4-3, fichas do B4-4 (corda de átomos, rede do cristal). Proporções, espessuras, cantos e detalhes de construção.
- **Gráficos:** espessura e suavidade das curvas, pontos dos modos, eixos, marcas, a grade do painel ω × n, o plano de configuração.
- **Animação:** easing, ritmo dos cursores, a troca de corda no H1 e no B4-1 (a corda nova pode nascer conta a conta), o zoom do B2-1, o giro do ponto no B1-2, o colar dos pontos na reta.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, desde que nada se sobreponha.

O que **não** muda com essa liberdade: a física e os números (EDO, fórmulas, valores do §4), as posições do §4.1, a coluna em x = 0,6, a paleta das grandezas, a ordem dos gatilhos, a conta inteira na caneta e a lista do §8. Liberdade de acabamento não é licença para efeito novo. Registre no relatório o que você melhorou em relação aos alvos.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 22 min, 960×540, 15 fps) | `renders/v1/yt_0084_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0084_cadeia_n_massas_corda/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k84.py                   (kit: corda de contas com N qualquer e altura ampliada 3×; integrador RK4 da cadeia;
                            bancada longitudinal de 2 massas (12 cm/u); plano de configuração com seta da aceleração;
                            matriz com colchetes; painel ω × n com grade própria e cursor n; mini-painéis em t;
                            caneta, coluna, cartão/selos, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB4, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa84.py · qa_emendas84.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 12**
# CADEIA DE N MASSAS E A CORDA
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T3 (teoria)
referencia: Moysés vol. 2 §4.6 (p. 88–94), §5.7 (p. 114–115); Sears vol. 2 §15.8 (Ex. 15.7); Feynman vol. 1 §49-4, §49-5 (consulta)
3d_threejs: nenhuma (cadeia, corda e painéis são 2D)
solido_3d: nenhum do arsenal Blender (cadeia e corda são 2D por natureza)
valores: bancada m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m (ω = 4,0 e 8,0 rad/s); corda F_T = 2,0 N, μ = 2,0 kg/m, L = 1,0 m (v = 1,0 m/s); N = 3: a = 0,25 m, m = 0,50 kg, ω₀ = 4,0 rad/s, ω = 3,06 / 5,66 / 7,39 rad/s
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

- **Bancada longitudinal (T1):** m = 0,50 kg; k = 8,0 N/m nas paredes; κ = 12 N/m no meio. Modos: em fase (1, 1) com ω₁ = 4,0 rad/s; oposição (1, −1) com ω₂ = 8,0 rad/s. Movimento do B1-1.p1 (x₁ = 6 cm, x₂ = 0, repouso): x₁ = 3 cm·(cos 4t + cos 8t), x₂ = 3 cm·(cos 4t − cos 8t). M⁻¹K = [[40, −24], [−24, 40]] s⁻².
- **Corda de contas:** F_T = 2,0 N, μ = 2,0 kg/m, L = 1,0 m, a = L/(N + 1), m = μa, ω₀ = √(F_T/(m a)) = (N + 1) rad/s; modos A_j = sen(jnπ/(N + 1)), ω_n = 2ω₀ sen(nπ/2(N + 1)).
  - N = 3: a = 0,25 m, m = 0,50 kg, ω₀ = 4,0; ω = 3,0615 / 5,6569 / 7,3910 rad/s; v₁ = (1, √2, 1), v₂ = (1, 0, −1), v₃ = (1, −√2, 1).
  - ω₁ por N (gancho e B4-1): N = 1: 2,828; 2: 3,000; 3: 3,061; 7: 3,121; 15: 3,137; 47: 3,141 rad/s → π. Períodos T₁: 2,22; 2,09; 2,05; 2,01; 2,00; 2,000 s. N = 3: T₂ = 1,11 s, T₃ = 0,85 s; N = 47: T₂ = 1,00 s, T₃ = 0,668 s.
  - **B3-4.p1 (N = 10 só para ver o teto):** ω₀ = 4,0 mantido (não é o fio fixo); arco até 2ω₀ = 8.
  - **B2-5:** meio puxado 4 cm, repouso: y₂ = 2 cm·(cos ω₁t + cos ω₃t), y₁ = y₃ = √2 cm·(cos ω₁t − cos ω₃t). α₁ = √2/4, α₂ = 0, α₃ = −√2/4 (α, não c: o c é o número 2 − ω²/ω₀²).
  - **S2:** N = 47, pulso gaussiano na conta 8 (largura 2,5 contas, 4 cm), solto do repouso; anda pela EDO.
- **Altura ampliada 3×:** 1 cm real = 0,18 u na vertical (4 cm = 0,72 u); na horizontal, 1 u = 16,7 cm (L = 1,0 m = 6 u). A legenda `ALTURA AMPLIADA 3×` (GEO, 14 px) fica centrada acima da corda (y = fio + 1,05) sempre que a corda grande estiver na tela.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **Corda grande (B2–B4):** suportes de aço com face em x = −7,0 e x = −1,0 (altura ±0,9 u em torno do fio), fio em **y = 1,5**, contas com raio 0,13 u (N ≤ 10) e menores para N grande (raio ≈ 0,13·12/N, mínimo 0,045 u). Linha de equilíbrio tracejada branca 35 %. Números das contas (`1 2 3`) e `y₀ = 0`, `y₄ = 0` só no B2-2.
- **Cordas pequenas (H1 embaixo, B2-4 embaixo, B3-1 embaixo, S1):** suportes com altura ±0,35 u, contas raio 0,09 u, amplitude 0,32–0,4 u, sem legenda de ampliação.
- **H1:** corda larga com suportes em x = −6,5 e +2,5, fio em y = 1,0; mostrador centrado em x = 4,8 (`N = …` em y = 1,6; `T₁ = … s` violeta em y = 0,75); linha da coluna centrada em (4,8, −0,6) em todo o H1; histórico de pontinhos violeta em y ≈ −1,6 a −2,3 (linha tracejada de 2 s em −2,3) até o H.p2, quando ele sobe comprimido para y = 0,3 a 0,0, entre o mostrador e a frase (alvos 01 e 02). Faixas de baixo: `3 CONTAS` com cordas de x = −6,6 a −2,8 e `47 CONTAS` de x = −1,7 a 2,1, modos 2 e 3 com fios em y = −1,85 e −2,75 (amplitude 0,28 u, suportes ±0,35 u, rótulo `n = 2`/`n = 3` à esquerda), razões `2,05 : 1,11 : 0,85` e `2,00 : 1,00 : 0,668` em y = −3,4.
- **A1:** título (padrão do template); retomada com duas bancadas empilhadas (pisos y = 1,0 e −2,3; paredes com face em x = −7,0 e 0,0; blocos 0,8 u, equilíbrio em −5 e −2), setas laranja-claro/escuro do sentido, rótulos ω₁/ω₂ embaixo de cada uma; `DOIS GRAUS DE LIBERDADE, DOIS MODOS` centrado em (3,6, −0,3). Os rótulos `ω₁ = 4,0` e `ω₂ = 8,0` ficam guardados pequenos em (−7,4, −3,35) até o ✓ do B1-3.6.
- **R1:** cartão grande (x de −4,4 a 4,4, y de −1,5 a 2,6), três linhas com ícones à esquerda (três senos com 1, 2, 3 barrigas; fio com `F_T`; violão de traço). No R.4, selo `ENSINO SUPERIOR` em (0, −2,3) e a pergunta em (0, −2,95); depois o cartão sai.
- **Mini-cartão `ENSINO MÉDIO`:** slot fixo no canto inferior direito (x de 5,3 a 7,0, topo em y = −2,3), linhas `f_n = n v/2L`, `v = √(F_T/μ)`, `NÓS NAS PONTAS`. No B4-3 o cartão volta grande (canto superior esquerdo, x de −7,2 a −3,9, topo em 3,2) e ganha ✓ nas linhas 1 e 2 (B4-3.2) e na linha 3 (B4-3.3, `NÓS NAS PONTAS`); no B4-4 fica no slot com as três ✓.
- **B1-1:** bancada com piso y = 1,0, viva; no 1º gatilho, setas azuis finas sobre o bloco 1 (−k x₁ em y = 0,55; −κ(x₁ − x₂) em y = 0,2), rótulos voando para a coluna. Coluna (alvo 06): as duas equações (2,5 e 1,8), as duas linhas abertas do B1-1.3 (1,1 e 0,5), `M ẍ = −K x` (−0,25), as matrizes **M** = [[m, 0], [0, m]] e **K** literal lado a lado (topo em −1,1) e a **K** numérica (topo em −2,55) com `N/m` **fora** do colchete. As acelerações ẍ₁, ẍ₂ e **ẍ** são verdes.
- **B1-2:** bancada reduzida (escala 0,55, ox = −1,6, piso y = 1,6). Plano de configuração com origem **(−3,5, −1,5)**, eixos ±1,9 u, círculo-guia raio 1,2 u tracejado; ponto P laranja raio 0,1; seta verde `a = −M⁻¹K x` com escala **0,65/40** u por (s⁻²·u) (a seta nunca sai do plano); linha tracejada de P à origem. B1-2.p1: P gira a 0,25 volta/s; B1-2.p2: P para em 45° e depois em −45°, as diagonais acendem (laranja cheio, 2,6 px) com `(1, 1)` e `(1, −1)`. Moldura turquesa em `K v = ω² M v` com `AUTOVETOR`.
- **B1-3:** plano com P parado em (1, −1); `K v = ω² M v` pequeno no topo da coluna (3,4, 3,05); determinante 2 × 2 com barras verticais; linhas da coluna em −0,45; −1,13; −1,81 (degrau novo `0,5ω² = 8   ou   0,5ω² = 32`); −2,49; −3,17 (alvo 09). Números brancos, só os ω violeta; `ω₁ = 4,0 ✓  ω₂ = 8,0 ✓` com o mesmo critério.
- **B1-4:** plano com as duas diagonais acesas; bancada reduzida faz (1, 1) e depois (1, −1) no B1-4.p1; matrizes substituídas na coluna; `N MASSAS → N × N → N MODOS` centrado em (3,4, −2,6). (A proposta dizia à esquerda em y = −3,0; vale o alvo.)
- **B2-1:** corda N = 3 em cima, numa foto qualquer (alturas 0,25; 0,55; 0,1 u). Zoom: caixa escura (x de −7,2 a −0,6, y de −3,45 a −0,3), contas j − 1, j, j + 1 em (−6,4, −2,5), (−4,0, −0,9), (−1,6, −2,1), raio 0,2; setas F_T azuis ao longo dos dois fios; triângulo com cateto a (GEO tracejado) e y_j − y_{j−1} (laranja); arco θ âmbar (θ só aqui, no ângulo do fio). A conta j está **no pico** e as duas setas F_T puxam para baixo, como a fala diz. Chave `MÉDIA DAS VIZINHAS` só sob a fração (y_{j+1} + y_{j−1})/2 da B2-1.5 (alvo 11).
- **B2-2:** corda na mistura de modos (§0.2); números `1 2 3` fixos em y = fio − 0,85; valores `a = 0,25 m · m = 0,50 kg · F_T = 2,0 N` em (−6,9, −0,5); matriz 3 × 3 com ω₀² na frente; moldura turquesa em `c = 2 − ω²/ω₀²`.
- **B2-3:** corda na mistura de modos; determinante **só com as barras** (sem "det" na frente); elemento escolhido com contorno branco, menor 2 × 2 com retângulo GEO 15 %; três sublinhas `ω₁² = 16(2 − √2) = 9,37 → ω₁ = 3,06 rad/s` etc. em y = −2,07; −2,67; −3,27, tudo dentro de x ≤ 7,6 (alvo 13).
- **B2-4:** corda grande faz o modo da linha (1 → 2 → 3); vetor do modo em laranja sob a corda (y = 0,25); três cordas pequenas empilhadas (fios em y = −1,25, −2,10, −2,95; x de −6,6 a −3,0) com os ω à direita, cada uma nascendo no seu gatilho e balançando no seu modo; `MAIS DOBRAS, MAIS FORÇA, MAIS FREQUÊNCIA` centrado em (3,4, −0,1).
- **B2-5:** corda grande pelo palco do meio puxado; mini-painéis em t com origem **(−7, −1,5)** (`y₂`, laranja) e **(−7, −3,0)** (`y₁ = y₃`, laranja-claro), 1 u = 1 s, ±0,75 u, traçados por cursor junto com a corda; barras α₁, α₂, α₃ em x = 1,2; 2,2; 3,2 com base em y = −2,6 (α₂ vazia); chave `NÃO É INTEIRO` centrada sob `1 + √2 = 2,41` (alvo 15).
- **B3-1:** selo `N CONTAS` em (3,4, 3,05). Corda grande no modo 1 com sen(πx/L) contínuo laranja traçado da esquerda para a direita (B3-1.p1); `sen 45° · sen 90° · sen 135°` (âmbar) em y = 0,35 e `0,71 · 1 · 0,71` (laranja) em y = −0,05 sob cada conta. Modos 2 e 3 pequenos com o seno contínuo (fios em y = −1,4 e −2,6).
- **B3-2:** a corda sai em fade. Seno grande de x = −7 a −1, eixo em y = −1,0, amplitude 1,2 u; três contas em (j − 1)φ, jφ, (j + 1)φ com φ = 0,42 rad e jφ = 1,55 rad (**φ**, "phi", é o passo de fase de B3-1 a B4-2); B3-2.p1: as barras das duas vizinhas (laranja-claro) se somam e ficam sobre a do meio esticada por 2 cos φ; frase da identidade em (−4,0, 1,4).
- **B3-3:** corda volta no modo 3; dois eixos pequenos (y = −1,2 e −2,65; x de −6,6 a −2,6, suportes ±0,5 u) com n = 4 (contas no eixo, `n = 4: TUDO ZERO`) e n = 5 (contas nas alturas do modo 3 invertido, `n = 5: REPETE O 3 INVERTIDO`), cada um no seu palco. Chave `N CONTAS, N MODOS`.
- **B3-4:** painel ω × n com origem **(−7, −3)**: 0,5 u por modo (n até 12 em x = −1), 1 u = 8 rad/s (até 24 em y = 0), **grade própria #1A4A58 só dentro do painel** (a escala de n não é 1 u; a retícula do fundo continua por baixo), marcas 2, 4, … 12 e 8, 16, 24. Arco N = 3 com pontos (violeta 45 % depois que entra o N = 10); teto tracejado branco em y = −2 com `2ω₀ = 8` à direita do painel (x ≈ −0,85), separado do rótulo `N = 10` (acima do arco, em x ≈ −3,0) e do `N = 3` (à esquerda, perto do seu arco); chave `TETO` sob a linha `ω_n < 2ω₀`; o eixo ω do painel começa na origem (não desce abaixo dela); no B3-4.p1, arco N = 10 com 10 pontos e a corda grande troca para 10 contas no modo n = 10 (ziguezague, amplitude 0,5 u).
- **B4-1:** painel igual; corda grande no modo 1 com N = 3 → 7 → 15 → 47 (B4-1.p1–p3), mostrador `N`, `a`, `m` em (−0,4, 2,6 / 2,25 / 1,95); arcos dos N anteriores ficam em opacidade crescente (30 %, 45 %, 65 %), o atual cheio com pontos; reta `ω = nπv/L` tracejada violeta no B4-1.4, rótulo afastado da reta e dos arcos, em (−2,6, −0,65). Coluna (alvo 20): `a = …  m = μa` (2,5), `m a = μa² = μL²/(N + 1)²` (1,75), `ω₀ = √(F_T/m a) = (N + 1)√(F_T/μL²) = (N + 1)·1,0 rad/s` (1,0), linha `ω₁ (rad/s):` com os quatro valores em colunas (x = 3,0; 4,25; 5,5; 6,75) e o `N = …` de cada um **alinhado embaixo** do seu valor, `→ π = 3,1416` (−1,2). Os pontos fora do painel (ω > 24) não aparecem.
- **B4-2:** corda de 47 contas no modo 1 com o seno contínuo; B4-2.p1: modo 2 (alvo 21) e modo 3. Painel com o arco N = 47 e a reta. Moldura turquesa em `ω_n = (nπ/L)√(F_T/μ)`. Na linha B4-2.1, nota GEO `u EM RADIANOS`; φ_n (não θ_n) na B4-2.5.
- **B4-3:** cartão ENSINO MÉDIO grande no canto superior esquerdo (ver mini-cartão); contrabaixo de traço **menor** (escala 0,72) centrado em (−3,9, −1,75), base acima de y = −3,3, com `L = 5,00 m` (GEO), `μ = 40,0 g/m` e `F_T = 1.600 N` em MathTex (F_T com subscrito). Frações **verticais** na coluna (f_n = ω_n/2π, n/2L, nv/2L, v/f_n, 2L/n, 200/(2·5,00)); B4-3.4 em duas sublinhas (`μ = 40,0 g/m = 0,0400 kg/m` e `v = √(1600/0,0400) = √40000 = 200 m/s`); ✓ ✓ na B4-3.2 e ✓ na B4-3.3 (alvo 22). λ em lima `#B4F05A` (B4-3 e S1).
- **B4-4:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (borda GEO) em (−4,0, 3,05) no 1º gatilho; coluna a partir de y = 2,25 com duas notas GEO sob a B4-4.1 (`N = 3: 2,6 %   N = 47: 0,02 %` e `sen u ≈ u − u³/6 → erro ≈ u²/6`). Painel ω × n de N = 47 com seta `TETO: 96 rad/s` em (−1,25, −0,75 → −0,25), rótulo em y = 0,1; fichas `CORDA DE AÇO, 65 cm` (x de −7,2 a −4,1, y de 0,45 a 2,55; fila de bolinhas brancas; `≈ 2,6 BILHÕES DE ÁTOMOS`) e `CRISTAL` (x de −3,8 a −0,7, mesma altura; rede 5 × 3 de átomos com molas; `f_máx ≈ 5 × 10¹² Hz`), cada uma no seu palco; `N = 3: 2,6 %   N = 47: 0,02 %` em GEO sob a B4-4.1; moldura turquesa em `A CORDA É A CADEIA VISTA DE LONGE`; mini-cartão no slot com ✓ nas três linhas.
- **S1:** três linhas com x = −4,6 (y = 1,9; 0,6; −0,7) e mini-desenhos à esquerda (plano com diagonais em (−6,2, 1,9); corda de 3 contas com seno; corda de 20 contas com seno); frase final em GEO em (0, −2,4).
- **S2:** `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO` turquesa em (0, 3,05); corda de 47 contas larga (x de −6,5 a 6,5, fio em y = 0,9) com o pulso andando (EDO); desafio em duas linhas: `E COM 4 CONTAS?` (0, −0,75) e `QUAL É O ω₁ DO MODO MAIS GRAVE?` (0, −1,7, ω₁ violeta); `RESPONDA NOS COMENTÁRIOS` em (0, −2,9). Resposta (3,09 rad/s) nunca escrita nem dita.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Posição |
|---|---|
| H1 | corda x de −6,5 a 2,5, fio y = 1,0; mostrador x = 4,8; coluna (4,8, −0,6) |
| A1 | bancadas pisos 1,0 e −2,3 |
| B1-1 | bancada piso 1,0 |
| B1-2 a B1-4 | plano (−3,5, −1,5); bancada reduzida escala 0,55, ox −1,6, piso 1,6 |
| B1-4 | `N MASSAS → …` em (3,4, −2,6) |
| B2–B4 | corda: faces x = −7,0 e −1,0, fio y = 1,5 |
| B2-1 | zoom na caixa x de −7,2 a −0,6, y de −3,45 a −0,3 |
| B2-5 | mini-painéis (−7, −1,5) e (−7, −3,0) |
| B3-2 | seno com eixo em y = −1,0 |
| B3-3 | eixos pequenos em y = −1,2 e −2,65 |
| B3-4 a B4-4 | painel ω × n (−7, −3), 0,5 u/modo, 1 u = 8 rad/s |
| B4-3 | cartão grande no canto superior esquerdo; contrabaixo (−3,9, −1,75), escala 0,72 |

Outras divergências:
1. **Mini-cartão** no canto inferior direito.
2. **H1:** a linha da coluna fica em y = −0,6 nos dois alvos (corrigido na v2).
3. **Sublinhas** (mesmo gatilho, a seguinte desce 0,75 u): B1-1.3 (as duas equações), B1-1.4 (equação + matrizes), B1-3.5, B1-3.6, B2-3.5, B4-1.2, B4-3.4, B2-5.1 (se passar de x = 7,6), B4-1.3, B4-3.5. Outras linhas que passarem de x = 7,6 u em 1080p quebram também.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | N = 7 balançando, H.2 escrita |
| 02 | H1 | N = 47, faixas de baixo, pergunta transformada (H.4) |
| 03 | A1 | título |
| 04 | A1 | retomada completa (A.4) |
| 05 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 06 | B1-1 | última linha |
| 07 | B1-2 | P girando (fora das diagonais), B1-2.4 escrita |
| 08 | B1-2 | B1-2.p2, diagonais acesas |
| 09–10 | B1-3, B1-4 | última linha |
| 11–15 | B2-1 a B2-5 | última linha (14 com o modo 1 na corda grande; 15 em t ≈ 3,7 s do palco) |
| 16–18 | B3-1 a B3-3 | última linha |
| 19 | B3-4 | última linha, N = 10 |
| 20 | B4-1 | N = 47, reta traçada |
| 21 | B4-2 | última linha, modo 2 |
| 22 | B4-3 | última linha |
| 23 | B4-4 | última linha, mini-cartão |
| 24 | S1 | as três linhas |
| 25 | S2 | cartão + desafio, pulso andando |

### 4.3 O que a v2 muda em relação à v1 (se você já tinha começado)
- **Notação:** passo de fase **φ** (B3-1 a B4-2; θ só no B2-1); coeficientes da projeção **α₁, α₂, α₃** (B2-5).
- **Degraus novos:** B1-3 (`0,5ω² = 8 ou 32`), B2-3.5 (três sublinhas completas), B4-1.2 (`m a = μL²/(N + 1)²`), B4-3.4 (`kg/m` e `√40000`), B4-4.1 (nota do erro).
- **Ponte:** 3º ✓ no B4-3; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B4-4.
- **Tela:** corda viva no B2-2/B2-3; H1 com a frase em −0,6 e razões `2,05 : …`/`2,00 : …`; alvos 06, 09, 11, 13, 15, 16, 19–23 e 25 refeitos (ver §4).
- **Fala:** narração v2 (≈ 22:13). Os 116 gatilhos são os mesmos e na mesma ordem; mudam só as palavras entre eles, então `gatilhos_v1.txt` deve usar a v2.

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.1 → 1.5:** as duas equações com os termos voando das molas → parênteses abertos e termos juntados por glyph map → `M ẍ = −K x` com as entradas da K voando das linhas → K numérica.
- **B1-2.1 → 2.4:** `x = v cos ωt` → `ẍ = −ω² v cos ωt` → `−ω² M v = −K v` (o cos ωt riscado dos dois lados por glyph map) → `K v = ω² M v`.
- **B1-3.1 → 3.6:** `(K − ω²M) v = 0` → `det = 0` → determinante numérico (entradas voando) → `(20 − 0,5ω²)² − 144 = 0` → `= ±12` → `0,5ω² = 8 ou 32` → os dois ω² e os dois ω.
- **B1-4:** cada matriz substituída → a linha escrita → o vetor.
- **B2-1.1 → 1.5:** `F = −F_T sen θ ≈ −F_T tg θ` → `tg θ` do triângulo (voa) → as duas parcelas → juntadas (glyph map: os dois y_j viram −2y_j) → forma da média (2 sai na frente, a soma das vizinhas vira média).
- **B2-2:** equação da conta → matriz (entradas 2 e −1 voando da B2-1.4) → ω₀² com o número → equação das amplitudes → c.
- **B2-3.1 → 3.5:** det → expansão pela 1ª linha com os dois menores destacados → `c³ − c − c` → `c³ − 2c` → `c(c² − 2)` → as três raízes → `ω² = ω₀²(2 − c)` → três sublinhas `ω_n² = 16(…) = … → ω_n = … rad/s`.
- **B2-5.1 → 5.5:** os três produtos escalares → decomposição → fórmula da projeção → coeficientes α₁, α₂, α₃ → razão 1 + √2.
- **B3-1:** os três vetores com os senos em graus → palpite → equação da conta (voa da B2-2.4).
- **B3-2.1 → 2.5:** identidade → substituição (sen jφ em evidência por glyph map) → `c = 2 cos φ` → `2 − 2 cos φ = 4 sen²(φ/2)` (nota `1 − cos φ = 2 sen²(φ/2)`) → `ω = 2ω₀ sen(φ/2)`.
- **B3-3:** y₀ = 0 ✓ → y_{N+1} = 0 → φ_n → n = 1 … N.
- **B3-4.2:** os três valores com `2·4·sen(π/8)` etc. escritos (voam do B2-3.5 para conferir).
- **B4-1:** a, m → `m a = μa² = μL²/(N + 1)²` → ω₀ com `(N + 1)√(F_T/μL²)` → os quatro ω₁, um por troca → π.
- **B4-2.1 → 2.5:** sen u ≈ u → ω_n ≈ … = ω₀ a nπ/L (com `N + 1 = L/a` como chave) → `ω₀ a = √(F_T a/m) = √(F_T/μ)` (m = μa substituído, a riscado por glyph map) → ω_n → forma sen(nπx_j/L).
- **B4-3:** f_n com o 2π → v → λ_n → μ em kg/m → v numérica com `√40000` → f₁, f₂, f₃.
- **B4-4.1:** erro com a nota `sen u ≈ u − u³/6 → erro ≈ u²/6`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): k, κ e os x das molas/blocos (B1-1), entradas da K (B1-1.4, B1-3.3), tg θ do triângulo (B2-1.2), 2 e −1 (B2-2.2), ω's do B2-3.5 para a B3-4.2, a equação da conta do B2-2.4 para a B3-1.5.

## 6. QA (rode `qa84.py`, `qa_emendas84.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; posições conforme §4.1 (`grade_v1.txt`); grade própria só dentro do painel ω × n; nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 116 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | RK4 ≤ 1/240 s. N = 3: períodos medidos dos modos 2,052 / 1,111 / 0,850 s (± 0,5 %); modo puro mantém a forma (razões entre contas constantes, desvio < 1 %); B2-5: y₁ ≡ y₃ (diferença < 0,1 mm) e y₂ bate com 2 cm·(cos ω₁t + cos ω₃t) (< 0,5 mm em 10 s); gancho: T₁ medidos 2,22 / 2,09 / 2,05 / 2,01 / 2,00 / 2,000 s (± 0,5 %); bancada: ω 4,0 e 8,0 rad/s; altura ampliada exatamente 3× |
| 6 | Gráficos | pontos ω × n nos valores do §3 (± 0,02 rad/s); arco nunca passa do teto 2ω₀; reta com inclinação π rad/s por modo saindo da origem; senos contínuos passando pelo centro das contas (≤ 2 px); nenhuma curva cortada na borda do painel exceto os pontos acima de 24 rad/s, que não aparecem |
| 7 | Movimento (`tela_parada_v1.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA) e o % de tela parada (informativo); toda curva traçada por cursor; corda e bancada sempre andando quando estão na tela (B2-2 e B2-3 inclusive, na mistura de modos) |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB4, PS; duração total no `montagem_v1.txt` |
| 9 | Ponte | cartão R1 com selo GEO; ✓ turquesa nas três linhas no B4-3 (1 e 2 na B4-3.2, 3 na B4-3.3); selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B4-4; nenhum livro na tela |
| 10 | Cores | x₁ `#F2A65E`, x₂ `#B8692E`; y, v, A_j, senos laranja; ω, ω₀, ω_n, f, T, v violeta; a verde; F_T e forças azul; k, κ, **K** azul-gelo; m, μ, **M** rosa; θ (só B2-1) e φ (B3-1 a B4-2) âmbar; α₁…α₃ brancos; a, L GEO; c, n, N, números brancos; λ lima; "sen" e "tg" na tela (nunca "sin", "tan") |
| 11 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); matrizes legíveis no celular (entradas ≥ 22 px a 1080p); texto ≥ 18 px (eixos/unidades 16 px; mini-cartão e legenda de ampliação ≥ 14 px); nenhuma linha além de x = 7,6 u; nenhum rótulo sobreposto a outro rótulo, curva, conta ou seta |
| 12 | Alvos | 25 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`; de onde veio a bancada (yt_0082 ou desenhada aqui). **No lugar do "Teste do arsenal":** "sem cena Three.js neste vídeo (decisão da proposta, padrão §5)".

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (inclusive o yt_0082: copie a bancada).
- Fundo violeta, `papel(ax)` do Cálculo fora do painel ω × n, fundo animado.
- 3D (Three.js, `ThreeDScene`, Blender, `Solido3D`).
- Animar as contas com fórmula aproximada fora dos modos puros; altura sem a ampliação de 3× ou sem a legenda.
- Equação de onda, derivada parcial, número de onda k, y(x, t) como superfície: tudo isso é do módulo de ondas.
- ξ; λ como autovalor; a resposta do desafio do S2 na tela ou na fala; citar vídeo que não está no ar (o cartão `PRÓXIMO VÍDEO` do S2 é a exceção permitida da série numerada); numeração interna (2.3, T3) na tela.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- Livro citado na tela; reescrever a fala.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 25 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
