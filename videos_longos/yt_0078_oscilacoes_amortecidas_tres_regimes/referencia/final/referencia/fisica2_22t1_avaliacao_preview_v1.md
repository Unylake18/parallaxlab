# yt_0078 · FÍSICA II · EP. 06 · Avaliação do preview v1 (2026-12-02)

**Veredito:** ainda **não** está pronto para a voz. O desenho geral bate com os alvos e a física dos blocos está certa (RK4, tempos 1,05 / 5,7 / 11,5 / 0,66 s conferidos). Mas o vídeo tem quatro problemas estruturais que a voz não conserta:

1. **68 % do vídeo é tela totalmente parada.** São 855 s de 1.257 s, medidos quadro a quadro, com 53 trechos de 6 a 15 s sem nenhum pixel mudando.
2. **As emendas entre âncoras sobrepõem cenas.** A cena nova nasce por cima da antiga: o gráfico em cima da balança, o carro em cima da corrida, o funil em cima do plano complexo.
3. **Os gráficos aparecem prontos, sem construção.** A curva já está inteira no primeiro quadro da âncora. A "corrida" do B4-3 não corre.
4. **Nada fica na retícula.** As origens estão em y = 0,6 / 0,2 / −0,4 / −2,6 / −0,3. **Esse erro é meu:** a proposta v1.1 mandava "origem em cruzamento inteiro" e, nas próprias âncoras, dava essas coordenadas quebradas. O Claude Code seguiu a proposta.

A narração v1.1 **não muda**. As contas que faltam entram como sublinhas no mesmo gatilho. Caminho: v2 do preview silencioso → aprovação → HANDOFF FINAL (voz + 1080p + entrega).

Medições: `qa/*.txt` do pacote, os 24 stills 1080p e pranchas do mp4 em cada emenda e nos trechos de movimento.

---

## A. Erros (física, lógica ou bug)

| # | Onde | O que está errado | Correção |
|---|---|---|---|
| A1 | S2 | A biela do motor empurra a **parede fixa do amortecedor**. Isso não força o bloco, e a bancada fica diferente da do 2.2-T2. | Motor **à esquerda**, puxando o **suporte móvel da mola**, igual ao T2: disco violeta com pino, biela de aço, amortecedor preso ao chão à direita. |
| A2 | B4-4 | O carro fica parado e a lombada fica **entre as rodas**. A carroceria balança sem nenhuma roda passar por cima de nada. A segunda lombada do "duro demais" não existe. | O carro anda da esquerda para a direita, e cada roda sobe ao passar na lombada. Carroceria pela EDO com excitação de base. Três passes; no 3º, duas lombadas seguidas. |
| A3 | B5-1 | Câmera em **perspectiva**: o que está perto fica maior. A espiral encolhe também por causa da câmera, não só pela física. A culpa é minha (pedi fov 20–25). | Câmera **ortográfica** do começo ao fim, inclusive no giro e no recuo. |
| A4 | B5-1 | Com γ = 0,15 ω₀ a curva morre em 2 voltas: o funil não aparece e de lado sobra um rabo reto de 4 s. | Usar **as três bancadas do vídeo**: água (γ = 0,40 s⁻¹ = 0,063 ω₀, 6 voltas visíveis), óleo (crítico) e mel (γ = 25 s⁻¹). Tempo de 0 a 6 s. A fala não muda. |
| A5 | B5-1 | O título diz **"ESPIRAL DE FASE (THREE.JS)"**. | `A ESPIRAL DE FASE`. Nome de ferramenta nunca vai para a tela. |
| A6 | B3-5, B4-3 | Os números do eixo t estão **soltos, 300 px abaixo do eixo**, porque ficaram presos na borda do painel. | Marcas e números colados no eixo t. |
| A7 | Todas as âncoras | O texto em Space Grotesk tem um **buraco depois do I**: "ENSI NO", "LÍQUI DO", "DI MI NUI", "PRI MEIRO". No mini-cartão vira "AAMPLITUDE". | Corrigir o kerning. Teste: o mesmo `Text` em font_size 48 depois escalado, e `disable_ligatures=True`. Conferir com um recorte 1:1 de "ENSINO MÉDIO". |
| A8 | B4-3 | `”PAROU”` está com a aspa de fechar no começo. | `“PAROU”`. |
| A9 | H1 | Antes de soltar aparecem **riscos ciano** colados nos blocos, sem significado. | Tirar. No lugar, uma **cota `10 cm`** entre a linha de equilíbrio e o bloco, no gatilho "os mesmos dez centímetros". |
| A10 | B1-1 → B1-3 | A bancada **muda de tamanho, de lugar e de líquido**: oliva no B1-1/B1-2, azul no B1-3. | Uma bancada só, a da **água**, parada no mesmo lugar de B1-1 a B1-3 (piso y = −3). |
| A11 | B4-2 | `(e^{βt} − e^{−βt})/2β → t` está sem dizer **o que tende a quê**. | `β → 0:  (e^{βt} − e^{−βt})/2β → t`. |
| A12 | B4-2 | `(DUPLA)` sai numa fonte diferente. | Mesma fonte do resto da coluna. |

## B. Movimento e fluidez (a maior queixa)

Regra geral para a v2: **movimento só da física ou do gatilho**. Nada de palco vivo, pulso ou pontinho correndo.

1. **Emendas sem sobreposição.**
   - Entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra.
   - Exceção: o que continua igual (bancada, eixo) fica parado no mesmo lugar e não pisca.
   - QA novo `SOBREPOSIÇÃO NA EMENDA`: nenhum quadro com elementos das duas âncoras ao mesmo tempo, exceto os que persistem.
2. **Gráfico nasce junto com o tempo.** Todo x(t) ou E(t) que vem de uma bancada é traçado por um cursor t, sincronizado com o bloco, em 1× (ou 0,5× quando o período for curto). Vale para B1-3 (E(t) + barra K/U + bloco), B3-1 (água), B3-3 (as duas partidas, uma depois da outra), B4-1 (mel), B4-2 (óleo).
   - A curva **nunca** está pronta no 1º quadro da âncora.
   - Quando a fala volta ao mesmo gráfico num gatilho, o cursor pode repassar.
3. **B4-3 precisa correr.**
   - Três bancadas pequenas no topo (as do H1, em miniatura) soltas juntas no gatilho B4-3.1.
   - Cursor t de 0 a 12 s em tempo real, traçando as três curvas.
   - Cada tempo do placar acende no instante em que a curva entra de vez na faixa: óleo 1,05, mel 5,7, água 11,5. Uma marca no eixo t na cor do líquido.
   - A turquesa (83 %) entra depois, sozinha, no gatilho B4-3.5, com a lupa.
4. **H1 em câmera lenta.** Hoje os blocos andam 2,1 s e ficam congelados 22 s.
   - Rodar a física a **0,25×** do gatilho "Agora solta" até o gatilho "Então, qual deles para primeiro?". 2,1 s de física viram ≈ 8,4 s de tela, casando com "a água vai e volta, o mel mal se mexe, o óleo volta e fica".
   - O cronômetro mostra o tempo físico.
   - Congela exatamente no gatilho da pergunta.
5. **B5-1:** o tubo hoje se desenha em menos de 1 s. Deve se desenhar em ≈ 6 s, junto com "olhando de lado…". O giro de 90° continua em 4 s, parando seco.
6. **B1-1:** as setas v e F_b só aparecem às vezes. Devem ficar sempre ligadas enquanto o bloco se mexe:
   - v presa no centro do bloco;
   - F_b presa na haste, perto do pistão;
   - comprimento proporcional a |v|; zero nos extremos.
7. **B3-2:** o ponto só desliza no fim. Ele deve deslizar uma vez no gatilho B3-2.2 (Pitágoras) e outra no B3-2.5 (γ → ω₀).

## C. Grade, legibilidade e sobreposição

1. **Origens em cruzamento inteiro** (1 u = 120 px), com escalas inteiras:

| Âncora | Hoje | v2 |
|---|---|---|
| B1-3 E(t) | (−7; 0,2) | **(−7, 0)**, 0,10 J = 2 u |
| B3-1 | (−7; 0,6) | **(−7, 1)**, ±1,6 u |
| B3-3 | (−7; 0,6) | **(−7, 1)** |
| B3-4 | (−7; 0,6) e (−7; −2,8) | **(−7, 1)** e **(−7, −3)** |
| B3-5 | (−7; −0,4) | **(−7, 0)** |
| B4-1, B4-2 | (−7; −2,6) | **(−7, −3)**, 10 cm = 3 u; bancada com piso em y = 1 |
| B4-3 | (−7; −0,6) | **(−7, −1)**, ±2 u |
| B3-2 | centro (−6, −2), R = 3,2 | centro **(−6, −2)**, **R = 3** |
| B5-2 | (−3,2; −0,3), R = 2,2 | **(−3, 0)**, **R = 2** (colisão em (−5, 0)) |
| B5-1, de lado | (−3,1; 0,1) | **(−5, 0)**, 1 s = 1,5 u, x₀ = 2 u |
| B5-1, de frente | — | origem **(0, 0)** |
| H1, pisos | 1,6 / −0,4 / −2,4 | **2 / 0 / −2**, equilíbrio em x = −2 |

   - **A retícula fica ligada no B5-1.** Com câmera ortográfica, as vistas de lado e de frente caem nela.
   - Cartões e molduras também nas linhas (R1: x de −4 a 4, y de −1,5 a 2,5).
2. **Cores por líquido** nas cenas com mais de um líquido: H1, B4-3, B5-1, S1 e o mapa das raízes. Hoje as três curvas são três laranjas iguais.
   - ÁGUA `#6EC6FF`, ÓLEO `#F2D16B`, MEL `#C97A2B`, 83 % turquesa.
   - O líquido do cilindro usa a mesma cor (35 %).
   - Nas cenas de uma curva só, x continua laranja.
3. **Rótulos na ponta da curva, na cor da curva**, em vez de legenda solta. Vale para B3-3 (`v₀ = 0` e `v₀ = 40 cm/s`), B4-3 e B5-1.
4. **Sobreposições a tirar:**
   - B3-3: `v₀ = 0` cortado pelas curvas; o `x` do eixo encostado na tangente.
   - B3-5: `x_{n+1}` em cima da subida do 3º pico. As chaves viraram retângulos em volta do pico; trocar por **segmento vertical fino com duas setinhas** ao lado do pico.
   - B4-3: as linhas da lupa cruzam `LUPA ×10 · FAIXA ±1 mm`. Falta o **retângulo de origem** no trecho ampliado.
   - B1-1/B1-2: a linha tracejada do equilíbrio atravessa o `m`. O bloco opaco deve cobri-la.
   - B2-2 e B4-4: a seta de cada mini-gráfico encosta no eixo do vizinho. Deixar 0,5 u de folga.
5. **Redundância:**
   - H1: `QUAL DELES PARA PRIMEIRO?` no topo e `QUAL PARA PRIMEIRO?` embaixo. Fica só a de baixo, no gatilho da pergunta.
   - R1: `COMO VOCÊ VIU NO ENSINO MÉDIO` aparece três vezes (título, rótulo e linha do cartão). Tirar a linha de dentro do cartão.
6. **Rótulos soltos:**
   - B1-2: tirar `ω₀` e `γ` flutuando sobre a bancada (a balança já mostra).
   - `b` vai ao lado do cilindro, não 50 px abaixo do piso.
   - B1-1: a moldura do zoom vai **acima do cilindro**, ligada ao pistão por duas linhas finas.
7. **B4-1, modo rápido invisível:** `e^{−49t}` morre em 0,05 s e vira um risco. Pôr uma mini-janela `PRIMEIROS 0,1 s` (tempo ×40) com a soma e o termo rápido tracejado.
8. **B5-2:**
   - Rótulos nas pontas dos eixos: `Re r = −γ` (HEAT, à esquerda) e `Im r = ±ω_d` (violeta, no alto).
   - Tracejados do ponto até os eixos, rotulados γ e ω_d: é o mesmo triângulo do B3-2.
   - Barra γ de 0 a 4 ω₀ com marcas `ÁGUA 0,06`, `ÓLEO 1`, `MEL 3,95`.
9. **B5-1:**
   - Hélice fantasma contínua, 25 %, só de 0 a 6 s, entrando só no recuo.
   - Na vista de frente, rótulos `ÁGUA`, `ÓLEO`, `MEL` junto das curvas.
   - `DE LADO: x(t)` com x(t) em MathTex.
   - Uma linha `γ` por líquido no canto, em vez de `γ = 0,15 ω₀`.
10. **B4-4:** carro com as rodas dentro dos para-lamas e a mola/amortecedor dentro do arco (hoje parece um carro de pernas de pau).
11. **Mini-cartão ENSINO MÉDIO** ilegível no celular (11–12 px e kerning quebrado). Slot x de 4,2 a 7,6, y de 2,0 a 3,2, texto 14 px.
12. **B3-4:** `1/e` vira `A₀/e` e `E₀/e` em MathTex. `1,25 s` vira `τ_E = 1,25 s` em MathTex violeta. A energia instantânea "em escada" está invisível: ou fica a 45 % e visível, ou sai.
13. **B2-1:** o "r" de `r REAL, NEGATIVO` vai em MathTex.
14. **R1:** ícones mais claros. Energia = barrinha K+U que encolhe; carro = silhueta pequena com mola.

## D. Conta inteira (degraus que faltam)

Todos entram como sublinhas no mesmo gatilho. A fala v1.1 já cobre.

- **B2-2.2:**
  - `√(4γ² − 4ω₀²) = 2√(γ² − ω₀²)`
  - `r = (−2γ ± 2√(γ² − ω₀²)) / 2`
  - `r = −γ ± √(γ² − ω₀²)` (o 2 cancela por glyph map)
- **B2-2.5:** `γ = ω₀ ⇒ b/2m = √(k/m)` → `b_c = 2m√(k/m)` → `b_c = 2√(km)`
- **B3-1.2:**
  - `√(γ² − ω₀²) = √(−(ω₀² − γ²)) = i√(ω₀² − γ²)`
  - `r = −γ ± iω_d`
- **B3-1.5:** antes de x(t): `e^{rt} = e^{−γt} e^{±iω_d t}`
- **B3-2.3:**
  - `ω₀² = k/m = 20/0,50 = 40`
  - `γ = b/2m = 0,40/1,0 = 0,40 ⇒ γ² = 0,16`
  - depois `ω_d = √(40 − 0,16) = 6,312 rad/s`
- **B3-4.5:** `1/(2γ) = 1/0,80 = 1,25 s`
- **B3-5.3:** `T_d = 2π/ω_d = 2π/6,312 = 0,996 s`, antes de `δ = 0,40 · 0,996 = 0,398`
- **B3-5.5:** `ln 2/δ = 0,693/0,398 = 1,7 OSCILAÇÕES` (plural)
- **B4-1.4:** `γ = b/2m = 25/1,0 = 25 s⁻¹ ⇒ γ² = 625`, antes de `β = √(625 − 40)`
- **B4-1.5:**
  - `r₁ = −(25 − 24,19) = −0,81 s⁻¹`
  - `r₂ = −(25 + 24,19) = −49,2 s⁻¹`
- **B4-1.6:** `ω₀²/2γ = 40/50 = 0,80 s⁻¹ ≈ 0,81`
- **B4-2.5:**
  - `x₀ = 0,10 m, v₀ = 0, γ = 6,32 s⁻¹`
  - `x = (0,10 + 0,632 t) e^{−6,32t}`
  - `x = 0,10(1 + 6,32t) e^{−6,32t}`

(Contas conferidas: 0,40 · 0,996 = 0,398; 0,693/0,398 = 1,74; 40/50 = 0,80; 0,10 · 6,32 = 0,632; √585 = 24,19.)

## E. Por âncora (o que mais não está acima)

- **H1:** paredes direita e esquerda com a mesma altura. Tirar o rastro laranja (barra flutuante sem leitura).
- **A1:** o título é escrito **por cima** da bancada e da equação, que ficam fantasmas atrás. Ou a bancada sai antes do título, ou o título fica acima (y ≥ 2) e a bancada embaixo (piso −2,5).
- **R1:** o mini-cartão reduzido passa de x = 7,6 (relatado pelo próprio Claude Code). Ele sai em FadeOut no fim do R1 e só volta no B1-3.5.
- **B1-3:** duas linhas tracejadas verticais (equilíbrio da bancada e cursor do gráfico) caem em x diferentes e confundem. O equilíbrio vai só abaixo do bloco.
- **B2-2:** tudo certo além de D e C4.
- **B3-1:** a curva hoje nasce pronta (B2).
- **B3-2:** catetos rotulados no próprio triângulo (`γ` HEAT embaixo, `ω_d` violeta ao lado, `ω₀` na hipotenusa).
- **B4-3:** colunas e placar mais perto do gráfico. Hoje a coluna está no canto inferior direito, longe de tudo, e o canto superior direito sobra vazio.
- **S1:** os três mini-gráficos com as cores e os nomes dos líquidos (`ÁGUA · ÓLEO · MEL`), fechando o H1.

## F. O que está bom e fica

- A física dos blocos: RK4, tempos de chegada, zero da água em 0,26 s, ω_d.
- A ordem das contas e as cores das grandezas.
- O selo e o cartão do ensino médio.
- O plano complexo e o quarto de círculo como ideia.
- A lupa ×10 como ideia.
- O carro como aplicação.
- Fundo e cabeçalho.
- O enquadramento da coluna em x = 0,6.
- 100/100 gatilhos e nenhum flash.
