# Proposta v1.1 · Física II 2.2-E1 · Exercícios do módulo: oscilações amortecidas e forçadas
**yt_0081 · FÍSICA II · EP. 09** (provisórios: segue o 2.2-T1 = yt_0078 · EP. 06, o 2.2-T2 = yt_0079 · EP. 07 e o 2.2-T3 = yt_0080 · EP. 08) · Atlas F2-2.2-E1 · exercícios integradores · ~30 min (conteúdo completo) · 2026-12-02

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: o integrador do módulo 2.1 (`pautas/fisica2_21e1/`, v2 com as decisões do Kaio: sem selos nem frases de nível, dois aquecimentos e depois a escada só sobe; esquema fixo à esquerda, álgebra à direita; cada exercício fecha com um ✓ de conferência). Irmãos do módulo: T1 amortecidas (`pautas/fisica2_22t1/`), T2 forçado (`pautas/fisica2_22t2/`), T3 fator de qualidade (`pautas/fisica2_22t3/`, v1.2). Fundo 43 "fio de luz" parado, retícula 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, toda origem de gráfico num cruzamento inteiro, gráfico nasce com o tempo, palco novo no 1º gatilho de cada âncora, tela parada ≤ 25 % (lições dos previews do EP. 06).

Base (conferida nos PDFs de `docs\livros` em 2026-12-02; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 4, Problemas do Capítulo 4** (p. 94–96 = PDF 103–105), com as respostas das p. 297–298 (PDF 306–307). Os problemas 1 a 13 são do tema do módulo (14 a 18 são de oscilações acopladas, outro módulo).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13**: exercícios 13.59–13.63 (§13.7 e §13.8, p. 75), respostas dos ímpares no fim do livro, Testes de compreensão das seções 13.7 e 13.8 (p. 66 e 68) e a questão para discussão Q13.19 (prédio em região de terremoto, p. 70). O Sears não tem problemas gerais de amortecimento ou ressonância no cap. 13 (conferido no texto inteiro dos problemas 13.64–13.96).
- **Feynman, *Lições* vol. 1, §23-2 e §24-1** (consulta: Q = ω₀/γ, "um Q de 1.000 é uma largura de um milésimo"; energia por ciclo).
- Livros só na descrição do YouTube, nunca na tela nem na fala (regra do integrador 2.1).

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras (Tela · Coluna · Fala com gatilhos em **negrito**), (c) matemática linha a linha e plausibilidade, (d) cobertura dos livros seção a seção, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_22e1.py` + `saida.txt`: sympy + scipy (soluções substituídas nas equações, condições iniciais, limites, integração numérica do cubo, do atrito seco e da mão), **115/115 OK**;
- `fonte/conta_fala.py` + `contagem.txt`: palavras, gatilhos e intervalos.

Fase: **etapa 1, proposta**. Sem quadros-alvo, sem handoff, sem voz.

---

## (a) Ideia única e gancho

**Ideia única.** *Todo problema do módulo é a mesma equação, m ẍ + b ẋ + k x = F(t), e se resolve com quatro perguntas: quem é cada termo, quem ganha a corrida entre o freio e a mola (γ contra ω₀, ou o Q), se o oscilador está livre ou forçado (transiente que morre + estacionário que fica), e a conferência pela energia.* Os doze exercícios sobem do mais simples (ler a energia que sumiu em oito ciclos) até a resposta da pergunta do módulo: um oscilador forçado responde muito mais perto de uma frequência só porque a largura dessa janela é f₀/Q, e com Q grande ela é minúscula.

**Gancho (objeto que gera a equação).** Dois diapasões iguais de 440 Hz, cada um na sua caixa de ressonância, um de frente para o outro. Bate-se no primeiro e o segundo, que ninguém tocou, começa a cantar sozinho. Prende-se um clipe num dos braços do segundo (ele cai para 439 Hz, uma diferença de um quarto de por cento) e repete-se: o segundo quase não responde. Abre com a pergunta que ficou do desafio, `QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %? E EM QUANTO TEMPO?` (2 s, sem citar vídeo), que vira a pergunta deste: **`POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?`** A resposta (21,5 % da amplitude, menos de 5 % da energia, janela de 0,44 Hz) é paga no último exercício, com o desafio resolvido no caminho.

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Escada (molde do 2.1-E1, decisão do Kaio de 2026-11-30) | **Evolução de dificuldade sem rótulo.** Dois aquecimentos do Sears (E1, E2) e, do E3 em diante, cada exercício mais difícil: Sears 13.63 com o Teste 13.8, depois o Moysés literal (P.2, P.4, P.5–P.6, P.9, P.12, P.11, P.8, P.13), e o fechamento com o diapasão (desafio + ressonância por simpatia). O A1 diz uma vez que cada exercício é um pouco mais difícil que o anterior; nenhum selo, nenhuma frase de nível |
| Receita (H2) | quatro perguntas num cartão: ① `ESCREVA A EQUAÇÃO: QUEM É m, b, k E F(t)?` ② `COMPARE AS TAXAS: γ = b/2m CONTRA ω₀ (OU O Q = mω₀/b)` ③ `LIVRE OU FORÇADO? LIVRE MORRE COMO e^(−γt); FORÇADO = TRANSIENTE + ESTACIONÁRIO` ④ `CONFERE: ENERGIA, UNIDADE, CASO-LIMITE`. Cada exercício fecha com o ④ (✓ turquesa); a S1 mostra onde cada pergunta trabalhou |
| Notação (combinada com T1–T3) | `m ẍ + b ẋ + k x = F(t)`; **γ = b/2m**; ω₀ = √(k/m); ω_d = √(ω₀² − γ²); estacionário x_p = A cos(ωt − δ) com **δ ∈ [0, π], "o atraso"**; **Q = mω₀/b**; largura **Δω = b/m**; tempo de decaimento da energia **τ_E = m/b**. Moysés usa γ_Moysés = b/m (= ρ/m) e, no P.13, a letra b para o coeficiente do seno: na tela vira **S** (e C para o do cosseno), porque b é a constante de amortecimento. Na gotinha (sem mola) o tempo é **τ = m/b**. A ficha registra as conversões; a tela nunca mostra a convenção do Moysés |
| Cores (padrão §2) | x, z, u, A, a (amplitude do P.11), C₁, C₂ laranja `#D2823A` (componentes C cos e S sen em `#F2A65E` e `#B8692E`, soma laranja cheio); v, v₀, v_T, ω, ω₀, ω_d, f, T, τ, τ_E, Δω, Δf, u = ω/ω₀ violeta `#9C8CFF`; a (aceleração) e g verde `#3FE08B`; F, F₀, F_máx, peso, empuxo, J, β (taxa do empurrão que se apaga) azul `#5AA2FF`; k azul-gelo `#9CC7FF`; m rosa `#FF7EB6`; **b, γ, atrito seco f, perda por ciclo, b v²** HEAT `#FF5A36`; ⟨P⟩, P, K ciano `#35D9FF`; U magenta `#EA63FF`; E e Q brancos `#F5F7FF`, Q sempre em moldura turquesa; δ âmbar `#FFC24D`; ρ (densidades) rosa, como no padrão da série; μ (coeficiente de atrito) e números brancos; L₀, aresta, d (deslocamento do centro no atrito seco) cinza GEO `#B8C4DA`. Líquidos (camada Three.js, 35 % de opacidade): fluido viscoso do cubo MEL `#C97A2B` (do EP. 06); ar sem cor. Corpos aço `#7A8696`. Diapasões aço claro |
| Fala | ω "ômega", ω₀ "ômega zero", ω_d "ômega d", γ "gama", δ "o atraso", β "beta", τ "tau", Δω "a largura"; sempre o nome da grandeza ("a constante de amortecimento", "a constante da mola", "a massa", "a velocidade inicial", "a força máxima"); nunca a letra solta; números ditos só quando são resultado ou comparação; nenhuma menção a vídeo anterior nem a livro; ξ não aparece |
| Layout (molde dos integradores) | Esquerda: esquema do exercício (x de −7,2 a −0,4 u) e, embaixo, o **cartão DADOS** (painel `#0B2A36` a 85 %, borda GEO fina, x −7,2…−0,6, y −2,6…−3,5) com os dados nas cores das grandezas. Direita: coluna alinhada à esquerda em x = +0,6 u, linhas até x ≤ +7,6 u, em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: a coluna sobe e ficam as 3 últimas. Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe. **Cada âncora limpa a coluna** (as linhas da anterior saem juntas, sem flash) |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS`; linha 2 (branca): `EXERCÍCIO N · NOME`. Marca d'água à direita. Série pública: `FÍSICA II · EP. 09 · EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS` |
| ✓, ⚠ e moldura | ✓ turquesa `#2EE6D0` no começo da linha que fecha a pergunta ④; ⚠ âmbar na linha da armadilha (E8: "não é exponencial"; E12: "o pico de A não fica exatamente em f₀"); moldura turquesa fina só nos resultados finais (indicados como "moldura") |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação entre linhas com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta; nada na tela antes do gatilho |
| 3D | **Nenhuma cena Three.js com câmera.** Aparatos (diapasões e caixas, bancadas, cubo no recipiente, mão e mola vertical, gotinha, bloco no piso com atrito) em **camada Three.js ortográfica por quadro**, como no 2.1-E1 e no EP. 06–08; setas, rótulos, gráficos e contas são do Manim por cima |
| `solido_3d:` | `nenhum do arsenal Blender` (aparatos são primitivas simples em camada Three.js ortográfica) |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.p`), **Fala** (gatilhos em **negrito**, na ordem em que acontecem; coluna e palco intercalados como no texto).

---

### H1 · por que o segundo diapasão só canta se for igualzinho?
**Tela:** abre direto, sem cabeçalho. Dois diapasões de aço em caixas de ressonância de madeira (camada ortográfica), à esquerda em x = −4,0 e à direita em x = +4,0, bocas das caixas viradas uma para a outra, base em y = −1,5. Etiquetas `440 Hz` embaixo de cada um. No topo (y = 3,05), por 2 s, `QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %? E EM QUANTO TEMPO?`, que se transforma (`TransformMatchingStrings`) na pergunta do vídeo no H.3. Ao lado de cada diapasão, um mini-painel de amplitude (envoltória que nasce com o tempo, 2,4 u × 1,2 u, origem em cruzamento inteiro). Na segunda rodada, um clipe pequeno no braço do diapasão da direita e a etiqueta dele vira `439 Hz`.
**Coluna (centrada em x = 0, uma linha por vez em y = 1,2):**
- H.1 `O SEGUNDO CANTA SOZINHO` [ensina]
- H.2 `COM UM CLIPE: 439 Hz` [ensina]
- H.3 `POR QUE O SEGUNDO DIAPASÃO SÓ CANTA SE FOR IGUALZINHO?` (a linha do topo se transforma) [ensina]

**Palco:** H.p1 ("bate no primeiro") o martelinho de borracha toca o diapasão da esquerda; a envoltória da esquerda nasce no alto e cai devagar; a da direita nasce do zero e cresce. H.p2 ("bate de novo") mesma coisa com o clipe: a envoltória da direita mal sai do zero (21,5 % da altura da primeira rodada).

**Fala:**
[curious] Dois diapasões iguaizinhos, de quatrocentos e quarenta hertz, cada um na sua caixa de madeira, um de frente para o outro. **Agora bate só no primeiro.** Repara no da direita: ninguém encostou nele, e mesmo assim **ele começa a cantar sozinho**, empurrado só pelo ar que chega do primeiro.
[curious] Agora um detalhe pequeno: **um clipe de papel preso num dos braços do segundo.** Ele fica um pouquinho mais pesado e cai para quatrocentos e trinta e nove hertz, uma diferença de um quarto de por cento. **Bate de novo no primeiro.** [short pause] O segundo quase não responde.
[excited] Então a pergunta deste vídeo é essa: **por que o segundo diapasão só canta se for igualzinho ao primeiro?** A resposta vem com a conta inteira no último exercício, e no caminho a gente ainda resolve aquele desafio de quantas idas e voltas um diapasão aguenta. Fica comigo até lá.

---

### A1 · bem-vindos e o roteiro
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 09` (pequeno, turquesa) sobre `EXERCÍCIOS DO MÓDULO: OSCILAÇÕES AMORTECIDAS E FORÇADAS` (52 px) e `NESTE VÍDEO:` com doze etiquetas em duas fileiras de seis (Space Grotesk 22 px, borda GEO fina), na ordem do vídeo: `OITO CICLOS · O RATO · TRÊS VEZES O ATRITO · Q = 10 · O TRANCO CRÍTICO · A GOTINHA` / `O CUBO NO FLUIDO · ATRITO SECO · A MÃO QUE SACODE · O EMPURRÃO QUE SE APAGA · QUEM PAGA A CONTA · OS DIAPASÕES`. A primeira fileira acende etiqueta por etiqueta no A.2, a segunda no A.3; no A.4 uma seta GEO fina cresce da esquerda para a direita embaixo das fileiras. Depois de ~3 s o cabeçalho encolhe para o canto.
**Coluna:** nenhuma (A.1–A.4 disparam os textos).

**Fala:**
[happy] Bem-vindos ao Parallax Lab, e a mais um episódio da nossa Física Dois. **Hoje é dia de exercício: o módulo inteiro de oscilações amortecidas e forçadas, resolvido do começo ao fim.**
[thoughtful] **A gente começa medindo a energia que sumiu em oito idas e voltas, passa por um rato numa mola, pelo atrito triplicado, por um fator de qualidade dez, por um tranco num oscilador crítico e por uma gotinha de neblina,** **e depois encara um cubo mergulhado num fluido, o atrito seco, uma mão que sacode uma mola, um empurrão que vai se apagando, a conta de quem paga a energia, e fecha nos diapasões.**
[thoughtful] **Cada exercício é um pouco mais difícil que o anterior**: os dois primeiros são para aquecer, e daí em diante a escada só sobe.
[happy] Pega papel e caneta, pausa antes de cada resolução para tentar montar a ideia sozinho, e bora.

---

### H2 · a receita
**Tela:** cartão opaco (painel `#0B2A36`, x −6,6…6,6, y −2,6…2,4); no topo do cartão, a equação do módulo `m ẍ + b ẋ + k x = F(t)` nas cores (m rosa, b HEAT, k azul-gelo, F azul, x laranja). Quatro linhas numeradas em círculos turquesa, uma por gatilho:
① `ESCREVA A EQUAÇÃO: QUEM É m, b, k E F(t)?`
② `COMPARE AS TAXAS: γ = b/2m CONTRA ω₀ (OU O Q = mω₀/b)`
③ `LIVRE OU FORÇADO? LIVRE MORRE COMO e^(−γt); FORÇADO = TRANSIENTE + ESTACIONÁRIO`
④ `CONFERE: ENERGIA, UNIDADE, CASO-LIMITE`
**Coluna:** H2.0 (a equação no topo do cartão) e H2.1 a H2.4 (as quatro linhas).

**Fala:**
[thoughtful] Antes do primeiro exercício, a receita que vai guiar o vídeo inteiro. **Todo problema deste módulo é a mesma equação: massa vezes aceleração, mais a constante de amortecimento vezes a velocidade, mais a constante da mola vezes a posição, igual à força de fora.** O que muda de um problema para outro é quem faz cada papel.
[thoughtful] **Primeira pergunta: escreva essa equação e diga quem é a massa, quem freia, quem puxa de volta e quem empurra.** Às vezes o freio é um pistão, às vezes é o ar, às vezes é o atrito seco do chão, que nem é desse tipo.
[thoughtful] **Segunda: compare as duas taxas, gama e ômega zero.** Gama menor que ômega zero, o oscilador balança apagando; igual, é o crítico; maior, ele escorre sem balançar. E o fator de qualidade diz quantas idas e voltas cabem antes de ele se calar.
[thoughtful] **Terceira: ele está livre ou alguém empurra?** Livre, tudo morre como uma exponencial. Forçado, a resposta é a soma de um pedaço que morre, o transiente, com um pedaço que fica, no ritmo da força.
[calm, satisfied] **E a quarta é conferir: pela energia, pela unidade ou por um caso-limite.** Todo exercício de hoje termina com esse tique.

---

### E1-1 · oito ciclos: quanta energia sumiu
**Tela:** bancada horizontal num trilho de ar (bloco 1,35 kg preso a uma mola na parede da esquerda; régua laranja embaixo marcando o pico atual). Painel x(t) à esquerda em cima (origem em (−6, 1), eixo t até −1, 8 ciclos), que nasce com o tempo junto com o bloco; marcas `6,0 cm` no primeiro pico e `3,5 cm` no nono. Cartão DADOS: `m = 1,35 kg · k = 2,5 N/cm · A₀ = 6,0 cm · DEPOIS DE 8 CICLOS: 3,5 cm`.
**Coluna:**
- E1-1.1 `k = 2,5 N/cm = 250 N/m` [mecânica]
- E1-1.2 `E₀ = ½ k A₀² = ½ · 250 · (0,060)² = 0,450 J` [mecânica]
- E1-1.3 `E₈ = ½ k A₈² = ½ · 250 · (0,035)² = 0,153 J` [mecânica]
- E1-1.4 `ΔE = E₀ − E₈ = 0,450 − 0,153 = 0,297 J ≈ 0,30 J` (moldura) [mecânica]
- E1-1.5 `dE/dt = −b v²  →  CALOR NO AR E NA MOLA` [ensina]
- E1-1.6 ✓ `E₈/E₀ = (3,5/6,0)² = 0,34` [ensina]

**Palco:** E1-1.p1 ("puxa seis centímetros e solta") o bloco sai de 6,0 cm e o gráfico começa a nascer; o contador de ciclos corre até 8.

**Fala:**
[curious] Primeiro aquecimento. Um bloco de um vírgula trinta e cinco quilo, numa mola, em cima de um trilho de ar. **A gente puxa seis centímetros e solta.** Depois de oito idas e voltas, o pico já está só em três e meio. A pergunta é: quanta energia foi embora?
[thoughtful] **Primeiro, a unidade: dois e meio newtons por centímetro são duzentos e cinquenta newtons por metro.** Esse tipo de deslize derruba muita gente.
[thoughtful] Nos picos a velocidade é zero, então toda a energia está na mola. **No começo, meio vezes a constante da mola vezes a amplitude ao quadrado dá zero vírgula quarenta e cinco joule, quatrocentos e cinquenta milijoules.** **Depois de oito ciclos, a mesma conta com três e meio centímetros dá cento e cinquenta e três.** **A diferença é a resposta: quase trezentos milijoules.**
[thoughtful] E para onde ela foi? **A potência que some é a constante de amortecimento vezes a velocidade ao quadrado: o ar empurrado pelo bloco e a própria mola, que esquenta um pouquinho a cada vez que estica.** É energia mecânica virando calor.
[thoughtful] **Conferindo: a energia vai com o quadrado da amplitude, então sobra três e meio sobre seis, ao quadrado, trinta e quatro por cento.** A amplitude caiu para pouco mais da metade, e a energia caiu para um terço.

---

### E1-2 · oito ciclos: quem é o freio
**Tela:** o mesmo painel x(t), agora com a envoltória ±A₀e^(−γt) tracejada HEAT nascendo da esquerda para a direita; uma chave violeta embaixo do eixo marcando `8T`. Bancada parada.
**Coluna:**
- E1-2.1 `ω₀ = √(k/m) = √(250/1,35) = 13,6 rad/s` [mecânica]
- E1-2.2 `T = 2π/ω₀ = 0,462 s  →  8T = 3,69 s` [mecânica]
- E1-2.3 `A₈ = A₀ e^(−γ·8T)  ⇒  γ = ln(A₀/A₈)/(8T)` [ensina]
- E1-2.4 `γ = ln(6,0/3,5)/3,69 = 0,539/3,69 = 0,146 s⁻¹` [mecânica]
- E1-2.5 `b = 2mγ = 2 · 1,35 · 0,146 = 0,394 kg/s` [mecânica]
- E1-2.6 `Q = mω₀/b = 1,35 · 13,6/0,394 = 46,6` (moldura) [ensina]
- E1-2.7 ✓ `γ ≪ ω₀ : 0,146 ≪ 13,6  →  ω_d ≈ ω₀` [ensina]

**Palco:** E1-2.p1 ("a envoltória") a envoltória tracejada nasce encostando nos picos.

**Fala:**
[curious] Dá para ir além do que foi pedido e descobrir quem é esse freio. **A frequência natural é a raiz da constante da mola sobre a massa: treze vírgula seis radianos por segundo.** **O período sai quase meio segundo, e oito períodos são três vírgula sete segundos.**
[thoughtful] **Os picos encostam na envoltória, que cai como uma exponencial:** **a amplitude depois de oito períodos é a inicial vezes e elevado a menos gama vezes oito períodos.** Isolando a taxa de amortecimento, ela é o logaritmo da razão das amplitudes dividido pelo tempo.
[thoughtful] **Tira o logaritmo da razão das amplitudes e divide pelos oito períodos: a taxa de amortecimento sai perto de zero vírgula quinze por segundo.** **A constante de amortecimento é duas vezes a massa vezes essa taxa: zero vírgula trinta e nove quilograma por segundo.**
[thoughtful, emphatic] **E agora o fator de qualidade: massa vezes frequência natural sobre a constante de amortecimento, quase quarenta e sete.** Esse número tem uma leitura direta: dividido por dois pi, dá sete vírgula quatro, que é o número de idas e voltas até a energia cair a trinta e sete por cento. Guarda essa receita, porque ela volta no último exercício.
[thoughtful] **Conferindo: a taxa de amortecimento é quase cem vezes menor que a frequência natural.** Então a frequência amortecida é igual à natural até a quarta casa, e usar o período sem atrito foi honesto.

---

### E2 · o rato
**Tela:** bloco cinza com a etiqueta `RATO · 0,300 kg` (sem desenho de bicho) numa mola horizontal, preso ao amortecedor do módulo (pistão no cilindro, sem cor de líquido). Painel x(t) (origem em (−6, 1)) nasce com o tempo: oscila com a frequência visivelmente menor e apaga em uma volta e meia. Embaixo do painel, régua de frequência com duas marcas: `f₀ = 0,459 Hz` (cinza) e `f = 0,393 Hz` (violeta). Cartão DADOS: `m = 0,300 kg · k = 2,50 N/m · b = 0,900 kg/s`.
**Coluna:**
- E2.1 `ω₀² = k/m = 2,50/0,300 = 8,33 s⁻²` [mecânica]
- E2.2 `γ = b/2m = 0,900/(2 · 0,300) = 1,50 s⁻¹  →  γ² = 2,25 s⁻²` [mecânica]
- E2.3 `γ² < ω₀²  →  SUBCRÍTICO` [ensina]
- E2.4 `ω_d = √(ω₀² − γ²) = √(8,33 − 2,25) = √6,08 = 2,47 rad/s` [mecânica]
- E2.5 `f = ω_d/2π = 2,47/6,28 = 0,393 Hz` (moldura) [mecânica]
- E2.6 `CRÍTICO: γ = ω₀ ⇔ b_c = 2√(km) = 2√(2,50 · 0,300) = 2√0,750 = 1,73 kg/s` (moldura; duas sublinhas) [mecânica]
- E2.7 ✓ `ω_d/ω₀ = 2,47/2,89 = 0,85 ;  Q = mω₀/b = 0,96` [ensina]

**Palco:** E2.p1 ("solta o rato") o bloco sai de 4 cm e o gráfico nasce.

**Fala:**
[curious] Segundo aquecimento, com o personagem mais injustiçado da lista: um rato de trezentos gramas preso numa mola, com uma força de amortecimento puxando contra a velocidade. **Solta o rato.** A pergunta é com que frequência ele oscila, e para qual constante de amortecimento o movimento seria crítico.
[thoughtful] Pergunta dois da receita: comparar as taxas. **A frequência natural ao quadrado é a constante da mola sobre a massa, oito vírgula três.** **A taxa de amortecimento é a constante de amortecimento sobre duas vezes a massa, um e meio; ao quadrado, dois e um quarto.** **Dois e um quarto é menor que oito vírgula três: é subcrítico, o rato balança.**
[thoughtful] **A frequência amortecida é a raiz da diferença: dois vírgula quarenta e sete radianos por segundo.** **Dividindo por dois pi, zero vírgula trezentos e noventa e três hertz.** Menos de meia volta por segundo.
[thoughtful] **Para ser crítico, a taxa de amortecimento tem que empatar com a frequência natural, e isso dá a constante de amortecimento igual a duas vezes a raiz da constante da mola vezes a massa: um vírgula setenta e três quilograma por segundo.** O amortecedor do rato está a pouco mais da metade disso.
[thoughtful] **Conferindo, e aqui está a lição: a frequência caiu quinze por cento, e o fator de qualidade dá menos de um.** Com um freio desse tamanho, a frequência muda de verdade, e numa única volta a amplitude cai para dois por cento. No exercício anterior, com o fator de qualidade quase cinquenta, ninguém percebia diferença nenhuma.

---

### E3-1 · três vezes o atrito
**Tela:** painel A(ω) à esquerda (origem em (−6, −2), ω até −1, A até 2,5), curva de referência b₁ laranja cheia nascendo da esquerda para a direita; depois as curvas 3b₁ (laranja-claro) e b₁/2 (laranja-escuro); uma chave violeta horizontal na meia potência de cada curva (largura). Sem bancada (exercício literal, sem números). Cartão DADOS: `MESMO k, m E F_máx · ω = √(k/m) · b₁ → A₁`.
**Coluna:**
- E3-1.1 `A(ω) = F_máx/√((k − mω²)² + b²ω²)` [ensina]
- E3-1.2 `ω = √(k/m)  ⇒  k − mω² = 0` [mecânica]
- E3-1.3 `A = F_máx/√(b²ω₀²) = F_máx/(bω₀)  ⇒  A ∝ 1/b` [mecânica]
- E3-1.4 `3b₁: A = A₁/3   ·   b₁/2: A = 2A₁` (moldura) [mecânica]
- E3-1.5 `Δω = b/m :  ×3  E  ÷2` [ensina]
- E3-1.6 `A(ω₀) · Δω = (F_máx/bω₀) · (b/m) = F_máx/(mω₀)` [ensina]
- E3-1.7 ✓ `[F_máx/(mω₀)] = N/(kg · s⁻¹) = m/s = [A · Δω]` [ensina]

**Palco:** E3-1.p1 ("triplica o atrito") a curva 3b₁ nasce; E3-1.p2 ("e se cortar pela metade") nasce a b₁/2.

**Fala:**
[curious] Agora a escada começa a subir. Um oscilador com amortecimento, empurrado por uma força que varia como um seno, no ritmo exato da raiz da constante da mola sobre a massa. Com uma certa constante de amortecimento, a amplitude tem um certo valor, que a gente chama de amplitude um. **E se a gente triplica o atrito?** **E se corta pela metade?**
[thoughtful] **A amplitude do regime estacionário é a força máxima sobre a raiz de duas partes: a mola menos a inércia, ao quadrado, mais o atrito vezes ômega, ao quadrado.** **Nesse ritmo, a mola e a inércia se cancelam:** **sobra só o atrito, e a amplitude é a força máxima sobre a constante de amortecimento vezes a frequência natural.** A amplitude é inversamente proporcional ao atrito.
[thoughtful] **Então três vezes o atrito dá um terço da amplitude, e metade do atrito dá o dobro.** É a resposta fechada.
[thoughtful, emphatic] Mas dá para enxergar mais uma coisa na figura. **A largura do pico é a constante de amortecimento sobre a massa: triplica junto com o atrito, e cai à metade junto com ele.** **Multiplica a altura pela largura:** a constante de amortecimento de cima corta com a de baixo, e o produto não depende do atrito. Menos atrito não cria resposta do nada: ele empilha a mesma resposta num pico mais alto e mais estreito.
[thoughtful] **Conferindo a unidade: newton sobre quilograma por segundo é metro por segundo, que é exatamente metro vezes um sobre segundo, a altura vezes a largura.**

---

### E3-2 · e longe do pico?
**Tela:** painel adimensional à esquerda: A/(F₀/k) contra u = ω/ω₀ (origem em (−6, −2); u de 0 a 2,5 com 2 u por unidade de u; vertical 0,4 u por unidade, o pico de 10 chega a +2; lupa ×5 nos marcadores u = ½ e u = 2), duas curvas: Q = 10 (laranja cheio) e Q = 3,33 (laranja-claro), nascendo juntas. Três marcadores verticais violeta finos em u = ½, 1 e 2, com as leituras ao lado. No E3-2.6, um prédio simples (retângulos) ao lado do painel com a etiqueta `ω₀ LONGE DO TERREMOTO`.
**Coluna:**
- E3-2.1 `A/(F₀/k) = 1/√((1 − u²)² + (u/Q)²) ,  u = ω/ω₀` [ensina]
- E3-2.2 `u = 1 :  A/(F₀/k) = Q  →  10 CONTRA 3,33` [mecânica]
- E3-2.3 `u = 2 :  1/√(9 + 0,04) = 0,333   ·   1/√(9 + 0,36) = 0,327` [mecânica]
- E3-2.4 `DIFERENÇA: 1,7 %   (EM u = ½ : A MESMA, 1,7 %)` [mecânica]
- E3-2.5 `PERTO DO PICO MANDA O ATRITO;  LONGE, A MOLA OU A MASSA` [ensina]
- E3-2.6 ✓ `PRÉDIO: ω₀ LONGE DO TERREMOTO E AMORTECIMENTO GRANDE` [ensina]

**Palco:** E3-2.p1 ("as duas curvas") as duas curvas nascem juntas da esquerda para a direita.

**Fala:**
[curious] Agora uma pergunta de compreensão que pega muita gente: longe da ressonância, quem responde mais, o oscilador com pouco atrito ou o com muito? **Para enxergar, a gente escreve a amplitude sem unidade: dividida pela deformação estática, em função de u, a frequência da força sobre a natural.** **As duas curvas:** fator de qualidade dez e um terço disso.
[thoughtful] **Bem no pico, u igual a um, a amplitude relativa é o próprio fator de qualidade: dez contra três vírgula três, três vezes mais.** **Agora no dobro da frequência natural: um sobre a raiz de nove mais um pedacinho, e o pedacinho é a única coisa que muda: zero vírgula trezentos e trinta e três contra zero vírgula trezentos e vinte e sete.** **Menos de dois por cento de diferença, e na metade da frequência natural é exatamente a mesma.**
[thoughtful] Então a resposta é que o de pouco atrito responde mais em qualquer frequência, mas a vantagem só existe perto do pico. **Perto do pico quem manda é o atrito; longe, abaixo do pico quem segura é a mola, e acima quem segura é a inércia.**
[thoughtful] **E é por isso que um prédio em região de terremoto é projetado com a frequência natural longe das frequências típicas do chão, e com amortecimento grande:** se mesmo assim o terremoto cair perto do pico, é o amortecimento que segura; longe dele, o atrito extra quase não custa nada.

---

### E4-1 · fator de qualidade dez: o freio e a mola
**Tela:** bancada genérica (bloco, mola, pistão) à esquerda, com um medidor de energia (barra branca E) e uma barra ciano K que sobe e desce; a cada gatilho do E4-1.2 uma seta HEAT `dE/dt` aparece ao lado da barra E com o comprimento de 4 vezes a barra K. Cartão DADOS: `Q = 10 · x₀ = 0 · v₀ = 5 m/s · dE/dt = −(4 s⁻¹) K`.
**Coluna:**
- E4-1.1 `dE/dt = −b v²` [ensina]
- E4-1.2 `−b v² = −(4 s⁻¹) K = −(4 s⁻¹) · ½ m v² = −(2 s⁻¹) m v²` [mecânica]
- E4-1.3 `b = (2 s⁻¹) m  ⇒  b/m = 2 s⁻¹  ⇒  γ = b/2m = 1 s⁻¹` [mecânica]
- E4-1.4 `Q = mω₀/b = ω₀/(b/m) = ω₀/2` [mecânica]
- E4-1.5 `ω₀/2 = 10  ⇒  ω₀ = 20 rad/s` (moldura) [mecânica]
- E4-1.6 ✓ `[b/m] = s⁻¹ : A MASSA NÃO FOI DADA E NÃO FAZ FALTA` [ensina]

**Palco:** E4-1.p1 ("comunica cinco metros por segundo") o bloco sai do equilíbrio com a velocidade; as barras começam a se mexer.

**Fala:**
[curious] Exercício quatro, e o enunciado é daqueles que parecem faltar dados. Um oscilador amortecido com fator de qualidade dez, parado no equilíbrio, **recebe um tranco que lhe comunica cinco metros por segundo.** E a energia total diminui, a cada segundo, quatro vezes a energia cinética daquele instante. A pergunta é a posição em função do tempo.
[thoughtful] A chave é a pergunta um da receita: quem freia. **A energia some na taxa da constante de amortecimento vezes a velocidade ao quadrado.** **O enunciado diz que essa taxa é quatro por segundo vezes a cinética, e quatro vezes meio da massa vezes a velocidade ao quadrado é duas vezes a massa vezes a velocidade ao quadrado.** **A velocidade ao quadrado corta dos dois lados, e sobra a constante de amortecimento igual a duas vezes a massa: a constante de amortecimento sobre a massa vale dois por segundo, e a taxa de amortecimento vale um.**
[thoughtful] **Agora o fator de qualidade: massa vezes frequência natural sobre a constante de amortecimento é a frequência natural dividida pela constante de amortecimento sobre a massa, ou seja, a frequência natural sobre dois.** **Se isso vale dez, a frequência natural vale vinte radianos por segundo.**
[thoughtful] **Conferindo: a constante de amortecimento sobre a massa tem unidade de um sobre segundo, e a massa nunca precisou aparecer.** Ela não foi dada porque não faz falta: o movimento só depende das duas taxas.

---

### E4-2 · fator de qualidade dez: a posição
**Tela:** a bancada do E4-1 continua oscilando (pequena, no alto à esquerda) até o E4-2.5; no E4-2.1 nascem os eixos do painel x(t) embaixo dela (origem em (−6, −1), t de 0 a 3 s) e, no E4-2.2, a envoltória ±0,25 e^(−t) tracejada HEAT, nascendo da esquerda para a direita; no E4-2.6 a curva 0,25 e^(−t) sen 20t nasce com o tempo dentro dela e a bancada sai.
**Coluna:**
- E4-2.1 `ω_d = √(ω₀² − γ²) = √(400 − 1) = √399 = 19,97 rad/s ≈ 20 rad/s` [mecânica]
- E4-2.2 `x = e^(−γt)(C₁ cos ω_d t + C₂ sen ω_d t)` [ensina]
- E4-2.3 `x(0) = C₁ = 0` [mecânica]
- E4-2.4 `ẋ = C₂ e^(−γt)(ω_d cos ω_d t − γ sen ω_d t)` [mecânica]
- E4-2.5 `ẋ(0) = C₂ ω_d = 5  ⇒  C₂ = 5/19,97 = 0,250 m` [mecânica]
- E4-2.6 `x ≈ 0,25 e^(−t) sen 20t   (m, s)` (moldura) [ensina]
- E4-2.7 ✓ `ẋ(0) = 0,25 · 20 = 5 m/s` [mecânica]

**Palco:** E4-2.p1 ("o gráfico") um cursor vertical percorre a curva e a bancada (já fora) é substituída por um ponto laranja que sobe e desce sincronizado com o cursor.

**Fala:**
[thoughtful] **Com as duas taxas na mão, a frequência amortecida é a raiz de quatrocentos menos um: dezenove vírgula noventa e sete, praticamente vinte.** Fator de qualidade dez já é fraco o bastante para o atrito quase não mexer na frequência.
[thoughtful] **A solução subcrítica é a exponencial que apaga vezes uma combinação de cosseno e seno.** **Começando no equilíbrio, a parte do cosseno tem que ser zero.** **Derivando com a regra do produto, aparece a frequência amortecida no cosseno e a taxa de amortecimento no seno;** **no instante zero sobra só a constante do seno vezes a frequência amortecida, e isso tem que dar os cinco metros por segundo do tranco: zero vírgula vinte e cinco metro.**
[thoughtful] **E o resultado fecha com a resposta esperada: vinte e cinco centímetros vezes e elevado a menos t, vezes o seno de vinte t.** **O gráfico:** um seno rápido, com um período de três décimos de segundo, dentro de uma envoltória que cai a trinta e sete por cento a cada segundo.
[thoughtful] **Conferindo a velocidade inicial: zero vírgula vinte e cinco vezes vinte dá cinco.** Fechou.

---

### E5-1 · o tranco no oscilador crítico
**Tela:** amortecedor crítico (bancada genérica, cilindro de óleo `#F2D16B` do EP. 06) e um martelinho que dá o tranco no bloco. Painel x(t) à esquerda (origem em (−6, −1,5), t de 0 a 6 s, x de 0 a 4 m em 0,75 u/m), curva v₀ t e^(−t) nascendo, máximo marcado `3,68 m` em `1 s`. Cartão DADOS: `CRÍTICO · x₀ = 0 · x_máx = 3,68 m EM t = 1 s`.
**Coluna:**
- E5-1.1 `CRÍTICO: x = (x₀ + (v₀ + γx₀)t) e^(−γt)` [ensina]
- E5-1.2 `x₀ = 0  ⇒  x = v₀ t e^(−γt)` [mecânica]
- E5-1.3 `ẋ = v₀ e^(−γt) − γ v₀ t e^(−γt) = v₀ e^(−γt)(1 − γt)` [mecânica]
- E5-1.4 `ẋ = 0  ⇒  t = 1/γ = 1 s  ⇒  γ = 1 s⁻¹` [mecânica]
- E5-1.5 `x_máx = v₀ · 1 · e^(−1) = v₀/e = 3,68 m` [mecânica]
- E5-1.6 `v₀ = 3,68 · e = 3,68 · 2,718 = 10,0 m/s` (moldura) [mecânica]
- E5-1.7 ✓ `[v₀/γ] = (m/s)/(s⁻¹) = m` [ensina]

**Palco:** E5-1.p1 ("o tranco") o martelinho bate, o bloco anda e o gráfico nasce.

**Fala:**
[curious] Exercício cinco, e agora o oscilador é crítico. Ele está parado no equilíbrio e **leva um tranco** que lhe dá uma velocidade inicial. Ele chega no deslocamento máximo, três vírgula sessenta e oito metros, exatamente um segundo depois. Qual foi a velocidade do tranco?
[thoughtful] **No crítico, a posição é uma reta vezes uma exponencial que apaga, com a taxa de amortecimento igual à frequência natural.** **Saindo do equilíbrio, sobra a velocidade inicial vezes o tempo vezes a exponencial.**
[thoughtful] **Para achar o máximo, derivar com a regra do produto e colocar a exponencial em evidência:** **a derivada zera quando o tempo é um sobre a taxa de amortecimento, e o enunciado diz que isso é um segundo: a taxa de amortecimento vale um por segundo.**
[thoughtful] **Substituindo de volta, o máximo é a velocidade inicial sobre o número e.** **Então a velocidade inicial é três vírgula sessenta e oito vezes e: dez metros por segundo, redondinho.** O número do enunciado foi escolhido para isso.
[thoughtful] **Conferindo a unidade: velocidade dividida por uma taxa dá metro.** E repara no tamanho: um tranco de dez metros por segundo num oscilador com frequência natural de um radiano por segundo empurra o bloco quase quatro metros antes de o freio trazer de volta.

---

### E5-2 · e se ele já estivesse fora do equilíbrio?
**Tela:** o mesmo painel, agora com a curva (2 + 12t)e^(−t) nascendo (laranja cheio) sobre a do E5-1 (que fica laranja-claro); máximo marcado `5,2 m` em `0,83 s`; ponto de partida `2 m`.
**Coluna:**
- E5-2.1 `x₀ = 2 m ,  v₀ = 10 m/s ,  γ = 1 s⁻¹` [mecânica]
- E5-2.2 `v₀ + γx₀ = 10 + 1 · 2 = 12 m/s` [mecânica]
- E5-2.3 `x = (2 + 12t) e^(−t)   (m, s)` (moldura) [mecânica]
- E5-2.4 `ẋ = 12 e^(−t) − (2 + 12t) e^(−t) = (10 − 12t) e^(−t)` [mecânica]
- E5-2.5 `ẋ = 0  ⇒  t = 10/12 = 5/6 s ≈ 0,83 s` [mecânica]
- E5-2.6 `x_máx = (2 + 12 · 5/6) e^(−5/6) = 12 · 0,435 = 5,2 m` [mecânica]
- E5-2.7 ✓ `PARA t > 0, x > 0 : VOLTA SEM CRUZAR O ZERO` [ensina]

**Palco:** E5-2.p1 (junto com E5-2.3) a nova curva nasce partindo de 2 m.

**Fala:**
[curious] A segunda parte muda uma coisa só: **o oscilador já começa dois metros fora do equilíbrio, com o mesmo tranco de dez metros por segundo.**
[thoughtful] **Na reta do crítico, o coeficiente do tempo é a velocidade inicial mais a taxa de amortecimento vezes a posição inicial: doze metros por segundo.** **E a posição fica dois mais doze t, vezes e elevado a menos t.**
[thoughtful] O enunciado para aí, mas vale olhar o máximo de novo. **A derivada: doze vezes a exponencial, menos a reta inteira vezes a exponencial; sobra dez menos doze t.** **Zera em cinco sextos de segundo, antes do um segundo de antes.** **E o máximo sobe para cinco vírgula dois metros.**
[curious] Por que antes? Porque partindo de dois metros o freio já está trabalhando contra a mola desde o começo. **E conferindo o comportamento do crítico: para todo tempo positivo a posição continua positiva, então o bloco volta sem nunca cruzar o zero.** É exatamente o que se quer de um ponteiro de medidor.

---

### E6-1 · a gotinha: o freio sem mola
**Tela:** uma gotinha (círculo azul-claro, sem brilho) lançada na horizontal; eixo x horizontal; setas da componente horizontal: v_x violeta e −b v_x HEAT encolhendo juntas (a componente vertical fica para o E6-2, a gota aparece já descendo de leve). Painel v_x(t) à esquerda (origem em (−6, −2), exponencial nascendo). Cartão DADOS: `ARRASTO −b v · NA HORIZONTAL NÃO HÁ PESO · x(0) = x₀ · v_x(0) = v₀`.
**Coluna:**
- E6-1.1 `m dv_x/dt = −b v_x` [ensina]
- E6-1.2 `∫ dv′/v′ (de v₀ a v_x) = −(1/τ) ∫ dt′ (de 0 a t) ,   τ = m/b` [mecânica]
- E6-1.3 `ln(v_x/v₀) = −t/τ   ⇒   v_x = v₀ e^(−t/τ)` [mecânica]
- E6-1.4 `x = x₀ + ∫ v₀ e^(−t′/τ) dt′ (de 0 a t) = x₀ + [−v₀ τ e^(−t′/τ)] (de 0 a t)` [mecânica]
- E6-1.5 `x = x₀ + v₀ τ (1 − e^(−t/τ))` (moldura) [mecânica]
- E6-1.6 ✓ `t → ∞ : x → x₀ + v₀ τ   (PARA A UMA DISTÂNCIA FINITA)` [ensina]

(Integrais definidas com os limites escritos embaixo e em cima, como manda a regra da conta inteira; o colchete com os limites à direita.)

**Palco:** E6-1.p1 ("a gotinha sai com uma velocidade") a gotinha anda e freia; o gráfico nasce.

**Fala:**
[curious] Exercício seis, e agora o amortecimento aparece sozinho, sem mola nenhuma. Uma gotinha no ar, com uma força de atrito proporcional à velocidade. **Ela sai na horizontal com uma velocidade inicial.** Primeiro, só o movimento na horizontal: lá o peso não puxa nada, e como o arrasto é proporcional à velocidade, cada direção cuida da sua vida. Onde ela vai estar, na horizontal, em cada instante?
[thoughtful] **Massa vezes a derivada da velocidade horizontal é menos a constante de amortecimento vezes essa velocidade.** **Separando as variáveis e integrando dos dois lados, cada um com seus limites, aparece o tempo característico, tau, massa sobre constante de amortecimento.** **O logaritmo da razão das velocidades é menos o tempo sobre tau, e a velocidade cai como uma exponencial.**
[thoughtful] **Para a posição, integrar a velocidade de novo: a primitiva da exponencial é menos tau vezes ela mesma, avaliada entre zero e t.** **Substituindo os limites, a posição é a inicial mais a velocidade inicial vezes tau, vezes um menos a exponencial.**
[thoughtful] **Conferindo o caso-limite: para tempos grandes a exponencial some, e o avanço horizontal para numa distância finita, a velocidade inicial vezes tau.** Ela nunca chega a parar de verdade, mas também nunca passa dessa marca.

---

### E6-2 · a gotinha: o peso entra
**Tela:** agora a gotinha cai na vertical (eixo z para baixo), setas: peso m g azul fixo e −b v HEAT que cresce até empatar. Painel v(t) em escala linear, sem quebra de eixo (origem em (−6, −2), v de 0 a 7 cm/s): a curva sai de v₀ = 6,0 cm/s e desce até a reta tracejada v_T = 1,21 cm/s; duas cores: v_T (violeta tracejado, "o que fica") e o transiente (laranja-claro, "o que morre") empilhados. Cartão DADOS: `m = 4,19·10⁻¹² kg · b = 3,39·10⁻⁹ kg/s · v₀ = 0,060 m/s PARA BAIXO · g = 9,8 m/s²`.
**Coluna:**
- E6-2.1 `m dv/dt = m g − b v` [ensina]
- E6-2.2 `dv/dt = 0  ⇒  v_T = m g/b = g τ` [mecânica]
- E6-2.3 `w = v − v_T  ⇒  dw/dt = −w/τ  ⇒  w = (v₀ − v_T) e^(−t/τ)` [mecânica]
- E6-2.4 `v = v_T + (v₀ − v_T) e^(−t/τ)` (ESTACIONÁRIO + TRANSIENTE) [ensina]
- E6-2.5 `z = z₀ + v_T t + (v₀ − v_T) τ (1 − e^(−t/τ))` (moldura) [mecânica]
- E6-2.6 `τ = m/b = 4,19·10⁻¹²/3,39·10⁻⁹ = 1,236·10⁻³ s` [mecânica]
- E6-2.7 `v_T = g τ = 9,8 · 1,236·10⁻³ = 1,21·10⁻² m/s` [mecânica]
- E6-2.8 ✓ `(v₀ − v_T) τ = (0,060 − 0,012) · 1,236·10⁻³ = 5,9·10⁻⁵ m = 0,059 mm` [ensina]

(w é auxiliar, branco; fala "a diferença para a velocidade terminal".)

**Palco:** E6-2.p1 ("ela cai") a gota cai e o gráfico nasce.

**Fala:**
[curious] Agora o peso entra, e a gotinha é de neblina: dez micrômetros de raio, com a massa e a constante de amortecimento no cartão. **Ela é lançada para baixo a seis centímetros por segundo e cai.**
[thoughtful] **A equação ganha a força da gravidade.** **Existe uma velocidade em que o peso empata com o arrasto e a aceleração zera: a velocidade terminal, peso sobre a constante de amortecimento, que é a gravidade vezes tau.**
[thoughtful] **O truque é medir a velocidade a partir dela: a diferença para a velocidade terminal obedece exatamente a equação da parte um, e cai como a mesma exponencial.** **Então a velocidade é a terminal, que fica, mais um pedaço que morre.** Isso é o oscilador forçado na versão mais simples possível: um estacionário mais um transiente. O peso faz o papel de um motor de frequência zero.
[thoughtful] **Integrando como antes, a posição é a velocidade terminal vezes o tempo mais o desvio da largada.** **Com os números, tau dá um vírgula vinte e quatro milissegundo.** **E a velocidade terminal, um vírgula vinte e um centímetro por segundo.** É por isso que a neblina parece parada no ar.
[thoughtful] **Conferindo o que o transiente faz: a gota anda só seis centésimos de milímetro a mais do que andaria se já começasse na terminal.** Em seis milissegundos ela esqueceu completamente como foi lançada.

---
### E7-1 · o cubo no fluido viscoso: onde ele para
**Tela:** teto em y = 3,0 (hachurado fino), eixo z para baixo com a origem no teto (seta e rótulo `z` GEO). Mola vertical do teto até o topo de um cubo de aço (aresta 0,8 u) mergulhado inteiro num recipiente de fluido viscoso (MEL `#C97A2B`, 35 %). Setas no cubo: peso `mg` azul para baixo, empuxo `F_E` azul para cima (mais curto), força da mola azul para cima. Chave GEO `L₀ = 0,5 m` e chave laranja `Δ` na mola. Cartão DADOS: `ARESTA ℓ = 10 cm · ρ_c = 8 g/cm³ · k = 40 N/m · L₀ = 0,5 m · ρ_f = 1,25 g/cm³ · b = 2 N·s/m · 1 cm PARA BAIXO, DO REPOUSO`.
**Coluna:**
- E7-1.1 `m = ρ_c ℓ³ = 8000 · (0,10)³ = 8,0 kg` [mecânica]
- E7-1.2 `m g = 8,0 · 9,8 = 78,4 N` [mecânica]
- E7-1.3 `F_E = ρ_f ℓ³ g = 1250 · (0,10)³ · 9,8 = 12,25 N` [mecânica]
- E7-1.4 `k Δ = m g − F_E  ⇒  Δ = (78,4 − 12,25)/40 = 66,15/40 = 1,654 m` [mecânica]
- E7-1.5 `z_eq = L₀ + Δ = 0,5 + 1,654 = 2,15 m` (moldura) [mecânica]
- E7-1.6 ✓ `CUBO TODO SUBMERSO: EMPUXO CONSTANTE, SÓ MUDA O EQUILÍBRIO` [ensina]

(Na tela, a aresta é `ℓ` cinza GEO; peso escrito `mg` e empuxo `F_E`, ambos azuis, para não colidir com a potência P e a energia E do resto do vídeo; densidades ρ em rosa.)

**Palco:** E7-1.p1 ("o cubo pendurado") as três setas crescem do centro do cubo.

**Fala:**
[curious] Agora a escada sobe de verdade. Um cubo de aço de dez centímetros de aresta, densidade oito gramas por centímetro cúbico, **pendurado no teto por uma mola**, e mergulhado inteiro num fluido viscoso mais denso que a água. O fluido freia com uma constante de amortecimento de dois newtons segundo por metro. O cubo é puxado um centímetro para baixo e solto. O problema quer a posição do topo do cubo, medida a partir do teto, em cada instante.
[thoughtful] Pergunta um da receita, com calma, porque aqui tem força de todo lado. **A massa é a densidade vezes a aresta ao cubo: oito quilos.** **O peso, setenta e oito vírgula quatro newtons.** **O empuxo é o peso do fluido deslocado: doze vírgula vinte e cinco newtons.**
[thoughtful] **No equilíbrio, a mola segura o peso menos o empuxo, e o alongamento dá um vírgula sessenta e cinco metro.** Uma mola macia, que estica bastante. **Somando o comprimento natural, o topo do cubo fica a dois vírgula quinze metros do teto.**
[thoughtful] **E aqui está a ideia que simplifica tudo: com o cubo sempre inteiro dentro do fluido, o empuxo não muda, igual ao peso.** As duas forças constantes só escolhem onde fica o equilíbrio. Elas não mexem na frequência.

---

### E7-2 · o cubo no fluido viscoso: o movimento
**Tela:** o esquema fica. No E7-2.1 as quatro setas do cubo acendem uma a uma junto com os termos da equação (peso, empuxo, mola, atrito, este em HEAT e só com o cubo em movimento); no E7-2.2 a marca de origem de u (tracejado GEO) desce até z_eq e as setas de peso, empuxo e mola de equilíbrio saem juntas, ficando só a parte extra da mola e o atrito; no E7-2.5 o cubo desce 1 cm (exagerado ×10 e avisado `DESLOCAMENTO EXAGERADO ×10`) e oscila apagando. Painel u(t) no canto inferior esquerdo, no lugar do cartão DADOS, que se recolhe (origem em (−6, −1,5), t de 0 a 30 s), com a envoltória ±0,01 e^(−0,125t) tracejada HEAT.
**Coluna:**
- E7-2.1 `m z̈ = m g − F_E − k(z − L₀) − b ż` [ensina]
- E7-2.2 `u = z − z_eq  ⇒  m ü + b u̇ + k u = 0` [mecânica]
- E7-2.3 `γ = b/2m = 2/16 = 0,125 s⁻¹ ;  ω₀² = k/m = 40/8,0 = 5 s⁻²` [mecânica]
- E7-2.4 `ω_d = √(5 − 0,0156) = √4,984 = 2,23 rad/s` [mecânica]
- E7-2.5 `u = e^(−γt)(C₁ cos ω_d t + C₂ sen ω_d t) ;  u(0) = C₁ = 0,01 m` [mecânica]
- E7-2.6 `u̇(0) = −γC₁ + ω_d C₂ = 0  ⇒  C₂ = γC₁/ω_d = 0,056 · 0,01 m` [mecânica]
- E7-2.7 `z = 2,15 + 0,01 e^(−0,125t)[cos 2,23t + 0,056 sen 2,23t]   (m)` (moldura) [ensina]
- E7-2.8 ✓ `Q = mω₀/b = 8,0 · √5/2 = 8,9 ;  METADE DA AMPLITUDE EM ln 2/γ = 5,5 s` [ensina]

**Palco:** E7-2.p1 (junto com E7-2.5) o cubo é solto e o gráfico nasce.

**Fala:**
[thoughtful] **A segunda lei com todas as forças: peso, menos empuxo, menos a mola, menos o atrito do fluido.** **Medindo a posição a partir do equilíbrio, as forças constantes cancelam com a mola esticada, e sobra a equação do oscilador amortecido livre, sem nada no segundo membro.**
[thoughtful] Pergunta dois: comparar as taxas. **A taxa de amortecimento é dois sobre dezesseis, zero vírgula cento e vinte e cinco por segundo, e a frequência natural ao quadrado é cinco.** **A frequência amortecida quase não sai da raiz de cinco: dois vírgula vinte e três radianos por segundo.**
[thoughtful] **Solução subcrítica, e a posição inicial dá a constante do cosseno: um centímetro.** **Soltando do repouso, a derivada no instante zero tem que ser zero, e a constante do seno fica a taxa de amortecimento sobre a frequência amortecida, vezes um centímetro.**
[thoughtful] **Montando tudo: o novo equilíbrio, mais o centímetro inicial apagando devagar na exponencial, vezes o cosseno com um termo pequeno de seno, menos de seis por cento, só para garantir que ele largou parado.** É a resposta fechada, letra por letra.
[thoughtful] **Conferindo com a receita: o fator de qualidade é quase nove, e a amplitude cai à metade em cinco segundos e meio.** O cubo dá umas duas idas e voltas nesse tempo. Um fluido desse, mesmo viscoso, ainda deixa o cubo balançar bastante.

---

### E8-1 · atrito seco: o primeiro meio período
**Tela:** parede à esquerda, mola horizontal, bloco de 1 kg num piso hachurado (atrito); setas: mola azul e atrito HEAT de módulo fixo (seta de comprimento constante que troca de lado quando a velocidade troca). Painel x(t) acima (origem em (−6, 1,0), t até 1,6 s, x de −0,25 a 0,25 m com 6 u/m). Uma linha tracejada GEO em x = +d marcando o centro do primeiro meio período. Cartão DADOS: `m = 1 kg · k = 100 N/m · μ = 0,25 (ESTÁTICO E CINÉTICO) · x₀ = 24,5 cm · DO REPOUSO`.
**Coluna:**
- E8-1.1 `f = μ m g = 0,25 · 1 · 9,8 = 2,45 N` (sempre contra a velocidade) [mecânica]
- E8-1.2 `INDO PARA A ESQUERDA:  m ẍ = −k x + f = −k(x − d) ,  d = f/k` [ensina]
- E8-1.3 `d = 2,45/100 = 0,0245 m = 2,45 cm` [mecânica]
- E8-1.4 `MHS EM TORNO DE x = +d ,  ω₀ = √(k/m) = √100 = 10 rad/s` [ensina]
- E8-1.5 `AMPLITUDE: 24,5 − 2,45 = 22,05 cm  →  PARA EM 2,45 − 22,05 = −19,6 cm` [mecânica]
- E8-1.6 `EM MEIO PERÍODO: π/ω₀ = 0,314 s` [mecânica]
- E8-1.7 ✓ `PERDEU 2d = 4,9 cm EM MEIO PERÍODO` [ensina]

**Palco:** E8-1.p1 ("solta") o bloco anda o primeiro meio período e para em −19,6 cm; o gráfico nasce até 0,314 s.

**Fala:**
[curious] Exercício oito, e é o freio que ficou de fora do modelo: o atrito seco. Um bloco de um quilo numa mola, sobre um piso com coeficiente de atrito zero vírgula vinte e cinco, puxado vinte e quatro e meio centímetros e **solto do repouso.** O enunciado pede para descrever o movimento, e avisa: como o atrito troca de sentido junto com a velocidade, cada meio período tem que ser tratado separado.
[thoughtful] **O atrito cinético tem módulo fixo: o coeficiente de atrito vezes a massa vezes a gravidade, dois vírgula quarenta e cinco newtons, sempre contra a velocidade.** Não depende de quão rápido o bloco anda, e por isso a equação não é a do módulo.
[thoughtful] **Enquanto o bloco vai para a esquerda, o atrito aponta para a direita, e a equação fica menos a constante da mola vezes a distância até um centro deslocado: o deslocamento do centro é o atrito sobre a constante da mola.** **Esse deslocamento do centro vale dois vírgula quarenta e cinco centímetros.** **Isso é um movimento harmônico simples perfeito, só que em torno de um centro deslocado, com a frequência natural de dez radianos por segundo.** O atrito constante faz o mesmo papel do peso numa mola vertical: só muda o centro.
[thoughtful] **Saindo de vinte e quatro e meio, a distância até o centro é vinte e dois e pouco, e o bloco para do outro lado, à mesma distância: menos dezenove vírgula seis.** **Isso leva meio período: zero vírgula trinta e um segundo.**
[thoughtful] **Conferindo o que aconteceu: o bloco perdeu quatro vírgula nove centímetros de amplitude, duas vezes o deslocamento do centro, em meio período.**

---

### E8-2 · atrito seco: a escada até parar
**Tela:** o gráfico completa os cinco meios períodos; envoltória em duas retas tracejadas HEAT (`−4,9 cm POR MEIO PERÍODO`); a linha tracejada do centro alterna entre +d e −d. No E8-2.6 aparece por cima, em laranja-claro, a curva do amortecimento viscoso com a mesma perda no primeiro meio período, com a envoltória exponencial, para comparar (`RETA` × `EXPONENCIAL`).
**Coluna:**
- E8-2.1 `VOLTANDO: CENTRO EM −d ;  CADA MEIO PERÍODO TIRA 4,9 cm` [ensina]
- E8-2.2 `24,5 → 19,6 → 14,7 → 9,8 → 4,9 → 0   (EXTREMOS, LADOS ALTERNADOS)` [mecânica]
- E8-2.3 `EM 4,9 cm:  k x = 100 · 0,049 = 4,9 N > 2,45 N  →  AINDA ANDA` [mecânica]
- E8-2.4 `EM 0:  k x = 0 ≤ μ m g  →  PARA DE VEZ` [mecânica]
- E8-2.5 `t = 5 · π/ω₀ = 5 · 0,314 = 1,57 s` (moldura) [mecânica]
- E8-2.6 ⚠ `SECO: CAI EM LINHA RETA E PARA ;  VISCOSO: CAI EM EXPONENCIAL E NUNCA PARA` [ensina]
- E8-2.7 ✓ `24,5 = 5 · 4,9 : O ÚLTIMO MEIO PERÍODO TERMINA EXATAMENTE NO CENTRO` [ensina]

**Palco:** E8-2.p1 (junto com E8-2.2) o bloco completa os meios períodos e para em 0.

**Fala:**
[thoughtful] **Na volta, o atrito troca de lado, e o centro passa para o outro lado: de novo um movimento harmônico simples, de novo perdendo quatro vírgula nove centímetros.** **E assim por diante: vinte e quatro e meio, dezenove vírgula seis, catorze vírgula sete, nove vírgula oito, quatro vírgula nove, zero.**
[thoughtful] Mas em cada parada tem que conferir se o bloco sai do lugar. **Parado em quatro vírgula nove centímetros, a mola puxa com quatro vírgula nove newtons, mais que o atrito estático aguenta: ele anda.** **No zero, a mola não puxa nada, e o bloco fica lá de vez.** **Cinco meios períodos: um vírgula cinquenta e sete segundo.**
[excited] **E aqui está a diferença de natureza entre os dois freios: o atrito seco tira sempre a mesma quantidade, e a amplitude cai em linha reta até parar num tempo finito; o atrito viscoso tira sempre a mesma fração, e a amplitude cai em exponencial, sem nunca chegar a zero.** É por isso que o atrito seco não tem fator de qualidade: não existe uma fração fixa por volta.
[thoughtful] **Conferindo os números do enunciado: vinte e quatro e meio é exatamente cinco vezes quatro vírgula nove, por isso o bloco termina bem no centro.** Com outro número, ele pararia antes, em algum ponto onde a mola não vence mais o atrito estático.

---

### E9-1 · a mão que sacode a mola
**Tela:** mão estilizada (contorno GEO simples) segurando a ponta A de uma mola vertical; massa de 0,5 kg pendurada na ponta B. Eixo z para baixo, origem no equilíbrio da massa. A mão sobe e desce `z_A = A sen ωt` (seta laranja-claro na mão; z_A medido no mesmo eixo, para baixo). Painel com duas curvas nascendo com o tempo: z_A (laranja-claro, fina) e z (laranja cheio). Cartão DADOS: `k = 80 N/m · m = 0,5 kg · A = 5 cm · PERÍODO 1 s · PARTE DO EQUILÍBRIO EM REPOUSO · SEM ATRITO`.
**Coluna:**
- E9-1.1 `z_A = A sen ωt ,  ω = 2π/(1 s) = 6,28 rad/s` [mecânica]
- E9-1.2 `m z̈ = −k(z − z_A)  ⇒  z̈ + ω₀² z = ω₀² A sen ωt ,  ω₀² = k/m = 160 s⁻²` [ensina]
- E9-1.3 `z_p = a sen ωt  ⇒  −ω² a + ω₀² a = ω₀² A` [mecânica]
- E9-1.4 `a = ω₀² A/(ω₀² − ω²) = 160 · 0,05/(160 − 39,5) = 8/120,5 = 0,0664 m` [mecânica]
- E9-1.5 `z = a sen ωt + C sen ω₀t + D cos ω₀t ;  z(0) = D = 0` [mecânica]
- E9-1.6 `ż(0) = aω + Cω₀ = 0  ⇒  C = −a ω/ω₀ = −0,497 a` [mecânica]
- E9-1.7 `z = 0,0664[sen 6,28t − 0,497 sen 12,6t]   (m)` (moldura) [ensina]

**Palco:** E9-1.p1 ("a pessoa começa a sacudir") a mão começa a subir e descer e as curvas nascem.

**Fala:**
[curious] Exercício nove. Uma pessoa segura a ponta de cima de uma mola de oitenta newtons por metro, com meio quilo pendurado embaixo, tudo parado. **No instante zero, a pessoa começa a sacudir a ponta**, cinco centímetros para cima e para baixo, uma vez por segundo. Onde está a massa em cada instante, e com que força a mola puxa a mão?
[thoughtful] **O movimento da mão é um seno com ômega de dois pi por segundo.** **A mola só sente a diferença entre as duas pontas, então a força na massa é menos a constante da mola vezes a posição da massa menos a posição da mão.** O peso cancela com a mola esticada, como sempre. Isso é um oscilador forçado sem atrito, e a força chega pela mola: é a força máxima igual à constante da mola vezes o curso da mão.
[thoughtful] **Para o estacionário, chutar um seno no ritmo da mão e substituir.** **A amplitude dá ômega zero ao quadrado vezes cinco centímetros sobre a diferença dos quadrados: seis vírgula seis centímetros.** Mais que a mão, e no mesmo sentido, porque a mão está abaixo da frequência natural.
[thoughtful] Só que a massa parte do repouso, e o estacionário sozinho não começa parado. **Então entra a solução livre, com cosseno e seno no ritmo próprio, e a posição inicial zero mata o cosseno.** **A velocidade inicial zero diz quanto de seno no ritmo próprio entra: menos a amplitude vezes a razão das frequências.**
[thoughtful, emphatic] **E o resultado: seis vírgula seis centímetros vezes o seno no ritmo da mão, menos metade disso no ritmo próprio.** Dois movimentos somados, e sem atrito nenhum o segundo nunca vai embora.

---

### E9-2 · a força na mão, e o que o atrito faria
**Tela:** o esquema fica; seta azul `F` saindo da mão para baixo, pulsando com F(t). Painel F(t) (origem em (−6, −2), linha de base tracejada em `mg = 4,9 N`).
**Coluna:**
- E9-2.1 `F = (TRAÇÃO NA PONTA A) = m g + k(z − z_A)` [ensina]
- E9-2.2 `z − z_A = (a − A) sen ωt − a(ω/ω₀) sen ω₀t` [mecânica]
- E9-2.3 `F = 4,9 + 80 · 0,0164 sen 6,28t − 80 · 0,0664 · 0,497 sen 12,6t` [mecânica]
- E9-2.4 `F = 4,9 + 1,31 sen 6,28t − 2,64 sen 12,6t   (N)` (moldura) [mecânica]
- E9-2.5 `COM ATRITO: O TERMO EM ω₀ MORRE COMO e^(−γt)` [ensina]
- E9-2.6 `FICA z = 0,0664 sen 6,28t : EM FASE COM A MÃO (ω < ω₀)` [ensina]
- E9-2.7 ✓ `ω → 0 :  a → A  (O BLOCO COPIA A MÃO)` [ensina]

**Palco:** E9-2.p1 (junto com E9-2.1) a seta F pulsa e o gráfico nasce.

**Fala:**
[thoughtful] **A força na mão é a tração na ponta de cima: o peso da massa mais a constante da mola vezes o quanto a mola está esticada além do equilíbrio.** **E o esticão é a posição da massa menos a da mão.**
[thoughtful] **Substituindo os dois senos, com a constante da mola multiplicando cada amplitude,** **quatro vírgula nove newtons de base, mais um vírgula três no ritmo da mão, menos dois vírgula seis no ritmo próprio.** Curioso: a parte que puxa a mão no ritmo próprio da mola é maior que a parte no ritmo da própria mão.
[thoughtful] Esse é o problema ideal, sem atrito. **Na vida real tem sempre um pouquinho de atrito, e o termo no ritmo próprio morre como uma exponencial: é o transiente.** **Depois de um tempo sobra só o estacionário: seis vírgula seis centímetros, em fase com a mão.**
[thoughtful] **Conferindo um caso-limite: se a mão for bem devagar, a amplitude tende ao próprio curso da mão.** A massa simplesmente copia a mão, e a mola nem percebe que tem alguém sacudindo.

---

### E10-1 · o empurrão que se apaga
**Tela:** bancada sem atrito (bloco e mola, sem amortecedor); seta azul F no bloco, com comprimento que cai como e^(−βt). Painel F(t) pequeno em cima (azul, exponencial nascendo) e painel x(t) embaixo (laranja), ambos com origem em cruzamento inteiro. Cartão DADOS: `SEM ATRITO · m, ω₀ · F = F₀ e^(−βt) · PARTE DO REPOUSO NO EQUILÍBRIO`.
**Coluna:**
- E10-1.1 `m ẍ + k x = F₀ e^(−βt) ;  x(0) = 0 ,  ẋ(0) = 0` [ensina]
- E10-1.2 `x_p = C e^(−βt)  ⇒  m β² C + k C = F₀` [mecânica]
- E10-1.3 `C = F₀/(mβ² + k) = F₀/(m(β² + ω₀²))` [mecânica]
- E10-1.4 `x = C e^(−βt) + D₁ cos ω₀t + D₂ sen ω₀t` [mecânica]
- E10-1.5 `x(0) = C + D₁ = 0  ⇒  D₁ = −C` [mecânica]
- E10-1.6 `ẋ(0) = −βC + ω₀ D₂ = 0  ⇒  D₂ = βC/ω₀` [mecânica]
- E10-1.7 `x = F₀/(m(ω₀² + β²)) · [e^(−βt) − cos ω₀t + (β/ω₀) sen ω₀t]` (moldura) [ensina]

**Palco:** E10-1.p1 ("o empurrão começa") a seta F aparece cheia e começa a encolher; os gráficos nascem.

**Fala:**
[curious] Exercício dez, e agora a força não é um seno. Um oscilador sem atrito, parado no equilíbrio, e **um empurrão começa** com a força máxima e vai se apagando como uma exponencial, com uma taxa beta. Pensa numa rajada de vento que bate de uma vez numa placa presa a uma mola e vai acalmando.
[thoughtful] **A equação tem o empurrão no segundo membro, e as duas condições iniciais são zero.** O enunciado dá a dica: procurar uma solução particular que se comporte como a força. **Chutar uma constante vezes a mesma exponencial: a segunda derivada traz beta ao quadrado, e a equação vira uma conta de uma constante só.** **Essa constante é a força máxima sobre a massa vezes beta ao quadrado mais ômega zero ao quadrado.**
[thoughtful] **A solução geral soma a parte livre, com cosseno e seno no ritmo próprio.** **Posição inicial zero: a constante do cosseno é menos a da exponencial.** **Velocidade inicial zero: a constante do seno é beta sobre ômega zero vezes a da exponencial.**
[thoughtful] **E fica a resposta: a força máxima sobre a massa vezes a soma dos quadrados, multiplicando a exponencial menos o cosseno mais beta sobre ômega zero do seno.** Agora vem a parte boa, que é ler essa fórmula.

---

### E10-2 · o que sobra depois do empurrão
**Tela:** o painel x(t) continua nascendo para tempos longos já no E10-2.1 (a parte e^(−βt) do painel de cima se apaga ao mesmo tempo); no E10-2.2 a chave laranja da amplitude que sobra cresce sobre a senoide. Três mini-painéis lado a lado embaixo, cada um com a força (azul) e a resposta (laranja): `β → 0` (degrau, x de 0 a 2F₀/k), `β = ω₀`, `β → ∞` (pancada).
**Coluna:**
- E10-2.1 `t → ∞ :  e^(−βt) → 0 ,  SOBRA C[−cos ω₀t + (β/ω₀) sen ω₀t]` [mecânica]
- E10-2.2 `AMPLITUDE QUE SOBRA: C √(1 + β²/ω₀²) = F₀/(m ω₀ √(ω₀² + β²))` [mecânica]
- E10-2.3 `β → 0 :  x = (F₀/k)(1 − cos ω₀t) ,  VAI ATÉ 2F₀/k` [ensina]
- E10-2.4 `β → ∞ COM F₀/β = J :  x = (J/mω₀) sen ω₀t` [ensina]
- E10-2.5 `β = ω₀ :  SOBRA F₀/(√2 k) = 71 % DE F₀/k` [mecânica]
- E10-2.6 ✓ `SEM ATRITO, O QUE SOBRA NUNCA MORRE: É UM TRANSIENTE SEM FREIO` [ensina]

**Palco:** E10-2.p1 (junto com E10-2.3, um mini-painel por linha até a E10-2.5) os três mini-painéis nascem um por vez.

**Fala:**
[thoughtful] **Depois de um tempo, a exponencial da força some, e o que sobra é a combinação de cosseno e seno no ritmo próprio.** **A amplitude dessa sobra é a constante vezes a raiz de um mais beta sobre ômega zero ao quadrado, que simplifica para a força máxima sobre a massa vezes ômega zero vezes a raiz da soma dos quadrados.** Essa fórmula conta uma história, e a gente lê nos casos-limite.
[thoughtful] **Beta indo a zero: a força nunca desliga, vira um degrau.** A resposta é a deformação estática vezes um menos o cosseno, e o bloco chega ao dobro da deformação estática. Quem já pendurou um peso de uma vez numa mola viu isso: ela passa do ponto e volta.
[thoughtful] **Beta indo ao infinito, com a força máxima crescendo junto para o impulso ficar fixo: é uma pancada.** E sobra o impulso sobre massa vezes ômega zero, vezes o seno: exatamente o bloco que leva um tranco no equilíbrio.
[thoughtful] **E no meio do caminho, com a força apagando no mesmo ritmo do oscilador, sobra setenta e um por cento da deformação estática.** A regra é: quanto mais devagar a força some comparada com o período, mais suave é a transição e mais o resultado lembra o degrau.
[thoughtful] **Conferindo o sentido físico: sem atrito, essa oscilação que sobra nunca vai embora.** É um transiente sem ninguém para apagar. Com um amortecedor, ela morreria como e elevado a menos gama t, e o bloco voltaria a repousar no equilíbrio.

---

### E11-1 · quem paga a conta: só a parte em quadratura
**Tela:** painel x(t) do estacionário decomposto: C cos ωt (laranja-claro, em fase com F) e S sen ωt (laranja-escuro, um quarto de volta atrasado), a soma em laranja cheio; acima, F(t) azul fino. Ao lado, painel P(t) = F ẋ ciano: a parte de C oscila em torno de zero; a de S fica sempre positiva, com a média marcada em tracejado ciano. Cartão DADOS (no E11-1.8): `m = 0,20 kg · k = 80 N/m · b = 0,40 kg/s · F₀ = 0,50 N`.
**Coluna:**
- E11-1.1 `x = C cos ωt + S sen ωt ,   F = F₀ cos ωt` [ensina]
- E11-1.2 `P = F ẋ = F₀ cos ωt · (−Cω sen ωt + Sω cos ωt)` [mecânica]
- E11-1.3 `P = −Cω F₀ sen ωt cos ωt + Sω F₀ cos² ωt` [mecânica]
- E11-1.4 `⟨sen ωt cos ωt⟩ = 0 ,   ⟨cos² ωt⟩ = ½` [ensina]
- E11-1.5 `⟨P⟩ = ½ ω F₀ S` (moldura) [mecânica]
- E11-1.6 `S = A sen δ = A · bωA/F₀ = bωA²/F₀` [ensina]
- E11-1.7 `⟨P⟩ = ½ ω F₀ · bωA²/F₀ = ½ b ω² A² = ⟨b v²⟩` [mecânica]
- E11-1.8 ✓ `ω₀ = 20 rad/s : ⟨P⟩ = F₀²/2b = 0,50²/(2 · 0,40) = 0,31 W ;  ω = 40 rad/s : 1,4 mW` [mecânica]

(sen δ = bωA/F₀ vem do triângulo dos ponteiros: o cateto do atrito, bωA, sobre a hipotenusa F₀; mini-triângulo no canto do painel, ✓ já conhecido.)

**Palco:** E11-1.p1 (junto com E11-1.1) as duas componentes se separam da soma (TransformFromCopy); E11-1.p2 ("a potência é força vezes velocidade") o painel P(t) nasce.

**Fala:**
[curious] Exercício onze, e agora a pergunta é de energia: no regime estacionário, quem paga a conta? **Toda resposta estacionária pode ser escrita como um pedaço em cosseno, em fase com a força, mais um pedaço em seno, um quarto de volta atrasado: a componente em quadratura.** O problema pede para mostrar que só essa segunda parte recebe energia em média.
[thoughtful] **A potência é força vezes velocidade:** **derivando, o cosseno vira menos seno e o seno vira cosseno.** **Distribuindo, aparece um termo com seno vezes cosseno e outro com cosseno ao quadrado.**
[thoughtful] **Em uma volta inteira, seno vezes cosseno tem média zero, e cosseno ao quadrado tem média meio.** **Então a potência média é meio vezes ômega vezes a força máxima vezes a componente em quadratura.** A parte em fase com a força recebe energia meia volta e devolve na outra meia: é só um empréstimo.
[thoughtful, emphatic] E quanto vale essa componente? **Ela é a amplitude vezes o seno do atraso, e o triângulo dos ponteiros diz que esse seno é o lado do atrito sobre a força máxima.** **Substituindo, a potência média vira meio vezes a constante de amortecimento vezes ômega ao quadrado vezes a amplitude ao quadrado: exatamente a média do que o amortecedor queima.** O motor paga o atrito e mais nada.
[thoughtful] **Conferindo com os números do cartão: no ritmo próprio, vinte radianos por segundo, a potência média é zero vírgula trinta e um watt; no dobro da frequência, um vírgula quatro miliwatt, mais de duzentas vezes menos.** Já dá para sentir a resposta da pergunta do módulo chegando.

---

### E11-2 · o fator de qualidade fora do ritmo
**Tela:** os mesmos números. E11-2.1: ao lado do painel x(t) do E11-1, uma barra branca ⟨E⟩ que se divide em ⟨K⟩ ciano e ⟨U⟩ magenta, as duas iguais a ¼(·)A²; E11-2.2: um retângulo HEAT sob o painel P(t) marca a área de uma volta (a perda por ciclo); E11-2.3: barra e área viajam para a fração; E11-2.4: os painéis saem e nasce o painel Q(ω) à esquerda (origem em (−6, −2), ω de 0 a 60 rad/s, Q de 0 a 30), curva branca em U; E11-2.5 marca o mínimo `Q = 10` em ω₀ = 20; E11-2.6 marca `12,5` em ω = 40.
**Coluna:**
- E11-2.1 `⟨E⟩ = ⟨½ m ẋ²⟩ + ⟨½ k x²⟩ = ¼ m ω² A² + ¼ k A² = ¼ m(ω² + ω₀²) A²` [mecânica]
- E11-2.2 `PERDA POR CICLO = ⟨P⟩ · T = ½ b ω² A² · 2π/ω = π b ω A²` [mecânica]
- E11-2.3 `Q(ω) = 2π⟨E⟩/(PERDA POR CICLO) = 2π · ¼ m(ω² + ω₀²) A²/(π b ω A²)` [mecânica]
- E11-2.4 `Q(ω) = m(ω² + ω₀²)/(2bω)` (moldura) [mecânica]
- E11-2.5 `ω = ω₀ :  Q = m · 2ω₀²/(2bω₀) = mω₀/b` [mecânica]
- E11-2.6 `ω = 40 rad/s :  Q = 0,20 · (1600 + 400)/(2 · 0,40 · 40) = 400/32 = 12,5` [mecânica]
- E11-2.7 ✓ `Q(ω) = ½(ω/ω₀ + ω₀/ω) · mω₀/b ≥ mω₀/b , IGUAL SÓ EM ω₀` [ensina]

**Palco:** E11-2.p1 (junto com E11-2.4) a curva Q(ω) nasce.

**Fala:**
[curious] O fator de qualidade foi definido com o oscilador no ritmo próprio. E se ele estiver sendo forçado fora do ritmo? A mesma definição ainda faz sentido: duas pi vezes a energia guardada sobre a energia perdida em uma volta.
[thoughtful] **A energia guardada média é a cinética média mais a potencial média, cada uma com o fator um quarto, e soma em um quarto da massa vezes ômega ao quadrado mais ômega zero ao quadrado, vezes a amplitude ao quadrado.** **A perda em uma volta é a potência média vezes o período, e o ômega corta com o dois pi: pi vezes a constante de amortecimento vezes ômega vezes a amplitude ao quadrado.**
[thoughtful] **Dividindo uma pela outra, a amplitude ao quadrado corta, o pi corta,** **e sobra a massa vezes a soma dos quadrados das frequências sobre duas vezes a constante de amortecimento vezes ômega.**
[thoughtful] **No ritmo próprio, a soma dos quadrados vira duas vezes ômega zero ao quadrado, e volta a definição de sempre.** **No dobro da frequência, doze e meio.**
[thoughtful] **Conferindo: essa expressão é a média entre ômega sobre ômega zero e ômega zero sobre ômega, vezes o fator de sempre, e essa média nunca é menor que um.** Então o fator de qualidade do forçado é mínimo justo na ressonância, onde a fração da energia perdida por volta é a maior possível. Fora do ritmo o oscilador guarda energia e quase não perde, mas também quase não recebe.

---

### E12-1 · o diapasão: o desafio
**Tela:** um diapasão em 2D simples (aço claro) com a etiqueta `440 Hz · Q = 1.000`; painel E(t) (origem em (−6, −2), t de 0 a 6 s): envoltória da energia branca nascendo, com a marca `37 %` em τ_E; ao lado, uma barra vertical de decibéis (`0 dB` no topo, `−4,3 dB` em τ_E, `−60 dB` em 5,0 s) com um cursor que desce junto com o tempo.
**Coluna:**
- E12-1.1 `f₀ = 440 Hz  ⇒  ω₀ = 2π · 440 = 2.765 rad/s` [mecânica]
- E12-1.2 `E = E₀ e^(−t/τ_E) ,   τ_E = m/b = Q/ω₀` [ensina]
- E12-1.3 `τ_E = 1000/2.765 = 0,362 s` (moldura) [mecânica]
- E12-1.4 `IDAS E VOLTAS: f₀ τ_E = 440 · 0,362 = 159` (moldura) [mecânica]
- E12-1.5 `60 dB:  e^(−t/τ_E) = 10⁻⁶  ⇒  t = τ_E ln 10⁶ = 0,362 · 13,8 = 5,0 s` [mecânica]
- E12-1.6 ✓ `OUTRO CAMINHO: Q/2π = 1000/6,28 = 159` [ensina]

**Palco:** E12-1.p1 ("bate no diapasão") o diapasão vibra e a envoltória nasce.

**Fala:**
[curious] Último exercício, e ele começa com aquele desafio. **Um diapasão de quatrocentos e quarenta hertz, fator de qualidade mil. Bate nele.** Quantas idas e voltas até a energia cair a trinta e sete por cento, e quanto tempo isso dura?
[thoughtful] **A frequência angular é dois pi vezes quatrocentos e quarenta: quase dois mil e oitocentos radianos por segundo.** **A energia de um oscilador livre cai como uma exponencial com tempo característico massa sobre constante de amortecimento, e, pela definição do fator de qualidade, isso é o fator de qualidade sobre a frequência natural.**
[thoughtful] **Mil sobre dois mil setecentos e sessenta e cinco: zero vírgula trinta e seis segundo.** **Nesse tempo, quantas idas e voltas? A frequência vezes o tempo: cento e cinquenta e nove.**
[curious] E quanto tempo a gente ainda ouve? **Uma queda de sessenta decibéis é a energia caindo um milhão de vezes, e isso leva o tempo característico vezes o logaritmo de um milhão: cinco segundos.** É mais ou menos o que um diapasão de verdade soa na mão.
[thoughtful] **Conferindo por outro caminho: o fator de qualidade sobre dois pi dá os mesmos cento e cinquenta e nove.** É a mesma receita do primeiro exercício, que dava sete e pouco para o fator de quarenta e sete.

---

### E12-2 · o diapasão: por que o segundo só canta se for igualzinho
**Tela:** volta a cena do H1 (dois diapasões nas caixas). À esquerda, painel A/A(f₀) contra f (origem em (−6, −2), f de 438 a 442 Hz, 1,2 u por Hz): pico estreito branco-laranja centrado em 440 com a chave violeta `Δf = 0,44 Hz` na altura 1/√2; marcadores `440` (1,00) e `439` (0,21). Em pontilhado laranja-claro, por cima, a curva de um oscilador com Q = 10 (praticamente plana nessa janela).
**Coluna:**
- E12-2.1 `Δf = f₀/Q = 440/1000 = 0,44 Hz` [mecânica]
- E12-2.2 `Δω · τ_E = (ω₀/Q) · (Q/ω₀) = 1` [ensina]
- E12-2.3 `A/A(f₀) = (1/Q)/√((1 − u²)² + (u/Q)²) ,   u = f/f₀` [ensina]
- E12-2.4 `439 Hz:  u = 0,99773 ;  1 − u² = 0,00454 ;  (u/Q)² = 0,00000100` [mecânica]
- E12-2.5 `A/A(f₀) = 0,001/√(0,00454² + 0,00000100) = 0,001/0,00465 = 0,215 = 21,5 %` (moldura) [mecânica]
- E12-2.6 `ENERGIA: 0,215² = 0,046  →  MENOS DE 5 %` [mecânica]
- E12-2.7 ⚠ `Q = 10 :  O MESMO 1 Hz DÁ 100,1 % (O PICO DE A FICA UM POUCO ABAIXO DE f₀)` [ensina]
- E12-2.8 ✓ `PERTO DO PICO: 1/√(1 + (2(f − f₀)/Δf)²) = 1/√(1 + (2 · 1/0,44)²) = 1/√(1 + 4,55²) = 0,215` [mecânica]

(No E12-2.5 o denominador é escrito com os dois termos substituídos antes da raiz: `√(0,0000206 + 0,0000010) = √0,0000216 = 0,00465`, em sublinha.)

**Palco:** E12-2.p1 (junto com E12-2.1) o pico nasce; E12-2.p2 ("um quarto de por cento de diferença") volta o H1: bate no primeiro e o segundo, com clipe, mal responde, agora com a leitura `21,5 %` ao lado.

**Fala:**
[thoughtful, emphatic] Agora a pergunta do começo. **A largura do pico desse diapasão é a frequência dividida pelo fator de qualidade: zero vírgula quarenta e quatro hertz, menos de meio hertz.** **E repara que a largura vezes o tempo característico dá um, sempre:** quem demora a parar é exigente com o ritmo, porque as duas coisas são o mesmo número.
[thoughtful] **Para medir o efeito do clipe, a amplitude comparada com a do ritmo exato, escrita com o fator de qualidade e com a razão entre a frequência que chega e a do diapasão.** **Com quatrocentos e trinta e nove hertz, essa razão fica um pouco abaixo de um, um menos ela ao quadrado vale quatro milésimos e meio, e o termo do atrito é minúsculo.** **A conta dá vinte e um e meio por cento da amplitude.**
[excited] **E a energia, que vai com o quadrado, cai para menos de cinco por cento.** **Um quarto de por cento de diferença na frequência e o segundo diapasão praticamente não ouve o primeiro.**
[thoughtful] **Para comparar, um oscilador com fator de qualidade dez nem percebe esse um hertz: a resposta fica igual, até um fio acima, porque o pico dele fica um pouco abaixo da frequência natural.** É isso que o diapasão tem de especial: ele guarda tanta energia por volta, e perde tão pouco, que só aceita um ritmo.
[calm, satisfied] **E conferindo pela forma aproximada perto do pico, que mede o desvio em meias larguras: um hertz são quatro meias larguras e meia, e dá os mesmos vinte e um e meio por cento.** Respondida a pergunta do módulo: um oscilador forçado responde muito mais perto de uma frequência só porque a janela dele tem a largura da frequência dividida pelo fator de qualidade, e com fator de qualidade mil essa janela é de menos de meio hertz.

---

### S1 · a receita, de volta
**Tela:** o cartão da receita do H2 volta (mesmo layout); ao lado de cada pergunta, as etiquetas dos exercícios em que ela foi decisiva acendem: ① `RATO · Q = 10 · CUBO · ATRITO SECO · MÃO`; ② `OITO CICLOS · RATO · TRÊS VEZES O ATRITO · TRANCO CRÍTICO · CUBO`; ③ `GOTINHA · MÃO · EMPURRÃO`; ④ `OITO CICLOS · Q = 10 · QUEM PAGA A CONTA · DIAPASÕES`. Por fim, no centro, `Δf = f₀/Q` em moldura turquesa.
**Coluna:** S.1 a S.4 (as etiquetas de cada pergunta) e S.5 (`Δf = f₀/Q`).

**Fala:**
[thoughtful] Então, olhando para trás. **Escrever a equação e dizer quem é cada termo resolveu o rato, o fator de qualidade dez, o cubo com o empuxo, o atrito seco que nem é do modelo, e a mão que sacode a mola.** **Comparar as taxas, e o fator de qualidade, decidiu se oscilava, quanto a frequência caía, quanto tempo durava e quanto o pico subia quando o atrito mudava.** **Separar o que morre do que fica explicou a gotinha, a mão e o empurrão que se apaga.** **E a energia conferiu tudo: abriu o primeiro exercício e o do fator de qualidade dez, e no fim mostrou que o motor só paga o atrito.**
[calm, satisfied] **E a pergunta do módulo tem uma resposta de uma linha: a janela de um oscilador forçado tem a largura da frequência dividida pelo fator de qualidade.** Fora dela, a força passa metade do tempo contra a velocidade e quase não entrega energia.

---

### S2 · CTA e prévia do próximo módulo
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): dois pêndulos iguais lado a lado ligados por uma mola fraca no meio das hastes (camada ortográfica). O da esquerda começa balançando e o da direita parado; aos poucos o da esquerda para e o da direita assume o balanço. Pergunta `E SE DOIS OSCILADORES ESTIVEREM LIGADOS?` (y = 2,6) e cartão `VAMOS VER NO MÓDULO DE OSCILADORES ACOPLADOS` (y = −2,6). A prévia nunca se sobrepõe à logo.
**Coluna:** S2.1 (a pergunta) e S2.2 (o cartão).

**Fala:**
[happy] Se agora você entende por que o segundo diapasão só canta se for igualzinho, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que vive dizendo que ressonância é só "quando a frequência bate".
[curious] E olha esses dois pêndulos presos por uma mola fraquinha. **Um começa balançando, o outro parado, e, devagarinho, a energia passa de um para o outro.** **E se dois osciladores estiverem ligados? Isso a gente vai ver no módulo de osciladores acoplados.**
[happy] Até a próxima!

---
## (c) Matemática linha a linha

Tudo conferido em `verificacao/verifica_22e1.py` → `saida.txt` (**115/115 OK**: simbólico no sympy, numérico, e três integrações numéricas da equação completa: cubo, atrito seco e mão). Abaixo, a escada de cada exercício com os degraus que a tela mostra (as linhas da coluna do item (b) são estas mesmas, na mesma ordem) e as hipóteses. g = 9,8 m/s².

**Seleção e progressão** (estrelas só aqui, nunca na tela nem na fala):

| # | Exercício | Fonte | Tópicos do módulo (numeração do pedido) | Por que entra | Dif. |
|---|---|---|---|---|---|
| E1 | Oito ciclos | Sears 13.59 (+ γ, b e Q, extensão nossa) | 1 amortecimento, 8 energia, 6 Q | aquecimento: energia nos picos; depois o freio medido com régua e relógio | ★ |
| E2 | O rato | Sears 13.61 | 2 regimes | aquecimento: comparar taxas; com Q ≈ 1 a frequência cai de verdade | ★ |
| E3 | Três vezes o atrito | Sears 13.63 + Teste 13.8 + Q13.19 | 4 ressonância, 5 amplitude, 7 largura, 6 Q | A ∝ 1/b no pico, Δω ∝ b, altura × largura constante; longe do pico o atrito não manda | ★★ |
| E4 | Q = 10 | Moysés P.2 | 8 energia, 6 Q, 1 amortecimento | tirar b/m de uma frase de energia e ω₀ do Q; a massa não faz falta | ★★ |
| E5 | O tranco crítico | Moysés P.4 | 2 regimes (crítico) | máximo por derivada, v₀ = 3,68e; a parte (b) com o máximo que adianta | ★★ |
| E6 | A gotinha | Moysés P.5 + P.6 (números de neblina, nossos) | 1 amortecimento, 9 transiente e estacionário | o freio sem mola; velocidade terminal = estacionário de frequência zero | ★★ |
| E7 | O cubo no fluido | Moysés P.9 | 1, 2, 6 | peso, empuxo, mola e atrito juntos; só o equilíbrio muda; resposta do livro letra por letra | ★★★ |
| E8 | Atrito seco | Moysés P.12 | 1 amortecimento (o outro freio) | meio período por vez, centro deslocado, queda em reta e parada em tempo finito | ★★★ |
| E9 | A mão que sacode | Moysés P.11 (= P.7 aplicado) | 3 forçado, 9 transiente, 5 fase | força que chega pela mola, partida do repouso, a força na mão; o que o atrito apagaria | ★★★ |
| E10 | O empurrão que se apaga | Moysés P.8 | 3 forçado, 9 transiente | força não senoidal; os limites degrau e pancada saem da mesma fórmula | ★★★ |
| E11 | Quem paga a conta | Moysés P.13 + Moysés (4.5.19) (números nossos) | 8 energia, 6 Q, 5 fase | só a quadratura recebe energia; Q(ω) mínimo na ressonância | ★★★ |
| E12 | Os diapasões | desafio do EP. 08 + Feynman §23-2 (números nossos) | 6 Q, 7 largura, 4 ressonância, 8 energia | paga o gancho e a pergunta do módulo: Δf = f₀/Q | ★★★ |

**Cobertura dos 9 tópicos:** 1 amortecimento (E1, E4, E6, E7, E8) · 2 regimes (E2, E5, E7) · 3 oscilador forçado (E9, E10, E11) · 4 ressonância (E3, E12) · 5 amplitude e fase (E3, E9, E11) · 6 fator de qualidade (E1, E2, E4, E7, E11, E12) · 7 largura (E3, E12) · 8 energia e dissipação (E1, E4, E11, E12) · 9 transiente e estacionário (E6, E9, E10).

### E1 · Sears 13.59
Dados: m = 1,35 kg, k = 2,5 N/cm, A₀ = 6,0 cm, A₈ = 3,5 cm depois de 8 ciclos.
1. k = 2,5 N/cm = 250 N/m.
2. Nos picos v = 0 ⇒ E = ½kA²: E₀ = ½·250·(0,060)² = 125·0,0036 = 0,450 J.
3. E₈ = ½·250·(0,035)² = 125·0,001225 = 0,153 J.
4. **ΔE = 0,450 − 0,153 = 0,297 J ≈ 0,30 J** (resposta do livro: 0,30 J). ✔
5. (b) dE/dt = −bv² (Sears 13.45): energia mecânica vira calor no ar (o trilho de ar não tem atrito com o carrinho, mas o ar resiste) e no atrito interno da mola. ✔
6. ✓ E₈/E₀ = (3,5/6,0)² = 0,340.
7. Extensão: ω₀ = √(250/1,35) = √185,2 = 13,6 rad/s; T = 2π/13,6 = 0,462 s; 8T = 3,69 s.
8. Envoltória A(t) = A₀e^(−γt) ⇒ A₈ = A₀e^(−γ·8T) ⇒ γ = ln(A₀/A₈)/(8T) = ln(1,714)/3,69 = 0,539/3,69 = **0,146 s⁻¹**.
9. b = 2mγ = 2·1,35·0,146 = **0,394 kg/s**.
10. **Q = mω₀/b = 1,35·13,6/0,394 = 46,6** (= ω₀/2γ). ✔
11. ✓ γ/ω₀ = 0,011 ⇒ ω_d/ω₀ = √(1 − 0,011²) = 0,99994 (usar T sem atrito é honesto).
12. Leitura do Q: energia ∝ e^(−t/τ_E), τ_E = m/b = Q/ω₀ ⇒ idas e voltas até 1/e = f₀τ_E = Q/2π = 7,4. Energia perdida por ciclo: 1 − e^(−2π/Q) = 12,6 % (2π/Q = 13,5 % é a aproximação). ✔
Plausibilidade: carrinho de trilho de ar com Q ~ 50 ✔ (trilhos didáticos perdem alguns por cento por volta).

### E2 · Sears 13.61
Dados: m = 0,300 kg, k = 2,50 N/m, b = 0,900 kg/s.
1. ω₀² = k/m = 2,50/0,300 = 8,33 s⁻² (ω₀ = 2,89 rad/s).
2. γ = b/2m = 0,900/0,600 = 1,50 s⁻¹ ⇒ γ² = 2,25 s⁻².
3. 2,25 < 8,33 ⇒ subcrítico.
4. ω_d = √(8,33 − 2,25) = √6,08 = **2,47 rad/s**.
5. **f = 2,47/6,28 = 0,393 Hz** (livro: 0,393 Hz). ✔
6. Crítico ⇔ γ = ω₀ ⇔ b/2m = √(k/m) ⇔ **b_c = 2√(km) = 2√0,750 = 1,73 kg/s** (livro: 1,73 kg/s). ✔
7. ✓ ω_d/ω₀ = 0,854 (cai 15 %); Q = mω₀/b = 0,300·2,89/0,900 = 0,96; T_d = 2π/2,47 = 2,55 s; e^(−γT_d) = e^(−3,82) = 0,022: em uma volta a amplitude cai a 2,2 %.

### E3 · Sears 13.63 + Teste 13.8 + Q13.19
1. Estacionário (dado do 2.2-T2): A(ω) = F_máx/√((k − mω²)² + b²ω²).
2. ω = √(k/m) ⇒ k − mω² = 0 ⇒ A = F_máx/√(b²ω₀²) = **F_máx/(bω₀)** ⇒ A ∝ 1/b.
3. **3b₁ ⇒ A₁/3; b₁/2 ⇒ 2A₁** (livro: A₁/3 e 2A₁). ✔
4. Largura (dado do 2.2-T3): Δω = b/m ⇒ ×3 e ÷2; Q = mω₀/b ⇒ ÷3 e ×2.
5. A(ω₀)·Δω = (F_máx/bω₀)(b/m) = F_máx/(mω₀): não depende de b. ✔ Unidade: (kg·m/s²)/(kg·s⁻¹) = m/s = m·s⁻¹ ✔.
6. Forma adimensional (u = ω/ω₀, Q = mω₀/b): dividindo numerador e denominador por k, A/(F₀/k) = 1/√((1 − u²)² + (u/Q)²). ✔ (sympy)
7. Q₁ = 10 (escolha nossa) e 3b₁ ⇒ Q = 3,33: em u = 1, 10 contra 3,33; em u = 2, (1 − 4)² = 9 e (2/Q)² = 0,04 ou 0,36 ⇒ 1/√9,04 = 0,333 contra 1/√9,36 = 0,327 (1,8 %); em u = ½, 1,7 %. ✔
8. Teste 13.8: ∂A/∂b < 0 para todo ω ⇒ o de menos atrito responde mais em qualquer frequência (resposta do Sears: (i)), mas a diferença só é grande perto do pico. ✔
9. Q13.19 (discussão, sem número): estrutura com ω₀ longe das frequências do tremor e amortecimento grande. Resposta fechada pela conta do item 7.

### E4 · Moysés P.2
Dados: Q = 10, x(0) = 0, v(0) = 5 m/s, dE/dt = −4K.
1. dE/dt = −bv².
2. −bv² = −4·(½mv²) = −2mv² ⇒ **b = 2m**, b/m = 2 s⁻¹, **γ = b/2m = 1 s⁻¹**.
3. Q = mω₀/b = ω₀/(b/m) = ω₀/2 = 10 ⇒ **ω₀ = 20 rad/s**.
4. ω_d = √(400 − 1) = √399 = 19,97 rad/s.
5. x = e^(−γt)(C₁ cos ω_d t + C₂ sen ω_d t); x(0) = C₁ = 0.
6. ẋ = C₂e^(−γt)(ω_d cos ω_d t − γ sen ω_d t) ⇒ ẋ(0) = C₂ω_d = 5 ⇒ C₂ = 5/19,97 = 0,250 m.
7. **x ≈ 0,25 e^(−t) sen 20t (m)** (livro: x ≈ 0,25e^(−t) sen(20t)). ✔ (sympy: substituído na EDO dá 0; x(0) = 0, ẋ(0) = 5)
8. ✓ ẋ(0) = 0,25·20 = 5 m/s; a massa não entra.
Nota: Q do Moysés é ω₀/γ_M com γ_M = b/m; o nosso Q = mω₀/b é o mesmo número.

### E5 · Moysés P.4
1. Crítico (γ = ω₀): x = (x₀ + (v₀ + γx₀)t)e^(−γt). ✔ (sympy)
2. (a) x₀ = 0 ⇒ x = v₀te^(−γt); ẋ = v₀e^(−γt)(1 − γt) = 0 ⇒ t = 1/γ = 1 s ⇒ γ = 1 s⁻¹ (ω₀ = 1 rad/s).
3. x_máx = v₀(1/γ)e^(−1) = v₀/e = 3,68 m ⇒ **v₀ = 3,68·2,718 = 10,0 m/s** (livro: 10 m/s). ✔
4. (b) x₀ = 2 m: v₀ + γx₀ = 12 m/s ⇒ **x = (2 + 12t)e^(−t) (m)** (livro: e^(−t)(2 + 12t)). ✔
5. Extensão: ẋ = 12e^(−t) − (2 + 12t)e^(−t) = (10 − 12t)e^(−t) = 0 ⇒ t = 5/6 s; x_máx = 12e^(−5/6) = 12·0,435 = 5,21 m. ✔
6. ✓ para t > 0, 2 + 12t > 0 e e^(−t) > 0 ⇒ x > 0: não cruza o zero.

### E6 · Moysés P.5 e P.6
1. P.5 (no vídeo, a componente horizontal de uma gota lançada na horizontal: com arrasto linear as componentes se desacoplam e x obedece exatamente a P.5; o livro diz "sem peso"): m dv/dt = −bv; τ = m/b; ∫_{v₀}^{v} dv′/v′ = −(1/τ)∫₀^t dt′ ⇒ ln(v/v₀) = −t/τ ⇒ v = v₀e^(−t/τ).
2. z = z₀ + ∫₀^t v₀e^(−t′/τ)dt′ = z₀ + [−v₀τe^(−t′/τ)]₀^t = z₀ + (−v₀τe^(−t/τ)) − (−v₀τ) = **z₀ + v₀τ(1 − e^(−t/τ))** (livro: z₀ + (v₀/γ_M)(1 − e^(−γ_M t)), γ_M = ρ/m = 1/τ). ✔
3. P.6: m dv/dt = mg − bv; dv/dt = 0 ⇒ **v_T = mg/b = gτ**.
4. w = v − v_T ⇒ dw/dt = dv/dt = g − v/τ = −(v − gτ)/τ = −w/τ ⇒ w = (v₀ − v_T)e^(−t/τ) ⇒ v = v_T + (v₀ − v_T)e^(−t/τ).
5. Integrando como no item 2: **z = z₀ + v_T t + (v₀ − v_T)τ(1 − e^(−t/τ))** (livro: z₀ + (v₀/γ − g/γ²)(1 − e^(−γt)) + (g/γ)t com γ = 1/τ; idênticas). ✔
6. Números (nossos: gotinha de neblina r = 10 µm, m = ρ_água(4/3)πr³ = 4,19·10⁻¹² kg, b = 6πηr = 3,39·10⁻⁹ kg/s com η_ar = 1,8·10⁻⁵ Pa·s; a fórmula de Stokes não aparece na tela, só os valores): τ = 1,236·10⁻³ s; v_T = 9,8·1,236·10⁻³ = 1,21·10⁻² m/s; com v₀ = 0,060 m/s, (v₀ − v_T)τ = 0,0479·1,236·10⁻³ = 5,9·10⁻⁵ m = 0,059 mm; em 5τ = 6,2 ms sobra e^(−5) = 0,7 % do transiente. ✔
Plausibilidade: Reynolds ≈ 0,08 na largada e ≈ 0,02 na terminal ⇒ arrasto linear aceitável; neblina caindo ~1 cm/s ✔.

### E7 · Moysés P.9
1. m = ρ_c ℓ³ = 8000·(0,10)³ = 8,0 kg; mg = 78,4 N; F_E = ρ_f ℓ³ g = 1250·0,001·9,8 = 12,25 N.
2. Equilíbrio: kΔ = mg − F_E ⇒ Δ = 66,15/40 = 1,654 m; **z_eq = L₀ + Δ = 2,15 m** (livro: 2,15). ✔
3. m z̈ = mg − F_E − k(z − L₀) − bż; u = z − z_eq ⇒ mü + bu̇ + ku = 0 (mg − F_E − kΔ = 0).
4. γ = b/2m = 2/16 = 0,125 s⁻¹ (livro: e^(−0,125t)); ω₀² = 40/8 = 5 s⁻²; ω_d = √(5 − 0,015625) = √4,984 = 2,23 rad/s (livro: 2,23). ✔
5. u(0) = 0,01 m ⇒ C₁ = 0,01; u̇(0) = −γC₁ + ω_dC₂ = 0 ⇒ C₂ = γC₁/ω_d = 0,056·0,01 (livro: 0,056). ✔
6. **z = 2,15 + 0,01e^(−0,125t)[cos 2,23t + 0,056 sen 2,23t] (m)**. ✔ (integração numérica com peso, empuxo, mola e atrito: diferença < 10⁻⁸ m em 30 s)
7. ✓ b_c = 2√(km) = 35,8 kg/s ≫ 2; Q = 8·2,24/2 = 8,9; meia amplitude em ln 2/0,125 = 5,5 s (≈ 2 períodos de 2,81 s).
Hipóteses: cubo sempre submerso (empuxo constante), sem massa adicional do fluido, mola ideal.

### E8 · Moysés P.12
1. f = μmg = 0,25·1·9,8 = 2,45 N, contra a velocidade; d = f/k = 2,45 cm.
2. Indo para a esquerda (v < 0, f > 0): mẍ = −kx + f = −k(x − d): MHS em torno de +d, ω₀ = 10 rad/s, meio período π/10 = 0,314 s.
3. De 24,5 cm: amplitude 24,5 − 2,45 = 22,05 ⇒ para em 2,45 − 22,05 = **−19,6 cm**: perdeu 2d = 4,9 cm.
4. Voltando (v > 0): centro em −d; extremos 24,5 → −19,6 → 14,7 → −9,8 → 4,9 → 0 (cm). ✔
5. Em cada parada, testar o estático: em 4,9 cm, kx = 4,9 N > μ_e mg = 2,45 N ⇒ anda; em 0, kx = 0 ⇒ para de vez.
6. **t = 5·0,314 = 1,57 s** (livro: "para na origem após 5 semiperíodos ≈ 1,57 s"). ✔ (simulação com atrito de Coulomb: mesmos extremos)
7. ✓ queda aritmética (−4,9 cm por meio período) × viscoso geométrico (×e^(−γT) por período): o seco não tem Q.

### E9 · Moysés P.11
Eixo z para baixo, z da massa a partir do equilíbrio, z_A = A sen ωt da mão (mesmo sentido).
1. ω = 2π/1 = 6,28 rad/s; ω₀² = k/m = 80/0,5 = 160 s⁻² (ω₀ = 12,65 rad/s).
2. Alongamento da mola = Δ₀ + z − z_A com kΔ₀ = mg ⇒ tração T = mg + k(z − z_A); na massa: mz̈ = mg − T = −k(z − z_A) ⇒ z̈ + ω₀²z = ω₀²A sen ωt (é o forçado com F₀ = kA).
3. z_p = a sen ωt ⇒ (−ω² + ω₀²)a = ω₀²A ⇒ **a = 160·0,05/(160 − 39,5) = 8/120,5 = 0,0664 m** (livro: 0,066 m). ✔
4. z = a sen ωt + C sen ω₀t + D cos ω₀t; z(0) = D = 0; ż(0) = aω + Cω₀ = 0 ⇒ C = −aω/ω₀ = −0,497a.
5. **z = 0,0664[sen 6,28t − 0,497 sen 12,6t] (m)** (livro: a[sen(ωt) − (ω/ω₀) sen(ω₀t)]). ✔ (sympy)
6. (b) **F = mg + k[z − A sen ωt]** (livro) = 4,9 + 80(a − A) sen ωt − 80a(ω/ω₀) sen ω₀t = **4,9 + 1,31 sen 6,28t − 2,64 sen 12,6t (N)**. ✔
7. Com atrito pequeno, o termo em ω₀ morre como e^(−γt); fica z = 0,066 sen 6,28t, em fase com a mão (δ = 0 porque ω < ω₀); ✓ ω → 0 ⇒ a → A.

### E10 · Moysés P.8
1. mẍ + kx = F₀e^(−βt), x(0) = ẋ(0) = 0.
2. x_p = Ce^(−βt) ⇒ mβ²C + kC = F₀ ⇒ C = F₀/(m(β² + ω₀²)).
3. x = Ce^(−βt) + D₁ cos ω₀t + D₂ sen ω₀t; x(0) = C + D₁ = 0 ⇒ D₁ = −C; ẋ(0) = −βC + ω₀D₂ = 0 ⇒ D₂ = βC/ω₀.
4. **x = F₀/(m(ω₀² + β²))·[e^(−βt) − cos ω₀t + (β/ω₀) sen ω₀t]** (livro, idêntica). ✔ (sympy)
5. t → ∞: sobra C√(1 + β²/ω₀²) = F₀/(mω₀√(ω₀² + β²)). ✔
6. β → 0: x = (F₀/k)(1 − cos ω₀t), máximo 2F₀/k. ✔ β → ∞ com F₀/β = J: x = (J/mω₀) sen ω₀t. ✔ β = ω₀: sobra F₀/(√2k) = 71 %. ✔
Imagem física (nossa): rajada que bate de uma vez numa placa presa a uma mola e vai acalmando.

### E11 · Moysés P.13 + (4.5.19)
1. x = C cos ωt + S sen ωt (o Moysés chama S de b); F = F₀ cos ωt.
2. P = Fẋ = F₀ cos ωt·(−Cω sen ωt + Sω cos ωt) = −CωF₀ sen ωt cos ωt + SωF₀ cos²ωt.
3. ⟨sen cos⟩ = 0, ⟨cos²⟩ = ½ ⇒ **⟨P⟩ = ½ωF₀S** (livro: P̄ = ½ωF₀|b|). ✔ S ≥ 0 porque δ ∈ [0, π].
4. x = A cos(ωt − δ) ⇒ S = A sen δ; triângulo dos ponteiros (2.2-T2): sen δ = bωA/F₀ ⇒ S = bωA²/F₀ ⇒ ⟨P⟩ = ½bω²A² = ⟨bv²⟩. ✔
5. ⟨E⟩ = ¼mω²A² + ¼kA² = ¼m(ω² + ω₀²)A²; perda por ciclo = ⟨P⟩·2π/ω = πbωA².
6. **Q(ω) = 2π⟨E⟩/(πbωA²) = m(ω² + ω₀²)/(2bω)** = ½(ω/ω₀ + ω₀/ω)·mω₀/b ≥ mω₀/b, igual só em ω₀ (Moysés 4.5.19). ✔
7. Números (nossos): m = 0,20 kg, k = 80 N/m ⇒ ω₀ = 20 rad/s; b = 0,40 kg/s ⇒ Q = 10; F₀ = 0,50 N. Em ω₀: A = F₀/(bω₀) = 6,25 cm, S = A, ⟨P⟩ = F₀²/2b = 0,3125 W. Em ω = 40 rad/s: k − mω² = −240 N/m, A = 2,08 mm, ⟨P⟩ = 1,38 mW (226 vezes menos); Q(40) = 0,20·2000/32 = 12,5 (e Q(10) também 12,5). ✔

### E12 · o diapasão (paga o desafio e o gancho)
1. ω₀ = 2π·440 = 2.765 rad/s; energia livre ∝ e^(−t/τ_E), τ_E = m/b = Q/ω₀ = 1000/2.765 = **0,362 s**.
2. **Idas e voltas: f₀τ_E = 440·0,362 = 159 = Q/2π** (é a resposta do desafio). ✔
3. 60 dB (energia 10⁻⁶): t = τ_E ln 10⁶ = 0,362·13,8 = **5,0 s**; a amplitude cai a 1/e em 2τ_E = 0,72 s. ✔
4. Δf = f₀/Q = 0,44 Hz; Δω·τ_E = (ω₀/Q)(Q/ω₀) = 1. ✔
5. A/A(f₀) = (1/Q)/√((1 − u²)² + (u/Q)²) (forma do E3 normalizada pelo pico); clipe ⇒ 439 Hz: u = 0,99773, 1 − u² = 0,00454, (u/Q)² = 0,00000100, √(0,0000206 + 0,0000010) = 0,00465 ⇒ **A/A(f₀) = 0,215 = 21,5 %**; energia 0,046. ✔
6. Aproximação perto do pico, escrita com o desvio em meias larguras (sem reusar Δf para o desvio): 1/√(1 + (2(f − f₀)/Δf)²) = 1/√(1 + (2·1/0,44)²) = 1/√(1 + 4,55²) = 0,215. ✔
7. Q = 10 na mesma janela: 100,1 % (não muda nada; o pico de A de um Q = 10 fica um pouco abaixo de f₀, por isso passa de 1). ✔
Plausibilidade: diapasão de aço com Q na casa de 10³–10⁴ (ordem de grandeza, sem número de catálogo na tela); soar por ~5 s na mão ✔; clipe de papel de ~1 g num braço de diapasão baixa a frequência alguns décimos de por cento ✔ (a fala diz "um pouquinho mais pesado" e o valor 439 Hz é dado do exercício, não medido).

---

## (d) Cobertura dos livros, seção a seção

Lidos: Moysés cap. 4, Problemas 1–18 (p. 94–96) e respostas (p. 297–298); Sears cap. 13, questões Q13.1–Q13.19, exercícios 13.59–13.63, problemas 13.64–13.96 (conferido: nenhum outro de amortecimento ou ressonância), Testes 13.7 e 13.8 e as respostas dos ímpares. "Usado" = resolvido no vídeo; "nos T" = já resolvido ou usado como teoria num vídeo do módulo; "reserva" = cabe num curto ou numa v2; "fora" = outro módulo.

| Livro · item | O que pede | Situação | Onde / por quê |
|---|---|---|---|
| Moysés P.1 | verificar a solução crítica (4.2.17) e a ressonância sem atrito (4.3.20) | nos T | a crítica é verificada no 2.2-T1 (B4-2) e a (4.3.20) no 2.2-T2 (B2-3); aqui a crítica é usada no E5 |
| Moysés P.2 | Q = 10, dE/dt = −4K, x(t) | **usado: E4** | resposta do livro conferida |
| Moysés P.3 | decremento logarítmico | nos T | teoria do 2.2-T1 (B3-5); o E1 usa a mesma ideia com 8 ciclos |
| Moysés P.4 | crítico com impulso, 3,68 m em 1 s | **usado: E5** | + extensão do máximo da parte (b) |
| Moysés P.5 | atrito viscoso sem peso | **usado: E6-1** | |
| Moysés P.6 | queda com atrito viscoso, velocidade terminal | **usado: E6-2** | números de neblina (nossos) |
| Moysés P.7 | forçado sem atrito, F₀ sen ωt, do repouso | coberto pelo E9 | o P.11 é o P.7 com a força chegando pela mola; a fala do E9 não repete a dedução |
| Moysés P.8 | força F₀e^(−βt) | **usado: E10** | + limites degrau e pancada |
| Moysés P.9 | cubo no fluido viscoso pendurado na mola | **usado: E7** | resposta do livro letra por letra |
| Moysés P.10 | ω exato do pico de A e de ωA | nos T | 2.2-T2 (B3-5) e, a velocidade, 2.2-T3 (B1-6) |
| Moysés P.11 | mão que sacode a mola; força na mão | **usado: E9** | |
| Moysés P.12 | atrito seco, semiperíodos | **usado: E8** | ver decisão 3 |
| Moysés P.13 | potência só da quadratura | **usado: E11-1** | coeficiente renomeado S |
| Moysés (4.5.18)–(4.5.19) | Q do oscilador forçado | **usado: E11-2** | o 2.2-T3 deixou como exercício |
| Moysés P.14–P.18 | osciladores acoplados | fora | módulo 2.3 (osciladores acoplados); a prévia do S2 aponta para lá |
| Sears 13.59 | energia perdida em 8 ciclos | **usado: E1** | + γ, b e Q (extensão) |
| Sears 13.60 | ovo, b pelo decaimento 0,300 → 0,100 m em 5 s (b = 2mγ = 0,022 kg/s) | reserva | mesma conta do E1 (item 8); bom para curto |
| Sears 13.61 | rato: f e b crítico | **usado: E2** | |
| Sears 13.62 | gráfico x(t): quando para, energia inicial, energia perdida de 1 a 4 s | reserva | depende de leitura da Figura E13.62; a ideia (energia nos picos) está no E1 |
| Sears 13.63 | A₁ com 3b₁ e b₁/2 | **usado: E3-1** | + largura e altura × largura |
| Sears Teste 13.7 | nariz do avião: qual regime | nos T | citado no 2.2-T1 (B4-4) |
| Sears Teste 13.8 | longe da ressonância, fraco × forte | **usado: E3-2** | com Q₁ = 10 (nosso) |
| Sears Q13.19 | prédio em região de terremoto | **usado: E3-2** (fala) | conceitual, fechada pela conta do E3-2 |
| Sears Ex. 13.6 | carro e amortecedores | nos T | 2.2-T1 (B4-4) |
| Sears §13.8 aplicações (joaninha, cão ofegante, asa) | sem número | fora | o 2.2-T2 as deixou para "E1 ou curto"; aqui ficam de fora para não diluir a escada (bom material de curto) |
| Feynman §23-2, §24-1 | Q = ω₀/γ, "Q = 1.000 = largura de um milésimo", energia por ciclo | consulta | E12 (largura f₀/Q) e E11 (Q pela energia) |

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

| Vídeo | Trata | Aqui |
|---|---|---|
| **2.2-T1** amortecidas (yt_0078 · EP. 06) | força viscosa, equação, dE/dt = −bv², três regimes, envoltória, ω_d, tempos 1/γ e 1/2γ, decremento logarítmico, corrida água/óleo/mel, amortecedor do carro, espiral de fase, mapa das raízes | **Não** deduz nenhuma solução livre: usa as três (subcrítica no E4 e E7, crítica no E5) como ferramentas, com as constantes ajustadas na tela. Não repete a corrida, o carro, o decremento como teoria, a espiral nem o mapa das raízes. A bancada 0,50 kg / 20 N/m não aparece |
| **2.2-T2** forçado (yt_0079 · EP. 07) | equação forçada, x_h + x_p, C(ω) sem atrito, t sen ω₀t, batimento, ponteiros ⇒ A(ω) e tg δ, pico exato, transiente, máquina de lavar, taça | **Não** deduz A(ω) nem δ(ω): usa como dado (E3, E11, E12) e reaproveita o triângulo só para sen δ (E11). O transiente aparece em situações novas (gotinha, mão, empurrão), nunca com a bancada do motor. Sem taça, sem máquina de lavar |
| **2.2-T3** Q, largura e energia (yt_0080 · EP. 08) | ⟨P⟩ = ½bω²A², pico exato da potência, Δω = b/m por Bhaskara, Δω·τ_E = 1, as três caras do Q, lorentziana, rádio, quartzo, suspensão, cordilheira 3D | **Não** deduz Δω = b/m nem as caras do Q: usa como dado (E3, E12). O E11 refaz ⟨P⟩ por outro caminho (componentes C e S, o problema do livro), o que é exercício e não repetição da conta do T3 (que usa sen δ e o balanço). Paga o desafio do diapasão que o T3 deixou no CTA. Sem água × ar, sem rádio, sem quartzo |
| Física III 3.12–3.13 (indutância, CA) | RLC | nenhum RLC: o dicionário mecânico–elétrico ficou no 2.2-T3 |
| Módulo 2.3 (acoplados) | dois osciladores, modos normais | só a prévia do S2 ("vamos ver no módulo de osciladores acoplados") |
| EDO 1.9–1.10 | modelagem e forçamento | os métodos (coeficientes a determinar, condições iniciais) são usados sem nome de método; nenhuma teoria de EDO |

Nenhum vídeo é citado como existente (nenhum do módulo está no ar). O desafio do diapasão aparece como "aquele desafio de quantas idas e voltas um diapasão aguenta", sem dizer onde foi proposto.

---

## (f) Duração e decisões

**Duração.** Contagem por `fonte/conta_fala.py` sobre a fala deste arquivo (sem as tags); tabela por âncora em `fonte/contagem.txt`.

| Bloco | Âncoras | Palavras | Tempo (3 p/s) |
|---|---|---:|---:|
| Abertura | H1 · A1 · H2 | 493 | 2:44 |
| E1 oito ciclos | E1-1 · E1-2 | 444 | 2:28 |
| E2 o rato | E2 | 251 | 1:24 |
| E3 três vezes o atrito | E3-1 · E3-2 | 483 | 2:41 |
| E4 Q = 10 | E4-1 · E4-2 | 414 | 2:18 |
| E5 o tranco crítico | E5-1 · E5-2 | 373 | 2:04 |
| E6 a gotinha | E6-1 · E6-2 | 424 | 2:21 |
| E7 o cubo | E7-1 · E7-2 | 426 | 2:22 |
| E8 atrito seco | E8-1 · E8-2 | 492 | 2:44 |
| E9 a mão | E9-1 · E9-2 | 450 | 2:30 |
| E10 o empurrão | E10-1 · E10-2 | 455 | 2:32 |
| E11 quem paga a conta | E11-1 · E11-2 | 501 | 2:47 |
| E12 os diapasões | E12-1 · E12-2 | 511 | 2:50 |
| Fecho | S1 · S2 | 239 | 1:20 |
| **Total** | **28 âncoras** | **5.956** | **≈ 33:05** |

**≈ 33:05 de fala** a 3 palavras/s; o render deve sair perto de 35 min. Acima dos ~30 min do pedido porque cobre os 9 tópicos e os 13 problemas do Moysés que são do módulo, sem corte (regra "sempre completo"). 28 âncoras, 197 gatilhos (coluna + palco), todos os intervalos entre gatilhos entre 5 palavras e 71 palavras (≈ 24 s), dentro da janela de 5 a 40 s; gatilhos da fala = linhas da coluna + palco em todas as âncoras (conferido pelo script).

**Decisões:** as 8 da v1 foram aprovadas por você (EP. 09, gancho dos diapasões, atrito seco, números nossos, sem 3D com câmera, CTA dos acoplados, E11 antes do E12, reservas). Fica registrada a única adaptação nova, que não muda o seu pedido: **o E6-1 virou a componente horizontal de uma gota lançada na horizontal** (ver (g)).

**Reserva para curtos:** Sears 13.60 (ovo), 13.62 (gráfico), joaninha/cão/asa do §13.8.

Próxima etapa, depois da sua avaliação: quadros-alvo (etapa 2), com os layouts de cada âncora fechados na retícula (origens inteiras, escalas dos painéis, lupas do E3-2 e do E12-2).


## (g) O que mudou da v1 para a v1.1 (refino externo filtrado)

**Entrou (regra ou rigor):**
- Tags: nenhum [warm] (não validada); fechamentos com [calm, satisfied], o resto [thoughtful] ou [thoughtful, emphatic]; [excited] reduzido a 3 momentos (gancho, diferença de natureza no E8, energia caindo pelo quadrado no E12).
- Livros fora da fala.
- E12-2: desvio escrito em meias larguras, `1/√(1 + (2(f − f₀)/Δf)²)`, para não reusar Δf com dois sentidos; `A/A(f₀)` no lugar de A/A_máx; 21,5 % em todo lugar (H1, palco, fala, (a)); ⚠ no E12-2.7 com o 100,1 % explicado; fala sem a letra u ("a razão entre a frequência que chega e a do diapasão") e com "zero vírgula quarenta e quatro hertz, menos de meio hertz".
- E7-1: peso `mg`, empuxo `F_E`, aresta `ℓ` (não colidem com P potência, E energia, a amplitude); ρ em rosa.
- E9: `z_A` em vez de y_A; 0,0164 e 0,0664 na linha do F.
- E3-2.4: 1,7 % em u = 2 e em u = ½ (são exatamente simétricos).
- E4-1: `dE/dt = −(4 s⁻¹) K` com a unidade no cartão e na conta.
- E7-2.8: `8,0 · √5/2 = 8,9`; E6-2: τ com quatro algarismos (1,236·10⁻³); E11-1.8 com `0,50²/(2 · 0,40)` escrito.
- Palco com movimento no 1º gatilho de E4-2, E7-2, E10-2 e E11-2 (antes ficavam parados no início).
- E6-2: v₀ = 6,0 cm/s, painel em escala linear sem quebra de eixo; o deslocamento extra passa a 0,059 mm ("seis centésimos de milímetro"); Reynolds na largada cai para ≈ 0,08 (arrasto linear ainda mais justo). Verificação refeita: 115/115.
- S1: os rótulos acendem no momento em que a voz cita cada exercício (TRÊS VEZES O ATRITO no ②; OITO CICLOS · Q = 10 no ④, junto da frase da energia).

**Adaptado:**
- E6-1 "sem peso": em vez de uma gota que flutua sem gravidade, a componente horizontal de uma gota lançada na horizontal. Com arrasto linear, x e z se desacoplam e x obedece exatamente à P.5 do Moysés; fica mais honesto fisicamente e prepara o E6-2 (a mesma gota, agora na vertical).

**Não entrou:** nada do refino contrariava a física; o que ficou de fora foram só redações alternativas de fala que não somavam ao texto atual.
