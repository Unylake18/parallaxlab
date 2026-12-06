# HANDOFF v1.1 · yt_0076 · FÍSICA II · EP. 04 · Pequenas oscilações em torno de um mínimo · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_21t4_handoff_v1_1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** da proposta (§5), já com o refino do Gemini filtrado (§11 da proposta). A voz só vem no handoff final, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0076` · **FÍSICA II · EP. 04** (o 2.1-E1 fica com yt_0077 · EP. 05). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **19:36** de fala (3.526 palavras a 3 palavras/s, 116 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js em perspectiva**, a tigela torta com o cubo de gelo (H1 de lado, B2-5 de cima). Todos os outros aparatos são camada Three.js **ortográfica** por quadro, como no EP. 03. Gráficos, setas, rótulos e contas são Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0076_*`:
   - se não existe, crie `videos_longos/yt_0076_pequenas_oscilacoes_minimo/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0076_pequenas_oscilacoes_minimo/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe (lote P0 do EP. 01, yt_0073).
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não faça o P0 aqui**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** se o EP. 03 (yt_0075) já tem o kit de pêndulos e a camada Three.js ortográfica (`threejs/cena.html`, laço de render), parta dele (copie; não altere a unidade do EP. 03).

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_21t4_pequenas_oscilacoes_proposta_v1_1.md` §5: âncoras, **fala v1.1**, **Tela** e **Coluna** (com o y de cada linha). Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna, na ordem. Os gatilhos de palco (`pN`) disparam o desenho/animação descrito na Tela. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v1/`: **posição, tamanho e cor**. São 25 jpg 1920×1080, `00_folha_contato_v1.jpg` e o gerador `qa24.py` (matplotlib em unidades do Manim + camada Three.js).
   - Aparatos: `quadros_alvo_v1/three/cena.html` (câmera **ortográfica** = quadro do Manim, −8…8 × −4,5…4,5, fundo transparente, sem sombra, sem brilho). Objetos novos neste episódio: `esfera`, `helice` (mola entre dois pontos), `tubo` (arame por pontos), `cone` (ponta do microscópio), `conta`, `bolarola`, `calha`, `tigela3d`. Quando o JSON traz `cam: {pos, alvo, fov}`, a cena usa câmera **perspectiva** (só a tigela).
   - Parâmetros por quadro em `three_specs/NN_*.json`, camadas prontas em `three_png/`.
   - Regerar: `TRES_RUN=<pasta com node_modules de three@0.160.0 e playwright> python3 qa24.py . [NN …]`.
   - Se proposta e `qa24.py` divergirem numa posição, **vale o `qa24.py`** (divergências conscientes no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §2: **matemática**, conferida em `referencia/verificacao/verifica_21t4.py` → `saida.txt` (sympy + scipy, **58/58**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §2 |
| O que se fala, a ordem e o momento | proposta §5 (fala v1.1) |
| Aparência e posição | alvos |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0076_pequenas_oscilacoes_minimo/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`P3D`**: a tigela torta em Three.js (§3), com `timeline.json`. Sai primeiro porque o PH e o PB2 dependem dela.
   2. **`PB1`** (B1-1 a B1-3): calibra fundo, caneta, coluna em x = 0,6, o gráfico U(x) na retícula, a bolinha no relevo e a volta do cartão `ENSINO MÉDIO` com ✓. Alvos 05–07.
   3. **`PB2`** (B2-1 a B2-5): Taylor com o termo linear riscado, a mola escondida, o zoom ×1/×4/×16, a conta no arame com a calha e o pêndulo fantasma, e a tigela de cima (3D). Alvos 08–12.
   4. **`PB3`** (B3-1 a B3-4): a receita (ícones + mola vertical), o pêndulo de haste pela energia, o topo e o pêndulo que dá a volta. Alvos 13–16.
   5. **`PB4`** (B4-1 a B4-4): Lennard-Jones, a curvatura do fundo, a massa reduzida e os números do Ar₂ e do CO. Alvos 17–20.
   6. **`PB5`** (B5-1 a B5-3): vale torto, vale achatado, microscópio de força atômica. Alvos 21–23.
   7. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–04, 24 e 25.
   8. Por último: `montar.py`, `qa_emendas76.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.

   **Movimento permitido:**
   - gelo e conta integrando a **equação exata da conta no arame** `(1 + h'²) ẍ + h' h'' ẋ² + g h' = 0` (RK4, passo ≤ 1/240 s);
   - pêndulo de haste integrando `θ̈ = −(g/L) sen θ` nos três regimes (oscila, para no topo, gira);
   - átomos (CM parado, amplitudes na razão inversa das massas), massa entre molas pela força exata, ponta do microscópio em MHS;
   - bolinha andando no gráfico U(x) com a energia conservada (B1-2, B1-3);
   - a janela de zoom fechando no B2-3; a câmera da tigela indo de três-quartos para de cima e **parando** no 2º gatilho do B2-5;
   - a caneta; o cartão `ENSINO MÉDIO` entrando, encolhendo para o canto e voltando.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
5. **Retícula manda:** origens de gráfico, pivôs, fundos de vale e equilíbrios caem em cruzamentos **inteiros** da retícula (x = 960 ± 120n px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 19:36, 960×540, 15 fps) | `renders/v1/yt_0076_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js + `timeline.json` | `threejs/` e `renders/v1/tigela/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0076_pequenas_oscilacoes_minimo/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k76.py                   (kit: gráfico U(x) na retícula, bolinha no relevo, parábola osculadora, zoom,
                            arame+conta, pêndulo de haste, átomos+mola, caneta, coluna, cartão/selos, RK4)
  cena.py                  (PH, PA, PB1…PB5, PS)
  threejs/                 (cena.html, tigela em perspectiva, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa76.py · qa_emendas76.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só portar; não altere):** o longo mais recente fechado da Física II (yt_0075, senão yt_0073) para caneta, coluna, gatilhos, montagem, QA e `FLASH POR QUADRO`; `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/` para o laço Three.js.

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6, com `3d_threejs:` e `solido_3d:` como estão lá.
- Seção `## Estado` com uma linha por lote.
- No topo: `Série pública: **FÍSICA II · EP. 04**` e `# PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO`.

## 3. Lote P3D: a tigela torta em Three.js

**O que só o 3D mostra:** que o fundo de uma tigela tem duas curvaturas (duas molas) e que, torta, ela continua sendo mola de perto.

**Geometria (uma tigela só, a mesma do H1, do arame do B2-4 e do B2-5):**
- Superfície `h(x, y) = x²/(2Rx) + y²/(2Ry) + c x³`, com **Rx = 0,50 m, Ry = 0,222 m, c = 0,8 m⁻²**. O corte y = 0 é exatamente o arame do B2-4. Lado **íngreme à direita** (x > 0), suave à esquerda.
- Domínio da borda: elipse |x| ≤ 0,46 m, |y| ≤ 0,30 m (cobre o ponto de volta −0,407 m do H1). Borda com um aro fino.
- Material aço escovado claro (`MeshStandardMaterial`, metalness ~0,6, roughness ~0,45). **Sem sombra projetada, sem brilho, sem reflexo de ambiente.**
- **Cubo de gelo**: aresta 2,5 cm, translúcido (opacidade ~0,75, branco-azulado), apoiado na superfície (base tangente ao plano local). **Desliza, nunca gira em torno de si**; só inclina para acompanhar a normal.

**Movimento:**
- H1 (1): x(0) = 2 cm, ẋ(0) = 0, y = 0; integra a equação exata da conta no arame. Período 1,419 s.
- H1 (2), depois de corte seco: x(0) = +30 cm (lado íngreme). Volta em −40,7 cm, período **1,69 s**, 58 % do tempo do lado suave, média −7,3 cm.
- B2-5: empurrão na diagonal pequeno (x₀ = 10 cm, y₀ = 4,5 cm, fase de π/4 entre os eixos, como no `qa24.py`), MHS nas duas direções com Tx = 1,419 s e Ty = 0,946 s (razão exata 3 : 2). Traço fino laranja `#D2823A` no fundo fechando a figura de Lissajous em 2,84 s. Os dois eixos principais desenhados no fundo: x laranja-claro `#F2A65E`, y laranja-escuro `#B8692E`.

**Câmeras (perspectiva, valores em metros da cena; ver `three_specs/01_*.json`, `02_*.json` e `12_*.json`):**
- H1: `pos [0, 8,0, 15,5]`, `alvo [0, 1,4, 0]`, fov 30 (de lado e um pouco de cima). A tigela fica na metade de cima da tela; o painel x(t) do Manim fica embaixo (alvos 01–02). **Fixa.**
- B2-5: começa na câmera do H1 e vai para de cima, `pos [0,55, 30, 2]`, `alvo [0,55, 0, 0]`, fov 30, **parando** exatamente no 2º gatilho do B2-5. A tigela fica à esquerda (centro ≈ (−2,1; 0,1) u) e a coluna à direita (alvo 12). Depois disso, câmera parada.
- Fundo transparente sobre o fundo da Física II; enquanto o 3D está na tela, a retícula sai em fade (padrão §1).

**Render:** PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) do centro do gelo, do fundo da tigela e das pontas dos dois eixos principais. O cronômetro do H1, o painel x(t) e os rótulos do B2-5 são Manim. Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v1.txt`).

**Saída para o 2D:** o gelo para no fundo (x = 0) no quadro da transição.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §5. Pontos que mudam a implementação:

- **H1:** painel x(t) Manim com origem (−6, −2,5), 1 u = 1 s, desenhando junto com o gelo. Em (1) é um cosseno limpo e o cronômetro violeta mostra `T = 1,42 s`; em (2), `+30 cm`/`−41 cm` marcados no eixo, traço torto, `T = 1,69 s` e o rótulo `MAIS TEMPO DO LADO SUAVE`. Título `POR QUE O FUNDO DE TODO VALE VIRA MOLA?` em y = 3,6 no H1 (fica acima da tigela).
- **B1-3.p1** (o 3º negrito do B1-3, "a bolinha só anda onde a curva fica abaixo da reta"): entram as faixas cinza `U > E: PROIBIDO`.
- **B1-1 a B1-3:** um só gráfico U(x) (curva PCHIP do `qa24.py`, função `U1`, origem (−7, −2)). A bolinha anda **sobre a curva** com energia conservada; no B1-3 a linha de energia E, a barra K ciano e as faixas proibidas (cinza translúcido) acompanham.
- **B2-1/B2-2:** a parábola osculadora (azul-gelo tracejada) toca o fundo com erro ≤ 1 px. O termo linear é riscado por glyph map (não por `FadeOut`).
- **B2-3:** a janela (moldura turquesa clara `#8CFFD2`) fecha no fundo do vale e os três painéis à direita mostram o mesmo trecho com fator **exato** ×1, ×4, ×16 (escala vertical normalizada pela altura máxima do trecho). No ×16 as duas curvas coincidem na espessura do traço.
- **B2-4:** arame = perfil `h(x)` da tigela (1 u = 0,1 m, fundo em (−4, −2)); por cima a curva U = mgh em magenta com alfa 55 %. A calha de raio 0,50 m (arco GEO tracejado) e o pêndulo fantasma de comprimento R (pivô (−4, 3)) oscilam **junto** com a conta.
- **B3-1:** cinco ícones pequenos à esquerda (mola, pêndulo, régua, torção, tubo em U), cada um com a sua `ω²`; mola vertical com a marca do comprimento natural e o `y₀` laranja.
- **B3-2 a B3-4:** um só gráfico U(θ) com origem (−4, −3). No B3-2, 1 u = 1 rad e a parábola tracejada; a faixa entre as duas curvas sombreada em azul-gelo 12 %; ponto em 70° com `70°: 88 %`. No B3-3 e B3-4 o eixo comprime para 1 u = 2 rad (para caber −2π…2π). **Haste rígida** (não fio) no topo; o topo começa de 179°, nunca 180°. No B3-4, três pêndulos (oscila, para no topo, gira) e as três linhas de energia, com a separatriz `2mgL` em turquesa, tangente aos topos.
- **B4-1/B4-2:** Lennard-Jones com origem (−7, 0), 1 u = 0,25 R₀ em r e 1 u = 0,5 U₀ em U (R₀ em x = −3). A curva é cortada em U = +0,75 U₀ por cima. Parábola osculadora `−U₀ + 36 U₀ (r − R₀)²/R₀²` tracejada.
- **B4-3:** dois átomos com massas diferentes, CM marcado (⊕) parado; depois "parede + μ" embaixo, com a mesma frequência.
- **B4-4:** começa com os dois átomos de argônio e o cartão U₀, R₀, m do argônio; no B4-4.p1 os átomos trocam por C e O (menores e mais próximos) e o cartão troca para o do CO (alvo 20). Régua do espectro na base com **λ crescendo para a direita** (escala log, `x = −7 + 4,5·log10(λ/0,4 μm)`): visível violeta → vermelho encostado no infravermelho lima `#B4F05A`, marcadores `CO ~ 2 μm`, `MEDIDO 4,7 μm`, `Ar₂ ~ 0,4 mm`; nada abaixo de y = −3,6 nem além de x = 7,5.
- **B5-1:** zoom do poço (1 u = 0,05 R₀ a partir de 0,92 R₀; 1 u = 0,222 U₀ a partir de −U₀). Três energias (−0,99, −0,90, −0,70 U₀) com os pontos de volta e o ⟨r⟩ (ponto laranja maior) **calculados por integração**, unidos por uma linha laranja.
- **B5-1.1:** sublinha GEO `x = r − R₀` logo abaixo, no mesmo gatilho (a coluna desce como no alvo 21).
- **B5-2:** massa entre duas molas frouxas (deitadas numa mesa lisa, vista de cima; a linha B5-2.3 é `F ∝ −y³`; a = distância até cada parede, l₀ = a); gráfico y⁴ achatado com a parábola tracejada de referência apagada. Na linha da pré-tensão, a curva volta a ter fundo parabólico.
- **B5-3:** haste do microscópio + ponta cônica + fileira de átomos; a ponta oscila em MHS de tela (não a frequência real). Gráfico: parábola da haste (azul-gelo tracejada) e a mais aberta haste + superfície (branca).
- **S1:** três pequenos relevos (vale, topo, achatado) com a bolinha, e as duas fórmulas grandes centradas.
- **S2:** CTA em dois tempos (padrão), depois a pergunta `E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?` com duas calhas (desliza × rola, a que rola com a marca girando) e o cartão `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO`.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)
1. **H1:** o título fica em y = 3,6 (não 3,05), porque a tigela ocupa a faixa de cima.
2. **B2-3:** os três painéis de zoom ficam lado a lado à direita (x de 1 a 7,2, y de −1,4 a 1,0), com o texto `DE PERTO: PARÁBOLA ⇒ QUASE TUDO VIBRA IGUAL` e a condição de "pequeno" embaixo, centrados em x = 4,2.
3. **B2-5:** a coluna começa em x = 1,6 (não 0,6) para não encostar na borda da tigela vista de cima.
4. **B5-1 e B5-3:** coluna em x = 1,6 e x = 1,0, respectivamente (gráficos mais largos).
5. **Linhas longas** (B2-1.3, B4-2.1, B4-2.3, B4-4.1, B5-1.1, B5-3.3): se passarem de x = 7,6 u em 1080p, quebram em duas sublinhas com o mesmo gatilho e as seguintes descem.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | empurrão leve, 3 ciclos no painel, `T = 1,42 s` |
| 02 | H1 | solto de +30 cm, traço torto, `T = 1,69 s`, `MAIS TEMPO DO LADO SUAVE` |
| 03 | A1 | título + retomada (os quatro aparatos e `ω² = RESTAURAÇÃO / INÉRCIA`) |
| 04 | R1 | cartão completo + selo `ENSINO SUPERIOR` + pergunta turquesa |
| 05–07 | B1-1 a B1-3 | última linha de cada âncora |
| 08–11 | B2-1 a B2-4 | última linha |
| 12 | B2-5 | câmera parada de cima, Lissajous fechada, última linha |
| 13–16 | B3-1 a B3-4 | última linha |
| 17–20 | B4-1 a B4-4 | última linha |
| 21–23 | B5-1 a B5-3 | última linha |
| 24 | S1 | as duas fórmulas e a regra dos sinais |
| 25 | S2 | pergunta + calhas + cartão `PRÓXIMO VÍDEO` |

### 4.3 O que mudou da v1 para a v1.1
- Fala: refino do Gemini filtrado (lista no §11 da proposta v1.1). Os 116 gatilhos são os mesmos, na mesma ordem.
- ✓ da linha 3 do cartão: B2-2.2 → **B2-2.3**. B1-3.p1 documentado.
- Alvos refeitos: 09 (mola longe do rótulo U), 11 (U = mgh e h(x) dentro do quadro), 12 (rótulos x e y nos eixos da tigela), 13 (`COMPRIMENTO NATURAL` à esquerda da mola, longe da coluna), 14 (θ fora do fio), 16 (±π e `HASTE RÍGIDA`), 20 (C e O, cartão do CO, espectro na ordem certa), 21 (`x = r − R₀`), 22 (`F ∝ −y³`).

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §5. Degraus que **não** podem ser fundidos:
- **B2-1.2 → 2.5:** a série escrita com os três termos; `U'(x₀) = 0` numa linha própria; o termo linear riscado por glyph map; a forma final com ½U''.
- **B2-2:** `k_ef = U''(x₀)` numa linha própria (as duas cores lado a lado) → `F = −dU/dx ≈ −U''(x₀)(x − x₀)` → `mẍ = …` → `ω = √(U''(x₀)/m)` em moldura.
- **B2-4.3 → 4.4:** `U'' = m g h''(x₀)` → `ω² = m g h''/m = g h''` (o `m` cancela por glyph map) → calha: `h''(0) = 1/R` → `ω² = g/R` → `T = 2π√(0,50/9,8) = 1,42 s` com os números substituídos.
- **B3-1:** mola vertical com `dU/dy = 0 ⇒ y₀ = mg/k` antes de `U''(y₀) = k`.
- **B3-2.3 → 2.4:** `U''(0) = mgL cos 0 = mgL`; `ω² = mgL/(mL²) = g/L` (m e L cancelam por glyph map).
- **B3-3:** `U''(π) = −mgL < 0`; `θ = π + φ` → `φ̈ = +(g/L)φ` → `φ ∝ e^{√(g/L) t}` → `L = 1 m: ×e a cada 0,32 s`.
- **B3-4.4:** `½mv² > 2mgL ⇒ v > √(4gL) = 6,26 m/s`.
- **B4-2.1 → 2.5:** U' com as duas parcelas → `U'(R₀) = U₀(−12 + 12)/R₀ = 0` → U'' com as duas parcelas → `U''(R₀) = (156 − 84)U₀/R₀² = 72U₀/R₀²` → `k_ef = 72U₀/R₀²` em moldura.
- **B4-3.1 → 3.3:** as duas equações → a subtração com `(1/m₁ + 1/m₂)` escrito → `μẌ = −kX` com a definição de μ.
- **B4-4.1 → 4.3:** `k = 72·1,68·10⁻²¹/(3,82·10⁻¹⁰)² = 0,829 N/m` com os números substituídos antes do resultado; `μ = m/2`; `f = (1/2π)√(k/μ) = 7,96·10¹¹ Hz`.
- **B5-2.1 → 2.2:** `U = k(√(a² + y²) − a)²` → `≈ k y⁴/(4a²)`; `U''(0) = 0`.
- **B5-3:** `k_ef = k − k_sup` → `f = f₀√(1 − k_sup/k)` → números e `−0,25 %`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `h(x)` da chave do arame, `θ` do arco, `R₀` da marca no eixo, `y₀` da marca da mola, `m₁`/`m₂` dos átomos.

## 6. QA (rode `qa76.py`, `qa_emendas76.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; origens, fundos de vale e pivôs em cruzamentos inteiros (`grade_v1.txt`); nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 116 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | gelo/conta pela equação exata (RK4 ≤ 1/240 s): leve 1,419 s ± 0,5 %; de longe volta em −40,7 ± 0,3 cm, 1,69 s ± 0,5 %, 58 % ± 1 % do tempo do lado suave; gelo sem rotação própria. Pêndulo de haste pela EDO completa nos três regimes; topo começando em 179°. Átomos com CM parado (≤ 1 px). B2-5 fecha a Lissajous em 2,84 s |
| 6 | Gráficos | parábola osculadora toca o fundo ≤ 1 px (B2-1, B2-2, B3-2, B4-2, B5-1); 88 % em 70° no B3-2; separatriz tangente aos topos; zoom ×1/×4/×16 exato; pontos de volta e ⟨r⟩ do B5-1 numéricos |
| 7 | Three.js | uma tigela só (Rx 0,50, Ry 0,222, c 0,8); lado íngreme à direita; câmera do B2-5 parando no 2º gatilho; alinhamento Manim × 3D ≤ 2 px; gelo parado em x = 0 no quadro da transição; custo por quadro registrado; sem sombra/brilho/partícula |
| 8 | Ponte | cartão R1 com selo GEO; ✓ turquesa nas linhas 1 e 2 no gatilho B1-2.5 e na linha 3 no **B2-2.3** (quando a lei de Hooke nasce na coluna e a voz fala do certinho); selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 em B2-3, B3-4, B4-3 e B5-1; nenhum livro na tela |
| 9 | Cores | U magenta (inclusive U'', U₀); k/k_ef azul-gelo; K ciano só na barra do B1-3; x, y, r, R₀ laranja; ω, T, f violeta; g verde; m, μ, M_ef rosa; L, R, h, a cinza GEO; F azul; θ âmbar; λ lima só no B4-4; "sen" na tela |
| 10 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos/unidades 16 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px |
| 11 | Alvos | 25 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |
| 12 | Emendas | ≤ 1 px entre lotes; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a cena Three.js (tigela torta: geometria nova, nada portado do arsenal), as camadas ortográficas usadas, a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- O lote P0 do EP. 01 ou qualquer edição global; alterar a unidade do EP. 03.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`.
- Gelo **rolando** ou girando (o rolamento é o gancho do próximo vídeo); gelo ou conta animados com cosseno em vez da equação exata (no H1 o descompasso é o conteúdo).
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; reescrever a fala (letra solta, tags e pronúncia já estão limpas na v1).

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 25 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
