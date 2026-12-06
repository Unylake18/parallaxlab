# HANDOFF v2 · yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24t1_handoff_v2_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v2 refinada** (`referencia/fisica2_24t1_narracao_v2.md`, igual à fala da proposta v2 §(b)); ela marca gatilhos e tempos do preview. A voz só vem no HANDOFF FINAL, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0086` · **FÍSICA II · EP. 14** (provisórios; vizinhos: integrador do 2.3 = yt_0085 · EP. 13, equação de onda = yt_0087 · EP. 15). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **18:48** de fala (3.384 palavras a 3 palavras/s, 99 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js**, o **slinky** do B2-1 (extra aprovada no padrão da série §5). Todo o resto é 2D no Manim.
> **O que mudou da v1 para a v2:** proposta, narração, handoff e `qa24t1_v2.py` alinhados após auditoria completa (ver Proposta v2 §(g)): corrigidos bugs físicos/geométricos dos alvos v1 (sinal da reta tangente no B4-1, compressão/rarefação no slinky B2-1, orientação do triângulo de forças no B3-3, cronômetro `1,5 s` no alvo 02 H1, chegada `2,0 m` no B3-1, 1ª conta puxada no A1), eliminadas 6 sobreposições visuais (H1, R1, B1-4, B3-4, B3-5, B4-2), mini-cartão `ENSINO MÉDIO` redimensionado para cumprir ≥ 14 px e narração refinada para ElevenLabs v4.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0086_*`:
   - se não existe, crie `videos_longos/yt_0086_pulsos_ondas_progressivas/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0086_pulsos_ondas_progressivas/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não crie nada global**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit mais recente da Física II que já tenha preview (yt_0084 → yt_0080 → yt_0079 → yt_0078, nessa preferência): caneta, coluna, cartão/selos, mini-cartão `ENSINO MÉDIO`, painéis com cursor, montagem e QA. **A corda de contas** vem do **yt_0084** (EP. 12) se ele já existir no repositório (mesmas contas brancas, fio de aço); se não existir, desenhe-a pela geometria do §4. **Kit Three.js:** parta da unidade da Física II mais recente com cena Three.js renderizada (`videos_longos/yt_007*/threejs/` ou `yt_008*/threejs/`); se não houver, dos modelos `videos_longos/yt_0015_momento_impulso/threejs/` e `yt_0016_sistemas_momento/threejs/`. **Copie; não altere as unidades de origem.**
6. Se a unidade do EP. 15 (`yt_0087_*`) já existir no repositório, **não mexa nela**: os dois vídeos usam a mesma corda e os mesmos números, mas cada um tem o seu kit.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF).
2. `referencia/fisica2_24t1_pulsos_ondas_progressivas_proposta_v2.md` §(b): âncoras, **fala**, **Tela**, **Coluna** e **Palco**. Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento único de palco `.pN`, na ordem do texto (99 gatilhos). No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões.
3. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. São 22 jpg 1920×1080 **já com todas as correções do §4.1**, `00_folha_contato_v2.jpg` e o gerador `qa24t1_v2.py` + `base24.py`. A pasta `quadros_alvo_v1/` não vai no pacote (tinha os erros do §4.1).
   - O alvo 11 (slinky) é uma amostra 2D: vale para a posição das duas mesas empilhadas, não para o desenho da mola nem para a ordem invertida de `COMPRESSÃO`/`RAREFAÇÃO` do JPG v1.
4. Proposta v2 §(c): **matemática**, conferida em `referencia/verificacao/verifica_24t1.py` → `saida.txt` (sympy, **55/55**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff v2: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta v2 §(c) (`verifica_24t1.py`, 55/55) |
| O que se fala, a ordem e o momento | narração v2 (= proposta v2 §(b)) |
| Aparência e posição | `qa24t1_v2.py` + §4 / §4.1 deste handoff (JPGs v2) |
| Procedimento e QA | este handoff v2 |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0086_pulsos_ondas_progressivas/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB1`** (B1-1 a B1-4): calibra fundo, caneta, coluna em x = 0,6, a **corda viva** pelas fórmulas exatas, painéis com cursor (FOTO, FILME, MÃO) e glyph maps. Alvos 07–10.
   2. **`PB3`** (B3-1 a B3-5): três cordas com cronômetros, unidades, rampa do impulso com os dois triângulos (mesma orientação!), poço da mina, bloco na água (3 setas visíveis). Alvos 13–18.
   3. **`PB4`** (B4-1, B4-2): setas de velocidade das contas, reta tangente (inclinação negativa!), corda de 20 m com rolagem na coluna. Alvos 19–20.
   4. **`PB2`** (B2-1, B2-2): cena Three.js do slinky com `timeline.json` (compressão na frente/direita, rarefação atrás/esquerda), depois terremoto com sismógrafo. Alvos 11–12.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–06, 21 e 22.
   6. Por último: `montar.py`, `qa_emendas86.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real** (por exemplo, o Three.js não roda): não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso de luz, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** movimento vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva:** sempre que uma corda estiver na tela, ela anda pela fórmula exata da âncora (§3), em 1×, quadro a quadro. As contas **só se mexem na vertical** (x fixo; é a física do vídeo). O fio é a curva contínua y(x, t) passando pelo centro das contas, não segmentos retos entre elas. Quando a âncora não pede outra coisa, a mão repete o pulso de referência a cada 6 s (corda comprida o bastante para não haver reflexão: o pulso sai pela borda direita).
   - **"Congela":** nos gatilhos que dizem "congela", a corda para no instante do §3 e o cronômetro fica laranja; volta a andar no gatilho seguinte de palco ou na saída da âncora, como a Tela pede.
   - **Gráfico nasce com o tempo ou com o cursor:** os painéis FOTO, FILME, MÃO e SISMÓGRAFO são traçados por cursor, junto com a corda (FILME e MÃO em tempo real; FOTO por um cursor em x enquanto a corda está congelada). Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (a corda de cima no B1-1 → B1-2 → B1-3) fica no mesmo lugar e não pisca.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** mão, fio, origens de painel e réguas caem nos valores do §4 (1 u = 120 px). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos, réguas e unidades 16 px; mini-cartão e rótulos de legenda ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Você tem liberdade, e o pedido é que use, para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** contas (pequeno brilho de tom na borda, sem sombra), fio, pegador da mão no trilho, ícones do mapa do módulo e do R1, estrela do tremor e triângulo da estação, poço e caixa de minério, parede, polia, bloco e balde do B3-5, poste do B4-2.
- **Gráficos:** espessura e suavidade das curvas, cursores, eixos, marcas, a grade própria dos painéis, as setas das contas.
- **Animação:** easing, ritmo dos cursores, entrada do mapa do módulo parada a parada, a troca de palco, o crescimento das chaves (`v t` no B1-2), o acender dos triângulos do B3-3, a subida do balde.
- **Three.js:** material e luz do slinky (metal fosco, sem reflexo espelhado), espessura do arame, a mesa (plano escuro discreto), o enquadramento fino da câmera 3/4 dentro do que o alvo 11 fixa.

O que **não** é liberdade: a física (fórmulas do §3, tempos, velocidades), a retícula e as posições do §4, a paleta, os gatilhos e a ordem da caneta, a regra de nada pronto no 1º quadro e a lista do §8. Registre no relatório o que você melhorou além dos alvos.

---

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 19 min, 960×540, 15 fps) | `renders/v1/yt_0086_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros e vídeo do Three.js (preview) + `timeline.json` | `threejs/slinky/` (§4, B2-1) |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 22 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento_threejs_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte (salvo onde o §4.2 diz outro instante).

## 2. Criar a unidade

```
videos_longos/yt_0086_pulsos_ondas_progressivas/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k86.py                   (kit: corda de contas viva com yfun(x, t), mão no trilho, régua, cronômetro;
                            painel com grade própria e cursor; chaves; triângulo sombreado;
                            caneta, coluna, cartão/selos, mini-cartão ENSINO MÉDIO ≥ 14 px)
  cena.py                  (PH, PA, PB1…PB4, PS)
  threejs/slinky/          (cena Three.js do B2-1: index.html/js, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa86.py · qa_emendas86.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 14**
# PULSOS E ONDAS PROGRESSIVAS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T1 (teoria)
referencia: Moysés vol. 2 §5.1–5.2 (p. 98–103), cap. 5 Problemas 2(a) e 3 (p. 120); Sears vol. 2 §15.1, §15.2, §15.4 (1º método, Ex. 15.3), Q15.2; Feynman vol. 1 §47-1 (consulta)
3d_threejs: slinky (B2-1): pulso transversal e longitudinal na mesma mola, câmera 3/4 parada
solido_3d: nenhum do arsenal Blender (slinky modelado em Three.js na unidade)
valores: corda F_T = 2,0 N, μ = 2,0 kg/m (v = 1,0 m/s); corda 2 F_T = 8,0 N (v = 2,0 m/s); corda 3 μ = 8,0 kg/m (v = 0,50 m/s); pulso A = 0,15 m, b = 0,30 m
## Estado
(uma linha por lote)
```
(A numeração interna fica só na ficha; nunca na tela, na fala ou na descrição.)

## 3. Física e números (congelados)

- **Bancada:** corda de contas brancas **deitada numa mesa lisa, vista de cima**. F_T = 2,0 N, μ = 2,0 kg/m, v = √(F_T/μ) = 1,0 m/s. Corda 2: F_T = 8,0 N, v = 2,0 m/s. Corda 3: μ = 8,0 kg/m, v = 0,50 m/s (contas maiores, raio 0,10 u).
- **Escala da corda:** **3 u por metro nas duas direções** (altura em escala real; A = 0,15 m = 0,45 u). Contas a cada 0,10 m (0,3 u), raio 0,07 u. Exceção: B4-2 (§4).
- **Pulso de referência:** f(s) = A b²/(b² + (s − 0,5)²), A = 0,15 m, b = 0,30 m. **y(x, t) = f(x − v t)**: pico em x = 0,5 + v t. A mão faz y(0, t) = f(−v t) desde t = −1,5 s (3 mm, imperceptível): o pulso **nasce da mão**, nunca aparece pronto. Em t = 1,0 s: pico em 1,5 m; y(1,8 m) = y(1,2 m) = A/2. Em **t = 1,5 s**: pico em **2,0 m** (alvo 02 H1). Em t = 2,0 s: pico em 2,5 m (alvo 01 H1). Inclinação máxima −0,325 na frente (`s = 0,5 + b/√3`), +0,325 atrás; v_y máxima 0,33 m/s.
- **Leitura no tempo (todo pulso feito pela mão):** y(x, t) = y_mão(t − x/v). Use essa forma para a mão torta (B1-4), a corda de 20 m (B4-2), a fila do A1 e o S2.
- **B1-3 (para a esquerda):** pulso de mesma forma entrando pela borda direita, y = f_g(x + v t) com v = 1,0 m/s, só depois que o 1º saiu do quadro (nunca se cruzam). Corcova que pisca: y = A e^(−s²/b²)·e^(−τ²) no lugar, com τ variando de −1,5 a 1,5 em loop (2 s por ciclo), miniatura embaixo (§4).
- **B1-4, mão torta:** y_mão(t) = 0,30 t (0 ≤ t ≤ 0,5 s), 0,15 − 0,15 (t − 0,5) (0,5 ≤ t ≤ 1,5 s), 0 fora. Congela em t = 2,0 s: frente 2,0 m, pico 1,5 m, cauda 0,5 m; inclinações −0,30 (frente) e +0,15 (trás).
- **B3-1:** pulso centrado em `x = v t` (`f_c(s) = A b²/(b² + s²)`), nascendo da mão desde `t = −1,5 s`; o cronômetro de cada corda zera em `t = 0` quando o **pico passa pela mão (`x = 0`)**. Cruzam a chegada de **2,0 m** em 2,0 s / 1,0 s / 4,0 s. Os dois pulsos da corda 1: estreito e baixo (A = 0,08 m, b = 0,15 m) e largo e alto (A = 0,20 m, b = 0,45 m), um depois do outro, cada um com o seu cronômetro zerado.
- **B3-3, rampa:** a mão passa a subir com v_y = 0,30 m/s constante a partir de t = 0; y(x, t) = v_y (t − x/v) para x < v t, 0 depois; bico P em x = v t (v = 1,0 m/s). Congela em t = 1,2 s (rampa de 1,2 m, altura 0,36 m). Todas as contas da rampa com a mesma seta v_y. Força da mão na corda: (−F_T, +F_y), paralela à rampa. Inclinação 0,30: tensão ≈ F_T (erro +4,4 %, nota na tela).
- **B3-4, poço:** F_T = 196 N, μ = 0,0250 kg/m, v = 88,5 m/s, t = 0,904 s (80,0 m). Em 1×, o pulso sobe em 0,90 s: a pessoa no fundo sacode **três vezes**, uma a cada 2,5 s; o cronômetro zera em cada sacudida e para em `0,90 s` na chegada.
- **B3-5, bloco:** razão das velocidades 0,955; ρ = 7,6 ρ_água. No fio horizontal (4,84 u até a polia), um pulso de referência nasce junto à parede esquerda a cada **3,2 s** (velocidade de tela **2,0 u/s** antes do mergulho; **1,91 u/s** depois, mesma razão 0,955 — cada pulso chega à polia em 2,4–2,5 s antes de o próximo nascer); o mostrador `v: 100 % → 95,5 %` acompanha a subida do balde.
- **B4-1, velocidade das contas:** v_y = −v ∂y/∂x = −v f′(x − v t). Seta de cada conta com **1,6 u por m/s**, só se |v_y| > 0,03 m/s; atualizada quadro a quadro com o pulso andando. A reta tangente (B4-1.p2) fica presa ao ponto de inclinação máxima da frente (`x = pico + b/√3`), com **inclinação negativa `slp = −0,325`**, andando junto com o pulso.
- **B4-2, corda de 20 m:** μ = 0,100 kg/m, v = 10,0 m/s. y_mão(t) = 0,20 t (0–0,5 s), 0,10 − 0,10 (t − 0,5) (0,5–1,5 s), 0 fora; y(x, t) = y_mão(t − x/10). Congela em t = 1,7 s: frente 17 m, pico 12 m, cauda 2,0 m; v_y = +0,20 m/s na frente, −0,10 m/s atrás. Escala horizontal 0,33 u/m (20 m = 6,6 u), **altura ampliada 20×** (0,10 m = 0,66 u), contas a cada 0,5 m, raio 0,05 u. O pulso não chega ao poste antes do congelamento (chegaria em 2,0 s); depois do congelamento a corda fica congelada até a saída (nada de reflexão).
- **B2-1, slinky (Three.js):** mola de 2,0 m deitada na mesa, 80 espiras, uma pintada de turquesa (espira 30 na transversal, 38 na longitudinal). Transversal: deslocamento lateral = f(x − v t) (A = 0,15 m, v = 1,0 m/s). Longitudinal: deslocamento positivo ao longo da mola **u(x, t) = (0,10/0,15) · f(x − v t)** (amplitude 0,10 m, suave): **na frente do pulso (direita, ∂u/∂x < 0) as espiras se apertam (`COMPRESSÃO`) e atrás (esquerda, ∂u/∂x > 0) se afastam (`RAREFAÇÃO`)**. Mão = a 1ª espira, que faz y(0, t) ou u(0, t).
- **B2-2, terremoto:** v_P ≈ 6,0 km/s, v_S ≈ 3,5 km/s, d = 84 km, chegadas em 14 s e 24 s, Δt = 10 s. Em 1× (sismógrafo dura 30 s): frente P cruza em 14 s e S em 24 s; cursor do sismógrafo anda junto (1 u = 5 s).
- **S2:** a mão repete o pulso de referência a cada 1,0 s e, no 2º trecho da fala, passa a oscilar y_mão(t) = 0,12 sen(2π t) (m, s), sem parar; y(x, t) = y_mão(t − x/v). Nenhuma fórmula disso na tela.

## 4. Gestos de tela (por âncora)
Posições em u, origem no centro (1 u = 120 px a 1080p):

- **Corda padrão (B1, B3-2, B4-1):** mão em **x = −7,0**; fio em **y = 1,8** (B3-3: mão em −6,75, fio em 1,2; B4-1: fio em 1,4); corda visível até x = −0,4 (2,2 m) e segue além em fade fino. Linha de repouso tracejada branca 25 %. Rótulo `VISTA DE CIMA · MESA LISA` (GEO 14 px) em `(x_mão + 0,1, fio − 0,95)` (exceções: H1 em `(−6,4, −1,05)` abaixo da régua; B3-3 no alto em `(−6,75, 2,9)`).
- **H1:** corda larga com mão em **x = −6,5**, fio em **y = 0,6**, 4,5 m visíveis; régua GEO em y = −0,35 com 0 a 4 m; `VISTA DE CIMA · MESA LISA` em `(−6,4, −1,05)`; cronômetro em (6,0, 2,4); seta `v` violeta acima da crista. H.p2: conta em x = 2,0 m com anel turquesa, rastro tracejado GEO e chave vertical `15 cm` **à direita com folga ou com rótulo acima** (ex.: chave em `x2 + 0,32`, rótulo `15 cm` em `(x2 + 0,95, 1,28)` livre das contas). No alvo 02 (conta de 2,0 m no ponto mais alto), cronômetro marca **`t = 1,5 s`**. Coluna centrada em (0, −2,4), uma linha por vez; H.3 no topo (0, 3,05).
- **A1:** título padrão; mapa do módulo (`ONDAS MECÂNICAS`) com 6 paradas em x = −6,0 … 6,0. Retomada (`UMA FILA DE CONTAS`): 8 contas grandes (raio 0,16) de x = −5,5 a 2,5 em y = 0,6, a **1ª conta (extrema esquerda, `x = −5,5`) puxada** (anel turquesa, seta azul F) e as vizinhas indo atrás com atraso `y_j(t) = y_0(t − j·0,25 s)`; frase em (0, −2,6).
- **R1:** cartão grande (x de −4,6 a 4,6, y de −2,0 a 2,6), três linhas com desenhos à esquerda **todos acima do fundo do cartão (`zorder` superior)** (ola, mola visível!, corda). Selo `ENSINO SUPERIOR` turquesa em (0, −2,6). Encolhe para o slot e some antes do B1-1.
- **Mini-cartão `ENSINO MÉDIO` (texto ≥ 14 px reais a 1080p!):** escala ~0,70 (largura ~3,0 u, altura ~1,45 u), linhas `ONDA LEVA ENERGIA`, `TRANSV. × LONGIT.`, `v = √(F_T/μ)`. No B2-1, slot no canto inferior direito com canto superior esquerdo em **(4,3, −2,0)**, aparecendo no **3º gatilho (`B2-1.2`)** com ✓ na linha 2. No B3-3, vai para **(−2,8, −1,5)** e ganha ✓ na linha 3 no `B3-3.7`, mantendo o ✓ da linha 2.
- **B1-1 (`FOTO E FILME`):** corda padrão; conta em x = 1,0 m com anel turquesa no B1-1.p2; cronômetro em (−1,2, 2,9), laranja em 1,0 s. Painel `FOTO`: origem **(−7,0, −2,7)**, **2,7 × 1,5 u**, x de 0 a 2,0 m (1,35 u/m) com marcas `0, 1, 2`; título em (−5,65, −0,75). Painel `FILME DE UMA CONTA`: origem **(−3,3, −2,7)**, **2,7 × 1,5 u**, t de 0 a 3,0 s (0,9 u/s) com marcas `0, 1, 2, 3`; título em (−1,95, −0,75). Grade própria `#1A4A58` só dentro dos painéis. Coluna: 2,5; 1,75; 1,0.
- **B1-2 (`O REFERENCIAL QUE ANDA JUNTO`):** sombra GEO 40 % do perfil de t = 0 (B1-2.p2). Eixos `O′x′` turquesa presos ao pico (`x′` à direita da ponta ou abaixo do eixo, livre das contas). Chave GEO `v t` em y = 1,2. Coluna em 2,5; 1,75; 1,0; 0,25; −0,5; −1,1; −1,85; −2,6; moldura turquesa em `y(x, t) = f(x − v t)` (y = 0,25). Manter `y(x, t) = ...` em B1-2.6 (glyph map) e separador `·` + unidades em B1-2.7 (`t = 1,0 s: PICO EM x = 1,5 m  ·  y(1,8 m; 1,0 s) = A/2`; quebra em 2 sublinhas se passar de x = 7,6).
- **B1-3 (`PARA QUE LADO ANDA?`):** corda sem pegador à esquerda no B1-3.p1; seta `v` para −x sobre a crista. Miniatura da corcova que pisca embaixo (fio de x = −5,8 a −2,2 em y = −2,4; `✗` GEO em (−1,8, −1,8); `CRESCE E SOME NO LUGAR` em (−4,0, −2,85)). Coluna 2,5; 1,75; 1,0; 0,25; moldura na B1-3.4.
- **B1-4 (`A CORDA GUARDA A HISTÓRIA DA MÃO`):** corda padrão com mão torta; painel `MÃO` em (−6,6, −3,0), 4,0 × 1,5 u. No B1-4.p2 (congela em 2,0 s): chaves `0,5 m` e `1,0 m` em y = 1,45; subida no painel e frente na corda em turquesa, com `SUBIDA` em **(−5,25, −2,05)** (ao lado direito da rampa de subida, livre de `y(0, t)`) e `FRENTE` sobre a frente na corda. Coluna 2,5; 1,75; 1,15; 0,3; −0,45; −1,05.
- **B2-1 (`TRANSVERSAL E LONGITUDINAL`):** Three.js, duas mesas empilhadas (cima y ≈ 1,6 transversal; baixo y ≈ −1,7 longitudinal, entra em B2-1.p1). Câmera 3/4 parada. Rótulos presos por `timeline.json`: seta laranja curta na espira pintada (vertical em cima, **horizontal embaixo**), seta violeta `v` na frente do pulso (nas duas molas), **`RAREFAÇÃO` atrás (esquerda) e `COMPRESSÃO` na frente (direita)** acompanhando as regiões reais da mola. Coluna 2,5; 1,75; 1,0 (sem `✓` na B2-1.3); mini-cartão no slot `(4,3, −2,0)` no 3º gatilho (`B2-1.2`) com ✓ na linha 2.
- **B2-2 (`TERREMOTO: DUAS ONDAS, DUAS VELOCIDADES`):** estrela em (−6,6, 1,9), estação em (−1,0, 1,9), chave `d = 84 km` (`d` em GEO) em y = 1,45; frentes `P` e `S` em y ≈ 2,5; `VALORES TÍPICOS DA CROSTA` em (−3,8, 3,05). Sismógrafo em (−7,0 a −1,0, y = −2,4) com marcas `0, 10, 14, 20, 24, 30` e unidade `t (s)` na ponta direita; chave `Δt = 10 s` em y = −1,65. Coluna 2,5; 1,95; 1,2; 0,45; −0,3; −1,05 (`d` em GEO nas linhas 3–4).
- **B3-1 (`A VELOCIDADE É DO MEIO`):** três cordas (mão em x = −6,5; fios em y = 2,0; 0,3; −1,4; 2,6 m visíveis; cronômetros em x = 2,6). **Linha de chegada em x = 2,0 m (`x = −0,5 u`)**, tracejada GEO, com `2,0 m` em (−0,5, 2,95). Coluna à direita em **x = 4,2**: `B3-1.1` (`FORMA E TAMANHO: MESMA v`) em y = 2,5; `B3-1.2` em 1,75; `B3-1.3` em 1,0. `VISTA DE CIMA · MESA LISA` só sob a corda 3.
- **B3-2 (`O PALPITE DAS UNIDADES`):** corda padrão andando (pulso a cada 6 s); coluna 2,5; 1,75; 1,0; 0,25.
- **B3-3 (`O EMPURRÃO DA MÃO`):** corda com mão em **x = −6,75** (dando folga à chave `v_y t` à esquerda), fio em y = 1,2, `VISTA DE CIMA · MESA LISA` em (−6,75, 2,9). Rampa laranja 22 %; chave `v_y t` em x = −7,10 (rótulo em −7,52, sem raspar a borda); chave `v t` em y = 0,85; `P` sob o bico; seta `v` à direita de P. **Triângulo das forças (`FORÇAS DA MÃO NA CORDA`) embaixo à esquerda com a mesma orientação `\` da rampa:** base horizontal `F_T` saindo de `(−3,4, −2,6)` para a esquerda até `(−6,0, −2,6)`, cateto vertical `F_y` subindo na ponta esquerda de `(−6,0, −2,6)` até `(−6,0, −2,05)`, hipotenusa/resultante de `(−3,4, −2,6)` até `(−6,0, −2,05)` (paralela à rampa!), sombreado azul 12 %. Nota `INCLINAÇÃO PEQUENA: TENSÃO ≈ F_T` em (−6,9, −0,75). Coluna 8 linhas (2,5 … −2,75); moldura na B3-3.7; mini-cartão em (−2,8, −1,5) com ✓ nas linhas 2 e 3.
- **B3-4 (`O SINAL NO POÇO DA MINA`):** paredes em x = −5,2 e −2,8, boca em y = 2,9; corda vertical em x = −4,0; caixa em y = −3,3; **`m = 20,0 kg` à esquerda do poço em `(−6,9, −3,05)`** (alinhado com `CORDA: 2,00 kg`, sem encostar na parede!); chave `80,0 m` em x = −2,4 (rótulo com folga em −1,75); seta `v` para cima; cronômetro em (−1,2, 2,6). Coluna 2,5; 1,75; 1,0; 0,25.
- **B3-5 (`O BLOCO DE FERRO`):** parede em x = −7,2; fio em y = 1,8 até polia `(−1,95, 1,55)`; bloco `(0,9 × 1,2 u)` em x = −1,7; balde que sobe cobrindo 2/3 do bloco (chave `2/3` em 16 px); **3 setas azuis visíveis acima do bloco (`zorder` superior) com rótulos:** peso `P` para baixo (longa), tração `F_T′` para cima no fio e empuxo `E` para cima na metade submersa (`|F_T′| + |E| = |P|`). Mostrador `v: 100 % → 95,5 %` em (−4,6, 2,5). Coluna 2,5; 1,8; 1,2; 0,45; −0,3; −1,05; moldura na B3-5.5.
- **B4-1 (`A CONTA E A ONDA`):** corda com fio em y = 1,4; setas violeta-claras `#C9B8FF` (B4-1.p1); **reta tangente branca fina com inclinação negativa (`slp = −0,325`, descendo para a direita)** no ponto `x = pico + b/√3`, rótulo `∂y/∂x` livre das contas; **seta violeta `v` em `y = 2,65`** (acima das setas `v_y`, sem cruzamento); nota `∂: DERIVADA PARCIAL (O OUTRO FICA PARADO)` em (−3,7, −0,6) com `∂` em MathTex. Coluna 2,5 … −1,25; moldura na B4-1.5.
- **B4-2 (`A CORDA DE VINTE METROS`):** mão em x = −7,0, fio em y = 1,6, poste em x = −0,4 com rótulo **`POSTE` acima do topo do poste (`(−0,33, 2,65)`, livre do `20 m` na régua)**; régua em y = 0,95 com 0, 5, 10, 15, 20 m; `ALTURA AMPLIADA 20×` em (−3,7, 3,0); no B4-2.p2 marcas `2 m`, `12 m`, `17 m` e setas `v_y` (razão 2 : 1). Painel `MÃO` em (−6,6, −3,1). **Coluna no tamanho padrão com sublinhas e rolagem:** B4-2.1 (2 sublinhas), B4-2.2 (2), B4-2.3 (1), B4-2.4 (2) ocupam 7 linhas (y = 2,5 … −2,0). Ao entrar **B4-2.5**, as linhas 1–4 (B4-2.1 e B4-2.2) sobem e somem em fade, ficando `B4-2.3` e `B4-2.4` no topo, seguidas de `B4-2.5` (1–2 sublinhas) e `B4-2.6` (1–2 sublinhas).
- **S1 (`SÍNTESE`):** três linhas em x = −3,2 (y = 1,6; 0,4; −0,8) com mini-desenhos em x ≈ −5,2; `O QUE ANDA?  ANDA A FORMA` turquesa em (0, −2,4).
- **S2:** corda larga em y = 1,2; `PRÓXIMO VÍDEO · EQUAÇÃO DE ONDA EM CORDAS` turquesa em (0, −0,6); desafio em duas linhas (y = −1,6 e −2,3). Resposta nunca escrita nem dita.

### 4.1 Correções da v1 para a v2 (já aplicadas nos JPGs de `quadros_alvo_v2/`; ficam aqui para você não reproduzir os erros)

| Alvo v1 | O que estava errado no JPG v1 | O que implementar (v2) |
|---|---|---|
| 01 e 02 (H1) | `VISTA DE CIMA · MESA LISA` sobre a régua (`y = −0,35`); `15 cm` sobre contas; alvo 02 com cronômetro `2,0 s` (mas pico em `2,0 m`) | Rótulo em `(−6,4, −1,05)`; `15 cm` livre das contas; alvo 02 com cronômetro **`t = 1,5 s`** |
| 05 (A1) | 1ª conta fixa em `y = 0` e 2ª puxada | **1ª conta (`x = −5,5`) puxada** com anel turquesa e seta F |
| 06 (R1) | Mola da linha 2 escondida atrás do cartão (`zorder`) | Mola visível acima do cartão (`zorder` superior) |
| 07 (B1-1) | `x` espremido entre os dois painéis; eixos sem marcas numéricas | Painéis `2,7 u` (`ox1 = −7,0`, `ox2 = −3,3`) com marcas `0, 1, 2` e `0, 1, 2, 3` |
| 08 (B1-2) | `B1-2.6` sem `(x, t)`; `B1-2.7` grudou `1,5 m` com `y(1,8; 1,0)` | `y(x, t) = ...` em B1-2.6; separador `·` e unidades em B1-2.7; `x′` livre das contas |
| 10 (B1-4) | `SUBIDA` em cima de `y(0, t)` no painel `MÃO` | `SUBIDA` à direita da rampa de subida `(−5,25, −2,05)` |
| 11 (B2-1) | `COMPRESSÃO` e `RAREFAÇÃO` trocados (esquerda/direita); falta seta horizontal e `v` embaixo; mini-cartão < 14 px | **`RAREFAÇÃO` à esquerda (atrás) e `COMPRESSÃO` à direita (frente)**; setas nas duas molas; mini-cartão escala ~0,70 (≥ 14 px) |
| 12 (B2-2) | `d` branco; eixo do sismógrafo sem `(s)` | `d` em GEO `#B8C4DA`; unidade `t (s)` na ponta direita |
| 13 (B3-1) | Chegada e pulsos em `2,1 m`; `B3-1.1` solto embaixo | Chegada e pulsos em **`2,0 m`** (`x = −0,5 u`); `B3-1.1` na coluna direita `(4,2, 2,5)` |
| 15 e 16 (B3-3) | Triângulo das forças espelhado (`/` em vez de `\`); `v_y t` raspando borda esquerda; mini-cartão < 14 px | Triângulo das forças com **mesma orientação `\`** da rampa; mão em `−6,75`; mini-cartão escala ~0,70 em `(−2,8, −1,5)` |
| 17 (B3-4) | `m = 20,0 kg` cortado pela parede direita do poço | `m = 20,0 kg` em `(−6,9, −3,05)` à esquerda do poço |
| 18 (B3-5) | Setas de força escondidas atrás do bloco; faltava 3ª seta e rótulos | **3 setas azuis** (`P`, `F_T′`, `E`) acima do bloco (`zorder` superior) |
| 19 (B4-1) | **Reta tangente com inclinação invertida (`/`)**; seta `v` cruzando seta `v_y` | **Inclinação negativa (`\`, `slp = −0,325`)**; seta `v` em `y = 2,65`; `∂` em MathTex |
| 20 (B4-2) | `POSTE` sobre `20 m`; coluna encolhida | `POSTE` no topo `(−0,33, 2,65)`; coluna no tamanho padrão com sublinhas e rolagem |
| 11 (B2-1), revisão final | seta `v` da mola de baixo encostava em `COMPRESSÃO` | seta `v` de x = −1,95 a −1,05 em y = −0,55, à direita de `COMPRESSÃO` |
| 19 (B4-1), revisão final | `∂y/∂x` encostava nas contas | rótulo abaixo e à direita da tangente, livre das contas |

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | 1ª passada, t = 2,0 s (pico em 2,5 m), H.1 escrita |
| 02 | H1 | 2ª passada, **t = 1,5 s** (conta de 2,0 m no ponto mais alto), H.2 e H.3 escritas |
| 03 | A1 | título |
| 04 | A1 | mapa do módulo completo |
| 05 | A1 | retomada, 1ª conta (`x = −5,5`) no alto, A.3 escrita |
| 06 | R1 | cartão completo (com mola visível) + selo `ENSINO SUPERIOR` |
| 07 | B1-1 | última linha, corda em t = 1,0 s, FOTO e FILME traçados |
| 08 | B1-2 | última linha, t = 1,0 s, sombra e O′x′ |
| 09 | B1-3 | última linha, pulso da direita na corda |
| 10 | B1-4 | última linha, congelado em t = 2,0 s |
| 11 | B2-1 | última linha, transversal e longitudinal na tela (Three.js + rótulos) |
| 12 | B2-2 | última linha, sismógrafo completo |
| 13 | B3-1 | B3-1.3 escrita, as três cordas com picos em 2,0 m e cronômetros parados |
| 14 | B3-2 | última linha |
| 15 | B3-3 | B3-3.4 escrita, congelado (triângulos acesos com mesma orientação) |
| 16 | B3-3 | última linha, mini-cartão com ✓ nas linhas 2 e 3 |
| 17 | B3-4 | última linha, cronômetro em 0,90 s |
| 18 | B3-5 | última linha, bloco mergulhado com 3 setas visíveis |
| 19 | B4-1 | última linha, setas `v_y` e tangente de inclinação negativa |
| 20 | B4-2 | última linha (após rolagem), congelado em 1,7 s |
| 21 | S1 | as três linhas e a resposta |
| 22 | S2 | cartão + desafio, onda periódica andando |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta v2 §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-2.1 → 2.7:** `y(x, 0) = f(x)` → `y = f(x′)` → `x′ = x − v t` (`v t` voa da chave) → `y(x, t) = f(x − v t)` (glyph map) → f concreta (2 sublinhas) → `y(x, t) = ...` (glyph map) → pico e A/2 em t = 1,0 s.
- **B1-3.1 → 3.4:** `x − v t = c → x = c + v t` → `g(x + v t)` → corcova com fatores separados → teste emoldurado.
- **B1-4.1 → 4.4:** `y(0, t) = f(−v t)` → `f(x − v t) = f(−v (t − x/v))` (glyph map) → `= y(0, t − x/v)` → `ATRASO = x/v` → subida/frente e descida/trás (2 sublinhas).
- **B2-2.1 → 2.5:** as duas velocidades → `Δt = d/v_S − d/v_P` → d em evidência (glyph map) → números com `0,286 − 0,167 = 0,119` → conferência 24 − 14 = 10 ✓.
- **B3-2.1 → 2.4:** unidades de F_T e μ → divisão com kg cortando (glyph map) → `v = C √(F_T/μ)` → `3 × t → v/3 → F_T/9`.
- **B3-3.1 → 3.8:** proporção dos triângulos (termos **voam** dos catetos e forças) → `F_y = F_T v_y/v` → impulso → momento (`μ v t` voa da rampa) → igualdade → `v² = F_T/μ` (glyph map) → `v = √(F_T/μ) → C = 1` ✓ → os dois números.
- **B3-4:** F_T → μ → v com `√7840` → t.
- **B3-5.1 → 5.5:** razão das velocidades → as duas tensões (empuxo) → razão com V e g riscados e `0,955² = 0,912` → `0,088 → 7,6 ρ_água` → `7,6 g/cm³: FERRO`.
- **B4-1.1 → 1.6:** `v_y = ∂y/∂t` → `y = f(s), s = x − v t` → derivada no tempo (`∂s/∂t = −v`) → derivada na posição → `v_y = −v ∂y/∂x` (glyph map) → máximo.
- **B4-2.1 → 2.6:** μ e v (`√100`) → a mão → frente → pico e cauda → (rolagem) → frente com ∂y/∂x e v_y ✓ → trás com ∂y/∂x e v_y ✓.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `v t` da chave (B1-2.3), catetos e forças (B3-3.1), `μ v t` da rampa (B3-3.4), `d` da chave (B2-2.2), `∂y/∂x` da tangente para a B4-1.5 só se ficar natural.

Na tela: "sen" nunca aparece neste vídeo; derivada parcial com `\partial`; vírgula decimal (`1{,}0`); unidades em `\mathrm{}`.

## 6. QA (rode `qa86.py`, `qa_emendas86.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; posições conforme §4 (`grade_v1.txt`); grade própria só dentro dos painéis; nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 99 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | pico do pulso de referência em x = 0,5 + v t (≤ 2 px) e forma igual à f deslocada (erro ≤ 1 px em todas as contas); H1 alvo 02: t = 1,5 s com pico em 2,0 m; B1-1/B1-2: pico em 1,5 m e A/2 em 1,8 m no congelamento; B1-4: frente 2,0, pico 1,5, cauda 0,5 m em t = 2,0 s; B3-1: chegadas em 2,0 m a 2,0 / 1,0 / 4,0 s (± 1 quadro) e os dois pulsos estreito/largo com o mesmo tempo; B3-3: bico em x = v t, rampa reta e triângulo de forças paralelo à rampa; B3-4: 0,90 s; B4-1: cada seta = 1,6 u × (−v f′) (± 2 %), seta nula no pico, tangente com inclinação negativa; B4-2: 17/12/2 m em 1,7 s e setas na razão 2 : 1; B2-2: chegadas 14 e 24 s; contas só na vertical (Δx = 0) |
| 6 | Three.js (`alinhamento_threejs_v1.txt`) | rótulos e setas do Manim presos aos pontos do `timeline.json` com erro ≤ 2 px; espira pintada fazendo f(x − v t) (transversal) e u(x, t) (longitudinal); **`COMPRESSÃO` na frente (direita) e `RAREFAÇÃO` atrás (esquerda)**; câmera parada; custo por quadro e resolução anotados |
| 7 | Movimento (`tela_parada_v1.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA) e o % de tela parada (informativo); todo gráfico traçado por cursor; corda sempre viva quando está na tela, exceto nos congelamentos pedidos |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PB1–PB4, PS; duração total no `montagem_v1.txt` |
| 9 | Ponte | cartão R1 com selo turquesa (e mola visível); ✓ turquesa na linha 2 (B2-1, no 3º gatilho) e na linha 3 (B3-3.7); **no máximo 3 menções ao ensino médio na tela**; nenhum selo "o que o ensino médio não mostra"; nenhum livro na tela |
| 10 | Cores | y, f, g, u, A laranja `#D2823A`; v, v_P, v_S violeta `#9C8CFF`; v_y violeta-claro `#C9B8FF`; F_T, F_y, P, E azul `#5AA2FF`; μ, m, ρ, ρ_água rosa `#FF7EB6`; x, b, x′, d GEO `#B8C4DA`; t, C, g, V, números brancos `#F5F7FF`; molduras turquesa `#2EE6D0`; contas fundo `#2A3442` com borda branca; fio aço `#7A8696` |
| 11 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (réguas/eixos 16 px; mini-cartão e rótulos de legenda ≥ 14 px reais a 1080p); nenhuma linha além de x = 7,6 u; **zero sobreposição** entre rótulo, curva, conta, seta, régua ou parede |
| 12 | Alvos | 22 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais (respeitando as correções da tabela §4.1!) |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`; de onde vieram a corda de contas (yt_0084 ou desenhada aqui) e o kit Three.js. **No lugar do "Teste do arsenal":** cena Three.js `slinky` (B2-1), modelada na unidade (nenhuma ficha do arsenal portada), resolução, custo por quadro, alinhamento medido (px) e o que faltou. Liste também o que você melhorou além dos alvos (§0.3).

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (inclusive yt_0084 e yt_0087: copie o que precisar).
- Fundo violeta, `papel(ax)` do Cálculo fora dos painéis, fundo animado.
- 3D fora do slinky; `ThreeDScene`, Blender, `Solido3D`.
- Contas andando na horizontal; pulso aparecendo pronto (sempre nasce da mão); reflexão no poste ou em qualquer ponta.
- Senoide, comprimento de onda, frequência, período, fase, número de onda, equação de onda, superfície y(x, t): tudo isso é do próximo vídeo (no S2, só a imagem da onda periódica, sem fórmula).
- ξ; θ; a resposta do desafio do S2 na tela ou na fala; citar vídeo que não está no ar (o cartão `PRÓXIMO VÍDEO` do S2 e o mapa do módulo do A1 são as exceções permitidas da série numerada); numeração interna (2.4, T1) na tela.
- Efeitos não escritos: brilho, pulso de luz, partícula, sombra, reflexo, câmera passeando (inclusive no Three.js).
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- Livro citado na tela ou na fala; `"Fala, pessoal!"`; reproduzir os bugs da v1 listados no §4.1.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 22 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
