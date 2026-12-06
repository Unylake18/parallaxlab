# Proposta v1.1 · Física II 2.1-T2 · Energia, fase e superposição de MHS
**yt_0074 · FÍSICA II · EP. 02** (números provisórios, combinados com a thread do 2.1-T3, que fica com yt_0075 · EP. 03) · Atlas F2-2.1-T2 · teoria · conteúdo completo · 2026-11-29

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: `pautas/fisica2_21t1/fisica2_21t1_massa_mola_equacao_mhs_proposta_v1_2.md` (EP. 01). Fundo 43 "fio de luz" parado, retícula 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, aparato à esquerda e conta à direita, paleta da §2 do padrão, superposição na família laranja (decisão A).

Base (ver §1.1, cobertura seção a seção):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 3 (O oscilador harmônico)** (conferido no PDF): §3.1 (poço e pequenas oscilações), §3.2(c)–(e) (fase, condições iniciais, energia), §3.4 (MHS e MCU) e §3.5(a)–(d) (superposição: mesma direção e frequência, batimentos, perpendiculares, Lissajous). Rigor e sequência.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13 (Movimento periódico)** (conferido no PDF): §13.2 (círculo de referência, fasor, A e φ a partir de x₀ e v₀; Exemplo 13.3) e §13.3 (energia; Exemplo 13.4). §16.7 (batimentos) como apoio. O cap. 13 do Sears não tem superposição nem Lissajous: esse bloco é todo Moysés.
- Livros só na descrição do YouTube, nunca na tela nem na fala.

Pacote:
- este arquivo: decisões, cobertura dos livros, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação e pontos para o Kaio;
- `verificacao/verifica_21t2.py` + `saida.txt`: sympy, **77/77 OK**.

Fase: proposta (questão → solução → verificação → roteiro → storyboard → ficha). Sem handoff, sem quadros-alvo, sem voz, sem render.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia única | **"Todo MHS é a sombra de um ponteiro que gira."** O tamanho do ponteiro guarda a energia, o ângulo do ponteiro é a fase, e somar MHS é somar ponteiros. Os seis pontos do Atlas (energia, fase, interpretação geométrica, projeção do MCU, pequenas oscilações, superposição) saem dessa imagem |
| Escopo (Atlas, 6 pontos) | **Energia:** U = ½kx² pela integral do trabalho, E = K + U = ½kA² constante, dE/dt = 0 a partir da equação, gráfico de energia com pontos de retorno, v(x), K e U trocando com frequência 2ω e média E/2. **Fase:** caso geral x₀, v₀ → A (pela energia) e φ (pelos sinais, com a armadilha do arco-tangente). **Interpretação geométrica:** plano de fase (x, v/ω) = círculo de raio A, raio² ∝ energia. **Projeção do MCU:** círculo de referência com posição, velocidade e aceleração projetadas (paga o gancho do EP. 01) e a hélice do tempo em 3D. **Pequenas oscilações:** só a ideia geral (a mola real só obedece Hooke em deformação pequena; amplitude pequena ⇒ parábola ⇒ MHS). **Superposição:** linearidade; mesma direção e mesma frequência pela soma de fasores (lei dos cossenos); frequências próximas = batimentos; direções perpendiculares = elipse com a defasagem; MCU como soma de dois MHS; Lissajous com razões de frequência e o harmonógrafo em 3D |
| Divisão com o 2.1-T3 (combinada por mensagem em 2026-11-29) | **Nenhum pêndulo como exemplo de energia ou período aqui.** O harmonógrafo aparece só como máquina de Lissajous (sem L, g nem T = 2π√(L/g)). Sem sen téta ≈ téta. O "todo mínimo de U(x) é uma parábola" é do 2.1-T4: aqui no máximo uma frase sem conta. O pêndulo cônico (reserva do padrão) fica como opção do Kaio (§9), não entra na v1. Exemplos reservados ao T3, que não uso: relógio de pêndulo, Foucault, régua pendurada, balanço, Cavendish |
| Retomada (não é estreia) | Sem trailer. **H1 gancho curto** (a roda e o bloco andando juntos, a cena que fechou o EP. 01, e um traço desenhando uma figura) → **A1** bem-vindos + título + `NESTE VÍDEO` + uma frase de retomada de conteúdo ("você já sabe que uma força que puxa de volta na proporção do afastamento dá x = A cos(ωt + φ)"), sem dizer "no vídeo anterior" (regra de não citar vídeo como existente) |
| Ponte ensino médio → superior (padrão §3) | **Passo 1:** R1, cartão `COMO VOCÊ VIU NO ENSINO MÉDIO` com `E_c = mv²/2`, `E_el = kx²/2`, `E_m = kA²/2 = constante` e `MHS = PROJEÇÃO DO MCU` (as quatro fórmulas como o EM escreve). **Passo 2:** o cartão volta no canto e ganha ✓ turquesa no B1-1 (kx²/2 pela integral), no B1-2 (E = ½kA²) e no B2-3 (projeção do MCU deduzida, com velocidade e aceleração). **Passo 3:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B1-3 (conservação sai da equação), B1-5 (K e U oscilam com 2ω), B2-2 (fase pelo quadrante), B2-5 (plano de fase) e B3-2 (lei dos cossenos dos fasores) |
| Pergunta do hook | Por que a sombra de um pino girando acompanha o bloco na mola **exatamente**, e o que um ponteiro girando tem a ver com a energia e com os desenhos que dois vaivéns fazem juntos? Paga no B2-3 (sombra), B2-5 (energia = tamanho do círculo) e B3-6 (desenho) |
| Hipóteses | as do EP. 01: mesa sem atrito, mola ideal, 1D, x a partir do equilíbrio positivo à direita. Superposição: cada MHS é solução da mesma equação linear; nas direções perpendiculares, dois MHS independentes em x e em y (no harmonógrafo, o atrito que faz a figura encolher é estético e não entra em conta) |
| Números (bancada do EP. 01) | k = 200 N/m, m = 0,50 kg ⇒ ω = 20 rad/s; A = 2,0 cm ⇒ E = 0,040 J, v_max = 0,40 m/s (bate com o EP. 01). Caso geral (Exemplo 13.3 do Sears, mesma bancada): x₀ = 1,5 cm, v₀ = +0,40 m/s ⇒ v₀/ω = 2,0 cm ⇒ A = 2,5 cm (triângulo 3-4-5), cos φ = 0,6, sen φ = −0,8 ⇒ φ ≈ −0,927 rad ≈ −53,1°. Fasores: 3 cm e 4 cm ⇒ 7, 5 e 1 cm (Δφ = 0, π/2, π). Batimento (exemplo do Moysés §3.5(b)): diapasões de 439 Hz e 441 Hz ⇒ ouve-se o lá de 440 Hz pulsando 2 vezes por segundo |
| Notação e cores (padrão §2) | x, A, x₀, y, B (amplitude em y) laranja `#D2823A`; componentes da superposição laranja-claro `#F2A65E` (x₁, A₁) e laranja-escuro `#B8692E` (x₂, A₂), resultante laranja cheio e mais grossa; v, v₀, ω, ω₁, ω₂, f, T violeta `#9C8CFF`; a verde `#3FE08B`; F azul `#5AA2FF`; k azul-gelo `#9CC7FF`; m rosa `#FF7EB6`; φ, θ = ωt + φ, Δφ, δ e o arco no círculo âmbar `#FFC24D`; **K ciano `#35D9FF`; U magenta `#EA63FF`; E branco**; números, t, d, 2π brancos; corpos aço `#7A8696` com borda na cor da grandeza. **Ponteiro (fasor):** seta laranja (seu comprimento é a amplitude), com o arco âmbar do ângulo |
| Gráficos | Eixos sobre a retícula, origem num cruzamento. x(t): 1 u no eixo t = T/4 (como no EP. 01). Energia × x: 1 u em x = 1 cm (A = 2 u), 0,8 u por 0,010 J em energia (E = 3,2 u; grade do painel pelo `papel(ax, area=...)`, ver B1-4). Plano de fase: eixos x e v/ω com a mesma escala (1 u = 1 cm), para o círculo sair redondo |
| Layout | Como no EP. 01: aparato à esquerda (x de −7,2 a −0,4 u); coluna da conta em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u); quando passar de 8 linhas, as de cima sobem e somem |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS`; linha 2 (branca): título da cena. Watermark à direita. Série pública: `FÍSICA II · EP. 02 · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS`. Sem número de módulo na tela |
| 3D (Three.js, as duas cenas aprovadas para o 2.1-T2) | **(1) Hélice do tempo (B2-4):** o ponteiro gira num plano e o ponto anda ao longo de um eixo do tempo deixando um rastro helicoidal; a câmera parte de frente (círculo) e gira até ficar de lado (cosseno); para exatamente na vista lateral no quadro da transição para o gráfico 2D do Manim. **(2) Harmonógrafo (B3-6):** mesa com dois movimentos perpendiculares e uma caneta desenhando a figura no papel; câmera de cima no fim, alinhada com o gráfico 2D. Valores, rótulos e fórmulas no Manim pelo `timeline.json` (≤ 2 px) |
| `solido_3d:` | `nenhum do arsenal Blender` (hélice e harmonógrafo são geometria nova simples em Three.js; bloco, mola, roda e gráficos são 2D no Manim) |
| Gancho do próximo (combinado com o 2.1-T3) | S2: o harmonógrafo volta; a voz: "repara: no harmonógrafo não tem mola nenhuma, quem puxa de volta é a gravidade. Será que isso ainda é movimento harmônico simples?". Tela: `COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?` e cartão `PRÓXIMO VÍDEO: PÊNDULOS`. Resposta não dita; o 2.1-T3 paga |

### 1.1 Cobertura dos livros (conferida nos PDFs em 2026-11-29, página a página)

Páginas do livro (PDF = livro + 9 no Moysés; livro + 19 no Sears). Notação dos livros que **não** vai para a tela: o Moysés usa τ para período, ν para frequência e **T para energia cinética**; aqui ficam T período, f frequência, K cinética (padrão da série). O Sears chama φ de "ângulo de fase"; o Moysés chama θ = ωt + φ de "fase" e φ de "fase inicial" (é o vocabulário usado no vídeo).

| Livro e seção (p.) | O que o livro traz | Onde entra |
|---|---|---|
| Moysés §3.1 Introdução (p. 39–40) | poço U(x), pontos de retorno, U ≈ ½kx² num entorno pequeno do mínimo (Fig. 3.1), não linearidade para desvios grandes | B1-4 (pontos de retorno), B1-7 (ideia geral). A forma geral "qualquer mínimo" e o Taylor ficam para o 2.1-T4 |
| Moysés §3.2(b) linearidade (p. 43) | soma de soluções é solução; x = a cos ωt + b sen ωt = A cos(ωt + φ) | B3-1 (linearidade) e B2-1.8 |
| Moysés §3.2(c) parâmetros (p. 44) | θ = ωt + φ é a fase, φ a fase inicial; Fig. 3.4 com φ = 0, π/4, π/2, π; **quadratura** e **oposição de fase** | B2-4 (nome "fase"), B2-6 (quadratura, oposição) |
| Moysés §3.2(d) condições iniciais (p. 44–45) | (3.2.25) x = x₀ cos ωt + (v₀/ω) sen ωt; (3.2.26) A = √(x₀² + v₀²/ω²); (3.2.27) cos φ e sen φ separados | B2-1 (inclui a linha B2-1.8), B2-2 |
| Moysés §3.2(e) energia (p. 45–46) | (3.2.28–30) E = ½mω²A², "proporcional ao quadrado da amplitude e da frequência"; médias (3.2.31–33) T̄ = Ū = E/2 com a Fig. 3.6; (3.2.34) K(x) = ½mω²(A² − x²) e a Fig. 3.7 (U e K como parábolas cruzadas); (3.2.35) v = ±ω√(A² − x²) | B1-2 (E ∝ A² e ω²), B1-4 (K(x) invertida), B1-5 (médias) |
| Moysés §3.3 (pêndulos, torção) | — | 2.1-T3 (não entra aqui, combinado) |
| Moysés §3.4 MHS e MCU (p. 56–57) | círculo de referência (Fig. 3.18), projeções de x, v, a (3.4.1–3); "o MHS é a projeção de um MCU"; y = A sen(ωt + φ) em quadratura; Fig. 3.19 (sombras de um poste num toca-discos e de um pêndulo andando juntas) | B2-3 (a roda faz o papel do toca-discos; o pêndulo da figura fica de fora, combinado com o T3) |
| Moysés §3.4 números complexos e Euler (p. 57–62) | z = A e^{i(ωt+φ)}, x = Re z, d/dt ↔ iω (velocidade adiantada de π/2) | **Não entra** (decisão, §9): rende no 2.2, onde o Moysés a usa no forçado; uma frase no B2-4 poderia citar que o ponteiro é um número complexo |
| Moysés §3.5(a) mesma direção e frequência (p. 62–63) | vetores girantes somados rigidamente (Fig. 3.28), lei dos cossenos (3.5.2), lei dos senos para β (3.5.3), x = A cos(ωt + φ₁ + β) (3.5.4) | B3-1, B3-2 (a conta é feita por componentes, que chega na mesma (3.5.2); a lei dos senos fica para o integrador) |
| Moysés §3.5(b) batimentos (p. 63–65) | periodicidade só com períodos comensuráveis (3.5.7, Fig. 3.29; √2 não é periódico); ω̄, Δω, x = 2A cos(Δω t/2) cos ω̄t (3.5.11), envoltória (Fig. 3.30); amplitudes diferentes não zeram; **diapasões de 439 e 441 Hz ⇒ lá de 440 Hz com 2 máximos por segundo**; piano | B3-3 (número do livro), B3-6 (comensurável × incomensurável) |
| Moysés §3.5(c) perpendiculares, mesma frequência (p. 65–66) | elipse (3.5.19) com a dedução; φ = 0, π retas (Fig. 3.32); φ = π/2 horário e 3π/2 anti-horário (Fig. 3.33); construção com dois círculos de referência (Fig. 3.34, φ = π/4); polarização da luz | B3-4 (construção dos dois círculos, sentidos, polarização em uma frase), B3-5 |
| Moysés §3.5(d) Lissajous (p. 66) | osciloscópio; fecham com períodos comensuráveis (Fig. 3.35, τ₂ = 2τ₁: "8" deitado e parábola); incomensuráveis preenchem o retângulo (Fig. 3.36) | B3-6 |
| Sears §13.2 círculo de referência (p. 45–47) | disco com a bola Q e a sombra P numa tela (Fig. 13.5), "fasor"; vₓ = −v_Q sen θ, aₓ = −a_Q cos θ (Fig. 13.6) | B2-3 (mesma montagem da roda; a palavra "fasor" entra na fala) |
| Sears §13.2 fase e condições iniciais (p. 48–51) | (13.13–16), Fig. 13.11 (φ = 0, π/4, π/2), Fig. 13.12 (x, v, a com φ = π/3); (13.17–19) φ = arctan(−v₀/(ωx₀)) e A = √(x₀² + v₀²/ω²); **Exemplo 13.3** (x₀ = 0,015 m, v₀ = 0,40 m/s ⇒ A = 0,025 m, φ = −0,93 rad); Estratégia 13.1 (propriedades do sistema × do movimento) | B2-1, B2-2 (os números são os do Exemplo 13.3; a armadilha do arctan, que o Sears não comenta, é o selo do B2-2; "o vinte é da bancada, a amplitude e o phi são da largada" é a Estratégia 13.1) |
| Sears §13.3 energia (p. 52–55) | (13.20–23); verificação passo a passo; Fig. 13.14 (barras de energia em −A, −A/2, 0, A/2, A); Fig. 13.15 (U parábola, E reta, K entre elas; metade e metade em ±A/√2); **Exemplo 13.4** (0,40 m/s; 8,0 m/s²; em A/2: −0,35 m/s, −4,0 m/s², U = 0,010 J, K = 0,030 J, E = 0,040 J); Teste 13.3 (dobrar E ⇒ A × √2) | B1-2, B1-4, B1-6 (números idênticos ao Exemplo 13.4) |
| Sears §13.3 Exemplo 13.5 (p. 54–55) | massa que cai sobre o bloco no centro (perde energia) × no extremo (não perde) | **Não entra** aqui (é momento + energia); vai para o 2.1-E1 |
| Sears §16.7 batimentos (p. 177–179) | f_bat = f_a − f_b pelos períodos e pela trigonometria; o ouvido sente o quadrado da amplitude, por isso 2 máximos por ciclo do envelope; audível até ~6–7 Hz; afinação de piano; "a frequência de batimento não diz qual é a mais aguda" | B3-3 (a razão do "duas vezes por volta do envelope" e a afinação). O resto é do 2.5-T2 |
| Sears cap. 13: superposição e Lissajous | não há no volume 2 | só Moysés (B3) |

Erros de impressão do Moysés que **não** vão para a tela: Fig. 3.24 (z* = a + ib; o certo é a − ib), p. 63 (θ₁ − θ₁; o certo é θ₂ − θ₁), p. 65 (sen ωt sen ω; o certo é sen ωt sen φ), dois (3.4.11), resposta do P.24 impressa como 23.

## 2. Questão e solução verificada

**Questão (o fio do vídeo).** A sombra de um pino numa roda que gira em ritmo constante anda junto com o bloco na mola. Por quê? E o que o "ponteiro" escondido atrás do MHS diz sobre a energia, sobre a fase e sobre o que acontece quando dois MHS se somam?

**Solução.**

1. **Energia potencial da mola.** O trabalho da mola de 0 a x é `W = ∫₀ˣ (−k s) ds = −½kx²`; `U(x) = −W = ½kx²` (U = 0 no equilíbrio). ✔
2. **Energia cinética e total.** `K = ½mv²`. Com `x = A cos(ωt + φ)` e `v = −Aω sen(ωt + φ)`: `K = ½mA²ω² sen²(ωt + φ)`; como `mω² = k`, `K = ½kA² sen²(ωt + φ)`. `U = ½kA² cos²(ωt + φ)`. `E = K + U = ½kA² (sen² + cos²) = ½kA²`, constante. ✔
3. **Conservação a partir da equação (sem a solução).** `E = ½mv² + ½kx²` ⇒ `dE/dt = m v (dv/dt) + k x (dx/dt) = v (m a + k x) = 0`, porque `m a = −k x`. ✔
4. **Gráfico de energia.** U(x) parábola; E reta horizontal; K = E − U é a distância vertical. Pontos de retorno onde K = 0: `x = ±A`. Velocidade em função da posição: `½mv² = ½kA² − ½kx²` ⇒ `v = ±ω √(A² − x²)`. ✔
5. **K e U trocam com o dobro da frequência.** `sen² θ = (1 − cos 2θ)/2`, `cos² θ = (1 + cos 2θ)/2` ⇒ `K = (E/2)(1 − cos 2θ)`, `U = (E/2)(1 + cos 2θ)`: as duas oscilam com 2ω (duas trocas por período) e a média de cada uma num período é E/2. ✔
6. **Números da bancada.** k = 200 N/m, m = 0,50 kg, A = 0,020 m: `E = ½·200·0,020² = 100·0,000400 = 0,040 J`. `v_max = √(2E/m) = √(0,080/0,50) = √0,16 = 0,40 m/s` (= Aω, bate com o EP. 01). Em `x = A/2 = 0,010 m`: `U = ½·200·0,010² = 0,010 J = E/4`; `K = 0,040 − 0,010 = 0,030 J`; `v = √(2·0,030/0,50) = √0,12 ≈ 0,35 m/s` (= (√3/2) v_max). K = U em `x = A/√2 ≈ 1,41 cm` (não na metade!). ✔
7. **Pequenas oscilações (ideia geral).** Hooke é a aproximação de deformação pequena; para deformação grande a mola real endurece ou deforma de vez e U(x) deixa de ser parábola. Com amplitude pequena, a parte do U(x) que o bloco visita é parábola ⇒ MHS. (Sem conta; o "qualquer mínimo de U visto de perto" é do 2.1-T4.)
8. **Caso geral x₀, v₀ → A.** Energia na largada = energia no extremo: `½kx₀² + ½mv₀² = ½kA²`; dividindo por ½k e usando `m/k = 1/ω²`: `A² = x₀² + v₀²/ω²`. Números (Sears, Exemplo 13.3): `x₀ = 0,015 m`, `v₀ = 0,40 m/s`, `v₀/ω = 0,40/20 = 0,020 m`; `A² = 0,000225 + 0,000400 = 0,000625` ⇒ `A = 0,025 m`. Conferência: `½kx₀² = 0,0225 J`, `½mv₀² = 0,0400 J`, soma `0,0625 J = ½·200·0,025²`. ✔ Com x₀ e v₀ não nulos, A > x₀ (o bloco passa além da largada). Forma equivalente do Moysés (3.2.25): `x(t) = x₀ cos ωt + (v₀/ω) sen ωt`, cujos coeficientes são exatamente os catetos do triângulo. ✔
9. **Fase.** `x(0) = A cos φ = x₀` ⇒ `cos φ = 0,015/0,025 = 0,6`; `v(0) = −Aω sen φ = v₀` ⇒ `sen φ = −v₀/(Aω) = −0,020/0,025 = −0,8`. Cosseno positivo e seno negativo ⇒ quarto quadrante ⇒ `φ ≈ −0,927 rad ≈ −53,1°`. `tan φ = −v₀/(ωx₀) = −4/3`; a armadilha: a calculadora devolve −53,1°, mas a tangente também é −4/3 em 126,9°, que daria x₀ < 0. O sinal de x₀ e v₀ decide. ✔ `x(t) = 0,025 cos(20t − 0,927)` reproduz x₀ e v₀ (resultado do Sears: −0,93 rad). ✔ O Moysés (3.2.27) dá cos φ e sen φ separados justamente para evitar essa ambiguidade; o Sears (13.18) dá só o arctan.
10. **Círculo de referência.** Ponto Q em MCU, raio A, ângulo `θ = ωt + φ`: `Q = (A cos θ, A sen θ)`. Projeção no eixo x: `A cos(ωt + φ) = x`. ✔ Velocidade de Q: tangente, módulo ωA; projeção: `−ωA sen(ωt + φ) = v`. ✔ Aceleração de Q: centrípeta, `a_Q = −ω² Q`, módulo ω²A; projeção `−ω²A cos(ωt + φ) = −ω² x = a`. ✔ A sombra do pino do EP. 01 é a projeção com φ = 0: `R cos ωt`. ✔ **Fase = ângulo do ponteiro no instante zero; ωt + φ = ângulo em qualquer instante.**
11. **Plano de fase.** `x = A cos θ`, `v/ω = −A sen θ` ⇒ `x² + (v/ω)² = A²`: círculo de raio A, percorrido no sentido horário. O ponto `(x, −v/ω)` é o próprio Q. `E = ½k[x² + (v/ω)²]`: o quadrado do raio é a energia (vezes 2/k). No plano (x, v) comum é uma elipse de semieixos A e ωA. ✔
12. **Diferença de fase.** Dois MHS de mesma ω com fases φ₁ e φ₂: dois ponteiros girando juntos com ângulo fixo `Δφ = φ₂ − φ₁` entre eles. Δφ = 0: em fase; Δφ = +π/2: x₂ adiantado de T/4 (quadratura); Δφ = π: oposição, x₂ = −x₁. ✔
13. **Linearidade.** Se x₁ e x₂ resolvem `x'' = −ω² x`, x₁ + x₂ também resolve. ✔
14. **Mesma direção, mesma frequência.** `x₁ + x₂ = A₁ cos(ωt + φ₁) + A₂ cos(ωt + φ₂)`. Abrindo o cosseno da soma: `= (A₁ cos φ₁ + A₂ cos φ₂) cos ωt − (A₁ sen φ₁ + A₂ sen φ₂) sen ωt = X cos ωt − Y sen ωt`, com X e Y as componentes da soma dos ponteiros. Comparando com `A cos(ωt + φ) = A cos φ cos ωt − A sen φ sen ωt`: `A cos φ = X`, `A sen φ = Y` ⇒ `A² = X² + Y²`, `tan φ = Y/X`. Expandindo: `A² = A₁² + A₂² + 2A₁A₂ (cos φ₁ cos φ₂ + sen φ₁ sen φ₂) = A₁² + A₂² + 2A₁A₂ cos(φ₂ − φ₁)` (lei dos cossenos do paralelogramo). ✔ Números: 3 cm e 4 cm ⇒ Δφ = 0: `√(9 + 16 + 24) = √49 = 7 cm`; Δφ = π/2: `√25 = 5 cm`, fase da resultante 53,1° à frente da primeira (tan = 4/3); Δφ = π: `√1 = 1 cm`. ✔ A resultante é MHS com o mesmo ω. ✔
15. **Batimentos.** `A cos ω₁t + A cos ω₂t = 2A cos((ω₁ − ω₂)t/2) cos((ω₁ + ω₂)t/2)` (soma em produto). Para ω₁ ≈ ω₂: oscilação rápida na média `(ω₁ + ω₂)/2` com amplitude lenta `2A cos(Δω t/2)`. O volume (o módulo do envelope) pulsa com frequência `f_bat = |f₁ − f₂|` (o envelope tem frequência Δf/2, mas o módulo bate duas vezes por ciclo). 439 Hz + 441 Hz: o lá de 440 Hz pulsando 2 vezes por segundo (Moysés; a intensidade ∝ |a(t)|² passa por um máximo 2 vezes por segundo). Ponteiros: um gira um pouco mais rápido e "ultrapassa" o outro a cada 1/Δf. ✔ Amplitudes diferentes (3 e 4): o volume vai de 1 a 7. ✔
16. **Direções perpendiculares, mesma frequência.** `x = A cos ωt`, `y = B cos(ωt + δ)`. `x/A = cos ωt`; `y/B = cos ωt cos δ − sen ωt sen δ` ⇒ `y/B − (x/A) cos δ = −sen ωt sen δ`; elevando ao quadrado e usando `sen² ωt = 1 − x²/A²`: `x²/A² + y²/B² − 2xy cos δ/(AB) = sen² δ`, uma elipse. δ = 0: reta `y = (B/A)x`; δ = π: reta `y = −(B/A)x`; δ = π/2: elipse nos eixos `x²/A² + y²/B² = 1`. A = B e δ = −π/2: `x² + y² = A²` percorrido no sentido anti-horário: **o MCU é a soma de dois MHS perpendiculares em quadratura** (a volta do círculo de referência). δ = +π/2: sentido horário. ✔
17. **Lissajous.** `x = A cos(ω₁t)`, `y = B cos(ω₂t + δ)`. A figura fecha se ω₁/ω₂ é racional; a razão aparece contando toques nas bordas (1:2 ⇒ 2 toques no topo para 1 na lateral). 1:2 com δ = 0: `y = B(2x²/A² − 1)`, parábola. 3:2 fecha em 2π. Razão irracional (1 : √2) nunca fecha e vai preenchendo o retângulo. ✔ No osciloscópio, é assim que se compara uma frequência desconhecida com uma conhecida.

## 3. O fio do vídeo (24 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho: a roda e o bloco juntos; um traço desenha uma figura. "Coincidência?" | 111 | 0:37 |
| A1 | bem-vindos, EP. 02, título, NESTE VÍDEO, retomada em uma frase | 115 | 0:38 |
| R1 | ponte, passo 1: energia da mola, energia constante, projeção do MCU | 146 | 0:49 |
| B1-1 | U = ½kx² pela integral do trabalho (✓) | 199 | 1:06 |
| B1-2 | E = K + U = ½kA², constante (✓) | 245 | 1:22 |
| B1-3 | o EM não mostra: dE/dt = 0 sai da própria equação | 194 | 1:05 |
| B1-4 | gráfico de energia, pontos de retorno, v(x) | 192 | 1:04 |
| B1-5 | o EM não mostra: K e U trocam com 2ω, média E/2 | 164 | 0:55 |
| B1-6 | números: 0,040 J, 0,40 m/s, metade do caminho | 200 | 1:07 |
| B1-7 | pequenas oscilações: por que "pequenas" | 99 | 0:33 |
| B2-1 | caso geral: A a partir de x₀ e v₀ (2,5 cm) | 263 | 1:28 |
| B2-2 | o EM não mostra: φ pelo quadrante (−53,1°) | 220 | 1:13 |
| B2-3 | o círculo de referência: x, v e a projetados (✓, paga a roda) | 248 | 1:23 |
| B2-4 | hélice do tempo (3D): o círculo e o cosseno são a mesma curva | 114 | 0:38 |
| B2-5 | o EM não mostra: plano de fase, o raio é a energia | 203 | 1:08 |
| B2-6 | diferença de fase: em fase, quadratura, oposição | 123 | 0:41 |
| B3-1 | superposição: linearidade e a soma de ponteiros | 139 | 0:46 |
| B3-2 | o EM não mostra: a lei dos cossenos dos fasores (7, 5, 1 cm) | 211 | 1:10 |
| B3-3 | frequências próximas: batimentos (439 e 441 Hz) | 200 | 1:07 |
| B3-4 | direções perpendiculares: a elipse e o δ | 204 | 1:08 |
| B3-5 | o MCU é a soma de dois MHS | 83 | 0:28 |
| B3-6 | Lissajous e o harmonógrafo (3D) | 163 | 0:54 |
| S1 | síntese | 73 | 0:24 |
| S2 | CTA + gancho dos pêndulos | 71 | 0:24 |
| **Total** | | **3.980** | **≈ 22:07** |

(Contagem por script na fala do §5, sem as tags, a 3 palavras/s; 116 gatilhos, intervalos entre gatilhos em 5–40 palavras.)

## 4. Definição ↔ figura

| # | Definição ou resultado formal | Figura própria | Âncora |
|---|---|---|---|
| D1 | `U = ½kx²` | gráfico F × x da mola (reta −kx) com a área do triângulo hachurada em magenta de 0 a x; a área vira o número U | B1-1 |
| D2 | `E = K + U = ½kA²` | barra de energia vertical ao lado do bloco: trecho ciano (K) em baixo e magenta (U) em cima, altura total fixa e branca, as cores trocando enquanto o bloco oscila | B1-2 |
| D3 | pontos de retorno e v(x) | gráfico de energia: parábola magenta U(x), reta branca E, o vão ciano K entre elas num x marcado; o bloco em cima anda sincronizado com um cursor | B1-4 |
| D4 | K e U com 2ω | K(t) ciano e U(t) magenta no mesmo eixo de tempo, abaixo de x(t); a linha E/2 tracejada | B1-5 |
| D5 | A e φ a partir de x₀, v₀ | triângulo retângulo de catetos x₀ = 1,5 e v₀/ω = 2,0 (laranja) e hipotenusa A = 2,5; o ângulo φ âmbar no vértice, abaixo do eixo | B2-1, B2-2 |
| D6 | círculo de referência | roda de raio A com o ponteiro laranja e o arco âmbar θ; a sombra no eixo horizontal anda com o bloco; setas v_Q (violeta, tangente) e a_Q (verde, para o centro) e as projeções delas | B2-3 |
| D7 | MHS = MCU visto de lado | hélice do tempo em Three.js, câmera de frente → de lado | B2-4 |
| D8 | plano de fase | eixos x (laranja) e v/ω (violeta) com a mesma escala; círculo de raio A; um segundo círculo maior para energia maior | B2-5 |
| D9 | soma de MHS de mesma frequência | dois ponteiros (laranja-claro e laranja-escuro) somados ponta com cauda, a resultante laranja cheio girando junto como um paralelogramo rígido; as três curvas x₁, x₂ e x embaixo | B3-1, B3-2 |
| D10 | batimento | as duas curvas de 439 e 441 Hz desenhadas em tempo esticado, a soma com o envelope tracejado laranja-escuro | B3-3 |
| D11 | elipse dos perpendiculares | plano x–y com o ponto desenhando a figura para δ = 0, π/4, π/2, 3π/4, π | B3-4 |
| D12 | Lissajous | grade 3 × 3 de figuras (1:1, 1:2, 2:3 com três δ); depois o harmonógrafo em 3D | B3-6 |

## 5. Storyboard âncora por âncora

Formato do EP. 01: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; linhas `[ensina]` (a voz explica) ou `[mecânica]` (a voz diz a ação e o resultado). Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Coordenadas em u do Manim (1 u = 120 px, origem no centro).

**Aparato padrão (igual ao EP. 01):** parede aço em x = −6,8 (y de 0,4 a 2,2); piso fino em y = 0,4; bloco 1 × 1 u, preenchimento `#2A3442`, borda rosa, `m` rosa; equilíbrio em x = −3,5 (tracejado branco, `x = 0`); mola em zigue-zague, `k` azul-gelo; amplitude na tela 1 u = 2 cm.

Fala: sempre o nome da grandeza ("a amplitude", "a energia potencial", "a velocidade"), nunca a letra `A` ou `a` soltas; ω "ômega", φ "phi", δ "delta", θ "téta"; K "a energia cinética", U "a energia potencial", E "a energia total" (nunca as letras soltas). Tags só `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[happy]` (A1, S2), `[excited]` (H1) e `[short pause]`.

---

### H1 · a roda, o bloco e o desenho (gancho)
**Tela:** abre direto, sem cabeçalho: à esquerda a roda vertical (aro aço, raio 1,2 u, centro (−4,6, 1,2)) com o pino âmbar girando em ritmo constante; luz de cima (traços verticais apagados) e a sombra do pino num trilho em y = −0,4. À direita da roda, a bancada pequena (escala 0,6) com o bloco. Sombra e bloco andam juntos; uma linha vertical branca fina liga os dois em cada instante. No segundo gatilho, a tela divide: à direita surge um papel (retângulo claro apagado, 4 × 4 u, centro (3,8, 0,2)) e um traço laranja começa a desenhar uma figura de Lissajous 2:3 sozinho. Texto `COINCIDÊNCIA?` no terceiro gatilho.
**Coluna:** nenhuma.
**Fala:**
[excited] Olha essa cena. Uma roda girando sempre no mesmo ritmo, uma lâmpada lá em cima, e **a sombra do pino indo e voltando no chão.** Do lado, o nosso bloco na mola. Eles não se tocam, não estão ligados por nada, e mesmo assim andam juntinhos, o tempo todo, sem errar um milímetro.
[curious] E tem mais. **Junta dois vaivéns desses, um de lado e outro de frente**, e eles começam a desenhar sozinhos, figuras que parecem feitas à mão. [short pause]
[curious] Um círculo que imita uma mola, e duas molas que desenham. **Coincidência?** Não é. Por trás de todo movimento harmônico simples tem um círculo escondido, e hoje a gente vai achar ele.

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 02` (pequeno, turquesa) sobre `ENERGIA, FASE E SUPERPOSIÇÃO DE MHS` e `NESTE VÍDEO: O CÍRCULO POR TRÁS DO MHS`. Na retomada, a linha `a = −ω² x  ⇒  x = A cos(ωt + φ)` aparece embaixo, nas cores das grandezas. Some em ~3 s; o cabeçalho encolhe para o canto.
**Fala:**
[happy] Fala, pessoal! Bem-vindos ao Parallax Lab, e bem-vindos a mais um episódio da nossa Física Dois.
[thoughtful] Hoje é **energia, fase e superposição de MHS**, ou seja, o círculo que está por trás de todo movimento harmônico simples.
[thoughtful] Você já sabe o ponto de partida: **quando uma força puxa de volta na proporção do afastamento, a aceleração é menos ômega ao quadrado vezes a posição, e a posição é a amplitude vezes o cosseno de ômega t mais phi.** Até aqui, a amplitude e o phi eram só dois números que a largada escolhe. Hoje cada um deles ganha um desenho: a amplitude vira o tamanho de um círculo, e o phi vira um ângulo. Bora?

---

### R1 · como você viu no ensino médio (ponte, passo 1)
**Tela:** cartão no centro com o selo `ENSINO MÉDIO` (borda cinza GEO) e o título `COMO VOCÊ VIU NO ENSINO MÉDIO`. Quatro linhas, uma por gatilho, nas cores das grandezas (E_c ciano, E_el magenta, E_m branco): `E_c = m v²/2`, `E_el = k x²/2`, `E_m = k A²/2 = CONSTANTE`, `MHS = PROJEÇÃO DO MCU`. No último gatilho, o selo `ENSINO SUPERIOR` (borda turquesa) entra com `DE ONDE ISSO VEM?`; o cartão encolhe para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1 (volta no B1-1, B1-2 e B2-3 para ganhar o ✓).
**Coluna (dentro do cartão):**
- R.1 `E_c = m v²/2` [ensina]
- R.2 `E_el = k x²/2` [ensina]
- R.3 `E_m = k A²/2 = CONSTANTE` [ensina]
- R.4 `MHS = PROJEÇÃO DO MCU` [ensina]
- R.5 `DE ONDE ISSO VEM?` (selo ENSINO SUPERIOR) [ensina]

**Fala:**
[thoughtful] No ensino médio, a energia do sistema massa–mola vem em três peças. **A energia cinética, massa vezes velocidade ao quadrado sobre dois.**
[thoughtful] Depois vem a que mora dentro da mola: **a energia elástica, a constante da mola vezes a deformação ao quadrado sobre dois.**
[thoughtful] E a regra de ouro: sem atrito, **a energia mecânica fica constante, e vale a constante da mola vezes a amplitude ao quadrado sobre dois.** Muita questão de vestibular se resolve só com isso.
[thoughtful] E às vezes aparece uma frase meio misteriosa no fim do capítulo: **o MHS é a projeção de um movimento circular uniforme.**
[curious] Tudo verdade. Só que lá ninguém mostra de onde sai esse meio no quadrado, nem por que a energia não muda, nem por que logo um círculo. **Hoje a gente vai deduzir as quatro**, e de quebra descobrir o que acontece quando dois MHS se somam.

---

### B1-1 · a energia guardada na mola
**Tela:** aparato padrão em cima. Embaixo à esquerda, eixos F × x sobre a retícula (origem no cruzamento (−4,0, −1,0), x de 0 a 2 u, F de −2 a 0 u: o eixo F desce até y = −3,0 u, acima da zona livre), reta F = −kx azul descendo. O bloco é puxado devagar até x = 1,5 u; a área do triângulo entre a reta e o eixo, de 0 até x, se pinta em magenta e ganha o rótulo `U`. **Ponte (passo 2):** no gatilho da B1-1.5, o cartão volta pequeno com `E_el = k x²/2` e ganha ✓ turquesa.
**Coluna:**
- B1-1.1 `W_mola = ∫₀ˣ F ds` (2,5) [ensina]
- B1-1.2 `W_mola = ∫₀ˣ (−k s) ds` (F voa da reta) (1,75) [mecânica]
- B1-1.3 `W_mola = −k [s²/2]₀ˣ = −k (x²/2 − 0)` (1,0) [mecânica]
- B1-1.4 `U = −W_mola` (0,25) [ensina]
- B1-1.5 moldura: `U = ½ k x²` (−0,5) [mecânica]
- B1-1.6 `U = ÁREA DO TRIÂNGULO: ½ · x · k x` (−1,25) [ensina]

**Fala:**
[thoughtful] Para esticar a mola a gente tem que trabalhar contra ela, e esse trabalho fica guardado. Para medir, **o trabalho da mola é a integral da força ao longo do caminho.**
[thoughtful] Dentro da integral entra a lei de Hooke: **a força é menos a constante da mola vezes a posição**; aqui, dentro da integral, a posição ganha outro nome, a variável de integração, só para não misturar com o ponto final.
[thoughtful] **A primitiva é a variável ao quadrado sobre dois**; no limite de cima, a posição ao quadrado sobre dois, no de baixo, zero. O trabalho da mola sai negativo: enquanto você estica, ela puxa contra.
[thoughtful] E a energia potencial é exatamente o que a mola deixou de fazer: **ela é menos o trabalho da mola.** O que você pôs, ela guarda.
[calm, satisfied] **Meio da constante da mola vezes a posição ao quadrado.** É a fórmula do ensino médio, agora com origem.
[thoughtful] E dá para ver o meio sem integral nenhuma: no gráfico, a força cresce em linha reta do zero até a constante da mola vezes a posição, então **a energia guardada é a área desse triângulo**, base vezes altura sobre dois. O meio é a metade do triângulo.

---

### B1-2 · a energia total não muda
**Tela:** à esquerda, o bloco oscilando; ao lado dele (x = −0,9), a barra de energia vertical: altura total fixa (2,4 u, contorno branco), o trecho de baixo ciano (K) e o de cima magenta (U), a divisa subindo e descendo com o bloco. **Ponte (passo 2):** no gatilho da B1-2.7, o cartão volta com `E_m = k A²/2` e ganha ✓.
**Coluna:**
- B1-2.1 `E = K + U = ½ m v² + ½ k x²` (2,5) [ensina]
- B1-2.2 `x = A cos(ωt + φ),  v = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B1-2.3 `K = ½ m A² ω² sen²(ωt + φ)` (1,0) [mecânica]
- B1-2.4 `m ω² = k  ⇒  K = ½ k A² sen²(ωt + φ)` (0,25) [ensina]
- B1-2.5 `U = ½ k A² cos²(ωt + φ)` (−0,5) [mecânica]
- B1-2.6 `E = ½ k A² (sen² + cos²)` (glyph map: ½kA² em evidência) (−1,25) [mecânica]
- B1-2.7 moldura: `E = ½ k A²` (−2,0) [ensina]

**Fala:**
[thoughtful] **A energia total é a cinética mais a potencial**: meio da massa vezes a velocidade ao quadrado, mais meio da constante da mola vezes a posição ao quadrado.
[thoughtful] Agora a gente põe o movimento que já conhece: **a posição é o cosseno, e a velocidade é a derivada dele**, menos a amplitude vezes ômega vezes o seno.
[thoughtful] **Na cinética entra a velocidade ao quadrado**: o menos some no quadrado, e sobra amplitude ao quadrado, ômega ao quadrado e seno ao quadrado.
[thoughtful] Aqui vem o truque: **massa vezes ômega ao quadrado é a própria constante da mola**, porque ômega ao quadrado é a constante da mola sobre a massa. Assim a cinética fica com a mesma cara da potencial.
[thoughtful] **Na potencial entra a posição ao quadrado**: meio da constante da mola vezes a amplitude ao quadrado, vezes o cosseno ao quadrado.
[thoughtful] Somando, **o meio da constante vezes a amplitude ao quadrado vai para a frente, em evidência**, e dentro fica seno ao quadrado mais cosseno ao quadrado.
[calm, satisfied] E isso dá um, em qualquer instante. **A energia total é meio da constante da mola vezes a amplitude ao quadrado**, e não depende do tempo. Repara na barra: a cor troca o tempo inteiro, mas a altura não muda um pixel. E como a constante da mola é a massa vezes ômega ao quadrado, a energia cresce com o quadrado da amplitude e com o quadrado da frequência: dobra a amplitude, e a energia fica quatro vezes maior.

---

### B1-3 · a conservação sai da própria equação (o que o ensino médio não mostra)
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no topo da coluna. A barra de energia fica parada ao lado. Nenhum gráfico.
**Coluna:**
- B1-3.1 `dE/dt = d/dt (½ m v² + ½ k x²)` (2,5) [ensina]
- B1-3.2 `= m v (dv/dt) + k x (dx/dt)` (1,75) [mecânica]
- B1-3.3 `= m v a + k x v` (1,0) [mecânica]
- B1-3.4 `= v (m a + k x)` (glyph map: v em evidência) (0,25) [mecânica]
- B1-3.5 `m a = −k x  ⇒  m a + k x = 0` (−0,5) [ensina]
- B1-3.6 moldura: `dE/dt = 0` (−1,25) [ensina]

**Fala:**
[thoughtful] Teve um pequeno roubo na conta anterior: eu usei a solução pronta. Dá para provar a conservação sem saber a solução. **A gente deriva a energia total no tempo.**
[thoughtful] Cada parcela é um quadrado, então entra a **regra da cadeia em cada pedaço**: o quadrado desce como dois, cancela o meio, e sobra vezes a derivada de dentro.
[thoughtful] Só que a derivada da velocidade é a aceleração, e a derivada da posição é a velocidade, então **fica massa vezes velocidade vezes aceleração, mais a constante da mola vezes posição vezes velocidade.**
[thoughtful] As duas parcelas têm a velocidade, então **ela vai para fora, em evidência.**
[thoughtful, emphatic] E o que sobrou dentro é a própria lei de Newton do sistema: **massa vezes aceleração é menos a constante da mola vezes a posição, então essa soma é zero.**
[calm, satisfied] E velocidade vezes zero é zero: **a derivada da energia é zero**: ela não muda, em nenhum movimento que obedeça a essa equação. A conservação não é uma regra a mais para decorar; ela já estava escondida dentro da lei de Hooke. Essa é a cara da física de faculdade: uma lei de força, e tudo o resto sai dela.

---

### B1-4 · o gráfico da energia
**Tela:** aparato em cima (bloco oscilando). Embaixo, gráfico de energia × x sobre a retícula: origem (−3,5, −3,2), eixo x de −2,5 a 2,5 u (1 u = 1 cm, A = 2 u); eixo de energia para cima com 0,8 u por 0,010 J (E = 0,040 J em y = 0,0, topo do gráfico). O aparato sobe para y ≥ 0,6. (Exceção à regra "1 u por unidade": a escala vertical de 0,8 u não cai na retícula; o Manim desenha a grade do painel com `papel(ax, area=...)` em #1A4A58, como manda o padrão §1.) Parábola U(x) magenta; reta E branca; no x do bloco, um segmento vertical: magenta do eixo até a parábola (U) e ciano da parábola até a reta (K). Nos cruzamentos parábola × reta, marcas `−A` e `+A` e a etiqueta `PONTOS DE RETORNO`. No gatilho da B1-4.2, a cinética K(x) aparece também como parábola invertida ciano (entre −A e A), cruzando a de U na altura E/2 em x = ±A/√2.
**Coluna:**
- B1-4.1 `U(x) = ½ k x²:  PARÁBOLA` (2,5) [ensina]
- B1-4.2 `K = E − U` (1,75) [ensina]
- B1-4.3 `K = 0  ⇒  ½ k x² = ½ k A²  ⇒  x = ±A` (1,0) [mecânica]
- B1-4.4 `½ m v² = ½ k A² − ½ k x²` (0,25) [mecânica]
- B1-4.5 `v² = (k/m)(A² − x²) = ω² (A² − x²)` (−0,5) [mecânica]
- B1-4.6 moldura: `v = ± ω √(A² − x²)` (−1,25) [ensina]

**Fala:**
[thoughtful] Agora o retrato que mais resolve problema neste assunto: o gráfico da energia contra a posição. **A potencial é uma parábola**, um vale com o fundo no equilíbrio.
[thoughtful] A energia total é uma reta horizontal, porque não muda. E em cada posição, **a cinética é o que falta da parábola até a reta.** Pensa numa bolinha rolando dentro desse vale: no fundo ela está mais rápida, e vai freando conforme sobe as paredes.
[thoughtful] Onde a reta encosta na parábola, a cinética acabou. **A potencial igual à total dá a posição igual a mais ou menos a amplitude**: são os pontos de retorno, onde o bloco para e volta.
[thoughtful] E o gráfico dá a velocidade em qualquer lugar, sem tempo nenhum: **a cinética é a total menos a potencial.**
[thoughtful] Agora é isolar a velocidade: **divide tudo pela metade da massa**, e a constante da mola sobre a massa que aparece é o ômega ao quadrado de sempre.
[calm, satisfied] **A velocidade é ômega vezes a raiz de amplitude ao quadrado menos posição ao quadrado**, com o sinal dizendo para que lado ela vai. No centro, ômega vezes a amplitude, a velocidade máxima; nas pontas, zero.

---

### B1-5 · cinética e potencial trocam duas vezes por período (o que o ensino médio não mostra)
**Tela:** selo no topo da coluna. À esquerda, embaixo do aparato, três gráficos empilhados no mesmo eixo t (1 u = T/4): x(t) laranja (eixo em y = −0,8), K(t) ciano e U(t) magenta juntos (eixo em y = −3,2, picos 1,6 u), linha tracejada branca em E/2. Um cursor vertical anda; os pontos em que K = U ganham marquinhas.
**Coluna:**
- B1-5.1 `sen² θ = (1 − cos 2θ)/2,  cos² θ = (1 + cos 2θ)/2` (2,5) [ensina]
- B1-5.2 `K = (E/2)(1 − cos 2θ)` (1,75) [mecânica]
- B1-5.3 `U = (E/2)(1 + cos 2θ)` (1,0) [mecânica]
- B1-5.4 `2θ = 2ωt + 2φ:  FREQUÊNCIA 2ω` (0,25) [ensina]
- B1-5.5 `MÉDIA: K̄ = Ū = E/2` (−0,5) [ensina]

**Fala:**
[thoughtful] E tem um detalhe que o gráfico do tempo mostra e quase ninguém repara. **Seno ao quadrado e cosseno ao quadrado se escrevem com o cosseno do ângulo dobrado.** São as fórmulas do arco duplo que vocês viram na trigonometria.
[thoughtful] **A cinética vira metade da energia vezes um menos o cosseno de dois téta**, ou seja, ela sobe e desce entre zero e o total.
[thoughtful] E a potencial faz o contrário: **metade da energia vezes um mais o cosseno de dois téta.**
[thoughtful, emphatic] Olha o dois ali dentro: **a energia oscila com o dobro da frequência do bloco.** Faz sentido: numa ida e volta o bloco passa duas vezes pelo centro e para duas vezes nas pontas, então a energia troca de mãos duas vezes por período.
[calm] E na média, **cada uma fica com metade da energia total.** Essa metade parece detalhe, mas vai voltar quando a gente falar de energia e potência nas ondas: a energia que uma onda carrega começa exatamente nessa conta.

---

### B1-6 · números
**Tela:** aparato com a bancada do EP. 01, os números do lado: `k = 200 N/m`, `m = 0,50 kg`, `A = 2,0 cm`. O gráfico de energia do B1-4 volta pequeno embaixo com a marca em x = 1,0 cm, e três barras de energia pequenas (ciano K embaixo, magenta U em cima) sob as posições x = 0, A/2 e A: toda cinética, ¾ e ¼, toda potencial.
**Coluna:**
- B1-6.1 `E = ½ · 200 · (0,020)²` (2,5) [mecânica]
- B1-6.2 `E = 100 · 0,000400 = 0,040 J` (1,75) [mecânica]
- B1-6.3 `v_máx = √(2E/m) = √(0,080 / 0,50) = √0,16 = 0,40 m/s` (1,0) [mecânica]
- B1-6.4 `x = 1,0 cm:  U = ½ · 200 · (0,010)² = 0,010 J` (0,25) [mecânica]
- B1-6.5 `K = 0,040 − 0,010 = 0,030 J` (−0,5) [mecânica]
- B1-6.6 `v = √(2 · 0,030 / 0,50) = √0,12 ≈ 0,35 m/s` (−1,25) [mecânica]
- B1-6.7 `K = U  ⇒  x = A/√2 ≈ 1,41 cm` (−2,0) [ensina]

**Fala:**
[thoughtful] Vamos pôr números na nossa bancada: mola de duzentos newtons por metro, bloco de meio quilo, puxado dois centímetros. **A energia total é meio de duzentos vezes dois centésimos ao quadrado.**
[thoughtful] Fazendo a conta por partes, devagar: **meio de duzentos dá cem, o quadrado dá quatro décimos de milésimo, e sobram quarenta milésimos de joule.** É pouquinho: mais ou menos a energia de uma moeda caindo da altura de uma mesa.
[thoughtful] No centro, ela é toda cinética. **Isolando a velocidade, sai quarenta centímetros por segundo**, exatamente ômega vezes a amplitude. Duas contas diferentes, mesmo número: é bom sinal.
[thoughtful] E na metade do caminho, a um centímetro do centro? **A potencial dá dez milésimos de joule**, só um quarto do total, porque ela vai com o quadrado da posição.
[thoughtful] **Os outros trinta milésimos são cinéticos**,
[thoughtful] e a velocidade sai perto de **trinta e cinco centímetros por segundo**: na metade do caminho o bloco ainda tem quase noventa por cento da velocidade máxima.
[curious] Pegadinha clássica de prova: onde a cinética é igual à potencial? Não é na metade. **É na amplitude dividida por raiz de dois**, um vírgula quarenta e um centímetro, porque cada uma tem que ficar com metade da energia.

---

### B1-7 · por que "pequenas" oscilações
**Tela:** gráfico de energia × x de novo, maior. A parábola magenta e, por cima, uma curva cinza GEO de "mola real" que coincide com a parábola perto do fundo e sobe mais rápido longe dele (endurece), com uma faixa turquesa clara marcando o trecho |x| pequeno. Bloco com amplitude pequena: a reta E baixa só toca o trecho em que as duas curvas coincidem. Etiqueta `PEQUENAS OSCILAÇÕES`.
**Coluna:**
- B1-7.1 `HOOKE: VÁLIDA PARA DEFORMAÇÃO PEQUENA` (2,5) [ensina]
- B1-7.2 `AMPLITUDE PEQUENA ⇒ U ≈ ½ k x² ⇒ MHS` (1,75) [ensina]

**Fala:**
[thoughtful] Agora, uma honestidade. **A lei de Hooke é uma aproximação**: ela vale enquanto a deformação é pequena. Estica muito uma mola e ela endurece, e a energia potencial deixa de ser essa parábola.
[thoughtful, emphatic] Mas perto do fundo, a curva real e a parábola são praticamente a mesma. Então, **se a amplitude é pequena, o bloco só visita o trecho em que tudo é parábola, e o movimento é MHS.** É por isso que os livros falam tanto em pequenas oscilações. E esse argumento é mais geral do que parece: ele vale perto do fundo de qualquer vale de energia.

---

### B2-1 · o caso geral: amplitude a partir da largada
**Tela:** aparato com o bloco em x₀ = 1,5 cm (0,75 u) recebendo um peteleco para a direita: seta v₀ violeta. Ao lado da coluna, aparece no B2-1.6 o triângulo retângulo (D5): cateto horizontal x₀ = 1,5 (laranja), cateto vertical v₀/ω = 2,0 (laranja, para baixo do eixo), hipotenusa A = 2,5 (laranja cheio). Escala do triângulo: 1 u = 1 cm.
**Coluna:**
- B2-1.1 `x(0) = x₀,  v(0) = v₀` (2,5) [ensina]
- B2-1.2 `½ k x₀² + ½ m v₀² = ½ k A²` (1,75) [ensina]
- B2-1.3 `A² = x₀² + (m/k) v₀²` (glyph map: divide por ½k) (1,0) [mecânica]
- B2-1.4 moldura: `A = √(x₀² + v₀²/ω²)` (0,25) [ensina]
- B2-1.5 `x₀ = 0,015 m,  v₀/ω = 0,40/20 = 0,020 m` (−0,5) [mecânica]
- B2-1.6 `A² = 0,000225 + 0,000400 = 0,000625` (−1,25) [mecânica]
- B2-1.7 `A = 0,025 m = 2,5 cm` (−2,0) [mecânica]
- B2-1.8 `x(t) = x₀ cos ωt + (v₀/ω) sen ωt` (−2,75) [ensina]

**Fala:**
[thoughtful] Até aqui o bloco sempre largava de um jeito limpo: solto parado na ponta, ou com um peteleco no centro. E se ele largar de um ponto qualquer, já com velocidade? **A largada dá a posição inicial e a velocidade inicial.**
[thoughtful, emphatic] A energia resolve em uma linha: **a energia na largada é a mesma energia lá na ponta**, onde a velocidade é zero e tudo é potencial.
[thoughtful] **Divide tudo pela metade da constante da mola**, e a massa sobre a constante da mola fica multiplicando a velocidade inicial ao quadrado.
[calm, satisfied] Massa sobre a constante da mola é um sobre ômega ao quadrado, então **a amplitude é a raiz da posição inicial ao quadrado mais a velocidade inicial sobre ômega, ao quadrado.**
[thoughtful] Exemplo, na nossa bancada de ômega igual a vinte: o bloco está a um vírgula cinco centímetros do centro e leva um peteleco de quarenta centímetros por segundo para a direita. **A velocidade inicial sobre ômega dá dois centímetros.**
[thoughtful] Agora o teorema de Pitágoras faz o resto: **soma os quadrados dos dois catetos**,
[thoughtful] e a amplitude sai **dois vírgula cinco centímetros.** Repara: maior que a largada, porque o bloco ainda ia para fora. E um vírgula cinco, dois e dois vírgula cinco formam o famoso três, quatro, cinco.
[calm] Dá até para escrever o movimento direto com esses catetos: **a posição é a posição inicial vezes o cosseno, mais a velocidade inicial sobre ômega vezes o seno.** Um cateto multiplica o cosseno, o outro multiplica o seno, e a hipotenusa é a amplitude. Já já esse triângulo vai estar dentro de um círculo.

---

### B2-2 · a fase pelo quadrante (o que o ensino médio não mostra)
**Tela:** selo no topo. O triângulo do B2-1 cresce e ganha o ângulo φ âmbar no vértice da origem, abaixo do eixo horizontal (sentido horário). Um mostrador de calculadora estilizado (retângulo cinza com `tan⁻¹(−4/3) = −53,1°`) e, ao lado, um segundo triângulo fantasma refletido no segundo quadrante (126,9°) riscado.
**Coluna:**
- B2-2.1 `x₀ = A cos φ,  v₀ = −A ω sen φ` (2,5) [ensina]
- B2-2.2 `cos φ = x₀/A = 0,015/0,025 = 0,6` (1,75) [mecânica]
- B2-2.3 `sen φ = −v₀/(Aω) = −0,020/0,025 = −0,8` (1,0) [mecânica]
- B2-2.4 `cos φ > 0,  sen φ < 0  ⇒  4º QUADRANTE` (0,25) [ensina]
- B2-2.5 `φ ≈ −0,927 rad ≈ −53,1°` (−0,5) [mecânica]
- B2-2.6 `tan φ = −v₀/(ω x₀) = −4/3: SÓ A TANGENTE NÃO DECIDE` (−1,25) [ensina]
- B2-2.7 moldura: `x(t) = 0,025 cos(20 t − 0,927)` (−2,0) [ensina]

**Fala:**
[thoughtful] Falta o phi. **Põe t igual a zero na posição e na velocidade**: a posição inicial é a amplitude vezes o cosseno de phi, e a velocidade inicial é menos a amplitude vezes ômega vezes o seno de phi.
[thoughtful] **O cosseno de phi é um vírgula cinco sobre dois vírgula cinco: zero vírgula seis.**
[thoughtful] Da velocidade sai o seno, com um sinal: **o seno de phi é menos dois sobre dois vírgula cinco: menos zero vírgula oito.** O menos vem da derivada do cosseno.
[thoughtful, emphatic] Cosseno positivo e seno negativo: **o ângulo mora no quarto quadrante.**
[thoughtful] Na calculadora, com o sinal certo, **phi vale menos zero vírgula nove dois sete radiano**, uns cinquenta e três graus abaixo do eixo.
[curious] E aqui mora a armadilha mais comum de prova. Muita gente divide uma equação pela outra e faz arco-tangente direto. **A tangente dá menos quatro terços**, só que menos quatro terços também é a tangente de cento e vinte e sete graus, que daria uma posição inicial negativa. A calculadora não sabe de que lado o bloco estava; quem sabe são os sinais.
[calm, satisfied] Com isso **a equação do movimento fica completa**: cada número dela tem dono. O vinte é da bancada, a mola e a massa; os dois vírgula cinco centímetros e o menos zero vírgula nove dois sete são da largada.

---

### B2-3 · o círculo de referência (paga o gancho)
**Tela:** a roda do H1 volta, agora como círculo de referência à esquerda: centro (−3,5, 0,8), raio 1,6 u = A (laranja tracejado fino), ponteiro laranja do centro ao ponto Q, arco âmbar θ a partir do eixo horizontal. Embaixo, o trilho com a sombra P de Q no eixo x, e a bancada logo abaixo com o bloco alinhado com P (linha vertical branca fina). No B2-3.4, seta v_Q violeta tangente em Q, e sua sombra violeta no eixo; no B2-3.6, seta a_Q verde para o centro, e sua sombra verde. **Ponte (passo 2):** no gatilho da B2-3.7, o cartão volta com `MHS = PROJEÇÃO DO MCU` e ganha ✓.
**Coluna:**
- B2-3.1 `Q: MCU DE RAIO A,  θ = ω t + φ` (2,5) [ensina]
- B2-3.2 `Q = (A cos θ, A sen θ)` (1,75) [ensina]
- B2-3.3 `SOMBRA: x = A cos(ω t + φ)` (1,0) [mecânica]
- B2-3.4 `|v_Q| = ω A, TANGENTE  ⇒  SOMBRA: −ω A sen(ω t + φ) = v` (0,25) [mecânica]
- B2-3.5 `|a_Q| = ω² A, PARA O CENTRO` (−0,5) [ensina]
- B2-3.6 `SOMBRA: −ω² A cos(ω t + φ) = −ω² x = a` (−1,25) [mecânica]
- B2-3.7 moldura: `MHS = SOMBRA DO MCU;  φ = ÂNGULO EM t = 0` (−2,0) [ensina]

**Fala:**
[thoughtful] Agora a roda do começo. Imagina um ponto girando num círculo do tamanho da amplitude, **com velocidade angular igual ao nosso ômega, e começando no ângulo phi.**
[thoughtful] Esse ponto tem endereço fácil: **em cada instante, as coordenadas dele são a amplitude vezes o cosseno e a amplitude vezes o seno do ângulo.**
[thoughtful, emphatic] Agora acende a lâmpada lá em cima e olha só a sombra no chão: **ela é a amplitude vezes o cosseno de ômega t mais phi.** É exatamente a posição do bloco. A sombra do pino não imita a mola por acaso: ela obedece à mesma fórmula.
[thoughtful] No movimento circular uniforme a velocidade é tangente ao círculo e vale ômega vezes o raio. **A sombra dessa seta é menos ômega vezes a amplitude vezes o seno**: é a velocidade do bloco.
[thoughtful] **A aceleração do movimento circular aponta para o centro e vale ômega ao quadrado vezes o raio**, a centrípeta que vocês conhecem.
[thoughtful] **A sombra dela é menos ômega ao quadrado vezes a posição**: a aceleração do MHS, com o sinal de menos e tudo. A força que puxa o bloco para o equilíbrio é a sombra da força que segura o ponto no círculo.
[calm, satisfied] Então **o MHS é a sombra de um movimento circular uniforme**, e o phi ganhou um desenho: é o ângulo do ponteiro no instante zero. E o ômega, que até agora era só um nome, é literalmente a velocidade angular desse ponteiro. Por isso ele se mede em radiano por segundo.

---

### B2-4 · a hélice do tempo (Three.js)
**Tela:** **cena Three.js** sobre o mesmo fundo (retícula em fade enquanto o 3D está na tela). Um plano vertical com o círculo de raio A e o ponteiro; o ponto Q gira e, ao mesmo tempo, é levado ao longo de um eixo do tempo perpendicular ao plano, deixando um rastro laranja em hélice. Câmera: começa de frente, olhando ao longo do eixo do tempo (vê-se só o círculo); gira 90° em ~6 s até ficar de lado (vê-se o cosseno). Para exatamente na vista lateral, no quadro em que o Manim põe por cima os eixos x(t) da retícula (transição para 2D, alinhamento ≤ 2 px). Rótulos `x`, `t`, `A`, `θ` do Manim presos pelo `timeline.json`.
**Coluna:** nenhuma (texto pequeno embaixo: `DE FRENTE: CÍRCULO · DE LADO: COSSENO`, no gatilho 2).
**Fala:**
[thoughtful] Dá para ver isso de um jeito ainda mais direto. **Deixa o ponteiro girando e, ao mesmo tempo, empurra o desenho para trás, ao longo do tempo.** O ponto vai deixando um rastro que parece uma mola de caderno, uma hélice.
[curious] Olhando de frente, você só vê o círculo. **Agora vai girando a câmera para o lado.** [short pause] Pronto: a mesma hélice, vista de lado, é o cosseno.
[calm, satisfied] O movimento circular e o movimento harmônico simples são a mesma curva, só vista de dois lados. **O ângulo do ponteiro, ômega t mais phi, tem até nome: a fase.** E a constante phi é a fase inicial, onde o ponteiro estava quando você ligou o cronômetro.

---

### B2-5 · o plano de fase: o raio é a energia (o que o ensino médio não mostra)
**Tela:** selo no topo. À esquerda, eixos x (laranja, horizontal) e v/ω (violeta, vertical) sobre a retícula, mesma escala (1 u = 1 cm), origem (−3,5, 0,0). O ponto (x, v/ω) do bloco anda no círculo de raio A = 2 u no sentido horário, sincronizado com o bloco pequeno em cima (escala 0,5). No B2-5.5 o bloco ganha mais energia (A = 2,5 cm, a largada do B2-1) e o ponto passa a um círculo maior, o anterior fica tracejado.
**Coluna:**
- B2-5.1 `x = A cos θ,   v/ω = −A sen θ` (2,5) [mecânica]
- B2-5.2 `x² + (v/ω)² = A² (cos² θ + sen² θ) = A²` (1,75) [mecânica]
- B2-5.3 `CÍRCULO DE RAIO A, SENTIDO HORÁRIO` (1,0) [ensina]
- B2-5.4 `E = ½ k x² + ½ m v² = ½ k [x² + (v/ω)²]` (0,25) [mecânica]
- B2-5.5 moldura: `E = ½ k (RAIO)²` (−0,5) [ensina]
- B2-5.6 `NO PLANO (x, v): ELIPSE DE SEMIEIXOS A E ωA` (−1,25) [ensina]

**Fala:**
[thoughtful] O círculo ainda esconde mais uma coisa. Em vez de desenhar a posição contra o tempo, **desenha a posição contra a velocidade dividida por ômega.** Esse plano tem nome: plano de fase.
[thoughtful] **Soma os quadrados**: sai a amplitude ao quadrado vezes cosseno ao quadrado mais seno ao quadrado, que é um.
[thoughtful] Então o estado do bloco **anda num círculo de raio igual à amplitude**, e, repara, é o círculo de referência refletido no eixo horizontal: aqui a altura é a velocidade sobre ômega, e por isso o ponto gira no sentido horário.
[thoughtful] E agora junta com a energia: **a energia total é meio da constante da mola vezes a posição ao quadrado mais a velocidade sobre ômega ao quadrado.**
[thoughtful, emphatic] Ou seja, o que está entre colchetes é o raio ao quadrado: **a energia é o tamanho do círculo.** Mais energia, círculo maior; menos energia, menor. E conservar energia é o ponto nunca sair do seu círculo.
[calm] Se você desenhar com a velocidade pura no eixo, **o círculo vira uma elipse**, achatada ou esticada conforme o ômega. Por isso a gente divide por ômega: para o círculo aparecer redondo. Guarda esse plano: quando entrar o atrito, esse círculo vai virar uma espiral para dentro.

---

### B2-6 · diferença de fase entre dois osciladores
**Tela:** duas bancadas empilhadas (escala 0,6, uma em y = 1,6 e outra em y = 0,2), blocos com borda laranja-claro e laranja-escuro; à direita delas, um círculo de referência com dois ponteiros (laranja-claro e laranja-escuro) girando juntos com o ângulo Δφ âmbar fixo entre eles; embaixo, as duas curvas x₁(t) e x₂(t). Três estados em sequência: Δφ = 0 (blocos juntos), Δφ = +π/2 (x₂ um quadradinho adiantado), Δφ = π (espelhados).
**Coluna:**
- B2-6.1 `x₁ = A cos(ω t + φ₁),  x₂ = A cos(ω t + φ₂)` (2,5) [ensina]
- B2-6.2 `Δφ = φ₂ − φ₁ = CONSTANTE` (1,75) [ensina]
- B2-6.3 `Δφ = 0: EM FASE` (1,0) [ensina]
- B2-6.4 `Δφ = π/2: QUADRATURA (T/4)` (0,25) [ensina]
- B2-6.5 `Δφ = π: OPOSIÇÃO,  x₂ = −x₁` (−0,5) [ensina]

**Fala:**
[thoughtful] Com os ponteiros, comparar dois osciladores fica fácil. Duas bancadas iguais, **mesma mola, mesma massa, só a largada diferente.**
[thoughtful] Os dois ponteiros giram com o mesmo ômega, então **o ângulo entre eles nunca muda**: essa é a diferença de fase.
[thoughtful] **Diferença zero: estão em fase**, os blocos andam colados.
[thoughtful] **Diferença de meio pi: estão em quadratura**: um passa pelo centro quando o outro está na ponta. No tempo, o segundo vai um quarto de período à frente.
[thoughtful] **Diferença de pi: oposição de fase**, um é o espelho do outro. É o que acontece com os dois braços de um diapasão, abrindo e fechando ao mesmo tempo. E aí vem a pergunta que fecha o vídeo: o que acontece quando esses movimentos se somam?

---

### B3-1 · superposição: soma de ponteiros
**Tela:** só o diagrama (sem bancada). Diagrama de fasores à esquerda: ponteiro A₁ laranja-claro a partir da origem; ponteiro A₂ laranja-escuro com a cauda na ponta do primeiro; a resultante A laranja cheio, mais grossa, da origem à ponta do segundo. O conjunto gira rígido; as três sombras no eixo horizontal; embaixo, as três curvas x₁, x₂ e x = x₁ + x₂.
**Coluna:**
- B3-1.1 `x₁'' = −ω² x₁,  x₂'' = −ω² x₂` (2,5) [ensina]
- B3-1.2 `(x₁ + x₂)'' = −ω² (x₁ + x₂)` (1,75) [mecânica]
- B3-1.3 `SOMA DE MHS = SOMA DE PONTEIROS` (1,0) [ensina]

**Fala:**
[thoughtful] Superposição é somar movimentos. Um alto-falante recebendo duas notas, uma ponte sacudida por dois motores, o tímpano ouvindo dois sons ao mesmo tempo. **Se cada movimento obedece à mesma equação**,
[thoughtful] então a soma também obedece: **a derivada segunda da soma é a soma das derivadas segundas**, e o menos ômega ao quadrado sai em evidência. É a linearidade, a mesma que garantiu que o período não depende da amplitude.
[thoughtful, emphatic] E com o círculo isso vira desenho: cada MHS é a sombra de um ponteiro, e **a soma das sombras é a sombra da soma dos ponteiros.** Põe um ponteiro na ponta do outro; como os dois giram com o mesmo ômega, o desenho gira inteiro, sem deformar. A resultante também é um ponteiro girando: a soma de dois MHS de mesma frequência é outro MHS, com a mesma frequência.

---

### B3-2 · amplitude da soma: a lei dos cossenos (o que o ensino médio não mostra)
**Tela:** selo no topo. Diagrama de fasores parado (t = 0), com as componentes X e Y da resultante tracejadas e o ângulo Δφ âmbar entre A₁ e A₂ (o suplementar marcado no triângulo). No fim, três quadros pequenos lado a lado para A₁ = 3, A₂ = 4: Δφ = 0 (alinhados, 7), Δφ = π/2 (em L, 5), Δφ = π (opostos, 1), cada um com sua curva resultante.
**Coluna:**
- B3-2.1 `x₁ + x₂ = A₁ cos(ωt + φ₁) + A₂ cos(ωt + φ₂)` (2,5) [ensina]
- B3-2.2 `= (A₁ cos φ₁ + A₂ cos φ₂) cos ωt − (A₁ sen φ₁ + A₂ sen φ₂) sen ωt` (1,75) [mecânica]
- B3-2.3 `= X cos ωt − Y sen ωt  =  A cos φ cos ωt − A sen φ sen ωt` (1,0) [mecânica]
- B3-2.4 `A cos φ = X,  A sen φ = Y  ⇒  A² = X² + Y²,  tan φ = Y/X` (0,25) [mecânica]
- B3-2.5 `A² = A₁² + A₂² + 2A₁A₂(cos φ₁ cos φ₂ + sen φ₁ sen φ₂)` (−0,5) [mecânica]
- B3-2.6 moldura: `A² = A₁² + A₂² + 2 A₁ A₂ cos(φ₂ − φ₁)` (−1,25) [ensina]
- B3-2.7 `3 e 4 cm:  Δφ = 0 → 7;   Δφ = π/2 → 5;   Δφ = π → 1` (−2,0) [mecânica]

**Fala:**
[thoughtful] Quanto vale a amplitude da soma? **Escreve as duas, cada uma com a sua fase.**
[thoughtful] Agora entra a trigonometria de sempre: **abre o cosseno da soma nas duas**, e junta o que multiplica cosseno de ômega t e o que multiplica seno de ômega t.
[thoughtful] Esses dois parênteses são as componentes horizontal e vertical da soma dos ponteiros. **E um MHS só, com amplitude e fase próprias, tem exatamente essa forma.**
[thoughtful] Comparando termo a termo, coeficiente por coeficiente, **a amplitude é a hipotenusa dessas duas componentes, e a tangente da fase é uma sobre a outra.**
[thoughtful] Agora falta só expandir a conta: **abrindo os quadrados**, os cossenos ao quadrado e senos ao quadrado de cada um viram um, e sobra o termo cruzado,
[calm, satisfied] que é o cosseno da diferença. **A amplitude ao quadrado é a soma dos quadrados mais duas vezes o produto vezes o cosseno da diferença de fase**: a lei dos cossenos do triângulo dos ponteiros.
[thoughtful, emphatic] Com três e quatro centímetros: **em fase, as amplitudes somam e dá sete; em quadratura, dá cinco, o triângulo três, quatro, cinco; em oposição, uma quase apaga a outra e sobra um.** Somar dois movimentos não é somar amplitudes: depende da fase. É a semente de tudo o que vai aparecer em interferência.

---

### B3-3 · frequências próximas: batimentos
**Tela:** à esquerda, fasores com dois ponteiros de comprimentos iguais girando com velocidades um pouco diferentes (o laranja-escuro ultrapassa o laranja-claro devagar); a resultante cresce e encolhe. Embaixo, faixa larga de tempo (x de −7 a 7 em y = −2,2, picos ±1 u): as duas curvas finas de 439 e 441 Hz em tempo esticado (só um trecho de 1 s comprimido visualmente com indicação `1 s` na chave), e por cima a soma laranja cheio com o envelope tracejado laranja-escuro. Ícone simples de dois diapasões no canto (2D, aço).
**Coluna:**
- B3-3.1 `x = A cos ω₁t + A cos ω₂t` (2,5) [ensina]
- B3-3.2 `cos α + cos β = 2 cos((α − β)/2) cos((α + β)/2)` (α, β em âmbar: são ângulos; evita colidir com a da aceleração e b do amortecimento) (1,75) [ensina]
- B3-3.3 `x = 2A cos(Δω t/2) · cos(ω̄ t),  ω̄ = (ω₁ + ω₂)/2` (1,0) [mecânica]
- B3-3.4 `f_bat = |f₁ − f₂|` (0,25) [ensina]
- B3-3.5 `439 Hz e 441 Hz:  ω̄ → 440 Hz,  f_bat = 2 Hz` (−0,5) [mecânica]

**Fala:**
[thoughtful] E se as frequências forem diferentes? O caso mais bonito é quando elas são quase iguais. **Duas oscilações de mesma amplitude, uma com ômega um, outra com ômega dois.**
[thoughtful] A trigonometria tem a ferramenta certa: **soma de cossenos vira produto.** Duas vezes o cosseno da semidiferença vezes o cosseno da semissoma.
[thoughtful] Aplicando, **fica uma oscilação rápida, na frequência média, multiplicada por uma amplitude que varia devagar.** Na tela, é a curva rápida presa dentro desse envelope tracejado.
[thoughtful, emphatic] O som fica forte, fraco, forte, fraco: são os batimentos. E o volume bate **com a diferença das frequências**: o envelope tem metade dessa frequência, mas o volume é forte no pico positivo e no negativo.
[thoughtful] Exemplo: dois diapasões, de quatrocentos e trinta e nove e de quatrocentos e quarenta e um hertz. **Você ouve o lá de quatrocentos e quarenta, pulsando duas vezes por segundo.** É assim que se afina violão ou piano de ouvido: vai girando a tarraxa, as batidas ficam mais lentas, e quando somem, a corda está afinada. E se as duas amplitudes forem diferentes, o som ainda pulsa, só que nunca chega a sumir. Nos ponteiros, é um ultrapassando o outro: alinhados, o som cresce; opostos, quase some.

---

### B3-4 · direções perpendiculares: a elipse
**Tela:** plano x–y à esquerda (eixos laranja, origem (−3,5, 0,4), A = 1,6 u, B = 1,2 u); embaixo do eixo x, um bloco pequeno oscilando na horizontal; à esquerda do eixo y, outro oscilando na vertical; um ponto laranja cheio no (x, y) deixando rastro. Sequência de δ: 0 (reta), π/4 (elipse inclinada), π/2 (elipse nos eixos), 3π/4, π (reta do outro lado), com o valor de δ âmbar no canto do plano. Para δ = π/4, a construção ponto a ponto com **dois círculos de referência** (um acima do plano, que dá o x, com ângulo zero apontando para +x; um à esquerda, que dá o y, com ângulo zero apontando para +y; ponteiros laranja com 8 posições numeradas de 0 a 7, passos de π/4, projetadas por linhas finas tracejadas até formar a elipse). No δ = π/2, uma seta âmbar pequena mostra o sentido horário. Nota de notação: o Moysés chama essa defasagem de φ; aqui é δ para não colidir com a fase inicial φ do vídeo.
**Coluna:**
- B3-4.1 `x = A cos ωt,   y = B cos(ωt + δ)` (2,5) [ensina]
- B3-4.2 `y/B = cos ωt cos δ − sen ωt sen δ` (1,75) [mecânica]
- B3-4.3 `y/B − (x/A) cos δ = −sen ωt sen δ` (1,0) [mecânica]
- B3-4.4 `(y/B − (x/A) cos δ)² = (1 − x²/A²) sen² δ` (0,25) [mecânica]
- B3-4.5 moldura: `x²/A² + y²/B² − 2xy cos δ/(AB) = sen² δ` (−0,5) [ensina]
- B3-4.6 `δ = 0: RETA;  δ = π/2: ELIPSE NOS EIXOS;  δ = π: RETA` (−1,25) [ensina]

**Fala:**
[thoughtful] Agora o outro jeito de juntar: um vaivém na horizontal e outro na vertical, no mesmo ponto. **Mesmo ômega nos dois, e uma defasagem delta entre eles.** Dá para construir a curva com dois círculos de referência, um para cada sombra.
[thoughtful] Mas para achar a equação, a gente tira o tempo: **Abre o cosseno da soma no y.**
[thoughtful] O cosseno de ômega t é a posição em x dividida pela sua amplitude, então **passa esse pedaço para o lado de lá.**
[thoughtful] Para sumir com o seno, **eleva ao quadrado**, e o seno ao quadrado de ômega t vira um menos o cosseno ao quadrado, que a gente já sabe escrever com a posição.
[calm, satisfied] Arrumando, sai a **equação de uma elipse**, inclinada pelo termo cruzado com o cosseno de delta.
[thoughtful] Os casos especiais aparecem sozinhos. **Delta zero: a elipse amassa numa reta**, os dois sobem juntos. Delta de meio pi: o termo cruzado some e a elipse fica de pé, alinhada com os eixos. Delta pi: reta de novo, inclinada para o outro lado. E isso não fica só na mecânica: o campo elétrico de uma onda de luz faz exatamente esses desenhos, e é daí que vêm os nomes polarização linear, elíptica e circular.

---

### B3-5 · o círculo é a soma de dois MHS
**Tela:** o plano x–y do B3-4 com A = B = 1,6 u e δ = −π/2: o ponto desenha o círculo no sentido anti-horário. O círculo de referência do B2-3 (com o ponteiro) aparece por cima, tracejado, coincidindo.
**Coluna:**
- B3-5.1 `A = B,  δ = −π/2:  y = A sen ωt` (2,5) [mecânica]
- B3-5.2 moldura: `x² + y² = A²:  MCU = DOIS MHS EM QUADRATURA` (1,75) [ensina]

**Fala:**
[thoughtful] E tem um caso que fecha o vídeo inteiro. **Mesma amplitude nos dois, e uma defasagem de menos meio pi**: o y vira a amplitude vezes o seno.
[calm, satisfied] Aí **x ao quadrado mais y ao quadrado dá a amplitude ao quadrado**: um círculo, percorrido em ritmo constante. É o nosso círculo de referência. No começo do vídeo, o MHS era a sombra de um movimento circular; agora o movimento circular é a soma de dois MHS perpendiculares. A mesma ideia, nos dois sentidos.

---

### B3-6 · Lissajous e o harmonógrafo (Three.js)
**Tela:** (1) Manim: grade 3 × 3 de figuras de Lissajous laranja sobre a retícula (linhas: razão 1:1, 1:2, 2:3; colunas: δ = 0, π/4, π/2), cada uma com a razão escrita em violeta embaixo. Na figura 1:2 com δ = π/2 (o "8" deitado, Moysés Fig. 3.35), marquinhas brancas nos toques: 2 no topo, 1 em cada lateral (na de δ = 0 a figura vira parábola e os toques caem nos cantos, por isso não é a usada). (2) **Cena Three.js:** o harmonógrafo, uma mesa com o papel e uma caneta; dois movimentos perpendiculares (o papel vai e vem numa direção, a caneta na outra), cada um com sua frequência; a caneta desenha a figura 2:3, que vai encolhendo devagar pelo atrito. Câmera em diagonal, sobe até ficar de cima no fim, alinhada com o quadro 2D. Sem L, g nem fórmula de período na tela.
**Coluna:**
- B3-6.1 `x = A cos(ω₁ t),   y = B cos(ω₂ t + δ)` (2,5) [ensina]
- B3-6.2 `ω₁/ω₂ RACIONAL ⇒ A FIGURA FECHA` (1,75) [ensina]
- B3-6.3 `TOQUES NAS BORDAS: ω₂/ω₁ = 2/1` (1,0) [ensina]

**Fala:**
[thoughtful] E se as frequências perpendiculares forem diferentes? Aí nascem as figuras de Lissajous. **Uma frequência no x, outra no y, e a defasagem entre elas.**
[thoughtful] Se a razão entre as frequências é uma fração, um para dois, dois para três, **a figura fecha e se repete para sempre.** Se a razão fosse irracional, ela nunca fecharia e ia pintando o retângulo inteiro.
[thoughtful] E a figura entrega a razão: **conta os toques nas bordas.** Dois toques em cima para um do lado: o vertical oscila duas vezes mais rápido. Era assim que se media uma frequência desconhecida no osciloscópio, comparando com uma conhecida.
[curious] E é isso que o harmonógrafo faz, uma máquina do século dezenove que desenha sozinha. Um movimento leva o papel, o outro leva a caneta, cada um no seu ritmo, e a figura aparece. Como sempre tem um pouco de atrito, ela vai encolhendo e vira essa espiral de renda. Aquele desenho do começo do vídeo era isso: dois MHS perpendiculares.

---

### S1 · síntese
**Tela:** limpa (só a retícula); quatro linhas centradas.
**Coluna (centro):**
- S.1 `ENERGIA: E = ½ k A²,  CONSTANTE` (1,8)
- S.2 `FASE: ω t + φ = ÂNGULO DO PONTEIRO` (0,8)
- S.3 `MHS = SOMBRA DO MCU` (−0,2)
- S.4 `SUPERPOSIÇÃO = SOMA DE PONTEIROS` (−1,2)

**Fala:**
[calm, satisfied] Então, o círculo escondido. **A energia é meio da constante da mola vezes a amplitude ao quadrado, e não muda**, ela só troca de forma. **A fase é o ângulo de um ponteiro**, e a largada escolhe onde ele começa. **O MHS é a sombra desse ponteiro girando**, por isso a roda e o bloco andavam juntos. **E somar MHS é somar ponteiros**: dá outro MHS, batimentos, elipses ou os desenhos do harmonógrafo.

---

### S2 · CTA e gancho dos pêndulos
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai inteiro e volta o harmonógrafo (quadro final do Three.js, pequeno, à esquerda), com uma seta azul `F` vertical para baixo e o rótulo `GRAVIDADE` (sem fórmula). Pergunta `COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?` e cartão `PRÓXIMO VÍDEO: PÊNDULOS`. A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se o círculo fez sentido, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que decorou a projeção do MCU e nunca soube por quê.
[curious] E fica com uma pergunta. **Repara: no harmonógrafo não tem mola nenhuma.** Quem puxa de volta é a gravidade. Será que isso ainda é movimento harmônico simples, do jeitinho que a gente fez hoje? [short pause] No próximo vídeo, os pêndulos.
[happy] Até a próxima!

> Combinado com a thread do 2.1-T3: ela abre retomando esta pergunta. Se o Kaio publicar fora de ordem, a frase "no próximo vídeo, os pêndulos" é a única menção ao futuro (só no S2, como no padrão).

## 6. Ficha (proposta para `videos_longos/yt_0074_energia_fase_superposicao_mhs/ficha.md`)

```
id: yt_0074
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T2
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.1, §3.2(c)–(e), §3.4 e §3.5(a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.2 e §13.3 (Exemplos 13.3 e 13.4) e §16.7. Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 02 · ENERGIA, FASE E SUPERPOSIÇÃO DE MHS
abertura: gancho curto (roda e bloco juntos + desenho de Lissajous) + bem-vindos + retomada em uma frase (sem trailer); ponte ensino médio → superior em 3 passos (R1; ✓ no B1-1, B1-2, B2-3; selos no B1-3, B1-5, B2-2, B2-5, B3-2)
título: ENERGIA, FASE E SUPERPOSIÇÃO DE MHS
pergunta narrativa: por que a sombra de um pino girando acompanha o bloco na mola, e o que esse círculo diz sobre energia, fase e soma de MHS?
pergunta_central: como a energia, a fase e a superposição do MHS se leem num ponteiro girando (círculo de referência)?
pre_requisitos: 2.1-T1 (x = A cos(ωt + φ), ω = √(k/m)); integral de potência; derivada e regra da cadeia; cosseno da soma, arco duplo e soma em produto; MCU (velocidade tangente, aceleração centrípeta)
payoff_principal: U = ½kx²; E = ½kA² constante e dE/dt = 0; v = ±ω√(A² − x²); K e U com 2ω e média E/2; A = √(x₀² + v₀²/ω²) e φ pelos sinais; MHS = projeção do MCU (x, v, a); plano de fase com raio² ∝ E; A² = A₁² + A₂² + 2A₁A₂ cos Δφ; batimento f_bat = |f₁ − f₂|; elipse dos perpendiculares; MCU = dois MHS em quadratura; Lissajous
aplicações/exemplos: bancada k = 200 N/m, m = 0,50 kg, A = 2,0 cm (Sears Ex. 13.4: E = 0,040 J, v_max = 0,40 m/s; em x = 1 cm, U = 0,010 J, K = 0,030 J, v ≈ 0,35 m/s; K = U em 1,41 cm); largada do Sears Ex. 13.3 x₀ = 1,5 cm, v₀ = 0,40 m/s (A = 2,5 cm, φ ≈ −0,927 rad); fasores 3 e 4 cm (7, 5, 1 cm); diapasões 439 e 441 Hz (Moysés: lá de 440 Hz, 2 batidas/s); construção da elipse com dois círculos (Moysés Fig. 3.34); polarização da luz (uma frase); osciloscópio; harmonógrafo
duracao_alvo: ≈ 22:07 (versão completa)
3d_threejs: hélice do tempo (B2-4: MCU de frente, cosseno de lado; câmera para na vista lateral na transição para o 2D); harmonógrafo (B3-6: papel e caneta em dois MHS perpendiculares, figura 2:3; câmera termina de cima)
solido_3d: nenhum do arsenal Blender (hélice e harmonógrafo são geometria nova simples em Three.js; bloco, mola, roda e gráficos são 2D no Manim)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; eixos sobre a retícula de 1 u; retícula em fade durante o 3D; nada abaixo de y = −3,6 u
física/matemática congelada: x a partir do equilíbrio, positivo à direita; U = 0 no equilíbrio; plano de fase (x, v/ω) com escalas iguais; φ no 4º quadrante pelos sinais (cos φ = 0,6, sen φ = −0,8); fasores somados ponta com cauda; batimento contado pelo módulo do envelope; δ = −π/2 ⇒ círculo anti-horário
hipóteses: sem atrito nem amortecimento (o encolhimento do harmonógrafo é só visual); Hooke válida no trecho usado; superposição de soluções da mesma equação linear
cores: x, A, y, B laranja #D2823A; x₁/A₁ #F2A65E e x₂/A₂ #B8692E; v, ω, f violeta #9C8CFF; a verde #3FE08B; F azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; φ, θ, Δφ, δ âmbar #FFC24D; K ciano #35D9FF; U magenta #EA63FF; E branco; corpos aço #7A8696 com borda na cor da grandeza
gancho do próximo: harmonógrafo sem mola, "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?"; pago pelo 2.1-T3 (pêndulos, yt_0075 · EP. 03)
```

## 7. QA (pontos para o handoff)

0. **Abertura curta:** H1 sem fórmula e sem cabeçalho; roda e bloco alinhados pela linha branca em todo quadro; nenhum trailer; A1 sem "no vídeo anterior".
0b. **Ponte do ensino médio:** cartão R1 com selo cinza GEO e quatro linhas nas cores; ✓ turquesa exatamente nos gatilhos B1-1.5, B1-2.7 e B2-3.7; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B1-3, B1-5, B2-2, B2-5 e B3-2; nenhum livro na tela.
1. **Conta inteira:** B1-1.1 → 1.5 (integral, primitiva com colchete, substituição dos limites, U = −W); B1-2.2 → 2.7 (mω² = k escrito antes de virar ½kA²); B1-3.2 → 3.6 (regra da cadeia, v em evidência, m a + k x = 0); B1-4.3 → 4.6; B1-6.1 → 6.7 (cada número com a fórmula antes); B2-1.2 → 2.1-7 (o 0,020 antes dos quadrados, o 0,000625 antes da raiz); B2-2.2 → 2.5 (cos e sen separados, quadrante antes do ângulo); B2-3.3, 3.4, 3.6 (cada projeção); B2-5.1 → 5.5; B3-2.1 → 2.7 (cosseno da soma aberto nas duas parcelas, comparação termo a termo, termo cruzado); B3-3.2 → 3.3; B3-4.2 → 4.5.
2. **Glyph maps:** B1-2.5 → 2.6 (½kA² em evidência), B1-3.3 → 3.4 (v em evidência), B2-1.2 → 1.3 (divide por ½k), B3-4.2 → 4.3 (termo passa para o outro lado).
3. **Retícula e escalas:** x(t) com 1 quadradinho = T/4; energia × x com 1 u = 1 cm em x; plano de fase com a mesma escala nos dois eixos (círculo redondo, erro ≤ 1 px); nada abaixo de y = −3,6 u.
4. **Sincronia:** bloco × barra de energia (B1-2), bloco × cursor do gráfico de energia (B1-4), Q × sombra × bloco (B2-3), ponto do plano de fase × bloco (B2-5), fasores × curvas (B2-6, B3-1, B3-3).
5. **Sentidos:** Q anti-horário no círculo de referência; ponto (x, v/ω) horário no plano de fase; δ = −π/2 anti-horário no B3-5.
6. **Cores:** K sempre ciano e U sempre magenta (barra, gráfico de energia, K(t), U(t)); E branco; componentes da superposição em laranja-claro e laranja-escuro com a resultante mais grossa; δ e Δφ âmbar; k azul-gelo nunca no azul de F.
7. **3D:** hélice com a câmera parando exatamente na vista lateral no quadro da transição; harmonógrafo terminando de cima, figura alinhada ao 2D (≤ 2 px); nenhum pêndulo com L, g ou fórmula de período; retícula em fade durante o 3D.
8. **Narração:** tags permitidas (ver §5); ω "ômega", φ "phi", δ "delta", θ "téta"; nunca "A", "a", "K", "U", "E" soltos; sem `[slowly]`; "No próximo vídeo" só no S2; nenhuma frase lendo a coluna símbolo a símbolo.
9. **Largura:** B3-2.2 e B3-4.5 são as linhas mais longas (conferir x ≤ 7,6 u; se passar, quebra em duas sublinhas com o mesmo gatilho).
10. **CTA em dois tempos (S2):** `self.clear()`, CTA sozinho, depois a prévia do harmonógrafo.
11. `FLASH POR QUADRO` zero; sobreposição seta × rótulo ≥ 12 px.

## 8. Verificação

`verificacao/verifica_21t2.py` (sympy + numpy), saída em `saida.txt`: **77/77 OK**. Cobre: U pela integral; K, U e E com a solução e mω² = k; dE/dt = v(m a + k x) = 0 na solução; v(x) pela energia; arco duplo e médias E/2; todos os números da bancada (0,040 J; 0,40 m/s; 0,010 J; 0,030 J; √0,12; A/√2); A a partir de x₀, v₀ com os números do Sears Ex. 13.3 (0,000225 + 0,000400 = 0,000625; A > x₀; a forma x₀ cos + (v₀/ω) sen do Moysés); E ∝ A²ω²; φ pelos sinais (cos 0,6, sen −0,8, −0,927 rad, −53,1°) e a armadilha da tangente; x(t) reproduzindo x₀ e v₀; círculo de referência (projeções de posição, velocidade e aceleração; |v_Q| = ωA; a_Q = −ω²Q); sombra do gancho; plano de fase (círculo de raio A, sentido horário, raio² ∝ E, elipse no plano x–v); quadratura = T/4; linearidade; soma de fasores (forma X cos − Y sen, lei dos cossenos, 7/5/1 cm, √13, fase 53,1°, verificação numérica); batimento (soma em produto, 439 e 441 Hz do Moysés ⇒ 440 Hz e 2 Hz, período do módulo do envelope); elipse dos perpendiculares (identidade geral e os casos 0, π/2, π); MCU como dois MHS em quadratura e o sentido de rotação; Lissajous (1:2 parábola, toques nas bordas 2 e 1, 3:2 fecha, 1:√2 não fecha); e as respostas dos problemas P.3, P.17 e P.24 do Moysés guardados para o 2.1-E1.

Plausibilidade: 0,040 J ≈ moeda de ~7 g caindo da altura de uma mesa (7 g · 9,8 m/s² · 0,58 m ≈ 0,040 J), a comparação usada no B1-6. Batimento de 2 Hz entre 439 e 441 Hz é o ouvido na afinação real. 1,5 cm com 0,40 m/s dá A = 2,5 cm, dentro do trecho de Hooke da mola de 200 N/m (5,0 N de força máxima).

## 9. Pontos para o Kaio

1. **Números:** yt_0074 · FÍSICA II · EP. 02, combinados com a thread do 2.1-T3 (que fica com yt_0075 · EP. 03). Confirma?
2. **Livros: CONFERIDO** nos PDFs (2026-11-29), seção a seção (§1.1). Mudanças que vieram dos livros: a largada do B2-1/B2-2 agora usa os números do Exemplo 13.3 do Sears (1,5 cm e 0,40 m/s ⇒ 2,5 cm e −0,93 rad); o batimento usa os diapasões de 439 e 441 Hz do Moysés; entraram a forma x₀ cos ωt + (v₀/ω) sen ωt (B2-1.8), E ∝ A² e ω² (B1-2), K(x) como parábola invertida (B1-4), as barras de energia em 0, A/2 e A (B1-6), a construção da elipse com dois círculos de referência e a polarização da luz (B3-4). Ficaram de fora, com motivo: notação complexa (2.2), pêndulos (2.1-T3), Exemplo 13.5 e os problemas (2.1-E1, §10).
3. **Escopo:** é o vídeo mais cheio do módulo (6 pontos do Atlas, 24 âncoras, 3.980 palavras ≈ 22:07, um pouco acima da faixa de 15–20 min). Está tudo dentro, sem corte (regra "sempre completo"). A notação complexa da §3.4 do Moysés não entra: ela só rende quando aparece o amortecimento e a força externa, no 2.2.
4. **Pequenas oscilações:** tratadas só como ideia (B1-7), sem sen téta ≈ téta (é do 2.1-T3) e sem o "qualquer mínimo de U" com Taylor (é do 2.1-T4). A frase final do B1-7 promete o tema sem citar vídeo; se preferir, tiro.
5. **Pêndulo cônico (reserva 3D do padrão):** ficou de fora para não abrir um terceiro 3D nem invadir o pêndulo do T3. Se quiser, entra no fim do B2-4 como "a projeção do MCU num objeto real" (~30 s, Three.js).
6. **Fluxo:** depois de você aprovar, refino Gemini/GPT da narração; depois quadros-alvo + handoff de preview.

## 10. Problemas dos livros guardados para o 2.1-E1 (integrador)

Conferidos na leitura dos PDFs (as respostas do Moysés estão nas p. 296–297):
- **Moysés P.3** (fase + energia): duas partículas de 10 g em molas de 100 N/m, deslocadas ±1 cm com ±√3 m/s. Resp.: x₂ = 0,02 cos(100t − π/3) = −x₁; colidem em t = π/120 s; E = 0,04 J (conferido).
- **Moysés P.17** (energia + fase): após τ/4, K = 3U. Resp.: φ = ±π/6 ± π (conferido).
- **Moysés P.24** (fasores): x₁ = cos(ωt − π/6), x₂ = sen ωt ⇒ √3 cos(ωt − π/3) (conferido; resposta impressa como 23).
- **Moysés P.25** (Lissajous 1:2 pelos dois círculos de referência): o "8" deitado e a parábola.
- **Moysés P.1, P.2, P.5** (chiclete no trilho de ar; mola solta relaxada na vertical; bola que cai no prato da balança): condição inicial e energia.
- **Sears Ex. 13.5 e 13.31** (massa que cai sobre o bloco no centro × no extremo; fração de energia perdida).
- **Sears 13.13, 13.14, 13.15, 13.28, 13.29, 13.35, 13.36** (A e φ a partir de x₀ e v₀; onde U = K).
- **Sears Teste 16.7** (440 Hz com 3 batidas/s ⇒ 434 ou 446 Hz: a batida não diz qual é a mais aguda).

## 11. v1.1: refino externo filtrado (2026-11-29)

Base = v1. Do refino que o Kaio trouxe (Gemini), conferi cada item contra a v1 e contra os livros; entrou tudo o que era erro real, reescrito por mim:
- **Zona livre (B1-1):** a origem (−3,5, −2,2) com F até −2 u levava o eixo a y = −4,2 u, em cima dos fios de luz; agora origem (−4,0, −1,0), eixo até −3,0 u. A fala do B1-1.6 diz "a energia guardada é a área desse triângulo".
- **Escala de energia:** §1 dizia 1 u = 0,010 J e o B1-4, 0,8 u; unificado em 0,8 u por 0,010 J.
- **B2-5:** "a altura é menos a velocidade sobre ômega" confundia (vale para o ponto Q do círculo de referência, não para o plano (x, v/ω)); agora: o plano de fase é o círculo de referência refletido, a altura é v/ω, e por isso o giro é horário. O segundo círculo passa de 3,0 para 2,5 cm (a largada do B2-1).
- **B2-6:** com Δφ = +π/2 o segundo oscilador está **adiantado** de T/4 (a tela e a fala diziam atraso).
- **B3-3.2:** `cos α + cos β` no lugar de `cos a + cos b` (a é aceleração, b será o amortecimento).
- **B3-4 e B3-6:** origens dos ângulos dos dois círculos fixadas; toques contados na figura 1:2 com δ = π/2 (o "8" deitado), porque na de δ = 0 os toques caem nos cantos; notação ω₂/ω₁.
- **Restos de números antigos** no §3 (2,0 → 2,5 cm), no §7 (0,016/0,000400 → 0,020/0,000625) e no §8 (440/442 → 439/441 Hz; 1,2 cm e 0,32 m/s → 1,5 cm e 0,40 m/s; força máxima 5,0 N).
- **Cadência:** 22 intervalos entre gatilhos fora de 5–40 palavras (14 com zero palavras, a caneta atropelaria a coluna); agora todos dentro, com os 116 gatilhos e a coluna intactos.
- **Letras soltas na fala** ("m v a", "k x", "k A", "x sobre A", "s", "F igual a menos k x") trocadas pelo nome das grandezas.
- **B1-7:** saiu a promessa "ainda vai render um vídeo inteiro"; ficou "vale perto do fundo de qualquer vale de energia" (sem citar vídeo).

Não entrou nada que mudasse a física, a ordem, os números dos livros ou o 3D.
