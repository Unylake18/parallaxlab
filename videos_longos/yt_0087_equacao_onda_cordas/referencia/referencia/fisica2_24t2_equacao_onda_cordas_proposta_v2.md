# Proposta v2 · Física II 2.4-T2 · Equação de onda em cordas
**yt_0087 · FÍSICA II · EP. 15** (provisórios; irmãos do módulo: 2.4-T1 = yt_0086 · EP. 14 pulsos e ondas progressivas, 2.4-T3 = yt_0088 · EP. 16 energia; confirmar com o Kaio) · Atlas F2-2.4-T2 · teoria · 15–20 min · 2026-12-03

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28), fundo 43 "fio de luz" parado, paleta §2, coluna em x = +0,6 u, selo em y = +3,05, nada abaixo de y = −3,6 u, caneta finíssima, gráfico nasce com o tempo ou com o cursor. Molde de forma: EP. 12 (`pautas/fisica2_23t3/`).

**Pedido novo do Kaio (2026-12-03), aplicado aqui:** mais sucinto e objetivo; comparação ensino médio × superior só quando for legal e sem disputa, no máximo ~5 por vídeo. Aqui são **3**: o cartão do R1, o ✓ do `v = λf` (B2-2) e o ✓ do `v = √(F_T/μ)` (B4-2). Sem selo "O QUE O ENSINO MÉDIO NÃO MOSTRA".

**Bancada (combinada com a thread do T1 em 2026-12-03):** a mesma corda do EP. 12 e do EP. 14: **F_T = 2,0 N, μ = 2,0 kg/m ⇒ v = 1,0 m/s**, contas brancas marcando pontos da corda; segunda tensão **F_T = 8,0 N ⇒ v = 2,0 m/s**. Corda de **4,0 m** na tela. A mão na ponta esquerda faz MHS com **f = 0,50 Hz, A = 5,0 cm**. Com esses números: **T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m**.
**Proposta de plausibilidade (decisão 2):** com 2,0 kg/m e 2,0 N, uma corda pendurada no ar teria flecha de ~20 m, e o peso por metro (19,6 N/m) seria 20 vezes a força da onda (~1 N/m). Então a corda fica **deitada numa mesa lisa, vista de cima** (o peso é perpendicular ao movimento e a mesa o equilibra). Rótulo GEO pequeno `VISTA DE CIMA · MESA LISA` + `DESLOCAMENTO AMPLIADO 10×`. Avisei a thread do T1 para ficar igual no EP. 14.

Base (conferida nos PDFs de `docs\livros` em 2026-12-03; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 5 "Ondas":** §5.2(b) **Ondas harmônicas** p. 100–102: (5.2.7) f(x′) = A cos(kx′ + δ), (5.2.8)–(5.2.10) **y = A cos(kx − ωt + δ)**, (5.2.9) ω = kv = 2πν = 2π/τ, (5.2.11) **λ = 2π/k**, (5.2.12) λ = vτ, k = "número de onda", (5.2.13) **fase φ(x,t) = kx − ωt + δ**, δ constante de fase, (5.2.14)–(5.2.16) **dx/dt = ω/k = v = νλ** ("velocidade de fase"), Fig. 5.7 e 5.8 (perfil e período temporal), (5.2.17) notação complexa. §5.2(c) **A equação de ondas unidimensional** p. 102–103: derivadas parciais "fixando x", (5.2.19) velocidade = ∂y/∂t, (5.2.20) aceleração = ∂²y/∂t², (5.2.21)–(5.2.23) regra da cadeia em f(x − vt), **(5.2.24) (1/v²)∂²y/∂t² − ∂²y/∂x² = 0**, "uma das equações fundamentais da física", g(x + vt) também. §5.3(a) **Equação das cordas vibrantes** p. 103–105: Fig. 5.9 (tensão T uniforme), (5.3.1) Δm = μΔx, "a corda como caso limite de um sistema de partículas acopladas por molas… análogo à Seção 4.6", pequenos deslocamentos (sen θ ≈ tg θ = ∂y/∂x), Fig. 5.10, (5.3.2)–(5.3.4) força vertical = T Δx ∂²y/∂x², **(5.3.5) μ ∂²y/∂t² = T ∂²y/∂x²**, **(5.3.6) v = √(T/μ)**, "obtida por Euler e D'Alembert por volta de 1750", exemplo μ = 10 g/m e T = 100 N ⇒ v = 100 m/s; o 2º método (pulso como arco de círculo, 5.3.7–5.3.8) fica com o T1. §5.3(b) **Solução geral** p. 105–106: condições iniciais (5.3.9), **(5.3.10) y = f(x − vt) + g(x + vt)** (D'Alembert), exemplo da corda solta do repouso (5.3.11)–(5.3.14) **y = ½[y₀(x − vt) + y₀(x + vt)]**, **Fig. 5.12 pulso triangular que se divide em dois**. §5.3(c) superposição p. 106–107 (fica para o 2.5). §5.4 intensidade p. 107–108 (fica para o T3).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 15:** §15.2 **Ondas periódicas** (p. 115–117): a mão em MHS, Fig. 15.3–15.4 (corda em intervalos de T/8), "cada partícula… executa um MHS com a mesma frequência", **ATENÇÃO movimento de onda × movimento de partícula**, **(15.1) v = λf**, "a velocidade da onda v é inteiramente determinada pelas propriedades mecânicas do meio… o aumento de f produz uma diminuição de λ"; Ex. 15.1 (som de 262 Hz). §15.3 **Descrição matemática das ondas** (p. 118–124): função de onda, fase, (15.5) k = 2π/λ, (15.6) **v = ω/k**, (15.7) y = A cos(kx − ωt), "velocidade de fase", **Ex. 15.2 varal** (f = 2,00 Hz, A = 0,075 m, v = 12,0 m/s; ponto x = 3,00 m em oposição), (15.9) v_y = ωA sen(kx − ωt), (15.10) a_y = −ω²y, (15.11) ∂²y/∂x² = −k²y "curvatura da corda", **(15.12) equação de onda** "uma das mais importantes da física… Capítulo 32… a luz é uma onda eletromagnética", Fig. 15.10 (v_y e a_y ao longo da corda). §15.4 **Velocidade de uma onda transversal** (p. 124–129): 1ª parte (impulso, 15.13–15.14) fica com o T1; **"segundo método"** (p. 126–128): Fig. 15.13 diagrama de corpo livre do segmento Δx, (15.15)–(15.18), **(15.19) ∂²y/∂x² = (μ/F) ∂²y/∂t²**, "não fizemos nenhuma hipótese especial acerca da forma da onda", **v = √(força restauradora / inércia)**; **Ex. 15.3 mina** (corda 2,00 kg, 80,0 m, caixa 20,0 kg ⇒ 196 N, 0,0250 kg/m, 88,5 m/s; f = 2,00 Hz ⇒ λ = 44,3 m, 1,81 ciclos; nota: 92,9 m/s no topo); Teste da Seção 15.4 (cordas da guitarra: a mais fina é a mais rápida).
- **Feynman, *Lições* vol. 1, cap. 47 "Som. A equação de onda"** (consulta): §47-1 Ondas (o que se propaga é a forma), §47-3 A equação de onda (para o som; a corda fica no Moysés e no Sears), §47-4 **Soluções da equação de onda** ("é evidente que f(x − vt) satisfará a equação de onda desde que a velocidade… ", g(x + vt), superposição porque a equação é linear).

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras (tela, coluna, palco, fala com gatilhos em **negrito**), (c) matemática linha a linha, (d) cobertura dos livros, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_24t2.py` + `saida.txt`: sympy + numpy, **80/80 OK**;
- `fonte/conta_fala.py` + `contagem.txt`: palavras, gatilhos e intervalos.

**v2 (2026-12-03):** incorpora a auditoria externa do pacote v1, filtrada item a item (lista do que entrou e do que ficou de fora no §(g)). Física e números da bancada não mudam; mudam a janela que arredonda as quinas do triângulo, o relógio da mão no B2-1, degraus de conta abertos, rótulos e a fala (menos número lido, mais conversa). 96 gatilhos.

---

## (a) Ideia única e gancho

**Ideia única.** *A onda numa corda é uma função de duas variáveis, y(x, t), e a 2ª lei de Newton num pedacinho da corda diz que a aceleração de cada pedaço é proporcional à curvatura da corda naquele ponto: ∂²y/∂t² = (F_T/μ) ∂²y/∂x². Essa é a equação de onda. Qualquer forma que desliza sem deformar resolve a equação, desde que ande com v = √(F_T/μ); a senoide é a solução mais importante, e nela λ, T, k, ω e a fase ficam amarrados por v = λf = ω/k.*

**Gancho (objeto que gera a equação).** Um pulso triangular (6,0 cm de altura, rampas de inclinação 0,20, quinas levemente arredondadas) corre pela corda de contas, vista de cima. A imagem congela e cada conta ganha a sua seta de aceleração (verde). A intuição diz que a conta mais afastada da reta deveria ser a mais puxada de volta. A tela mostra outra coisa: **as contas nas rampas, mesmo deslocadas 3 ou 4 cm, têm aceleração zero**; toda a aceleração mora nas três quinas (≈ 8 m/s² para baixo no bico, ≈ 4 m/s² para cima nas duas quinas da base). Pergunta no topo: **`QUEM ACELERA NUMA ONDA?`** A resposta (B3-4) é a equação: quem acelera é quem está **na curva**.

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação (combinada com o T1) | Deslocamento da corda `y(x, t)`; forma genérica de um pulso `f(x − vt)`, `g(x + vt)` (laranja, como no T1); amplitude `A`; tensão `F_T`; densidade linear `μ`; velocidade da onda `v`; velocidade da conta `v_y = ∂y/∂t`; aceleração da conta `a_y = ∂²y/∂t²`; frequência `f` e período `T` (violeta; a frequência f e a forma f têm cores diferentes e a fala sempre diz "a frequência" ou "a forma"; ver decisão 5); `ω`; comprimento de onda `λ`; número de onda `k` (lima, nunca confundido com o k da mola, que não aparece); fase `φ(x,t) = kx − ωt + φ₀` (âmbar); ângulo do fio `θ` (âmbar, só no B3-1); pedaço `Δx` (GEO). Na corda solta (B5-1), forma inicial `y₀(x)` |
| Cores (padrão §2) | y, A, f(·), g(·), y₀ laranja `#D2823A`; v, v_y, ω, f, T violeta `#9C8CFF`; a_y e setas de aceleração verde `#3FE08B`; F_T e setas de força azul `#5AA2FF`; μ, Δm rosa `#FF7EB6`; λ e k lima `#B4F05A`; φ, θ âmbar `#FFC24D` (só fase e ângulo); Δx, a (distância entre contas), L, b e as chaves de distância GEO `#B8C4DA`; x, t, u (coordenadas e argumento), ∂, números e operadores brancos. Nas derivadas em x o y fica laranja e o resto branco (`∂y/∂x`, `∂²y/∂x²`), em todo o vídeo; `∂y/∂t` (velocidade da conta) fica inteira em violeta e `∂²y/∂t²` (aceleração) inteira em verde |
| Derivadas | sempre `∂y/∂t`, `∂²y/∂t²`, `∂y/∂x`, `∂²y/∂x²`; na primeira aparição (B1-2) cada uma nasce de um corte da superfície, com figura. A fala diz "derivada parcial de y em relação a t" na primeira vez e depois "a variação no tempo" / "a curvatura" |
| Fala | "ômega", "lâmbda", "phi", "téta", "a tensão" (F_T), "a massa por metro" (μ), "a velocidade da onda" (v), "o número de onda k", "o comprimento de onda", "a frequência", "o período"; nunca a letra solta sem o nome; nenhuma menção a vídeo anterior; "No próximo vídeo" só no S2 |
| Coluna | à esquerda em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: sobe e ficam as 3 últimas. Do B3-4 ao B4-3 a equação de onda emoldurada fica parada no slot de cima (topo em y ≈ 3,3) e as linhas começam em y = 2,0. Mini-cartão `ENSINO MÉDIO` só do R1 ao B2-2 e de novo no B4-2 (fora disso, fora da tela). Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe |
| Corda (palco) | vista de cima, eixo da corda em y = 1,5; ponta esquerda (mão) em x = −7,0, ponta direita em x = −1,0 (4,0 m = 6 u ⇒ 1 u = 0,667 m na horizontal); deslocamento ampliado 10× (5,0 cm ⇒ 0,75 u); 25 contas brancas a cada 1/6 m (x = 0, 1/6, …, 4,0 m, contando a da ponta direita) (raio 0,09 u, borda rosa); fio aço `#7A8696` 2 px; `F_T` em azul só quando citada; a corda some pela direita (sem reflexão, "corda longa"). Movimento pela fórmula exata (y(x,t) analítica), em 1× |
| Painéis de gráfico | origem num cruzamento inteiro da retícula, 1 u por unidade quando der; quando não der, `papel(ax, area)` só dentro do painel em #1A4A58 |
| 3D (Three.js) | uma cena só: **superfície y(x, t)** (B1-1 e B1-2), como prevê o padrão §5. Campo de altura z = y(x,t) sobre o plano x–t, x de 0 a 4,0 m, t de 0 a 4,0 s; primeiro o pulso (crista = reta inclinada), depois a senoide (cristas paralelas inclinadas). Dois cortes: plano t = constante (a "foto" da corda) e plano x = constante (o "vídeo" de uma conta). Rótulos, eixos e números no Manim via `timeline.json` (≤ 2 px) |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos `.p` que mexem no desenho), **Fala** (gatilhos em **negrito**, na ordem do texto).

---

### H1 · quem acelera numa onda?
**Tela:** corda larga (x de −6,5 a +6,5, eixo em y = 0,3), vista de cima, rótulos GEO `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 3×` no canto inferior esquerdo (neste palco largo 1 u = 20 cm na horizontal e 6,0 cm ⇒ 0,9 u; no B3-4 e no B5-1 o pulso é o mesmo, com 1 u = 33 cm na horizontal, e a legenda diz `AMPLIADO 5×`). Um pulso triangular (6,0 cm ⇒ 0,9 u desenhado; meia-base 0,30 m; quinas arredondadas por uma janela triangular de 10 cm de base) entra pela esquerda e anda a 1,0 m/s. As contas sobem e descem. No H.2 a imagem **congela** com o bico em x = 0 e cada conta ganha a seta de aceleração verde, fina, com comprimento proporcional a a_y (escala 0,08 u por m/s²; o bico ganha seta de 0,64 u para baixo, as quinas da base 0,32 u para cima; nas rampas, nada: um pontinho verde "0"). No H.3 duas contas nas rampas (x = −0,20 m e +0,20 m, contas de verdade) ganham um anel âmbar e o rótulo `a = 0` (MathTex, a verde). No H.p1 o filme volta a andar: as setas passam de uma conta para a vizinha de forma contínua, encolhendo numa e crescendo na outra (é a janela de 10 cm, igual ao passo das contas). Só depois, no H.4, a pergunta sobe para o topo.
**Coluna (centrada em x = 0, uma linha por vez em y = −2,4):**
- H.1 `UM PULSO ANDANDO NUMA CORDA` [ensina]
- H.2 `CONGELA: A SETA VERDE É A ACELERAÇÃO DE CADA CONTA` [ensina]
- H.3 `NAS RAMPAS: a = 0` [ensina]
- H.4 `QUEM ACELERA NUMA ONDA?` (sobe para o topo, y = 3,05, e fica) [ensina]

**Palco:** H.p1 ("de volta ao filme") as setas andam com as quinas.

**Fala:**
[curious] Uma corda comprida deitada numa mesa lisa, vista de cima, com contas marcando pontos dela. **Alguém dá um tranco na ponta, e um pulso em forma de triângulo sai correndo pela corda.** Cada conta só faz subir e descer quando o triângulo passa.
[curious] **Agora congela a imagem e desenha, em cada conta, a seta da aceleração.** Pensa antes de olhar: quem você acha que está sendo puxada com mais força? A conta lá no alto, a mais longe da reta?
[surprised] **Olha as rampas: aceleração zero.** Essas contas estão fora do lugar, três, quatro centímetros, e não sentem força resultante nenhuma. Toda a aceleração está nas quinas: o bico é puxado para baixo com força, e as duas quinas da base são puxadas para cima.
[thoughtful] **Volta o filme, e as setas andam junto com as quinas.** Então a pergunta deste vídeo é: [short pause] **quem acelera numa onda?** A resposta vai ser uma equação, e ela vai sair da segunda lei de Newton, aplicada num pedacinho de corda.

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 15` (pequeno, turquesa) sobre `EQUAÇÃO DE ONDA EM CORDAS` e `NESTE VÍDEO: DA FORÇA NUM PEDAÇO DE CORDA À EQUAÇÃO DE ONDA`. Some em ~3 s; o cabeçalho encolhe para o canto (`OSCILAÇÕES E ONDAS · EQUAÇÃO DE ONDA EM CORDAS` / título da cena). Retomada: a corda da bancada (palco padrão), um pulso suave passando; uma conta ganha anel âmbar e só sobe e desce; um marcador violeta acompanha o pico e anda. Na coluna, as duas ideias que o vídeo usa.
**Coluna:**
- A.1 título + `NESTE VÍDEO: ...`
- A.2 `y(x, t) = f(x − vt)` (y e f laranja, v violeta) [ensina]
- A.3 `F_T = 2,0 N · μ = 2,0 kg/m · v = 1,0 m/s` [ensina]

**Fala:**
[happy] Fala, pessoal! Bem-vindos ao Parallax Lab. **Hoje a gente vai deduzir a equação de onda: a equação que manda em tudo o que ondula numa corda,** e que mais para frente vai mandar no som e até na luz.
[thoughtful] Duas coisas a gente já tem na mão. **A primeira: numa onda, quem anda é a forma, não a corda.** A conta só sobe e desce, e o desenho escorrega com uma velocidade v. Por isso o deslocamento se escreve como uma forma que só depende de x menos v t: a posição, menos a velocidade da onda vezes o tempo.
[thoughtful] **A segunda: a nossa corda tem dois newtons de tensão e dois quilos por metro, e uma onda nela anda a um metro por segundo.** Guarda esses números, porque a corda vai ser a mesma até o fim.

---

### R1 · as duas fórmulas que vêm prontas
**Tela:** cartão `ENSINO MÉDIO` (borda GEO), pequeno, centrado na direita (x = 3,5, y = 0,5); duas linhas. No R.3 o cartão encolhe para o slot do canto inferior direito (mini-cartão, x de 5,6 a 7,25, topo em y = −2,55), fica até o B2-2 (ganha ✓ no B2-2.4) e sai; volta no B4-2.1 para o segundo ✓ e sai no fim do B4-2. Sem selo de ensino superior.
**Coluna (dentro do cartão):**
- R.1 `v = λ f` [ensina]
- R.2 `v = √(F_T/μ)` [ensina]
- R.3 (cartão vai para o canto) `DE ONDE ELAS VÊM?` (linha GEO pequena embaixo do mini-cartão) [ensina]

**Fala:**
[thoughtful] **No ensino médio aparecem duas fórmulas: a velocidade da onda é o comprimento de onda vezes a frequência,** **e numa corda ela é a raiz da tensão sobre a massa por metro.** As duas estão certas. **Hoje a gente faz as duas aparecerem sozinhas,** a primeira de uma senoide e a segunda de Newton.

---

### B1-1 · a onda é um terreno: y(x, t)
**Tela (Three.js, com rótulos do Manim):** a corda da bancada some para cima e, no lugar, nasce o plano x–t em perspectiva (x de 0 a 4,0 m para a direita, t de 0 a 4,0 s para o fundo; eixos GEO, rótulos `x (m)` e `t (s)` do Manim). A superfície y(x, t) do **pulso** cresce com t (nasce do eixo x para o fundo, como se o tempo fosse empilhando fotos): uma lombada cuja crista é uma **reta inclinada** no plano x–t. Câmera parada em ¾ alto. Superfície levemente translúcida, para a reta do chão se ver de ponta a ponta. No B1-1.3 o cursor desenha a reta da crista no chão (x = 0,5 + vt, violeta tracejada; a crista começa em x₀ = 0,5 m) e o rótulo `INCLINAÇÃO = v`. No B1-1.4 a superfície troca para a **senoide** (cristas paralelas, inclinadas igualmente). A retícula do fundo sai (fade) enquanto o 3D está na tela.
**Coluna:**
- B1-1.1 `y(x, t)` · `DUAS VARIÁVEIS` [ensina]
- B1-1.2 `CADA t: UMA FOTO DA CORDA` [ensina]
- B1-1.3 `CRISTA NO CHÃO: x = x₀ + v t` [ensina]
- B1-1.4 `SENOIDE: CRISTAS PARALELAS` [ensina]

**Palco:** B1-1.p1 ("empilha as fotos") a superfície cresce; B1-1.p2 ("troca o pulso por uma onda") a senoide.

**Fala:**
[thoughtful] **Para falar de onda, o deslocamento precisa de duas variáveis: onde na corda, que é o x, e quando, que é o t.** Um oscilador só tinha o tempo. A corda tem infinitas contas, uma em cada x, e cada uma tem a sua história.
[curious] **Então faz assim: tira uma foto da corda a cada instante e empilha as fotos uma atrás da outra, com o tempo indo para o fundo.** O que aparece é um terreno. A altura do terreno no ponto x, t é o deslocamento da corda ali, naquele instante.
[thoughtful] **Olha a crista desse terreno: é uma reta inclinada no chão.** A cada segundo ela avança um metro em x. A inclinação dessa reta é a velocidade da onda: uma forma que anda vira uma lombada torta no terreno.
[curious] **E se a mão ficar balançando, o terreno vira uma sequência de cristas paralelas,** todas com a mesma inclinação. É esse terreno que a gente vai cortar agora.

---

### B1-2 · dois cortes, duas derivadas parciais
**Tela:** o terreno da senoide fica. No B1-2.1 um plano translúcido GEO corta em **t fixo** (t = 1,0 s); a curva do corte acende em laranja-claro `#F2A65E`, desenhada por cima da superfície (sem ficar enterrada). No B1-2.2 um plano corta em **x fixo** (x = 1,0 m); a curva acende em violeta. No B1-2.p1 o 3D sai (fade de 0,6 s), a retícula volta, e as duas curvas **voam** para dois painéis 2D à esquerda, um em cima do outro (`FOTO EM t = 1,0 s`, eixo x; `UMA CONTA EM x = 1,0 m`, eixo t; marcas numéricas nos eixos, nunca "1 u" na tela): no painel da foto, a tangente âmbar começa num ponto inclinado (x = 1,5 m, inclinação máxima) e desliza pela curva; no painel da conta, um ponto violeta percorre o MHS com a sua tangente (a velocidade). Na coluna, só as três linhas abaixo.
**Coluna:**
- B1-2.1 `∂y/∂x: t PARADO → INCLINAÇÃO DA CORDA` [ensina]
- B1-2.2 `∂y/∂t: x PARADO → VELOCIDADE DA CONTA` (∂y/∂t violeta) [ensina]
- B1-2.3 `∂ = "SÓ ESTA VARIÁVEL MEXE"` [ensina]

**Palco:** B1-2.p1 ("sai o terreno") 3D sai, painéis 2D sobem.

**Fala:**
[thoughtful] **Corta o terreno num instante fixo:** sobra uma curva, que é a foto da corda naquele instante. Derivar essa curva em x dá a inclinação da corda em cada ponto. **Corta agora num x fixo:** sobra a história de uma conta só, subindo e descendo. Derivar em t dá a velocidade dessa conta.
[thoughtful] **Esse d arredondado é a derivada parcial:** deriva em uma variável e segura a outra parada. Derivada parcial de y em relação a x é a inclinação da foto; derivada parcial de y em relação a t é a velocidade da conta.
[curious] São duas perguntas diferentes feitas ao mesmo terreno, e a equação de onda vai ser exatamente uma ponte entre o corte no tempo e o corte no espaço.

---

### B1-3 · segundas derivadas: aceleração e curvatura
**Tela:** os dois painéis continuam. No da conta, a tangente sai e o ponto ganha a seta verde da aceleração, que aponta sempre para o eixo (grande nos extremos, zero ao cruzar o eixo); duas setas fixas marcam os extremos t = 1,0 s e 2,0 s. Sem gráficos novos de ∂y/∂t e ∂²y/∂t². No da foto, três trechos da curva ganham cor: concavidade para cima (arco verde com seta para cima), para baixo (seta para baixo), e um trecho quase reto (rótulo `≈ 0`).
**Coluna:**
- B1-3.1 `∂²y/∂t² = a_y: ACELERAÇÃO DA CONTA` (verde) [ensina]
- B1-3.2 `∂²y/∂x²: CURVATURA DA CORDA` [ensina]
- B1-3.3 `RETA → ∂²y/∂x² = 0` [ensina]

**Fala:**
[thoughtful] **Deriva de novo no tempo e você tem a aceleração da conta,** a derivada segunda de y em relação a t. É ela que aparece na segunda lei de Newton.
[thoughtful] **E deriva de novo no espaço: a derivada segunda em x mede quanto a inclinação muda de um ponto para o outro.** Em português, é a curvatura da corda. Positiva onde a corda faz um vale, negativa onde faz um morro. **E num trecho reto a inclinação não muda, então a curvatura é zero.** Repara: reta, curvatura zero; lembra das rampas do triângulo? Segura essa.

---

### B2-1 · a mão em MHS desenha uma senoide
**Tela:** palco padrão (corda de 4,0 m, x de −7 a −1, y = 1,5). Uma mão estilizada (traço GEO simples) na ponta esquerda faz MHS na vertical; a senoide sai da mão e anda para a direita. **Relógio da cena:** a mão começa a bater em t = −0,5 s, saindo do meio e subindo (cos(−π/2) = 0); assim a frente da onda, em x = v(t + 0,5), emenda na corda reta sem degrau e y = A cos(kx − ωt) vale exatamente atrás da frente. A conta em x = 1,0 m começa a se mexer em t = 0,5 s, também do zero. Duas contas ganham anel: a da ponta (x = 0) e uma em x = 1,0 m. Embaixo da corda, painel `y × t` (origem em (−7, −1,5), t em 1 u/s até 6 s; y ampliado) onde as duas histórias são traçadas pelo cursor desde t = −0,5 s: a segunda é a primeira **atrasada 1,0 s**. Seta dupla GEO entre os dois picos com `x/v = 1,0 s`, longe do rótulo do eixo.
**Coluna:**
- B2-1.1 `y(0, t) = A cos(ωt)` [ensina] (A laranja, ω violeta)
- B2-1.2 `ATRASO: x / v` [ensina]
- B2-1.3 `y(x, t) = A cos[ω(t − x/v)]` [mecânica]
- B2-1.4 `= A cos(ωt − (ω/v) x)` [mecânica]
- B2-1.5 `k = ω/v` · `y(x, t) = A cos(kx − ωt)` [ensina] (k lima; nota GEO: `cos(−u) = cos u`)

**Palco:** B2-1.p1 ("a conta a um metro") o anel e o segundo traço do gráfico.

**Fala:**
[thoughtful] Agora a onda mais importante de todas. **A mão segura a ponta da corda e faz um movimento harmônico simples: a amplitude vezes o cosseno de ômega t.** É o oscilador que você já conhece, só que preso numa corda.
[curious] **Olha uma conta a um metro da mão: ela faz exatamente o mesmo movimento, só que atrasada.** Atrasada quanto? O tempo que a onda leva para andar até ela: a distância sobre a velocidade da onda, aqui um segundo.
[thoughtful] **Então a conta no ponto x faz o que a mão fazia no instante t menos x sobre v.** **Distribui o ômega,** e repara que o x ficou multiplicado por ômega sobre v. **Chama ômega sobre v de k, o número de onda.** Como o cosseno não liga para o sinal do argumento, a onda fica a amplitude vezes o cosseno de k x menos ômega t. E ela é uma forma que anda: só depende de x menos v t.

---

### B2-2 · os dois períodos: λ e T
**Tela:** a corda congela num instante; o cursor marca duas cristas vizinhas e uma chave lima `λ = 2,0 m` entre elas, no desenho. No painel y × t (da conta em x = 0), chave violeta `T = 2,0 s` entre dois picos. A escada na coluna. No B2-2.4 o mini-cartão `ENSINO MÉDIO` ganha ✓ turquesa na linha `v = λ f`; no fim do B2-2 ele sai.
**Coluna:**
- B2-2.1 `k(x + λ) = kx + 2π ⇒ λ = 2π/k` [mecânica]
- B2-2.2 `ω(t + T) = ωt + 2π ⇒ T = 2π/ω = 1/f` [mecânica]
- B2-2.3 `v = ω/k = (2π/T)/(2π/λ) = λ/T` [mecânica]
- B2-2.4 `v = λ f` ✓ [ensina]
- B2-2.5 `f = 0,50 Hz · T = 2,0 s · ω = π rad/s` · `λ = 1,0/0,50 = 2,0 m · k = π rad/m` [mecânica] (duas sublinhas)

**Fala:**
[thoughtful] Essa função se repete de dois jeitos. **No espaço: andando um comprimento de onda, a fase dá uma volta completa, dois pi; então lâmbda é dois pi sobre k.** **No tempo: esperando um período, também dois pi; então o período é dois pi sobre ômega, um sobre a frequência.**
[thoughtful] **E a velocidade, ômega sobre k, vira o comprimento de onda sobre o período.** **Uma crista anda um comprimento de onda a cada período: velocidade é lâmbda vezes f,** a primeira fórmula do cartão, e ela ganha o seu certinho.
[happy] **Na nossa corda, a mão bate meio hertz: uma subida e uma descida a cada dois segundos. Com a onda andando um metro por segundo, cada crista vem dois metros atrás da outra,** e o número de onda dá o mesmo pi do ômega, só que contado por metro em vez de por segundo.

---

### B2-3 · quem escolhe o quê: fonte × meio
**Tela:** a corda de cima continua (F_T = 2,0 N, λ = 2,0 m); embaixo (eixo em y = −1,6) nasce uma segunda corda igual, com `F_T = 8,0 N` em azul, e a mesma mão na mesma batida. As duas mãos sobem e descem juntas; a de baixo desenha cristas com o dobro do espaçamento (`λ = 4,0 m`, chave lima).
**Coluna:**
- B2-3.1 `F_T = 8,0 N: v = √(8,0/2,0) = 2,0 m/s` [mecânica]
- B2-3.2 `f = 0,50 Hz (A MÃO)` · `λ = 2,0/0,50 = 4,0 m` [mecânica]
- B2-3.3 `f: DA FONTE · v: DO MEIO · λ = v/f` [ensina]

**Palco:** B2-3.p1 ("a mesma mão numa corda mais esticada") a segunda corda nasce.

**Fala:**
[curious] **Agora a mesma mão, no mesmo ritmo, numa corda esticada com quatro vezes mais tensão.** Pela fórmula do cartão, quadruplicar a tensão dobra a velocidade: dois metros por segundo; daqui a pouco a gente prova isso. **A frequência continua meio hertz, porque quem bate é a mão, e o comprimento de onda dobra: quatro metros.**
[thoughtful, emphatic] **A frequência é da fonte, a velocidade é do meio, e o comprimento de onda é a consequência.** É por isso que um som não muda de nota quando entra na água: muda de velocidade e de comprimento de onda, mas a frequência que chega é a que saiu.

---

### B2-4 · a fase: o que anda e o que se compara
**Tela:** volta à corda de cima. O argumento do cosseno ganha cor âmbar e vira `φ(x, t) = kx − ωt + φ₀`. Um marcador âmbar fica grudado numa crista (fase constante) e anda com ela; ao lado, `dx/dt`. Depois duas contas separadas de 1,0 m (meio λ) ganham anéis: uma sobe enquanto a outra desce; e duas separadas de 2,0 m sobem juntas. No B2-4.5, duas a 0,50 m: uma no topo quando a outra passa pelo meio.
**Coluna:**
- B2-4.1 `φ(x, t) = kx − ωt + φ₀` (φ âmbar) [ensina]
- B2-4.2 `φ = CONSTANTE: k dx − ω dt = 0` [mecânica]
- B2-4.3 `dx/dt = ω/k = v` (VELOCIDADE DE FASE) [ensina]
- B2-4.4 `Δφ = k Δx: Δx = λ/2 → π · Δx = λ → 2π` [ensina]
- B2-4.5 `Δx = 0,50 m: Δφ = π · 0,50 = π/2` [mecânica]

**Fala:**
[thoughtful] **Tudo o que está dentro do cosseno tem nome: é a fase,** e o phi zero é a constante que diz onde a mão estava no instante zero. **Gruda o olho numa crista: ali a fase não muda. Então k vezes o quanto ela andou menos ômega vezes o tempo que passou dá zero,** **e a crista anda com ômega sobre k:** a mesma velocidade v. Por isso v também se chama velocidade de fase.
[curious] **E a fase serve para comparar duas contas: a diferença de fase é k vezes a distância entre elas.** Meio comprimento de onda dá pi: uma sobe enquanto a outra desce. Um comprimento de onda inteiro dá dois pi: elas andam juntas, como se fossem a mesma conta. **E meio metro na nossa corda dá pi sobre dois:** um quarto de ciclo de diferença.

---

### B2-5 · exemplo: a corda do varal
**Tela:** figura simples: varal entre dois postes (traço GEO), a mão na ponta esquerda; corda contínua até o poste direito (sem degrau); rótulos `f = 2,00 Hz`, `A = 7,5 cm`, `v = 12,0 m/s`. Uma conta a 3,00 m ganha anel. Embaixo, o mini-gráfico das duas histórias (mão e conta), em oposição; eixo t com marcas `T/2` e `T` (nada de "1 u").
**Coluna:**
- B2-5.1 `λ = v/f = 12,0/2,00 = 6,00 m` [mecânica]
- B2-5.2 `k = 2π/6,00 = 1,05 rad/m · ω = 2π · 2,00 = 12,6 rad/s` [mecânica]
- B2-5.3 `y = 0,075 cos(1,05 x − 12,6 t)` (unidades SI) [mecânica]
- B2-5.4 `x = 3,00 m = λ/2 ⇒ k x = (2π/6,00) · 3,00 = π` [mecânica]
- B2-5.5 `y = 0,075 cos(π − 12,6 t) = −0,075 cos(12,6 t)` [ensina]

**Palco:** B2-5.p1 ("Um exemplo com números") a figura do varal e os rótulos entram.

**Fala:**
[happy] **Um exemplo com números: alguém sacode a ponta de um varal duas vezes por segundo, com sete centímetros e meio de amplitude, e a onda corre a doze metros por segundo.** **O comprimento de onda é a velocidade sobre a frequência: seis metros.** **Daí saem o número de onda e o ômega, cada um com o seu dois pi.** Seis metros de comprimento de onda num varal de nove metros: mal cabe um ciclo e meio entre os postes.
[thoughtful] **A função de onda fica montada,** e o sinal de menos entre o x e o t diz que ela corre para a direita, para longe da mão. **E olha a conta a três metros da mão: três metros é meio comprimento de onda, então k x dá exatamente pi.** **O cosseno de pi menos ômega t é menos o cosseno de ômega t:** essa conta faz o movimento da mão de cabeça para baixo. Quando a mão sobe, ela desce.

---

### B3-1 · um pedaço de corda e as suas duas forças
**Tela:** troca de palco. Zoom num trecho curvo da corda (desenhado grande à esquerda, x de −6,5 a −0,5): um pedaço de comprimento `Δx` (chave GEO embaixo, de x a x + Δx) em destaque rosa, com `Δm = μ Δx`. Nas pontas, as forças da tensão, **tangentes à corda**, em azul fino: na ponta esquerda apontando para a esquerda e para baixo, na direita para a direita e para cima. Em cada ponta, o **triângulo da inclinação** desenhado no próprio desenho: cateto horizontal (GEO), cateto vertical (laranja), ângulos âmbar `θ₁` (ponta x) e `θ₂` (ponta x + Δx), diferentes; rótulos `tg θ = ∂y/∂x` em cada ponta. As setas `F_T` nascem no B3-1.p0. Hipóteses em linhas GEO pequenas no canto do desenho.
**Coluna:**
- B3-1.1 `Δm = μ Δx` (Δm, μ rosa) [ensina]
- B3-1.2 `|F_T| ≈ CONSTANTE (PEQUENAS INCLINAÇÕES)` [ensina]
- B3-1.3 `F_y = F_T sen θ ≈ F_T tg θ = F_T ∂y/∂x` [mecânica]
- B3-1.4 `F_x = F_T cos θ ≈ F_T` (os dois lados se cancelam) [ensina]
- B3-1.5 `tg θ = 0,20: sen θ = 0,196 (2 %) · cos θ = 0,981` [mecânica] (nota pequena GEO)

**Palco:** B3-1.p0 ("As únicas forças…") as duas setas `F_T` tangentes nascem; B3-1.p1 ("o triângulo") os triângulos nascem nas duas pontas.

**Fala:**
[thoughtful] Agora sim, Newton. **Pega um pedaço da corda de comprimento delta x: a massa dele é a massa por metro vezes delta x.** Com inclinação pequena, o pedaço tem praticamente o comprimento delta x, então essa massa está certa. **As únicas forças são as do resto da corda puxando as duas pontas,** e cada uma aponta ao longo da corda, tangente.
[thoughtful] Duas hipóteses: o peso fica fora, porque a corda está deitada na mesa, e as inclinações são pequenas. **Com inclinação pequena, a corda quase não estica, e a tensão tem o mesmo tamanho dos dois lados.**
[curious] **Olha o triângulo na ponta: a parte vertical da força é a tensão vezes o seno de téta, e para ângulo pequeno o seno é quase a tangente, que é cateto vertical sobre cateto horizontal: a inclinação da corda.** **Já a parte horizontal é a tensão vezes o cosseno, quase a tensão inteira, e ela cancela dos dois lados.** Por isso o pedaço não anda para o lado: só sobe e desce. **Na rampa do triângulo do começo, a inclinação é zero vírgula dois: trocar seno por tangente erra só dois por cento.**

---

### B3-2 · a força vertical é uma diferença de inclinações
**Tela:** o pedaço continua; as componentes verticais das duas forças se destacam (setas azuis verticais finas nas pontas, a da direita maior). Os rótulos `−F_T ∂y/∂x|ₓ` e `+F_T ∂y/∂x|ₓ₊Δₓ` voam para a coluna.
**Coluna:**
- B3-2.1 `ESQUERDA: −F_T ∂y/∂x |ₓ` [ensina]
- B3-2.2 `DIREITA: +F_T ∂y/∂x |ₓ₊Δₓ` [ensina]
- B3-2.3 `F_y = F_T [ ∂y/∂x |ₓ₊Δₓ − ∂y/∂x |ₓ ]` [mecânica]

**Fala:**
[thoughtful] **Na ponta da esquerda, o resto da corda puxa para trás, então a parte vertical vem com sinal de menos: menos a tensão vezes a inclinação em x.** **Na ponta da direita, mais a tensão vezes a inclinação em x mais delta x.**
[thoughtful, emphatic] **Somando, a força vertical é a tensão vezes a diferença entre as duas inclinações.** Se a inclinação é a mesma nas duas pontas, as forças verticais se anulam. O pedaço só é empurrado quando a inclinação muda, ou seja, quando a corda está curvada.

---

### B3-3 · Newton e o limite: nasce a equação de onda
**Tela:** a escada na coluna; o pedaço Δx no desenho encolhe (a chave Δx diminui pelo cursor) no gatilho do limite, até virar um ponto com a curva osculando. No fim, a equação ganha moldura turquesa e sobe para o slot de cima da coluna, onde fica parada do B3-4 ao B4-3; sai no fim do B4-3 e volta ao centro no S1.
**Coluna:**
- B3-3.1 `μ Δx · ∂²y/∂t² = F_T [ ∂y/∂x |ₓ₊Δₓ − ∂y/∂x |ₓ ]` [mecânica]
- B3-3.2 `÷ Δx: μ ∂²y/∂t² = F_T · [ ∂y/∂x |ₓ₊Δₓ − ∂y/∂x |ₓ ] / Δx` [mecânica]
- B3-3.3 `Δx → 0: [ ... ] / Δx → ∂²y/∂x²` [ensina]
- B3-3.4 `μ ∂²y/∂t² = F_T ∂²y/∂x²` [mecânica]
- B3-3.5 `∂²y/∂t² = (F_T/μ) ∂²y/∂x²` (moldura turquesa) [ensina]
- B3-3.6 `[F_T/μ] = N/(kg/m) = (kg·m/s²)/(kg/m) = m²/s²` (nota GEO) [ensina]

**Palco:** B3-3.p1 ("encolhe o pedaço") a chave Δx encolhe.

**Fala:**
[thoughtful] **Segunda lei: massa vezes aceleração igual à força. De um lado, a massa do pedaço vezes a aceleração dele; do outro, a tensão vezes a diferença das inclinações.** **Divide tudo por delta x,** para a lei não depender do tamanho do pedaço que a gente escolheu.
[curious] **E agora encolhe o pedaço,** fechando o intervalo até sobrar um ponto só. **A diferença das inclinações dividida pela distância entre elas é exatamente a definição da derivada da inclinação:** a derivada segunda de y em relação a x, a curvatura.
[excited] **Sobra a massa por metro vezes a aceleração igual à tensão vezes a curvatura.** [short pause] **Passa a massa por metro para o outro lado, e está aí a equação de onda: a aceleração de cada ponto da corda é a tensão sobre a massa por metro, vezes a curvatura da corda ali.** Euler e D'Alembert chegaram nela por volta de mil setecentos e cinquenta. **E repara na unidade: newton por quilo por metro dá metro ao quadrado por segundo ao quadrado.** Uma velocidade ao quadrado está escondida aí dentro.

---

### B3-4 · resposta do gancho: quem acelera é quem está na curva
**Tela:** volta o pulso triangular do H1 (palco largo), congelado, com as setas verdes. Embaixo da corda, painel da curvatura ∂²y/∂x² traçado pelo cursor ao longo de x: zero nas rampas, picos triangulares estreitos nas quinas, com marcas `−8,0` e `+4,0` no eixo vertical (são elas que voam para o B3-4.2). Chave GEO da janela `0,050 m` no bico. As setas verdes e os picos do painel se alinham (linhas verticais GEO pontilhadas que param antes da legenda).
**Coluna:**
- B3-4.1 `RAMPA: ∂²y/∂x² = 0 ⇒ a_y = 0` [ensina]
- B3-4.2 `BICO: ∂²y/∂x² ≈ (−0,20 − 0,20)/0,050 = −0,40/0,050 = −8,0 m⁻¹` [mecânica]
- B3-4.3 `a_y = (2,0/2,0)(−8,0) = −8,0 m/s²` [mecânica]
- B3-4.4 `BASE: a_y ≈ +4,0 m/s²` [ensina]

**Fala:**
[curious] **Agora a pergunta do começo. Nas rampas a corda é reta, a curvatura é zero, então a aceleração é zero,** não importa quanto a conta esteja deslocada. A tensão puxa os dois lados com a mesma inclinação e as forças se anulam.
[thoughtful] **No bico, a inclinação vira de subida para descida num trechinho de poucos centímetros:** é uma curvatura enorme, com sinal de morro, negativa. **Multiplica pela tensão sobre a massa por metro, que aqui dá um, e a aceleração sai oito metros por segundo ao quadrado, para baixo:** quase a gravidade, numa conta que mal saiu do lugar. **Nas quinas da base, metade disso, para cima.**
[thoughtful, emphatic] Então quem acelera numa onda é quem está na curva. É a mesma coisa que puxa uma mola de volta, só que agora o "quanto está fora do lugar" virou "quanto a corda está dobrada".

---

### B3-5 · a mesma equação, conta por conta
**Tela:** a corda vira uma fileira de contas ligadas por um fio leve (como no fim do módulo de oscilações acopladas, sem citar vídeo): três contas vizinhas j − 1, j, j + 1, separadas por `a` (GEO). As forças de tensão nos dois segmentos da conta j em azul. A escada na coluna, e a moldura turquesa da equação de onda pisca uma vez no fim.
**Coluna:**
- B3-5.1 `m ÿ_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1})` [mecânica]
- B3-5.2 `m = μ a: ÿ_j = (F_T/μ) · (y_{j+1} − 2y_j + y_{j−1}) / a²` [mecânica]
- B3-5.3 `a → 0: (y_{j+1} − 2y_j + y_{j−1}) / a² → ∂²y/∂x²` [ensina]

**Fala:**
[curious] E quem já viu uma fileira de contas presas num fio esticado reconhece essa equação de outro jeito. **Cada conta é puxada pelos dois pedaços de fio dos lados, cada um com tensão sobre a distância vezes a diferença de altura.** **Com a massa de cada conta igual à massa por metro vezes a distância, sobra a tensão sobre a massa por metro, vezes uma diferença da diferença.**
[thoughtful] **Quando as contas ficam coladas, essa diferença da diferença dividida pela distância ao quadrado é a curvatura.** A cadeia de contas e a corda contínua obedecem à mesma lei; a corda é só a cadeia vista de longe.

---

### B4-1 · teste: qualquer forma que anda resolve?
**Tela:** palco padrão com o pulso suave andando. A equação de onda fica no slot de cima. Na coluna, a regra da cadeia com `u = x − v t` (u GEO): a linha u/du é escrita antes de derivar.
**Coluna:**
- B4-1.1 `y = f(u), u = x − v t` · `∂u/∂t = −v · ∂u/∂x = 1` [mecânica] (duas sublinhas)
- B4-1.2 `∂y/∂t = f′(u)·(−v) · ∂²y/∂t² = v² f″(u)` [mecânica]
- B4-1.3 `∂y/∂x = f′(u)·1 · ∂²y/∂x² = f″(u)` [mecânica]
- B4-1.4 `v² f″ = (F_T/μ) f″` [mecânica]

**Fala:**
[curious] Agora o teste de verdade: uma forma qualquer que desliza sem deformar resolve essa equação? **Chama x menos v t de u. Derivando u no tempo sai menos v; no espaço sai um.**
[thoughtful] **Pela regra da cadeia, cada derivada no tempo puxa um menos v para fora; na segunda, os dois sinais de menos se cancelam e sobra v ao quadrado vezes a curvatura da forma.** **No espaço não aparece nada: sobra só a curvatura da forma.** **Coloca as duas na equação de onda:** de um lado v ao quadrado vezes a curvatura, do outro, a tensão sobre a massa por metro vezes a mesma curvatura.

---

### B4-2 · a velocidade sai da equação
**Tela:** a linha B4-1.4 fica na tela na emenda (exceção à regra de sair tudo entre âncoras) e o f″ dos dois lados é riscado em par (TransformByGlyphMap); sobra `v² = F_T/μ`. O mini-cartão `ENSINO MÉDIO` volta ao canto, ganha o ✓ na linha `v = √(F_T/μ)` e sai no fim do B4-2. Em seguida, um pulso indo para a esquerda (g(x + vt)) atravessa a corda de baixo.
**Coluna:**
- B4-2.1 `v² = F_T/μ ⇒ v = √(F_T/μ)` ✓ [ensina]
- B4-2.2 `√(2,0/2,0) = 1,0 m/s` [mecânica]
- B4-2.3 `g(x + v t): MESMO v²` [ensina]
- B4-2.4 `QUALQUER FORMA, NOS DOIS SENTIDOS` [ensina]

**Palco:** B4-2.p1 ("um pulso indo para a esquerda") o pulso g.

**Fala:**
[excited] [short pause] **Para isso valer com qualquer forma, o v ao quadrado tem que ser a tensão sobre a massa por metro. A velocidade da onda é a raiz da tensão sobre a massa por metro:** a segunda fórmula do cartão, agora saindo da própria equação, e ela ganha o seu certinho. A raiz é o tamanho da velocidade; o sentido fica por conta do sinal dentro da forma, como a gente vê já já. **Na nossa corda, um metro por segundo,** como a gente já sabia.
[thoughtful] **E com x mais v t a conta é a mesma, porque o sinal some no quadrado:** um pulso indo para a esquerda também é solução. **Qualquer forma, nos dois sentidos, sempre com a mesma velocidade.** A equação não sabe se a onda é um triângulo, um calombo ou uma senoide. Ela só fixa a velocidade.

---

### B4-3 · a senoide: cada conta faz um MHS
**Tela:** palco padrão com a senoide da bancada andando; uma conta com anel âmbar e a seta verde da aceleração, sempre apontando para o eixo, proporcional ao deslocamento. Todas as contas com a seta verde, a = −ω²y, apontando para o eixo: morro puxado para baixo, vale para cima.
**Coluna:**
- B4-3.1 `y = A cos(kx − ωt + φ₀)` [ensina]
- B4-3.2 `∂²y/∂t² = −ω² y` [mecânica]
- B4-3.3 `∂²y/∂x² = −k² y` [mecânica]
- B4-3.4 `−ω² y = (F_T/μ)(−k² y)` · `ω²/k² = F_T/μ ⇒ ω/k = √(F_T/μ) = v` [mecânica] (duas sublinhas)
- B4-3.5 `v_{y,máx} = ω A = π · 0,050 = 0,16 m/s ≪ v = 1,0 m/s` [ensina] (nota GEO: `VELOCIDADE DA CONTA ≠ VELOCIDADE DA ONDA`)

**Fala:**
[thoughtful] **E a senoide, que é a onda da mão.** **Derivando duas vezes no tempo, o cosseno volta com menos ômega ao quadrado: a aceleração de cada conta é menos ômega ao quadrado vezes o deslocamento.** Isso é o MHS, conta por conta. **Derivando duas vezes no espaço, volta com menos k ao quadrado.**
[thoughtful] **Na equação de onda, o deslocamento cancela dos dois lados e sobra ômega sobre k igual à raiz da tensão sobre a massa por metro:** a velocidade de fase da senoide é a mesma velocidade de qualquer pulso. **E não confunde as duas velocidades: a conta mais rápida da nossa corda anda a dezesseis centímetros por segundo, seis vezes mais devagar que a onda.**

---

### B4-4 · exemplo: o sinal no poço da mina
**Tela:** figura simples: poço vertical (traço GEO), corda de 80,0 m presa no topo, caixa de 20,0 kg pendurada embaixo, uma mão no fundo sacudindo. Rótulos `m_corda = 2,00 kg`, `L = 80,0 m`, `m_caixa = 20,0 kg`, `f = 2,00 Hz`. Uma senoide desenhada ao longo da corda com 1,81 comprimento de onda e chave lima `λ = 44,3 m` (o λ fora do traço da chave). Na coluna, m_caixa em rosa e g em verde.
**Coluna:**
- B4-4.1 `F_T = m_caixa g = 20,0 · 9,80 = 196 N` [mecânica]
- B4-4.2 `μ = 2,00 / 80,0 = 0,0250 kg/m` [mecânica]
- B4-4.3 `v = √(196 / 0,0250) = √7840 = 88,5 m/s` [mecânica]
- B4-4.4 `λ = v/f = 88,5 / 2,00 = 44,3 m` [mecânica]
- B4-4.5 `80,0 / 44,3 = 1,81 COMPRIMENTOS DE ONDA` [ensina]

**Palco:** B4-4.p1 ("Agora uma aplicação") o poço, a corda e a caixa entram.

**Fala:**
[happy] **Agora uma aplicação: uma corda de dois quilos e oitenta metros desce pelo poço de uma mina, esticada por uma caixa de minério de vinte quilos.** Alguém lá no fundo sacode a corda para mandar um sinal para cima.
[thoughtful] **A tensão é o peso da caixa: cento e noventa e seis newtons.** **A massa por metro é a massa da corda sobre o comprimento,** **e a raiz da tensão sobre a massa por metro dá oitenta e oito e meio metros por segundo:** mais de trezentos quilômetros por hora; o sinal sobe o poço em menos de um segundo. **Sacudindo duas vezes por segundo, cada comprimento de onda tem uns quarenta e quatro metros,** do tamanho de um prédio de quinze andares, **e cabem um vírgula oito comprimentos de onda na corda.**
[thoughtful] Um detalhe honesto: aqui a gente desprezou o peso da própria corda. Ele deixa a tensão um pouco maior lá em cima, e o sinal acelera enquanto sobe.

---

### B5-1 · o que a equação prevê: a corda solta se divide em dois
**Tela:** palco largo. A corda é puxada no meio num triângulo de 6,0 cm e **segura parada** (mão GEO em cima do bico). Chave GEO da meia-base `b = 0,30 m` no triângulo parado. No B5-1.p1 a mão solta: o triângulo achata e se divide em dois triângulos de 3,0 cm que correm em sentidos opostos (fórmula exata, a 1,0 m/s; separados em t = 0,30 s). Dois contornos tracejados laranja-claro `#F2A65E` e laranja-escuro `#B8692E` mostram as duas metades sobrepostas enquanto ainda estão juntas. A corda é a mesma corda de contas do H1 e do B3-4.
**Coluna:**
- B5-1.1 `SOLTA DO REPOUSO: y(x, 0) = y₀(x) · ∂y/∂t(x, 0) = 0` [ensina]
- B5-1.2 `y = ½ [y₀(x − v t) + y₀(x + v t)]` [ensina]
- B5-1.3 `∂y/∂t(x, 0) = ½ [−v y₀′ + v y₀′] = 0` [mecânica]
- B5-1.4 `SEPARAM EM t = b/v = 0,30 m / 1,0 m/s = 0,30 s` [mecânica]

**Palco:** B5-1.p1 ("e solta") o triângulo se divide.

**Fala:**
[curious] **E a equação ainda prevê uma coisa que ninguém adivinha. Puxa a corda pelo meio, num triângulo, e segura parada.** O que acontece quando solta? O triângulo desce inteiro, de volta para a reta?
[surprised] [short pause] **Solta. Ele se divide em dois triângulos com a metade da altura, um correndo para cada lado.** **A solução é a média de duas cópias da forma inicial, uma indo para a direita e outra para a esquerda.** **No instante zero as duas velocidades se cancelam,** por isso a corda começa parada, como estava na mão. **E em três décimos de segundo os dois já se separaram:** cada metade só precisa andar meia base, trinta centímetros, a um metro por segundo.
[thoughtful] Essa é a solução de D'Alembert: tudo o que acontece numa corda longa é uma soma de formas indo para a direita e formas indo para a esquerda. É o mesmo que acontece quando alguém toca uma corda de violão, antes das pontas entrarem na história.

---

### S1 · síntese
**Tela:** a equação de onda com a moldura no centro alto; embaixo, três linhas com mini-desenhos à esquerda (o terreno com os dois cortes; o pedaço Δx com as duas forças; a senoide com λ e T).
**Coluna:**
- S.1 `y(x, t): ∂/∂t É A CONTA, ∂/∂x É A FOTO` [ensina]
- S.2 `ACELERAÇÃO = (F_T/μ) × CURVATURA` [ensina]
- S.3 `v = √(F_T/μ) · v = λ f = ω/k` [ensina]

**Fala:**
[calm, satisfied] Recapitulando. **Uma onda é um terreno de duas variáveis: derivar no tempo conta a história de uma conta, derivar no espaço descreve a foto da corda.** **Newton num pedacinho de corda diz que a aceleração é a tensão sobre a massa por metro vezes a curvatura:** quem acelera é quem está na curva.
[thoughtful, emphatic] **Daí sai que qualquer forma anda sem deformar, com a raiz da tensão sobre a massa por metro, e que na senoide o comprimento de onda e o período se amarram por essa mesma velocidade.** É sempre a mesma briga: uma força que quer endireitar, a tensão, contra uma inércia que atrasa, a massa por metro. No som e na luz vai aparecer a mesmíssima equação, só trocando quem faz cada papel.

---

### S2 · CTA e prévia
**Tela:** a senoide da bancada andando; a mão continua batendo. Sobre a corda, um medidor de energia pequeno (barra ciano) na mão que se esvazia a cada batida e um ponto ciano que corre ao longo da corda com a onda, preso a um cruzamento por zero (onde a inclinação e a velocidade da conta são máximas; não é dito na fala). `PRÓXIMO VÍDEO · ENERGIA E POTÊNCIA DE UMA ONDA` em turquesa pequeno; pergunta no centro: `SE NENHUMA CONTA SAI DO LUGAR, QUEM LEVA A ENERGIA?`
**Coluna:** sem coluna; cartão `PRÓXIMO VÍDEO` no gatilho.
- S2.1 cartão + pergunta

**Fala:**
[curious] **E fica uma pergunta: a mão faz força, gasta energia, e a energia vai embora pela corda. Mas nenhuma conta sai do lugar. Quem leva essa energia?** No próximo vídeo a gente calcula quanta energia uma onda carrega e com que potência, e é dessa conta que sai o quanto um som é forte.
[happy] Se essa equação fez sentido, se inscreve e segue a sequência de ondas mecânicas, que daqui a pouco chega nas cordas de violão e no som. Até a próxima.

---

## (c) Matemática linha a linha

Números da bancada: F_T = 2,0 N, μ = 2,0 kg/m, f = 0,50 Hz, A = 0,050 m. Todas as linhas abaixo estão em `verificacao/verifica_24t2.py` (80/80 OK).

**B1 · derivadas parciais da senoide** (Sears 15.9–15.11)
1. y = A cos(kx − ωt + φ₀)
2. ∂y/∂t = ωA sen(kx − ωt + φ₀) (x parado)
3. ∂y/∂x = −kA sen(kx − ωt + φ₀) (t parado)

**B2-1 · da mão à onda**
4. y(0, t) = A cos(ωt)
5. conta em x: atraso x/v ⇒ y(x, t) = y(0, t − x/v) = A cos[ω(t − x/v)]
6. = A cos(ωt − (ω/v)x)
7. k ≡ ω/v; cos(−u) = cos u ⇒ y = A cos(kx − ωt)

**B2-2 · os dois períodos**
8. k(x + λ) − ωt = (kx − ωt) + 2π ⇒ kλ = 2π ⇒ λ = 2π/k
9. ω(t + T) = ωt + 2π ⇒ T = 2π/ω = 1/f
10. v = ω/k = (2π/T)/(2π/λ) = λ/T = λf
11. bancada: v = √(2,0/2,0) = 1,0 m/s; ω = 2π · 0,50 = π rad/s ≈ 3,14 rad/s; T = 1/0,50 = 2,0 s
12. λ = v/f = 1,0/0,50 = 2,0 m; k = 2π/2,0 = π rad/m

**B2-3 · f da fonte, λ do meio**
13. F_T = 8,0 N: v = √(8,0/2,0) = √4,0 = 2,0 m/s
14. f = 0,50 Hz (mesma mão) ⇒ λ = 2,0/0,50 = 4,0 m (k = π/2 ≈ 1,57 rad/m)

**B2-4 · fase**
15. φ(x, t) = kx − ωt + φ₀
16. crista: φ = constante ⇒ dφ = k dx − ω dt = 0 ⇒ dx/dt = ω/k = v
17. duas contas: Δφ = k Δx; Δx = λ/2 ⇒ Δφ = (2π/λ)(λ/2) = π; Δx = λ ⇒ 2π
18. bancada: Δx = 0,50 m ⇒ Δφ = π · 0,50 = π/2

**B2-5 · varal** (Sears Ex. 15.2)
19. λ = v/f = 12,0/2,00 = 6,00 m
20. k = 2π/6,00 = 1,05 rad/m; ω = 2π · 2,00 = 12,6 rad/s; T = 0,500 s
21. y = 0,075 cos(1,05x − 12,6t) (SI)
22. x = 3,00 m: kx = (2π/6,00) · 3,00 = π
23. y(3,00, t) = 0,075 cos(π − 12,6t) = −0,075 cos(12,6t)

**B3-1 · triângulo da inclinação**
24. tg θ = ∂y/∂x (cateto vertical / cateto horizontal no desenho)
25. F_y = F_T sen θ ≈ F_T tg θ = F_T ∂y/∂x; F_x = F_T cos θ ≈ F_T
26. tg θ = 0,20 ⇒ θ = 0,197 rad, sen θ = 0,196 (erro 1,9 %), cos θ = 0,981; na senoide da bancada, inclinação máxima kA = π · 0,050 = 0,157 ⇒ erro 1,2 %

**B3-2 / B3-3 · Newton no pedaço**
27. F_y(esquerda) = −F_T (∂y/∂x)|ₓ; F_y(direita) = +F_T (∂y/∂x)|ₓ₊Δₓ
28. F_y = F_T [(∂y/∂x)|ₓ₊Δₓ − (∂y/∂x)|ₓ]
29. μΔx ∂²y/∂t² = F_T [(∂y/∂x)|ₓ₊Δₓ − (∂y/∂x)|ₓ]
30. ÷ Δx: μ ∂²y/∂t² = F_T [(∂y/∂x)|ₓ₊Δₓ − (∂y/∂x)|ₓ]/Δx
31. Δx → 0: o colchete sobre Δx → ∂²y/∂x² (definição de derivada da inclinação)
32. μ ∂²y/∂t² = F_T ∂²y/∂x² ⇒ **∂²y/∂t² = (F_T/μ) ∂²y/∂x²**
33. unidade: N/(kg/m) = (kg·m/s²)(m/kg) = m²/s²

**B3-4 · gancho** (pulso de 6,0 cm, meia-base 0,30 m, quinas em 5,0 cm)
34. rampa: inclinação ±0,060/0,30 = ±0,20, reta ⇒ ∂²y/∂x² = 0 ⇒ a_y = 0
35. bico: inclinação vai de +0,20 a −0,20; quinas arredondadas pela convolução com uma janela triangular de base 0,10 m (meia-largura 0,050 m, altura 20 m⁻¹, área 1) ⇒ pico de ∂²y/∂x² = −0,40 × 20 = (−0,20 − 0,20)/0,050 = −8,0 m⁻¹, exato; nas rampas (0,05 ≤ |x| ≤ 0,25) a curvatura é 0, exata (v2: a janela retangular de 5 cm da v1 dava os mesmos picos, mas com o passo de 0,10 m das contas as setas apagavam e acendiam em salto)
36. a_y = (F_T/μ) ∂²y/∂x² = (2,0/2,0)(−8,0) = −8,0 m/s² (numérico com o pulso arredondado: −8,00)
37. base: 0,20 × 20 = 0,20/0,050 = 4,0 m⁻¹ ⇒ a_y = +4,0 m/s² no pico; com a janela de 0,10 m igual ao passo das contas, a seta passa de uma conta para a vizinha de forma contínua (encolhe numa, cresce na outra)

**B3-5 · contas** (fio leve, contas de massa m a distância a)
38. m ÿ_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1}) = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})
39. m = μa ⇒ ÿ_j = (F_T/μ)(y_{j+1} − 2y_j + y_{j−1})/a²
40. a → 0: (y(x + a) − 2y(x) + y(x − a))/a² → ∂²y/∂x²

**B4-1 / B4-2 · f(x − vt)** (Moysés 5.2.21–5.2.24)
41. u = x − vt; ∂u/∂t = −v; ∂u/∂x = 1
42. ∂y/∂t = f′(u)(−v); ∂²y/∂t² = f″(u)(−v)² = v² f″(u)
43. ∂y/∂x = f′(u); ∂²y/∂x² = f″(u)
44. v² f″ = (F_T/μ) f″, para toda forma (f″ ≠ 0) ⇒ v² = F_T/μ ⇒ **v = √(F_T/μ)**
45. bancada: √(2,0/2,0) = 1,0 m/s; g(x + vt): (+v)² = v², mesma equação

**B4-3 · senoide**
46. ∂²y/∂t² = −ω² A cos(kx − ωt + φ₀) = −ω² y
47. ∂²y/∂x² = −k² A cos(kx − ωt + φ₀) = −k² y
48. −ω² y = (F_T/μ)(−k² y) ⇒ ω²/k² = F_T/μ ⇒ ω/k = √(F_T/μ) = v
49. bancada: ω/k = π/π = 1,0 m/s ✓; velocidade máxima da conta ωA = π · 0,050 = 0,157 m/s ≈ v/6,4

**B4-4 · mina** (Sears Ex. 15.3)
50. F_T = 20,0 · 9,80 = 196 N
51. μ = 2,00/80,0 = 0,0250 kg/m
52. v = √(196/0,0250) = √7840 = 88,5 m/s (tempo de subida 80,0/88,5 = 0,904 s)
53. λ = 88,5/2,00 = 44,3 m; 80,0/44,3 = 1,81
54. (nota do livro, só na fala) com o peso da corda, no topo F_T = 22,0 · 9,80 = 216 N ⇒ v = 92,9 m/s

**B5-1 · D'Alembert** (Moysés 5.3.10–5.3.14, Fig. 5.12)
55. condições: y(x, 0) = y₀(x); ∂y/∂t(x, 0) = 0
56. y = ½[y₀(x − vt) + y₀(x + vt)] (soma de duas soluções do tipo f e g)
57. y(x, 0) = ½[y₀(x) + y₀(x)] = y₀(x)
58. ∂y/∂t(x, 0) = ½[−v y₀′(x) + v y₀′(x)] = 0
59. cada metade: 6,0/2 = 3,0 cm; separam quando vt = 0,30 m ⇒ t = 0,30 s

**Plausibilidade da bancada**
60. corda de 4,0 m pendurada no ar: flecha ≈ μgL²/8F_T = 2,0 · 9,80 · 16/16 = 19,6 m ⇒ impossível; peso por metro 19,6 N/m contra F_T k²A = 2,0 · π² · 0,050 = 0,99 N/m ⇒ a corda tem que estar deitada numa mesa lisa (vista de cima).

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | O que entra | O que fica fora e por quê |
|---|---|---|
| Moysés §5.1 O conceito de onda (p. 98–99) | — | T1 (pulso, transversal × longitudinal) |
| Moysés §5.2(a) Ondas progressivas (p. 99–100) | retomada em uma frase (A1) e o teste do B4-1 | a troca de referencial de Galileu é do T1 |
| Moysés §5.2(b) Ondas harmônicas (p. 100–102) | tudo: A cos(kx − ωt + δ), ω = kv, λ = 2π/k, λ = vτ, k, fase, constante de fase, dx/dt = ω/k (B2-1 a B2-4) | notação complexa (5.2.17) e "onda monocromática": não são usadas neste módulo; a complexa entra se o 2.5 ou o T5 precisarem |
| Moysés §5.2(c) Equação de ondas unidimensional (p. 102–103) | derivadas parciais (B1-2, B1-3), regra da cadeia em f(x − vt) e (5.2.24) (B4-1, B4-2) | — (o vídeo faz o caminho inverso: deduz por Newton e depois testa f, que é o que dá a velocidade) |
| Moysés §5.3(a) Equação das cordas vibrantes (p. 103–105) | dedução inteira (B3-1 a B3-3), "limite de partículas acopladas" (B3-5), Euler e D'Alembert ~1750, v = √(T/μ) | o exemplo μ = 10 g/m, T = 100 N ⇒ 100 m/s está verificado e fica de reserva (o Sears Ex. 15.3 cobre o papel); o 2º método (arco de círculo) é do T1 |
| Moysés §5.3(b) Solução geral (p. 105–106) | f(x − vt) + g(x + vt), condições iniciais, corda solta do repouso e o triângulo que se divide (B5-1) | — |
| Moysés §5.3(c) Superposição (p. 106–107) | só implícita na soma do B5-1 | módulo 2.5 (superposição e interferência) |
| Moysés §5.4 Intensidade (p. 107–108) | prévia no S2 | T3 (EP. 16) |
| Sears §15.2 Ondas periódicas (p. 115–118) | mão em MHS, cada partícula em MHS com a mesma f, v = λf, "v determinada pelo meio, f pela fonte" (B2-1 a B2-3) | Ex. 15.1 (som de 262 Hz) e onda longitudinal periódica: módulo de som (2.6) |
| Sears §15.3 Descrição matemática (p. 118–124) | função de onda, k, ω, fase, velocidade de fase, v_y e a_y, curvatura, equação de onda 15.12 e a frase sobre a luz (A1, S1), **Ex. 15.2 varal** (B2-5), Fig. 15.10 inspira o B4-3 | onda para −x em senoide é citada só pela forma g(x + vt); Teste da Seção 15.3 não entra |
| Sears §15.4 Velocidade de uma onda transversal (p. 124–129) | **2º método** (Newton no segmento, 15.15–15.19) no B3; "qualquer forma de onda" (B4-2); força restauradora × inércia (S1); **Ex. 15.3 mina** (B4-4) com a nota do peso da corda | 1º método (impulso) e cabos de alta tensão: T1; Aplicação BIO (peristaltismo): fora, não é corda uniforme; Teste da Seção 15.4 (cordas de guitarra): candidato ao integrador do 2.4 |
| Sears §15.5 Energia (p. 129–) | prévia no S2 | T3 |
| Sears §15.6–15.8 Interferência, estacionárias, modos | — | 2.4-T4 (reflexão) e módulo 2.5 |
| Feynman §47-1 Ondas | ideia de que a forma se propaga (A1) | — |
| Feynman §47-3 A equação de onda | — | é a dedução para o som: módulo 2.6 |
| Feynman §47-4 Soluções da equação de onda | consulta para B4-1/B4-2 (f(x − vt), g(x + vt), linearidade) | superposição formal: 2.5 |

---

## (e) Divisão com os vizinhos (combinada com a thread do T1 em 2026-12-03)

- **2.4-T1 · EP. 14 (yt_0086), pulsos e ondas progressivas:** pulso como forma que viaja, f(x − vt) e f(x + vt) pela troca de referencial, transversal × longitudinal (slinky em Three.js), v como propriedade do meio, análise dimensional e argumento do impulso para v = √(F_T/μ), velocidade da conta v_y = −v ∂y/∂x. **Não usa** senoide, λ, k, T, frequência, fase nem a equação de onda (o CTA do T1 deixa a pergunta "que equação toda f(x − vt) obedece?"). Este vídeo **não refaz** essas coisas: só retoma em duas frases no A1.
- **2.4-T3 · EP. 16 (yt_0088), energia:** potência P = −F_T ∂y/∂x ∂y/∂t, densidade de energia, intensidade, I ∝ A²ω². Aqui só a pergunta no S2.
- **2.4-T4 · EP. 17 (yt_0089):** reflexão e transmissão na junção, ponta fixa × livre, ondas em 2D. Aqui a corda é "longa" (a onda sai pela direita, sem reflexão).
- **2.4-T5 · EP. 18 (yt_0090):** dispersão; aqui toda frequência anda com o mesmo v (o meio não é dispersivo), dito só na linha do B2-3.
- **Módulo 2.5:** superposição formal, interferência, estacionárias, f_n = nv/2L. Aqui o B5-1 usa a soma de duas formas sem formalizar o princípio.
- **2.3-T3 · EP. 12 (yt_0084):** a cadeia de contas e o limite das frequências f_n = nv/2L. Aqui o B3-5 mostra só que a **equação de movimento** da cadeia vira a equação de onda, sem citar o vídeo.
- **Pontes (sem citar vídeo):** EDP (equação da onda em 1D, separação de variáveis e Fourier) e Eletromagnetismo (ondas EM, "a luz obedece à mesma equação"). Na fala só "mais para frente" ou "no som e na luz".

---

## (f) Duração e decisões

**Duração (v2):** fala com **3.034 palavras ⇒ 3.034 ÷ 3 ≈ 1.011 s ≈ 16:51** (contagem em `fonte/contagem.txt`, tags fora; 23 âncoras, 96 gatilhos marcados na fala; a v1 tinha 2.846 ≈ 15:48). Subiu porque número lido virou conversa e alguns degraus ganharam frase. Intervalos entre gatilhos: todos entre 5 palavras e 40 s na estimativa a 3 p/s. Com as pausas das tags e as animações que a cena estica, o vídeo deve fechar perto de 16–17 min.

**Decisões que dependem de você:**
1. **Numeração** FÍSICA II · EP. 15 · yt_0087 (provisória).
2. **Corda deitada numa mesa lisa, vista de cima** (`VISTA DE CIMA · MESA LISA`), porque com F_T = 2,0 N e μ = 2,0 kg/m a corda pendurada no ar seria fisicamente impossível (flecha de ~20 m). Alternativa: trocar a bancada por números de corda real (ex.: μ = 10 g/m, F_T = 10 N ⇒ v = 32 m/s), perdendo a continuidade com o EP. 12 e o EP. 14. Recomendo a mesa (avisei a thread do T1).
3. **B3-5 (a mesma equação conta por conta)**: liga o vídeo à cadeia de contas do módulo anterior sem citar vídeo. Recomendo manter (35 s, fecha o arco "a corda é a cadeia vista de longe").
4. **B5-1 (D'Alembert: o triângulo solto se divide em dois)**: é o "o que a equação prevê" do vídeo e usa a soma de duas formas antes do módulo 2.5. Recomendo manter.
5. **Letra f** para a forma do pulso (laranja, como no T1) e para a frequência (violeta). A fala sempre diz "a forma" ou "a frequência". Alternativa: forma = F maiúsculo ou g. Recomendo manter f, por continuidade com o EP. 14.
6. **Uma cena Three.js** (superfície y(x, t) com os dois cortes, B1-1 e B1-2), como prevê o padrão; o resto é Manim 2D.
7. **Comparações com o ensino médio: 3** (R1, ✓ no B2-2, ✓ no B4-2), sem selo de "o que o ensino médio não mostra", seguindo o pedido de hoje.
8. **Exemplos**: varal (Sears Ex. 15.2) para fase e mina (Sears Ex. 15.3) para v; o do Moysés (100 m/s) fica de reserva.

---

## (g) Auditoria do pacote v1: o que entrou e o que ficou de fora (2026-12-03)

Critério: entra o que corrige física, abre degrau, tira colisão ou deixa a fala mais professor; fica de fora o que muda a forma combinada ou não se sustenta. Tudo o que entrou está nesta proposta, nos alvos v2 e no handoff v2.

**Entrou (física e rigor):**
- B2-1: a mão começa em t = −0,5 s, saindo do meio; a frente da onda emenda sem degrau e a conta a 1,0 m começa do zero.
- Quinas do triângulo: janela triangular de 10 cm de base no lugar da retangular de 5 cm. Os picos −8,0 e +4,0 e o zero das rampas continuam exatos (linhas 35–37 e verificação). **Correção da auditoria:** com essa janela a seta não fica constante quando o bico passa entre duas contas; ela encolhe numa e cresce na vizinha, sem salto. Manter a amplitude constante exigiria uma janela de 20 cm, que cortaria os picos pela metade (−4 e +2), então ficou a de 10 cm.
- S2: o ponto ciano anda preso a um cruzamento por zero, não à crista (sem dizer o porquê, que é do EP. 16).
- B1-1: `x = x₀ + vt` e superfície translúcida. B1-2: a tangente começa em x = 1,5 m (inclinada), e as curvas voam para os painéis só quando o 3D sai. B3-1: θ₁ e θ₂ e a meia frase de que Δm ≈ μΔx também usa inclinação pequena. B4-2: a raiz dá o tamanho e o sinal fica na forma. B4-3.5 com `v_{y,máx}`.

**Entrou (degraus de conta):** B3-3.6 com o cancelamento das unidades; B3-4.2 com a diferença das inclinações e as marcas −8,0 e +4,0 no painel; B5-1.4 com a meia-base `b` na tela e na fala; B2-5.4 com `x = λ/2`; B4-3.4 em duas sublinhas com `ω²/k²`; B2-3 com a frase "pela fórmula do cartão" (e "daqui a pouco a gente prova").

**Entrou (tela e consistência):**
- Contas do H1 nos anéis em ±0,20 m.
- `a = 0` em MathTex verde.
- Sem "1 u" visível em nenhum painel (marcas nos eixos).
- Setas do painel de baixo no B1-3 nos extremos.
- Colisões dos alvos 09, 12, 17 e 22 corrigidas.
- Título do B2-3 `QUEM ESCOLHE O QUÊ: FONTE × MEIO`.
- Varal sem degrau e com a mão.
- Conta da ponta direita no palco (passo 1/6 m).
- Mina com a mão no fundo.
- B5-1 com contas.
- S1 com os três mini-desenhos da proposta.

**Entrou (regras fechadas):**
- A equação emoldurada fica no slot de cima do B3-4 ao B4-3.
- A linha B4-1.4 continua na tela na emenda com o B4-2.
- O mini-cartão aparece só do R1 ao B2-2 e no B4-2.
- Paleta das derivadas única: y laranja, resto branco, sem âmbar.
- Sublinhas também no B3-5.1 e no B4-3.4.
- IDs de gatilho corrigidos no texto (H.p1, B2-2.4, B5-1.p1).
- R1 e S2 isentos da legenda de ampliação.
- Nota do repositório: `assets/fisica2/` já existe; o kit parte do yt_0084.

**Entrou (fala):**
- Menos letra solta e número lido no A1, B2-1, B2-2, B2-5, B3-3, B3-4, B4-1, B4-3 e B4-4, com ordem de grandeza no lugar do número (300 km/h na mina, prédio de 15 andares, ciclo e meio no varal).
- Frases acrescentadas nos gatilhos apertados (B3-3.2, B3-3.p1, B2-5.3).
- Novo gatilho de palco B3-1.p0 para as forças nascerem.
- `[short pause]` antes dos quatro picos (H.4, B3-3.5, B4-2.1, "Solta.").
- "movimento harmônico simples" por extenso na 1ª vez.

**Ficou de fora:**
- Trocar a janela por uma que "nunca apaga": não existe com os números travados (ver acima).
- Pronúncia de "Euler" e "D'Alembert": não se força fonética. Fica marcada para ouvir no teste de voz do HANDOFF FINAL; se sair errado, reescrever lá.
- Linhas de coluna novas no alvo 06 ("CORTE EM t FIXO: A FOTO" etc.): saíram do alvo, não entraram na coluna.

