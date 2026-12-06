# HANDOFF v2 · yt_0083 · FÍSICA II · EP. 11 · Batimento como troca de energia · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23t2_handoff_v2_completo.zip`.
> **v2 = v1 + auditoria do pacote conferida item a item** (resumo do que mudou no §10; detalhe na proposta v2 §(g)). Se você já começou pela v1, refaça só o que o §10 lista.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v2** (`referencia/fisica2_23t2_narracao_v2.md`, igual à fala da proposta v2 §(b)); ela só marca gatilhos e tempos. A voz só vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0083` · **FÍSICA II · EP. 11** (2.3-T1 = yt_0082 · EP. 10; 2.3-T3 = yt_0084 · EP. 12). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **19:27** de fala (3.502 palavras a 3 palavras/s, 113 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js**, o pêndulo de Wilberforce do B4-3 (§3). A bancada, os pêndulos, o prédio e os ícones são 2D no Manim. Gráficos, setas, rótulos e contas são Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0083_*`:
   - se não existe, crie `videos_longos/yt_0083_batimento_troca_energia/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0083_batimento_troca_energia/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2` ou equivalente).
   - Se não existir: **não crie nada global**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit do **yt_0082** (EP. 10: a bancada de três molas com dois blocos, mesma geometria deste vídeo). Se o yt_0082 ainda não existir no repositório, parta do kit do **yt_0080** ou **yt_0079** (caneta, coluna, cartão/selos, mini-cartão, painéis com cursor, montagem e QA) e desenhe a bancada de dois blocos pela geometria do §4 (a mola e o bloco do kit do EP. 07, 12 cm/u). Para o laço Three.js, `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/` (ou o `threejs/` do yt_0080). **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_23t2_batimento_troca_energia_proposta_v2.md` §(b): âncoras, **fala v2**, **Tela**, **Coluna** e **Palco**. Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem do texto. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. São 24 jpg 1920×1080, `00_folha_contato_v2.jpg` e o gerador `qa23t2_v2.py` + `base23.py` (matplotlib em unidades do Manim; curvas pela solução exata).
   - O alvo 21 (Wilberforce) é um **mock 2D** para posição e cores; o vídeo usa a cena Three.js do §3.
   - Se proposta e `qa23t2_v2.py` divergirem numa posição, **vale o `qa23t2_v2.py`** (lista no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_23t2.py` → `saida.txt` (sympy + scipy, **71/71**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v2 (= proposta v2 §(b)) |
| Aparência e posição | alvos v2 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0083_batimento_troca_energia/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`P3D`**: o Wilberforce em Three.js (§3), com `timeline.json`. Sai primeiro porque o PB4 depende dele.
   2. **`PB1`** (B1-1 a B1-6): calibra fundo, caneta, coluna em x = 0,6, a bancada viva de dois blocos, as miniaturas dos modos, os ponteiros e os painéis x₁(t)/x₂(t) com cursor. Alvos 05–10.
   3. **`PB2`** (B2-1 a B2-3): barras de energia, painel de energia, mola do meio, ritmo da troca. Alvos 11–13.
   4. **`PB3`** (B3-1 a B3-5): setas de força e velocidade, painel dos 90°, potência média, três molas do meio, bancada desafinada. Alvos 14–18.
   5. **`PB4`** (B4-1 a B4-4): pêndulos, som × acoplados, Wilberforce (camada do P3D), prédio. Alvos 19–22.
   6. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–04, 23 e 24.
   7. Por último: `montar.py`, `qa_emendas83.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, ponto-rastro correndo, câmera passeando, fundo animado. (O brilho branco suave da prévia do S2 é o único "brilho" do vídeo e está escrito: é a borda branca do bloco que tem mais energia, sem halo animado.)
4. **Movimento (lições dos previews do EP. 06–08):** movimento vem só da física ou do gatilho.
   - **Bancada viva:** sempre que uma bancada estiver na tela, os dois blocos andam pela solução **exata** `x₁ = A cos(Δωt/2) cos ω̄t`, `x₂ = A sen(Δωt/2) sen ω̄t` (ou pela EDO acoplada por RK4, passo ≤ 1/240 s, com os mesmos valores; as duas dão o mesmo), em 1×. O relógio da bancada é contínuo **dentro** de cada âncora; em âncoras que mostram um instante específico (B1-1 congelada no puxão, B3-2 começo do movimento), a âncora diz.
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor t junto com o bloco (linha fina pontilhada ligando o bloco à ponta da curva no B1-5), em 1×. A curva **nunca** está pronta no 1º quadro da âncora.
   - **A caneta ocupa a âncora toda:** cada linha da conta é escrita sem pressa e termina perto do gatilho da linha seguinte; a última linha da âncora termina em ≥ 80 % da duração da âncora. Não crie pulso, tracer ou ponto correndo para "mexer a tela".
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (bancada do B1-5 para o B1-6, painéis) fica parado no mesmo lugar e não pisca.
   - Barras de energia se mexem com a física (§4). Relógios e contadores sobem em tempo real.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** paredes, equilíbrios dos blocos, origens de gráfico e centros caem nos **cruzamentos inteiros** da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; mini-cartão `ENSINO MÉDIO` ≥ 14 px; etiquetas das miniaturas ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Você tem liberdade, e o pedido é que use, para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** bancada (paredes, molas, a mola do meio fina com mais espiras, blocos), barras de energia, miniaturas dos modos, ponteiros, pêndulos, diapasões, prédio com a massa e os amortecedores, a fileira da prévia. Redesenhe com mais capricho: proporções, espessuras, cantos, detalhes de construção, profundidade sutil por tom (não por sombra).
- **Gráficos e Wilberforce:** espessura e suavidade das curvas e envoltórias, preenchimentos do painel de energia, eixos, marcas; mola helicoidal, massa, braços e porcas do Three.js.
- **Animação:** easing, ritmo dos cursores, a soma das miniaturas no B1-1, o giro dos ponteiros, a troca de pergunta do H1, a troca de lado do arco de 90° no B3-3.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas para respirar melhor, desde que nada se sobreponha.

O que **não** muda com essa liberdade: a física e os números (solução exata, valores do §4), as paredes, equilíbrios e origens do §4.1 na retícula, a coluna em x = 0,6, a paleta das grandezas, a ordem dos gatilhos, a conta inteira na caneta e a lista do §8. Liberdade de acabamento não é licença para efeito novo. Registre no relatório o que você melhorou em relação aos alvos.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 19 min, 960×540, 15 fps) | `renders/v1/yt_0083_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js + `timeline.json` | `threejs/` e `renders/v1/wilberforce/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 24 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0083_batimento_troca_energia/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k83.py                   (kit: bancada de dois blocos e três molas em 12 cm/u com escala s e mola do meio
                            fraca/forte; solução exata e RK4; barras de energia; painel em t com cursor e envoltórias;
                            ponteiros; caneta, coluna, cartão/selos, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB4, PS)
  threejs/                 (cena.html do Wilberforce, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa83.py · qa_emendas83.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 11**
# BATIMENTO COMO TROCA DE ENERGIA
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.3 Osciladores acoplados
modulo: 2.3-T2 (teoria)
referencia: Moysés vol. 2 cap. 4 §4.6 (p. 88–94, em especial (4.6.18)–(4.6.24) e p. 91–92); Sears vol. 2 §16.7 (batimentos); Feynman vol. 1 §48-7 e §49-4 (consulta)
3d_threejs: pêndulo de Wilberforce no B4-3 (sobe-desce ↔ giro; dois modos em hélice)
solido_3d: nenhum do arsenal Blender (mola helicoidal com massa e braços, geometria nova)
valores: m = 0,50 kg; k = 8,0 N/m; κ = 1,0 N/m (mola do meio fraca); A = 6 cm; ω₁ = 4,00 rad/s; ω₂ = √20 = 4,472 rad/s; ω̄ = 4,236 rad/s; Δω = 0,4721 rad/s; passagem π/Δω = 6,654 s; ida e volta 13,31 s; E = 16,2 mJ
## Estado
(uma linha por lote)
```

## 3. Lote P3D: o pêndulo de Wilberforce em Three.js

**O que só o 3D mostra:** a troca de energia entre dois movimentos que não estão no mesmo plano, um de translação (sobe e desce) e um de rotação (gira em torno do eixo da mola), e os dois modos normais como duas hélices de sentidos opostos.

**Física do movimento (números de desenho; NÃO vão para a tela nem para a fala):**
- `m z̈ = −k z − (ε/2) θ`, `I θ̈ = −δ θ − (ε/2) z`, com m = 0,5 kg, k = 8 N/m, I = 1,0·10⁻⁴ kg·m², δ = 1,6·10⁻³ N·m, ε = 0,0267 N (afinado: √(k/m) = √(δ/I) = 4,0 rad/s). Integre por RK4 (passo ≤ 1/240 s). Condição inicial: z(0) = −6 cm (abaixo do equilíbrio), θ(0) = 0, velocidades zero. (A verificação 11d–11e usa z(0) = +6 cm; o resultado é o mesmo por simetria, só o sentido do giro inverte.)
- Resultado esperado (verificação 11d–11e): em ~6,6 s o sobe-desce praticamente zera e o giro chega a ≈ 243°; em ~13,3 s volta tudo para o sobe-desce. Δω ≈ 0,47 rad/s, o mesmo ritmo da bancada, de propósito.
- Modos (B4-3.p2): com u = √m z e w = √I θ, modo 1 u = w (sobe girando num sentido), modo 2 u = −w (sobe girando no outro). Nas miniaturas, cada modo anda puro, com amplitude 3 cm e o giro correspondente, e deixa um **rastro de hélice fino** (uma linha 3D fina, sem brilho) traçado por um ponto na ponta de um braço, por 2 voltas.

**Geometria (unidades de mundo = unidades do Manim, escala 1 u = 12 cm como a bancada):**
- Suporte no teto: barra aço `#7A8696` de 2,4 u em y = 2,75, centrada em x = −3,6.
- Mola helicoidal vertical aço, raio 0,3 u, ~16 espiras, do suporte até o topo da massa (comprimento no equilíbrio 2,4 u; estica e encolhe com z, espiras uniformes; a mola também gira junto com θ na ponta de baixo, torcendo suavemente ao longo do comprimento).
- Massa: cilindro de eixo vertical, raio 0,35 u, altura 0,5 u, cor do bloco `#2A3442` com aresta rosa `#FF7EB6`; centro no equilíbrio em (−3,6, 0,1). Dois braços horizontais (cinza GEO `#B8C4DA`, 1,3 u para cada lado) com duas porcas esféricas (r = 0,12 u) nas pontas.
- Material `MeshBasicMaterial`/`MeshLambert` suave sem sombra projetada, sem brilho, sem reflexo, sem névoa.

**Câmera:** perspectiva leve (fov 30°), **fixa**: três quartos, azimute 35°, elevação −8° (levemente de baixo), enquadrando a massa e os braços inteiros no giro máximo; a massa no equilíbrio projetada em (−3,6, 0,1) da tela. A câmera não se move no B4-3. Fundo transparente sobre o fundo da Física II; a retícula sai em fade enquanto o 3D está na tela (padrão §1). A coluna fica à direita, em Manim.

**Camada Manim por cima (presa ao `timeline.json`):** duas barras à direita da cena, em x = −1,3 e −0,3, y de −2,2 a −0,2: `SOBE E DESCE` (borda laranja `#D2823A`, miolo branco ∝ ½ k z² + ½ m ż²) e `GIRA` (borda âmbar `#FFC24D`, miolo branco ∝ ½ δ θ² + ½ I θ̇²), normalizadas pela energia inicial e **limitadas a [0, 1]** (o termo de acoplamento ½ ε z θ deixa uma folga de menos de 1 %, que não pode aparecer como barra passando do topo). Um arco âmbar fino com seta embaixo da massa indica o sentido do giro quando |θ̇| é grande (some quando o giro para).

**Render:** PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, z, θ, as duas energias normalizadas e as coordenadas de tela (px a 1080p) do centro da massa e das duas porcas. As barras e o arco do Manim ficam sincronizados com erro ≤ 1 quadro, e qualquer rótulo preso à massa com erro ≤ 2 px (`alinhamento3d_v1.txt`).

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **Valores congelados:** m = 0,50 kg, k = 8,0 N/m, κ = 1,0 N/m, A = 6 cm. ω₁ = 4,000; ω₂ = 4,4721; ω̄ = 4,2361; Δω = 0,47214 rad/s. Passagem π/Δω = 6,654 s; ida e volta 13,31 s; período rápido 1,483 s. E = 16,2 mJ. Desafinado: bloco 2 de 0,60 kg (máximo 54 % da energia passa) e de 0,55 kg (80 %), pela EDO.
- **Bancada (geometria do EP. 10, 12 cm por unidade, deslocamentos em escala real):** faces das paredes em **x = −7,0 e x = 0,0** (paredes de 0,3 u de espessura para fora, altura 1,5 u); **blocos 0,8 × 0,8 u, equilíbrio do bloco 1 em x = −5 e do bloco 2 em x = −2**; molas de parede com 1,6 u e mola do meio com 2,2 u no equilíbrio. **Mola do meio fraca**: azul-gelo `#9CC7FF`, traço fino, ~16 espiras (a forte do EP. 10, se aparecer, é aço com 9 espiras). Rótulos `k`, `κ`, `k` azul-gelo acima das molas; `m` rosa nos blocos; `1`/`2` embaixo dos blocos em laranja-claro/laranja-escuro. Piso **y = 0** com a bancada sozinha (H1) e **y = 1** com painel embaixo. Versão reduzida: escala s a partir de (ox, piso), x_tela = ox + s·X.
- **Barras de energia:** acima dos blocos (x = −5 e −2), de y = piso + 1,05 a piso + 2,2 (v2: mais baixas; com piso 1 o topo fica em 3,2 e não cruza o título), miolo branco, borda laranja-claro/laranja-escuro; seguem `Eᵢ = ½ m vᵢ² + ½ (k + κ) xᵢ²` normalizado por E (é a contabilidade exata do B2-2; a barra tem uma ondulação pequena de até 3 % de E, **não** suavize). Rótulos `E₁`, `E₂` à direita do topo de cada barra.
- **H1:** sem o cabeçalho do canto (a pergunta grande é o título do gancho; o cabeçalho de duas linhas nasce no A1). Bancada piso y = 0; H.p1: a mola do meio forte (aço) sai para cima e entra a fraca (azul-gelo), com `MOLA DO MEIO FRACA` em (−3,5, −0,55); H.p2: o bloco 1 vai a +6 cm (0,5 u; seta laranja-claro `6 cm` em y = −1,05) e solta. Pergunta do topo em (−3,5, 3,05), fixa no H.1–H.3; no H.4 vira a segunda por `TransformMatchingStrings`. Relógio violeta em (4,5, 2,0). Linha da coluna centrada em (3,5, −0,8).
- **A1:** título (padrão do template) e retomada (nas raízes, m rosa, k e κ azul-gelo, números brancos): duas miniaturas (escala 0,55, piso y = −0,6, ox = −0,2 e ox = 4,6) balançando em modo puro (em fase com ω₁, em oposição com ω₂, amplitude 6 cm), setas laranja; etiquetas em y = −1,75 e os valores em y = −2,45.
- **R1:** cartão grande (x de −4,6 a 4,6, y de −2,3 a 2,6) com três linhas e ícones simples à esquerda (dois diapasões **de pé**, haste embaixo e garfo aberto para cima, volume subindo e descendo, sinal de igual); no R.4 entra o selo `ENSINO SUPERIOR: QUEM BATE AQUI? E PARA ONDE VAI A ENERGIA?` em (0, −1,85); depois o cartão sai.
- **Mini-cartão `ENSINO MÉDIO`:** slot fixo no canto superior direito abaixo da marca d'água (x de 4,3 a 7,1, topo em y = 3,35), como no alvo 13. Entra no gatilho do ✓ (B2-3.4: linha 3; B4-2.3: linhas 1 e 2), fica ~3,5 s e sai. **Nesse intervalo a coluna começa na linha 1 (y = 1,75)**, nunca embaixo do cartão.
- **B1-1:** bancada piso y = 1 **congelada** no puxão (bloco 1 em +0,5 u). Miniaturas (escala 0,48, piso y = −2,0, ox = −3,95 e ox = 0,0) congeladas: em fase com os dois em +3 cm, oposição com +3 e −3 cm; `+` entre elas; setas laranja visíveis dos deslocamentos sobre os blocos das miniaturas (y ≈ −1,42); legendas em y = −2,55 e −3,15. B1-1.p1: as miniaturas sobem, se sobrepõem à bancada (escala 1) e os deslocamentos se somam (o bloco 1 da bancada recebe as duas setas de 3 cm encadeadas; o bloco 2, +3 e −3 se anulando).
- **B1-2:** miniaturas na esquerda (escala 0,55, ox = −3,0, pisos 1,4 e −1,6) balançando cada uma no seu ritmo; relógio de cada uma (círculo r = 0,32 u em (−0,6, 1,85) e (−0,6, −1,15), ponteiro âmbar). Coluna normal.
- **B1-3:** círculo de referência centro **(−4, −0,3)**, raio 1,5 u (= A/2, escala 1 u = 2 cm). Dois ponteiros laranja `#D2823A` girando anti-horário (ω₁ e ω₂, rótulos violeta na ponta); arco âmbar entre eles; contadores `VOLTAS: 4,24` e `VOLTAS: 4,74` embaixo (y ≈ −2,3) e o selo `MEIA VOLTA A MAIS` abaixo deles (y ≈ −2,95, longe das etiquetas ω dos ponteiros) quando chega a 180°. À direita do círculo (x ≈ −2,05): o **comprimento** da soma e o da diferença dos ponteiros, que são as amplitudes lentas (não as posições): um ponto laranja-claro com `SOMA: A₁ = 0` e uma seta laranja-escuro de comprimento 2 × 1,5 = 3 u = A, paralela aos ponteiros, com `DIFERENÇA: A₂ = A` e `(COMPRIMENTOS)` GEO 12 px. Ao longo do B1-3.p1 a seta da diferença cresce e gira junto com os ponteiros, e a da soma encolhe até virar o ponto. (Na passagem a posição x₂ é só ≈ 0,09 A; verificação 12c–12e.) B1-3.p1: tempo 0 → 6,65 s em 1× (os ponteiros terminam opostos: soma 0, diferença A); B1-3.p2: segue até 13,3 s (alinham de novo).
- **B1-4:** tudo na coluna larga (x de −7,3 em diante, linhas em y = 2,4; 1,55; 0,7; −0,05; −0,85) e os dois resultados emoldurados em (−3,2, −1,95) e (3,2, −1,95). `EXATO, PARA QUALQUER MOLA DO MEIO` em (0, −3,0). (A proposta deixava o palco dos ponteiros pequeno em cima: no alvo ele sai, para a conta caber inteira sem encolher.)
- **B1-5:** bancada piso y = 1, viva. Painéis com **origem (−7, −0,5)** para x₁ e **(−7, −2,5)** para x₂, 1 u = 2 s no tempo, 6 cm = 0,75 u, altura ±0,9 u; curvas traçadas por cursor junto com os blocos (v2: **sem** linha diagonal bloco→curva; um cursor vertical fino pontilhado em t atravessa os dois painéis, um ponto na cor do bloco na ponta de cada curva e um tracinho na base de cada bloco); envoltórias ±A|cos(Δωt/2)| e ±A|sen(Δωt/2)| tracejadas finas na cor do bloco. B1-5.p2: faixa âmbar (20 %) vertical em t = 6,65 s (x = −3,67) nos dois painéis.
- **B1-6:** painéis estendidos até 13,9 s, agora com **origem (−7, −0,6)** para x₁ e (−7, −2,5) para x₂, altura ±0,8 u, rótulos x₁/x₂ à esquerda do eixo (x = −7,5); chaves violeta `PASSAGEM` (0 → 6,65 s) e `E A VOLTA` (6,65 → 13,3 s) em y = 0,35, rótulos brancos 12 px em y = 0,56 (`E A VOLTA` centrado em x = −3,0, para não cair sobre o `2` da bancada).
- **B2-1:** bancada piso y = 1 com barras; painel de energia com **origem (−7, −3)**, 1 u = 2 s, altura 2,4 u = E, E₁ (laranja-claro 35 %) e E₂ (laranja-escuro 35 %) empilhadas, linha branca de E; traçado por cursor. A pilha (exata) passa da linha e volta numa ondinha de até ~6 % de E (é o −κ x₁ x₂, verificação 12g): **não suavizar**, a fala do B2-1 aponta para ela e o B2-2 explica.
- **B2-2:** bancada piso y = 1 **congelada no puxão** (o B2-2.1 fala do instante do puxão); moldura azul-gelo na mola do meio (x de −4,0 a −2,45, y de 1,05 a 1,9); barra pequena `E_κ` em x = −3,5 **acima da moldura**, na mesma altura das barras E₁ e E₂ (y de 2,05 a 3,2), começando em 1/9 de E; quando a bancada solta (depois do B2-2.1), a barra pequena oscila rápido perto de zero. `A MOLA DO MEIO GUARDA NO MÁXIMO 1/9 DE E (NO PUXÃO)` em (−3,5, −0,6), GEO 14 px. B2-2.1 termina em `= 16,2 mJ` (exato, não ≈).
- **B2-3:** painel de energia ampliado com **origem (−7, −2,6)**, 1 u = 4 s (0 a 27 s em 6,75 u), altura 3,6 u = E; E₁ e E₂ como curvas cheias por cursor; linha E tracejada; chave violeta `2π/Δω` de 0 a 13,31 s acima do topo; rótulos `E₁` e `E₂` nos vales de cada curva (x = −5,34 e −3,67, y = −2,3), fora das curvas. Mini-cartão com ✓ no B2-3.4. Coluna nas linhas 1, 2, 3, 5 e 6.
- **B3-1:** bancada piso y = 1, viva, no começo do movimento (t de 1,5 a 4 s, quando o bloco 2 já balança visivelmente). Seta da força da mola do meio no bloco 2 (azul `#5AA2FF`, y = 0,55, comprimento ∝ κ(x₁ − x₂), rótulo `F₂`) e seta da velocidade (violeta, y = 2,3, ∝ v₂, rótulo `v₂`). `O MOTOR DO BLOCO 2 É O BLOCO 1` em (−3,5, −0,6), GEO 16 px. Coluna com 5 linhas (B3-1.5 nova).
- **B3-2:** painel de três ciclos rápidos com **origem (−7, −0,6)**, 1 u = 0,5 s, x₁ (laranja-claro) e x₂ (laranja-escuro, pequeno e crescendo), por cursor; painel v₂ com **origem (−7, −2,75)**; fios âmbar verticais nos picos de x₁ **a partir do segundo** (em t = 0, v₂ = 0; o fio ali contradiria a frase) (B3-2.p1); seta âmbar `90°` do pico de x₁ ao pico de x₂ (y = 0,45). Bancada mini (escala 0,5, ox = −3,4, piso y = 2,0) com as setas F₂ e v₂ sempre para o mesmo lado.
- **B3-3:** painéis x₁, x₂ comprimidos (eixos em y = 1,9 e 0,6, altura ±0,45 u) e painel ⟨P⟩ ciano com **origem (−7, −1,6)** (1 u = 2 s, pico 1,1 u = 3,81 mW), área ciano 15 %, por cursor. Envoltórias **com sinal** (±A cos(Δωt/2) e ±A sen(Δωt/2), tracejadas, cruzando o eixo em X em vez de rebater em |cos|), para o "A₁ < 0" ser visível. Tracejado âmbar vertical em 6,65 s; rótulos `2 ATRÁS` / `1 ATRÁS` (âmbar) e `DO 1 PARA O 2` / `DO 2 PARA O 1` (ciano). B3-3.p1: o arco/etiqueta troca de lado no zero.
- **B3-4:** três bancadas pequenas (escala 0,55, ox = −1,2, pisos 1,6; −0,15; −1,9), κ = 0,5 / 1,0 / 2,0 N/m (espessura da mola do meio proporcional, rótulo κ acima da barra em y = piso + 1,35), **barras dos dois blocos** em cada uma (exatas; no alvo, t = 3 s nas três: o bloco 1 da de baixo já quase vazio), tempos `12,9 s`, `6,65 s`, `3,49 s` em violeta em x = −0,3. Coluna com **8 linhas** (LIN 0 a 7): B3-4.1 e .2 a leitura da energia (aproximada), .3 e .4 a dos modos (exata; .4 é sublinha do mesmo gatilho), .5 emoldurada (`Δω = κ/(m ω̄)` 30 px, moldura de LIN − 0,36 a LIN + 0,40, sem encostar nas vizinhas, `EXATO` turquesa à direita), .6 número, .7 acoplamento fraco.
- **B3-5:** duas bancadas (escala 0,8, ox = −0,6, pisos 1,4 e −2,0), blocos com `m₁` e `m₂`; a de baixo com o bloco 2 de 0,60 kg (lado 0,85 u, borda rosa mais grossa); barras dos dois blocos; tracejado branco no máximo da de baixo com `54 %`; etiquetas `0,50 kg E 0,50 kg` e `0,50 kg E 0,60 kg` **embaixo** de cada bancada (centradas em x = −3,4, y = 0,85 e −2,55), sem cruzar barra; `SIMULAÇÃO` GEO 12 px em (−3,4, −3,05). Coluna com o símbolo, não o número, dentro da raiz: `√((k + κ)/m₂)` e o valor de m₂ antes. Curvas e barras pela EDO (RK4).
- **B4-1:** barra do teto de x = −6 a −1 em y = 3,0; pivôs em x = −5 e x = −2; fios de 3,0 u (cinza GEO); massas r = 0,28 rosa; mola fraca azul-gelo entre os fios a 2,4 u do pivô; seta `g` verde à esquerda; rótulo `ℓ` GEO. B4-1.p1: puxa o 1 (0,12 rad) e solta; a mesma troca pela solução exata com ω₁ = 4 rad/s (o desenho não mostra ℓ numérico).
- **B4-2:** palco dividido por uma linha GEO 50 % em x = 0. Esquerda `SOM`: diapasões **de pé** em x = −5,2 e −2,8 (`439 Hz`, `441 Hz`), UMA curva laranja (soma) com envoltória, por cursor; etiqueta B4-2.1 `UMA CURVA: A SOMA` em (−4, −1,65); `f₂ − f₁ = 2 Hz` em (−4, −2,4). Direita: título `ACOPLADOS` em (2,0, 2,9) (à esquerda do mini-cartão), bancada mini (escala 0,45, ox = 4,0, piso 1,0) e DUAS curvas (x₁ em y = 0, x₂ em y = −1,4, rótulos à esquerda em x = 0,35), por cursor; etiqueta B4-2.2 `DUAS CURVAS EM QUADRATURA` em (4, −2,3). B4-2.3 `NOS DOIS: f₂ − f₁` em (0, −3,15). Mini-cartão no slot fixo com as linhas `DOIS SONS PRÓXIMOS` e `VOLUME SOBE E DESCE`, ✓ nas duas no B4-2.3.
- **B4-3:** §3.
- **B4-4:** silhueta de prédio (trapézio GEO de x −5,0/−3,0 na base a −4,75/−3,25 no topo, y de −3,3 a 2,6); massa pendurada no topo (fio de 2,5 a 1,5, massa r = 0,25 em (−4,0, 1,3)) presa a dois amortecedores HEAT pequenos; seta `vento` GEO. O prédio balança (inclinação pequena pela solução de dois osciladores acoplados com amortecimento leve na massa: escolha números de desenho que mostrem a energia indo do prédio para a massa e depois para o calor em ~10 s, sem número na tela). Barras `PRÉDIO` (GEO), `MASSA` (rosa), `CALOR` (HEAT, esta só enche) em x = −1,9; −1,0; −0,1. `MESMO RITMO DO PRÉDIO` âmbar em (−4,0, 2,95).
- **S1:** bancada piso y = 1 viva com barras; painéis x₁ e x₂ com origem **(−7, −0,6)** e **(−7, −2,6)** (altura ±0,8 u); coluna nas linhas 0, 1, 3 e a moldura do Δω na linha 5.
- **S2:** CTA em dois tempos (padrão). Depois a prévia: `PRÓXIMO VÍDEO` turquesa em y = 2,6; fileira de cinco blocos (0,7 u) com molas **todas iguais** (aço) entre paredes em x = −6,3/−6,0 e 6,0/6,3, piso y = −0,3; o primeiro puxado; a energia passa de bloco em bloco (EDO de 5 massas, **todas as 6 molas com k = 8,0 N/m**, m = 0,5 kg; a v1 tinha pontas mais duras que o meio e a energia ficava presa); a borda branca (traço 4 px, opacidade ∝ energia do bloco) marca onde a energia está. Pergunta `E SE FOSSEM TRÊS MASSAS? E CEM?` em (0, −1,5). A prévia nunca se sobrepõe à logo.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo) e tabela da retícula

| Âncora | Paredes / equilíbrios / origens |
|---|---|
| todas com bancada | paredes x = −7 e 0; blocos em x = −5 e −2; piso y = 0 (H1) ou y = 1 |
| A1 | miniaturas escala 0,55, piso −0,6, ox −0,2 e 4,6 |
| B1-1 | bancada piso 1; miniaturas escala 0,48, piso −2, ox −3,95 e 0 |
| B1-2 | miniaturas escala 0,55, ox −3, pisos 1,4 e −1,6 |
| B1-3 | círculo centro (−4, −0,3), r = 1,5 |
| B1-4 | sem palco (a proposta deixava os ponteiros pequenos; saíram para a conta caber) |
| B1-5 | painéis (−7, −0,5) e (−7, −2,5) |
| B1-6 | painéis (−7, −0,6) e (−7, −2,5), altura ±0,8 |
| B2-1 | painel de energia (−7, −3) |
| B2-3 | painel de energia (−7, −2,6), 1 u = 4 s |
| B3-2 | painéis (−7, −0,6) e (−7, −2,75), 1 u = 0,5 s |
| B3-3 | eixos x₁/x₂ em y = 1,9 e 0,6; ⟨P⟩ (−7, −1,6) |
| B3-4 | bancadas escala 0,55, ox −1,2, pisos 1,6; −0,15; −1,9 |
| B3-5 | bancadas escala 0,8, ox −0,6, pisos 1,4 e −2,0 |
| B4-1 | pivôs (−5, 3) e (−2, 3) |
| B4-2 | divisória x = 0 |
| B4-3 | massa no equilíbrio em (−3,6, 0,1) da tela |
| S1 | painéis (−7, −0,6) e (−7, −2,6) |

Outras divergências:
1. **Mini-cartão** no canto superior direito com a coluna começando na linha 1 enquanto ele está na tela (§4).
2. **Sublinhas** (mesmo gatilho, a seguinte desce 0,75 u): B1-4.3, B1-4.4 (na coluna larga do B1-4 elas cabem numa linha só a partir de x = −7,3; quebre só se passar de x = 7,6 u), B2-2.3 (`E₁ + E₂ − κ x₁ x₂ = E` / `Eᵢ = ½ m vᵢ² + ½ (k + κ) xᵢ²`), B3-2.3 (`⟨κ x₁ v₂⟩ = κ ω̄ A₁ A₂ ⟨cos²⟩` / `= ½ κ ω̄ A₁ A₂ > 0`), B3-4.4 (`(ω₂ − ω₁)(ω₂ + ω₁) = 2κ/m` / `⇒ Δω · 2ω̄ = 2κ/m`). Outras linhas que passarem de x = 7,6 u em 1080p quebram também.
3. **H1:** coluna centrada em (3,5, −0,8); relógio em (4,5, 2,0).
4. **B2-2:** bancada congelada no puxão durante o B2-2.1 (a proposta não dizia); solta no B2-2.p1.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | logo depois do H.p2 (bloco 1 em +6 cm, H.1 escrita) |
| 02 | H1 | t = 6,65 s com a pergunta já transformada (H.4) |
| 03 | A1 | retomada (título já no canto) |
| 04 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 05 | B1-1 | antes do B1-1.p1 (miniaturas embaixo), última linha escrita |
| 06 | B1-2 | última linha |
| 07 | B1-3 | t = 6,65 s, ponteiros opostos, última linha |
| 08 | B1-4 | os dois resultados emoldurados |
| 09 | B1-5 | t = 9 s, última linha |
| 10 | B1-6 | t = 13,3 s, última linha |
| 11 | B2-1 | t = 4,4 s, última linha |
| 12 | B2-2 | no puxão (barra E_κ em 1/9), última linha |
| 13 | B2-3 | última linha + mini-cartão ✓ linha 3 |
| 14–18 | B3-1 a B3-5 | última linha |
| 19–20 | B4-1, B4-2 | última linha |
| 21 | B4-3 | giro perto do máximo (mock 2D no alvo; o still vem do Three.js) |
| 22 | B4-4 | última linha |
| 23 | S1 | as três linhas |
| 24 | S2 | prévia completa |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1:** `x₁(0) = A, x₂(0) = 0` → definições `q₁ = (x₁ + x₂)/2`, `q₂ = (x₁ − x₂)/2` → `q₁(0) = (A + 0)/2 = A/2` → `q₂(0) = (A − 0)/2 = A/2` (os valores voam da bancada congelada).
- **B1-2:** `q₁ = (A/2) cos ω₁t, q₂ = (A/2) cos ω₂t` → `x₁ = q₁ + q₂ = …` → `x₂ = q₁ − q₂ = …` → conferência em t = 0 com ✓.
- **B1-3:** `(ω₂ − ω₁) t = π` → `t = π/(ω₂ − ω₁)` → `A₁ = 0, A₂ = A` (amplitudes, v2).
- **B1-4.1 → 4.7:** definições de ω̄ e Δω → ω₁ e ω₂ em função delas → cosseno da diferença aberto → cosseno da soma aberto → soma (os termos com sen cancelam por glyph map) e diferença (os com cos cancelam) → `x₁ = A cos(Δωt/2) cos ω̄t` (o 2 corta com o ½ por glyph map) → `x₂ = A sen(Δωt/2) sen ω̄t`.
- **B1-6:** ω₁ e ω₂ com `√20` → ω̄ e Δω → `π/Δω ≈ 6,65 s` → `2π/Δω ≈ 13,3 s`.
- **B2-1:** `E = ½ m ω² (amplitude)²` → E₁ com `A₁²` e depois com `A² cos²` → E₂ → soma com `(cos² + sen²)` antes de virar 1.
- **B2-2:** `E = ½ k A² + ½ κ A² = ½ (k + κ) A² ≈ 16,2 mJ` → a energia da mola do meio aberta em três pedaços → contabilidade exata (duas sublinhas) → `⟨x₁ x₂⟩ = 0`.
- **B2-3:** `cos² = ½(1 + cos Δωt)` → período `2π/Δω` → `f_troca = Δω/2π = f₂ − f₁` → ✓ no mini-cartão → número da bancada.
- **B3-1:** `F₂ = κ(x₁ − x₂)` → `P = F v` → `P₂ = F₂ v₂ = κ x₁ v₂ − κ x₂ v₂` → `κ x₂ v₂ = d/dt(½ κ x₂²)` → `COM O Eᵢ DE ANTES: dE₂/dt = κ x₁ v₂ (EXATO)` (v2: a v1 escrevia dE₂/dt com os dois pedaços, o que contradiz o E₂ do B2-2).
- **B3-2:** fases (`sen = cos(· − 90°)`) → `v₂ ∝ cos ω̄t` → média com `⟨cos²⟩` escrito (sublinha) → `= ½ κ ω̄ A₁ A₂ > 0`.
- **B3-3:** `A₁ A₂ = A² cos sen = ½ A² sen Δωt` → `⟨P⟩ ≈ ¼ κ ω̄ A² sen Δωt` → virada da fase → `⟨P⟩ < 0`.
- **B3-4:** leitura da energia: `E₂ ≈ E sen²(Δωt/2) ⇒ dE₂/dt = ½ E Δω sen Δωt` → `½ E Δω = ¼ κ ω̄ A², E ≈ ½ m ω̄² A² ⇒ Δω ≈ κ/(m ω̄)`; depois a exata: `ω₂² − ω₁² = (k + 2κ)/m − k/m = 2κ/m` (o `k/m` risca por glyph map) → diferença de quadrados `(ω₂ − ω₁)(ω₂ + ω₁)` → `Δω · 2ω̄ = 2κ/m` → `Δω = κ/(m ω̄)` (o 2 corta) → número com ✓.
- **B3-5:** os dois ritmos próprios com a raiz escrita → resultado da simulação (texto) → conclusão.
- **B4-1:** equação do pêndulo → `k → m g/ℓ` (troca por glyph map) → ω₁ e ω₂ → mesma Δω.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `A` e `0` da bancada congelada (B1-1.1), `3 cm` das miniaturas (B1-1.3/1.4), `ω₁`/`ω₂` das etiquetas das miniaturas (B1-2.1), `π` do ângulo âmbar (B1-3.2), `x₁` e `x₂` dos resultados do B1-4 para o B1-5, `κ` da mola do meio (B3-1.1), o `¼ κ ω̄ A²` do B3-3.2 para o B3-4.2, `Δω = κ/(m ω̄)` do B3-4.5 para o B4-1.4 e para o S1.

## 6. QA (rode `qa83.py`, `qa_emendas83.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; paredes, equilíbrios e origens conforme §4.1 (`grade_v1.txt`); nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 113 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta; a última linha de cada âncora termina em ≥ 80 % da âncora |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | prévia do S2 com as 6 molas iguais (k = 8,0 N/m). Bancada: x₁(0) = 6 cm, x₂(0) = 0; em t = 6,654 s a energia do bloco 1 ≤ 1 % de E e a do bloco 2 ≥ 99 %; em 13,31 s tudo de volta (bloco 1 ≥ 99 %); E₁ + E₂ − κ x₁ x₂ constante (variação < 0,1 %); nada encosta (molas nunca menores que 0,6 u). Desafinado: máximo do bloco 2 = 54 % ± 2 % (0,60 kg). Wilberforce: sobe-desce → giro ≥ 99 % em ~6,6 s, giro máximo 243° ± 5°, barras limitadas a [0, 1]. Pêndulos: mesma troca (passagem 6,65 s ± 1 %) |
| 6 | Gráficos | envoltórias passam pelos picos das curvas (erro ≤ 2 px); zero da envoltória de x₁ e máximo da de x₂ em t = 6,654 s (x = −3,673 nos painéis de 1 u = 2 s); ⟨P⟩ troca de sinal em 6,65 s; pico de ⟨P⟩ = 3,81 mW (≈ 1,1 u); nenhuma curva cortada na borda do painel |
| 7 | Movimento (`tela_parada_v1.txt`) | política do EP. 08 v3: listar todo trecho ≥ 4 s com diferença < 30 px e a razão (conta no fim da âncora / gráfico pronto / CTA). Falha só se houver trecho ≥ 6 s parado **antes** de a última linha da âncora terminar. Bancada sempre andando quando está na tela (exceto as congeladas do B1-1 e do B2-2.1, que a âncora pede). Nada de pulso ou tracer para "mexer a tela" |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB4, PS; duração total no `montagem_v1.txt` |
| 9 | Three.js | física do §3 (RK4); câmera fixa; barras e arco do Manim sincronizados (≤ 1 quadro) e presos ≤ 2 px; rastros de hélice só nas miniaturas dos modos; custo por quadro registrado; sem sombra/brilho/reflexo |
| 10 | Ponte | cartão R1 com selo GEO; mini-cartão com ✓ turquesa na linha 3 (B2-3.4) e nas linhas 1 e 2 (B4-2.3); nenhum livro na tela |
| 11 | Cores | x₁ `#F2A65E`, x₂ `#B8692E`, q, A, A₁, A₂ `#D2823A`; ω₁, ω₂, ω̄, Δω, f, T violeta; k e κ azul-gelo; m rosa; F₂ azul; ⟨P⟩ ciano; 90° e faixas de passagem âmbar; E, E₁, E₂ brancos; g verde; ℓ GEO; HEAT só nos amortecedores do B4-4; **dentro de uma fórmula, só ω, ω̄, Δω, ω₁, ω₂, f e v em violeta: cos, sen, t, números, parênteses e /2 em branco**; "sen" na tela (nunca "sin"); textos auxiliares em MAIÚSCULAS |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos/unidades 16 px; mini-cartão e etiquetas das miniaturas ≥ 14 px); nenhuma linha além de x = 7,6 u; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 13 | Alvos | 24 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a cena Three.js (Wilberforce: geometria nova, nada portado do arsenal), a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`; de qual unidade veio o kit (yt_0082, yt_0080 ou yt_0079).

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (inclusive o yt_0082, mesmo que o kit venha de lá).
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`; câmera do Wilberforce em movimento.
- Animar os blocos com fórmula aproximada (a solução exata já é simples); suavizar a ondulação das barras de energia; bancada em outra escala que não 12 cm/u.
- Números do Wilberforce ou do prédio na tela ou na fala; nome de prédio real.
- Citar vídeo anterior; numeração interna (2.3-T2 etc.) na tela.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando, ponto-rastro.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; reescrever a fala.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 24 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.

## 10. O que mudou da v1 para a v2 (auditoria conferida)
Se você ainda não começou, siga só este handoff. Se já começou pela v1, refaça:
1. **Física e conta:** B3-1 (linha `P₂ = F₂ v₂ = …` e linha nova B3-1.5 `dE₂/dt = κ x₁ v₂ (EXATO)`), B1-3.4 (`A₁ = 0, A₂ = A`) e a figura da direita do B1-3 (comprimentos, não projeções), B3-4 (duas linhas novas da leitura da energia antes da exata; coluna com 8 linhas), B2-2.1 (`= 16,2 mJ`). Gatilhos: 110 → 113.
2. **Fala:** narração v2 (sem livros, sem letra solta, menos números em fila, ponte da ondinha B2-1 → B2-2). Re-estime os tempos em `ancoras.json` pela v2.
3. **Tela:** "sen" em tudo; cor por grandeza dentro das fórmulas (só ω e f/v violeta); barras de energia mais baixas (piso + 1,05 a piso + 2,2) e E_κ acima da moldura; H1 sem cabeçalho; selo do B1-3 embaixo; chaves e painéis do B1-6; rótulos do B2-3 nos vales; fios do B3-2 a partir do 2º pico; envoltória com sinal no B3-3; barras nas três bancadas do B3-4; B3-5 com m₁/m₂ e etiquetas embaixo; diapasões de pé (R1, B4-2); mini-cartão no B4-2; setas ±3 cm no B1-1; cursor vertical no B1-5; textos auxiliares em MAIÚSCULAS.
4. **Simulações:** prévia do S2 com as 6 molas iguais; Wilberforce com barras limitadas a [0, 1].

