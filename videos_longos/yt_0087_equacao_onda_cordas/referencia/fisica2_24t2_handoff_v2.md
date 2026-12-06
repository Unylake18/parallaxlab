# HANDOFF v2 · yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24t2_handoff_v2_completo.zip`.
> **v2 (2026-12-03):** substitui o handoff v1 (que não chegou a ser rodado). Incorpora a auditoria do pacote v1, filtrada: lista no §10 e na proposta v2 §(g). Se você já começou pela v1, refaça a partir desta.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração v2 (`referencia/fisica2_24t2_narracao_v2.md`, igual à fala da proposta v2 §(b), já com o refino da auditoria) marca gatilhos e tempos. A voz só vem no HANDOFF FINAL, depois do preview aprovado e da narração refinada. Exceção: stills nativos 1920×1080 só para o QA (§6).
> **Números:** `yt_0087` · **FÍSICA II · EP. 15** (provisórios; irmãos: 2.4-T1 = yt_0086 · EP. 14, 2.4-T3 = yt_0088 · EP. 16). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **16:51** de fala (3.034 palavras a 3 palavras/s, 96 gatilhos). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **uma cena Three.js**: o terreno y(x, t) (B1-1 e começo do B1-2). Todo o resto é Manim 2D.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0087_*`:
   - se não existe, crie `videos_longos/yt_0087_equacao_onda_cordas/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0087_equacao_onda_cordas/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** `assets/fisica2/` e a seção "Série Física II · Oscilações e Ondas" de `docs/padrao_video_longo.md` **já existem** (conferido na auditoria): use o que está lá (`aplicar_fundo_fisica2`). Só se tiverem sumido, use `referencia/padrao_fisica2/fundo_oficial/` dentro da unidade e anote. Nunca crie nada global.
5. **Kit da série:** parta do **yt_0084** (o mais recente com preview): caneta, coluna, cartão/mini-cartão, painéis com cursor, corda de contas, montagem e QA. O **yt_0086** (EP. 14) ainda não existe; se aparecer antes de você terminar, a corda da bancada dele é a mesma deste vídeo (copie). **Three.js:** parta de `videos_longos/yt_0016_sistemas_momento/threejs/` (ou `yt_0015_momento_impulso/threejs/`): render por quadro com câmera controlada + `timeline.json`. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", Three.js).
2. `referencia/fisica2_24t2_equacao_onda_cordas_proposta_v2.md` §(b): âncoras, **Tela**, **Coluna**, **Palco** e fala.
3. `referencia/fisica2_24t2_gatilhos_v2.md` (+ `fonte/gatilhos_v2.json`): **tabela canônica negrito → gatilho** (96 linhas; novo: `B3-1.p0`). Um negrito pode disparar uma linha da coluna, um evento de palco `.pN` ou os dois (`B1-1.2 + B1-1.p1`). Vale a tabela, não a contagem de linhas da proposta.
4. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. 25 jpg 1920×1080, `00_folha_contato_v2.jpg` e o gerador `qa24t2.py` + `base24.py` (matplotlib em unidades do Manim; curvas pelas fórmulas exatas). Se proposta e `qa24t2.py` divergirem numa posição, **vale o `qa24t2.py`** (§4.1). Os quadros 05 e 06 são amostra em mplot3d do que o Three.js faz.
5. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_24t2.py` → `saida.txt` (sympy + numpy, **80/80**).
6. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: fundo, paleta, cabeçalho, voz.
7. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v2 + tabela de gatilhos v2 |
| Aparência e posição | alvos v2 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0087_equacao_onda_cordas/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB2`** (B2-1 a B2-5): calibra fundo, caneta, coluna em x = 0,6, a **corda viva** (senoide exata), a mão, painéis em t. Alvos 09–13.
   2. **`PB3`** (B3-1 a B3-5): pedaço de corda com forças e triângulos, limite, pulso do gancho com curvatura, contas. Alvos 14–18.
   3. **`PB4`** (B4-1 a B4-4) e **`PB5`** (B5-1). Alvos 19–23.
   4. **`T3D`** (Three.js, terreno) e **`PB1`** (B1-1 a B1-3, com o 3D como fundo de cena no B1-1 e no início do B1-2). Alvos 05–08.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2). Alvos 01–04, 24 e 25.
   6. Por último: `montar.py`, `qa_emendas87.py`, `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real** (por exemplo, Three.js sem Chromium): não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva:** sempre que a corda estiver na tela ela anda pela fórmula exata da âncora (senoide `A cos(kx − ωt + φ₀)` que sai da mão, pulso `f(x − vt)`, D'Alembert), em 1×. A senoide **nasce da mão** com o relógio começando em **t = −0,5 s** (a mão sai do meio, subindo): a frente fica em x = v(t + 0,5), ali y = 0 exato, e na frente dela a corda está reta. **Nada de degrau vertical na frente da onda.** "Congelar" (H1, B3-4, B2-2) é um gatilho explícito; fora dele, a corda anda.
   - **Gráfico nasce com o tempo ou com o cursor:** curvas em t traçadas por cursor t junto com a conta; a curvatura do B3-4 traçada por cursor x da esquerda para a direita. Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (corda do palco padrão, equação emoldurada no slot de cima do B3-4 ao B4-3, mini-cartão) fica parado no mesmo lugar e não pisca. **Exceção:** a linha B4-1.4 continua na tela na emenda B4-1 → B4-2, porque o B4-2.1 risca o f″ dela por glyph map.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens dos painéis em cruzamentos inteiros (1 u = 120 px); nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos 16 px; mini-cartão e legendas de ampliação ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** contas, fio, a mão (traço simples), o pedaço de corda em destaque, triângulos da inclinação, varal e postes, poço da mina e caixa, mini-desenhos do S1, medidor do S2.
- **Gráficos:** espessura e suavidade das curvas, eixos, marcas, setas verdes de aceleração (finas), o painel da curvatura.
- **Three.js:** material, malha e iluminação suaves do terreno (cor da família do deslocamento, laranja `#D2823A` com variação de tom pela altura), linhas de "foto" a cada 0,5 s sobre o terreno, planos de corte translúcidos; câmera **parada** em ¾ alto (sem passeio).
- **Animação:** easing, ritmo dos cursores, o congelar/descongelar do gancho, o encolher do Δx no B3-3, a divisão do triângulo no B5-1.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos para respirar, sem sobreposição.

O que **não** muda: física e números (§3), posições do §4.1, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta e a lista do §8. Registre no relatório o que você melhorou.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 16 min, 960×540, 15 fps) | `renders/v1/yt_0087_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros do Three.js (540p, PNG transparente) + `timeline.json` | `threejs/out_540/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 25 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt` (o preview continua sendo o **v1**: os nomes de saída não mudam) |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0087_equacao_onda_cordas/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k87.py                   (kit: corda vista de cima com contas e ampliação; mão; senoide que nasce da mão;
                            pulso triangular arredondado e sua curvatura; setas de aceleração; pedaço Δx com
                            forças e triângulos; painéis com cursor; caneta, coluna, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB5, PS)
  threejs/                 (terreno y(x,t): cena, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa87.py · qa_emendas87.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 15**
# EQUAÇÃO DE ONDA EM CORDAS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T2 (teoria)
referencia: Moysés vol. 2 §5.2(b)(c), §5.3(a)(b) (p. 100–106); Sears vol. 2 §15.2–15.4 (Ex. 15.2 e 15.3); Feynman vol. 1 §47-4 (consulta)
3d_threejs: terreno y(x,t) (B1-1, B1-2): pulso e senoide, cortes em t fixo e x fixo
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura)
valores: corda F_T = 2,0 N (e 8,0 N), μ = 2,0 kg/m, v = 1,0 m/s (2,0 m/s); mão f = 0,50 Hz, A = 5,0 cm, T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m; vista de cima, mesa lisa
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

- **Corda (bancada da série, igual ao EP. 14):** deitada numa mesa lisa, **vista de cima** (o peso fica fora; a verificação mostra que pendurada no ar ela seria impossível). F_T = 2,0 N, μ = 2,0 kg/m ⇒ v = 1,0 m/s. Segunda corda do B2-3: F_T = 8,0 N ⇒ v = 2,0 m/s. Corda "longa": a onda sai pela direita, **sem reflexão**.
- **Mão:** y(0, t) = A cos(ωt), A = 0,050 m, f = 0,50 Hz, ω = π rad/s, T = 2,0 s. Senoide: y(x, t) = A cos(kx − ωt) para x ≤ vt (antes disso a corda está reta), k = π rad/m, λ = 2,0 m. Na corda de 8,0 N: k = π/2 rad/m, λ = 4,0 m, mesma f.
- **Pulso do gancho, do B3-4 e do B5-1:** triângulo de altura 6,0 cm e meia-base 0,30 m (inclinação ±0,20), **quinas arredondadas** = convolução do triângulo com uma **janela triangular de base 0,10 m** (meia-largura 0,050 m, área 1). Dá exatamente a = −8,0 m/s² no pico do bico, +4,0 m/s² no pico de cada quina da base e 0 nas rampas (a = (F_T/μ)·∂²y/∂x² = 1,0·y″; contas em ±0,10 e ±0,20 m com a = 0). Com o passo de 0,10 m das contas, quando o bico passa entre duas contas a seta **encolhe numa e cresce na vizinha, sem salto** (v1 usava janela retangular de 5 cm, que fazia as setas apagarem e acenderem). Anda a 1,0 m/s. Setas verdes: **0,08 u por m/s²**, para cima ou para baixo a partir do centro da conta; desenhar só se |a| > 0,3 m/s².
- **Pulso suave (A1, B4-1, B4-2):** y = 0,05·exp(−(x − x_c)²/0,35²) m, andando a 1,0 m/s (o de baixo no B4-2 é g(x + vt), invertido e menor, como no alvo 20).
- **D'Alembert (B5-1):** y = ½[y₀(x − vt) + y₀(x + vt)], y₀ = pulso do gancho; a corda é segurada parada até o B5-1.p1 e solta do repouso. As duas metades (3,0 cm) se separam em t = 0,30 s.
- **Varal (B2-5):** f = 2,00 Hz, A = 0,075 m, v = 12,0 m/s, λ = 6,00 m, k = 1,05 rad/m, ω = 12,6 rad/s; conta em x = 3,00 m em oposição à mão. Desenho de 9 m entre postes (alvo 13); a senoide anda.
- **Mina (B4-4):** F_T = 196 N, μ = 0,0250 kg/m, v = 88,5 m/s, f = 2,00 Hz, λ = 44,3 m, 1,81 comprimentos de onda nos 80,0 m (alvo 22; senoide desenhada ao longo da corda vertical, andando para cima devagar só como sinal).
- **Escalas de desenho** (legenda GEO 14 px sempre que a corda estiver na tela):
  - **Palco padrão** (A1, R1, B2, B4, S2): corda de 4,0 m de x = −7,0 a −1,0 (1 u = 0,667 m), eixo em y = 1,5, deslocamento 15 u/m (5 cm = 0,75 u) ⇒ `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×`; 25 contas a cada 1/6 m (raio 0,085 u, fundo `#2A3442`, borda rosa); mão = caixinha arredondada GEO na ponta esquerda.
  - **Palco do gancho** (H1): corda de −1,3 a +1,3 m centrada em x = 0 (1 u = 0,20 m ⇒ de −6,5 a +6,5 u), eixo em y = 0,3; deslocamento 15 u/m ⇒ `AMPLIADO 3×`; contas a cada 0,10 m (raio 0,10 u).
  - **B3-4 e B5-1:** o mesmo pulso com 1 u = 0,333 m (centro em x = −3,6 u) e 15 u/m ⇒ `AMPLIADO 5×`.
  - **Painéis em t** (B2-1, B2-2, B2-5): 1 u = 1 s (B2-5: 1 u = T/2 = 0,25 s), y com 12 u/m.
  - **Painéis do B1-2/B1-3:** foto em x (1 u = 0,667 m) e história em t (1 u = 0,667 s), sem marcas numéricas; ou, se preferir, grade própria `papel(ax, area)` em #1A4A58 só dentro do painel.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **H1:** palco do gancho; o pulso entra pela esquerda e anda; **H.2 congela** com o bico em x = 0 e as setas nascem (crescem da conta, 0,4 s); H.3 anéis âmbar nas contas em x = −0,20 m e +0,20 m (contas de verdade) com `a = 0` em MathTex verde ao lado; a linha da coluna H.3 é `NAS RAMPAS:` em txt + `a = 0` em MathTex verde; rótulos `a = −8,0 m/s²` (acima do bico), `+4,0` ao lado das quinas da base; `v = 1,0 m/s` violeta com seta em (3,2…4,4; 1,6). **H.p1** descongela: as setas andam presas às quinas (continuidade pela janela, §3). Só depois, H.4: `QUEM ACELERA NUMA ONDA?` nasce em y = −2,4 e sobe para (0; 3,05), onde fica até o fim do H1. Coluna centrada em (0; −2,4), uma linha por vez.
- **A1:** título padrão do template (logo, `BEM-VINDOS…`, `FÍSICA II · EP. 15` turquesa, título, `NESTE VÍDEO…`). Retomada no palco padrão: pulso suave andando, anel âmbar na conta em x = 1,0 m (setas âmbar mostram só sobe-e-desce), ponto violeta preso ao pico com seta para a direita. Coluna A.2, A.3 (alvo 03).
- **R1:** cartão `ENSINO MÉDIO` grande (borda GEO) centrado em (3,5; 0,5), duas linhas; R.3 o cartão encolhe para o **slot do mini-cartão** (canto inferior direito: x de 5,6 a 7,25, topo em −2,55) e `DE ONDE ELAS VÊM?` em GEO. Sem selo de ensino superior. **Regra v2:** o mini-cartão fica do R1 ao fim do B2-2 (✓ na linha 1 no B2-2.4) e sai; volta no B4-2.1 (já com o ✓ da linha 1), ganha o ✓ da linha 2 e sai no fim do B4-2. Fora disso, não está na tela (evita bater nas linhas de baixo da coluna).
- **T3D / B1-1 (Three.js):** a corda sobe e sai; a retícula do fundo esmaece enquanto o 3D está na tela. Como a retícula vem gravada no PNG do fundo, o esmaecer é um retângulo de tela cheia `#08202C` com opacidade 0,55 por cima do `background_image` (entra e sai em 0,6 s). **Superfície levemente translúcida** (≈ 60 % de opacidade), para a reta do chão e as curvas de corte se verem inteiras. Terreno sobre o plano x–t: x de 0 a 4,0 m (para a direita), t de 0 a 4,0 s (para o fundo), altura = y(x, t) (escala vertical tal que 5 cm ≈ 0,9 u na tela). **B1-1.p1** o terreno do pulso (y = 0,08·exp(−((x − 0,5 − t)/0,3)²), amostra) **cresce em t**, de t = 0 para o fundo, como fotos empilhadas (linhas de foto a cada 0,5 s); B1-1.3 o cursor desenha no chão a reta da crista x = 0,5 + vt (violeta tracejada; a linha `CRISTA NO CHÃO: x = x₀ + v t` da coluna) e o rótulo `INCLINAÇÃO = v`, com a crista do topo do terreno marcada por uma linha violeta fina sobre a superfície; **B1-1.p2** o terreno troca para a senoide A cos(kx − ωt) (cristas paralelas). Câmera **parada** em ¾ alto (elevação ≈ 28°, azimute ≈ −62°, como o alvo). Rótulos `x (m)`, `t (s)`, números dos eixos e o rótulo da crista são do **Manim**, presos às coordenadas de tela do `timeline.json` (≤ 2 px).
- **B1-2:** B1-2.1 um plano translúcido GEO corta em t = 1,0 s e a curva do corte acende laranja-claro `#F2A65E` **desenhada por cima da superfície**; B1-2.2 plano em x = 1,0 m, curva violeta, idem. As curvas ficam no 3D (alvo 06). **B1-2.p1** o 3D sai (fade 0,6 s), a retícula volta a 100 % e as duas curvas **voam** para os painéis 2D. Painéis com origem **(−7; 1)** e **(−7; −2)**, 6 u de largura, ±0,9 u; marcas `1 2 3 4` nos eixos (1 m ou 1 s = 1,5 u) e **nunca "1 u" na tela**; tangente âmbar começando em x = 1,5 m (inclinação máxima, não no pico) e deslizando no de cima; ponto violeta + tangente no de baixo (alvo 07). Coluna do B1-2: só as três linhas da proposta (nada de "CORTE EM t FIXO…").
- **B1-3:** mesmos painéis: de cima vira a "foto" de um pulso suave com setas verdes (concavidade para cima → seta para cima, bico → para baixo, trecho reto `≈ 0`); de baixo, o ponto violeta segue o MHS com a seta verde da aceleração apontando para o eixo, e duas setas fixas nos extremos t = 1,0 s e 2,0 s (alvo 08). Sem gráficos novos de ∂y/∂t e ∂²y/∂t².
- **B2-1:** palco padrão, a senoide nasce da mão com o relógio a partir de t = −0,5 s (frente em x = v(t + 0,5), sem degrau); anéis em x = 0 (âmbar) e x = 1,0 m (violeta); painel y × t com origem **(−7; −2)**, 1 u = 1 s, marcas 1…6, traçado desde t = −0,5 s (0,5 u à esquerda da origem); as duas histórias traçadas por cursor junto com a corda (a violeta fica em zero até t = 0,5 s e sai do zero, sem salto); chave GEO `x/v = 1,0 s` entre os picos de t = 2 e t = 3, longe do rótulo `y` do eixo. Nota GEO `cos(−u) = cos u` sob a B2-1.5 (alvo 09).
- **B2-2:** a corda **congela** num instante (crista em x = 0); chave lima `λ = 2,0 m` sobre duas cristas; painel com chave violeta `T = 2,0 s`; ✓ turquesa ao lado de `v = λ f` e na linha 1 do mini-cartão (alvo 10). Depois do B2-2.5, descongela.
- **B2-3:** título da cena `QUEM ESCOLHE O QUÊ: FONTE × MEIO`. A corda de cima continua (eixo 1,5); **B2-3.p1** nasce a de baixo (eixo −1,6, `F_T = 8,0 N`), mesma mão em fase; chaves lima `λ = 2,0 m` e `λ = 4,0 m` (alvo 11). Legenda única embaixo: `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10× · MESMA MÃO: 0,50 Hz`.
- **B2-4:** marcador âmbar grudado numa crista (anda com ela, seta âmbar curta); anéis âmbar em x = 1,0; 2,0; 3,0 m; chaves GEO abaixo da corda `Δx = λ/2 → π` e `Δx = λ → 2π`; a legenda de ampliação desce para y = −2,6, longe das chaves (alvo 12).
- **B2-5:** **B2-5.p1** varal entre postes em x = −7,2 e −0,6 (9 m), a mão na ponta esquerda, corda contínua até o poste direito (sem entalhe), eixo em y = 2,2, senoide andando; anel violeta na conta a 3,00 m; rótulos `f`, `A`, `v` em y = 0,3; painel com origem **(−7; −2)** (1 u = T/2) com as duas histórias em oposição e marcas `T/2, T, 3T/2…` no eixo (nada de "1 u") (alvo 13).
- **B3-1/B3-2/B3-3:** zoom de um trecho curvo **sem escala** (parábola y = 0,1 + 0,09(u + 6,5)², u em unidades da tela, de x = −7,0 a −1,4); pedaço rosa de x = −4,9 a −2,5 (Δx); forças F_T tangentes (1,6 u) nas duas pontas, nascendo no **B3-1.p0**; triângulos da inclinação no **B3-1.p1** (cateto horizontal GEO de 1 u, cateto vertical laranja, arcos âmbar `θ₁` na ponta x e `θ₂` na ponta x + Δx); B3-2: só as componentes verticais (setas azuis verticais); **B3-3.p1** a chave Δx encolhe até ~0,6 u e o pedaço encolhe junto. A equação `∂²y/∂t² = (F_T/μ)∂²y/∂x²` ganha **moldura turquesa** no B3-3.5 e depois sobe para o **slot de cima** da coluna (topo em y ≈ 3,3), onde fica do B3-4 ao B4-3 (alvos 14–16, 19).
- **B3-4:** pulso do gancho (escala 5×) congelado com setas; chave GEO `0,050 m` sobre o bico; painel da curvatura com origem **(−7; −2)**, 7 u de largura, traçado por cursor x, alinhado ao pulso (mesmo centro x = −3,6), picos triangulares, marcas `−8,0` e `+4,0` no eixo vertical (são elas que voam para a B3-4.2); linhas GEO pontilhadas das três quinas até os picos; legenda de ampliação embaixo (y = −3,35), fora das linhas; `QUEM ACELERA NUMA ONDA?` pequeno em (−3,6; 3,05), à esquerda do slot da equação (alvo 17).
- **B3-5:** equação no slot de cima (regra do B3-4 ao B4-3) e coluna começando em y = 2,0. Três contas j − 1, j, j + 1 em (−6; 0,6), (−4; 1,5), (−2; 1,1), raio 0,18; fio leve; F_T azuis da conta j ao longo dos dois fios; chaves `a`; no fim a moldura da equação de onda pisca uma vez (só troca de opacidade 100 → 60 → 100 %, não é brilho) (alvo 18).
- **B4-1:** pulso suave andando; regra da cadeia com a linha `u = x − vt` escrita **antes** de derivar (alvo 19).
- **B4-2:** a linha B4-1.4 entra no B4-2 sem sair (exceção do §0.2) e o f″ dela é riscado dos dois lados por glyph map; o mini-cartão volta e ganha o ✓ na linha 2; **B4-2.p1** um pulso g(x + vt) entra pela direita e anda para a esquerda (alvo 20).
- **B4-3:** senoide andando; setas verdes em todas as 25 contas (inclusive a da ponta direita, x = 4,0 m), a = −ω²y (escala 1,4 u por m/s²), apontando sempre para o eixo; anel âmbar na conta em x = 1,0 m; sem painel extra (alvo 21). No fim do B4-3 a equação do slot sai.
- **B4-4:** **B4-4.p1** poço (retângulo GEO de x = −5,6 a −3,2, y de −3,3 a 2,9), corda de 80,0 m com 1,81 λ desenhados, caixa de 20,0 kg; chaves `80,0 m` (GEO) e `λ = 44,3 m` (lima, rótulo fora do traço); a mão no fundo do poço, ao lado da caixa, sacudindo; na coluna `m_caixa` rosa e `g` verde (alvo 22).
- **B5-1:** três faixas do mesmo pulso (t = 0; 0,15 s; 0,60 s) como no alvo 23 **apenas no still**; no vídeo é **uma** corda de contas (eixo y = 0,7; as mesmas contas do H1 e do B3-4) segurada pela mão GEO no bico, com a chave `b = 0,30 m` da meia-base, que solta no B5-1.p1 e se divide (as duas metades tracejadas laranja-claro/escuro aparecem enquanto ainda estão sobrepostas, até t = 0,30 s). Se preferir manter as três faixas como "fotos" que vão sendo tiradas, pode: é liberdade de acabamento, desde que a corda principal ande.
- **S1:** equação emoldurada no centro alto (y ≈ 2,5); três linhas com x = −2,6 (y = 0,9; −0,1; −1,1) e mini-desenhos à esquerda: cristas paralelas com os dois cortes, o pedaço Δx rosa com as duas F_T, a senoide com a chave λ (alvo 24).
- **S2:** palco largo (corda de x = −6 a 6, eixo 0,2) com a senoide saindo da mão; medidor ciano `#35D9FF` na mão que esvazia e enche a cada batida; um ponto ciano que corre com a onda preso a um **cruzamento por zero** (onde a densidade de energia é máxima; na crista ela é zero), sem rótulo; `PRÓXIMO VÍDEO · ENERGIA E POTÊNCIA DE UMA ONDA` turquesa em (0; 2,6); pergunta em (0; −2,0) (alvo 25).

### 4.1 Posições que valem (alvo prevalece sobre a proposta)

| Âncora | Posição |
|---|---|
| H1 | corda de −6,5 a 6,5 u, eixo y = 0,3; coluna centrada em (0; −2,4); pergunta final em (0; 3,05) |
| A1, R1, B2, B4, S2 | palco padrão: x de −7,0 a −1,0, eixo y = 1,5 (S2: x de −6 a 6, eixo 0,2) |
| R1 | cartão centrado em (3,5; 0,5); mini-cartão x de 5,6 a 7,25, topo −2,55 |
| B1-2, B1-3 | painéis com origem (−7; 1) e (−7; −2) |
| B2-1, B2-2, B2-5 | painel com origem (−7; −2) |
| B2-3 | segunda corda com eixo em y = −1,6 |
| B3-1 a B3-3 | pedaço de x = −4,9 a −2,5 sobre a parábola do §4 |
| B3-4 | pulso centrado em x = −3,6, eixo y = 1,2; painel (−7; −2) |
| B4-4 | poço x de −5,6 a −3,2 |
| Coluna | x = 0,6; linhas em 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75; do B3-4 ao B4-3 a equação emoldurada fica no slot de cima (x de 0,5 a 5,4; y de 2,6 a 3,45) e as linhas começam em 2,0 (passo 0,75) |
| Mini-cartão | x de 5,6 a 7,25, topo −2,55; só do R1 ao B2-2 e no B4-2 |

Sublinhas (mesmo gatilho, a seguinte desce 0,75 u): B2-2.5, B2-3.2, B3-4.2, B3-5.1, B4-1.1, B4-1.2, B4-3.4, B5-1.2 se passar de x = 7,6 u; qualquer outra linha que passar de x = 7,6 u em 1080p quebra também.

### 4.2 Gatilhos e instantes
- **Gatilhos:** use a tabela de `referencia/fisica2_24t2_gatilhos_v2.md` (96 linhas, negrito → `X.n` e/ou `X.pN`). O instante estimado de cada gatilho = início da frase em negrito na contagem a 3 p/s; grave em `ancoras.json` e em `gatilhos_v1.txt`.
- **Alvos (`self.marca`):**

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | congelado, H.3 escrita (setas e anéis), antes do H.p1 (a pergunta ainda não subiu) |
| 02 | A1 | título |
| 03 | A1 | retomada completa (A.3) |
| 04 | R1 | cartão grande completo, antes de encolher |
| 05 | B1-1 | terreno do pulso completo, reta da crista desenhada (B1-1.3) |
| 06 | B1-2 | terreno da senoide com as duas curvas de corte acesas, B1-2.1 e B1-2.2 na coluna, antes do B1-2.p1 |
| 07 | B1-2 | última linha, painéis 2D |
| 08 | B1-3 | última linha |
| 09–13 | B2-1 a B2-5 | última linha (10 com a corda congelada) |
| 14–16 | B3-1 a B3-3 | última linha (16 com Δx encolhido e a moldura) |
| 17 | B3-4 | última linha |
| 18 | B3-5 | última linha |
| 19–22 | B4-1 a B4-4 | última linha |
| 23 | B5-1 | t ≈ 0,6 s depois de soltar (still composto das três faixas só para comparação) |
| 09 | B2-1 | (nota) o alvo mostra t = 3,5 s no relógio da cena, corda cheia |
| 24 | S1 | as três linhas |
| 25 | S2 | cartão + pergunta, onda andando |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B2-1.1 → 1.5:** `y(0,t) = A cos ωt` → `ATRASO: x/v` → `A cos[ω(t − x/v)]` → distribui (`ωt − (ω/v)x`, glyph map) → `k = ω/v` e `A cos(kx − ωt)` (glyph map trocando ω/v por k; nota `cos(−u) = cos u`).
- **B2-2.1 → 2.5:** λ = 2π/k → T = 2π/ω = 1/f → `v = ω/k = (2π/T)/(2π/λ) = λ/T` (os 2π riscados por glyph map) → `v = λ f` ✓ → os números (f, T, ω; λ com `1,0/0,50`, k).
- **B2-3:** v com `√(8,0/2,0)` → f da mão → λ com `2,0/0,50` → frase.
- **B2-4.1 → 4.5:** fase → `k dx − ω dt = 0` → `dx/dt = ω/k = v` → `Δφ = kΔx` → `π·0,50 = π/2`.
- **B2-5.1 → 5.5:** λ com a divisão escrita → k e ω com as contas → função montada → `x = 3,00 m = λ/2 ⇒ kx = (2π/6,00)·3,00 = π` → `cos(π − 12,6t)` → `= −0,075 cos(12,6t)`.
- **B3-1:** Δm → (palco: F_T nascem) → |F_T| constante → `F_T sen θ ≈ F_T tg θ = F_T ∂y/∂x` (tg θ **voa** do triângulo) → F_x → números do erro.
- **B3-2:** esquerda (com o sinal de menos) → direita → soma (glyph map juntando as duas parcelas no colchete).
- **B3-3.1 → 3.6:** Newton com Δx → ÷ Δx (glyph map: o Δx da esquerda some, o da direita vai para baixo do colchete) → limite → `μ ∂²y/∂t² = F_T ∂²y/∂x²` → `∂²y/∂t² = (F_T/μ) ∂²y/∂x²` (μ atravessa a igualdade por glyph map) → unidade aberta `N/(kg/m) = (kg·m/s²)/(kg/m) = m²/s²`.
- **B3-4:** rampa → bico `(−0,20 − 0,20)/0,050` → `= −0,40/0,050 = −8,0 m⁻¹` (sublinha) → a_y com `(2,0/2,0)(−8,0)` → base.
- **B3-5:** as duas parcelas → juntadas com `m = μa` → limite.
- **B4-1.1 → 1.4:** `u = x − vt` e as duas derivadas de u → ∂y/∂t e ∂²y/∂t² → ∂y/∂x e ∂²y/∂x² → substituição na equação (os termos **voam** das linhas de cima).
- **B4-2:** f″ riscado → `v² = F_T/μ` → v → número → g(x + vt).
- **B4-3:** y → ∂²y/∂t² = −ω²y → ∂²y/∂x² = −k²y → substituição `−ω²y = (F_T/μ)(−k²y)` → (sublinha, y riscado) `ω²/k² = F_T/μ ⇒ ω/k = √(F_T/μ) = v` → `v_{y,máx} = ωA`.
- **B4-4:** F_T com `20,0·9,80` → μ → `√(196/0,0250) = √7840 = 88,5` → λ → 1,81.
- **B5-1:** condições → solução → derivada em t = 0 (as duas parcelas se cancelando) → `t = b/v` com o b voando da chave da meia-base.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): x/v da chave do painel (B2-1.2), λ e T das chaves (B2-2), tg θ do triângulo (B3-1.3), as inclinações das pontas (B3-2), os números do bico do painel (B3-4.2), f, A, v do varal (B2-5), 20,0 kg e 80,0 m da mina (B4-4).

## 6. QA (rode `qa87.py`, `qa_emendas87.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px (erro ≤ 1 px); origens do §4.1 em cruzamentos inteiros (`grade_v1.txt`); nada abaixo de y = −3,6 u; retângulo `#08202C` 0,55 só durante o 3D |
| 2 | Gatilhos | 96 gatilhos ↔ tabela v2, na ordem; `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | senoide: período medido de uma conta 2,000 s (± 0,5 %), λ medido 2,00 m (4,00 m na corda de 8,0 N), frente da onda em x = v(t + 0,5) (± 1 cm) com salto vertical ≤ 1 px na frente; pulso a 1,00 m/s; gancho: a medida no bico −8,0 m/s² e na base +4,0 (± 3 %), zero nas rampas (|a| < 0,05); no H.p1 cada seta sai da fórmula a cada quadro (a 1,0 m/s o bico passa de uma conta à vizinha em 0,1 s ≈ 1,5 quadro a 15 fps; a troca rápida é física, não defeito, e na fórmula ela é contínua); B2-5: conta a 3,00 m em oposição exata à mão; B5-1: duas metades de 3,0 cm, separação em 0,30 s; S2: ponto ciano num cruzamento por zero (|y| ≤ 1 px); ampliação exatamente 10× / 3× / 5× conforme o palco (R1 e S2 sem legenda de ampliação, de propósito) |
| 6 | Three.js (`alinhamento3d_v1.txt`) | rótulos e eixos do Manim sobre o 3D com erro ≤ 2 px (`timeline.json`); câmera parada; crista do pulso sobre a reta x = 0,5 + t; resolução e custo por quadro no relatório |
| 7 | Gráficos | curvas dos painéis passam pelas fórmulas (≤ 2 px); tudo traçado por cursor; picos da curvatura alinhados às quinas (≤ 2 px) |
| 8 | Movimento (`tela_parada_v1.txt`) | todo trecho ≥ 6 s sem pixel mudando (meta: nenhum, fora título, congelamentos explícitos curtos e CTA) e % de tela parada (informativo); corda sempre andando fora dos congelamentos |
| 9 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |
| 10 | Ensino médio | só 3 menções: cartão do R1, ✓ do `v = λf` (B2-2.4) e ✓ do `v = √(F_T/μ)` (B4-2.1); mini-cartão só no R1–B2-2 e no B4-2; sem selo de ensino superior; nenhum livro na tela |
| 11 | Cores | y, A, f(·), g(·), y₀ laranja; componentes do B5-1 `#F2A65E`/`#B8692E`; v, v_y, ω, f, T violeta; a_y, g e setas de aceleração verde; F_T e forças azul; μ, Δm, m, m_caixa rosa; λ e k (número de onda) lima; φ, θ₁, θ₂ âmbar (só fase e ângulo); Δx, a (distância), L, b, x₀ GEO; x, t, u, ∂, números e operadores brancos; derivadas em x com y laranja e resto branco, `∂y/∂t` inteira violeta, `∂²y/∂t²` inteira verde; "sen", "tg" (nunca "sin", "tan") |
| 12 | Tamanhos e alvos | altura do MathTex da coluna igual no vídeo (± 2 %); texto ≥ 18 px (eixos 16; legendas 14); nada além de x = 7,6 u; nenhum rótulo sobreposto; 25 comparações still × alvo com desvio ≤ 0,1 u nos elementos principais (fonte/traço não contam; o 3D compara composição, não pixel) |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`; de onde veio a corda (yt_0086, yt_0084 ou desenhada aqui). **No lugar do "Teste do arsenal":** a cena Three.js (terreno y(x,t)), o que foi copiado do modelo yt_0015/yt_0016, resolução, custo por quadro, alinhamento medido (px) e o que faltou.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (copie a corda e o kit).
- Fundo violeta, `papel(ax)` do Cálculo fora de painel, fundo animado.
- 3D fora do terreno do B1-1/B1-2; `ThreeDScene` do Manim, Blender, `Solido3D`; câmera passeando.
- Corda pendurada (com peso) ou com reflexão na ponta direita; energia, potência, intensidade (EP. 16); reflexão/transmissão (EP. 17); estacionárias e f_n = nv/2L (módulo de superposição).
- ξ; k da mola; θ fora do B3-1; citar vídeo que não está no ar (o cartão `PRÓXIMO VÍDEO` do S2 é a exceção da série numerada); numeração interna (2.4, T2) na tela.
- Efeitos não escritos: brilho, pulso de luz, partícula, sombra, reflexo.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- Livro citado na tela; reescrever a fala; "1 u" ou qualquer escala interna escrita na tela.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 25 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.

## 10. O que mudou da v1 para a v2 (auditoria filtrada)
- Física: janela triangular de 10 cm nas quinas (setas contínuas, picos iguais); relógio da mão a partir de t = −0,5 s (sem degrau na frente); ponto ciano do S2 no cruzamento por zero; `x = x₀ + vt`; tangente do B1-2 em ponto inclinado; θ₁ e θ₂.
- Degraus: unidades abertas (B3-3.6), diferença das inclinações (B3-4.2), meia-base b (B5-1.4), `x = λ/2` (B2-5.4), `ω²/k²` (B4-3.4), `v_{y,máx}` (B4-3.5).
- Regras: equação no slot do B3-4 ao B4-3; exceção B4-1.4 → B4-2; mini-cartão só R1–B2-2 e B4-2; paleta das derivadas; sublinhas novas; R1/S2 sem legenda; kit do yt_0084; retícula esmaecida por retângulo.
- Alvos v2: 01 (contas ±0,20, a = 0 em MathTex, sem a pergunta), 05/06 (translúcido, curvas por cima, coluna certa), 07/08/13 (sem "1 u", marcas, tangente inclinada, setas nos extremos), 09 (sem degrau, chave longe do eixo), 11 (título), 12/17 (legendas fora das chaves e linhas), 13 (varal inteiro com a mão), 17–21 (slot da equação), 21 (conta da ponta), 22 (λ, mão no fundo, cores), 23 (contas, chave b), 24 (mini-desenhos).
- Fala: narração v2 (menos número lido; 4 `[short pause]`; novo gatilho B3-1.p0). 96 gatilhos, ≈ 16:51.

