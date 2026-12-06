# Avaliação do preview v2 · yt_0081 · FÍSICA II · EP. 09 (2026-12-03)

**Veredito:** a v2 resolveu o que reprovou a v1 (grade, escalas, mola única, rótulos riscados, cor do E11-1, curva antes da conta no E4-2/E12-1, tela parada 10,9 %). O desenho está aprovado. Sobram **microcorreções** (lista abaixo) e **3 âncoras em que a curva ainda aparece pronta antes da conta**. Nada disso pede nova rodada de preview: dá para **seguir para o refino da narração agora** e levar as microcorreções dentro do HANDOFF FINAL.

Base da avaliação: 17 relatórios de QA (17/17 passaram), prancha dos 28 alvos, 10 stills em resolução cheia (alvo × vídeo), 4 pranchas de movimento do mp4 (E4-1/E4-2, E5-1, E9-2/E10-1, E12-1/E12-2). Os outros stills foram vistos só na prancha reduzida.

## O que ficou bom (não mexer)
- Origens e centros em cruzamentos, escalas legíveis (1 u = 1 s, 2 u por Hz, 10 rad/s por u), bloco 1 × 1, bobina única, bancada padrão com amortecedor.
- Cores por curva (F azul, x laranja, v violeta, P ciano) e coluna idêntica em altura (±0,0 %).
- Caneta no ritmo da fala (~94 % da duração estimada), emendas limpas, 197/197 gatilhos, físico 21/21 ±1 %.
- Gráficos E4-2 e E12-1: a curva só nasce depois da equação (confirmado nos quadros).

## Microcorreções (para o HANDOFF FINAL)
| # | Âncora | Problema | Correção |
|---|---|---|---|
| 1 | **E5-1** (alvo 11) | O eixo vertical do painel atravessa o piso e a mola da bancada; o rótulo `3,68 m EM 1 s` cai em cima da hachura do piso; o `x` do eixo fica dentro da mola | Escala do painel de 0,6 para **0,5 u/m** (pico em y = 0,84, eixo até y = 1,0), rótulo à direita do ponto, fora do piso |
| 2 | E5-1 | Bloco anda só 0,37 u (escala ×0,1): a bancada parece parada | Escala visual **×0,2** (0,74 u) e trocar o selo para `ESCALA ×0,2` |
| 3 | **E11-1** (alvo 23) | Poluição: no painel de tempo há F, x, v mais C cos e S sen (5 curvas) e no de P mais 3; centro da tela vazio; `ω = 18 rad/s` solto à direita | Mostrar F, x, v; quando as parcelas C/S entrarem, **F e v ficam a 35 %** (ou saem); no P, as parcelas só no gatilho que as nomeia; `ω = 18 rad/s` encostado ao triângulo (x = −4,2; y = −1) |
| 4 | **E12-1** (alvo 25) | Barra de dB toda do mesmo tom (não mostra o nível); `−4,3` abaixo do `0 dB` em outra linha; 1/3 inferior vazio; diapasão sem vida | Preencher a barra só da esquerda até o cursor (ciano a 25 %); `−4,3` na mesma linha dos outros rótulos; sobe a barra para y = −2,2…−1,2; diapasão vibra em câmera lenta enquanto E cai |
| 5 | E12-2 (alvo 26) | `21,5 %` flutua isolado acima da coluna; dois pontos (laranja em 439 e branco em 439,2) sem leitura; rótulo `Q = 10` colado na curva | `21,5 %` ao lado do diapasão da direita; um ponto só (o laranja em 439 Hz) e o branco passa a ser o cursor que o percorre; `Q = 10` ao lado direito do topo, 0,3 u da curva |
| 6 | E8-2 (alvo 18) | As setas `f` e `−kx` aparecem como itens da legenda sem comprimento (§4 dizia sem setas no E8-2) | Retirar as setas do E8-2; manter só a legenda das duas curvas |
| 7 | E7-2 (alvo 16) | O rótulo `−k u` encosta na borda do cubo; `z_eq` toca a coluna da direita (x ≈ 1,0 u); lado esquerdo do recipiente vazio | `−k u` à esquerda a 0,3 u da borda; `z_eq` à esquerda do recipiente (x = −4,3); nada novo |
| 8 | E10-2 (alvo 22) | As legendas `β → 0/β = ω₀/β → ∞` ficam sob o painel grande (leem como eixo dele); `β → ∞` toca a vertical do cursor; mini-painéis alinhados em x = −7 e o grande em −6; 1/4 inferior vazio | Legendas **acima** de cada mini-painel (y = 0,55 → 0,6, dentro do bloco do mini); minis com origem (−6, −1), (−3,5; −1), (−1; −1) e 2,2 × 1,6 u; cursor branco sem linha vertical |
| 9 | E9-2, E10-1, E12-2 | A curva (F(t), x(t) e a ressonância) já está pronta quando a coluna ainda está na 1ª/2ª linha | Nascer no gatilho da linha que a descreve, traçada por cursor; no E10-1 o F e o x nascem juntos com o movimento do bloco |
| 10 | H1 (alvo 01) | Diapasões pequenos e miolo vazio; `CÂMERA LENTA` solto entre os painéis | Escala 1,1; selo sob o texto `COM UM CLIPE: 439 Hz` |
| 11 | H2 (≈109–116,7 s) | 7,7 s com a tela totalmente parada (receita) | Acender cada pergunta no gatilho dela (círculo ①–④ + frase), em vez de entrar com a receita pronta |

## Verificações que o QA não fez (pedir no final)
- Portão 16 só checou E4-2 e E12-1; o item 9 acima mostra que o mesmo vale para outras âncoras. No final, conferir **todas** as 23 curvas contra o instante do gatilho.
- Conferir 1080p nativo: textos ≥ 14 px, folga de 0,1 u em todo rótulo.

## Narração
O texto continua a v1.1. Faltou o refino Gemini/GPT (regra: base = minha versão, só entra o que soma). **Pode trazer.** Depois disso sai o HANDOFF FINAL com as microcorreções acima, voz, 1080p e entrega.

## Correção posterior (2026-12-03)
No item 5, a crítica "`Q = 10` colado na curva" foi retirada depois de medir o alvo: o rótulo não toca a curva. Vale o alvo. No E7-2 (`z_eq`) e no E8-2 (setas), o desvio era do render em relação ao alvo, não do alvo.
