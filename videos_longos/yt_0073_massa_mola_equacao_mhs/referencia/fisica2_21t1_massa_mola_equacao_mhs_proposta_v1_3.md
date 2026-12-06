# Proposta v1.3 · Física II 2.1-T1 · Massa–mola e a equação do MHS
**yt_0073 · FÍSICA II · EP. 01** (Kaio confirmou em 2026-11-29) · Atlas F2-2.1-T1 · teoria · conteúdo completo · 2026-11-29

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Este é o primeiro vídeo no padrão: fundo 43 "fio de luz" parado, retícula de 1 u = 120 px com origem no centro, faixa de baixo livre (nada abaixo de y = −3,6 u), aparato à esquerda e conta à direita, paleta da §2.

Base:
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 3 (O oscilador harmônico)** (conferido no PDF em 2026-11-29): §3.1 Introdução (p. 39) e §3.2 Oscilações harmônicas (p. 40): (a) Soluções, (b) Linearidade e princípio de superposição (é a base do argumento do isocronismo no B3-2), (c) Interpretação física dos parâmetros, (d) Ajuste das condições iniciais. A §3.2(e) Energia e a §3.4 (MHS e MCU, notação complexa) ficam para o T2; a §3.3 (torção, pêndulos) é do T3.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13 (Movimento periódico)** (conferido no PDF em 2026-11-29; nesta edição brasileira o capítulo é o 13, não o 14): §13.1 Causas da oscilação (p. 41), §13.2 Movimento harmônico simples (p. 44), §13.4 Aplicações do MHS (p. 55, mola vertical). Os números do B3-3 são os do Exemplo 13.2 (200 N/m, 0,50 kg → 20 rad/s, 0,31 s) e os do B4-3 são os do Exemplo 13.4 (A = 0,020 m → a_max = 8,0 m/s²). A aplicação do carro é nossa.

Pacote:
- este arquivo: decisões, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação e pontos para o Kaio;
- `verificacao/verifica_21t1.py` + `saida.txt`: sympy, **56/56 OK**.

v1 já inclui a abertura de estreia pedida pelo Kaio (2026-11-29) e a ponte ensino médio → superior do padrão (§3).

Fase: proposta (questão → solução → verificação → roteiro → storyboard). Sem handoff, sem quadros-alvo renderizados, sem voz até o Kaio pedir.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Divisão do módulo 2.1 (Atlas) | **T1 (este):** sistema massa–mola, lei de Hooke, `m a = −k x`, a equação `d²x/dt² = −ω² x`, a solução `x = A cos(ωt + φ)` verificada, as duas constantes pelas condições iniciais (só os dois casos simples), período e frequência, isocronismo, relação entre x, v e a (defasagens π/2 e π), mola vertical e suspensão do carro. **T2:** energia (K ciano ↔ U magenta), fase como ângulo, `A² = x₀² + v₀²/ω²`, MHS como projeção do MCU (hélice 3D), superposição e Lissajous (harmonógrafo). **T3:** pêndulos. **T4:** pequenas oscilações num mínimo de U(x). Aqui **não** entram energia nem o círculo de referência (só como gancho, sem conta) |
| Ideia única | **"Uma força que puxa de volta na proporção do afastamento sempre dá o mesmo vaivém."** Tudo sai de `a = −(k/m) x`: o cosseno, o ω, o período sem amplitude, as defasagens |
| Abertura de estreia (Kaio, 2026-11-29: "primeiro vídeo da Física 2, muito gancho, vendedor"; "é pra apresentar o curso inteiro, vender ele como um todo, física 2 inteiro") | Este EP. 01 abre o curso: **H1 gancho frio** (três blocos, empate) → **H2 trailer do curso inteiro** (~1:35) com doze vinhetas 2D em três atos: oscilações e ondas (2.1 harmonógrafo, 2.2 taça, 2.3 pêndulos acoplados, 2.4 onda na corda, 2.5 violão, 2.6 Mach), fluidos (2.7 navio de aço, 2.8 filete da torneira) e calor e termodinâmica (2.9 moléculas, 2.10–2.11 bomba de bicicleta, 2.12 nenhum motor a 100 %, 2.13 metal × madeira); cartão `FÍSICA II` · `OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA` · `DO BLOCO NA MOLA AO MOTOR TÉRMICO` · `13 MÓDULOS · TEORIA E EXERCÍCIOS` → **A1** com a promessa do curso → **S2** vendedor. Vinhetas são silhuetas 2D simples no Manim; sem música nem efeitos novos |
| Ponte ensino médio → superior (padrão §3, Kaio 2026-11-28) | **Passo 1:** R1, cartão `COMO VOCÊ VIU NO ENSINO MÉDIO` com F = kx, x = A cos(ωt + φ), T = 2π√(m/k), selo cinza GEO. **Passo 2:** o cartão volta no canto e ganha ✓ turquesa quando cada fórmula nasce (B1-2 com o sinal de menos, B2-2, B3-1). **Passo 3:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B2-3 (duas constantes pelas condições iniciais), B3-2 (prova do isocronismo) e B4-2 (defasagens); B5-1 demonstra a frase do EM "a gravidade não muda o período" |
| Pergunta do hook | Três blocos iguais em três molas iguais, puxados 1, 2 e 3 vezes mais longe, soltos juntos: **chegam juntos ao centro**. Por que o puxão maior não demora mais? Paga no B3-2 |
| Hipóteses | mesa sem atrito; mola ideal (sem massa, obedece Hooke no trecho usado); movimento em 1D; x medido a partir do equilíbrio (mola relaxada), positivo para a direita. Amortecimento fica para o 2.2 (citado só no B5-2) |
| Condições iniciais | Só os dois casos limpos: solto do repouso em x = A (φ = 0) e peteleco no centro (φ = −π/2, A = v₀/ω). O caso geral `x₀, v₀ → A, φ` é do T2, onde a energia dá a amplitude numa linha |
| Defasagens | `v` adiantada de π/2 (um quarto de período), `a` em oposição de fase (π) a `x`, pelas identidades `−sen θ = cos(θ + π/2)` e `−cos θ = cos(θ + π)`, com a soma de arcos escrita. A palavra "fase" é apresentada como o número que desloca a curva; o significado geométrico fica no T2 |
| Notação e cores (padrão §2) | x, A, y, x₀ laranja `#D2823A`; v, v₀, ω, T, f violeta `#9C8CFF`; a, g verde `#3FE08B`; F, ΣF azul `#5AA2FF`; **k da mola azul-gelo `#9CC7FF`**; m rosa `#FF7EB6`; φ âmbar `#FFC24D`; ΔL e comprimentos fixos cinza `#B8C4DA`; números, operadores, t, d, 2π brancos; corpos aço `#7A8696` com borda na cor da grandeza (bloco com borda rosa) |
| Gráficos | Eixos sobre a retícula do fundo, origem num cruzamento. Gráfico x(t), v(t), a(t): **1 u no eixo t = T/4** (um quadradinho = um quarto de período, então a defasagem de π/2 é exatamente um quadradinho) e 1 u na vertical = pico de cada curva (escalas normalizadas, dito na tela: `PICOS: A, Aω, Aω²`). Gráfico a × x (B1-3): 1 u = 1 u |
| Layout | Aparato à esquerda (x de −7,2 a −0,4 u), gráfico embaixo do aparato quando houver (eixo t em y = −2,2 u, picos entre −3,2 e −1,2 u). **Coluna da conta** alinhada à esquerda em x = +0,6 u (1032 px), linhas até x ≤ +7,6 u (1872 px), em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 u (passo 0,75 u = 90 px; nada abaixo de −3,3). Quando uma âncora passar de 8 linhas, as de cima sobem e somem (as últimas 3 ficam) |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · MASSA–MOLA E A EQUAÇÃO DO MHS`; linha 2 (branca): título da cena. Watermark à direita. Série pública na ficha e na capa: `FÍSICA II · EP. 01 · MASSA–MOLA E A EQUAÇÃO DO MHS` |
| 3D | **Nenhum.** O massa–mola é 1D e o gráfico é 2D; o 3D da série começa no T2 (hélice do tempo e harmonógrafo) |
| `solido_3d:` | `nenhum do arsenal Blender`: bloco, mola, parede e carro são primitivas 2D no Manim |
| Gancho do próximo | S2: uma roda vertical girando com um pino; uma luz de cima projeta a sombra do pino no chão, ao lado do bloco: os dois vão e voltam **exatamente juntos**. `COINCIDÊNCIA?` e cartão `PRÓXIMO VÍDEO: ENERGIA, FASE E O CÍRCULO POR TRÁS DO MHS`. Resposta não dita; o 2.1-T2 paga com a hélice do tempo |

## 2. Questão e solução verificada

**Questão (o fio do vídeo).** Três blocos iguais presos a molas iguais, puxados 1, 2 e 3 unidades, soltos no mesmo instante, chegam ao centro juntos. Que lei de força faz o tempo de ida e volta não depender do tamanho do puxão, e qual é o movimento que ela produz?

**Solução.**

1. **Hooke.** Mola ideal: `F = −k x` (x a partir do equilíbrio). Sinal de menos = força restauradora: x > 0 ⇒ F < 0; x < 0 ⇒ F > 0. Exemplo: 6,0 N esticam 0,030 m ⇒ `k = 6,0 / 0,030 = 200 N/m`. ✔
2. **Newton.** Na horizontal só a mola faz força (peso e normal se anulam, sem atrito): `ΣF = m a ⇒ −k x = m a ⇒ a = −(k/m) x`. **Definição de MHS:** aceleração proporcional ao deslocamento e de sinal oposto, `a = −(constante)·x`. No gráfico a × x, é uma reta pela origem com inclinação −k/m. ✔
3. **Equação.** `a = d²x/dt²` ⇒ `d²x/dt² = −(k/m) x`. Como `k/m > 0`, escreve-se `ω² = k/m` e `d²x/dt² = −ω² x`. Unidades: `(N/m)/kg = (kg·m/s²)/(m·kg) = 1/s²`, então ω em 1/s (rad/s). ✔
4. **Quem resolve.** `x = cos(ωt)`: `dx/dt = −ω sen(ωt)` (regra da cadeia: a derivada de dentro é ω), `d²x/dt² = −ω·ω cos(ωt) = −ω² cos(ωt) = −ω² x`. ✔ `sen(ωt)` também. ✔
5. **Solução geral.** `x(t) = A cos(ωt + φ)`: `dx/dt = −Aω sen(ωt + φ)`, `d²x/dt² = −Aω² cos(ωt + φ) = −ω² x`. ✔ Com `ω = √(k/m)`, `m x'' = −k x`. ✔ A equação é de segunda ordem, então a família tem **duas** constantes (sympy `dsolve`: `C₁ sen ωt + C₂ cos ωt`, que é `A cos(ωt + φ)` com `A = √(C₁² + C₂²)`). ✔
6. **Condições iniciais.** Solto do repouso em x = A: `x(0) = A cos φ = A ⇒ cos φ = 1 ⇒ φ = 0`; `v(0) = −Aω sen 0 = 0`. ✔ ⇒ `x = A cos ωt`. Peteleco no centro com v₀ > 0: `x(0) = A cos φ = 0 ⇒ φ = ±π/2`; `v(0) = −Aω sen φ = v₀ > 0 ⇒ sen φ < 0 ⇒ φ = −π/2`; então `Aω = v₀ ⇒ A = v₀/ω` e `x = (v₀/ω) cos(ωt − π/2) = (v₀/ω) sen ωt`. ✔ (φ = +π/2 daria v(0) = −Aω, sentido errado. ✔)
7. **Período.** O cosseno se repete quando o argumento anda 2π: `ω(t + T) + φ = ωt + φ + 2π ⇒ ωT = 2π ⇒ T = 2π/ω = 2π√(m/k)`; `f = 1/T = ω/2π` (Hz); `ω = 2πf`. ✔ `x(t + T) = x(t)`. ✔
8. **Isocronismo (paga o hook).** A amplitude não aparece em T. Por quê: puxão ×2 ⇒ força ×2 ⇒ aceleração ×2 em cada ponto, e o caminho também é ×2: mesma duração. Formalmente, a equação é linear: se x(t) resolve, `2x(t)` resolve (`d²(2x)/dt² = 2(−ω² x) = −ω²(2x)`). ✔ Hook com m = 1,0 kg e k = 10 N/m: `T = 2π√(1,0/10) = 2π·0,316 ≈ 1,99 s`. ✔
9. **Massa e mola.** m ×4 ⇒ T ×2; k ×4 ⇒ T ÷2. ✔ Exemplo: k = 200 N/m, m = 0,50 kg: `ω = √(200/0,50) = √400 = 20 rad/s`, `f = 20/(2π) ≈ 3,18 Hz`, `T = 1/f ≈ 0,314 s` (= 2π/20). ✔
10. **x, v, a.** `v = −Aω sen(ωt + φ)`, `a = −Aω² cos(ωt + φ) = −ω² x`. |v| máximo `Aω` em x = 0; v = 0 em x = ±A; |a| máximo `Aω²` em x = ±A; a = 0 em x = 0. ✔ `cos(θ + π/2) = cos θ cos(π/2) − sen θ sen(π/2) = −sen θ` ⇒ `v = Aω cos(ωt + φ + π/2)`; `−cos θ = cos(θ + π)` ⇒ `a = Aω² cos(ωt + φ + π)`. ✔ π/2 de fase = T/4 de tempo. ✔
11. **Números.** A = 0,020 m, ω = 20 rad/s: `v_max = 0,020·20 = 0,40 m/s`; `a_max = 0,020·400 = 8,0 m/s² ≈ 0,82 g`. Conferência: `F_max = kA = 200·0,020 = 4,0 N = m a_max = 0,50·8,0 = 4,0 N`. ✔
12. **Mola vertical.** Equilíbrio: `kΔL = mg ⇒ ΔL = mg/k`. Com y para baixo a partir do equilíbrio: `ΣF = mg − k(ΔL + y) = mg − kΔL − ky = −ky`. ✔ Mesma equação, mesmo ω: a gravidade só muda o centro.
13. **Carro.** 300 kg de passageiros baixam o carro 3,0 cm: `k = mg/ΔL = 300·9,8/0,030 = 2940/0,030 = 98 000 N/m` (as quatro molas juntas como uma só). Massa sobre as molas 1200 + 300 = 1500 kg: `ω = √(98 000/1500) = √65,3 ≈ 8,08 rad/s`, `f = 8,08/2π ≈ 1,29 Hz`, `T ≈ 0,78 s`. ✔ Plausibilidade: flecha estática do carro inteiro `1500·9,8/98 000 ≈ 15 cm` e frequência de ~1,3 Hz, típicas de suspensão de passeio. Sem amortecedor o carro balançaria assim por muito tempo (gancho do 2.2, uma frase).
14. **Gancho (pago no T2).** A sombra de um ponto em MCU de raio R e velocidade angular ω é `R cos ωt`: o mesmo MHS. ✔ (não dito no vídeo)

## 3. O fio do vídeo (21 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho frio: três blocos, puxões diferentes, empate (sem fórmula) | 114 | 0:38 |
| H2 | trailer do curso inteiro (13 módulos): doze vinhetas em três atos (oscilações e ondas, fluidos, calor e termodinâmica) | 284 | 1:35 |
| A1 | bem-vindos, EP. 01, título e o jeito do curso (ensino médio → superior, conta inteira, exercícios) | 162 | 0:54 |
| R1 | ponte, passo 1: COMO VOCÊ VIU NO ENSINO MÉDIO (F = kx, x = A cos, T = 2π√(m/k)) | 134 | 0:45 |
| B1-1 | a bancada: bloco, mola, equilíbrio, eixo x | 150 | 0:50 |
| B1-2 | lei de Hooke e o sinal de menos; k = 200 N/m (✓ no cartão) | 212 | 1:11 |
| B1-3 | Newton: `a = −(k/m) x`; definição de MHS (reta a × x) | 165 | 0:55 |
| B1-4 | a equação diferencial e o nome ω² | 180 | 1:00 |
| B2-1 | quem, derivado duas vezes, volta com sinal trocado? o cosseno | 181 | 1:00 |
| B2-2 | `x = A cos(ωt + φ)` verificada (✓ no cartão) | 209 | 1:10 |
| B2-3 | o que o EM não mostra: por que duas constantes (repouso × peteleco) | 277 | 1:32 |
| B3-1 | período e frequência: `T = 2π√(m/k)` (✓ no cartão) | 182 | 1:01 |
| B3-2 | cadê a amplitude? isocronismo provado (paga o hook) | 241 | 1:20 |
| B3-3 | massa e mola: 20 rad/s, 3,18 Hz, 0,314 s | 153 | 0:51 |
| B4-1 | x, v e a no mesmo gráfico; onde cada um é máximo | 215 | 1:12 |
| B4-2 | o que o EM não mostra: π/2 e π | 201 | 1:07 |
| B4-3 | números: 0,40 m/s e 8,0 m/s² | 140 | 0:47 |
| B5-1 | mola pendurada: a gravidade só muda o centro | 191 | 1:04 |
| B5-2 | suspensão do carro: 1,3 balanço por segundo | 200 | 1:07 |
| S1 | síntese | 57 | 0:19 |
| S2 | CTA vendedor + gancho da sombra da roda | 124 | 0:41 |
| **Total** | | **3.772** | **≈ 20:57** |

(Contagem por script na fala do §5, sem as tags; 3 palavras/s. v1.1 = v1 + refino externo filtrado, ver §10; v1.2 = trailer do curso inteiro, ver §11.)

## 4. Definição ↔ figura

| # | Definição ou resultado formal | Figura própria | Âncora |
|---|---|---|---|
| D1 | Lei de Hooke `F = −k x` | bloco puxado para a direita com a seta F azul apontando para a esquerda, e depois empurrado para a esquerda com F para a direita; régua de x laranja sob o bloco; o comprimento da seta F acompanha \|x\| | B1-2 |
| D2 | MHS: `a = −(constante)·x` | gráfico a × x sobre a retícula: reta pela origem descendo (inclinação −k/m); um ponto verde-laranja anda sobre a reta enquanto o bloco vai e volta em cima | B1-3 |
| D3 | equação `d²x/dt² = −ω² x` | "roda das derivadas": quatro quadradinhos com os gráficos cos → −sen → −cos → sen em volta de um círculo, setas `d/dt` entre eles; duas setas seguidas levam do cos ao −cos | B2-1 |
| D4 | `x = A cos(ωt + φ)`: amplitude e fase | x(t) sobre a retícula com a chave laranja de altura A; a curva desliza para os lados quando φ muda (fantasma da curva com φ = 0 tracejado) | B2-2 |
| D5 | período `T = 2π√(m/k)` | x(t) com a chave violeta de um pico ao próximo, rotulada T = 4 quadradinhos | B3-1 |
| D6 | isocronismo | os três blocos do hook de volta com suas três curvas x(t) de amplitudes 0,5, 1 e 1,5 u cruzando o eixo t nos mesmos pontos | B3-2 |
| D7 | defasagens π/2 e π | três curvas x, v, a; um cursor vertical branco anda no tempo; marcas de um quadradinho entre o pico de v e o pico de x (π/2) e de dois quadradinhos entre x e a (π) | B4-2 |
| D8 | mola vertical: centro deslocado de ΔL | mola pendurada: posição relaxada (tracejada cinza), equilíbrio com ΔL (chave cinza), oscilação em torno do novo equilíbrio com régua de y laranja | B5-1 |

## 5. Storyboard âncora por âncora

Formato (como nas propostas do Cálculo III: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; no A1 e no S2 os negritos disparam título e cartão). **Tela:** aparato à esquerda (coordenadas em u do Manim, 1 u = 120 px, origem no centro; retícula do fundo nos inteiros). **Coluna:** à direita, x = +0,6 u, linhas em y = 2,5 → −2,75 (passo 0,75); cada linha `[ensina]` (a voz explica) ou `[mecânica]` (a voz diz a ação e o resultado). Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Cabeçalho linha 1: `OSCILAÇÕES E ONDAS · MASSA–MOLA E A EQUAÇÃO DO MHS`.

**Aparato padrão (B1 a B4):** parede aço em x = −6,8 (de y = 0,4 a 2,2); piso fino aço em y = 0,4 de x = −6,8 a −0,4; bloco 1 × 1 u, preenchimento `#2A3442`, borda rosa, rótulo `m` rosa no centro; equilíbrio com o centro do bloco em x = −3,5 (linha tracejada branca fina vertical, rótulo `x = 0` embaixo); mola aço em zigue-zague (10 espiras) da parede à face esquerda do bloco, rótulo `k` azul-gelo acima; amplitude na tela 1 u. Setas finas: x laranja (da linha de equilíbrio ao centro do bloco, em y = 2,4), F azul (do bloco, em y = −0,1), v violeta e a verde quando pedidas (em y = 2,9 e 2,65). Gráfico embaixo: eixo t de x = −6,8 a −0,8 em y = −2,2 (6 u = 1,5 T), rótulo `t` branco.

Fala: letras latinas como a própria letra, na caixa da tela, mas **sempre o nome da grandeza** ("a constante da mola", "a amplitude", "a aceleração"; nunca a letra `A` ou `a` soltas, que a voz leria como artigo); ω **"ômega"**, φ **"phi"** (grafias escolhidas pelo Kaio no teste de 2026-11-29: ver §9); nada de "dê dois xis dê tê dois" (vira "a derivada segunda da posição").

---

### H1 · três blocos, um compasso (gancho frio)
**Tela (sem fórmula, tela inteira):** três bancadas iguais empilhadas (pisos em y = 2,0; 0,2; −1,6), paredes em x = −6,2, equilíbrio comum em x = 0 (uma só linha tracejada branca vertical atravessando as três). Cada bloco desliza para a direita até 0,5 / 1,0 / 1,5 u e para. Contagem `3, 2, 1` pequena no topo; os três são soltos juntos e oscilam em tempo real com T = 2,0 s (m = 1,0 kg, k = 10 N/m, não escritos). A linha tracejada pisca a cada passagem simultânea pelo centro. Duas oscilações; na terceira, câmera lenta (0,25×) na chegada ao centro: os três cruzam a linha no mesmo quadro.
**Coluna (centrada no topo, y = 3,0, uma linha por vez):**
- H.1 `MESMA MASSA, MESMA MOLA` (branco) [ensina]
- H.2 `PUXÕES: 1, 2 E 3` (laranja) [ensina]
- H.3 `QUEM CHEGA PRIMEIRO?` (branco) [ensina]

**Fala:**
[curious] Três blocos iguais, três molas iguais. **A massa é a mesma, a mola é a mesma.** A única diferença está na largada: **um eu puxei um pouquinho, o outro o dobro, o outro o triplo.**
[curious] Quando eu soltar os três juntos, **quem chega primeiro no meio?** Aposta aí. O mais perto, né? Tem menos caminho.
[excited] {{Solta.}} [short pause] {{Empate.}} Os três chegam juntos, voltam juntos, chegam juntos de novo. O de longe anda três vezes mais e gasta exatamente o mesmo tempo.
[thoughtful, emphatic] {{Isso não é truque de animação.}} É uma lei profunda da natureza: a mesma que mantém o relógio no ritmo, faz uma corda de violão cantar e balança cada átomo da sua mão agora.

---

### H2 · trailer: o curso inteiro de Física II
**Tela (montagem rápida em três atos, doze vinhetas 2D no Manim, ~6 s cada, cortes secos, sem efeitos; cada vinheta em tela cheia com uma pergunta em Space Grotesk branco no topo, sem número de módulo na tela (decisão do Kaio, 2026-11-29); só o nome do ato pequeno em turquesa no canto superior esquerdo: `OSCILAÇÕES E ONDAS`, `FLUIDOS`, `CALOR E TERMODINÂMICA`):**
*Ato 1 · Oscilações e ondas (2.1–2.6)*
1. `UM PÊNDULO QUE DESENHA` (2.1) · harmonógrafo visto de cima: a caneta traça uma figura de Lissajous 3 : 2 que vai se fechando (laranja-claro).
2. `POR QUE UMA TAÇA QUEBRA COM UM SOM?` (2.2) · silhueta 2D de uma taça (aço); a borda deforma em elipse cada vez mais (modo 2), arcos finos de som chegando do lado; corta antes de quebrar.
3. `DOIS PÊNDULOS QUE PASSAM A BOLA` (2.3) · dois pêndulos ligados por uma molinha: o primeiro para enquanto o segundo ganha amplitude.
4. `A ONDA ANDA. A CORDA NÃO.` (2.4) · corda de contas brancas: um pulso corre para a direita, uma conta âmbar só sobe e desce.
5. `POR QUE O VIOLÃO SÓ TOCA CERTAS NOTAS?` (2.5) · corda presa nas duas pontas no 1º, 2º e 3º harmônicos, um depois do outro.
6. `O ESTRONDO DO AVIÃO SUPERSÔNICO` (2.6) · círculos de som deixados por um ponto mais rápido que eles; a envoltória vira um V (cone de Mach em 2D).
*Ato 2 · Fluidos (2.7–2.8)*
7. `COMO UM NAVIO DE AÇO FLUTUA?` (2.7) · casco em corte na água (linha d'água azul-clara); setinhas azuis de pressão nas paredes do casco, mais longas quanto mais fundo; a soma vira uma seta grande para cima (empuxo).
8. `POR QUE O FILETE DA TORNEIRA AFINA?` (2.8) · torneira e filete caindo; duas fatias do filete (traço fino) mostram a seção estreitando enquanto marquinhas de velocidade se espaçam.
*Ato 3 · Calor e termodinâmica (2.9–2.13)*
9. `O QUE É TEMPERATURA, LÁ NO FUNDO?` (2.9) · caixa com moléculas (bolinhas brancas) quicando; ao "aquecer", a borda da caixa passa de azul para laranja e as bolinhas andam mais rápido.
10. `POR QUE A BOMBA DE BICICLETA ESQUENTA?` (2.10–2.11) · cilindro com pistão descendo e moléculas mais rápidas; ao lado, um diagrama P × V (eixos sem números) com a curva da compressão sendo traçada.
11. `POR QUE NENHUM MOTOR CHEGA A 100%?` (2.12) · ciclo fechado no P × V (quatro arestas curvas, Carnot) percorrido por um ponto; ao lado, um motor-esquema: setas largas de calor entrando (laranja) e saindo (azul) e uma seta de trabalho (branca) mais fina que a de entrada.
12. `POR QUE O METAL PARECE MAIS FRIO QUE A MADEIRA?` (2.13) · duas placas lado a lado (aço e madeira, mesma cor de borda), uma mão estilizada (contorno) em cada; setas de calor saindo da mão, muito maiores para o metal.
Fecho: as vinhetas somem; entra no centro `FÍSICA II` (branco, grande), embaixo `OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA` (branco médio), e `DO BLOCO NA MOLA AO MOTOR TÉRMICO` (turquesa #2EE6D0); pequeno, `13 MÓDULOS · TEORIA E EXERCÍCIOS` (cinza). A bancada do H1 entra pequena embaixo, ainda oscilando.
**Coluna:** nenhuma (as perguntas são os textos de tela; cada uma é um gatilho; o último gatilho dispara o cartão).

**Fala:**
[excited] E é aqui que começa uma das partes mais bonitas da física. {{Olha só para onde esse bloco vai levar a gente.}}
[curious] **Um pêndulo que desenha sozinho** figuras perfeitas, que você vai saber prever antes de elas aparecerem.
[curious] **Uma taça de cristal que quebra com um som**, sem ninguém encostar nela: é a ressonância, a mesma que tira o sono de quem projeta prédio para terremoto.
[curious] **Dois pêndulos que ficam passando a energia** um para o outro, num jogo que vira sozinho.
[thoughtful, emphatic] **Uma onda que viaja sem que a corda saia do lugar.** Então o que anda? A energia.
[curious] **Por que um violão só toca certas notas**, e de onde vêm os harmônicos.
[excited] E **o estrondo de um avião supersônico**: um cone de pressão varrendo o chão.
[thoughtful] Depois a física mergulha. **Como um navio de aço, com milhares de toneladas, flutua** em vez de afundar, se o aço é quase oito vezes mais denso que a água?
[curious] **Por que o filete da torneira afina** enquanto cai? É uma conta de vazão, a mesma do dedo na ponta da mangueira.
[thoughtful, emphatic] E depois vem o calor. **O que é temperatura, lá no fundo?** Spoiler: é movimento, bilhões de moléculas se batendo.
[curious] **Por que a bomba de bicicleta esquenta** quando você enche o pneu, sem fogo nenhum?
[thoughtful, emphatic] **Por que nenhum motor do mundo chega a cem por cento**, por melhor que seja a engenharia? Existe uma lei da natureza proibindo.
[curious] E **por que o metal parece mais frio que a madeira**, mesmo os dois estando na mesma temperatura.
[excited] **Isso é Física Dois.** Oscilações, ondas, fluidos e termodinâmica: do bloco na mola ao motor térmico. E tudo começa agora, nessa bancada simples, com o mistério dos três blocos.

---

### A1 · bem-vindos, título e o jeito do curso
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 01` (pequeno, turquesa) sobre o título `MASSA–MOLA E A EQUAÇÃO DO MHS` e `NESTE VÍDEO: A FORÇA QUE PUXA DE VOLTA`. Em seguida, três selos lado a lado, um por gatilho: `ENSINO MÉDIO` (borda cinza GEO) → seta → `ENSINO SUPERIOR` (borda turquesa #2EE6D0), e embaixo `A CONTA INTEIRA NA TELA` e `EXERCÍCIOS EM TODO MÓDULO`. Some em ~3 s; o cabeçalho encolhe para o canto.
**Fala:**
[happy] Fala, pessoal! {{Bem-vindos ao Parallax Lab}}, e bem-vindos ao {{primeiro episódio da nossa Física Dois}}!
[thoughtful] Hoje a gente começa pelo sistema mais simples que existe: **um bloco e uma mola.** Dele sai a equação do movimento harmônico simples, e ela é a porta de entrada da primeira parte do curso, as oscilações e as ondas.
[thoughtful, emphatic] E o curso vai funcionar assim. **A gente sempre parte do que você viu no ensino médio, e sobe até o nível da faculdade**, com derivada, com equação diferencial, sem pular degrau. {{Se você está no ensino médio}}, vai sair entendendo a sua matéria de verdade. {{Se está na faculdade}}, vai ver de onde vem cada fórmula que cai na sua prova.
[thoughtful] **Toda conta aparece inteira na tela**, linha por linha, sem aquele clássico "é fácil ver" que esconde metade da álgebra. **E cada módulo fecha com um vídeo de exercícios**, do básico aos cabeludos de prova. Então já se inscreve, porque essa série vai longe. Bora?

---

### R1 · como você viu no ensino médio (ponte, passo 1)
**Tela:** cartão no centro com o selo `ENSINO MÉDIO` (borda cinza GEO, canto superior esquerdo do cartão) e o título `COMO VOCÊ VIU NO ENSINO MÉDIO`. Três fórmulas, uma por gatilho, já com as cores das grandezas: `F = k x` (em módulo), `x = A cos(ωt + φ)`, `T = 2π √(m/k)`. No último gatilho, o selo `ENSINO SUPERIOR` (borda turquesa) entra do lado com `DE ONDE ISSO VEM?`; o cartão encolhe e vai para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1 (ele volta no B1-2, B2-2 e B3-1 para ganhar o ✓).
**Coluna (dentro do cartão):**
- R.1 `F = k x` [ensina]
- R.2 `x = A cos(ωt + φ)` [ensina]
- R.3 `T = 2π √(m/k)` [ensina]
- R.4 `DE ONDE ISSO VEM?` (selo ENSINO SUPERIOR) [ensina]

**Fala:**
[thoughtful] Se você já passou pelo ensino médio, {{esse assunto não é novidade.}} Lá a gente aprende que **a força da mola é a constante vezes a deformação.**
[thoughtful] Aprende também a equação horária desse vaivém: **a posição no MHS é a amplitude vezes o cosseno de ômega t mais phi.**
[thoughtful] E aquela campeã de macete de prova: **o período é dois pi raiz de m sobre k.** Está tudo certo: o ensino médio te deu o mapa verdadeiro.
[curious] Só que lá ainda falta o cálculo, então elas precisam chegar prontas, {{sem mostrar por que é cosseno}}, e não outra curva, nem de onde brota esse dois pi. **Hoje a gente vai fazer essas fórmulas nascerem**, uma por uma, a partir de uma única lei de força. E de quebra resolver o mistério dos três blocos.

---

### B1-1 · a bancada
**Tela:** monta o aparato padrão: parede, piso, mola relaxada, bloco no equilíbrio. Linha tracejada e `x = 0`. Régua do eixo x (laranja, com seta para a direita) sob o piso, de x = −5,5 a −1,5, marquinhas a cada 0,5 u. Etiquetas pequenas surgem: `SEM ATRITO` sobre o piso, `MOLA IDEAL` sobre a mola.
**Coluna:**
- B1-1.1 `x: POSIÇÃO A PARTIR DO EQUILÍBRIO` (2,5) [ensina]
- B1-1.2 `x > 0: À DIREITA; x < 0: À ESQUERDA` (1,75) [ensina]
- B1-1.3 `SEM ATRITO; MOLA IDEAL (SEM MASSA)` (1,0) [ensina]

**Fala:**
[thoughtful] Vamos montar a nossa bancada, que vai acompanhar a série inteira. {{Uma parede, uma mola presa nela, um bloco na ponta}}, tudo numa mesa lisa.
[thoughtful] Com a mola nem esticada nem comprimida, o bloco fica parado. {{Esse ponto é o equilíbrio}}, e é dele que a gente mede tudo: **a posição x é quanto o bloco está afastado do equilíbrio.** Ali no meio ela vale zero, e agora a gente escolhe um sentido.
[thoughtful] **Para a direita, a posição é positiva; para a esquerda, negativa.** Guarda essa convenção, porque o sinal vai ser o personagem principal daqui a pouco.
[calm] E duas simplificações honestas: **a mesa não tem atrito, e a mola não tem massa**: ela só faz força, sem gastar força para acelerar as próprias espiras. No mundo real o atrito existe, e ele vai ganhar um módulo só dele, o das oscilações amortecidas. Hoje a gente quer o movimento puro.

---

### B1-2 · a lei de Hooke
**Tela:** o bloco é puxado para x = +1 u: seta F azul para a esquerda saindo do bloco, comprimento proporcional a \|x\|; puxa mais (x = +1,5): a seta cresce na mesma proporção. Depois empurra para x = −1: seta F para a direita. Em seguida, um dinamômetro (gancho + mostrador simples) puxa o bloco com `6,0 N` e a régua mostra `0,030 m`. **Ponte (passo 2):** no gatilho da B1-2.2, o cartão `ENSINO MÉDIO` volta pequeno no canto superior direito com `F = k x`; ganha o sinal de menos (glyph map) e um ✓ turquesa.
**Coluna:**
- B1-2.1 `F = −k x` (F voa da seta) (2,5) [ensina]
- B1-2.2 `x > 0 ⇒ F < 0;  x < 0 ⇒ F > 0` (1,75) [ensina]
- B1-2.3 `k = |F| / |x|` (1,0) [mecânica]
- B1-2.4 `k = 6,0 N / 0,030 m` (0,25) [mecânica]
- B1-2.5 `k = 200 N/m` (−0,5) [mecânica]
- B1-2.6 `k: NEWTONS POR METRO DE DEFORMAÇÃO` (−1,25) [ensina]

**Fala:**
[thoughtful] {{Agora puxa o bloco para a direita.}} A mola estica e puxa ele de volta, para a esquerda. {{Puxa o dobro, ela puxa o dobro.}} Essa é **a lei de Hooke: a força da mola é menos a constante da mola vezes a posição.**
[thoughtful, emphatic] E esse sinal de menos é a parte mais importante da fórmula. **Se o bloco está à direita, a força aponta para a esquerda; se está à esquerda, aponta para a direita.** Daí o nome: {{força restauradora.}} Se fosse sinal de mais, o bloco fugiria sem voltar. No ensino médio ela vem em módulo; aqui o sinal é o protagonista: é ele que faz nascer o cosseno.
[thoughtful] Como medir a constante? **Divide a força pela deformação.** {{Pendura um dinamômetro}}, puxa com **seis newtons**, e a mola estica três centímetros.
[thoughtful] Passa os centímetros para metros, faz a divisão, e chega em **duzentos newtons por metro.**
[calm] A leitura física é direta: **para cada metro de deformação, a mola reage com duzentos newtons.** Mola dura, constante grande; mola macia, constante pequena, mesmo que uma mola curta nem estique um metro inteiro. E vale lembrar a hipótese do regime elástico: estica além do limite e a mola deforma de vez. A gente trabalha {{no trecho em que ela sempre volta ao normal.}}

---

### B1-3 · Newton e a definição de MHS
**Tela:** aparato em cima; embaixo à esquerda, eixos a × x sobre a retícula (origem em (−3,5, −2,0), x de −2 a 2 u, a de −1,5 a 1,5 u), reta pela origem descendo com inclinação −0,75 na tela (cor: verde, traço fino). Um ponto marca (x, a) do bloco enquanto ele oscila devagar: anda para cima e para baixo da reta. Seta a verde aparece no bloco junto com F.
**Coluna:**
- B1-3.1 `ΣF = m a` (2,5) [ensina]
- B1-3.2 `−k x = m a` (F voa da linha B1-2.1) (1,75) [mecânica]
- B1-3.3 `a = −(k/m) x` (glyph map: m atravessa a igualdade) (1,0) [mecânica]
- B1-3.4 moldura: `MHS: a = −(CONSTANTE) · x` (0,0) [ensina]

**Fala:**
[thoughtful] A mola dá a força; quem diz o que a força faz é **a segunda lei de Newton: força resultante é massa vezes aceleração.** Na horizontal, a única força é a da mola: {{o peso e a normal se cancelam}}, e não tem atrito.
[thoughtful] Então **menos a constante da mola vezes a posição é igual à massa vezes a aceleração.** Agora é só isolar a aceleração.
[thoughtful] **Passa a massa dividindo**, e sobra a razão entre a mola que puxa e a massa que resiste, vezes menos a posição.
[thoughtful, emphatic] {{No gráfico da aceleração contra a posição}}, é uma reta descendo pela origem: quanto maior o desvio, mais forte a volta. **Esse é o movimento harmônico simples:** qualquer movimento em que a aceleração é proporcional à posição, com sinal trocado. [short pause] {{Guarda essa definição}}, porque ela nem fala de mola: de dois átomos vibrando numa molécula até um prédio balançando no vento, quase todo sistema perto do equilíbrio obedece a essa mesma reta quando o desvio é pequeno.

---

### B1-4 · a equação diferencial
**Tela:** foco na coluna. Uma chave branca sob `a` em B1-3.3 com a etiqueta `= d²x/dt²` (a aceleração é a derivada segunda da posição). No fim, a linha B1-4.6 ganha moldura e o título `EQUAÇÃO DO MHS`.
**Coluna:**
- B1-4.1 `a = d²x/dt²` (2,5) [ensina]
- B1-4.2 `d²x/dt² = −(k/m) x` (1,75) [mecânica]
- B1-4.3 `k/m > 0 ⇒ ω² = k/m` (1,0) [ensina]
- B1-4.4 `[k/m] = (N/m)/kg` (0,25) [mecânica]
- B1-4.5 `= (kg·m/s²)/(m·kg) = 1/s²` (−0,5) [mecânica]
- B1-4.6 moldura: `d²x/dt² = −ω² x` (−1,5) [ensina]

**Fala:**
[thoughtful] Só que a aceleração não é um número qualquer: **ela é a derivada segunda da posição no tempo**, o quanto a velocidade muda, que já é o quanto a posição muda. {{No gráfico, é o quanto a curva da posição se dobra.}} Com o bloco à direita, ela se dobra para baixo, de volta para o eixo; à esquerda, para cima.
[thoughtful] Trocando, **a derivada segunda da posição é igual a menos a constante da mola sobre a massa, vezes a própria posição.** {{Repara na mudança de nível}}: a incógnita agora não é mais um número, é uma função inteira do tempo.
[thoughtful] Como constante da mola e massa são positivas, essa razão é positiva, e a gente batiza ela de **ômega ao quadrado.** Escrever com esse quadrado já grava na notação que ela nunca fica negativa; já já vocês vão ver por que esse nome cai como uma luva.
[thoughtful] E a unidade? **Newton por metro, dividido por quilograma.**
[thoughtful] Newton é quilograma metro por segundo ao quadrado, **o quilograma e o metro cancelam e sobra um sobre segundo ao quadrado.** Tirando a raiz, o ômega sai em um por segundo. Guarda essa pista.
[calm, satisfied] **A equação do movimento harmônico simples:** a derivada segunda da posição é menos ômega ao quadrado vezes a posição.

---

### B2-1 · quem, derivado duas vezes, volta com sinal trocado?
**Tela:** a "roda das derivadas" no palco: quatro painéis pequenos em cruz (cada um com eixos sobre a retícula, 2 u de largura), com os gráficos de cos, −sen, −cos, sen; setas curvas `d/dt` brancas ligando um ao próximo no sentido horário. No gatilho de B2-1.4, as duas setas cos → −sen → −cos acendem juntas.
**Coluna:**
- B2-1.1 `QUEM, DERIVADO DUAS VEZES, VOLTA COM −ω²?` (2,5) [ensina]
- B2-1.2 `x = cos(ωt)` (1,75) [ensina]
- B2-1.3 `dx/dt = −ω sen(ωt)` (1,0) [mecânica]
- B2-1.4 `d²x/dt² = −ω · ω cos(ωt)` (0,25) [mecânica]
- B2-1.5 `= −ω² cos(ωt) = −ω² x ✔` (−0,5) [mecânica]
- B2-1.6 `x = sen(ωt): d²x/dt² = −ω² sen(ωt) ✔` (−1,25) [ensina]

**Fala:**
[curious] Então a pergunta virou um quebra-cabeça: **qual função, derivada duas vezes, volta a ser ela mesma, com o sinal trocado e multiplicada por ômega ao quadrado?**
[thoughtful] {{Exponencial real não serve}}: derivando duas vezes, o sinal sempre volta igual, nunca trocado. {{Polinômio também não}}: cada derivada derruba o grau. Mas tem uma família do cálculo feita sob medida para isso. **Testa o cosseno de ômega t.** E acompanha o que cada derivada faz.
[thoughtful] **Derivou uma vez**, vira menos seno, e pela regra da cadeia sai um ômega lá de dentro.
[thoughtful] **Derivou de novo**: o seno vira cosseno, e sai mais um ômega.
[thoughtful, emphatic] **Menos ômega ao quadrado vezes o cosseno, que é menos ômega ao quadrado vezes a própria posição.** Fechou! {{Olha a roda na tela}}: dois passos de derivada, meia volta nela, levam o cosseno direto no menos cosseno. É exatamente o sinal trocado que a mola pediu.
[thoughtful] E **o seno também funciona**, pela mesma roda. Isso já responde por que esse movimento se chama harmônico: a solução é uma onda de seno e cosseno, igualzinha a uma nota pura de música.

---

### B2-2 · a solução geral
**Tela:** gráfico x(t) embaixo do aparato (eixo t em y = −2,2, 1 u = T/4, pico 1 u), curva laranja; o bloco em cima oscila sincronizado com um ponto que percorre a curva. Na B2-2.5, chave laranja vertical do eixo ao pico com `A`; depois a curva desliza para a direita e para a esquerda com φ variando (fantasma tracejado da curva com φ = 0) e volta. **Ponte (passo 2):** na B2-2.4, o cartão `ENSINO MÉDIO` volta no canto com `x = A cos(ωt + φ)` e ganha o ✓.
**Coluna:**
- B2-2.1 `x(t) = A cos(ωt + φ)` (2,5) [ensina]
- B2-2.2 `dx/dt = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B2-2.3 `d²x/dt² = −A ω² cos(ωt + φ)` (1,0) [mecânica]
- B2-2.4 `= −ω² · A cos(ωt + φ) = −ω² x ✔` (0,25) [mecânica]
- B2-2.5 `A: AMPLITUDE (m)` (−0,5) [ensina]
- B2-2.6 `ω = √(k/m): FREQUÊNCIA ANGULAR (rad/s)` (−1,25) [ensina]
- B2-2.7 `φ: CONSTANTE DE FASE (rad)` (−2,0) [ensina]

**Fala:**
[thoughtful] Juntando tudo, a solução geral se escreve assim: **a posição é a amplitude vezes o cosseno de ômega t mais phi.**
[thoughtful] Vamos conferir sem confiar em ninguém. **A primeira derivada**: menos amplitude vezes ômega vezes o seno, mesma regra da cadeia de antes.
[thoughtful] **A segunda**: menos amplitude vezes ômega ao quadrado vezes o cosseno.
[thoughtful, emphatic] **E isso é menos ômega ao quadrado vezes a própria posição.** {{Vale para qualquer amplitude e qualquer phi!}} {{E olha o cartão do ensino médio ganhando o selo}}: é a mesma fórmula, só que agora não foi decorada. É a resposta que a própria mola exige.
[thoughtful] Agora os nomes. **A amplitude é o afastamento máximo**, a altura da curva, sempre positiva, em metros.
[thoughtful] **Ômega, a raiz da constante da mola sobre a massa, é a frequência angular**, em radianos por segundo, já que ômega t é o ângulo lá dentro do cosseno. E repara: quem fixa o ômega é a mola e o bloco, não a sua mão.
[curious] Já **o phi é a constante de fase**: ele não muda o formato, {{só desliza a curva para os lados}}, marcando em que ponto do vaivém o cronômetro começou. O ômega é a identidade da bancada; a amplitude e o phi contam como você deu a largada.

---

### B2-3 · por que duas constantes
**Tela:** dois experimentos lado a lado no palco (duas bancadas menores, pisos em y = 2,0 e −0,6, gráfico mini de cada uma à direita do bloco, x de −3,2 a −0,6). (1) bloco segurado em x = A e solto: curva começa no pico. (2) bloco parado no centro leva um peteleco para a direita (seta violeta `v₀`): curva começa no zero subindo. **Ponte (passo 3):** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (borda turquesa) no topo do palco por ~3 s no início da âncora.
**Coluna:**
- B2-3.1 `SOLTO DO REPOUSO EM x = A:` (2,5) [ensina]
- B2-3.2 `x(0) = A cos φ = A ⇒ cos φ = 1 ⇒ φ = 0` (1,75) [mecânica]
- B2-3.3 `v(0) = −A ω sen 0 = 0 ✔  ⇒  x = A cos(ωt)` (1,0) [mecânica]
- B2-3.4 `PETELECO NO CENTRO, v₀ > 0:` (0,25) [ensina]
- B2-3.5 `x(0) = A cos φ = 0 ⇒ φ = ±π/2` (−0,5) [mecânica]
- B2-3.6 `v(0) = −A ω sen φ = v₀ > 0 ⇒ sen φ < 0 ⇒ φ = −π/2` (−1,25) [mecânica]
- B2-3.7 `A ω = v₀ ⇒ A = v₀/ω` (−2,0) [mecânica]
- B2-3.8 `x = (v₀/ω) cos(ωt − π/2) = (v₀/ω) sen(ωt)` (−2,75) [ensina]

**Fala:**
[thoughtful] Agora uma coisa que {{o ensino médio não costuma mostrar.}} Por que a solução tem duas constantes livres, amplitude e phi? No cálculo, sair da derivada segunda pede duas integrações; na física, {{a aceleração sozinha não diz de onde o bloco partiu nem com que velocidade.}} Você precisa contar as duas coisas. {{Vamos ver dois jeitos de começar.}}
[thoughtful] **Primeiro: seguro o bloco na amplitude e solto, sem empurrar.** Olhando o cronômetro no instante zero.
[thoughtful] **A posição em zero é a amplitude vezes o cosseno de phi, e tem que dar a própria amplitude.** O cosseno de phi é um, então phi é zero.
[thoughtful] **A velocidade no zero dá zero**, que é exatamente o "solto sem empurrar". A posição fica a amplitude vezes o cosseno de ômega t: a curva começa lá no pico.
[curious] **Segundo jeito: o bloco está parado no centro e leva um peteleco para a direita.** Agora ele sai da origem já correndo.
[thoughtful] **Posição zero no começo**: o cosseno de phi é zero, então phi é mais ou menos pi sobre dois. Qual dos dois?
[thoughtful] Quem desempata é a velocidade, que traz aquele menos da derivada do cosseno. **Ela tem que ser positiva, então o seno de phi tem que ser negativo: phi é menos pi sobre dois.** O outro sinal mandaria o bloco para o lado errado.
[thoughtful] E **a amplitude vezes ômega é a velocidade do peteleco**: a amplitude é essa velocidade dividida por ômega. Peteleco mais forte, vai mais longe.
[calm, satisfied] **E cosseno com menos pi sobre dois é o seno.** Os dois jeitos de começar são o mesmo movimento, só com o relógio disparado em pontos diferentes. É isso que o phi guarda.

---

### B3-1 · período e frequência
**Tela:** gráfico x(t) com φ = 0; chave violeta horizontal de um pico ao próximo, `T`, cobrindo exatamente 4 quadradinhos da retícula; o bloco em cima faz uma ida e volta completa enquanto um ponto percorre a chave. **Ponte (passo 2):** na B3-1.4, o cartão `ENSINO MÉDIO` volta com `T = 2π √(m/k)` e ganha o ✓; fica no canto até o fim da âncora.
**Coluna:**
- B3-1.1 `O cos SE REPETE A CADA 2π` (2,5) [ensina]
- B3-1.2 `ω(t + T) + φ = ωt + φ + 2π` (1,75) [mecânica]
- B3-1.3 `ωT = 2π ⇒ T = 2π/ω` (1,0) [mecânica]
- B3-1.4 `T = 2π √(m/k)` (glyph map: 1/√(k/m) vira √(m/k)) (0,25) [mecânica]
- B3-1.5 `f = 1/T = ω/2π   [f] = 1/s = Hz` (−0,5) [ensina]
- B3-1.6 `ω = 2π f` (−1,25) [ensina]

**Fala:**
[thoughtful] Agora, quanto tempo dura uma ida e volta? **O cosseno se repete toda vez que o ângulo dentro dele anda dois pi.**
[thoughtful] Então, quando o relógio avança um período inteiro, **o argumento tem que ter andado exatamente dois pi.**
[thoughtful] {{O phi cancela dos dois lados}}, o ômega t também, e sobra **ômega vezes o período igual a dois pi: o período é dois pi sobre ômega.**
[thoughtful, emphatic] Trocando o ômega pela raiz da constante da mola sobre a massa, **o período é dois pi vezes a raiz da massa sobre a constante da mola.** A fração inverte porque o ômega dividia. [short pause] {{E aí está ela}}: a fórmula do ensino médio, dois pi raiz de m sobre k, agora com certidão de nascimento. E o dois pi vem do ciclo do cosseno.
[thoughtful] **A frequência é o inverso: quantas idas e voltas cabem num segundo**, medida em hertz.
[calm] E daí sai o nome do ômega: **ele é dois pi vezes a frequência.** É a frequência contada em radianos, como se cada ida e volta fosse uma volta completa num círculo. Esse círculo vai voltar, prometo.

---

### B3-2 · cadê a amplitude? (paga o hook)
**Tela:** as três bancadas do H1 voltam, menores, à esquerda (pisos em y = 2,4; 1,2; 0,0); embaixo, um só gráfico com as três curvas x(t) de amplitude 0,5, 1 e 1,5 u (laranja-claro `#F2A65E`, laranja `#D2823A`, laranja-escuro `#B8692E`, mesma família da superposição do padrão), cruzando o eixo t nos mesmos pontos (marquinhas brancas nos cruzamentos, um a cada 2 quadradinhos). **Ponte (passo 3):** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no topo do palco no gatilho da B3-2.4 (a prova pela linearidade).
**Coluna:**
- B3-2.1 `T = 2π √(m/k): CADÊ O A?` (o T voa de B3-1.4) (2,5) [ensina]
- B3-2.2 `PUXÃO ×2 ⇒ F ×2 ⇒ a ×2` (1,75) [ensina]
- B3-2.3 `CAMINHO ×2 COM ACELERAÇÃO ×2 ⇒ MESMO TEMPO` (1,0) [ensina]
- B3-2.4 `d²(2x)/dt² = 2(−ω² x) = −ω² (2x) ✔` (0,25) [mecânica]
- B3-2.5 moldura: `ISOCRONISMO: T NÃO DEPENDE DE A` (−0,75) [ensina]
- B3-2.6 `m = 1,0 kg,  k = 10 N/m:` (−1,75) + `T = 2π √(1,0/10) = 2π √0,10 ≈ 2π · 0,316 ≈ 1,99 s` (−2,5), as duas no mesmo gatilho, uma depois da outra [mecânica] (v1.3: degrau novo)

**Fala:**
[curious] E agora volta na bancada do começo. **Olha a fórmula do período: massa, constante da mola, dois pi. Cadê a amplitude?** Não está lá. O período não depende do puxão.
[thoughtful] Dá para sentir por quê. **Puxa o dobro: a força da mola dobra, e a aceleração dobra.** Em cada trecho equivalente do caminho, o bloco de longe é empurrado com o dobro da força e chega com o dobro da velocidade do bloco de perto.
[thoughtful, emphatic] **Ele tem o dobro do caminho, mas corre com o dobro da aceleração, e as duas coisas se compensam certinho.** O dobro da distância com o dobro da velocidade leva exatamente o mesmo tempo. {{Chegam juntos.}}
[thoughtful] No ensino médio a gente só aceita que a amplitude não está na fórmula. Aqui dá para provar, porque a equação é linear: **se a posição resolve a equação, o dobro dela também resolve**, porque a derivada do dobro é o dobro da derivada. Isso só funciona porque a força é proporcional à posição; com uma força proporcional ao quadrado da posição, cada puxão teria um período diferente.
[calm, satisfied] **Isso tem nome: isocronismo.** É essa propriedade que torna tão confiável o cristal de quartzo dos relógios e dos computadores: a vibração pode variar um pouquinho de amplitude, e o tique-taque continua cravado no mesmo ritmo.
[thoughtful] E a bancada do começo? **Bloco de um quilo, mola de dez newtons por metro: dá quase dois segundos** por ida e volta, para os três.

---

### B3-3 · massa e mola
**Tela:** duas bancadas (pisos em y = 2,0 e 0,0): em cima, bloco de massa m; embaixo, bloco maior (1,4 × 1,4 u, borda rosa mais grossa, rótulo `4m`), mesma mola. Soltos juntos: o de baixo faz uma ida e volta enquanto o de cima faz duas. Depois troca: mesma massa, mola mais dura (`4k`, espiras mais grossas), que oscila duas vezes mais rápido.
**Coluna:**
- B3-3.1 `k = 200 N/m,  m = 0,50 kg` (2,5) [ensina]
- B3-3.2 `ω = √(200 / 0,50) = √400 = 20 rad/s` (1,75) [mecânica]
- B3-3.3 `f = 20 / 2π ≈ 20 / 6,28 ≈ 3,18 Hz` (1,0) [mecânica] (v1.3: degrau novo)
- B3-3.4 `T = 1/f ≈ 0,314 s` (0,25) [mecânica]
- B3-3.5 `m ×4 ⇒ T ×2;   k ×4 ⇒ T ÷2` (−0,5) [ensina]

**Fala:**
[thoughtful] Vamos pôr número. **Aquela mola de duzentos newtons por metro, com um bloco de meio quilo.** Começa pelo ômega, o ritmo angular do conjunto.
[thoughtful] **Duzentos dividido por meio dá quatrocentos, e a raiz de quatrocentos é vinte radianos por segundo.** Agora passa de radianos para voltas completas.
[thoughtful] **Dividindo por dois pi, mais ou menos três vírgula dezoito hertz**: umas três idas e voltas por segundo.
[thoughtful] **E o período é o inverso: uns trinta e um centésimos de segundo.** Rápido, mas o olho ainda acompanha.
[thoughtful, emphatic] Agora repara na raiz. **Quadruplica a massa e o período só dobra. Quadruplica a constante da mola e o período cai pela metade.** {{Massa deixa lento}}, porque é inércia: custa mais mudar a velocidade. {{Mola dura deixa rápido}}, porque puxa mais forte. É por isso que uma régua presa na mesa vibra mais rápido quando você encurta o pedaço solto: ela fica mais dura e com menos massa balançando.

---

### B4-1 · x, v e a no mesmo gráfico
**Tela:** aparato em cima com as três setas (x laranja, v violeta, a verde) acompanhando o bloco; gráfico embaixo com as três curvas na mesma escala normalizada (pico = 1 u cada; etiqueta pequena `PICOS: A, Aω, Aω²` ao lado do eixo). Um cursor vertical branco anda no tempo, sincronizado com o bloco. Pausas: (1) bloco na ponta direita: x no pico, v = 0, a no vale; (2) bloco passando pelo centro para a esquerda: x = 0, v no vale (máxima para a esquerda), a = 0.
**Coluna:**
- B4-1.1 `x(t) = A cos(ωt + φ)` (2,5) [ensina]
- B4-1.2 `v(t) = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B4-1.3 `a(t) = −A ω² cos(ωt + φ) = −ω² x(t)` (1,0) [mecânica]
- B4-1.4 `NA PONTA (x = ±A): v = 0,  |a| = A ω²` (0,25) [ensina]
- B4-1.5 `NO CENTRO (x = 0): |v| = A ω,  a = 0` (−0,5) [ensina]

**Fala:**
[thoughtful] Agora a gente tem as três personagens juntas. **A posição é o cosseno**, marcando onde o bloco está a cada instante.
[thoughtful] **A velocidade é a primeira derivada: menos amplitude vezes ômega vezes o seno.** {{Derivando mais uma vez, fecha o trio.}}
[thoughtful] **E a aceleração, a segunda: menos ômega ao quadrado vezes a posição**, a mesma reta do começo, agora em função do tempo.
[thoughtful, emphatic] Olha a bancada parada na ponta. **O bloco está no afastamento máximo, a velocidade é zero, ele está virando, e a aceleração é a maior de todas**, apontando de volta. É a hora em que a mola está mais esticada; se a aceleração também zerasse ali, ele nunca sairia da ponta.
[thoughtful, emphatic] E agora no centro. **A mola está relaxada, a força é zero, então a aceleração é zero. E é justamente aí que o bloco passa mais rápido**: a velocidade máxima é amplitude vezes ômega.
[curious] {{Parece contraditório, né?}} Aceleração zero e velocidade máxima no mesmo lugar. Mas a aceleração mede a mudança da velocidade, não o valor dela. {{A mola passou o caminho inteiro acelerando o bloco para o centro}}; quando ele chega, ela para de empurrar, e ele passa no embalo. {{Daí em diante ela começa a frear.}} Bem nessa virada, entre ganhar velocidade e perder, a velocidade bate no pico.

---

### B4-2 · quem vem antes de quem
**Tela:** só o gráfico, maior (eixo t de −6,8 a +6,8? não: o palco esquerdo cresce para x de −7,2 a −0,4 e as curvas ganham mais 2 quadradinhos). Marcas: pico de v, depois pico de x um quadradinho à frente (chave branca `T/4 = π/2`); pico de x e vale de a no mesmo instante (chave `T/2 = π` entre o pico de x e o pico de a). **Ponte (passo 3):** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no início da âncora.
**Coluna:**
- B4-2.1 `cos(θ + π/2) = cos θ cos(π/2) − sen θ sen(π/2)` (2,5) [mecânica]
- B4-2.2 `= cos θ · 0 − sen θ · 1 = −sen θ` (1,75) [mecânica]
- B4-2.3 `v(t) = A ω cos(ωt + φ + π/2)` (1,0) [mecânica]
- B4-2.4 `−cos θ = cos(θ + π)` (0,25) [mecânica]
- B4-2.5 `a(t) = A ω² cos(ωt + φ + π)` (−0,5) [mecânica]
- B4-2.6 moldura: `v ADIANTADA DE π/2 (T/4); a EM OPOSIÇÃO A x (π)` (−1,5) [ensina]

**Fala:**
[curious] {{Repara que as três curvas têm o mesmo formato, só deslocadas.}} No ensino médio elas aparecem como três fórmulas separadas; {{aqui elas são a mesma curva, andando no tempo.}} Dá para dizer exatamente quanto. **Usa a fórmula do cosseno da soma, com pi sobre dois.** Abre no produto dos cossenos menos o dos senos.
[thoughtful] **O cosseno de pi sobre dois é zero, o seno é um, e sobra menos seno.** Esse menos seno da velocidade é um cosseno adiantado de pi sobre dois.
[thoughtful] **Então a velocidade é amplitude vezes ômega vezes o cosseno, com pi sobre dois a mais na fase.** Agora o mesmo truque com o menos cosseno.
[thoughtful] **E o menos cosseno é um cosseno com pi a mais**: andar meia volta troca o sinal.
[thoughtful] **A aceleração fica com pi a mais.** {{Agora olha isso no gráfico.}}
[thoughtful, emphatic] E faz todo sentido físico: **a velocidade chega ao pico um quarto de período antes da posição**, exatamente um quadradinho, porque primeiro o bloco dispara no centro e só depois alcança a ponta. {{E a aceleração está sempre do lado oposto da posição}}: quando uma está no topo, a outra está no fundo. Vale para qualquer oscilador harmônico, de bloco a circuito elétrico.

---

### B4-3 · números
**Tela:** aparato com o bloco de 0,50 kg e a mola de 200 N/m (rótulos); régua mostra a amplitude `0,020 m`. Setas máximas: v no centro, a na ponta, com os valores escritos ao lado das setas quando calculados. Ao lado da seta a, um mini-ícone de `g` (seta verde mais longa, para comparar).
**Coluna:**
- B4-3.1 `A = 0,020 m,  ω = 20 rad/s` (2,5) [ensina]
- B4-3.2 `v_max = A ω = 0,020 · 20 = 0,40 m/s` (1,75) [mecânica]
- B4-3.3 `a_max = A ω² = 0,020 · 20²` (1,0) + `= 0,020 · 400 = 8,0 m/s²` (0,25), as duas no mesmo gatilho; as linhas seguintes descem 0,75 [mecânica] (v1.3: degrau novo)
- B4-3.4 `8,0 / 9,8 ≈ 0,82 g` (0,25) [ensina]
- B4-3.5 `F_max = k A = 200 · 0,020 = 4,0 N` (−0,5) [mecânica]
- B4-3.6 `= m a_max = 0,50 · 8,0 = 4,0 N ✔` (−1,25) [mecânica]

**Fala:**
[thoughtful] Volta para o bloco de meio quilo, **e puxa só dois centímetros.** Com o mesmo ômega de vinte, vem a primeira conta.
[thoughtful] **A velocidade máxima é amplitude vezes ômega: quarenta centímetros por segundo**, lá no centro. Já na aceleração, o ômega entra ao quadrado.
[thoughtful] **A aceleração máxima, amplitude vezes ômega ao quadrado: oito metros por segundo ao quadrado**, na ponta.
[curious] Olha esse tranco: **é quase uma gravidade inteira.** Num puxão de dois centímetros! É o ômega ao quadrado: por isso o cone de um alto-falante e as peças de um motor sofrem acelerações brutais vibrando poucos milímetros.
[thoughtful] Vamos conferir por outro caminho, pela mola. **A força máxima da mola é a constante vezes a amplitude: quatro newtons.** E agora pela segunda lei de Newton.
[calm, satisfied] **E massa vezes aceleração máxima também dá quatro newtons.** As duas pontas da conta se encontram.

---

### B5-1 · e se a mola estiver pendurada?
**Tela:** a bancada gira 90° para a vertical: suporte em cima (y = 2,6), mola pendurada, bloco embaixo. Três estados: (1) mola relaxada sem bloco (ponta tracejada cinza); (2) bloco pendurado em equilíbrio, mais baixo: chave cinza `ΔL`; seta do peso `mg` (rótulo: m rosa, g verde, seta azul) e força da mola `kΔL` iguais; (3) puxa para baixo e solta: oscila em torno do novo equilíbrio, régua laranja `y` com zero nele.
**Coluna:**
- B5-1.1 `EQUILÍBRIO: k ΔL = m g ⇒ ΔL = m g / k` (2,5) [ensina]
- B5-1.2 `y PARA BAIXO, A PARTIR DO EQUILÍBRIO` (1,75) [ensina]
- B5-1.3 `ΣF = m g − k (ΔL + y)` (1,0) [mecânica]
- B5-1.4 `= m g − k ΔL − k y` (0,25) [mecânica]
- B5-1.5 `= −k y   (m g − k ΔL = 0)` (glyph map: m g e −k ΔL se anulam) (−0,5) [mecânica]
- B5-1.6 moldura: `MESMO ω = √(k/m): A GRAVIDADE SÓ MUDA O CENTRO` (−1,5) [ensina]

**Fala:**
[curious] E se a mola estiver pendurada, como num brinquedo de bebê? Agora a gravidade entra no jogo. Será que muda o ritmo?
[thoughtful] **Pendura o bloco: a mola estica até a força dela segurar o peso.** Esse esticamento é o peso dividido pela constante da mola.
[thoughtful] O truque é **medir a posição a partir desse novo equilíbrio**, para baixo positivo, e somar as forças num desvio qualquer.
[thoughtful] **Força resultante: o peso para baixo, menos a mola, que agora está esticada o equilíbrio mais a posição.** A folga fixa somada ao desvio extra.
[thoughtful] **Distribui a constante da mola.** E olha os dois primeiros termos, lembrando do equilíbrio.
[thoughtful, emphatic] **O peso e a força da mola no equilíbrio se cancelam**, e sobra só menos a constante da mola vezes a posição. A mesma lei de Hooke de antes!
[calm, satisfied] **Mesma equação, mesmo ômega, mesmo período.** Como o peso é constante, ele só gasta uma fatia fixa da mola e {{desce o centro do vaivém}}: até na Lua essa mola oscilaria no mesmo período. Deitada ou em pé, tanto faz. Aquela frase do ensino médio, "a gravidade não muda o período da mola", acabou de ser demonstrada.

---

### B5-2 · a suspensão do carro
**Tela:** sedã de perfil com contorno suavizado (carroceria escura com borda rosa, janelas, rodas com aro e raios, uma mola por eixo do cubo à carroceria), estrada em y = −0,4. Quatro pessoas (círculos + retângulos simples, cinza) entram; o carro desce 3,0 cm (exagerado na tela para 0,3 u, com chave cinza `ΔL = 3,0 cm`). Depois o carro passa numa lombada e balança em torno do equilíbrio, com o período da conta (0,78 s, em tempo real), quatro balanços e para por corte (sem amortecimento desenhado).
**Coluna:**
- B5-2.1 `+300 kg ⇒ O CARRO DESCE 3,0 cm` (2,5) [ensina]
- B5-2.2 `k = m g / ΔL = 300 · 9,8 / 0,030` (1,75) [mecânica]
- B5-2.3 `= 2940 / 0,030 = 98 000 N/m` (1,0) [mecânica]
- B5-2.4 `MASSA SOBRE AS MOLAS: 1200 + 300 = 1500 kg` (0,25) [mecânica]
- B5-2.5 `ω = √(98 000 / 1500) = √65,3 ≈ 8,08 rad/s` (−0,5) [mecânica]
- B5-2.6 `f = 8,08 / 2π ≈ 1,29 Hz;  T ≈ 0,78 s` (−1,25) [mecânica]

**Fala:**
[curious] Agora uma aplicação que todo mundo já sentiu. **Quatro pessoas entram num carro, uns trezentos quilos, e ele afunda três centímetros.**
[thoughtful] As quatro molas juntas funcionam como uma só, e a gente mede a constante dela igualzinho ao dinamômetro: **peso dividido pela deformação.** Quase três mil newtons em três centímetros.
[thoughtful] **Dá noventa e oito mil newtons por metro.** É uma mola duríssima, como tem que ser para segurar um carro.
[thoughtful] E atenção à pegadinha de prova: na lombada quem balança é o conjunto inteiro, **mil e duzentos quilos de carro mais os trezentos de gente.** São mil e quinhentos quilos na conta do ômega.
[thoughtful] **Raiz da constante sobre a massa: uns oito radianos por segundo.** Divide por dois pi para contar as voltas.
[thoughtful, emphatic] **Isso dá mais ou menos uma vez e um terço por segundo.** {{Quem já passou numa lombada conhece esse balanço}}: é bem esse ritmo. E os engenheiros escolhem essa faixa de propósito, perto do ritmo de uma caminhada tranquila, que o corpo tolera bem.
[curious] Só que, se fosse só a mola, o carro ia ficar balançando por um bom tempo depois de cada buraco. {{Quem impede isso é o amortecedor}}, e ele vai ganhar um módulo inteiro.

---

### S1 · síntese
**Tela:** limpa (só a retícula); três linhas centradas.
**Coluna (centro da tela):**
- S.1 `FORÇA QUE PUXA DE VOLTA: a = −ω² x` (1,5)
- S.2 `RESPOSTA: x = A cos(ωt + φ),  ω = √(k/m)` (0,25)
- S.3 `RITMO: T = 2π √(m/k), SEM A AMPLITUDE` (−1,0)

**Fala:**
[calm, satisfied] Então a bancada está explicada. **Uma força que puxa de volta, proporcional ao afastamento**, dá uma aceleração que é menos ômega ao quadrado vezes a posição. **A resposta é sempre um cosseno**, com o ômega escolhido pela mola e pela massa. **E o ritmo não depende do puxão**: foi por isso que os três blocos chegaram juntos.

---

### S2 · CTA e gancho
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai inteiro e entra a prévia (retícula de volta): à esquerda, uma roda vertical (aro aço, raio 1,2 u) girando com um pino âmbar na borda; uma luz de cima (traços finos verticais apagados) projeta a sombra do pino num trilho no chão; ao lado, a bancada com o bloco. Sombra e bloco vão e voltam exatamente juntos. Pergunta `COINCIDÊNCIA?` e cartão `PRÓXIMO VÍDEO: ENERGIA, FASE E O CÍRCULO POR TRÁS DO MHS`. A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Em uma aula, aquelas fórmulas decoradas ganharam origem, e esse foi só o primeiro passo de um curso que vai até o motor térmico. Se a bancada fez sentido, {{se inscreve no Parallax Lab}}, ativa o sininho e manda para quem vai encarar Física Dois.
[curious] E fica com essa cena: {{uma roda girando sempre no mesmo ritmo, com um pino na borda}}, {{e uma lâmpada lá em cima.}} **A sombra do pino no chão vai e volta.** {{Agora coloca o nosso bloco do lado.}} [short pause] **Os dois andam juntinhos, o tempo todo.** Um círculo lá em cima imitando uma mola cá embaixo: coincidência? No próximo vídeo, a energia, a fase e o círculo que está escondido atrás de todo movimento harmônico simples.
[happy] Até a próxima!

## 6. Ficha (proposta para `videos_longos/yt_0073_massa_mola_equacao_mhs/ficha.md`)

```
id: yt_0073
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T1
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.1 e §3.2(a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.1, §13.2 e §13.4 (Exemplos 13.2 e 13.4). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 01 · MASSA–MOLA E A EQUAÇÃO DO MHS
abertura: estreia da Física II (gancho frio + trailer do curso inteiro com 12 vinhetas 2D em três atos + promessa do curso); ponte ensino médio → superior em 3 passos (R1; ✓ no B1-2, B2-2, B3-1; selos no B2-3, B3-2, B4-2)
título: MASSA–MOLA E A EQUAÇÃO DO MHS
pergunta narrativa: três blocos iguais puxados 1, 2 e 3 vezes mais longe chegam juntos ao centro: por que o puxão maior não demora mais?
pergunta_central: que lei de força produz o movimento harmônico simples, qual é a solução da equação e como se relacionam posição, velocidade e aceleração?
pre_requisitos: segunda lei de Newton; derivada de seno e cosseno e regra da cadeia; cosseno da soma
payoff_principal: F = −kx; a = −(k/m)x; d²x/dt² = −ω²x com ω = √(k/m); x = A cos(ωt + φ); T = 2π√(m/k) sem A; v adiantada de π/2 e a em oposição a x
aplicações/exemplos: k = 200 N/m pelo dinamômetro; bloco de 0,50 kg (20 rad/s, 3,18 Hz, 0,314 s; v_max 0,40 m/s, a_max 8,0 m/s²); isocronismo dos três blocos (1,99 s); régua vibrando; mola vertical; suspensão do carro (98 000 N/m, 1,29 Hz)
duracao_alvo: ≈ 20:57 (versão completa, com trailer do curso inteiro; v1.2)
3d_threejs: nenhuma (massa–mola e gráficos são 2D; o 3D da série começa no 2.1-T2)
solido_3d: nenhum do arsenal Blender (bloco, mola, parede e carro são primitivas 2D no Manim)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; eixos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; CTA sobre o mesmo fundo
física/matemática congelada: x a partir do equilíbrio, positivo à direita; mesa sem atrito; mola ideal; condições iniciais só "solto do repouso" (φ = 0) e "peteleco no centro" (φ = −π/2); mola vertical com y para baixo a partir do novo equilíbrio; g = 9,8 m/s²
hipóteses: sem atrito nem amortecimento; Hooke válida no trecho usado; movimento em 1D
cores: x, A, y laranja #D2823A; v, v₀, ω, T, f violeta #9C8CFF; a, g verde #3FE08B; F azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; φ âmbar #FFC24D; ΔL cinza #B8C4DA; curvas do isocronismo #F2A65E / #D2823A / #B8692E; corpos aço #7A8696 com borda na cor da grandeza
gancho do próximo: sombra do pino de uma roda girando anda junto com o bloco, "COINCIDÊNCIA?", resposta não dita; cumprir no 2.1-T2 (hélice do tempo)
```

## 7. QA (pontos para o handoff)

0. **H1 sem fórmula:** só H.1–H.3; os três blocos cruzam a linha do centro no mesmo quadro (conferir em 3 passagens).
0b. **Trailer (H2):** doze vinhetas 2D simples em três atos (só o nome do ato no canto, sem número de módulo), cortes secos, cada pergunta no seu gatilho; nenhuma vinheta com fórmula, brilho ou sombra (as moléculas da 2.9 e da 2.10 são conteúdo, não efeito: bolinhas brancas lisas); cartão final `FÍSICA II` + as quatro áreas legível no celular.
0c. **Ponte do ensino médio:** cartão R1 com selo cinza GEO e fórmulas nas cores das grandezas; o cartão volta e ganha ✓ turquesa exatamente nos gatilhos B1-2.2, B2-2.4 e B3-1.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B2-3, B3-2 e B4-2; nenhum livro citado na tela.
1. **Conta inteira:** cada linha na ordem, um degrau por gatilho. Em especial: B1-2.3 → 2.4 → 2.5 (fórmula, números, resultado); B1-3.2 → 3.3 com o m atravessando; B1-4.4 e 4.5 separados; B2-1.3 e 2.1-4 com o ω da regra da cadeia escrito antes de virar ω²; B2-2.2–2.4; B2-3.2, 3.5 e 3.6 com o `⇒` de cada passo; B3-1.2 → 3 → 4; B4-2.1 → 2.2 com cos(π/2) = 0 e sen(π/2) = 1 substituídos; B5-1.3 → 1.4 → 1.5; B5-2.2 → 2.3 com o 2940 intermediário.
2. **Glyph maps:** B1-3.2 → 3.3 (m atravessa), B3-1.3 → 3.4 (1/√(k/m) → √(m/k)), B5-1.4 → 1.5 (mg e −kΔL somem juntos).
3. **Retícula:** eixos dos gráficos com origem num cruzamento; 1 quadradinho = T/4 no eixo t (pico a pico = 4 quadradinhos; v adiantada exatamente 1 quadradinho; x e a separados por 2); nada abaixo de y = −3,6 u; erro ≤ 1 px.
4. **Sincronia aparato × gráfico:** o bloco e o ponto/cursor no gráfico no mesmo instante (B2-2, B3-1, B4-1); setas x, v, a com comprimento proporcional ao valor (v = 0 sem seta na ponta; a = 0 sem seta no centro).
5. **Hooke (B1-2):** comprimento da seta F proporcional a \|x\| (puxões 1 e 1,5 u ⇒ setas na razão 1 : 1,5).
6. **B3-3:** bloco 4m faz exatamente 1 ida e volta enquanto o m faz 2; mola 4k o inverso.
7. **Cores:** k azul-gelo nunca no azul de F; ω, T e f violeta como v; φ âmbar; laranjas do isocronismo só no B3-2; g verde.
8. **Narração:** tags só `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[happy]` (A1, S2), `[excited]` (H1, H2) e `[short pause]`; ω "ômega", φ "phi"; nunca "A" ou "a" soltos (sempre "a amplitude", "a aceleração"); sem `[slowly]`; nenhuma frase lendo a coluna símbolo a símbolo; "No próximo vídeo" só no S2.
9. **Largura:** nenhuma linha passa de x = 7,6 u; B2-3.6 e B4-2.1 são as mais longas (conferir; se passar, quebra em duas sublinhas com o mesmo gatilho).
10. **CTA em dois tempos (S2):** `self.clear()`, CTA sozinho, depois a prévia; a sombra e o bloco em fase perfeita.
11. `FLASH POR QUADRO` zero; sobreposição seta × rótulo ≥ 12 px.

## 8. Verificação

`verificacao/verifica_21t1.py` (sympy), saída em `saida.txt`: **56/56 OK**. Cobre: k pelo dinamômetro; unidades de k/m (sympy.physics.units); derivadas de cos e sen; solução geral (primeira e segunda derivada, `x'' + ω²x = 0`, `m x'' = −kx` com ω = √(k/m)); `dsolve` com duas constantes e a equivalência `C₁ sen + C₂ cos = A cos(ωt + φ)`; as duas condições iniciais (incluindo o sinal de φ = −π/2 contra +π/2); período (`ωT = 2π`, `x(t + T) = x(t)`, `T = 2π√(m/k)`, `f = ω/2π`); isocronismo (T sem A, linearidade) e o T do hook; escalas m ×4 e k ×4; exemplo 200 N/m e 0,50 kg; máximos de v e a e onde ocorrem; identidades das defasagens e π/2 = T/4; números da B4-3 com a conferência F = kA = m a_max; mola vertical; carro (k, ω, f, T e a flecha estática de plausibilidade); a sombra do MCU (gancho).

Plausibilidade física: 8 m/s² num puxão de 2 cm é coerente com ω = 20 rad/s (a_max = Aω²); suspensão de passeio fica tipicamente em 1–1,5 Hz e a flecha estática de ~15 cm bate com isso (f = (1/2π)√(g/δ) ≈ 1,29 Hz com δ = 0,15 m).

Narração v1.2: 3.772 palavras ≈ 20:57, 115 gatilhos, todos os intervalos entre gatilhos entre 5 e 40 palavras (contagem por script, 3 palavras/s).

## 9. Pontos para o Kaio

1. **Número/EP: DECIDIDO** yt_0073 · FÍSICA II · EP. 01 (Kaio, 2026-11-29).
1b. **Trailer em 2D: DECIDIDO** (Kaio, 2026-11-29: "ok").
2. **Livros: CONFERIDO** (PDFs em docs\livros, 2026-11-29). Moysés vol. 2 cap. 3 §3.1–3.2(a)–(d); Sears vol. 2 cap. 13 (não 14) §13.1, 13.2 e 13.4. O roteiro bate com os dois; o Moysés até tem a seção de linearidade que usamos no isocronismo.
3. **Pronúncia: DECIDIDO** (Kaio ouviu a amostra em 2026-11-29). Na narração se escreve "ômega", "phi" (não "fi"), "lâmbda", "gama" ou "gamma" (tanto faz) e "decibéis". O ξ não se pronuncia: "csi", "ksi" e "xi" saíram errados. No 2.6, a tela mantém o ξ, com a legenda escrita `ξ: DESLOCAMENTO DO AR` na primeira vez em que aparece, e a fala diz só "o deslocamento do ar", sem pronunciar a letra (Kaio, 2026-11-29).
4. **Escopo do T1:** deixei para o T2 a energia, o caso geral `x₀, v₀ → A, φ` (sai da energia numa linha) e o círculo de referência; aqui só os dois casos limpos de condição inicial. Se preferir o caso geral já no T1, entra como B2-4 (~1 min).
5. **Mola vertical e carro (B5):** são do Sears §14.4 (aplicações) e fecham o vídeo com algo palpável; somam ~2 min. Se achar que pesa, o carro pode virar exemplo do 2.1-E1, mas pela regra "sempre completo" deixei.
6. **Duração ≈ 20:57** na v1.2 (≈ 20:31 na v1.1 ; era 18:21 na v1; o refino acrescentou porquês e respiros entre gatilhos), meio minuto acima dos 15–20 min por causa da abertura de estreia. Pela regra "sempre completo", não cortei. A abertura de estreia (H1 + H2 + A1 + R1) leva ~3 min; a partir do EP. 02 a abertura volta ao normal (gancho + bem-vindos + ponte curta).
6b. **Trailer em 2D:** as doze vinhetas são silhuetas simples no Manim (as cenas Three.js desses módulos ainda não existem). Quando existirem, o trailer pode ser refeito com elas no relançamento do curso.
6c. **Tom vendedor:** coloquei a promessa do curso no A1 e no S2 sem prometer número de episódios nem datas (regra de não citar vídeo que ainda não existe); o trailer fala no futuro ("você vai entender").
7. **Gancho:** a sombra da roda junto do bloco, pago pelo 2.1-T2 com a hélice do tempo em Three.js. Quem fizer o T2 começa por aí.
8. Fluxo: depois de você aprovar, refino Gemini/GPT da narração (se quiser já nesta fase), quadros-alvo + handoff de preview, e no primeiro handoff o registro do padrão da Física II no repositório (`padrao_video_longo.md` e o asset do fundo), como ficou combinado.

## 10. Refino externo filtrado (2026-11-29)

Base = esta versão; do refino (Gemini, 18 propostas) entrou só o que soma, frase a frase, com os 109 gatilhos idênticos (conferido por script) e todos os intervalos entre gatilhos em 5–40 palavras (a v1 tinha 22 fora: 12 gatilhos colados, sem nenhuma palavra entre eles, o que deixaria a caneta atropelar a coluna).

**Erros reais corrigidos (vieram do refino):**
- B2-1: "exponencial: derivou, continua positiva" estava errado (e^(−bt) tem derivada negativa); o motivo certo é que duas derivadas devolvem o mesmo sinal. E "duas voltas de derivada" na roda de quatro funções são **dois passos, meia volta**.
- S2: a sombra só acompanha o MHS se a roda girar em ritmo constante: "girando devagar" → "girando sempre no mesmo ritmo".
- B2-2: tirada a frase "a fase merece um vídeo só dela, e ela vai ter" (menção a vídeo futuro fora do S2).
- Tela do R1: a descrição listava `ω = 2π/T`, que não tem gatilho; ficaram as três fórmulas.

**Aceitos (com ajustes meus):** H1 (lei profunda: relógio, corda de violão, átomos; "corda de violão cantar" no lugar de "afina a corda"); H2 (pêndulos que trocam a energia, harmônicos e notas pulsando no lugar de "batendo" entre aspas, mito do estrondo único da barreira do som, fecho "seis fenômenos"); A1 ("é fácil ver"); R1 (o ensino médio "te deu o mapa verdadeiro"; falta o cálculo, por isso as fórmulas chegam prontas); B1-1 (mola sem massa = não gasta força nas espiras); B1-2 (contraexemplo do sinal de mais, regime elástico, mola curta que nem estica um metro; mantive "força restauradora" e "é ele que faz nascer o cosseno"); B1-3 ("a mola que puxa e a massa que resiste"; átomos na molécula e prédio no vento com desvio pequeno); B1-4 (incógnita é uma função); B2-2 (rad/s porque ωt é ângulo; amplitude positiva; ω é da bancada, A e φ da largada); B2-3 (duas integrações = duas constantes; o menos da derivada decide o sinal de φ); B3-1 (o 2π vem do ciclo do cosseno); B3-2 (dobro da distância com dobro da velocidade; equação linear; quartzo de relógios e computadores no lugar do pêndulo, que só é isócrono em ângulo pequeno e é do T3); B4-1 (aceleração mede mudança da velocidade; na ponta, a ≠ 0 senão o bloco ficaria lá); B4-2 (a velocidade chega antes porque o bloco dispara no centro antes de alcançar a ponta); B4-3 (ω² e o alto-falante); B5-1 (peso constante só gasta uma fatia fixa da mola; na Lua, mesmo período); B5-2 (pegadinha: massa oscilante é a do conjunto); S2 (CTA "manda para quem vai encarar Física Dois", "um círculo lá em cima imitando uma mola cá embaixo").

**Não entrou:** "na língua do newton" (B1-2, troquei por "passa os centímetros para metros"); "Isolando quem manda na cinemática" (B1-3, ficou "agora é só isolar a aceleração"); "São dois centésimos de metro, com ômega igual a vinte" (B4-3, lia número; ficou "com o mesmo ômega de vinte").

## 11. v1.2: trailer do curso inteiro (Kaio, 2026-11-29)
Kaio: "vc citou apenas a parte do 2.1 ao 2.6... é pra apresentar o curso inteiro, vender ele como um todo, física 2 inteiro". A Física II do mapa tem 13 módulos (2.1–2.13): oscilações e ondas, fluidos e calor/termodinâmica.
- **H2 refeito** em três atos com doze vinhetas (uma pergunta por vinheta, só o nome do ato no canto, sem número de módulo); 2.10 e 2.11 dividem a vinheta da bomba de bicicleta (compressão adiabática no P × V). Cartão final com as quatro áreas e `DO BLOCO NA MOLA AO MOTOR TÉRMICO` (era "ao estrondo sônico").
- **A1:** "a base de tudo que eu te mostrei agora" → "a porta de entrada da primeira parte do curso, as oscilações e as ondas" (o MHS não é a base dos fluidos nem da termodinâmica).
- **S2:** "até o estrondo sônico" → "um curso que vai até o motor térmico".
- Física conferida: aço ≈ 7,85 g/cm³ ≈ 8 × a água; filete afina por continuidade (v cresce na queda, A·v constante); a bomba esquenta sobretudo pela compressão (trabalho sobre o gás); nenhum motor a 100 % (segunda lei, Kelvin–Planck); metal "mais frio" pela condutividade, mesma temperatura.
- Totais: 3.772 palavras ≈ 20:57, 115 gatilhos (H2: 7 → 13), intervalos entre gatilhos em 5–40.

## 12. v1.3: gatilhos de palco e B1-4 com desenho (depois do preview v1, 2026-11-29)
O preview v1 teve telas vazias ou paradas com a voz falando (B2-1 ~17 s, B2-3 ~17 s, B3-2 ~8 s; B1-4 sem desenho; B4-2 parado 1 min) e 31 intervalos com mais de 40 palavras entre gatilhos. Avaliação completa: `avaliacao_preview_v1/avaliacao_preview_v1.md`.
- **51 gatilhos de palco** `{{…}}`, só marcação em frases que já existiam (nenhuma palavra trocada): disparam ações do desenho, nunca linhas da coluna. Lista e ação de cada um no HANDOFF v2 §3.
- **B1-4:** uma frase nova para o desenho novo da curvatura: "{{No gráfico, é o quanto a curva da posição se dobra.}} Com o bloco à direita, ela se dobra para baixo, de volta para o eixo; à esquerda, para cima." (+22 palavras).
- **Conta inteira (tela):** B3-2.6, B3-3.3 e B4-3.3 ganham o degrau que faltava (§5 do HANDOFF v2); a fala não muda.
- Totais: 3.802 palavras ≈ 21:07; 115 gatilhos de coluna + 51 de palco; intervalo máximo 50 palavras (antes, 131).
- Trailer (H2, A1, S2) vai para refino Gemini/GPT: `fisica2_21t1_pedido_refino_trailer.md`.
