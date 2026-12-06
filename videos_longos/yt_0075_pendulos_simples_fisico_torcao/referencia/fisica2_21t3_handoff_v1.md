# HANDOFF v1 · yt_0075 · FÍSICA II · EP. 03 · Pêndulos: simples, físico e de torção · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_21t3_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** da proposta (§5). A voz só vem no handoff final, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0075` · **FÍSICA II · EP. 03** (combinado com o EP. 02 = yt_0074). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **20:21** de fala (3.662 palavras a 3 palavras/s, 92 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena para chegar num número.
> **3D:** tem **uma cena Three.js**, o pêndulo de torção (B5-1 e B5-2). O resto é 2D no Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0075_*`:
   - se não existe, crie a pasta (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0075_pendulos_simples_fisico_torcao/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` já tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe. Isso é o lote P0 do EP. 01 (yt_0073).
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não faça o P0 aqui**, porque é escopo do handoff do EP. 01. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` direto, como `camera.background_image`, só dentro da unidade, e anote isso no relatório.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e as regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_21t3_pendulos_proposta_v1_1.md` §5. É a fonte de:
   - âncoras, **fala v1.1**, **Tela** e **Coluna** (`[ensina]`/`[mecânica]`, com o centro y de cada linha);
   - gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna, na ordem. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v1/`: **posição, tamanho e cor**.
   - São 23 jpg 1920×1080, mais `00_folha_contato_v1.jpg` e o gerador `qa23.py` (matplotlib, em unidades do Manim).
   - **Os aparatos são Three.js** (revisão de 2026-11-29, pedido do Kaio: os desenhos chapados ficaram fracos). Pêndulos, suportes, placa, régua, T. rex, disco de torção, relógio, roda de balanço, balança de torção, bancada da retomada, tubo em U e tigela saem de `quadros_alvo_v1/three/cena.html` (câmera **ortográfica** com o mesmo quadro do Manim, −8…8 × −4,5…4,5, fundo transparente, sem sombra, sem brilho, sem partícula). Os parâmetros de cada quadro estão em `three_specs/NN_*.json` e as camadas prontas em `three_png/`.
   - **No vídeo, faça igual:** os aparatos viram camada Three.js por quadro (copie `cena.html` para `videos_longos/yt_0075_*/threejs/` e anime passando θ(t) do Manim a cada quadro: `window.montar({objs:[...]})` + screenshot com fundo transparente; `render3d.js` é o modelo do laço). Como a câmera é ortográfica e usa as unidades do Manim, o pivô, o centro da bolinha e o CM caem nas mesmas coordenadas da conta; alinhamento ≤ 2 px sem `timeline.json` de projeção (só o disco de torção, que é inclinado, continua com o `timeline.json` do lote P3D). Fio, setas de força, arcos de θ, rótulos, chaves e contornos coloridos (o fino rosa da massa) continuam no Manim, por cima.
   - Gerar de novo: `TRES_RUN=<pasta com node_modules de three@0.160.0 e playwright> python3 qa23.py .` (renderiza só as camadas cujo JSON mudou).
   - Se a proposta e o `qa23.py` divergirem numa posição, **vale o `qa23.py`**. As divergências conscientes estão no §4.1.
   - O alvo fixa geometria e cor. As fontes e o traço são os do Manim (Space Grotesk para texto, MathTex para matemática; na tela é **sen**, nunca "sin").
4. A proposta §2: **matemática**. Ela foi conferida em `referencia/verificacao/verifica_21t3.py` → `saida.txt` (sympy + scipy, **58/58**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: o padrão aprovado da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.
7. As unidades-base (§2): servem só para portar infraestrutura.

**Precedência por assunto:**

| Assunto | Fonte |
|---|---|
| Matemática | proposta §2 |
| O que se fala, a ordem e o momento | proposta §5 (fala v1.1) |
| Aparência e posição | alvos |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Se houver um conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0075_pendulos_simples_fisico_torcao/`. Nada global (nem `docs/`, `assets/`, `template/`, nem outros vídeos).
2. **Escopo:** o vídeo inteiro numa passada só, lote a lote, nesta ordem. Cada lote só começa quando o anterior passou no QA do §6.
   1. **`P3D`**: a cena Three.js da torção (§3), com `timeline.json`. Ela sai primeiro porque o PB5 depende dela.
   2. **`PB1`** (B1-1 a B1-4). Calibra o fundo, a caneta e a coluna em x = 0,6, o aparato do pêndulo (pivô, fio, bolinha, arcos θ e s, decomposição do peso) e a volta do cartão `ENSINO MÉDIO` com ✓. Alvos 05–08.
   3. **`PB2`** (B2-1 a B2-3): o gráfico sen θ × θ com a faixa de ±15°, θ(t) com a chave do período, os números e o relógio. Alvos 09–11.
   4. **`PB3`** (B3-1 a B3-3): as setas de força em 70°, a coluna da conta exata e a curva T/T₀ pela integral elíptica com os pontos numéricos. Alvos 12–14.
   5. **`PB4`** (B4-1 a B4-4): a placa, a régua, o fantasma de 2/3 m, a régua pendurada em C e a perna do T. rex. Alvos 15–18.
   6. **`PB5`** (B5-1 a B5-3): Three.js + Manim na torção, os números e aplicações, e o tubo em U. Alvos 19–21.
   7. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–04, 22 e 23.
   8. Por último: `montar.py`, `qa_emendas75.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte para a emenda ficar ≤ 1 px.

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Se um lote for reprovado, corrija só esse lote. Se houver **bloqueio real**, não simule evidência: entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o resultado do QA.
3. **Não invente.** Nada de efeito que não esteja escrito aqui: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.

   **Movimento permitido:**
   - pêndulos (simples, régua, placa, fantasmas) integrando a **equação completa** `θ'' = −(g/L) sen θ` (ou `−(mgd/I) sen θ`) com o tempo do vídeo, com RK4 e passo ≤ 1/240 s;
   - arcos θ e s, e setas acompanhando o valor;
   - a curva θ(t) e o cursor;
   - a água do tubo em U em MHS exato;
   - o disco do Three.js girando em MHS exato;
   - a caneta, e o cartão `ENSINO MÉDIO` entrando, encolhendo para o canto e voltando.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos, lado a lado com o alvo do mesmo instante, em resolução cheia.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 20:21, 960×540, 15 fps) | `renders/v1/yt_0075_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js (PNG por quadro) + `timeline.json` | `threejs/` e `renders/v1/torcao/` |
| QA (relatórios do §6) | `renders/v1/qa/` |
| Comparação com os 23 alvos: still 1920×1080 ao lado do alvo, no instante de `self.marca` | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas entre lotes | `renders/v1/qa/emendas_v1.jpg` + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Tamanhos, gatilhos, grade, ordem da caneta, pêndulos, alinhamento 3D | `renders/v1/qa/tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `pendulos_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` é o estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0075_pendulos_simples_fisico_torcao/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k75.py                   (kit: pêndulo, régua, placa, arcos, setas, gráfico, caneta, coluna, cartão/selos, integrador RK4)
  cena.py                  (PH, PA, PB1…PB5, PS)
  threejs/                 (cena da torção, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa75.py · qa_emendas75.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só para portar infraestrutura; não altere nenhuma):**
- **Infraestrutura de longo:** o longo mais recente já fechado no seu checkout. Se o yt_0073 já tiver o kit da Física II (`k73.py`), parta dele. Traga:
  - caneta glifo a glifo, coluna e gatilhos;
  - `montar.py`, `still.sh`, `compara.py`, `qa_montagem.py`, `qa_emendas` e o `FLASH POR QUADRO`.
- **Three.js:** `videos_longos/yt_0016_sistemas_momento/threejs/` (`r3d.js`, `cena3d/`, `timeline_*.json`) e `yt_0015_momento_impulso/threejs/`. Copie para a unidade; não altere os originais.
- **Vocabulário de física (setas finas, cores):** `videos_longos/yt_0025_momento_angular_corpo_rigido/`.

**Config:** `template/config_horizontal.py` (quadro 16 × 9 u; 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120` e `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6, com `3d_threejs:` (torção) e `solido_3d:` como estão lá.
- Acrescente uma seção `## Estado`, com uma linha por lote.
- No topo, as duas linhas: `Série pública: **FÍSICA II · EP. 03**` e `# PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO`.

## 3. Lote P3D: o pêndulo de torção em Three.js

**O que só o 3D mostra:** o giro em torno do fio e o fio torcendo. Em 2D essa torção não se desenha sem ambiguidade.

**Geometria e cena:**
- **Mundo:** eixo y para cima. Fio vertical de comprimento 2,6 (unidades da cena), raio 0,012, cor aço `#7A8696`, preso num suporte (caixa 1,2 × 0,14 × 0,4) em y = 2,7.
- **Disco:** horizontal, preso ao fio pelo centro em y = 0. Raio 1,5, espessura 0,12, cor `#2A3442` com borda (anel) aço.
- **Faixa no fio:** uma fita turquesa `#2EE6D0` de largura 0,02 colada na superfície do fio. Ela gira junto com cada seção do fio, com o ângulo **proporcional à altura**: `θ(y) = θ_disco · (2,7 − y)/2,7`. O topo fica parado e a base acompanha o disco, e por isso a fita vira uma hélice.
- **Marca no disco:** um traço branco radial no disco, que é o ponteiro de θ.
- **Movimento:** `θ_disco(t) = θ₀ cos(2πt/T)`, com θ₀ = 40° e T = 2,0 s (os números do B5-2). É MHS exato, sem seno (a torção é linear).
- **Câmera:** três-quartos de cima (elevação ~28°, azimute ~35°), fixa. Mostrar o disco em elipse com proporção ≈ 3,0 × 0,9 na tela é o alvo 19 (centro na tela em (−3,6; −0,6) u).
- **Fundo:** transparente, sobre o fundo da Física II. Enquanto o 3D está na tela, a retícula sai em fade, como no padrão §1.
- **Luz:** uma direcional suave e uma ambiente. Sem sombra projetada, sem brilho.

**Render:** PNG por quadro com alfa, 1920×1080 para os stills e 960×540 para o preview, 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) de:
- o centro do disco;
- a ponta do traço branco (para o arco θ e a seta τ);
- o ponto médio do fio (onde voa o κ).

Com isso o Manim prende θ âmbar, τ azul (seta curva contrária ao giro, que troca de sentido quando θ troca de sinal) e o κ azul-gelo. Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v1.txt`).

**Inserto 2D (Manim):** vista de cima no canto (−6,5; −2,6), com o disco em círculo, o traço e o arco θ, sincronizado com o 3D.

**B5-2:** o mesmo 3D. O disco ganha os rótulos `M`, `R` e um cronômetro de 2,0 s. Depois **troca de corpo** (uma engrenagem simples, cinza, sem textura) com T = 3,0 s, por corte seco. As vinhetas da roda de balanço e da balança de torção são 2D no Manim (alvo 20).

**Parar a rotação:** o 3D sai em θ = 0, exatamente no quadro da transição para o 2D.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §5. Pontos que mudam a implementação:

- **Pêndulos integram a equação completa** (H1, B1–B3, B4). No H1 isso é obrigatório: 10° e 70° com T₀ = 2,0 s (g/L ajustado para isso). Com a razão real 1,1000:
  - os dois cruzam a vertical em sentidos opostos em t ≈ 10,5 s;
  - em t ≈ 11,0 s estão em oposição exata (5 oscilações do de 70° = 5,5 do de 10°).

  A câmera lenta 0,5× vai nesse trecho.
- **θ positivo = bolinha à direita** (anti-horário), em toda a série de cenas.
- **B2-1:** o gráfico usa 1 u = 0,5 rad nos **dois** eixos, para a reta y = θ ter inclinação 1 na tela. Faixa turquesa a 8% entre ±15°.
- **B3-3:** a curva violeta é a **integral elíptica exata**, `T/T₀ = 2K(m)/π` com `m = sen²(θ₀/2)` (convenção do `scipy.special.ellipk`). Os pontos brancos (10°, 20°, …, 90°) vêm da **EDO completa integrada**. A tracejada `1 + θ₀²/16` é fina e opcional. Escala: θ₀ de 0° a 90° em 6 u; T/T₀ de 1,00 a 1,20, com 1 u = 0,05.
- **B4-2/B4-3:** a régua (barra uniforme, 3 u = 1 m) e o pêndulo simples fantasma de 2 u (= 2/3 m) começam juntos e ficam em fase. A régua pendurada em C tem o pivô a 1 u da ponta de cima, porque o centro de massa fica 0,5 u abaixo do pivô.
- **B4-4:** silhueta 2D bem simples (elipse do corpo, traço da cauda, elipse da cabeça, duas barras de perna). Nada de desenho detalhado.
- **B5-3:** a água oscila em MHS exato com `ω² = 2g/l`. A "sobra" de 2z é hachurada em azul.
- **S2:** uma prévia por vez depois do CTA (§4.3 do EP. 01): o pêndulo, o tubo em U e a bolinha na tigela torta oscilando pouco.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)
1. **H1:** os rótulos H.1–H.3 ficam em y = −1,6 (a proposta v1 dizia 2,0; já corrigido na v1.1).
2. **B3-2.1:** a linha da energia é longa demais e quebra em duas sublinhas com o **mesmo gatilho** (y = 2,75 e 2,2). As linhas seguintes ficam em 1,75 … −2,0.
3. **B4-3.5:** quebra em duas sublinhas (y = −0,5 e −1,1), mesmo gatilho. A B4-3.6 desce para −1,85.
4. **B5-1.2:** quebra em duas sublinhas (1,75 e 1,35). As seguintes ficam em 0,6; −0,15; −0,9; −1,65.
5. **B5-2.2 e B5-2.3:** cada uma quebra em duas sublinhas (alvo 20), com o mesmo gatilho.
6. **B2-1:** o aparato sai da tela; o gráfico ocupa a esquerda.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | t ≈ 11,0 s do H1 (oposição), rótulo `DESCOMPASSAM` |
| 02 | H1 | fim do H1, aço × madeira juntos, rótulo `AÇO × MADEIRA: JUNTOS` |
| 03 | A1 | título com a retomada (bancada + `a = −ω²x`) |
| 04 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 05–08 | B1-1 a B1-4 | última linha de cada âncora |
| 09–11 | B2-1 a B2-3 | última linha |
| 12 | B3-1 | cartão com `SÓ PARA ÂNGULO PEQUENO` |
| 13 | B3-2 | selo da integral elíptica |
| 14 | B3-3 | linha dos 70° |
| 15–18 | B4-1 a B4-4 | última linha |
| 19 | B5-1 | última linha (3D em θ ≈ +30°) |
| 20 | B5-2 | última linha |
| 21 | B5-3 | última linha (desnível máximo) |
| 22 | S1 | as três linhas |
| 23 | S2 | prévia com o cartão `PRÓXIMO VÍDEO` |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta v1.1 §5, cada linha com o seu y e o seu tipo. Os degraus que **não** podem ser fundidos:
- B1-3.2 → 3.3 → 3.4 (a massa cancela por glyph map, os dois `m` saem juntos; o `L` atravessa);
- B2-2.1 → 2.2 (`sen θ` → `θ` por glyph map);
- B2-3.1 → 3.2 (`0,3194` escrito antes de `2,007`);
- B3-2.1 → 2.6, com:
  - `cos θ − cos θ₀ ≈ ½(θ₀² − θ²)` numa linha própria;
  - o `√2` cancelando visível (glyph map de `√(L/2g)·√2` para `√(L/g)`);
  - `π/2 − (−π/2)` escrito antes de `π`;
- B4-2.1 (Steiner com as duas parcelas) → 2.3 (a fração completa antes de `√(2L/3g)`);
- B4-3.4 → 3.5 (`1/12 + 1/36 = m/9`; se couber, sublinha `= 3/36 + 1/36 = 4/36`);
- B5-2.1 → 2.3 com cada número substituído;
- B5-3.2 → 3.3 (ρ e S somem por glyph map).

Glyph maps: `TransformByGlyphMap` nos casos acima. Todo o resto entra na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): θ do arco, L da chave, F_tan da componente, d da chave, κ do fio.

## 6. QA (rode `qa75.py`, `qa_emendas75.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px (1080p) com erro ≤ 1 px nos stills; nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 92 gatilhos ↔ linhas/eventos na ordem; `gatilhos_v1.txt` com o tempo estimado (3 p/s) de cada um |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0 eventos; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Pêndulos (`pendulos_v1.txt`) | integração da EDO completa (RK4, passo ≤ 1/240 s). H1: oposição exata em t = 11,0 ± 0,05 s e cruzamento oposto em 10,5 ± 0,05 s. B4-3: régua e fantasma de 2/3 m com a mesma fase (≤ 1°) por 3 ciclos; régua pendurada em C com o mesmo período (≤ 0,5 %). B5-3: água em MHS com T coerente com `ω² = 2g/l` |
| 6 | Curva B3-3 | pontos numéricos sobre a curva exata ≤ 1 px em 1080p; tracejada (se houver) identificada como série |
| 7 | Three.js | fita torce proporcional à altura (topo parado); disco em MHS exato T = 2,0 s; alinhamento Manim × 3D ≤ 2 px; sai em θ = 0 no quadro da transição; custo por quadro registrado |
| 8 | Ponte | cartão R1 com selo GEO; ✓ turquesa em B1-3.5 e B2-2.4; `SÓ PARA ÂNGULO PEQUENO` (sem ✓) em B3-1.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em B3-1, B4-3 e B5-1; nenhum livro na tela |
| 9 | Cores | θ âmbar; s, z e Δx laranja; ω, T, f e dθ/dt violeta; g verde; m, M, I e ρ rosa; L, d, l, R e S cinza; peso, F_T e τ azul; κ azul-gelo (nunca no azul de τ); "sen" em toda a tela |
| 10 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); nenhuma linha além de x = 7,6 u; sobreposição seta × rótulo ≥ 12 px; H1 sem texto na faixa das bolinhas |
| 11 | Alvos | 23 comparações still × alvo; desvio de posição ≤ 0,1 u (12 px) nos elementos principais; diferenças de fonte/traço não contam |
| 12 | Emendas | ≤ 1 px entre lotes; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada". O relatório traz:
- os arquivos alterados;
- as verificações e renders, com o resultado de cada portão do §6;
- os caminhos do preview, da prancha de alvos e dos relatórios;
- o tempo de render por lote;
- as limitações reais.

**No lugar do "Teste do arsenal":**
- a cena Three.js (torção), o que foi portado (`pendulo_simples` só como estilo), a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou;
- o `git status --short` do início e do fim;
- se o padrão da Física II já estava no repositório ou foi usado da `referencia/` (§0.0, item 4).

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- O lote P0 do EP. 01 ou qualquer edição global.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`. Three.js só na torção.
- Pêndulo animado com o cosseno no lugar da equação completa no H1 e no B3-3 (o descompasso é o conteúdo).
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; a letra solta na fala (a fala da v1.1 já está limpa: não reescreva).

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 23 comparações com os alvos estiverem na prancha.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
