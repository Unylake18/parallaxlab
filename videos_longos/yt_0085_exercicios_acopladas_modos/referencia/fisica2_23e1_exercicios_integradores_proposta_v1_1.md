# Proposta v1.1 · Física II 2.3-E1 · Exercícios do módulo: oscilações acopladas e modos normais
**yt_0085 · FÍSICA II · EP. 13** (provisórios: segue o 2.3-T1 = yt_0082 · EP. 10, o 2.3-T2 = yt_0083 · EP. 11 e o 2.3-T3 = yt_0084 · EP. 12) · Atlas F2-2.3-E1 · exercícios integradores · ~30 min (conteúdo completo) · 2026-12-03

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: os integradores do 2.1 e do 2.2 (`pautas/fisica2_21e1/`, `pautas/fisica2_22e1/`), com as decisões do Kaio já valendo: sem selos de nível, dois aquecimentos e depois a escada só sobe; esquema à esquerda, álgebra à direita; cada exercício fecha com um ✓ de conferência; livros só na descrição do YouTube. Irmãos do módulo: T1 (`pautas/fisica2_23t1/`), T2 (`pautas/fisica2_23t2/`, v2), T3 (`pautas/fisica2_23t3/`, v2). Fundo 43 "fio de luz" parado, retícula 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, toda origem de gráfico num cruzamento inteiro, gráfico nasce com o tempo, palco novo no 1º gatilho de cada âncora, tela parada ≤ 25 %.

**Orientações novas do Kaio para este vídeo (via coordenador, 2026-12-03):** muito explicativo e didático; reforçar a notação do ponto (ẋ = derivada, ẍ = segunda derivada); dizer que este vídeo fecha os módulos de oscilações e que a sequência é ondas mecânicas ("vamos ver no módulo de ondas mecânicas", sem citar vídeo como existente); engajar e vender o curso; tom sucinto e objetivo; comparações ensino médio × superior só quando forem boas, no máximo cinco, sem disputa (aqui são **três**, marcadas `EM×SUP`).

Base (conferida nos PDFs de `docs\livros` em 2026-12-03; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., Problemas do Capítulo 4, P.14 a P.18** (p. 96–97 = PDF 105–106), respostas na p. 298 (PDF 307). São os cinco problemas de oscilações acopladas do livro; os cinco entram (P.14 e P.15 no exercício 3, P.16 no 9, P.17 no 10, P.18 no 6). **Duas respostas do gabarito têm erro de digitação** (conferido por sympy, ver (c)): no P.17(a) o sinal do segundo termo de m ẍ₂, e no P.18(a) as equações de z₁ e z₂ estão trocadas em relação à figura. A tela mostra só a versão correta e nunca cita o livro; a ficha registra.
- **Moysés §4.6** (p. 88–94: coordenadas normais, modos, batimento, longitudinais, transversais, "N graus de liberdade, N modos") e **§5.7** (p. 114–115, corda como limite de N osciladores), como teoria de apoio.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed.:** **Q13.7** (dois corpos idênticos num trilho de ar ligados por uma mola: é MHS? como o período se compara com o de um corpo preso à parede?, p. 70); **Exercício 15.40** (fio de piano: 800 N, 0,400 m, 3,00 g; fundamental e quantos harmônicos abaixo de 10 kHz, p. 148–149); §15.8 (modos normais de uma corda, f_n = n v/2L) e §16.7 (batimentos, f_bat = f_a − f_b) como apoio. O Sears não tem problemas de osciladores acoplados no cap. 13 (conferido no texto inteiro dos problemas 13.1–13.96; o Ex. 13.7 do Ar₂ já foi usado no T1).
- **Feynman, *Lições* vol. 1, §49-4** (pêndulos acoplados de comprimentos diferentes, sugerido como exercício) e **§49-5** (todo sistema linear é um conjunto de osciladores independentes), consulta.
- Dado externo único (para o exercício 10): números de onda medidos das vibrações do CO₂ (2349 cm⁻¹ assimétrico; par 1285/1388 cm⁻¹ do simétrico, dividido por ressonância de Fermi; 667 cm⁻¹ da dobra), ver [Fermi resonance, Wikipedia](https://en.wikipedia.org/wiki/Fermi_resonance) e [arXiv 2401.15177](https://arxiv.org/pdf/2401.15177).

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras (Tela · Coluna · Palco · Fala com gatilhos em **negrito**), (c) matemática linha a linha e plausibilidade, (d) cobertura dos livros seção a seção, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_23e1.py` + `saida.txt`: sympy + numpy + scipy (soluções substituídas nas equações, condições iniciais, determinantes, autovetores, simulação da troca de energia e dos pêndulos desafinados), **118/118 OK**;
- `fonte/conta_fala.py` + `contagem.txt`: palavras, gatilhos e intervalos.

Fase: **v1.1 (2026-12-03)**: a v1 com o refino externo filtrado (fala corrigida em 28 pontos, cinco linhas da coluna ajustadas: E6-2.6, E9-2.3, E10-2.6, E10-3.2, E10-3.4; pareamento de gatilhos do H1, E1 e E5-1 explicitado). Acompanha os quadros-alvo v1.1, o HANDOFF v1.1 do preview e a narração v1.1.

---

## (a) Ideia única e gancho

**Ideia única.** *Todo sistema de osciladores acoplados se resolve com a mesma pergunta: quais padrões a mola devolve sem torcer? Esses padrões são os modos normais (os autovetores), cada um é um MHS com a sua frequência, e todo movimento é uma soma deles.* Os dez exercícios sobem de dois carrinhos num trilho até uma corda de piano e uma molécula de verdade, e em cada um a receita é a mesma: escrever as equações, achar os modos, montar a solução pelas condições iniciais e conferir.

**Gancho (objeto que gera a equação).** Abre com a linha que ficou no fim do módulo, `E COM 4 CONTAS? QUAL É O ω₁ DO MODO MAIS GRAVE?` (2 s, sem citar vídeo), que se transforma na pergunta deste vídeo. No palco, três moléculas em fila, desenhadas como bolinhas e molas: N₂, O₂ e CO₂. Uma onda de infravermelho (traço lima) atravessa as três: o N₂ e o O₂ nem ligam, o CO₂ começa a vibrar com o carbono indo contra os dois oxigênios. **`POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?`** A resposta é paga no último exercício: é o modo normal em que o carbono vai contra os oxigênios, o único dos dois modos ao longo da linha que balança a carga elétrica (mais a dobra, que é transversal como as contas do fio). O desafio das 4 contas é resolvido no caminho (exercício 7: 3,09 rad/s, e a razão áurea aparece sozinha).

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Escada | **Evolução de dificuldade sem rótulo.** Dois aquecimentos (E1 Sears Q13.7, E2 ler uma solução pronta) e depois cada exercício mais difícil: impulso (Moysés P.15 e P.14), troca de energia com mola fraca, pêndulos desafinados (Feynman §49-4), massas penduradas e a razão áurea (P.18), o desafio das 4 contas, a corda do piano (Sears 15.40) virando cadeia, pêndulos forçados e o absorvedor (P.16), o CO₂ (P.17). O A1 diz uma vez que cada exercício é um pouco mais difícil que o anterior |
| Receita (H2) | cartão com o dicionário do ponto e quatro passos: `ẋ = dx/dt (VELOCIDADE) · ẍ = d²x/dt² (ACELERAÇÃO)`; ① `ESCREVA AS EQUAÇÕES: UMA POR MASSA` ② `ACHE OS MODOS: SOMA E DIFERENÇA, OU O DETERMINANTE` ③ `MONTE A SOLUÇÃO: SOMA DOS MODOS, CONDIÇÕES INICIAIS` ④ `CONFERE: SUBSTITUI, CASO-LIMITE, PLAUSIBILIDADE`. Cada exercício fecha com o ④ (✓ turquesa); o S1 mostra onde cada pergunta trabalhou |
| Notação do ponto (pedido do Kaio) | Apresentada no H2 com figura (um ponto = derivar uma vez no tempo; dois pontos = duas vezes) e **reforçada três vezes com conta escrita**: E1 (ẍ₁ no lugar de d²x₁/dt²), E2-1 (deriva x₁(t) e mostra ẋ₁ e ẍ₁ termo a termo), E3-1 (q̇(0) por derivada do seno). Fala: "x um ponto, a velocidade do bloco um"; "x um dois pontos, a aceleração" |
| Notação (combinada com T1–T3) | massas iguais `m`; mola da parede `k`; mola do meio **κ** ("kappa", "a mola do meio", azul-gelo); coordenadas normais `q₁ = (x₁ + x₂)/2`, `q₂ = (x₁ − x₂)/2` (Moysés 4.6.7, como no T1); ω₁ < ω₂ sempre na ordem lenta → rápida; ω̄ = (ω₁ + ω₂)/2, **Δω = ω₂ − ω₁**; cadeia: `y_j`, espaçamento `a`, `ω₀² = F_T/(m a)`, `c = 2 − ω²/ω₀²` (como no T3); nos pêndulos, `k_g = mg/l` ("a mola da gravidade"). O Moysés chama a mola do meio de K e usa ξ, η no P.17: aqui viram **κ** e **u, w** (ξ não se pronuncia, regra da série). Razão áurea **Φ** maiúsculo branco ("a razão áurea"), para não colidir com o φ âmbar da fase |
| Cores (padrão §2) | x, x₁, x₂, z, y_j, q, A, amplitudes, u, w laranja (x₁/z₁/q₁ `#F2A65E` claro, x₂/z₂/q₂ `#B8692E` escuro, como no T1); v, ω, ω̄, Δω, f, T violeta `#9C8CFF`; a, g verde `#3FE08B`; F, F₀, F_T azul `#5AA2FF`; k, κ, k_g e a matriz azul-gelo `#9CC7FF`; m, M, μ rosa `#FF7EB6`; energia de cada bloco ou modo E₁, E₂ branco com rótulo; K (cinética, só falada) ciano; θ (ângulo dos modos tortos) âmbar `#FFC24D`; Φ, c, s, números e det brancos `#F5F7FF`; λ e o infravermelho lima `#B4F05A`; a, L, l cinza GEO `#B8C4DA`. Molas: uma só (bobina, aço), a do meio com tom azul-gelo; molas fracas desenhadas mais finas |
| Fala | "ômega um", "ômega dois", "ômega barra" (só se precisar; preferir "a média das frequências"), "a diferença das frequências" (Δω), "kappa" ou "a mola do meio", "a mola da gravidade", "q um, q dois", "téta" (o ângulo dos modos tortos), "a razão áurea" (Φ), "o número c", "o determinante"; nunca a letra solta; nenhuma menção a vídeo anterior nem a livro; ξ e η não aparecem |
| Layout (molde dos integradores) | Esquerda: esquema (x de −7,2 a −0,4 u) e o **cartão DADOS** (painel `#0B2A36` a 85 %, borda GEO fina, x −7,2…−0,6, y −2,6…−3,5). Direita: coluna alinhada à esquerda em x = +0,6 u, linhas até x ≤ +7,6 u, em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: a coluna sobe e ficam as 3 últimas. Linha longa quebra em duas sublinhas com o mesmo gatilho. **Cada âncora limpa a coluna**. Matrizes em MathTex com colchetes, entradas brancas |
| Plano de configuração | painel quadrado (origem em cruzamento inteiro, 2 u por lado) com x₁ na horizontal e x₂ na vertical; modos como retas pelo centro; o ponto (x₁, x₂) desenha a trajetória. Usado no E2-1, E5-1 (modos tortos a 67,5° e −22,5°) e E6-2 |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS`; linha 2 (branca): `EXERCÍCIO N · NOME`. Série pública: `FÍSICA II · EP. 13 · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS` |
| ✓, ⚠ e moldura | ✓ turquesa `#2EE6D0` na linha que fecha o passo ④; ⚠ âmbar na armadilha (E5: "desafinou 9 %, passa só metade"; E10: "o modelo erra 9 %"); moldura turquesa fina só nos resultados finais |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação entre linhas com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta; nada na tela antes do gatilho |
| 3D | **Nenhuma cena Three.js com câmera.** Aparatos (bancada, carrinhos, pêndulos, massas penduradas, fio de contas, piano estilizado, moléculas) em **camada Three.js ortográfica por quadro**, como nos integradores anteriores; setas, rótulos, gráficos e contas são do Manim por cima |
| `solido_3d:` | `nenhum do arsenal Blender` (aparatos são primitivas simples em camada ortográfica) |
| Comparações EM×SUP (≤ 5) | três: E1 (período de massa–mola × modo de frequência zero), E4-2 (f_bat = f₂ − f₁ como ritmo da energia), E8-1 (f_n = n v/2L dada pronta × deduzida da cadeia). Uma frase cada, sem disputa |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.p`), **Fala** (gatilhos em **negrito**, na ordem em que acontecem).

---
### H1 · por que o CO₂ segura o infravermelho e o N₂ não?
**Tela:** abre direto, sem cabeçalho. No topo (y = 3,05), por 2 s, `E COM 4 CONTAS? QUAL É O ω₁ DO MODO MAIS GRAVE?`, que se transforma (`TransformMatchingStrings`) na pergunta do vídeo no H.3. Palco: três moléculas em fila, centradas em x = −4,5; 0 e +4,5, y = 0,3 (camada ortográfica: bolinhas com borda rosa, molas de ligação em aço; N₂ e O₂ com duas bolinhas iguais, CO₂ com C menor no meio e O nas pontas; etiquetas `N₂`, `O₂`, `CO₂` embaixo, Space Grotesk 22 px). Todas vibram de leve no próprio modo (amplitude ampliada, legenda GEO `AMPLITUDE AMPLIADA`). No H.p1 um traço lima senoidal (o infravermelho, `λ ≈ 4 μm`) entra pela esquerda em y = −1,6 e atravessa a tela inteira; quando passa por baixo de cada molécula, N₂ e O₂ continuam como estavam; o CO₂ passa a vibrar forte no modo assimétrico (carbono contra os oxigênios) e a onda que sai à direita fica mais baixa.
**Coluna (centrada em x = 0, uma linha por vez em y = −2,6):**
- H.1 `TRÊS MOLÉCULAS, UMA LUZ SÓ` [ensina]
- H.2 `SÓ O CO₂ RESPONDE` [ensina]
- H.3 `POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?` (a linha do topo se transforma) [ensina]

**Palco:** H.p1 ("uma luz infravermelha") o traço lima atravessa; H.p2 ("o CO₂ começa a vibrar") o CO₂ cresce para o modo assimétrico.
**Pareamento dos 3 negritos do H1:** negrito 1 = H.p1 + H.1; negrito 2 = H.p2 + H.2; negrito 3 = H.3.

**Fala:**
[curious] Três moléculas do ar: nitrogênio, oxigênio e gás carbônico, cada uma vibrando quietinha no seu canto. **Agora passa por elas uma luz infravermelha**, o calor que o chão manda de volta para o céu. O nitrogênio nem liga. O oxigênio também não. **Mas o gás carbônico começa a vibrar forte**, com o carbono indo para um lado e os dois oxigênios para o outro, e a luz chega mais fraca do outro lado.
[excited] **Então a pergunta deste vídeo é essa: por que o gás carbônico segura o infravermelho e o nitrogênio não?** A resposta é um modo normal, e ela vem com a conta inteira no último exercício. No caminho, a gente ainda resolve aquele desafio das quatro contas. Fica comigo até lá.

---

### A1 · bem-vindos e o roteiro
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 13` (pequeno, turquesa) sobre `EXERCÍCIOS DO MÓDULO: OSCILAÇÕES ACOPLADAS E MODOS NORMAIS` (52 px) e `NESTE VÍDEO:` com dez etiquetas em duas fileiras de cinco (Space Grotesk 22 px, borda GEO fina), na ordem: `DOIS CARRINHOS · LER A SOLUÇÃO · O EMPURRÃO · A TROCA · OS DESAFINADOS` / `A RAZÃO ÁUREA · AS 4 CONTAS · O PIANO · O PÊNDULO PARADO · O CO₂`. A primeira fileira acende no A.2, a segunda no A.3. No A.4, embaixo das fileiras, três faixas pequenas com os três módulos de oscilações (`MHS` · `AMORTECIDAS E FORÇADAS` · `ACOPLADAS`), as duas primeiras com ✓ turquesa e a terceira acendendo; à direita delas, uma seta GEO fina para uma etiqueta apagada `ONDAS MECÂNICAS`. Depois de ~3 s o cabeçalho encolhe para o canto.
**Coluna:** nenhuma (A.1–A.4 disparam os textos).

**Fala:**
[happy] Bem-vindos ao Parallax Lab, e a mais um episódio da nossa Física Dois. **Hoje é dia de exercício: o módulo inteiro de oscilações acopladas, resolvido do começo ao fim, com a conta inteira.**
[thoughtful] **A gente começa com dois carrinhos num trilho, lê uma solução pronta, dá um empurrão num bloco e vê a energia passar de um pêndulo para o outro e travar no meio do caminho quando eles não são iguais.** **Depois vêm duas massas penduradas que escondem a razão áurea, o desafio das quatro contas, uma corda de piano, um pêndulo que fica parado mesmo sendo empurrado, e o gás carbônico.** Cada exercício é um pouco mais difícil que o anterior: os dois primeiros são para aquecer.
[thoughtful] **E este vídeo fecha um ciclo: com ele terminam os três módulos de oscilações da Física Dois, o movimento harmônico simples, as amortecidas e forçadas, e agora as acopladas.** Daqui para a frente as oscilações começam a andar pelo espaço, e isso a gente vai ver no módulo de ondas mecânicas. Pega papel e caneta, pausa antes de cada resolução para tentar sozinho, e bora.

---

### H2 · a receita (e o ponto em cima do x)
**Tela:** cartão opaco (painel `#0B2A36`, x −6,6…6,6, y −2,8…2,6). No topo do cartão, à esquerda, um mini-gráfico x(t) (laranja) com a tangente violeta num ponto e o rótulo `ẋ = dx/dt` (o ponto aparece em cima do x quando a tangente surge) e, ao lado, a mesma curva com a curvatura marcada em verde e `ẍ = d²x/dt²`. Embaixo, quatro linhas numeradas em círculos turquesa, uma por gatilho:
① `ESCREVA AS EQUAÇÕES: UMA POR MASSA`
② `ACHE OS MODOS: SOMA E DIFERENÇA, OU O DETERMINANTE`
③ `MONTE A SOLUÇÃO: SOMA DOS MODOS + CONDIÇÕES INICIAIS`
④ `CONFERE: SUBSTITUI, CASO-LIMITE, PLAUSIBILIDADE`
**Coluna:** H2.0 (o dicionário do ponto) e H2.1 a H2.4 (as quatro linhas).

**Fala:**
[thoughtful] Antes do primeiro exercício, uma combinação de escrita, porque ela aparece em todas as contas de hoje. **Um ponto em cima do x quer dizer: derivada no tempo, a velocidade. Dois pontos, derivada duas vezes, a aceleração.** É só um jeito curto de escrever a mesma coisa: em vez de d x d t, um pontinho. Com três ou quatro massas na tela, isso economiza muita tinta.
[thoughtful] Agora a receita do módulo. **Primeiro passo: escreve uma equação por massa, com todas as molas que encostam nela.** **Segundo: acha os modos, os padrões em que todo mundo oscila no mesmo ritmo; às vezes basta somar e subtrair as equações, às vezes precisa do determinante.**
[thoughtful] **Terceiro: monta a solução como soma dos modos, e usa as condições iniciais para dizer quanto de cada modo entra.** **E o quarto é conferir: substituir de volta, olhar um caso-limite, ver se o número faz sentido.** Todo exercício de hoje termina com esse tique.

---

### E1 · dois carrinhos e uma mola
**Tela:** trilho de ar horizontal (y = −0,6), à esquerda dois arranjos empilhados: em cima (y = 1,4) um carrinho preso à parede por uma mola; embaixo (y = −0,6) dois carrinhos iguais ligados por uma mola, sem parede. Cada um ganha uma régua laranja curta embaixo; no par, um pontinho branco marca o meio da mola. Cartão DADOS: `m = 0,50 kg (CADA) · k = 8,0 N/m · TRILHO SEM ATRITO`.
**Coluna:**
- E1.1 `PAREDE: m ẍ = −k x  ⇒  ω = √(k/m) = √(8,0/0,50) = 4,0 rad/s` [mecânica]
- E1.2 `T = 2π/ω = 2π/4,0 = 1,57 s` [mecânica]
- E1.3 `m ẍ₁ = +k(x₂ − x₁) ;  m ẍ₂ = −k(x₂ − x₁)` [ensina]
- E1.4 `SOMA: m(ẍ₁ + ẍ₂) = 0  ⇒  O CENTRO DE MASSA NÃO ACELERA` [ensina]
- E1.5 `u = x₂ − x₁ :  ü = ẍ₂ − ẍ₁ = −(k/m)u − (k/m)u = −(2k/m)u` [mecânica]
- E1.6 `ω = √(2k/m) = √(2 · 8,0/0,50) = √32 = 5,66 rad/s  ⇒  T = 1,11 s` (moldura) [mecânica]
- E1.7 ✓ `T_PAR / T_PAREDE = 1,11/1,57 = 0,707 = 1/√2 ;  DOIS MODOS: ω = 0 E ω = 5,66 rad/s` [ensina]

**Palco:** E1.p1 ("puxa e solta") o carrinho da parede oscila; no par, os dois são afastados igualmente e soltos: oscilam em oposição, o meio da mola parado (pontinho branco). E1.p2 (gatilho próprio, logo depois do E1.7) o par recebe um empurrão comum e passa a deslizar inteiro enquanto oscila.

**Fala:**
[curious] Primeiro aquecimento. Dois carrinhos iguais num trilho de ar, presos um no outro por uma mola, e mais nada. **Afasta os dois e solta.** A pergunta é: isso é um movimento harmônico simples? E o período é maior ou menor que o de um carrinho só preso numa parede pela mesma mola?
[thoughtful] **Começa pelo de referência: um carrinho na parede, a mola puxa de volta, e a frequência é a raiz da constante da mola sobre a massa, quatro radianos por segundo.** **O período dá um vírgula cinquenta e sete segundo.** [EM×SUP 1] Até aqui é o ensino médio.
[thoughtful] **Agora o par. Passo um da receita: uma equação por carrinho. Aqui aparece o ponto: x um dois pontos é a aceleração do carrinho um.** A mola puxa o carrinho um para a direita quando ela está esticada, e puxa o dois para a esquerda com a mesma força.
[thoughtful] **Somando as duas equações, as forças da mola se cancelam: o centro de massa não acelera.** Ele fica parado ou anda reto, para sempre. **Subtraindo, aparece a variação da distância entre eles, u, o quanto a mola estica ou encolhe: a aceleração dela é menos duas vezes a constante da mola sobre a massa, vezes u.** Cada carrinho sente a mola, e a distância sente a mola duas vezes.
[thoughtful] **Então é um movimento harmônico simples, sim, mas dessa variação da distância: cinco vírgula sessenta e seis radianos por segundo, período de um vírgula onze segundo.** Menor.
[calm, satisfied] **Conferindo: a razão dos períodos é um sobre raiz de dois.** E repara na novidade da faculdade: esse sistema tem dois modos, um que oscila e um que só desliza, com frequência zero. **Dá um empurrão nos dois juntos, e o par anda e oscila ao mesmo tempo.** Guarda isso, porque a molécula do final tem um igualzinho.

---

### E2-1 · ler a solução: quem é cada modo
**Tela:** a bancada do módulo (parede–k–m–κ–m–k–parede, como no T1; m = 0,50 kg, molas da parede k, mola do meio κ em azul-gelo), em y = 1,6, x de −7,2 a −0,6. Abaixo, à esquerda, o **plano de configuração** (origem em (−5, −1); x₁ horizontal, x₂ vertical, ±3 cm = ±1,5 u), com as duas diagonais finas (em fase a 45°, em oposição a −45°) e o ponto (x₁, x₂) desenhando a trajetória com o tempo. Cartão DADOS: `x₁ = 2 cos 4t + cos 8t · x₂ = 2 cos 4t − cos 8t (cm; t em s) · m = 0,50 kg · ACHE: INÍCIO, k, κ`.
**Coluna:**
- E2-1.1 `t = 0 :  x₁(0) = 2 + 1 = 3 cm ;  x₂(0) = 2 − 1 = 1 cm` [mecânica]
- E2-1.2 `ẋ₁ = dx₁/dt = −8 sen 4t − 8 sen 8t  ⇒  ẋ₁(0) = 0` [ensina] (sublinha: `ẋ₂ = −8 sen 4t + 8 sen 8t ⇒ ẋ₂(0) = 0`)
- E2-1.3 `ẍ₁ = −32 cos 4t − 64 cos 8t` [mecânica]
- E2-1.4 `"2 cos 4t" IGUAL NOS DOIS: MODO EM FASE, ω₁ = 4,0 rad/s` [ensina]
- E2-1.5 `"cos 8t" COM SINAL TROCADO: MODO EM OPOSIÇÃO, ω₂ = 8,0 rad/s` [ensina]
- E2-1.6 `ω₁² = k/m  ⇒  k = mω₁² = 0,50 · 16 = 8,0 N/m` [mecânica]
- E2-1.7 `ω₂² = (k + 2κ)/m  ⇒  0,50 · 64 = 8,0 + 2κ  ⇒  κ = (32 − 8,0)/2 = 12 N/m` (moldura nos dois) [mecânica]
- E2-1.8 ✓ `m ẍ₁ + k x₁ + κ(x₁ − x₂) = (−16 + 16) cos 4t + (−32 + 8 + 24) cos 8t = 0` [ensina]

**Palco:** E2-1.p1 ("solta") os blocos saem de 3 e 1 cm e o ponto começa a desenhar no plano; E2-1.p2 (junto com E2-1.4) as duas componentes aparecem como setas finas ao longo das diagonais (2 cm em fase, 1 cm em oposição).

**Fala:**
[curious] Segundo aquecimento, e agora é ao contrário: a solução já vem pronta, e a gente tem que ler o sistema nela. Mesma bancada de três molas, meio quilo em cada bloco. **Solta.** De onde os blocos saíram, quanto valem as molas, e quem é cada modo?
[thoughtful] **No instante zero os dois cossenos valem um: o bloco um sai de três centímetros, o dois de um.** **Para a velocidade, deriva: x um ponto. A derivada do cosseno é menos seno, e o quatro e o oito de dentro descem multiplicando.** No instante zero todo seno é zero: os dois blocos saíram do repouso. **Derivando de novo, x um dois pontos: a aceleração. O quatro e o oito descem mais uma vez, e fica menos trinta e dois no primeiro termo e menos sessenta e quatro no segundo.**
[thoughtful] **Agora a leitura: o pedaço dois cosseno de quatro t aparece igualzinho nos dois blocos: é o modo em fase, com quatro radianos por segundo.** **O pedaço cosseno de oito t aparece com sinal trocado: é o modo em oposição, com oito.** A solução é literalmente a soma dos dois modos.
[thoughtful] **No modo em fase a mola do meio não estica, e a frequência ao quadrado é a mola da parede sobre a massa: a constante da mola dá oito newtons por metro.** **No modo em oposição a mola do meio estica o dobro, e aparece duas vezes kappa: a mola do meio dá doze.**
[calm, satisfied] **Conferindo: substitui tudo na equação do bloco um. Os termos em quatro t se cancelam, os em oito t também.** A solução obedece à física.

---

### E2-2 · ler a solução: a energia de cada modo
**Tela:** a bancada fica, congelada em t = 0 (3 cm e 1 cm); ao lado, duas miniaturas da bancada (x −7,2…−4,2 e −3,6…−0,6, y −1,2) mostrando cada modo separado no início: `EM FASE: 2 cm, 2 cm` (mola do meio relaxada) e `EM OPOSIÇÃO: 1 cm, −1 cm` (mola do meio esticada 2 cm). Cada miniatura ganha uma barra branca de energia (altura proporcional) que nasce no seu gatilho; a barra do sistema inteiro aparece depois como pilha das duas.
**Coluna:**
- E2-2.1 `t = 0, TUDO PARADO:  E = ½k x₁² + ½k x₂² + ½κ(x₁ − x₂)²` [ensina]
- E2-2.2 `E = ½·8·(0,03)² + ½·8·(0,01)² + ½·12·(0,02)² = 3,6 + 0,4 + 2,4 = 6,4 mJ` [mecânica]
- E2-2.3 `SÓ EM FASE (2 cm ; 2 cm):  2 · ½·8·(0,02)² + 0 = 3,2 mJ` [mecânica]
- E2-2.4 `SÓ EM OPOSIÇÃO (1 cm ; −1 cm):  2 · ½·8·(0,01)² + ½·12·(0,02)² = 0,8 + 2,4 = 3,2 mJ` [mecânica]
- E2-2.5 `3,2 + 3,2 = 6,4 mJ :  CADA MODO GUARDA A SUA ENERGIA` (moldura) [ensina]
- E2-2.6 ✓ `ω₂/ω₁ = 8,0/4,0 = 2  ⇒  TUDO SE REPETE A CADA 2π/4,0 = 1,57 s` [ensina]

**Palco:** E2-2.p1 (junto com E2-2.3) as miniaturas nascem; E2-2.p2 (junto com E2-2.6) a bancada volta a andar e o ponto do plano fecha a curva em 1,57 s.

**Fala:**
[thoughtful] Mais uma leitura, e essa é a que mais ensina. **No instante zero tudo está parado, então a energia inteira está nas três molas: as duas da parede e a do meio, que está esticada de três menos um, dois centímetros.** **Somando: três vírgula seis, mais zero vírgula quatro, mais dois vírgula quatro, seis vírgula quatro milijoules.**
[curious] Agora a pergunta esperta: quanto dessa energia é de cada modo? **Só o modo em fase são dois centímetros nos dois blocos, a mola do meio nem estica: três vírgula dois milijoules.** **Só o modo em oposição é um centímetro para cada lado, e aí a mola do meio estica dois: zero vírgula oito mais dois vírgula quatro, de novo três vírgula dois.**
[excited] **E três vírgula dois mais três vírgula dois dá exatamente os seis vírgula quatro.** Não sobra termo cruzado nenhum. Cada modo é um oscilador independente, com a sua energia guardada, e ela não passa de um modo para o outro.
[calm, satisfied] **Conferindo mais uma coisa: a frequência rápida é o dobro da lenta, então depois de um período do modo lento tudo volta igual.** Se a razão entre as frequências fosse irracional, sem virar fração de inteiros, os blocos nunca repetiriam o caminho.

---

### E3-1 · o empurrão: bloco parado, velocidade no outro
**Tela:** a bancada do módulo, os dois blocos no equilíbrio. Um martelinho de borracha bate no bloco 2 (seta violeta `v` saindo dele). Embaixo, painel x(t) (origem em (−7, −1,6), t até −1) onde x₁ e x₂ nascem com o tempo. Cartão DADOS: `MASSAS m · MOLAS k (PAREDES) E κ (MEIO) · EM t = 0: TUDO NO EQUILÍBRIO, BLOCO 2 COM VELOCIDADE v`.
**Coluna:**
- E3-1.1 `x₁(0) = x₂(0) = 0 ;  ẋ₁(0) = 0 ;  ẋ₂(0) = v` [ensina]
- E3-1.2 `q₁ = (x₁ + x₂)/2 ;  q₂ = (x₁ − x₂)/2  ⇒  q̈₁ = −ω₁² q₁ ;  q̈₂ = −ω₂² q₂` [ensina] (sublinha: `ω₁² = k/m ;  ω₂² = (k + 2κ)/m`)
- E3-1.3 `q₁(0) = q₂(0) = 0 ;  q̇₁(0) = (0 + v)/2 = v/2 ;  q̇₂(0) = (0 − v)/2 = −v/2` [mecânica]
- E3-1.4 `PARTE DO ZERO ⇒ SÓ SENO:  q₁ = (v/2ω₁) sen ω₁t ;  q₂ = −(v/2ω₂) sen ω₂t` [mecânica] (sublinha: `q̇₁ = (v/2ω₁)·ω₁ cos ω₁t ⇒ q̇₁(0) = v/2 ✓`)
- E3-1.5 `x₁ = q₁ + q₂ = (v/2)[sen ω₁t/ω₁ − sen ω₂t/ω₂]` [mecânica]
- E3-1.6 `x₂ = q₁ − q₂ = (v/2)[sen ω₁t/ω₁ + sen ω₂t/ω₂]` (moldura nas duas) [mecânica]
- E3-1.7 ✓ `ẋ₁(0) = (v/2)[1 − 1] = 0 ;  ẋ₂(0) = (v/2)[1 + 1] = v` [ensina]

**Palco:** E3-1.p1 ("o martelinho bate no bloco dois") o martelinho bate; o bloco 2 sai e as curvas nascem.

**Fala:**
[curious] Agora a escada começa a subir. A mesma bancada, os dois blocos parados no equilíbrio, **e um martelinho bate no bloco dois**, que sai com velocidade v. Sem números ainda: qual é a posição de cada bloco em qualquer instante?
[thoughtful] **Primeiro, as condições: posições zero, o bloco um parado, o bloco dois com velocidade v.** **Passo dois da receita: os modos. Nessa bancada, a semissoma e a semidiferença das posições, q um e q dois, são osciladores independentes, cada um no seu ritmo.**
[thoughtful] **Traduzindo as condições para eles: os dois começam em zero, e as velocidades são a média e a meia diferença das velocidades dos blocos: v sobre dois e menos v sobre dois.** **Quem começa em zero e com velocidade é um seno, e a amplitude é a velocidade inicial dividida pela frequência.** Para conferir, deriva: q um ponto no zero devolve v sobre dois.
[thoughtful] **Voltando aos blocos: x um é a soma de q um e q dois.** **E x dois é a diferença.** Cada bloco é uma soma de dois senos, um lento e um rápido, e a amplitude de cada pedaço é inversamente proporcional à sua frequência: o modo rápido entra menor.
[calm, satisfied] **Conferindo: no instante zero, a velocidade do bloco um dá v sobre dois vezes um menos um, zero; e a do dois dá v.** Exatamente o empurrão do enunciado.

---

### E3-2 · o empurrão nos pêndulos
**Tela:** dois pêndulos (barras finas de 0,50 m, bolinhas de 250 g, teto hachurado em y = 3,0) ligados por uma mola κ entre as bolinhas, à esquerda; o pêndulo 2 recebe a seta violeta `v = 10 cm/s`. Embaixo, painel x(t) (origem em (−7, −2), t até −1) com x₁ e x₂ nascendo com o tempo; uma lupa vertical ×3 na amplitude. Cartão DADOS: `m = 250 g · l = 0,50 m · κ = 25 N/m · v = 10 cm/s NO 2 · g = 9,8 m/s²`.
**Coluna:**
- E3-2.1 `PÊNDULO: m ẍ = −(mg/l) x  ⇒  A GRAVIDADE FAZ A MOLA DA PAREDE: k_g = mg/l` [ensina]
- E3-2.2 `k_g = 0,25 · 9,8/0,50 = 4,9 N/m` [mecânica]
- E3-2.3 `ω₁² = k_g/m = g/l = 9,8/0,50 = 19,6  ⇒  ω₁ = 4,43 rad/s` [mecânica]
- E3-2.4 `ω₂² = g/l + 2κ/m = 19,6 + 2 · 25/0,25 = 19,6 + 200 = 219,6  ⇒  ω₂ = 14,8 rad/s` [mecânica]
- E3-2.5 `v/2ω₁ = 10/(2 · 4,43) = 1,13 cm ;  v/2ω₂ = 10/(2 · 14,8) = 0,34 cm` [mecânica]
- E3-2.6 `x₁ = 1,13 sen 4,43t − 0,34 sen 14,8t ;  x₂ = 1,13 sen 4,43t + 0,34 sen 14,8t  (cm)` (moldura) [mecânica]
- E3-2.7 ✓ `(1,13 + 0,34)/50 = 0,029 rad ≈ 1,7° :  ÂNGULO PEQUENO, O MODELO VALE` [ensina]

**Palco:** E3-2.p1 ("o pêndulo dois leva o empurrão") os pêndulos começam e as curvas nascem.

**Fala:**
[curious] **Agora o mesmo empurrão em dois pêndulos**: duzentos e cinquenta gramas pendurados em meio metro, ligados por uma mola de vinte e cinco newtons por metro, e o pêndulo dois sai com dez centímetros por segundo. Onde não tem parede, quem segura?
[thoughtful] **A gravidade. Para ângulo pequeno, o peso puxa a bolinha de volta com força proporcional ao deslocamento, e a constante é a massa vezes g sobre o comprimento: a mola da gravidade.** **Com esses números, quatro vírgula nove newtons por metro.** A bancada e os pêndulos são o mesmo problema.
[thoughtful] **O modo em fase só sente a gravidade: frequência ao quadrado g sobre l, dezenove vírgula seis, quatro vírgula quarenta e três radianos por segundo.** **O modo em oposição soma duas vezes kappa sobre a massa, duzentos: catorze vírgula oito.** Uma mola forte desse jeito deixa o segundo modo mais de três vezes mais rápido.
[thoughtful] **As amplitudes saem da fórmula de antes: velocidade sobre duas vezes cada frequência, um vírgula treze e zero vírgula trinta e quatro centímetro.** **E as posições, em centímetros, ficam assim.** O balanço lento manda, com um tremidinho rápido por cima.
[calm, satisfied] **Conferindo a hipótese: o maior desvio possível é um vírgula quarenta e sete centímetro em cinquenta, menos de dois graus.** Ângulo pequeno de verdade: a mola da gravidade vale.

---
### E4-1 · a troca: mola fraca, soma vira produto
**Tela:** os mesmos pêndulos (0,50 m, 250 g), agora com uma mola **fina** entre as bolinhas (κ = 0,20 N/m). O pêndulo 1 é afastado 5 cm e solto; o 2 começa parado. Embaixo, dois painéis empilhados (x₁ com origem em (−7, −1,0) e x₂ com origem em (−7, −2,6); t até −1 com 40 s), nascendo com o tempo; no E4-1.5 as envoltórias tracejadas (laranja-claro em x₁, laranja-escuro em x₂) nascem encostando nos picos. Cartão DADOS: `m = 250 g · l = 0,50 m · κ = 0,20 N/m · x₁(0) = 5 cm, x₂(0) = 0 · SOLTOS DO REPOUSO`.
**Coluna:**
- E4-1.1 `q₁(0) = (5 + 0)/2 = 2,5 cm ;  q₂(0) = (5 − 0)/2 = 2,5 cm ;  PARADOS ⇒ COSSENO` [mecânica]
- E4-1.2 `ω₁ = √(g/l) = √19,6 = 4,43 ;  ω₂ = √(19,6 + 2 · 0,20/0,25) = √21,2 = 4,60 rad/s` [mecânica]
- E4-1.3 `x₁ = q₁ + q₂ = 2,5(cos ω₁t + cos ω₂t) ;  x₂ = q₁ − q₂ = 2,5(cos ω₁t − cos ω₂t)` [mecânica]
- E4-1.4 `cos a + cos b = 2 cos((a + b)/2) cos((a − b)/2)` [ensina] (sublinha: `cos a − cos b = −2 sen((a + b)/2) sen((a − b)/2)`)
- E4-1.5 `x₁ = 5 cos(Δω t/2) cos ω̄t ;  x₂ = 5 sen(Δω t/2) sen ω̄t` (moldura) [mecânica] (sublinha: `ω̄ = (ω₁ + ω₂)/2 = 4,52 rad/s ;  Δω = ω₂ − ω₁ = 0,177 rad/s`)
- E4-1.6 ✓ `t = 0 :  x₁ = 5 · 1 · 1 = 5 cm ;  x₂ = 5 · 0 = 0` [ensina]

**Palco:** E4-1.p1 ("solta o primeiro") o pêndulo 1 é solto e as curvas nascem; o pêndulo 2 começa a se mexer aos poucos.

**Fala:**
[curious] Essa é a pergunta do módulo inteiro: como dois pêndulos ligados por uma mola trocam a energia sozinhos? Os mesmos pêndulos, só que agora com uma mola bem fraca, zero vírgula vinte newton por metro. **Afasta o primeiro cinco centímetros e solta, com o segundo parado.** Quanto tempo até o primeiro parar e o segundo ficar com tudo?
[thoughtful] **Os modos de novo: a semissoma e a semidiferença começam as duas em dois e meio centímetros, paradas, então são cossenos.** **As frequências: quatro vírgula quarenta e três e, com a mola fraca, quatro vírgula sessenta.** Quase iguais, e é aí que mora a graça.
[thoughtful] **Cada pêndulo é a soma ou a diferença de dois cossenos de frequências vizinhas.** **E soma de cossenos tem uma identidade de trigonometria: vira duas vezes o cosseno da média vezes o cosseno da meia diferença.** A diferença vira um produto de senos.
[thoughtful, emphatic] **Aplicando: o pêndulo um balança na média das frequências, dentro de um cosseno lento; o pêndulo dois, dentro de um seno lento.** Rápido por dentro, lento por fora. E o lento de um está noventa graus defasado do lento do outro: quando um está no máximo, o outro está no zero.
[calm, satisfied] **Conferindo no instante zero: o primeiro dá cinco centímetros, o segundo dá zero.** Exatamente o início.

---

### E4-2 · a troca: quanto tempo e para onde vai a energia
**Tela:** as curvas completam 40 s; uma chave violeta embaixo do eixo de x₁ marca de 0 até o primeiro zero da envoltória (`π/Δω`). À direita do painel, duas barras brancas de energia (E₁, E₂) que sobem e descem com o tempo, a soma sempre do mesmo tamanho (linha GEO tracejada no topo).
**Coluna:**
- E4-2.1 `x₁ PARA QUANDO cos(Δω t/2) = 0  ⇒  Δω t/2 = π/2  ⇒  t = π/Δω` [mecânica]
- E4-2.2 `t = π/0,177 = 17,7 s` (moldura) [mecânica]
- E4-2.3 `UM BALANÇO: 2π/ω̄ = 2π/4,52 = 1,39 s  ⇒  17,7/1,39 ≈ 13 BALANÇOS` [mecânica]
- E4-2.4 `E₁ ≈ E cos²(Δω t/2) ;  E₂ ≈ E sen²(Δω t/2) ;  E = ½ k_g A² = ½ · 4,9 · (0,05)² = 6,1 mJ` [ensina]
- E4-2.5 `MOLA FRACA:  ω₂ = ω₁√(1 + 2κ/mω₁²) ≈ ω₁(1 + κ/mω₁²)  ⇒  Δω ≈ (κ/m)/ω₁ = 0,8/4,43 = 0,181 rad/s` [ensina]
- E4-2.6 ✓ `ATALHO ERRA 2 % ;  A ENERGIA VAI E VOLTA EM 2π/Δω = 35,5 s :  f = f₂ − f₁ = 0,028 Hz` [ensina]

**Palco:** E4-2.p1 (junto com E4-2.4) as barras de energia nascem e acompanham as curvas.

**Fala:**
[thoughtful] **O primeiro pêndulo para quando o cosseno lento zera: meia diferença das frequências vezes o tempo igual a pi sobre dois.** **Dá dezessete vírgula sete segundos.** **Como cada balanço leva um vírgula trinta e nove segundo, são uns treze balanços até a energia toda passar.**
[thoughtful] **E a energia: cada pêndulo guarda o quadrado da sua envoltória, então a do primeiro cai como cosseno ao quadrado, e a do segundo sobe como seno ao quadrado.** Seis vírgula um milijoules no total, sempre a mesma soma, só trocando de dono. A mola fraca é a ponte: ela vai entregando um pouquinho de energia a cada balanço, sempre no ritmo certo.
[thoughtful] **Dá para prever isso sem a raiz exata: com mola fraca, a raiz de um mais um número pequeno é quase um mais a metade dele, e a diferença das frequências fica a mola do meio sobre a massa, dividida pela frequência de um pêndulo.** Zero vírgula cento e oitenta e um, contra zero vírgula cento e setenta e sete radianos por segundo.
[calm, satisfied] **Conferindo: o atalho erra dois por cento.** [EM×SUP 2] E a energia vai e volta a cada trinta e cinco segundos e meio: a frequência dessa ida e volta é a diferença das frequências dos modos. É a mesma conta do batimento do ensino médio, só que aqui o que pulsa é a energia passando de um pêndulo para o outro. Mola duas vezes mais fraca, troca duas vezes mais lenta.

---

### E5-1 · os desafinados: modos tortos
**Tela:** os mesmos dois pêndulos e a mesma mola fina, mas o pêndulo 2 com barra mais comprida (54,4 cm, régua GEO `+4,4 cm`). Embaixo, à esquerda, o plano de configuração (origem em (−5, −1,6), x₁ horizontal, x₂ vertical, 5 cm = 1,5 u) com as diagonais de 45° apagadas e, no E5-1.5, as duas retas dos modos novos nascendo do centro: lenta a 67,5° e rápida a −22,5°, com o arco âmbar `θ = 22,5°` entre a rápida e o eixo x₁. Cartão DADOS: `l₁ = 50,0 cm · l₂ = 54,4 cm · m = 250 g · κ = 0,20 N/m · c = κ/m = 0,8 s⁻²`.
**Coluna:**
- E5-1.1 `ẍ₁ = −(g/l₁ + c) x₁ + c x₂ ;  ẍ₂ = −(g/l₂ + c) x₂ + c x₁` [ensina]
- E5-1.2 `Ω₁² = 19,6 + 0,8 = 20,4 ;  Ω₂² = 9,8/0,544 + 0,8 = 18,0 + 0,8 = 18,8 s⁻²` [mecânica]
- E5-1.3 `x = (A₁ ; A₂) cos ωt  ⇒  [Ω₁² − ω²   −c ; −c   Ω₂² − ω²](A₁ ; A₂) = 0` [ensina]
- E5-1.4 `det = (Ω₁² − ω²)(Ω₂² − ω²) − c² = 0` [ensina]
- E5-1.5 `ω² = (Ω₁² + Ω₂²)/2 ± √((Δ/2)² + c²) = 19,6 ± √(0,64 + 0,64) = 19,6 ± 1,13` [mecânica] (sublinha com **gatilho próprio**, E5-1.5b: `Δ = Ω₁² − Ω₂² = 1,6 s⁻²  ⇒  ω = 4,30 E 4,55 rad/s`)
- E5-1.6 `tg 2θ = 2c/Δ = 1,6/1,6 = 1  ⇒  θ = 22,5°` [ensina]
- E5-1.7 ✓ `Δ = 0 (IGUAIS) ⇒ tg 2θ = ∞ ⇒ θ = 45° :  VOLTAM AS DIAGONAIS` [ensina]

**Palco:** E5-1.p1 ("o segundo pêndulo é quatro centímetros mais comprido") a barra 2 cresce; E5-1.p2 (junto com E5-1.6) as retas dos modos giram de 45° para 67,5° e −22,5°.

**Fala:**
[curious] **E se os pêndulos não forem iguais? O segundo agora é quatro vírgula quatro centímetros mais comprido**, com a mesma mola fraca e o mesmo início: o primeiro afastado, o segundo parado. Quanto da energia chega no segundo?
[thoughtful] **As equações mudam pouco: cada pêndulo com a sua gravidade, g sobre o seu comprimento, mais a mola do meio.** **Com números: vinte vírgula quatro para o primeiro e dezoito vírgula oito para o segundo.** Agora soma e diferença não desacoplam mais nada, porque os dois lados não são iguais. Precisa do caminho geral.
[thoughtful] **O caminho geral: procura um padrão em que os dois oscilam no mesmo ritmo, com amplitudes A um e A dois.** Isso vira uma matriz vezes o vetor das amplitudes igual a zero. **Para ter solução diferente de tudo zero, o determinante dessa matriz tem que ser zero.** É o passo dois da receita na versão de faculdade.
[thoughtful] **Resolvendo a equação do segundo grau em ômega ao quadrado: a média, mais ou menos uma raiz.** **Os dois modos ficam em quatro vírgula trinta no modo lento, e quatro vírgula cinquenta e cinco radianos por segundo no rápido.**
[thoughtful, emphatic] **E as formas dos modos entortam: no plano das posições, as retas que eram as diagonais giram vinte e dois graus e meio.** O modo lento fica quase só no pêndulo comprido, o rápido quase só no curto.
[calm, satisfied] **Conferindo o caso-limite: com os pêndulos iguais, a diferença zera, a tangente de dois téta explode, dois téta vai para noventa graus e téta volta a quarenta e cinco.** As diagonais de sempre.

---

### E5-2 · os desafinados: só metade passa
**Tela:** no plano de configuração, o ponto de partida (5 cm, 0) e suas duas componentes ao longo das retas tortas (setas finas laranja); o ponto passa a desenhar a trajetória, que nunca chega ao eixo x₂ (fica dentro de um losango inclinado). À direita do plano, painel x₂(t) (origem em (−3, −2,6), t até −0,6 com 40 s) com a envoltória tracejada tocando `0,71 A`; linha GEO tracejada em `A` mostrando onde chegaria se fossem iguais.
**Coluna:**
- E5-2.1 `(A ; 0) = A cos θ · (cos θ ; −sen θ) + A sen θ · (sen θ ; cos θ)` [mecânica] (sublinha: `RÁPIDO (cos θ ; −sen θ) · LENTO (sen θ ; cos θ)`)
- E5-2.2 `x₂ = A sen θ cos θ (cos ω_L t − cos ω_R t) = (A/2) sen 2θ (cos ω_L t − cos ω_R t)` [mecânica]
- E5-2.3 `MÁXIMO QUANDO OS COSSENOS SE OPÕEM:  (A/2) sen 2θ · 2 = A sen 2θ = A sen 45° = 0,71 A` [mecânica]
- E5-2.4 ⚠ `ENERGIA ∝ AMPLITUDE²  ⇒  (0,71)² = 0,50 :  SÓ METADE PASSA` (moldura) [ensina]
- E5-2.5 `FRAÇÃO = sen² 2θ = 4c²/(Δ² + 4c²) ;  Δ = 2c ⇒ 4c²/8c² = ½` [mecânica]
- E5-2.6 ✓ `SIMULAÇÃO: 50 % ;  E A MEIA TROCA EM π/(4,55 − 4,30) = 12,3 s` [ensina]

**Palco:** E5-2.p1 (junto com E5-2.2) o ponto desenha a trajetória e a curva x₂(t) nasce.

**Fala:**
[thoughtful] **O ponto de partida, cinco centímetros no primeiro e zero no segundo, se divide nas duas retas tortas: cosseno de téta no modo rápido e seno de téta no lento.** Cada pedaço oscila no seu ritmo.
[thoughtful] **O pêndulo dois recebe a parte de cada modo que cai no eixo dele, e as duas aparecem com sinais opostos: seno vezes cosseno de téta, vezes a diferença de dois cossenos.** Seno vezes cosseno é meio seno do dobro do ângulo.
[thoughtful] **O máximo vem quando os dois cossenos ficam opostos: a amplitude do segundo pêndulo chega a A vezes seno de quarenta e cinco graus, setenta e um por cento.** Nunca mais que isso.
[excited] **E a energia vai com o quadrado: zero vírgula setenta e um ao quadrado é meio.** Quatro centímetros a mais num pêndulo de meio metro, quase nove por cento, e só metade da energia atravessa. Essa é a armadilha do módulo: a troca completa exige pêndulos iguais.
[thoughtful] **A fórmula geral é o quadrado do seno de dois téta: quatro c ao quadrado sobre delta ao quadrado mais quatro c ao quadrado.** Quanto mais desafinado em relação ao tamanho do acoplamento, menos passa. É a mesma ideia da ressonância: energia só atravessa bem entre ritmos iguais.
[calm, satisfied] **Conferindo por simulação, integrando as equações: cinquenta por cento cravado, e a meia troca acontece em doze segundos e pouco.** Mais rápido que antes, e incompleto.

---

### E6-1 · duas massas penduradas: o método da combinação
**Tela:** teto hachurado em y = 3,0, x = −4; mola k, massa 1 (bloquinho rosa), mola k, massa 2; eixo z para baixo (seta laranja), origens no equilíbrio de cada massa (marcas GEO tracejadas). Cartão DADOS: `m = 0,50 kg (CADA) · k = 8,0 N/m (CADA MOLA) · z PARA BAIXO, A PARTIR DO EQUILÍBRIO · K = k/m = 16 s⁻²`.
**Coluna:**
- E6-1.1 `m z̈₁ = −k z₁ − k(z₁ − z₂) = −2k z₁ + k z₂` [ensina]
- E6-1.2 `m z̈₂ = −k(z₂ − z₁) = k z₁ − k z₂   (O PESO SAI: z MEDIDO DO EQUILÍBRIO)` [ensina]
- E6-1.3 `q = α z₁ + β z₂  ⇒  q̈ = α z̈₁ + β z̈₂ = K[(−2α + β) z₁ + (α − β) z₂]` [mecânica]
- E6-1.4 `QUERO UM MHS:  q̈ = −ω² q = −ω²(α z₁ + β z₂)` [ensina]
- E6-1.5 `−2α + β = −s α ;  α − β = −s β ,  s = ω²/K` [mecânica]
- E6-1.6 `β = (2 − s)α  ⇒  α = (1 − s)β = (1 − s)(2 − s)α  ⇒  s² − 3s + 1 = 0` (moldura) [mecânica]

**Palco:** E6-1.p1 ("puxa a de baixo e solta") a massa 2 é puxada para baixo e solta; as duas oscilam numa mistura irregular.

**Fala:**
[curious] Exercício seis, e é vertical: uma mola presa no teto, uma massa, outra mola igual, outra massa. **Puxa a de baixo e solta**: o movimento sai bagunçado. A missão é achar os dois modos, e o enunciado sugere um caminho elegante.
[thoughtful] **A massa de cima sente as duas molas: a de cima puxa contra o deslocamento dela, a de baixo puxa contra a diferença.** **A de baixo sente só uma mola, a do meio.** O peso não aparece porque z é medido a partir do equilíbrio: ele já foi cancelado pelas molas esticadas.
[thoughtful] **Agora o truque: inventa uma combinação, alfa vezes z um mais beta vezes z dois, e calcula a aceleração dela usando as duas equações.** **A gente quer que essa combinação seja um MHS: a aceleração dela igual a menos ômega ao quadrado vezes ela mesma.**
[thoughtful] **Comparando os coeficientes de z um e de z dois, saem duas condições, com s sendo ômega ao quadrado sobre K.** **Da primeira, beta é dois menos s vezes alfa; da segunda, alfa é um menos s vezes beta; juntando, s ao quadrado menos três s mais um igual a zero.** Uma equação do segundo grau escolhendo as frequências.

---

### E6-2 · duas massas penduradas: a razão áurea
**Tela:** à esquerda, a montagem vertical se divide em duas cópias lado a lado (x = −5,5 e −2,5): `LENTO` com as massas indo juntas, a de baixo com régua maior (`Φ`), e `RÁPIDO` com as massas em oposição, a de baixo com régua menor (`1/Φ`). Embaixo, o plano de configuração pequeno (origem em (−4, −2,2)) com as duas retas dos modos (perpendiculares) e o ângulo reto marcado.
**Coluna:**
- E6-2.1 `s = (3 ∓ √5)/2 = 0,382 OU 2,618` [mecânica]
- E6-2.2 `Φ = (1 + √5)/2 = 1,618 (RAZÃO ÁUREA) :  0,382 = 1/Φ² ;  2,618 = Φ²` [ensina]
- E6-2.3 `ω = √(sK) :  ω₁ = 4/Φ = 2,47 rad/s ;  ω₂ = 4Φ = 6,47 rad/s` (moldura) [mecânica]
- E6-2.4 `LENTO: β/α = 2 − 0,382 = 1,618 = Φ  ⇒  FORMA (1 ; Φ):  A DE BAIXO ANDA Φ VEZES MAIS` [ensina]
- E6-2.5 `RÁPIDO: β/α = 2 − 2,618 = −0,618 = −1/Φ  ⇒  FORMA (1 ; −1/Φ):  EM OPOSIÇÃO` [ensina]
- E6-2.6 `[2  −1 ; −1  1](1 ; Φ) = (2 − Φ ; Φ − 1) = (1/Φ²)(1 ; Φ) :  A MATRIZ SÓ ESCALA (NÃO GIRA)` [ensina]
- E6-2.7 ✓ `(1 ; Φ)·(1 ; −1/Φ) = 1 − 1 = 0 :  MODOS PERPENDICULARES` [ensina]

**Palco:** E6-2.p1 (junto com E6-2.4) as duas cópias nascem oscilando cada uma no seu modo.

**Fala:**
[thoughtful] **Bhaskara: s é três mais ou menos raiz de cinco, sobre dois, zero vírgula trezentos e oitenta e dois ou dois vírgula seiscentos e dezoito.** **E esses números têm nome: são o inverso do quadrado e o quadrado da razão áurea, um vírgula seiscentos e dezoito.**
[excited] **Então as frequências ficam quatro dividido pela razão áurea e quatro vezes a razão áurea: dois vírgula quarenta e sete e seis vírgula quarenta e sete radianos por segundo.** Duas molas e duas massas iguais, e a razão áurea aparece sozinha.
[thoughtful] **No modo lento, beta sobre alfa dá a própria razão áurea: as duas descem juntas e a de baixo anda um vírgula seis vezes mais.** Faz sentido: a de baixo está pendurada em duas molas em série, mais mole. **No modo rápido, menos o inverso da razão áurea: elas vão em sentidos opostos, e a de baixo anda menos.**
[thoughtful, emphatic] **E aqui está o que o módulo chama de autovetor: a matriz das molas, aplicada no padrão do modo lento, devolve o mesmo padrão, só multiplicado por um número.** Ela só estica, sem torcer. Esse número é o s, e o padrão é o modo. A combinação que o enunciado sugeriu é exatamente isso.
[calm, satisfied] **Conferindo: o produto escalar dos dois padrões dá um menos um, zero.** Modos perpendiculares, como nas diagonais da bancada.

---
### E7-1 · o desafio das 4 contas: o determinante 4 × 4
**Tela:** o fio de contas do módulo: suportes com face em x = −7,0 e x = −1,0 (L = 1,0 m = 6 u), fio em y = 1,5, quatro contas igualmente espaçadas (raio 0,13 u, borda rosa), legenda `ALTURA AMPLIADA 3×`; tensão `F_T` em azul nas pontas, só quando citada. A linha do desafio volta ao topo por 2 s (`E COM 4 CONTAS? QUAL É O ω₁ DO MODO MAIS GRAVE?`) e encolhe para o selo. Cartão DADOS: `L = 1,0 m · F_T = 2,0 N · μ = 2,0 kg/m · N = 4 CONTAS (CADA UMA LEVA O SEU PEDAÇO DE FIO)`.
**Coluna:**
- E7-1.1 `a = L/(N + 1) = 1,0/5 = 0,20 m ;  m = μ a = 2,0 · 0,20 = 0,40 kg` [mecânica]
- E7-1.2 `ω₀² = F_T/(m a) = 2,0/(0,40 · 0,20) = 25  ⇒  ω₀ = 5,0 rad/s` [mecânica]
- E7-1.3 `CONTA j:  ÿ_j = ω₀²(y_{j−1} − 2y_j + y_{j+1}) ;  y₀ = y₅ = 0` [ensina]
- E7-1.4 `y_j = A_j cos ωt  ⇒  c A_j − A_{j−1} − A_{j+1} = 0 ,  c = 2 − ω²/ω₀²` [mecânica]
- E7-1.5 `det [c −1 0 0 ; −1 c −1 0 ; 0 −1 c −1 ; 0 0 −1 c] = 0` [ensina]
- E7-1.6 `PELA 1ª LINHA:  D₄ = c D₃ − D₂ ;  D₁ = c ;  D₂ = c² − 1 ;  D₃ = c D₂ − D₁ = c³ − 2c` [mecânica]
- E7-1.7 `D₄ = c(c³ − 2c) − (c² − 1) = c⁴ − 3c² + 1 = 0` (moldura) [mecânica]

**Palco:** E7-1.p1 ("quatro contas") as contas balançam numa mistura qualquer; E7-1.p2 (junto com E7-1.6) a matriz ganha o realce da primeira linha e do bloco 3 × 3 que sobra.

**Fala:**
[curious] **Agora o desafio que ficou no fim do módulo: o mesmo fio de um metro, tensão de dois newtons, dois quilos por metro, só que com quatro contas.** Qual é a frequência do modo mais grave? Se você deixou a sua resposta nos comentários, confere agora.
[thoughtful] **Cinco espaços iguais de vinte centímetros, e cada conta carrega o seu pedaço de fio: quatrocentos gramas.** **A frequência de referência é a raiz da tensão sobre a massa vezes o espaçamento: cinco radianos por segundo.**
[thoughtful] **Cada conta é puxada pelas duas vizinhas, e as pontas do fio ficam presas em zero.** **Chutando um padrão com todo mundo no mesmo ritmo, cada linha vira o número c vezes a amplitude da conta menos as amplitudes das vizinhas.**
[thoughtful] **Quatro equações, quatro amplitudes: de novo, o determinante tem que ser zero.** **Abrindo pela primeira linha, o determinante quatro por quatro é c vezes o três por três menos o dois por dois, e o mesmo vale para os menores.** É uma escada: cada determinante sai dos dois anteriores.
[thoughtful] **Subindo a escada: c à quarta, menos três c ao quadrado, mais um, igual a zero.** Parece de quarto grau, mas só tem potências pares: é uma equação do segundo grau em c ao quadrado.

---

### E7-2 · o desafio das 4 contas: 3,09 rad/s e o espelho
**Tela:** o fio balança no modo 1 (pela fórmula exata) e depois os quatro modos aparecem um embaixo do outro em miniatura (x −7,0…−1,0, y 0,3; −0,6; −1,5; −2,4; altura ampliada), cada um com a sua frequência à direita. No E7-2.6, no modo 1 e no 3 uma linha tracejada vertical GEO no meio do fio e o segmento do meio fica destacado (horizontal), e ao lado nasce a miniatura das duas massas penduradas do exercício 6.
**Coluna:**
- E7-2.1 `c² = (3 ± √5)/2 = Φ² OU 1/Φ²  ⇒  c = ±Φ , ±1/Φ` [mecânica]
- E7-2.2 `ω² = ω₀²(2 − c) :  O MAIS GRAVE TEM O MAIOR c = Φ  ⇒  2 − Φ = 0,382 = 1/Φ²` [mecânica]
- E7-2.3 `ω₁ = ω₀/Φ = 5,0/1,618 = 3,09 rad/s` (moldura) [mecânica]
- E7-2.4 `OS QUATRO:  3,09 ; 5,88 ; 8,09 ; 9,51 rad/s  =  10 sen(nπ/10)` [mecânica]
- E7-2.5 `MODO 1:  A₂ = c A₁ = Φ A₁  ⇒  (1 ; Φ ; Φ ; 1)` [ensina]
- E7-2.6 ✓ `MODOS 1 E 3: O MEIO DO FIO FICA RETO = PONTA SOLTA  ⇒  ω₃/ω₁ = 8,09/3,09 = 2,618 = Φ² (O EXERCÍCIO 6)` [ensina]

**Palco:** E7-2.p1 (junto com E7-2.4) os quatro modos nascem um a um; E7-2.p2 (junto com E7-2.6) o meio reto se destaca e as massas penduradas aparecem ao lado.

**Fala:**
[thoughtful] **Resolvendo o segundo grau, c ao quadrado é três mais ou menos raiz de cinco sobre dois, e olha quem voltou: a razão áurea ao quadrado, ou o inverso dela.** Então c vale mais ou menos a razão áurea, ou mais ou menos o inverso.
[thoughtful] **A frequência ao quadrado é a de referência ao quadrado vezes dois menos c, e o mais grave vem do maior c: dois menos a razão áurea, zero vírgula trezentos e oitenta e dois.** **Tirando a raiz: cinco dividido pela razão áurea, três vírgula zero nove radianos por segundo.** Essa é a resposta do desafio.
[thoughtful] **Os outros três: cinco vírgula oitenta e oito, oito vírgula zero nove e nove vírgula cinquenta e um, e todos batem com a fórmula geral da cadeia, dez vezes o seno de n pi sobre dez.** Quatro contas, quatro modos.
[thoughtful] **A forma do modo mais grave sai da primeira equação: a segunda conta anda a razão áurea vezes a primeira.** As do meio sobem mais, as das pontas menos, como uma barriga só.
[excited] **E agora o espelho: nos modos um e três, o pedaço do fio do meio fica sempre na horizontal, e um fio horizontal não puxa nada para cima nem para baixo.** É como se ali fosse uma ponta solta. Metade do fio vira duas massas penduradas com a de baixo livre, exatamente o exercício seis. Por isso a razão entre esses dois modos é a razão áurea ao quadrado de novo. Dois problemas que pareciam diferentes são o mesmo.

---

### E8-1 · a corda do piano: o fundamental e os harmônicos
**Tela:** à esquerda, um fio de aço esticado entre dois cavaletes (x −7,0…−1,0, y 1,0), com um martelinho de feltro embaixo; régua GEO `0,400 m`; seta azul `F_T = 800 N` na ponta. Abaixo, uma régua de frequências (origem em (−7, −1,6), 0 a 10 kHz em 6 u) onde os harmônicos acendem como tracinhos violeta, 408 Hz em 408 Hz, até a linha tracejada de 10 kHz. Cartão DADOS: `F_T = 800 N · L = 0,400 m · m = 3,00 g · OUVIDO ATÉ 10 kHz`.
**Coluna:**
- E8-1.1 `μ = m/L = 3,00 g/0,400 m = 7,50 g/m = 0,00750 kg/m` [mecânica]
- E8-1.2 `v = √(F_T/μ) = √(800/0,00750) = √106 667 = 327 m/s` [mecânica]
- E8-1.3 `f₁ = v/2L = 327/(2 · 0,400) = 408 Hz` (moldura) [mecânica]
- E8-1.4 `f_n = n f₁ ≤ 10 000 Hz  ⇒  n ≤ 10 000/408 = 24,5  ⇒  n = 24` [mecânica]
- E8-1.5 `23 HARMÔNICOS ACIMA DO FUNDAMENTAL` (moldura) [mecânica]
- E8-1.6 ✓ `ESSAS FÓRMULAS SÃO O LIMITE DA CADEIA:  ω_n = 2ω₀ sen(nπ/2(N + 1)) → nπv/L` [ensina]

**Palco:** E8-1.p1 ("o martelo bate") o martelinho bate e o fio vibra no fundamental; E8-1.p2 (junto com E8-1.4) os tracinhos acendem na régua.

**Fala:**
[curious] Exercício oito: uma corda de piano de verdade. Aço, quarenta centímetros, três gramas, esticada com oitocentos newtons, o peso de uma pessoa grande. **O martelo bate.** Qual é a nota fundamental, e quantos harmônicos dela uma pessoa ainda consegue ouvir, se o ouvido vai até dez mil hertz?
[thoughtful] **A massa por metro: três gramas em quarenta centímetros, sete gramas e meio por metro.** **A velocidade da onda no fio é a raiz da tensão sobre a massa por metro: trezentos e vinte e sete metros por segundo.** Quase a velocidade do som no ar.
[thoughtful] **O fundamental: velocidade sobre duas vezes o comprimento, quatrocentos e oito hertz.** Fica entre o sol e o lá do meio do teclado.
[thoughtful] **Os harmônicos são múltiplos inteiros: dez mil dividido por quatrocentos e oito dá vinte e quatro e meio, então vão até o vigésimo quarto.** **São vinte e três harmônicos acima do fundamental, todos audíveis.** É isso que dá cor ao som do piano.
[thoughtful] [EM×SUP 3] **No ensino médio, essas duas fórmulas chegam prontas.** No módulo, elas saíram da cadeia de contas, quando as contas ficam muitas e coladas. E isso levanta a pergunta do próximo passo: quantas contas a cadeia precisa ter para imitar esse piano?

---

### E8-2 · a corda do piano: quantas contas fazem esse fio?
**Tela:** a corda vira cadeia: as contas aparecem sobre o fio (N = 5, depois 6, depois uma fileira densa até ficar contínua). À direita do esquema, um painel erro × N (origem em (−3, −2,6), N de 0 a 200 em 2,4 u; erro de 0 a 3 % na vertical, linha tracejada âmbar em 1 %), com duas curvas nascendo da esquerda para a direita: n = 1 (cai cedo) e n = 24 (cai tarde); os pontos N = 6 e N = 153 marcados.
**Coluna:**
- E8-2.1 `CADEIA: ω_n = 2ω₀ sen u ;  CORDA: ω_n = 2ω₀ u ;  u = nπ/2(N + 1)` [ensina]
- E8-2.2 `ERRO = 1 − sen u/u ;  sen u ≈ u − u³/6  ⇒  ERRO ≈ u²/6 = n²π²/24(N + 1)²` [mecânica]
- E8-2.3 `n = 1, ERRO < 1 %:  (N + 1)² > π²/0,24  ⇒  N + 1 > π/√0,24 = 6,41  ⇒  N = 6` [mecânica]
- E8-2.4 `CONFERE:  N = 6 ⇒ 0,84 % ;  N = 5 ⇒ 1,14 %` [mecânica]
- E8-2.5 `n = 24, ERRO < 1 %:  N + 1 > 24 · 6,41 = 154  ⇒  N = 153` (moldura) [mecânica]
- E8-2.6 ✓ `FIO REAL: 0,400 m ÷ 0,25 nm ≈ 1,6 · 10⁹ ÁTOMOS :  NENHUM ERRO AUDÍVEL` [ensina]

**Palco:** E8-2.p1 (junto com E8-2.3) as contas aparecem sobre o fio; E8-2.p2 (junto com E8-2.5) as curvas do painel nascem.

**Fala:**
[thoughtful] **A cadeia e a corda têm quase a mesma fórmula: a cadeia usa o seno de um ângulo u, a corda usa o próprio u.** Para ângulo pequeno, seno e ângulo quase empatam, e o erro da cadeia é exatamente essa diferença.
[thoughtful] **Pela série do seno, o seno é u menos u ao cubo sobre seis, então o erro relativo é u ao quadrado sobre seis.** Cresce com o número do harmônico ao quadrado e cai com o número de contas ao quadrado.
[thoughtful] **Para o fundamental errar menos de um por cento, N mais um tem que passar de seis vírgula quarenta e um: seis contas bastam.** **Conferindo com o seno exato: com seis contas, zero vírgula oitenta e quatro por cento; com cinco, um vírgula catorze, não serve.**
[excited] **Mas para o vigésimo quarto harmônico, o número do harmônico multiplica tudo: cento e cinquenta e três contas.** Seis contas acertam a nota, mas não acertam o timbre. Os harmônicos altos são os primeiros a perceber que a corda é feita de pedaços.
[calm, satisfied] **E o fio de verdade? Quarenta centímetros de aço com átomos a um quarto de nanômetro: um bilhão e seiscentos milhões de contas.** Para qualquer ouvido, contínuo. É por isso que a corda contínua é um modelo tão bom.

---

### E9-1 · pêndulos forçados: as duas respostas
**Tela:** os pêndulos do exercício 3 (l = 0,50 m, 250 g, mola κ = 25 N/m), e uma mãozinha GEO empurrando a bolinha 2 com `F = F₀ cos ωt` (seta azul pulsando). Embaixo, painel de amplitudes contra ω (origem em (−7, −2,8), ω de 0 a 20 rad/s em 6 u, amplitude em módulo, escala com corte em 6 cm) com as curvas |x₁| (laranja-claro) e |x₂| (laranja-escuro) nascendo da esquerda para a direita, assíntotas violeta tracejadas em ω₁ = 4,43 e ω₂ = 14,8. Cartão DADOS: `m = 250 g · l = 0,50 m · κ = 25 N/m · F = F₀ cos ωt NO 2 · F₀ = 0,50 N · SEM ATRITO`.
**Coluna:**
- E9-1.1 `m ẍ₁ = −k_g x₁ − κ(x₁ − x₂) ;  m ẍ₂ = −k_g x₂ − κ(x₂ − x₁) + F₀ cos ωt` [ensina]
- E9-1.2 `q̈₁ + ω₁² q₁ = F₀ cos ωt/2m ;  q̈₂ + ω₂² q₂ = −F₀ cos ωt/2m` [mecânica] (sublinha: `ω₁² = g/l = 19,6 ;  ω₂² = g/l + 2κ/m = 219,6`)
- E9-1.3 `ESTACIONÁRIO:  q₁ = F₀ cos ωt/2m(ω₁² − ω²) ;  q₂ = −F₀ cos ωt/2m(ω₂² − ω²)` [mecânica]
- E9-1.4 `x₁ = q₁ + q₂ = (F₀/2m) · (ω₂² − ω₁²)/[(ω₁² − ω²)(ω₂² − ω²)] · cos ωt` [mecânica]
- E9-1.5 `x₂ = q₁ − q₂ = (F₀/2m) · (ω₁² + ω₂² − 2ω²)/[(ω₁² − ω²)(ω₂² − ω²)] · cos ωt` (moldura nas duas) [mecânica]
- E9-1.6 ✓ `DOIS PICOS: ω = 4,43 E 14,8 rad/s (OS MODOS) ;  ω → 0 :  x₁ , x₂ > 0 (A MOLA ARRASTA O 1)` [ensina]

**Palco:** E9-1.p1 ("alguém empurra o pêndulo dois") a mão começa; E9-1.p2 (junto com E9-1.6) as curvas do painel nascem.

**Fala:**
[curious] Exercício nove. Os pêndulos do empurrão de antes, só que agora alguém empurra o pêndulo dois o tempo todo, com uma força que vai e volta num ritmo ômega. **A mão começa a empurrar.** Como cada pêndulo responde, em cada ritmo? E existe um ritmo especial?
[thoughtful] **As equações: as mesmas de sempre, com a força a mais só na equação do pêndulo dois.** **Somando e subtraindo, cada coordenada normal vira um oscilador forçado, recebendo metade da força, uma com sinal mais e a outra com sinal menos.** Um empurrão num pêndulo só é, ao mesmo tempo, meio empurrão em cada modo.
[thoughtful] **Sem atrito, a resposta estacionária de cada um é metade da força sobre a massa, dividida pela diferença entre a sua frequência ao quadrado e a do empurrão.** **O pêndulo um é a soma: juntando as frações, sobra a diferença das frequências ao quadrado em cima.** **O pêndulo dois é a diferença, e em cima aparece outra coisa: a soma das frequências ao quadrado menos duas vezes ômega ao quadrado.**
[calm, satisfied] **Conferindo: os denominadores zeram nas duas frequências dos modos, os dois picos de ressonância.** E com o ritmo bem lento os dois andam para o mesmo lado, como esperado. Mas repara no numerador do pêndulo dois: ele pode zerar.

---

### E9-2 · pêndulos forçados: o pêndulo empurrado que fica parado
**Tela:** o painel fica; no E9-2.1 a curva |x₂| toca o zero em ω = 10,9 (marca violeta e ponto turquesa). O palco passa a rodar nesse ritmo: a bolinha 2 parada sob a mão que empurra, a bolinha 1 balançando 2,0 cm; duas setas azuis iguais e opostas na bolinha 2 (`F` da mão e `κ(x₁ − x₂)` da mola). Rodapé GEO: `ABSORVEDOR DINÂMICO DE VIBRAÇÃO`.
**Coluna:**
- E9-2.1 `x₂ = 0  ⇔  ω₁² + ω₂² − 2ω² = 0  ⇒  ω² = (19,6 + 219,6)/2 = 119,6` [mecânica]
- E9-2.2 `ω = √119,6 = 10,9 rad/s :  O PÊNDULO EMPURRADO FICA PARADO` (moldura) [ensina]
- E9-2.3 `x₁ = (0,50/0,50) · 200/[(19,6 − 119,6)(219,6 − 119,6)] = 200/(−10 000) = −0,020 m  ⇒  x₁ = −0,020 cos ωt (m)` [mecânica]
- E9-2.4 `NO 2:  κ(x₁ − x₂) = 25 · (−0,020) cos ωt = −0,50 cos ωt = −F` [mecânica]
- E9-2.5 ✓ `ω² = 119,6 = g/l + κ/m :  O RITMO DO PÊNDULO 1 SOZINHO, COM O 2 TRAVADO` [ensina]
- E9-2.6 `UM OSCILADOR SINTONIZADO SEGURA O OUTRO:  MÁQUINAS, PONTES, PRÉDIOS` [ensina]

**Palco:** E9-2.p1 (junto com E9-2.2) o palco entra no ritmo de 10,9 rad/s; E9-2.p2 (junto com E9-2.4) nascem as duas setas opostas.

**Fala:**
[thoughtful] **O numerador do pêndulo dois zera quando ômega ao quadrado é a média das duas frequências ao quadrado: cento e dezenove vírgula seis.** **Dez vírgula nove radianos por segundo: nesse ritmo, o pêndulo que está sendo empurrado não se mexe.**
[curious] E se ele não se mexe, quem está fazendo o quê? **O pêndulo um balança com dois centímetros, em oposição à força.** **E a mola do meio, esticada por esse balanço, puxa o pêndulo dois com meio newton, exatamente contra a mão.** As duas forças se cancelam a cada instante, e o pêndulo dois fica parado.
[calm, satisfied] **Conferindo de um jeito independente: cento e dezenove vírgula seis é g sobre l mais kappa sobre m, a frequência do pêndulo um sozinho com o pêndulo dois travado.** Não é ressonância, é o contrário, uma antirressonância: o empurrão está no ritmo do pêndulo um sozinho, com o dois travado, e o que o um devolve pela mola anula o empurrão.
[thoughtful] **Isso tem nome: absorvedor dinâmico de vibração.** Pendura um oscilador sintonizado numa máquina que vibra, e a máquina para de vibrar naquele ritmo. Os prédios muito altos usam a mesma ideia, com uma massa enorme pendurada lá em cima e amortecedores para segurar o resto da faixa.

---
### E10-1 · o CO₂: três massas, duas ligações
**Tela:** a molécula de CO₂ do gancho, grande, em y = 1,4 (O, C, O em x = −6,0; −4,0; −2,0; bolinhas com borda rosa, O maiores; ligações como molas de aço), com eixos x₁, x₂, x₃ (setas laranja finas) saindo de cada equilíbrio (marcas GEO). Cartão DADOS: `OXIGÊNIO M = 16 u · CARBONO m = 12 u · LIGAÇÕES = MOLAS IGUAIS k · SÓ AO LONGO DA LINHA`.
**Coluna:**
- E10-1.1 `M ẍ₁ = k(x₂ − x₁) ;  m ẍ₂ = k(x₁ − x₂) + k(x₃ − x₂) ;  M ẍ₃ = k(x₂ − x₃)` [ensina]
- E10-1.2 `SOMA:  M ẍ₁ + m ẍ₂ + M ẍ₃ = 0  ⇒  O CENTRO DE MASSA NÃO ACELERA` [mecânica]
- E10-1.3 `AS LIGAÇÕES:  u = x₂ − x₁ ;  w = x₃ − x₂` [ensina]
- E10-1.4 `ü = ẍ₂ − ẍ₁ = −(k/M + k/m) u + (k/m) w ;  ẅ = −(k/M + k/m) w + (k/m) u` [mecânica]
- E10-1.5 `ü + ẅ = −(k/M)(u + w)  ⇒  ω₁² = k/M` [mecânica]
- E10-1.6 `ü − ẅ = −(k/M + 2k/m)(u − w)  ⇒  ω₂² = k/M + 2k/m` (moldura nas duas) [mecânica]

**Palco:** E10-1.p1 ("cutuca um oxigênio") um oxigênio é afastado e solto; a molécula vibra numa mistura.

**Fala:**
[curious] Último exercício, e ele paga a pergunta do começo. O gás carbônico ao longo da sua linha: dois oxigênios de dezesseis unidades de massa nas pontas, um carbono de doze no meio, e as ligações químicas tratadas como molas iguais. **Cutuca um oxigênio e solta.** Quais são os modos, e qual a razão entre as frequências?
[thoughtful] **Passo um: uma equação por átomo. Cada oxigênio sente só a sua ligação; o carbono sente as duas.** **Somando as três com as massas, as forças internas se cancelam: o centro de massa não acelera**, igual aos carrinhos do primeiro exercício.
[thoughtful] **Para os modos, o melhor é olhar o quanto cada ligação estica ou encolhe, u e w.** **Subtraindo as equações, cada ligação acelera puxada por ela mesma e empurrada pela outra, com o carbono fazendo a ponte.** É um par acoplado igualzinho à bancada, só que de ligações.
[thoughtful] **Somando as duas: o termo do carbono some, e sobra a frequência ao quadrado igual a k sobre a massa do oxigênio.** **Subtraindo: o termo do carbono entra em dobro, e a frequência ao quadrado vira k sobre a massa do oxigênio mais duas vezes k sobre a massa do carbono.** Soma e diferença, de novo resolvendo tudo.

---

### E10-2 · o CO₂: a razão das frequências e o que o modelo erra
**Tela:** a molécula se divide em três cópias empilhadas à esquerda (y 1,6; 0,0; −1,6): `SIMÉTRICO` (C parado, os O em oposição), `ASSIMÉTRICO` (os O juntos para um lado, o C para o outro com régua `8/3` maior) e `TRANSLAÇÃO` (os três juntos, deslizando, `ω = 0`). Rodapé direito pequeno, no E10-2.4, um mini-quadro `MEDIDO` com duas barras violeta (`40,2 THz` e `70,4 THz`).
**Coluna:**
- E10-2.1 `MODO 1 (SÓ u + w MEXE; u − w = 0):  u = w  ⇒  O CARBONO PARADO, OS OXIGÊNIOS EM OPOSIÇÃO :  SIMÉTRICO` [ensina]
- E10-2.2 `MODO 2 (SÓ u − w MEXE; u + w = 0):  u = −w  ⇒  OS OXIGÊNIOS JUNTOS, O CARBONO CONTRA :  2M x₁ + m x₂ = 0 ⇒ x₂ = −(8/3) x₁` [ensina]
- E10-2.3 `ω₂/ω₁ = √(1 + 2M/m) = √(1 + 2 · 16/12) = √(11/3) = 1,91` (moldura) [mecânica]
- E10-2.4 ⚠ `MEDIDO: 70,4 THz / ≈ 40,2 THz ≈ 1,75  ⇒  O MODELO ERRA ≈ 9 %` [ensina]
- E10-2.5 `TRÊS MASSAS NA LINHA, TRÊS MODOS:  O TERCEIRO É x₁ = x₂ = x₃ , ω = 0` [ensina]
- E10-2.6 ✓ `ω₁ = 2π f₁  ⇒  k = M ω₁² = M(2π f₁)² ≈ 1,7 kN/m :  UMA LIGAÇÃO QUÍMICA É UMA MOLA DURA` [ensina]

**Palco:** E10-2.p1 (junto com E10-2.1) as três cópias nascem, cada uma no seu modo; E10-2.p2 (junto com E10-2.4) o mini-quadro nasce.

**Fala:**
[thoughtful] **No modo da soma, a diferença entre as ligações fica zero: as duas esticam juntas e encolhem juntas, o carbono fica parado e os oxigênios vão e voltam em oposição.** É a molécula respirando. **No modo da diferença, é a soma que fica zero: quando uma ligação estica a outra encolhe, os oxigênios andam para o mesmo lado e o carbono vai para o outro, andando oito terços vezes mais, quase o triplo, para o centro de massa ficar no lugar.**
[thoughtful] **A razão das frequências é a raiz de um mais duas vezes a massa do oxigênio sobre a do carbono: raiz de onze terços, um vírgula noventa e um.** A constante da mola nem aparece: a resposta só depende das massas.
[thoughtful] **E na molécula de verdade? Medindo a luz que ela absorve, o modo assimétrico fica em setenta trilhões de hertz e o simétrico perto de quarenta: razão um vírgula setenta e cinco.** O modelo erra uns nove por cento. Não é um erro de conta: as duas ligações de verdade conversam entre si, e o modelo trata cada uma como uma mola independente. Para um modelo de duas molas, nove por cento é muito bom.
[thoughtful] **E o terceiro modo ao longo da linha é aquele dos carrinhos: os três juntos, frequência zero.** Três massas, três modos.
[calm, satisfied] **Conferindo a escala: da frequência do modo simétrico sai a constante da ligação, perto de mil e setecentos newtons por metro.** Uma mola dura, numa coisa milhões de vezes menor que um grão de areia.

---

### E10-3 · por que o CO₂ segura o infravermelho e o N₂ não
**Tela:** volta a fila do gancho (N₂, O₂, CO₂). Sinais de carga pequenos nos átomos do CO₂ (`+` no C, `−` nos O, Space Grotesk 18 px, brancos) e um pontinho turquesa marcando o **centro da carga negativa** (meio dos dois O). Passo a passo: o N₂ vibra (o centro não sai do lugar); o CO₂ simétrico (os O em oposição: o pontinho fica parado sobre o C); o CO₂ assimétrico (o pontinho fica e o C sai dele: uma seta turquesa fina `DIPOLO` oscila); por último, a dobra: o C sobe e os O descem (transversal, como as contas do fio), com a etiqueta `DOBRA · 15 μm`. O traço lima do infravermelho atravessa de novo no final.
**Coluna:**
- E10-3.1 `N₂: DOIS ÁTOMOS IGUAIS, UM MODO :  NENHUMA CARGA SE SEPARA` [ensina]
- E10-3.2 `CO₂ SIMÉTRICO:  O CENTRO DOS OXIGÊNIOS FICA SOBRE O CARBONO :  NENHUM DIPOLO OSCILA` [ensina]
- E10-3.3 `CO₂ ASSIMÉTRICO:  O CARBONO (+) CONTRA OS OXIGÊNIOS (−)  ⇒  DIPOLO OSCILANDO A 70,4 THz` [ensina]
- E10-3.4 `λ = c/f = 3,00 · 10⁸/(7,04 · 10¹³) = 4,26 · 10⁻⁶ m = 4,26 μm :  INFRAVERMELHO` (moldura) [mecânica]
- E10-3.5 `E A DOBRA (TRANSVERSAL): 20,0 THz ⇒ 15 μm, A FAIXA DO CALOR QUE O CHÃO DEVOLVE` [ensina]
- E10-3.6 ✓ `LUZ E MOLÉCULA NO MESMO RITMO :  RESSONÂNCIA, DE NOVO` [ensina]

**Palco:** E10-3.p1 (junto com E10-3.1) os modos passam um a um; E10-3.p2 (junto com E10-3.6) o infravermelho atravessa e só o CO₂ responde.

**Fala:**
[thoughtful] Agora sim, a resposta. A luz é um campo elétrico que vai e volta. Para uma molécula absorver essa luz, ela precisa ter carga elétrica que vai e volta no mesmo ritmo. **O nitrogênio tem dois átomos iguais e um modo só: os dois se afastam e se aproximam, e nenhum lado fica mais positivo que o outro.** Não tem onde a luz segurar.
[thoughtful] **No gás carbônico, o carbono fica levemente positivo e os oxigênios levemente negativos. No modo simétrico, o centro das cargas negativas fica sempre em cima do carbono: nenhum dipolo oscila, e a luz também passa direto.**
[excited] **Mas no modo assimétrico o carbono sai do meio dos oxigênios: a carga positiva vai para um lado e a negativa para o outro, setenta trilhões de vezes por segundo.** Esse é o modo que conversa com a luz. **Dividindo a velocidade da luz por essa frequência: quatro vírgula vinte e seis micrômetros, infravermelho.**
[thoughtful] **E, saindo da linha reta, existe mais um modo de vibrar que o modelo em uma dimensão não enxerga: a dobra, transversal, como as contas do fio.** Ela também balança a carga, e cai em quinze micrômetros, bem na faixa do calor que o chão devolve para o céu. É ela a principal responsável pelo efeito estufa do gás carbônico.
[calm, satisfied] **Conferindo a ideia que amarra tudo: a luz só é absorvida quando entra no ritmo de um modo normal que mexe a carga.** É ressonância de novo, a mesma ideia dos pêndulos trocando energia, agora entre a luz e a molécula.

---

### S1 · a receita de volta e o fim das oscilações
**Tela:** o cartão da receita do H2 volta (o dicionário do ponto no topo); ao lado de cada pergunta, miniaturas dos exercícios onde ela trabalhou mais: ① E6 e E10 (equações), ② E5, E6, E7 (determinante e autovetor), ③ E3 e E4 (condições iniciais), ④ E5 e E10 (⚠ conferências que pegaram armadilha). Depois, as três faixas do A1 (`MHS` · `AMORTECIDAS E FORÇADAS` · `ACOPLADAS`) acendem com ✓, e uma seta GEO aponta para `ONDAS MECÂNICAS`.
**Coluna:** S1.1 (o cartão volta), S1.2 (as miniaturas), S1.3 (as três faixas).

**Fala:**
[calm, satisfied] **Dez exercícios, e a receita foi sempre a mesma.** Uma equação por massa, com o ponto marcando cada derivada. Os modos, por soma e diferença quando o sistema é simétrico, e pelo determinante quando não é. A solução como soma dos modos, ajustada pelo começo. E a conferência, que pegou duas armadilhas: os pêndulos desafinados, que só trocam metade, e o modelo do gás carbônico, que erra nove por cento.
[thoughtful] **E por trás de tudo, a ideia do módulo: os modos normais são os padrões que a matriz das molas só estica.** Cada um é um oscilador independente, com a sua energia, e todo movimento é uma soma deles. Dos carrinhos à molécula, foi sempre isso.
[thoughtful] **Com este vídeo fecham os três módulos de oscilações da nossa Física Dois.** Começou com uma massa numa mola, ganhou atrito e força de fora, e terminou com muitas massas trocando energia, até virar uma corda.

---

### S2 · CTA e prévia do próximo módulo
**Tela:** o fio de 47 contas do módulo balançando no modo 1; uma conta perto da ponta esquerda é puxada sozinha e solta, e o pulso começa a andar pelo fio (EDO da cadeia, câmera parada). `PRÓXIMO MÓDULO · ONDAS MECÂNICAS` em turquesa pequeno no topo. No meio, a pergunta para os comentários: `QUAL EXERCÍCIO FOI O MAIS DIFÍCIL?`. No fim, logo do canal e `INSCREVA-SE` discreto.
**Coluna:** S2.1 (o pulso), S2.2 (o cartão), S2.3 (o fim).

**Fala:**
[curious] **E repara no que acontece quando a gente puxa uma conta só, perto da ponta.** O movimento não fica ali: ele anda pelo fio, de conta em conta. Isso é uma onda, e é por ela que a gente vai seguir: velocidade, energia que viaja, reflexão, som. Isso a gente vai ver no módulo de ondas mecânicas.
[happy] **Conta nos comentários qual desses dez exercícios foi o mais difícil para você**, e qual você acertou antes de ver a resolução. A Física Dois inteira está sendo montada aqui no canal, na ordem de um curso de graduação, com teoria e exercícios de cada módulo. **Se está te ajudando, se inscreve no Parallax Lab, ativa o sininho e manda para aquele colega que está na mesma matéria.** Até a próxima.

---
## (c) Matemática linha a linha

Tudo conferido em `verificacao/verifica_23e1.py` (**118/118 OK**, saída em `verificacao/saida.txt`). g = 9,8 m/s². As linhas da coluna de cada âncora em (b) são a conta inteira na tela; aqui ficam as passagens de apoio, as hipóteses e a plausibilidade.

**C1. Dois carrinhos (E1, Sears Q13.7).** Parede: m ẍ = −kx ⇒ ω = √(k/m) = √16 = 4,0 rad/s, T = 1,571 s. Par: m ẍ₁ = k(x₂ − x₁), m ẍ₂ = −k(x₂ − x₁). Soma: m(ẍ₁ + ẍ₂) = 0 (CM sem aceleração). u = x₂ − x₁: ü = −(k/m)u − (k/m)u = −(2k/m)u ⇒ ω = √32 = 5,657 rad/s, T = 1,111 s, T_par/T_parede = 1/√2. Leitura equivalente: massa reduzida m/2 (Sears Ex. 13.7 faz "m → m/2"); a tela não usa o nome. Dois modos: ω = 0 (translação) e √(2k/m).

**C2. Ler a solução (E2).** x₁ = 2 cos 4t + cos 8t, x₂ = 2 cos 4t − cos 8t (cm). x(0) = (3, 1); ẋ₁ = −8 sen 4t − 8 sen 8t, ẋ₂ = −8 sen 4t + 8 sen 8t ⇒ ẋ(0) = 0; ẍ₁ = −32 cos 4t − 64 cos 8t. k = mω₁² = 0,50·16 = 8,0; k + 2κ = mω₂² = 32 ⇒ κ = 12 (os números do T1). Substituição: m ẍ₁ + k x₁ + κ(x₁ − x₂) = (−16 + 16) cos 4t + (−32 + 8 + 24) cos 8t = 0 (e o mesmo para x₂). Energia em t = 0: ½·8·0,03² + ½·8·0,01² + ½·12·0,02² = 3,6 + 0,4 + 2,4 = 6,4 mJ; modo em fase (2, 2 cm): 3,2 mJ; em oposição (1, −1 cm): 0,8 + 2,4 = 3,2 mJ; soma sem termo cruzado (ortogonalidade dos modos na energia). Energia total constante no tempo (conferida por derivada simbólica). ω₂/ω₁ = 2 ⇒ período comum 2π/4 = 1,571 s.

**C3. Impulso (E3-1, Moysés P.15).** Coordenadas normais q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2 com q̈₁ = −ω₁²q₁ (ω₁² = k/m) e q̈₂ = −ω₂²q₂ (ω₂² = (k + 2κ)/m), do T1. CI: q(0) = 0, q̇₁(0) = v/2, q̇₂(0) = −v/2 ⇒ q₁ = (v/2ω₁) sen ω₁t, q₂ = −(v/2ω₂) sen ω₂t. x₁ = (v/2)[sen ω₁t/ω₁ − sen ω₂t/ω₂], x₂ = (v/2)[sen ω₁t/ω₁ + sen ω₂t/ω₂] (igual à resposta do Moysés; substituída nas equações no script).

**C4. Pêndulos com impulso (E3-2, Moysés P.14).** Ângulo pequeno: componente horizontal do peso −mg sen θ ≈ −mg x/l ⇒ "mola da gravidade" k_g = mg/l = 0,25·9,8/0,50 = 4,9 N/m. ω₁² = g/l = 19,6 ⇒ 4,427 rad/s; ω₂² = 19,6 + 2·25/0,25 = 219,6 ⇒ 14,819 rad/s. v/2ω₁ = 10/8,854 = 1,129 cm; v/2ω₂ = 10/29,64 = 0,337 cm ⇒ x₁ = 1,13 sen 4,43t − 0,34 sen 14,8t, x₂ = 1,13 sen 4,43t + 0,34 sen 14,8t (cm), **igual ao gabarito do Moysés**. Plausibilidade: desvio máximo 1,47 cm em 50 cm, 1,7°.

**C5. Troca com mola fraca (E4).** κ = 0,20 N/m ⇒ κ/m = 0,8 s⁻²; ω₂ = √21,2 = 4,6043; ω̄ = 4,516; Δω = 0,1772 rad/s. Identidades: cos a + cos b = 2 cos((a+b)/2) cos((a−b)/2); cos a − cos b = −2 sen((a+b)/2) sen((a−b)/2). Com a = ω₁t, b = ω₂t: x₁ = 5 cos(Δωt/2) cos ω̄t, x₂ = 5 sen(Δωt/2) sen ω̄t (o sinal: (a − b)/2 = −Δωt/2 e o seno é ímpar). Primeiro zero de x₁: t = π/Δω = 17,73 s; período médio 2π/ω̄ = 1,391 s; 12,7 balanços. Energia de cada pêndulo ≈ E cos²(Δωt/2) e E sen²(Δωt/2) (aproximação de acoplamento fraco: a energia na mola do meio é ≤ ½κ(5 cm)² = 0,25 mJ, 4 % de E), E = ½k_gA² = 6,125 mJ. Simulação (RK45): em ~17,7 s o pêndulo 2 tem > 99 % da energia. Atalho: ω₂ = ω₁√(1 + 2κ/mω₁²) ≈ ω₁(1 + κ/mω₁²) ⇒ Δω ≈ (κ/m)/ω₁ = 0,1807 (erro 2,0 %). Ida e volta da energia: 2π/Δω = 35,5 s, f = Δω/2π = 0,0282 Hz = f₂ − f₁.

**C6. Desafinados (E5, Feynman §49-4).** l₂ escolhido para Δ = g/l₁ − g/l₂ = 2c (c = κ/m = 0,8): g/l₂ = 18,0 ⇒ l₂ = 0,5444 m (+4,4 cm, 8,9 %). Matriz [[Ω₁², −c], [−c, Ω₂²]] com Ω₁² = 20,4, Ω₂² = 18,8. det = (Ω₁² − ω²)(Ω₂² − ω²) − c² = 0 ⇒ ω² = 19,6 ± √(0,8² + 0,8²) = 19,6 ± 1,131 ⇒ ω = 4,2975 e 4,5532 rad/s. Autovetores: rápido (cos θ, −sen θ) e lento (sen θ, cos θ), tg 2θ = 2c/Δ = 1 ⇒ θ = 22,5° (lento a 67,5°: quase só no pêndulo comprido). (A, 0) = A cos θ·rápido + A sen θ·lento ⇒ x₂ = A sen θ cos θ (cos ω_L t − cos ω_R t); máximo |x₂| = A sen 2θ = 0,707 A. Fração de energia = sen² 2θ = 4c²/(Δ² + 4c²) = ½. Simulação: amplitude máx 0,707 A e energia máx do pêndulo 2 = 0,50 da inicial (contando ½mẋ² + ½(mg/l₂)x²); meia troca em π/(ω_R − ω_L) = 12,3 s. Caso-limite Δ = 0: fração 1, θ = 45°.

**C7. Massas penduradas (E6, Moysés P.18).** Com a figura (1 em cima, 2 embaixo): m z̈₁ = −2k z₁ + k z₂; m z̈₂ = k z₁ − k z₂. **O gabarito do Moysés traz as duas trocadas** (z̈₁ + Kz₁ = Kz₂; z̈₂ + 2Kz₂ = Kz₁), o que corresponde à massa 2 presa ao teto; a tela usa a versão da figura. Método do enunciado: q = αz₁ + βz₂ ⇒ q̈ = K[(−2α + β)z₁ + (α − β)z₂] = −ω²(αz₁ + βz₂) ⇒ −2α + β = −sα, α − β = −sβ (s = ω²/K) ⇒ β = (2 − s)α e α = (1 − s)β ⇒ (1 − s)(2 − s) = 1 ⇒ s² − 3s + 1 = 0 ⇒ s = (3 ∓ √5)/2 = 1/Φ², Φ² (Φ = (1 + √5)/2, Φ² = Φ + 1). Com K = 16: ω₁ = 4/Φ = 2,472, ω₂ = 4Φ = 6,472 rad/s, ω₂/ω₁ = Φ². Formas: β/α = 2 − s = Φ e −1/Φ (como a matriz [[2, −1], [−1, 1]] é simétrica, os coeficientes da coordenada normal coincidem com a forma do modo). Autovetor: [[2, −1], [−1, 1]](1, Φ) = (2 − Φ, Φ − 1) = (1/Φ²)(1, Φ). Ortogonais: 1 − Φ/Φ = 0.

**C8. Quatro contas (E7, desafio do T3).** a = 0,20 m, m = 0,40 kg, ω₀² = 2,0/(0,40·0,20) = 25. Determinante tridiagonal por cofatores da 1ª linha: D_n = c D_{n−1} − D_{n−2}, D₁ = c, D₂ = c² − 1, D₃ = c³ − 2c, D₄ = c⁴ − 3c² + 1 (conferido com o det direto). c² = (3 ± √5)/2 ⇒ c = ±Φ, ±1/Φ. ω² = 25(2 − c): 2 − Φ = 1/Φ² ⇒ ω₁ = 5/Φ = 3,090 rad/s; demais 5,878; 8,090; 9,511 = 10 sen(nπ/10). Modo 1 = (1, Φ, Φ, 1). **Espelho:** nos modos simétricos (1 e 3) y₂ = y₃, o segmento do meio é horizontal e não exerce força vertical; as equações das contas 1 e 2 viram as do E6 com K = 25 (conferido: autovalores iguais), por isso ω₃/ω₁ = Φ².

**C9. Corda de piano (E8, Sears 15.40).** μ = 0,00750 kg/m; v = √(800/0,0075) = 326,6 m/s; f₁ = 408,2 Hz (entre G4 = 392 e G♯4 = 415 Hz); n ≤ 10 000/408,2 = 24,5 ⇒ 24 harmônicos audíveis, 23 acima do fundamental (resposta do (b) do Sears, que pergunta pelos "superiores"). Cadeia × corda: ω_n(N) = 2ω₀ sen u, u = nπ/2(N+1); corda: 2ω₀u (o limite do T3). Erro = 1 − sen u/u ≈ u²/6 = n²π²/24(N+1)². n = 1: N + 1 > π/√0,24 = 6,413 ⇒ N = 6 (erro exato 0,84 %; N = 5: 1,14 %). n = 24: N + 1 > 153,9 ⇒ N = 153 (exato: 0,996 %; N = 152: 1,009 %). Fio real: 0,400 m/0,25 nm = 1,6·10⁹ átomos (ordem de grandeza).

**C10. Pêndulos forçados e o absorvedor (E9, Moysés P.16).** Coordenadas normais: q̈₁ + ω₁²q₁ = F₀ cos ωt/2m; q̈₂ + ω₂²q₂ = −F₀ cos ωt/2m (ω₁² = 19,6, ω₂² = 219,6). Estacionário sem atrito: q₁ = F₀/[2m(ω₁² − ω²)], q₂ = −F₀/[2m(ω₂² − ω²)] (vezes cos ωt). x₁ = (F₀/2m)(ω₂² − ω₁²)/[(ω₁² − ω²)(ω₂² − ω²)]; x₂ = (F₀/2m)(ω₁² + ω₂² − 2ω²)/[...] (substituídas nas equações no script). **O gabarito do Moysés escreve "F₀/m · k" no x₁, que só fecha a unidade com k significando k/m** (K do texto); com κ/m: (F₀/m)(κ/m)/[...] = (F₀/2m)(2κ/m)/[...], idêntico ao nosso. Antirressonância: ω² = (19,6 + 219,6)/2 = 119,6 ⇒ 10,936 rad/s; lá x₂ = 0 e x₁ = (1,0)(200)/[(−100)(100)] = −0,020 m = −F₀/κ, e a mola puxa o 2 com κx₁ = −0,50 cos ωt = −F. 119,6 = g/l + κ/m (pêndulo 1 com o 2 travado). Absorvedor dinâmico de vibração (Frahm, 1909); nos prédios altos, amortecedores de massa sintonizada (com atrito, para cobrir uma faixa): só a ideia, sem número.

**C11. CO₂ (E10, Moysés P.17).** M ẍ₁ = k(x₂ − x₁); m ẍ₂ = k(x₁ − x₂) + k(x₃ − x₂); M ẍ₃ = k(x₂ − x₃). **O gabarito do Moysés traz "m ẍ₂ = −k(x₂ − x₃) − k(x₁ − x₂)"**: o segundo termo está com o sinal trocado (o resto da resposta, (b) e (c), está certo). u = x₂ − x₁, w = x₃ − x₂: ü = −(K + K')u + K'w, ẅ = −(K + K')w + K'u (K = k/M, K' = k/m). u + w: ω₁² = k/M (simétrico, u = w, C parado); u − w: ω₂² = k/M + 2k/m (assimétrico, u = −w, x₂ = −(2M/m)x₁ = −(8/3)x₁). ω₂/ω₁ = √(11/3) = 1,915. Medido: assimétrico 2349 cm⁻¹ = 70,4 THz; simétrico dividido por ressonância de Fermi em 1285 e 1388 cm⁻¹, média ≈ 1337 ≈ 1340 cm⁻¹ = 40,2 THz ⇒ razão ≈ 1,75; o modelo erra ≈ 9 %. Causa: interação entre as ligações (termo cruzado de força), que o modelo de molas independentes ignora; com uma constante cruzada de ~9 % de k a razão bate (estimativa, não vai para a tela). k ≈ Mω₁² = 16 u·(2π·40,2 THz)² ≈ 1,7 kN/m. λ = 1/2349 cm = 4,26 μm; dobra 667 cm⁻¹ = 20,0 THz ⇒ 15,0 μm. Física do infravermelho (E10-3): absorção exige dipolo elétrico oscilando no ritmo da luz (o quadro clássico do oscilador; a versão quântica tem a mesma regra de seleção). N₂ homonuclear: sem dipolo em nenhum instante.

**Plausibilidade geral:** todas as amplitudes ≤ 5 cm em pêndulos de 50 cm (ângulo pequeno); molas e massas de bancada de laboratório; a corda de piano com números do livro; o CO₂ com dados medidos.

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | O que diz | Entra? | Onde / por quê |
|---|---|---|---|
| Moysés P.14 (p. 96) | pêndulos 250 g, 0,5 m, mola 25 N/m, impulso 10 cm/s no 2 | **Entra, literal** | E3-2 (com a gravidade como "mola da parede") |
| Moysés P.15 (p. 96) | bancada k–K–k, impulso v no 2, x₁(t) e x₂(t) | **Entra, literal** | E3-1 (literal, antes dos números) |
| Moysés P.16 (p. 96) | pêndulos acoplados forçados no 2: estacionário e gráficos A(ω) | **Entra e é ampliado** | E9 (os gráficos e a antirressonância como absorvedor) |
| Moysés P.17 (p. 97) | modelo do CO₂: equações, CM, coordenadas relativas, modos, razão √(11/3) | **Entra, literal** (ξ, η viram u, w) | E10-1, E10-2; E10-3 amplia com o infravermelho |
| Moysés P.18 (p. 97) | duas massas penduradas, coordenada q = αz₁ + βz₂, ω₁ e ω₂ | **Entra, literal** | E6 (e a razão áurea, que o livro não comenta) |
| Moysés §4.6, p. 89–90 (coordenadas normais, modos, CI) | método da soma/diferença, superposição | Usado como ferramenta | E2, E3, E4, E9 |
| Moysés §4.6, p. 90–92 (um só deslocado, batimento, fraco) | troca de energia, quadratura | Usado | E4 (com pêndulos e números novos) |
| Moysés §4.6, p. 92–94 (longitudinais, transversais, N modos) | tensão, ω₀² = T₀/ma, N graus, N modos | Usado | E7 (4 contas), E10-2 ("três massas, três modos") |
| Moysés §5.7, p. 114–115 (corda como limite) | Lagrange 1759 | Usado como dado | E8 (o erro da cadeia em relação à corda) |
| Sears Q13.7 (p. 70) | dois corpos ligados por mola num trilho: MHS? período? | **Entra** | E1 (aquecimento) |
| Sears Ex. 13.7 (p. 59–60) | Ar₂, m → m/2 | Fora | já usado no T1; aqui só a ideia de massa reduzida em C1 |
| Sears Exercício 15.40 (p. 148–149) | fio de piano 800 N, 0,400 m, 3,00 g: fundamental e harmônicos < 10 kHz | **Entra, literal** | E8-1; E8-2 amplia com "quantas contas" |
| Sears §15.8 (p. 139–143) | f_n = n v/2L, série harmônica | Usado | E8 (EM×SUP 3) |
| Sears §16.7 (p. 177–179) | f_bat = f_a − f_b | Usado em uma frase | E4-2 (EM×SUP 2); o batimento acústico completo fica para o módulo 2.5 |
| Sears cap. 13, problemas 13.1–13.96 | nenhum de osciladores acoplados | — | conferido no texto inteiro |
| Feynman §49-4 | pêndulos acoplados de comprimentos diferentes (sugerido como exercício) | **Entra** | E5 (os desafinados, com a fração 4c²/(Δ² + 4c²)) |
| Feynman §49-5 | todo sistema linear = osciladores independentes | Consulta | S1 (última ideia) |

O que **não** está nos livros e foi feito aqui (conferido no script): a leitura da energia por modo (E2-2), a fração transferida entre desafinados com números (E5), a razão áurea e o espelho entre o E6 e o E7, o erro da cadeia para o piano (E8-2), a leitura do P.16 como absorvedor (E9-2) e o infravermelho do CO₂ (E10-3, com dados medidos).

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

| Vídeo | Trata | Aqui |
|---|---|---|
| **2.3-T1** (yt_0082 · EP. 10) | bancada m 0,50, k 8, κ 12; equações; q₁, q₂; modos 4 e 8 rad/s; CI de cada modo; molécula Ar₂ (Sears Ex. 13.7) | Usa os resultados como ferramenta (E2 lê exatamente essa bancada ao contrário). Não refaz a dedução das coordenadas normais; não repete o Ar₂ |
| **2.3-T2** (yt_0083 · EP. 11) | batimento como troca de energia: bancada com κ = 1,0, soma→produto, potência pela mola, Wilberforce | E4 refaz a troca **com pêndulos e números novos** (é o exercício que o T2 deixou, com o atalho Δω ≈ κ/mω); E5 faz os desafinados em fórmula (o T2 mostrou só por simulação, 0,60 kg → 54 %). Sem Wilberforce, sem potência pela mola |
| **2.3-T3** (yt_0084 · EP. 12) | matriz, det, autovetor, 3 contas, ω_n = 2ω₀ sen(nπ/2(N+1)), limite f_n = n v/2L | Paga o desafio do CTA dele (4 contas, 3,09 rad/s) e usa a fórmula da cadeia como dado no E7 e no E8. Não refaz o limite contínuo; o E8 só mede o erro |
| **2.1 / 2.2** (MHS, amortecidas e forçadas) | ω = √(k/m), energia, forçado e ressonância | Usados como dados (E9 usa a resposta estacionária sem atrito; o atrito só aparece numa frase do E9-2) |
| **Módulo 2.4 / 2.5** (ondas, superposição, batimento acústico) | equação de onda, pulso, onda progressiva, batimento do som | Só a prévia do S2 (o pulso andando nas contas) e a frase "vamos ver no módulo de ondas mecânicas". O batimento acústico do Sears (Teste 16.7, hélices) fica lá |
| **Álgebra Linear 1.8** (autovalores) | teoria geral | Só a palavra "autovetor" com a figura "a matriz só estica" (E6-2), sem teoria espectral |

---

## (f) Duração e decisões

**Contagem** (`fonte/contagem.txt`): 25 âncoras (H1, A1, H2, 20 âncoras de exercício, S1, S2), **5.234 palavras ≈ 29:04** a 3 palavras/s, **159 gatilhos**, todos os intervalos entre 5 e 120 palavras (maior: 75 palavras ≈ 25 s, no E10-2). É o mais curto dos três integradores da Física II (2.1-E1 ≈ 48 min, 2.2-E1 ≈ 36 min) porque o pedido agora é tom sucinto; a narração v1 da etapa 4 tende a crescer uns 10 a 20 % no refino, como nos anteriores. Sem corte de âncora (regra "sempre completo"). As marcas `[EM×SUP n]` na fala são só marcadores desta proposta: saem na narração.

**Decisões que dependem do Kaio:**
1. **Número e EP:** yt_0085 · FÍSICA II · EP. 13 (provisórios, da tabela de numeração). Recomendo confirmar.
2. **Gancho do CO₂** (`POR QUE O CO₂ SEGURA O INFRAVERMELHO E O N₂ NÃO?`), pago no E10-3, com o desafio das 4 contas resolvido no E7. Alternativa: abrir só com o desafio das 4 contas. Recomendo o CO₂: é física do mundo real e fecha o módulo numa molécula.
3. **Dados medidos do CO₂ na tela** (70,4 e ≈ 40,2 THz; 4,26 e 15 μm) e a frase "a dobra é a principal responsável pelo efeito estufa do gás carbônico". É o único dado fora dos três livros; fonte na ficha. Recomendo manter (é o ✓ de plausibilidade do E10).
4. **Escada de dez exercícios** (≈ 32 min): E1 carrinhos e E2 ler a solução como aquecimentos; depois Moysés P.15 + P.14, troca, desafinados, P.18, 4 contas, piano, P.16, P.17. Todos os cinco problemas de acoplados do Moysés entram.
5. **Razão áurea com Φ maiúsculo branco** ("a razão áurea" na fala), para não colidir com o φ âmbar da fase do T3. Recomendo.
6. **Os três erros do gabarito do Moysés** (P.16 com k no lugar de k/m, P.17 sinal, P.18 equações trocadas): a tela mostra só a versão certa, sem citar o livro. Alternativa: um ⚠ "CUIDADO: TEM GABARITO POR AÍ COM ESSE SINAL TROCADO". Recomendo não citar.
7. **3D:** nenhuma cena Three.js com câmera; aparatos em camada ortográfica. `solido_3d: nenhum do arsenal Blender`. A dobra do CO₂ é plana e cabe no 2D.
8. **Três comparações EM×SUP** (E1, E4-2, E8-1), dentro do teto de cinco.
9. **CTA:** "vamos ver no módulo de ondas mecânicas" (como pedido), sem a exceção "No próximo vídeo". Se quiser, dá para trocar por "No próximo vídeo começa o módulo de ondas mecânicas", já que a série numerada é postada em ordem.
10. **Venda do curso** no A1 (fecha os três módulos de oscilações) e no S2 ("a Física Dois inteira está sendo montada aqui, na ordem de um curso de graduação"). Confirmar se o tom está bom.

