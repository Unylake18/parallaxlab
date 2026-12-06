# HANDOFF v2 · yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS · PREVIEW v2

> Handoff para o **Claude Code** no repositório. É um **delta sobre o HANDOFF v1**, que vai junto no zip (`fisica2_21t1_handoff_v1.md`). Tudo o que este arquivo não muda continua valendo como está no v1.
> **Fase aberta: preview silencioso v2, 960×540 / 15 fps.** Não faça voz, SRT, 1080p, master, entrega, commit, branch nem push. Stills 1920×1080 só para o QA.
> **Por que existe um v2:** o preview v1 foi avaliado quadro a quadro (`referencia/avaliacao_preview_v1/avaliacao_preview_v1.md` + `problemas_v1.jpg`). A física e a caneta estão certas. Os problemas foram:
> - um bug de LaTeX no B3-3;
> - telas vazias ou paradas enquanto a voz fala;
> - nada encostado na retícula (o erro foi do handoff v1, que deu coordenadas como −6,8 e 0,4);
> - sobreposições e textos soltos.
>
> **O que muda de fonte:**
> - narração **v1.3** (`fisica2_21t1_narracao_v1_3.md`), que traz 51 gatilhos de **palco** novos;
> - proposta **v1.3**;
> - quadros-alvo **v2** (`quadros_alvo_v2/`, 34 quadros, todos na retícula).
>
> O texto do trailer (H2, A1, S2) ainda pode mudar no refino do Gemini/GPT. Implemente com a v1.3; se o texto mudar, só os tempos mudam, não o desenho.

---

## 0. Como trabalhar

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório.
2. A unidade `videos_longos/yt_0073_massa_mola_equacao_mhs/` já existe, com o preview v1. Continue nela. **Não apague o preview v1**: renomeie as saídas novas com `_v2`.
3. O lote P0 (registro do padrão da Física II) já foi feito no v1. Não refaça; só confira que continua no lugar.
4. Descompacte o zip fora do repositório e copie para `referencia/` o que é novo:
   - `fisica2_21t1_handoff_v2.md`;
   - `fisica2_21t1_narracao_v1_3.md`;
   - a proposta v1.3;
   - `quadros_alvo_v2/`;
   - `avaliacao_preview_v1/`.

   Mantenha os arquivos v1 em `referencia/` como histórico.

### 0.1 Precedência (substitui o §0.1 do v1 onde houver conflito)
1. `AGENTS.md`.
2. Narração v1.3 + proposta v1.3 §5: fala, coluna, gatilhos de coluna (**negrito**) e gatilhos de palco (`{{…}}`).
3. `quadros_alvo_v2/` e o gerador `qa21_v2.py` / `vinhetas_v2.py` (matplotlib, unidades do Manim): **posição, tamanho e cor**. Se a proposta der um y diferente do `qa21_v2.py`, vale o `qa21_v2.py`; a regra de coluna do §1 (G5) substitui todos os "(y)" da proposta.
4. Este handoff (§1 a §5) e, para o resto, o handoff v1.
5. A avaliação do preview v1: o porquê de cada correção.

### 0.2 Ordem dos lotes
Mesmos lotes do v1 (PH, PA, PB1–PB5, PS). Agora quase toda cena muda de geometria, então todos os lotes são refeitos. A infraestrutura (helpers, bancada, gráfico, caneta, ponte) é reaproveitada, mudando só as constantes.

---

## 1. Regras globais G1–G10 (valem para todas as cenas)

**G1 · Retícula.** Passo de 1 u = 120 px, com a origem no centro, então as linhas da retícula caem nas coordenadas inteiras.
- **Estruturais em coordenada inteira:** paredes, pisos, teto, estrada, eixos dos gráficos (origem num cruzamento), a linha de equilíbrio e os centros de roda.
- **Caixas em múltiplos de 0,5 u:** cartões, selos, molduras e painéis.
- **Bloco:** lado de 1 u, centrado na linha de equilíbrio, que fica em x inteiro. Assim o deslocamento x é contado em quadradinhos a partir de uma linha.
  - Isso corrige a frase da avaliação ("bordas nas linhas"): o que fica na linha é o equilíbrio, não as bordas do bloco.
  - Exceção: o bloco `4m` do B3-3 tem 1,5 u.
- **Constantes novas:**

| Elemento | v1 | v2 |
|---|---|---|
| Parede | x = −6,8 | **x = −7** (retângulo de −7,16 a −7) |
| Equilíbrio padrão | x = −3,5 | **x = −4** |
| Piso sem gráfico (B1-1, B1-2, B4-3) | 0,4 | **y = 0** |
| Piso com gráfico embaixo | 0,4 | **y = 1** |
| Gráfico x(t) | origem (−6,8; −2,2) | **origem (−7; −2)**, 1 u = T/4, pico 1 u |
| Gráfico do B4-2 | (−7,2; 0) | **origem (−7; 0)**, pico 1,2 u |
| Eixo x laranja do B1-1/B1-2 | solto em y ≈ −1,6 | **y = −1**, sob a bancada, marcas a cada 0,5 u |
| Coluna | x = 0,6 | **x = 1,0** |
| Estrada do B5-2 | −0,4 | **y = −1** |
| Teto do B5-1 | 2,8 | **borda de baixo em y = 3**; molas em x = −6, −4, −2 |

**G2 · O que passa por trás.** A linha tracejada de equilíbrio e os cursores dos gráficos passam **atrás** do bloco, da letra *m* e dos textos (z-index). A mola passa na frente da tracejada.

**G3 · Rótulo junto.** Cada rótulo fica a no máximo 0,3 u do que nomeia (seta, chave, curva, bloco). Nenhum texto explicativo fica solto a mais de 1 u do desenho.

**G4 · Sobreposição medida em pixel.** Afastamento mínimo de **12 px** (a 1080p) entre traço e texto, traço e seta, e texto e texto. Isso vale para quadros parados e também durante o movimento (ver Q-SOBRE no §5).

**G5 · Coluna, selo e cartão.**
- Coluna sem selo: linha n com baseline em **y = 3,0 − 0,75 n** (3,0 · 2,25 · 1,5 · 0,75 · 0 · −0,75 · −1,5 …).
- Coluna com o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (B2-3, B3-2, B4-2):
  - o selo vai no topo da coluna, de x = 1 a 6 e de y = 2,5 a 3,0;
  - as linhas ficam em **y = 2,0 − 0,75 n**.
- Cartão `ENSINO MÉDIO` (B1-2, B2-2, B3-1): sempre no mesmo lugar, **x de 4 a 7 e y de −3 a −2**.
  - Etiqueta pequena no canto de cima, fórmula embaixo e ✓ turquesa à direita.
  - Nada da coluna entra nesse retângulo.

**G6 · Moldura justa.**
- Altura de 1 u, com as bordas em múltiplos de 0,5 u.
- O centro fica no múltiplo de 0,5 u logo abaixo de (baseline da vaga + 0,15). A linha da moldura se acomoda no centro, com a baseline 0,15 u abaixo dele.
- Nas laterais, folga de 0,15 a 0,6 u, arredondada para 0,5 u.
- Função de referência: `moldura_em` no `qa21_v2.py`.

**G7 · Palco desde o primeiro quadro.** O desenho da cena (bancada, gráfico, roda) entra no **início da âncora**. A caneta da coluna continua esperando o seu gatilho. Portão Q-VAZIO no §5.

**G8 · Desenho vivo onde a voz fala de movimento.**
- O bloco oscila, no período de vídeo da cena, sempre que a fala fala de soltar, ir e voltar ou passar pelo centro.
- Em gráfico estático, um cursor percorre a curva sincronizado com o bloco.
- Cenas afetadas: H1, B1-4, B2-2, B2-3, B3-1, B3-2, B3-3, B4-1, B4-2, B5-1, S2.
- **Sem efeito:** nada de pulso, brilho, rastro ou partícula.
- O bloco fica parado quando a cena explica um instante (B1-2, B1-3, B4-3).

**G9 · Fórmula no padrão da casa.**
- Espaço fino entre coeficiente e função: `-A\omega\,\mathrm{sen}`, `A\,\cos`.
- Parênteses do MathTex: `\text{NA PONTA}\ (x=\pm A):`.
- Raiz: `\sqrt{m/k}`, com a mesma altura em todas as cenas.
- ✓ **sempre turquesa**, e "sen", nunca "sin".
- Toda string com `\times`, `\theta`, `\frac`, `\rho`, `\beta`, `\nu` vira `r"..."`. Rode o grep do C1 em toda a unidade.

**G10 · Molas legíveis.** No máximo 10 voltas por mola em bancada de até 3 u. Nas bancadas curtas (B2-3, B3-2, A1, S2), 7 ou 8 voltas.

---

## 2. Gatilhos de palco `{{…}}` (novos na v1.3)

Regra:
- Um gatilho de palco dispara **uma ação do desenho**, nunca uma linha da coluna. Os gatilhos de coluna continuam 1 ↔ 1 com as linhas, na ordem (115).
- O instante é o **início** da frase marcada.
- As chaves `{{ }}` e o negrito saem do texto antes de ir para o ElevenLabs.
- A ação dura o que for natural (0,5–1,5 s) e nunca é efeito.

| # | Âncora | Frase (início) | Ação no palco |
|---|---|---|---|
| 1 | H1 | Solta. | os três blocos, até aí parados nos puxões 1, 2 e 3 (fantasmas tracejados), são soltos juntos e começa o MHS |
| 2 | H1 | Empate. | no 1º cruzamento do centro, as setas v (∝ A) aparecem coladas aos três blocos e as chaves de amplitude saem |
| 3 | H1 | Isso não é truque de animação. | os rótulos `PUXÃO 1/2/3` saem; os blocos seguem oscilando |
| 4 | H2 | Olha só para onde esse bloco vai levar a gente. | as bancadas 1 e 3 saem; a do meio oscila mais 1 s e corta seco para a vinheta 02_01 |
| 5 | A1 | Bem-vindos ao Parallax Lab | entram o logo e `BEM-VINDOS AO PARALLAX LAB` (0,4 u de altura, alvo 04) |
| 6 | A1 | primeiro episódio da nossa Física Dois | caneta em `FÍSICA II · EP. 01` e no título |
| 7 | A1 | Se você está no ensino médio | selo `ENSINO MÉDIO` (x −4,5 a −1,5; y −1,25 a −0,75) |
| 8 | A1 | Se está na faculdade | seta e selo `ENSINO SUPERIOR` (x 0 a 3,5) |
| 9 | R1 | esse assunto não é novidade. | a moldura do cartão (x −5 a 3; y −3 a 2,5) e o título `COMO VOCÊ VIU NO ENSINO MÉDIO` |
| 10 | R1 | sem mostrar por que é cosseno | uma chave GEO fina sob o `cos` de `x = A cos(ωt + φ)`, com `?` |
| 11 | B1-1 | Uma parede, uma mola presa nela, um bloco na ponta | a bancada entra, nesta ordem: parede, piso, mola, bloco |
| 12 | B1-1 | Esse ponto é o equilíbrio | a tracejada `x = 0` e o eixo x laranja em y = −1 com as marcas |
| 13 | B1-2 | Agora puxa o bloco para a direita. | o bloco vai de x = 0 a x = 1 u; nascem a seta x e a seta F |
| 14 | B1-2 | Puxa o dobro, ela puxa o dobro. | o bloco vai a 2 u e a seta F dobra de comprimento; depois volta a 1 u |
| 15 | B1-2 | força restauradora. | o bloco vai a −1 u, e as setas x e F trocam de lado juntas; depois volta a +1 u |
| 16 | B1-2 | Pendura um dinamômetro | o dinamômetro entra à direita do bloco (x −2 a −1), com o cabo |
| 17 | B1-2 | no trecho em que ela sempre volta ao normal. | o bloco solta, volta ao equilíbrio e para |
| 18 | B1-3 | o peso e a normal se cancelam | setas P (para baixo) e N (para cima) no bloco, iguais; saem depois de 2 s |
| 19 | B1-3 | No gráfico da aceleração contra a posição | entram os eixos a × x com origem (−3, −2) e a reta, desenhada da esquerda para a direita |
| 20 | B1-3 | Guarda essa definição | a chave de inclinação (degrau 1 e −k/m) e o ponto branco em x = 1 |
| 21 | B1-4 | No gráfico, é o quanto a curva da posição se dobra. | o cursor no pico (t = 4,2 u): tangente tracejada + seta verde da dobra + rótulo `a = d²x/dt²: QUANTO A CURVA SE DOBRA`; em seguida, o cursor anda e a seta passa a apontar para cima quando x < 0 |
| 22 | B1-4 | Repara na mudança de nível | o cursor para e a tangente e a seta da dobra saem; fica só a curva x(t) inteira (a incógnita é a função) |
| 23 | B2-1 | Exponencial real não serve | mini-gráfico de eᵗ e da 2ª derivada, com o mesmo sinal, no centro da roda; sai no #24 |
| 24 | B2-1 | Polinômio também não | mini t² → 2 → 0 no centro da roda; sai antes do 1º gatilho de coluna |
| 25 | B2-1 | Olha a roda na tela | as duas setas turquesa (cos → −sen → −cos) acendem, uma depois da outra |
| 26 | B2-2 | Vale para qualquer amplitude e qualquer phi! | a curva cheia muda de A (0,6 → 1,0) e de φ (0 → π/6) em 2 s; o bloco acompanha |
| 27 | B2-2 | E olha o cartão do ensino médio ganhando o selo | o cartão entra no canto (4…7; −3…−2) e ganha o ✓ |
| 28 | B2-2 | só desliza a curva para os lados | a curva cheia desliza entre φ = 0 e φ = π/6; ficam a tracejada (φ = 0) e a seta φ/ω |
| 29 | B2-3 | o ensino médio não costuma mostrar. | o selo no topo da coluna |
| 30 | B2-3 | a aceleração sozinha não diz de onde o bloco partiu nem com que velocidade. | os dois blocos, parados, ganham `?` sobre si |
| 31 | B2-3 | Vamos ver dois jeitos de começar. | sai o `?`; o bloco de cima vai a x = A e o de baixo recebe a seta v₀ |
| 32 | B3-1 | O phi cancela dos dois lados | a chave T (4 quadradinhos) entre os dois pontos brancos do gráfico |
| 33 | B3-1 | E aí está ela | o cartão `ENSINO MÉDIO` com `T = 2π√(m/k)` entra e ganha o ✓ |
| 34 | B3-2 | Chegam juntos. | os três blocos (uma parede só) são soltos juntos e os três cursores andam; os dois pontos brancos dos zeros aparecem quando os cursores passam por eles |
| 35 | B3-3 | Massa deixa lento | as duas bancadas (m e 4m) oscilam: o 4m faz 1 ciclo enquanto o m faz 2 |
| 36 | B3-3 | Mola dura deixa rápido | o 4m volta a m e a mola de baixo vira 4k (traço 1,6×); agora a de baixo faz 2 ciclos enquanto a de cima faz 1 |
| 37 | B4-1 | Derivando mais uma vez, fecha o trio. | a curva a(t) é desenhada sobre o gráfico |
| 38 | B4-1 | Parece contraditório, né? | o cursor para em t = 1 (centro): pontos x = 0, v = −1, a = 0 e o texto `CENTRO: a = 0, \|v\| MÁXIMA` |
| 39 | B4-1 | A mola passou o caminho inteiro acelerando o bloco para o centro | o bloco anda da ponta ao centro, com a seta a encolhendo e a seta v crescendo |
| 40 | B4-1 | Daí em diante ela começa a frear. | o bloco passa do centro e a seta a aparece do outro lado, crescendo |
| 41 | B4-2 | Repara que as três curvas têm o mesmo formato, só deslocadas. | o cursor anda de t = 0 até o pico de v (t = 3) e para |
| 42 | B4-2 | aqui elas são a mesma curva, andando no tempo. | o cursor vai ao pico de x (t = 4) e para |
| 43 | B4-2 | Agora olha isso no gráfico. | a chave `T/4 = π/2` entre t = 3 e 4 |
| 44 | B4-2 | E a aceleração está sempre do lado oposto da posição | o cursor vai a t = 6 (pico de a) e entra a chave `T/2 = π` embaixo |
| 45 | B5-1 | desce o centro do vaivém | o bloco da direita oscila em torno da tracejada y = 0 (a do equilíbrio), não da linha relaxada |
| 46 | B5-2 | Quem já passou numa lombada conhece esse balanço | a lombada entra pela direita na estrada (y = −1), passa sob a roda dianteira, o carro sobe e oscila a 1,29 Hz (tempo de vídeo) |
| 47 | B5-2 | Quem impede isso é o amortecedor | o balanço continua sem decair (não há amortecedor nesta cena) e para no fim da âncora |
| 48 | S2 | se inscreve no Parallax Lab | o CTA do padrão dos longos (o mesmo do v1) |
| 49 | S2 | uma roda girando sempre no mesmo ritmo, com um pino na borda | a roda (centro (−5, 1), R = 1 u) gira com o pino âmbar |
| 50 | S2 | e uma lâmpada lá em cima. | as setas de luz, o anteparo em y = −0,5 e a sombra andando |
| 51 | S2 | Agora coloca o nosso bloco do lado. | a bancada (piso y = −3, equilíbrio x = −5) entra já em fase com a sombra, junto com a tracejada vertical |

Obs.: os gatilhos 49 a 51 substituem o C21 ("bancada e roda juntas no início"). Agora tudo nasce com 4 s de distância entre um e outro, e a tela nunca fica vazia, porque o CTA está antes.

---

## 3. Correções por âncora (C1–C21 da avaliação, com as coordenadas v2)

O alvo de cada cena está em `quadros_alvo_v2/`. Os itens abaixo dizem o que conferir em cada uma.

- **C1 · B3-3, bug do `\times`:** a linha B3-3.5 é `m \times 4 \Rightarrow T \times 2;\quad k \times 4 \Rightarrow T \div 2`, numa string `r"..."`.
  - Grep na unidade inteira por `"\t`, `"\f`, `"\r`, `"\b` e `"\n` dentro de MathTex não raw.
  - Portão Q-TEXTO no §5.
- **C2 · H1 (alvo 01):**
  - pisos em y = 1, −1 e −3, todos com parede em x = −7, equilíbrio em x = −1 e piso até x = 3;
  - `v` colado à cauda da seta, que nasce no centro do bloco;
  - `PUXÃO n` em x = 4, alinhado à esquerda;
  - os fantasmas ficam atrás do bloco, com alfa 0,45;
  - a pergunta `QUEM CHEGA PRIMEIRO?` em y = 3,0.
- **C3 · Trailer (alvos 02_01–02_12, gerador `vinhetas_v2.py`):** os ajustes estão todos no gerador.
  - **Harmonógrafo:** amortecimento até 15%, terminando perto do centro; pivô visível em (5, 2) com círculo de 0,08 u.
  - **Taça:** os arcos param antes da taça.
  - **Pêndulos:** `ENERGIA` 0,25 u abaixo da seta.
  - **Corda:** tudo 1 u abaixo; a seta dupla âmbar fica centrada na conta e não há tracejada.
  - **Violão:** `1º`, `2º` e `3º` com o ordinal "º" (U+00BA) num `Text` em Space Grotesk; o texto "OS NÓS, ONDE A CORDA NÃO SE MEXE" num `Text` só, com espaço normal (o "ONDEA" do v1 era espaço perdido).
  - **Mach:** avião ×0,675; rótulo com seta fina até o círculo maior.
  - **Navio:** linha d'água em dois trechos, fora do casco; água de borda a borda; `EMPUXO` colado à seta grande; frase numa linha em y = −3,15.
  - **Filete:**
    - `ÁREA` a 0,2 u das elipses;
    - as marcas de tempo viram pontos sobre o filete, com o texto `UM PONTO A CADA MESMO INTERVALO DE TEMPO`;
    - o filete termina no fundo da pia, em y = −3.
  - **Temperatura:** grade 4 × 3 com sorteio de ±0,3 u, borda de 0,55 u e distância mínima de 0,7 u entre moléculas; as setas não saem da caixa.
  - **Bomba:** moléculas em grade 2 × 3; `SEM ESQUENTAR (TRACEJADA)` embaixo da tracejada, sem tocar a curva laranja.
  - **Motor:** setas largas em polígono, com larguras 0,6 (quente) = 0,25 (trabalho) + 0,35 (fria); `SEMPRE SOBRA CALOR PERDIDO` a 0,45 u da seta azul.
  - **Metal × madeira:** as setas saem da ponta do dedo; `OS DOIS NA MESMA TEMPERATURA` em y = −3,1.
- **C4 · A1 (alvo 04):**
  - logo de y = 2 a 3;
  - `BEM-VINDOS…` em y = 1,5;
  - `FÍSICA II · EP. 01` em 0,75;
  - título em 0;
  - selos em y = −1;
  - fileira própria em y = −2,5, com os ícones de linha (três traços com ✓; folha com três itens);
  - a bancadinha (bloco 0,5 u, parede x = −7, piso y = −3, equilíbrio x = −5,5) **é a mesma do cartão final do trailer (alvo 03)** e segue oscilando da H2 até o fim da A1.
- **C5 · R1 (alvo 05):**
  - moldura de x −5 a 3 e de y −3 a 2,5, só com o título (sem a etiqueta duplicada);
  - fórmulas em y = 0,6, −0,65 e −1,95, centradas em x = −1;
  - `ENSINO SUPERIOR` de x 4 a 7 (y 2 a 2,5);
  - `DE ONDE ISSO VEM?` em y = 1,4.
- **C6 · B1-1 e B1-2 (alvos 05b e 06):**
  - piso em y = 0 e eixo x laranja em y = −1, com marcas a cada 0,5 u;
  - o `0` fica acima do eixo, à esquerda da tracejada;
  - régua `0,030 m` como chave sob o eixo, de x −4 a −3;
  - seta x em y = 2,25 e seta F em y = 1,6;
  - `SEM ATRITO` sobre o piso e `MOLA IDEAL` sobre a mola (rótulos pequenos, só no B1-1).
  - **C6 revisto:** o bloco não cresce 1,25× (G1 manda 1 u); a ocupação da tela vem do eixo e do dinamômetro.
- **C7 · B1-3 (alvo 07):**
  - bancada no piso y = 1;
  - setas a (y 2,95), x (2,45) e F (0,55);
  - gráfico a × x com origem (−3, −2);
  - chave de inclinação de x = 0,5 a 1,5, com `1` em cima e `−k/m` à direita;
  - moldura `MHS:` justa.
- **C8 · B1-4 (alvo 07b, desenho novo):** bancada no piso y = 1 e gráfico x(t) com origem (−7, −2); o resto é o palco #21 e #22.
- **C9 · B2-1 (alvo 08):**
  - roda centrada em (−4; 0,5), com painéis 2 × 1 u: em cima (−4; 2,5), à direita (−1,5; 0,5), embaixo (−4; −1,5), à esquerda (−6,5; 0,5);
  - setas de canto a canto com `arc3, rad = −0,3`, parando 0,15 u antes dos painéis;
  - os nomes `cos`, `−sen`, `−cos`, `sen` ficam fora do caminho das setas;
  - `DUAS DERIVADAS = MEIA VOLTA` numa linha, no centro.
- **C10 · B2-2 (alvo 09), sinal de φ:**
  - curva cheia com **φ = +π/6**, que fica **adiantada**: no t = 0 vale 0,87 A, descendo;
  - seta âmbar `φ/ω` entre o pico da tracejada (t = 4 u) e o da cheia (t = 4 − 1/3 u), **apontando para a esquerda**;
  - o ponto branco fica em (−7; −2 + 0,87).
- **C11 · B2-3 (alvo 10):**
  - pisos em y = 1 e −2, equilíbrio em x = −5 e 8 voltas de mola;
  - mini-gráficos com origem em (−3; piso + 0,5), sem títulos;
  - cursor nos mini-gráficos sincronizado com o bloco (G8).
- **C12 · B3-1 (alvo 11):** o rótulo `x` do eixo vai à esquerda do topo do eixo, não acima (vale para todos os gráficos); cartão no canto (G5).
- **C13 · B3-2 (alvo 12):**
  - uma parede (x = −7, de y −2 a 3) e uma tracejada de equilíbrio (x = −6);
  - pisos em y = 2, 0 e −2, blocos de 1 u com *m*, chaves A embaixo de cada um;
  - gráfico ao lado, com origem (−3, 0), eixo t até 3 e as curvas até t = 3, com os zeros em t = 1 e 3;
  - texto `MESMOS ZEROS, / A CADA 2 QUADRADINHOS` entre os zeros, acima do eixo;
  - conta inteira em duas linhas (§4).
- **C14 · B3-3 (alvo 11b, novo):**
  - pisos em y = 1 e −2;
  - em cima m (1 u); embaixo `4m` (1,5 u, borda 1,5×);
  - `IDA E VOLTA EM T` e `… EM 2T` à direita;
  - depois do palco #36, o de baixo volta a m com mola `4k`.
- **C15 · B4-1 (alvo 13):**
  - bancada no piso y = 1;
  - gráfico com origem (−7, −2) e L = 6,25 u, para que as pontas das três curvas fiquem em alturas diferentes;
  - rótulos `x`, `v` e `a` na ponta direita, cada um na sua cor;
  - `t` embaixo do fim do eixo;
  - cursor de y −3,25 a −0,75;
  - `PICOS: …` em y = −3,5.
- **C16 · B4-2 (alvo 14):**
  - eixo em x = −7 e y = 0, com L = 6,25 u;
  - o cursor anda e para nos picos (palco #41 a #44);
  - a frase de baixo vai em duas linhas, em y = −2,6 e −3,0;
  - a moldura troca o ";" por "·": `v ADIANTADA DE π/2 · a OPOSTA A x`.
- **C17 · B4-3 (alvo 15):**
  - piso em y = 0;
  - seta A em y = 1,45 com o texto `0,020 m (AMPLIADO)` colado;
  - a_max e g, as duas verdes, saem do mesmo traço branco vertical em x = −3 (y 1,9 a 2,7): a_max em y = 2,55 com 1,3 u, e g em y = 2,05 com 1,59 u (razão 9,8/8,0), mais fina;
  - sem `PARA COMPARAR`.
- **C18 · B5-1 (alvo 16):**
  - linha relaxada em y = 1 e equilíbrio em y = 0, as duas em linha inteira;
  - kΔL à esquerda da seta para cima (x = −4,3), e mg igual, embaixo;
  - chave ΔL em x = −3,3 e chave y em x = −1,25;
  - rótulos em y = −2,1;
  - **a mola nasce antes do bloco** (no v1, aos 18:03, o bloco aparecia sozinho no ar).
- **C19 · B5-2 (alvo 17):**
  - estrada em y = −1;
  - rodas sem raios, centro em y = −0,5, raio 0,5;
  - mola dentro de uma janela de corte escura (0,34 u de largura) do cubo ao arco;
  - lombada com 1,1 × 0,3 u (palco #46);
  - chave `3,0 cm` em x = −0,5 e `(AMPLIADO)` logo abaixo.
- **C20 · S1 (alvo 18):** rótulos alinhados à direita em x = −0,5 e fórmulas alinhadas à esquerda em x = 0,5, em y = 1, 0 e −1.
- **C21 · S2 (alvo 19):**
  - roda em (−5, 1), R = 1;
  - anteparo em y = −0,5 e `SOMBRA` a 0,3 u da tracejada;
  - bancada no piso y = −3;
  - `COINCIDÊNCIA?` em (3, 1);
  - caixa `PRÓXIMO VÍDEO` de x −0,5 a 6,5 e de y −2,5 a −1,5;
  - entrada pelos palcos #49 a #51.

---

## 4. Contas que mudaram (conta inteira)

Cada linha é um degrau, no seu gatilho de coluna. O número de gatilhos de coluna continua 115. Quando um gatilho escreve duas linhas, a segunda entra 0,6 s depois da primeira, na mesma caneta.

- **B3-2.6**, um gatilho, duas linhas (coluna com selo; vagas 5 e 6, descidas 0,25 u por causa da moldura):
  - `m = 1,0 kg,  k = 10 N/m:` (y = −2,0)
  - `T = 2π √(1,0/10) = 2π √0,10 ≈ 2π · 0,316 ≈ 1,99 s` (y = −2,75)
- **B3-3.3**: `f = 20 / 2π ≈ 20 / 6,28 ≈ 3,18 Hz` (y = 1,5).
- **B4-3.3**, um gatilho, duas linhas:
  - `a_max = A ω² = 0,020 · 20²` (y = 1,5)
  - `= 0,020 · 400 = 8,0 m/s²` (y = 0,75)

  As linhas seguintes descem uma vaga: `8,0/9,8 ≈ 0,82 g` em 0, `F_max = …` em −0,75 e `= m a_max … ✓` em −1,5.

Os valores estão conferidos no `verificacao/verifica_21t1.py` (sympy). 0,020 · 20² = 8,0; 20/6,28 = 3,185; √0,10 = 0,3162; 2π · 0,3162 = 1,987.

---

## 5. QA v2 (substitui o §6 do v1; os 15 portões do v1 continuam, com estas mudanças e acréscimos)

| # | Portão | Critério |
|---|---|---|
| 2 | Gatilhos | **115 de coluna + 51 de palco**, na ordem. `gatilhos_v2.txt` com o tipo (coluna/palco), a âncora, a frase e o tempo estimado a 3 p/s. Nenhum trecho com mais de 50 palavras sem gatilho |
| 9 | Grade (`grade_v2.txt`) | lista de cada elemento estrutural com as coordenadas em u: inteiras (estrutura) ou múltiplas de 0,5 (caixas); erro ≤ 1 px nos stills de 1080p; equilíbrio, parede, piso e origem de cada cena |
| 11 | Tamanhos | igual ao v1, com a coluna em x = 1,0 e as vagas do G5 |
| 12 | Alvos | **34 comparações** still × alvo v2 (`quadros_alvo_v2/`, inclusive 02_01–02_12, 05b, 07b, 11b), desvio ≤ 0,1 u |
| 16 | **Q-VAZIO** | script: em cada quadro do preview, conta os pixels que diferem do fundo fora do cabeçalho, do logo e da faixa abaixo de y = −3,6. Nenhum trecho com mais de **1,5 s** abaixo do limiar (só título, selo ou uma linha). Lista os trechos em `vazio_v2.txt` |
| 17 | **Q-SOBRE** | sobreposição medida em pixel nos stills e em 1 quadro a cada 0,5 s: bounding box de texto × traço, seta × texto e texto × texto, afastamento ≥ 12 px a 1080p. Zero violações, ou a lista com o motivo de cada uma |
| 18 | **Q-TEXTO** | o texto renderizado de cada MathTex/Text (via `tex_string` ou OCR do still) não contém "imes", "rac", "heta", "sin(" nem tabulação; e o grep do C1 sai vazio |
| 19 | **Q-PALCO** | para cada um dos 51 gatilhos de palco, o instante da ação (início do movimento ou da entrada) fica a ≤ 0,2 s do tempo do gatilho. Lista em `palco_v2.txt` |
| 20 | **Q-EFEITO** | nenhuma animação de brilho, pulso, flash, rastro ou partícula (grep por `Indicate`, `Flash`, `Circumscribe`, `ShowPassingFlash`, `Wiggle`, `TracedPath` e `glow`) |
| 7 | MHS | igual ao v1, mais: B2-3 (os dois blocos com os cursores), B3-2 (os três com os cursores), B4-1/B4-2 (cursor e bloco), B5-2 (balanço depois da lombada a 1,29 Hz no tempo de vídeo da cena) |

**Prancha:** `prancha_v2.jpg`, com 34 pares still × alvo v2 e a mesma ordem do `00_folha_contato_v2.jpg` + `02_00_folha_trailer.jpg`.

---

## 6. O que entregar (preview v2)
- `renders/yt_0073_preview_v2_540p15.mp4` (silencioso, com a narração v1.3 só para cronometrar).
- `qa/` com os stills v2 a 1080p, a prancha v2 e os relatórios `gatilhos_v2`, `grade_v2`, `vazio_v2`, `sobre_v2`, `texto_v2`, `palco_v2`, `mhs_v2` e `sincronia_v2`.
- Um zip `yt_0073_preview_v2_gpt.zip` com o vídeo, os stills e o `qa/`, como no v1.
- O relatório obrigatório do `AGENTS.md`: arquivos alterados, verificações e renders com o resultado de cada portão, caminhos, tempo de render por lote, limitações e pendências, e o `git status --short` do começo e do fim. "Three.js: nenhuma cena neste vídeo."

## 7. O que não fazer
- Tudo o que está no §8 do v1.
- Efeitos para "encher" a tela: o palco vivo é bancada, cursor e seta, nunca brilho ou partícula.
- Pular degrau para caber no tempo: a duração ≈ 21:07 é estimativa, não alvo.
- Inventar ação de palco fora da tabela do §2. Se um gatilho de palco não tiver ação possível, relate.

## 8. Condição de parada
Pare quando:
- o preview v2 estiver montado;
- os portões tiverem resultado (passou, ou falhou com o motivo);
- a prancha de 34 pares estiver pronta.

Entregue o relatório. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview v2 e o refino do trailer.
