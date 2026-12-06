# HANDOFF v1.1 · yt_0085 · FÍSICA II · EP. 13 · Exercícios do módulo: oscilações acopladas e modos normais · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23e1_handoff_v1_1_completo.zip`.
>
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push.
> - A narração é a **v1.1** (`referencia/fisica2_23e1_narracao_v1_1.md`, igual à fala da proposta v1.1 §(b), sem os marcadores `[EM×SUP n]`). Aqui ela só marca gatilhos e tempos.
> - A voz vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada.
> - Única exceção: stills nativos 1920×1080, só para o QA (§6).
>
> **Números (provisórios):** `yt_0085` · **FÍSICA II · EP. 13**. Vizinhos do módulo: 2.3-T1 = yt_0082 · EP. 10, T2 = yt_0083 · EP. 11, T3 = yt_0084 · EP. 12.
>
> **Duração:** ≈ **29:30** de fala (5.312 palavras a 3 palavras/s, **159 gatilhos**, 25 âncoras). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
>
> **O que mudou na v1.1 (refino externo filtrado, 2026-12-03).** Proposta, narração e alvos v1.1 substituem os v1; nada do repositório foi feito ainda, então não há o que desfazer.
> - **Física das setas:** E9-1 `F₀ cos ωt` aponta para a **direita** quando cos ωt > 0; E9-2 `F` para a direita e `κ(x₁ − x₂)` para a esquerda, mesmo comprimento.
> - **Cores:** Ω e ω violeta, g verde, Φ branco nos rótulos, `t` e `cos` brancos; regra de cor das derivadas (§4, layout fixo).
> - **Textos:** `tg` (nunca `tan`), `SÓ ESCALA (NÃO GIRA)`, `NENHUM DIPOLO OSCILA`, `λ = c/f = 3,00·10⁸/(7,04·10¹³)`, `k = M ω₁² = M(2π f₁)² ≈ 1,7 kN/m`, `E₁ + E₂ ≈ 6,1 mJ`, `x₁ = −0,020 cos ωt (m)`, `OS QUATRO (10 sen nπ/10): … rad/s`; "Pergunta ①–④" virou "passo ①–④".
> - **Gatilhos:** continuam **159**; o E1.p2 e a sublinha E5-1.5b ganharam negrito próprio (antes "junto com"), e o H1 está pareado (§6, portão 2).
> - **Desenho:** H2 com tangente fora do pico e arco de curvatura dentro do vale; E7-1 com `F_T` para fora nas duas pontas; E7-2 com tracejados curtos; E10-1 em 8 sublinhas; E10-3 com a dobra ligada ao C no vértice e sinais.

> **3D:** nenhuma cena com câmera.
> - Os aparatos ficam numa **camada Three.js ortográfica por quadro**, como nos integradores anteriores (yt_0077, yt_0081): bancada de três molas, carrinhos no trilho, pêndulos acoplados, massas penduradas, fio de contas, corda de piano, moléculas.
> - Gráficos, planos de configuração, setas, rótulos e contas são Manim, por cima.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short`, guarde a saída para o relatório e preserve tudo o que existe.
2. Procure `videos_longos/yt_0085_*`:
   - se não existe, crie `videos_longos/yt_0085_exercicios_acopladas_modos/` (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `referencia/` da unidade só o que faltar.
4. **Padrão da Física II:** `assets/fisica2/` **já existe** no repositório (criado nos EPs anteriores); use o fundo e a paleta de lá. Confira também a seção "Série Física II · Oscilações e Ondas" em `docs/padrao_video_longo.md`.
   - Só se, por algum motivo, `assets/fisica2/` não estiver no seu checkout: **não crie nada global**; use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit:** parta do kit do **yt_0081** (2.2-E1, o integrador anterior: esquema à esquerda, cartão DADOS, coluna em x = 0,6, ✓/⚠, moldura, camada Three.js ortográfica por quadro, montagem e QA).
   - Dos T do módulo, traga só o necessário: bancada parede–k–m–κ–m–k–parede e plano de configuração do **yt_0082** (T1); pêndulos acoplados e painéis de troca de energia do **yt_0083** (T2); fio de contas e solução da cadeia do **yt_0084** (T3).
   - Se algum ainda não tiver preview aprovado, use o mais avançado e anote.
   - **Onde há `threejs/`:** yt_0081 e yt_0083 têm a pasta `threejs/` (copie o laço e as primitivas dali). yt_0082 e yt_0084 **não têm** (são 2D): deles vem só o desenho Manim da bancada, do plano e do fio de contas, que você porta para a camada Three.js ortográfica.
   - Para o laço Three.js, use também `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/`.
   - **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. **`AGENTS.md`:** ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. **`referencia/fisica2_23e1_exercicios_integradores_proposta_v1_1.md` §(b):** âncoras, **Tela**, **Coluna** (texto exato de cada linha), **Palco** e fala.
   - Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto.
   - Palco marcado "(junto com X)" não é gatilho próprio: dispara com a linha X.
   - No H1, A1, H2, S1 e S2, os negritos disparam textos e cartões.
3. **`referencia/quadros_alvo_v1_1/`:** **posição, tamanho e cor.** São 25 jpg 1920×1080, mais `00_folha_contato_v1_1.jpg` e o gerador `qa23e1.py` + `base23e1.py` (matplotlib em unidades do Manim).
   - Nos alvos, os aparatos estão em 2D. No vídeo eles vêm da camada Three.js nas mesmas posições.
   - Se a proposta e o `qa23e1.py` divergirem numa **posição**, vale o `qa23e1.py` (lista no §4.1).
   - **Texto das linhas da coluna: vale a proposta** (conta inteira). Os alvos às vezes encurtam uma linha para caber (ex.: E1.5 mostra só `u = x₂ − x₁ ⇒ ü = −(2k/m)u`; a proposta tem a cadeia inteira `ü = ẍ₂ − ẍ₁ = −(k/m)u − (k/m)u = −(2k/m)u`). Linha da proposta que não cabe até x = 7,6 u quebra em sublinha com o mesmo gatilho.
   - Fontes e traço são os do Manim (Space Grotesk; MathTex).
   - Nos alvos, um expoente ou subscrito com grandeza colorida aparece inteiro numa cor só (limite do matplotlib). No vídeo, **cada símbolo leva a sua cor**.
   - Algumas curvas dos alvos usam números ilustrativos (E3-1, E3-2, H1): no vídeo vale a física do §4.
4. **Proposta §(c): matemática**, conferida em `referencia/verificacao/verifica_23e1.py` → `saida.txt` (sympy + numpy + scipy, **118/118**).
5. **`referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`:** padrão da série (fundo, paleta, cabeçalho, voz, 3D).
6. **Este handoff:** implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| Texto das linhas, o que se fala, a ordem e o momento | proposta §(b) e narração v1.1 |
| Aparência e posição | alvos v1.1 (`qa23e1.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0085_exercicios_acopladas_modos/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem. Cada lote só começa quando o anterior passou no QA do §6.

   | Ordem | Lote | Âncoras | Alvos | Observação |
   |---|---|---|---|---|
   | 1 | **`P3D`** | camada Three.js ortográfica | — | Primitivas, materiais, render por quadro com alfa e `timeline.json`. Os lotes seguintes dependem dela. |
   | 2 | **`PE1`** | E1 a E3-2 | 04–08 | Calibra fundo, caneta, coluna em x = 0,6, cartão DADOS, bancada viva, plano de configuração. |
   | 3 | **`PE2`** | E4-1 a E6-2 | 09–14 | |
   | 4 | **`PE3`** | E7-1 a E9-2 | 15–20 | |
   | 5 | **`PE4`** | E10-1 a E10-3 | 21–23 | |
   | 6 | **`PH`**, **`PA`**, **`PS`** | H1; A1 e H2; S1 e S2 | 01–03, 24, 25 | Nessa ordem. |
   | 7 | montagem | — | — | `montar.py`, `qa_emendas85.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px). |

   - **Ordem montada:** PH, PA, PE1, PE2, PE3, PE4, PS.
   - **Lote reprovado:** corrija só esse lote.
   - **Bloqueio real:** não simule evidência; entregue o parcial verificável e diga o que falta.
   - Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada** (meta de tela parada ≤ 25 %).
   - **Aparato vivo:** todo corpo na tela anda pela solução exata do exercício (fórmulas do §4) ou pela EDO integrada (RK4, passo ≤ 1/240 s), em 1×, salvo onde o §4 manda câmera lenta (moléculas, corda do piano) com selo.
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t, junto com o corpo quando ele está na tela. Curvas em ω ou N são traçadas da esquerda para a direita, no gatilho que as cria. A curva **nunca** está pronta no 1º quadro da âncora.
   - **Plano de configuração vivo:** o ponto (x₁, x₂) anda junto com os blocos e deixa o rastro.
   - **Palco novo no 1º gatilho de cada âncora**, com o primeiro gesto escrito no §4.
   - **Emendas sem sobreposição:** o que sai, sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua entre duas âncoras do mesmo exercício (bancada, pêndulos, moléculas) fica parado no mesmo lugar e não pisca.
   - **Cada âncora limpa a coluna:** as linhas da anterior saem juntas, sem flash.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico e de plano, pivôs, equilíbrios e centros caem nos cruzamentos da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u.
   - Texto ≥ 18 px a 1080p; eixos, unidades e etiquetas ≥ 14 px.
   - Nunca encolha por escala: linha que passaria de x = 7,6 u quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. O pedido é que você use essa liberdade para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** bancada e paredes, carrinhos no trilho de ar, pêndulos (barra, hastes, bolas), massas penduradas, fio de contas com as pontas presas, corda de piano com cavaletes, moléculas (bolinhas com ligação em mola). Redesenhe com mais capricho: proporções, espessuras, cantos, detalhes de construção, profundidade sutil por tom (não por sombra).
- **Gráficos:** espessura e suavidade das curvas, envoltórias, eixos, marcas, cursores, o rastro do plano de configuração (que pode esmaecer com o tempo).
- **Animação:** easing, ritmo dos cursores, entrada e saída dos palcos, a troca da pergunta do H1, as etiquetas do A1 e do S1.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, desde que nada se sobreponha.

O que **não** muda com essa liberdade:
- a física e os números (soluções, EDOs, valores do §4);
- as origens do §4.1 na retícula e a coluna em x = 0,6;
- a paleta das grandezas e a ordem dos gatilhos;
- a conta inteira na caneta e a lista do §8.

Liberdade de acabamento não é licença para efeito novo: nada de brilho, partícula, sombra projetada, reflexo, pulso ou câmera passeando. Registre no relatório o que você melhorou em relação aos alvos.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 29–33 min, 960×540, 15 fps) | `renders/v1/yt_0085_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Camada Three.js + `timeline.json` | `threejs/` e `renders/v1/aparatos/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0085_exercicios_acopladas_modos/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k85.py                   (kit: coluna, cartão DADOS, ✓/⚠, moldura, plano de configuração, painel com cursor,
                            soluções exatas e RK4, camada Three.js por quadro, caneta)
  cena.py                  (PH, PA, PE1…PE4, PS)
  threejs/                 (cena.html dos aparatos, render por quadro com alfa, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa85.py · qa_emendas85.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 13**
# EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Oscilações acopladas e modos normais
modulo: 2.3-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 4, problemas 14–18 (gabarito com erros de digitação no P.16, P.17 e P.18; a tela usa a versão correta) e §4.6, §5.7; Sears vol. 2, Q13.7 e Exercício 15.40, §15.8, §16.7; Feynman vol. 1 §49-4, §49-5 (consulta); dados medidos do CO₂ (2349, 1285/1388 e 667 cm⁻¹). Livros só na descrição, nunca na tela nem na fala.
3d_threejs: camada ortográfica por quadro dos aparatos (bancada de três molas, carrinhos no trilho, pêndulos acoplados, massas penduradas, fio de contas, corda de piano, moléculas N₂/O₂/CO₂); nenhuma cena com câmera
solido_3d: nenhum do arsenal Blender (primitivas simples)
## Estado
(uma linha por lote)
```

## 3. Lote P3D: camada Three.js ortográfica dos aparatos

- **Câmera:** ortográfica, frontal, 1 u de mundo = 1 u do Manim = 120 px a 1080p. Fundo transparente. `MeshBasicMaterial` ou `MeshLambertMaterial` com uma luz ambiente fixa, **sem sombra, brilho ou reflexo**.
  - Profundidade só por tom: face frontal mais clara, lateral um pouco mais escura, vista levemente de cima, no máximo 8°, fixa e igual em todo o vídeo.
- **Primitivas** (parâmetros = posições do §4, centro e tamanho em unidades do Manim):

  | Primitiva | Construção |
  |---|---|
  | `bancada3` | piso aço, duas paredes, mola da parede aço `#7A8696`, mola do meio azul-gelo `#9CC7FF` (mais fina quando κ é fraca), blocos `#2A3442` com aresta rosa `#FF7EB6` e `m`; tracejados brancos finos nos equilíbrios |
  | `carrinho` | bloco do trilho de ar (mesmo bloco, com rodinhas ou sapata discreta), trilho aço; parede opcional |
  | `pendulos` | barra do teto com hachura, hastes finas claras, bolas `#2A3442` com borda rosa r = 0,25, mola entre as bolas (azul-gelo; fina na mola fraca) |
  | `penduradas` | teto hachurado, duas molas verticais aço, dois blocos com `m` |
  | `contas` | duas paredes, fio aço fino, N contas `#2A3442` com borda rosa; segmento do meio realçável em turquesa |
  | `piano` | dois cavaletes triangulares aço, corda aço grossa |
  | `molecula` | bolinhas com borda rosa e letra (N, O, C; C menor), ligações em mola aço fina; sinais `+`/`−` opcionais (Manim) |
- **Render:** PNG por quadro com alfa, 960×540 (preview) e 1920×1080 (stills). Grave o custo por quadro.
- **`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) dos pontos onde o Manim prende setas e rótulos: centro dos blocos e das bolas, centro das contas, átomos.
  - Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v1.txt`).
  - As posições vêm das mesmas funções do §4 que traçam os gráficos (uma fonte só).
- **Fallback:** se uma primitiva travar o laço, desenhe-a em 2D no Manim com o mesmo desenho e anote no relatório. Não pare o vídeo por isso.

## 4. Gestos de tela (por âncora)

A Tela de cada âncora está na proposta §(b). Abaixo, só os pontos que mudam a implementação: posições, escalas e a física de cada aparato. Valores do cartão DADOS e linhas da coluna: proposta §(b) (o cartão dos alvos é a forma curta a seguir).

**Layout fixo dos exercícios**
- Cabeçalho: linha 1 `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS` (apagada); linha 2 `EXERCÍCIO N · NOME` (branca, o nome de cada alvo).
- Cartão DADOS: x de −7,2 a −0,6 (E5-1: −0,4; E10-1: −0,05), topo em y = −2,6, uma linha (altura 0,9) ou duas (1,25), painel `#0B2A36` a 85 % com borda GEO fina, rótulo `DADOS`.
- Coluna: x = 0,6, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75.
  - **Mais de 8 sublinhas:** na 9ª, a coluna sobe e ficam as 3 últimas (6ª a 8ª) nas linhas 1–3; as seguintes continuam da linha 4. Os alvos mostram o estado final.
- **Regra de cor das derivadas:** a cor segue a **identidade da coordenada**, não a ordem da derivada. ẋ₁, ẍ₁, A₁, q₁ e |x₁| ficam no laranja claro de x₁ (#F2A65E); ẋ₂, ẍ₂, A₂, q₂ e |x₂| no laranja escuro de x₂ (#B8692E); u, w, y_j e x da cadeia no laranja de X. Violeta de velocidade e verde de aceleração só no H2 (o dicionário do ponto) e no E2-1.2/E2-1.3, onde a linha fala de velocidade e aceleração como grandezas.
- Escalas honestas: deslocamentos de pêndulos e blocos exagerados levam o selo GEO 14 px `DESLOCAMENTO EXAGERADO ×N`; moléculas e corda do piano levam `CÂMERA LENTA` e `AMPLITUDE AMPLIADA`.

### H1 · gancho (alvo 01)
- Topo em y = 3,05: por 2 s `E COM 4 CONTAS? QUAL É O ω₁ DO MODO MAIS GRAVE?`, que vira `POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?` (`TransformMatchingStrings`, no H.3).
- Moléculas em y = 0,3: N₂ com átomos em x = −5,0 e −4,0; O₂ em −0,5 e 0,5; CO₂ com O em 3,1 e 5,9 e C em 4,75 (equilíbrio do C em 4,5). Etiquetas `N₂`, `O₂`, `CO₂` em y = −0,5. Selo `AMPLITUDE AMPLIADA` em (6,6, 0,3).
- Antes do H.p1, as três vibram de leve no próprio modo (câmera lenta, ~1 Hz visual).
- H.p1: traço lima senoidal (λ visual 1,0 u, amplitude 0,22 u) entra pela esquerda em y = −1,6 e atravessa até x = 7,6; rótulo `INFRAVERMELHO λ ≈ 4 μm` em (−6,9, −1,15).
- H.p2: ao passar sob o CO₂, ele cresce para o modo assimétrico (setas laranja: C para a direita, os O para a esquerda, em y = 0,85); a onda depois de x = 6,2 sai com amplitude 0,12 u. N₂ e O₂ não mudam.
- Linhas H.1–H.3 centradas em (0, −2,6), uma por vez.

### A1 e H2 (alvos 02, 03)
- **A1:** logo centrada no alto; `FÍSICA II · EP. 13` em (0, 1,55); título em (0, 0,9); `NESTE VÍDEO:` em (−6,6, 0,1); dez etiquetas em duas fileiras de cinco (y = −0,55 e −1,3), que acendem uma fileira no A.2 e outra no A.3; no A.4, as faixas `✓ MHS` · `✓ AMORTECIDAS E FORÇADAS` · `ACOPLADAS` em y = −2,5 (centros x = −5,0; −1,4; 2,2) e a seta GEO de x = 3,9 a 4,8 para `ONDAS MECÂNICAS` apagada em (6,2, −2,5).
- **H2:** cartão x de −6,6 a 6,6, y de −2,8 a 2,6 (alvo 03). No topo, os dois mini-gráficos: x(t) laranja com tangente violeta e `ẋ = dx/dt` (rótulo `UM PONTO: VELOCIDADE`); a mesma curva com a curvatura verde e `ẍ = d²x/dt²` (`DOIS PONTOS: ACELERAÇÃO`). O ponto em cima do x aparece quando a tangente surge. Perguntas ①–④ em y = 0,45; −0,3; −1,05; −1,8 (círculo em x = −5,8, texto a partir de x = −5,3).

### E1 · dois carrinhos e uma mola (alvo 04)
- Valores: m = 0,50 kg; k = 8,0 N/m.
- **Em cima:** trilho em y = 1,4 de x = −7,2 a −0,6, parede em −7,2, carrinho com equilíbrio em x = −4,0 (bloco 0,8 u). Anda por x(t) = A cos 4t, A = 0,4 u (exagerado, com selo).
- **Embaixo:** trilho em y = −0,6, carrinhos com equilíbrio em x = −5,6 e −2,2, mola entre eles, pontinho branco no meio da mola em x = −3,9.
- E1.p1: os dois são afastados 0,3 u e soltos: x₁ = −5,6 − 0,3 cos(5,66t), x₂ = −2,2 + 0,3 cos(5,66t); o pontinho fica parado.
- E1.p2 (junto com E1.7): o par recebe velocidade comum (seta violeta `v_CM` em y = −1,05) e passa a deslizar a 0,15 u/s enquanto oscila; antes de sair da bancada (x > −0,6), corte suave no fim da âncora.

### E2-1 · ler a solução (alvo 05)
- **Bancada3** com piso em y = 1,3, de x = −7,2 a −0,6 (L = 6,6; equilíbrios em −5,0 e −2,8). Deslocamento desenhado 0,25 u por cm.
- Movimento exato: x₁ = 2 cos 4t + cos 8t, x₂ = 2 cos 4t − cos 8t (cm), em 1×, a partir do E2-1.p1.
- **Plano de configuração:** origem **(−5, −1)**, meia-largura 1,25 u, 1,1 u para 3 cm; diagonais turquesa a ±45°; o ponto (x₁, x₂) desenha a trajetória (fecha em 1,571 s).
- E2-1.p2 (junto com E2-1.4): setas das componentes ao longo das diagonais, turquesa `EM FASE 2 cm` (2·0,367 u) e âmbar `OPOSIÇÃO 1 cm`, rótulos em (−3,3, −0,1) e (−3,3, −0,45).

### E2-2 · a energia de cada modo (alvo 06)
- A bancada de cima fica, congelada em t = 0 (3 cm e 1 cm), piso y = 1,4.
- Miniaturas: duas bancadas3 de L = 3,0, piso y = −1,3, com ox = −7,2 e −3,7; rótulos `EM FASE: 2 cm, 2 cm` e `EM OPOSIÇÃO: 1 cm, −1 cm` em y = −0,2.
- Barras brancas de energia (0,4 u de altura para 3,2 mJ) em x = −5,7 e −2,2, base em y = −2,2, rótulo `3,2 mJ` embaixo, nascendo no gatilho de cada modo (E2-2.3, E2-2.4); no E2-2.5 a barra do sistema vira a pilha das duas.
- E2-2.p2 (junto com E2-2.6): a bancada volta a andar (1×) e as miniaturas oscilam cada uma no seu modo (4 e 8 rad/s).

### E3-1 · o empurrão (alvo 07)
- Bancada3 com piso y = 1,3. **Números de desenho** (o exercício é literal): ω₁ = 4 rad/s, ω₂ = 8 rad/s (a bancada do T1), v = 10 cm/s, 0,25 u por cm.
- E3-1.p1: martelinho bate no bloco 2 (seta violeta `v` em y = 2,4); os blocos andam por x₁, x₂ da proposta (E3-1.5, 1.6).
- **Painel x(t):** origem **(−7, −1,4)**, 6 u = 6 s (1 u por s), curvas x₁ (`#F2A65E`) e x₂ (`#B8692E`) nascendo com o cursor junto com os blocos.

### E3-2 · o empurrão nos pêndulos (alvo 08)
- **Pêndulos:** barra do teto em y = 3,0, pivôs em x = −5,2 e −2,6, hastes de 2,2 u (l = 0,50 m), bolas r = 0,25; mola azul-gelo entre as bolas.
- Física exata: x₁ = 1,13 sen 4,43t − 0,34 sen 14,8t, x₂ = 1,13 sen 4,43t + 0,34 sen 14,8t (cm), desenhados a 0,2 u por cm com o selo `DESLOCAMENTO EXAGERADO`.
- E3-2.p1: seta violeta `v` no pêndulo 2.
- **Painel x(t):** origem **(−7, −1,5)**, 6 u = 6 s, 0,5 u por cm, curvas exatas nascendo com o cursor.

### E4-1 · a troca: soma vira produto (alvo 09)
- Pêndulos como no E3-2, hastes 2,0 u; mola fraca fina (κ = 0,20 N/m).
- Física exata: x₁ = 2,5(cos ω₁t + cos ω₂t), x₂ = 2,5(cos ω₁t − cos ω₂t) cm, ω₁ = 4,427, ω₂ = 4,604; solta do repouso com x₁(0) = 5 cm (E4-1.p1). Desenho 0,1 u por cm com selo `DESLOCAMENTO EXAGERADO`.
- **Dois painéis:** x₁ com origem **(−7, −0,75)** e x₂ com origem **(−7, −2,0)**, 40 s em 6 u (0,15 u por s), 0,09 u por cm; envoltórias tracejadas 5|cos(Δωt/2)| e 5|sen(Δωt/2)| nascendo no E4-1.5. Cursor em 1× (40 s cabem na âncora de ~71 s; se a fala acabar antes, o cursor pode ir a 2× com selo `×2`).

### E4-2 · quanto tempo e para onde vai a energia (alvo 10)
- Pêndulos ficam (estado do fim do E4-1 ou do instante ≈ 12 s, com o 2 balançando mais).
- Painéis x₁ e x₂ com origens **(−7, 0)** e **(−7, −1,3)**, 40 s em 4,5 u.
- Chave violeta `π/Δω` em y = −2,0, de t = 0 a 17,7 s.
- Barras E₁ e E₂ em x = −1,7 e −1,1, base y = −2,1, altura 1,8·cos²(Δωt/2) e 1,8·sen²(Δωt/2), andando com o cursor; tracejado GEO `E` na altura cheia (y = −0,3).
- Cartão DADOS do alvo: `E₁ + E₂ ≈ 6,1 mJ  SEMPRE A MESMA SOMA` (≈: com κ pequeno a soma das energias de pêndulo é constante só aproximadamente; a energia da mola fraca fica de fora).
- A coluna tem 8 linhas (a última, `BATIMENTO: f = f₂ − f₁ = 1/35,5 = 0,028 Hz`, é a sublinha do ✓ no alvo).

### E5-1 · os desafinados: modos tortos (alvo 11)
- Pêndulos com hastes 1,7 e 1,85 u (l₁ = 50,0 cm, l₂ = 54,4 cm), marca GEO `+4,4 cm` em x = −2,0.
- Física: RK4 de ẍ₁ = −20,4x₁ + 0,8x₂, ẍ₂ = −18,8x₂ + 0,8x₁ (s⁻²), x₁(0) = A, parados.
- **Plano de configuração:** origem **(−4,6, −1,15)**, meia-largura 1,25; diagonais ±45° tracejadas GEO (as do caso igual); modo LENTO a 67,5° (turquesa) e RÁPIDO a −22,5° (âmbar), nascendo no gatilho do autovetor; arco âmbar `θ` entre −22,5° e 0°.

### E5-2 · só metade passa (alvo 12)
- **Plano:** origem **(−5,2, 0,9)**, com o rastro da trajetória exata (RK4, 40 s) e as componentes (A cos θ ao longo do rápido, A sen θ ao longo do lento).
- **Painel x₂(t):** origem **(−7, −1,4)**, 40 s em 6 u, A = 0,75 u; tracejado `A` e tracejado laranja `0,71 A`.
- Os pêndulos não aparecem nesta âncora (o plano já mostra o movimento); se couber, uma miniatura deles balançando em (−1,8, 1,6) escala 0,5. Opcional.

### E6-1 · duas massas penduradas (alvo 13)
- Teto hachurado em y = 3,0 de x = −5,2 a −2,8; mola, bloco 1 (centro y = 1,3), mola, bloco 2 (centro y = −0,9), em x = −4,0; blocos 0,6 u.
- Tracejados GEO nos equilíbrios e setas `z₁`, `z₂` (para baixo) em x = −2,4.
- E6-1.p1: o sistema oscila numa mistura dos dois modos (z para baixo; K = 16 s⁻²; ω = 2,47 e 6,47 rad/s), 0,3 u por cm.

### E6-2 · a razão áurea (alvo 14)
- Duas colunas de massas penduradas em x = −5,6 (LENTO) e −2,6 (RÁPIDO), teto em y = 3,0, equilíbrios em y = 1,4 e −0,6 (tracejados GEO em 1,65 e −0,35).
- Cada coluna oscila no seu modo: lento (1; Φ) com ω = 2,47 rad/s; rápido (1; −1/Φ) com ω = 6,47 rad/s; amplitude do bloco 1 = 0,3 u (lento) e 0,45 u (rápido).
- Setas de forma: seta laranja clara no bloco 1 e laranja escura no bloco 2, em x = xc + 0,7; os rótulos `1`, `Φ` e `−1/Φ` são **brancos** (são números, não grandezas); rótulos `LENTO` turquesa e `RÁPIDO` âmbar em y = −1,55.
- **Φ maiúsculo branco** em toda a âncora.

### E7-1 · o desafio das 4 contas (alvo 15)
- Selo turquesa `E COM 4 CONTAS? QUAL É O ω DO MODO MAIS GRAVE?` em (−4,0, 3,05).
- **Contas:** paredes em x = −7,0 e −1,0, fio em y = 1,5, contas em x = −5,8; −4,6; −3,4; −2,2 (a = 1,2 u = 0,20 m); `F_T` azul nas duas pontas, setas de ~0,6 u **apontando para fora** (a parede puxa o fio); chave GEO `a` sob a primeira célula; selo `ALTURA AMPLIADA 3×`.
- E7-1.p1: o fio oscila numa mistura dos quatro modos (ω_n = 10 sen(nπ/10)), 1×.

### E7-2 · 3,09 rad/s e o espelho (alvo 16)
- Quatro fios pequenos empilhados (x de −7,0 a −3,2; y = 1,9; 0,75; −0,4; −1,55), cada um no seu modo, 1×, com `n = N` GEO em x = −2,9 e a frequência violeta em x = −2,0 (3,09; 5,88; 8,09; 9,51).
- Nos modos 1 e 3, o segmento do meio fica turquesa (horizontal: `PONTA SOLTA`), com tracejado vertical GEO curto (± 0,45 u) no meio.
- Mini massas penduradas (escala pequena) em x = −0,5: a de **cima**, ao lado do modo 1 (y = 1,9), no modo **lento (1; Φ), em fase, a 3,09 rad/s**; a de **baixo**, ao lado do modo 3 (y = −0,4), no modo **rápido (1; −1/Φ), em oposição, a 8,09 rad/s** (as do E6 × 5/4: é a mesma forma, a mesma razão Φ²).
- Última linha da coluna em sublinha: `A MESMA RAZÃO DO EXERCÍCIO 6: 4Φ/(4/Φ) = Φ²` (o alvo mostra a quebra).

### E8-1 · a corda do piano (alvo 17)
- Cavaletes em x = −7,0 e −1,0 (topo em y = 1,0), corda no 1º harmônico com amplitude 0,35 u em câmera lenta (selo), seta `F_T` azul na ponta direita, chave GEO `0,400 m` em y = 1,65.
- **Régua de harmônicos:** eixo em y = −1,6 de x = −7 a −1 (0 a 10 kHz, 0,6 u por kHz); os 24 traços violeta (f_n = n·408,2 Hz) nascem um a um no E8-1.4; tracejado âmbar `10 kHz` na ponta.

### E8-2 · quantas contas fazem esse fio? (alvo 18)
- Fio de 6 contas em y = 1,6 no modo 1 (1×), rótulo `N = 6: A NOTA CERTA` em (−4,0, 2,65).
- **Painel erro × N:** origem **(−7, −2,5)**, N de 0 a 200 em 6 u, 0 a 3 % em 2 u; grade GEO; tracejado âmbar em 1 %; curvas exatas 100(1 − sen u/u), u = nπ/2(N+1), para n = 1 (laranja claro) e n = 24 (laranja escuro), traçadas da esquerda para a direita; pontos turquesa em N = 6 (0,84 %) e N = 153 (0,996 %).

### E9-1 · pêndulos forçados (alvo 19)
- Pêndulos com hastes 1,8 u. Seta azul `F₀ cos ωt` no pêndulo 2, saindo da bola **para a direita quando cos ωt > 0** (inverte quando cos ωt < 0), comprimento ∝ |cos ωt|; `F₀` azul, `cos` e `t` brancos, `ω` violeta.
- E9-1.p1: os pêndulos andam no estacionário (sem transiente) com ω = 7,0 rad/s (número de desenho, escrito em GEO 14 px `ω = 7 rad/s` no canto do painel): x₁ e x₂ das fórmulas da proposta, 0,1 u por cm.
- **Painel |A|(ω):** origem **(−7, −2,15)**, ω de 0 a 20 rad/s em 6 u, altura 2,0 u (corte no topo de propósito nas ressonâncias); |x₁| e |x₂| exatos; verticais violeta em 4,43 e 14,8; rótulos `|x₁|`, `|x₂|` à direita. Um ponto marca o ω de desenho na curva.

### E9-2 · o pêndulo empurrado que fica parado (alvo 20)
- Pêndulos em ω = 10,94 rad/s: o pêndulo 2 **parado**, o 1 com x₁ = −2,0 cos ωt cm (desenho 0,2 u por cm, selo); seta `F` no 2 (para a **direita** quando cos ωt > 0) e seta azul `κ(x₁ − x₂)` para a **esquerda**, um pouco abaixo, de mesmo comprimento, as duas invertendo juntas (x₁ = −2,0 cos ωt cm, então κ(x₁ − x₂) = −F a todo instante); `PARADO` turquesa à direita da bola 2.
- **Painel |A|(ω):** origem **(−7, −2,8)**, altura 1,6 u; ponto turquesa em ω = 10,94 sobre o zero de |x₂|, rótulo `10,9`; `ABSORVEDOR DINÂMICO DE VIBRAÇÃO` GEO em (−3,9, −3,45).

### E10-1 · o CO₂: três massas, duas ligações (alvo 21)
- Molécula em y = 1,4: O em x = −6,0 e −2,0 (r = 0,42), C em −4,0 (r = 0,34); `k` azul-gelo sobre as ligações; tracejados nos equilíbrios e setas `x₁`, `x₂`, `x₃` em y = 0,75; chaves laranja `u` e `w` em y = −0,1.
- E10-1.p1: a molécula vibra numa mistura dos dois modos, câmera lenta (~1 Hz visual), selos `CÂMERA LENTA` e `AMPLITUDE AMPLIADA`.

### E10-2 · a razão das frequências (alvo 22)
- Três moléculas pequenas (O em −6,0 e −2,6; C em −4,3) em y = 1,6; 0; −1,6, rótulos `SIMÉTRICO`, `ASSIMÉTRICO`, `TRANSLAÇÃO ω = 0` 0,55 u abaixo; cada uma no seu modo (simétrico e assimétrico na razão real 1 : 1,91, câmera lenta; translação deslizando e voltando ao centro no fim da âncora).
- Setas de forma: simétrico (−0,35; 0; +0,35), assimétrico (+0,3; −0,8; +0,3) com `8/3` laranja em (−4,7, 0,78), translação (0,5; 0,5; 0,5).
- **Cartão MEDIDO (THz):** x de −1,75 a −0,15, y de −3,55 a −1,8; barras violeta 40,2 e 70,4 (alturas 0,6 e 1,05 u) nascendo no E10-2.4.

### E10-3 · por que o CO₂ segura o infravermelho (alvo 23)
- N₂ em (−6,6; −5,6, y = 2,0) `N₂: SEM DIPOLO`; CO₂ simétrico em (−3,9; −2,9; −1,9, y = 2,0) com sinais `−`, `+`, `−` e ponto turquesa (centro das cargas negativas) que **não se move**, `SIMÉTRICO: NÃO`.
- CO₂ assimétrico com equilíbrio em x = −6,5; −5,4; −4,3, y = 0,1 (o alvo congela o C deslocado para −5,2): o ponto turquesa das cargas negativas oscila em relação ao C e a seta turquesa mostra o dipolo; `ASSIMÉTRICO: DIPOLO · 4,26 μm`.
- Dobra: O em (−3,2, −0,05) e (−1,4, −0,05), **C no vértice** (−2,3, 0,3), ligações retas presas aos átomos, sinais `−`, `+`, `−`; o C sobe enquanto os O descem (setas laranja), com o CM fixo; `DOBRA · 15 μm`.
- Onda lima em y = −1,7, de x = −7,6 a −0,5, atravessando; ao passar pelo assimétrico e pela dobra, eles crescem (ressonância); o N₂ e o simétrico não mudam.

### S1 e S2 (alvos 24, 25)
- **S1:** o cartão da receita volta (x de −6,6 a 6,6, y de −1,4 a 2,6), dicionário do ponto em (−6,1, 2,0); ao lado de cada passo, à direita (x = 6,3, alinhado à direita), as etiquetas turquesa `EXERCÍCIOS 6 E 10` · `5, 6 E 7` · `3 E 4` · `5 E 10 (⚠)` acendendo uma a uma no S1.2, quando a voz cita cada uma; no S1.3 as três faixas (y = −2,5) ganham ✓ e a seta aponta para `ONDAS MECÂNICAS` (agora branco).
- **S2:** `self.clear()`; `PRÓXIMO MÓDULO · ONDAS MECÂNICAS` turquesa em (0, 3,05); fio de 47 contas de x = −6,5 a 6,5 em y = 1,0, primeiro no modo 1; no S2.1 uma conta perto da ponta esquerda (j ≈ 14) é puxada e solta, e o pulso anda pela EDO da cadeia (seta violeta acompanhando); `QUAL EXERCÍCIO FOI O MAIS DIFÍCIL?` em (0, −1,0) e `CONTA NOS COMENTÁRIOS` em (0, −1,7) no S2.2; logo e `INSCREVA-SE` no S2.3. Nunca escrever "próximo vídeo".

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Origem(s) / posição |
|---|---|
| E1 | par de carrinhos em y = −0,6 com equilíbrios −5,6/−2,2 |
| E2-1 | plano em (−5, −1) (igual); bancada em y = 1,3 |
| E2-2 | miniaturas em y = −1,3 (a proposta dizia −1,2) |
| E3-1 | painel em **(−7, −1,4)** (a proposta dizia (−7, −1,6)) |
| E3-2 | painel em (−7, −1,5) |
| E4-1 | painéis em (−7, −0,75) e (−7, −2,0) |
| E4-2 | painéis em (−7, 0) e (−7, −1,3); barras E₁/E₂ ao lado |
| E5-1 | plano em (−4,6, −1,15) |
| E5-2 | plano em (−5,2, 0,9); painel x₂ em (−7, −1,4) |
| E8-2 | painel em (−7, −2,5) |
| E9-1 | painel em (−7, −2,15) |
| E9-2 | painel em (−7, −2,8) |

**Outras divergências**
1. **Textos encurtados nos alvos** (vale a proposta, com sublinha quando não couber): E1.5 (cadeia de ü), E2-1.2 (sublinha de ẋ₂), E2-1.8 (o alvo mostra só `SUBSTITUI: (−16 + 16) cos 4t + (−32 + 8 + 24) cos 8t = 0`; na tela vai a linha inteira da proposta em duas sublinhas), E3-1.2 e E3-1.4 (sublinhas), E10-2.2 (o alvo tirou `O JUNTOS, C CONTRA:`; volte com sublinha).
2. **Sublinhas extras dos alvos** (mesmo gatilho): E4-2 (`BATIMENTO: …`), E7-2 (`A MESMA RAZÃO DO EXERCÍCIO 6 …`), E9-1 (as equações de m ẍ₁ e m ẍ₂ em duas linhas).
3. **Números de desenho que não vão para a tela como dado:** ω₁ = 4 e ω₂ = 8 rad/s no E3-1; ω = 7 rad/s no E9-1 (com rótulo GEO).
4. **Pergunta do E7-1:** no selo, `ω` sem subscrito (no H1 o topo mantém `ω₁`).
5. **Selos de escala** (H1, E1, E3-2, E4, E9-2, E10, E8-1): honestos, GEO 14 px.
6. **E6-2 não tem plano de configuração:** a proposta não pede, o alvo não mostra; a ortogonalidade fica na última linha da coluna.
7. **Âncoras sem cartão DADOS** (é de propósito, os dados vêm da âncora anterior, que continua na memória do aluno): E8-2, E9-2, E10-2 e E10-3. Nelas o cartão do par sai com `FadeOut` na troca de âncora.
8. **E4-1 → E4-2:** os pêndulos ficam; os dois painéis do E4-1 (origens (−7, −0,75) e (−7, −2,0)) deslizam para (−7, 0) e (−7, −1,3) e reescalam para 40 s em 4,5 u (`Transform` dos eixos e das curvas, 1 s), e só então chegam as barras e a chave `π/Δω`.
9. **Altura da coluna:** no E7-1.5 o `det` vai como **matriz 4×4 de verdade** (`\begin{vmatrix}`), que ocupa a altura de duas linhas; com E7-1.6 em sublinha, o bloco passa de 8 alturas e aplica-se a regra de rolagem (o alvo 15 usa a forma em linha só para caber). No E10-1, E10-1.1 e E10-1.4 vão quebradas em duas sublinhas cada (mesmo gatilho): 8 sublinhas, cabem sem rolar (alvo 21).
10. **E9-2:** linha nova `x₁ = −0,020 cos ωt (m)  O PÊNDULO 1 OSCILA EM OPOSIÇÃO À FORÇA`, sublinha do E9-2.3 (mesmo gatilho).

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | depois do H.p2, pergunta já transformada, H.2 na tela |
| 02 | A1 | as 10 etiquetas, as faixas e a seta |
| 03 | H2 | dicionário do ponto e os quatro passos |
| 04–23 | E1 a E10-3 | última linha da âncora (alvos com rolagem: estado final da rolagem) |
| 24 | S1 | todas as etiquetas e as faixas com ✓ |
| 25 | S2 | pulso a ~1/3 do fio, cartão e logo |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Regra geral: **conta inteira na caneta**, nenhum degrau fundido. Degraus que pedem atenção:
- **E1.5:** `ü = ẍ₂ − ẍ₁ = −(k/m)u − (k/m)u = −(2k/m)u`, os dois termos antes da soma; **E1.6:** `√(2·8,0/0,50) = √32` antes de `5,66`.
- **E2-1.2 → 1.3:** a derivada termo a termo (o 4 e o 8 descendo) antes de ẋ₁(0); ẍ₁ com 32 e 64 escritos. É o reforço da notação do ponto (pedido do Kaio): `ẋ₁ = dx₁/dt` escrito por extenso uma vez.
- **E2-1.7:** `0,50·64 = 8,0 + 2κ` antes de isolar κ; **E2-2.2:** os três termos de energia com os números antes da soma.
- **E3-1.3:** `(0 + v)/2` e `(0 − v)/2` escritos; **E3-1.4:** a sublinha da derivada `q̇₁ = (v/2ω₁)·ω₁ cos ω₁t`.
- **E3-2:** `k_g = mg/l = 0,25·9,8/0,50` antes de `4,9 N/m`; `19,6 + 2·25/0,25` antes de 219,6.
- **E4-1:** a identidade `cos a + cos b = 2 cos((a+b)/2) cos((a−b)/2)` escrita antes de aplicar; o sinal de x₂ (seno ímpar) num degrau visível.
- **E4-2:** `π/0,177` antes de 17,7 s; `√(1 + 2κ/mω₁²) ≈ 1 + κ/mω₁²` como degrau próprio.
- **E5-1:** as duas equações de amplitude, depois o det aberto, depois `19,6 ± √(0,64 + 0,64)`.
- **E6-1:** `β = (2 − s)α ⇒ α = (1 − s)(2 − s)α ⇒ s² − 3s + 1 = 0` em três degraus (glyph map no cancelamento de α).
- **E6-2:** `0,382 = 1/Φ²` e `2,618 = Φ²` antes das frequências; o produto da matriz `[2 −1; −1 1](1; Φ) = (2 − Φ; Φ − 1) = (1/Φ²)(1; Φ)` em matriz de verdade (MathTex com colchetes).
- **E7-1:** o det 4×4 como matriz; `D₄ = cD₃ − D₂` antes dos D's; `c(c³ − 2c) − (c² − 1)` antes de `c⁴ − 3c² + 1`.
- **E7-2:** `c² = (3 ± √5)/2` e `2 − Φ = 0,382 = 1/Φ²` antes de `ω₁ = ω₀/Φ`.
- **E8-1:** `3,00 g/0,400 m = 7,50 g/m = 0,00750 kg/m` (a unidade convertida num degrau); `√106 667` antes de 327; `10 000/408 = 24,5` antes de 24.
- **E8-2:** `sen u ≈ u − u³/6` antes do erro; `π²/0,24` antes de 6,41.
- **E9-1:** as duas equações de q antes das soluções; x₁ e x₂ montados de q₁ ± q₂ (glyph map).
- **E9-2:** `(19,6 + 219,6)/2` antes de 119,6; x₁ com `200/[(−100)(100)]` antes de −0,020 m, e a sublinha `x₁ = −0,020 cos ωt (m)`.
- **E10-1:** ü e ẅ montados de ẍ₂ − ẍ₁ e ẍ₃ − ẍ₂ (sublinhas se precisar), depois soma e diferença.
- **E10-2:** `√(1 + 2·16/12) = √(11/3)` antes de 1,91; `70,4/40,2` antes de 1,75; `ω₁ = 2π f₁ ⇒ k = M ω₁² = M(2π f₁)²` antes de ≈ 1,7 kN/m (M = 16 u = 2,66·10⁻²⁶ kg; f₁ = 40,2 THz).
- **E10-3:** `λ = c/f = 3,00·10⁸/(7,04·10¹³)` antes de 4,26 μm.

**Ferramentas e cores:**
- `TransformByGlyphMap` nos cancelamentos e montagens citados; todo o resto na caneta (glifo a glifo, traço finíssimo).
- Termos com origem no desenho voam (`TransformFromCopy`):
  - `x₁(0) = 3`, `x₂(0) = 1` do cartão DADOS (E2-1.1);
  - `ω₁`, `ω₂` das leituras dos cossenos (E2-1.6/1.7);
  - `θ = 22,5°` do arco do plano (E5-2);
  - `8/3` da seta do C (E10-2.2);
  - `70,4` e `40,2` das barras do cartão MEDIDO (E10-2.4).
- "sen" na tela, nunca "sin". ✓ turquesa no começo da linha que fecha cada exercício; ⚠ âmbar no E5-2.4 e no E10-2.4. Moldura turquesa fina só nos resultados finais (como nos alvos).
- **Cores:** x₁, z₁, q₁, `#F2A65E`; x₂, z₂, q₂, `#B8692E`; x, u, w, A, y_j laranja `#D2823A`; v, ω, Δω, ω̄, f, T violeta `#9C8CFF`; a, g verde `#3FE08B`; F, F₀, F_T azul `#5AA2FF`; k, κ, k_g e as matrizes azul-gelo `#9CC7FF`; m, M, μ rosa `#FF7EB6`; θ âmbar `#FFC24D`; λ e o infravermelho lima `#B4F05A`; Φ, c, s, det, números brancos; l, L, a GEO; ✓ e molduras turquesa `#2EE6D0`.

## 6. QA (rode `qa85.py`, `qa_emendas85.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II. Retícula em x = 960 ± 120n px, erro ≤ 1 px. Origens conforme §4/§4.1 (`grade_v1.txt`). Nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 159 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`; "junto com" não conta). `gatilhos_v1.txt` com o tempo estimado (3 p/s). Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada âncora). **Pareamentos:** H1: negrito 1 = H.p1 + H.1, negrito 2 = H.p2 + H.2, negrito 3 = H.3 (troca da pergunta do topo); E1: o E1.p2 tem negrito próprio; E5-1: a sublinha E5-1.5b tem negrito próprio. Sublinhas sem negrito próprio (E9-2.3b, E10-1.1b/1.4b, E4-2 `BATIMENTO`) disparam com a linha-mãe |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho. `FLASH POR QUADRO` = 0. Nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`), ± 1 % | E1: ω = 4,0 e 5,66 rad/s, meio da mola parado; E2: x(0) = (3; 1) cm e trajetória fechando em 1,571 s; E3-1: ẋ₁(0) = 0; E3-2: ω = 4,43 e 14,8 rad/s, amplitudes 1,13 e 0,34 cm; E4: 1º zero de x₁ em 17,7 s; E5: |x₂|máx = 0,707 A, energia máx do 2 = 0,50 E, em 12,3 s; E6: ω = 2,47 e 6,47 rad/s, formas (1; 1,618) e (1; −0,618); E7: ω_n = 3,09; 5,88; 8,09; 9,51; E8: f₁ = 408 Hz e 24 traços; erro 0,84 % em N = 6 e 0,996 % em N = 153; E9: picos em 4,43 e 14,8, zero de x₂ em 10,94 rad/s, x₁ = −2,0 cm lá; E10: ω₂/ω₁ = 1,915, C do assimétrico = −8/3 do O |
| 6 | Gráficos | curvas exatas (fórmulas do §4); nenhuma curva cortada na borda (só |A|(ω) no topo, de propósito) |
| 7 | Movimento (`tela_parada_v1.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA); % de tela parada **≤ 25 %**; curva nunca pronta no 1º quadro |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PE1–PE4, PS; duração total no `montagem_v1.txt` |
| 9 | Three.js | primitivas do §3; alinhamento ≤ 2 px; custo por quadro registrado; sem sombra/brilho/reflexo; nenhuma câmera em movimento |
| 10 | Selos honestos | `CÂMERA LENTA` / `AMPLITUDE AMPLIADA` / `DESLOCAMENTO EXAGERADO` onde o §4 manda; nenhum livro na tela; nenhum selo de nível; nenhum "próximo vídeo" |
| 11 | Cores | paleta do §5; Φ maiúsculo branco; "sen" na tela |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos, unidades e etiquetas ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 13 | Alvos | 25 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte e traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada":
- arquivos alterados;
- verificações e renders, com o resultado de cada portão;
- caminhos do preview, da prancha e dos relatórios;
- tempo de render por lote;
- limitações reais.

**No lugar do "Teste do arsenal":**
- as primitivas Three.js (nada portado do arsenal), a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou;
- `git status --short` do início e do fim;
- se o padrão da Física II já estava no repositório ou veio da `referencia/`;
- o que você melhorou em relação aos alvos (§0.3).

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`, câmera em perspectiva ou em movimento.
- Animar corpo com fórmula aproximada quando o §4 dá a exata (em especial a troca do E4 e os desafinados do E5: solução exata ou RK4, nunca uma envoltória "de enfeite").
- Livro, selo de nível, "próximo vídeo" ou citação de vídeo que não está no ar; erros do gabarito de livro na tela.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática (em linha mista, o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; ξ ou η (o CO₂ usa u e w); φ minúsculo para a razão áurea; reescrever a fala.

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 25 comparações estiverem na prancha.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
