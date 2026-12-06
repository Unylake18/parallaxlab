# Proposta v2 · Física II 2.4-T5 · Dispersão e velocidade de grupo
**yt_0090 · FÍSICA II · EP. 18** (provisórios; irmãos do módulo: EP. 14 pulsos = yt_0086, EP. 15 equação de onda = yt_0087, EP. 16 energia = yt_0088, EP. 17 reflexão e 2D = yt_0089, EP. 19 integrador = yt_0091; confirmar com o Kaio) · Atlas F2-2.4-T5 · teoria (complemento/extensão) · 15–20 min · v1 2026-12-05 · **v2 2026-12-05 (refino externo filtrado; ver "Mudanças da v2" no fim)**

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28): fundo 43 "fio de luz" parado, paleta §2, coluna da conta em x = +0,6 u, nada abaixo de y = −3,6 u, caneta finíssima, gráfico nasce com o tempo ou com o cursor. Molde de forma: EP. 15 (`pautas/fisica2_24t2/`).

Regras do Kaio aplicadas: tela mostra a conta inteira, voz conversa; ensino médio **2×** (cartão do R1 e a frase "isso é novidade da faculdade" no B1-4), sem disputa; comparações com o Eletromagnetismo **3** (prisma/arco-íris no B1-4, raio X com velocidade de fase maior que a da luz no B4-1, pulso na fibra óptica no B4-2) + a ponte "vamos ver no módulo de ondas eletromagnéticas" no S1; nenhuma numeração interna na tela ou na fala; nenhum vídeo citado como existente ("No próximo vídeo" só no S2, permitido em série numerada); pronúncia "ômega", "lâmbda", "phi", "téta" (não aparece), "gê" nunca: "a aceleração da gravidade".

**Bancada (a mesma do módulo, agora levada a sério).** A corda do módulo é "a corda com contas brancas": **F_T = 2,0 N, μ = 2,0 kg/m ⇒ v = 1,0 m/s**, deitada numa mesa lisa e vista de cima (decisão do EP. 15). Até aqui as contas eram só marcadores. Neste vídeo **a massa está toda nas contas**: fio leve, contas de **m = 0,20 kg a cada a = 0,10 m** (μ = m/a = 2,0 kg/m, a mesma massa por metro). Daí **ω₀ = √(F_T/(m a)) = 10 rad/s**, teto **2ω₀ = 20 rad/s (3,18 Hz)**, λ mínimo **2a = 0,20 m**. Onda-vitrine: **λ = 0,40 m** (quatro contas por comprimento de onda), **ω = 14,1 rad/s (2,25 Hz), v_φ = 0,90 m/s, v_g = 0,71 m/s**. Amplitude real 5,0 cm, desenhada ampliada (rótulo GEO `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 4×`).

**Por que esse meio (e não ondas na água como meio principal).** A corda ideal do módulo **não é dispersiva** (ω = v k: toda senoide anda a 1,0 m/s), então o vídeo precisa de um meio em que a velocidade dependa do comprimento de onda, e que dê para **deduzir na tela com Newton**. A cadeia de contas faz as duas coisas com o aparato que o aluno já conhece, sai da mesma conta da equação de onda (sem o limite Δx → 0) e devolve a corda lisa quando λ ≫ a, que é a pergunta-âncora do módulo ("de onde sai a equação de onda numa corda?") vista do outro lado. A água profunda entra como **exemplo resolvido** (Moysés, Problema 5 do cap. 5), com a fórmula de v_φ dada, porque deduzi-la exige mecânica dos fluidos que o aluno não tem.

Base (conferida nos PDFs de `docs\livros` em 2026-12-05; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 5 "Ondas":** **§5.5(c) "Batimentos; velocidade de grupo", p. 111–112** (o coração do vídeo): (5.5.11) y₁ = A cos(k₁x − ω₁t), y₂ = A cos(k₂x − ω₂t); (5.5.12) Δω = ω₁ − ω₂ ≪ ω̄, Δk ≪ k̄; (5.5.13) a soma; **(5.5.14) y = a(x,t) cos(k̄x − ω̄t)**, **(5.5.15) a(x,t) = 2A cos(Δk x/2 − Δω t/2)**; Fig. 5.18 "Grupo de ondas" com os pontos F (fase) e G (grupo); **(5.5.16) v_φ = ω̄/k̄**; **(5.5.17) v_g = Δω/Δk = dω/dk** ("a derivada deve ser calculada para k = k̄"); (5.5.18)–(5.5.19) corda homogênea: ω/k = √(T/μ) constante ⇒ **v_φ = v_g = v**; (5.5.20) ω = k v_φ(k); **(5.5.21) v_g = v_φ + k dv_φ/dk ≠ v_φ, "diz-se então que há dispersão"**; luz num meio material (vermelho × violeta); ondinhas que **"nascem" na parte posterior do grupo e "desaparecem" na anterior** (água profunda, v_g = ½v_φ); **"a velocidade de grupo é a velocidade de propagação da energia"**. **Problema 5 do cap. 5 (p. 120):** água profunda, v_φ = √(gλ/2π), "mostre que v_g = ½v_φ". §4.6 *Oscilações transversais* p. 92–94 ((4.6.27)–(4.6.32), ω₀² = T₀/ma, Fig. 4.19–4.22): a força na conta da cadeia, base do B1-1. §5.7 p. 114–115 (Lagrange 1759, corda como limite de N osciladores): base do limite contínuo no B1-3.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 15:** §15.2 *Ondas periódicas* (p. 115–117): "a velocidade da onda v é inteiramente determinada pelas propriedades mecânicas do meio… as ondas com todas as frequências se propagam com a mesma velocidade. **Neste capítulo, consideraremos somente ondas desse tipo.** (Em capítulos posteriores… a velocidade da onda depende da frequência; é por isso que um prisma decompõe a luz branca… e as gotas da chuva produzem um arco-íris.)" §15.3 *Descrição matemática das ondas* (p. 118–124): dx/dt = ω/k, "algumas vezes v é chamada de **velocidade de fase**". O Sears **não trata** dispersão nem velocidade de grupo em ondas mecânicas; entra como o ponto de partida ("todas as frequências andam juntas") que o vídeo quebra (R1, B1-4).
- **Feynman, *Lições* vol. 1** (consulta): **§48-4 "Trens de onda localizados"** (soma de duas ondas que andam, (48.15)–(48.17), "velocidade de grupo é a derivada de ω com respeito a k… que coisa misteriosa!", a imagem de "viajar numa crista e ver a outra onda escorregar", **raios X no vidro com velocidade de fase maior que c e de grupo menor que c**); §48-5 (pacote de amplitude de uma partícula, v_g = velocidade da partícula: fica de fora); **§51-4 "Ondas"** (água profunda: v_φ ∝ √λ, ondas longas chegam primeiro à praia, v_g = ½ v_φ, cristas que avançam no grupo e somem na frente, rastro do barco, ondas capilares com v_g = 3/2 v_φ).

Pacote v2: este arquivo + `verificacao/verifica_24t5.py` (**74/74 OK**) + `quadros_alvo_v2/` + `fisica2_24t5_handoff_v2.md` e o zip + `fisica2_24t5_narracao_v2.md` + `fisica2_24t5_gatilhos_v2.md` + `fonte/conta_fala.py` + `cadeia_modos.py` v2. O prompt de refino da v1 já foi usado (é este refino) e não vai no zip.

---

## (a) Ideia única e gancho

**Ideia única.** *Quando a velocidade de uma onda depende do comprimento de onda (dispersão), a crista e o grupo andam com velocidades diferentes: a crista anda com a velocidade de fase v_φ = ω/k, e o grupo, que é onde está a energia e o sinal, anda com a velocidade de grupo v_g = dω/dk. Na corda de contas de verdade, Newton dá ω = 2ω₀ sen(ka/2), e as duas velocidades só coincidem quando o comprimento de onda é muito maior que o espaçamento, que é a corda lisa.*

**Gancho (objeto que gera a equação).** A corda de contas da bancada, larga, de ponta a ponta da tela. Primeiro, uma mão manda um trem de ondas **longas** (λ = 2,0 m): um ponto âmbar gruda numa crista e um ponto ciano marca o centro do trem; os dois andam juntos, como sempre. Depois, um trem de ondas **curtas** (λ = 0,40 m, quatro contas por comprimento de onda): o ponto âmbar **ultrapassa** o ponto ciano, chega na frente do trem e **some**; enquanto isso, uma crista nova nasce atrás. Pergunta no topo: **`A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?`** A resposta (B3-2) são duas: a crista anda a 0,90 m/s e o grupo a 0,71 m/s, e quem leva a energia é o grupo (B4-1).

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação | Deslocamento da conta j: `y_j(t)`; posição da conta `x_j = j a`; espaçamento `a`; massa da conta `m`; massa por metro `μ = m/a`; tensão `F_T`; **`ω₀ = √(F_T/(m a))`**; número de onda `k`; comprimento de onda `λ`; frequência angular `ω` e frequência `f`; velocidade da corda lisa `v = √(F_T/μ)`; **velocidade de fase `v_φ = ω/k`** e **velocidade de grupo `v_g = dω/dk`** (índices do Moysés); duas ondas `y₁`, `y₂`, com `k₁, k₂, ω₁, ω₂`, médias `k̄, ω̄` e diferenças `Δk, Δω`; envoltória `2A cos(…)`. Água: `g` (aceleração da gravidade). Nada de θ na fala (os ângulos pequenos ficam só na tela, "sen ≈ tg") |
| Cores (padrão §2) | y_j, y₁, y₂, A, envoltória: laranja `#D2823A` (y₁ laranja-claro `#F2A65E`, y₂ laranja-escuro `#B8692E`, soma laranja cheio, envoltória tracejada laranja-claro); ω, ω₀, f, v, v_φ, v_g violeta `#9C8CFF`; k, λ lima `#B4F05A`; F_T e forças azul `#5AA2FF`; m, μ rosa `#FF7EB6`; a GEO `#B8C4DA`; g e acelerações verde `#3FE08B`; K ciano `#35D9FF`, U magenta `#EA63FF` (barras de energia do B4-1); números, operadores, `j`, `x`, `t` brancos. **Marcadores:** ponto **âmbar** `#FFC24D` = uma crista (a fase); ponto **ciano** `#35D9FF` = centro do grupo (onde está a energia). Os dois marcadores têm sempre o mesmo significado no vídeo inteiro |
| Fala | "a velocidade de fase", "a velocidade de grupo", "ômega", "ômega zero", "lâmbda", "o número de onda k", "o espaçamento entre as contas" (a letra a nunca é falada sozinha: o ElevenLabs lê como artigo), "a massa da conta", "a tensão", "a massa por metro", "a aceleração da gravidade"; "phi" só se for preciso ler o índice (a fala diz "velocidade de fase"); números redondos ("zero vírgula nove metro por segundo") e nunca a leitura termo a termo de uma linha |
| Coluna | à direita em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: sobe e ficam as 3 últimas. Só no B3-1 o par `v_φ = ω/k` · `v_g = dω/dk` emoldurado fica no slot de cima (do B3-2 ao B4-2 o palco é largo e ocupa o topo) (topo em y ≈ 3,3) e as linhas começam em y = 2,0. Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe |
| Corda (palco) | **Palco extra-largo** só no B4-2 (12,0 m, ampliado 8×, ver a âncora). **Palco largo** (H1, B3-2, B3-3, B4-1, S2): corda de x = −7,0 a +7,0 u no eixo y = 0,6 (6,0 m de corda visível ⇒ 1 u = 0,4286 m; contas a cada 0,233 u = 28 px; 61 contas). **Palco estreito** (A1, B1, B2): corda de x = −7,0 a −0,6 u no eixo y = 1,5 (3,0 m; 1 u = 0,469 m; 31 contas). Contas brancas, raio 0,07 u (largo) / 0,09 u (estreito), borda rosa (a massa está nelas); fio aço `#7A8696` 2 px em **segmentos retos** de conta a conta (não spline: entre contas o fio é reto, é a física da cadeia). Deslocamento ampliado 4×. Sem reflexão: a corda continua fora da tela |
| Movimento | **Exato pelos modos** (cadeia linear): `cadeia_modos.py` no handoff. Cada k anda com o seu ω(k) = 2ω₀ sen(|k|a/2) ≥ 0 (v2: sem sign(k), que partia o ziguezague em dois); trens "mandados pela mão" são pacotes que entram pela esquerda e, enquanto a fala durar, a mão manda outro igual (classe `Fila`, um trem a cada ~9 s, nunca dois misturados) (a mão desenhada segue o y da conta 0). Nada de spline ou de "forma que desliza": a forma se deforma porque é dispersiva, e isso tem que aparecer |
| Painéis de gráfico | ω × k: origem em (−7,0; −3,0) (cruzamento inteiro), eixo k até 31,4 rad/m em 6,0 u (marcas em 15,7 e 31,4 = π/a, abaixo do eixo em y ≈ −3,42, acima da zona livre), eixo ω até 20 rad/s em 2,3 u; `papel(ax, area)` só dentro do painel em #1A4A58, porque a escala não é a da retícula |
| 3D | **nenhum** (o padrão aprovou 11 cenas Three.js e a superfície do pacote do 2.4-T5 ficou na reserva; aqui a "cascata" de fotos no Manim, B2-2, mostra as duas inclinações sem 3D). Decisão 5 |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos `.p` que mexem no desenho), **Fala** (gatilhos em **negrito**, na ordem do texto).

---

### H1 · a crista que foge do grupo
**Tela:** palco largo. No H.1 a mão (traço GEO simples) na ponta esquerda manda um trem de **ondas longas** (λ = 2,0 m, envoltória gaussiana de largura σ = 1,5 m, amplitude 5,0 cm). Um ponto **âmbar** gruda na crista mais alta e um ponto **ciano** fica no centro do trem (pico da envoltória); os dois andam juntos (0,996 e 0,988 m/s: na tela, juntos). O trem sai pela direita. No H.2 a mão manda um trem de **ondas curtas** (λ = 0,40 m, σ = 0,50 m). Pontos de novo. No H.3, com o trem no meio da tela, o âmbar já está claramente à frente do ciano; a crista dele chega na borda da frente do trem e **apaga** (o ponto âmbar some junto, com um anel âmbar fino que se desfaz em 0,4 s); ao mesmo tempo, atrás, uma crista nova cresce e ganha um segundo ponto âmbar. No H.4 a pergunta sobe ao topo (y = 3,05) e fica.
**Coluna (centrada em x = 0, uma linha por vez em y = −2,4):**
- H.1 `ONDAS LONGAS: CRISTA E GRUPO JUNTOS` [ensina]
- H.2 `ONDAS CURTAS` [ensina]
- H.3 `A CRISTA ULTRAPASSA O GRUPO E SOME NA FRENTE` [ensina]
- H.4 `A CRISTA FUGIU DO GRUPO. QUAL É A VELOCIDADE DA ONDA?` (sobe para o topo) [ensina]

v2: a 1ª passagem do trem curto casa com H.2 → H.3 → H.p1; depois a mão continua mandando trens curtos iguais (`Fila`, um a cada ~9 s, cada um com os seus dois pontos) enquanto H.4 fica no topo, até o fim do H1.

**Palco:** H.p1 ("nasce outra lá atrás") a crista nova cresce na traseira e ganha o seu ponto.

**Fala:**
[curious] Uma corda comprida deitada numa mesa lisa, vista de cima, com contas pesadas presas nela. **Alguém balança a ponta devagar e manda um trem de ondas compridas.** Eu marco uma crista com um ponto amarelo e o meio do trem com um ponto azul. E repara: os dois andam juntinhos, do começo ao fim. É o que a gente espera de uma onda.
[curious] **Agora a mão balança rápido e manda um trem de ondas curtinhas.** Mesma corda, mesmas contas. Mesmo esquema: um ponto na crista, um ponto no meio do trem.
[surprised] **Olha o ponto amarelo: ele vai ultrapassando o meio do trem, chega lá na frente e a crista simplesmente some.** **E enquanto isso, lá atrás, nasce uma crista nova do nada.** Parece mágica: cristas aparecendo e sumindo, e o trem seguindo em frente como se nada fosse. [short pause] **Então a crista fugiu do grupo.** Se você tivesse que dizer a velocidade dessa onda, qual você diria? A da crista ou a do trem? É isso que a gente vai descobrir, e a resposta vai sair da segunda lei de Newton numa conta só.

---

### A1 · bem-vindos, título e o que a gente já sabe
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 18` (pequeno, turquesa) sobre `DISPERSÃO E VELOCIDADE DE GRUPO` e `NESTE VÍDEO: QUANDO A CRISTA E A ONDA ANDAM COM VELOCIDADES DIFERENTES`. Some em ~3 s; o cabeçalho encolhe para o canto (`OSCILAÇÕES E ONDAS · DISPERSÃO E VELOCIDADE DE GRUPO` / título da cena). Retomada no palco estreito, com a **corda lisa** (contas pequenas só como marcadores, fio contínuo): duas senoides sobrepostas em dois andares (λ = 2,0 m em cima e λ = 0,50 m embaixo, mesma corda), cada uma com um ponto âmbar numa crista; os dois pontos andam emparelhados por uma linha vertical tracejada que desliza junto (mesma velocidade).
**Coluna:**
- A.1 título + `NESTE VÍDEO: ...`
- A.2 `v = √(F_T/μ) = 1,0 m/s` (v violeta, F_T azul, μ rosa) [ensina]
- A.3 `v_φ = ω/k` · `VELOCIDADE DE FASE` (ω violeta, k lima) [ensina]
- A.4 `LISA: TODA SENOIDE ANDA A 1,0 m/s` [ensina]

**Fala:**
[happy] Fala, pessoal! Bem-vindos ao Parallax Lab. **Hoje o assunto é um dos mais bonitos de ondas: dispersão e velocidade de grupo.** É a razão de um pulso de luz se espalhar numa fibra óptica, e é o que você vê quando joga uma pedra num lago e repara bem nas ondinhas.
[thoughtful] **Primeiro, o que a gente já tem na mão: numa corda lisa, a velocidade da onda é a raiz da tensão sobre a massa por metro.** Na nossa corda, dois newtons e dois quilos por metro, um metro por segundo.
[thoughtful] **Numa senoide, a crista anda com ômega sobre k: a frequência angular dividida pelo número de onda.** Essa é a velocidade de fase, a velocidade de um ponto de fase constante, como uma crista.
[thoughtful] **E na corda lisa essa velocidade não depende de nada além da corda.** Olha as duas senoides: uma comprida e uma curtinha, e as cristas andam emparelhadas, as duas a um metro por segundo. Guarda isso, porque é exatamente isso que vai quebrar.

---

### R1 · o que vem pronto
**Tela:** cartão `ENSINO MÉDIO` (borda GEO), centrado na direita (x = 3,5, y = 0,5): duas linhas. No R.3 o cartão encolhe para o slot do canto inferior direito (mini-cartão, x de 5,6 a 7,25, topo em y = −2,55), fica até o B1-4 (onde a 2ª linha ganha um **✗ âmbar** pequeno, "não vale sempre") e sai no fim do B1-4. Sem selo de ensino superior.
**Coluna (dentro do cartão):**
- R.1 `v = λ f` [ensina]
- R.2 `v SÓ DEPENDE DO MEIO` [ensina]
- R.3 (cartão vai para o canto) `E SE v DEPENDER DE λ?` (linha GEO pequena embaixo do mini-cartão) [ensina]

**Fala:**
[thoughtful] **No ensino médio a gente aprende que a velocidade da onda é o comprimento de onda vezes a frequência,** **e que ela só depende do meio:** muda a frequência, o comprimento de onda se ajusta, e a velocidade fica. Para a corda lisa, isso está certinho.
[curious] **Mas e se a velocidade depender do comprimento de onda?** Aí a crista de uma onda curta e a crista de uma onda longa andam com velocidades diferentes no mesmo meio, e isso muda tudo. Um meio assim se chama dispersivo, e a gente vai construir um agora, com a mesma corda.

---

### B1-1 · a corda de contas de verdade
**Tela:** palco estreito. A corda lisa vira **cadeia**: o fio afina (fio leve), e as contas crescem e ganham borda rosa forte (a massa vai para elas). Chave GEO entre duas contas: `a = 0,10 m`; rótulo rosa numa conta: `m = 0,20 kg`. No B1-1.2 a corda congela numa forma qualquer suave (amplitude 5 cm ampliada) e uma lupa (círculo GEO fino, raio 1,3 u, centrado em x = −3,8, y = −1,2) mostra três contas `j − 1`, `j`, `j + 1` com os dois trechos de fio retos; na conta `j`, as duas trações azuis `F_T` ao longo dos dois fios; os dois desníveis `y_j − y_{j−1}` e `y_{j+1} − y_j` com chaves laranja e o espaçamento `a` com chave GEO (o triângulo da inclinação desenhado: cateto vertical = desnível, horizontal = a). No B1-1.4 as duas componentes verticais (setas azuis finas) e a resultante.
**Coluna:**
- B1-1.1 `μ = m/a = 0,20/0,10 = 2,0 kg/m` (m, μ rosa; a GEO) [mecânica]
- B1-1.2 `sen θ ≈ tg θ = desnível / a` (só na tela; triângulo no desenho) [ensina]
- B1-1.3 `F_y = F_T (y_{j+1} − y_j)/a − F_T (y_j − y_{j−1})/a` [mecânica]
- B1-1.4 `m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})` (moldura turquesa) [ensina]

**Palco:** B1-1.p1 ("a massa vai toda para as contas") o fio afina e as contas engordam; B1-1.p2 ("olha uma conta só") a lupa abre.

**Fala:**
[thoughtful] **Pega a mesma corda e faz uma troca: o fio fica levinho, e toda a massa vai para as contas.** Cada conta passa a ser um pesinho de verdade, e o fio entre elas só serve para puxar. **Uma conta de duzentos gramas a cada dez centímetros.** A massa por metro continua a mesma, dois quilos por metro, então de longe é a mesma corda. E as hipóteses de sempre: a mesa é lisa, sem atrito, e a corda se inclina tão pouco que a tensão praticamente não muda.
[curious] **Agora olha uma conta só, com as duas vizinhas.** Entre uma conta e outra o fio é reto, e puxa com a tensão. Como a corda quase não se inclina, a componente vertical de cada puxão é a tensão vezes a inclinação do fio, **e a inclinação, olhando esse triângulo, é o desnível dividido pelo espaçamento.** É o truque de sempre para ângulo pequeno: o seno e a tangente quase não se distinguem.
[thoughtful] **O fio da direita puxa com o desnível da direita, o fio da esquerda puxa com o desnível da esquerda,** e a força que sobra é a diferença dos dois. **Junta tudo e sai a lei de Newton da conta:** massa da conta vezes aceleração igual à tensão sobre o espaçamento, vezes a vizinha da frente, menos duas vezes ela mesma, mais a vizinha de trás. Repara que é a mesma conta da equação de onda, só que sem fazer o espaçamento ir a zero.

---

### B1-2 · tenta uma senoide
**Tela:** a lupa fecha; a cadeia passa a fazer uma senoide andando (λ = 0,40 m), com três contas vizinhas marcadas por anéis finos. A equação moldurada do B1-1.4 sobe para o slot de cima da coluna (topo em y ≈ 3,3) e as linhas começam em y = 2,25, passo 0,66; a linha 5 escreve o `y_j` dos dois lados (é ele que cancela por glyph map na linha 6); a identidade `cos(P + Q) + cos(P − Q) = 2 cos P cos Q` fica em branco, pequena, ao lado direito da linha 3, com uma seta; `ω₀ = √(2,0/0,020) = 10 rad/s` vai numa sublinha da linha 8.
**Coluna:**
- B1-2.1 `y_j = A cos(k x_j − ωt)`, `x_j = j a` [ensina]
- B1-2.2 `y_{j±1} = A cos(k x_j ± k a − ωt)` [mecânica]
- B1-2.3 `y_{j+1} + y_{j−1} = 2 cos(ka) · y_j` (chave branca: `cos(P + Q) + cos(P − Q) = 2 cos P cos Q`) [mecânica]
- B1-2.4 `ÿ_j = −ω² y_j` [mecânica]
- B1-2.5 `−m ω² y_j = (F_T/a)(2 cos ka − 2) y_j` [mecânica]
- B1-2.6 `ω² = (2F_T/(m a))(1 − cos ka)` [mecânica]
- B1-2.7 `1 − cos ka = 2 sen²(ka/2)` [mecânica]
- B1-2.8 `ω = 2 ω₀ sen(ka/2)`, `ω₀ = √(F_T/(m a)) = 10 rad/s` (moldura turquesa) [ensina]

**Fala:**
[curious] **Agora a gente testa se uma senoide consegue andar nessa cadeia.** Cada conta faz um cosseno, e a fase depende da posição da conta.
[thoughtful] **A conta da frente está um espaçamento adiante, então o ângulo dela ganha o número de onda vezes o espaçamento; a de trás perde o mesmo tanto.** **Somando as duas, a identidade da soma de cossenos dá duas vezes o cosseno do número de onda vezes o espaçamento, vezes a própria conta do meio.** Ou seja: as vizinhas, somadas, são um múltiplo da conta do meio.
[thoughtful] **E a aceleração de um cosseno a gente conhece: é menos ômega ao quadrado vezes ele mesmo.** É o movimento harmônico simples de sempre. **Coloca tudo na equação da conta, o deslocamento aparece dos dois lados e cancela.** E isso é bom sinal: se ele não cancelasse, a senoide não seria solução, e a cadeia não deixaria essa onda passar. **Isola o ômega ao quadrado.** Sobra um número que só depende da corda e do comprimento de onda, e mais nada. **Usa a identidade do arco metade para trocar um menos cosseno por duas vezes o seno ao quadrado da metade.**
[excited] **E tira a raiz: ômega igual a duas vezes ômega zero vezes o seno do número de onda vezes o espaçamento, sobre dois.** O ômega zero é a raiz da tensão sobre a massa da conta vezes o espaçamento, e na nossa cadeia dá dez radianos por segundo. Essa linha é a carteira de identidade da cadeia: ela diz qual frequência cada comprimento de onda tem.

---

### B1-3 · a relação de dispersão
**Tela:** painel ω × k embaixo à esquerda (origem (−7,0; −3,0); k até 31,4 rad/m em 6,0 u; ω até 20 rad/s em 2,3 u). A moldura `ω = 2ω₀ sen(ka/2)` do B1-2.8 fica no slot de cima durante o B1-3 e o B1-4; a coluna começa em y = 2,0. No B1-3.1 o cursor em k traça o arco ω = 20 sen(0,05k) em violeta, de 0 a 31,4. No B1-3.2 a reta tracejada branca `ω = v k` (corda lisa) nasce da origem, colada no arco no começo e descolando depois. No B1-3.3 a linha tracejada no teto `2ω₀ = 20 rad/s` e a marca `k = π/a = 31,4 rad/m`; em cima, a cadeia troca para a onda do teto (λ = 0,20 m: contas vizinhas em oposição, ziguezague parado: cada conta só sobe e desce ao contrário da vizinha), e uma chave lima `λ = 2a` entre duas contas iguais. No B1-3.4 uma lupa retangular no começo do gráfico (k < 5) mostra o arco e a reta coincidindo; a cadeia em cima troca para λ = 2,0 m.
**Coluna:**
- B1-3.1 `ω(k)` · `RELAÇÃO DE DISPERSÃO` [ensina]
- B1-3.2 `CORDA LISA: ω = v k (RETA)` [ensina]
- B1-3.3 `ω ≤ 2ω₀ = 20 rad/s`, `λ ≥ 2a = 0,20 m` [ensina]
- B1-3.4 `ka ≪ 1: sen(ka/2) ≈ ka/2` [mecânica]
- B1-3.5 `ω ≈ ω₀ a · k`, `ω₀ a = √(F_T/(m a)) · a = √(F_T/μ) = v` [mecânica] (sublinhas)
- B1-3.6 `λ ≫ a:` (MathTex) + `A CADEIA VIRA A CORDA LISA` (texto) [ensina]

**Fala:**
[thoughtful] **Desenha isso num gráfico: para cada número de onda, a frequência que a cadeia aceita.** Esse gráfico tem nome: relação de dispersão. Ele é a ficha técnica de qualquer meio onde uma onda anda.
[thoughtful] **Para a corda lisa, a relação de dispersão é uma reta: a frequência é a velocidade da corda vezes o número de onda.** Na cadeia, a curva é um seno: no começo ela segue a reta, e depois vai deitando.
[curious] **E ela tem um teto: a frequência não passa de duas vezes ômega zero, vinte radianos por segundo.** No teto, cada conta só sobe e desce ao contrário da vizinha, um ziguezague, e esse é o menor comprimento de onda que existe aqui, duas vezes o espaçamento. Não dá para fazer onda mais curta que isso com contas: não tem conta no meio para fazer a crista.
[thoughtful] **Agora olha o começo do gráfico, com o comprimento de onda bem maior que o espaçamento.** O seno de um ângulo pequeno é quase o próprio ângulo, **e a frequência fica ômega zero vezes o espaçamento vezes o número de onda. Esse ômega zero vezes o espaçamento, fazendo a conta, é exatamente a raiz da tensão sobre a massa por metro:** a velocidade da corda lisa, um metro por segundo.
[happy] **Então a corda lisa é a cadeia vista de longe.** Quando a onda é comprida perto do espaçamento, a onda nem percebe que as contas existem.

---

### B1-4 · a velocidade de fase depende de λ
**Tela:** o painel ω × k fica; no B1-4.1 uma reta âmbar fina sai da origem até o ponto do arco em λ = 0,40 m (k = 15,7): a inclinação dela é `v_φ`. Tabela pequena à direita (na coluna), três linhas que nascem uma por gatilho, cada uma com a cadeia em cima (senoide infinita, não pacote, com uma senoide-guia contínua fina GEO a 35 % passando pelas contas, porque com 4 ou 2,5 contas por onda o olho não acha a crista sozinho) trocando para aquele λ e um ponto âmbar andando numa crista, com a linha vertical tracejada branca da corda lisa (1,0 m/s) andando ao lado para comparar: a crista vai ficando para trás. v2: os três λ que andam são 2,0, 0,40 e **0,25 m** (no 0,20 m, o teto, as contas só sobem e descem e não há crista que ande; ele fica para o B3-3).
**Coluna:**
- B1-4.1 `v_φ = ω/k = 2ω₀ sen(ka/2) / k` [mecânica]
- B1-4.2 `λ = 2,0 m → v_φ = 3,13/3,14 ≈ 0,996 m/s` [mecânica]
- B1-4.3 `λ = 0,40 m → v_φ = 14,1/15,7 ≈ 0,90 m/s` [mecânica]
- B1-4.4 `λ = 0,25 m → v_φ = 19,0/25,1 ≈ 0,76 m/s` [mecânica]
- B1-4.5 `v_φ DEPENDE DE λ: DISPERSÃO` (moldura turquesa) [ensina]; mini-cartão: ✗ âmbar na linha `v SÓ DEPENDE DO MEIO`

**Fala:**
[thoughtful] **A velocidade de fase é ômega sobre k, e no gráfico é a inclinação da reta que liga a origem ao ponto da curva.** Como a curva vai deitando, essa reta também vai deitando.
[thoughtful] **Com dois metros de comprimento de onda, a crista anda praticamente a um metro por segundo, igual à corda lisa.** **Com quarenta centímetros, quatro contas por comprimento de onda, ela cai para zero vírgula nove, um décimo mais devagar.** **E com vinte e cinco centímetros, duas contas e meia por onda, para zero vírgula sete seis.** Mesma corda, mesmas contas, e cada comprimento de onda anda com a sua velocidade.
[short pause] **Isso é dispersão: a velocidade da onda depende do comprimento de onda.** É o que acontece com a luz no vidro: o violeta anda mais devagar que o vermelho, por isso o prisma abre a luz branca em cores, e a gota de chuva faz o arco-íris. E isso não aparece no ensino médio, é novidade da faculdade. Só que a dispersão traz um problema: se cada pedacinho da onda anda com uma velocidade, com que velocidade anda um trem de ondas?

---

### B2-1 · duas ondas quase iguais
**Tela:** palco estreito vira **dois andares + soma**, ainda na corda de contas: andar de cima `y₁` (laranja-claro, λ₁ = 0,38 m), andar do meio `y₂` (laranja-escuro, λ₂ = 0,42 m), andar de baixo a soma `y₁ + y₂` (laranja cheio) com a envoltória `±2A cos(…)` tracejada laranja-claro. Congelado em t = 0: em x = 0,5 m as duas estão em fase (soma grande, rótulo `EM FASE`), em x = 2,5 m, 2,0 m dali, em oposição (soma zero, rótulo `EM OPOSIÇÃO`); os dois cabem nos 3,0 m do palco. Linha vertical GEO fina nos dois pontos ligando os três andares. Cada andar é a cadeia com 31 contas; na soma, o fio reto de conta a conta.
**Coluna:**
- B2-1.1 `y₁ = A cos(k₁x − ω₁t)`, `y₂ = A cos(k₂x − ω₂t)` [ensina]
- B2-1.2 `cos P + cos Q = 2 cos((P − Q)/2) cos((P + Q)/2)` [mecânica]
- B2-1.3 `(P − Q)/2 = (Δk/2) x − (Δω/2) t`, `(P + Q)/2 = k̄ x − ω̄ t` [mecânica] (sublinhas)
- B2-1.4 `y = 2A cos((Δk/2)x − (Δω/2)t) · cos(k̄x − ω̄t)` (chaves embaixo, cada uma exatamente sob o seu cosseno: `ENVOLTÓRIA` laranja-claro, `PORTADORA` laranja) [ensina]

**Fala:**
[curious] **Para entender um trem de ondas, a gente começa pelo trem mais simples que existe: duas senoides de comprimentos de onda quase iguais,** uma com trinta e oito e outra com quarenta e dois centímetros. Onde as cristas coincidem, as duas se somam; um pouco mais para o lado, uma escorrega em relação à outra, e quando a crista de uma cai no vale da outra, elas se apagam.
[thoughtful] **A conta que mostra isso é a soma de cossenos virando produto:** a gente troca a soma de dois cossenos por um produto, que é muito mais fácil de enxergar. **Aparecem a metade da diferença e a metade da soma dos ângulos.** Na diferença ficam a diferença dos números de onda e a diferença das frequências; na soma, as médias. **E o resultado é um produto de dois cossenos:** um que muda devagar, com a diferença dos números de onda, e outro que muda rápido, com a média. O lento é a envoltória, o contorno do trem; o rápido é a portadora, as cristas que você vê dentro dele. É a mesma conta do batimento do som, só que agora espalhada ao longo da corda.

---

### B2-2 · duas velocidades
**Tela:** o andar da soma fica sozinho e **anda** (evolução exata pela relação de dispersão da cadeia, com as duas ondas de λ₁ e λ₂). Um ponto âmbar numa crista da portadora e um ponto ciano no máximo da envoltória. No B2-2.3 a soma de cima sai (FadeOut 0,4 s) e entra a **cascata de fotos** (como no EP. 15, origem (−7,0; −3,0), 6 fotos de t = 0 a 2,0 s a cada 0,4 s, deslocamento oblíquo de (0,24; 0,58) u por foto): cada foto é a soma num instante; uma linha âmbar liga a mesma crista de foto em foto, e uma linha ciano liga o máximo da envoltória; as duas partem do mesmo ponto na foto de baixo (x = 0,9 m, mesma altura) e abrem em V, a âmbar sempre à direita: ela "fura" o grupo.
**Coluna:**
- B2-2.1 `CRISTA: k̄x − ω̄t = CONSTANTE ⇒ v_φ = ω̄/k̄` [mecânica]
- B2-2.2 `GRUPO: (Δk/2)x − (Δω/2)t = CONSTANTE ⇒ v_g = Δω/Δk` [mecânica]
- B2-2.3 `Δk → 0: v_g = dω/dk` (moldura turquesa) [ensina]
- B2-2.4 `λ₁ = 0,38 m, λ₂ = 0,42 m: Δω/Δk = 1,11/1,57 ≈ 0,71 m/s` [mecânica]

**Fala:**
[thoughtful] **Para seguir uma crista, você gruda o olho onde a fase da portadora não muda,** e sai o de sempre: a velocidade de fase, a frequência média sobre o número de onda médio.
[curious] **Para seguir o trem, você gruda o olho onde a fase da envoltória não muda, e sai outra coisa: a diferença das frequências dividida pela diferença dos números de onda.** Isso não é ômega sobre k! É quanto a frequência muda quando o número de onda muda.
[short pause] **Quando as duas ondas ficam cada vez mais parecidas, essa razão vira uma derivada: a velocidade de grupo é a derivada de ômega em relação ao número de onda.** Olha as fotos empilhadas: a linha amarela segue uma crista, a linha azul segue o trem; as duas saem do mesmo ponto e vão se abrindo. A crista atravessa o trem.
[thoughtful] **Nas nossas duas ondas, as frequências saem da curva da cadeia, e a razão dá mais ou menos zero vírgula sete um metro por segundo.** Bem menos que os zero vírgula nove da crista.

---

### B2-3 · no gráfico: secante e tangente
**Tela:** volta o painel ω × k, 1,25× (origem (−7,0; −3,0), eixo k em 6,5 u até x = −0,5, sem invadir a coluna). No ponto k̄ = 15,7: a reta âmbar da origem ao ponto (secante, inclinação v_φ) e a **tangente** ciano ao arco no mesmo ponto (inclinação v_g); dois triangulinhos de inclinação (cateto ω, cateto k) desenhados em cada reta (obrigatórios). Rótulos fora da reta branca; `CORDA LISA` colado à reta. No B2-3.2 a reta da corda lisa ω = vk: a secante e a tangente caem em cima dela (as duas acendem na mesma reta branca).
**Coluna:**
- B2-3.1 `v_φ = INCLINAÇÃO DA RETA DA ORIGEM · v_g = INCLINAÇÃO DA TANGENTE` [ensina]
- B2-3.2 `CORDA LISA: ω = v k ⇒ v_φ = v_g = v` [ensina]

**Fala:**
[thoughtful] **No gráfico da relação de dispersão, as duas velocidades viram duas inclinações no mesmo ponto: a velocidade de fase é a inclinação da reta que vem da origem, a secante, e a velocidade de grupo é a inclinação da tangente.** Como a curva da cadeia vai deitando, a tangente é mais deitada que a reta da origem, e o grupo anda mais devagar que as cristas.
[thoughtful] **E na corda lisa a relação é uma reta que passa pela origem: a reta da origem e a tangente são a mesma reta.** Por isso, na corda lisa, crista e trem andam juntos, e por isso até agora ninguém precisou falar em velocidade de grupo.

---

### B3-1 · a velocidade de grupo na cadeia
**Tela:** o par `v_φ = ω/k` · `v_g = dω/dk` emoldurado vai para o slot de cima (moldura GEO discreta, referência fixa; turquesa só no resultado novo, B3-1.2), só nesta âncora. Painel ω × k continua embaixo à esquerda; em cima, a cadeia com a onda de λ = 0,40 m. No B3-1.3 um triângulo retângulo pequeno à esquerda do painel (catetos iguais, ângulo de 45° marcado com arco âmbar fino, hipotenusa 1, catetos `√2/2`), de onde voam o `cos(π/4) = √2/2`.
**Coluna:**
- B3-1.1 `v_g = d/dk [2ω₀ sen(ka/2)] = 2ω₀ · cos(ka/2) · a/2` [mecânica]
- B3-1.2 `v_g = ω₀ a cos(ka/2) = v cos(ka/2)` (moldura turquesa) [ensina]
- B3-1.3 `λ = 0,40 m: ka/2 = 15,7 · 0,10/2 = π/4` [mecânica]
- B3-1.4 `v_g = 1,0 · cos(π/4) = √2/2 ≈ 0,71 m/s` [mecânica]
- B3-1.5 `v_φ = 0,90 m/s > v_g = 0,71 m/s` [ensina]

**Fala:**
[thoughtful] **Agora é só derivar a carteira de identidade da cadeia: a derivada do seno é o cosseno, e a regra da cadeia solta o fator do espaçamento sobre dois.** **Arrumando, ômega zero vezes o espaçamento é a velocidade da corda lisa, e a velocidade de grupo fica a velocidade da corda lisa vezes o cosseno do número de onda vezes o espaçamento, sobre dois.** Repara que é uma fórmula com cara de projeção: a velocidade de sempre, encolhida por um cosseno.
[thoughtful] **Para a nossa onda de quarenta centímetros, o ângulo dá pi sobre quatro, quarenta e cinco graus.** **E o cosseno de quarenta e cinco graus sai desse triângulo: raiz de dois sobre dois. A velocidade de grupo é zero vírgula sete um metro por segundo.** O mesmo número que as duas ondas deram, agora direto da derivada.
[short pause] **Então a crista anda a zero vírgula nove, e o trem a zero vírgula sete um.** Dois números diferentes para a mesma onda, e os dois estão certos.

---

### B3-2 · resposta do gancho: a crista atravessa o grupo
**Tela:** palco largo, o trem curto do gancho (λ = 0,40 m, σ = 0,50 m) de novo, em 1× (sem acelerar), com a mão mandando outro trem igual a cada ~9 s enquanto a fala durar (`Fila`). Ponto âmbar numa crista, ponto ciano no centro do grupo, com dois rótulos que andam junto: `0,90 m/s` (âmbar) e `0,71 m/s` (ciano). No B3-2.2 uma régua GEO (em y = −1,15, longe do rótulo ciano) acompanha o grupo (referencial do grupo: a régua anda a 0,71 m/s) e mostra a crista andando **dentro** dele a `0,90 − 0,71 = 0,19 m/s`; a crista chega na frente e some, e a crista nova nasce atrás (anel âmbar). A pergunta do topo ganha ✓ turquesa e a resposta embaixo dela.
**Coluna (centrada, embaixo, y = −2,4):**
- B3-2.1 `CRISTA: v_φ = 0,90 m/s · GRUPO: v_g = 0,71 m/s` [ensina]
- B3-2.2 `DENTRO DO GRUPO: 0,90 − 0,71 = 0,19 m/s` [mecânica]
- B3-2.3 `NASCE ATRÁS, SOME NA FRENTE` [ensina]

**Palco:** B3-2.p1 ("acompanha o trem") a régua passa a andar com o grupo.

**Fala:**
[thoughtful] **Volta o filme do começo, agora com os números.** O ponto amarelo vai a zero vírgula nove metro por segundo; o ponto azul, no meio do trem, a zero vírgula sete um.
[curious] **Agora imagina que você anda junto com o trem, olhando para ele,** como se estivesse num carrinho ao lado da corda, na mesma velocidade dele. **Para você, o trem está parado, e as cristas passam por dentro dele a zero vírgula dezenove metro por segundo, de trás para a frente.** **Cada crista nasce pequena na traseira, cresce no meio, onde a envoltória é alta, e morre na frente, onde a envoltória vai a zero.** Ninguém sumiu: a crista não é uma coisa, é só o lugar onde a fase é a mesma, e esse lugar escorrega pelo trem.
[happy] Então a resposta da pergunta do começo é: as duas. A crista anda com a velocidade de fase, e o trem anda com a velocidade de grupo. E daqui a pouco você vai ver que a velocidade que importa de verdade é a do trem.

---

### B3-3 · a borda: o grupo que não sai do lugar
**Tela:** palco largo. No B3-3.1 um trem de ziguezague (λ = 0,20 m, σ = 0,60 m, centro em x = 3,0 m, solto do repouso): cada conta só sobe e desce, ao contrário da vizinha (onda parada; sem ponto âmbar, porque não há crista que ande); o ponto ciano **fica parado** no centro e a envoltória só se alarga devagar (motor v2: deriva 0,0 mm). Painel ω × k pequeno no canto inferior direito (cópia reduzida 0,5×) com a tangente horizontal no teto. No B3-3.3 a mão passa a balançar a **4,0 Hz** (acima de 3,18 Hz), com a amplitude subindo devagar: só as primeiras contas se mexem, cada uma ao contrário da anterior e com um quarto da amplitude (0,25×); o resto da corda fica parado. Rótulo GEO na mão `4,0 Hz > 3,18 Hz`.
**Coluna (direita, em cima: x = 2,0, y = −1,8 e abaixo):**
- B3-3.1 `λ = 2a: v_g = v cos(π/2) = 0` [mecânica]
- B3-3.2 `TANGENTE DEITADA NO TETO: O GRUPO PARA` [ensina]
- B3-3.3 `ACIMA DE 2ω₀: A CADEIA NÃO LEVA ONDA` [ensina]

**Fala:**
[curious] **E se a gente for até o teto, no ziguezague?** O cosseno de noventa graus é zero: a velocidade de grupo é zero. E olha o que as contas fazem: cada uma só sobe e desce, ao contrário da vizinha. É uma onda parada no lugar, nenhuma crista anda, e o trem não sai do canto: só vai se abrindo devagar. **No gráfico, é a tangente deitada no teto da curva: a frequência não muda mais quando o número de onda muda.**
[surprised] **E se a mão balançar mais rápido que o teto, a quatro hertz?** A cadeia simplesmente não leva a onda. A primeira conta chacoalha, a segunda chacoalha ao contrário com um quarto disso, a terceira com um dezesseis avos, e lá na frente nada se mexe. Uma cadeia de contas é um filtro: deixa passar as frequências baixas e barra as altas. Os átomos de um cristal fazem a mesma coisa com as vibrações, numa frequência na casa dos trilhões de hertz.

---

### B4-1 · quem leva a energia é o grupo
**Tela:** palco largo, o trem curto de novo (λ = 0,40 m). Embaixo da corda, uma faixa de **barras de energia por conta** (uma barra fina por conta, de y = −1,6 para cima, altura ∝ K + U da conta: parte de baixo ciano = cinética, parte de cima magenta = potencial do fio dos dois lados). As barras instantâneas pulsam com as cristas; por cima delas, um **contorno liso** ciano (média num período, rótulo `CONTORNO = MÉDIA NUM PERÍODO`) forma um morro que anda **com o ponto ciano**; o ponto âmbar atravessa o morro. Rótulo `ENERGIA POR CONTA` (GEO) e as cores `K` ciano, `U` magenta. No B4-1.3 entra no canto inferior direito um cartão pequeno: `RAIO X NO VIDRO: v_φ > c · v_g < c` (c branco, v violeta).
**Coluna (centrada, embaixo, y = −2,9):**
- B4-1.1 `A ENERGIA ANDA COM v_g` [ensina]
- B4-1.2 `SINAL = GRUPO` [ensina]
- B4-1.3 `v_φ PODE PASSAR DE c; O SINAL NÃO` [ensina] (à esquerda do cartão, em y = −3,25)

**Fala:**
[thoughtful] **Agora vem a parte que dá o peso da velocidade de grupo: onde está a energia?** Embaixo de cada conta eu ponho uma barrinha com a energia dela, a cinética em azul-claro e a do fio esticado em magenta. As barrinhas pulsam conforme as cristas passam, mas o contorno por cima delas, que é a média num período, forma um morro que anda liso, junto com o ponto azul, a zero vírgula sete um. As cristas passam por cima dele, mas a energia não vai com elas.
[thoughtful] **E é por isso que o grupo é o que interessa: qualquer sinal que você manda é um grupo.** Uma mensagem é sempre um trem que começa e termina, nunca uma senoide infinita. Então a informação chega com a velocidade de grupo.
[curious] **E isso resolve um paradoxo famoso da luz:** dentro de um vidro, para raio X, a velocidade de fase passa da velocidade da luz no vácuo. Parece que quebra a relatividade, mas não quebra, porque ninguém consegue mandar sinal com uma crista. O sinal vai com a velocidade de grupo, e essa fica abaixo da velocidade da luz.

---

### B4-2 · por que o nome é "dispersão"
**Tela:** palco largo em dois andares: em cima, um trem **estreito** (λ = 0,40 m, σ = 0,25 m) na cadeia; embaixo, o mesmo trem estreito na **corda lisa** (a mesma forma inicial, movida por y = f(x − vt), sem deformar). Palco **extra-largo** para caber 8 s de viagem sem câmera andando: 12,0 m de corda de x = −7,0 a +7,0 u (1 u = 0,857 m; contas de raio 0,045 u a cada 0,117 u), os dois trens saem de x = 1,0 m em t = 0 e andam 8,0 s: o de cima (centro a 0,71 m/s) chega em ≈ 6,7 m com quase cinco vezes a largura (medido: 4,6×) e bem mais baixo; o de baixo (1,0 m/s) chega em 9,0 m igualzinho. Uma chave laranja-clara mede a largura do trem de cima: cresce. Amplitude real 5,0 cm em todo o vídeo, aqui desenhada 8× (rótulo `AMPLIADO 8×`); a corda lisa com fio contínuo e marcadores pequenos de borda GEO (nunca as contas rosa da cadeia). Ciclo de 10 s enquanto a fala durar: 8,0 s andando, 1,5 s parado na leitura, 0,5 s de reinício limpo (FadeOut/FadeIn) na linha `SAÍDA`. No B4-2.p1 cartão pequeno no canto: `FIBRA ÓPTICA: O PULSO ALARGA` com dois pulsinhos (estreito → largo).
**Coluna (centrada, embaixo, y = −2,9):**
- B4-2.1 `CADA PEDAÇO DO GRUPO TEM SEU v_g` [ensina]
- B4-2.2 `O GRUPO SE ESPALHA` [ensina]
- B4-2.3 `CORDA LISA: NÃO SE ESPALHA` [ensina]

**Palco:** B4-2.p1 ("consequência prática") entra o cartão da fibra óptica.

**Fala:**
[thoughtful] **Um trem de verdade não tem um comprimento de onda só: quanto mais curto o trem, mais comprimentos de onda vizinhos ele precisa misturar.** E na cadeia cada um desses tem a sua velocidade de grupo.
[thoughtful] **Então, com o tempo, as partes mais rápidas vão na frente, as mais lentas ficam para trás, e o trem se espalha.** É daí que vem o nome: dispersão é o trem se dispersando. **Na corda lisa, embaixo, o mesmo trem anda e chega igualzinho, porque ali todo mundo anda junto.**
[thoughtful] **E isso tem consequência prática enorme:** numa fibra óptica, cada pulso de luz é um bit da sua internet. Se os pulsos se espalham, um encosta no outro e a mensagem embaralha. Boa parte da engenharia das fibras é briga contra a dispersão.

---

### B5-1 · exemplo: as ondas do lago
**Tela:** palco novo: **corte lateral de um lago fundo** (superfície da água = linha laranja de 2 px, água abaixo em azul-petróleo translúcido #0E3E4C a 60%, de x = −7,0 a −0,6 u, nível em y = 1,0; fundo do lago fora da tela: `ÁGUA PROFUNDA` em GEO). Um trem de ondinhas (λ = 1,0 m, σ = 1,2 m, deslocamento ampliado) anda para a direita **com a relação da água**, ω = √(gk) (evolução exata pelos modos); ponto âmbar na crista e ponto ciano no grupo, o âmbar a 2× o ciano; a mão manda outro trem quando o centro sai da tela (`Fila`, rel = água).
**Coluna:**
- B5-1.1 `v_φ = √(g λ / 2π)` (dada; λ lima, g verde) [ensina]
- B5-1.2 `λ = 2π/k ⇒ v_φ = √(g/k)` [mecânica]
- B5-1.3 `ω = k v_φ = k √(g/k) = √(g k)` [mecânica]
- B5-1.4 `v_g = dω/dk = g / (2√(g k)) = ½ √(g/k)` [mecânica]
- B5-1.5 `v_g = ½ v_φ` (moldura turquesa) [ensina]

**Fala:**
[curious] **Agora o exemplo mais famoso de dispersão: ondas na superfície de um lago fundo.** Aqui a força que puxa a água de volta é o peso, não uma tensão, e a conta que dá a velocidade de fase é de mecânica dos fluidos, então essa fórmula a gente pega pronta: raiz da aceleração da gravidade vezes o comprimento de onda sobre dois pi. Repara que ondas mais compridas andam mais rápido.
[thoughtful] **Troca o comprimento de onda pelo número de onda,** lembrando que o número de onda é dois pi sobre o comprimento de onda, e a velocidade de fase vira a raiz da aceleração da gravidade sobre o número de onda. **E multiplica pelo número de onda para ter a relação de dispersão: ômega igual à raiz da aceleração da gravidade vezes o número de onda.** **Deriva a raiz: sai a aceleração da gravidade sobre duas vezes a raiz.** É a regra da potência com expoente um meio, com a regra da cadeia trazendo a aceleração da gravidade para fora.
[excited] **Simplificando, a velocidade de grupo é exatamente metade da velocidade de fase.** Num lago fundo, as cristas andam com o dobro da velocidade do trem.

---

### B5-2 · a pedra no lago
**Tela:** o corte do lago com o trem andando; rótulos que andam junto: `v_φ = 1,25 m/s` (âmbar) e `v_g = 0,62 m/s` (ciano). No B5-2.2 o ponto âmbar atravessa o grupo inteiro e some na frente; crista nova nasce atrás (como no B3-2). No B5-2.3, à direita, um esquema **visto de cima** (anéis concêntricos de uma pedra, traço laranja fino, centro em (4,3; −1,35), raio máximo 1,55 u): um anel de grupo (ciano tracejado) que cresce devagar e anéis de crista (laranja) que nascem por dentro dele e somem ao chegar nele (nunca do lado de fora). Loop contínuo de 6 s até o fim da âncora. Legenda `ÁGUA PROFUNDA · CORTE DE LADO` no lago.
**Coluna:**
- B5-2.1 `λ = 1,0 m: v_φ = √(9,8 · 1,0 / 2π) = 1,25 m/s` [mecânica]
- B5-2.2 `v_g = 1,25 / 2 ≈ 0,62 m/s` [mecânica]
- B5-2.3 `CRISTAS NASCEM DENTRO DO ANEL E SOMEM NA BORDA` [ensina]

**Fala:**
[thoughtful] **Com ondas de um metro, a crista anda a um vírgula vinte e cinco metro por segundo,** **e o trem a zero vírgula seis dois.** Olha o ponto amarelo atravessando o trem inteiro: nasce atrás, some na frente.
[happy] **Da próxima vez que você jogar uma pedra num lago, presta atenção nisso.** Forma-se um anel de ondinhas que vai abrindo devagar. Se você seguir uma ondinha com o olho, ela corre para a borda de fora do anel e desaparece, enquanto outras nascem lá por dentro. O anel é o grupo; as ondinhas que somem são as cristas. E tem mais: como as ondas longas andam mais rápido, quando uma lancha passa longe, as primeiras ondas que chegam à praia são as compridas, e só depois vêm as curtas.

---

### S1 · síntese
**Tela:** quadro de síntese em três faixas: (1) à esquerda, a cadeia com o trem e os dois pontos (âmbar e ciano); (2) no meio, o painel ω × k com a reta da origem (âmbar) e a tangente (ciano) no mesmo ponto, e a reta da corda lisa tracejada; (3) à direita, as linhas. A pergunta do gancho volta ao topo com ✓.
**Coluna:**
- S.1 `CRISTA: v_φ = ω/k` [ensina]
- S.2 `GRUPO (ENERGIA, SINAL): v_g = dω/dk` [ensina]
- S.3 `CADEIA: ω = 2ω₀ sen(ka/2) · v_g = v cos(ka/2)` [ensina]
- S.4 `CORDA LISA: ω = v k ⇒ v_φ = v_g` [ensina]

**Fala:**
[thoughtful] **Resumindo. A crista anda com a velocidade de fase, ômega sobre k.** É a velocidade que o ponto amarelo mostrou o vídeo inteiro: a de um lugar onde a fase não muda. **O trem, que é onde estão a energia e o sinal, anda com a velocidade de grupo, a derivada de ômega em relação ao número de onda.** **Na corda de contas, Newton deu a relação de dispersão em forma de seno, e a velocidade de grupo é a da corda lisa vezes um cosseno: menor que a da crista, e zero no teto.** **E na corda lisa a relação é uma reta, e as duas velocidades são uma só.**
[calm, satisfied] Essa ideia vai aparecer de novo em lugares muito diferentes: na luz dentro do vidro, que a gente vai ver no módulo de ondas eletromagnéticas, e até na mecânica quântica, onde a velocidade de uma partícula é a velocidade de grupo da onda dela.

---

### S2 · CTA e prévia
**Tela:** palco largo, a cadeia com um trem andando; cartão `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO` em turquesa pequeno; desafio no centro: `DESAFIO: CONTAS A CADA 5,0 cm. QUAL λ FAZ O GRUPO ANDAR COM METADE DE v?` (sem resposta na tela).
**Coluna:** sem coluna; cartão `PRÓXIMO VÍDEO` no gatilho.
- S2.1 cartão + desafio

**Fala:**
[curious] **Fica um desafio para os comentários: uma corda de contas com uma conta a cada cinco centímetros. Qual comprimento de onda faz o trem andar com metade da velocidade da corda lisa?** Dica: é um cosseno que você conhece de cor. No próximo vídeo a gente junta tudo o que viu sobre ondas em corda em exercícios, do mais direto até os que exigem pensar.
[happy] Se essa ideia da crista fugindo do trem te pegou, se inscreve e segue a sequência de ondas mecânicas. Até a próxima.

---

## (c) Matemática linha a linha

Todas conferidas em `verificacao/verifica_24t5.py` (74/74). Números da tela arredondados na última casa mostrada.

**C1. Bancada (A1, B1-1).** μ = m/a = 0,20 kg / 0,10 m = 2,0 kg/m. v = √(F_T/μ) = √(2,0/2,0) = 1,0 m/s. m a = 0,20 · 0,10 = 0,020 kg·m; ω₀ = √(F_T/(m a)) = √(2,0/0,020) = √100 = 10 rad/s.

**C2. Força na conta j (B1-1; Moysés 4.6.27–4.6.30).** Inclinações pequenas: sen θ ≈ tg θ (erro 1,9 % com inclinação 0,20; 1,2 % com 0,157), tensão ≈ F_T constante em módulo. Fio da direita: F_T (y_{j+1} − y_j)/a; fio da esquerda: −F_T (y_j − y_{j−1})/a. Soma: F_y = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}). Newton: m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}).

**C3. Tentativa de onda (B1-2).** y_j = A cos(k x_j − ωt), x_j = ja. y_{j±1} = A cos(kx_j ± ka − ωt). Com P = kx_j − ωt e Q = ka: cos(P + Q) + cos(P − Q) = 2 cos P cos Q ⇒ y_{j+1} + y_{j−1} = 2 cos(ka) y_j. ÿ_j = −ω² y_j. Substituindo: −m ω² y_j = (F_T/a)(2 cos ka − 2) y_j. Cancela y_j: ω² = (2F_T/(m a))(1 − cos ka). Arco metade: 1 − cos ka = 2 sen²(ka/2) ⇒ ω² = (4F_T/(m a)) sen²(ka/2) = 4ω₀² sen²(ka/2) ⇒ **ω = 2ω₀ sen(ka/2)** (0 ≤ k ≤ π/a).

**C4. Teto e limite contínuo (B1-3).** Teto: sen = 1 ⇒ ka/2 = π/2 ⇒ k = π/a = 31,4 rad/m; ω_máx = 2ω₀ = 20 rad/s; f_máx = 20/2π = 3,18 Hz; λ_mín = 2π/k = 2a = 0,20 m (cos(ka) = −1: vizinhas em oposição). Limite ka ≪ 1: sen(ka/2) ≈ ka/2 (próximo termo −(ka)³/48) ⇒ ω ≈ ω₀ a k; ω₀ a = √(F_T/(m a))·a = √(F_T a/m) = √(F_T/μ) = v (porque m/a = μ) = 10 · 0,10 = 1,0 m/s.

**C5. Velocidade de fase (B1-4).** v_φ = ω/k = 2ω₀ sen(ka/2)/k = v · sen(ka/2)/(ka/2).
| λ (m) | k = 2π/λ (rad/m) | ka/2 | ω (rad/s) | f (Hz) | v_φ (m/s) | v_g (m/s) |
|---|---|---|---|---|---|---|
| 2,0 | 3,14 | π/20 | 3,13 | 0,50 | 0,996 | 0,988 |
| 1,0 | 6,28 | π/10 | 6,18 | 0,98 | 0,984 | 0,951 |
| 0,40 | 15,7 | π/4 | 14,1 | 2,25 | 0,900 | 0,707 |
| 0,30 | 20,9 | π/3 | 17,3 | 2,76 | 0,827 | 0,500 |
| 0,25 | 25,1 | 2π/5 | 19,0 | 3,03 | 0,757 | 0,309 |
| 0,20 | 31,4 | π/2 | 20,0 | 3,18 | 0,637 | 0 |
λ = 0,40 m em detalhe: k = 2π/0,40 = 15,7 rad/m; ka/2 = 15,7 · 0,10/2 = 0,785 = π/4; ω = 20 sen(π/4) = 20 · √2/2 = 14,1 rad/s; v_φ = 14,1/15,7 = 0,90 m/s (exato 2√2/π). λ = 0,25 m (3º exemplo do B1-4, v2): ω = 20 sen 72° = 19,0 rad/s; v_φ = 19,0/25,1 ≈ 0,76 m/s. λ = 0,20 m: a razão ω/k dá 20/31,4 = 0,64 m/s (2/π), mas nas contas a onda é parada: y_j = A cos(πj − ωt) = A(−1)^j cos ωt (±π/a são o mesmo estado); por isso o B1-4 não a usa como exemplo que anda.

**C6. Soma de duas ondas (B2-1; Moysés 5.5.11–5.5.15).** P = k₁x − ω₁t, Q = k₂x − ω₂t. cos P + cos Q = 2 cos((P − Q)/2) cos((P + Q)/2). (P − Q)/2 = (Δk/2)x − (Δω/2)t, com Δk = k₁ − k₂, Δω = ω₁ − ω₂; (P + Q)/2 = k̄x − ω̄t, com k̄ = (k₁ + k₂)/2, ω̄ = (ω₁ + ω₂)/2. ⇒ y = 2A cos((Δk/2)x − (Δω/2)t) · cos(k̄x − ω̄t).

**C7. As duas velocidades (B2-2; Moysés 5.5.16–5.5.17).** Crista: d(k̄x − ω̄t)/dt = 0 ⇒ k̄ dx/dt = ω̄ ⇒ v_φ = ω̄/k̄. Envoltória: d((Δk/2)x − (Δω/2)t)/dt = 0 ⇒ v_g = Δω/Δk → dω/dk (calculada em k̄). Exemplo: λ₁ = 0,38 m ⇒ k₁ = 16,53 rad/m, ω₁ = 20 sen(0,8267) = 14,71 rad/s; λ₂ = 0,42 m ⇒ k₂ = 14,96 rad/m, ω₂ = 13,60 rad/s; Δω/Δk = 1,11/1,57 = 0,71 m/s. Distância entre dois "nós" da envoltória = 2π/Δk = 4,0 m (em t = 0, em fase no centro e em oposição a 2,0 m dali).

**C8. Secante × tangente e corda lisa (B2-3; Moysés 5.5.18–5.5.19).** ω = vk ⇒ ω/k = v e dω/dk = v ⇒ v_φ = v_g = v.

**C9. Velocidade de grupo da cadeia (B3-1).** dω/dk = 2ω₀ · cos(ka/2) · (a/2) = ω₀ a cos(ka/2) = v cos(ka/2). λ = 0,40 m: cos(π/4) = √2/2 (triângulo de 45° no desenho) ⇒ v_g = 1,0 · 0,707 = 0,71 m/s. Conferência pela forma do Moysés (5.5.21): v_φ + k dv_φ/dk = dω/dk (sympy). Razão v_g/v_φ = π/4 = 0,785. Crista dentro do grupo: 0,90 − 0,71 = 0,19 m/s.

**C10. Borda e acima do teto (B3-3).** λ = 2a: ka/2 = π/2 ⇒ v_g = v cos(π/2) = 0; y_j = A(−1)^j cos ωt: onda parada (a razão ω/k = 0,64 m/s não é velocidade de nenhuma crista). Acima do teto (4,0 Hz ⇒ ω = 25,1 rad/s): a equação da cadeia pede cos(ka) = 1 − ω²/(2ω₀²) = 1 − 631,7/200 = −2,16 < −1, sem k real; a solução é y_j ∝ (−1)^j e^{−κaj} cos ωt com cosh(κa) = ω²/(2ω₀²) − 1 = 2,16 ⇒ κa = 1,40 ⇒ cada conta tem 0,25 da anterior, com sinal trocado (conferido substituindo na equação). **Na tela só o fenômeno e o "um quarto"; a conta do cosh fica fora (decisão 7).**

**C11. Água profunda (B5; Moysés Problema 5 do cap. 5).** v_φ = √(gλ/2π) (dada). λ = 2π/k ⇒ gλ/2π = g/k ⇒ v_φ = √(g/k). ω = k v_φ = k√(g/k) = √(k²g/k) = √(gk). v_g = dω/dk = (1/2)(gk)^{−1/2} · g = g/(2√(gk)) = ½√(g/k) = ½ v_φ. λ = 1,0 m: v_φ = √(9,8 · 1,0/6,28) = √1,56 = 1,25 m/s; v_g = 0,62 m/s; k = 6,28 rad/m, ω = √(9,8 · 6,28) = 7,85 rad/s, T = 0,80 s. λ = 4,0 m: v_φ = 2,50 m/s (4× o comprimento, 2× a velocidade).

**C12. Desafio do CTA (S2).** v_g = v/2 ⇔ cos(ka/2) = 1/2 ⇔ ka/2 = π/3 ⇔ k = 2π/(3a) ⇔ λ = 3a. Com a = 5,0 cm: **λ = 15 cm** (resposta no comentário fixado, não no vídeo).

**C13. Simulação (o que a tela anima).** Evolução exata pelos modos de uma cadeia periódica longa (1.200 contas): pacote gaussiano só com k > 0, ψ = A e^{−(x−x₀)²/2σ²} e^{ik₀x}, y = Re ψ, cada componente com e^{−iω(k)t}. Conferido: centro da energia anda a 0,698 m/s (v_g = 0,707; diferença de 1,3 % pela largura do espectro), crista a 0,897 m/s (v_φ = 0,900), largura da energia 0,36 → 0,47 m em 6,0 s (σ = 0,50 m), ω''(k₀) = −0,0354 m²/s, energia total conservada. **O ponto ciano segue o máximo calculado da envoltória (|ψ|), não x₀ + v_g t**, para casar com o desenho. **v2:** ω(k) sem sign(k) (o sign criava um salto de +20 para −20 rad/s em k = ±π/a e partia o ziguezague do B3-3 em dois; o centro derivava ±1,1 m); agora o ziguezague fica parado (deriva 0,0 mm em 6 s) e a envoltória só alarga (0,42 → 0,55 m). Fila de trens (H1, B3-2, B4-1, B5): superposição exata de pacotes a cada D = 6,5 m (um trem a cada 9,2 s na cadeia), sempre 1 ou 2 trens no palco, nunca misturados. B4-2: em 8,0 s o trem da cadeia fica 4,6× mais largo; o da corda lisa, 1,00×.

---

## (d) Cobertura dos livros, seção a seção

| Seção | O que tem | Onde entra / por que fica fora |
|---|---|---|
| Moysés §5.5(c) p. 111 (5.5.11)–(5.5.15), Fig. 5.18 | duas ondas, médias e diferenças, envoltória × portadora, "grupo de ondas", pontos F e G | **B2-1** (conta inteira) e **B2-2** (os dois marcadores = F âmbar e G ciano) |
| Moysés §5.5(c) p. 111–112 (5.5.16)–(5.5.17) | v_φ = ω̄/k̄, v_g = Δω/Δk = dω/dk "calculada em k = k̄" | **B2-2**, com o exemplo numérico na cadeia |
| Moysés (5.5.18)–(5.5.19) | corda homogênea: v_φ = v_g = v | **B2-3** (secante = tangente na reta), **S1** |
| Moysés (5.5.20)–(5.5.21) | ω = k v_φ(k), v_g = v_φ + k dv_φ/dk, "há dispersão", luz vermelha × violeta | B1-4 (definição de dispersão; prisma), B3-1 (a forma do Moysés é usada só na verificação; a tela deriva ω(k) direto, que é mais curto) |
| Moysés p. 112, parágrafo final | ondinhas nascem atrás e somem na frente (água, v_g = ½v_φ); v_g = velocidade da energia | **H1**, **B3-2**, **B5-2** (nascer/sumir); **B4-1** (energia, mostrada na simulação) |
| Moysés Problema 5 do cap. 5 (p. 120) | água profunda v_φ = √(gλ/2π) ⇒ v_g = ½v_φ | **B5-1** (resolvido linha a linha) e B5-2 (números) |
| Moysés §4.6 p. 92–94 (oscilações transversais, ω₀² = T₀/ma) | força na conta com tensão, ângulos pequenos | **B1-1** (com fio leve; F_T no lugar de T₀) |
| Moysés §5.7 p. 114–115 (Lagrange, corda = limite de N osciladores) | o limite N → ∞ | **B1-3** (λ ≫ a: a cadeia vira a corda lisa); o nome Lagrange fica fora da fala (o vídeo já tem muita coisa) |
| Moysés Problema 4 (afinação por batimento) | batimento no tempo | fora: batimento no tempo é do módulo de superposição |
| Sears §15.2 (p. 115–117) | "todas as frequências com a mesma velocidade… neste capítulo, somente ondas desse tipo"; prisma e arco-íris como prévia | **R1** (o cartão do ensino médio diz exatamente isso) e **B1-4** (prisma/arco-íris) |
| Sears §15.3 (p. 118–124) | dx/dt = ω/k, "velocidade de fase" | **A1** (retomada da velocidade de fase) |
| Sears (resto do cap. 15 e cap. 16) | sem dispersão nem velocidade de grupo em ondas mecânicas; batimentos §16.7 no tempo | fora (o Sears não tem a matéria; por isso este vídeo é um "complemento" no Atlas) |
| Feynman §48-4 | soma de duas ondas que andam, v_g = dω/dk "que coisa misteriosa", viajar numa crista, raios X com v_φ > c e v_g < c | **B2-2** (a imagem de seguir a crista), **B3-2** (referencial do grupo), **B4-1** (raio X) |
| Feynman §48-5 | pacote de uma partícula quântica, v_g = velocidade da partícula | só uma frase no **S1** (ponte), sem conta |
| Feynman §51-4 | água: ondas longas mais rápidas, lancha longe, v_g = ½v_φ, cristas que somem, rastro do barco, capilares v_g = 3/2 v_φ | **B5-2** (pedra e lancha); fora: rastro do barco (ângulo de Kelvin, exige geometria nova) e ondas capilares (segunda relação de dispersão, uma ideia a mais) |

O que **não** está nos livros e foi feito aqui (conferido no sympy e na simulação): a relação de dispersão da cadeia infinita com trem andando (o Moysés só tem a cadeia finita com pontas presas), a velocidade de grupo v cos(ka/2), o grupo parado no ziguezague, o perfil evanescente acima do teto, a energia por conta seguindo o grupo e o espalhamento do trem. Referência externa clássica, só para o Kaio: A. P. French, *Vibrations and Waves*, cap. 7 (dispersão, cadeia com contas) e Crawford, *Waves* (Berkeley vol. 3), cap. 6.

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

- **EP. 14 pulsos (yt_0086):** pulso, y = f(x ∓ vt), v pelo impulso, v_y = −v ∂y/∂x. Aqui só a frase "a forma desliza sem deformar" na corda lisa do B4-2.
- **EP. 15 equação de onda (yt_0087):** senoide, λ, k, ω, fase, **velocidade de fase** (já nomeada lá), equação de onda deduzida no Δx → 0. Aqui: só retomada (A1) e a observação de que a cadeia é "a mesma conta sem o limite".
- **EP. 16 energia e potência (yt_0088, outra thread):** densidade de energia, potência média P = ½ μ v ω² A², intensidade. Aqui a energia aparece **só como barras por conta**, para mostrar onde ela está; nenhuma fórmula de potência, nenhum número de energia na tela.
- **EP. 17 reflexão, transmissão e 2D (yt_0089, outra thread):** junção de cordas, frentes de onda, 1/r², cuba. Aqui a corda nunca reflete (sai pela borda); a pedra no lago do B5-2 é um esquema visto de cima, sem 1/r nem amplitude.
- **Módulo de superposição e estacionárias:** batimento no tempo (afinação), interferência com fase, estacionárias. Aqui a soma de duas ondas aparece só como ferramenta para o grupo, com uma frase ("é a mesma conta do batimento do som").
- **Ficam fora do vídeo (decisão de escopo, com o porquê):** pacote gaussiano **como conta** (aparece só como desenho; a conta é a das duas ondas do Moysés, mais curta e suficiente); relação ω(k) geral de ondas na água ω² = gk tanh(kh) e o tsunami (exigiria a profundidade e um segundo limite); ondas capilares (v_g > v_φ, segunda relação de dispersão); rastro de Kelvin do barco; dispersão anômala; prova geral de que a energia anda com v_g (o vídeo mostra na simulação, como o Moysés, que diz "pode-se mostrar"); conta do perfil evanescente (cosh); velocidade de partícula na mecânica quântica (só citada).
- **EP. 19 integrador (yt_0091):** recebe o desafio do S2 (λ = 3a) como exercício resolvido, se o Kaio quiser, e o Problema 5 do Moysés com λ diferente.

---

## (f) Duração e decisões

**Duração (v2).** Fala com **3.243 palavras** (contagem unificada do `fonte/conta_fala.py` e do `gera_v2.py`: palavra hifenizada conta 1, sem as tags) ⇒ 3.243 ÷ 3 ≈ **1.081 s ≈ 18:01**, mais ~25 s de respiro ⇒ **≈ 18:25**. **79 gatilhos**, todos os intervalos dentro de 40 s (lista em `fisica2_24t5_gatilhos_v2.md`). A v1 tinha 3.132 palavras; a fala subiu 3,5 % (hipóteses no B1-1, onda parada no B3-3, contorno no B4-1), nenhuma âncora encurtou.

**Decisões que dependem do Kaio (com recomendação; a proposta, os alvos e o handoff seguem a recomendada):**
1. **Numeração** `FÍSICA II · EP. 18 · yt_0090` e o título `DISPERSÃO E VELOCIDADE DE GRUPO` (sem "Complemento:" na tela; a palavra fica só no Atlas). Recomendo assim.
2. **Meio dispersivo = a corda de contas de verdade** (massa nas contas, a = 0,10 m, m = 0,20 kg) como meio principal deduzido, e a água profunda como exemplo resolvido. Alternativa: só a água (mais famosa, mas sem dedução na tela). Recomendo a cadeia.
3. **Onda-vitrine λ = 0,40 m** (v_φ 0,90, v_g 0,71, ângulo de 45°). Alternativa: λ = 0,30 m (v_g = 0,50, "metade", mais redondo, mas só três contas por comprimento de onda, o desenho fica serrilhado). Recomendo 0,40 m e guardar o 0,30 m (λ = 3a) para o desafio do S2.
4. **Marcadores**: ponto âmbar = crista (fase), ponto ciano = grupo (energia); v_φ e v_g escritos em violeta (são velocidades). Recomendo.
5. **Sem Three.js** (cascata de fotos no Manim no B2-2, como o EP. 15 v3). Alternativa: a superfície y(x,t) do pacote em Three.js, que estava na reserva do padrão. Recomendo sem 3D.
6. **Gaussiana só como desenho**, conta pelas duas ondas do Moysés. Recomendo.
7. **Acima do teto (B3-3) só o fenômeno e o "um quarto por conta"**, sem a conta do cosh. Recomendo (é extensão de uma extensão).
8. **Comparações com o Eletromagnetismo = 3** (prisma/arco-íris, raio X v_φ > c, fibra) + ponte no S1. Dentro do limite de 5. Recomendo manter as três.
9. **Ensino médio = 2** (cartão R1 com ✗ no B1-4, e "novidade da faculdade"). Recomendo.
10. **Ponte quântica no S1** (uma frase, sem conta). Pode cortar se achar que é demais.
11. **CTA**: "No próximo vídeo" + cartão `EXERCÍCIOS DO MÓDULO` + desafio λ = 3a (resposta 15 cm no comentário fixado). Recomendo.

---

## Mudanças da v2 (refino externo de 2026-12-05, filtrado frase a frase)

**Entrou (achados corretos, conferidos):**
1. **Ziguezague (B3-3) e motor.** Confirmado: no `cadeia_modos.py` v1 o `sign(k)` em ω(k) criava um salto de +20 para −20 rad/s em k = ±π/a; o trem do ziguezague se partia em dois e o centro derivava ±1,1 m (o alvo 14 já mostrava). v2 usa ω(k) ≥ 0: centro parado (0,0 mm em 6 s), envoltória só alarga. E a física: em k = π/a, y_j = A(−1)^j cos ωt é **onda parada**; a fala e a tela do B3-3 deixaram de dizer que as cristas "parecem andar" e o ponto âmbar saiu dessa cena.
2. **B1-4.4:** o 3º exemplo que anda passou a ser **λ = 0,25 m (v_φ ≈ 0,76 m/s)**; o 0,20 m não tem crista que ande (fica para o B3-3). O 0,30 m continua reservado ao desafio do CTA.
3. **Trem sempre na tela:** H1, B3-2, B4-1, B5-1, B5-2 com a mão mandando trens iguais em fila (`Fila`, superposição exata); B4-2 em ciclo de 10 s; pedra do B5-2 em loop contínuo.
4. **Retícula:** todos os painéis em cruzamentos inteiros ((−7; −3), (4; −3)), marcas acima de y = −3,6, painel do B2-3 sem invadir a coluna, mini-cartão com topo em −2,35 e texto ≥ 14 px.
5. **"Quatro contas por crista" → "por comprimento de onda"** (gancho, B1-4 e legenda do alvo 06).
6. **Handoff × alvos alinhados:** par emoldurado só no B3-1; moldura de cima no B1-3/B1-4; degraus do B1-2 completos no alvo; soma sai quando entra a cascata; triangulinhos no B2-3; linha B4-1.3 com lugar; corda lisa do B4-2 com marcadores GEO e amplitude real 5 cm desenhada 8×; B1-4 com senoide infinita e linha tracejada branca.
7. **Quadros:** colisões e rótulos de 05, 07, 09 (em fase em 0,5 m e oposição em 2,5 m, dentro do palco), 10 (as retas abrem em V do mesmo ponto), 11, 12, 13, 18 (sem serrilhado de borda; anéis morrendo no anel ciano), 19; folha de contato sem recursão.
8. **Fala:** "MHS" por extenso; "v" e boa parte dos "k" soltos trocados pelo nome; hipóteses ditas no B1-1; "secante" dita no B2-3; contorno médio explicado no B4-1; cores faladas "azul-claro" e "magenta"; "≈" nas divisões arredondadas; B4-1.3 virou `v_φ PODE PASSAR DE c; O SINAL NÃO` (fisicamente mais seguro: v_g pode passar de c em dispersão anômala; o sinal não); repetição de "trinta e oito e quarenta e dois" tirada do B2-2.4; tags mais variadas ([excited] 3, [short pause] 5, [calm, satisfied] 2).
9. **Scripts:** `or True` tirado da análise dimensional; contagem de palavras unificada (3.243 nos dois); palco deduplicado no `conta_fala.py`.

**Ficou de fora:**
- **[thoughtful, emphatic]:** tag combinada; o projeto usa uma tag por trecho, sem combinações (no EP. 12 ela saiu inválida). Ênfase vem do [short pause] antes dos resultados e do [excited].
- **Trocar todos os "k":** sobram três "ômega sobre k", que é o nome da fórmula e soa natural; o resto virou "o número de onda".
- **Prompt de refino no zip:** ele já foi usado (é este refino); não vai no zip v2.

