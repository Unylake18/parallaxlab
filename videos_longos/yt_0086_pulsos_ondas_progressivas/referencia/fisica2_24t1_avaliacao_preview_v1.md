# Avaliação do preview v1 · yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas

Data: 2026-12-04. Material avaliado: `yt_0086_preview_v1_540p15.mp4` (17.060 quadros = 18:57), os 22 stills 1920×1080 e os relatórios de QA do zip.

## Veredito

**Ainda não está pronto para a narração.** Os números e as contas estão certos e a montagem está limpa. Quatro coisas seguram o vídeo:

- o 3D do slinky está ilegível;
- o B3-3 fica parado por muito tempo;
- três contas saíram com degrau faltando, e no B4-2 sumiram três linhas;
- vários desenhos estão fora da grade ou têm sobreposições.

Vai uma rodada de **preview v2**, com os alvos v3 e o HANDOFF PREVIEW v2.

## O que já está bom (fica como está)

- **Portões de QA:** 6 de 7 portões passaram; o 7º (movimento) falhou, como detalhado abaixo.
- **Gatilhos:** 99 de 99 executados, com atraso máximo de +0,47 s. Cada lote começa com o palco no 1º gatilho.
- **Emendas entre lotes:** limpas. A cena sai inteira antes de a nova entrar, com deslocamento de 0 px e nenhum quadro preto.
- **Three.js:** alinhamento de 0 px com o Manim e câmera ortográfica parada.
- **Física e números corretos na tela**, conferidos um a um:
  - 196 N, 0,0250 kg/m, 88,5 m/s, 0,904 s;
  - 0,955² = 0,912 e ρ = 7,6 ρ_água;
  - |f′|máx = 0,325 e 0,33 m/s;
  - 17 / 12 / 2,0 m e ±0,20 / −0,10 m/s;
  - Δt = 10 s e d = 84 km.
- **Terremoto:** os pacotes P e S correm, e o sismógrafo é traçado por cursor.
- **Sinais certos:** compressão na frente e rarefação atrás; tangente com inclinação negativa na frente; setas v_y para cima na frente.

## 1. 3D do slinky (B2-1): o ponto principal

Visto no still a 1080p, no recorte e numa prancha a cada 2 s (`avaliacao_preview_v1/prancha_B2-1_a_cada_2s.jpg`). O que está errado:

1. **A mola parece um zigue-zague 2D chapado.** A câmera está quase de lado, as espiras viram traços verticais finos e não se lê hélice nenhuma.
2. **A mesa é uma caixa translúcida** cuja borda de cima cruza a mola. Ela não está em linha nenhuma da grade.
3. **O pulso é minúsculo.** O transversal quase não passa do diâmetro da mola. No longitudinal, o espaçamento varia só ±22 %, então não se vê compressão nem rarefação.
4. **O pulso é intermitente.** Passa um pulso a cada ~6 s, e entre eles a mola fica parada.
5. **Os rótulos boiam.** `RAREFAÇÃO`/`COMPRESSÃO` são texto de 13 px solto, sem chave apontando a região. A seta laranja da espira pintada é minúscula, não tem rótulo e não marca o repouso.
6. **A mão** é um quadrado cinza apagado.
7. **Metade de baixo vazia.** As duas mesas ficam espremidas na metade de cima da área do desenho.

**Correção (alvo v3 11):** planta oblíqua. A câmera olha de cima e a altura é cisalhada: X = x + 0,45·z e Y = y + 0,30·z. Com isso:

- **a mesa cai 1:1 na grade:** x de −7 a 0; em cima, y de 1 a 3; embaixo, y de −3 a −1;
- **o pulso transversal fica vertical na tela,** igual à corda "vista de cima";
- **cada espira vira uma elipse aberta,** então a mola se lê como mola.

As demais mudanças:

- 44 espiras grossas, com a metade de cima clara e a de baixo escura.
- Pulsos maiores: transversal de 0,20 m e longitudinal de 0,25 m. Agora a mola fica bem apertada na frente e bem folgada atrás.
- Pulsos contínuos.
- Seta `y` e seta `u` saindo do repouso da espira pintada.
- Chaves sobre as regiões de `RAREFAÇÃO` e `COMPRESSÃO`.
- Coluna alinhada a cada mesa e mini-cartão no meio.

## 2. Movimento (portão 7 reprovado)

| Trecho | Medido | Causa | Correção |
|---|---|---|---|
| B3-3, 668–683 s | **15,1 s parado** | a rampa congela e só a coluna escreve (`prancha_B3-3_parado.jpg`) | a **rampa fica viva em laço**: cresce do zero e recomeça. Os triângulos são semelhantes em qualquer instante, então o laço ainda mostra que a razão não depende de t |
| B3-3, 717–725 s e 741–750 s | 8,2 s e 8,9 s | o mesmo | o mesmo |
| B2-2, 525–533 s | 7,5 s | a linha de conferência é escrita sobre um desenho parado | os números `24` e `14` **voam das marcas do sismógrafo** para a conta, e a caneta segue o ritmo da fala |
| B4-1 | 1ª linha da coluna em **+18,5 s** | atraso de escrita | 1ª linha no 1º gatilho |
| B2-1 | pulso a cada ~6 s | pulso intermitente | um pulso sempre em cena em cada mesa |
| B3-4 | o pulso não aparece no quadro final | o mesmo | o pulso sobe a corda em laço até o fim da cena |

O B3-3 estava marcado como "congelamento pedido", mas o pedido era de **1,2 s**, não de 15 s.

## 3. Conta inteira (degraus faltando ou trocados)

- **B4-2: faltam três linhas da coluna inteiras** (μ = 2/20 = 0,100 kg/m, v = √(10/0,100) = √100 = 10,0 m/s e a linha `MÃO: …`). A coluna começa em `FRENTE`, então o 10,0 m/s aparece sem origem.
- **B4-2: o pulso foi desenhado curvo.** O movimento da mão é feito de rampas retas, então o pulso na corda é um **triângulo de segmentos retos** (rampa curta na frente, longa atrás).
- **B3-3:**
  - faltava o degrau **F_T/v = μ v** entre o corte e o v²;
  - o corte do t na 1ª linha passa a ser feito na própria linha: v_y t/v t = v_y/v.
- **B3-5: os riscos de corte estavam nas linhas erradas.**
  - Em "F_T = ρVg" sozinho não se corta nada; o V e o g só cortam **na razão**.
  - Entra a linha F′_T/F_T = (ρVg − ρ_água(2/3)Vg)/(ρVg), com o corte nela.
- **B3-2:** entra o degrau [√(F_T/μ)] = √(m²/s²) = m/s ("a raiz disso é metro por segundo").
- **B4-1:** o 0,325 aparecia sem origem. Entra |f′|máx = 9A/(8√3 b) = 0,325 antes do `MÁXIMO`.
- **B3-4:** μ = m_c/L, t = L/v e o `≈ 0,90 s ✓` que fecha com o cronômetro.

## 4. Grade, sobreposições e legibilidade (cena a cena)

- **H1:** a chave de 15 cm encosta na conta vizinha. Troca por uma cota dupla na vertical da conta, com o rótulo em cima.
- **A1 (fila de contas):** a fila está deslocada para a esquerda e a metade direita fica vazia. Centralizar em x = −4…4.
- **R1:** o título `ENSINO MÉDIO` do cartão está quase invisível (13 px apagado). Passa a branco, com 20 px.
- **B1-1:** faltava a ligação entre a corda e os gráficos. Entram pontos turquesa no FOTO (x = 1,0 m) e no FILME (t = 1,0 s). Os painéis vão para a grade, com origens (−7, −3) e (−3, −3) e passo de 0,5 u.
- **B1-2:** a conta turquesa do B1-1 continua marcada. A última linha começa com um "·" solto. Faltava marcar o A/2 em x = 1,8 m.
- **B1-3:**
  - a conta turquesa ainda está marcada;
  - a corcova laranja pinta a linha de base;
  - o ✗ fica longe da corcova.
- **B1-4:** a `DESCIDA`/`TRÁS` ganha o 2º tom (âmbar #FFC24D), como a `SUBIDA`/`FRENTE` já tinha.
- **B2-2:**
  - no quadro final os pacotes P e S somem, e a metade de cima fica vazia;
  - as marcas 10/14/20/24 se amontoam no eixo.
  - Correção: os pacotes ficam na estação, P acima e S abaixo da linha. O eixo mostra 0/10/20/30, e as chegadas 14 e 24 vão em violeta, com tracejado.
- **B3-1:**
  - a coluna da direita está espremida (`FORMA E TAMANHO:` quebra e encosta na linha de baixo);
  - no quadro final as três cordas ficam idênticas.
  - Correção: uma corrida final das três largando juntas, parada em t = 1,0 s (2,0 / 1,0 / 0,5 m), com seta ∝ v.
- **B3-3:**
  - colchetes em L e o trilho da mão se cruzam à esquerda;
  - o mini-cartão está espremido contra a caixa da raiz.
- **B3-5:** as setas F′_T e P passam por cima do fio e da parede do tanque, e o E encosta no bloco. Tanque, bloco e polia passam para coordenadas inteiras.
- **B4-1:** a tangente cruza duas setas v_y, e o rótulo ∂y/∂x encosta numa delas.
- **B4-2:**
  - o painel da mão está fora da grade (origem −6,6);
  - a seta da conta em 12 m encosta no rótulo `12 m`;
  - as setas de cima precisam ter exatamente o dobro do comprimento das de baixo.
- **S2:** a última conta encosta na borda da direita. A pergunta fala de **corda pendurada**, mas o desenho é horizontal. Passa a uma corda pendurada no teto com o pulso subindo e `v ?`.
- **Trocas de título:** em 407 s, 276 s e 594 s o título novo é escrito por cima do velho, que ainda está saindo. O velho sai inteiro antes, com ≥ 0,2 s de intervalo.

## 5. Pendências que não são de tela

Nenhuma decisão nova é necessária. A narração v2 não muda. As linhas novas entram nos gatilhos que já existem, como encadeamento da mesma conta (detalhe no HANDOFF PREVIEW v2 §3).
