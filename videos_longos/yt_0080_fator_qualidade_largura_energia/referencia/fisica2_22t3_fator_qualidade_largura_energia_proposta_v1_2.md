# Proposta v1.2 · Física II 2.2-T3 · Fator de qualidade, largura da ressonância e energia
**yt_0080 · FÍSICA II · EP. 08** (provisórios: o 2.2-T1 está como yt_0078 · EP. 06 e o 2.2-T2 como yt_0079 · EP. 07 nas threads deles; confirmar com o Kaio) · Atlas F2-2.2-T3 · teoria · 15–20 min · 2026-12-02

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 06 e EP. 07 (`pautas/fisica2_22t1/`, `pautas/fisica2_22t2/`), com as lições da avaliação do preview v1 do EP. 06 já embutidas: origem de todo gráfico num cruzamento inteiro da retícula, gráfico nasce com o tempo (nunca pronto), palco novo no 1º gatilho de cada lote, tela parada ≤ 25 %, nada abaixo de y = −3,6 u, coluna em x = +0,6 u, selo em y = +3,05. Fundo 43 "fio de luz" parado. Aparato do módulo: **a mesma bancada do EP. 07** (motor com manivela → suporte móvel → mola → bloco → haste → pistão no cilindro, preso ao chão), escala 1 u = 12 cm.

Base (conferida nos PDFs de `docs\livros` em 2026-12-02; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 4:** §4.2(a) final, *Fator de mérito* (p. 75: ΔĒ = γĒτ, Q = 2π·energia armazenada/energia dissipada por ciclo, Q = ω₀/γ, Q = 2πτ_d/τ, "≫ 1 pela hipótese do amortecimento fraco", circuitos elétricos); §4.4(b) *Efeitos de ressonância* (p. 82–84: aproximação |ω − ω₀| ≪ ω₀, (4.4.10)–(4.4.11), Fig. 4.8, A_máx = F₀/mω₀γ, **(4.4.13) A(ω₀)/A(0) = Q**, "quanto mais estreita, mais forte", **(4.4.14) Δω = γ = 1/τ_d**, "relação extremamente importante… válida para Q ≫ 1", α = ω/ω₀ e (4.4.16), Fig. 4.9 por Q, pico abaixo de α = 1, Δα = 1/Q); *Exemplos* (p. 85: circuito ressonante, sintonia, "a seletividade será tanto maior quanto maior for o fator Q", elétrons forçados pela luz, absorção e dispersão); **§4.5 O balanço de energia** (p. 85–88: dE/dt = −mγẋ² + P(t), P = F ẋ, regime estacionário, energia instantânea oscila com 2ω, ⟨dE/dt⟩ = 0, **P̄ = mγ⟨ẋ²⟩**, "para γ → 0 a potência absorvida em meio ciclo é devolvida na outra metade", (4.5.9)–(4.5.11) com o máximo **precisamente** em ω₀, (4.5.12) lorentziana / Breit-Wigner, (4.5.13) fator de potência |sen φ|, "na ressonância F está em fase com ẋ", (4.5.14)–(4.5.16) Ē = ¼m(ω² + ω₀²)A², (4.5.17), (4.5.18)–(4.5.19) Q do oscilador forçado). Problemas p. 94–95: P.2 (Q = 10) e P.10 (pico exato).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13:** §13.7 *Energia em oscilações amortecidas* (p. 66: dE/dt = −bv², Eq. 13.45, "a potência do amortecimento", análogo elétrico); §13.8 (p. 67–68: Fig. 13.28 "um amortecimento mais forte reduz a altura do pico e o torna mais largo", "a altura da curva é proporcional a 1/b", sintonia do rádio "nos permite selecionar uma emissora e rejeitar outras"; **Teste de compreensão da Seção 13.8**: longe da ressonância, quem responde mais, o fraco ou o forte?). O Sears **não define Q** no cap. 13 (conferido no texto inteiro do capítulo).
- **Feynman, *Lições* vol. 1** (consulta): §23-2 (largura Δω = γ, "Q = ω₀/γ… Q = 1.000 significa uma largura de um milésimo da escala de frequência"), Tabela 23-1 (Q = ω₀L/R), §23-4 (ressonância na natureza, largura natural × alargamento), §24-1 (energia guardada, "depois, para mantê-lo, tudo o que a força precisa fazer é lutar contra o atrito", Q = 2π·energia/trabalho por ciclo, "O Q não é um número muito útil a menos que ele seja muito grande… se Q é muito grande, todas as definições estão em concordância").

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras com tela, coluna e fala (gatilhos em **negrito**), (c) matemática linha a linha, (d) cobertura dos livros, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_22t3.py` + `saida.txt`: sympy + scipy (EDO completa integrada), **69/69 OK**;
- `fonte/conta_fala.py` + `contagem.txt`: palavras, gatilhos e intervalos.

Fase: **etapas 2 e 3 (quadros-alvo v1 + handoff v1 do preview silencioso)**. A v1.2 é a v1.1 com uma correção objetiva no B1-1 e dois ajustes de texto de tela (seção (h)). Sem voz.

---

## (a) Ideia única e gancho

**Ideia única.** *Um número só, o fator de qualidade Q, mede ao mesmo tempo quanto um oscilador demora para parar sozinho e quão estreito é o pico da ressonância dele, porque as duas coisas são a mesma conta de energia: quanta energia ele guarda comparada com quanta ele perde a cada volta.* No regime estacionário o motor só paga o atrito; a potência média tem pico exato na frequência natural, com largura Δω = b/m; e Q = mω₀/b = ω₀/Δω = A(ω₀)/A(0) = 2π·(energia guardada)/(energia perdida por ciclo).

**Gancho (objeto que gera a equação).** Duas bancadas iguais, lado a lado, só com o amortecedor diferente: pistão na **água** (b = 0,40 kg/s) e pistão no **ar** (b = 0,10 kg/s). (1) Soltas de 10 cm: depois de oito idas e voltas, a da água quase parou (sobra 4 %), a do ar ainda balança com quase metade (45 %). (2) O motor sacode as duas no ritmo próprio, com curso de meio centímetro: a do ar balança quatro vezes mais (15,8 cm contra 3,95 cm). (3) O motor erra o ritmo em só 5 %: a da água quase nem liga (82 % do pico), a do ar despenca para menos de um terço (31 %). Pergunta: **`POR QUE QUEM DEMORA A PARAR É EXIGENTE COM O RITMO?`** Ela abre com `POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?` no topo por 2 s (a pergunta que o EP. 07 deixa no CTA, sem citar o vídeo), que se transforma na nova.

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação (combinada com T1/T2) | `m ẍ + b ẋ + k x = F₀ cos ωt`, ω₀ = √(k/m), **γ = b/2m** (só onde aparece o oscilador livre e o "quando apropriado"), ω_d = √(ω₀² − γ²), x_p = A cos(ωt − δ) com **δ ∈ [0, π], "o atraso"** (o Moysés usa φ = −δ e γ_Moysés = b/m: a ficha registra a conversão, a tela nunca mostra a convenção dele). Potência média **⟨P⟩**, energia guardada **E**, largura **Δω** (largura inteira na meia potência), tempo de decaimento da energia **τ_E = m/b** (o τ_d do Moysés), fator de qualidade **Q** |
| Cores (padrão §2) | x, A, D laranja `#D2823A`; ω, ω₀, ω_d, ω±, Δω, T, τ_E, v violeta `#9C8CFF`; F, F₀ azul `#5AA2FF`; k azul-gelo `#9CC7FF`; m rosa `#FF7EB6`; b, γ, perda por ciclo, `b v²` vermelho HEAT `#FF5A36`; ⟨P⟩, `F v`, P_máx ciano `#35D9FF`; E e Q brancos `#F5F7FF` (padrão: totais e adimensionais), Q sempre dentro de moldura turquesa para não "branquear" a tela; δ âmbar `#FFC24D`; líquidos: **ÁGUA `#6EC6FF`** (do EP. 06) e **AR `#C9D6E3`** (nova, cilindro quase transparente; decisão 4) |
| Fala | "ômega", "ômega zero", "ômega mais", "ômega menos", "gama"; δ é "o atraso"; Q é "o fator de qualidade" ou "o Q" (nome da grandeza); ⟨P⟩ "a potência média"; sempre o nome da grandeza ("a constante de amortecimento", "a massa", "a constante da mola", "a força máxima do motor", "a amplitude", "a largura"); nunca a letra solta; nenhuma menção a vídeo anterior; ξ não aparece |
| Coluna | alinhada à esquerda em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (com selo: selo em +3,05 e linhas a partir de 2,25). Mais de 8 linhas: sobe e ficam as 3 últimas. Desenho e gráficos à esquerda (x ≤ 0). Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe |
| Painel de potência | eixos sobre a retícula, origem num cruzamento inteiro; ⟨P⟩ em ciano, faixa de meia potência com dois tracejados violeta finos e a chave Δω entre eles |
| Sublinhas previstas | `B1-4.2`, `B1-5.5`, `B1-6.6`, `B2-2.5`, `B3-1.1`, `B3-1.3`, `B3-3.1` e `B4-1.1` quebram em duas sublinhas com o mesmo gatilho (passam de ~6 u a partir de x = +0,6 u) |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela** (o que aparece), **Coluna** (uma linha por gatilho, `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.p`), **Fala** (gatilhos em **negrito**, na ordem: primeiro os da coluna e do palco intercalados como no texto).

---

### H1 · por que quem demora a parar é exigente com o ritmo?
**Tela:** abre com `POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?` no topo (y = 3,05), **fixa durante H.1–H.3**, sobre duas bancadas empilhadas (ÁGUA em cima, AR embaixo, etiquetas na cor do líquido, à esquerda do motor); no H.4 a linha se transforma (`TransformMatchingStrings`) em `POR QUE QUEM DEMORA A PARAR É EXIGENTE COM O RITMO?`. Três tempos, cada um com um mostrador à direita (x = 4,5): `SOLTAS`, `NO RITMO`, `5 % FORA DO RITMO`. Animação pela EDO completa com os números da verificação (G1–G4).
(1) **Soltas de 10 cm**, motor parado: contador de idas e voltas (0 → 8) e uma régua laranja em cada bloco com o pico atual; no 8: água 0,4 cm, ar 4,5 cm.
(2) **No ritmo**, curso do suporte D = 0,5 cm, já no estacionário: água 3,95 cm, ar 15,8 cm (régua do ar estica). 
(3) **5 % fora do ritmo** (ω = 0,95 ω₀), estacionário: água 3,23 cm (`82 %` ao lado da régua), ar 4,90 cm (`31 %`).
**Coluna (centrada em x = 3,5, uma linha por vez em y = −0,8):**
- H.1 `SOLTAS: A ÁGUA PARA EM 8 IDAS E VOLTAS` [ensina]
- H.2 `NO RITMO: O AR BALANÇA 4 VEZES MAIS` [ensina]
- H.3 `5 % FORA: O AR PERDE DOIS TERÇOS` [ensina]
- H.4 `POR QUE QUEM DEMORA A PARAR É EXIGENTE COM O RITMO?` (a linha do topo se transforma) [ensina]

**Palco:** H.p1 ("puxa os dois blocos") os blocos saem de 10 cm e começa o contador; H.p2 ("liga o motor") o motor das duas bancadas gira.

**Fala:**
[curious] Duas bancadas iguaizinhas: mesmo bloco, mesma mola, mesmo motor. A única diferença é o amortecedor. Em cima, o pistão mexe dentro da água. Embaixo, dentro do ar. **Agora puxa os dois blocos dez centímetros e solta.**
[thoughtful] **Depois de oito idas e voltas, o da água praticamente parou:** sobrou quatro por cento. O do ar continua balançando com quase metade do tamanho inicial.
[thoughtful] **Agora liga o motor** das duas, sacudindo a ponta da mola com meio centímetro de curso, no ritmo próprio do bloco. **O do ar balança quatro vezes mais que o da água:** quase dezesseis centímetros contra quatro.
[curious] Até aqui, nada de estranho: menos atrito, mais balanço. Mas agora o motor erra o ritmo, só cinco por cento mais devagar. **O da água quase nem percebe, continua com oitenta e dois por cento. O do ar despenca para menos de um terço.**
[curious] **Então quem demora mais para parar sozinho é justamente quem fica mais exigente com o ritmo. Por quê?**

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 08` (pequeno, turquesa) sobre `FATOR DE QUALIDADE, LARGURA E ENERGIA` e `NESTE VÍDEO: UM NÚMERO PARA O TEMPO E PARA A LARGURA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: painel A(ω) (origem em cruzamento inteiro) com três curvas da família do Sears (b = 0,2; 0,4; 1,0 √(km)) nascendo da esquerda para a direita, sem números.
**Coluna:**
- A.1 título + `NESTE VÍDEO: UM NÚMERO PARA O TEMPO E PARA A LARGURA`
- A.2 painel da família nascendo (sem rótulo)
- A.3 `MENOS ATRITO: MAIS ALTO E MAIS FINO` (y = −3,0, centrado) [ensina]

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre que um número só responde às duas perguntas: quanto tempo o oscilador toca sozinho e quão exigente ele é com o ritmo.**
[thoughtful] **Quando um motor sacode um oscilador com atrito, a amplitude tem um pico perto da frequência natural.** **E com menos atrito esse pico não fica só mais alto: ele fica mais fino.** Hoje a gente vai medir essa largura, descobrir para onde vai a energia que o motor gasta e juntar tudo num número só, que os engenheiros usam para dizer se um oscilador é bom ou ruim.

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO), título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado; três linhas com desenhinho à esquerda (pico, chama, botão de rádio). No 4º gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `QUÃO ALTO? QUÃO LARGO? QUANTA ENERGIA?`; o cartão encolhe para o slot fixo do canto superior direito e some antes do B1-1. ✓ depois: linha 2 no B1-4, linha 1 no B3-3, linha 3 no B4-3 (mini-cartão no slot fixo, como no EP. 06).
**Coluna (dentro do cartão):**
- R.1 `RESSONÂNCIA: A AMPLITUDE FICA MÁXIMA` [ensina]
- R.2 `O ATRITO TRANSFORMA ENERGIA EM CALOR` [ensina]
- R.3 `SINTONIZAR O RÁDIO É ESCOLHER UMA FREQUÊNCIA` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `QUÃO ALTO? QUÃO LARGO? QUANTA ENERGIA?` [ensina]

**Fala:**
[thoughtful] No ensino médio, **a ressonância é o lugar onde a amplitude fica máxima.** **O atrito é quem transforma energia mecânica em calor.** **E sintonizar o rádio é escolher uma frequência e deixar as outras de fora.**
[curious] Tudo certo. Só que ficam três perguntas sem resposta. **Máxima quanto? Larga quanto? E quanta energia o motor gasta para manter aquilo balançando?** É isso que a gente vai medir agora.

---

### B1-1 · para onde vai a energia: motor contra amortecedor
**Tela:** bancada padrão do EP. 07 (água, D = 2 cm, ω = ω₀, já no estacionário), à esquerda. Sobre o bloco, duas setas: força do motor que chega pela mola, `F` azul, e a do amortecedor, HEAT; um pequeno medidor de energia (barra branca vertical acima do cilindro, x = −1,2, de y = 1,0 a 2,6) que mostra E(t): no ritmo ele fica de pé, sem crescer nem cair. A equação `m a + b v + k x = F` (com `v = ẋ`, `a = ẍ`, a em verde `#3FE08B`) fica no topo da coluna, pequena (y = 3,05), de onde os termos voam.
**Coluna:**
- B1-1.1 `E = ½ m v² + ½ k x²` [ensina]
- B1-1.2 `dE/dt = m v a + k x v` [mecânica]
- B1-1.3 `dE/dt = v (m a + k x)` [mecânica] (glyph map: v sai como fator comum)
- B1-1.4 `m a + k x = F − b v` [mecânica] (voa da equação do topo; −b v atravessa a igualdade)
- B1-1.5 `dE/dt = F v − b v²` [ensina] (chaves: `F v` ciano `MOTOR`, `b v²` HEAT `AMORTECEDOR`)

**Palco:** B1-1.p1 ("olha o medidor") a barra de energia acende.

**Fala:**
[thoughtful] Daqui em diante a gente fica com a bancada da água, agora com o motor no curso de dois centímetros, onde o bloco balança quase dezesseis centímetros no ritmo. E vamos começar pela energia. **A energia mecânica do bloco é a de sempre: a cinética, meia massa vezes velocidade ao quadrado, mais a potencial da mola, meia constante da mola vezes deslocamento ao quadrado.**
[thoughtful] **Deriva no tempo.** A regra da cadeia faz descer o quadrado e aparece a velocidade multiplicando tudo. **Coloca a velocidade em evidência.** **E dentro do parêntese está um pedaço da própria equação do movimento:** massa vezes aceleração mais mola vezes deslocamento é a força do motor menos o freio do amortecedor.
[thoughtful, emphatic] **Resultado: a energia muda pela potência do motor, força vezes velocidade, menos a potência do amortecedor, a constante de amortecimento vezes a velocidade ao quadrado.** Conta de banco: entra o depósito do motor, sai o que o amortecedor queima. **Olha o medidor do lado do bloco:** ele não cresce nem vai embora, mesmo com o motor empurrando e o amortecedor freando o tempo todo. Então quanto entra e quanto sai, em média?

---

### B1-2 · a média de um ciclo
**Tela:** painel à esquerda (origem (−7, −0,5), t de 0 a 2 períodos em 6 u): cos² ωt (violeta) e sen² ωt (âmbar claro) nascendo com o tempo; a linha ½ tracejada branca; as sobras acima de ½ preenchidas e transladadas para os buracos abaixo (figura das áreas, Moysés Fig. 4.2). Embaixo, sen ωt cos ωt = ½ sen 2ωt com as áreas + e − iguais, HEAT 20 %.
**Coluna:**
- B1-2.1 `cos² ωt + sen² ωt = 1` [ensina]
- B1-2.2 `⟨cos² ωt⟩ = ⟨sen² ωt⟩ = ½` [ensina]
- B1-2.3 `sen ωt cos ωt = ½ sen 2ωt` [mecânica]
- B1-2.4 `⟨sen ωt cos ωt⟩ = 0` [ensina]

**Palco:** B1-2.p1 ("as sobras de cima") as áreas acima de ½ descem e encaixam nos buracos.

**Fala:**
[thoughtful] Para falar de média, a gente precisa de duas médias que vão aparecer o tempo todo. **Cosseno ao quadrado mais seno ao quadrado dá um, em qualquer instante.** E os dois gráficos são o mesmo desenho deslocado de um quarto de volta, então num ciclo inteiro eles têm a mesma média. **Se as duas médias são iguais e somam um, cada uma vale meio.** **Dá para ver no desenho: as sobras de cima** encaixam certinho nos buracos de baixo e sobra uma faixa reta na altura de meio.
[thoughtful] **E o produto do seno pelo cosseno é meio seno do dobro do ângulo.** Ele passa metade do tempo positivo e metade negativo, com a mesma área. **A média dele num ciclo é zero.** Guarda essas duas: média do quadrado é meio, média do produto cruzado é zero.

---

### B1-3 · quanto o amortecedor queima
**Tela:** à esquerda, painel b v²(t) (HEAT, origem em cruzamento inteiro) nascendo com o tempo, sempre ≥ 0, com a linha da média ½ b ω² A² tracejada; acima, mini-bancada com a água do cilindro esquentando (só a opacidade de um véu HEAT sobre a água pulsa de 15 % a 30 %, sem partículas).
**Coluna:**
- B1-3.1 `x = A cos(ωt − δ)` [ensina]
- B1-3.2 `v = −ω A sen(ωt − δ)` [mecânica]
- B1-3.3 `b v² = b ω² A² sen²(ωt − δ)` [mecânica]
- B1-3.4 `⟨b v²⟩ = ½ b ω² A²` [mecânica] (½ voa do B1-2.2, guardado no canto)

**Fala:**
[thoughtful] **No regime estacionário, o bloco faz um cosseno no ritmo do motor, com a amplitude e o atraso que a gente já sabe calcular.** **Derivando, a velocidade é menos ômega vezes a amplitude vezes o seno.**
[thoughtful] **Elevando ao quadrado, a potência do amortecedor fica a constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado vezes seno ao quadrado.** Repara que ela nunca é negativa: o amortecedor só tira, nunca devolve. **Na média, o seno ao quadrado vira meio:** o amortecedor queima, em média, meia constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado, a cada segundo. Esse é o calor que vai para o líquido do cilindro.

---

### B1-4 · quanto o motor deposita (e por que é igual)
**Tela:** à direita da bancada, o **triângulo dos ponteiros** (desenho do T2 refeito aqui, sem citar): cateto horizontal (k − mω²)A azul-gelo/rosa, cateto vertical bωA HEAT, hipotenusa F₀ azul, ângulo δ em arco âmbar. Painel F v(t) (ciano) ao lado do b v²(t) com as duas médias na mesma altura. ✓ da linha 2 do R1 no slot fixo.
**Coluna:**
- B1-4.1 `F v = −F₀ ω A cos ωt · sen(ωt − δ)` [mecânica]
- B1-4.2 `= −F₀ ω A [cos ωt sen ωt · cos δ − cos² ωt · sen δ]` [mecânica]
- B1-4.3 `⟨F v⟩ = −F₀ ω A [0 · cos δ − ½ · sen δ]` [mecânica]
- B1-4.4 `⟨F v⟩ = ½ F₀ ω A sen δ` [ensina]
- B1-4.5 `sen δ = b ω A / F₀` [ensina] (voa do triângulo: cateto do atrito sobre a hipotenusa)
- B1-4.6 `⟨F v⟩ = ½ b ω² A² = ⟨b v²⟩` [ensina] (moldura turquesa)

**Palco:** B1-4.p1 ("No triângulo dos ponteiros") o triângulo se desenha.

**Fala:**
[thoughtful] Agora o lado do motor. **A potência dele é a força do motor vezes a velocidade.** **Abre o seno da diferença:** aparece um pedaço com seno vezes cosseno e um pedaço com cosseno ao quadrado. **Na média, o produto cruzado zera e o cosseno ao quadrado vira meio.**
[thoughtful] **Sobra a potência média do motor: meia força máxima vezes ômega vezes amplitude vezes o seno do atraso.** Esse seno do atraso é tão importante que nos circuitos ele tem nome: fator de potência.
[thoughtful] **No triângulo dos ponteiros**, que a gente desenha aqui, **o cateto do atrito é a constante de amortecimento vezes ômega vezes a amplitude, e a hipotenusa é a força máxima.** Então o seno do atraso é um sobre o outro. **Substituindo, a força máxima cancela e a potência média do motor fica exatamente igual à do amortecedor.**
[thoughtful, emphatic] No regime estacionário, o motor não guarda nada a mais: ele só paga o atrito. Tudo o que entra sai como calor, volta após volta. É o ensino médio dizendo que o atrito vira calor, agora com a conta de quanto.

---

### B1-5 · na ressonância, instante a instante
**Tela:** dois painéis empilhados à esquerda (origem em cruzamentos inteiros, 1 u = 0,5 s): em cima **no ritmo** (ω = ω₀), F v(t) ciano e b v²(t) HEAT que **coincidem** (a curva HEAT desenha por cima da ciano); embaixo **devagar** (ω = 0,5 ω₀), F v(t) com trechos negativos preenchidos em ciano 25 % e a etiqueta `O MOTOR PEGA DE VOLTA`. Barra de energia E(t) ao lado de cada painel: parada no de cima, subindo e descendo no de baixo. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = 3,05).
**Coluna:**
- B1-5.1 `ω = ω₀: x = A sen ω₀t` [ensina] (δ = 90°)
- B1-5.2 `v = ω₀ A cos ω₀t` [mecânica]
- B1-5.3 `F v = F₀ ω₀ A cos² ω₀t` [mecânica]
- B1-5.4 `F₀ = b ω₀ A ⇒ F v = b v²` [ensina] (vale em todo instante)
- B1-5.5 `E = ½ m ω₀² A² cos² ω₀t + ½ k A² sen² ω₀t` / `= ½ k A² (cos² ω₀t + sen² ω₀t) = ½ k A²` [mecânica] (duas sublinhas, mesmo gatilho; k = mω₀²)

**Palco:** B1-5.p2 ("A mola e a inércia trocam energia") a barra de energia do painel de cima se divide em cinética (ciano) e potencial (magenta `#EA63FF`), que trocam de tamanho com a altura total parada; B1-5.p1 ("E fora do ritmo") acende o painel de baixo; B1-5.p3 ("o ensino médio não mostra") entra o selo.

**Fala:**
[thoughtful] E dá para ir além da média. **Bem no ritmo, o atraso é um quarto de volta: o deslocamento vira um seno.** **E a velocidade vira um cosseno, exatamente no passo da força.** **A potência do motor fica cosseno ao quadrado o tempo todo, nunca negativa.**
[thoughtful, emphatic] **E como na ressonância a força máxima é a constante de amortecimento vezes ômega zero vezes a amplitude, o motor entrega, a cada instante, exatamente o que o amortecedor queima.** Olha os dois gráficos: são a mesma curva.
[thoughtful] **E a energia guardada fica parada:** cinética com cosseno ao quadrado, potencial com seno ao quadrado, e como a constante da mola é massa vezes ômega zero ao quadrado, as duas somam meia constante da mola vezes amplitude ao quadrado. **A mola e a inércia trocam energia entre si,** e o motor só cobre o atrito.
[curious] **E fora do ritmo?** Aí a energia guardada sobe e desce, e o motor passa parte de cada volta dando energia e parte pegando de volta. Quanto mais longe do ritmo, mais vai e volta. **É isso que o ensino médio não mostra:** a ressonância é o único ritmo em que o motor nunca recebe energia de volta.

---

### B1-6 · a curva da potência: pico exato
**Tela:** painel ⟨P⟩(ω) grande à esquerda (origem (−7, −2), ω de 0 a 2ω₀ em 6 u, ⟨P⟩ de 0 a 0,25 W em 4 u), curva ciano nascendo da esquerda para a direita (água, D = 2 cm); marca vertical tracejada em ω₀ e o ponto do topo com `0,20 W`. Por um instante, a curva da amplitude A(ω) (laranja fina, escala própria) aparece atrás, com o pico dela um tiquinho à esquerda, e some.
**Coluna:**
- B1-6.1 `⟨P⟩ = ½ b ω² A²` [ensina]
- B1-6.2 `A² = F₀² / [(k − mω²)² + (bω)²]` [ensina]
- B1-6.3 `⟨P⟩ = F₀² b ω² / 2[(k − mω²)² + (bω)²]` [mecânica]
- B1-6.4 `⟨P⟩ = F₀² b / 2[(k/ω − mω)² + b²]` [mecânica] (glyph map: ω² desce dividindo o colchete)
- B1-6.5 `k/ω = mω ⇒ ω = ω₀` [ensina]
- B1-6.6 `P_máx = F₀²/2b = 0,40²/(2 · 0,40) = 0,20 W` [mecânica]

**Palco:** B1-6.p1 ("Olha a curva") a curva ciano começa a nascer.

**Fala:**
[thoughtful] Agora dá para desenhar quanto o motor gasta em cada ritmo. **A potência média é meia constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado.** **E a amplitude ao quadrado do oscilador forçado é a força máxima ao quadrado sobre aquele denominador com a mola, a inércia e o atrito.** **Substituindo, fica essa fração.** Grande, mas não assusta.
[thoughtful] **Agora um truque: divide em cima e embaixo por ômega ao quadrado.** O ômega some de cima e, embaixo, sobra um termo só que depende do ritmo: a constante da mola sobre ômega menos massa vezes ômega.
[thoughtful, emphatic] **Esse termo zera exatamente quando ômega é a frequência natural, e é aí que a potência é máxima.** Sem "quase": o pico da amplitude escorrega um pouquinho para a esquerda, mas o pico da potência fica cravado em ômega zero. **Olha a curva** nascendo da esquerda para a direita. **Na nossa bancada com água, o pico é a força máxima ao quadrado sobre duas vezes a constante de amortecimento: zero vírgula vinte watt.** Um quinto de watt, e é só isso que mantém o bloco balançando quase dezesseis centímetros.

---

### B2-1 · a largura: onde a potência cai à metade
**Tela:** o mesmo painel ⟨P⟩(ω); linha horizontal tracejada em P_máx/2; os dois pontos onde a curva cruza nascem e descem tracejados violeta até o eixo (ω₋ e ω₊); chave violeta entre eles com `Δω`.
**Coluna:**
- B2-1.1 `⟨P⟩ = P_máx/2` [ensina]
- B2-1.2 `2[(mω − k/ω)² + b²] = 4 b²` [mecânica] (cruzando as frações; o quadrado não muda com a ordem)
- B2-1.3 `(mω − k/ω)² = b²  ⇒  mω − k/ω = ± b` [mecânica]
- B2-1.4 `m ω² ∓ b ω − k = 0` [mecânica] (multiplica por ω e passa para o lado esquerdo; o sinal de cima dá ω₊)
- B2-1.5 `ω± = (± b + √(b² + 4mk)) / 2m` [mecânica] (Bhaskara, raiz positiva)
- B2-1.6 `Δω = ω₊ − ω₋ = 2b / 2m = b/m` [ensina] (moldura turquesa)

**Palco:** B2-1.p1 ("metade da altura") a linha de meia potência se desenha.

**Fala:**
[curious] Agora, como medir se um pico é largo ou fino? A convenção mais útil é olhar onde a potência cai **à metade da altura.** É a régua mais usada.
[thoughtful] **Igualando a potência à metade do máximo**, a gente cruza as frações: **o colchete de baixo tem que valer o dobro da constante de amortecimento ao quadrado.** **Então o termo da inércia menos o da mola, ao quadrado, vale a constante de amortecimento ao quadrado: ele mesmo vale mais ou menos a constante de amortecimento.**
[thoughtful] **Multiplicando por ômega, aparecem duas equações do segundo grau,** uma para cada sinal. **Bhaskara nas duas, ficando só com a raiz positiva:** a raiz de baixo e a raiz de cima têm o mesmo pedaço com a raiz quadrada, e só muda o sinal da constante de amortecimento.
[excited] **Então, na hora de subtrair, a raiz quadrada vai embora inteira e a largura do pico fica só a constante de amortecimento sobre a massa.** Exato, sem aproximação nenhuma, e a mola nem aparece: quem decide a largura é o atrito por unidade de massa.

---

### B2-2 · números: água e ar; o centro é a média geométrica
**Tela:** o painel ⟨P⟩(ω) da água fica; entra a curva do ar no mesmo painel, normalizada **pela própria altura** (decisão 5; etiqueta `CADA UMA NA PRÓPRIA ALTURA`), com a faixa de meia potência dela, quatro vezes mais estreita. Valores ω₋, ω₊ escritos no eixo, em violeta.
**Coluna:**
- B2-2.1 `ω₊ · ω₋ = [(b² + 4mk) − b²] / 4m² = k/m = ω₀²` [mecânica]
- B2-2.2 `ÁGUA: Δω = 0,40/0,50 = 0,80 rad/s` [mecânica]
- B2-2.3 `ω₋ = 5,94 rad/s · ω₊ = 6,74 rad/s` [mecânica]
- B2-2.4 `AR: Δω = 0,10/0,50 = 0,20 rad/s` [mecânica]
- B2-2.5 `v_máx = ωA  ⇒  NA MEIA POTÊNCIA: v_máx = (v_máx no pico)/√2 ≈ 71 %` [ensina] (duas sublinhas)

**Palco:** B2-2.p1 ("a curva do ar") entra a curva do ar; B2-2.p2 ("a bancada do começo") linha vertical âmbar tracejada em 0,95 ω₀ com `5 % FORA`, cruzando as duas curvas (dentro da faixa da água, fora da faixa do ar).

**Fala:**
[thoughtful] Um detalhe bonito: **multiplicando a frequência de baixo pela de cima, os pedaços com o atrito se cancelam e sobra ômega zero ao quadrado.** A frequência natural fica no meio do pico, no sentido da média geométrica.
[thoughtful] **Na água, divide o atrito pela massa e dá zero vírgula oitenta radiano por segundo.** **O pico se espalha em volta da frequência natural, de um pouco menos de seis até um pouco mais de seis vírgula sete.** **Agora olha a curva do ar:** **o atrito é um quarto, então a largura é um quarto, zero vírgula vinte.** **É exatamente o que a bancada do começo mostrou:** errar o ritmo em cinco por cento, uns trinta centésimos de radiano por segundo, ainda cai dentro do pico largo da água e já fica fora do pico fino do ar.
[thoughtful] **E como a potência média é proporcional ao quadrado da velocidade máxima, que é ômega vezes a amplitude, metade da potência quer dizer velocidade com setenta e um por cento do máximo.** Por isso muita gente mede a largura de uma ressonância a setenta e um por cento da altura.

---

### B2-3 · largura vezes tempo dá um
**Tela:** dois painéis empilhados à esquerda: em cima, o oscilador **livre** (motor desligado) com a energia caindo, envoltória branca E₀ e^{−(b/m)t} e a marca `37 %` em τ_E (água 1,25 s); embaixo, o pico ⟨P⟩(ω) com Δω. Uma chave liga τ_E (violeta, eixo t) e Δω (violeta, eixo ω). Depois a mesma dupla para o ar (τ_E = 5,0 s, Δω = 0,20). Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`.
**Coluna:**
- B2-3.1 `LIVRE: amplitude ∝ e^{−γt}, γ = b/2m` [ensina]
- B2-3.2 `E ∝ amplitude² ∝ e^{−2γt} = e^{−(b/m)t}` [mecânica]
- B2-3.3 `τ_E = m/b` (água 1,25 s · ar 5,0 s) [mecânica]
- B2-3.4 `Δω · τ_E = (b/m) · (m/b) = 1` [ensina] (moldura turquesa)

**Palco:** B2-3.p1 ("desliga o motor") o motor para e a energia começa a cair.

**Fala:**
[curious] Agora a pergunta do começo. **Desliga o motor e deixa o bloco sozinho.** **Com pouco atrito, a amplitude cai como uma exponencial com taxa gama, que é a constante de amortecimento sobre duas vezes a massa.** **A energia vai com o quadrado da amplitude, então o expoente dobra:** a energia cai com a constante de amortecimento sobre a massa. **E o tempo para a energia cair a trinta e sete por cento é a massa sobre a constante de amortecimento:** um vírgula vinte e cinco segundo na água, cinco segundos no ar.
[excited] **Agora multiplica esse tempo pela largura do pico: dá exatamente um.** [short pause] A mesma razão, constante de amortecimento sobre massa, aparece nos dois lados. Quem demora quatro vezes mais para parar tem um pico quatro vezes mais fino. Essa é a resposta da pergunta do começo, e o ensino médio não mostra: o tempo que um oscilador toca sozinho e a largura da ressonância dele são a mesma informação.

---

### B3-1 · o fator de qualidade: energia guardada contra energia perdida
**Tela (definição com figura própria):** à esquerda, a bancada da água no ritmo; ao lado, um **reservatório** desenhado como barra branca alta (energia guardada, `0,25 J`) e, embaixo dele, a cada volta do motor, uma **fatia HEAT** que sai pela torneira do amortecedor (`0,20 J POR VOLTA`) e uma fatia ciano igual que entra pelo motor (sem partículas: retângulos que deslizam). Contador de voltas.
**Coluna:**
- B3-1.1 `Q = 2π · ENERGIA GUARDADA / ENERGIA PERDIDA POR CICLO` [ensina] (duas sublinhas)
- B3-1.2 `E = ½ k A²` [ensina] (voa do B1-5.5, guardado no canto)
- B3-1.3 `PERDA = ⟨P⟩ · T = ½ b ω₀² A² · 2π/ω₀ = π b ω₀ A²` [mecânica]
- B3-1.4 `ÁGUA: E = ½ · 20 · 0,158² = 0,25 J` [mecânica]
- B3-1.5 `ÁGUA: PERDA = 0,20 W · 0,99 s = 0,20 J` [mecânica]

**Palco:** B3-1.p1 ("o reservatório") a barra de energia vira reservatório e as fatias começam a passar.

**Fala:**
[thoughtful] Então vamos dar nome a essa informação. **Os físicos definem o fator de qualidade como dois pi vezes a energia guardada no oscilador dividida pela energia que ele perde a cada ciclo.** **Pensa num reservatório:** de um lado, quanta energia está guardada balançando; do outro, quanto vaza por volta. Um oscilador bom guarda muito e perde pouco.
[thoughtful] **Na ressonância, a energia guardada é aquela meia constante da mola vezes amplitude ao quadrado, parada no tempo.** **E a perda por ciclo é a potência média vezes o período:** o dois pi sobre ômega zero corta um ômega, e fica pi vezes a constante de amortecimento vezes ômega zero vezes amplitude ao quadrado.
[thoughtful] **Na nossa água, com quase dezesseis centímetros, o reservatório tem zero vírgula vinte e cinco joule.** **E a cada volta saem zero vírgula vinte joule pelo amortecedor**, que o motor repõe. Quase tudo o que está guardado escoa em uma volta: a água é um oscilador bem ruinzinho.

---

### B3-2 · a conta do Q
**Tela:** o reservatório fica no canto; a coluna faz a conta; no fim, duas etiquetas Q nas bancadas (ÁGUA `Q = 7,9`, AR `Q = 31,6`), em moldura turquesa.
**Coluna:**
- B3-2.1 `Q = 2π · ½ k A² / (π b ω₀ A²)` [mecânica]
- B3-2.2 `Q = k / (b ω₀)` [mecânica] (glyph map: 2π·½ com π vira 1; A² cancela riscado)
- B3-2.3 `k = m ω₀²  ⇒  Q = m ω₀ / b` [mecânica]
- B3-2.4 `Q = √(k m) / b` [ensina] (moldura turquesa)
- B3-2.5 `ÁGUA: Q = √(20 · 0,50) / 0,40 = √10 / 0,40 = 7,9` [mecânica]
- B3-2.6 `AR: Q = √10 / 0,10 = 31,6` [mecânica]

**Fala:**
[thoughtful] **Monta a fração** com as duas coisas. **O dois pi com o pi e o meio se cancelam, e a amplitude ao quadrado sai de cima e de baixo:** sobra a constante da mola sobre a constante de amortecimento vezes ômega zero. **Trocando a constante da mola por massa vezes ômega zero ao quadrado, um ômega cancela:** o fator de qualidade é massa vezes ômega zero sobre a constante de amortecimento.
[thoughtful, emphatic] **Ou, escrito só com o que a gente mede na bancada: raiz da constante da mola vezes a massa, sobre a constante de amortecimento.** Mola dura e bloco pesado guardam energia; amortecedor forte joga fora.
[thoughtful] **Na água, essa conta fecha em sete vírgula nove.** **No ar, com um quarto do atrito, sobe para trinta e um vírgula seis: quatro vezes mais.** Um número puro, sem unidade, que vai responder tudo o que a gente viu.

---

### B3-3 · as três caras do Q
**Tela:** **um palco grande por vez** à esquerda (troca no gatilho de cada cara, o anterior sai inteiro antes de o novo nascer; fica só uma miniatura de 1 u no canto inferior esquerdo como lembrete), cada um ganha a etiqueta `Q` na moldura: (1) **ALTURA**: A(ω) com as marcas A(0) = 2 cm e A(ω₀) = 15,8 cm (água, D = 2 cm); (2) **LARGURA**: ⟨P⟩(ω) com ω₀ e Δω; (3) **TEMPO**: oscilação livre com o contador de idas e voltas e a envoltória e^{−γt} caindo a `4 %` na volta Q (água ≈ 8; o ar ≈ 32 aparece em seguida na mesma escala de voltas). ✓ da linha 1 do R1 no slot fixo (`MÁXIMA QUANTO? Q VEZES`).
**Coluna:**
- B3-3.1 `Q = A(ω₀)/A(0) = (F₀/bω₀) / (F₀/k) = k/(bω₀)` [mecânica]
- B3-3.2 `ÁGUA: 15,8 cm / 2 cm = 7,9` [mecânica]
- B3-3.3 `Q = ω₀ / Δω = ω₀ / (b/m) = m ω₀ / b` [mecânica]
- B3-3.4 `ÁGUA: 6,32 / 0,80 = 7,9` [mecânica]
- B3-3.5 `γ · Q T₀ = (ω₀/2Q) · (Q · 2π/ω₀) = π` [mecânica]
- B3-3.6 `EM Q IDAS E VOLTAS: amplitude × e^{−π} ≈ 4 %` [ensina]

**Palco:** B3-3.p1 ("Primeira cara") nasce o painel da altura; B3-3.p2 ("Segunda cara") o da largura; B3-3.p3 ("terceira cara") o do tempo.

**Fala:**
[curious] **Primeira cara: altura.** Olha o primeiro painel. **A amplitude no ritmo dividida pela amplitude bem devagar dá, de novo, a constante da mola sobre a constante de amortecimento vezes ômega zero. É o fator de qualidade.** **Na bancada com curso de dois centímetros, o pico era quase dezesseis: sete vírgula nove vezes mais.** A ressonância multiplica o curso da mão exatamente por Q. É a resposta do "máxima quanto".
[thoughtful] **Segunda cara: largura.** Agora o segundo painel. **A frequência natural dividida pela largura do pico também é massa vezes ômega zero sobre a constante de amortecimento.** **Divide a frequência natural pela largura na água e cai, de novo, em sete vírgula nove.** Um oscilador com Q igual a mil tem um pico com um milésimo da frequência de largura.
[thoughtful] E a **terceira cara: o tempo.** Volta para o oscilador sozinho. **Quanto o oscilador livre decai durante Q idas e voltas? Gama vezes Q períodos dá exatamente pi.** **Então, depois de Q idas e voltas, a amplitude cai para a exponencial de menos pi, cerca de quatro por cento.** Água, Q quase oito: oito idas e voltas e acabou. Ar, Q trinta e dois: trinta e duas idas e voltas. É exatamente o contador do começo.

---

### B3-4 · "quando apropriado": Q grande, Q pequeno
**Tela:** à esquerda, tabela em 4 colunas (Q · perda real no 1º ciclo livre · 2π/Q · ω_pico/ω₀), linhas nascendo uma por vez: `100 · 6,1 % · 6,3 % · 1,000`, `31,6 · 18 % · 20 % · 1,000`, `7,9 · 55 % · 79 % · 0,996`, `1 · 100 % · 628 % · 0,71`. Embaixo, régua horizontal de Q (escala log, 0,3 a 100) com marcas `½ CRÍTICO`, `0,71 SEM PICO`, `ÁGUA 7,9`, `AR 31,6`, faixa turquesa `Q GRANDE: TUDO BATE` a partir de ~10. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`.
**Coluna:**
- B3-4.1 `γ / ω₀ = (b/2m) / ω₀ = 1/(2Q)` [mecânica]
- B3-4.2 `ω_d = ω₀ √(1 − 1/4Q²)` [mecânica]
- B3-4.3 `ω_pico = ω₀ √(1 − 1/2Q²)` [mecânica]
- B3-4.4 `CRÍTICO: Q = ½ · SEM PICO: Q ≤ 1/√2 ≈ 0,71` [ensina]
- B3-4.5 `LARGURA: Δω = ω₀/Q VALE SEMPRE` [ensina]

**Palco:** B3-4.p1 ("olha a tabela") a tabela começa a nascer; B3-4.p2 ("Com Q oito, já desvia") a linha da água acende em turquesa; B3-4.p3 ("passa de uns dez") acende a faixa `Q GRANDE: TUDO BATE` na régua.

**Fala:**
[curious] Agora o "quando apropriado" do nome. **A razão entre gama e ômega zero é um sobre duas vezes Q.** Com isso, tudo o que o atrito faz vira uma conta com Q. **A frequência da oscilação livre fica um pouco abaixo da natural,** **e o pico da amplitude também: os dois desvios caem com o inverso do fator de qualidade ao quadrado.** Na água, com o Q perto de oito, isso dá menos de meio por cento. Invisível.
[thoughtful] **Mas desce o Q. Em um meio, é o amortecimento crítico: não oscila mais. Abaixo de zero vírgula setenta e um, a amplitude nem tem pico.**
[thoughtful] **Olha a tabela:** com Q cem ou trinta, a perda real por ciclo praticamente bate com dois pi sobre Q. **Com Q oito, já desvia:** com motor, a conta do reservatório é exata; sem motor, a energia cai bastante dentro de uma única volta, e a perda real fica menor que dois pi sobre Q. **Só quando o fator de qualidade passa de uns dez,** bem acima de dois pi, a fração por volta fica pequena e as três caras dizem a mesma coisa. Com Q um, não faz sentido nenhum contar idas e voltas.
[thoughtful, emphatic] **O que sobrevive sempre é a largura: a largura do pico de potência é ômega zero sobre Q para qualquer atrito.** Por isso a gente diz que o fator de qualidade é uma régua para oscilador bom. De uns dez para cima, as três caras dizem a mesma coisa, e é aí que ele vira a nota de um oscilador.

---

### B4-1 · perto do pico, todo oscilador tem a mesma forma
**Tela:** painel ⟨P⟩(ω) do ar (Q = 31,6), com o eixo em ω − ω₀; a lorentziana (ciano tracejada) desenha por cima da exata (ciano cheia) e as duas coincidem perto do pico; erro na meia potência `0,8 %` no ar, `3,2 %` na água (etiquetas pequenas).
**Coluna:**
- B4-1.1 `k/ω − mω = m(ω₀² − ω²)/ω = m(ω₀ − ω)(ω₀ + ω)/ω` [mecânica]
- B4-1.2 `ω ≈ ω₀:  ≈ 2m(ω₀ − ω)` [mecânica] (chave: (ω₀ + ω)/ω ≈ 2)
- B4-1.3 `⟨P⟩ ≈ P_máx · (b/2m)² / [(ω − ω₀)² + (b/2m)²]` [mecânica]
- B4-1.4 `MEIA POTÊNCIA: ω₀ ± b/2m` [ensina]

**Fala:**
[thoughtful] Para quem trabalha com Q grande, existe uma versão mais simples da curva. **O termo da mola e da inércia é a massa vezes ômega zero ao quadrado menos ômega ao quadrado, sobre ômega, e a diferença de quadrados abre em soma vezes diferença.** **Perto do pico, a soma sobre ômega é praticamente dois:** fica duas vezes a massa vezes a distância até o pico.
[thoughtful] **A potência vira o máximo vezes uma fração com a distância até o pico ao quadrado mais meia largura ao quadrado.** **Metade da potência exatamente a meia largura de cada lado.** Essa forma tem nome: na óptica é a curva lorentziana, e na física nuclear é o pico de Breit-Wigner. Um átomo absorvendo luz, um núcleo capturando um nêutron, uma antena, a nossa bancada: perto da ressonância, todo mundo desenha a mesma curva, e só dois números mudam, onde fica o pico e quão largo ele é.

---

### B4-2 · a cordilheira da ressonância (Three.js; decisão 2)
**Tela:** superfície ⟨P⟩(ω, b) em Three.js (ciano translúcido sobre a retícula, ω/ω₀ de 0,6 a 1,4, b de 0,10 a 2,0 kg/s, altura real F₀²b ω²/2[…], cortada no topo do ar), com as duas **linhas de meia potência** pintadas em violeta na superfície e a crista em branco fino. Câmera em três posições, parando em cada uma: (1) **de frente** (eixo b para dentro da tela): a família de picos, os do fundo mais baixos e largos; (2) **de lado**: a crista descendo como 1/b; (3) **de cima**: as duas linhas violeta abrindo em cunha, com a distância entre elas crescendo em linha reta com b. Na parada de cima, o Manim põe a régua `Δω = b/m` entre as linhas (alinhamento ≤ 2 px pelo `timeline.json`).
**Coluna:**
- B4-2.1 `ω± = √(ω₀² + (b/2m)²) ± b/2m` [ensina]
- B4-2.2 `ω₊ − ω₋ = b/m` [ensina] (voa do B2-1.6)

**Palco:** B4-2.p1 ("de frente") câmera de frente; B4-2.p2 ("de lado") câmera de lado; B4-2.p3 ("de cima") câmera de cima.

**Fala:**
[curious] Junta todos os amortecedores possíveis numa figura só. Para cada constante de amortecimento, a curva da potência; enfileirando as curvas, nasce uma cordilheira. **Olhando de frente,** é a família de picos: os de pouco atrito na frente, altos e finos; os de muito atrito atrás, baixos e largos.
[thoughtful] **De lado,** a crista desce: a altura do pico é a força máxima ao quadrado sobre duas vezes a constante de amortecimento.
[thoughtful, emphatic] **E de cima, as duas linhas de meia potência abrem em cunha.** **Elas ficam nessa fórmula,** com a frequência natural e meia largura, **e a distância entre as duas cresce em linha reta com o atrito: a constante de amortecimento sobre a massa,** em qualquer ponto da cordilheira. A largura não depende da mola nem do motor.

---

### B4-3 · rádio: seletividade
**Tela:** à esquerda, régua de frequência do AM (900 a 1.100 kHz) com estações a cada 10 kHz (tracinhos turquesa); duas curvas de sintonia na mesma régua: Q = 50 (largura 20 kHz: as vizinhas entram com metade da potência, três estações) e Q = 200 (largura 5 kHz: as vizinhas caem a 6 %, uma estação). Embaixo, a "tradução" mecânica ↔ elétrica em duas colunas com setas finas (`m → L`, `b → R`, `k → 1/C`), com ícones de bobina, resistor e capacitor. ✓ da linha 3 do R1.
**Coluna:**
- B4-3.1 `Q = f₀ / Δf` [ensina]
- B4-3.2 `AM: 1.000 kHz / 10 kHz ⇒ Q ≳ 100` [mecânica]
- B4-3.3 `m → L · b → R · k → 1/C` [ensina]
- B4-3.4 `Q = √(k m)/b → Q = (1/R) √(L/C)` [mecânica]

**Palco:** B4-3.p1 ("as estações") a régua de estações se desenha.

**Fala:**
[curious] E por que alguém quer um pico fino? Por causa do rádio. **A largura em frequência é a frequência da estação dividida pelo Q:** o dois pi corta em cima e embaixo, então vale direto em hertz. **As estações de AM ficam a dez quilohertz uma da outra, perto de mil quilohertz.** Para escutar uma e deixar a vizinha de fora, **a largura tem que ser menor que dez quilohertz: Q de cem para cima.** Com Q cinquenta, as vizinhas entram com metade da potência. É a sintonia do ensino médio, com a conta de quão fino o pico precisa ser.
[thoughtful] **E o rádio não tem mola: ele tem bobina, resistor e capacitor, e a equação é a mesma: a bobina faz o papel da massa, o resistor o do amortecedor, e o inverso do capacitor o da mola.** **O fator de qualidade do circuito sai da mesma conta: um sobre a resistência vezes a raiz da indutância sobre a capacitância.** Esse circuito a gente vai ver no módulo de circuitos de corrente alternada.

---

### B4-4 · o preço da seletividade
**Tela:** três fichas lado a lado, cada uma com ícone 2D simples, a régua de Q e um mini x(t) livre: **SUSPENSÃO** (Q ≈ ½: volta de uma vez, pico nenhum, responde a qualquer buraco), **BANCADA COM ÁGUA** (Q 7,9), **CRISTAL DE QUARTZO 32.768 Hz** (Q na casa das dezenas de milhares, ordem de grandeza: toca por milhares de voltas, aceita um ritmo só). Linha de baixo: `PICO FINO ⇔ DEMORA PARA RESPONDER E PARA PARAR`. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`.
**Coluna:**
- B4-4.1 `Δω · τ_E = 1` [ensina] (voa do B2-3.4)
- B4-4.2 `QUARTZO: 32.768 Hz = 2¹⁵` [ensina]
- B4-4.3 `SUSPENSÃO: Q ≈ ½` [ensina]

**Palco:** B4-4.p1 ("um Q na casa das dezenas de milhares") a régua de Q da ficha do quartzo corre até o fim da escala.

**Fala:**
[thoughtful] Mas existe um preço, e ele está naquela conta de largura vezes tempo dar um. **Pico fino quer dizer tempo longo:** um oscilador muito seletivo demora para começar a responder e demora para parar.
[thoughtful] **O relógio de quartzo aproveita isso: o cristal vibra trinta e duas mil setecentas e sessenta e oito vezes por segundo, que é dois elevado a quinze,** **e tem um Q na casa das dezenas de milhares.** Ele só aceita um ritmo e guarda esse ritmo volta após volta: é por isso que ele marca bem a hora.
[thoughtful] **Já a suspensão do carro quer o contrário: Q perto de meio, o crítico.** Ela tem que responder a qualquer buraco, de qualquer tamanho, e parar logo. Um alto-falante também quer Q baixo, senão ele zumbe numa nota só. Nenhum é melhor: cada oscilador escolhe o Q do trabalho que tem que fazer.

---

### S1 · síntese
**Tela:** limpa (retícula). À esquerda, o painel ⟨P⟩(ω) com Δω e, ao lado, as duas bancadas do gancho com as etiquetas `Q = 7,9` e `Q = 31,6`; à direita, a coluna.
**Coluna:**
- S.1 `⟨F v⟩ = ⟨b v²⟩ = ½ b ω² A²` [ensina]
- S.2 `Δω = b/m · Δω · τ_E = 1` [ensina]
- S.3 `Q = m ω₀/b = A(ω₀)/A(0) = ω₀/Δω` [ensina]

**Fala:**
[calm, satisfied] Então, a pergunta do começo. **No regime estacionário, o motor só paga o atrito: a potência que ele entrega é exatamente a que o amortecedor queima, e na ressonância isso vale a cada instante.** **O pico dessa potência fica cravado na frequência natural, e a largura dele é a constante de amortecimento sobre a massa, o mesmo número que diz quão depressa a energia de um oscilador livre vai embora.** **E o fator de qualidade junta tudo: ele é a altura do pico em relação ao curso do motor, a frequência natural em larguras e o número de idas e voltas até o oscilador se calar.** Quem demora a parar é exigente com o ritmo porque guarda muito e perde pouco, e isso é uma coisa só.

---

### S2 · CTA e desafio (decisão 6)
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): um diapasão em 2D simples com a etiqueta `440 Hz · Q = 1.000`, uma envoltória que cai e a pergunta `QUANTAS IDAS E VOLTAS ATÉ A ENERGIA CAIR A 37 %? E EM QUANTO TEMPO?` com `RESPONDA NOS COMENTÁRIOS`. Resposta não dita (Q/2π ≈ 159 idas e voltas, τ_E = Q/ω₀ ≈ 0,36 s). A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se agora você entende por que quem demora a parar é exigente com o ritmo, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que sintonizar rádio é só girar um botão.
[curious] E fica um desafio. **Um diapasão de quatrocentos e quarenta hertz tem fator de qualidade mil.** Quantas idas e voltas ele faz até a energia cair a trinta e sete por cento, e quanto tempo isso dura? Deixa a conta nos comentários.
[happy] Até a próxima!

---

## (c) Matemática linha a linha

Tudo abaixo está conferido em `verificacao/verifica_22t3.py` (sympy + scipy, **69/69 OK**, saída em `saida.txt`); o número do item do script vem entre colchetes.

**Hipóteses.** Atrito viscoso linear (−b v); mola ideal (Hooke) e pequenas oscilações; força senoidal F = F₀ cos ωt; motor impõe o suporte (F₀ = kD, como no EP. 07); amortecedor preso ao chão; regime estacionário (transiente morto) em todo o bloco 1 e na definição de Q; oscilador livre subcrítico no B2-3 e B3-3.

**1. Balanço de energia** [1]
- E = ½ m v² + ½ k x²
- dE/dt = m v (dv/dt) + k x (dx/dt) = m v ẍ + k x v
- dE/dt = v (m ẍ + k x)
- da equação: m ẍ + k x = F − b v
- **dE/dt = F v − b v²** (potência do motor − potência do amortecedor; Moysés (4.5.2)–(4.5.3); Sears 13.45 com F = 0)

**2. Médias de um ciclo** [2, 2b, 2c]
- cos² + sen² = 1 em todo instante; cos² e sen² são o mesmo gráfico deslocado de T/4 ⇒ médias iguais ⇒ ⟨cos²⟩ = ⟨sen²⟩ = ½ (Moysés (4.2.5) e Fig. 4.2)
- sen ωt cos ωt = ½ sen 2ωt ⇒ ⟨sen ωt cos ωt⟩ = 0

**3. Potência média do amortecedor** [3b]
- x = A cos(ωt − δ) ⇒ v = −ωA sen(ωt − δ)
- b v² = b ω² A² sen²(ωt − δ) ≥ 0
- **⟨b v²⟩ = ½ b ω² A²** (Moysés (4.5.8))

**4. Potência média do motor** [3, 4, 4b]
- F v = −F₀ ω A cos ωt · sen(ωt − δ)
- sen(ωt − δ) = sen ωt cos δ − cos ωt sen δ
- F v = −F₀ ω A [cos ωt sen ωt · cos δ − cos² ωt · sen δ]
- ⟨F v⟩ = −F₀ ω A [0 · cos δ − ½ · sen δ] = **½ F₀ ω A sen δ** (Moysés (4.5.13), "fator de potência")
- triângulo dos ponteiros (catetos (k − mω²)A e bωA, hipotenusa F₀): **sen δ = bωA/F₀**
- ⟨F v⟩ = ½ F₀ ω A · bωA/F₀ = **½ b ω² A² = ⟨b v²⟩** (Moysés (4.5.7): "a potência média fornecida é igual à potência média dissipada")

**5. Ressonância instante a instante** [9, 9b]
- ω = ω₀ ⇒ δ = 90° ⇒ x = A sen ω₀t, v = ω₀A cos ω₀t (v em fase com F; Moysés p. 87)
- F v = F₀ ω₀ A cos² ω₀t ≥ 0; b v² = b ω₀² A² cos² ω₀t
- A(ω₀) = F₀/(bω₀) ⇒ F₀ = bω₀A ⇒ **F v = b v² em todo instante**
- E = ½ m ω₀² A² cos² ω₀t + ½ k A² sen² ω₀t; k = mω₀² ⇒ **E = ½ k A², constante**
- fora do ritmo: ⟨E⟩ = ¼ m (ω² + ω₀²) A² [10] (Moysés (4.5.16)); a energia instantânea oscila com 2ω e F v tem trechos negativos (Moysés: "para γ → 0, a potência absorvida em metade do ciclo é devolvida na outra metade")

**6. Curva da potência e pico exato** [5, 5b, 6, 6b, 6c]
- ⟨P⟩ = ½ b ω² A², A² = F₀²/[(k − mω²)² + (bω)²]
- ⟨P⟩ = F₀² b ω² / 2[(k − mω²)² + (bω)²] (Moysés (4.5.9) com γ = b/m)
- ÷ ω² em cima e embaixo: **⟨P⟩ = F₀² b / 2[(k/ω − mω)² + b²]**
- o único termo que depende de ω é (k/ω − mω)², mínimo (zero) em k/ω = mω ⇒ **ω = √(k/m) = ω₀, exato** (Moysés: "passa por um máximo precisamente na ressonância")
- **P_máx = F₀²/(2b)** (Moysés (4.5.11): Q F₀²/2mω₀ = F₀²/2b ✔)
- bancada (água, D = 2 cm): F₀ = 20 · 0,020 = 0,40 N ⇒ P_máx = 0,16/0,80 = **0,20 W** [N5]

**7. Largura na meia potência** [7–7f]
- ⟨P⟩ = P_máx/2 ⇒ F₀²b/2[(k/ω − mω)² + b²] = F₀²/4b ⇒ 2[(k/ω − mω)² + b²] = 4b²
- (k/ω − mω)² = b² ⇒ k/ω − mω = ±b
- × ω: k − mω² = ±bω ⇒ **mω² ± bω − k = 0**
- Bhaskara, raiz positiva: **ω± = (±b + √(b² + 4mk))/2m**
- **Δω = ω₊ − ω₋ = 2b/2m = b/m** (exato, qualquer b; Moysés (4.4.14) Δω = γ_Moysés = b/m ✔, onde ele obtém pela aproximação de Q ≫ 1)
- ω₊ · ω₋ = [(b² + 4mk) − b²]/4m² = **k/m = ω₀²** (ω₀ é a média geométrica)
- forma equivalente (usada no Three.js): ω± = √(ω₀² + (b/2m)²) ± b/2m
- velocidade: ⟨P⟩ = ½ b (ωA)² ⇒ meia potência ⇔ **ωA = (ωA)_máx/√2 ≈ 71 %** [8]
- números [N9, N10]: água Δω = 0,40/0,50 = 0,80 rad/s, ω₋ = 5,937, ω₊ = 6,737, ω₊ω₋ = 40,0 ✔; ar Δω = 0,20 rad/s, ω₋ = 6,225, ω₊ = 6,425

**8. Largura × tempo** [15, 15b, N12]
- livre subcrítico: amplitude ∝ e^{−γt}, γ = b/2m
- E ∝ amplitude² ∝ e^{−2γt} = e^{−(b/m)t} (média por ciclo, Q grande; Moysés (4.2.8))
- **τ_E = m/b** (Moysés (4.2.9) τ_d = 1/γ_Moysés) — água 1,25 s, ar 5,0 s
- **Δω · τ_E = (b/m)(m/b) = 1** (Moysés p. 84: "a semilargura do pico… é o inverso do tempo de decaimento das oscilações livres")

**9. Fator de qualidade** [11, 11b, N6–N8]
- definição (Moysés (4.2.12) e (4.5.18); Feynman (24.7)): **Q = 2π · E_guardada / E_perdida por ciclo**
- na ressonância: E = ½ k A² (constante, item 5); perda por ciclo = ⟨P⟩ · T = ½ b ω₀² A² · 2π/ω₀ = π b ω₀ A²
- Q = 2π · ½ k A² / (π b ω₀ A²) = k/(bω₀)
- k = mω₀² ⇒ **Q = m ω₀/b = √(km)/b**
- água: E = ½ · 20 · 0,1581² = 0,250 J; perda = 0,20 W · 0,9934 s = 0,1987 J; 2π · 0,250/0,1987 = 7,91 = √10/0,40 ✔ [N2, N8]; ar: √10/0,10 = 31,6 [N3]
- para Q grande vale o mesmo para o oscilador livre (Moysés (4.2.13): Q = ω₀/γ_Moysés = mω₀/b ✔); a forma geral do forçado, Q(ω) = ½(ω/ω₀ + ω₀/ω)·mω₀/b (Moysés (4.5.19)), dá Q em ω₀ [14]

**10. As três caras** [12, 13, 15c, Q4]
- altura: A(ω₀)/A(0) = (F₀/bω₀)/(F₀/k) = k/(bω₀) = **Q** (Moysés (4.4.13)); água 15,81 cm / 2 cm = 7,91 [N4]
- largura: ω₀/Δω = ω₀/(b/m) = **Q** (Feynman §23-2); água 6,325/0,80 = 7,91 [N11]
- tempo: γ · (Q T₀) = (ω₀/2Q)(Q · 2π/ω₀) = **π** ⇒ em Q idas e voltas a amplitude cai a e^{−π} = 4,3 % (água: 7,9 voltas) [Q4]; equivalente: Q = ω₀ τ_E (Moysés (4.2.14))

**11. "Quando apropriado"** [16–16d, Q1–Q3]
- γ/ω₀ = (b/2m)/ω₀ = 1/(2Q)
- ω_d = ω₀ √(1 − 1/4Q²); ω_pico(A) = ω₀ √(1 − 1/2Q²)
- crítico b = 2√(km) ⇒ **Q = ½**; pico de A some em b = √(2km) ⇒ **Q = 1/√2 ≈ 0,71** (Sears Fig. 13.28 "se b ≥ √(2km), o pico desaparece")
- água (Q 7,9): ω_d 0,2 % e ω_pico 0,4 % abaixo de ω₀
- tabela (oscilador livre; perda real no 1º ciclo = 1 − e^{−2γT_d}):

| Q | perda real no 1º ciclo | 2π/Q | ω_d/ω₀ | ω_pico/ω₀ |
|---|---|---|---|---|
| 100 | 6,1 % | 6,3 % | 1,0000 | 1,0000 |
| 31,6 (ar) | 18,0 % | 19,9 % | 0,9999 | 0,9997 |
| 7,9 (água) | 55 % | 79 % | 0,9980 | 0,9960 |
| 2 | 96 % | 314 % | 0,968 | 0,935 |
| 1 | ≈ 100 % | 628 % | 0,866 | 0,707 |
| 0,71 | — | — | 0,707 | 0 (sem pico) |
| 0,5 | crítico | — | 0 | 0 |

- leitura: Δω = ω₀/Q é exato para qualquer Q; a leitura "por ciclo" do oscilador livre só vale para Q grande (Moysés: "≫ 1, pela hipótese do amortecimento fraco"; Feynman: "se Q é muito grande, todas as definições estão em concordância")

**12. Lorentziana** [17, 17b, L1]
- k/ω − mω = m(ω₀² − ω²)/ω = m(ω₀ − ω)(ω₀ + ω)/ω
- ω ≈ ω₀ ⇒ (ω₀ + ω)/ω ≈ 2 ⇒ k/ω − mω ≈ 2m(ω₀ − ω)
- ⟨P⟩ ≈ F₀² b / 2[4m²(ω − ω₀)² + b²] = **P_máx · (b/2m)² / [(ω − ω₀)² + (b/2m)²]** (Moysés (4.5.12); lorentziana / Breit-Wigner)
- meia potência em ω₀ ± b/2m ⇒ largura b/m ✔; erro na meia potência: água 3,2 %, ar 0,8 %

**13. Rádio e RLC** [18, R1, R2]
- Q = ω₀/Δω = f₀/Δf
- AM: estações a cada 10 kHz perto de 1.000 kHz ⇒ Δf ≲ 10 kHz ⇒ Q ≳ 100 (FM: 200 kHz perto de 100 MHz ⇒ Q ≳ 500, fica fora da fala)
- dicionário m → L, b → R, k → 1/C (Feynman Tabela 23-1): Q = √(km)/b → **(1/R)√(L/C)** (Feynman: Q = ω₀L/R ✔)

**14. Gancho** [G1–G4], bancadas com D = 0,5 cm (F₀ = 0,10 N)
- no ritmo: água 3,95 cm, ar 15,81 cm (razão = 31,6/7,9 = 4 = razão dos Q)
- ω = 0,95 ω₀: água 3,23 cm (81,7 % do pico), ar 4,90 cm (31,0 %); EDO completa integrada até o estacionário confere os dois
- soltas de 10 cm, depois de 8 idas e voltas: água 0,41 cm (4 %), ar 4,52 cm (45 %), simulado
- no layout da bancada (1 u = 12 cm) o maior deslocamento é 15,8 cm = 1,32 u, o mesmo máximo já conferido sem colisão no EP. 07

**Plausibilidade.** 0,20 W para manter 0,25 J balançando ✔ (bancada de mesa); Q 8 na água e 32 no ar ✔ (ordem de um sistema massa-mola de laboratório); rádio AM Q ~ 100 ✔ (circuito LC de sintonia); quartzo 32.768 Hz = 2¹⁵ ✔ (fato); Q do quartzo "na casa das dezenas de milhares" é ordem de grandeza, sem número exato na tela (decisão 7); suspensão crítica Q = ½ ✔ (derivado da definição).

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | Conteúdo | Entra? | Onde / por quê |
|---|---|---|---|
| Moysés §4.2(a) "Fator de mérito" (p. 75) | ΔĒ = γĒτ; Q = 2π·armazenada/dissipada por ciclo; Q = ω₀/γ; Q = 2πτ_d/τ; ≫ 1 por hipótese; circuitos | **Entra** | B3-1 (definição com figura), B3-3 (terceira cara), B3-4 (≫ 1). Energia média e^{−γt} e τ_d (p. 73–75) são do 2.2-T1: aqui só a linha de recapitulação do B2-3 |
| Moysés §4.2(b)–(c) | supercrítico e crítico | Fora | 2.2-T1. Aqui só "crítico ⇔ Q = ½" (B3-4, B4-4) |
| Moysés §4.3 | forçado sem atrito, batimento, crescimento linear | Fora | 2.2-T2 |
| Moysés §4.4(a) | solução estacionária, A²(ω), φ(ω) | Usado como dado | A(ω) e o triângulo entram prontos no B1-3/B1-4/B1-6 (dedução é do 2.2-T2) |
| Moysés §4.4(b) (p. 82–84) | aproximação perto de ω₀ (4.4.9)–(4.4.11), Fig. 4.8, A_máx, **A(ω₀)/A(0) = Q**, **Δω = γ = 1/τ_d**, α = ω/ω₀, Fig. 4.9 por Q, Δα = 1/Q, pico abaixo de α = 1 | **Entra** | B3-3 (altura e largura), B2-3 (Δω·τ = 1), B4-1 (aproximação), B3-4 (pico abaixo, sem pico para Q pequeno). A Fig. 4.9 aparece como a família do A1 e a cordilheira do B4-2. Diferença didática: a largura sai **exata** pela meia potência (item 7) em vez da aproximação do Moysés; a aproximação entra depois, como lorentziana |
| Moysés §4.4(b) transiente (4.4.17), Fig. 4.10 | transiente | Fora | 2.2-T2 |
| Moysés "Exemplos" (p. 85) | circuito ressonante, sintonia, seletividade ∝ Q, elétrons e luz, absorção, dispersão | **Entra** parcial | B4-3 (rádio, seletividade, RLC). Absorção e dispersão da luz: só a frase do átomo no B4-1; o resto fica para a Física IV (ótica) |
| Moysés §4.5 (p. 85–88) | balanço dE/dt = −mγẋ² + P; P = Fẋ; estacionário; energia instantânea oscila com 2ω; ⟨dE/dt⟩ = 0; P̄ = mγ⟨ẋ²⟩; devolução no meio ciclo; P̄(ω) com máximo exato; lorentziana / Breit-Wigner; fator de potência; F em fase com ẋ; Ē = ¼m(ω² + ω₀²)A²; Q do forçado (4.5.18)–(4.5.19) | **Entra inteira** | B1-1 a B1-6, B3-1, B4-1. (4.5.16) e (4.5.19) estão na verificação [10, 14] e na fala só como "fora do ritmo a energia sobe e desce"; a fórmula geral Q(ω) fica para o 2.2-E1 (vale como exercício) |
| Moysés §4.6 | oscilações acopladas, modos normais | Fora | outro tópico do atlas (acopladas), não é do 2.2 |
| Moysés Problemas cap. 4 | P.2 (Q = 10, energia cai a 4× a cinética), P.10 (pico exato de A e de ωA) | Fora / já usado | P.2 é aplicação direta do Q: **2.2-E1**. P.10 foi feito no 2.2-T2; aqui só o "a velocidade tem pico exato" vira o pico exato da potência (B1-6) |
| Sears §13.7 "Energia em oscilações amortecidas" (p. 66) | dE/dt = −bv², potência do amortecimento, análogo elétrico | Usado | B1-1 (com o termo do motor somado); a dedução sem motor é do 2.2-T1 |
| Sears §13.8 (p. 67–68) | Fig. 13.28 mais largo e mais baixo com b, altura ∝ 1/b, b ≥ √(2km) sem pico, sintonia do rádio, aplicações | **Entra** a parte da largura | A1 (família), B1-6 (P_máx ∝ 1/b), B3-4 (sem pico ⇔ Q ≤ 0,71), B4-3 (rádio). Joaninha, cão, ponte, avião, carro numa rotação, alto-falante barato: já usados ou recusados no 2.2-T2 (o alto-falante volta só como "Q baixo" no B4-4) |
| Sears Teste de compreensão 13.8 | longe da ressonância, fraco × forte | **Entra** implícito | H1 e B2-2: fora do pico o atrito quase não importa (no gancho a 5 % já é "dentro" do pico da água); pode virar pergunta do 2.2-E1 |
| Sears 13.61, 13.63 | b a partir do decaimento; A₁ com 3b₁ e b₁/2 | Fora | 2.2-E1 (13.63 é Q ∝ 1/b direto) |
| Sears cap. 16.5 e cap. 31.5 | ressonância no tubo, ressonância em circuitos CA | Fora | módulo de som (2.6) e Física III (3.13): no B4-3 só "vamos ver no módulo de circuitos de corrente alternada" |
| Feynman §23-2, 23-3, 23-4; §24-1 | Δω = γ, Q = ω₀/γ, Q = 1.000, Tabela 23-1, ressonância na natureza (alargamento), Q = 2π·energia/trabalho por ciclo, "Q só é útil se grande" | Consulta | B3-3 (Q = 1.000 ⇒ um milésimo), B4-3 (tabela de tradução), B3-4 (frase das definições que concordam). Marés atmosféricas, NaCl, Mössbauer: fora (bonitos, mas dispersam a ideia única) |

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

| Vídeo | Trata | Aqui |
|---|---|---|
| **2.2-T1** amortecidas (yt_0078 · EP. 06) | força viscosa, equação, dE/dt = −bv², três regimes, envoltória, ω_d, tempos 1/γ e 1/2γ, decremento logarítmico, amortecedor do carro, espiral de fase, mapa das raízes | **Não** deduz o oscilador livre: usa "amplitude ∝ e^{−γt}" numa linha (B2-3) e "crítico ⇔ Q = ½" (B3-4). Nada de decremento logarítmico. A suspensão aparece só como ficha de Q ≈ ½ (B4-4), sem a corrida |
| **2.2-T2** forçado e ressonância (yt_0079 · EP. 07) | equação forçada, x_h + x_p, C(ω) sem atrito, t sen ω₀t, batimento, ponteiros ⇒ A(ω) e tg δ, A(ω₀) = F₀/bω₀, δ = 90° no pico, pico de A em √(ω₀² − 2γ²), transiente, máquina de lavar, taça | **Não** deduz A(ω) nem δ(ω): usa como dado (B1-3, B1-6) e reaproveita o triângulo dos ponteiros só para sen δ (B1-4). Nada de transiente, batimento, máquina de lavar ou taça. O "pico um pouco abaixo" entra só como função de Q (B3-4) |
| **2.2-E1** integrador do módulo | exercícios | Fica para ele: Moysés P.2 (Q = 10) e a forma geral Q(ω) (4.5.19); Sears 13.61, 13.63 e o Teste 13.8; o desafio do diapasão (S2) pode ser resolvido lá |
| Física III 3.12–3.13 (indutância, CA) | RLC, impedância, fator de potência elétrico | Só o dicionário m → L, b → R, k → 1/C e Q = (1/R)√(L/C), com "vamos ver no módulo de circuitos de corrente alternada" |
| EDO 1.9–1.10 | modelagem e forçamento | nenhuma sobreposição: aqui é energia e largura |

---

## (f) Duração e decisões

**Duração.** Contagem por `fonte/conta_fala.py` sobre a fala deste arquivo (sem as tags). Tabela por âncora em `fonte/contagem_v1_1.txt`. **Total: 3.411 palavras ≈ 18:57 de fala** a 3 palavras/s (a cadência que você mediu com a voz atual; o doc do repo ainda diz 2,7, que daria 21:03). O render costuma sair ~1 min maior, ~20 min. Versão completa, sem corte de âncora. 22 âncoras, uma ideia só; 120 gatilhos na fala (coluna + palco), todos os intervalos entre 5 e 40 palavras (o maior, 40 palavras ≈ 13 s), conferidos pelo script.

**Decisões que dependem de você:**
1. **Número e EP:** yt_0080 · FÍSICA II · EP. 08 (segue o T1 = yt_0078 · EP. 06 e o T2 = yt_0079 · EP. 07 das threads; o seu pedido diz yt_0078 para o T2, que eu acho que é engano). Confirmar.
2. **Three.js:** uma cena, a **cordilheira da ressonância** (B4-2), que o padrão §5 já deixava como opcional deste vídeo. Ela mostra numa peça só a família (de frente), a altura ∝ 1/b (de lado) e a largura crescendo em linha reta com b (de cima). Recomendo aprovar. Sem ela, o B4-2 vira um painel 2D ω±(b) (−20 s).
3. **Gancho com duas bancadas (ÁGUA × AR):** curso de meio centímetro no gancho para o ar caber na bancada (15,8 cm), e 2 cm no corpo do vídeo, como no EP. 07 (é aí que "o pico é sete vírgula nove vezes o curso da mão" fecha com o Q). Recomendo assim. Alternativa: só a água no corpo e o ar só em gráficos.
4. **Cor do ar:** `#C9D6E3` (cinza-azulado, cilindro quase transparente). Se preferir, uma cor mais viva; evitei verde (corrente), violeta (frequência) e turquesa (selos).
5. **Comparar água e ar no mesmo painel de potência (B2-2):** cada curva na própria altura (o pico do ar é quatro vezes mais alto e esmagaria a da água). Recomendo assim, com a etiqueta `CADA UMA NA PRÓPRIA ALTURA`.
6. **CTA:** desafio do diapasão nos comentários (respeita a regra de não citar vídeo que não está no ar). Alternativa: cartão `NO MÓDULO: EXERCÍCIOS` sem dizer "próximo vídeo". Recomendo o desafio.
7. **Q do quartzo:** fala "na casa das dezenas de milhares" (ordem de grandeza, sem número na tela). Se quiser um número exato na tela, preciso de uma fonte datada (ficha técnica de um cristal de relógio) antes.
8. **Largura exata antes da aproximação:** eu tirei Δω = b/m **exata** pela meia potência (Bhaskara, B2-1) e deixei a lorentziana do Moysés para depois (B4-1). O Moysés faz o contrário (aproxima primeiro). Recomendo a ordem exata → aproximada, porque segue a regra da conta inteira e dá um resultado que vale para todo b.

---

## (g) O que mudou da v1 para a v1.1 (refino de 2026-12-02, filtrado)

A base continua sendo a v1. Entrou só o que corrige erro ou soma; cada item foi conferido na conta.

**Erros reais (corrigidos):**
1. **B3-4:** a v1 dizia que "a conta do reservatório é uma média". Errado: com motor, na ressonância, a energia guardada é constante e perda/guardada = 2π/Q é exato para qualquer Q. O desvio da tabela (55 % × 79 % na água) é só do oscilador **livre**, que perde energia durante a própria volta; por isso a régua prática é Q ≳ 10, bem acima de 2π. Fala refeita, com gatilho novo B3-4.p3.
2. **B2-1.3 a 1.5:** o ± estava trocado (o sinal de cima dava ω₋). Agora `mω − k/ω = ± b` ⇒ `mω² ∓ bω − k = 0` ⇒ `ω± = (± b + √(b² + 4mk))/2m`, com o sinal de cima dando ω₊.
3. **B1-1:** a coluna misturava v com ẍ. Agora tudo em v e a (`m a + b v + k x = F` no topo, a em verde), que é como a fala diz.
4. **Troca de curso D (0,5 cm no gancho → 2 cm no corpo):** a fala não avisava, e o "quase dezesseis centímetros" do B1-6 parecia ser o ar. Frase nova na abertura do B1-1.

**Somas aceitas:** argumento ω₀t escrito no B1-5.5 (duas sublinhas); `v_máx = ωA` explícito no B2-2.5; "o dois pi corta, vale em hertz" no B4-3; ✓ falado da linha 3 do R1 no B4-3; H1 com a pergunta do topo fixa até o H.4; B3-3 com **um palco grande por vez** (três painéis lado a lado ficariam com ~2 u cada); sublinhas previstas listadas nas convenções; menos números lidos no B2-2, B3-2 e B3-3; Q sem "um sobre quatro Q ao quadrado" no B3-4 (risco de pronúncia, e é conta mecânica); "a exponencial de menos pi" no lugar de "e elevado a menos pi"; `[excited]` nas duas descobertas (Δω = b/m e Δω·τ_E = 1) e um `[short pause]`.

**Correção na sugestão do refino:** ele propôs "de quase seis até quase seis vírgula sete" para ω₋ = 5,94 e ω₊ = 6,74; o segundo está errado (6,74 passa de 6,7). Ficou "de um pouco menos de seis até um pouco mais de seis vírgula sete".

**Não aceito:** cortar 250–300 palavras com base em 2,7 palavras/s. Você mediu 3 palavras/s com a voz atual e a regra é duração sempre completa. A conta a 3 dá 18:57 de fala.

**Decisões da seção (f):** o refino concorda com as minhas 8 recomendações e diz que as pastas yt_0078 e yt_0079 já existem no repositório. Sigo com elas como padrão (yt_0080 · EP. 08, cordilheira em Three.js, ar `#C9D6E3`, curvas na própria altura, desafio do diapasão, quartzo só em ordem de grandeza, conta exata antes da lorentziana) até você dizer o contrário.

**Números:** 3.411 palavras ≈ 18:57 de fala, 120 gatilhos, todos os intervalos entre 5 e 40 palavras. Física e números sem mudança: `verifica_22t3.py` 69/69.

---

## (h) O que mudou da v1.1 para a v1.2 (2026-12-02, ao montar os quadros-alvo)

1. **B1-1, correção objetiva:** a bancada está no ritmo (ω = ω₀) e, bem no ritmo, a energia guardada é **constante** (é o que o próprio B1-5 demonstra: ½ m ω₀² A² cos² + ½ k A² sen² = ½ k A²). A v1.1 dizia que o medidor "sobe e desce". Agora: "ele não cresce nem vai embora, mesmo com o motor empurrando e o amortecedor freando o tempo todo. Então quanto entra e quanto sai, em média?". O medidor do B1-1 é uma barra branca só (o total); a divisão em cinética e potencial fica para o B1-5.p2, onde ela é a novidade.
2. **B1-1, posição do medidor:** acima do cilindro (x = −1,2, y de 1,0 a 2,6), porque em y < 0,7 ele cairia dentro do cilindro.
3. **B1-3:** o líquido é água, não óleo; o "esquentar" é um véu HEAT de opacidade 15 % → 30 % sobre a água.

Todas as posições e escalas finais de tela estão nos quadros-alvo v1 e na tabela do handoff v1 §4.1 (onde divergem desta proposta, valem os alvos). Física e números sem mudança: `verifica_22t3.py` 69/69.
