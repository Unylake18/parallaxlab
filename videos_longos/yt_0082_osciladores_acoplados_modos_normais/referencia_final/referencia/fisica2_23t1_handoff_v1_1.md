# HANDOFF v1.1 · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23t1_handoff_v1_1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** (`referencia/fisica2_23t1_narracao_v1_1.md`: a v1 da proposta §(b) com o refino Gemini filtrado; mesmos 118 gatilhos, na mesma ordem); ela só marca gatilhos e tempos. **Onde a fala da proposta e a v1.1 diferirem, vale a v1.1.** A voz só vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada. Única exceção: stills nativos 1920×1080 para o QA (§6).
> **Números:** `yt_0082` · **FÍSICA II · EP. 10** (EP. 08 = yt_0080, EP. 09 = yt_0081, EP. 11 = yt_0083, EP. 12 = yt_0084). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **18:21** de fala (3.303 palavras a 3 palavras/s, 118 gatilhos). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **nenhum.** Osciladores em linha são 2D (padrão da série §5). Tudo em Manim: bancada, painéis em t, painel ω×κ e o plano de configuração (x₁, x₂).

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0082_*`:
   - se não existe, crie `videos_longos/yt_0082_osciladores_acoplados_modos_normais/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0082_osciladores_acoplados_modos_normais/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não crie nada global**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit do **yt_0080** (EP. 08) ou, se ele não estiver no repositório, do **yt_0079**/**yt_0078**: caneta, coluna em x = 0,6, painéis com cursor, cartão/selos, mini-cartão `ENSINO MÉDIO`, montagem, QA de emendas e de tela parada. **A bancada é nova** (duas massas, três molas, sem motor nem amortecedor; §4); do kit antigo traga só o desenho da mola, do bloco, do piso e da parede. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF).
2. `referencia/fisica2_23t1_acoplados_modos_normais_proposta_v1.md` §(b): âncoras, **fala** (substituída pela narração v1.1), **Tela**, **Coluna** e **Palco**. Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v1_1/`: **posição, tamanho e cor**. São 25 jpg 1920×1080, `00_folha_contato_v1_1.jpg` e o gerador `qa23t1_v1_1.py` + `base23.py` (matplotlib em unidades do Manim; curvas pelas fórmulas exatas e pela EDO). Se proposta e `qa23t1_v1_1.py` divergirem numa posição, **vale o `qa23t1_v1_1.py`** (lista no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_23t1.py` → `saida.txt` (sympy + scipy, **48/48**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz).
6. Este handoff: implementação, lotes, restrições e QA.

7. **§0.4 deste handoff** (mudanças da v1.1): vale sobre a proposta e sobre qualquer texto antigo dos §4–§6. Os alvos v1 antigos não vêm no pacote.

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0082_osciladores_acoplados_modos_normais/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB1`** (B1-1 a B1-4): calibra fundo, caneta, coluna, a bancada nova, o integrador acoplado, as setas de força e o painel x(t). Alvos 06–09.
   2. **`PB2`** (B2-1 a B2-4): soma, diferença, coordenadas normais, painéis q₁/q₂, ponto da média. Alvos 10–13.
   3. **`PB3`** (B3-1 a B3-4): os dois modos, plano de configuração, painel ω×κ. Alvos 14–18.
   4. **`PB4`** (B4-1 a B4-5): solução geral, condições iniciais, três bancadas, parábola, molécula. Alvos 19–23.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–05, 24 e 25.
   6. Por último: `montar.py`, `qa_emendas82.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado, tracer ou "palco vivo" automático nas esperas.
4. **Movimento:** vem só da física ou do gatilho, e a tela não fica parada à toa.
   - **Bancada viva:** sempre que a bancada estiver na tela (fora do instante congelado do B1-1 a B1-3 e do instante inicial do B4-2, que são parados de propósito), ela anda pela EDO acoplada `m ẍ₁ = −k x₁ + κ(x₂ − x₁)`, `m ẍ₂ = −k x₂ − κ(x₂ − x₁)` com m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m (κ = 1,0 N/m no S2), RK4 com passo ≤ 1/240 s, em 1×. Com trava (B1-4.p1): ẍ₂ ≡ 0.
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t junto com os blocos, em 1×; quando o cursor chega ao fim do eixo (3 s), o painel rola. A curva ω×κ (B3-4) é traçada por um cursor κ. O ponto do plano (B3-3, B4-4) anda junto com os blocos. Nenhuma curva pronta no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (bancada, painéis, ponto da média) fica no mesmo lugar e não pisca.
   - Fala explicando um desenho pronto é aceitável; o erro é tela vazia ou fala sobre algo que ainda não está na tela. A coluna escrevendo conta como movimento.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, equilíbrios e centros nos **cruzamentos inteiros** do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; mini-cartão ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** bancada (paredes com hachura, molas com espiras de verdade, a mola do meio claramente distinta, blocos), trava do B1-4, átomos do B4-5, ícones do R1. Proporções, espessuras, cantos, profundidade sutil por tom (não por sombra).
- **Gráficos e plano:** espessura e suavidade das curvas, eixos, marcas, o rastro do ponto no plano, as setas q₁(1, 1) e q₂(1, −1).
- **Animação:** easing, ritmo dos cursores, entrada e saída dos palcos, as três bancadas do B4-3 entrando, a troca de modo no B3-3. Tudo pode ficar mais fluido.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, sem sobreposição.

O que **não** muda: a física e os números (EDO, fórmulas, valores do §4), as origens do §4.1, a coluna em x = 0,6, a paleta, a ordem dos gatilhos, a conta inteira na caneta e a lista do §8. Liberdade de acabamento não é licença para efeito novo. Registre no relatório o que você melhorou em relação aos alvos.

### 0.4 Mudanças da v1.1 (refino da tela e da conta; valem sobre a proposta)
**Cores e tipografia (vídeo todo):**
1. `t` é **branco** em tudo: eixos dos painéis e fórmulas (padrão da série: operadores, números, `t`, `d` brancos). Violeta só para `v`, `ω`, `T`, `f`.
2. `v₁₀`, `v₂₀` (B3-1, B3-2) em violeta; `f` e `f_p` (B4-5) em violeta.
3. Dentro de raiz, cada grandeza mantém a cor: `k`, `κ` azul-gelo, `m` rosa (`√(k/m)`, `√((k + κ)/m)`, `√(2κ/m)` …). `T = 2π√(m/k)` do R1 e do mini-cartão também colorido (`T` violeta).
4. Unidades e fórmula química em romano: `\mathrm{cm}`, `\mathrm{kg}`, `\mathrm{N/m}`, `\mathrm{rad/s}`, `\mathrm{Hz}`, `\mathrm{s}`, `\mathrm{Ar}_2`.
5. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (B4-5) com borda **turquesa** `#2EE6D0`. `ENSINO MÉDIO` continua GEO.
6. Período do modo 2: `≈ 0,785 s` em todo o vídeo (H1, B2-4, B4-3); nada de `0,79 s` na tela.
7. Contraste de `x₂` (`#B8692E`): confira no primeiro still 1080p do `PB1`; se a linha fina sumir no fundo, engrosse o traço da curva e do MathTex de `x₂` (sem mudar a cor) e registre no relatório.

**Por âncora:**
- **H1:** a bancada **sem** os rótulos `k`, `κ`, `m` (fenômeno puro; eles entram com a bancada completa no A.3 e na montagem). Mostrador: tempos 1 e 2 em violeta (`1,57 s POR VOLTA`, `0,785 s POR VOLTA`); tempo 3 diz `6 cm` (laranja-claro) `E` (branco) `2 cm` (laranja-escuro).
- **A1:** o alvo antigo tinha uma nota "UM BLOCO SOZINHO…": ela não existe no vídeo.
- **R1:** linha 1 com o bloco e a mola; linha 2 com as duas setas e um reloginho violeta (mesmo período). Acabamento livre.
- **Mini-cartão `ENSINO MÉDIO`:** slot fixo no canto inferior direito, **x de 4,3 a 7,5**, topo em y = −2,3; linhas `UM BLOCO: T = 2π√(m/k)`, `T NÃO DEPENDE DA AMPLITUDE`, `DOIS BLOCOS? NÃO APARECE`; os ✓ numa coluna própria à esquerda do texto (nunca sobre ele). Texto ≥ 14 px.
- **B1-3:** chave `{` de verdade, centrada nas duas equações; a legenda `SETAS: 1 u = 0,3 N` fica também no B1-3.
- **B1-4:** a B1-4.2 diz `TRAVANDO O BLOCO 2:` (casa com a trava e com a fala). B1-4.3 em **três sublinhas** (mesmo gatilho): `ω = √((k + κ)/m)` / `= √((8,0 + 12)/0,50) = √(20/0,50)` / `= √40 ≈ 6,3 rad/s`. Linhas: 2,5; 1,75; 1,0; 0,3; −0,4; −1,15; −1,9.
- **B2-2:** a B2-2.2 repete o lado esquerdo: `m(ẍ₁ − ẍ₂) = −k(x₁ − x₂) + 2κ(x₂ − x₁)` (pode nascer por `TransformByGlyphMap` a partir da B2-2.1).
- **B2-3:** o leitor acima da mola do meio continua e passa a mostrar `q₂ = … cm` (metade do `x₁ − x₂` do B2-2), vivo.
- **B2-3, B2-4, S1:** rótulos `q₁`, `q₂` à esquerda dos eixos (x ≈ −7,45, logo acima do topo de cada eixo), longe das marcas `4 cm`/`2 cm` e das chaves T.
- **B2-4:** a ficha de valores volta compacta **acima da bancada** (centro (−3,5, 3,0), 17–18 px) e os símbolos voam dela. B2-4.3 em **três sublinhas**: `ω₂ = √((k + 2κ)/m)` / `= √((8,0 + 2·12)/0,50) = √(32/0,50)` / `= √64 = 8 rad/s`. Linhas: 2,5; 1,75; 1,0; 0,3; −0,4; −1,15; −1,9.
- **B3-4:** `NOSSA BANCADA` abaixo e à direita do ponto (fora da curva); unidade do eixo κ como `(N/m)` à direita da ponta, em y ≈ −3,3.
- **B4-1:** as chaves `MODO 1` / `MODO 2` são `Brace` presos aos submobjects de cada termo (`A₁ cos(ω₁t + φ₁)` e `A₂ cos(ω₂t + φ₂)`), em cada sublinha. Linhas: 2,5; 1,75; 1,05; −0,35; −1,05; −2,6.
- **B4-2:** a B4-2.4 vira duas sublinhas (mesmo gatilho): `DO REPOUSO, COM q₁(0), q₂(0) > 0` / `⇒ φ₁ = φ₂ = 0` (do repouso só sai sen φ = 0; o sinal positivo escolhe φ = 0 e não π). Linhas: 2,5; 1,75; 1,0; 0,25; −0,45; −1,2; −1,95.
- **B4-4:** B4-4.3 = `cos 8t = 2cos² 4t − 1` / `⇒ q₂ = 2(2cos² 4t − 1)`; B4-4.4 = `cos 4t = q₁/4` / `⇒ q₂ = 2(2(q₁/4)² − 1)` / `= q₁²/4 − 2: PARÁBOLA`. Linhas: 2,5; 1,75; 1,0; 0,3; −0,45; −1,15; −1,85. Rótulo `q₁(1, 1)` do lado de fora do arco.
- **B4-5:** a B4-5.6 deixa de ser `= √2 × (UM ÁTOMO PRESO)` e vira duas sublinhas: `UM ÁTOMO PRESO: f_p = √(κ/m)/2π ≈ 5,6 × 10¹¹ Hz` / `f = √2 · f_p` (liga com o bloco travado do B1-4). Linhas: 2,25; 1,5; 0,75; 0,0; −0,75; −1,5; −2,25.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 17–18 min, 960×540, 15 fps) | `renders/v1/yt_0082_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0082_osciladores_acoplados_modos_normais/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k82.py                   (kit: bancada de duas massas e três molas em 12 cm/u, com escala s e opções
                            trava / mola do meio fraca / ponto do meio / metades / ponto da média;
                            integrador RK4 acoplado; painel em t com cursor e rolagem; painel ω×κ;
                            plano de configuração; caneta, coluna, cartão/selos, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB4, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa82.py · qa_emendas82.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 10**
# DOIS OSCILADORES ACOPLADOS E MODOS NORMAIS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T1 (teoria)
referencia: Moysés vol. 2 cap. 4 §4.6 (p. 88–94); Sears vol. 2 Exemplo 13.7 (p. 59–60); Feynman vol. 1 §48-7, §49-4, §49-5 (consulta)
3d_threejs: nenhuma (osciladores em linha são 2D; plano de configuração em Manim)
solido_3d: nenhum do arsenal Blender (sistema unidimensional)
valores: m = 0,50 kg; k = 8,0 N/m (paredes); κ = 12 N/m (meio); ω₁ = 4 rad/s (T₁ = 1,571 s); ω₂ = 8 rad/s (T₂ = 0,785 s); amplitudes 6 cm; prévia S2 com κ = 1,0 N/m
notação: q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2 (Moysés 4.6.7); κ = mola do meio (o Moysés usa k e K = k/m)
## Estado
(uma linha por lote)
```

## 3. (sem lote Three.js)

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **Valores congelados:** m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m ⇒ ω₁ = 4 rad/s, ω₂ = 8 rad/s, T₁ = π/2 ≈ 1,571 s, T₂ = π/4 ≈ 0,785 s. Segurando o bloco 2: √40 ≈ 6,325 rad/s.
- **Bancada do módulo (1 u = 12 cm, deslocamentos em escala real):** blocos 0,8 × 0,8 u, borda rosa, **equilíbrio em x = −5 e x = −2**; face da parede esquerda em x = −7,0 e da direita em x = 0,0 (paredes de 0,3 u para fora); piso padrão **y = 1**; molas de parede com 1,6 u e mola do meio com 2,2 u no equilíbrio, as três na altura do meio do bloco; a do meio com mais espiras. Rótulos `k`, `κ`, `k` (azul-gelo) acima das molas em y = piso + 1,0; `m` dentro dos blocos. Tracejados brancos verticais nos equilíbrios.
- **Painéis:** **1 u vertical = 4 cm**; eixo t com **1 u = 0,5 s** (6 u = 3 s). Painel x(t) com origem **(−7, −2)** (x₁ laranja-claro `#F2A65E`, x₂ laranja-escuro `#B8692E`, legenda curta à direita do painel em x ≈ −0,5). Painéis **q₁ (−7, −1)** e **q₂ (−7, −3)**, laranja cheio `#D2823A`. No S2: 1 u = 1,25 s.
- **Ponto da média** (B2-1 em diante, onde a Tela pede): círculo laranja cheio r = 0,09 em y = piso + 1,55 e x = −3,5 + (x₁ + x₂)/2 /12, com haste curta (de piso + 1,3 a piso + 1,55) que não cruza o rótulo κ.
- **H1:** bancada piso 1 e painel x(t); mostrador em caixa (x de 3 a 6, y de 1 a 2,2; texto do §0.4); linha da coluna centrada em (3,5, −0,8), uma por vez; pergunta no topo (y = 3,05) no H.4. Três tempos com o painel recomeçando vazio: (1) 6 e 6 cm (x₂ tracejado por cima de x₁); (2) 6 e −6 cm; (3) 6 e 2 cm.
- **A1:** título (padrão do template); retomada com um bloco só (parede −7, mola, bloco em −5) em MHS de 6 cm e o painel x(t); no A.3 entram a mola do meio, o bloco 2 e a parede direita, e a bancada fica parada no equilíbrio.
- **R1:** cartão grande (x de −4,6 a 4,6, y de −1,5 a 2,6) com três linhas e ícones simples; selo `ENSINO SUPERIOR` em (0, −2,3) e a pergunta em (0, −2,95); depois o cartão sai.
- **Mini-cartão `ENSINO MÉDIO`:** slot, texto e ✓ do §0.4. Entra no gatilho do ✓ (B3-1.4: linha 1; B3-3.5: linha 2), fica ~3,5 s e sai.
- **B1-1 a B1-3 (instante congelado x₁ = 3 cm, x₂ = 6 cm):** ficha de valores em (−3,5, −0,4) no B1-1; setas `x₁`, `x₂` em y = 2,55. Setas de força **embaixo do piso**, saindo do centro do bloco, escala **1 u = 0,3 N** (legenda `SETAS: 1 u = 0,3 N` em GEO 14 px): bloco 1 `−k x₁` (0,8 u, y = 0,45) e `+κ(x₂ − x₁)` (1,2 u, y = −0,05); bloco 2 `−κ(x₂ − x₁)` (1,2 u, y = 0,45) e `−k x₂` (1,6 u, y = −0,05). Chave azul-gelo `x₂ − x₁ = 3 cm` sobre a mola do meio (y = 2,2). A mola que faz a força acende enquanto a seta nasce.
- **B1-4:** trava cinza no bloco 2 (B1-4.p1), bloco 1 parte de 6 cm em √40 rad/s; no B1-4.p2 a trava sai quando x₁ volta a 6 cm (≈ 1,99 s) e a EDO completa segue dali; vertical tracejada GEO `TRAVA SOLTA` no painel.
- **B2-1 a B2-4:** bancada no caso 6/2 do repouso desde o 1º quadro. Sistema pequeno no topo da coluna (y = 3,2 e 2,78). B2-1: os dois termos κ são riscados juntos (glyph map) e somem. B2-2: leitor `x₁ − x₂ = … cm` vivo em (−3,5, 2,95) e a mola do meio em laranja cheio. B2-3: o painel x(t) sai e nascem os painéis q₁ e q₂ (B2-3.p1); chaves turquesa `MÉDIA: CENTRO DE MASSA` e `METADE DA DIFERENÇA` à direita das definições. B2-4: chaves violeta de um período (`T₁ ≈ 1,57 s` sobre q₁, `T₂ ≈ 0,785 s` sobre q₂) no B2-4.p1.
- **B3-1:** modo em fase 6 cm, `NÃO DEFORMA` turquesa em (−3,5, 0,7), x₂ tracejado sobre x₁.
- **B3-2:** modo em oposição 6 cm; no B3-2.p2 o ponto branco no meio da mola do meio (x = −3,5, y = 1,4) com tracejado vertical, as duas metades em azul-gelo forte com `2κ` sobre cada uma (y = 2,3).
- **B3-3:** bancada em cima sem rótulos; plano com centro **(−4, −2)**, 1 u = 4 cm, eixos de ±1,6 u, marcas em ±4 cm, diagonais tracejadas GEO; legenda `1 u = 4 cm` à direita do eixo x₁. B3-3.p1: modo em fase e o ponto corre na diagonal x₂ = x₁ (±1,5 u); B3-3.p2: modo em oposição e o ponto corre na outra diagonal; a primeira fica apagada (35 %). Rótulos `MODO 1 · (1, 1)` em (−2,2, −0,6) e `MODO 2 · (1, −1)` em (−2,2, −3,3).
- **B3-4:** painel ω×κ com origem **(−7, −3)**: κ 0 → 24 N/m em 6 u, ω 0 → 12 rad/s em 4 u (1 u = 3 rad/s); ω₁ reta violeta 55 %, ω₂ cheia; pontos em κ = 0 (`κ = 0: IGUAIS`) e κ = 12 (`NOSSA BANCADA`, ω₂ = 8).
- **B4-1:** chaves `MODO 1` / `MODO 2` sob os termos das sublinhas de x₁ e x₂ (B4-1.p1).
- **B4-2:** blocos voltam a 6 e 2 cm e **param**; setas `x₁₀ = 6 cm`, `x₂₀ = 2 cm` em y = 2,55, e os números voam para a coluna.
- **B4-3:** três bancadas completas, **pisos 1, −1 e −3**, sem rótulos k/κ/m; títulos alinhados à esquerda em x = −7 e y = piso + 1,65 (o de baixo em turquesa); setinhas vivas do equilíbrio a cada bloco em y = piso + 1,1; tracejados verticais nos equilíbrios atravessando as três. Movimentos: cima 4 cos 4t (em fase); meio ±2 cos 8t; baixo a EDO a partir de 6/2 (= a soma).
- **B4-4:** plano com centro **(−4, −1)** e **1 u = 3 cm** (marcas em 3 e 6 cm, eixos de ±2,3 u); ponto pela fórmula; rastro laranja cheio que fica o arco de parábola (pontas (6, 2) e (−2, −6) cm, vértice (−2, 2) cm); setas `q₁(1, 1)` cheia do centro até (q₁, q₁) e `q₂(1, −1)` tracejada até o ponto.
- **B4-5:** selo em y = 3,05; átomos com centros em −5 e −2 (y = 1), mola κ, sem paredes/piso; `FORA DE ESCALA`. B4-5.p1 translação (0,4 u/s por 2,5 s, volta com fade); B4-5.p2 vibração em oposição (amplitude 0,35 u, 1 Hz de exibição) com o centro marcado parado.
- **S1:** bancada 6/2 viva, ponto da média, painéis q₁/q₂; última linha `DOIS RITMOS. O RESTO É SOMA.` turquesa centrada em (3,9, −2,75).
- **S2:** CTA padrão sozinho; depois a prévia: `NO PRÓXIMO VÍDEO` em (3,5, 2,6), bancada com mola do meio fina e poucas espiras (`κ FRACA`), x₁ = 6, x₂ = 0 do repouso, κ = 1,0 N/m, painel x(t) com 1 u = 1,25 s (7,5 s), pergunta em (3,5, 0,9) e (3,5, 0,3). Nenhuma resposta.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Origem(s) / posição |
|---|---|
| todas com bancada | piso y = 1, equilíbrios x = −5 e −2, paredes −7 e 0 |
| H1, A1, B1-4, B2-1, B2-2, B3-1, B3-2, B4-1, S2 | painel x(t) (−7, −2) |
| B2-3, B2-4, S1 | painéis q₁ (−7, −1) e q₂ (−7, −3) |
| B2-1, B2-2 | ponto da média em y = 2,55 (a proposta dizia 2,3; cruzava o rótulo κ); leitor da diferença em y = 2,95 |
| B3-1 | `NÃO DEFORMA` embaixo do piso (y = 0,7), não sobre a mola |
| B3-3 | plano (−4, −2), 1 u = 4 cm |
| B3-4 | (−7, −3) |
| B4-3 | pisos 1, −1, −3; títulos em y = piso + 1,65 |
| B4-4 | plano (−4, −1), 1 u = 3 cm |
| R1 | cartão de x = −4,6 a 4,6 |
| mini-cartão | canto inferior direito, x de 4,3 a 7,5 |

Sublinhas (mesmo gatilho, a seguinte desce 0,7 u): B1-4.3 (três), B2-1.1, B2-2.1, B2-4.3 (três), B4-1.2, B4-1.3, B4-2.4, B4-4.3, B4-4.4 (três), B4-5.6. Outras linhas que passarem de x = 7,6 u em 1080p quebram também (prováveis: B1-2.4, B1-3.3, B2-2.4, B3-2.5).

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01–03 | H1 | fim de cada tempo (03 com a pergunta) |
| 04 | A1 | retomada, A.3 escrita (o alvo mostra a bancada já completa e a curva do bloco sozinho) |
| 05 | R1 | cartão completo + selo |
| 06–09 | B1-1 a B1-4 | última linha (09 depois da trava solta) |
| 10–13 | B2-1 a B2-4 | última linha |
| 14 | B3-1 | última linha + mini-cartão ✓ linha 1 |
| 15 | B3-2 | última linha |
| 16 | B3-3 | modo 1 (B3-3.3 escrita) |
| 17 | B3-3 | modo 2, última linha + mini-cartão ✓ linhas 1 e 2 |
| 18 | B3-4 | última linha |
| 19–23 | B4-1 a B4-5 | última linha |
| 24 | S1 | as quatro linhas |
| 25 | S2 | prévia completa |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-2.1 → 2.4:** `F_esq = −k x₁` → alongamento `x₂ − x₁` → `F_meio = +κ(x₂ − x₁)` → `m ẍ₁ = …` (chave `ẍ₁: ACELERAÇÃO DO BLOCO 1`).
- **B1-3.1 → 3.4:** `F_meio = −κ(x₂ − x₁)` → `F_dir = −k x₂` → `m ẍ₂ = …` → as duas com chave.
- **B1-4.2 → 4.3:** `m ẍ₁ = −(k + κ)x₁` → `ω = √((k + κ)/m)` → `= √((8,0 + 12)/0,50) = √(20/0,50)` → `= √40 ≈ 6,3 rad/s`.
- **B2-1.1 → 1.3:** soma com os quatro termos (duas sublinhas) → os κ riscados por glyph map → `m(ẍ₁ + ẍ₂) = −k(x₁ + x₂)`.
- **B2-2.1 → 2.4:** diferença com os quatro termos → `m(ẍ₁ − ẍ₂) = −k(x₁ − x₂) + 2κ(x₂ − x₁)` → `2κ(x₂ − x₁) = −2κ(x₁ − x₂)` (glyph map: troca de ordem e o sinal sai) → `m(ẍ₁ − ẍ₂) = −(k + 2κ)(x₁ − x₂)`.
- **B2-3.3 e 3.4:** cada uma vem da equação de soma/diferença dividida por 2 (glyph map: o `2` some dos dois lados e `(x₁ ± x₂)/2` vira `q`).
- **B2-4:** `√(k/m)` → `√(8,0/0,50)` → `√16` → `4 rad/s`; `2π/4 ≈ 1,57 s`; `√((k + 2κ)/m)` → `√((8,0 + 2·12)/0,50) = √(32/0,50)` → `√64 = 8 rad/s`; `2π/8 ≈ 0,785 s`.
- **B3-2.5:** `−k x₁ − 2κ x₁` → `−(k + 2κ) x₁`.
- **B3-4.1:** `ω₂² = ω₁² + 2κ/m` (vem de elevar ω₂ ao quadrado e separar k/m).
- **B4-2.2 → 2.6:** `(6 + 2)/2 = 4` e `(6 − 2)/2 = 2` com os números voando das setas → `DO REPOUSO, COM q₁(0), q₂(0) > 0` → `⇒ φ₁ = φ₂ = 0` → `x₁ = 4 cos 4t + 2 cos 8t`, `x₂ = 4 cos 4t − 2 cos 8t`.
- **B4-4.2 → 4.4:** `q₁ = 4 cos 4t; q₂ = 2 cos 8t` → `cos 8t = 2cos² 4t − 1` → `q₂ = 2(2cos² 4t − 1)` → `cos 4t = q₁/4` → `q₂ = 2(2(q₁/4)² − 1)` → `= q₁²/4 − 2`.
- **B4-5.3 → 5.6:** `ω₂ = √(2κ/m)` → valores do Ar₂ → `f = ω₂/2π ≈ 8,0 × 10¹¹ Hz` → `f_p = √(κ/m)/2π ≈ 5,6 × 10¹¹ Hz` → `f = √2 · f_p`.

`TransformByGlyphMap` nos casos marcados; o resto na caneta (glifo a glifo, traço finíssimo). Voam do desenho (`TransformFromCopy`): `k` e `κ` dos rótulos das molas (B1-2, B1-3), `m`, `k`, `κ` com valores da ficha (B2-4), as duas equações do topo para a soma e a diferença (B2-1.1, B2-2.1), `6 cm` e `2 cm` das setas (B4-2.1).

## 6. QA (rode `qa82.py`, `qa_emendas82.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; origens e equilíbrios conforme §4.1 (`grade_v1.txt`); nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 118 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); papel vazio ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | RK4 ≤ 1/240 s. H1: em fase período 1,571 s (± 0,5 %); em espelho 0,785 s; caso 6/2: x₁ entre −3,0 e 6,0 cm e x₂ entre −6,0 e 3,0 cm (± 0,05 cm), repetindo a cada 1,571 s. Modo 1: x₂ − x₁ ≡ 0 (< 0,01 cm). Modo 2: x₁ + x₂ ≡ 0 e o ponto do meio parado (< 0,01 cm). B1-4: com trava, período 0,993 s (2π/√40). q₁ e q₂ do caso 6/2 = 4 cos 4t e 2 cos 8t (< 0,02 cm). S2: em t ≈ 6,65 s, |x₁| < 0,5 cm. Nada encosta: mola do meio ≥ 1,0 u, molas de parede ≥ 1,0 u |
| 6 | Gráficos | curvas nas escalas do §4; o arco do B4-4 sobre q₂ = q₁²/4 − 2 (< 2 px); ω₂(12) = 8 na marca (< 2 px); nenhuma curva cortada na borda |
| 7 | Movimento (`tela_parada_v1.txt`) | informativo, não reprova por %: listar trechos ≥ 6 s sem pixel mudando, com a razão (conta no fim da âncora, instante congelado de propósito). Reprova: papel vazio > 0,5 s, curva pronta no 1º quadro, bancada parada fora dos instantes congelados, qualquer tracer/pulso |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB4, PS; duração total no `montagem_v1.txt` |
| 9 | Ponte | cartão R1 com selo GEO e selo `ENSINO SUPERIOR` turquesa; mini-cartão com ✓ turquesa na linha 1 (B3-1.4) e linha 2 (B3-3.5); selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 no B4-5, borda turquesa; nenhum livro na tela |
| 10 | Cores | x₁ `#F2A65E`, x₂ `#B8692E`, q₁/q₂/A₁/A₂ `#D2823A`; ẍ, q̈ verde `#3FE08B`; k, κ azul-gelo `#9CC7FF` (também dentro de raiz); m rosa (também dentro de raiz); F azul `#5AA2FF`; ω, T, f, v violeta; **t branco**; unidades em `\mathrm`; φ âmbar; selos e ✓ turquesa; "sen"/"cos" na tela |
| 11 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos 16 px; mini-cartão ≥ 14 px); nenhuma linha além de x = 7,6 u; nenhum rótulo sobre outro rótulo, curva ou seta |
| 12 | Alvos | 25 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; o que foi melhorado em relação aos alvos. No lugar do "Teste do arsenal": "sem cena 3D (osciladores em linha, padrão §5)". `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D (Three.js, `ThreeDScene`, Blender, `Solido3D`).
- Animar os blocos com fórmula aproximada onde a Tela pede EDO; bancada em outra escala que não 12 cm/u.
- Matriz, determinante ou a palavra "autovetor" na tela (é do EP. 12); energia, batimento ou produto de cossenos (é do EP. 11). A resposta da pergunta do S2 na tela.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando, tracer, palco vivo automático.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; numeração interna ("2.3-T1") na tela; reescrever a fala.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 25 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
