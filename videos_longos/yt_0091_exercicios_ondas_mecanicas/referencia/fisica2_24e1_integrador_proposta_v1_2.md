# Proposta v1.2 · Física II 2.4-E1 · Exercícios do módulo: ondas mecânicas em cordas e em 2D

> **v1.2 (2026-12-06, refino externo filtrado):** a fala (§(b)) incorpora 52 das 58 trocas do refino do Gemini; filtro em `fisica2_24e1_refino_filtro_v2.md`. Gatilhos continuam 154. Nada de matemática mudou (144/144).
>
> **v1.1 (2026-12-06):** por pedido do Kaio ("pode incluir exercícios de dispersão e onda estacionária, até uns 45 min" e "o importante é cobrir todos os assuntos aprendidos") entram **três blocos novos**: E11 (ondas estacionárias: Sears 15.58, Moysés P8, Sears 15.66), E12 (piano e afinação: Sears 15.40, Moysés P4b) e E13 (dispersão: desafio λ = 3a do vídeo de dispersão e a ondulação no mar). A **matriz tópico × exercício** logo abaixo mostra que todos os assuntos do módulo têm pelo menos um exercício. A v1 (10 exercícios, ≈ 28 min) continua na pasta.
**yt_0091 · FÍSICA II · EP. 19** (provisórios, da tabela `pautas/fisica2_padrao/numeracao_2.1_a_2.6.md`; irmãos do módulo: 2.4-T1 = yt_0086 · EP. 14 pulsos, 2.4-T2 = yt_0087 · EP. 15 equação de onda, 2.4-T3 = yt_0088 · EP. 16 energia, 2.4-T4 = yt_0089 · EP. 17 reflexão e 2D, 2.4-T5 = yt_0090 · EP. 18 dispersão) · Atlas F2-2.4-E1 · exercícios integradores · ≈ 34 min de fala bruta, ≈ 38 a 41 min depois do refino (limite do Kaio: ~45 min) · 2026-12-06

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28): fundo 43 "fio de luz" parado, paleta §2, retícula 1 u = 120 px com origem no centro, coluna em x = +0,6 u, nada abaixo de y = −3,6 u, toda origem de gráfico num cruzamento inteiro, gráfico nasce com o tempo, palco novo no 1º gatilho de cada âncora, tela parada ≤ 25 %. Molde de forma: os integradores 2.1, 2.2 e 2.3 (`pautas/fisica2_21e1/`, `fisica2_22e1/`, `fisica2_23e1/`) com as decisões do Kaio já valendo: **sem selos de nível**, dois aquecimentos e depois a escada só sobe; esquema à esquerda, álgebra à direita; cada exercício fecha com um ✓ de conferência; livros só na descrição do YouTube; Sears = base, Moysés = os mais difíceis.

**Pedidos permanentes do Kaio aplicados aqui:** conta inteira na tela, voz conversa; sucinto e objetivo; ensino médio só quando for legal, sem disputa, no máximo ~5 (aqui **2**); comparações com o Eletromagnetismo no máximo 5 (aqui **2**); nenhuma numeração interna na tela nem na fala; vídeos anteriores do módulo **podem** ser citados pelo título; "No próximo vídeo" e o cartão PRÓXIMO VÍDEO ficam (série numerada).

Base (conferida nos PDFs de `docs\livros` em 2026-12-06; Moysés escaneado, página do PDF = página do livro + 9; Sears 14ª ed., página do PDF = página do livro + 19):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., Problemas do cap. 5** (p. 120–121, respostas p. 299): **P1** (corda de 20 m), **P2(b)** (a mesma corda amarrada num poste, forma em t = 2,6 s), **P4(a)** (Δv/v = ½ ΔT/T), **P9** (corda fixa–livre, pulso triangular volta em 4l/v), **P4(b)** (afinação por batimento) e **P8** (modos da corda fixa–livre); e **Problemas do cap. 6** (p. 152–153): **P9** (duas fontes sonoras de 20 kHz, mínimos e máximos, razão de intensidades). Os P11 e P12 (junção de cordas) foram resolvidos no vídeo de reflexão e transmissão, e o P5 (água profunda, λ = 1 m) no de dispersão: ficam de fora; da água funda entra só uma variante nova (a ondulação de 100 m, E13-2).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 15** (p. 145–152): **15.8**, **15.9**, **15.3**, **15.12**, **15.17**, **15.20** (+ Q15.12), **15.51**, **15.22**, **15.63**, **15.52**, **15.26**, e agora **15.58**, **15.66** e **15.40** (ondas estacionárias e corda de piano). Os demais de estacionárias (15.36–15.47, 15.54–15.57…) são do módulo seguinte.
- **Schroeder** (*An Introduction to Thermal Physics*): o relay o lista para "a parte térmica", mas o módulo 2.4 não tem parte térmica; **não é usado** (decisão 9).
- Único dado externo: a profundidade do oceano (≈ 5 km) como ✓ de plausibilidade do tsunami; está marcado e pode sair (decisão 5).

Pacote desta etapa: este arquivo; `verificacao/verifica_24e1.py` + `saida.txt` (sympy, numpy, scipy: equações de onda substituídas, simulação numérica da corda pesada, imagens da corda fixa e fixa–livre, raízes exatas da interferência), **144/144 OK**; `fonte/conta_fala.py` + `contagem.txt` (palavras, gatilhos e intervalos).

---

## (a) Ideia única e gancho

**Ideia única.** *Numa corda, o meio decide a velocidade e a fonte decide a frequência; todo o resto sai dessas duas frases:* v = √(F_T/μ), v = λf, y = A cos(kx − ωt + φ), P̄ = ½ μ v ω² A², a emenda que reflete e transmite, e a mesma ideia de frente de onda na água e no ar. Os treze exercícios sobem de ler uma função de onda até duas fontes interferindo, passando pelas ondas estacionárias e pela dispersão, e em cada um a receita é a mesma: desenhar e ler quem é meio e quem é fonte, escolher a ferramenta, fazer a conta inteira e conferir.

**Gancho (objeto que gera a equação).** O desafio que o vídeo de pulsos deixou no ar: *uma corda longa pendurada pelo teto, um pulso mandado da ponta de baixo para cima. A velocidade da onda muda quando ela sobe?* No palco, uma corda de 6,0 m pendurada; o pulso sobe marcando o tempo a cada metro (0,64 s, 0,90 s, 1,11 s, 1,28 s, 1,43 s, 1,56 s) e os intervalos **encolhem**; ao lado, o gráfico da posição do pulso × tempo nasce com ele e é uma parábola. **`A ONDA ACELERA SOZINHA NUMA CORDA PENDURADA?`** Resposta paga no exercício 5: a tensão cresce para cima (cada pedaço segura o que está embaixo), v = √(g s) e o pulso sobe com **aceleração constante g/2**; o tempo total vale 2√(L/g) = 1,56 s.

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Escada | **Evolução de dificuldade sem rótulo.** Dois aquecimentos (E1 ler a função de onda e testar a equação; E2 o tsunami e a velocidade da partícula) e depois cada exercício mais difícil: a corda de 20 m (Moysés P1), o fio de aço pelo pulso e a sensibilidade (Sears 15.17 + Moysés P4a), a corda pesada que acelera o pulso (Sears 15.20 + Q15.12, paga o gancho), três fios em série (Sears 15.51), o pulso e as paredes (Moysés P2b + P9), potência (Sears 15.22 + 15.63), a formiga sem peso (Sears 15.52) e a cuba com duas fontes (cuba, Moysés cap. 6 P9, Sears 15.26). O A1 diz uma vez que cada exercício é um pouco mais difícil |
| Receita (H2) | cartão com quatro passos: ① `LEIA: QUEM É O MEIO, QUEM É A FONTE` ② `ESCOLHA A FERRAMENTA` ③ `FAÇA A CONTA INTEIRA` ④ `CONFERE: UNIDADE, CASO-LIMITE, kA ≪ 1`. Frase-guia na faixa: `O MEIO MANDA NA VELOCIDADE · A FONTE MANDA NA FREQUÊNCIA`. O ✓ turquesa fecha cada exercício no passo ④; o S1 mostra onde cada pergunta trabalhou |
| Ferramentas (H2) | o cartão da receita traz as cinco do módulo, uma por linha: `v = √(F_T/μ)` · `v = λf = ω/k` · `y = A cos(kx − ωt + φ)` · `∂²y/∂t² = v² ∂²y/∂x²` · `P̄ = ½ μ v ω² A²` (e a emenda: `ρ`, `τ` só no E6). Aparecem uma por gatilho, na ordem em que o vídeo as usa |
| Notação | deslocamento `y(x, t)`; tensão `F_T`; densidade linear `μ`; velocidade da onda `v`; velocidade da partícula `v_y = ∂y/∂t` (o ponto: `ẏ`, como no módulo de acopladas); `λ`, `k = 2π/λ`, `f`, `T = 1/f`, `ω = 2πf`, fase `φ` (âmbar); potência média `P̄` e intensidade `I` (ciano); distância à fonte `r`, diferença de caminho `Δr` (GEO). Na corda pendurada: `s` = altura medida a partir da ponta de baixo. Os nomes `ρ` e `τ` (coeficientes de reflexão e de transmissão da amplitude) só na fala como "o coeficiente de reflexão" e "o coeficiente de transmissão" |
| Cores (padrão §2) | y, A, f(·) laranja `#D2823A`; v, v_y, ω, f, T violeta `#9C8CFF`; F_T, peso e setas de força azul `#5AA2FF`; μ e a massa rosa `#FF7EB6`; λ, k e raios lima `#B4F05A`; fase φ e ângulos âmbar `#FFC24D`; P̄, I e barras de potência ciano `#35D9FF`; g, s, r, d, Δr, L cinza GEO `#B8C4DA`; ρ, τ, números e operadores brancos `#F5F7FF`. Nas derivadas em x o y fica laranja e o resto branco |
| Fala | "ômega", "lâmbda", "téta" (não aparece), "pi"; "a tensão", "a densidade linear", "a velocidade da onda", "a velocidade da partícula", "o comprimento de onda", "o número de onda", "a frequência", "a amplitude", "a potência média"; nunca a letra solta; "a aceleração da gravidade" (nunca "gê" solto); ∂ = "derivada parcial"; "o coeficiente de reflexão/transmissão"; nenhuma menção a livro; vídeos anteriores só pelo título e só no H1 e no S1 |
| Layout (molde dos integradores) | Esquerda: esquema/palco (x de −7,2 a −0,4 u) e o **cartão DADOS** (painel `#0B2A36` a 85 %, borda GEO fina, x −7,2…−0,6, y −2,6…−3,5). Direita: coluna alinhada à esquerda em x = +0,6 u, linhas até x ≤ +7,6 u, em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: a coluna sobe e ficam as 3 últimas. Linha longa quebra em sublinha com o mesmo gatilho. **Cada âncora limpa a coluna.** Gráficos em painel quadrado com origem em cruzamento inteiro |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS`; linha 2 (branca): `EXERCÍCIO N · NOME`. Série pública: `FÍSICA II · EP. 19 · EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS` |
| ✓, ⚠ e moldura | ✓ turquesa `#2EE6D0` na linha que fecha o passo ④; ⚠ âmbar na armadilha (E8: `kA = 2,2`; E10: `o mínimo não é zero`); moldura turquesa fina só nos resultados finais |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação entre linhas com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta; nada na tela antes do gatilho |
| Corda (palco) | corda de contas brancas (raio 0,085 u, borda rosa, fio aço 2 px), **deitada na mesa vista de cima** nos exercícios de pulso (E3, E6, E7, E9) com 1 u = 1 m e deslocamento ampliado quando o dado for centímetro (legenda `AMPLIADO N×`), e **vista de lado, pendurada,** no H1 e no E5 (a gravidade é a figura). Movimento pela fórmula exata de cada exercício |
| Cuba (E10) | vista de cima no Manim: cristas laranja (traço 2,5 px), vales tracejados a 40 %, raios lima, normal GEO tracejada; escala do E10-1 1 u = 3,0 cm (λ₁ = 2 u); o E10-2 é esquema à escala 1 u = 0,40 m (d = 3,4 m ≈ 8,5 u cabe só no eixo x, com a legenda `ESCALA DE x AMPLIADA`: ver a âncora) |
| 3D | **Nenhuma cena Three.js com câmera.** Aparatos (corda pendurada, fio com o bloco, cuba) em **camada Three.js ortográfica por quadro**, como nos integradores anteriores; setas, rótulos, gráficos e contas são do Manim por cima |
| `solido_3d:` | `nenhum do arsenal Blender` (aparatos são primitivas simples em camada ortográfica) |
| Comparações (≤ 5) | **ensino médio: 2** (E1, "v = λf você já usa"; E10-1, a ideia de refração do ensino médio, em uma frase). **Eletromagnetismo: 2** (E6, a emenda como cabo de TV que não casa; E10-1, a luz entrando no vidro). Uma frase cada, sem disputa |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.p`), **Fala** (gatilhos em **negrito**, na ordem em que acontecem).

---
### H1 · a onda acelera sozinha numa corda pendurada?
**Tela:** abre direto, sem cabeçalho. Palco (camada ortográfica, vista de lado): corda de 6,0 m pendurada do teto em x = −4,5 (teto em y = 3,0; ponta livre em y = −3,0; 1 u = 1 m), fio aço com contas rosa. Do lado direito, painel de gráfico com origem em (1,0; −3,0): eixo t de 0 a 1,6 s (3,5 u/s) e eixo s de 0 a 6,0 m. No H.p1 um pulso laranja pequeno nasce na ponta de baixo e sobe; a cada metro uma marca GEO com o tempo (`0,64 s`, `0,90 s`, `1,11 s`, `1,28 s`, `1,43 s`, `1,56 s`) e o ponto (t, s) entra no gráfico, que nasce com o pulso. No topo (y = 3,05) a pergunta.
**Coluna (centrada em x = 0, uma linha por vez em y = −3,2):**
- H.1 `CORDA LIVRE DE 6,0 m · PULSO SOBE DA PONTA` [ensina]
- H.2 `A CADA METRO, O INTERVALO ENCOLHE` [ensina]
- H.3 `A ONDA ACELERA SOZINHA NUMA CORDA PENDURADA?` (a linha do topo se transforma) [ensina]

**Palco:** H.p1 ("um pulso") o pulso sai da ponta e sobe, marcando os metros; H.p2 ("a cada metro mais curto") os pontos do gráfico formam a parábola tracejada.
**Pareamento dos 3 negritos:** negrito 1 = H.p1 + H.1; negrito 2 = H.p2 + H.2; negrito 3 = H.3.

**Fala:**
[curious] Uma corda comprida, pendurada pelo teto, sem nada preso na ponta de baixo. **Dá um tapinha na ponta e manda um pulso para cima.** Você acompanha o pulso com um cronômetro, metro por metro.
[thoughtful] **O primeiro metro leva sessenta e quatro centésimos de segundo. O segundo metro, só vinte e seis. O terceiro, vinte.** Os intervalos vão encolhendo, e o gráfico da posição pelo tempo vira uma curva que entorta para cima. Se a onda subisse com velocidade constante, cada metro levaria o mesmo tempo, e esse gráfico seria uma linha reta.
[excited] **Então a pergunta é essa: a velocidade da onda muda quando ela sobe pela corda pendurada? Ela acelera sozinha?** Esse desafio ficou no ar no vídeo Pulsos e ondas progressivas, e a resposta sai no meio dos exercícios de hoje, com a conta inteira. Fica comigo até lá.

---

### A1 · bem-vindos e o roteiro
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 19` (pequeno, turquesa) sobre `EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS` (52 px) e `NESTE VÍDEO:` com treze etiquetas em duas fileiras (sete e seis) (Space Grotesk 22 px, borda GEO fina), na ordem: `LER A ONDA · O TSUNAMI · A CORDA DE 20 m · O FIO DE AÇO · A CORDA PENDURADA` / `TRÊS FIOS EM SÉRIE · AS PAREDES · A POTÊNCIA · A FORMIGA · A CUBA · OS MODOS` / `O PIANO · A DISPERSÃO`. A primeira fileira acende no A.2, a segunda no A.3. No A.4, embaixo, quatro faixas pequenas com os módulos da Física Dois (`MHS` · `AMORTECIDAS E FORÇADAS` · `ACOPLADAS` com ✓ turquesa, e `ONDAS MECÂNICAS` acendendo); à direita, uma seta GEO fina para uma etiqueta apagada `SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS`. Depois de ~3 s o cabeçalho encolhe para o canto.
**Coluna:** nenhuma (A.1–A.4 disparam os textos).

**Fala:**
[happy] Bem-vindos ao Parallax Lab, e a mais um episódio da nossa Física Dois. **Hoje é dia de exercício: o módulo de ondas mecânicas inteiro, resolvido do começo ao fim, com a conta inteira.**
[thoughtful] **A gente começa lendo uma função de onda e vendo o que é a velocidade de uma onda, comparada com a velocidade da água que sobe e desce. Depois vêm uma corda de vinte metros, um fio de aço medido pelo tempo de um pulso, e a corda pendurada daquele desafio.** **Em seguida, três fios emendados, um pulso que bate na parede, a potência que uma onda carrega, uma formiga que fica sem peso em cima de uma corda e a cuba de ondas, com duas fontes.** No fim, a corda presa nas duas pontas com seus modos, a corda de piano e a dispersão, que fecha o módulo. Cada exercício é um pouco mais difícil que o anterior: os dois primeiros são para aquecer.
[thoughtful] **Se você ainda não viu os vídeos do módulo, Pulsos e ondas progressivas, Equação de onda em cordas, Energia, potência e intensidade, Reflexão, transmissão e ondas em 2D e Dispersão e velocidade de grupo, vale assistir antes: aqui a gente usa tudo.** Pega papel e caneta, pausa antes de cada resolução para tentar sozinho, e bora.

---

### H2 · a receita e as cinco ferramentas
**Tela:** cartão opaco (painel `#0B2A36`, x −6,6…6,6, y −2,8…2,6). No alto, faixa em duas cores: `O MEIO MANDA NA VELOCIDADE` (violeta) · `A FONTE MANDA NA FREQUÊNCIA` (violeta-claro), com um desenho mínimo de uma mão balançando uma corda (a mão = fonte, a corda = meio). Embaixo, quatro linhas numeradas em círculos turquesa e, à direita de cada linha, as ferramentas que ela usa, aparecendo uma por gatilho:
① `LEIA: QUEM É O MEIO, QUEM É A FONTE`
② `ESCOLHA A FERRAMENTA` → `v = √(F_T/μ)` · `v = λf = ω/k` · `y = A cos(kx − ωt + φ)` · `∂²y/∂t² = v² ∂²y/∂x²` · `P̄ = ½ μ v ω² A²`
③ `FAÇA A CONTA INTEIRA`
④ `CONFERE: UNIDADE, CASO-LIMITE, kA ≪ 1`
**Coluna:** H2.0 (a faixa meio × fonte), H2.1 (passo ①), H2.2 (passo ②: as cinco ferramentas acendem), H2.3 (passos ③ e ④ juntos).

**Fala:**
[thoughtful] Antes do primeiro exercício, uma combinação. Toda onda numa corda tem dois personagens: o meio e a fonte. **O meio, a corda com a sua tensão e a sua densidade linear, decide a velocidade da onda. A fonte, a mão que balança, decide a frequência. E o comprimento de onda sai da conta: a velocidade dividida pela frequência.** Guarda essa frase, porque ela resolve metade dos problemas de hoje.
[thoughtful] Agora a receita. **Primeiro passo: lê o problema e separa quem é o meio e quem é a fonte.** **Segundo: escolhe a ferramenta. São cinco no módulo: a velocidade pela raiz da tensão sobre a densidade linear; a velocidade como comprimento de onda vezes frequência; a função de onda; a equação de onda; e a potência média.**
[thoughtful] **Terceiro: faz a conta inteira, sem pular degrau. E o quarto passo é conferir: a unidade, um caso-limite, e se a inclinação da corda é pequena, porque todas essas fórmulas só valem assim.** Todo exercício de hoje termina com esse tique.

---

### E1-1 · ler a função de onda
**Tela:** à esquerda, dois mini-gráficos com origem em cruzamento inteiro: `y(x)` em t = 0 (cosseno com o λ marcado em lima) e `y(t)` em x = 0 (com o T marcado em violeta). Cartão DADOS: `y(x, t) = 6,50 mm · cos 2π (x/28,0 cm − t/0,0360 s)`.
**Coluna:**
- E1-1.1 `FORMA PADRÃO:  y = A cos 2π (x/λ − t/T)` [ensina]
- E1-1.2 `A = 6,50 mm ;  λ = 28,0 cm = 0,280 m ;  T = 0,0360 s` [mecânica]
- E1-1.3 `f = 1/T = 1/0,0360 = 27,8 Hz` [mecânica]
- E1-1.4 `k = 2π/λ = 2π/0,280 = 22,4 rad/m ;  ω = 2π/T = 2π/0,0360 = 174,5 rad/s` [mecânica]
- E1-1.5 `v = λ f = 0,280 · 27,8 = 7,78 m/s  (= ω/k)` (moldura) [mecânica]
- E1-1.6 ✓ `x E t COM SINAIS OPOSTOS ⇒ A ONDA ANDA PARA +x` [ensina]

**Palco:** E1-1.p1 ("compara com a forma padrão") os rótulos A, λ e T voam da função para os dois gráficos; E1-1.p2 (junto com E1-1.6) uma crista do gráfico anda para a direita.

**Fala:**
[curious] Primeiro aquecimento: alguém te entrega uma função de onda e pede tudo sobre ela. A amplitude, o comprimento de onda, a frequência, a velocidade e o sentido. **O truque é pôr ao lado a forma padrão: a amplitude vezes o cosseno de dois pi, multiplicando a posição sobre o comprimento de onda menos o tempo sobre o período.** Cada pedaço da função casa com um pedaço da forma.
[thoughtful] **A amplitude é seis vírgula cinquenta milímetros, o comprimento de onda é vinte e oito centímetros, que dá zero vírgula vinte e oito metros, e o período é trinta e seis milésimos de segundo.** **A frequência é um sobre o período: vinte e sete vírgula oito hertz. O número de onda, dois pi sobre o comprimento de onda, dá vinte e dois vírgula quatro radianos por metro, e o ômega dá cento e setenta e quatro vírgula cinco.**
[thoughtful] **A velocidade da onda é o comprimento de onda vezes a frequência: sete vírgula setenta e oito metros por segundo.** [EM×SUP 1] Essa conta de vezes você já usa desde o ensino médio. E dá o mesmo valor que ômega sobre o número de onda.
[calm] **E o sentido? Olha o sinal dentro do cosseno: a posição e o tempo aparecem com sinais opostos. Isso é a assinatura de uma onda que anda para o sentido positivo.** Para acompanhar a mesma crista enquanto o tempo avança, a posição precisa aumentar junto. Se os sinais fossem iguais, ela andaria para trás.

---

### E1-2 · a função obedece à equação de onda?
**Tela:** Cartão DADOS: `QUAIS DESTAS SÃO ONDAS?  (a) cos(kx + ωt)  (b) sen(kx + ωt)  (c) cos kx + cos ωt`. À esquerda, uma pequena figura de uma curva com a inclinação ∂y/∂x destacada (tangente laranja/branca) e a curvatura.
**Coluna:**
- E1-2.1 `EQUAÇÃO DE ONDA:  ∂²y/∂t² = v² ∂²y/∂x²` [ensina]
- E1-2.2 `(a)  ∂²y/∂t² = −ω² y ;  ∂²y/∂x² = −k² y  ⇒  −ω² y = v² (−k²) y  ⇒  v = ω/k  ✓` [mecânica]
- E1-2.3 `(b)  mesmas contas com seno:  v = ω/k  ✓` [mecânica]
- E1-2.4 `(c)  ∂²y/∂t² = −ω² cos ωt ;  v² ∂²y/∂x² = −ω² cos kx` [mecânica]
- E1-2.5 `cos ωt ≠ cos kx  ⇒  NÃO É ONDA  ✗` (moldura âmbar) [ensina]
- E1-2.6 ✓ `NÚMEROS:  (ω/k)² = (174,5/22,4)² = 60,5 m²/s² = (7,78)²  ✓` [mecânica]

**Palco:** E1-2.p1 ("inclinação e curvatura") as tangentes aparecem na curva.

**Fala:**
[thoughtful] Segundo pedaço do aquecimento: uma onda de verdade precisa obedecer à equação de onda. **Ela diz que a aceleração de um pedacinho da corda, a derivada parcial segunda no tempo, é a velocidade ao quadrado vezes a curvatura, a derivada parcial segunda na posição.** Quanto mais dobrada a corda está num ponto, maior a força puxando esse trecho de volta. E derivada parcial é só isso: deriva numa variável e deixa a outra congelada.
[thoughtful] **Pega o primeiro caso, com posição e tempo juntos dentro do cosseno. Derivando duas vezes no tempo, a regra da cadeia derruba menos ômega ao quadrado multiplicando a própria função. Derivando duas vezes na posição, derruba menos o número de onda ao quadrado.** **Colocando na equação de onda, o sinal de menos e a própria função cancelam dos dois lados: sobra que a velocidade precisa ser ômega sobre o número de onda, e a igualdade fecha. Para o seno, a conta é igualzinha.**
[curious] **Agora o terceiro caso, que separa posição e tempo em dois cossenos somados. Derivando duas vezes no tempo, o termo da posição zera e sobra só o cosseno do tempo com menos ômega ao quadrado. Do lado da posição, quem zera é o termo do tempo, e multiplicando pela velocidade ao quadrado sobra o cosseno da posição.** **Mas uma função só do tempo nunca pode ser igual a uma função só da posição em todo ponto e em todo instante. Nenhuma velocidade salva essa igualdade: isso não é uma onda.**
[calm] **Conferindo com os números da função anterior: a razão entre ômega e o número de onda, elevada ao quadrado, dá sessenta vírgula cinco, que bate em cima com o quadrado da velocidade que a gente achou.** A função lida na tela cumpre a equação.

---

### E2-1 · o tsunami
**Tela:** vista de lado de uma onda de água muito longa no mar aberto (esquema, sem escala: crista, λ com chave `800 km`) e, embaixo, o desenho de uma boia em escala exagerada. Cartão DADOS: `λ = 800 km · T = 1,00 h`.
**Coluna:**
- E2-1.1 `f = 1/T = 1/(3 600 s)` [mecânica]
- E2-1.2 `v = λ/T = 800 km / 1,00 h = 800 km/h` [mecânica]
- E2-1.3 `v = 800 000 m / 3 600 s = 222 m/s` (moldura) [mecânica]
- E2-1.4 ✓ `(DADO EXTERNO)  v = √(g D) ⇒ D = v²/g = 222²/9,8 ≈ 5,0 km ≈ OCEANO` [ensina]

**Palco:** E2-1.p1 ("a crista anda") a crista caminha pela tela; a boia só sobe e desce.

**Fala:**
[curious] Segundo aquecimento: o tsunami de dois mil e quatro. Os satélites mediram oitocentos quilômetros de uma crista até a seguinte e um período de uma hora. Qual é a velocidade da onda? **É a mesma ideia de antes: o comprimento de onda dividido pelo período. Oitocentos quilômetros em uma hora são oitocentos quilômetros por hora, que dá duzentos e vinte e dois metros por segundo.**
[thoughtful] É velocidade de avião comercial em cruzeiro, literalmente. **Por isso o tsunami chega à costa tão depressa que quase ninguém consegue fugir se o aviso vem tarde.** E nota a diferença: uma hora entre cristas é o período, o ritmo com que a onda passa por um ponto fixo, e não o tempo de viagem até a praia.
[calm] **E dá para conferir: a velocidade de uma onda tão longa na água é a raiz da aceleração da gravidade vezes a profundidade. Invertendo, a profundidade dá uns cinco quilômetros, que é justamente o fundo do oceano.** Mesmo com cinco quilômetros de água, perto de oitocentos quilômetros de comprimento de onda o oceano inteiro se comporta como água rasa. Bate certinho com a realidade.

---

### E2-2 · a onda anda, a água só sobe e desce
**Tela:** mesmo palco do E2-1 com a boia ampliada; ao lado, o gráfico da inclinação. Cartão DADOS: `A = 1,0 m (MAR ABERTO) · MESMA ONDA`.
**Coluna:**
- E2-2.1 `y = A cos(kx − ωt)  ⇒  ẏ = ∂y/∂t = ω A sen(kx − ωt)` [ensina]
- E2-2.2 `ẏ_máx = ω A = (2π/3 600) · 1,0 = 1,75 mm/s` (moldura) [mecânica]
- E2-2.3 `ẏ_máx / v = ωA/(ω/k) = kA = 2π(1,0)/800 000 = 7,85·10⁻⁶` [mecânica]
- E2-2.4 `kA = INCLINAÇÃO MÁXIMA DA ONDA` [ensina]
- E2-2.5 ✓ `ẏ_máx = v  ⇔  A = λ/2π  (45°)` [ensina]

**Palco:** E2-2.p1 ("a boia") a boia sobe e desce devagar enquanto a crista passa; E2-2.p2 ("a inclinação") a tangente de maior inclinação aparece.

**Fala:**
[curious] Agora a velocidade da água. Para uma onda de um metro de amplitude, a que velocidade a água sobe e desce? **A velocidade da partícula é a derivada de y em relação ao tempo, o ponto em cima do y. O máximo dela é ômega vezes a amplitude: um metro vezes dois pi sobre três mil e seiscentos, quase dois milésimos de metro por segundo.**
[thoughtful] **Um vírgula setenta e cinco milímetros por segundo, contra duzentos e vinte e dois metros por segundo da onda.** A onda corre a oitocentos quilômetros por hora e a água mal se mexe — um navio em alto-mar nem sente o tsunami passar por baixo, porque sobe e desce um metro ao longo de uma hora inteira. Quem viaja é a forma, não a água.
[thoughtful] **Dividindo uma velocidade pela outra, o ômega cancela e sobra o número de onda vezes a amplitude: sete vírgula oitenta e cinco vezes dez elevado a menos seis, quase oito milionésimos.** **E esse produto do número de onda pela amplitude é justamente a inclinação máxima da onda.** A água só sobe rápido perto da velocidade da onda quando a crista é bem íngreme.
[calm] **No caso-limite, se a amplitude fosse o comprimento de onda sobre dois pi, as duas velocidades se igualariam, e a onda teria inclinação de quarenta e cinco graus.** É quando a tangente da inclinação chega em um. Guarda esse produto do número de onda pela amplitude: ele volta já já no exercício da potência.

---

### E3-1 · a corda de vinte metros: v, λ e a frequência
**Tela:** corda deitada na mesa, vista de cima, de x = −7,0 a −0,4 u (20 m representados em escala `1 u = 3 m`, legenda), com a mão na ponta esquerda (seta de movimento) e o poste à direita. Cartão DADOS: `L = 20 m · m = 2,0 kg · F_T = 10 N · A = 3,0 cm · f = 5,0 Hz · y(0, 0) = +1,5 cm`.
**Coluna:**
- E3-1.1 `μ = m/L = 2,0/20 = 0,10 kg/m` [mecânica]
- E3-1.2 `v = √(F_T/μ) = √(10/0,10) = √100 = 10 m/s` [mecânica]
- E3-1.3 `λ = v/f = 10/5,0 = 2,0 m` [mecânica]
- E3-1.4 `ω = 2πf = 10π rad/s ;  k = 2π/λ = π rad/m` [mecânica]
- E3-1.5 `y = A cos(ωt − kx + φ)` [ensina]

**Palco:** E3-1.p1 ("a mão balança") a mão balança e uma onda sai pela corda; E3-1.p2 ("a mesma conta") os rótulos μ, v e λ aparecem sobre a corda.

**Fala:**
[curious] Terceiro exercício, o primeiro de verdade. Uma corda de vinte metros, dois quilos, esticada com dez newtons. Alguém balança uma ponta com três centímetros de amplitude e cinco oscilações por segundo. Qual é a velocidade, o comprimento de onda, e a função de onda?
[thoughtful] **Primeiro a gente lê o meio, que é a corda: dividindo os dois quilos pelos vinte metros, a densidade linear dá um décimo de quilo por metro.** **Com a tensão e a densidade na mão, a velocidade sai da raiz da razão entre elas: dez metros por segundo redondos.** A fonte é a mão, mandando cinco oscilações por segundo.
[thoughtful] **O comprimento de onda sai dividindo essa velocidade pela frequência: dois metros entre uma crista e a próxima.** **Passando para a linguagem de radianos na tela, a frequência angular ômega fecha em dez pi radianos por segundo, e o número de onda em pi radianos por metro.** Falta só um dado para travar a expressão inteira: a fase inicial.
[curious] **A função tem a forma padrão: a amplitude vezes o cosseno de ômega vezes o tempo, menos o número de onda vezes a posição, mais a fase.** Vamos usar a pista do enunciado, de que no instante zero a ponta já começa um e meio centímetro acima do meio.

---

### E3-2 · a fase e a potência
**Tela:** o palco do E3-1 permanece; à esquerda um mini-gráfico y(t) em x = 0 com o ponto (0; 1,5 cm) e a tangente. Cartão DADOS: `(mesmos dados)`.
**Coluna:**
- E3-2.1 `y(0, 0) = A cos φ = 1,5 cm ⇒ cos φ = 1/2 ⇒ φ = ± π/3` [mecânica]
- E3-2.2 `ẏ(0, 0) = −A ω sen φ > 0 (SUBINDO) ⇒ sen φ < 0 ⇒ φ = −π/3` [ensina]
- E3-2.3 `y = 0,030 cos(10πt − πx − π/3)  (m)` (moldura; válida para x/v ≤ t ≤ 2,0 s) [mecânica]
- E3-2.4 `P̄ = ½ μ v ω² A² = ½ (0,10)(10)(10π)²(0,030)²` [mecânica]
- E3-2.5 `P̄ = 0,444 W` (moldura) [mecânica]
- E3-2.6 ✓ `kg/m · m/s · s⁻² · m² = kg·m²/s³ = W` [ensina]

**Palco:** E3-2.p1 ("subindo") a ponta é puxada para cima e o ponto do gráfico segue; E3-2.p2 ("a outra possibilidade") o gráfico tracejado de φ = +π/3 aparece e some.

**Fala:**
[thoughtful] **No instante zero a ponta está em um e meio centímetro: a amplitude vezes cosseno da fase dá um e meio, então o cosseno da fase é um meio, e a fase é mais ou menos pi sobre três.** Dois valores possíveis, e o enunciado, de propósito, não diz qual.
[curious] **Estar na metade da altura não basta, porque a ponta pode passar por ali subindo ou descendo: a velocidade dela é menos a amplitude vezes ômega vezes o seno da fase. Se está subindo, essa velocidade é positiva, o seno da fase tem que ser negativo, e a fase escolhida é menos pi sobre três.** Se estivesse descendo, seria o sinal oposto. Esse tipo de informação sobre o movimento inicial é exatamente o que a fase guarda.
[calm] **Com a fase fechada, a função de onda fica montada ali na tela, válida depois que a frente chega no ponto e antes de ela bater na outra extremidade.** Como a onda anda a dez metros por segundo, em dois segundos ela cobre os vinte metros da corda.
[thoughtful] **Agora a potência média que a mão entrega para a corda: juntamos a densidade linear, a velocidade da onda, o quadrado da frequência angular e o quadrado da amplitude, tudo com o fator meio na frente, como está montado na tela.** **Fechando a conta, dá zero vírgula quatrocentos e quarenta e quatro watts.** Quase meio watt sempre fluindo da mão para a corda. **E olha a conferência das unidades na tela: cada metro e segundo se cancela até sobrar quilograma metro quadrado por segundo ao cubo, que é exatamente o watt.**

---
### E4-1 · o fio de aço: a massa pelo tempo do pulso
**Tela:** vista de lado (camada ortográfica): fio de aço vertical de 3,80 m preso no teto (x = −5,0), bloco de 54,0 kg na ponta de baixo, um pulso pequeno subindo com um cronômetro `0,0492 s` ao lado. Cartão DADOS: `L = 3,80 m · M = 54,0 kg (BLOCO) · t = 0,0492 s (PULSO, DE BAIXO PARA CIMA) · ACHE: A MASSA DO FIO`.
**Coluna:**
- E4-1.1 `F_T = M g = 54,0 · 9,8 = 529 N` [mecânica]
- E4-1.2 `v = L/t = 3,80/0,0492 = 77,2 m/s` [mecânica]
- E4-1.3 `v = √(F_T/μ)  ⇒  μ = F_T/v² = 529/(77,2)² = 0,0887 kg/m` [mecânica]
- E4-1.4 `m_fio = μ L = 0,0887 · 3,80 = 0,337 kg` (moldura) [mecânica]
- E4-1.5 ✓ `MESMA CONTA DIRETA:  m = F_T t²/L² · L = F_T t²/L = 0,337 kg` [ensina]

**Palco:** E4-1.p1 ("o pulso sobe") o pulso sobe pelo fio e o cronômetro corre até 0,0492 s.

**Fala:**
[curious] Quarto exercício. Um fio de aço de três vírgula oitenta metros preso no teto, com um bloco de cinquenta e quatro quilos pendurado na ponta de baixo. Um pulso sobe pelo fio em quarenta e nove milésimos de segundo. Quanto pesa o fio?
[thoughtful] **A tensão no fio vem do peso do bloco pendurado: multiplicando os cinquenta e quatro quilos pela gravidade, a gente chega em quinhentos e vinte e nove newtons.** **Como o pulso percorre os três vírgula oitenta metros em menos de cinco centésimos de segundo, a velocidade dele passa de setenta e sete metros por segundo.**
[thoughtful] **Agora a gente inverte a receita do exercício anterior. Isolando a densidade linear na fórmula da velocidade, ela é a tensão dividida pela velocidade ao quadrado: oitenta e oito vírgula sete gramas por metro, quase oitenta e nove.** **Multiplicando pelo comprimento do fio, a massa fica em trezentos e trinta e sete gramas.**
[calm] **Conferindo por outro caminho: juntando tudo numa expressão só, a massa do fio é a tensão vezes o tempo ao quadrado, dividida pelo comprimento. Dá os mesmos trezentos e trinta e sete gramas.** É o princípio de medir a tensão de um cabo dando um toque e cronometrando o pulso, sem desmontar nada.

---

### E4-2 · quanto confiar? a sensibilidade
**Tela:** mantém o palco; no painel de DADOS aparecem as incertezas `ΔM = ±0,3 kg (0,5 %) · Δt = ±0,0005 s (1,0 %)`. À esquerda, uma pequena régua de incerteza.
**Coluna:**
- E4-2.1 `v = (F_T/μ)^½  ⇒  dv = ½ (F_T/μ)^(−½) · dF_T/μ` [mecânica]
- E4-2.2 `dv/v = ½ dF_T/F_T` (moldura) [ensina]
- E4-2.3 `m = F_T t²/L  ⇒  Δm/m = ΔF_T/F_T + 2 Δt/t` [mecânica]
- E4-2.4 `Δm/m = 0,5 % + 2 · 1,0 % = 2,5 %  ⇒  m = 0,337 ± 0,009 kg` [mecânica]
- E4-2.5 ✓ `PESO DO FIO: 0,337 · 9,8 = 3,3 N  (0,6 % DE F_T) < 2,5 %  ⇒  PODE IGNORAR` [ensina]

**Palco:** E4-2.p1 ("a incerteza") a barra de ±2,5 % aparece em volta do 0,337 kg; E4-2.p2 ("o peso do fio") uma setinha azul pequena mostra o peso do fio contra a seta grande do peso do bloco.

**Fala:**
[thoughtful] Falta saber quanto confiar nesse número. **Se a tensão muda um pouquinho, a velocidade muda quanto? Deriva a raiz: a variação percentual da velocidade é metade da variação percentual da tensão.** Quadruplicar a tensão só dobra a velocidade.
[thoughtful] **Para a massa, que depende da tensão e do tempo ao quadrado, os erros somam, e o do tempo conta em dobro.** **Como o tempo entra ao quadrado na fórmula da massa, qualquer errinho no cronômetro dobra de peso no resultado. Com meio por cento de incerteza na tensão e um por cento no tempo, o erro total chega em dois e meio por cento: trezentos e trinta e sete gramas, mais ou menos nove gramas.**
[calm] **E uma última checagem: a gente ignorou o peso do próprio fio. Ele pesa três vírgula três newtons, seis décimos de um por cento da tensão.** Menos que o erro do cronômetro, então a aproximação é honesta.

---

### E5-1 · a corda pesada: a tensão muda de ponto a ponto
**Tela:** vista de lado (camada ortográfica): corda de 6,00 m, peso 29,4 N, presa no teto, com a massa de 0,500 kg na ponta de baixo; altura `s` medida da massa para cima, régua lateral. Três setas azuis de tensão em `s = 0`, `3,0 m`, `6,0 m` (comprimentos 4,9; 19,6; 34,3 N na escala 0,1 u/N). Cartão DADOS: `L = 6,00 m · PESO DA CORDA 29,4 N · MASSA NA PONTA 0,500 kg`.
**Coluna:**
- E5-1.1 `μ = m_corda/L = (29,4/9,8)/6,00 = 0,500 kg/m` [mecânica]
- E5-1.2 `F_T(s) = m g + μ g s` [ensina]
- E5-1.3 `s = 0 :  F_T = 0,500 · 9,8 = 4,9 N ;  v = √(4,9/0,500) = 3,13 m/s` [mecânica]
- E5-1.4 `s = 3,0 :  F_T = 4,9 + 0,500·9,8·3,0 = 19,6 N ;  v = 6,26 m/s` [mecânica]
- E5-1.5 `s = 6,0 :  F_T = 4,9 + 0,500·9,8·6,0 = 34,3 N ;  v = 8,28 m/s` [mecânica]
- E5-1.6 ⚠ `F_T(3,0) = (4,9 + 34,3)/2 = 19,6 ✓ ;  v(3,0) = 6,26 ≠ (3,13 + 8,28)/2 = 5,71` [ensina]

**Palco:** E5-1.p1 ("a tensão cresce") as três setas azuis crescem de baixo para cima; E5-1.p2 ("a velocidade") três pequenos pulsos nos três pontos com comprimentos de seta de v.

**Fala:**
[curious] Quinto exercício, e chegou a hora do desafio do começo. Uma corda pesada de seis metros pendurada no teto, com uma massa de meio quilo na ponta. **Primeiro, a densidade linear: a corda pesa vinte e nove vírgula quatro newtons, que é três quilos, em seis metros: meio quilo por metro.**
[thoughtful] **Agora a ideia nova: a tensão não é a mesma em todo ponto. Em cada altura, a corda segura a massa da ponta mais o pedaço de corda que está abaixo. A tensão cresce com a altura.** E a velocidade da onda, que depende da tensão, cresce junto.
[thoughtful] **Na ponta de baixo, a tensão segura só o peso da massa pendurada: quatro vírgula nove newtons, o que dá uma velocidade de três vírgula treze metros por segundo.** **Subindo até o meio da corda, a tensão quadruplica para dezenove vírgula seis newtons e a velocidade dobra para seis vírgula vinte e seis. Lá no topo, segurando tudo, a tensão chega a trinta e quatro vírgula três newtons e a onda já corre a oito vírgula vinte e oito metros por segundo.**
[curious] **Uma pegadinha clássica: a tensão no meio é mesmo a média das duas pontas, dezenove vírgula seis. Mas a velocidade no meio não é a média das velocidades, que daria cinco vírgula setenta e um.** A velocidade vem da raiz quadrada da tensão, e como a curva da raiz é encurvada para baixo, a raiz da média é sempre maior que a média das raízes.

---

### E5-2 · quanto tempo o pulso leva? e quem acelera?
**Tela:** o palco do E5-1 permanece; à direita, o painel s × t com origem em (1,0; −3,0), onde a curva nasce junto com um pulso que sobe da massa. Depois a corda sem massa na ponta (s₀ = 0) é desenhada ao lado, em esquema menor.
**Coluna:**
- E5-2.1 `v = ds/dt = √(g (s + s₀)) ,  s₀ = m/μ = 0,500/0,500 = 1,00 m` [ensina]
- E5-2.2 `dt = ds/√(g (s + s₀))  ⇒  t = [ (2/√g) √(s + s₀) ]₀ᴸ` [mecânica]
- E5-2.3 `t = (2/√9,8)(√(6,00 + 1,00) − √1,00) = 0,639 · (2,646 − 1) = 1,05 s` (moldura) [mecânica]
- E5-2.4 `SEM A MASSA (s₀ = 0):  v = √(g s)  ⇒  s(t) = g t²/4` [ensina]
- E5-2.5 `a = d²s/dt² = g/2  (CONSTANTE)  ;  L = g t²/4 ⇒ t = 2√(L/g) = 1,56 s` (moldura) [mecânica]
- E5-2.6 ✓ `s₀ → 0:  1,05 s → 1,56 s  (O PULSO FICA MAIS LENTO SEM A MASSA)` [ensina]

**Palco:** E5-2.p1 ("o pulso sobe") o pulso sobe e o ponto (t, s) entra no gráfico; E5-2.p2 ("sem a massa") a corda leve aparece ao lado e a parábola s = g t²/4 se traça nela; E5-2.p3 ("g sobre dois") a seta lima de a = g/2 aparece na corda.

**Fala:**
[thoughtful] **A velocidade de um pulso é a distância percorrida por tempo: a derivada da altura s em relação ao tempo. E, como a gente acabou de ver, vale a raiz de g vezes s mais s zero, onde s zero é a massa da ponta dividida pela densidade linear: um metro.** O um metro faz de conta que a corda continua mais um metro para baixo.
[thoughtful] **Passando o dt para um lado e o ds para o outro, o tempo é a integral de ds sobre a raiz de g vezes s mais s zero. A primitiva é dois sobre raiz de g, vezes a raiz de s mais s zero.** **Entre zero e seis metros: dois sobre raiz de nove vírgula oito, que é zero vírgula seiscentos e trinta e nove, vezes raiz de sete menos um. Dá um vírgula zero cinco segundos.** Uma simulação numérica da corda inteira dá o mesmo número.
[excited] **Agora a resposta do nosso desafio: tira a massa da ponta. Esse metro extra some, a densidade linear cancela de vez, a velocidade passa a ser a raiz da gravidade vezes a altura, e resolvendo a equação a altura cresce com um quarto da gravidade vezes o tempo ao quadrado.** **Derivando duas vezes no tempo, a aceleração do pulso dá exatamente metade da gravidade, constante! Ele sobe como um corpo caindo ao contrário, acelerando o tempo todo com metade da gravidade — e o detalhe mais bonito é que isso não depende do material nem da grossura da corda: uma corda pesada e um fio fino sobem juntos.** Para a corda de seis metros, o tempo total fecha em um vírgula cinquenta e seis segundos.
[calm] **Conferindo: sem a massa o pulso leva mais tempo, um vírgula cinquenta e seis contra um vírgula zero cinco, porque a ponta de baixo fica sem tensão nenhuma e a onda começa praticamente parada.** E uma advertência importante: a equação exata com tensão variável tem um termo a mais, então essa conta vale para um pulso curto, que enxerga a velocidade local sem se distorcer demais enquanto sobe.

---

### E6-1 · três fios em série: o tempo de viagem
**Tela:** três fios de comprimento L emendados, vista de cima, x de −7,0 a −0,4 u: fio 1 (fino, μ₁), fio 2 (grosso, 4μ₁), fio 3 (mais fino ainda, μ₁/4); emendas com nó GEO pequeno. Cartão DADOS: `3 FIOS DE COMPRIMENTO L · μ₁, 4μ₁, μ₁/4 · MESMA TENSÃO F_T`.
**Coluna:**
- E6-1.1 `v₁ = √(F_T/μ₁) ;  v₂ = √(F_T/4μ₁) = v₁/2 ;  v₃ = √(4F_T/μ₁) = 2 v₁` [mecânica]
- E6-1.2 `t₁ = L/v₁ ;  t₂ = L/v₂ = 2 L/v₁ ;  t₃ = L/v₃ = ½ L/v₁` [mecânica]
- E6-1.3 `t = t₁ + t₂ + t₃ = (1 + 2 + ½) L √(μ₁/F_T)` [mecânica]
- E6-1.4 `t = 3,5 L √(μ₁/F_T)` (moldura) [mecânica]
- E6-1.5 ✓ `TROCA A ORDEM:  1 + ½ + 2 = 3,5  ⇒  O TEMPO NÃO DEPENDE DA ORDEM` [ensina]

**Palco:** E6-1.p1 ("o pulso cruza") o pulso cruza as três emendas com alturas e comprimentos de onda diferentes (corda grossa: onda mais lenta e mais curta); E6-1.p2 ("troca a ordem") os fios trocam de lugar.

**Fala:**
[curious] Sexto exercício. Três fios do mesmo comprimento, emendados um no outro. O segundo é quatro vezes mais pesado por metro que o primeiro e o terceiro é quatro vezes mais leve. Quanto tempo uma onda leva para atravessar os três?
[thoughtful] **A tensão é a mesma em todos, então a velocidade depende só da densidade linear. O segundo fio, quatro vezes mais pesado, é duas vezes mais lento: metade da velocidade do primeiro. O terceiro, quatro vezes mais leve, é duas vezes mais rápido.**
[thoughtful] **O tempo em cada trecho é o comprimento dividido pela velocidade daquele fio: então eles entram na proporção um, dois e meio.** **Somando os três pedaços, o tempo total é três e meio vezes o comprimento de um trecho, multiplicado pela raiz da densidade do primeiro fio sobre a tensão.**
[calm] **E se a gente trocar a ordem dos fios? A soma continua dando três e meio: o tempo total de viagem não depende da ordem em que eles estão emendados.** Os tempos só se somam. O que muda com a ordem é outra coisa, e é o próximo passo.

---

### E6-2 · o que passa em cada emenda
**Tela:** o palco do E6-1 com o pulso cruzando as emendas: em cada uma, um pulso menor refletido (para trás) e um transmitido (para frente), com as alturas à escala (`ρ`, `τ`). Cartão DADOS: `AMPLITUDE:  ρ = (v₂ − v₁)/(v₁ + v₂) ;  τ = 2v₂/(v₁ + v₂) ;  ENERGIA QUE PASSA:  4v₁v₂/(v₁ + v₂)²`.
**Coluna:**
- E6-2.1 `EMENDA 1→2:  ρ = (½ − 1)/(1 + ½) = −1/3 ;  τ = 2(½)/(1 + ½) = 2/3` [mecânica]
- E6-2.2 `EMENDA 2→3:  ρ = (2 − ½)/(½ + 2) = +3/5 ;  τ = 2(2)/(½ + 2) = 8/5` [mecânica]
- E6-2.3 `AMPLITUDE FINAL:  τ₁₂ · τ₂₃ = (2/3)(8/5) = 16/15 ≈ 1,07` [mecânica]
- E6-2.4 `ENERGIA:  8/9 · 16/25 = 128/225 = 57 %  (1ª PASSAGEM)` (moldura) [mecânica]
- E6-2.5 ✓ `EMENDA 1→2:  1/9 + 8/9 = 1 ;  2→3:  9/25 + 16/25 = 1` [ensina]
- E6-2.6 `ORDEM 1, 3, 2:  τ₁₃ · τ₃₂ = (4/3)(2/5) = 8/15  (A AMPLITUDE MUDA)` [ensina]

**Palco:** E6-2.p1 ("a primeira emenda") o pulso chega à emenda 1→2: sai um refletido invertido e pequeno e um transmitido menor; E6-2.p2 ("a segunda") o transmitido chega à 2→3: refletido do mesmo lado e transmitido maior; E6-2.p3 ("troca a ordem") a ordem é trocada e a altura final cai para a metade.

**Fala:**
[thoughtful] Mas o pulso não passa como se nada tivesse acontecido: em cada emenda uma parte volta e uma parte passa. **Quando a onda passa de um fio para outro, o coeficiente de reflexão é a velocidade do segundo fio menos a do primeiro, dividida pela soma, e o de transmissão é duas vezes a velocidade do segundo fio sobre a soma.** E aqui eu uso o resultado do vídeo de reflexão e transmissão.
[thoughtful] **Na primeira emenda, de rápido para lento: reflexão menos um terço, a parte refletida volta de cabeça para baixo; transmissão dois terços.** **Na segunda, de lento para rápido: reflexão três quintos, a parte refletida volta do mesmo lado; transmissão oito quintos, a parte transmitida fica maior que a incidente.** [EM×SUP 1] É o mesmo problema do cabo de TV que não está casado com a antena e devolve eco.
[calm] **Multiplicando as duas transmissões, a amplitude que sai no último fio é dezesseis quinzeavos — maior que a original! Mas amplitude maior não significa energia maior: o último fio é muito mais leve, então sacode mais alto com menos energia; na verdade, só cinquenta e sete por cento da energia atravessa.** **E conferindo em cada emenda na tela, a fração de energia refletida mais a transmitida fecha sempre em um, sem perder nada na junção.**
[thoughtful] **E trocando a ordem dos fios, o tempo não muda e a energia transmitida continua nos mesmos cinquenta e sete por cento, mas a amplitude final cai pela metade, para oito quinzeavos na ordem um, três, dois.** Aqui só a primeira passagem, sem contar o vai e vem dentro do fio do meio.

---

### E7-1 · o pulso e o poste: a forma da corda
**Tela:** corda deitada na mesa, vista de cima, de x = −7,2 a −0,4 u (20 m em `1 u = 3 m`), mão à esquerda e poste à direita. Dois painéis pequenos: o movimento da mão `y_mão(t)` (rampa de subida de 0 a 0,5 s até 10 cm, rampa de descida até 1,5 s) com origem em cruzamento inteiro, e a forma da corda `y(x)` no instante pedido. Cartão DADOS: `A CORDA DE 20 m (v = 10 m/s) · EXTREMIDADE EM 20 m AMARRADA · MÃO: SOBE 10 cm EM 0,5 s, DESCE EM 1,0 s · FORMA EM t = 1,7 s E t = 2,6 s`.
**Coluna:**
- E7-1.1 `y(x, t) = y_mão(t − x/v)  (A CORDA COPIA A MÃO, ATRASADA)` [ensina]
- E7-1.2 `t = 1,7 s :  FRENTE x = v t = 17 m` [mecânica]
- E7-1.3 `TOPO (SAIU EM 0,5 s):  x = v(t − 0,5) = 12 m` [mecânica]
- E7-1.4 `FIM DA CAUDA (SAIU EM 1,5 s):  x = v(t − 1,5) = 2,0 m` (moldura) [mecânica]
- E7-1.5 `t = 2,6 s :  y = y_mão(t − x/v) − y_mão(t − (40 − x)/v)  (O POSTE COMO CORDA DE MENTIRA)` [ensina]
- E7-1.6 `x = 11 m : 0 ;  x = 14 m : +3,0 cm ;  x = 17 m : 0 ;  x = 19 m : −2,0 cm ;  x = 20 m : 0` (moldura) [mecânica]

**Palco:** E7-1.p1 ("a mão sobe e desce") o painel da mão desenha a rampa e o pulso sai pela corda; E7-1.p2 ("t = 1,7 s") o pulso congela com os pontos 2, 12 e 17 m marcados; E7-1.p3 ("o poste") a corda de mentira (espelho invertido) aparece além do poste; E7-1.p4 ("t = 2,6 s") a soma é desenhada com os pontos 11, 14, 17, 19, 20 m.

**Fala:**
[curious] Sétimo exercício, e agora um pulso de verdade. É a corda de vinte metros, com dez metros por segundo, amarrada num poste na ponta de lá. A mão sobe dez centímetros em meio segundo, e depois desce em um segundo, com metade da velocidade. Como é a forma da corda em um vírgula sete segundos e em dois vírgula seis?
[thoughtful] **A ideia é que a corda copia o movimento da mão com um atraso: o que acontece num ponto agora é exatamente o que a mão fez um tempinho atrás, o tempo que a onda levou para viajar até lá.** **Em um vírgula sete segundos, a frente do pulso, que saiu em zero, está em dezessete metros. O topo, que saiu em meio segundo, está em doze. E o fim da cauda, que saiu em um e meio, está em dois metros.**
[thoughtful] **Então, na foto da corda, o pulso tem uma rampa longa de dez metros, subindo suave de dois até doze, e uma rampa curta de cinco metros, descendo de doze até dezessete: cinco metros na frente, dez metros atrás.** Repare no espelhamento entre tempo e espaço: a mão subiu depressa e desceu devagar, mas na foto o lado íngreme fica na frente, porque foi o primeiro a sair da mão.
[curious] **Em dois vírgula seis segundos a frente já bateu no poste e voltou. Para a ponta amarrada, usa a corda de mentira: continua a corda além do poste com o pulso refletido, de cabeça para baixo.** **A forma é a soma: zero em onze, três centímetros em catorze, zero em dezessete, menos dois centímetros em dezenove, zero em vinte.** No poste o deslocamento é sempre zero, como tem que ser.

---

### E7-2 · fixa de um lado, livre do outro: quando a corda volta ao início?
**Tela:** corda de comprimento l, esquema à esquerda: ponta esquerda presa num suporte (nó GEO, hachura), ponta direita num anel sem massa numa haste vertical (livre). Pulso triangular indo para a direita. À direita, linha do tempo horizontal `0 · 2l/v · 4l/v` com a forma da corda em cada marca (miniaturas). Cartão DADOS: `ESQUERDA FIXA · DIREITA LIVRE · PULSO TRIANGULAR PARA A DIREITA · QUANDO A CORDA VOLTA À FORMA INICIAL?  (l = 20 m, v = 10 m/s)`.
**Coluna:**
- E7-2.1 `PONTA LIVRE:  O PULSO VOLTA COM O MESMO SINAL (ESPELHADO NA ORIENTAÇÃO)` [ensina]
- E7-2.2 `PONTA FIXA:  O PULSO VOLTA INVERTIDO` [ensina]
- E7-2.3 `x₀ → l → 0 → x₀  :  DISTÂNCIA = (l − x₀) + l + x₀ = 2l` [mecânica]
- E7-2.4 `t = 2l/v :  MESMO LUGAR, MESMA ORIENTAÇÃO, INVERTIDO` [ensina]
- E7-2.5 `OUTRA VOLTA:  INVERTE DE NOVO  ⇒  t = 4l/v` (moldura) [mecânica]
- E7-2.6 ✓ `l = 20 m ,  v = 10 m/s  ⇒  4l/v = 8,0 s` [mecânica]

**Palco:** E7-2.p1 ("a ponta livre") o pulso chega à ponta livre e volta espelhado, sem inverter; E7-2.p2 ("a ponta fixa") ele chega à fixa e volta invertido; E7-2.p3 ("4l sobre v") a corda completa o ciclo e volta ao início.

**Fala:**
[thoughtful] Segunda parte do sétimo exercício, e é uma pergunta de contagem. Uma corda presa de um lado e livre do outro. Um pulso triangular está indo para a direita. Depois de quanto tempo a corda volta exatamente à forma que tinha no começo?
[thoughtful] **Na ponta livre, o pulso volta com o mesmo sinal, só espelhado. Na ponta fixa, ele volta de cabeça para baixo, também espelhado.** **Quem sai de um ponto, vai até a ponta livre, volta até a fixa e retorna ao ponto de partida percorreu exatamente duas vezes o comprimento da corda, num tempo de dois comprimentos sobre a velocidade.**
[thoughtful] **Nesse instante o pulso está no mesmo lugar e na mesma orientação, mas de cabeça para baixo, porque passou por uma reflexão fixa e uma livre — e só a fixa inverte.** **Dando mais uma volta completa, ele inverte de novo e a corda inteira volta ao estado inicial, em quatro vezes o comprimento sobre a velocidade.** **Com vinte metros e dez metros por segundo, isso dá oito segundos.**
[calm] Esses oito segundos são o período de uma frequência de um oitavo de hertz. Guarda esse número: daqui a pouco esse vai e vem vira onda estacionária.

---
### E8-1 · a potência numa corda de piano
**Tela:** corda de piano estilizada (camada ortográfica ou Manim, vista de lado) de 0,800 m com a onda senoidal pequena; ao lado, o painel P × t com a potência instantânea (sempre ≥ 0) e a linha tracejada de P̄ (nasce com o tempo). Cartão DADOS: `m = 3,00 g · L = 0,800 m · F_T = 25,0 N · f = 120 Hz · A = 1,6 mm`.
**Coluna:**
- E8-1.1 `μ = 0,00300/0,800 = 3,75·10⁻³ kg/m` [mecânica]
- E8-1.2 `√(μ F_T) = √(3,75·10⁻³ · 25,0) = 0,306 kg/s` [mecânica]
- E8-1.3 `ω = 2πf = 2π · 120 = 754 rad/s ;  ω² A² = (754 · 1,6·10⁻³)² = 1,455 m²/s²` [mecânica]
- E8-1.4 `P̄ = ½ √(μ F_T) ω² A² = ½ · 0,306 · 1,455 = 0,223 W` (moldura) [mecânica]
- E8-1.5 `A → A/2 :  P̄ → P̄/4 = 55,7 mW` (moldura) [mecânica]
- E8-1.6 ✓ `P̄ = ½ μ v ω² A²  (v = √(F_T/μ) = 81,6 m/s) = 0,223 W ;  kA = 0,015 ≪ 1` [ensina]

**Palco:** E8-1.p1 ("a potência instantânea") a curva P(t) nasce, sempre positiva; E8-1.p2 ("a metade da amplitude") a onda encolhe para A/2 e a linha de P̄ cai para um quarto.

**Fala:**
[curious] Oitavo exercício: quanta potência uma onda leva por uma corda de piano? Três gramas em oitenta centímetros, tensão de vinte e cinco newtons, e uma onda de cento e vinte hertz com amplitude de um vírgula seis milímetro.
[thoughtful] **A densidade linear é três gramas sobre oitenta centímetros: três vírgula setenta e cinco gramas por metro. A raiz da densidade linear vezes a tensão dá zero vírgula trezentos e seis, e o ômega é dois pi vezes cento e vinte, setecentos e cinquenta e quatro radianos por segundo.** Ômega ao quadrado vezes a amplitude ao quadrado dá um vírgula quatro cinco cinco.
[thoughtful] **A potência média é meio vezes zero vírgula trezentos e seis vezes um vírgula quatro cinco cinco: duzentos e vinte e três miliwatts.** E repara no que ela depende: da amplitude ao quadrado e da frequência ao quadrado.
[calm] **Se a amplitude cai pela metade, a potência cai para um quarto: cinquenta e cinco vírgula sete miliwatts.** **E, conferindo pela outra forma da fórmula, meio vezes a densidade linear vezes a velocidade de oitenta e um vírgula seis metros por segundo, vezes ômega ao quadrado e amplitude ao quadrado, dá os mesmos duzentos e vinte e três miliwatts.** A inclinação máxima, k vezes a amplitude, é de um vírgula cinco por cento: a aproximação vale.

---

### E8-2 · a potência exigida e o limite da aproximação
**Tela:** painel DADOS: `m = 6,00 g · L = 8,00 m · v = 30,0 m/s · λ = 0,200 m · P̄ = 50,0 W · ACHE A AMPLITUDE;  SE A VELOCIDADE DOBRAR (MESMO λ), QUANTO VALE P̄?`. À esquerda, um desenho da onda com a inclinação máxima (tangente âmbar).
**Coluna:**
- E8-2.1 `μ = 6,00·10⁻³/8,00 = 7,50·10⁻⁴ kg/m ;  ω = 2πv/λ = 2π · 30,0/0,200 = 942 rad/s` [mecânica]
- E8-2.2 `A² = 2 P̄/(μ v ω²) = 2 · 50,0/(7,50·10⁻⁴ · 30,0 · 942²) = 5,0·10⁻³ m²` [mecânica]
- E8-2.3 `A = 7,07 cm` (moldura) [mecânica]
- E8-2.4 `v → 2v ,  λ fixo ⇒ ω → 2ω :  P̄ ∝ v ω² ∝ v³ ⇒ P̄ → 8 P̄ = 400 W` (moldura) [mecânica]
- E8-2.5 ⚠ `kA = 2π · 7,07/20,0 = 2,2 ⇒ INCLINAÇÃO MÁXIMA ≈ 66°` [ensina]
- E8-2.6 `FÓRMULA ASSUMIU kA ≪ 1  ⇒  O NÚMERO NÃO É CONFIÁVEL (E 50 W NUM FIO DE 6 g...)` [ensina]

**Palco:** E8-2.p1 ("a amplitude") a onda de 7,07 cm é desenhada ao lado do comprimento de onda de 20 cm e a tangente de inclinação máxima fica âmbar; E8-2.p2 ("atenção") o ⚠ pulsa uma vez.

**Fala:**
[curious] Ainda no oitavo, agora ao contrário. Dada a potência que a onda tem que carregar, qual é a amplitude? Uma corda de seis gramas em oito metros, onda de trinta metros por segundo, comprimento de onda de vinte centímetros, cinquenta watts.
[thoughtful] **A densidade linear é zero vírgula setenta e cinco gramas por metro, e o ômega é dois pi vezes trinta sobre zero vírgula vinte, novecentos e quarenta e dois radianos por segundo.** **Isolando a amplitude na fórmula da potência, ela ao quadrado é duas vezes a potência sobre densidade linear vezes velocidade vezes ômega ao quadrado: dá cinco milésimos de metro quadrado. A amplitude é sete centímetros.**
[thoughtful] **E se a velocidade dobrar mantendo o mesmo comprimento de onda? A frequência angular dobra junto; como a potência cresce com a velocidade e com o quadrado de ômega, ela ganha um fator dois vezes quatro — oito vezes maior, pulando para quatrocentos watts.**
[curious] **Mas, antes de comemorar, confere a inclinação: o número de onda vezes a amplitude dá dois vírgula dois, o que significa uma corda dobrada em até sessenta e seis graus!** **A fórmula da potência só vale para inclinações pequenas, então a conta até solta o número, mas o físico desconfia na hora: cinquenta watts passando por um fiozinho de seis gramas, esticado com menos de um newton, é exagero físico.** Conferir é isso: o quarto passo existe para te salvar.

---

### E9-1 · a formiga sem peso: a conta
**Tela:** corda esticada (vista de lado), uma formiga estilizada (um pequeno círculo com seis traços) numa crista da onda; seta de peso (azul) e seta de aceleração da corda (verde, para baixo). Cartão DADOS: `UMA FORMIGA SOBRE UMA CORDA COM TENSÃO F_T E DENSIDADE LINEAR μ · ONDA SENOIDAL DE COMPRIMENTO λ · ACHE A MENOR AMPLITUDE EM QUE ELA FICA SEM PESO`.
**Coluna:**
- E9-1.1 `SEM PESO = A CORDA DESCE COM a = g  (QUEDA LIVRE)  NA CRISTA` [ensina]
- E9-1.2 `ÿ = −ω² y  ⇒  a_máx = ω² A` [mecânica]
- E9-1.3 `ω² A = g  ⇒  A = g/ω²` [mecânica]
- E9-1.4 `ω = 2π v/λ = (2π/λ) √(F_T/μ)  ⇒  ω² = 4π² F_T/(μ λ²)` [mecânica]
- E9-1.5 `A_mín = g μ λ²/(4π² F_T)` (moldura) [mecânica]
- E9-1.6 ✓ `UNIDADE:  (m/s²)(kg/m)(m²)/N = m` [ensina]

**Palco:** E9-1.p1 ("a crista") a formiga na crista com as duas setas; E9-1.p2 ("queda livre") as duas setas ficam iguais e a formiga se descola um pouco da corda.

**Fala:**
[curious] Nono exercício, e é o mais curioso. Uma formiga parada numa corda esticada. Alguém manda uma onda senoidal. Qual é a menor amplitude para a formiga ficar sem peso? **Sem peso quer dizer que a corda desce junto com a formiga, na mesma aceleração da queda livre.** É a mesma sensação de despencar numa montanha-russa: o apoio desce junto com você e deixa de te empurrar. Isso acontece bem na crista, onde a corda tem a maior aceleração para baixo.
[thoughtful] **A aceleração máxima de um pedaço da corda é ômega ao quadrado vezes a amplitude, porque a derivada segunda do cosseno devolve menos ômega ao quadrado vezes o próprio deslocamento.** **Igualando à aceleração da gravidade, a amplitude mínima é a gravidade sobre ômega ao quadrado.**
[thoughtful] **E o ômega a gente já sabe escrever com o meio: dois pi vezes a velocidade sobre o comprimento de onda, com a velocidade sendo a raiz da tensão sobre a densidade linear.** **Elevando ao quadrado e substituindo, a expressão na tela mostra tudo: a amplitude mínima cresce com a densidade da corda e com o quadrado do comprimento de onda, e cai quando você aumenta a tensão.**
[calm] **E conferindo as unidades na tela, quilos, segundos e newtons se cancelam certinho, deixando só metro.** Agora vamos ver o tamanho dessa amplitude com números.

---

### E9-2 · quanto vale? um fio de violão
**Tela:** mantém a corda e a formiga; o painel DADOS ganha `F_T = 100 N · μ = 10,0 g/m · λ = 1,00 m`. À direita um medidor de escala comparando `24,8 µm` com `1 fio de cabelo (~70 µm)` (barra GEO e barra laranja).
**Coluna:**
- E9-2.1 `v = √(100/0,0100) = 100 m/s ;  f = v/λ = 100 Hz ;  ω = 628 rad/s` [mecânica]
- E9-2.2 `A_mín = g/ω² = 9,8/628² = 2,48·10⁻⁵ m` [mecânica]
- E9-2.3 `A_mín = 24,8 μm  (MENOS QUE UM FIO DE CABELO)` (moldura) [mecânica]
- E9-2.4 `kA = (2π/1,00)(2,48·10⁻⁵) = 1,6·10⁻⁴ ≪ 1  ✓` [mecânica]
- E9-2.5 ✓ `f → 2f :  A_mín → A_mín/4 ;  f = 0,50 Hz (A MESA) :  A = 0,99 m` [ensina]

**Palco:** E9-2.p1 ("o fio de cabelo") as duas barras de comparação aparecem; E9-2.p2 ("a mesa") a corda lenta da bancada aparece com uma amplitude enorme.

**Fala:**
[curious] Pega uma corda de violão: cem newtons de tensão, dez gramas por metro, e uma onda com um metro de comprimento de onda. **A velocidade é cem metros por segundo, a frequência cem hertz, e o ômega seiscentos e vinte e oito radianos por segundo.**
[thoughtful] **Dividindo a gravidade pelo quadrado dessa frequência angular, a amplitude mínima sai em vinte e quatro vírgula oito micrômetros.** **Isso é quase três vezes menor que a espessura de um fio de cabelo.** Uma vibração totalmente invisível a olho nu já faz a formiga perder o contato com a corda.
[calm] **E dá para conferir: a inclinação máxima fica abaixo de dois décimos de milésimo, minúscula, então a aproximação de ângulos pequenos vale com folga.** **Dobrando a frequência, a amplitude mínima cai para um quarto. E, no sentido contrário, na nossa corda lenta da mesa, de meio hertz, seria preciso quase um metro de amplitude.** A formiga só flutua se a corda balançar rápido.

---

### E10-1 · a cuba: refração e o ângulo crítico
**Tela:** cuba de ondas vista de cima (retângulo GEO), faixa funda à esquerda e faixa rasa (sobre uma placa de vidro) à direita; frentes de onda laranja chegando à fronteira a 45° da normal (âmbar tracejada), raio lima. Escala `1 u = 3,0 cm`. Cartão DADOS: `f = 5,0 Hz · ÁGUA FUNDA v₁ = 0,30 m/s · SOBRE O VIDRO v₂ = 0,15 m/s · INCIDÊNCIA θ₁ = 45°`.
**Coluna:**
- E10-1.1 `λ₁ = v₁/f = 0,30/5,0 = 6,0 cm ;  λ₂ = v₂/f = 3,0 cm  (f É DA FONTE)` [mecânica]
- E10-1.2 `λ₁ = IR sen θ₁ ;  λ₂ = IR sen θ₂  (HIPOTENUSA COMUM)` [ensina]
- E10-1.3 `sen θ₁/sen θ₂ = λ₁/λ₂ = v₁/v₂` [mecânica]
- E10-1.4 `sen θ₂ = sen 45° · (0,15/0,30) = 0,707 · 0,50 = 0,354 ⇒ θ₂ = 20,7°` (moldura) [mecânica]
- E10-1.5 `RASO → FUNDO:  sen θ_c = v₂/v₁ = 0,50 ⇒ θ_c = 30°` [mecânica]
- E10-1.6 ⚠ `ACIMA DE 30°, NADA PASSA (REFLEXÃO TOTAL)` [ensina]

**Palco:** E10-1.p1 ("a frente chega") as frentes a 45° chegam à fronteira; E10-1.p2 ("o triângulo") um triângulo de hipotenusa comum se desenha sobre a fronteira com os catetos λ₁ e λ₂; E10-1.p3 ("de volta") a onda é mostrada indo do raso para o fundo a 40°, com reflexão total.

**Fala:**
[curious] Décimo exercício, e agora a onda anda em duas dimensões. Numa cuba de ondas, uma fonte de cinco hertz faz frentes de onda planas. Na parte funda a velocidade é zero vírgula trinta metros por segundo. Sobre uma placa de vidro, onde a água é rasa, é a metade. A frente chega à fronteira a quarenta e cinco graus. Para onde ela vai?
[thoughtful] **A frequência é da fonte, então não muda. O comprimento de onda é a velocidade sobre a frequência: seis centímetros na parte funda, três centímetros na rasa.** **A fronteira é a hipotenusa comum de dois triângulos: um com cateto de seis centímetros, outro com cateto de três. Então o seno do ângulo é proporcional ao comprimento de onda, que é proporcional à velocidade.**
[thoughtful] **Como a onda fica mais lenta sobre o vidro, ela dobra em direção à normal: multiplicando o seno de quarenta e cinco graus pela razão das velocidades, o ângulo refratado fecha em vinte vírgula sete graus.** [EM×SUP 1] É a lei da refração que você viu no ensino médio, agora nascendo direto da razão das velocidades de onda.
[curious] **Agora o caminho contrário: indo da parte rasa para a funda, onde a onda acelera e se afasta da normal. Quando o raio refratado raspa a fronteira a noventa graus, chegamos no ângulo crítico, cujo seno é a razão das velocidades, meio: trinta graus.** **Acima disso, a onda não consegue passar: reflexão total.** Esse é o princípio da fibra óptica, e da luz entrando num vidro e saindo dele.

---

### E10-2 · duas fontes: onde a onda se cancela e onde se reforça
**Tela:** esquema de duas fontes sonoras A e B na mesma linha, O a d de A e 2d de B, com o plano perpendicular que passa por O (eixo x vertical). Eixo x com a legenda `ESCALA DE x AMPLIADA 50×`. Cartão DADOS: `A E B EM FASE · f = 20 kHz · v = 340 m/s · AB = 10,2 m  ⇒  d = 3,40 m · ACHE x DOS 2 PRIMEIROS MÍNIMOS E DOS 2 PRIMEIROS MÁXIMOS NO PLANO`.
**Coluna:**
- E10-2.1 `λ = v/f = 340/20 000 = 1,70 cm = d/200` [mecânica]
- E10-2.2 `Δr = r_B − r_A = √(4d² + x²) − √(d² + x²)  ;  EM O:  Δr = 2d − d = d = 200 λ  ⇒  MÁXIMO` [mecânica]
- E10-2.3 `MÁXIMO: Δr = nλ ;  MÍNIMO: Δr = (n + ½)λ` [ensina]
- E10-2.4 `x ≪ d :  √(1 + ε) ≈ 1 + ε/2  ⇒  Δr ≈ (2d + x²/4d) − (d + x²/2d) = d − x²/4d` [mecânica]
- E10-2.5 `Δr = d − mλ/2  ⇒  x = √(2 m λ d) = √(2 m · 0,0170 · 3,40) = 0,340 √m  (m)` [mecânica]
- E10-2.6 `m = 1 : MÍNIMO 0,34 m ;  m = 2 : MÁXIMO 0,48 m ;  m = 3 : MÍNIMO 0,59 m ;  m = 4 : MÁXIMO 0,68 m` (moldura) [mecânica]
- E10-2.7 ✓ `EXATO (SEM APROXIMAR):  0,341 ; 0,483 ; 0,593 ; 0,686 m` [ensina]

**Palco:** E10-2.p1 ("as duas fontes") os anéis de A e B se espalham; E10-2.p2 ("em O") o ponto O é marcado como máximo; E10-2.p3 ("a conta") os pontos x das hipérboles são marcados no eixo; E10-2.p4 ("o exato") os pontos exatos aparecem colados nos aproximados.

**Fala:**
[curious] Agora em três dimensões com som: duas fontes sonoras, A e B, em fase, a vinte quilohertz, separadas por dez vírgula dois metros. O ponto O está a um terço do caminho, a uma distância d da fonte A e o dobro disso da fonte B. Em que posições, no plano perpendicular que passa pelo ponto O, as ondas se cancelam num mínimo e em quais se reforçam num máximo?
[thoughtful] **O comprimento de onda é a velocidade do som sobre a frequência, um vírgula setenta centímetros: justo duzentas vezes menor que a distância até a fonte mais próxima.** **Bem no ponto O, a diferença de caminho até as duas fontes é exatamente essa distância, duzentos comprimentos de onda certinhos: um máximo.** **Máximo é diferença de caminho igual a um número inteiro de comprimentos de onda; mínimo, um número inteiro mais meio.**
[thoughtful] **Mas, para ver o que acontece fora de O, expande a raiz: a raiz de um mais épsilon é um mais meio épsilon. Isso dá uma diferença de caminho de d menos x ao quadrado sobre quatro d.** **Cada meio comprimento de onda a menos vira um máximo ou um mínimo, e o x é a raiz de dois vezes m vezes lâmbda vezes d.**
[calm] **Colocando os números, a aproximação marca o primeiro mínimo em trinta e quatro centímetros, depois um máximo em quarenta e oito, outro mínimo em cinquenta e nove e mais um máximo em sessenta e oito centímetros.** **E conferindo com a conta exata sem aproximar, os resultados batem até a casa do centímetro, com só seis milímetros de diferença no último.** No plano do desenho, que contém as duas fontes, os mínimos formam um leque de hipérboles; já no plano perpendicular que passa pelo ponto O, eles aparecem como anéis concêntricos.

---

### E10-3 · o mínimo não é zero, e o som caindo com 1/r²
**Tela:** o esquema do E10-2 com as duas setas de amplitude em um ponto de mínimo (tamanhos `a/d` e `a/2d`, com a diferença desenhada); ao lado, o gráfico de I × r com a curva 1/r² (origem em cruzamento inteiro). Depois o ufo/fonte pontual em esquema: esfera de raio 7,5 m e o raio de 2,49 m. Cartão DADOS (2ª metade): `FONTE PONTUAL · I(7,5 m) = 0,11 W/m² · LIMITE DA DOR = 1,0 W/m² · ACHE A DISTÂNCIA E A POTÊNCIA`.
**Coluna:**
- E10-3.1 `A ∝ 1/r  (ONDA ESFÉRICA):  A_A = a/d ;  A_B = a/2d` [ensina]
- E10-3.2 `A_máx = a(1/d + 1/2d) = 3a/2d ;  A_mín = a(1/d − 1/2d) = a/2d` [mecânica]
- E10-3.3 `I ∝ A²  ⇒  I_máx/I_mín = (3/1)² = 9` (moldura) [mecânica]
- E10-3.4 ⚠ `O MÍNIMO NÃO É ZERO: AS AMPLITUDES SÃO DIFERENTES` [ensina]
- E10-3.5 `I r² = CONSTANTE :  1,0 · r² = 0,11 · 7,5² ⇒ r = 7,5 √0,11 = 2,49 m  (APROXIMA 5,0 m)` [mecânica]
- E10-3.6 `P = 4π r² I = 4π (7,5)² (0,11) = 78 W` (moldura) [mecânica]
- E10-3.7 ✓ `P = 4π (2,49)² (1,0) = 78 W` [mecânica]

**Palco:** E10-3.p1 ("as duas amplitudes") as duas setas aparecem; E10-3.p2 ("a razão") a razão 9 é destacada; E10-3.p3 ("a fonte pontual") a esfera de raio 7,5 m e a de 2,49 m aparecem com a mesma potência atravessando as duas.

**Fala:**
[thoughtful] Uma última curiosidade desse exercício: a razão entre o som no máximo e no mínimo. **Cada fonte espalha o som numa esfera, então a amplitude cai com o inverso da distância. Perto do ponto O, a fonte B está duas vezes mais longe que a fonte A, e por isso chega com exatamente metade da amplitude.** **No máximo, as duas amplitudes somam e dão uma vez e meia a da fonte mais próxima; no mínimo, uma subtrai da outra e ainda sobra metade.**
[curious] **A intensidade vai com a amplitude ao quadrado, então a razão é três ao quadrado: nove.** **E atenção: o mínimo não é zero. Para ele ser zero, as duas amplitudes teriam que ser iguais, e aqui a fonte mais próxima grita mais alto.**
[thoughtful] Para fechar, o som caindo com o inverso do quadrado da distância, num problema de segurança acústica. **Você está a sete vírgula cinco metros de uma fonte pontual de som e mede zero vírgula onze watts por metro quadrado. O limite da dor é um watt por metro quadrado. Quão perto dá para chegar?** **A intensidade vezes o quadrado da distância é constante, porque a mesma potência atravessa cascas esféricas cada vez maiores: isolando o raio na conta da tela, chegamos em dois vírgula quarenta e nove metros.** Dá para avançar cinco metros antes de cruzar o limiar da dor.
[calm] **E multiplicando essa intensidade pela área da esfera, a potência total da fonte fecha em setenta e oito watts — tanto faz calcular a sete vírgula cinco metros quanto a dois vírgula quarenta e nove, a conta bate no mesmo número.** Um alto-falante grande.

---

### E11-1 · ondas estacionárias: os modos de uma corda presa (Sears 15.58)
**Tela:** corda de 0,800 m presa nas duas pontas (vista de lado); três instantâneos pequenos dos modos n = 1, 4 e 5 com nós GEO e ventres laranja. Cartão DADOS: `L = 0,800 m · μ = 7,50 g/m · MESMA TENSÃO · DUAS FREQUÊNCIAS CONSECUTIVAS: 624 Hz E 780 Hz (NÃO É A FUNDAMENTAL) · ACHE f₁, λ₁ E F_T`.
**Coluna:**
- E11-1.1 `NÓ NAS DUAS PONTAS:  L = n λₙ/2  ⇒  λₙ = 2L/n` [ensina]
- E11-1.2 `fₙ = v/λₙ = n v/2L = n f₁` [mecânica]
- E11-1.3 `fₙ₊₁ − fₙ = f₁ = 780 − 624 = 156 Hz` (moldura) [mecânica]
- E11-1.4 `n = 624/156 = 4 (QUARTO HARMÔNICO) ;  λ₁ = 2L = 1,60 m` [mecânica]
- E11-1.5 `v = λ₁ f₁ = 1,60 · 156 = 250 m/s` [mecânica]
- E11-1.6 `F_T = μ v² = 7,50·10⁻³ · (249,6)² = 467 N` (moldura) [mecânica]
- E11-1.7 ✓ `√(F_T/μ) = √(467/7,50·10⁻³) = 250 m/s` [ensina]

**Palco:** E11-1.p1 ("a corda presa") a corda vibra no modo 4, com os nós parados; E11-1.p2 ("a diferença") o modo 5 aparece ao lado do modo 4.

**Fala:**
[curious] Agora as ondas estacionárias. Uma corda presa nas duas pontas, de oitenta centímetros, sete vírgula cinco gramas por metro, esticada com uma tensão desconhecida. Ela vibra numa frequência de seiscentos e vinte e quatro hertz, e a próxima frequência possível é setecentos e oitenta. Qual é a fundamental, e qual a tensão?
[thoughtful] **Como a corda está presa nas duas pontas, tem que haver um nó em cada extremo. Então cabe um número inteiro de meios comprimentos de onda ali dentro, e as frequências permitidas são sempre múltiplos inteiros da frequência fundamental.** **Por isso, duas frequências consecutivas diferem exatamente da fundamental: setecentos e oitenta menos seiscentos e vinte e quatro dá cento e cinquenta e seis hertz.**
[thoughtful] **Dividindo seiscentos e vinte e quatro por essa fundamental, a gente descobre que era o quarto harmônico; e o comprimento de onda fundamental é o dobro da corda, um vírgula sessenta metros.** **Multiplicando esse comprimento de onda pela fundamental, a velocidade dá quase duzentos e cinquenta metros por segundo.**
[calm] **Usando esse valor sem arredondar na conta da tensão, a densidade linear vezes a velocidade ao quadrado fecha em quatrocentos e sessenta e sete newtons.** **E conferindo de volta pela raiz da tensão sobre a densidade, recuperamos a mesma velocidade.**

---

### E11-2 · uma ponta fixa e uma livre (Moysés P8)
**Tela:** corda de comprimento l, ponta esquerda fixa (nó GEO), ponta direita num anel sem massa numa haste (ventre). Três modos desenhados um embaixo do outro (n = 0, 1, 2) com `l = λ/4`, `3λ/4`, `5λ/4`. Cartão DADOS: `UMA PONTA FIXA, A OUTRA LIVRE · COMPRIMENTO l · VELOCIDADE v · ACHE AS FREQUÊNCIAS DOS MODOS · l = 20 m, v = 10 m/s`.
**Coluna:**
- E11-2.1 `FIXA = NÓ ;  LIVRE = VENTRE  ⇒  l = (2n + 1) λ/4` [ensina]
- E11-2.2 `λₙ = 4l/(2n + 1)` [mecânica]
- E11-2.3 `νₙ = v/λₙ = (2n + 1) v/4l ,  n = 0, 1, 2, …` (moldura) [mecânica]
- E11-2.4 `l = 20 m ,  v = 10 m/s :  0,125 Hz ;  0,375 Hz ;  0,625 Hz` [mecânica]
- E11-2.5 ✓ `1/ν₀ = 4l/v = 8,0 s  (O TEMPO DO PULSO QUE VOLTA)` [ensina]

**Palco:** E11-2.p1 ("três modos") os modos aparecem um a um; E11-2.p2 ("os oito segundos") o pulso do exercício 7 passa de novo, com o cronômetro em 8,0 s.

**Fala:**
[thoughtful] Mesma corda de antes, uma ponta fixa e a outra livre, e agora a pergunta é a das frequências naturais. **Ponta fixa obriga um nó; ponta livre obriga um ventre. Então na corda sempre cabe um número ímpar de quartos de comprimento de onda: um quarto, três quartos, cinco quartos.** **Isolando a frequência, ela sai como um número ímpar vezes a velocidade dividida por quatro vezes o comprimento da corda.**
[calm] **Com vinte metros e dez metros por segundo, os primeiros modos dão um oitavo, três oitavos e cinco oitavos de hertz.** Só os harmônicos ímpares aparecem. **E o fundamental tem período de oito segundos, justamente o tempo que o pulso levou para voltar à forma inicial no exercício da corda fixa e livre.** O pulso que vai e volta e o modo estacionário são a mesma coisa vista de dois jeitos.

---

### E11-3 · a amplitude do ventre (Sears 15.66)
**Tela:** corda forte de 2,20 m no modo fundamental (um ventre), com a seta de velocidade máxima no meio (violeta) e um marcador `v_y,máx = 9,00 m/s`. Cartão DADOS: `m = 3,00 g · L = 2,20 m · F_T = 330 N · v_y,máx (MEIO) = 9,00 m/s · ACHE A AMPLITUDE E A ACELERAÇÃO MÁXIMA`.
**Coluna:**
- E11-3.1 `μ = 3,00·10⁻³/2,20 = 1,36·10⁻³ kg/m ;  v = √(330/1,36·10⁻³) = 492 m/s` [mecânica]
- E11-3.2 `f₁ = v/2L = 492/4,40 = 112 Hz ;  ω = 2π f₁ = 702 rad/s` [mecânica]
- E11-3.3 `MEIO = VENTRE: MHS COM A AMPLITUDE A ,  ẏ_máx = ω A` [ensina]
- E11-3.4 `A = ẏ_máx/ω = 9,00/702 = 12,8 mm` (moldura) [mecânica]
- E11-3.5 `a_máx = ω² A = ω ẏ_máx = 702 · 9,00 = 6,3·10³ m/s²` (moldura) [mecânica]
- E11-3.6 ✓ `kA = (π/L) A = (π/2,20)(0,0128) = 0,018 ≪ 1` [ensina]

**Palco:** E11-3.p1 ("o ventre") o meio da corda sobe e desce com a seta de velocidade; E11-3.p2 ("a aceleração") a seta verde da aceleração máxima aparece nos extremos.

**Fala:**
[curious] Terceiro pedaço das estacionárias: uma corda de três gramas e dois vírgula vinte metros, esticada com trezentos e trinta newtons, vibrando no modo fundamental. No meio, a velocidade transversal máxima é nove metros por segundo. Qual é a amplitude do ventre, e a aceleração máxima?
[thoughtful] **A densidade linear é um vírgula trinta e seis gramas por metro, a velocidade da onda quatrocentos e noventa e dois metros por segundo, e a frequência fundamental é a velocidade sobre dois L: cento e doze hertz. O ômega dá setecentos e dois radianos por segundo.**
[thoughtful] **O meio da corda se move em movimento harmônico simples, então a velocidade máxima é ômega vezes a amplitude. A amplitude é nove sobre setecentos e dois: doze vírgula oito milímetros.** **A aceleração máxima é ômega ao quadrado vezes a amplitude, que é ômega vezes a velocidade máxima: seis mil trezentos metros por segundo ao quadrado.**
[calm] **Conferindo a inclinação: o número de onda vezes a amplitude dá dezoito milésimos, bem pequena, então a aproximação vale.** Quase seiscentas e cinquenta vezes a gravidade, e a corda aguenta.

---

### E12-1 · a corda de piano (Sears 15.40)
**Tela:** corda de piano estilizada de 0,400 m e um espectro de barras (harmônicos n = 1…24, limite de 10 kHz marcado em GEO); as barras nascem uma a uma. Cartão DADOS: `F_T = 800 N · L = 0,400 m · m = 3,00 g · OUVE ATÉ 10 000 Hz`.
**Coluna:**
- E12-1.1 `μ = 3,00·10⁻³/0,400 = 7,50·10⁻³ kg/m` [mecânica]
- E12-1.2 `v = √(800/7,50·10⁻³) = 327 m/s` [mecânica]
- E12-1.3 `f₁ = v/2L = 327/0,800 = 408 Hz` (moldura) [mecânica]
- E12-1.4 `n ≤ 10 000/408 = 24,5 ⇒ n = 24` [mecânica]
- E12-1.5 `HARMÔNICOS ACIMA DO FUNDAMENTAL: 24 − 1 = 23` (moldura) [mecânica]

**Palco:** E12-1.p1 ("os harmônicos") as barras surgem em múltiplos de 408 Hz até cruzar o limite de 10 kHz.

**Fala:**
[curious] Agora um clássico do piano: oitocentos newtons de tensão, quarenta centímetros de corda, três gramas. Qual é a frequência do fundamental, e quantos harmônicos um ouvido de dez mil hertz consegue escutar?
[thoughtful] **Com a massa e o comprimento, a densidade linear dá sete vírgula cinco gramas por metro; jogando a tensão na raiz, a onda corre a trezentos e vinte e sete metros por segundo, e a fundamental fecha em quatrocentos e oito hertz.** Fica entre o sol e o sol sustenido, bem pertinho do sol sustenido.
[calm] **Os harmônicos são múltiplos inteiros dessa fundamental. Dividindo dez mil por quatrocentos e oito, cabem vinte e quatro modos até o limite do ouvido; tirando a fundamental, sobram vinte e três harmônicos audíveis.** São esses harmônicos extras que dão ao piano o timbre que diferencia ele de uma flauta tocando a mesma nota.

---

### E12-2 · afinando um piano (Moysés P4b)
**Tela:** diapasão de 440 Hz ao lado de uma corda de piano; gráfico do batimento (envoltória com a distância de 0,5 s entre máximos, origem em cruzamento inteiro). Cartão DADOS: `DIAPASÃO 440 Hz · BATIMENTOS A CADA 0,5 s · QUE AJUSTE PERCENTUAL NA TENSÃO?`.
**Coluna:**
- E12-2.1 `BATIMENTO A CADA 0,5 s ⇒ f_bat = 1/0,5 = 2 Hz = |f − 440|` [mecânica]
- E12-2.2 `f₁ = (1/2L)√(F_T/μ) ∝ √F_T  ⇒  Δf/f = ½ ΔF_T/F_T` [mecânica]
- E12-2.3 `ΔF_T/F_T = 2 Δf/f = 2 · 2/440 = 0,0091` (moldura) [mecânica]
- E12-2.4 `AJUSTE ≈ 0,91 %` (moldura) [mecânica]
- E12-2.5 ✓ `UM AJUSTE DE 1 % MUDA A NOTA EM 2 Hz: DÁ PARA OUVIR` [ensina]

**Palco:** E12-2.p1 ("o batimento") as duas senoides somam e a envoltória aparece; E12-2.p2 ("o ajuste") o batimento fica mais lento ao se apertar a tensão.

**Fala:**
[curious] Última de piano, e agora com o ouvido. O afinador toca o lá do diapasão, quatrocentos e quarenta hertz, junto com a corda do piano, e escuta o som ficar forte e fraco a cada meio segundo. Que ajuste percentual na tensão deixa a corda afinada?
[thoughtful] **Forte e fraco a cada meio segundo é um batimento de dois hertz: a diferença entre as duas frequências é dois.** **E a frequência da corda é proporcional à raiz da tensão, então a variação percentual da frequência é metade da variação percentual da tensão. É a conta do exercício da sensibilidade.**
[calm] **Isolando a variação da tensão na tela, o ajuste necessário fecha em noventa e um centésimos por cento — para mais ou para menos, porque o batimento só diz o tamanho da diferença, não se a corda está alta ou baixa.** **Menos de um por cento na tensão já muda a nota em dois hertz, e o ouvido percebe na hora.** Por isso o afinador aperta um tiquinho a cravelha e escuta se o batimento fica mais lento ou mais rápido: precisa de ouvido e de paciência.

---

### E13-1 · dispersão: onde a onda anda na metade da velocidade
**Tela:** cadeia de contas (a = 5,0 cm) vista de cima; painel quadrado ω × k com a curva `ω = 2ω₀ sen(ka/2)` e o teto `2ω₀` (origem em cruzamento inteiro): reta tangente na origem (v) e, no ponto pedido, a tangente (v_g, ciano) e a secante (v_φ, âmbar). Cartão DADOS: `CADEIA: a = 5,0 cm · ω₀ = 20 rad/s ⇒ v = ω₀ a = 1,0 m/s · ACHE λ PARA v_g = v/2`.
**Coluna:**
- E13-1.1 `ω = 2ω₀ sen(ka/2) ;  ONDAS LONGAS (ka ≪ 1):  ω ≈ ω₀ a k  ⇒  v = ω₀ a = 1,0 m/s` [mecânica]
- E13-1.2 `v_g = dω/dk = ω₀ a cos(ka/2)` [mecânica]
- E13-1.3 `v_g = v/2  ⇒  cos(ka/2) = 1/2  ⇒  ka/2 = π/3` [mecânica]
- E13-1.4 `k = 2π/3a  ⇒  λ = 2π/k = 3a = 15 cm` (moldura) [mecânica]
- E13-1.5 `ω = 2ω₀ sen(π/3) = 34,6 rad/s ;  k = 41,9 rad/m ;  v_φ = ω/k = 0,83 m/s` [mecânica]
- E13-1.6 ✓ `v_g = 0,50 < v_φ = 0,83 < v = 1,00 m/s` [ensina]

**Palco:** E13-1.p1 ("a curva") a curva ω(k) nasce com a tangente de v; E13-1.p2 ("o ponto") o ponto λ = 3a e as duas retas aparecem; E13-1.p3 ("na cadeia") um grupo de ondas anda pela cadeia mais devagar que as cristas.

**Fala:**
[curious] Agora o desafio que ficou do vídeo de dispersão: numa cadeia de contas com cinco centímetros entre elas, em que comprimento de onda o grupo anda na metade da velocidade das ondas longas? **Para ondas longas, a velocidade é ômega zero vezes a distância entre as contas: um metro por segundo.**
[thoughtful] **A velocidade de grupo é a inclinação da curva de dispersão, a derivada de ômega em relação ao número de onda, que traz um fator cosseno dependendo do produto do número de onda pelo espaçamento entre as contas.** **Para ela cair à metade da velocidade das ondas longas, esse cosseno precisa valer meio, o que trava o argumento dele em pi sobre três.** **Isolando o número de onda na tela, descobrimos que o comprimento de onda é exatamente três vezes o espaçamento entre as contas: quinze centímetros.**
[calm] **Conferindo as três velocidades: o grupo anda a meio metro por segundo, as cristas a zero vírgula oitenta e três, e as ondas longas a um metro por segundo.** A ordem é essa: quanto mais curta a onda, mais devagar o grupo.

---

### E13-2 · dispersão no mar: a ondulação que viaja dias
**Tela:** mapa esquemático (esquema, sem escala): tempestade à esquerda, praia à direita, `3 000 km`; ondulação com λ = 100 m. Cartão DADOS: `ÁGUA FUNDA: ω² = g k · λ = 100 m · TEMPESTADE A 3 000 km`.
**Coluna:**
- E13-2.1 `ω = √(g k) ⇒ v_g = dω/dk = ½√(g/k) = ½ ω/k = ½ v_φ` [mecânica]
- E13-2.2 `k = 2π/100 = 0,0628 rad/m ;  v_φ = √(g/k) = √(9,8/0,0628) = 12,5 m/s` [mecânica]
- E13-2.3 `v_g = ½ v_φ = 6,24 m/s ;  T = λ/v_φ = 8,0 s` (moldura) [mecânica]
- E13-2.4 `t = 3 000 000 m/6,24 m/s = 4,8·10⁵ s = 5,6 dias` (moldura) [mecânica]
- E13-2.5 ✓ `PERÍODO DE 8 s: ONDULAÇÃO TÍPICA DE TEMPESTADE DISTANTE` [ensina]

**Palco:** E13-2.p1 ("a metade") as cristas ultrapassam o grupo; E13-2.p2 ("os dias") o cronômetro corre de 0 a 5,6 dias com o grupo atravessando o mapa.

**Fala:**
[curious] E agora a dispersão no mar. Uma tempestade a três mil quilômetros da praia manda ondas de cem metros de comprimento de onda. Em quanto tempo a ondulação chega? **Na água funda, o quadrado da frequência angular é a aceleração da gravidade vezes o número de onda. Derivando essa relação, a velocidade de grupo sai exatamente igual à metade da velocidade de fase.**
[thoughtful] **Para um comprimento de onda de cem metros, a velocidade de fase dá doze vírgula cinco metros por segundo, o período fecha em oito segundos, e o grupo avança na metade disso: seis vírgula vinte e quatro metros por segundo.** As cristas nascem atrás do pacote, atravessam correndo e somem na frente.
[calm] **E quem carrega a energia até a praia é o grupo: atravessar os três mil quilômetros a essa velocidade leva quase meio milhão de segundos, ou seja, cinco vírgula seis dias.** É assim que o surfista sabe, pela previsão, que a ondulação chega daqui a quase uma semana.

---
### S1 · a receita de volta e a Física Dois
**Tela:** o cartão da receita (H2) reaparece; as treze etiquetas do A1 acendem uma a uma com o ✓ turquesa e, ao lado de cada uma, a ferramenta que ela usou (`v = √(F_T/μ)`, `v = λf`, `y = A cos(kx − ωt + φ)`, `∂²y/∂t² = v² ∂²y/∂x²`, `P̄ = ½ μ v ω² A²`, `ρ`, `τ`, `Δr`, `θ`, `fₙ = n v/2L`, `v_g = dω/dk`). A faixa final: `O MEIO MANDA NA VELOCIDADE · A FONTE MANDA NA FREQUÊNCIA`.
**Coluna:** S1.1 a S1.3 (três frases, uma por gatilho).

**Fala:**
[thoughtful] Fechando o módulo. **Olha o caminho que a gente fez: ler a onda, o tsunami, a corda de vinte metros, o fio de aço, a corda que acelera o pulso, os fios emendados, a parede, a potência, a formiga, a cuba, os modos da corda, o piano e a dispersão. Treze problemas, e em todos a mesma frase: o meio manda na velocidade e a fonte manda na frequência.**
[calm] **E um aviso para a vida: toda fórmula de onda em corda supõe inclinações pequenas. Quando o produto do número de onda pela amplitude chega perto de um, o físico confere antes de confiar.**
[happy] **E parabéns: com este vídeo você fechou o módulo de ondas mecânicas, de pulso até a dispersão, passando pelas duas fontes e pelos modos de uma corda presa.** A Física Dois inteira está sendo montada aqui, na ordem de um curso de graduação.

---

### S2 · CTA e prévia do próximo vídeo
**Tela:** logo + `PRÓXIMO VÍDEO` + `SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS` (cartão). Prévia: corda deitada, dois pulsos de sinais opostos vindo de lados contrários se cruzam sem se perturbar (como na "corda de mentira") e, depois, o pulso que bate na parede se soma com o refletido formando nós parados. Caixa `INSCREVA-SE · SINO`. Um minicartão `DESAFIO: E SE OS DOIS PULSOS FOREM IGUAIS E PARA O MESMO LADO?`.
**Coluna:** nenhuma.

**Fala:**
[curious] **No próximo vídeo começa o módulo de superposição e ondas estacionárias: o que acontece quando dois pulsos se encontram na mesma corda, e a teoria completa dos modos de vibração, com o batimento e o som de instrumentos.** Os modos que você viu hoje no piano são só o aperitivo.
[happy] **Se esse vídeo te ajudou, deixa o seu like, se inscreve no canal e ativa o sininho. Compartilha com quem está estudando ondas.** **E me conta nos comentários qual exercício foi o mais difícil: o da formiga, o da corda pendurada, o do piano ou o da cuba?** Até o próximo vídeo.

---
## (c) Matemática linha a linha

Tudo conferido em `verificacao/verifica_24e1.py` (**144/144 OK**, saída em `verificacao/saida.txt`; rodar com `python3 verifica_24e1.py`, precisa de sympy, numpy e scipy). g = 9,8 m/s². As linhas da coluna de cada âncora em (b) são a conta inteira na tela; aqui ficam as passagens de apoio, as hipóteses e a plausibilidade.

**C1. Ler a função de onda (E1, Sears 15.8 e 15.9).** y = 6,50 mm · cos 2π(x/0,280 m − t/0,0360 s): A = 6,50 mm, λ = 0,280 m, T = 0,0360 s ⇒ f = 27,78 Hz, k = 2π/λ = 22,44 rad/m, ω = 2π/T = 174,5 rad/s, v = λ/T = 7,778 m/s = ω/k (a função de onda tem x e t com sinais opostos: anda para +x). Substituída em ∂²y/∂t² = v² ∂²y/∂x²: −ω² y = v²(−k²) y ⇒ (ω/k)² = 60,5 m²/s² = 7,778² (sympy: o resíduo é zero). 15.9 (confirmado no livro, com o sinal +): (a) A cos(kx + ωt) e (b) A sen(kx + ωt) satisfazem com v = ω/k; **(c) A(cos kx + cos ωt) não satisfaz** (ÿ = −ω² cos ωt contra v² y″ = −ω² cos kx, resíduo ≠ 0 para qualquer v). (d) para (b): v_y = ωA cos(kx + ωt), a_y = −ω² y. v_y,máx = ωA = 1,13 m/s ≪ v.

**C2. Tsunami (E2, Sears 15.3 e 15.12).** v = λ/T = 800 km/3 600 s = 222,2 m/s = 800 km/h. Com A = 1,0 m (valor típico no mar aberto, suposição minha): v_y,máx = ωA = (2π/3 600)(1,0) = 1,745 mm/s; v_y,máx/v = ωA/(ω/k) = kA = 2π/800 000 = 7,85·10⁻⁶. kA é a inclinação máxima da onda; v_y,máx = v ⇔ A = λ/2π (inclinação de 45°, que o livro pergunta no 15.12c: "igual quando kA = 1; menor quando kA < 1; maior quando kA > 1"). ✓ **externo**: v = √(gD) ⇒ D = v²/g = 5,04 km (ondas longas em água rasa; fora dos livros do módulo, ver decisão 5).

**C3. A corda de 20 m (E3, Moysés cap. 5 P1).** μ = 2,0/20 = 0,10 kg/m; v = √(10/0,10) = 10 m/s; λ = v/f = 2,0 m; ω = 2πf = 10π rad/s; k = π rad/m. y = A cos(ωt − kx + φ), y(0, 0) = 1,5 cm ⇒ cos φ = 1/2 ⇒ φ = ±π/3. **O enunciado não diz se a ponta está subindo ou descendo**; subindo: ẏ(0,0) = −Aω sen φ > 0 ⇒ φ = −π/3 ⇒ **y = 0,030 cos(10πt − πx − π/3) m**, idêntico ao gabarito do livro (0,03 cos(πx − 10πt + π/3), cosseno é par; sympy confere). Descendo daria φ = +π/3. Válida para x/v ≤ t ≤ 2,0 s (a onda chega a 20 m em 2,0 s). P̄ = ½ μ v ω² A² = ½(0,10)(10)(10π)²(0,030)² = **0,444 W** (gabarito: 0,44 W); equivalente: ½√(μF_T) ω² A². Plausibilidade: kA = 0,094 ≪ 1, v_y,máx = 0,94 m/s.

**C4. Fio de aço e sensibilidade (E4, Sears 15.17 e Moysés P4a).** F_T = 54,0·9,8 = 529,2 N (peso do fio desprezado); v = 3,80/0,0492 = 77,24 m/s; μ = F_T/v² = 0,08871 kg/m; m = μL = **0,337 kg**; m = F_T t²/L. P4(a): v = (F_T/μ)^½ ⇒ dv/v = ½ dF_T/F_T (sympy). Erros (suposições minhas: ΔM = ±0,3 kg ⇒ 0,5 %; Δt = ±0,0005 s ⇒ 1,0 %): Δm/m = ΔF_T/F_T + 2Δt/t = 0,5 + 2,03 = 2,5 % ⇒ **±0,009 kg**. Peso do fio: 0,337·9,8 = 3,30 N = 0,62 % da tensão embaixo (a tensão média é 0,3 % maior), menor que o erro do tempo. Plausibilidade: aço 7 800 kg/m³ ⇒ área m/(ρL) = 1,14·10⁻⁵ m² ⇒ diâmetro 3,8 mm; tensão de tração 46 MPa, bem abaixo do limite do aço.

**C5. A corda pesada e o pulso que acelera (E5, Sears 15.20, Q15.12).** μ = 3,00 kg/6,00 m = 0,500 kg/m; altura s a partir da massa de 0,500 kg: F_T(s) = mg + μgs. s = 0: 4,9 N, v = 3,130 m/s; s = 3,0: 19,6 N, 6,261 m/s; s = 6,0: 34,3 N, 8,281 m/s. (d) A tensão no meio é a média das pontas (F_T é linear); a velocidade no meio não é a média das velocidades (6,26 contra 5,71): v é a raiz da tensão. Tempo: ds/dt = √(g(s + s₀)), s₀ = m/μ = 1,00 m ⇒ t = (2/√g)[√(L + s₀) − √s₀] = 0,6389·(2,6458 − 1) = **1,05 s** (conferido pela integral numérica e por **simulação da equação μ ∂²y/∂t² = ∂/∂s(F_T ∂y/∂s)** com um pulso gaussiano estreito: chegada igual à teoria dentro de 3 %). Corda sem massa (s₀ → 0): v = √(gs) ⇒ s(t) = gt²/4 (conferido: (ds/dt)² = g s), **a = g/2 constante**, t = 2√(L/g) = **1,565 s** para L = 6,0 m. Hipóteses: (i) a equação com tensão variável é μ ÿ = F_T ÿ_ss + (dF_T/ds) y_s (termo extra), e a velocidade local √(F_T/μ) vale para um pulso curto em relação à distância à ponta (na vizinhança da ponta livre, s ≲ g τ² com τ a duração do pulso, o pulso deixa de ser "curto": por isso o pulso usado é fino e a simulação parte de s = 0,6 m); (ii) a massa da ponta é tratada como pontual e fixa (o balanço do pêndulo não entra, ângulos pequenos). O gancho do H1 usa os tempos s(t) = gt²/4: 0,639; 0,904; 1,107; 1,278; 1,429; 1,565 s a cada metro.

**C6. Três fios em série (E6, Sears 15.51).** v₁ = √(F_T/μ₁), v₂ = v₁/2, v₃ = 2v₁; t = L/v₁ (1 + 2 + ½) = 3,5 L√(μ₁/F_T); a soma não depende da ordem. Ampliação (coeficientes do vídeo de reflexão e transmissão, que equivalem às respostas do Moysés P11 d): ρ = (v_sai − v_entra)/(v_entra + v_sai), τ = 2v_sai/(v_entra + v_sai). 1→2: ρ = −1/3, τ = 2/3; 2→3: ρ = +3/5, τ = 8/5. Energia que passa em cada emenda t = 4v_a v_b/(v_a + v_b)² = (Z_sai/Z_entra)τ² (com Z ∝ 1/v): 8/9 e 16/25; produto 128/225 = 56,9 % (1ª passagem; o vai e vem de reflexões no fio do meio, que somaria mais, fica de fora); cada emenda confere r + t = 1. Amplitude final τ₁₂τ₂₃ = 16/15 = 1,07 > 1 (a onda sai num fio mais leve com mais amplitude e menos energia: P̄ ∝ Z A²). Na ordem 1, 3, 2: τ = (4/3)(2/5) = 8/15 (amplitude muda) e, curiosamente, a energia da 1ª passagem é a mesma 128/225 (conferido; coincidência da escolha 4 e 1/4, **não vai para a tela**).

**C7. O pulso e as paredes (E7, Moysés P2b e P9).** v = 10 m/s; extremidade móvel: y_mão(t) = 0,20 t (0 ≤ t ≤ 0,5 s), 0,10 − 0,10(t − 0,5) (0,5 ≤ t ≤ 1,5 s). Corda semi-infinita: y(x, t) = y_mão(t − x/v). **t = 1,7 s:** pulso de 2,0 m (0) a 12,0 m (+10 cm) a 17,0 m (0), frente de 5 m e cauda de 10 m (coincide com o gabarito do livro). **t = 2,6 s**, extremidade fixa em 20 m, método das imagens: y = y_mão(t − x/v) − y_mão(t − (40 − x)/v): zeros em 11, 17 e 20 m, **pico de +3,0 cm em 14 m, vale de −2,0 cm em 19 m** (gabarito do livro: figura com o pico em 14 e o vale em 19; medido no script). P9: fixa em 0, livre em l; reflexão livre = mesmo sinal, orientação espelhada; fixa = inverte e espelha; a distância percorrida por um ponto do pulso até voltar ao mesmo lugar e orientação é 2l (invertido) e 4l (original): **4l/v = 8,0 s** (l = 20 m, v = 10 m/s), igual à resposta do livro e conferido por simulação em malha (volta à forma inicial com erro < 6 % do pico, discretização, e invertida em 2l/v = 4,0 s). 4l/v é o período do modo fundamental da corda fixa–livre (f = v/4l = 0,125 Hz): só a pista, o módulo seguinte desenvolve.

**C8. Potência (E8, Sears 15.22 e 15.63).** 15.22: μ = 3,00 g/0,800 m = 3,75 g/m, v = √(25,0/3,75·10⁻³) = 81,65 m/s, ω = 754 rad/s, √(μF_T) = 0,3062 kg/s, ω²A² = 1,455 m²/s², **P̄ = 0,223 W**, A/2 ⇒ P̄/4 = **55,7 mW**; energia por período P̄/f = 1,86 mJ; kA = 2π(0,0016)/0,680 = 0,0148. 15.63: μ = 0,750 g/m (F_T = μv² = 0,675 N), ω = 2πv/λ = 942,5 rad/s, A = √(2P̄/(μvω²)) = **7,07 cm**; v → 2v com λ fixo ⇒ f e ω dobram, P̄ ∝ μ v ω² ∝ v³ ⇒ ×8 = **400 W** (sem fixar a tensão como dado: a tensão passa a 4F_T). **⚠ kA = 2π(0,0707)/0,200 = 2,22 ⇒ inclinação máxima atan(2,22) = 66°: a aproximação de ângulo pequeno quebra** (o livro não avisa); a conta é feita e comentada. É o único exercício em que a conferência do passo ④ contraria o resultado.

**C9. A formiga sem peso (E9, Sears 15.52).** Na crista, a formiga fica sem peso quando a corda acelera para baixo com a = g: ω²A = g (ÿ = −ω² y para y = A cos(kx − ωt) e a equação de onda dá o mesmo: ÿ = v² y″ = −v²k²y, v²k² = ω²). A_mín = g/ω² = gλ²μ/(4π²F_T) (substituindo ω = 2πv/λ, v = √(F_T/μ); sympy). Unidade: (m/s²)(kg/m)(m²)/N = m. Números (escolhidos por mim): F_T = 100 N, μ = 10,0 g/m, λ = 1,00 m ⇒ v = 100 m/s, f = 100 Hz, ω = 628,3 rad/s ⇒ **A_mín = 24,8 μm**, kA = 1,56·10⁻⁴ ≪ 1; f → 2f ⇒ A_mín/4; na bancada da série (f = 0,50 Hz) daria 0,99 m (absurdo, pela comparação). Hipótese do livro: a massa da formiga não perturba a corda.

**C10. A cuba e as duas fontes (E10).** *Refração* (dados da cuba do vídeo de reflexão e transmissão; incidência de 45° escolhida por mim): f = 5,0 Hz; λ₁ = 6,0 cm, λ₂ = 3,0 cm; sen θ₁/sen θ₂ = λ₁/λ₂ = v₁/v₂ (hipotenusa comum, Moysés 6.7.3); sen θ₂ = 0,707·0,50 = 0,354 ⇒ θ₂ = 20,7°; raso → fundo: sen θ_c = v₂/v₁ = 0,50 ⇒ θ_c = 30°. *Duas fontes* (Moysés cap. 6 P9): λ = 340/20 000 = 1,70 cm; d = 10,2/3 = 3,40 m = 200λ; r_A = √(d² + x²), r_B = √(4d² + x²); Δr(0) = d = 200λ (máximo em O); Δr = (200 − m/2)λ para m = 1…4 ⇒ **raízes exatas 0,3407 (mín.), 0,4829 (máx.), 0,5928 (mín.), 0,6860 m (máx.)**; aproximação x ≪ d: Δr ≈ d − x²/4d ⇒ x = √(2mλd) = 0,340√m ⇒ 0,340; 0,481; 0,589; 0,680 m (erro < 1 %). Razão de intensidades: amplitude esférica A ∝ 1/r; perto de O, (1/d + 1/2d)²/(1/d − 1/2d)² = **9** (exata em O; em x = 0,34 m, 9,09); o mínimo vale 1/3 do máximo em amplitude, não zero (as amplitudes são diferentes). *1/r²* (Sears 15.26): I r² = const ⇒ r = 7,5√(0,11/1,0) = **2,49 m**, 5,01 m mais perto; P = 4πr²I = **77,7 W** (nos dois raios). Sears 15.25 (jato) fica de reserva: r = 30√(10/10⁻³) = 3,0 km; I(2r) = 0,25 mW/m²; P = 113 kW.

**C11. Ondas estacionárias (E11).** *Sears 15.58:* fₙ = n f₁, 780 − 624 = 156 Hz = f₁, n = 4, λ₁ = 2L = 1,60 m, v = 249,6 m/s (250), F_T = μv² = 467,3 N (conferido: √(F_T/μ) = 249,6). *Moysés P8:* l = (2n+1)λ/4, νₙ = (2n+1)v/4l: 0,125; 0,375; 0,625 Hz (l = 20 m, v = 10 m/s); 1/ν₀ = 8,0 s = 4l/v (casa com o E7-2). *Sears 15.66:* μ = 1,364 g/m, v = 491,9 m/s, f₁ = 111,8 Hz, ω = 702,7 rad/s, A = 9,00/702,7 = 12,8 mm, a_máx = ω ẏ_máx = 6,32·10³ m/s², kA = (π/L)A = 0,018.

**C12. Piano e afinação (E12).** *Sears 15.40:* μ = 7,50 g/m, v = 326,6 m/s, f₁ = 408,3 Hz, n_máx = ⌊10 000/408,3⌋ = 24, 23 acima do fundamental. *Moysés P4b:* f ∝ √F_T ⇒ ΔF/F = 2Δf/f = 2·2/440 = 0,91 %.

**C13. Dispersão (E13).** *Cadeia:* ω = 2ω₀ sen(ka/2), v = ω₀a = 1,0 m/s, v_g = ω₀a cos(ka/2) = v/2 ⇒ ka/2 = π/3 ⇒ λ = 3a = 15 cm; ω = 34,6 rad/s, k = 41,9 rad/m, v_φ = 0,827 m/s (v_g < v_φ < v). *Água funda:* ω² = gk ⇒ v_g = ½ v_φ; λ = 100 m: v_φ = 12,5 m/s, T = 8,0 s, v_g = 6,24 m/s, t = 3 000 km/v_g = 4,8·10⁵ s = 5,6 dias.

**Plausibilidade geral:** pulsos e amplitudes pequenas em cordas de bancada; o único caso fora do limite (Sears 15.63) é sinalizado de propósito; os dados do tsunami e da cuba são reais; as incertezas do E4 são suposições minhas, marcadas.

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | O que diz | Entra? | Onde / por quê |
|---|---|---|---|
| Moysés cap. 5 P1 (p. 120) | corda 20 m, 2 kg, 10 N, 3 cm, 5 Hz, y₀ = 1,5 cm: v, λ, y(x,t), I | **Entra, literal** | E3-1, E3-2 (a ambiguidade da fase explicada) |
| Moysés cap. 5 P2 (p. 120) | pulso formado pela mão, formas em t = 1,7 s e 2,6 s com a ponta amarrada | **Entra, literal** (a no vídeo de pulsos, b aqui) | E7-1 (as duas formas, inclusive a de 1,7 s para dar o contexto) |
| Moysés cap. 5 P3 (p. 120) | bloco na água, v cai a 95,5 % | Fora | já resolvido no vídeo de pulsos |
| Moysés cap. 5 P4(a) (p. 120) | Δv/v = ½ ΔT/T | **Entra** | E4-2 |
| Moysés cap. 5 P4(b) | afinação por batimento (0,5 s) | **Entra** | E12-2 |
| Moysés cap. 5 P5 (p. 120) | água profunda v_g = ½ v_φ | Fora (variante entra) | resolvido no vídeo de dispersão; o E13-2 usa o mesmo resultado numa ondulação de 100 m |
| Moysés cap. 5 P6, P10 | superposição de ondas; energia do modo n | Fora | módulo de superposição e ondas estacionárias |
| Moysés cap. 5 P7, P8 (p. 121) | corda de violino; corda fixa–livre, modos | **P8 entra**; P7 fora | E11-2 (P8); P7 é parente do E12-1 |
| Moysés cap. 5 P9 (p. 121) | corda fixa–livre, pulso triangular, tempo de volta = 4l/v | **Entra, literal** | E7-2 |
| Moysés cap. 5 P11, P12 (p. 121) | junção de duas cordas, ρ e τ, refletividade | Fora (resolvidos no vídeo de reflexão) | E6-2 usa o resultado em três fios, sem refazer a dedução |
| Moysés cap. 6 P9 (p. 153) | duas fontes sonoras de 20 kHz, mínimos, máximos e razão de intensidades | **Entra, literal** | E10-2, E10-3 |
| Moysés cap. 6 P8 (p. 153) | lente plano-convexa por Huygens | Fora | ótica/Huygens: fora do módulo |
| Moysés §5.2–5.4, §5.6, §6.5–6.8 | teoria das ondas, reflexão, 2D | Usados como ferramenta | H2 (ferramentas), E6-2, E10 |
| Sears 15.8, 15.9 (p. 146) | ler a função; quais satisfazem a equação | **Entram** | E1-1, E1-2 (aquecimento 1) |
| Sears 15.3, 15.12 (p. 146) | tsunami; v da onda × v da partícula | **Entram** | E2-1, E2-2 (aquecimento 2) |
| Sears 15.17 (p. 147) | fio de aço com bloco, pulso, massa do fio | **Entra, literal** | E4-1 |
| Sears 15.20 + Q15.12 (p. 147 e 145) | corda pesada pendurada com carga, v em cada ponto, tensão média | **Entram, literais** | E5-1, E5-2 (paga o gancho do H1) |
| Sears 15.51 (p. 149) | três fios em série, tempo | **Entra** | E6-1 (E6-2 amplia com ρ e τ) |
| Sears 15.22 (p. 147) | corda de piano, potência | **Entra, literal** | E8-1 |
| Sears 15.63 (p. 150) | potência e amplitude; v dobra | **Entra, com ⚠** | E8-2 |
| Sears 15.52 (p. 149–150) | formiga sem peso | **Entra, literal (simbólico + números)** | E9-1, E9-2 |
| Sears 15.26 (p. 147) | fonte pontual, limite da dor | **Entra, literal** | E10-3 |
| Sears 15.25, 15.27 (p. 147–148) | 1/r², jato; hora de som | Fora (reserva) | a conta do 15.25 está em C10; o 15.26 já cobre o 1/r² (decisão 8) |
| Sears 15.1–15.7, 15.10, 15.11, 15.13–15.16, 15.18, 15.19, 15.21, 15.23, 15.24, 15.28, 15.29 | variantes de v = λf, funções de onda, tensões, potência, 1/r² | Fora | repetem o padrão dos exercícios escolhidos; 15.18 e 15.53 são parentes do E4; 15.23–15.24 e 15.28–15.29 do E8 |
| Sears 15.30–15.35 | pulsos refletidos e cruzando (desenhos) | Fora | desenhos, não contas; o E7-1 já cobre uma reflexão completa |
| Sears 15.40, 15.58, 15.66 | corda de piano; duas frequências consecutivas; amplitude do ventre | **Entram** | E12-1, E11-1, E11-3 |
| Sears 15.36–15.39, 15.41–15.47, 15.54–15.57, 15.61–15.62, 15.64–15.65, 15.67–15.75 | demais de ondas estacionárias, modos, cordas de instrumentos | Fora | módulo de superposição e ondas estacionárias |
| Sears 15.50 (viga) | dois cabos, intervalo de chegada dos pulsos | Fora | mecânica estática + tensão; parente do E4 |
| Sears Q15.2, Q15.11, Q15.13 | tensão e tempo; descontinuidade; transferência de energia | Fora | já usadas nos vídeos de pulsos, reflexão e energia |
| Sears cap. 16 (som) | interferência de duas fontes, intensidade | Fora | módulo de som; o E10-2 é o mesmo fenômeno com o P9 do Moysés |
| Feynman §47-4, §48 | ondas e interferência (consulta) | Consulta | sem uso direto |
| Schroeder (térmica) | — | **Não se aplica** | o módulo 2.4 não tem parte térmica (decisão 9) |

O que **não** está nos livros e foi feito aqui (conferido no script): o desenvolvimento das cinco ferramentas com a mesma receita, a conta da sensibilidade com os erros (E4-2), o tempo exato e a aceleração g/2 do pulso (E5-2, o gancho), a amplitude e energia nas emendas encadeadas (E6-2), a imagem do poste e o P2(b) com a corda de mentira (E7-1), o ⚠ da inclinação no 15.63 (E8-2), a refração com o ângulo crítico e as raízes exatas de P9 (E10).

### Matriz tópico × exercício (todos os assuntos aprendidos no módulo)

Os onze tópicos do módulo (agrupados a partir dos cinco vídeos T1–T5; conferir com a lista do Kaio, decisão 15) mais as ondas estacionárias (pedido extra):

| # | Tópico | Vídeo | Exercícios que o usam |
|---|---|---|---|
| 1 | Pulso e f(x ∓ vt) | T1 | E5 (pulso que acelera), E7-1, E7-2 |
| 2 | Velocidade √(F_T/μ) e sensibilidade | T1/T2 | E3-1, E4-1, E4-2, E5, E6-1, E9, E11-1, E12-1 |
| 3 | Onda senoidal (λ, k, ω, fase) | T2 | E1-1, E2, E3-2, E9, E11-3 |
| 4 | Equação de onda e kA ≪ 1 | T2 | E1-2, E5-2 (tensão variável), E9, E8-2 (⚠) |
| 5 | Energia e potência | T3 | E3-2 (I), E8-1, E8-2 |
| 6 | Intensidade e 1/r² | T3/T4 | E10-2, E10-3 |
| 7 | Reflexão fixa e livre | T4 | E7-1, E7-2, E11-2 |
| 8 | Transmissão (ρ, τ, impedância) | T4 | E6-1, E6-2 |
| 9 | Refração e ondas 2D | T4 | E10-1 |
| 10 | Interferência de duas fontes | T4 | E10-2 |
| 11 | Dispersão e velocidade de grupo | T5 | E13-1, E13-2 |
| + | Ondas estacionárias, modos e batimento | 2.5 (pedido do Kaio) | E11-1, E11-2, E11-3, E12-1, E12-2 |

Nenhum tópico fica sem exercício. A v1 não tinha o 11 nem as estacionárias.

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

| Vídeo | Trata | Aqui |
|---|---|---|
| **2.4-T1** (yt_0086 · EP. 14) Pulsos e ondas progressivas | y = f(x − vt), v pelo impulso, v_y = −v ∂y/∂x, slinky, desafio da corda pendurada | E1/E2/E7-1 usam as ferramentas; o E5 **resolve o desafio** que o vídeo deixou; não refaz o impulso nem o slinky |
| **2.4-T2** (yt_0087 · EP. 15) Equação de onda em cordas | senoide, λ, k, ω, fase, ∂²y/∂t² = v² ∂²y/∂x², Newton no pedaço de corda | E1-2, E3-2 e E9 aplicam; a corda pesada (E5) estende a equação (com tensão variável) sem refazer a dedução |
| **2.4-T3** (yt_0088 · EP. 16) Energia, potência e intensidade | P = −F_T y_x y_t, P̄ = ½μvω²A², varal, quatro cordas | E3 e E8 aplicam a fórmula; não refazem a dedução |
| **2.4-T4** (yt_0089 · EP. 17) Reflexão, transmissão e 2D | extremidade fixa/livre, junção ρ e τ, impedância, cuba, 1/r², duas fontes | E6-2, E7 e E10 aplicam; a dedução de ρ e τ (Moysés P11, P12) não é refeita |
| **2.4-T5** (yt_0090 · EP. 18) Dispersão e velocidade de grupo | cadeia dispersiva, v_φ × v_g, água, desafio λ = 3a | **Integrado (v1.1):** E13-1 resolve o desafio λ = 3a; E13-2 é a variante da ondulação no mar; não refaz a dedução de v_g |
| **2.1–2.3** (oscilações) | MHS, amortecidas e forçadas, acopladas | só como pré-requisito (E3-2 usa a fase e a velocidade da partícula; o ẏ é a mesma notação do ponto) |
| **Módulo 2.5** (superposição e ondas estacionárias) | pulsos que se somam, modos, batimento acústico, P4(b), P7, P8, 15.36–15.47 | Só **exercícios** de estacionárias, modos e batimento (E11, E12); a teoria (superposição, nós e ventres deduzidos) fica para o módulo, o S2 faz a prévia |
| **Módulo 2.6** (som) | intensidade do som, Doppler, Sears cap. 16 | o E10-2 e E10-3 usam som só como exemplo de onda 3D; nada de decibéis nem de Doppler |
| **Eletromagnetismo** | ondas EM | só 2 frases de comparação (E6-2 cabo, E10-1 luz no vidro) |

---

## (f) Duração e decisões

**Contagem** (`fonte/contagem.txt`): **6.224 palavras ≈ 34:34** a 3 palavras/s, **154 gatilhos** em 33 âncoras, todos os intervalos entre 5 e 40 s (maior: 76 palavras ≈ 25 s, no A1); tabela por âncora em `fonte/contagem.txt`, gerada por `fonte/conta_fala.py`. Com o refino (+10 a 20 %) fica em ≈ 38 a 41 min, dentro do teto de 45 min que o Kaio deu. Sem os três blocos novos eram 28:16 (v1). Sem corte de âncora (regra "sempre completo"). As marcas `[EM×SUP n]` na fala são só marcadores desta proposta: saem na narração.

**Decisões que dependem do Kaio** (recomendação em negrito; valem por padrão se você não responder):
1. **Número e EP:** yt_0091 · FÍSICA II · EP. 19 (provisórios, da tabela de numeração e do seu pedido). **Confirmar.**
2. **Gancho da corda pendurada** (`A ONDA ACELERA SOZINHA NUMA CORDA PENDURADA?`), pago no E5-2 com a aceleração g/2. É o desafio que o vídeo de pulsos deixou no ar. Alternativa: abrir com a formiga sem peso. **Recomendo a corda pendurada: fecha uma promessa pública.**
3. **Escada de treze exercícios** (≈ 34 min brutos), com o conteúdo completo: dois aquecimentos (E1, E2) e depois Moysés P1, Sears 15.17 + P4a, 15.20 + Q15.12, 15.51, Moysés P2b + P9, Sears 15.22 + 15.63, 15.52, a cuba (refração, Moysés cap. 6 P9, Sears 15.26), as estacionárias (15.58, P8, 15.66), o piano (15.40, P4b) e a dispersão. **Recomendo manter todos.**
4. **Moysés = os mais difíceis, Sears = base.** Aqui o Moysés cobre P1, P2b, P4a, P9 (cap. 5) e P9 (cap. 6); os mais difíceis em conta são E5-2 (integral), E7-1 (corda de mentira) e E10-2 (expansão). O Sears dá o resto. Os P11 e P12 do Moysés e o P5 já foram usados nos vídeos de reflexão e dispersão.
5. **Dado externo do tsunami** (a profundidade v²/g ≈ 5 km, ✓ do E2-1). É a única linha fora dos livros do módulo. **Recomendo manter (é o ✓ de plausibilidade).** Alternativa: tirar a linha E2-1.4 e a última frase da fala.
6. **Dispersão e estacionárias ENTRARAM (resolvida pelo Kaio, 2026-12-06).** O desafio λ = 3a (λ = 15 cm) é o E13-1 e há uma variante no mar (E13-2); as estacionárias são o E11 e o E12.
7. **⚠ do Sears 15.63** (kA = 2,2): o vídeo mostra o número do livro e mostra por que não dá para confiar. **Recomendo manter** (é a única checagem do passo ④ que contraria um resultado).
8. **Sears 15.25 (jato) fica de fora** (a conta está em C10, reserva). **Recomendo não incluir:** o 15.26 já cobre o 1/r².
9. **Schroeder** não é usado: o módulo não tem parte térmica. Se você quiser uma ponte térmica (ondas de calor? sem sentido), diga.
10. **Três erros do gabarito do Moysés** apareceram no módulo de acopladas; aqui o gabarito do cap. 5 confere com as nossas contas (P1, P2b, P4a, P9). Do P9 do cap. 6 não conferi o gabarito (fica na página seguinte do livro); o resultado vem do script. A tela mostra só o resultado certo.
11. **CTA:** "No próximo vídeo começa o módulo de superposição e ondas estacionárias" (série numerada) com a prévia dos dois pulsos se cruzando. **Recomendo.**
12. **Venda do curso** no S1 ("a Física Dois inteira está sendo montada aqui, na ordem de um curso de graduação") e no A1 (os módulos acesos). **Confirmar o tom.**
13. **Comparações:** ensino médio 2 e Eletromagnetismo 2 (limite 5 em cada). **Recomendo.**
14. **3D:** nenhuma cena Three.js com câmera; aparatos em camada ortográfica (corda pendurada, fio com bloco, cuba), `solido_3d: nenhum do arsenal Blender`.
15. **Os onze tópicos da matriz** foram agrupados por mim a partir dos vídeos T1–T5 (e as estacionárias entram como pedido extra). **Confirmar** se a lista do módulo que você tem é essa; se for outra, ajusto a matriz sem mexer nos exercícios.
16. **Estacionárias antes do módulo 2.5:** os E11 e E12 são só exercícios (modos, frequências, batimento), sem a dedução de nós e ventres, e o S2 diz que a teoria vem a seguir. **Recomendo.** Alternativa: mandar E11/E12 para o vídeo de estacionárias.
