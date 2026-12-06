# HANDOFF v3 · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia · PREVIEW (microcorreções)

> Para o **Claude Code**. A unidade `videos_longos/yt_0080_fator_qualidade_largura_energia/` já tem o preview v2. **A v2 melhorou muito; esta rodada é de acabamento. Não recomece e não mexa no que não está listado.**
> **Fase aberta: preview silencioso 960×540 / 15 fps** → `renders/v3/yt_0080_preview_v3_540p15.mp4`. Nada de voz, SRT, 1080p, master, entrega, commit, branch ou push. A narração continua a v1.2 (só marca gatilhos). Matemática, fala, gatilhos, âncoras, kit e regras de movimento: como no HANDOFF v1/v2 (no zip, em `referencia/`).
> Por quadro: **onde, o quê, aceite**. Stills 1080p em resolução cheia, lado a lado com a v2.

## 0. Regras que continuam e a liberdade de acabamento
1. **Liberdade de acabamento (permanente):** os alvos fixam o quê, onde e de que cor; o acabamento é seu. Melhore o desenho dos objetos (bancada, motor, medidores, cartões, ícones), as curvas, o 3D, o easing e ajuste rótulos até ~0,3 u, desde que nada se sobreponha e tudo fique na retícula. Travados: física e números, origens/pisos/centros em cruzamentos inteiros, coluna em x = +0,6, paleta das grandezas, gatilhos, conta inteira na caneta, e **nenhum efeito novo** (brilho, partícula, sombra, pulso, reflexo, ponto-rastro correndo, câmera passeando). Registre no relatório o que melhorou além do pedido.
2. **Borda por tinta, rótulo colado, sem `Text` dentro de MathTex, sem elemento órfão** (§0.3 do v2). A v2 passou 13/13 menos o portão de movimento; os problemas abaixo foram achados por inspeção visual, não pelo QA.
3. **Movimento (portão 7), nova política:** a v2 mediu 19,7 % de tela parada e 18 trechos ≥ 4 s. Quase todos (437→621 s) são o fim das cenas B2-1/B2-2/B2-3, **depois** da conta escrita, com o gráfico pronto, esperando o tempo estimado da fala (3 p/s). Isso é aceitável **se** nada ficar vazio ou fora de ordem; **não** crie pulso, brilho, tracer ou ponto correndo para "mexer a tela". A solução é o ritmo: (a) **a caneta ocupa a âncora toda**: cada linha da conta é escrita sem pressa e termina perto do gatilho da linha seguinte (a última linha da âncora termina em ≥ 80 % da duração da âncora); (b) curvas em ω e em t são traçadas por cursor em câmera lenta ao longo do trecho da fala que as descreve, não em 1 s no começo; (c) bancadas na tela seguem vivas. Aceite: nenhum trecho ≥ 6 s com diferença < 30 px dentro de B2-1…B2-3, B3-3 e B3-4 **a não ser** quando a coluna acabou de escrever a última linha da âncora (aí informe, não falhe). O relatório lista, por trecho ≥ 4 s, a razão (conta no fim / gráfico pronto) e o que se move. O cartão final de inscrição (1126→1139 s) fica como está.

---

## 1. 3D da cordilheira (B4-2) — o resto está aprovado
A v2 acertou: perfis opacos, teto 0,80 W, meia potência sobre os perfis, crista branca, alinhamento 0 px. Ajustes:
### 1.1 De frente (alvo: o próprio still 21 da v2 + o que segue)
- O perfil-marcador (branco, `b = 1,18`) fica **sobre** o perfil b = 1,2 (linha branca dentro da azul, parece "borda dupla"). O marcador agora é um **perfil violeta-claro (#C9BFFF) 0,9× a espessura dos fixos**, que desliza sem nunca coincidir visualmente: passe pelos perfis fixos **entre** eles (os valores de b do marcador excluem ±0,08 dos seis fixos) ou, se não for possível, pare 1 s em cada b fixo e deixe o próprio perfil fixo engrossar enquanto o marcador está sobre ele. Rótulo `b = x,xx` do marcador colado à ponta direita do marcador (≤ 0,3 u), em cinza claro 16 px.
- **Eixo b visível:** desenhe o terceiro eixo (de (−3,0,0) para o fundo, DIM #8FA3C4, fino) com **ticks e valores** 2,0 · 1,2 · 0,8 · 0,4 · 0,2 · 0,1 em laranja-vermelho (cor de b), 14 px, ao lado esquerdo do eixo (x ≤ −3,2). O rótulo `b` do eixo vai ao fim do eixo, junto ao perfil b = 0,10. Isso substitui a linha de texto `b = 2,0 NA FRENTE · b = 0,10 AO FUNDO` (remova-a se ficar redundante).
- `ÁGUA b = 0,40` toca a curva (x 655 vs curva 640): afaste ≥ 0,15 u e ligue por fio fino (≤ 0,6 u) ao pico do perfil da água. Idem `AR b = 0,10` (já livre, mantenha).
- O rótulo `0,80 W` do pico do ar (v1 do alvo) volta: texto cinza 14 px à esquerda do pico, fio de 0,3 u.
### 1.2 De lado (alvo novo: `quadros_alvo_v3/22_B4-2_lado_v3.jpg`)
- A v2 mostra b de 0,1 a 2,0 e as linhas ω ≠ ω₀ ficam achatadas no chão (ilegíveis). **Reduza o eixo b para 0,1…1,0** (6 u de largura, origem em (−6,0; −2,9)) com ticks 0,1 · 0,2 · 0,4 · 0,6 · 0,8 · 1,0 em laranja-vermelho; a altura (0,80 W = 3 u) não muda.
- Rótulos **ligados por fio fino**: `b = 0,10 (ar)` ao ponto da crista em b = 0,10; `b = 0,40 (água)` ao ponto da crista em b = 0,40; `ω ≠ ω₀` a uma das linhas finas (uma só seta). `CRISTA ∝ 1/b` no vazio à direita, ≥ 0,2 u da curva. Apague `AS OUTRAS LINHAS: ω ≠ ω₀` solto.
- O ponto branco do marcador (`b = 1,55 · ⟨P⟩ = 0,05 W`) passa a andar entre 0,1 e 1,0, com o rótulo colado a ele (acima, ≥ 0,2 u da crista).
### 1.3 De cima (alvo novo: `quadros_alvo_v3/23_B4-2_de_cima_v3.jpg`)
- **A linha violeta direita atravessa o cartão da equação `ω₊ − ω₋ = b/m`** (entra em x ≈ 1015–1040, y ≈ 290). Corte o V em b = 1,6 (a ponta superior fica em x ≤ 930 px) **ou** encolha o gráfico; nenhuma linha do desenho pode tocar a coluna nem os cartões dela.
- `b = 0,17` (marcador) sobrepõe a contorno e a linha V no fundo. Ponha o rótulo do marcador **à esquerda do eixo b** (x ≤ −7,0), alinhado à altura do marcador, em branco 14 px, com o traço horizontal fino do marcador.
- `LINHAS: 0,05 · 0,10 · …` é texto sem ligação: troque por rótulos **sobre as próprias curvas de nível**, só nas três (0,05 · 0,20 · 0,80 W), 12 px, cinza, junto ao topo de cada contorno. As setas `<->` Δω continuam, e `Δω = 3,0 rad/s (b = 1,5)` e `Δω = 1,2 rad/s (b = 0,6)` ficam sem tocar contorno (≥ 0,2 u).
- A crista branca vertical permanece.

---

## 2. Quadros 2D (por âncora)
- **H1 (alvo 02):** o cartão `NO RITMO / CURSO 0,5 cm` e a linha `NO RITMO: O AR BALANÇA 4 VEZES MAIS` repetem "NO RITMO" e estão longe das bancadas. Junte: um só rótulo `NO RITMO` acima da bancada do motor/cartão, o `CURSO 0,5 cm` ao lado do motor (≤ 0,6 u) e a frase "O AR BALANÇA 4 VEZES MAIS" colada ao cota `15,60 cm`, na cor do ar. Confira que as cotas `3,90 cm` e `15,60 cm` crescem com a física até 3,95 e 15,8 cm (o ritmo final da fala é 4×).
- **A1 (alvo 04):** gráfico flutuando no meio com 3 curvas sem nome (a branca baixa = motor fora de ritmo). Rotule por fio fino: `MAIS ATRITO` (curva baixa), `MENOS ATRITO` (curva alta), e uma curva branca fina `FORA DE RITMO` só se a fala a nomear; marque `ω₀` no eixo. O gráfico passa ao quadrante esquerdo da retícula inteira (centro do eixo em x = −4) e a frase `MENOS ATRITO: MAIS ALTO E MAIS FINO` em x = −4, y = −3,0, sem sobrar vazio de 8 u à direita (use o espaço para o cartão R1/pergunta só se o roteiro mandar).
- **B2-1 (alvo 12):** a seta dupla entre ω₋ e ω₊ tem ≈ 45 px e some entre os pontos; `Δω` fica sobre o pontilhado de Pmáx/2 (y = 587 px). Corrija: (a) a seta dupla `<->` branca desce para a linha dos rótulos de baixo, **entre os dois pontilhados verticais, à altura y = −0,6 u** (pontilhados descem até ela); (b) `Δω` violeta **abaixo** da seta, centrado, 20 px, sem tocar `ω₀` (mova `ω₀` para o lado esquerdo do eixo ou 0,3 u para baixo); (c) `Δω` não pode cruzar o pontilhado horizontal.
- **B2-2 (alvo 13):**
  - `ω₋ 6,23` e `ω₊ 6,43` do ar saem como `ω_−6,23` apertados e arredondam 6,225 e 6,425 de forma ambígua. Use MathTex `6{,}225` e `6{,}425` em cinza AR, **sem os símbolos ω** (a conta já os nomeia), 16 px, um por pontilhado; os da água (5,94 e 6,74, ciano) ficam.
  - `≈` solto à esquerda (x ≈ −7,3, y ≈ −0,3) é órfão: **remova** (e em todas as cenas que o têm: B2-2, B2-3, S1).
  - O vazio sob a conta (y < −1,5 na coluna) fica; não preencha.
- **B2-3 (alvo 14):** `Δω = 0,20` e `Δω = 0,80` flutuam 1 u acima das setas e longe das curvas. Troque por **legenda colorida** à direita do pico no gráfico de baixo: `ÁGUA  Δω = 0,80` em ciano e `AR  Δω = 0,20` em cinza AR, uma sobre a outra (x ≈ −2, y −1,4 e −1,8, 18 px), sem tocar curva; as setas duplas ficam com as cores das curvas. O gráfico de energia (envoltória exponencial com a oscilação fina) está bom. Remova o `≈` na origem de ω.
- **B3-1 (alvo 15):** o rótulo `MOTOR` encosta no topo da barra ciano (y 720 vs 731 px): suba 0,2 u. O restante da reorganização está aprovado.
- **B3-3 (alvos 17/18):** o cartão `ALTURA / Q` ficou no topo; faça-o **ligado por seta fina** (de ω₀ no pico ao cartão) quando a fala disser "altura" (e `LARGURA`/`TEMPO` nos outros dois). Resto aprovado.
- **B3-4 (alvo 19):** aprovado (o movimento vem da caneta das linhas; mantenha o marcador que desliza na régua, que é um tracinho de leitura e não um tracer).
- **B4-3 (alvo 24):** um **ponto branco sem rótulo** em x ≈ 660 px, y 540 (sobre o eixo): é o cursor do traço esquecido; remova. Os rótulos `Q = 200` e `Q = 50` ficam longe das curvas: ligue cada um por fio fino ao pico da sua curva; as duas curvas em tons distintos (Q = 200 ciano vivo, Q = 50 ciano apagado, já está) e os pontos `50 %` / `6 %` (aprovados) continuam. Os três ícones da bobina/resistor/capacitor: mesma altura de traço (a bobina 8 % menor), centrados sob as setas.
- **B4-4 (alvo 25):**
  - `OSCILA ALGUMAS VEZES` e `TOCA MILHARES DE VOLTAS` em duas linhas encostam na borda inferior do cartão (3 px): **aumente a altura dos três cartões em 0,3 u** (suba o topo, y +1,3) e mantenha o fundo; centre os rótulos com 0,2 u de folga da borda.
  - O título `SUSPENSÃO` toca a barra do suporte do desenho: 0,2 u de folga.
  - A forma de onda do quartzo extrapola a borda esquerda do cartão: inicie o traço 0,2 u dentro do cartão.
  - `PICO FINO ⇔ …` fica ≥ 0,3 u abaixo dos cartões (já está ≈ 0,25 u).

## 3. QA (rode os da v2 e acrescente)
1. Portões 1–6 e 8–13 como na v2 (todos passando); portão 7 conforme §0.3: relatório com a razão e o que se move em cada trecho ≥ 4 s; não use um limiar de % de pixels como reprovação.
2. Varredura de tinta nos stills 1080p: nenhum pixel de conteúdo fora de x ±7,65 e y −3,6…4,0.
3. **Sobreposição por pixel:** linha de 3D ou de gráfico **nunca** atravessa texto, cartão ou coluna (a v2 tinha o V do 3D atravessando o cartão de `ω₊ − ω₋`). Rótulo × curva ≥ 0,15 u.
4. Alinhamento 3D × Manim ≤ 2 px (`alinhamento3d_v3.txt`), agora também para os ticks do eixo b na frente.
5. Pranchas de ±0,5 s nas 6 emendas e dois quadros por trecho de movimento; comparação lado a lado v2 × v3 só dos quadros mudados (04, 02, 12, 13, 14, 15, 17, 18, 21, 22, 23, 24, 25 e S1).

## 4. Relatório (uma vez, no fim)
Arquivos alterados; `git status --short`; cada verificação com resultado; caminhos do preview, QA e prancha; o que melhorou além do pedido; o que não foi feito e por quê; relatório 3D do `AGENTS.md`. Pare aí.

## 5. O que não fazer
Voz, SRT, 1080p, master, entrega, commit, branch, push. Tocar em `template/`, `assets/` ou docs globais, ou em outras unidades. Mudar matemática, fala, gatilhos. Efeito novo (inclui pulso, brilho, tracer, câmera passeando). Mexer no que não está listado: reporte.

## 6. Condição de parada
Preview v3 renderizado e conferido, QA rodado, relatório entregue. Não inicie narração refinada, voz nem entrega.
