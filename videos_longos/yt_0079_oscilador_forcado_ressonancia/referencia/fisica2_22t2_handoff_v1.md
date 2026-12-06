# HANDOFF v1 · yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22t2_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** da proposta (§5), já com o refino do Gemini filtrado (§11 da proposta). A voz só vem no handoff final, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0079` · **FÍSICA II · EP. 07** (o 2.2-T1 é o yt_0078 · EP. 06). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **17:15** de fala (3.104 palavras a 3 palavras/s, 112 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js em perspectiva**, a taça de cristal do B5-2. Os outros aparatos (bancada com motor e amortecedor, balanço, máquina de lavar, ícones do B5-3) são camada Three.js **ortográfica** por quadro, como no EP. 03–06. Gráficos, setas, rótulos e contas são Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0079_*`:
   - se não existe, crie `videos_longos/yt_0079_oscilador_forcado_ressonancia/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0079_oscilador_forcado_ressonancia/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não faça o P0 aqui**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit do longo mais recente da Física II já fechado (yt_0078 se já tiver preview aprovado, senão yt_0077, yt_0076, yt_0075): caneta, coluna, gatilhos, cartão/selos, camada Three.js ortográfica (`threejs/cena.html`, laço de render), montagem e QA. **Copie; não altere as unidades de origem.** Do yt_0078 aproveite também a bancada com amortecedor (aqui ela ganha motor e muda de escala, §4).

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_22t2_oscilador_forcado_ressonancia_proposta_v1_1.md` §5: âncoras, **fala v1.1**, **Tela** e **Coluna** (com o y de cada linha). Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna, na ordem. Os gatilhos de palco (`pN`) disparam o desenho descrito na Tela. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões. A fala também está separada em `fisica2_22t2_narracao_v1_1.md` (mesmo texto).
3. `referencia/quadros_alvo_v1_1/`: **posição, tamanho e cor**. São 23 jpg 1920×1080, `00_folha_contato_v1_1.jpg` e o gerador `qa22t2.py` + `base22.py` (matplotlib em unidades do Manim; curvas pela EDO integrada).
   - Aparatos e taça nos alvos são 2D chapado só como referência de posição e escala; no vídeo são a camada Three.js do kit.
   - Se proposta e `qa22t2.py` divergirem numa posição, **vale o `qa22t2.py`** (lista no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §2: **matemática**, conferida em `referencia/verificacao/verifica_22t2.py` → `saida.txt` (sympy + scipy, **36/36**) e `verifica_22t2_v1_1.py` → `saida_v1_1.txt` (**8/8**: pico exato, b = 0,7√(km), unidades, bancada sem colisão).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §2 |
| O que se fala, a ordem e o momento | proposta §5 (fala v1.1) |
| Aparência e posição | alvos v1.1 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0079_oscilador_forcado_ressonancia/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`P3D`**: a taça de cristal em Three.js (§3), com `timeline.json`. Sai primeiro porque o PB5 depende dela.
   2. **`PB1`** (B1-1 a B1-3): calibra fundo, caneta, coluna em x = 0,6, a bancada com motor em 12 cm/u, as setas da mola e do amortecedor e os painéis x_h/x_p. Alvos 05–06.
   3. **`PB2`** (B2-1 a B2-3): a tentativa sem atrito, os três limites com C(ω) e o crescimento linear. Alvos 07–09.
   4. **`PB3`** (B3-1 a B3-5): ponteiros, família A(ω), atraso δ(ω), força com a velocidade, pico exato. Alvos 10–14.
   5. **`PB4`** (B4-1 a B4-4): soma, memória, cresce e satura, batimento que morre. Alvos 15–18.
   6. **`PB5`** (B5-1 a B5-3): máquina de lavar, taça, ícones. Alvos 19–21.
   7. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–04, 22 e 23.
   8. Por último: `montar.py`, `qa_emendas79.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento (lição do preview do EP. 06, que saiu com 68 % de tela parada):** movimento vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Bancada viva:** sempre que a bancada estiver na tela, ela anda pela EDO `m ẍ + b ẋ + k x = F₀ cos ωt` com os valores congelados (RK4, passo ≤ 1/240 s), em 1×, com o motor girando e o suporte indo e vindo. Sem motor (A1, B3-1 sem motor) ela oscila livre e amortecida.
   - **Gráfico nasce com o tempo:** todo x(t) é traçado por um cursor t, junto com o bloco quando a bancada está na tela, em 1× (0,5× se o período for curto). A curva **nunca** está pronta no 1º quadro da âncora. Curvas de A(ω) e δ(ω) são traçadas por um cursor ω, da esquerda para a direita, no gatilho da âncora; a família do B3-2 nasce curva a curva no B3-2.p1.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (bancada, eixo) fica parado no mesmo lugar e não pisca.
   - Ponteiros do B3-1 giram devagar (ω na tela = 0,3 rad/s) até o B3-1.p3; depois param para o triângulo.
   - Cursor ω do B3-3 (os ponteiros das miniaturas giram junto), cursor da máquina de lavar (B5-1), cursor da taça (B5-2).
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, equilíbrio da bancada e centros caem nos **cruzamentos inteiros** da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; mini-cartão `ENSINO MÉDIO` com texto ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 17:15, 960×540, 15 fps) | `renders/v1/yt_0079_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js + `timeline.json` | `threejs/` e `renders/v1/taca/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 23 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0079_oscilador_forcado_ressonancia/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k79.py                   (kit: bancada com motor e amortecedor em 12 cm/u, integrador RK4 da EDO forçada,
                            painel x(t) com cursor, painel A(ω)/δ(ω) com cursor ω, ponteiros, caneta, coluna,
                            cartão/selos, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB5, PS)
  threejs/                 (cena.html, taça em perspectiva, aparatos ortográficos, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa79.py · qa_emendas79.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só portar; não altere):** o longo mais recente fechado da Física II (§0.0 item 5); `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/` para o laço Three.js.

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6, com `3d_threejs:` e `solido_3d:` como estão lá.
- Seção `## Estado` com uma linha por lote.
- No topo: `Série pública: **FÍSICA II · EP. 07**` e `# OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA`.

## 3. Lote P3D: a taça de cristal em Three.js

**O que só o 3D mostra:** que na taça quem vibra é a **borda**, virando elipse para um lado e para o outro, e não a taça inteira tremendo.

**Geometria:**
- Taça de revolução: base (disco r = 1,1), haste fina, bojo que abre até a borda (perfil do alvo 20: borda com raio R = 1,27 u em y ≈ 1,4 u na vista de frente). Vidro claro `#CFE6F0`, transparente (opacidade ~0,25) com contorno de silhueta fino; `MeshBasicMaterial` ou luz plana.
- Deformação do modo de ressonância: `r(φ, z, t) = R(z)·[1 + ε·s(z)·cos 2φ·cos Ωt]`, com `ε = 0,06` e `s(z) = ((z − z_haste)/(z_borda − z_haste))²` no bojo e `s = 0` na haste e na base (a haste não deforma).
- Ω na tela = 2π·1 rad/s (um ciclo por segundo, **câmera lenta**: o real é de centenas de hertz). A legenda Manim fica `DEFORMAÇÃO EXAGERADA · CÂMERA LENTA` (GEO, 14–16 px, embaixo da taça).
- Amplitude: ε cresce de 0 a 0,06 do B5-2.p2 até o fim da fala do B5-2.2 (envelope 1 − e^{−t/3 s}), e no gatilho B5-2.3 a borda trinca: **sem partículas, sem estilhaço animado**; só uma linha de trinca branca fina que nasce na borda e desce 30 % do bojo, e a deformação para.
- **Sem sombra, brilho, reflexo, refração ou partícula.**

**Câmera (perspectiva, fov ~25):**
1. B5-2 (início): de cima, olhando o eixo da taça: a borda é um círculo.
2. B5-2.p1 ("vira elipse"): a borda começa a deformar; câmera parada de cima por 3 s (círculo → elipse → círculo → elipse deitada).
3. Depois gira até **inclinada 35°** em 3 s, parando seco, e fica assim até o fim da âncora (vista do alvo 20).
- Fundo transparente sobre o fundo da Física II; enquanto o 3D está na tela, a retícula sai em fade (padrão §1).
- Em Manim: arcos de som azuis `#5AA2FF` finos chegando da esquerda (B5-2.p2), a seta dupla laranja na amplitude da borda (ponto φ = 0) e a linha GEO tracejada até o ponto do gráfico A(ω) (painel em (3, −3)); o ponto violeta sobe pelo pico estreito junto com ε.

**Render:** PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) do centro da borda e dos pontos da borda em φ = 0 e φ = 90°. A seta dupla do Manim fica presa nesses pontos com erro ≤ 2 px (`alinhamento3d_v1.txt`).

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §5. Pontos que mudam a implementação:

- **Valores congelados:** m = 0,50 kg, k = 20 N/m (ω₀ = 6,32 rad/s, T₀ = 0,99 s), D = 2 cm, F₀ = kD = 0,40 N, b = 0,40 kg/s (γ = 0,40 s⁻¹). Mesma bancada do 2.2-T1 (yt_0078), agora com motor.
- **Bancada (12 cm por unidade, deslocamentos em escala real):** placa do suporte com face direita em x = −7,4 (curso ±0,17 u); motor (disco violeta r = 0,4) em (−7,5, piso − 0,85) com biela; **bloco 0,8 × 0,8 u com equilíbrio em x = −5**; haste do bloco até o pistão em x = −1,5; **cilindro do amortecedor de x = −3 a 0**, preso ao chão. No pico de 15,8 cm (1,32 u) nada encosta: mola com 0,51 u, bloco a 0,28 u do cilindro, pistão 0,18 u dentro das pontas (verificação item 42). Piso em y = 0 (B1-1, B2-1) ou y = 1 (H1, B3-1, B3-4). Na cena encolhida (B1-2, B3-1 se precisar), escale a bancada inteira a partir do canto, mantendo a proporção.
- **H1:** três tempos com o mostrador do motor na ordem da fala: `DEVAGAR` (ω = 2 rad/s), `RÁPIDO` (ω = 15 rad/s), `NO RITMO` (ω₀).
  - Devagar e rápido começam **já no regime estacionário** (x(0) e ẋ(0) do x_p): o bloco copia a mão / fica quase parado e ao contrário desde o primeiro quadro. (Partindo do repouso, o transiente sujaria os dois primeiros tempos.)
  - No ritmo começa **do repouso** e cresce em 1× até passar de 15 cm (~7,4 s), casando com "e o bloco vai crescendo, crescendo".
  - Painel duplo com origem (−7, −2), 1 u = 0,5 s, x em 1 u = 16 cm, janela que rola (últimos 4,8 s); rótulos `MÃO` (azul) e `BLOCO` (laranja) na ponta direita das curvas.
  - Régua de amplitude: do equilíbrio até o pico, rótulo `15,8 cm`, em cima do bloco (y = 2,15).
  - Amortecedor presente a 30 % de opacidade, sem rótulo; acende em 100 % no B1-1.
- **A1:** painel (−3, −2), 1 u = 1 s; oscilador livre amortecido morrendo, com envoltória HEAT, traçado por cursor.
- **R1:** cartão grande (x de −4 a 4, y de −1,5 a 2,5); no 4º gatilho o selo `ENSINO SUPERIOR` e o cartão sai.
- **Mini-cartão `ENSINO MÉDIO` (B3-2.6, B3-5.7, B5-3.4):** canto inferior direito (alvo 11 e 14: x de 5,3 a 7,6, topo em y = −2,3) ou superior direito no B5-3 (alvo 21); entra no gatilho do ✓, fica ~3,5 s e sai. Texto ≥ 14 px.
- **B1-1:** só **duas** setas de força em cima do bloco: mola `k(D cos ωt − x)` azul-gelo e amortecedor `−bẋ` HEAT, as duas vivas (comprimento proporcional à força do instante). Sem seta de resultante. `D cos ωt` voa do rótulo do suporte para a B1-1.1.
- **B1-2:** os dois painéis pequenos (x_h e x_p) e a soma (B1-2.p1) traçados por cursor.
- **B1-3:** painéis (−7, 1) e (−7, −2), 1 u = 1 s; x_h com a envoltória e^{−γt}; `x_h = …` voa do painel.
- **B2-1:** bancada sem amortecedor (apagado a 18 %, legenda `SEM ATRITO, POR ENQUANTO` em (−5, −0,6)); chave GEO `k/m = ω₀²` ao lado da B2-1.6.
- **B2-2:** painel C/D × ω com origem (−7, 0), ω₀ em x = −4 (1 u = ω₀/3), C/D de −2,5 a 2,5 (1 u = 1·D); assíntota violeta tracejada em ω₀; pontos `DEVAGAR` e `RÁPIDO`; miniaturas bloco+mão em fase e em oposição; `mω²` e `k` riscados por glyph map; `|C| → ∞`.
- **B2-3:** painel (−7, −1), 1 u = 1 s, x em **1 u = 20 cm** (legenda pequena `1 u = 20 cm`); x(t) traçado por cursor; envelope ±(6,3 cm/s)·t; B2-3.p2 troca por ω = 5 rad/s do repouso (batimento, picos de 10,7 cm, período 4,74 s) por ~5 s; B2-3.p3 volta o traço linear.
- **B3-1:** bancada sem motor no topo (piso y = 1); ponteiros com origem **(−7, −1)**, comprimentos proporcionais para ω = 0,9 ω₀; depois o triângulo ampliado ×4 com o vértice do ângulo em **(−5, −3)**, ligado ao original por uma linha GEO fina; arco âmbar δ.
- **B3-2:** painel A/D × ω com origem **(−7, −3)**, ω₀ em x = −4, A/D de 0 a 8 em 4 u; a curva da bancada (pico 7,9·D) e a família do Sears b = 0,2; 0,4; 0,7; 1,0; 2,0 √(km) (picos 5,0; 2,6; 1,5; 1,15·D; a última sem pico), nascendo uma a uma de b grande para b pequeno.
- **B3-3:** painel δ × ω com origem **(−7, −3)**, δ de 0 a π em 3 u; miniaturas de ponteiros em (−6, 1), (−4, 1), (−2, 1); B3-3.p2 acende o trecho à direita de ω₀ com `k − mω² < 0` em GEO.
- **B3-4:** bancada em ressonância (piso y = 1) com as setas v (violeta) e F (azul) vivas, sempre apontando para o mesmo lado; painel (−7, −2), 1 u = 0,25 s, com x, v e F traçados por cursor; balanço entra no B3-4.p1 à direita (x ≈ 5).
- **B3-5:** painel com origem **(−7, −3) = (0,6 ω₀; 0,8·D)**, 1 u = 0,1 ω₀ na horizontal e 0,2·D na vertical; **b = 0,7√(km)**: A/D laranja (pico 1,52·D em 0,869 ω₀) e ωA/(ω₀D) violeta tracejada no mesmo eixo (pico 1,43 em ω₀); marcas `ω_pico` âmbar e `ω₀` violeta; legenda `ATRITO EXAGERADO PARA ENXERGAR`. B3-5.p1 troca pelas curvas da bancada real (diferença de 0,40 %, some no traço).
- **B4-1:** três painéis (−7, 2), (−7, 0), (−7, −2), 1 u = 2 s, ±0,8 u; x_p com ω = 4 rad/s e **3,3 cm**; `+` e `=` em x = −7,5; partindo do repouso; a soma traçada por cursor junto com as de cima.
- **B4-2:** painel (−7, 0), 1 u = 2 s, x em 1 u = 6 cm; três condições iniciais em **três cores**: repouso laranja `#D2823A`, 10 cm parado turquesa `#2EE6D0`, −5 cm com 0,5 m/s GEO `#B8C4DA`; rótulos `REPOUSO`, `10 cm`, `−5 cm` à esquerda do eixo, na altura de cada partida; régua `37 % · 14 % · 5 % · 2 %` a cada 2,5 s.
- **B4-3:** painel (−7, 0), 1 u = 1 s, x em **1 u = 8 cm**; x(t) do repouso em ω₀ por cursor; envelope tracejado; reta inicial GEO; linha de 15,8 cm acende no B4-3.p2.
- **B4-4:** painel (−7, 0), 1 u = 2 s, x em 1 u = 6 cm; ω = 5 rad/s do repouso, com atrito; traço sem atrito GEO a 30 % só nos primeiros 10 s.
- **B5-1:** máquina de frente (x de −6,5 a −2,5); painel A(ω) com origem **(1, −3)**; curva de massa desbalanceada `r²/√((1 − r²)² + (2ζr)²)` com patamar baixo à direita (linha GEO pontilhada do patamar, nota `CURVA ESQUEMÁTICA`); cursor violeta cruza o pico no B5-1.p1 e a máquina chacoalha; mostrador até `1.200 rpm`.
- **B5-2:** §3; painel A(ω) estreito com origem **(3, −3)**.
- **B5-3:** quatro ícones ortográficos em x = −5,5; −2; 1,5; 5 (y = 0,5), uma linha embaixo de cada; mini-cartão com ✓ na linha 3.
- **S1:** painel A(ω) com origem (−7, −1) e painel δ(ω) com origem (−7, −3).
- **S2:** CTA em dois tempos (padrão); depois a prévia com origem (−3, −2), ω₀ em x = 0, três curvas da família, setinhas `<->` na meia altura **sem número**, pergunta em y = 2,6 e cartão `PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA`.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)
A proposta §5 ainda traz algumas origens antigas (y = −0,5, −2,5, −2,2, −2,3 etc.). **Valem as do §4 acima e dos alvos v1.1**, todas em cruzamento inteiro:

| Âncora | Origem(s) |
|---|---|
| H1 | painel (−7, −2); equilíbrio da bancada x = −5, piso y = 1 |
| A1 | (−3, −2) |
| B1-1, B2-1 | equilíbrio x = −5, piso y = 0 |
| B1-3 | (−7, 1) e (−7, −2) |
| B2-2 | (−7, 0) |
| B2-3 | (−7, −1) |
| B3-1 | ponteiros (−7, −1); triângulo ×4 em (−5, −3); bancada piso y = 1 |
| B3-2, B3-3, B3-5 | (−7, −3) |
| B3-4 | painel (−7, −2); bancada piso y = 1 |
| B4-1 | (−7, 2), (−7, 0), (−7, −2) |
| B4-2, B4-3, B4-4 | (−7, 0) |
| B5-1 | (1, −3) |
| B5-2 | (3, −3) |
| S1 | (−7, −1) e (−7, −3) |
| S2 | (−3, −2) |

Outras divergências:
1. **Linhas que quebram em duas** (as seguintes descem 0,75 u): B2-3.5 (a conta, depois `= 0,063 m/s = 6,3 cm/s`), B3-2.5 (a conta, depois `= 0,158 m = 15,8 cm`), B3-5.4 (`√(k/m − b²/2m²)`, depois `= √(ω₀² − 2γ²)`, em moldura); no B3-5, `BANCADA` em y = −1,25 e `VELOCIDADE` em y = −2,0; `ω_d = √(ω₀² − γ²)` pequeno em GEO à direita da moldura (B3-5.4b).
2. **H1:** coluna centrada em x = 4,2, y = 0,4; mostrador em (5,5, 1,6).
3. Outras linhas longas (R.1, B1-1.3, B1-2.4, B2-3.2, B3-1.4, B3-1.5, B3-5.2, B4-1.1, S.3): se passarem de x = 7,6 u em 1080p, quebram em sublinha com o mesmo gatilho.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | no ritmo, ~10 s depois de começar do repouso, `NO RITMO: SETE VEZES O CURSO DA MÃO` |
| 02 | H1 | tempo rápido, `RÁPIDO: QUASE PARADO, AO CONTRÁRIO` |
| 03 | A1 | título + retomada |
| 04 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 05–06 | B1-1, B1-3 | última linha da âncora |
| 07–09 | B2-1 a B2-3 | última linha |
| 10–14 | B3-1 a B3-5 | última linha (11 e 14 com o mini-cartão) |
| 15–18 | B4-1 a B4-4 | última linha |
| 19 | B5-1 | cursor depois do pico, máquina calma |
| 20 | B5-2 | câmera a 35°, borda em elipse, ponto no topo do pico |
| 21 | B5-3 | quatro linhas + mini-cartão ✓ |
| 22 | S1 | as três linhas |
| 23 | S2 | pergunta + família + cartão `PRÓXIMO VÍDEO` |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §5. Degraus que **não** podem ser fundidos:
- **B1-1.3 → 1.5:** `mẍ = kD cos ωt − kx − bẋ` → `−kx` e `−bẋ` atravessam a igualdade por glyph map → `mẍ + bẋ + kx = F₀ cos ωt` → `F₀ = kD` com a chave azul.
- **B1-2.1 → 2.5:** operador `L[x]` → `L[x_h] = 0` → `L[x_p] = F₀ cos ωt` → `L[x_h + x_p] = 0 + F₀ cos ωt` → `x = x_h + x_p`.
- **B2-1.1 → 1.6:** a derivada segunda escrita → substituição → `cos ωt` dos dois lados → `C = F₀/(k − mω²)` → `C = (F₀/m)/(ω₀² − ω²)` com a chave `k/m = ω₀²`. Nenhuma linha começando por `=`.
- **B2-2.1 / 2.3:** o termo desprezado riscado por glyph map antes do resultado.
- **B2-3.2 → 3.6:** solução do repouso → limite `(F₀/m)·(−t sen ω₀t)/(−2ω₀)` com a chave "derivada em ω, em cima e embaixo" → os dois sinais de menos se cancelam por glyph map → `x = (F₀/2mω₀) t sen ω₀t` → `F₀/2mω₀ = 0,40/(2·0,50·6,32)` → `= 0,063 m/s = 6,3 cm/s`.
- **B3-1.1 → 1.6:** `ẋ_p` e `ẍ_p` como rotação de +π/2 e +π (cada uma em linha própria) → `F₀² = (k − mω²)²A² + (bω)²A²` (Pitágoras no triângulo) → `A = …` → `tg δ = …`.
- **B3-2.3 → 2.5:** `k − mω₀² = 0` → `A(ω₀) = F₀/(bω₀)` → `A(ω₀) = 0,40/(0,40·6,32)` → `= 0,158 m = 15,8 cm`.
- **B3-3.3:** `tg δ → ∞ ⇒ δ = π/2`.
- **B3-5.1 → 5.4:** `g(ω)` → `dg/dω = 2(k − mω²)(−2mω) + 2b²ω = 0` → o fator `2ω` cancelado por glyph map → `k − mω² = b²/2m` → `ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²)` (a chave `γ = b/2m` em HEAT ao lado).
- **B4-2.1:** a chave `γ = b/2m = 0,40/(2·0,50) = 0,40 s⁻¹` escrita antes dos percentuais.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `D cos ωt` do suporte (B1-1.1), `k`, `b`, `m` da bancada (B1-1), `x_h` do painel (B1-3.1), `kA`, `bωA`, `mω²A` dos ponteiros para a B3-1.4, `15,8 cm` do pico (B3-2.5 → régua do B4-3).

## 6. QA (rode `qa79.py`, `qa_emendas79.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; origens e equilíbrios conforme §4.1 (`grade_v1.txt`); nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 112 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | EDO por RK4 ≤ 1/240 s. Estacionário: 2,22 cm e 2,5° (ω = 2), 15,8 cm e 90° (ω₀), 0,43 cm e 176° (ω = 15), 3,3 cm (ω = 4), 5,15 cm (ω = 5), ± 1 %. Do repouso em ω₀: inclinação inicial 6,3 cm/s; envelope (F₀/bω₀)(1 − e^{−γt}) com erro < 0,1 cm; passa de 15 cm em ~7,4 s. Sem atrito em ω = 5: batimento de 4,74 s e 10,7 cm. Três partidas do B4-2 iguais a menos de 0,04 mm aos 20 s. Na bancada, no pico, nada encosta (mola ≥ 0,5 u; bloco ≥ 0,25 u do cilindro) |
| 6 | Gráficos | assíntota do B2-2 exatamente em ω₀; todas as δ(ω) cruzando π/2 no mesmo ponto; picos da família 5,0 / 2,6 / 1,5 / 1,15·D; B3-5 com pico de A em 0,869 ω₀ e de ωA em ω₀; envelope do B4-3 tangente à reta inicial em t = 0; nenhuma curva cortada na borda do painel |
| 7 | Movimento (`tela_parada_v1.txt`) | diff entre quadros: listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA) e o % de tela parada, que deve ficar **≤ 25 %** (mesmo critério do handoff v2 do EP. 06); todo x(t) traçado por cursor (curva nunca pronta no 1º quadro); bancada sempre andando quando está na tela |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0 (nenhum quadro com elementos das duas âncoras, exceto os que persistem); ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |
| 9 | Three.js | taça com ε = 0,06, s(z) e haste rígida; câmera de cima → 35° parando seco; seta dupla presa à borda ≤ 2 px; custo por quadro registrado; sem sombra/brilho/reflexo/partícula |
| 10 | Ponte | cartão R1 com selo GEO; mini-cartão com ✓ turquesa na linha 2 no B3-2.6, `✓ QUASE` na linha 1 no B3-5.7, ✓ na linha 3 no B5-3.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 em B3-3, B3-4, B4-1 e B4-3; nenhum livro na tela |
| 11 | Cores | x, A, D laranja (x_h `#F2A65E` tracejado, x_p `#B8692E`); ω, ω₀, ω_d, v violeta; F, F₀ azul; k azul-gelo; m rosa; b, γ HEAT (inclusive no expoente); δ âmbar; B4-2 em três cores distintas; "sen" e "tg" na tela |
| 12 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos/unidades 16 px; mini-cartão ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta; kerning do Space Grotesk conferido (o "I" quebrou no EP. 06) |
| 13 | Alvos | 23 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a cena Three.js (taça: geometria nova, nada portado do arsenal), as camadas ortográficas usadas, a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`.
- Animar o bloco com fórmula aproximada em vez da EDO; bancada em outra escala que não 12 cm/u (a de 4 cm/u da v1 colidia).
- Fator Q, largura medida do pico ou potência média na tela (ficam para o 2.2-T3); a prévia do S2 mostra a largura **sem número**.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, estilhaço, câmera passeando.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; reescrever a fala (letra solta, tags e pronúncia já estão limpas na v1.1).

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 23 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
