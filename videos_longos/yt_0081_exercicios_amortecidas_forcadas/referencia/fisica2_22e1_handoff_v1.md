# HANDOFF v1 · yt_0081 · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22e1_handoff_v1_completo.zip`.
>
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push.
> - A narração é a **v1.1** (`referencia/fisica2_22e1_narracao_v1_1.md`, igual à fala da proposta v1.1 §(b)). Aqui ela só marca gatilhos e tempos.
> - A voz vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada.
> - Única exceção: stills nativos 1920×1080, só para o QA (§6).
>
> **Números:** `yt_0081` · **FÍSICA II · EP. 09**. Vizinhos: 2.2-T1 = yt_0078 · EP. 06, T2 = yt_0079 · EP. 07, T3 = yt_0080 · EP. 08.
>
> **Duração:** ≈ **33:05** de fala (5.956 palavras a 3 palavras/s, 197 gatilhos, 28 âncoras). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
>
> **3D:** nenhuma cena com câmera.
> - Os aparatos ficam numa **camada Three.js ortográfica por quadro**, como no 2.1-E1 (yt_0077): diapasões e caixas, bancadas, cubo no recipiente, mão e mola vertical, gotinha, bloco no piso com atrito, pêndulos acoplados.
> - Gráficos, setas, rótulos e contas são Manim, por cima.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short`, guarde a saída para o relatório e preserve tudo o que existe.
2. Procure `videos_longos/yt_0081_*`:
   - se não existe, crie `videos_longos/yt_0081_exercicios_amortecidas_forcadas/` (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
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
3. **`referencia/quadros_alvo_v1/`:** **posição, tamanho e cor.** São 28 jpg 1920×1080, mais `00_folha_contato_v1.jpg` e o gerador `qa22e1.py` + `base22e1.py` (matplotlib em unidades do Manim; curvas pelas fórmulas exatas).
   - Nos alvos, os aparatos estão em 2D. No vídeo eles vêm da camada Three.js nas mesmas posições.
   - Se a proposta e o `qa22e1.py` divergirem numa posição, **vale o `qa22e1.py`** (lista no §4.1).
   - Fontes e traço são os do Manim (Space Grotesk; MathTex).
   - Nos alvos, quando um expoente tem uma grandeza colorida, ele aparece inteiro numa cor só (limite do matplotlib). No vídeo, **cada símbolo leva a sua cor**: em `e^{−γt}`, só γ é HEAT; em `e^{−t/τ}`, só τ é violeta.
4. **Proposta §(c): matemática**, conferida em `referencia/verificacao/verifica_22e1.py` → `saida.txt` (sympy + scipy, **115/115**).
5. **`referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`:** padrão da série (fundo, paleta, cabeçalho, voz, 3D).
6. **Este handoff:** implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v1.1 (= proposta §(b)) |
| Aparência e posição | alvos v1 (`qa22e1.py`) |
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
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada** (meta de tela parada ≤ 25 %).
   - **Aparato vivo:** todo corpo na tela anda pela solução exata do exercício (fórmulas do §4) ou pela EDO integrada (RK4, passo ≤ 1/240 s), em 1×, salvo onde o §4 manda câmera lenta (diapasões, gotinha).
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t, junto com o corpo quando ele está na tela. Curvas em ω, u ou f são traçadas da esquerda para a direita, no gatilho que as cria. A curva **nunca** está pronta no 1º quadro da âncora.
   - **Palco novo no 1º gatilho de cada âncora**, com o primeiro gesto escrito no §4.
   - **Emendas sem sobreposição:** o que sai, sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua entre as duas âncoras do mesmo exercício (painel, esquema) fica parado no mesmo lugar e não pisca.
   - **Cada âncora limpa a coluna:** as linhas da anterior saem juntas, sem flash.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, equilíbrios e centros caem nos cruzamentos inteiros da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u.
   - Texto ≥ 18 px a 1080p; eixos, unidades e etiquetas ≥ 14 px.
   - Nunca encolha por escala: linha que passaria de x = 7,6 u quebra em sublinha com o mesmo gatilho (§4.1).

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

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 33–36 min, 960×540, 15 fps) | `renders/v1/yt_0081_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Camada Three.js + `timeline.json` | `threejs/` e `renders/v1/aparatos/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 28 alvos (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` |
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
  renders/v1/…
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
  - Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v1.txt`).
  - As posições vêm das mesmas funções do §4 que traçam os gráficos (uma fonte só).
- **Fallback:** se uma primitiva travar o laço, desenhe-a em 2D no Manim com o mesmo desenho e anote no relatório. Não pare o vídeo por isso.

## 4. Gestos de tela (por âncora)

A Tela de cada âncora está na proposta §(b). Abaixo, só os pontos que mudam a implementação: posições, escalas e a física de cada aparato. Valores do cartão DADOS e linhas da coluna: proposta §(b).

**Layout fixo dos exercícios**
- Cabeçalho: linha 1 `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS` (apagada); linha 2 `EXERCÍCIO N · NOME` (branca).
- Cartão DADOS: x de −7,2 a −0,6, y de −3,55 a −2,55, painel `#0B2A36` a 85 % com borda GEO fina, rótulo `DADOS`. Uma ou duas linhas, como nos alvos.
- Coluna: x = 0,6, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75.
  - **Mais de 8 sublinhas:** na 9ª, a coluna sobe e ficam as 3 últimas (6ª a 8ª) nas linhas 1–3; as seguintes continuam da linha 4.
  - Isso acontece em E7-2, E8-1, E9-1, E11-1, E11-2 e E12-2 (alvos 16, 17, 19, 23, 24, 26, que mostram o estado final dessa rolagem).

### H1 · gancho (alvo 01 = segunda rodada, depois do H.3)
- Diapasões em x = −4 e +4, base das caixas em y = −1,5, caixa 2,0 × 0,7 u, bocas viradas uma para a outra. Etiquetas `440 Hz` / `439 Hz` sob as caixas.
- Mini-painéis de amplitude com origem em **(−5,2, −3,4)** e **(2,8, −3,4)**, 2,4 × 1,2 u, envoltórias laranja nascendo com o tempo.
- **Rodada 1 (H.p1):**
  - à esquerda, A(t) = e^{−t/3,5};
  - à direita, A(t) = 1 − e^{−t/0,8}, com altura cheia 1,0 u.
  - O braço do diapasão balança em câmera lenta (amplitude exagerada, frequência visual ~2 Hz) com a amplitude da envoltória.
  - Arcos de onda finos saem da boca da caixa da esquerda.
- **Rodada 2 (H.p2):**
  - clipe no braço direito do diapasão da direita;
  - à direita, A(t) = 0,215·(1 − e^{−t/0,8});
  - linha tracejada laranja-clara `1ª RODADA` na altura 1,0;
  - leitura `21,5 %`.
- Pergunta: no topo, em y = 3,72, `QUANTAS IDAS E VOLTAS…` vira `POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?` (`TransformMatchingStrings`, no H.3).
- Linhas H.1 e H.2 centradas em (0, 1,2).
- **Escala de tempo honesta:** escreva `CÂMERA LENTA` em GEO 14 px no canto inferior do H1 enquanto os braços balançam.

### A1 e H2
- **A1:**
  - logo centrada no alto; `FÍSICA II · EP. 09` em (0, 1,6); título em (0, 0,85); `NESTE VÍDEO:` em (0, 0);
  - duas fileiras de seis etiquetas centradas em y = −0,85 e −1,7, que acendem uma a uma no A.2 e no A.3;
  - seta GEO em y = −2,75, de x = −6,5 a 6,5, no A.4.
- **H2:**
  - cartão x de −6,6 a 6,6, y de −2,6 a 2,4;
  - equação do módulo centrada em y = 1,95;
  - perguntas ①–④ em y = 1,3; 0,3; −0,7; −1,7, com o círculo em x = −5,95 e o texto a partir de x = −5,45.

### E1 · oito ciclos (alvos 04, 05)
- Valores: m = 1,35 kg; k = 250 N/m; γ = 0,146 s⁻¹; ω₀ = 13,6 rad/s.
- Movimento: x(t) = 6,0 e^{−γt} cos(ω_d t) cm.
- **Painel x(t):** origem **(−6, 1)**; 8T = 3,69 s ocupam 4,6 u; 0,2 u por cm. Marcas `6,0 cm` (1º pico) e `3,5 cm` (9º pico). Contador `CICLO n` violeta em (−1,6, 2,6).
- **Bancada:** piso y = −2,05, parede em x = −6,9, equilíbrio em x = −4,2, bloco de 0,6 u, 0,15 u por cm. O bloco anda junto com o cursor.
- **E1-2:**
  - envoltória ±6e^{−γt} tracejada HEAT, nascendo da esquerda para a direita (E1-2.p1);
  - chave violeta `8T` embaixo do eixo, em y = −0,65;
  - a bancada fica parada no equilíbrio.

### E2 · o rato (alvo 06)
- Valores: γ = 1,5 s⁻¹; ω_d = 2,47 rad/s.
- Movimento: x(t) = 4 e^{−1,5t}(cos ω_d t + (γ/ω_d) sen ω_d t) cm.
- **Painel:** origem **(−6, 1)**; 1 u = 1 s; 0,3 u por cm.
- **Régua de frequência:** em y = −0,75, com x = −6 + 8·f(Hz). `f₀ = 0,459 Hz` GEO e `f = 0,393 Hz` violeta.
- **Bancada com amortecedor:** piso y = −2,15, equilíbrio em x = −4,9, bloco de 1,0 u com `RATO` e `0,300 kg` (sem desenho de bicho), cilindro sem cor de líquido.

### E3 · três vezes o atrito (alvos 07, 08)
- **E3-1:**
  - painel A(ω) com origem **(−6, −2)**; ω₀ em x = −3,5 (2,5 u por ω₀); 0,24 u por unidade de A/(F/k);
  - **para desenhar**, a curva de referência usa Q₁ = 5 (b₁), e as outras Q = 5/3 (3b₁) e Q = 10 (b₁/2). O número não aparece na tela;
  - segmento violeta na meia potência de cada curva (largura Δω = ω₀/Q);
  - vertical GEO tracejada em ω₀.
- **E3-2:**
  - painel com origem **(−6, −2)**; u de 0 a 2,5 com 2 u por unidade de u; 0,4 u por unidade vertical; Q = 10 (laranja) e Q = 3,33 (laranja-claro);
  - verticais violeta em u = ½, 1 e 2, com as leituras `1,33` e `0,33`;
  - prédio (dois blocos) com base no eixo, em x = −1,35 e −0,85, com `PRÉDIO` acima. A proposta pedia uma lupa ×5: dispensada, a leitura escrita basta.

### E4 · Q = 10 (alvos 09, 10)
- **E4-1:**
  - bancada com amortecedor: piso y = 0,3, equilíbrio em x = −5,0;
  - o bloco sai do equilíbrio com v₀ (seta violeta `v₀` no E4-1.p1) e anda por x = 0,25 e^{−t} sen 20t m, em câmera lenta ×0,1 com o selo `CÂMERA LENTA ×0,1`;
  - medidores: E (branco) em x = −1,6 e K (ciano) em x = −0,9, de y = −1,6 a 0,6, preenchidos com E(t)/E₀ e K(t)/E₀;
  - seta HEAT `dE/dt` em x = −2,15, com comprimento ∝ 4K(t).
- **E4-2:**
  - painel x(t) com origem **(−6, −1)**; 5/3 u por s (t de 0 a 3 s); 5,6 u por m;
  - eixos no E4-2.1; envoltória ±0,25e^{−t} tracejada HEAT no E4-2.2;
  - a bancada pequena continua no alto até o E4-2.5 e sai no E4-2.6, quando a curva nasce;
  - E4-2.p1: cursor vertical GEO percorre a curva e um ponto laranja em x = −6,6 sobe e desce com x(t).

### E5 · o tranco crítico (alvos 11, 12)
- **Painel:** origem **(−6, −1,5)**; 5/6 u por s (t de 0 a 6 s); 0,75 u por m.
- **E5-1:**
  - bancada crítica com óleo `#F2D16B`: piso y = 2,0, equilíbrio em x = −5,6;
  - martelinho bate (E5-1.p1); o bloco anda por x = 10t e^{−t} m, em escala visual 0,1 u por m, com o selo `ESCALA ×0,1`;
  - curva laranja; máximo `3,68 m EM 1 s`.
- **E5-2:**
  - a bancada sai;
  - a curva do E5-1 fica laranja-clara a 70 %; a nova (2 + 12t)e^{−t} nasce de `2 m`;
  - máximo `5,2 m EM 0,83 s`.

### E6 · a gotinha (alvos 13, 14)
- **E6-1 (adaptação da v1.1: componente horizontal de uma gota lançada na horizontal):**
  - trajetória pontilhada GEO de (−6,8, 2,5) a (−1,6, 2,25), descendo de leve;
  - eixo x horizontal em y = 1,2;
  - setas `v_x` violeta e `−b v_x` HEAT, encolhendo juntas por e^{−t/τ};
  - painel v_x(t) com origem **(−6, −2)**, t em unidades de τ (1 u = τ), v₀ = 2,2 u, marca `τ` no eixo;
  - câmera lenta: τ real = 1,24 ms, no vídeo 1 τ ≈ 1 s, com o selo `CÂMERA LENTA`.
- **E6-2:**
  - eixo z para baixo em x = −0,45; gota em x = −1,0;
  - setas `mg` azul (fixa) e `−bv` HEAT, que cresce até empatar;
  - painel v(t) com origem **(−6, −2)**, 0,45 u por ms, 0,6 u por cm/s, escala linear sem quebra;
  - v = 1,21 + 4,79e^{−t/1,236} cm/s (t em ms);
  - faixa laranja-clara entre a curva e a reta tracejada violeta de v_T = 1,21 cm/s, com `O QUE MORRE` / `O QUE FICA`;
  - marcas `2 ms`, `4 ms`, `6 ms`; câmera lenta como no E6-1.

### E7 · o cubo (alvos 15, 16)
- **Esquema na coluna x = −2:**
  - teto hachurado em y = 3,1, de x = −3,2 a −0,8;
  - recipiente de x = −3 a −1, y de −2,35 a 0,75, com mel;
  - mola do teto até o cubo; cubo de 0,8 u com centro em y = −0,9 (z_eq);
  - eixo z GEO para baixo em x = −4,2;
  - chaves `L₀` (GEO) e `Δ` (laranja) em x = −2,75, com rótulos à esquerda.
- **E7-1:** setas `mg` (para baixo), `F_E` (para cima, curta) e `F_mola` (para cima), azuis, nascendo do centro do cubo (E7-1.p1).
- **E7-2:**
  - as quatro setas acendem com os termos do E7-2.1;
  - no E7-2.2, tracejado GEO `z_eq` em y = −0,9; ficam só `−k u` (azul) e `−b u̇` (HEAT);
  - no E7-2.5, o cubo desce 1 cm exagerado ×10 (0,12 u) e oscila por u(t) = 0,01e^{−0,125t}[cos 2,23t + 0,056 sen 2,23t], com o selo `DESLOCAMENTO EXAGERADO ×10`;
  - o cartão DADOS se recolhe e entra o painel u(t) com origem **(−7, 0)** (divergência), 30 s em 3,3 u, ±1,1 u, e a envoltória HEAT.

### E8 · atrito seco (alvos 17, 18)
- **Física exata:** meios períodos de MHS com centro alternando +d e −d.
  - d = 2,45 cm; ω₀ = 10 rad/s.
  - Extremos 24,5 → −19,6 → 14,7 → −9,8 → 4,9 → 0; para em t = 1,57 s.
  - Use a solução por trechos, não uma exponencial.
- **Painel x(t):** origem **(−6, 1)**; 3,125 u por s (1,6 s em 5 u); 6 u por m. Tracejado GEO do centro do meio período atual (+d no E8-1; alternando no E8-2).
- **Esquema:** piso hachurado em y = −1,9, parede em x = −6,9, equilíbrio em x = −4,0, mesma escala de 6 u por m.
  - Setas vivas: `−kx` azul, com comprimento ∝ força; `f` HEAT, de módulo fixo, que troca de lado quando a velocidade troca e some quando o bloco para.
- **E8-2:**
  - envoltória em duas retas tracejadas HEAT (`RETA`);
  - no E8-2.6, curva viscosa laranja-clara de mesma perda no 1º meio período: γ = 0,710 s⁻¹, x = 24,5 e^{−γt}(cos ω_d t + (γ/ω_d) sen ω_d t), rótulo `EXPONENCIAL`.

### E9 · a mão (alvos 19, 20)
- **Esquema:**
  - mão em (−6,3, 2,7) com a ponta A;
  - mola vertical até a massa (centro em y = 0,2), com ponta B;
  - 1 u = 10 cm (z para baixo na física, desenhado como deslocamento vertical real);
  - a mão anda z_A = 5 sen 2πt cm (seta laranja-clara `z_A`); a massa anda z(t) = 6,64[sen 6,28t − 0,497 sen 12,6t] cm.
- **E9-1:** painel z(t) com origem **(−5, 0,5)** (divergência: o esquema ocupa x ≈ −6,3); 1,35 u por s; 10 u por m. Curvas z_A (laranja-claro fina) e z (laranja cheio).
- **E9-2:**
  - o painel z sai e entra o painel F(t) com origem **(−5, −1)** (divergência), 0,3 u por N;
  - base tracejada `mg` em 4,9 N;
  - F(t) = 4,9 + 1,31 sen 6,28t − 2,64 sen 12,6t;
  - seta `F` azul na mão, com comprimento ∝ F(t).

### E10 · o empurrão que se apaga (alvos 21, 22)
- **Números para desenhar** (o exercício é literal, sem números na tela): ω₀ = 2π rad/s, β = ω₀, em unidades de F₀/k.
- **E10-1:**
  - bancada sem atrito: piso y = 1,75, equilíbrio em x = −5,1;
  - seta F azul, com comprimento ∝ e^{−βt};
  - painel F(t) com origem **(−3, 1,6)**, 2,4 u;
  - painel x(t) com origem **(−6, −1)**, 2 u por s, 1,4 u por F₀/k;
  - x(t) = ½[e^{−βt} − cos ω₀t + sen ω₀t] (unidades de F₀/k).
- **E10-2:**
  - painel x(t) com origem **(−6, 1)**, 1 u por s, até 4,8 s; chave laranja `A_sobra` (1/√2 de F₀/k) à direita;
  - três mini-painéis 1,9 × 1,25 u com origem **(−7, −2,4)**, **(−4,75, −2,4)** e **(−2,5, −2,4)**, legendas acima:
    - `β → 0`: degrau, x = ½(1 − cos);
    - `β = ω₀`;
    - `β → ∞`: pancada, x ∝ sen ω₀t.
  - Força azul e resposta laranja, um mini-painel por linha (E10-2.3 a 2.5).

### E11 · quem paga a conta (alvos 23, 24)
- Valores: m = 0,20 kg; k = 80 N/m; b = 0,40 kg/s; F₀ = 0,50 N (Q = 10).
- **E11-1:**
  - **para desenhar** a decomposição, use ω = 18 rad/s (δ = 25,3°): no ritmo exato C = 0 e a decomposição some. Escreva `ω = 18 rad/s` em GEO 14 px no canto do painel;
  - painel x(t) com origem **(−7, 1)**: dois períodos em 2,8 u; F(t) azul fino; C cos ωt laranja-claro; S sen ωt laranja-escuro; soma laranja;
  - painel P(t) com origem **(−3,4, 0,4)**: parte de C oscilando em torno de zero (laranja-claro fino); parte de S, sempre positiva, em ciano; média tracejada `⟨P⟩`;
  - mini-triângulo dos ponteiros com vértice em (−6,8, −1,9), hipotenusa 1,6 u: F₀ azul, bωA HEAT, cateto azul-gelo, arco δ âmbar.
- **E11-2:**
  - barra ⟨E⟩ dividida em ⟨K⟩ ciano e ⟨U⟩ magenta (iguais), ao lado do painel x(t) (E11-2.1);
  - retângulo HEAT sob uma volta do painel P(t) (E11-2.2);
  - os dois viajam para a fração (E11-2.3);
  - os painéis saem e nasce Q(ω) com origem **(−6, −2)**: 1 u = 12 rad/s (0 a 60); 0,133 u por unidade de Q, cortada em Q = 30;
  - marcas `Q = 10` em ω = 20 e `12,5` em ω = 40.

### E12 · o diapasão (alvos 25, 26)
- **E12-1:**
  - diapasão (escala 0,7) com a caixa em x = −4,6 e base em y = 0,9;
  - `440 Hz · Q = 1.000` em (−2,6, 2,0);
  - painel E(t) com origem **(−6, −2)**: 6 s em 4 u; E/E₀ em 2,6 u; E = e^{−t/0,362};
  - marca `37 %` em τ_E;
  - barra de dB em x = −1,0: 0 dB em y = 1,0, −60 dB em y = −2,0 (linear em dB); marcas `0 dB`, `−4,3`, `−60 dB`;
  - cursor turquesa descendo com o tempo (em t = 2 s está em −24 dB).
- **E12-2:**
  - diapasões (escala 0,55) com as caixas em x = −4,4 e −1,5, base em y = 1,5;
  - painel A/A(f₀) com origem **(−6, −2)**: f de 438 a 442 Hz com 1,2 u por Hz (440 em x = −3,6); altura 2,6 u;
  - curva exata (1/Q)/√((1 − u²)² + (u/Q)²) com Q = 1000; Q = 10 pontilhada laranja-clara (≈ 1,00 na janela);
  - segmento violeta `Δf = 0,44 Hz` em 1/√2; marca `0,215` em 439 Hz;
  - E12-2.p2: volta a cena dos dois diapasões e o da direita, com clipe, mal responde, com `21,5 %` em (−0,75, 2,3).

### S1 e S2
- **S1:**
  - o cartão da receita volta;
  - sob cada pergunta, as etiquetas turquesa dos exercícios em que ela foi decisiva acendem uma a uma, no momento em que a voz cita cada exercício (lista na proposta);
  - no S.5, `Δf = f₀/Q` em moldura turquesa centrada em (0, −3,15).
- **S2:**
  - CTA padrão sozinho (`self.clear()`); depois a prévia;
  - pivôs em (±1,6, 1,9), hastes de 2,6 u, bolas r = 0,3, mola ligando as hastes a 1,4 u do pivô;
  - batimento: θ₁ = θ₀ cos(Δt/2) cos ω̄t, θ₂ = θ₀ sen(Δt/2) sen ω̄t, com θ₀ = 18°, ω̄ = 2π·0,6 rad/s, Δ = 2π·0,05 rad/s;
  - pergunta em y = 2,6; cartão `VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS` em y = −2,62. Nunca sobre a logo.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

**Âncoras com posições a seguir pelo alvo**

| Âncora | Origem(s) / posição |
|---|---|
| H1 | painéis (−5,2, −3,4) e (2,8, −3,4) |
| E3-1, E3-2 | (−6, −2) |
| E4-2 | (−6, −1) |
| E5 | (−6, −1,5) |
| E6-1, E6-2 | (−6, −2) |
| E7-2 | painel u(t) em **(−7, 0)** (a proposta dizia (−6, −1,5), em cima do recipiente); esquema do cubo centrado em x = −2 |
| E8 | (−6, 1) |
| E9-1 | **(−5, 0,5)** |
| E9-2 | painel F em **(−5, −1)**; o painel z sai |
| E10-1 | F em (−3, 1,6) e x em (−6, −1) |
| E10-2 | x em **(−6, 1)**; mini-painéis em y = −2,4 |
| E11-1 | x em (−7, 1) e P em (−3,4, 0,4) |
| E11-2 | (−6, −2) |
| E12-1, E12-2 | (−6, −2) |

**Outras divergências**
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
   - Os pontos de quebra exatos estão nas listas `col(...)` do `qa22e1.py`.
2. **Números de desenho que não vão para a tela:** Q₁ = 5 no E3-1; ω₀ = 2π e β = ω₀ no E10; ω = 18 rad/s no E11-1 (este com rótulo GEO).
3. **Lupa do E3-2** dispensada.
4. **Câmeras lentas e escalas visuais com selo** (H1, E4-1, E5-1, E6, E7-2).

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | rodada 2 completa, pergunta já transformada |
| 02 | A1 | as 12 etiquetas e a seta |
| 03 | H2 | as quatro perguntas |
| 04–26 | E1-1 a E12-2 | última linha da âncora (alvos com rolagem: estado final da rolagem) |
| 27 | S1 | todas as etiquetas + `Δf = f₀/Q` |
| 28 | S2 | prévia completa |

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
| 1 | Fundo e retícula | `background_image` = PNG da Física II. Retícula em x = 960 ± 120n px, erro ≤ 1 px. Origens conforme §4.1 (`grade_v1.txt`). Nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 197 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`; "junto com" não conta). `gatilhos_v1.txt` com o tempo estimado (3 p/s). Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada âncora) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho. `FLASH POR QUADRO` = 0. Nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`), ± 1 % | E1: 3,5 cm no 9º pico; E2: f = 0,393 Hz; E4: x′(0) = 5 m/s e x ≈ 0,25e^{−t} sen 20t; E5: máximos 3,68 m em 1 s e 5,2 m em 0,833 s; E6-2: v_T = 1,21 cm/s e τ = 1,236 ms; E7: z_eq = 2,15 m, ω_d = 2,23 rad/s e metade em 5,5 s; E8: extremos 24,5/19,6/14,7/9,8/4,9/0 e parada em 1,571 s; E9: a = 6,64 cm e F(t) com 1,31 e 2,64 N; E11: ⟨P⟩(ω₀) = 0,3125 W e Q(40) = 12,5; E12: τ_E = 0,362 s e A(439)/A(440) = 0,215 |
| 6 | Gráficos | curvas exatas (fórmulas do §4); pico do E12-2 em 440 Hz com largura a meia altura de amplitude 1/√2 = 0,44 Hz; Q(ω) com mínimo em ω = 20; nenhuma curva cortada na borda (Q(ω) só no topo, de propósito) |
| 7 | Movimento (`tela_parada_v1.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA); % de tela parada **≤ 25 %**; curva nunca pronta no 1º quadro |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PE1–PE4, PS; duração total no `montagem_v1.txt` |
| 9 | Three.js | primitivas do §3; alinhamento ≤ 2 px; custo por quadro registrado; sem sombra/brilho/reflexo; nenhuma câmera em movimento |
| 10 | Selos honestos | `CÂMERA LENTA` / `ESCALA` / `DESLOCAMENTO EXAGERADO ×10` onde o §4 manda; nenhum livro na tela; nenhum selo de nível |
| 11 | Cores | x, z, u, A, a, C₁, C₂ laranja (C cos `#F2A65E`, S sen `#B8692E`); v, ω, f, T, τ, τ_E, Δω, Δf, u violeta; a e g verde; F, F₀, peso, empuxo, J, β azul; k azul-gelo; m e ρ rosa; b, γ, f seco, perda, b v² HEAT (inclusive no expoente); ⟨P⟩, P, K ciano; U magenta; E e Q brancos, Q em moldura turquesa nos resultados; δ âmbar; ℓ, L₀, d GEO; "sen" na tela |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos, unidades e etiquetas ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 13 | Alvos | 28 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte e traço não contam |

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
