# HANDOFF v2 · yt_0081 · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas · PREVIEW (rodada 2)

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22e1_handoff_v2_completo.zip`.
>
> **Fase aberta: preview silencioso 960×540 / 15 fps, rodada 2.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push.
> - A narração continua a **v1.1** (`referencia/fisica2_22e1_narracao_v1_1.md`, igual à fala da proposta v1.1 §(b)). Aqui ela só marca gatilhos e tempos. A voz vem no HANDOFF FINAL, depois que o preview v2 for aprovado e a narração refinada.
> - Única exceção: stills nativos 1920×1080, só para o QA (§6).
>
> **Por que há uma v2:** o preview v1 passou nos 13 portões por script, mas a avaliação quadro a quadro reprovou o desenho. Resumo (lista completa em §0.4):
> - cerca de metade dos gráficos fora do cruzamento da grade (E5, E9, E10, E11) e quatro escalas diferentes de eixo (100, 187,5, 144 e 200 px por unidade);
> - aparatos pequenos e finos, com **dois** estilos de mola;
> - rótulos riscados por curva (E5-2, E8-2, E6-1, E12-2) e cor errada no E11-1 (F, x e v todos laranja);
> - curva pronta antes da conta que a descreve (E4-2, E12-1);
> - coluna da direita parada em 56,6 % dos quadros (30 trechos ≥ 10 s) e esquerda em 24,5 %.
> - **Os 28 alvos foram refeitos (`referencia/quadros_alvo_v2/`).** Física, matemática, gatilhos e fala **não mudaram** (115/115).
>
> **Números:** `yt_0081` · **FÍSICA II · EP. 09**. Vizinhos: 2.2-T1 = yt_0078 · EP. 06, T2 = yt_0079 · EP. 07, T3 = yt_0080 · EP. 08.
>
> **Duração:** ≈ **33:05** de fala (5.956 palavras a 3 palavras/s, 197 gatilhos, 28 âncoras). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
>
> **3D:** nenhuma cena com câmera. Os aparatos ficam numa **camada Three.js ortográfica por quadro** (§3); gráficos, setas, rótulos e contas são Manim, por cima.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short`, guarde a saída para o relatório e preserve tudo o que existe.
2. Procure `videos_longos/yt_0081_*`:
   - se não existe, crie `videos_longos/yt_0081_exercicios_amortecidas_forcadas/` (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
   - se tem o preview v1 desta produção (`renders/v1/`), **não o apague**: a v2 re-renderiza tudo em `renders/v2/` com as correções do §0.4 e do §4, reaproveitando `k81.py`, `threejs/` e `cena.py`;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `referencia/` da unidade só o que faltar.
4. **Padrão da Física II:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir, use o que está lá.
   - Se não existir, **não crie nada global**: use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit:** parta do kit do **yt_0077** (2.1-E1, o integrador anterior: esquema à esquerda, cartão DADOS, coluna em x = 0,6, ✓/⚠, camada Three.js ortográfica por quadro, montagem e QA).
   - Dos T do módulo, traga só o necessário: amortecedor (pistão e cilindro) e painéis com cursor do yt_0078/yt_0079; painel de potência do yt_0080.
   - Se algum ainda não tiver preview aprovado, use o mais avançado e anote.
   - Para o laço Three.js, use também `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/`.
   - **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. **`AGENTS.md`:** ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. **`referencia/fisica2_22e1_exercicios_integradores_proposta_v1_1.md` §(b):** âncoras, **fala v1.1**, **Tela**, **Coluna** e **Palco**.
   - Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto.
   - Palco marcado "(junto com X)" não é gatilho próprio: dispara com a linha X.
   - No H1, A1, H2, S1 e S2, os negritos disparam textos e cartões.
3. **`referencia/quadros_alvo_v2/`:** **posição, tamanho e cor.** São 28 jpg 1920×1080, mais `00_folha_contato_v2.jpg` e o gerador `qa22e1_v2.py` + `base22e1.py` + `eqs22e1.json` (matplotlib em unidades do Manim; curvas pelas fórmulas exatas; `python3 qa22e1_v2.py saida` regera tudo e imprime `LARGAS`, `ROLAGEM` e `FORA DA RETÍCULA`).
   - Nos alvos, os aparatos estão em 2D. No vídeo eles vêm da camada Three.js nas mesmas posições.
   - Se a proposta e o `qa22e1_v2.py` divergirem numa posição, **vale o `qa22e1_v2.py`** (§4).
   - Fontes e traço são os do Manim (Space Grotesk; MathTex).
   - Nos alvos, quando um expoente tem uma grandeza colorida, ele aparece inteiro numa cor só (limite do matplotlib). No vídeo, **cada símbolo leva a sua cor**: em `e^{−γt}`, só γ é HEAT; em `e^{−t/τ}`, só τ é violeta.
4. **Proposta §(c): matemática**, conferida em `referencia/verificacao/verifica_22e1.py` → `saida.txt` (sympy + scipy, **115/115**).
5. **`referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`:** padrão da série (fundo, paleta, cabeçalho, voz, 3D).
6. **Este handoff:** implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v1.1 (= proposta §(b)) |
| Aparência e posição | alvos v2 (`qa22e1_v2.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0081_exercicios_amortecidas_forcadas/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem. Cada lote só começa quando o anterior passou no QA do §6.

   | Ordem | Lote | Âncoras | Alvos | Observação |
   |---|---|---|---|---|
   | 1 | **`P3D`** | camada Three.js ortográfica | — | Primitivas, materiais, render por quadro com alfa e `timeline.json`. Os lotes seguintes dependem dela. |
   | 2 | **`PE1`** | E1-1 a E3-2 | 04–08 | Calibra fundo, caneta, coluna em x = 0,6, cartão DADOS, bancada viva, painéis com cursor. |
   | 3 | **`PE2`** | E4-1 a E6-2 | 09–14 | |
   | 4 | **`PE3`** | E7-1 a E9-2 | 15–20 | |
   | 5 | **`PE4`** | E10-1 a E12-2 | 21–26 | |
   | 6 | **`PH`**, **`PA`**, **`PS`** | H1; A1 e H2; S1 e S2 | 01–03, 27, 28 | Nessa ordem. |
   | 7 | montagem | — | — | `montar.py`, `qa_emendas81.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px). |

   - **Ordem montada:** PH, PA, PE1, PE2, PE3, PE4, PS.
   - **Lote reprovado:** corrija só esse lote.
   - **Bloqueio real:** não simule evidência; entregue o parcial verificável e diga o que falta.
   - Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada** (meta de tela parada ≤ 20 %; **nenhum** trecho ≥ 8 s sem pixel mudando).
   - **Aparato vivo:** todo corpo na tela anda pela solução exata do exercício (fórmulas do §4) ou pela EDO integrada (RK4, passo ≤ 1/240 s), em 1×, salvo onde o §4 manda câmera lenta (diapasões, gotinha).
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t, junto com o corpo quando ele está na tela. Curvas em ω, u ou f são traçadas da esquerda para a direita, no gatilho que as cria. A curva **nunca** está pronta no 1º quadro da âncora.
   - **Palco novo no 1º gatilho de cada âncora**, com o primeiro gesto escrito no §4.
   - **Emendas sem sobreposição:** o que sai, sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua entre as duas âncoras do mesmo exercício (painel, esquema) fica parado no mesmo lugar e não pisca.
   - **Cada âncora limpa a coluna:** as linhas da anterior saem juntas, sem flash.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, equilíbrios e centros caem nos cruzamentos inteiros do §4 (1 u = 120 px). Nada abaixo de y = −3,6 u.
   - Texto ≥ 18 px a 1080p; eixos, unidades e etiquetas ≥ 14 px.
   - Nunca encolha por escala: linha que passaria de x = 7,6 u quebra em sublinha com o mesmo gatilho (§4.3).

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. O pedido é que você use essa liberdade para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** diapasões e caixas de ressonância, bancadas (mola, bloco, pistão, cilindro, líquido), mão estilizada, cubo no recipiente com o mel, gotinha, piso com atrito, prédio, pêndulos. Redesenhe com mais capricho: proporções, espessuras, cantos, detalhes de construção, profundidade sutil por tom (não por sombra).
- **Gráficos:** espessura e suavidade das curvas, preenchimentos, eixos, marcas, cursores.
- **Animação:** easing, ritmo dos cursores, entrada e saída dos palcos, a troca de pergunta do H1, as etiquetas do A1 e do S1.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, desde que nada se sobreponha.

O que **não** muda com essa liberdade:
- a física e os números (soluções, EDOs, valores do §4);
- as origens do §4.1 na retícula e a coluna em x = 0,6;
- a paleta das grandezas e a ordem dos gatilhos;
- a conta inteira na caneta e a lista do §8.

Liberdade de acabamento não é licença para efeito novo: nada de brilho, partícula, sombra projetada, reflexo, pulso ou câmera passeando. Registre no relatório o que você melhorou em relação aos alvos.

### 0.4 Correções transversais da v2 (leia antes dos lotes)
Origem: `referencia/fisica2_22e1_avaliacao_preview_v1.md` (no zip, para consulta; o que importa está resumido aqui).
1. **Retícula de verdade.** Todo gráfico tem origem e marcas em cruzamentos inteiros (§4). Os eixos usam as escalas do §4 (u por s, por m, por Hz). Corpos têm centro em cruzamento. Medição: `grade_v2.txt` lista cada origem/centro/marca com o desvio em px (≤ 1 px); corpo que se move só é checado no instante `self.marca`.
2. **Aparatos grandes e uma mola só.** Bloco 1 × 1 u; mola em **bobina** em todo o vídeo. Bancada padrão do §4. Nada abaixo de y = −3,6 u.
3. **Nada riscado.** Rótulo, legenda e marca nunca tocam curva, seta ou outro rótulo (bounding boxes medidos em `tamanhos_v2.txt`, folga ≥ 0,1 u).
4. **Cor por grandeza e por curva** (§4 e portão 11). No E11-1: F azul, x laranja, v violeta.
5. **A curva nunca vem antes da conta.** Em E4-2 e E12-1 a curva nasce no gatilho da linha que a descreve; em toda âncora ela é traçada por um cursor t junto com o corpo.
6. **Caneta no ritmo da fala.** A duração da escrita de cada linha acompanha o tempo estimado da fala daquele gatilho (3 p/s): a linha termina quando a voz termina a ideia, nem antes (linha pronta esperando) nem depois. `pena_ordem_v2.txt` registra início, fim e duração prevista de cada linha.
7. **Direita e esquerda vivas.** A coluna não fica ≥ 8 s sem mudar: a escrita da linha seguinte começa no gatilho dela. Quando há uma pausa longa entre gatilhos (explicações de conversa), o aparato **refaz o movimento físico** (mesma solução, cursor percorrendo de novo a curva já desenhada); isto não é efeito novo, é a física em loop. Proibido: brilho, pulso, respiração de rótulo.
8. **Rolagem por grupo de equação** (§4, regras do desenho v2).
9. **Nada novo na tela além do §4.** Esta rodada é desenho e ritmo, não conteúdo.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 33–36 min, 960×540, 15 fps) | `renders/v2/yt_0081_preview_v2_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Camada Three.js + `timeline.json` | `threejs/` e `renders/v2/aparatos/` |
| QA (§6) | `renders/v2/qa/` |
| Comparação com os 28 alvos (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v2/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v2/qa/emendas_v2.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v2.txt` + `montagem_v2.txt` |
| Relatórios | `tamanhos_v2.txt`, `gatilhos_v2.txt`, `grade_v2.txt`, `pena_ordem_v2.txt`, `dinamica_v2.txt`, `tela_parada_v2.txt`, `alinhamento3d_v2.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0081_exercicios_amortecidas_forcadas/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k81.py                   (kit: coluna, cartão DADOS, ✓/⚠, moldura, painel com cursor, bancada 2D/3D com amortecedor,
                            soluções exatas e RK4, camada Three.js por quadro, caneta)
  cena.py                  (PH, PA, PE1…PE4, PS)
  threejs/                 (cena.html dos aparatos, render por quadro com alfa, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa81.py · qa_emendas81.py · qa_montagem.py · still.sh · compara.py
  renders/v2/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 09**
# EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.2 Oscilações amortecidas e forçadas
modulo: 2.2-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 4, problemas 1–13; Sears vol. 2 cap. 13, 13.59–13.63, Testes 13.7–13.8, Q13.19; Feynman vol. 1 §23-2, §24-1 (consulta). Livros só na descrição, nunca na tela nem na fala.
3d_threejs: camada ortográfica por quadro dos aparatos (diapasões, bancadas, cubo no mel, mão e mola, gotinha, piso, pêndulos acoplados); nenhuma cena com câmera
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
  | `diapasao` | caixa de madeira `#3A2A1C` com borda `#C9A27A` e boca escura num lado; haste e dois braços de aço claro `#C9D3E0`; `clipe` opcional no braço direito |
  | `bancada` | parede, piso, mola helicoidal aço `#7A8696`, bloco `#2A3442` com aresta rosa `#FF7EB6`; `amortecedor` opcional (haste, pistão, cilindro, líquido com cor e opacidade dados) |
  | `piso_atrito` | piso com hachura fina |
  | `recipiente` | paredes de vidro finas, fluido MEL `#C97A2B` a 35 %, teto hachurado, mola vertical, cubo de aço `#55606E` com aresta rosa |
  | `mao` | contorno GEO simples, sem detalhe anatômico; mola vertical e bloco |
  | `gota` | esfera azul-clara `#8FD3FF`, sem brilho |
  | `predio` | dois blocos `#1A2A3A` com borda GEO |
  | `pendulos_acoplados` | barra, duas hastes, duas bolas, mola azul-gelo `#9CC7FF` ligando as hastes |
- **Render:** PNG por quadro com alfa, 960×540 (preview) e 1920×1080 (stills). Grave o custo por quadro.
- **`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) dos pontos onde o Manim prende setas e rótulos: centro do bloco, ponta da mola, centro da gota, centro do cubo, mão, braço do diapasão.
  - Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v2.txt`).
  - As posições vêm das mesmas funções do §4 que traçam os gráficos (uma fonte só).
- **Fallback:** se uma primitiva travar o laço, desenhe-a em 2D no Manim com o mesmo desenho e anote no relatório. Não pare o vídeo por isso.


## 4. Gestos de tela (por âncora)

A Tela de cada âncora está na proposta §(b). Abaixo, só o que muda a implementação: posições, escalas e a física de cada aparato. Valores do cartão DADOS e linhas da coluna: proposta §(b) (e as listas `col(...)` de `eqs22e1.json`, que trazem o ponto exato de cada quebra de sublinha).

**Regras do desenho v2 (valem para todas as âncoras; vieram da avaliação do preview v1)**
- **Retícula:** 1 u = 120 px = uma célula da grade do fundo. Origem de todo gráfico, centro de todo corpo e as marcas dos eixos caem em **cruzamentos inteiros**. Escala de gráfico: o número de unidades por segundo (ou por m, por Hz) é dado em cada âncora; nenhum gráfico usa escala em px quebrada.
- **Aparato:** nunca menor que 1 célula. Bloco = 1,0 × 1,0 u com **centro** em cruzamento. **Uma só mola em todo o vídeo:** bobina (hélice vista de lado, 0,25 u de haste em cada ponta, raio 0,28 u na bancada, 0,2 u na vertical do cubo, 0,26 u na da mão). Nada de zigue-zague.
- **Bancada padrão** (`banc` no gerador): parede em x = −7, piso em y = centro − 0,5 com hachura, bloco de centro (−4, cy), amortecedor de 2 u (cilindro de x = −2,5 a −0,5, êmbolo, óleo) com parede direita em x = −0,5.
- **Nenhum rótulo toca curva, seta ou outro rótulo.** Legenda de curvas = coluna de traços coloridos + texto, num canto livre do painel (`legenda` do gerador). Rótulo de ponto notável fica ao lado do ponto, nunca sobre a curva.
- **Cor por curva, sem exceção:** F azul, x/z/u/A laranja, v violeta, P ciano. Duas curvas da mesma grandeza usam laranja `#F2A65E` (clara) e `#B8692E` (escura); nunca todas iguais.
- **Eixos:** setas finas; marcas de tempo ou frequência em traços curtos **sobre o eixo** e rótulos numa linha abaixo (pontilhado fino GEO ligando marca e rótulo quando a distância passa de 0,8 u).
- **Selo** de câmera lenta/escala: em (−2,5; 3,25) em GEO 13 px, em todas as âncoras que têm selo (exceções nas âncoras abaixo).
- **Rolagem da coluna por grupo de equação** (não por linha): a coluna comporta 8 linhas; ao passar de 8, sobe o **grupo** inteiro mais antigo (grupo = uma linha que não começa com `\qquad`/`\ \ ` mais as suas sublinhas). Estado final mostrado nos alvos (total de linhas → 1ª linha visível): alvo 16 (11 → 5ª), 17 (10 → 4ª), 19 (11 → 4ª), 23 (9 → 2ª), 24 (10 → 3ª), 26 (12 → 6ª). Conferir com `python3 qa22e1_v2.py out_v2` (linha `ROLAGEM: (alvo, total, índice da 1ª visível, base 0)`).
- **Contador de sublinhas:** continua como na v1 (§4.3): a sublinha segue o mesmo gatilho e desce 0,75 u.

### H1 · gancho (alvo 01 = segunda rodada, depois do H.3)
- Pergunta no topo em (0; 3,3), 28 px branco: `QUANTAS IDAS E VOLTAS…` vira `POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?` (`TransformMatchingStrings`, no H.3). Texto novo, nada abaixo de y = −3,6.
- Diapasões em **x = −4 e +4**, escala 0,9, caixa de base em y = −0,5 (2 × 0,7 u × 0,9), bocas viradas uma para a outra. Etiquetas `440 Hz` / `439 Hz` sob as caixas, 15 px.
- Mini-painéis de amplitude, origens **(−5, −3)** e **(3, −3)**, eixo 2,6 × 1,3 u, 1 u por s, altura cheia 1,0 u por A₀; curvas laranja nascendo com o tempo.
- **Rodada 1 (H.p1):** esquerda A = e^{−t/3,5}; direita A = 1 − e^{−t/0,8}. O braço balança em câmera lenta com a amplitude da envoltória (~2 Hz visual). Dois grupos de arcos finos saem da boca da caixa da esquerda (em (−2,9; −0,1) e acima do braço).
- **Rodada 2 (H.p2):** clipe no braço direito do diapasão da direita (retângulo GEO 0,24 × 0,34 u, a 1,3 u acima do topo da caixa); à direita A = 0,215·(1 − e^{−t/0,8}); tracejado `1ª RODADA` (laranja-claro) de x = 3 a 5,4 em y = −2, rótulo em (5,5; −2); `21,5 %` laranja em (5,5; −2,6).
- Frase-ponte `COM UM CLIPE: 439 Hz` (âmbar, 24 px) em (0; 1,0) na rodada 2.
- **Selo** `CÂMERA LENTA` (GEO 13 px) em (0; −1,5), enquanto os braços balançam (entre os diapasões, livre de ondas e painéis).

### A1 e H2
- **A1:**
  - logo centrada no alto (4,0 u de largura, base em y = 2,55); `FÍSICA II · EP. 09` turquesa 18 px em (0; 2,1); título 30 px branco em (0; 1,4); `NESTE VÍDEO:` 18 px apagado em (0; 0,75);
  - três fileiras de etiquetas **com larguras inteiras e bordas em cruzamentos**, centradas, em y = 0 (OITO CICLOS, O RATO, TRÊS VEZES O ATRITO, Q = 10, O TRANCO CRÍTICO), y = −1 (A GOTINHA, O CUBO NO FLUIDO, ATRITO SECO, A MÃO QUE SACODE) e y = −2 (O EMPURRÃO QUE SE APAGA, QUEM PAGA A CONTA, OS DIAPASÕES), que acendem uma a uma no A.2 e no A.3 (largura de cada etiqueta = ⌈0,125·nº de letras + 0,45⌉ u, mínimo 1 u; altura 0,5 u; 13 px);
  - seta GEO em y = −3, de x = −6 a 6, no A.4.
- **H2:** cartão x de −7 a 7, y de −3,2 a 3; equação do módulo (30 px) centrada em (0; 2,3); perguntas ①–④ em y = 1,5; 0,5; −0,5; −1,5 (círculo turquesa em x = −6,25, texto a partir de x = −5,7, 18 px; a fórmula de cada pergunta, 20 px, logo depois do texto).

### E1 · oito ciclos (alvos 04, 05)
- Valores: m = 1,35 kg; k = 250 N/m; γ = 0,146 s⁻¹; ω₀ = 13,6 rad/s. x(t) = 6,0 e^{−γt} cos(ω_d t) cm.
- **Painel x(t):** origem **(−6, 2)**; 8T = 3,69 s em **5 u** (1,355 u/s); **1/6 u por cm** (6 cm = 1 u). Eixo 5,5 × 1,3 acima × 1,2 abaixo. Marcas `6,0 cm` (1º pico, rótulo à esquerda) e `3,5 cm` (9º pico, em x = −1). Contador `CICLO 8` violeta em (−2,2; 3,3).
- **Bancada:** padrão, bloco de centro **(−4, −1)**, piso em y = −1,5, mola em bobina da parede (x = −7) até o bloco, fim da bancada em x = −1; **0,15 u por cm**: o bloco anda x(t) junto com o cursor. Pontilhado branco fino de equilíbrio em x = −4 (y de −2,1 a −1,5).
- **E1-2:** envoltória ±6e^{−γt} tracejada HEAT nascendo da esquerda para a direita (E1-2.p1); chave horizontal violeta `8T` de x = −6 a −1 em y = 0,6, abaixo do eixo (rótulo em (−3,5; 0,05)); bancada fica no equilíbrio.

### E2 · o rato (alvo 06)
- Valores: γ = 1,5 s⁻¹; ω_d = 2,47 rad/s. x(t) = 4 e^{−1,5t}(cos ω_d t + (γ/ω_d) sen ω_d t) cm.
- **Painel:** origem **(−6, 2)**; **1 u = 1 s** (5 s em 5 u); **0,25 u por cm** (4 cm = 1 u). Marcas `1`…`5 s` em x = −5…−1 (rótulos em y = 1,55).
- **Legenda** (−3,4; 3,0): traço GEO `f₀ = 0,459 Hz (SEM ATRITO)` e traço violeta `f = 0,393 Hz (COM ATRITO)`.
- **Bancada com amortecedor:** bloco de centro (−4, −1), `0,3 kg` dentro do bloco (a palavra RATO fica no título; **sem desenho de bicho**).

### E3 · três vezes o atrito (alvos 07, 08)
- **E3-1:**
  - painel A(ω) com origem **(−6, −1)**, eixo 5,6 × 4,0; **3 u por ω₀** (ω₀ em x = −3, vertical GEO tracejada, marca `ω₀` em y = −1,5); **0,36 u por unidade de A/(F/k)**;
  - curvas pelas fórmulas com Q₁ = 5 (b₁, laranja), Q = 5/3 (3b₁, laranja-escuro `#B8692E`) e Q = 10 (b₁/2, laranja-claro `#F2A65E`). Os números Q não aparecem na curva, só na legenda;
  - **legenda** em (−2,5; 2,7): `b₁/2 (Q = 10)`, `b₁ (Q = 5)`, `3b₁ (Q = 5/3)`, cada uma na cor da sua curva;
  - segmento violeta na meia potência de cada curva, largura Δω = ω₀/Q (3/Q u).
- **E3-2:**
  - painel com origem **(−6, −1)**, eixo 4,6 × 3,9; u de 0 a 2,2 com **2 u por unidade de u**; **0,35 u por unidade vertical**; Q = 10 (laranja-claro) e Q = 3,33 (laranja-escuro);
  - verticais violeta em u = ½, 1 e 2 (x = −5, −4, −2); a de u = 1 vai até o pico (3,4 u), as outras duas só até 0,9 u; marcas `0,5`, `1`, `2` sobre o eixo (rótulos em y = −1,5); leituras `1,33` em (−4,9; −0,2) e `0,33` em (−1,9; −0,45);
  - legenda (−3,2; 2,7): `Q=10`, `Q=3,33`;
  - prédio (dois blocos `#1A2A3A` com borda GEO, 0,44 u de largura, alturas 1,0 e 0,7) com base no eixo (y = −1), centros em x = −0,75 e −0,25, `PRÉDIO` em (−0,5; 0,0). Lupa dispensada.

### E4 · Q = 10 (alvos 09, 10)
- **E4-1:**
  - bancada com amortecedor: bloco de centro **(−4, 2)**, piso em y = 1,5; selo `CÂMERA LENTA ×0,1` em (−2,5; 3,25);
  - o bloco sai do equilíbrio com seta violeta `v₀` (de (−3,5; 2,85), 0,9 u, rótulo em (−2,5; 2,75)) no E4-1.p1 e anda por x = 0,25 e^{−t} sen 20t m em câmera lenta ×0,1;
  - **medidores:** retângulos de 1,0 × 2,5 u, de y = −2 a 0,5: **K (ciano) em x = −6** e **E (branco) em x = −3**, preenchidos com K(t)/E₀ e E(t)/E₀; rótulos `K` e `E` em y = 0,8;
  - seta HEAT `dE/dt` de (−2,4; −0,5), comprimento ∝ 4K(t) (máximo 1,2 u), rótulo em (−1,8; −0,2).
- **E4-2:**
  - a bancada pequena continua no alto (centro (−4, 2)) até o E4-2.5 e sai no E4-2.6, quando a curva nasce;
  - painel x(t) com origem **(−7, 0)**, eixo 6,5 × 1,7 acima × 1,6 abaixo; **2 u por s** (t de 0 a 3 s); **6 u por m** (0,25 m = 1,5 u); eixos no E4-2.1;
  - **a curva nasce depois da equação que a descreve (E4-2.4/4.5), não antes**; envoltória ±0,25e^{−t} tracejada HEAT no E4-2.2; rótulo `0,25e^{−t}` (HEAT) em (−4,6; 1,15);
  - marcas `1 s`, `2 s`, `3 s` em x = −5, −3, −1 (rótulos em y = −1,95);
  - E4-2.p1: cursor vertical GEO percorre a curva e o bloco da bancada anda junto.

### E5 · o tranco crítico (alvos 11, 12)
- **Painel:** origem **(−6, −1)**; **1 u por s** (t de 0 a 5,5 s); **0,6 u por m**. Marcas `1`…`5 s` em x = −5…−1 (rótulos em y = −1,5).
- **E5-1:**
  - bancada com amortecedor e óleo `#F2D16B`: bloco de centro **(−4, 2)**, piso em y = 1,5; selo `ESCALA ×0,1` em (−2,5; 3,25);
  - martelinho bate (E5-1.p1); o bloco anda por x = 10t e^{−t} m, em escala visual 0,1 u por m;
  - curva laranja; máximo `3,68 m EM 1 s` em (−4,85; 1,5), vertical GEO tracejada do eixo ao máximo em x = −5.
- **E5-2:**
  - a bancada sai; eixo 5,5 × 4,2 acima;
  - a curva do E5-1 fica laranja-clara a 70 % (`SEM POSIÇÃO INICIAL: 3,68 m EM 1 s`, legenda em (−3,5; 2,6)); a nova (2 + 12t)e^{−t} nasce de `2 m` (marca à esquerda do eixo, em y = 0,2);
  - máximo `5,2 m EM 0,83 s` ao lado do ponto (rótulo acima à direita, sem tocar a curva).

### E6 · a gotinha (alvos 13, 14)
- **E6-1 (componente horizontal de uma gota lançada na horizontal):**
  - selo `CÂMERA LENTA` em (−2,5; 3,25); eixo x horizontal GEO em y = 2 de x = −7 a −1, seta e rótulo `x` na ponta;
  - gota (r = 0,25 u, `#8FD3FF`) com centro **(−4, 2)**; setas `v_x` violeta (para a direita, 1,1 u) e `−b v_x` HEAT (para a esquerda, 1,0 u), que encolhem juntas por e^{−t/τ};
  - painel v_x(t) com origem **(−6, −1)**, eixo 5,0 × 2,4; **t em unidades de τ (1 u = τ)**; v₀ = 2 u (`v₀` à esquerda do eixo); marca `τ` em x = −5 (vertical GEO tracejada até a curva);
  - câmera lenta: τ real = 1,24 ms; no vídeo 1 τ ≈ 1 s.
- **E6-2:**
  - selo `CÂMERA LENTA` em (−3,5; 3,25); eixo z para baixo em **x = −1** (de y = 3 a −1,8; seta e `z` na ponta);
  - gota com centro **(−1, 1)**; setas `mg` azul (para baixo, 1,0 u, fixa) e `−bv` HEAT (para cima, cresce até empatar com `mg`); rótulos à esquerda das setas;
  - painel v(t) com origem **(−6, −1)**, eixo 3,6 × 3,8; **0,5 u por ms** (t de 0 a 8 ms); **0,5 u por cm/s** (6 cm/s = 3 u); v = 1,21 + 4,79e^{−t/1,236} cm/s;
  - reta tracejada violeta de v_T em y = −0,395, com `v_T = 1,21 cm/s` **acima** da reta, em (−2,9; 0,16); faixa laranja-clara (18 %) entre a curva e a reta; `O QUE MORRE` laranja em (−4,9; 0,55) e `O QUE FICA` violeta em (−4,9; −0,75) (**abaixo da reta, sem tocá-la**);
  - marcas `2 ms`, `4 ms`, `6 ms` em x = −5, −4, −3 (rótulos em y = −1,5).

### E7 · o cubo (alvos 15, 16)
- **Esquema** (largura 4 u, centro em x = cx; **cx = −3 no E7-1 e −2 no E7-2**):
  - teto hachurado em y = 3 (de cx−2 a cx+2); recipiente de x = cx−2 a cx+2, fundo em y = −2, superfície do mel em y = 1 (mel `#C97A2B` a 35 %);
  - mola **em bobina vertical** do teto (y = 3) até o topo do cubo; cubo de 1 u com **centro (cx, −1)** (z_eq);
  - eixo z GEO para baixo em x = −6,7 (de y = 3 a −1,8);
  - chaves à esquerda, x = −5,5: `L₀` (GEO, de y = 2,2 a 3) e `Δ` (laranja, de y = −0,5 a 2,2), rótulos em x = −5,8.
- **E7-1:** setas `mg` (para baixo), `F_E` (para cima, curta) e `F_mola` (para cima), azuis, nascendo do cubo (E7-1.p1): `mg` em x = cx−0,3 (0,95 u), `F_mola` em x = cx+0,3 (0,85 u), `F_E` em x = cx+0,1 (0,2 u).
- **E7-2:**
  - as quatro setas acendem com os termos do E7-2.1; no E7-2.2, tracejado GEO `z_eq` em y = −1 (de x = −3,9 a −0,1); ficam só `−k u` (azul, para cima, 0,6 u) e `−b u̇` (HEAT, para baixo, 0,6 u);
  - no E7-2.5, o cubo desce 1 cm exagerado ×10 (0,12 u) e oscila por u(t) = 0,01e^{−0,125t}[cos 2,23t + 0,056 sen 2,23t], selo `DESLOCAMENTO EXAGERADO ×10` âmbar em (−5,2; 3,25); contorno tracejado fraco do cubo em z_eq;
  - painel u(t) com origem **(−7, 1)**, eixo 2,4 × 1,6 acima × 1,5 abaixo; 30 s em 2,2 u; amplitude 1,3 u; envoltória HEAT; marca `30 s` em x = −4,8 (rótulo em y = 0,4). O cartão DADOS se recolhe no E7-2.5.

### E8 · atrito seco (alvos 17, 18)
- **Física exata:** meios períodos de MHS com centro alternando +d e −d. d = 2,45 cm; ω₀ = 10 rad/s. Extremos 24,5 → −19,6 → 14,7 → −9,8 → 4,9 → 0; para em t = 1,571 s. Solução por trechos, não exponencial.
- **Painel x(t):** origem **(−6, 2)**, eixo 5,5 × 1,3 × 1,2; **1 u por meio período** (π/10 s); **4,5 u por m** (24,5 cm = 1,1 u). Marcas `T/2`, `T`, `3T/2`, `2T`, `5T/2` em x = −5…−1 (rótulos em y = 0,55). Tracejado GEO do centro do meio período atual (+d no E8-1; alternando no E8-2).
- **Bancada** (selo `CÂMERA LENTA ×0,25` em (−2,5; 3,25)): bloco de centro **(−4 + 4,5·x, −1)** (mesma escala do painel), piso em y = −1,5 hachurado, parede em x = −7; mola em bobina; pontilhados verticais finos em x = −4 (equilíbrio, branco) e −4 + 0,11 (centro +d, GEO).
  - E8-1: setas vivas `−kx` azul (de bx + 0,55, y = −0,7, comprimento ∝ força, máx. 0,7 u) e `f` HEAT (y = −1,35, módulo fixo 0,45 u, troca de lado quando a velocidade troca, some quando o bloco para).
  - E8-2: sem as setas.
- **E8-2:**
  - envoltória em duas retas tracejadas HEAT (`RETA (ATRITO SECO)`);
  - no E8-2.6, curva viscosa laranja-clara de mesma perda no 1º meio período: γ = 0,710 s⁻¹ (em unidades do painel), rótulo `EXPONENCIAL (VISCOSO)`;
  - **legenda em (−3,1; 0,1)** com dois traços (RETA HEAT tracejada; EXPONENCIAL laranja-clara) **abaixo do painel**, nunca sobre as curvas.

### E9 · a mão (alvos 19, 20)
- **Esquema (mão e mola):** punho da mão (corpo 0,7 × 0,4 u + antebraço 0,16 × 0,5 u, `#D9DEE8` com borda GEO, **sem dedos**) em **(−6, 2)**; mola em bobina vertical do punho até o bloco; bloco de 1 u com **centro (−6, −1)**; seta laranja-clara `z_A` à esquerda (x = −6,9; 0,5 u para baixo) com rótulo.
  - **0,15 u por cm** (mesma escala dos painéis): mão z_A = 5 sen 2πt cm (0,75 u); bloco z(t) = 6,64[sen 6,28t − 0,497 sen 12,6t] cm.
- **E9-1:** painel z(t) com origem **(−4, 1)** (x ≥ −4 para o painel não tocar a mão), eixo 3,4 × 1,6 × 1,6; **1 u por s** (3 s); 0,15 u por cm. Curvas z_A (laranja-clara fina) e z (laranja cheio); **legenda em (−3,4; 3,15)**: `z_A (MÃO)` e `z (BLOCO)`. Cursor comum percorre as duas curvas, e mão e bloco andam junto.
- **E9-2:**
  - o painel z sai e entra o painel F(t) com origem **(−4, −1)**, eixo 3,4 × 4,1; **0,35 u por N**; base tracejada `mg` em 4,9 N (y = 0,715), rótulo à direita (−0,85);
  - F(t) = 4,9 + 1,31 sen 6,28t − 2,64 sen 12,6t;
  - seta `F` azul na mão (x = −5,4, para baixo), comprimento ∝ F(t) (0,8 u no alvo = F médio), com rótulo ao lado.

### E10 · o empurrão que se apaga (alvos 21, 22)
- **Números para desenhar** (o exercício é literal, sem números na tela): ω₀ = 2π rad/s, β = ω₀, em unidades de F₀/k.
- **E10-1:**
  - bancada sem atrito: bloco de centro **(−5, 2)**, piso em y = 1,5, parede em x = −7, fim da bancada em x = −3,4, mola de 6 voltas;
  - seta F azul de (−4,4; 2), comprimento ∝ e^{−βt} (máx. 0,8 u), rótulo `F` em (−3,45; 1,88);
  - painel F(t) com origem **(−3, 1)**, eixo 2,0 × 1,8; F = 1,5·e^{−βt} **na mesma escala de tempo do painel de x (2 u por s)**, sem esticar o tempo como no alvo (o alvo só mostra o formato);
  - painel x(t) com origem **(−6, −1)**, eixo 5,0 × 2,0 acima × 1,0 abaixo; **2 u por s** (2,5 s); **1,4 u por F₀/k**;
  - x(t) = ½[e^{−βt} − cos ω₀t + sen ω₀t].
- **E10-2:**
  - painel x(t) com origem **(−6, 2)**, eixo 5,4 × 1,3 × 1,2, **1 u por s** (até 4,8 s), 1,0 u por F₀/k; chave laranja `A_sobra` (½√2 de F₀/k = 0,707 u) em x = −0,8, de y = 2 a 2,707, rótulo à direita;
  - três mini-painéis 1,6 × 1,1 u (abaixo 1,0 u) com origens **(−7, −1)**, **(−5, −1)** e **(−3, −1)**, legendas em y = 0,55 centradas em x = origem + 0,8:
    - `β → 0`: degrau, x = ½(1 − cos), F = 0,8·e^{−10⁻⁴t};
    - `β = ω₀`;
    - `β → ∞`: pancada, F = 0,8 só em t < 0,06, x ∝ sen ω₀t.
  - Força azul e resposta laranja, um mini-painel por linha (E10-2.3 a 2.5).

### E11 · quem paga a conta (alvos 23, 24)
- Valores: m = 0,20 kg; k = 80 N/m; b = 0,40 kg/s; F₀ = 0,50 N (Q = 10).
- **E11-1:**
  - **para desenhar** a decomposição, use ω = 18 rad/s (δ = 25,3°): no ritmo exato C = 0 e a decomposição some. Escreva `ω = 18 rad/s` (16 px, à direita) em (−1,4; −0,9);
  - painel de tempo com origem **(−7, 2)**, eixo 2,8 × 1,0 × 1,0, dois períodos em 2,4 u: **F azul fino, x laranja (δ de atraso), v violeta**, cada um com a legenda de uma letra na cor em y = 3,15 (x = −7; −6,1; −5,2). As parcelas C cos ωt (laranja-clara) e S sen ωt (laranja-escura) e as duas partes de P entram **nos gatilhos que as nomeiam** (proposta §(b)), no mesmo painel;
  - painel P(t) com origem **(−3, 2)**, eixo 2,4 × 1,0 × 1,0: P total ciano, média tracejada `⟨P⟩` com rótulo à direita; a parte de C oscila em torno de zero (laranja-clara fina) e a de S é sempre positiva (ciano);
  - **mini-triângulo dos ponteiros** com vértice em **(−6, −1)**, hipotenusa 2,7 u, ângulo δ = 25,3°: hipotenusa azul `F₀`, cateto horizontal rosa `(k − mω²)A` (rótulo embaixo), cateto vertical HEAT `bωA` (rótulo à direita), arco δ âmbar de raio 0,6 u com rótulo.
- **E11-2:**
  - barra ⟨E⟩ dividida em ⟨K⟩ ciano e ⟨U⟩ magenta (iguais), ao lado do painel x(t) (E11-2.1); retângulo HEAT sob uma volta do painel P(t) (E11-2.2); os dois viajam para a fração (E11-2.3);
  - os painéis saem e nasce Q(ω) com origem **(−6, −1)**, eixo 5,4 × 3,9: **1 u = 10 rad/s** (ω = 20 em x = −4, ω = 40 em x = −2); **0,15 u por unidade de Q**, curva cortada em Q ≈ 24 (só no topo, de propósito);
  - marcas `Q=10` (em ω = 20) e `12,5` (em ω = 40) acima dos pontos, com verticais GEO tracejadas até o eixo; marcas `20` e `40` sobre o eixo (rótulos em y = −1,5).

### E12 · o diapasão (alvos 25, 26)
- **E12-1:**
  - diapasão escala 0,8 com a caixa centrada em **x = −6** e base em y = 0; texto `440 Hz · Q = 1000` em (−6; 2,85), 15 px;
  - painel E(t) com origem **(−4, 0)**, eixo 3,4 × 3,0 acima; E/E₀ = e^{−t/τ_E}, **1 u = τ_E** (curva de 2,6 u de altura em t = 0), marca `37 %` ao lado do ponto em τ_E (x = −3), vertical GEO tracejada; marcas `τ_E`, `2τ_E`, `3τ_E` sobre o eixo (rótulos em y = −0,5);
  - **barra de dB horizontal**: retângulo de x = −7 a −1 e y = −2,5 a −1,5 (**1 u = 10 dB**; 0 dB em x = −7, −60 dB em x = −1; preenchimento ciano a 12 %, contorno branco); marcas `0 dB`, `−4,3` e `−60 dB` (rótulos em y = −2,95, 13 px);
  - **cursor** turquesa (triângulo) sobre a barra, em y = −1,45, deslizando de x = −7 até x = −1 com o tempo (em t = 2 s está em −24 dB, x = −4,6), rótulo `t = n s` turquesa acima do cursor, em y = −0,95;
  - **a curva E(t) nasce no gatilho que a descreve**, não antes.
- **E12-2:**
  - selo `CÂMERA LENTA` em (−0,8; 3,25); diapasões escala 0,45 com as caixas em **x = −5 e x = −2**, base em y = 1,95; `440 Hz` em (−4,4; 2,3) e `439 Hz` em (−1,4; 2,3);
  - painel A/A(f₀) com origem **(−7, −1)**, eixo 6,5 × 2,9 acima: **f de 438 a 441,25 Hz com 2 u por Hz** (439 em x = −5, 440 em x = −3, 441 em x = −1); **altura 2,6 u** em A/A(f₀) = 1;
  - curva exata (1/Q)/√((1 − u²)² + (u/Q)²) com Q = 1000 (laranja); Q = 10 pontilhada laranja-clara (≈ 1,0 na janela, cortada em 1,02); legenda `Q = 10` em (−2,3; 1,4);
  - segmento violeta `Δf = 0,44 Hz` em 1/√2 (y = 0,838) de x = −3,44 a −2,56, rótulo à direita em (−2,35; 0,74); marca `0,215` (laranja) à esquerda do ponto em 439 Hz; marcas `439`, `440`, `441` sobre o eixo;
  - E12-2.p2: volta a cena dos dois diapasões e o da direita, com clipe, mal responde, com `21,5 %` em (−0,75; 2,3).

### S1 e S2
- **S1:**
  - o cartão da receita volta (x de −7 a 7, y de −3,2 a 3); equação em (−1,5; 2,18); perguntas em y = 1,5; 0,3; −0,9; −2,1;
  - sob cada pergunta, em y − 0,6, as etiquetas turquesa dos exercícios em que ela foi decisiva (**larguras inteiras**, altura 0,5 u, 12 px, a partir de x = −6) acendem uma a uma, no momento em que a voz cita cada exercício (lista na proposta);
  - no S.5, `Δf = f₀/Q` (30 px) em moldura turquesa de x = 3 a 6 e y = 1,85 a 2,75, centrada em (4,5; 2,18).
- **S2:**
  - CTA padrão sozinho (`self.clear()`); depois a prévia;
  - pivôs em **(±2, 2)**, barra GEO de x = −3 a 3, hastes de 3 u, bolas r = 0,35, mola em bobina (raio 0,14) ligando as hastes a 1,6 u do pivô;
  - batimento: θ₁ = θ₀ cos(Δt/2) cos ω̄t, θ₂ = θ₀ sen(Δt/2) sen ω̄t, com θ₀ = 18°, ω̄ = 2π·0,6 rad/s, Δ = 2π·0,05 rad/s;
  - pergunta `E SE DOIS OSCILADORES ESTIVEREM LIGADOS?` em (0; 3,3); cartão `VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS` de x = −5 a 5, y de −3,5 a −2,5. Nunca sobre a logo.

### 4.1 O que mudou da v1 para a v2 (resumo por alvo)

| Alvo | Mudança |
|---|---|
| todos | origens e centros em cruzamentos inteiros; escalas em u por unidade físicas; uma mola só (bobina); bloco 1 × 1 u; selo em (−2,5; 3,25); rolagem por grupo |
| 01 | diapasões em ±4 (antes ±4 com caixas pequenas), mini-painéis em (−5, −3) e (3, −3); selo no centro |
| 02 | etiquetas A1 em 3 fileiras com larguras inteiras; seta em y = −3 |
| 04–05 | painel em (−6, 2); bancada com bobina e bloco de centro (−4, −1) |
| 06 | painel em (−6, 2), 1 u = 1 s; marcas sobre o eixo; legenda separada da curva |
| 07 | origem (−6, −1), 3 u por ω₀; legenda com Q na cor das curvas |
| 08 | origem (−6, −1), 2 u por unidade de u; verticais em u = ½, 1, 2 com marcas |
| 09–10 | bancada em y = 2; barras K (−6) e E (−3) em cruzamentos; painel x em (−7, 0), 2 u por s |
| 11–12 | painel em (−6, −1), 1 u por s; rótulo do máximo ao lado, não sobre a curva |
| 13–14 | painéis em (−6, −1); faixa e rótulos fora da reta; v_T acima da reta |
| 15–16 | cubo de 1 u com centro em cruzamento; mola bobina; painel u em (−7, 1) |
| 17–18 | painel em (−6, 2), 1 u por meio período; bloco e escala 4,5 u por m; legenda fora das curvas |
| 19–20 | punho + bobina; legenda das duas curvas; painéis em (−4, 1) e (−4, −1) |
| 21–22 | bancada em y = 2; painéis em (−3, 1), (−6, −1) e (−6, 2); minis em y = −1 |
| 23–24 | F azul, x laranja, v violeta (antes todos laranja); P em (−3, 2); Q(ω) em (−6, −1), 10 rad/s por u |
| 25 | painel E(t) em (−4, 0); barra de dB horizontal; cursor |
| 26 | painel em (−7, −1), 2 u por Hz; rótulos ao lado |
| 27–28 | etiquetas S1 com larguras inteiras; S2 com pivôs em (±2, 2) |

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | rodada 2 completa, pergunta já transformada |
| 02 | A1 | as 12 etiquetas e a seta |
| 03 | H2 | as quatro perguntas |
| 04–26 | E1-1 a E12-2 | última linha da âncora (alvos com rolagem: estado final da rolagem) |
| 27 | S1 | todas as etiquetas + `Δf = f₀/Q` |
| 28 | S2 | prévia completa |


### 4.3 Sublinhas e números de desenho (valem como na v1)

1. **Sublinhas** (mesmo gatilho, a seguinte desce 0,75 u):
   - E2.6 (`CRÍTICO: … ⇔ b_c = 2√(km)` / `b_c = 2√(2,50·0,300) = … = 1,73 kg/s`);
   - E3-2.5 e E3-2.6 (duas sublinhas cada);
   - E4-2.1 (`… = √(400 − 1)` / `= √399 = 19,97 rad/s ≈ 20 rad/s`);
   - E6-1.4; E7-1.4; E7-1.6; E7-2.3; E7-2.6; E7-2.8;
   - E8-1.2, 1.4, 1.5; E8-2.6;
   - E9-1.2 a 1.5;
   - E10-2.2; E10-2.6;
   - E11-1.8; E11-2.1, 2.3 e 2.6;
   - E12-1.5; E12-2.1 (Δf e Δω·τ_E em duas sublinhas); E12-2.4; E12-2.5 (sublinha do denominador); E12-2.7; E12-2.8.
   - Os pontos de quebra exatos estão nas listas `col(...)` do `qa22e1_v2.py`.
2. **Números de desenho que não vão para a tela:** Q₁ = 5 no E3-1; ω₀ = 2π e β = ω₀ no E10; ω = 18 rad/s no E11-1 (este com rótulo GEO).
3. **Lupa do E3-2** dispensada.
4. **Câmeras lentas e escalas visuais com selo** (H1, E4-1, E5-1, E6, E7-2).

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Regra geral: **conta inteira na caneta**, nenhum degrau fundido. Degraus que pedem atenção:
- **E1-1.2/1.3:** a substituição numérica escrita antes do resultado; **E1-2.3 → 2.4:** a fórmula de γ antes dos números.
- **E2.4:** `√(8,33 − 2,25) = √6,08` antes de `2,47`; **E2.6:** `2√(2,50·0,300) = 2√0,750` antes de `1,73`.
- **E3-1.2 → 1.3:** `k − mω² = 0` e `√(b²ω₀²) = bω₀` como degraus próprios.
- **E4-1.2:** a cadeia `−(4 s⁻¹)K = −(4 s⁻¹)·½mv² = −(2 s⁻¹)mv²` inteira, **com a unidade s⁻¹ em todos os termos**.
- **E4-2.4 → 4.5:** a derivada escrita antes de x′(0).
- **E5-1.3 e E5-2.4:** a regra do produto escrita (dois termos) antes de pôr e^{−t} em evidência.
- **E6-1.2 → 1.4:** integrais definidas com os limites embaixo e em cima, o colchete `[−v₀τe^{−t′/τ}]₀ᵗ` com os limites, depois `G(t) − G(0)`.
- **E6-2.3:** a troca w = v − v_T (w branco, auxiliar).
- **E7-1.4:** `k Δ = m g − F_E` antes da divisão; **E7-2.2:** a equação de u com o equilíbrio cancelado por glyph map (`m g − F_E − kΔ = 0` some).
- **E8-1.2:** `−k x + f = −k(x − d)` por glyph map (o f vira o d).
- **E9-1.3 → 1.4:** `−ω²a + ω₀²a = ω₀²A` antes de isolar a; **E9-2.2 → 2.3:** z − z_A com os números `0,0164` e `0,0664` antes dos coeficientes em N.
- **E10-1.2 → 1.6:** cada constante isolada numa linha.
- **E11-1.2 → 1.7:** produto aberto, médias substituídas, `sen δ = bωA/F₀` voando do mini-triângulo, F₀ riscado por glyph map.
- **E11-2.3:** a fração inteira antes de riscar A² e π.
- **E12-2.5:** `√(0,0000206 + 0,0000010) = √0,0000216 = 0,00465` em sublinha antes de `0,001/0,00465`.

**Ferramentas e cores:**
- `TransformByGlyphMap` nos cancelamentos citados; todo o resto na caneta (glifo a glifo, traço finíssimo).
- Termos com origem no desenho voam (`TransformFromCopy`):
  - `A₀` e `A₈` das marcas do painel (E1-1);
  - `8T` da chave (E1-2.3);
  - `3,68 m` e `1 s` do máximo (E5-1.5);
  - `b ω A` do mini-triângulo (E11-1.6);
  - `0,215` da marca do painel (E12-2.6).
- "sen" na tela, nunca "sin". ✓ turquesa no começo da linha que fecha a pergunta ④; ⚠ âmbar no E8-2.6 e no E12-2.7.

## 6. QA (rode `qa81.py`, `qa_emendas81.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II. Retícula em x = 960 ± 120n px, erro ≤ 1 px. Origens conforme §4 (`grade_v2.txt`). Nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 197 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`; "junto com" não conta). `gatilhos_v2.txt` com o tempo estimado (3 p/s). Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada âncora) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho. `FLASH POR QUADRO` = 0. Nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v2.txt` |
| 5 | Dinâmica (`dinamica_v2.txt`), ± 1 % | E1: 3,5 cm no 9º pico; E2: f = 0,393 Hz; E4: x′(0) = 5 m/s e x ≈ 0,25e^{−t} sen 20t; E5: máximos 3,68 m em 1 s e 5,2 m em 0,833 s; E6-2: v_T = 1,21 cm/s e τ = 1,236 ms; E7: z_eq = 2,15 m, ω_d = 2,23 rad/s e metade em 5,5 s; E8: extremos 24,5/19,6/14,7/9,8/4,9/0 e parada em 1,571 s; E9: a = 6,64 cm e F(t) com 1,31 e 2,64 N; E11: ⟨P⟩(ω₀) = 0,3125 W e Q(40) = 12,5; E12: τ_E = 0,362 s e A(439)/A(440) = 0,215 |
| 6 | Gráficos | curvas exatas (fórmulas do §4); pico do E12-2 em 440 Hz com largura a meia altura de amplitude 1/√2 = 0,44 Hz; Q(ω) com mínimo em ω = 20; nenhuma curva cortada na borda (Q(ω) só no topo, de propósito) |
| 7 | Movimento (`tela_parada_v2.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum ≥ 8 s, fora o título e o CTA; a coluna da direita incluída); % de tela parada **≤ 20 %**; curva nunca pronta no 1º quadro |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PE1–PE4, PS; duração total no `montagem_v2.txt` |
| 9 | Three.js | primitivas do §3; alinhamento ≤ 2 px; custo por quadro registrado; sem sombra/brilho/reflexo; nenhuma câmera em movimento |
| 10 | Selos honestos | `CÂMERA LENTA` / `ESCALA` / `DESLOCAMENTO EXAGERADO ×10` onde o §4 manda; nenhum livro na tela; nenhum selo de nível |
| 11 | Cores | x, z, u, A, a, C₁, C₂ laranja (C cos `#F2A65E`, S sen `#B8692E`); v, ω, f, T, τ, τ_E, Δω, Δf, u violeta; a e g verde; F, F₀, peso, empuxo, J, β azul; k azul-gelo; m e ρ rosa; b, γ, f seco, perda, b v² HEAT (inclusive no expoente); ⟨P⟩, P, K ciano; U magenta; E e Q brancos, Q em moldura turquesa nos resultados; δ âmbar; ℓ, L₀, d GEO; "sen" na tela |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos, unidades e etiquetas ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 13 | Alvos | 28 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte e traço não contam |
| 14 | Retícula e escala (alvos v2) | origem de cada eixo, centro de cada corpo e marca de eixo em cruzamento (±1 px); escala de cada eixo = a do §4 (`grade_v2.txt`) |
| 15 | Nada riscado | nenhum rótulo/legenda/marca sobrepõe curva, seta ou outro rótulo (folga ≥ 0,1 u); verificado por caixas no `tamanhos_v2.txt` |
| 16 | Curva depois da conta | em E4-2 e E12-1 o 1º ponto da curva aparece só depois do gatilho da linha correspondente; em toda âncora a curva não existe no 1º quadro |
| 17 | Caneta no ritmo | duração de cada linha dentro de ± 25 % da fala estimada do gatilho (`pena_ordem_v2.txt`) |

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
- Animar corpo com fórmula aproximada quando o §4 dá a exata (em especial o atrito seco: retas, não exponencial).
- Livro, selo de nível ou "próximo vídeo" na tela; citação de vídeo que não está no ar.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática (em linha mista, o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; ξ; reescrever a fala.

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 28 comparações estiverem na prancha.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
