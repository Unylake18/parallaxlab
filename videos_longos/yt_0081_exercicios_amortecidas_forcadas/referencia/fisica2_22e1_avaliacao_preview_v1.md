# F2-2.2-E1 · yt_0081 · Avaliação do preview v1 (2026-12-02)

Base: `yt_0081_preview_v1_540p15.mp4` (960×540, 15 fps, 30.022 quadros, 33:21), os 13 relatórios de QA e os 28 quadros parados do preview em resolução cheia, lado a lado com os alvos. Movimento medido por script (diferença entre quadros) e amostrado a cada 40 s.

## 1. Veredito

**Ainda não estamos prontos para a narração.** A física e a álgebra estão corretas e batem com a verificação (115/115; conferi na tela E1, E4, E5, E6, E7, E8, E11, E12), os 197 gatilhos disparam (atraso máximo 0,80 s), o alinhamento 3D × Manim é 0,000 px e não há emenda com sobreposição. O que reprova é o **desenho**: aparelhos pequenos e finos, rótulos soltos, gráficos fora da retícula, curvas passando por cima de rótulos, cor de grandeza errada no E11. O QA deu 13/13 e o resultado visual ainda é fraco (mesmo padrão do yt_0078 v1). Caminho: **preview v2 (silencioso) → avaliação → só então refino Gemini/GPT da narração v1.1 → handoff final**.

## 2. O que está bom (manter)

- Álgebra inteira na tela, degrau por degrau, cores das grandezas certas na coluna da direita; moldura turquesa só nos resultados; ✓ turquesa e ⚠ âmbar bem usados.
- Emendas limpas: o lote termina só com título e fundo, o seguinte entra do zero (sem cena por cima de cena).
- Cursor/ponto branco nos gráficos de resposta (E3-2, E11-2, E12-2) é boa ideia.
- Diapasão 3D (E12) e cubo no fluido (E7) são os melhores desenhos do vídeo; o padrão "viscoso × seco" do E8-2 (reta × exponencial) é didático.
- Movimento: o lado esquerdo parado fica em 24,5 % dos quadros e nenhum trecho ≥ 30 s; nenhum quadro preto; selos ESCALA/CÂMERA LENTA/EXAGERADO ×10 presentes.

## 3. Problemas que atravessam o vídeo (T1–T10)

**T1 · Grade: cerca de metade dos gráficos nasce fora do cruzamento.** Retícula = linhas em x = 960 ± 120n e y = 540 ± 120n (px a 1080p). Medido nos quadros:
- Origem em cruzamento: E1, E2, E3-1, E3-2, E4-2, E8-1, E8-2, E10-2, E11-1 (gráfico de x), E12-1, E12-2 (x = 240 / 120, y = 420 / 660 / 780).
- **Fora:** E5-1 e E5-2 (eixo em y = 720), E9-1 (origem em 360, 480), E10-1 (inset F em y = 345), E10-2 (três miniaturas em y = 828 e x = 390 e 660), E11-1 (gráfico P em y = 492; triângulo em 145, 768), E6-1 (trajetória em y = 240).
- **Escalas de eixo que não caem na retícula:** E5 100 px/s; E8 187,5 px por 0,5 s; E12-2 144 px/Hz; E4-2 200 px/s. Regra v2: **1 unidade de eixo = 120 px (ou 60 px com marcas sempre em cruzamento)**; escolher a unidade de tempo do gráfico para isso (E5: 1 s = 120 px; E8: 0,5 s = 120 px; E12-2: 1 Hz = 240 px).
- Aparelhos: blocos, paredes e cubo também fora (bloco do E1 em x = 485–553; parede do E5 em y = 195–305; cubo do E7 sem relação com a retícula). Parede, solo e bloco precisam ter arestas em múltiplos de 60 px.

**T2 · Aparelhos pequenos, finos e de estilos diferentes.**
- Mola: rabisco achatado (E1, E4, E5, E8, E10) × bobina 3D (E7, E9). Escolher um só: bobina com espessura legível, passo constante, 8–10 espiras, em todos.
- Bloco "m" tem ≈ 70–80 px: em celular vira um quadradinho. Mínimo 1 célula (120 px).
- Amortecedor (cilindro cinza com êmbolo, E4/E5): lê-se mal, parece um tubo; o êmbolo some. Redesenhar maior, com a haste e o óleo em amarelo-óleo, e mostrar a haste entrando e saindo.
- Mão do E9: luva clara, serrilhada, estilo diferente do resto. Trocar por mão simples e limpa (silhueta) ou por uma haste com pino acionada por manivela.
- No E5-1 o aparelho encolhe para 520 × 110 px e fica encostado no topo; na E4-2 ele encolhe ainda mais (≈ 100 px de bloco) — o aparelho some justamente quando a curva nasce dele.

**T3 · Rótulos soltos e rótulos cortados por curvas.** Ver lista por âncora. Casos graves: E5-2 ("3,68 m EM 1 s" riscado pela curva laranja), E8-2 (rótulos "0,5" e "1,5 s" riscados pela curva), E6-1 ("−bvₓ" riscado pelo tracejado da trajetória), E12-2 (rótulo "A/A(f₀)" encostado em "440 Hz"). Regra: rótulo nunca sobre curva; usar chamada curta (traço de 0,5 célula) ou deslocar uma célula inteira.

**T4 · Cor de grandeza quebrada no E11-1.** O gráfico de x(t) traz três curvas, todas em laranja (força, deslocamento e velocidade). Pela paleta: F azul `#5AA2FF`, x laranja, v violeta. Sem rótulo, o aluno não sabe qual é qual. No gráfico de potência, a curva laranja fina que vai a valores negativos (F·v?) não tem nome. Refazer com três cores e o nome de cada curva ao lado do início da curva.

**T5 · Curvas não nascem com a conta.** E4-2: o envelope tracejado aparece antes do ω_d e da solução; E10-2 e E12-1 mostram a curva pronta antes da narração chegar lá. Gráfico traçado por cursor junto com o bloco e só depois da linha que o gera (ver [[feedback-preview-movimento-emendas]]). No E12-1 a curva é um espinho nos primeiros 0,4 s do eixo de 5 s: o gráfico não ensina nada. Trocar o eixo para τ_E (1, 2, 3 τ_E) e deixar a marca de 60 dB como um ponto no fim, ou ampliar o primeiro trecho.

**T6 · Coluna da direita: texto pronto esperando a voz.** Coluna direita parada em 56,6 % dos quadros; 30 trechos de ≥ 10 s (soma 494 s ≈ 25 % do vídeo) com todas as linhas escritas e nada acontecendo. Com a narração conversada isso piora. Solução: caneta no ritmo da fala (cada linha demora o tempo da frase), e, quando a linha termina cedo, o elemento do desenho correspondente se move (cursor, vetor, marca). Linhas que rolam (E2, E4-2, E1-2) começam com um fragmento ("= √6,08 = 2,47 rad/s") em vez de uma linha completa: fechar o rolamento só em fim de equação.

**T7 · Cartão DADOS.** Mesmo cartão (x −7,2…−0,6, y −3,55…−2,55) em todos os exercícios: dá unidade, mas ocupa 120 px, não está na retícula e encosta nos rótulos de eixo (E3-1 "ω₀", E4/E6 "2 ms/4 ms/6 ms"). Ou se alinha à retícula (altura exata de 1 célula) ou se encolhe o gráfico acima de 780. Linhas de dados com duas fontes (negrito sem-serifa + matemática serifada) saem desiguais (E6-1 "ARRASTO −bv · NA HORIZONTAL…").

**T8 · Áreas mortas × áreas apertadas.** E3-1 tem a metade superior da esquerda vazia e o gráfico encostado no cartão; E9-2 e E10-1 deixam a coluna esquerda baixa vazia; E11-1 empilha três gráficos e um triângulo na mesma metade; E4-1 espreme duas barras e o aparelho. Usar a coluna esquerda inteira (de y = 180 a 780) e os cruzamentos de 120 px como módulos.

**T9 · Numeração.** E12-1 mistura "Q = 1.000" e "1000/2.765" e "5,0 s": padronizar (vírgula decimal, milhar com espaço fino ou sem separador: "1000", "2765").

**T10 · Marcadores sobrando.** E11-2 mostra uma terceira bolinha com vertical sólida (≈ ω = 26,7) sem rótulo: é o cursor do final da varredura. No quadro final, o cursor some ou ganha o rótulo. Idem a bolinha branca no E3-2 (cursor parado).

## 4. Por âncora (ajustes para os alvos v2)

- **H1 gancho dos diapasões:** título fora do centro; meio da tela vazio e rótulos soltos; bancadas pequenas e de baixo contraste, fora da retícula. Subir os diapasões (3D) para o centro, bancadas de 3 células, rótulos "440 Hz" e "439 Hz" na própria bancada, clipe de papel grande o bastante para ser visto (≥ 30 px).
- **H2 receita:** manter; trocar a ordem para a mesma ordem das etapas e alinhar os chips.
- **A1 abertura:** etiquetas com larguras e alturas irregulares; alinhar à retícula (altura de 1 célula, largura múltipla de 60 px).
- **E1-1 oito ciclos:** ✓ curva e cálculo; mola achatada e bloco de 70 px; "CICLO 8" flutua longe da curva; tracejado do equilíbrio pendurado abaixo do solo. A marca "3,5 cm" fica no último pico (boa). Escala do eixo t sem rótulos.
- **E1-2 / E2 período e razão de picos:** linha rolante começando por fragmento (E2); conferir origem do gráfico em cruzamento.
- **E3-1 três vezes o atrito:** metade superior vazia; três curvas com rótulos b₁/2, b₁, 3b₁ espalhados em alturas irregulares; ω₀ tocando no cartão. Subir os rótulos para o topo de cada pico (alinhados em coluna) e descer o gráfico uma célula.
- **E3-2 longe do pico:** os dois prédios de 3D plano parecem colados no eixo ω e tampam a curva; "1,33" e "0,33" cortados por curva; reduzir o prédio ou levar à direita do gráfico, fora dos eixos.
- **E4-1 freio e mola:** aparelho pequeno; as barras E e K estreitas e coladas; "dE/dt" sozinho no meio. Barras de 1 célula de largura, rótulo "calor" (laranja-vermelho `#FF5A36`) ligado à barra de E, K em ciano.
- **E4-2 posição:** envelope antes da solução; bolinha laranja solta à esquerda (x = 168) sem significado; aparelho sumiu. Bloco em movimento no eixo x ao lado do gráfico, curva traçada junto.
- **E5-1 tranco:** ✓ máximo 3,68 m em 1 s; eixo em y = 720; marcas de segundos a 100 px; aparelho colado em cima. Reposicionar e escalar o eixo a 120 px/s.
- **E5-2 fora do equilíbrio:** rótulo "3,68 m EM 1 s" riscado pela curva nova; dois pontos de máximo muito próximos (0,83 s e 1 s) com tracejados quase sobrepostos (a 3 px de distância); mover o rótulo do primeiro máximo para a esquerda do eixo.
- **E6-1 gotinha sem mola:** gota flutuando numa linha tracejada diagonal sem relação com o eixo x logo abaixo; "−bvₓ" riscado pela linha. Gota SOBRE o eixo x, vetores v e −bv saindo dela, curva vₓ(t) embaixo.
- **E6-2 o peso entra:** eixo z (vertical) em x = 905, mas a gota e os vetores em x = 840: gota tem de ficar sobre o eixo. Rótulos "O QUE MORRE" e "O QUE FICA" bons, mas fora da retícula.
- **E7-1 cubo:** cubo, vetores e colchetes ok; vetor F_mola desenhado por cima da mola (cruza as espiras) e mg atravessando o cubo; "Δ" e colchete de L₀ flutuam entre mola e eixo z. Vetores ao lado do cubo (não sobre a mola); colchetes colados à parede do recipiente.
- **E7-2 movimento:** gráfico u(t) esmagado à esquerda e colado no recipiente (rótulo "t" a 5 px da parede); seletores "−ku", "−bu̇" bons. Dar uma célula de respiro.
- **E8-1 / E8-2 atrito seco:** rótulos de tempo riscados pela curva; eixo a 187,5 px/0,5 s; tracejado do solo "pendurado" sob o piso parece glifo quebrado; mola achatada. Retícula a 120 px por 0,5 s; marca de meio período em cada cruzamento do eixo.
- **E9-1 mão:** letras "A" e "B" soltas, dois "z_A" em lugares diferentes, "z" flutuando à direita; traço "- - -" sem sentido; origem do gráfico fora; mão serrilhada. Dois gráficos (z_A fina, z grossa) com nome ao lado do início de cada um, mesma cor da grandeza.
- **E9-2:** F(t) com ✓ boa; seta F e seta z_A pequenas e coladas; "mg" no fim da linha tracejada, longe.
- **E10-1 empurrão:** inset de F pequeno e fora da retícula; x(t) bom. Aumentar o inset para 2 × 1 célula.
- **E10-2 o que sobra:** três miniaturas (β → 0, β = ω₀, β → ∞) de 230 px de largura, ilegíveis em celular (o espinho de β → ∞ some); sobreposição da bolinha com a curva. Fazer uma só figura com as três F(t) e os três x(t) empilhados, ou três painéis de 3 × 2 células.
- **E11-1 quem paga:** ver T4; ⟨P⟩ tracejado sobre os picos; triângulo F₀/bωA/δ solto no canto; rótulo "ω = 18 rad/s" cinza e minúsculo. Triângulo de 3 × 2 células com os catetos nas cores; P em ciano; x, F e v com as cores corretas.
- **E11-2 Q fora do ritmo:** curva branca (deveria ser a cor de Q = branca, ok); cursor (T10); marcas 20 e 40 ok.
- **E12-1 diapasão desafio:** ver T5; "Q = 1.000" flutuando; barra de dB com seta turquesa; mão do diapasão e caixa de ressonância bons mas pequenos.
- **E12-2 segundo diapasão:** "A/A(f₀)" encostado em "440 Hz"; "21,5 %" solto na direita; "CÂMERA LENTA" sobre o diapasão; tick 439/440/441 a 144 px. Diapasões em 3 × 3 células, rótulo de frequência embaixo, resposta 21,5 % ao lado da curva.
- **S1 receita de volta:** quatro linhas e 14 chips; alturas dos chips 443/563/683/803 (irregulares), larguras livres; Δf = f₀/Q fora do cartão. Alinhar chips à retícula e dar à fórmula final o cartão inteiro.
- **S2 acoplados:** pêndulos pretos com contorno rosa e mola azul fina; funciona como gancho, mas os pivôs não estão na retícula e a caixa de texto não está centrada.

## 5. Movimento e emendas (medidas)

- Tela parada global (critério do QA): 13,2 %; lado esquerdo parado: 24,5 %; lado direito parado: 56,6 %; sem trecho esquerdo ≥ 30 s; direito: 30 trechos ≥ 10 s (soma 494 s), dois ≥ 30 s (104 s e 970 s).
- Emendas: 7 lotes, diferença média 0,37–0,48/255 entre o último quadro e o primeiro do lote seguinte; lotes terminam com só título + fundo. Sem sobreposição. Nenhuma correção necessária.
- Em movimento amostrado (a cada 40 s do PE2 ao PE4): gráficos aparecem inteiros antes da linha que os gera (E4-2, E10-2); aparelhos ficam parados enquanto a curva corre (E4-2, E5-1); cubo do E7 se mexe bem.

## 6. Plano para v2

1. **Alvos v2** (28 jpg + folha) com: retícula de 120 px em todos os eixos e arestas, aparelhos ≥ 1 célula, mola única (bobina), amortecedor redesenhado, mão limpa, cores do E11, E10-2 em figura única, rótulos sem sobreposição, DADOS alinhado.
2. **HANDOFF v2 do preview (silencioso, zip)** com a lista acima como correções milimétricas, caneta no ritmo da fala, gráfico por cursor, 13 portões + 3 novos (origens e arestas em cruzamento; nenhum rótulo sobre curva; cor de grandeza por curva).
3. Avaliação do preview v2 → narração v1.1 refinada (Gemini/GPT filtrados, base minha) → HANDOFF FINAL (correções + voz + 1080p + entrega).

**Liberdade de acabamento (Claude Code):** pode refinar acabamento dentro de física, retícula, paleta e gatilhos travados (sombras de contato discretas, espessura de linha, tipografia dos rótulos), sem efeito novo.
