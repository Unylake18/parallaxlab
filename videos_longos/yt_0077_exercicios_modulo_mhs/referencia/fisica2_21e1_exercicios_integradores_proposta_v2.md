# Proposta v2 · Física II 2.1-E1 · Exercícios do módulo: movimento harmônico simples
**yt_0077 · FÍSICA II · EP. 05** (números provisórios, combinados com a thread do 2.1-T4, que fica com yt_0076 · EP. 04) · Atlas F2-2.1-E1 · exercícios · conteúdo completo · 2026-11-30

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Irmãos: T1 (yt_0073, massa–mola e equação), T2 (yt_0074, energia, fase e superposição), T3 (yt_0075, pêndulos), T4 (yt_0076, pequenas oscilações, em planejamento em paralelo). Fundo 43 "fio de luz" parado, retícula 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, **esquema fixo à esquerda e álgebra à direita** (molde dos integradores), paleta da §2 do padrão, superposição na família laranja.

Pedidos do Kaio: "se passar dos 30 min não tem problema, importante cobrir tudo, consultar Sears, Moysés, e fazer um vídeo completo explicativo, didático completo" (2026-11-29). Sobre a v1: "os de ensino médio precisam ser difíceis também, nível Fuvest, ITA, IME, EsPCEx; no Sears tem uns que são MUITO fáceis; ter uns 2 assim ok, mas já é bom subir o nível e depois já entrar em Moysés e os mais difíceis do próprio Sears" e "não queria que tivesse esses rótulos, só fala que é uma evolução de dificuldade, mas sem rotular".

**O que mudou da v1 para a v2:**
- Escada nova: dois aquecimentos (E1 lendo a equação, E2 o barco) e, do E3 em diante, cada exercício mais difícil que o anterior. Entraram cinco problemas mais difíceis: **E4 a esfera que sai do prato** (Sears 13.69, 2 âncoras), **E7 o densímetro** (Moysés P.9 + Sears 13.72), **E10-2 o pêndulo com mola no meio** (Moysés P.19), **E10-4 o arame em V** (Moysés P.16) e **E11-2 a mola com massa** (Sears 13.93). Saíram os dois mais fáceis: a pedrinha içada (Q13.4) e o aro (P.14), que vão para a reserva.
- **Sem rótulo de nível:** nenhum selo `ENSINO MÉDIO`/`ENSINO SUPERIOR` na tela, nenhuma frase de nível na fala ("cai em vestibular", "de faculdade", "cabeludo" saíram). A fala diz uma vez, no A1, que cada exercício é um pouco mais difícil que o anterior.
- Exercícios renumerados (agora 12), âncoras e linhas da coluna renumeradas; o resto das âncoras da v1 segue igual, palavra por palavra, salvo a abertura de cada exercício.

Base (ver §1.1, cobertura seção a seção):
- **Sears e Zemansky, *Física Universitária* vol. 2, 14ª ed., cap. 13 (Movimento periódico)**, problemas das seções 13.1–13.6 e dos problemas gerais (p. 70–79 do livro), e **§16.7** (batimentos, p. 193): os aquecimentos e os problemas gerais mais difíceis do capítulo.
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 3 (O oscilador harmônico)**, Problemas do Capítulo 3 (p. 67–70) com as respostas das p. 296–297 (PDF escaneado, lido página a página).
- Livros só na descrição do YouTube, nunca na tela nem na fala.

Pacote:
- este arquivo: decisões, cobertura dos livros, seleção, soluções verificadas, fio, direção visual, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação e pontos para o Kaio;
- `verificacao/verifica_21e1.py` + `saida.txt`: sympy + numérico, **140/140 OK**;
- `fisica2_21e1_narracao_v2_1.md`: a fala corrida extraída daqui, **v2.1 (refino Gemini filtrado, 2026-11-29)**; a v2 sem refino fica em `fisica2_21e1_narracao_v2.md`;
- `quadros_alvo_v2/` (31 alvos + folha de contato, `qa21e1.py` + camada Three.js em `three/`) e `fisica2_21e1_handoff_v2.md` (HANDOFF v2 do preview, sem voz).

Fase: proposta + narração v2 (ainda sem refino) + quadros-alvo + handoff do preview. Sem voz e sem render. A v1 fica superada por este pacote.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia central | **"Todo problema de MHS se resolve com quatro perguntas."** ① Quem faz o papel do k e do m? (ω² = restauração por unidade de desvio ÷ inércia) ② Bancada ou largada? (ω vem do sistema; A e φ vêm das condições iniciais) ③ Energia responde "quanto", o círculo responde "quando". ④ Confere: unidade, caso-limite, outro caminho. A receita abre o vídeo (H2), cada exercício fecha com o ④ (✓ turquesa) e a síntese (S1) mostra onde cada pergunta trabalhou |
| Cobertura do Atlas (9 itens) | Sistema massa–mola (E1, E3, E4, E5, E6, E11-2) · equação do MHS (E1, E9, E11) · relação x, v, a (E1, E3, E4) · energia (E4-2, E5, E8, E9, E11) · fase (E8, E9, E12) · interpretação geométrica (E2, E4-2, E8-2, E9, E12) · projeção do MCU (E1-2, E2, E4-2, E9, E12-3) · pequenas oscilações (E7, E10, E11) · superposição: mesma direção (E12-1), batimentos (E12-2), Lissajous (E12-3). Pêndulos (o T3 é do módulo) entram no E10 |
| Escada | **Evolução de dificuldade, sem rótulo.** Dois aquecimentos (E1, E2, os únicos do Sears "fáceis") e, do E3 em diante, cada exercício mais difícil que o anterior: do Sears só entram os problemas gerais mais difíceis do capítulo (13.69, 13.74, 13.79, 13.86, 13.93, 16.41) e o Moysés vem literal. Do E3 ao E7 o nível é de prova forte de vestibular (atrito no limite, corpo que descola, colisão com equilíbrio novo, molas associadas, empuxo como mola); do E8 em diante entram fase sem números, derivada, integral e energia do rolamento. Dificuldade ★ a ★★★ só na tabela §1.2 (não vai para a tela nem para a fala) |
| Sem rótulo de nível (Kaio, 2026-11-29) | Nenhum selo na tela e nenhuma frase de nível na fala. O A1 diz uma vez que cada exercício é um pouco mais difícil que o anterior; a abertura de cada exercício só dá o número e o que ele pede. A ponte com o que o aluno já sabe continua na fala quando ajuda ("o período que você já conhece"), sem nomear série nem prova |
| Gancho de entrada (combinado com a thread do 2.1-T4) | Paga o CTA do T4, **`E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?`**, sem citar vídeo: duas calhas iguais, um bloquinho liso desliza e uma bolinha de aço rola; soltos juntos, o bloquinho vai ficando na frente. A resposta (ω² = 5g/7R, período √(7/5) ≈ 1,18 vez maior) sai no **E11-3** com a energia do rolamento |
| Divisão com os irmãos | **Não repete nenhum exemplo resolvido** dos T1–T4: bancada 200 N/m e 0,50 kg só aparece como bancada do E3 (outra pergunta), Sears Ex. 13.2/13.3/13.4, diapasões 439/441 Hz, carro, pêndulo de 1,000 m, Lua, régua de 1 m pela ponta (só citada como comparação no E10-3), T. rex, disco de torção, tubo em U, Ar₂, conta no arame, U(θ) do pêndulo: nenhum volta resolvido. Os problemas que os irmãos guardaram para cá (T2 §10, T3 §9–10) estão na §1.1 |
| Gancho do próximo | **2.2-T1 oscilações amortecidas** (próximo item do Atlas): duas bancadas iguais, uma no ar e outra com o bloco num pistão com óleo. A primeira vai e volta sempre igual; a segunda vai encolhendo e para. Tela `E QUANDO A ENERGIA VAZA?` e cartão `PRÓXIMO VÍDEO: OSCILAÇÕES AMORTECIDAS`. Resposta não dita |
| Hipóteses | molas ideais (sem massa, Hooke no trecho usado), salvo o E11-2, em que a mola tem massa e estica por igual; superfícies sem atrito salvo onde o problema diz (E3: atrito estático entre os blocos); sem arrasto do líquido no E7; g = 9,8 m/s²; 1D; x a partir do equilíbrio (positivo à direita, para cima no barco e na bandeja do E4, para baixo no prato do E5 e no densímetro, sempre dito na tela); pêndulos com ângulo pequeno; bolinha rola sem deslizar com r ≪ R; HCl clássico, núcleos pontuais |
| Notação e cores (padrão §2) | x, y, A, x₀, y₀, Δ laranja `#D2823A`; componentes da superposição `#F2A65E` e `#B8692E`, soma laranja cheio mais grossa; v, v₀, V, ω, f, T, τ, θ̇, Ω violeta `#9C8CFF`; a, g verde `#3FE08B`; F, f (atrito), N (normal), peso, empuxo azul `#5AA2FF`; **k, k₁, k₂, k_ef azul-gelo `#9CC7FF`** (no HCl também: é a "mola" da ligação); m, M (bandeja, mola), m_c, m_p, I, μ (massa reduzida) rosa `#FF7EB6`; φ, θ, ângulos e arcos âmbar `#FFC24D`; K ciano `#35D9FF`; U magenta `#EA63FF`; E, números, operadores, t, 2π, μ_e (adimensional) e ρ (densidade do líquido) brancos; L, l, d, R, r, s, h, A da haste do densímetro (área) e V₀ cinza GEO `#B8C4DA`; corpos aço `#7A8696` com borda na cor da grandeza. Na tela é **sen** e **tg**, nunca "sin"/"tan" |
| Layout (molde dos integradores) | Esquerda: o esquema do exercício (x de −7,2 a −0,4 u) e, embaixo dele, o **cartão DADOS** (retângulo PANEL `#0B2A36` a 85 %, borda GEO fina, x −7,2…−0,6, y −2,6…−3,5) com os dados nas cores das grandezas. Direita: coluna alinhada à esquerda em x = +0,6 u, linhas até x ≤ +7,6 u, em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u). **Cada âncora limpa a coluna** (as linhas da âncora anterior saem juntas, sem flash) |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES`; linha 2 (branca): `EXERCÍCIO N · NOME` (ex.: `EXERCÍCIO 5 · O AÇOUGUEIRO`). Watermark à direita. Série pública: `FÍSICA II · EP. 05 · EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES`. Sem número de módulo na tela |
| 3D | **Nenhuma cena Three.js com câmera trabalhando.** Os aparatos (bancada, barco e cais, bandeja e esfera, prato, recipiente e densímetro, sino, pêndulo com mola, régua, arame em V, calha, bolinha, molécula, violino) são **camada Three.js ortográfica por quadro**, como no EP. 03 (câmera ortográfica = quadro do Manim, fundo transparente, sem sombra, brilho ou partícula), porque os desenhos chapados ficaram fracos. Setas, rótulos, arcos, círculos de referência, gráficos e contas são do Manim por cima |
| `solido_3d:` | `nenhum do arsenal Blender` (aparatos são primitivas simples em camada Three.js ortográfica; nenhuma geometria do arsenal) |
| `3d_threejs:` | `nenhuma cena com câmera; aparatos em camada ortográfica por quadro (modelo do EP. 03)` |
| Duração | ≈ 47 min de fala (8.401 palavras a 3 p/s; §3). Kaio: passar de 30 min não é problema, o importante é cobrir tudo. Estimativa, não alvo |

### 1.1 Cobertura dos livros (conferida nos PDFs em 2026-11-29)

Lidos: Sears cap. 13 inteiro na parte de questões, exercícios e problemas (Q13.1–Q13.19, 13.1–13.96) e §16.7 (16.40–16.43); Moysés cap. 3, Problemas 1–25 (p. 67–70) e respostas (p. 296–297). Na tabela, "usado" = resolvido no vídeo; "reserva" = cabe numa próxima versão ou num curto; "fora" = é de outro módulo.

| Livro · problema | O que pede | Situação |
|---|---|---|
| Sears 13.21 | x(t) = 7,40 cm cos(4,16t − 2,42), m = 1,50 kg: T, k, v_max, F_max, x, v, a e F em t = 1 s | **usado: E1** |
| Moysés P.8 (= Sears 13.68) | bloquinho sobre o disco, atrito estático: amplitude máxima | **usado: E3** (com números) |
| Sears Q13.6 | moeda sobre o corpo: onde o atrito é maior | **usado: E3** (linha 3.7) |
| Sears 13.79 | açougueiro: carne cai 0,40 m no prato de 0,200 kg, k = 400 N/m | **usado: E5-1, E5-2** |
| Sears Q13.4 | pedrinha içada no extremo: f, T, A, K_max, v_max | reserva (saiu na v2 por ser dos mais fáceis; bom para curto) |
| Sears Ex. 13.5, 13.31; Moysés P.1, P.5 | massa que gruda (centro × extremo; chiclete; massa de pão no prato) | reserva (P.5 é a versão literal do açougueiro; o E5 cobre a ideia) |
| Sears 13.74 | gráfico de U(x), U₀ = 0,140 J, K₀ = 0,060 J: A, U(A/2), K = U, φ com x₀ < 0 e v₀ > 0 | **usado: E8-1** |
| Moysés P.17 | depois de T/4, K = 3U: todas as fases iniciais | **usado: E8-2** |
| Sears 13.81 | barco: A = 20 cm, T = 3,5 s, embarque a até 10 cm do cais | **usado: E2** |
| Moysés P.3 | duas partículas entre paredes: x₁, x₂, colisão, energia | **usado: E9** |
| Moysés P.18 | bloco entre duas molas e molas em série | **usado: E6** (com números) |
| Sears Q13.5, 13.92(d) | mola cortada ao meio | **usado: E6-2** (linhas 13.5–13.7) |
| Sears 13.92(a)–(c) | três associações de molas | coberto pelo E6 |
| Sears 13.86 | sino silencioso | **usado: E10-1** |
| Moysés P.15 | barra com pivô a s do centro: período mínimo | **usado: E10-3** |
| Moysés P.14 | aro e disco pendurados pela borda × pêndulo simples | reserva (saiu na v2; o arame em V do E10-4 entrou no lugar) |
| Moysés P.12 | E = a(q̇² + ω²q²) ⇒ ω | **usado: E11-1** |
| Moysés P.13 | bolinha rolando no fundo de uma calha, ω² = 5g/7R | **usado: E11-3** (paga o H1) |
| Moysés P.21 | molécula de HCl: k da ligação e frequência | **usado: E11-4** |
| Moysés P.24 | x₁ = cos(ωt − π/6), x₂ = sen ωt: soma e vetores girantes | **usado: E12-1** |
| Sears 16.41 | violino × 440 Hz: batimento 3 Hz → 4 Hz apertando | **usado: E12-2** |
| Moysés P.25 | Lissajous 1:2, (a) e (b), pelos dois círculos de referência | **usado: E12-3** |
| Sears 13.2–13.20, 13.22–13.30, 13.32–13.37 | leituras de gráfico, A e φ de x₀ e v₀, energia com números | cobertos pelos E1, E8 e E9 (mesmas contas); reserva para curtos |
| Sears 13.23 (sacudida) | derivada da aceleração | reserva (uma frase no E1-2 seria possível) |
| Sears 13.38, 13.39, 13.75–13.77, 13.80 | mola vertical com peixe, gato, balde que vaza, viga, perdiz | reserva (o E4 e o E5 cobrem o vertical com mudança de equilíbrio) |
| Sears 13.69 | bandeja com esfera numa mola vertical: altura, tempo e velocidade em que a esfera solta | **usado: E4-1, E4-2** |
| Moysés P.11 | plataforma que sobe e desce: quando o corpo descola | ideia coberta pelo E4 (mesma conta, conferida com a resposta do livro) |
| Sears 13.71 | maçã: mola vertical × pêndulo lateral | reserva |
| Sears 13.82 | túnel pela Terra | **fora** (tema recusado pelo Kaio) |
| Sears 13.83, 13.70, 13.67; Moysés P.7 | bala no bloco, colisão com bloco preso, trenó, pêndulo balístico | reserva (mesma ideia do E5) |
| Sears 13.84 | duas esferas rolando presas a uma mola | reserva (é o E11-3 em versão mola) |
| Sears 13.40–13.44; Moysés P.6 | torção | reserva (o T3 já fez torção com números; P.6 seria a versão difícil) |
| Moysés P.19 | pêndulo com mola horizontal presa no meio da haste | **usado: E10-2** (com números) |
| Moysés P.16 | arame dobrado em V de 60° pendurado pelo vértice | **usado: E10-4** |
| Sears 13.45–13.58, 13.85, 13.87, 13.88, 13.91; Moysés P.4, P.20 | pêndulos variados, tubo em V | reserva (o E10 cobre físico, simples, equivalente e pêndulo com mola) |
| Moysés P.9; Sears 13.72 | densímetro / objeto que boia: mostrar o MHS e o período | **usado: E7** |
| Moysés P.10 | trampolim | reserva |
| Moysés P.2 | mola vertical solta relaxada | reserva |
| Moysés P.22, P.23 | Euler, funções hiperbólicas | **fora** (notação complexa ficou para o 2.2) |
| Sears 13.59–13.63, 13.89, 13.90 | amortecido, forçado, dados | **fora** (2.2) |
| Sears 13.93 | mola com massa: energia cinética da mola e massa efetiva M/3 | **usado: E11-2** (com números) |
| Sears 16.40, 16.42, 16.43 | batimentos com λ, hélices, tubos | reserva (16.42 tem a mesma lógica do E12-2) |

## 1.2 Seleção e progressão

A ordem é a da dificuldade (estrelas só aqui, nunca na tela nem na fala).

| # | Exercício | Fonte | Tema do Atlas | Por que entra | Dif. |
|---|---|---|---|---|---|
| E1 | **Lendo a equação** | Sears 13.21 | equação, massa–mola, x/v/a, projeção | aquecimento: o aluno recebe x(t) pronta e tira tudo dela; em t = 1 s o ponteiro no 2º quadrante explica por que o bloco está freando | ★ |
| E2 | **Não perca o barco** | Sears 13.81 | projeção do MCU | aquecimento: o círculo responde "quanto tempo": 120° de 360° = T/3 | ★ |
| E3 | **O bloquinho que não pode escorregar** | Moysés P.8 + Sears Q13.6 | x/v/a, massa–mola | a = −ω²x vira limite de atrito: A_max = μ_e g/ω², e o escorregão é sempre nos extremos | ★★ |
| E4 | **A esfera que sai do prato** | Sears 13.69 (+ ideia do Moysés P.11) | x/v/a, fase, projeção, energia | a normal zera quando a = −g: y = g/ω² acima do equilíbrio; o quando sai do círculo (128,8°) e a velocidade por dois caminhos; a armadilha "sai na velocidade máxima" | ★★ |
| E5 | **O açougueiro** | Sears 13.79 | energia, largada, massa–mola | colisão inelástica muda a massa **e** o equilíbrio; a largada vira (y₀, v₀) e a amplitude sai por Pitágoras | ★★ |
| E6 | **Quem é o k?** | Moysés P.18 + Sears Q13.5, 13.92(d) | massa–mola | molas dos dois lados somam k; em série somam 1/k; mola cortada dobra o k | ★★ |
| E7 | **O densímetro** | Moysés P.9 + Sears 13.72 | massa–mola, pequenas oscilações | o próprio líquido é a mola: k_ef = ρgA, ω² = gA/V₀; a densidade some da fórmula e volta escondida no V₀ | ★★ |
| E8 | **Energia e fase** | Sears 13.74 → Moysés P.17 | energia, fase, geometria | do gráfico de U ao φ no 3º quadrante (o arco-tangente erra por π); depois a fase só pela razão K/U, com quatro respostas no círculo | ★★ → ★★★ |
| E9 | **As duas partículas** | Moysés P.3 | fase, geometria, energia | duas fases opostas (−π/3 e 2π/3), a colisão lida no círculo (150° de volta) e a energia por dois caminhos | ★★★ |
| E10 | **Pêndulos** | Sears 13.86 → Moysés P.19, P.15, P.16 | pequenas oscilações | sino silencioso (comprimento equivalente); pêndulo com mola no meio (torques somam: g/l + k/4m); período mínimo por derivada (raio de giração); arame em V (CM, eixos e l_eq = 0,770 l) | ★★ → ★★★ |
| E11 | **Pequenas oscilações** | Moysés P.12, Sears 13.93, Moysés P.13, P.21 | pequenas oscilações, energia | o atalho da energia; a mola com massa (integral, M/3); a bolinha que rola (paga o H1); a mola de uma molécula (U″ e massa reduzida) | ★★★ |
| E12 | **Superposição** | Moysés P.24 → Sears 16.41 → Moysés P.25 | superposição: mesma direção, batimentos, Lissajous | soma de ponteiros por componentes; afinar violino pelo batimento; provar que a figura 1:2 é uma parábola | ★★ → ★★★ |

## 2. Soluções verificadas (resumo)

Todas conferidas em `verificacao/verifica_21e1.py` → `saida.txt` (**140/140 OK**: simbólico no sympy e numérico; os checks lógicos, como "a massa do badalo não entra", estão marcados no próprio script). Os exercícios novos da v2 estão nos blocos N1–N5 do script.

- **E1.** ω = 4,16 rad/s, A = 7,40 cm, φ = −2,42 rad. T = 2π/4,16 = **1,51 s**; k = mω² = 1,50·17,3 = **26,0 N/m**; v_max = Aω = **0,308 m/s**; F_max = kA = **1,92 N** = m a_max ✓. Em t = 1,00 s: fase 4,16 − 2,42 = **1,74 rad ≈ 99,7°** (2º quadrante); x = 7,40·(−0,168) = **−1,25 cm**; v = −30,8·0,986 = **−30,3 cm/s**; a = −ω²x = **+21,6 cm/s²**; F = **+0,324 N**. x < 0, v < 0, a > 0: indo para a esquerda e freando.
- **E2.** x = A cos θ para cima; embarque com 10 ≤ x ≤ 20 cm ⇒ cos θ ≥ 1/2 ⇒ |θ| ≤ 60°: arco de 120° = 1/3 da volta ⇒ **Δt = T/3 = 1,17 s por ciclo** (2,33 s esperando).
- **E3.** No bloquinho só o atrito é horizontal: f = m a. Não escorrega ⇔ |a| ≤ μ_e g. Juntos, a_max = ω²A com ω² = k/(M + m) ⇒ **A_max = μ_e g/ω² = μ_e g (M + m)/k** (resposta do livro). M = 0,40 kg, m = 0,10 kg, k = 200 N/m, μ_e = 0,40: ω² = 400 s⁻², **A_max = 0,0098 m ≈ 1,0 cm**. Com 2 cm, a_max = 8,0 m/s² > 3,9 m/s²: escorrega. O atrito pedido é máximo nos extremos e zero no centro.
- **E4-1.** Na esfera: N − mg = ma; solta quando N = 0 ⇔ **a = −g**. Bancada: ω² = k/(M + m) = 185/1,775 = **104,2 s⁻²**. a = −ω²y = −g ⇒ **y = g/ω² = 0,094 m acima do equilíbrio** < A = 0,150 m (solta antes do topo) ⇒ **0,150 + 0,094 = 0,244 m acima do ponto A** (resposta do livro). No centro a = 0 e N = mg: não solta na velocidade máxima.
- **E4-2.** y = −A cos ωt (sai do ponto mais baixo, do repouso); −0,150 cos ωt = 0,094 ⇒ cos ωt = −0,627 ⇒ **ωt = 2,249 rad = 128,8°**; ω = 10,21 rad/s ⇒ **t = 0,220 s**. v = ω√(A² − y²) = **1,19 m/s para cima**, conferido por v = Aω sen ωt. Depois, sozinha, sobe mais v²/2g = **0,073 m**. (Moysés P.11 pelos mesmos passos dá as respostas do livro, 2,45 cm e 2,04 cm.)
- **E5.** v = √(2gh) = **2,80 m/s**; momento: V = 2,2·2,80/2,4 = **2,57 m/s** (cinética 8,62 → 7,91 J; 0,72 J viram calor, 8,3 % = m_p/(m_c + m_p)). Novo equilíbrio desce Δ = m_c g/k = **0,0539 m**; com y para baixo a partir dele, y₀ = −0,0539 m e v₀ = +2,57 m/s. ω = √(400/2,4) = **12,9 rad/s**; v₀/ω = 0,199 m; **A = √(0,0539² + 0,199²) = 0,206 m**; **T = 0,487 s**. Energia confere: ½(2,4)V² + ½kΔ² = ½kA² ≈ 8,49 J.
- **E6.** (a) bloco entre as molas: F = −(k₁ + k₂)y ⇒ **k_a = k₁ + k₂**; k₁ = 100, k₂ = 300 N/m, m = 1,00 kg ⇒ **ω_a = 20 rad/s**. (b) em série: F = k₁y₁ = k₂y₂, y = y₁ + y₂ ⇒ **k_b = k₁k₂/(k₁ + k₂) = 75 N/m**, **ω_b = 8,66 rad/s**. Mola cortada: duas metades em série dão k ⇒ cada metade 2k ⇒ **f × √2**.
- **E7.** Equilíbrio ρgV₀ = Mg ⇒ M = ρV₀; afundando y, empuxo extra −ρgAy ⇒ **k_ef = ρgA**; **ω² = ρgA/M = gA/V₀** (resposta do Moysés; Sears 13.72: T = 2π√(M/ρgA)). A = 0,50 cm², V₀ = 60 cm³: ω² = 8,17 s⁻², **ω = 2,86 rad/s, T = 2,20 s**. ρ some da fórmula escrita com V₀, mas V₀ = M/ρ: líquido mais denso ⇒ V₀ menor ⇒ T menor.
- **E8-1.** E = 0,200 J; **A = √(2E/k) = 0,200 m**; U(A/2) = E/4 = **0,050 J**; K = U em **x = ±A/√2 = ±0,141 m**; x₀ = −√(2U₀/k) = −0,167 m, v₀ = +√(2K₀/m) = +0,775 m/s, ω = 7,07 rad/s; cos φ = −0,837, sen φ = −0,548 ⇒ **3º quadrante, φ = −2,56 rad ≈ −147°**. O arco-tangente direto dá +0,580 rad (erra por π).
- **E8-2.** x(T/4) = A cos(π/2 + φ) = −A sen φ ⇒ U = ½kA² sen²φ, K = ½kA² cos²φ; K = 3U ⇒ tg²φ = 1/3 ⇒ **φ = ±π/6 ou ±5π/6 = ±π/6 ± π** (resposta do livro), e não há outras em (−π, π]. Nesse instante U = E/4, x = ±A/2.
- **E9.** ω = 100 rad/s; v₀/ω = √3 cm; **A = 2 cm**. Partícula 2: cos φ₂ = 1/2, sen φ₂ = −√3/2 ⇒ **φ₂ = −π/3**; partícula 1: **φ₁ = 2π/3 = φ₂ + π** ⇒ **x₂ = 0,02 cos(100t − π/3) = −x₁** (m). Batem quando x₂ = 0 pela primeira vez: 100t − π/3 = π/2 ⇒ **t = π/120 s ≈ 26 ms** (no círculo: 150° de 360°). **E = 2·½kA² = 0,04 J** = soma das energias na largada.
- **E10-1.** Sino: T = 2π√(I/(Mgd)); badalo: T = 2π√(L/g). Silêncio ⇔ **L = I/(Md) = 18,0/20,4 = 0,882 m**, **T = 1,88 s**. A massa do badalo não entra.
- **E10-2.** Torques: −mglθ (peso) e −k(lθ/2)(l/2) (mola no meio) ⇒ ml²θ̈ = −(mgl + kl²/4)θ ⇒ **ω² = g/l + k/(4m)** (resposta do livro). l = 1,0 m, m = 0,50 kg, k = 20 N/m: ω² = 9,8 + 10 = 19,8 s⁻², **T = 1,41 s** (sem mola 2,01 s). Limites: k → 0 dá g/l; g → 0 dá k/(4m).
- **E10-3.** I = M(l²/12 + s²); T = 2π√((l²/12 + s²)/(gs)); d/ds[l²/(12s) + s] = 0 ⇒ **s* = l/(2√3)** = raio de giração; **T_min = 2π√(2s*/g) = 2π√(l/(√3 g))** (resposta do livro). l = 1,00 m: s* = 0,289 m, **T_min = 1,52 s** (pela ponta: 1,64 s). s → 0 ⇒ T → ∞; f″ > 0 ⇒ mínimo.
- **E10-4.** CM de cada braço a l/2 do vértice, a 30° da vertical ⇒ **d = √3 l/4**; I_O = 2(ml²/3); I_O/(2mgd) = 4l/(3√3 g) ⇒ **T = (4π/3)√(√3 l/g)** (resposta do livro); l = 0,50 m ⇒ **T = 1,25 s**; **l_eq = 4l/(3√3) ≈ 0,770 l = 0,385 m** > d = 0,433 l.
- **E11-1.** E = a(q̇² + ω²q²) ⇒ dE/dt = 2a q̇(q̈ + ω²q) = 0 ⇒ **q̈ = −ω²q**. Receita: ω² = (coeficiente de q²)/(coeficiente de q̇²).
- **E11-2.** Mola uniforme que estica por igual: v_l = v l/L, dm = (M/L)dl ⇒ **K_mola = ∫½(M/L)(vl/L)²dl = ½(M/3)v²** ⇒ E = ½(m + M/3)v² + ½kx² ⇒ **ω² = k/(m + M/3)**. k = 160 N/m, m = 0,40 kg, M = 0,12 kg: **ω = 19,07 rad/s** contra 20,0 sem a massa da mola (4,7 % mais lento). M → 0 volta a k/m.
- **E11-3.** v = (R − r)θ̇, Ω = v/r, I = (2/5)mr² ⇒ **K = (7/10)mv²**; U ≈ ½mg(R − r)θ² ⇒ **ω² = (5/7)g/(R − r) ≈ 5g/7R** (resposta do livro); confere pela dinâmica (torque no ponto de contato). Deslizando sem atrito ω² = g/R ⇒ **T_rola/T_desliza = √(7/5) ≈ 1,18**; R = 0,50 m: 1,68 s × 1,42 s.
- **E11-4.** U = −e²/(4πε₀r) + B/r¹⁰; U′(r₀) = 0 ⇒ B = e²r₀⁹/(40πε₀); **k = U″(r₀) = 9e²/(4πε₀r₀³) ≈ 989 N/m** (resposta do livro); massa reduzida μ = (1·35/36) u = 1,61·10⁻²⁷ kg; **f = (1/2π)√(k/μ) ≈ 1,24·10¹⁴ Hz** (resposta do livro). Plausibilidade: o medido é ≈ 8,7·10¹³ Hz (infravermelho, número de onda ≈ 2.886 cm⁻¹): o modelo simples fica ~40 % acima, mesma ordem de grandeza.
- **E12-1.** sen ωt = cos(ωt − π/2); ponteiros unitários em −30° e −90°; componentes (√3/2, −3/2) ⇒ módulo √3, ângulo −60° ⇒ **x₁ + x₂ = √3 cos(ωt − π/3)** (o livro imprime essa resposta no item 23); lei dos cossenos: 1 + 1 + 2cos 60° = 3 ✓.
- **E12-2.** f_bat = |f − 440| = 3 ⇒ 437 ou 443 Hz; apertar sobe f; 443 → 444 dá 4 Hz (437 → 438 daria 2 Hz) ⇒ **era 443 Hz; afrouxar**.
- **E12-3.** (b) x = A sen ωt, y = A cos 2ωt = A(1 − 2 sen²ωt) ⇒ **y = A − 2x²/A**: arco de parábola de (−A, −A) a (A, −A) com vértice (0, A), percorrido de ida e volta. (a) x = A cos ωt, y = A sen 2ωt ⇒ **y² = 4x²(1 − x²/A²)**: o "8" deitado.

## 3. O fio do vídeo (31 âncoras)

| Bloco | Âncoras | Palavras | Tempo (3 p/s) |
|---|---|---:|---:|
| Abertura | H1 e se a bolinha rolar? (gancho) · A1 bem-vindos e o roteiro · H2 a receita | 466 | 2:35 |
| E1 lendo a equação | E1-1 lendo a equação: tudo o que ela entrega · E1-2 o instante t = 1 s | 593 | 3:18 |
| E2 o barco | E2 não perca o barco | 262 | 1:27 |
| E3 o bloquinho | E3 o bloquinho que não pode escorregar | 314 | 1:45 |
| E4 a esfera que sai do prato | E4-1 a esfera que sai do prato: onde ela solta · E4-2 quando ela solta, e com que velocidade | 634 | 3:31 |
| E5 o açougueiro | E5-1 o açougueiro: a queda e a colisão · E5-2 o equilíbrio mudou | 525 | 2:55 |
| E6 quem é o k? | E6-1 quem é o k? molas dos dois lados · E6-2 uma depois da outra, e a mola cortada | 483 | 2:41 |
| E7 o densímetro | E7 o densímetro | 325 | 1:48 |
| E8 energia e fase | E8-1 energia e fase: do gráfico ao phi · E8-2 depois de um quarto de período | 707 | 3:56 |
| E9 as duas partículas | E9-1 as duas partículas: a fase de cada uma · E9-2 quando batem e quanta energia | 481 | 2:40 |
| E10 pêndulos | E10-1 o sino silencioso · E10-2 o pêndulo com mola no meio · E10-3 a régua de período mínimo · E10-4 o arame dobrado em V | 1274 | 7:05 |
| E11 pequenas oscilações | E11-1 pequenas oscilações: o atalho da energia · E11-2 a mola que também tem massa · E11-3 rolando no fundo da calha (paga o gancho) · E11-4 a mola da molécula | 1227 | 6:49 |
| E12 superposição | E12-1 superposição: somando ponteiros · E12-2 afinando o violino · E12-3 o desenho que é uma parábola | 844 | 4:41 |
| Fecho | S1 a receita, de volta · S2 gancho do próximo e CTA | 266 | 1:29 |
| **Total** | **31 âncoras, 202 gatilhos** | **8.401** | **≈ 46:40** |

(Fala v2.1, depois do refino. Contagem feita por script na fala da §5: `fonte/extrai.py`. Gatilhos: 1 por linha da coluna, conferido âncora a âncora por `fonte/confere.py`. Espaçamento: do início de um gatilho ao início do próximo ≥ 8 palavras (≈ 2,7 s), e do fim de um ao início do próximo ≤ 40 palavras (tela nunca parada mais de ≈ 13 s).)

## 4. Direção visual (geral)

- **Fundo:** fundo oficial da Física II (43 "fio de luz") parado na câmera; retícula de 1 u; eixos e círculos de referência com centro num cruzamento; nada abaixo de y = −3,6 u.
- **Esquema fixo à esquerda:** o aparato do exercício fica parado enquanto a conta corre (anima só quando a voz descreve o movimento). Um esquema por exercício; o cartão DADOS embaixo dele.
- **Círculo de referência** (padrão do módulo): círculo GEO fino, ponteiro laranja (o comprimento é a amplitude), arco âmbar do ângulo a partir do eixo de referência, giro **anti-horário**, projeção por linha tracejada branca fina até o corpo. Quando o movimento é vertical (barco, prato), o eixo de referência do círculo é o vertical.
- **Coluna:** caneta finíssima glifo a glifo; termo que nasce do desenho voa do desenho (TransformFromCopy); manipulação com TransformByGlyphMap; sem FadeIn de linha pronta. Conta inteira: fórmula-mãe, substituição, resultado; unidade no resultado.
- **✓ turquesa** `#2EE6D0` no começo da linha que fecha a pergunta ④ de cada exercício. **⚠ âmbar** no começo da linha da armadilha (E8-1).
- **Moldura** turquesa fina depois do conteúdo, só nos resultados finais de cada exercício (indicados na coluna como "moldura").
- Sem brilho, partícula, sombra ou efeito além do que a física pede (regra do Kaio).

## 5. Storyboard âncora por âncora

Convenções: **Tela** (o que se vê), **Coluna** (linha · texto · y do centro · `[ensina]` a voz explica / `[mecânica]` a voz diz ação e resultado), **Fala** com os gatilhos em **negrito** (1 gatilho ↔ 1 linha da coluna, na ordem; no H1, A1, H2, S1 e S2 os gatilhos disparam textos e cartões). Tags do ElevenLabs v4 em inglês, uma por trecho, sem `[slowly]`. Pronúncia: ômega, phi, téta, pi; letras latinas como na tela; nunca letra solta como grandeza.

---

### H1 · e se a bolinha rolar? (gancho)
**Tela:** abre direto, sem cabeçalho. Duas calhas circulares iguais (camada Three.js: perfil aço, arco de ±40° de um círculo de raio 2,6 u), centros de curvatura em (−4,0; 2,6) e (+4,0; 2,6), fundo das calhas em y = 0,0. Na da esquerda, um bloquinho liso (aço claro, quadradinho de 0,36 u) desliza; na da direita, uma bola de aço de raio 0,22 u com uma faixa âmbar pintada (para ver o giro) rola. Soltos juntos de 15°. Gatilho 1: embaixo da esquerda, `DESLIZA SEM ATRITO: ω² = g/R` (MathTex nas cores, ω violeta, g verde, R cinza). Gatilho 2: no alto, centralizado, `E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?` (Space Grotesk, branco, 40 px). Gatilho 3: depois de ~4 idas e voltas o bloquinho está claramente adiantado; um traço âmbar fino liga as duas posições angulares e aparece `QUEM É MAIS LENTA, E QUANTO?`.
**Coluna:** nenhuma.
**Fala:**
[curious] Duas calhas iguais, exatamente do mesmo raio. Na da esquerda, um bloquinho bem liso, que desliza sem atrito nenhum; na da direita, uma bolinha de aço, que rola sem escorregar. **O bloquinho que desliza faz um movimento harmônico simples com ômega ao quadrado igual à gravidade sobre o raio da calha**, igualzinho a um pêndulo desse comprimento.
[curious] Agora a pergunta que ficou no ar: **e se a bolinha rolar em vez de deslizar?** Mesma calha, mesmo ângulo de largada, mesma gravidade. Muda alguma coisa, ou as duas chegam empatadas?
[excited] A gente solta as duas juntas, no mesmo instante, e olha depois de algumas idas e voltas. [short pause] **O bloquinho vai ficando na frente.** A bolinha que rola é mais lenta. Quanto mais lenta, e por quê? A resposta vem com a conta inteira lá pela parte final do vídeo, quando a gente tiver todas as ferramentas do módulo na mão. Então fica comigo até lá.

---

### A1 · bem-vindos e o roteiro
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 05` (pequeno, turquesa) sobre `EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES` (56 px) e `NESTE VÍDEO:` com doze etiquetas em duas fileiras de seis (Space Grotesk 22 px, borda GEO fina), na ordem do vídeo: `EQUAÇÃO · BARCO · ATRITO · ESFERA QUE SOLTA · COLISÃO · MOLAS` / `DENSÍMETRO · ENERGIA E FASE · DUAS PARTÍCULAS · PÊNDULOS · PEQUENAS OSCILAÇÕES · SUPERPOSIÇÃO`. As etiquetas acendem uma a uma no gatilho 2. No gatilho 3 uma seta GEO fina, crescendo da esquerda para a direita embaixo das duas fileiras, sem texto. Depois de ~3 s o cabeçalho encolhe para o canto.
**Fala:**
[happy] Fala, pessoal! Bem-vindos ao Parallax Lab, e bem-vindos a mais um episódio da nossa Física Dois. **Hoje é dia de exercício: o módulo inteiro de movimento harmônico simples, resolvido do começo ao fim.**
[thoughtful] O roteiro foi montado como uma escada. **A gente começa lendo uma equação pronta e pegando um barco, passa por atrito, uma esfera que sai voando, colisão, molas, um densímetro, energia e fase, duas partículas, pêndulos e pequenas oscilações, e termina somando movimentos.**
[thoughtful] **Cada exercício é um pouco mais difícil que o anterior**: os dois primeiros são para aquecer o motor, e daí em diante a escada só sobe.
[warm] Pega papel e caneta, pausa antes de cada resolução para tentar montar a ideia sozinho, e bora.

---

### H2 · a receita
**Tela:** cartão opaco PANEL (x −6,6…6,6, y −2,6…2,4), quatro linhas numeradas em círculos turquesa, entrando uma por gatilho:
① `QUEM FAZ O PAPEL DO k E DO m?   ω² = (RESTAURAÇÃO POR UNIDADE DE DESVIO) ÷ (INÉRCIA)`
② `BANCADA OU LARGADA?   O SISTEMA DÁ O ω;  A LARGADA DÁ O A E O φ`
③ `ENERGIA RESPONDE "QUANTO";  O CÍRCULO RESPONDE "QUANDO"`
④ `CONFERE:  UNIDADE · CASO-LIMITE · OUTRO CAMINHO`
**Fala:**
[thoughtful] Antes do primeiro exercício, uma receita que vai guiar o vídeo inteiro. Todo problema de movimento harmônico simples que você encontrar se resolve com quatro perguntas. **Primeira: quem faz o papel da mola e quem faz o papel da massa?** Às vezes é uma mola mesmo, às vezes é a gravidade, o empuxo de um líquido, ou até uma ligação química. O ômega ao quadrado é sempre a força que puxa de volta por unidade de desvio, dividida pela inércia.
[thoughtful] **Segunda: isso é da bancada ou da largada?** O ômega é do sistema, da mola e da massa, e não liga para como você soltou o bloco. Já a amplitude e o phi são da largada: dependem de onde e com que velocidade o movimento começou.
[thoughtful, emphatic] **Terceira: a energia responde "quanto", e o círculo responde "quando".** Quanto vale a amplitude, quanto vale a velocidade num ponto: energia. Quanto tempo leva, em que fase está: o círculo de referência.
[calm] **E a quarta é o hábito que separa quem acerta de quem acha que acertou: conferir.** Unidade, um caso-limite, ou outro caminho até o mesmo número. Todo exercício de hoje vai terminar com esse tique.

---

### E1-1 · lendo a equação: tudo o que ela entrega
**Cabeçalho:** `EXERCÍCIO 1 · LENDO A EQUAÇÃO`.
**Tela:** esquema: bancada horizontal (camada Three.js: parede, mola helicoidal azul-gelo, bloco aço com borda rosa de 0,7 u, piso) com o equilíbrio em x = −3,8 u, piso em y = −1,6; eixo x embaixo do piso com marcas em −A, 0, +A (escala 1 u = 4 cm: A = 7,40 cm = 1,85 u). Cartão DADOS: `m = 1,50 kg` e `x(t) = (7,40 cm) cos[(4,16 rad/s) t − 2,42]` com A laranja, ω violeta, φ âmbar.
**Coluna:**
- 1.1 `A = 7,40 cm · ω = 4,16 rad/s · φ = −2,42 rad` (cada número voa do cartão DADOS) (2,5) [ensina]
- 1.2 `T = 2π/ω = 2π/4,16 = 1,51 s` (1,75) [mecânica]
- 1.3 `ω² = k/m  ⇒  k = m ω²` (1,0) [ensina]
- 1.4 `k = 1,50 · (4,16)² = 1,50 · 17,3 = 26,0 N/m` (0,25) [mecânica]
- 1.5 `v_máx = A ω = 0,0740 · 4,16 = 0,308 m/s` (−0,5) [mecânica]
- 1.6 `F_máx = k A = 26,0 · 0,0740 = 1,92 N` (−1,25) [mecânica]
- 1.7 `✓ m a_máx = m A ω² = 1,50 · 0,0740 · 17,3 = 1,92 N` (−2,0) [ensina]

**Fala:**
[thoughtful] Primeiro exercício, para aquecer. O enunciado entrega a equação pronta: um bloco de um quilo e meio numa mola, com a posição dada por esse cosseno aí no cartão. Ele pede período, constante da mola, velocidade máxima e força máxima. **O truque é comparar com a forma padrão, a amplitude vezes o cosseno de ômega t mais phi**: quem está na frente do cosseno é a amplitude, quem multiplica o tempo é o ômega, e o número somando lá dentro é o phi.
[thoughtful] O período é o tempo de uma volta completa do ângulo: **dois pi sobre ômega, um vírgula cinquenta e um segundo.**
[thoughtful] Para achar a constante da mola, a gente usa a ponte entre o movimento e o sistema: **ômega ao quadrado é a constante da mola sobre a massa, então a constante é a massa vezes ômega ao quadrado.** É a primeira pergunta da receita funcionando ao contrário: observando o ritmo do movimento, a gente descobre quão dura é a mola.
[thoughtful] Elevando o ômega ao quadrado e multiplicando pela massa, a conta entrega **vinte e seis newtons por metro.** Uma mola bem macia, dessas de brinquedo.
[thoughtful] A velocidade máxima acontece bem na passagem pelo centro e vale **a amplitude vezes ômega: cerca de trinta e um centímetros por segundo.** Repara na tela que eu converti a amplitude para metros antes de multiplicar, para o resultado sair direto em metros por segundo.
[thoughtful] E a força máxima acontece na ponta, onde a mola está mais esticada: **a constante da mola vezes a amplitude, um vírgula noventa e dois newton.**
[calm, satisfied] Agora a quarta pergunta: confere por outro caminho. Newton diz que força é massa vezes aceleração, e a aceleração máxima é a amplitude vezes ômega ao quadrado. **A massa vezes a amplitude vezes ômega ao quadrado dá o mesmo um vírgula noventa e dois.** Dois caminhos diferentes, um número só.

---

### E1-2 · o instante t = 1 s
**Tela:** o círculo de referência aparece acima da bancada: centro (−3,8; 1,25), raio 1,85 u (= A, mesma escala do eixo x), ponteiro laranja, arco âmbar da fase a partir do eixo +x. O ponteiro gira até 1,74 rad (99,7°, logo acima do eixo vertical, à esquerda); linha tracejada branca do ponteiro até o centro do bloco, que fica em x = −1,25 cm (−0,31 u à esquerda do equilíbrio). No 2.3 nasce a seta v violeta no bloco apontando para a esquerda; no 2.4 a seta a verde para a direita; no 2.5 a seta F azul para a direita, logo abaixo de a. Seta tangente ao círculo no ponteiro (violeta fina) no 2.7.
**Coluna:**
- 2.1 `t = 1,00 s:  ωt + φ = 4,16 − 2,42 = 1,74 rad ≈ 99,7°` (2,5) [ensina]
- 2.2 `x = 7,40 · cos(1,74) = 7,40 · (−0,168) = −1,25 cm` (1,75) [mecânica]
- 2.3 `v = −A ω sen(1,74) = −30,8 · 0,986 = −30,3 cm/s` (1,0) [mecânica]
- 2.4 `a = −ω² x = −17,3 · (−1,25) = +21,6 cm/s²` (0,25) [mecânica]
- 2.5 `F = m a = 1,50 · 0,216 = +0,324 N` (−0,5) [mecânica]
- 2.6 `x < 0,  v < 0,  a > 0:  INDO PARA A ESQUERDA, FREANDO` (−1,25) [ensina]
- 2.7 `✓ PONTEIRO NO 2º QUADRANTE, GIRANDO PARA A ESQUERDA` (−2,0) [ensina]

**Fala:**
[curious] Agora a pergunta mais interessante do exercício: onde está o bloco exatamente em um segundo, para onde ele vai e o que está fazendo? **Primeiro a fase nesse instante: substitui o tempo igual a um segundo na expressão e chega em um vírgula setenta e quatro radiano**, pouco acima de noventa graus. E lembra: a calculadora precisa estar em radianos.
[thoughtful] Com a fase na mão, o cosseno sai pequeno e negativo, **e o bloco está a um vírgula vinte e cinco centímetro à esquerda do centro.**
[thoughtful] A velocidade é a derivada da posição: **menos a amplitude vezes ômega vezes o seno da fase, cerca de trinta centímetros por segundo, negativa.** Ele está andando para a esquerda, e quase na velocidade máxima, porque ainda está pertinho do centro.
[thoughtful] **A aceleração vem direto da equação do MHS: menos ômega ao quadrado vezes a posição.** Posição negativa dá aceleração positiva: vinte e um vírgula seis centímetros por segundo ao quadrado, apontando para a direita.
[thoughtful] **E a força é a massa vezes essa aceleração: zero vírgula trinta e dois newton, para a direita.** É a mola comprimida empurrando o bloco de volta para o meio.
[thoughtful, emphatic] Junta os sinais agora: **o bloco está à esquerda, andando para a esquerda, e a força aponta para a direita.** Velocidade e aceleração com sinais opostos querem dizer uma coisa só: ele está freando, caminhando até a ponta esquerda, onde vai parar e inverter o sentido.
[calm, satisfied] E o círculo confirma isso sem conta nenhuma. **O ponteiro está no segundo quadrante, girando no sentido anti-horário**: a sombra dele está à esquerda do centro e se afastando ainda mais para a esquerda. É a terceira pergunta da receita: o círculo responde onde e quando.

---

### E2 · não perca o barco
**Cabeçalho:** `EXERCÍCIO 2 · NÃO PERCA O BARCO`.
**Tela:** à esquerda, um cais de madeira (camada Three.js, topo em y = 1,6, de x −7,5 a −6,25) e um barco (casco aço com faixa turquesa, convés plano) na água (faixa azul-petróleo translúcida que sobe e desce junto com o barco). Escala 1 u = 12,5 cm (A = 1,6 u). Eixo vertical x laranja em x = −3,95 com marcas `+20 cm` (topo = altura do cais), `+10 cm`, `0`, `−20 cm`; faixa turquesa translúcida de +10 a +20 cm com a etiqueta `ZONA DE EMBARQUE`. Círculo de referência à direita do barco: centro (−1,6; 0,0), raio 1,6 u (= A), eixo de referência **vertical** (θ medido a partir do topo); no 3.3 o arco de ±60° em volta do topo fica turquesa; projeção horizontal tracejada do ponteiro até o convés. Cartão DADOS: `A = 20 cm · T = 3,5 s · NO TOPO, CONVÉS = CAIS · EMBARCA SE O CONVÉS ESTIVER A ATÉ 10 cm DO CAIS`.
**Coluna:**
- 3.1 `x = A cos θ,   x PARA CIMA A PARTIR DO EQUILÍBRIO` (2,5) [ensina]
- 3.2 `EMBARQUE:  10 cm ≤ x ≤ 20 cm` (1,75) [ensina]
- 3.3 `cos θ ≥ 10/20 = 1/2  ⇒  −60° ≤ θ ≤ 60°` (1,0) [mecânica]
- 3.4 `ARCO DE 120° = 1/3 DA VOLTA` (0,25) [ensina]
- 3.5 `Δt = T/3 = 3,5/3 = 1,17 s  POR CICLO` (moldura) (−0,5) [mecânica]
- 3.6 `✓ 1,17 s PARA PULAR, 2,33 s ESPERANDO` (−1,25) [ensina]

**Fala:**
[happy] Segundo exercício, ainda de aquecimento, e é da vida real. Um barco sobe e desce com as ondas num MHS de vinte centímetros de amplitude e três segundos e meio de período. No topo, o convés alinha com o cais, e você só pula se ele estiver até dez centímetros abaixo. Quanto tempo há em cada ciclo? **Mede a altura do convés a partir do equilíbrio, para cima: a posição é a amplitude vezes o cosseno de um ângulo que gira.**
[thoughtful] **O embarque é quando o convés está entre dez e vinte centímetros**, ou seja, na metade superior acima do equilíbrio, tanto subindo quanto descendo.
[thoughtful] **O cosseno tem que ser pelo menos dez sobre vinte, meio, e isso dá o ângulo entre menos sessenta e mais sessenta graus.**
[thoughtful, emphatic] Olha no círculo de referência: **é um arco de cento e vinte graus, um terço da volta inteira.** E como o ponteiro gira sempre no mesmo ritmo, um terço do círculo vira um terço do tempo. Terceira pergunta da receita: "quando" é com o círculo.
[thoughtful] Então a janela de embarque é um terço do período: **um vírgula dezessete segundo por ciclo.** Repara que esse trecho é só um quarto dos quarenta centímetros totais, mas o barco passa um terço do tempo ali dentro, porque perto do topo ele desacelera para virar.
[calm, satisfied] Confere: **um vírgula dezessete para pular e dois vírgula trinta e três esperando**, somando os três segundos e meio exatos do ciclo. E repara: nem a sua massa nem a do barco entraram na conta, porque o problema inteiro é geometria do círculo.

---

### E3 · o bloquinho que não pode escorregar
**Cabeçalho:** `EXERCÍCIO 3 · O BLOQUINHO QUE NÃO PODE ESCORREGAR`.
**Tela:** bancada horizontal com um disco largo (M, borda rosa, 1,0 × 0,6 u) e, em cima dele, um bloquinho (m, borda rosa clara, 0,4 u). Equilíbrio em x = −3,8, piso em y = −1,4. Animação: o conjunto oscila junto com amplitude 1,0 u; no 4.1 congela num extremo (x = +A) e nasce a seta f azul no bloquinho apontando para o centro, com a seta a verde do conjunto. No 4.7 a seta f encolhe a zero quando o conjunto passa no centro e cresce de novo no outro extremo. Cartão DADOS: `M = 0,40 kg · m = 0,10 kg · k = 200 N/m · μ_e = 0,40`.
**Coluna:**
- 4.1 `NO BLOQUINHO, NA HORIZONTAL, SÓ O ATRITO:  f = m a` (2,5) [ensina]
- 4.2 `NÃO ESCORREGA  ⇔  |f| ≤ μ_e m g  ⇔  |a| ≤ μ_e g` (1,75) [ensina]
- 4.3 `JUNTOS:  ω² = k/(M + m),   |a|_máx = ω² A` (1,0) [ensina]
- 4.4 `ω² A ≤ μ_e g  ⇒  A_máx = μ_e g/ω² = μ_e g (M + m)/k` (0,25) [mecânica]
- 4.5 `ω² = 200/0,50 = 400 s⁻²   (ω = 20 rad/s)` (−0,5) [mecânica]
- 4.6 `A_máx = 0,40 · 9,8/400 = 0,0098 m ≈ 1,0 cm` (moldura) (−1,25) [mecânica]
- 4.7 `✓ ESCORREGA PRIMEIRO NOS EXTREMOS, NUNCA NO CENTRO` (−2,0) [ensina]

**Fala:**
[curious] Terceiro exercício, e daqui em diante a dificuldade sobe. Um disco preso numa mola horizontal, e em cima dele um bloquinho solto, segurado apenas pelo atrito. Qual é a maior amplitude em que o conjunto oscila sem o bloquinho escorregar? **Olha só para o bloquinho: na horizontal, a única força nele é o atrito.** Então é o atrito quem fornece toda a aceleração dele.
[thoughtful] Só que o atrito estático tem um teto: no máximo o coeficiente de atrito vezes o peso. **Dividindo pela massa do bloquinho, a condição vira uma condição na aceleração: ela não pode passar do coeficiente vezes a gravidade.** A massa do bloquinho cancelou.
[thoughtful] Enquanto não escorrega, os dois andam juntos, como um corpo só: **o ômega ao quadrado é a constante da mola sobre a massa total, e a aceleração máxima é ômega ao quadrado vezes a amplitude.** Primeira pergunta da receita: quem faz o papel da massa aqui? A soma das duas massas.
[thoughtful] Põe uma desigualdade dentro da outra e isola a amplitude: **a amplitude máxima é o coeficiente de atrito vezes a gravidade, dividido por ômega ao quadrado.** Abrindo o ômega ao quadrado, aparece a expressão clássica com a massa total e a constante da mola.
[thoughtful] Substituindo os números da bancada, **ômega ao quadrado dá quatrocentos**, ou seja, ômega igual a vinte radianos por segundo,
[thoughtful] e **a amplitude máxima fica em quase um centímetro.** Pouquinho! Se puxar dois centímetros, a aceleração chega a oito metros por segundo ao quadrado, o dobro do que o atrito aguenta, e ele escorrega.
[calm, satisfied] E onde escorrega primeiro? Como a aceleração cresce com o desvio, **ela é máxima nas pontas e zero no centro.** É nas pontas que o atrito trabalha no limite; no centro ele nem precisa existir. Pensa numa xícara no painel de um carro: ela escorrega na hora da freada mais forte, não quando o carro anda em velocidade constante.

---

### E4-1 · a esfera que sai do prato: onde ela solta
**Cabeçalho:** `EXERCÍCIO 4 · A ESFERA QUE SAI DO PRATO`.
**Tela:** esquema vertical (camada Three.js): base no chão em (−5,2; −2,2), mola helicoidal azul-gelo vertical subindo até uma bandeja de aço horizontal (largura 1,6 u, borda rosa) e, em cima dela, uma esfera de aço de raio 0,22 u com borda rosa. Escala 1 u = 10 cm. Linha tracejada branca fina `EQUILÍBRIO` em y = 0,4 (altura da bandeja parada com a esfera); a bandeja começa empurrada até o ponto A, em y = −1,1 (15,0 cm = 1,5 u abaixo), com a letra `A` cinza ao lado. Eixo y vertical à esquerda da mola (seta laranja **para cima**, origem no equilíbrio) com marcas em −A, 0, +A. Duas setas na esfera, desenhadas no 5.1: peso `m g` azul para baixo e normal `N` azul para cima. No 5.4 aparece a marca âmbar `y = g/ω²` em y = 1,34 (9,4 cm = 0,94 u acima do equilíbrio) com chave laranja até a linha do equilíbrio; no 5.6 uma chave cinza do ponto A até essa marca, com `0,244 m`. A bandeja sobe do A até a marca no 5.2 (uma vez, com a esfera junto). Cartão DADOS: `M = 1,50 kg (BANDEJA) · m = 0,275 kg (ESFERA) · k = 185 N/m · EMPURRADA 15,0 cm ABAIXO DO EQUILÍBRIO E SOLTA DO REPOUSO`.
**Coluna:**
- 5.1 `NA ESFERA:  N − m g = m a` (2,5) [ensina]
- 5.2 `SOLTA  ⇔  N = 0  ⇔  a = −g` (1,75) [ensina]
- 5.3 `ω² = k/(M + m) = 185/1,775 = 104,2 s⁻²` (1,0) [mecânica]
- 5.4 `a = −ω² y = −g  ⇒  y = g/ω² = 9,8/104,2 = 0,094 m` (0,25) [mecânica]
- 5.5 `0,094 m < A = 0,150 m:  SOLTA ANTES DO TOPO` (−0,5) [ensina]
- 5.6 `ACIMA DO PONTO A:  0,150 + 0,094 = 0,244 m` (moldura) (−1,25) [mecânica]
- 5.7 `✓ NO CENTRO a = 0  E  N = m g:  LÁ ELA NÃO SOLTA` (−2,0) [ensina]

**Fala:**
[curious] Quarto exercício, e agora a mola trabalha em pé. Uma bandeja de um quilo e meio em cima de uma mola vertical carrega uma esfera de metal solta, de duzentos e setenta e cinco gramas. Alguém comprime a bandeja quinze centímetros abaixo do equilíbrio e solta do repouso. Em que altura a esfera decola, quanto tempo depois e com que velocidade? **Olha só para a esfera: a normal da bandeja empurra para cima, o peso puxa para baixo, e a diferença é a massa vezes a aceleração.**
[thoughtful, emphatic] A bandeja só sabe empurrar, nunca puxar a esfera de volta. **Então a esfera solta no instante em que a normal zera, e aí a aceleração dela é a da gravidade para baixo.** Enquanto a bandeja freia mais devagar que a gravidade, ela ainda empurra a esfera; quando tenta frear mais rápido, a esfera descola.
[thoughtful] A bancada até esse instante é o conjunto todo, bandeja mais esfera: **ômega ao quadrado é a constante da mola sobre a massa total, cento e quatro por segundo ao quadrado.**
[thoughtful] No MHS, a aceleração é menos ômega ao quadrado vezes a posição, e precisa valer menos a gravidade. Repara que isso só pode acontecer acima do equilíbrio, que é onde a aceleração aponta para baixo. **A posição sai a gravidade sobre ômega ao quadrado: nove vírgula quatro centímetros acima do equilíbrio.** E olha que bonito: nove vírgula quatro centímetros é exatamente quanto a mola estava comprimida no equilíbrio. A esfera decola no instante em que a mola volta ao tamanho natural.
[thoughtful] E isso cabe no movimento? **Nove vírgula quatro é menos que os quinze de amplitude**, então ela passa por ali antes do topo e decola; com amplitude menor, nunca perderia contato.
[thoughtful] Somando os quinze centímetros desde o ponto mais baixo, chamado de A na tela: **quinze mais nove vírgula quatro, vinte e quatro vírgula quatro centímetros.**
[calm, satisfied] Confere uma tentação clássica: muita gente chuta que a esfera sai no centro, onde a velocidade é máxima. **Mas no centro a aceleração é zero e a normal é igual ao peso**: a bandeja ainda está sustentando a esfera com folga. Quem descola a esfera é a aceleração, não a velocidade.

---

### E4-2 · quando ela solta, e com que velocidade
**Tela:** o mesmo esquema, agora com o círculo de referência à direita da mola: centro (−2,4; 0,4), raio 1,5 u (= A, na mesma escala de 1 u = 10 cm), eixo de referência **vertical**, ponteiro laranja começando apontado **para baixo** (bandeja no A). No 6.3 o ponteiro gira anti-horário 128,8° (arco âmbar a partir da vertical para baixo) e a projeção tracejada branca cai na altura da marca `y = g/ω²`; a bandeja acompanha. No 6.6 a seta v violeta para cima na esfera. No 6.8 a esfera se separa da bandeja e sobe sozinha 7,3 cm (0,73 u) por uma trajetória tracejada até y = 2,07, com chave cinza `0,073 m`; a bandeja segue no MHS até o topo, em y = 1,9.
**Coluna:**
- 6.1 `y = −A cos ωt   (SAI DO PONTO MAIS BAIXO, DO REPOUSO)` (2,5) [ensina]
- 6.2 `−0,150 cos ωt = 0,094  ⇒  cos ωt = −0,627` (1,75) [mecânica]
- 6.3 `ωt = 2,249 rad = 128,8°` (1,0) [mecânica]
- 6.4 `ω = √104,2 = 10,21 rad/s  ⇒  t = 2,249/10,21 = 0,220 s` (moldura) (0,25) [mecânica]
- 6.5 `v = ω √(A² − y²) = 10,21 · √(0,0225 − 0,00884)` (−0,5) [mecânica]
- 6.6 `v = 1,19 m/s,  PARA CIMA` (moldura) (−1,25) [mecânica]
- 6.7 `✓ v = A ω sen ωt = 0,150 · 10,21 · 0,778 = 1,19 m/s` (−2,0) [ensina]
- 6.8 `DEPOIS, SOZINHA:  SOBE MAIS v²/(2g) = 0,073 m` (−2,75) [ensina]

**Fala:**
[thoughtful] Agora o "quando", e quem responde é o círculo. A bandeja sai do ponto mais baixo e parada, **então a posição é menos a amplitude vezes o cosseno de ômega t**, com o ponteiro começando apontado para baixo no círculo de eixo vertical.
[thoughtful] **Igualando a nove vírgula quatro centímetros, o cosseno de ômega t dá menos zero vírgula seiscentos e vinte e sete.** Negativo, porque a bandeja já passou do equilíbrio para cima e o ponteiro cruzou a horizontal.
[thoughtful] Fazendo o arco-cosseno, **o ângulo é dois vírgula vinte e cinco radianos, quase cento e vinte e nove graus de volta.** No círculo: o ponteiro saiu de baixo, passou da horizontal e ainda não chegou no topo.
[thoughtful] **Dividindo pelo ômega, dez vírgula dois, dá zero vírgula vinte e dois segundo.** Pouco mais de um quinto de segundo depois de soltar, a esfera perde o contato.
[thoughtful] E com que velocidade ela sai? Terceira pergunta da receita: a energia responde o "quanto", dando a velocidade em função da posição: **ômega vezes a raiz da amplitude ao quadrado menos a posição ao quadrado.**
[thoughtful] Substituindo os valores da tela e escolhendo o sinal positivo, já que ela ainda está subindo: **dá um vírgula dezenove metro por segundo, para cima.**
[calm, satisfied] Confere pelo outro caminho, derivando a posição no tempo: **a amplitude vezes ômega vezes o seno do mesmo ângulo, o mesmo um vírgula dezenove.**
[curious] E a partir daí a esfera vira um lançamento vertical livre, sem bandeja nenhuma: **sobe mais uns sete centímetros sozinha**, enquanto a bandeja completa a subida até o topo e já começa a voltar. Na descida elas se reencontram, mas isso já é outra história.

---

### E5-1 · o açougueiro: a queda e a colisão
**Cabeçalho:** `EXERCÍCIO 5 · O AÇOUGUEIRO`.
**Tela:** balança de prato: base no chão (y = −2,2), mola vertical helicoidal azul-gelo subindo até um prato de aço (largura 1,4 u) em y = −0,2. Uma peça de carne (bloco arredondado, cor de carne com borda rosa) parada a 1,6 u acima do prato (escala 1 u = 25 cm: h = 0,40 m = 1,6 u), chave GEO com `h`. No 7.1 a carne cai (trajetória tracejada), com a seta v violeta crescendo; no 7.2 toca o prato e os dois seguem juntos com a seta V violeta menor. Cartão DADOS: `k = 400 N/m · m_p = 0,200 kg (PRATO) · m_c = 2,2 kg (CARNE) · h = 0,40 m`.
**Coluna:**
- 7.1 `QUEDA:  v = √(2 g h) = √(2 · 9,8 · 0,40) = 2,80 m/s` (2,5) [mecânica]
- 7.2 `GRUDA:  m_c v = (m_c + m_p) V` (1,75) [ensina]
- 7.3 `V = 2,2 · 2,80/2,4 = 2,57 m/s` (1,0) [mecânica]
- 7.4 `K:  8,62 J → 7,91 J   (0,72 J VIRAM CALOR E SOM)` (0,25) [ensina]

**Fala:**
[curious] Quinto exercício, e esse mistura três assuntos de uma vez. Uma balança de açougue: um prato apoiado numa mola vertical, e o açougueiro deixa cair uma peça de carne de quarenta centímetros de altura. Ela gruda no prato e o conjunto passa a oscilar. Qual é a amplitude e qual é o período? **Primeiro a queda livre: a velocidade da carne ao chegar no prato é a raiz de dois vezes a gravidade vezes a altura, dois vírgula oito metros por segundo.**
[thoughtful] Agora a colisão. Ela é muito rápida e a carne gruda no prato, então a energia mecânica não se conserva e o impulso da mola e do peso durante o impacto é desprezível. **O momento se conserva: o momento da carne antes é o momento da carne com o prato depois.**
[thoughtful] Isolando a velocidade do conjunto logo após o impacto, **a velocidade logo depois da colisão fica dois vírgula cinquenta e sete metros por segundo**: um pouco menor que antes, porque agora a carne carrega o prato junto.
[thoughtful] E dá para medir quanta energia a colisão consumiu: **a energia cinética cai de oito vírgula sessenta e dois para sete vírgula noventa e um joules.** Quase três quartos de joule viraram calor, som e deformação da carne. Repara que a fração perdida é exatamente a massa do prato dividida pela massa total, uns oito por cento.

---

### E5-2 · o equilíbrio mudou
**Tela:** o mesmo esquema, agora com carne e prato juntos. Duas linhas tracejadas horizontais: `EQUILÍBRIO ANTIGO` (cinza, na altura do prato vazio) e `NOVO EQUILÍBRIO` (branca), 5,39 cm abaixo (na tela 0,22 u, mesma escala de 1 u = 25 cm: pequeno mas visível, com a chave y₀). Eixo y apontando para baixo (seta laranja) com origem no novo equilíbrio. No 8.3 aparecem y₀ (chave laranja do novo equilíbrio até o prato, para cima) e a seta V violeta para baixo. No 8.6 o círculo de referência (raio = A na mesma escala de 1 u = 25 cm: 0,82 u) aparece à direita do prato, centro (−1,6; y do novo equilíbrio), com o eixo de referência vertical; o triângulo y₀, v₀/ω, A desenhado dentro dele.
**Coluna:**
- 8.1 `y PARA BAIXO, A PARTIR DO NOVO EQUILÍBRIO` (2,5) [ensina]
- 8.2 `k Δ = m_c g  ⇒  Δ = 2,2 · 9,8/400 = 0,0539 m` (1,75) [mecânica]
- 8.3 `LARGADA:  y₀ = −0,0539 m,   v₀ = +2,57 m/s` (1,0) [ensina]
- 8.4 `ω = √(k/(m_c + m_p)) = √(400/2,4) = 12,9 rad/s` (0,25) [mecânica]
- 8.5 `v₀/ω = 2,57/12,9 = 0,199 m` (−0,5) [mecânica]
- 8.6 `A = √(y₀² + (v₀/ω)²) = √(0,00291 + 0,0395) = 0,206 m` (moldura) (−1,25) [mecânica]
- 8.7 `T = 2π/ω = 2π/12,9 = 0,487 s` (moldura) (−2,0) [mecânica]
- 8.8 `✓ ½(2,4)(2,57)² + ½(400)(0,0539)² = ½(400)(0,206)² ≈ 8,49 J` (−2,75) [ensina]

**Fala:**
[thoughtful, emphatic] Aqui mora o pulo do gato do exercício. Quando a carne gruda, o equilíbrio muda de lugar: a mola agora precisa sustentar mais peso, então o ponto de repouso desce. **Vou medir tudo para baixo, a partir desse novo equilíbrio**, porque é em torno dele que o conjunto vai oscilar.
[thoughtful] Quanto ele desce? A mola precisa comprimir o bastante para segurar o peso extra da carne: **a constante da mola vezes esse deslocamento é o peso da carne, e dá cinco vírgula quatro centímetros.**
[thoughtful, emphatic] Então, no instante exato da colisão, o prato não está no equilíbrio novo: **está cinco vírgula quatro centímetros acima dele, e descendo a dois vírgula cinquenta e sete metros por segundo.** Como o eixo aponta para baixo, essa posição inicial entra negativa. Segunda pergunta da receita: a colisão escolheu a largada.
[thoughtful] E a bancada? Agora as duas massas oscilam juntas: **o ômega é a raiz da constante da mola sobre a massa total, doze vírgula nove radianos por segundo.**
[thoughtful] Agora é o mesmo triângulo retângulo de sempre no círculo: **a velocidade inicial sobre ômega vale quase vinte centímetros**,
[thoughtful] e **a amplitude é a hipotenusa: zero vírgula duzentos e seis metro, uns vinte e um centímetros.** Quem esquece que o equilíbrio mudou e usa só o cateto da velocidade erra o resultado por pouco, e erra a física por muito.
[thoughtful] **O período é dois pi sobre ômega: zero vírgula quarenta e nove segundo, meio segundo quase cravado.**
[calm, satisfied] Confere pela energia, medindo a deformação a partir do equilíbrio novo: **cinética depois da colisão mais a energia da mola no ponto de largada dá a energia da mola na ponta, oito e meio joules dos dois lados.** O peso some dessa conta justamente porque medimos do equilíbrio novo: na mola vertical, a gravidade só muda o centro.

---

### E6-1 · quem é o k? molas dos dois lados
**Cabeçalho:** `EXERCÍCIO 6 · QUEM É O k?`.
**Tela:** montagem (a) do livro, vertical: teto (suporte em y = 2,9), mola k₁ (azul-gelo) descendo até o bloco (borda rosa, centro em (−3,8; 0,6)), mola k₂ do bloco até o chão (y = −2,2). No 9.1 o bloco desce y (seta laranja) e fantasmas mostram a posição de equilíbrio. No 9.2 a mola de cima ganha a seta azul para cima (−k₁y) no bloco; no 9.3 a de baixo ganha outra seta azul para cima (−k₂y). Cartão DADOS: `k₁ = 100 N/m · k₂ = 300 N/m · m = 1,00 kg`.
**Coluna:**
- 9.1 `DESCE y A PARTIR DO EQUILÍBRIO` (2,5) [ensina]
- 9.2 `MOLA DE CIMA: ESTICA MAIS y  ⇒  −k₁ y` (1,75) [ensina]
- 9.3 `MOLA DE BAIXO: COMPRIME MAIS y  ⇒  −k₂ y` (1,0) [ensina]
- 9.4 `F = −(k₁ + k₂) y  ⇒  k_a = k₁ + k₂` (moldura) (0,25) [mecânica]
- 9.5 `ω_a = √((k₁ + k₂)/m) = √(400/1,00) = 20 rad/s` (−0,5) [mecânica]
- 9.6 `✓ O PESO SÓ MUDA O EQUILÍBRIO, NÃO O ω` (−1,25) [ensina]

**Fala:**
[thoughtful] Sexto exercício, e ele é a primeira pergunta da receita em estado puro: quem faz o papel da constante da mola? Sempre que houver molas associadas, o método é o mesmo: **desloca o bloco um pouquinho a partir do equilíbrio e soma as forças extras.**
[thoughtful] Aqui o bloco está preso entre duas molas, uma em cima e outra embaixo. Empurra ele um tantinho para baixo: **a mola de cima estica esse tantinho a mais, e puxa para cima.**
[thoughtful] **E a de baixo é comprimida esse mesmo tantinho a mais, e empurra para cima também.** As duas trabalham juntas, somando esforços contra o desvio.
[thoughtful] **A força extra é menos a soma das duas constantes vezes o desvio**: as constantes simplesmente se somam. É a associação em paralelo, mesmo com uma mola de cada lado do bloco.
[thoughtful] Com os números do cartão, **ômega dá raiz de quatrocentos, vinte radianos por segundo.**
[calm, satisfied] E o peso do bloco? **O peso só define onde fica o equilíbrio; ele não muda o ômega**, porque é constante e não muda com o desvio. Mesmo que as molas já estejam pré-esticadas no equilíbrio, a gravidade só desloca o centro e deixa o ritmo em paz.

---

### E6-2 · uma depois da outra, e a mola cortada
**Tela:** montagem (b): teto, mola k₁, um ponto de junção (bolinha GEO pequena), mola k₂, bloco. No 10.1 a mesma seta azul F aparece nas duas molas (a força que passa por elas); no 10.2 chaves laranja y₁ e y₂ ao lado das molas e a chave y total. No 13.5, à direita do esquema, uma mola sozinha é cortada no meio por uma linha tracejada âmbar; as duas metades em série ganham `k_meia` cada uma.
**Coluna:**
- 10.1 `A MESMA FORÇA PASSA PELAS DUAS:  F = k₁ y₁ = k₂ y₂` (2,5) [ensina]
- 10.2 `y = y₁ + y₂ = F/k₁ + F/k₂` (1,75) [mecânica]
- 10.3 `1/k_b = 1/k₁ + 1/k₂  ⇒  k_b = k₁ k₂/(k₁ + k₂)` (moldura) (1,0) [mecânica]
- 10.4 `k_b = 100 · 300/400 = 75 N/m;   ω_b = √75 = 8,66 rad/s` (0,25) [mecânica]
- 10.5 `MOLA CORTADA AO MEIO: DUAS METADES EM SÉRIE DÃO k` (−0,5) [ensina]
- 10.6 `k_meia · k_meia/(2 k_meia) = k  ⇒  k_meia = 2k` (−1,25) [mecânica]
- 10.7 `✓ COM MEIA MOLA, f FICA √2 VEZES MAIOR` (−2,0) [ensina]

**Fala:**
[thoughtful] Agora uma mola pendurada na outra, em fila, com o bloco lá embaixo. Como as molas não têm massa, a força que entra numa ponta sai igual na outra: **cada mola segura o que está abaixo dela, e o que está abaixo das duas é o mesmo bloco: a mesma força passa pelas duas molas.**
[thoughtful] Só que cada uma estica conforme a sua própria rigidez, e **o desvio do bloco é a soma dos dois esticamentos.**
[thoughtful] Dividindo tudo pela força, **os inversos das constantes é que se somam.** Fica o produto sobre a soma, sempre menor que a menor das duas: duas molas em fila viram uma mola mais comprida, mais mole.
[thoughtful] Com os números do cartão, **a constante cai para setenta e cinco newtons por metro, e ômega dá oito vírgula sessenta e seis radianos por segundo.** Com exatamente as mesmas duas molas, o bloco oscila mais de duas vezes mais devagar do que na montagem anterior.
[curious] Agora um teste clássico de compreensão: corta uma mola ao meio. Qual é a constante de cada metade? **Pensa ao contrário: as duas metades, uma depois da outra, formam a mola inteira.**
[thoughtful] **Duas metades iguais em série dão metade da constante de uma delas, e isso tem que ser a constante da mola inteira: cada metade tem o dobro.** Pensa também direto na força: para esticar a mola inteira um centímetro, cada metade só estica meio centímetro sob a mesma força, então ela é duas vezes mais dura.
[calm, satisfied] Logo, com a mesma massa, **a frequência com meia mola fica raiz de dois vezes maior.** Mola mais curta é mais dura e vibra mais rápido: é por isso que um trampolim curto é bem mais nervoso que um comprido.

---

### E7 · o densímetro
**Cabeçalho:** `EXERCÍCIO 7 · O DENSÍMETRO`.
**Tela:** um recipiente de vidro (camada Three.js: paredes finas GEO, líquido azul translúcido, superfície em y = 0,6) e, flutuando em pé, um densímetro: bulbo de vidro com lastro escuro no fundo e uma haste cilíndrica fina para cima (seção A, borda cinza), com riscos de escala na haste. Esquema fora de escala (a haste real tem 0,5 cm², fica engrossada na tela), etiqueta pequena `FORA DE ESCALA`. Linha tracejada branca `EQUILÍBRIO` na marca da haste que fica na superfície. No 11.2 o densímetro afunda y (chave laranja y entre a marca e a superfície) e o pedaço extra submerso da haste ganha contorno laranja fino, com a seta azul `ρ g A y` para cima no bulbo; no 11.6 ele é solto e sobe e desce (MHS com T = 2,20 s de tela). Eixo y para baixo (seta laranja), origem no equilíbrio. Cartão DADOS: `A = 0,50 cm² (SEÇÃO DA HASTE) · V₀ = 60 cm³ (VOLUME SUBMERSO NO EQUILÍBRIO) · ρ: DENSIDADE DO LÍQUIDO · M: MASSA DO DENSÍMETRO`.
**Coluna:**
- 11.1 `EQUILÍBRIO:  ρ g V₀ = M g  ⇒  M = ρ V₀` (2,5) [ensina]
- 11.2 `AFUNDA y:  EMPUXO EXTRA ρ g A y, PARA CIMA` (1,75) [ensina]
- 11.3 `F = −(ρ g A) y  ⇒  k_ef = ρ g A` (1,0) [ensina]
- 11.4 `ω² = k_ef/M = ρ g A/(ρ V₀) = g A/V₀` (moldura) (0,25) [mecânica]
- 11.5 `ω² = 9,8 · 0,50·10⁻⁴/(60·10⁻⁶) = 8,17 s⁻²` (−0,5) [mecânica]
- 11.6 `ω = 2,86 rad/s  ⇒  T = 2π/ω = 2,20 s` (moldura) (−1,25) [mecânica]
- 11.7 `✓ (m/s²) · m²/m³ = 1/s²` (−2,0) [ensina]
- 11.8 `LÍQUIDO MAIS DENSO  ⇒  V₀ MENOR  ⇒  T MENOR` (−2,75) [ensina]

**Fala:**
[curious] Sétimo exercício, e aqui não há nenhuma mola à vista. Um densímetro, aquele tubinho de vidro com lastro no fundo que flutua em pé para medir densidade. Empurra ele um pouquinho para baixo e solta: ele sobe e desce. Mostre que é um MHS e ache o período. **Primeiro o equilíbrio: o empuxo, que é a densidade vezes a gravidade vezes o volume submerso, segura o peso.** Então a massa do densímetro é a densidade do líquido vezes esse volume.
[thoughtful] Agora afunda ele um pouco a partir dessa marca, supondo a haste cilíndrica e desprezando o arrasto do líquido. **Entra mais um pedaço da haste no líquido, com volume igual à área da haste vezes o afundamento, e aparece um empuxo extra para cima.**
[thoughtful, emphatic] Primeira pergunta da receita: quem faz o papel da constante da mola? **A força extra é proporcional ao desvio e contra ele: a mola aqui é o próprio líquido, com constante igual à densidade vezes a gravidade vezes a área da haste.**
[thoughtful] **Ômega ao quadrado é essa constante sobre a massa, e a densidade cancela: sobra a gravidade vezes a área, sobre o volume submerso.**
[thoughtful] Passando a área da haste e o volume submerso para metros, a conta na tela entrega: **ômega ao quadrado dá oito vírgula dezessete por segundo ao quadrado.**
[thoughtful] Tirando a raiz e invertendo para o período, **ômega dá dois vírgula oitenta e seis radianos por segundo, e o período, dois vírgula dois segundos**: um balanço bem preguiçoso, dá para contar olhando o relógio.
[calm, satisfied] Confere a unidade: **metro por segundo ao quadrado, vezes metro quadrado, sobre metro cúbico, dá um por segundo ao quadrado.** Bate certinho com ômega ao quadrado.
[thoughtful] E uma sutileza: a densidade sumiu da fórmula escrita assim, mas volta escondida dentro do volume submerso. **Num líquido mais denso o densímetro afunda menos, e por isso oscila mais rápido.** E é exatamente por afundar menos que a gente lê a densidade direto nos riscos da haste.

---

### E8-1 · energia e fase: do gráfico ao phi
**Cabeçalho:** `EXERCÍCIO 8 · ENERGIA E FASE`.
**Tela:** gráfico de U × x à esquerda: origem (−3,8; −2,0), x de −0,30 a +0,30 m (1 u = 0,10 m, eixo de −6,8 a −0,8), U de 0 a 0,25 J (1 u = 0,10 J, até y = 0,5). Parábola U(x) magenta. Linha E = 0,200 J branca (y = 0,0). No 12.2 os pontos de retorno ±A = ±0,200 m (laranja) onde a linha encontra a parábola. No 12.3 o ponto x = A/2 com a barra U = 0,050 J. No 12.4 os pontos K = U em ±0,141 (barra magenta até a metade de E, ciano da metade até E). No 12.5 a largada x₀ = −0,167 m: barra magenta até 0,140 J e ciano de 0,140 a 0,200 J. No 12.6 um círculo de referência pequeno no alto à esquerda (centro (−5,6; 2,1), raio 0,9 u) com o ponteiro no 3º quadrante (−147°). No 12.8 um mostrador de calculadora (retângulo cinza) `tg⁻¹(0,655) = 33,2°` e o ponteiro fantasma riscado no 1º quadrante. Cartão DADOS: `m = 0,200 kg · k = 10,0 N/m (ω = 7,07 rad/s) · U₀ = 0,140 J · K₀ = 0,060 J · x₀ < 0, v₀ > 0`.
**Coluna:**
- 12.1 `E = U₀ + K₀ = 0,140 + 0,060 = 0,200 J` (2,5) [mecânica]
- 12.2 `NA PONTA K = 0:  ½ k A² = E  ⇒  A = √(2E/k) = 0,200 m` (1,75) [mecânica]
- 12.3 `U(A/2) = ½ k (A/2)² = E/4 = 0,050 J` (1,0) [ensina]
- 12.4 `K = U  ⇒  U = E/2  ⇒  x = ±A/√2 = ±0,141 m` (0,25) [mecânica]
- 12.5 `x₀ = −√(2U₀/k) = −0,167 m;   v₀ = +√(2K₀/m) = +0,775 m/s` (−0,5) [mecânica]
- 12.6 `cos φ = x₀/A = −0,837;   sen φ = −v₀/(ωA) = −0,548` (−1,25) [mecânica]
- 12.7 `cos < 0, sen < 0  ⇒  3º QUADRANTE:  φ = −2,56 rad ≈ −147°` (moldura) (−2,0) [ensina]
- 12.8 `⚠ tg⁻¹(−v₀/(ω x₀)) = +0,58 rad:  ERRA POR π` (−2,75) [ensina]

**Fala:**
[thoughtful] Oitavo exercício: energia e fase, em duas partes, e a segunda sobe bem o degrau. Na primeira, o bloco começa com zero vírgula cento e quarenta joule de energia potencial e zero vírgula zero seis de cinética. **A energia total é a soma: zero vírgula dois joule, e ela não muda mais.** No gráfico, é essa linha branca horizontal.
[thoughtful] A amplitude aparece onde a linha da energia encontra a parábola: ali a cinética zerou e tudo virou energia elástica. **Meio da constante da mola vezes a amplitude ao quadrado igual à energia total dá amplitude de vinte centímetros.** Terceira pergunta da receita: "quanto" é com energia.
[curious] E na metade da amplitude, quanto vale a potencial? A tentação é responder metade, mas a energia da mola vai com o quadrado: **metade da distância dá um quarto da energia, cinco centésimos de joule.** O resto, três quartos, ainda é cinética.
[thoughtful] E onde a cinética empata com a potencial? Cada uma fica com metade da energia total: **o quadrado da posição vale metade do quadrado da amplitude, e a posição é a amplitude sobre raiz de dois, uns catorze centímetros**, de cada lado. Repara que esse empate acontece mais perto da ponta do que do centro.
[thoughtful] Agora a fase. O enunciado avisa que o bloco larga à esquerda do equilíbrio e andando para a direita. **Da energia potencial sai a posição inicial, menos dezessete centímetros, e da cinética sai a velocidade, pouco mais de setenta e sete centímetros por segundo, positiva.** Cada raiz quadrada abre dois sinais, e são essas duas palavras do enunciado que escolhem menos na posição e mais na velocidade.
[thoughtful] **Com o cosseno e o seno de phi separados, cada um com seu sinal**, como sempre: cosseno vem da posição, e o seno vem da velocidade com o sinal trocado.
[thoughtful, emphatic] Os dois dão negativos: **o ponteiro está no terceiro quadrante, e phi vale menos dois vírgula cinquenta e seis radianos**, uns cento e quarenta e sete graus abaixo do eixo.
[curious] E olha a armadilha de sempre: quem divide seno por cosseno e aperta o arco-tangente direto na calculadora **ganha zero vírgula cinquenta e oito radiano, que está no primeiro quadrante.** Errou por pi, meia volta inteira: esse phi colocaria o bloco do lado direito e andando para a esquerda. A tangente não distingue sinais opostos juntos; olhar seno e cosseno separados nunca erra.

---

### E8-2 · depois de um quarto de período
**Tela:** círculo de referência grande à esquerda, centro (−3,8; 0,4), raio 2,0 u. No 8.1, um ponteiro laranja numa posição φ genérica e outro, tracejado, girado de 90° (o instante T/4), com o arco âmbar de 90° entre os dois; projeção horizontal do segundo ponteiro (sombra x = −A sen φ). No 13.4 aparecem os quatro ponteiros de largada (âmbar fino) em +30°, −30°, +150°, −150°; no 13.7 os quatro ponteiros girados de 90° (laranja) com as sombras em x = ±A/2 (marcas laranja no eixo). Ao lado do círculo, uma barra de energia vertical (x = −0,9) dividida K ciano 3/4 e U magenta 1/4 a partir do 13.6.
**Coluna:**
- 13.1 `t = T/4  ⇒  ωt = π/2:   x = A cos(π/2 + φ) = −A sen φ` (2,5) [ensina]
- 13.2 `U = ½ k A² sen²φ,   K = E − U = ½ k A² cos²φ` (1,75) [mecânica]
- 13.3 `K = 3U  ⇒  cos²φ = 3 sen²φ  ⇒  tg²φ = 1/3` (1,0) [mecânica]
- 13.4 `tg φ = ±1/√3  ⇒  φ = ±π/6   OU   φ = ±5π/6` (0,25) [ensina]
- 13.5 `φ = ±π/6 ± π:   QUATRO RESPOSTAS` (moldura) (−0,5) [ensina]
- 13.6 `sen²φ = 1/4  ⇒  U = E/4,   K = 3E/4` (−1,25) [mecânica]
- 13.7 `✓ NO CÍRCULO: GIRA 90° E A SOMBRA CAI EM x = ±A/2` (−2,0) [ensina]

**Fala:**
[curious] Agora a segunda parte, e ela é linda. Um oscilador parte no instante inicial e, um quarto de período depois, a energia cinética vale três vezes a potencial. Qual é a fase inicial? Dê todas as possibilidades. Repara que não há número nenhum, nem amplitude, nem massa. **Um quarto de período é um quarto de volta: o ângulo andou pi sobre dois, e o cosseno de pi sobre dois mais phi é menos o seno de phi.**
[thoughtful] Então a energia potencial nesse instante depende do seno ao quadrado de phi, e **a cinética, que é o resto da energia, depende do cosseno ao quadrado.**
[thoughtful] **A condição cinética igual a três vezes a potencial vira tangente ao quadrado de phi igual a um terço.** A amplitude, a massa e a mola cancelaram todas.
[thoughtful] Tirando a raiz, a tangente vale mais ou menos um sobre raiz de três: **trinta graus, mais ou menos pi sobre seis, ou cento e cinquenta graus, mais ou menos cinco pi sobre seis.**
[thoughtful, emphatic] **São quatro respostas, que a gente resume numa forma só: mais ou menos pi sobre seis, mais ou menos pi.** Somar ou subtrair pi é só dar meia volta no círculo, o que mantém o quadrado do seno igual. A pergunta "dê todas" está ali justamente para pegar quem para na primeira.
[thoughtful] E dá para conferir direto na energia: **seno ao quadrado igual a um quarto quer dizer potencial igual a um quarto da energia**, e cinética igual a três quartos, o triplo certinho.
[calm, satisfied] No círculo de referência, isso ganha uma cara só. **Os quatro ponteiros de largada giram noventa graus, e a sombra de todos cai em mais ou menos metade da amplitude.** E metade da distância, a gente acabou de provar, é um quarto da energia. As quatro fases são exatamente as quatro maneiras de chegar na metade do caminho depois de um quarto de volta.

---

### E9-1 · as duas partículas: a fase de cada uma
**Cabeçalho:** `EXERCÍCIO 9 · AS DUAS PARTÍCULAS`.
**Tela:** duas paredes (x = −7,0 e x = −0,6), duas molas horizontais azul-gelo, duas partículas (esferas aço, borda rosa, raio 0,16 u) que no equilíbrio se encostam no centro x = −3,8, piso y = −1,8. Escala 1 u = 1,25 cm (A = 2 cm = 1,6 u). Largada: partícula 1 em −0,8 u com seta v violeta para a esquerda; partícula 2 em +0,8 u com seta para a direita. Círculo de referência acima: centro (−3,8; 1,2), raio 1,6 u. No 14.4 o ponteiro 2 (laranja-escuro `#B8692E`) em −60°; no 14.5 o ponteiro 1 (laranja-claro `#F2A65E`) em +120°, oposto; projeções tracejadas até cada partícula. Cartão DADOS: `m = 10 g · k = 100 N/m · PARTÍCULA 1: x = −1 cm, v = −√3 m/s · PARTÍCULA 2: x = +1 cm, v = +√3 m/s`.
**Coluna:**
- 14.1 `ω = √(k/m) = √(100/0,010) = 100 rad/s` (2,5) [mecânica]
- 14.2 `v₀/ω = √3/100 m = √3 cm` (1,75) [mecânica]
- 14.3 `A = √(x₀² + (v₀/ω)²) = √(1 + 3) cm = 2 cm` (1,0) [mecânica]
- 14.4 `2:  cos φ₂ = 1/2,   sen φ₂ = −√3/2   ⇒  φ₂ = −π/3` (0,25) [ensina]
- 14.5 `1:  cos φ₁ = −1/2,  sen φ₁ = +√3/2  ⇒  φ₁ = 2π/3 = φ₂ + π` (−0,5) [ensina]
- 14.6 `x₂ = 0,02 cos(100 t − π/3) = −x₁   (m)` (moldura) (−1,25) [ensina]
- 14.7 `✓ UMA É O ESPELHO DA OUTRA` (−2,0) [ensina]

**Fala:**
[curious] Nono exercício, juntando tudo o que veio antes. Duas partículas iguais de dez gramas, cada uma numa mola de cem newtons por metro presa a paredes opostas, se encostando no centro em equilíbrio. A gente afasta cada uma um centímetro para fora e lança para fora com raiz de três metros por segundo. Queremos as equações, a colisão e a energia. **A bancada é a mesma para as duas: ômega igual a cem radianos por segundo.**
[thoughtful] **A velocidade inicial sobre ômega dá raiz de três centímetros**, e o triângulo retângulo aparece de novo:
[thoughtful] **a amplitude é a raiz de um mais três, dois centímetros.** Olha os lados: um, raiz de três e dois, o clássico triângulo de trinta e sessenta graus.
[thoughtful] Partícula dois, a da direita: posição e velocidade positivas, logo seno negativo. **Cosseno de phi positivo, meio, e seno negativo, menos raiz de três sobre dois. Quarto quadrante: phi igual a menos pi sobre três.**
[thoughtful] Partícula um, a da esquerda: tudo vem com o sinal trocado em relação à partícula dois, **cosseno negativo e seno positivo, segundo quadrante: dois pi sobre três**, que é exatamente a fase da outra somada com pi.
[thoughtful, emphatic] Somar pi na fase simplesmente inverte o sinal do cosseno, como você vê no círculo. Então **a posição da partícula dois é dois centímetros vezes o cosseno de cem t menos pi sobre três, e a da partícula um é exatamente menos isso.**
[calm, satisfied] **Uma é o espelho da outra**, em todo instante do movimento. No círculo de referência, são dois ponteiros sempre diametralmente opostos, girando juntos no mesmo ritmo. E essa simetria resolve quase sozinha a próxima pergunta.

---

### E9-2 · quando batem e quanta energia
**Tela:** o ponteiro 2 gira de −60° até +90°, deixando o arco âmbar de 150°; as partículas se afastam até ±2 cm (marca no instante π/300 s) e voltam até se tocar no centro (flash nenhum; só um traço GEO curto marcando o toque). Ao lado do círculo, a fração `150°/360° = 5/12` em âmbar no 15.4. No 15.5 duas barras de energia (uma por partícula) iguais, brancas, somando.
**Coluna:**
- 15.1 `BATEM QUANDO x₁ = x₂  ⇔  x₂ = 0` (2,5) [ensina]
- 15.2 `100 t − π/3 = π/2  ⇒  t = (5π/6)/100 = π/120 s` (1,75) [mecânica]
- 15.3 `t ≈ 0,0262 s ≈ 26 ms` (moldura) (1,0) [mecânica]
- 15.4 `PELO CÍRCULO:  (150°/360°) · T = (5/12)(2π/100) = π/120 s` (0,25) [ensina]
- 15.5 `E = 2 · ½ k A² = 100 · (0,02)² = 0,04 J` (moldura) (−0,5) [mecânica]
- 15.6 `✓ NA LARGADA: 2 · (½ · 0,010 · 3 + ½ · 100 · 0,0001) = 0,04 J` (−1,25) [mecânica]

**Fala:**
[curious] Elas colidem? No começo elas se afastam ainda mais, porque saíram lançadas para fora, chegam nos dois centímetros e aí voltam. **Como uma é o espelho da outra, elas se encontram exatamente no meio, quando a posição da partícula dois volta a zero.**
[thoughtful] O cosseno zera pela primeira vez quando a fase chega em pi sobre dois. **Igualando a fase a pi sobre dois, o tempo de encontro sai pi sobre cento e vinte segundo.**
[thoughtful] Em número decimal, **uns vinte e seis milissegundos.** Muito rápido: essas molas são bem duras para massas de apenas dez gramas.
[calm] E o círculo entrega a mesma resposta sem equação nenhuma: **o ponteiro sai de menos sessenta graus e tem que chegar a noventa, cento e cinquenta graus, que são cinco doze avos da volta.** Cinco doze avos do período dá o mesmo pi sobre cento e vinte.
[thoughtful] Por fim, a energia total do par: **duas partículas, cada uma com meio da constante da mola vezes a amplitude ao quadrado, total de quatro centésimos de joule.**
[calm, satisfied] Confere direto na largada, somando cinética e potencial das duas: **cada uma tem quinze milésimos de cinética e cinco de potencial, vinte milésimos; as duas juntas, quatro centésimos.** Bateu cravado. Amplitude, fase e energia saíram todas da mesma largada.

---

### E10-1 · o sino silencioso
**Cabeçalho:** `EXERCÍCIO 10 · PÊNDULOS`.
**Tela:** sino grande (camada Three.js: perfil de sino em revolução, aço escuro, borda superior presa a uma viga de madeira em (−3,8; 2,7)), com o eixo de suspensão marcado por um pino; o CM (⊕ branco) a d = 0,60 m abaixo do eixo (escala 1 u = 0,30 m: d = 2,0 u); dentro, o badalo: haste fina GEO pendurada no **mesmo eixo** com uma bola rosa na ponta (comprimento L = 0,882 m = 2,94 u, a bola aparece abaixo da boca do sino). Sino e badalo oscilam juntos, com o mesmo ângulo, por todo o exercício (é o "silêncio"). Chaves cinza `d` e `L`. Cartão DADOS: `M = 34,0 kg · I = 18,0 kg·m² (EM TORNO DO EIXO) · d = 0,60 m · BADALO: 1,8 kg NUMA HASTE LEVE DE COMPRIMENTO L`.
**Coluna:**
- 16.1 `SINO (PÊNDULO FÍSICO):  T = 2π √(I/(M g d))` (2,5) [ensina]
- 16.2 `BADALO (PÊNDULO SIMPLES):  T = 2π √(L/g)` (1,75) [ensina]
- 16.3 `SILÊNCIO  ⇔  MESMO T  ⇔  L/g = I/(M g d)` (1,0) [ensina]
- 16.4 `L = I/(M d) = 18,0/(34,0 · 0,60) = 18,0/20,4 = 0,882 m` (moldura) (0,25) [mecânica]
- 16.5 `T = 2π √(0,882/9,8) = 1,88 s` (−0,5) [mecânica]
- 16.6 `L = COMPRIMENTO EQUIVALENTE DO SINO` (−1,25) [ensina]
- 16.7 `✓ A MASSA DO BADALO NÃO ENTRA;  kg·m²/(kg·m) = m` (−2,0) [ensina]

**Fala:**
[curious] Décimo exercício, e agora entramos nos pêndulos: quatro problemas, subindo a escada um por um. Primeiro, o famoso sino silencioso. Um sino de trinta e quatro quilos balança numa viga, com o badalo pendurado no mesmo eixo, numa haste leve. Em pequenas oscilações, qual o comprimento da haste para eles balançarem juntos e o sino NUNCA tocar? **O sino é um corpo rígido girando em torno do eixo: é um pêndulo físico, com o período que depende do momento de inércia e da distância do centro de massa ao eixo.**
[thoughtful] **O badalo é praticamente um pêndulo simples**, uma massa na ponta de uma haste leve, com o período que você já conhece.
[thoughtful, emphatic] Soltos juntos, para o sino não tocar, o badalo precisa manter sempre o mesmo ângulo que ele. **Os dois períodos iguais: o comprimento sobre a gravidade igual ao momento de inércia sobre a massa vezes a gravidade vezes a distância do centro de massa.** A gravidade cancela dos dois lados.
[thoughtful] **O comprimento sai o momento de inércia sobre a massa vezes essa distância: oitenta e oito centímetros.**
[thoughtful] **E os dois balançam com um vírgula oitenta e oito segundo de período**, em silêncio absoluto.
[thoughtful] Esse comprimento tem nome próprio: **é o comprimento equivalente do sino**, o tamanho do pêndulo simples que oscila igual a ele. O ponto a essa distância do eixo é o centro de oscilação. E repara que ele fica abaixo do centro de massa: oitenta e oito centímetros contra sessenta.
[calm, satisfied] Confere: **a massa do badalo não entrou, e a unidade é quilograma metro quadrado sobre quilograma metro, sobrando metro.** Quem funde sino de igreja aprende isso na prática: um badalo no comprimento errado deixa o sino completamente mudo, mesmo balançando com força.

---

### E10-2 · o pêndulo com mola no meio
**Tela:** pêndulo pendurado num pino em (−4,6; 2,6): haste leve GEO de l = 1,0 m (escala 1 u = 25 cm: 4,0 u) com uma bola de aço borda rosa na ponta, em y = −1,4. No meio da haste (y = 0,6) uma mola horizontal azul-gelo liga a haste a uma parede vertical em x = −1,2, relaxada quando o pêndulo está na vertical. No 17.1 o pêndulo inclina téta (arco âmbar no pino) e aparece o peso `m g` azul na bola; no 17.2 a chave laranja `(l/2) θ` mostra quanto o ponto do meio andou (a mola estica isso) e a chave cinza `l/2`; no 17.7 o pêndulo oscila com T = 1,41 s de tela. Cartão DADOS: `l = 1,0 m (HASTE LEVE) · m = 0,50 kg · k = 20 N/m, PRESA NO MEIO DA HASTE, RELAXADA NA VERTICAL`.
**Coluna:**
- 17.1 `PESO:  τ = −m g l sen θ ≈ −m g l θ` (2,5) [mecânica]
- 17.2 `MOLA NO MEIO:  ESTICA (l/2) θ,  BRAÇO l/2` (1,75) [ensina]
- 17.3 `τ_mola = −k (l θ/2)(l/2) = −(k l²/4) θ` (1,0) [mecânica]
- 17.4 `m l² θ̈ = −(m g l + k l²/4) θ` (0,25) [ensina]
- 17.5 `ω² = (m g l + k l²/4)/(m l²) = g/l + k/(4m)` (moldura) (−0,5) [mecânica]
- 17.6 `ω² = 9,8/1,0 + 20/(4 · 0,50) = 9,8 + 10 = 19,8 s⁻²` (−1,25) [mecânica]
- 17.7 `T = 2π/√19,8 = 1,41 s   (SEM MOLA: 2,01 s)` (moldura) (−2,0) [mecânica]
- 17.8 `✓ k → 0:  ω² = g/l;    g → 0:  ω² = k/(4m)` (−2,75) [ensina]

**Fala:**
[curious] Agora um pêndulo com ajuda de uma mola. Uma bola de meio quilo na ponta de uma haste leve de um metro e, bem no meio da haste, uma mola horizontal presa na parede, relaxada quando a haste está na vertical. Qual é o período das pequenas oscilações? **A gravidade faz o torque de sempre: menos a massa vezes a gravidade vezes o comprimento vezes o seno de téta, que vira téta para ângulos pequenos.**
[thoughtful] **A mola está presa no meio, então ela estica só metade do arco, metade do comprimento vezes téta, e puxa com um braço de metade do comprimento.**
[thoughtful] Multiplicando força pelo braço, metade vezes metade dá um quarto: **o torque da mola fica menos a constante da mola vezes o comprimento ao quadrado sobre quatro, vezes téta.** Também proporcional ao ângulo, e também puxando de volta.
[thoughtful, emphatic] Os dois torques restauradores se somam, como duas molas trabalhando juntas, **e a inércia é o momento de inércia da bola, a massa vezes o comprimento ao quadrado.** Primeira pergunta da receita: restauração dividida por inércia.
[thoughtful] Dividindo tudo pela inércia, **ômega ao quadrado fica a gravidade sobre o comprimento, mais a constante da mola sobre quatro vezes a massa**: a parcela do pêndulo somada à parcela da mola.
[thoughtful] Colocando os números da bancada, **nove vírgula oito da gravidade mais dez da mola, dezenove vírgula oito por segundo ao quadrado.**
[thoughtful] **O período cai para um vírgula quarenta e um segundo**; sem a mola, esse pêndulo de um metro levaria dois vírgula zero um segundos.
[calm, satisfied] Confere nos dois extremos: **tira a mola e volta o pêndulo simples; desliga a gravidade e sobra a bola com uma mola de um quarto da constante original**, porque uma mola presa na metade do braço anda metade e faz metade da alavanca, valendo um quarto na ponta. Os dois limites batem.

---

### E10-3 · a régua de período mínimo
**Tela:** uma barra (régua aço, 3,0 u = l) pendurada por um furo a s do centro, oscilando; o CM marcado (⊕), chave `s`. Embaixo, à esquerda, um gráfico T × s (origem (−6,8; −2,4); s de 0 a l/2 em 3,0 u; T em escala 1 u = 1 s a partir de 1 s... ver alvo), com a curva violeta T(s) que desce, faz um mínimo e sobe. No 18.5 o furo da barra desliza até s* = 0,289 l (marca âmbar no gráfico, ponto turquesa no mínimo). No 18.7 a marca `PELA PONTA` em s = l/2.
**Coluna:**
- 18.1 `I = M l²/12 + M s²   (EIXOS PARALELOS)` (2,5) [ensina]
- 18.2 `T = 2π √(I/(M g s)) = 2π √((l²/12 + s²)/(g s))` (1,75) [mecânica]
- 18.3 `T MÍNIMO  ⇔  f(s) = l²/(12 s) + s MÍNIMO` (1,0) [ensina]
- 18.4 `f′(s) = −l²/(12 s²) + 1 = 0  ⇒  s² = l²/12` (0,25) [mecânica]
- 18.5 `s* = l/(2√3) = RAIO DE GIRAÇÃO` (−0,5) [ensina]
- 18.6 `T_mín = 2π √(2 s*/g) = 2π √(l/(√3 g))` (moldura) (−1,25) [mecânica]
- 18.7 `l = 1,00 m:  s* = 0,289 m,  T_mín = 1,52 s   (PELA PONTA: 1,64 s)` (−2,0) [mecânica]
- 18.8 `✓ s → 0: T → ∞;   f″(s) > 0: É MÍNIMO` (−2,75) [ensina]

**Fala:**
[curious] Agora um exercício com derivada. Uma barra homogênea, pendurada por um furo a uma distância do centro que a tela chama de s. Onde fazer o furo para ela oscilar o mais rápido possível? **O momento de inércia em torno do furo vem do teorema dos eixos paralelos: o do centro, massa vezes o comprimento ao quadrado sobre doze, mais a massa vezes essa distância ao quadrado.**
[thoughtful] **No período do pêndulo físico, a massa cancela, e sobra uma função só dessa distância.**
[thoughtful] O dois pi, a gravidade e a raiz são constantes positivas e não mudam onde fica o mínimo. **Então basta minimizar o comprimento ao quadrado sobre doze vezes a distância, mais a própria distância.** Um termo cai e o outro cresce conforme o furo se afasta do centro: tem que haver um mínimo no meio do caminho.
[thoughtful] **Deriva em relação à distância e iguala a zero: a distância ao quadrado dá o comprimento ao quadrado sobre doze.**
[thoughtful, emphatic] **O furo ideal fica ao comprimento dividido por dois raiz de três do centro, e essa distância tem nome: é o raio de giração da barra.** É a distância onde, se toda a massa da barra estivesse concentrada num ponto só, o momento de inércia em torno do centro seria exatamente o mesmo.
[thoughtful] **E o período mínimo fica dois pi raiz de duas vezes essa distância ótima sobre a gravidade**: igual a um pêndulo simples com o dobro do raio de giração.
[thoughtful] Com uma régua de um metro: **o furo fica a vinte e nove centímetros do centro e o período cai para um vírgula cinquenta e dois segundo.** Pendurada pela ponta, ela demoraria um vírgula sessenta e quatro segundo.
[calm, satisfied] Confere com os limites e a concavidade: **com o furo no centro, o período vai para infinito, porque a barra fica em equilíbrio em qualquer posição; e a segunda derivada é positiva, então é mínimo mesmo.** No gráfico fica clarinho: a curva desce, toca o fundo no raio de giração e volta a subir.

---

### E10-4 · o arame dobrado em V
**Tela:** um arame rígido dobrado em V (camada Three.js: tubo fino aço, borda rosa), pendurado pelo vértice num prego em (−4,4; 2,4), os dois braços para baixo a ±30° da vertical (escala 1 u = 12,5 cm: l = 0,50 m = 4,0 u; pontas em y = −1,06). Arco âmbar fino de `60°` entre os braços no vértice. Os centros de massa dos braços marcados com ⊕ pequenos no meio de cada braço; no 19.2 a linha tracejada horizontal entre eles e o ⊕ branco do conjunto no eixo do V, com a chave cinza `d` do prego até ele (1,73 u). No 19.7 aparece à direita um pêndulo simples (fio GEO + bolinha) de 0,385 m = 3,08 u pendurado em (−1,6; 2,4), e os dois oscilam juntos (linha âmbar fina ligando a bolinha ao ponto do eixo do V à mesma distância do prego, o centro de oscilação). Cartão DADOS: `ARAME EM V, 60° ENTRE OS BRAÇOS · CADA BRAÇO: MASSA m, COMPRIMENTO l · PENDURADO PELO VÉRTICE · l = 0,50 m`.
**Coluna:**
- 19.1 `CM DE CADA BRAÇO:  l/2 DO VÉRTICE, A 30° DA VERTICAL` (2,5) [ensina]
- 19.2 `d = (l/2) cos 30° = √3 l/4` (1,75) [mecânica]
- 19.3 `I_O = 2 · (m l²/3) = (2/3) m l²` (1,0) [mecânica]
- 19.4 `I_O/(2m g d) = (2/3) m l²/(√3 m g l/2) = 4 l/(3√3 g)` (0,25) [mecânica]
- 19.5 `T = 2π √(4 l/(3√3 g)) = (4π/3) √(√3 l/g)` (moldura) (−0,5) [mecânica]
- 19.6 `l = 0,50 m:  T = (4π/3) √(√3 · 0,50/9,8) = 1,25 s` (−1,25) [mecânica]
- 19.7 `l_eq = I_O/(2m d) = 4 l/(3√3) ≈ 0,770 l = 0,385 m` (−2,0) [ensina]
- 19.8 `✓ l_eq = 0,770 l  >  d = 0,433 l,  COMO NO SINO` (−2,75) [ensina]

**Fala:**
[curious] E o último de pêndulo, agora caprichando na geometria. Um arame rígido dobrado em V, com sessenta graus entre os braços, os dois braços com o mesmo comprimento e a mesma massa, pendurado pelo vértice num prego. Qual é o período das pequenas oscilações no plano do V? **Cada braço é uma barra, e o centro de massa dela fica no meio: a metade do comprimento a partir do vértice, inclinado trinta graus da vertical.**
[thoughtful] **A distância até o prego é a projeção vertical, metade do comprimento vezes o cosseno de trinta: raiz de três quartos do comprimento.** Como os dois braços são simétricos, o centro de massa do V inteiro fica exatamente nessa altura, sobre o eixo central.
[thoughtful] Agora o momento de inércia em torno do prego: **cada braço gira em torno da própria ponta, um terço da massa de um braço vezes o comprimento ao quadrado, e são dois braços.** Repara num detalhe lindo: o ângulo do V não entra no momento de inércia, porque cada pedacinho do arame continua à mesma distância do prego, dobrado ou aberto.
[thoughtful] **No período do pêndulo físico, a massa cancela, e a razão fica quatro vezes o comprimento sobre três raiz de três vezes a gravidade.**
[thoughtful] Simplificando e racionalizando como mostra a tela, **o período é quatro pi sobre três, vezes a raiz de raiz de três vezes o comprimento sobre a gravidade.**
[thoughtful] Com braços de meio metro, a conta entrega **um vírgula vinte e cinco segundo.**
[thoughtful, emphatic] E o comprimento equivalente: **o pêndulo simples que balança junto com o V tem setenta e sete por cento do braço, trinta e oito centímetros e meio.** Olha ele aqui do lado na tela, andando exatamente no mesmo compasso.
[calm, satisfied] Confere com o sino: **o centro de oscilação fica abaixo do centro de massa, setenta e sete contra quarenta e três por cento do braço**, como sempre acontece num pêndulo físico. E se a gente abrisse o V até virar uma barra reta, o centro de massa subiria até o prego e o período iria para infinito: a mesma física do furo no centro da régua.

---

### E11-1 · pequenas oscilações: o atalho da energia
**Cabeçalho:** `EXERCÍCIO 11 · PEQUENAS OSCILAÇÕES`.
**Tela:** à esquerda, três miniaturas lado a lado (camada Three.js, escala 0,6): bancada massa–mola, pêndulo, calha com bolinha; embaixo de cada uma, a coordenada de desvio q que ela usa (`x`, `θ`, `θ`). No 20.6 a da bancada acende com `½ m ẋ² + ½ k x²` embaixo.
**Coluna:**
- 20.1 `E = a (q̇² + ω² q²),   a e ω CONSTANTES` (2,5) [ensina]
- 20.2 `dE/dt = a (2 q̇ q̈ + 2 ω² q q̇)` (1,75) [mecânica]
- 20.3 `= 2a q̇ (q̈ + ω² q) = 0` (1,0) [mecânica]
- 20.4 `q̇ ≠ 0  ⇒  q̈ = −ω² q:  MHS COM ESSE ω` (moldura) (0,25) [ensina]
- 20.5 `RECEITA:  ω² = (COEFICIENTE DE q²)/(COEFICIENTE DE q̇²)` (−0,5) [ensina]
- 20.6 `✓ MASSA–MOLA:  E = ½ m ẋ² + ½ k x²  ⇒  ω² = k/m` (−1,25) [ensina]

**Fala:**
[thoughtful] Décimo primeiro exercício, abrindo o bloco de pequenas oscilações com uma ferramenta poderosa. Muitas vezes é chato escrever a força ou o torque, mas muito fácil escrever a energia. Suponha que a energia de um sistema, perto do equilíbrio, tenha a forma da tela: **uma constante vezes a velocidade do desvio ao quadrado, mais ômega ao quadrado vezes o desvio ao quadrado.** Esse desvio pode ser uma posição, um ângulo, o que o problema pedir.
[thoughtful] Sem dissipação, energia conservada significa derivada no tempo igual a zero. **Deriva com a regra da cadeia: cada quadrado vira duas vezes ele mesmo vezes a derivada.**
[thoughtful] **Põe duas vezes a constante multiplicando a velocidade em evidência, e o que sobra no parêntese tem que ser zero.**
[thoughtful, emphatic] Como o corpo só para nos instantes de retorno e a velocidade não é zero o tempo todo, **o parêntese é zero: a aceleração é menos ômega ao quadrado vezes o desvio.** Saiu direto a equação do MHS, com esse ômega.
[thoughtful] Então a receita prática é: escreve a energia, aproxima para desvios pequenos, e **lê ômega ao quadrado como o número que multiplica o desvio ao quadrado dividido pelo número que multiplica a velocidade ao quadrado.**
[calm, satisfied] Testa no caso que você conhece de cor: **meio da massa vezes a velocidade ao quadrado, mais meio da constante da mola vezes a posição ao quadrado, dá ômega ao quadrado igual à constante da mola sobre a massa.** Os meios se cancelam e volta o clássico. Agora vamos usar esse atalho onde força e torque seriam um pesadelo.

---

### E11-2 · a mola que também tem massa
**Tela:** bancada horizontal (camada Three.js: parede, mola helicoidal azul-gelo um pouco mais grossa que nos outros exercícios, bloco aço com borda rosa de 0,7 u, piso), parede em x = −6,8, bloco com o lado esquerdo em x = −2,4 no instante mostrado, piso em y = −1,6; a mola tem comprimento L (chave cinza `L` embaixo). Um pedacinho da mola a uma distância l da parede destacado com contorno rosa fino (`dm`) e a chave cinza `l`. No 21.1, setas violeta finas em cinco pontos da mola, crescendo em linha reta de zero (na parede) até o tamanho da seta `v` do bloco: a "rampa" de velocidades, com a reta violeta tracejada que liga as pontas. Cartão DADOS: `k = 160 N/m · m = 0,40 kg (BLOCO) · M = 0,12 kg (MOLA UNIFORME, COMPRIMENTO L) · A MOLA ESTICA POR IGUAL`.
**Coluna:**
- 21.1 `PEDAÇO A DISTÂNCIA l DA PAREDE:  v_l = v · l/L` (2,5) [ensina]
- 21.2 `dm = (M/L) dl` (1,75) [mecânica]
- 21.3 `K_mola = ∫₀ᴸ ½ (M/L)(v l/L)² dl = (M v²/(2L³)) · L³/3` (1,0) [mecânica]
- 21.4 `K_mola = ½ (M/3) v²` (moldura) (0,25) [mecânica]
- 21.5 `E = ½ (m + M/3) v² + ½ k x²  ⇒  ω² = k/(m + M/3)` (−0,5) [ensina]
- 21.6 `ω = √(160/(0,40 + 0,04)) = √364 = 19,07 rad/s` (moldura) (−1,25) [mecânica]
- 21.7 `SEM MASSA NA MOLA:  ω = √(160/0,40) = 20,0 rad/s` (−2,0) [mecânica]
- 21.8 `✓ M → 0:  VOLTA k/m;   AQUI, 4,7 % MAIS LENTO` (−2,75) [ensina]

**Fala:**
[curious] Até aqui toda mola foi ideal, sem massa. E se ela tiver massa? Uma mola de cento e sessenta newtons por metro e cento e vinte gramas puxa um bloco de quatrocentos gramas. Quanto muda o ômega? A saída é o atalho da energia, calculando a energia cinética da própria mola. **Supondo que ela estica por igual, a ponta da parede fica parada, e cada pedaço anda com uma fração da velocidade do bloco proporcional à distância até a parede.**
[thoughtful] **Um pedacinho bem curto da mola tem massa igual à massa da mola dividida pelo comprimento total, vezes esse pedacinho**, porque ela é uniforme.
[thoughtful] Somando a energia cinética de todos os pedacinhos, da parede até o bloco, aparece **uma integral da distância ao quadrado ao longo de toda a mola, que entrega o comprimento total ao cubo sobre três.** E esse comprimento ao cubo cancela com o denominador.
[thoughtful, emphatic] **A mola inteira se mexe como se um terço da massa dela andasse junto com o bloco.** Um terço, e não metade, porque a parte mais rápida é justamente a que está perto do bloco, e a velocidade entra ao quadrado na cinética.
[thoughtful] Agora aplica o atalho: **na energia, a inércia efetiva virou a massa do bloco mais um terço da massa da mola, e ômega ao quadrado é a constante da mola sobre essa massa efetiva.**
[thoughtful] **Com os números, dezenove vírgula zero sete radianos por segundo.**
[thoughtful] **Sem contar a massa da mola, daria vinte certinho.**
[calm, satisfied] Confere no limite: **se a massa da mola vai a zero, volta a constante da mola sobre a massa do bloco de sempre**, e aqui a correção deixou o oscilador quase cinco por cento mais lento. É por isso que, num laboratório com mola real, o período medido sai sempre um pouco maior do que o da conta ideal.

---

### E11-3 · rolando no fundo da calha (paga o gancho)
**Tela:** a calha da direita do H1 volta, grande: arco de raio R = 3,0 u (centro C em (−3,8; 2,6), fundo em y = −0,4), bolinha de raio r = 0,35 u rolando, deslocada θ = 12° (linha C–centro da bolinha tracejada branca, arco θ âmbar). No 22.1 a seta v violeta no centro da bolinha, tangente ao círculo de raio R − r (círculo tracejado GEO apagado), chave `R − r`. No 22.2 a seta curva Ω violeta em volta da bolinha e a faixa âmbar pintada girando. No 22.7 a calha da esquerda (bloquinho deslizando) volta pequena ao lado e as duas rodam juntas; contador de idas e voltas. Cartão: `ROLA SEM DESLIZAR · BOLINHA MACIÇA: I = (2/5) m r² · r ≪ R`.
**Coluna:**
- 22.1 `CENTRO DA BOLINHA: CÍRCULO DE RAIO R − r  ⇒  v = (R − r) θ̇` (2,5) [ensina]
- 22.2 `ROLA SEM DESLIZAR:  Ω = v/r;   I = (2/5) m r²` (1,75) [ensina]
- 22.3 `K = ½ m v² + ½ I Ω² = ½ m v² + (1/5) m v² = (7/10) m v²` (1,0) [mecânica]
- 22.4 `U = m g (R − r)(1 − cos θ) ≈ ½ m g (R − r) θ²` (0,25) [mecânica]
- 22.5 `E ≈ (7/10) m (R − r)² θ̇² + ½ m g (R − r) θ²` (−0,5) [mecânica]
- 22.6 `ω² = ½ m g (R − r) ÷ (7/10) m (R − r)² = (5/7) g/(R − r) ≈ 5g/7R` (moldura) (−1,25) [mecânica]
- 22.7 `T_rola/T_desliza = √(7/5) ≈ 1,18   (R = 0,50 m: 1,68 s × 1,42 s)` (−2,0) [mecânica]
- 22.8 `✓ O 2/5 VEM DO GIRO: PARTE DA ENERGIA VAI PARA A ROTAÇÃO` (−2,75) [ensina]

**Fala:**
[excited] E agora sim, a pergunta lá do comecinho do vídeo: a bolinha que rola no fundo da calha. Vamos resolver com o atalho da energia. **O centro da bolinha anda num círculo com raio igual ao raio da calha menos o raio da bolinha, então a velocidade do centro é essa diferença de raios vezes a velocidade angular do ângulo téta.**
[thoughtful] **Rolar sem deslizar amarra o giro à velocidade: a velocidade angular de rotação é a velocidade do centro sobre o raio da bolinha.** E para uma esfera maciça, o momento de inércia é dois quintos da massa vezes o raio ao quadrado.
[thoughtful, emphatic] A cinética de quem rola tem duas partes, andar e girar. **A de girar vale um quinto da massa vezes a velocidade ao quadrado, e somando com a de andar dá sete décimos da massa vezes a velocidade ao quadrado.** Para a mesma velocidade no centro, quem rola guarda mais energia cinética do que quem só desliza.
[thoughtful] A potencial vem da altura do centro da bolinha, com um menos o cosseno de téta. **Para ângulo pequeno, um menos cosseno de téta vira téta ao quadrado sobre dois.**
[thoughtful] **A energia fica exatamente na forma do atalho: um número vezes téta ponto ao quadrado, mais outro número vezes téta ao quadrado.**
[thoughtful, emphatic] **Divide um pelo outro: ômega ao quadrado igual a cinco sétimos da gravidade sobre a diferença dos raios**, e quando a bolinha é bem menor que a calha, cinco sétimos da gravidade sobre o raio da calha.
[happy] Deslizando sem atrito era só a gravidade sobre o raio da calha, sem esse cinco sétimos. **Então o período rolando é raiz de sete quintos maior: dezoito por cento mais lento.** Numa calha de meio metro, dá um vírgula sessenta e oito segundo rolando, contra um vírgula quarenta e dois deslizando.
[calm, satisfied] E o porquê fica transparente: **a gravidade tem que acelerar a bolinha e, ao mesmo tempo, fazer ela girar.** Parte da energia vai para a rotação, sobra menos para andar, e ela atrasa. Massa e raio sumiram: só conta o formato. Uma bolinha oca seria ainda mais lenta.

---

### E11-4 · a mola da molécula
**Tela:** à esquerda, em cima, a molécula: esfera Cl grande (raio 0,55 u, aço com borda rosa) e esfera H pequena (raio 0,22 u, branca com borda rosa) ligadas por uma mola fina azul-gelo, vibrando (ida e volta pequena); rótulos `Cl⁻` e `H⁺`. Embaixo, gráfico U(r): origem (−6,8; −2,0), r de 0 a 3 Å (1 u = 0,5 Å... ver alvo), curva magenta com o poço em r₀ = 1,28 Å, linha tracejada branca da parábola k(r − r₀)²/2 encostando no fundo no 23.4. Cartão DADOS: `U(r) = −e²/(4πε₀ r) + B/r¹⁰ · r₀ = 1,28 Å · 1/(4πε₀) = 9·10⁹ N·m²/C² · e = 1,6·10⁻¹⁹ C · H: 1 u, Cl: 35 u (u = 1,66·10⁻²⁷ kg)`.
**Coluna:**
- 23.1 `EQUILÍBRIO:  U′(r₀) = e²/(4πε₀ r₀²) − 10 B/r₀¹¹ = 0` (2,5) [ensina]
- 23.2 `B = e² r₀⁹/(40 π ε₀)` (1,75) [mecânica]
- 23.3 `k = U″(r₀) = −2e²/(4πε₀ r₀³) + 110 B/r₀¹²` (1,0) [mecânica]
- 23.4 `= −2e²/(4πε₀ r₀³) + 11e²/(4πε₀ r₀³) = 9e²/(4πε₀ r₀³)` (0,25) [mecânica]
- 23.5 `k = 9 · 9·10⁹ · (1,6·10⁻¹⁹)²/(1,28·10⁻¹⁰)³ ≈ 989 N/m` (moldura) (−0,5) [mecânica]
- 23.6 `μ = m_H m_Cl/(m_H + m_Cl) = (35/36) u = 1,61·10⁻²⁷ kg` (−1,25) [mecânica]
- 23.7 `f = (1/2π) √(k/μ) ≈ 1,24·10¹⁴ Hz` (moldura) (−2,0) [mecânica]
- 23.8 `✓ INFRAVERMELHO;  MEDIDO ≈ 8,7·10¹³ Hz:  A ORDEM BATE` (−2,75) [ensina]

**Fala:**
[curious] Pequenas oscilações onde o olho não enxerga: dentro de uma molécula. O ácido clorídrico, que na tela aparece como HCl, é um próton e um íon cloro ligados. A energia potencial tem uma atração elétrica e uma repulsão muito forte quando eles chegam perto demais. **No equilíbrio, a força é zero: a derivada da energia é zero na distância de equilíbrio**, um vírgula vinte e oito angstrom, bem na escala atômica.
[thoughtful] **Essa condição entrega a constante da repulsão**, que o enunciado nem precisou dar.
[thoughtful] E quem faz o papel da mola da ligação? Perto do mínimo, toda curva suave parece uma parábola, e **a constante da mola é a segunda derivada da energia no mínimo.**
[thoughtful] **Substitui a constante da repulsão: menos dois mais onze dá nove.** Tudo colapsa numa expressão limpinha, só com a carga elementar e a distância de equilíbrio.
[thoughtful] **Com os números, novecentos e oitenta e nove newtons por metro.** Quase mil newtons por metro: uma mola bem rígida, só para segurar dois átomos.
[thoughtful] E a massa? Os dois átomos vibram em torno do centro de massa. **Para duas partículas presas por uma mola, a massa que entra é a massa reduzida: o produto sobre a soma.** Como o cloro é trinta e cinco vezes mais pesado, ela fica quase igual à massa do hidrogênio: na prática, quem balança mesmo é o hidrogênio.
[thoughtful] Jogando tudo na frequência, **a frequência dá um vírgula vinte e quatro vezes dez elevado a catorze hertz.** Mais de cem trilhões de vibrações por segundo.
[calm, satisfied] E isso bate com o mundo real? **Essa frequência cai no infravermelho, e o valor medido para o ácido clorídrico é cerca de oito vírgula sete vezes dez elevado a treze.** Esse modelo clássico simples fica uns quarenta por cento acima, mas acerta em cheio a ordem de grandeza. É assim que a espectroscopia no infravermelho identifica moléculas: cada ligação química é uma mola com sua própria frequência.

---

### E12-1 · superposição: somando ponteiros
**Cabeçalho:** `EXERCÍCIO 12 · SUPERPOSIÇÃO`.
**Tela:** diagrama de ponteiros à esquerda: origem (−4,6; 1,6), escala 1 u = 1 (amplitude 1 = 1,6 u). Eixo de referência horizontal GEO. Ponteiro 1 laranja-claro `#F2A65E` em −30°; ponteiro 2 laranja-escuro `#B8692E` em −90° (para baixo). No 24.3 as componentes horizontais (sombras) sobre o eixo; no 24.4 as verticais; no 24.5 o ponteiro soma laranja cheio, mais grosso, em −60° com comprimento √3 (2,77 u), paralelogramo tracejado; arco âmbar de −60°. Embaixo (y de −2,6 a −1,0), as três curvas x₁, x₂ e x₁ + x₂ no tempo (mesmas cores), eixo t sobre a retícula.
**Coluna:**
- 24.1 `x₁ = cos(ωt − π/6),   x₂ = sen ωt = cos(ωt − π/2)` (2,5) [ensina]
- 24.2 `PONTEIROS:  1 EM −30°  E  1 EM −90°` (1,75) [ensina]
- 24.3 `HORIZONTAL:  cos(−30°) + cos(−90°) = √3/2 + 0 = √3/2` (1,0) [mecânica]
- 24.4 `VERTICAL:  sen(−30°) + sen(−90°) = −1/2 − 1 = −3/2` (0,25) [mecânica]
- 24.5 `√(3/4 + 9/4) = √3;   tg = (−3/2)/(√3/2) = −√3,  4º QUADRANTE  ⇒  −60°` (−0,5) [mecânica]
- 24.6 `x₁ + x₂ = √3 cos(ωt − π/3)` (moldura) (−1,25) [ensina]
- 24.7 `✓ LEI DOS COSSENOS:  A² = 1 + 1 + 2 cos 60° = 3` (−2,0) [ensina]

**Fala:**
[thoughtful] Último exercício, a superposição, em três atos: mesma direção, batimento e figuras de Lissajous. Primeiro, dois MHS na mesma direção e com a mesma frequência, um escrito com cosseno e o outro com seno. **O truque é escrever os dois do mesmo jeito: seno de ômega t é o cosseno atrasado de noventa graus**, já que o seno atinge o pico um quarto de volta depois do cosseno.
[thoughtful] **Agora cada um vira um ponteiro de tamanho um: um em menos trinta graus, o outro em menos noventa.** Somar os movimentos vira somar os ponteiros, ponta com cauda, e o ponteiro resultante gira junto, rígido.
[thoughtful] Somando por componentes, um método à prova de erro: **na horizontal, raiz de três sobre dois mais zero.**
[thoughtful] **Na vertical, menos meio menos um, menos três meios.**
[thoughtful] Aplicando Pitágoras e olhando o quadrante das componentes, **o tamanho é raiz de três, e a tangente dá menos raiz de três, no quarto quadrante: menos sessenta graus.**
[thoughtful, emphatic] **A soma é raiz de três vezes o cosseno de ômega t menos pi sobre três.** Outro MHS com a mesma frequência, amplitude raiz de três e fase exatamente no meio das duas.
[calm, satisfied] Confere pela regra do paralelogramo, a lei dos cossenos para soma de vetores: **as duas amplitudes ao quadrado mais duas vezes o produto vezes o cosseno do ângulo entre elas, sessenta graus: um mais um mais um, três.** Raiz de três de novo. E nas curvas embaixo dá para ver ao vivo: a soma tem pico raiz de três e caminha entre as duas componentes.

---

### E12-2 · afinando o violino
**Tela:** à esquerda em cima, um violino (camada Three.js: corpo envernizado com dois bojos e cintura, efes, cavalete, braço, quatro cordas GEO finas, cravelhas) e ao lado um alto-falante estilizado com `440 Hz`. Embaixo, gráfico do som somado (laranja) com o envelope tracejado: primeiro com 3 pulsos por segundo; no 25.5 com 4 pulsos. No 25.4 a cravelha gira um pouco (sem mão).
**Coluna:**
- 25.1 `cos a + cos b = 2 cos((a − b)/2) cos((a + b)/2)` (2,5) [ensina]
- 25.2 `O ENVELOPE PULSA COM  f_bat = |f₁ − f₂|` (1,75) [ensina]
- 25.3 `|f − 440| = 3  ⇒  f = 437 Hz  OU  443 Hz` (1,0) [mecânica]
- 25.4 `APERTAR A CORDA  ⇒  f SOBE` (0,25) [ensina]
- 25.5 `437 → 438: f_bat = 2 Hz;   443 → 444: f_bat = 4 Hz` (−0,5) [mecânica]
- 25.6 `OUVIU 4 Hz  ⇒  ERA 443 Hz` (moldura) (−1,25) [ensina]
- 25.7 `✓ PARA AFINAR: AFROUXAR ATÉ O BATIMENTO SUMIR` (−2,0) [ensina]

**Fala:**
[happy] Segundo ato, e esse é música pura. Uma violinista afina a corda lá junto a um som de referência de quatrocentos e quarenta hertz, e ouve o som pulsar três vezes por segundo. Quando aperta a corda, o pulso sobe para quatro por segundo. Qual era a nota, e ela deve apertar ou afrouxar? **Somar dois cossenos de frequências próximas dá um produto: um cosseno rápido, com a média das frequências, vezes um cosseno lento, com a metade da diferença.**
[thoughtful] O fator lento desenha o envelope, o volume que sobe e desce. Como o ouvido sente a intensidade, tanto o pico positivo quanto o negativo do cosseno lento soam altos, e **o envelope pulsa duas vezes por volta do cosseno lento: a frequência do batimento é a diferença entre as duas.**
[thoughtful] Com três batimentos por segundo, **a corda pode estar em quatrocentos e trinta e sete ou em quatrocentos e quarenta e três hertz.** O batimento sozinho só diz a distância até o alvo, não diz se a corda está baixa ou alta. Esse é o detalhe que derruba muita gente.
[thoughtful] Por isso ela testou apertando a cravelha. **Apertar a corda aumenta a tensão e sobe a frequência**, sempre.
[thoughtful] Se a corda estivesse baixa, em quatrocentos e trinta e sete, subir aproximaria de quatrocentos e quarenta e o batimento cairia para dois. **Se estivesse acima, em quatrocentos e quarenta e três, subir afastaria, e o batimento iria para quatro.**
[thoughtful, emphatic] **Ouviu quatro: a corda estava em quatrocentos e quarenta e três hertz**, um pouquinho aguda.
[calm, satisfied] **Então ela tem que afrouxar, devagar, até o batimento ficar cada vez mais lento e sumir.** É exatamente assim que um músico afina de ouvido: ninguém escuta uma diferença isolada de três hertz, mas todo mundo escuta o som respirando três vezes por segundo.

---

### E12-3 · o desenho que é uma parábola
**Tela:** construção dos dois círculos de referência (o método do livro): quadro 2A × 2A centrado em (−3,6; −0,4), A = 1,6 u; círculo do x acima do quadro (centro (−3,6; 2,4), raio 0,9 u, giro com ω) e círculo do y à esquerda (centro (−6,6; −0,4), raio 0,9 u, giro com 2ω); linhas de projeção tracejadas; o ponto traça a figura em laranja. No 26.1 a figura (b) é traçada: um arco de parábola com vértice no topo (−3,6; 1,2) e pontas embaixo (−5,2; −2,0) e (−2,0; −2,0), percorrido de ida e volta (seta pequena nos dois sentidos). No 26.6 um quadro menor ao lado (inset, centro (−1,4; 1,6), A = 0,7 u) traça o "8" deitado da (a).
**Coluna:**
- 26.1 `(b)  x = A sen ωt,   y = A cos 2ωt` (2,5) [ensina]
- 26.2 `ARCO DUPLO:  cos 2α = 1 − 2 sen²α` (1,75) [ensina]
- 26.3 `y = A (1 − 2 sen²ωt) = A − 2A sen²ωt` (1,0) [mecânica]
- 26.4 `sen ωt = x/A  ⇒  y = A − 2x²/A` (moldura) (0,25) [mecânica]
- 26.5 `PARÁBOLA:  VÉRTICE (0, A),  PONTAS (±A, −A),  VAI E VOLTA` (−0,5) [ensina]
- 26.6 `(a)  x = A cos ωt,   y = A sen 2ωt = 2A sen ωt cos ωt` (−1,25) [mecânica]
- 26.7 `y² = 4x² (1 − x²/A²):  O "8" DEITADO` (moldura) (−2,0) [mecânica]
- 26.8 `✓ MESMA RAZÃO 1:2, FASES DIFERENTES, DESENHOS DIFERENTES` (−2,75) [ensina]

**Fala:**
[curious] Terceiro ato: dois MHS perpendiculares, um na horizontal e outro na vertical com o dobro da frequência. Que figura nasce? **No caso b, a horizontal é a amplitude vezes o seno de ômega t, e a vertical é a amplitude vezes o cosseno de dois ômega t.** Traçando pelos dois círculos de referência, sai esse arco. Mas que curva é essa?
[thoughtful] A chave é uma identidade trigonométrica bem conhecida, **o cosseno do arco duplo escrito com o seno ao quadrado.**
[thoughtful] **Aplicando na coordenada vertical, ela vira a amplitude menos duas vezes a amplitude vezes o seno ao quadrado de ômega t.**
[thoughtful, emphatic] E pela equação horizontal, o seno de ômega t é justamente x dividido pela amplitude. **Substitui: y igual à amplitude menos dois x ao quadrado sobre a amplitude. É uma parábola!**
[thoughtful] **O vértice fica lá em cima, e as pontas embaixo, nos cantos do quadro.** E o ponto não fecha um laço: ele percorre o arco de uma ponta até a outra e volta pelo mesmo caminho, acompanhando o vaivém do seno.
[thoughtful] Agora o caso a, que troca seno por cosseno e cosseno por seno. **A vertical fica duas vezes a amplitude vezes o seno e o cosseno de ômega t, pelo seno do arco duplo.**
[thoughtful] **Elevando ao quadrado e trocando o cosseno pela razão entre x e a amplitude, sai a equação do famoso oito deitado**, que cruza a origem, atinge a altura máxima no meio do caminho e fecha o laço.
[calm, satisfied] Repara na lição: **a mesma razão de frequências, um para dois, e desenhos completamente diferentes, só porque a fase mudou.** A razão de frequências diz quantas vezes a curva toca cada borda; a fase define o desenho. É assim que um osciloscópio compara duas frequências.

---

### S1 · a receita, de volta
**Tela:** o cartão do H2 volta, com as quatro linhas. Ao lado de cada linha, nos gatilhos, etiquetas pequenas turquesa com os exercícios em que ela decidiu: ① `E3 · E4 · E6 · E7 · E10 · E11`; ② `E4 · E5 · E8 · E9`; ③ `E1 · E2 · E4 · E8 · E9 · E12`; ④ `TODOS`.
**Fala:**
[thoughtful] Vamos olhar o caminho todo. **Quem faz o papel da mola e da massa decidiu o atrito, a esfera que solta, as molas, o densímetro, os pêndulos, a mola com massa, a bolinha que rola e a molécula.** Em cada um deles, achar o ômega foi enxergar a mola escondida e a inércia certa.
[thoughtful] **Bancada ou largada decidiu a esfera, o açougueiro, a fase pelo gráfico e as duas partículas**: o sistema dita o ritmo, a largada escolhe o tamanho e o ângulo.
[thoughtful] **Energia para "quanto" e círculo para "quando" resolveram a equação, o barco, a esfera, a fase, as partículas e a superposição.**
[calm, satisfied] **E a conferência fechou todos.** Esse é o módulo inteiro de movimento harmônico simples: uma equação, um círculo e quatro perguntas.

---

### S2 · gancho do próximo e CTA
**Tela:** duas bancadas iguais, uma acima da outra (escala 0,8). A de cima no ar: o bloco vai e volta sempre com a mesma amplitude. A de baixo com o bloco preso a um pistão num cilindro de óleo (camada Three.js simples: cilindro translúcido âmbar escuro): a amplitude vai encolhendo e o bloco para. Gatilho 1: `E QUANDO A ENERGIA VAZA?` no centro. Gatilho 2: cartão `PRÓXIMO VÍDEO: OSCILAÇÕES AMORTECIDAS`. Depois, `self.clear()`, CTA sozinho (inscreva-se, ative o sininho), e por último a prévia das duas bancadas de novo, pequena.
**Fala:**
[curious] Tudo o que a gente resolveu hoje carregava uma hipótese escondida: nada de atrito, a energia guardada para sempre. Olha essas duas bancadas iguais. A de cima balança sem parar, sempre com a mesma amplitude. A de baixo tem o bloco preso num pistão dentro de um óleo, e vai perdendo fôlego até parar. **E quando a energia vaza? Ainda é MHS? O que acontece com o ômega, com a amplitude, com o período?** E se o óleo for grosso demais, ele ainda chega a oscilar?
[happy] **É isso que vem no próximo vídeo: oscilações amortecidas.** É a física do amortecedor do carro, feito de propósito para parar o balanço o mais rápido possível sem oscilar. Se esse vídeo te ajudou, se inscreve no canal, ativa o sininho e manda para aquele colega que vai fazer prova de oscilações. Até a próxima!

---

## 6. Ficha (proposta para `videos_longos/yt_0077_exercicios_modulo_mhs/ficha.md`)

```
id: yt_0077
formato: longo_horizontal
natureza: exercicios_integradores
disciplina: Física II
bloco: 2.1-E1
modulo: 2.1 Movimento harmônico simples
referencia: Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13 (problemas 13.21, 13.69, 13.72, 13.74, 13.79, 13.81, 13.86, 13.92(d), 13.93; questões Q13.5, Q13.6) e §16.7 (16.41); Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3 (Problemas 3, 8, 9, 11, 12, 13, 15, 16, 17, 18, 19, 21, 24, 25). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 05 · EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES
abertura: gancho que paga o CTA do 2.1-T4 ("E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?") + bem-vindos com o roteiro (cada exercício um pouco mais difícil, sem rótulo de nível) + receita em 4 perguntas
título: EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES
pergunta narrativa: por que a bolinha que rola numa calha é mais lenta que o bloquinho que desliza, e como quatro perguntas resolvem qualquer problema de MHS?
pergunta_central: como aplicar ω² = restauração/inércia, bancada × largada, energia × círculo e conferência numa escada de problemas de MHS que começa no aquecimento e termina em integral, derivada e massa reduzida?
pre_requisitos: 2.1-T1 a T4 (equação, energia, fase, círculo de referência, superposição, pêndulos, pequenas oscilações); conservação do momento; teorema dos eixos paralelos; derivada; identidades do arco duplo e soma em produto
payoff_principal: T, k, v_max, F_max e o estado em t a partir de x(t); janela T/3 pelo círculo; A_max = μg/ω²; esfera solta em y = g/ω² (a = −g), quando e com que velocidade; colisão + novo equilíbrio + A por Pitágoras; k em paralelo e em série, mola cortada; densímetro com k_ef = ρgA e ω² = gA/V₀; φ pelo quadrante (arctan erra por π); K = 3U após T/4 ⇒ ±π/6 ± π; fases opostas e colisão em π/120 s; sino silencioso (L = I/Md); pêndulo com mola no meio (g/l + k/4m); período mínimo no raio de giração; arame em V (l_eq = 0,770 l); atalho da energia; mola com massa (M/3); rolar ⇒ 5g/7R; HCl k = 9e²/(4πε₀r₀³) e massa reduzida; soma de fasores; afinação por batimento; Lissajous 1:2 = parábola e 8 deitado
aplicações/exemplos: barco no cais; bandeja que arremessa a esfera; balança de açougue; densímetro; sino de igreja; régua; mola de laboratório com massa; HCl no infravermelho; afinação de violino; osciloscópio; amortecedor (gancho)
duracao_alvo: ≈ 46:40 (versão completa, sem corte)
3d_threejs: nenhuma cena com câmera; aparatos em camada Three.js ortográfica por quadro (modelo do EP. 03)
solido_3d: nenhum do arsenal Blender (aparatos são primitivas simples em camada Three.js ortográfica)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; eixos e círculos com centro num cruzamento da retícula; nada abaixo de y = −3,6 u
física/matemática congelada: ver §2 da proposta (140/140 no verifica_21e1.py)
hipóteses: molas ideais, salvo a mola com massa do E11-2 (estica por igual); sem atrito salvo o atrito estático do E3; sem arrasto no densímetro; g = 9,8 m/s²; ângulos pequenos nos pêndulos e na calha; rola sem deslizar com r ≪ R; HCl clássico
cores: x, y, A, Δ laranja #D2823A; componentes #F2A65E e #B8692E; v, V, ω, f, T, τ, θ̇, Ω violeta #9C8CFF; a, g verde #3FE08B; F, f atrito, N, peso, empuxo azul #5AA2FF; k, k_ef azul-gelo #9CC7FF; m, M, I, μ rosa #FF7EB6; φ, θ âmbar #FFC24D; K ciano #35D9FF; U magenta #EA63FF; E, ρ e números brancos; L, l, d, R, r, s, h, área da haste, V₀ cinza #B8C4DA
gancho do próximo: bancada no ar × bancada com pistão em óleo, "E QUANDO A ENERGIA VAZA?"; pago pelo 2.2-T1 (oscilações amortecidas)
```

## 7. QA (pontos para o handoff)

0. **Abertura:** H1 sem cabeçalho e sem fórmula além de `ω² = g/R`; o bloquinho fica visivelmente adiantado no gatilho 3 (simular com T_desliza e T_rola reais na escala da tela: R = 2,6 u ⇒ mesma razão √(7/5)); nenhum "no vídeo anterior".
1. **Sem rótulo de nível:** nenhum selo na tela; na fala, nenhum "vestibular", "faculdade", "ensino médio", "ensino superior" ou "cabeludo" (conferir por busca no texto da voz). Nenhum livro na tela.
2. **Conta inteira:** cada número com a fórmula literal antes (T, k, v_max, F_max, x, v, a, F, Δt, A_max, ω², y = g/ω², ωt, t, v, V, Δ, A, k_ef, ω, φ, E, L, τ_mola, s*, T_min, d, I_O, l_eq, K_mola, k da ligação, μ, f). Unidade em todo resultado. Nenhum "dá" pulando degrau.
3. **Glyph maps:** 4.3 → 4.4 (desigualdade isolando A), 5.4 (a = −ω²y = −g isolando y), 6.1 → 6.2 (y substituído), 11.3 → 11.4 (ρ cancela, riscado em diagonal fina), 13.2 → 13.3 (divide por cos² e sen²), 10.2 → 10.3 (divide por F), 17.3 → 17.4 (os dois torques somados), 19.3 → 19.4 (m cancela), 20.2 → 20.3 (2a q̇ em evidência), 21.3 → 21.4 (L³ cancela), 22.3 (a soma das cinéticas), 23.3 → 23.4 (B substituído), 26.3 → 26.4 (sen ωt → x/A).
4. **Círculos de referência:** giro anti-horário; raio = amplitude na **mesma escala** do esquema (E1-2, E2, E4-2, E5-2, E9); projeção tracejada caindo exatamente no centro do corpo (≤ 2 px); no barco, na bandeja do E4 e no prato do E5 o eixo de referência é vertical; no E4-2 o ponteiro começa **para baixo**.
5. **Escalas declaradas:** densímetro com a etiqueta `FORA DE ESCALA` (haste engrossada); os outros esquemas em escala, com a escala escrita no handoff.
6. **Cores:** k sempre azul-gelo (inclusive k_ef do líquido e a ligação do HCl); N, empuxo e atrito azul de força; ρ branco; M da bandeja e da mola rosa; μ (massa reduzida) rosa; μ_e branco; K ciano e U magenta nas barras do E8; componentes da superposição laranja-claro e laranja-escuro, soma laranja cheio e mais grossa.
7. **Sentidos e sinais:** E1-2 setas v para a esquerda, a e F para a direita; E3 atrito sempre apontando para o centro; E4 y para cima, N para cima e peso para baixo na esfera; E5-2 e E7 y para baixo; E6 duas setas para cima; E9 partículas em espelho.
8. **Animação fiel à física:** E4-2 a esfera se separa da bandeja exatamente no quadro em que o ponteiro passa 128,8° e sobe 0,73 u sozinha; E7 o densímetro sobe e desce com T = 2,20 s de tela; E10-1 sino e badalo com o **mesmo ângulo** o tempo todo; E10-4 V e pêndulo simples de 0,385 m juntos; E11-2 setas de velocidade crescendo em linha reta ao longo da mola; E11-3 bolinha girando sem deslizar (a faixa âmbar gira Ω = v/r); E12-2 envelope com 3 e depois 4 pulsos por segundo de tempo de tela.
9. **Narração:** tags permitidas; ômega, phi, téta, pi; nunca "A", "K", "U", "E", "k", "m" soltos como grandeza; "No próximo vídeo" só no S2; nenhuma frase lendo a coluna símbolo a símbolo.
10. **Largura:** linhas mais longas (5.4, 6.1, 6.4, 6.7, 8.8, 11.5, 12.2, 12.5, 15.6, 17.6, 18.7, 19.4, 19.6, 21.3, 21.5, 22.6, 22.7, 23.3, 23.4, 24.5) conferidas em x ≤ 7,6 u; se passar, quebra em duas sublinhas com o mesmo gatilho (a segunda indentada 0,4 u).
11. **CTA em dois tempos** (S2): `self.clear()`, CTA sozinho, depois a prévia.
12. `FLASH POR QUADRO` zero; nada abaixo de y = −3,6 u; sobreposição seta × rótulo ≥ 12 px.

## 8. Verificação

`verificacao/verifica_21e1.py` → `saida.txt`: **140/140 OK**. Simbólico (sympy): solução do MHS e A²; A_max do E3; K = 3U e as quatro fases (solveset confirma que não há outras); k em série e em paralelo; mola cortada; T(s) da barra com o mínimo, a segunda derivada e o limite s → 0; l_eq do arame em V; atalho da energia (dE/dt fatorado); K da mola com massa (integral) e M/3; K do rolamento, Taylor de 1 − cos θ e ω² = 5g/7(R − r), conferido também pela dinâmica de torque no ponto de contato; B e k = U″ do HCl; soma de fasores; soma em produto; as duas curvas de Lissajous; ω² do densímetro (ρ cancela) e do pêndulo com mola no meio. Numérico: todos os números da tela com 3 algarismos, a esfera do E4 (altura, ângulo, tempo, velocidade por dois caminhos, subida livre; o Moysés P.11 confere com a resposta do livro), energias conferidas por dois caminhos (E5, E9), arco-tangente errando por π (E8-1), plausibilidade do HCl contra o valor medido. Os checks marcados `True` no script são afirmações lógicas (o que não entra numa fórmula) e estão identificados como tal. A pedrinha e o aro da v1 continuam no script (blocos antigos), fora do vídeo.

## 9. Pontos para o Kaio

1. **Número/EP:** yt_0077 · FÍSICA II · EP. 05 (combinado com a thread do T4, que fica com yt_0076 · EP. 04). Confirmar.
2. **Duração ≈ 47 min** (8.401 palavras, 31 âncoras, 202 gatilhos). Subiu da v1 (≈ 35 min) porque entraram cinco problemas difíceis e saíram só dois fáceis. Não cortei nada.
3. **Escada:** dois aquecimentos (equação e barco), depois atrito, esfera que solta, açougueiro, molas e densímetro (nível de prova forte), e daí fase sem números, duas partículas, quatro pêndulos, quatro de pequenas oscilações e a superposição.
4. **Sem rótulos:** nenhum selo e nenhuma frase de nível; o A1 só diz que cada exercício é um pouco mais difícil que o anterior.
5. **Gancho de entrada:** o CTA do T4 ("e se a bolinha rolar em vez de deslizar?") é pago no E11-3, combinado com a thread dele. A resposta fica para o fim do vídeo de propósito; o H1 avisa isso.
6. **Aparatos em camada Three.js ortográfica** (como no EP. 03), nenhuma cena 3D com câmera. Os alvos já saem assim.
7. **Fluxo:** depois de você aprovar, a narração vai ao refino Gemini/GPT (`fisica2_21e1_narracao_v2.md`), você roda o preview com o handoff v2, e a voz só entra no HANDOFF FINAL.
