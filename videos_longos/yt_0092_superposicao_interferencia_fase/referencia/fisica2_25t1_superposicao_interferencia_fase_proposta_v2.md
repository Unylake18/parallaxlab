# Proposta v2 · Física II 2.5-T1 · Superposição, interferência e diferença de fase
**yt_0092 · FÍSICA II · EP. 20** (provisórios, da tabela `pautas/fisica2_padrao/numeracao_2.1_a_2.6.md`; irmãos do módulo: 2.5-T2 = yt_0093 · EP. 21 batimentos, 2.5-T3 = yt_0094 · EP. 22 ondas estacionárias, 2.5-E1 = yt_0095 · EP. 23 integrador; confirmar com o Kaio) · Atlas F2-2.5-T1 · teoria · 15–20 min · 2026-12-06

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (fundo 43 "fio de luz" parado, paleta §2, retícula = 1 u = 120 px, nada abaixo de y = −3,6 u, caneta finíssima, gráfico nasce com o tempo ou com o cursor, mini-cartão `ENSINO MÉDIO` no canto inferior direito). Molde de forma: EP. 17 (`pautas/fisica2_24t4/`) e EP. 18.

**Pedidos permanentes do Kaio aplicados aqui:** sucinto e objetivo; ensino médio só quando for legal e sem disputa, no máximo ~5 (aqui **3**: o cartão do R1, o ✓ do B2-2 e uma frase no B4-1); comparações com Eletromagnetismo no máximo 5 (aqui **1**: o experimento de Young com luz, em duas frases no B2-3; ver decisão 9); sem numeração interna na tela, na fala nem na descrição; vídeos anteriores citados só pelo título (A1) e "No próximo vídeo" só no S2; conta inteira na caneta; a tela mostra e a voz conversa (sem ler número por número); letras como a própria letra, "téta" para θ.

**Divisão combinada com os vizinhos (resumo; detalhe no §(e)):** este vídeo trata **duas ondas da mesma frequência e no mesmo sentido** e o que a **diferença de fase** faz com a amplitude e com a intensidade. **Não** trata batimentos (frequências diferentes, EP. 21) nem ondas estacionárias (sentidos opostos, EP. 22). A álgebra dos ponteiros e da lei dos cossenos já está no vídeo de MHS (EP. 02): aqui só é **usada**, apontada em uma frase. As duas fontes da cuba já apareceram no EP. 17 (onde a água fica parada); aqui vem a conta que o EP. 17 deixou "para outra conversa": **quanto a água sobe em cada ponto**.

**Bancada (a mesma do EP. 17):** cuba de ondas vista de cima, duas pontinhas **em fase**, **f = 5,0 Hz, v = 0,30 m/s ⇒ λ = 6,0 cm, ω = 10π rad/s, k = 2π/λ**; distância entre as fontes **d = 12 cm = 2λ**; amplitude de cada fonte sozinha **A = 4,0 mm**. Escala no palco **1 u = 3,0 cm** (λ = 2 u, d = 4 u): fontes `F₁` em (−6,0; −2,8) u e `F₂` em (−2,0; −2,8) u; cuba (retângulo GEO) de x = −7,2 a −0,8 e de y = −3,4 a 3,3 u. **Três boias de cortiça**, todas a **r₁ = 15,0 cm** de `F₁` (arco de raio 5,0 u):
- **Q** (r₂ = 15,0 cm, Δr = 0): em (−4,00; 1,78) u;
- **R** (r₂ = 17,0 cm, Δr = 2,0 cm): em (−4,89; 2,07) u;
- **P** (r₂ = 18,0 cm, Δr = 3,0 cm): em (−5,38; 2,16) u (mesmo par de distâncias 15,0/18,0 cm do EP. 17).
Resultado (verificado): Q sobe 8,0 mm de amplitude (intensidade 4), R sobe 4,0 mm (intensidade 1, igual a uma fonte só), P não se mexe (intensidade 0). A conta do script usa cm; as coordenadas em u são `x = −4 + x_cm/3`, `y = −2,8 + y_cm/3`.

Base (conferida nos PDFs de `docs\livros` em 2026-12-06; Moysés escaneado, página do PDF = página do livro + 9; Sears: página do PDF = página do livro + 19):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed.**
  - **cap. 5 §5.3(c) O princípio de superposição**, p. 106: soma de soluções da equação de onda (retomada no A1).
  - **cap. 5 §5.5 Interferência de ondas, (a) Ondas no mesmo sentido**, p. 109–110: (5.5.1) y₁ = A₁cos(kx − ωt + δ₁), y₂ = A₂cos(kx − ωt + δ₂); (5.5.2)–(5.5.4) a resultante é outra onda do mesmo tipo, com **A² = A₁² + A₂² + 2A₁A₂ cos δ₁₂**, δ₁₂ = δ₂ − δ₁ "diferença de fase"; **(5.5.5) I = I₁ + I₂ + 2√(I₁I₂) cos δ₁₂**; (5.5.6) máximo (√I₁ + √I₂)² para δ₁₂ = 2mπ; (5.5.7) mínimo (√I₁ − √I₂)² para δ₁₂ = (2m + 1)π; Fig. 5.15 (I × δ₁₂); (5.5.8) I₁ = I₂ ⇒ I_máx = 4I₁, I_mín = 0, "a amplitude é dupla". **Este é o núcleo do vídeo.**
  - **cap. 5 §5.5(b) Sentidos opostos; ondas estacionárias**, p. 110–111, (5.5.9)–(5.5.10) y = 2A cos(kx) cos(ωt): fica para o EP. 22. **§5.5(c) Batimentos; velocidade de grupo**, p. 111–112: EP. 21 (e EP. 18 para a velocidade de grupo).
  - **cap. 5, Problema 6** (p. 120): fio de aço, 1 mm de diâmetro, 8 g/cm³, T = 500 N, ν = 100 s⁻¹, y₁ = A cos(kx − ωt + π/6), y₂ = 2A sen(ωt − kx), A = 2 mm; (a) onda resultante, (b) intensidade da resultante, (c) razão entre intensidade máxima e mínima ao variar a diferença de fase. **O bloco B4-1 é a resolução completa.**
  - **cap. 6 §6.8 Interferência em mais dimensões**, p. 145–147: experimento de Young (Fig. 6.26), fontes coerentes (6.8.1), diferença de caminho (6.8.2)–(6.8.4), **(6.8.5) φ(P) ≈ 2a cos[(k/2)(r₂ − r₁)] cos(kR − ωt)/R**, **(6.8.6) δ = k(r₂ − r₁) = 2π(r₂ − r₁)/λ**, **(6.8.8) I(P)/I₀(P) = 4 cos²(δ/2)**, "o resultado coincide com a (5.5.5), na qual I₁ = I₂ = I₀ e δ₁₂ = δ (verifique!)", (6.8.9) construtiva r₂ − r₁ = nλ, (6.8.10) destrutiva (n + ½)λ, **"as hipérboles (6.8.10) são linhas nodais"** (Fig. 6.28). **É o núcleo do B2 e do B2-3.**
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed.**
  - **§15.6 Interferência de ondas, condições de contorno e princípio da superposição**, p. 132–134 (Fig. 15.20–15.22, eq. 15.27 y = y₁ + y₂, "superposição linear"): superposição e linearidade (A1).
  - **§16.6 Interferência de ondas** (p. 175–177): dois alto-falantes em fase (Fig. 16.21–16.22), "diferença de distâncias = 0, λ, 2λ… construtiva; λ/2, 3λ/2… destrutiva", o aviso **"ATENÇÃO: a onda resultante é uma onda progressiva… a interferência simplesmente faz o fluxo de energia ser canalizado para certas direções"** (p. 175; **é o B3-1**), **Exemplo 16.13** (A em (2,00; 0), B em (1,00; 0)… P a 4,0 m: d = 0,35 m ⇒ construtiva em 1000, 2000 Hz…, destrutiva em 500, 1500 Hz…), e o **fone de redução de ruído** (p. 177, Fig. 16.24: "reproduzem o ruído dentro do fone com diferença de fase de meio ciclo"; **é o B4-2**).
  - **Problemas** 15.30–15.35 (pulsos, p. 150), 16.34–16.37 (alto-falantes e diferença de caminho, p. 192): material do integrador (EP. 23).
- **Feynman, *Lições* vol. 1** (consulta, não conferido nesta etapa): cap. 29 "Interferência" (soma de fasores e I ∝ cos²); só como apoio à intuição.

Pacote desta etapa: este arquivo e `verificacao/verifica_25t1.py` + `saida.txt` (**39/39 OK**) + `fonte/conta_fala.py` + `contagem.txt`. **Sem** quadros-alvo, handoff, narração para refino, voz, SRT nem render (etapas 2 a 4, a pedido do Kaio, uma de cada vez).

---

## (a) Ideia única e gancho

**Ideia única:** *em onda, a diferença de fase tem endereço.* Duas ondas iguais chegam a cada ponto com um atraso diferente (δ = k Δr), e é essa diferença de fase, ponto a ponto, que decide quanto a água sobe: amplitude 2A|cos(δ/2)|, intensidade 4I₀cos²(δ/2). A energia não some nas faixas escuras: **em média, a intensidade é I₁ + I₂** e a interferência só decide para onde a energia vai.

**Gancho (H1, fenômeno, sem fórmula):** a cuba, duas pontinhas batendo no mesmo ritmo e **três boias de cortiça quase no mesmo lugar**: uma sobe e desce o dobro do que subiria com uma fonte só, a segunda faz **exatamente o que faria com uma fonte só**, e a terceira, ao lado, **não se mexe**. Pergunta: *o que decide quanto cada uma sobe, e dá para prever o número antes de olhar?* O vídeo responde com uma escada de números inteiros (4, 3, 2, 1, 0) e paga o gancho no S1.

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação | Deslocamento `y`; amplitude de **uma fonte só** `A`; resultante `A_res = 2A|cos(δ/2)|`; **diferença de caminho `Δr = r₂ − r₁`**; **diferença de fase `δ = kΔr`**; intensidade de uma fonte só `I₀`; `I` a resultante; tensão `F_T`; massa por metro `μ`. Na fala nunca a letra solta: "a amplitude", "a diferença de caminho", "a diferença de fase" (δ quase nunca pronunciado; no máximo "delta" com a expressão na tela), "a intensidade de uma fonte sozinha" |
| Cores (padrão §2) | y, A, componentes da soma: `y₁` laranja-claro `#F2A65E`, `y₂` laranja-escuro `#B8692E`, **soma laranja cheio e grosso** `#D2823A`; **δ, arcos e ponteiros de fase âmbar `#FFC24D`**; ω, f, T violeta `#9C8CFF`; **λ e k lima `#B4F05A`**; **I, I₀ e o mapa de intensidade ciano `#35D9FF`** (intensidade é fluxo de energia); r₁, r₂, Δr, d, normal, paredes da cuba GEO `#B8C4DA`; massa por metro rosa `#FF7EB6`; F_T azul `#5AA2FF`; números e operadores brancos |
| Coluna | à esquerda em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75. Mais de 8 linhas: sobe e ficam as 3 últimas. **A tabela dos cinco pontos** (Δr | δ | 2A cos(δ/2) | I/I₀) fica **no slot de cima (topo em y ≈ 3,3), à direita (x de +0,6 a +7,2 u)** e **cresce de coluna em coluna** entre o B1-2 e o B2-2. Mini-cartão `ENSINO MÉDIO` no R1 (canto inferior direito, 3 linhas) e de volta, com ✓, no B2-2; fora disso, fora da tela |
| Cuba (palco) | vista de cima, 1 u = 3,0 cm; cristas laranja (traço 2,5 px) e vales laranja tracejado a 40 %; no B2-3 o mapa de intensidade é um **ImageMobject 2D** (preto-azulado `#05121A` → ciano `#35D9FF`), sem 3D, sem brilho; hipérboles GEO tracejadas finas. Fontes = pontos brancos `F₁`, `F₂`; boias = círculo âmbar de 0,12 u com a letra `P`, `Q` ou `R` (Space Grotesk) |
| Gráfico da boia | painel embaixo (B1-1 e B2-1): origem em (−7,0; −1,5) u, eixo t à direita com **T = 3 u** (0,20 s; 1 u = 1/15 s), eixo y com **1 u = 4,0 mm**; retícula do fundo serve de grade; o gráfico **nasce com o tempo** (cursor) |
| Fasores | círculo e ponteiros como no vídeo de MHS: `y₁` ponteiro laranja-claro, `y₂` laranja-escuro, resultante laranja cheio; arco âmbar de `δ`; losango (soma de dois ponteiros iguais) tracejado GEO |
| Fala | "ômega", "lâmbda", "pi", "téta"; "a amplitude", "a diferença de caminho", "a diferença de fase", "a intensidade de uma fonte sozinha"; "metade da diferença" e "média" para a identidade do cosseno; letras latinas como a própria letra; nenhum vídeo posterior citado exceto "No próximo vídeo" no S2 |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação (soma → produto) com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho; `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos `.p` que mexem no desenho), **Fala** (gatilhos em **negrito**, cada um seguido do código que ele dispara entre chaves; as chaves saem na narração).

---

### H1 · três boias, três alturas
**Tela (Three.js, reuso do "campo de altura" da cuba do EP. 17, com rótulos do Manim):** cuba vista de lado (câmera baixa, elevação ≈ 18°), duas pontinhas batendo em fase; três boias (Q, R, P) flutuando no arco de 5,0 u. No H1.p1 a câmera sobe um pouco; as boias sobem e descem: Q com o dobro da altura de uma onda sozinha (régua âmbar fina ao lado: `8,0 mm`), R com a altura de uma onda só (`4,0 mm`), P imóvel (`0`). Nenhuma fórmula. Selo no topo: `DUAS ONDAS · QUANTO A ÁGUA SOBE?`.
**Coluna:** nenhuma (gancho sem álgebra).
**Palco:** H1.p1 câmera baixa, três boias; H1.p2 régua de Q (dobro); H1.p3 régua de R (igual a uma fonte só); H1.p4 P parada; H1.p5 a pergunta em letras maiúsculas na tela (`QUEM DECIDE QUANTO CADA BOIA SOBE?`).

**Fala:**
[curious] **Duas pontinhas batem na água, juntas, no mesmo ritmo, e três boias de cortiça flutuam bem perto uma da outra.** {H1.p1} **Uma delas sobe e desce o dobro do que subiria com uma pontinha só.** {H1.p2} **A segunda faz exatamente o que faria se existisse uma pontinha só.** {H1.p3} **E a terceira, ali do lado, não se mexe nada.** {H1.p4}
[thoughtful] As duas ondas passam pelas três boias, e mesmo assim cada uma sobe uma altura diferente. Pensa numa piscina com duas crianças batendo os pés na beirada no mesmo compasso: tem lugar onde a superfície fica bem agitada e tem lugar onde ela quase não se mexe. Afinal, quem decide quanto cada boia sobe? E, melhor ainda: **dá para prever esse número antes de olhar a água?** {H1.p5}

---

### A1 · bem-vindos, título, "neste vídeo" e retomada
**Tela:** título `SUPERPOSIÇÃO, INTERFERÊNCIA E DIFERENÇA DE FASE` (Space Grotesk, maiúsculas), cabeçalho `OSCILAÇÕES E ONDAS · SUPERPOSIÇÃO E INTERFERÊNCIA`. Depois `NESTE VÍDEO` com três linhas que nascem por caneta: `1 · DE ONDE VEM A DIFERENÇA DE FASE`, `2 · QUANTO A ÁGUA SOBE E COM QUE INTENSIDADE`, `3 · PARA ONDE VAI A ENERGIA`. Retomada à esquerda: duas curvas de deslocamento se somando ponto a ponto; um ponteiro laranja-claro e um laranja-escuro somados ponta com cauda; a frase `I ∝ A²` em ciano e laranja.
**Coluna:** (retomada à direita, três linhas curtas)
- A1.1 `y = y₁ + y₂` [ensina]
- A1.2 `SOMAR OSCILAÇÕES = SOMAR PONTEIROS` [ensina]
- A1.3 `I ∝ A²` [ensina]

**Palco:** A1.p1 título; A1.p2 duas ondas se somando; A1.p3 ponteiros; A1.p4 ponta de seta de `I ∝ A²`.

**Fala:**
[calm] **Bem-vindos ao Parallax Lab. Hoje a conversa é sobre superposição, interferência e diferença de fase.** {A1.p1}
[thoughtful] **Neste vídeo a gente vai ver três coisas.** {A1.p1 + lista} **Primeiro, de onde vem a diferença de fase entre duas ondas que chegam ao mesmo ponto.** {lista.1} **Segundo, quanto a água sobe em cada ponto e com que intensidade, com números.** {lista.2} **E terceiro, para onde vai a energia quando duas ondas se anulam.** {lista.3}
[calm] Antes de começar, uma retomada rápida. **Quando duas ondas passam pelo mesmo ponto, o deslocamento é a soma dos dois deslocamentos, instante a instante: é a linearidade da equação de onda.** {A1.1 + A1.p2} **E quando as duas oscilações têm a mesma frequência, cada uma é um ponteiro girando, e somar oscilações é somar ponteiros.** {A1.2 + A1.p3} Se isso não está fresco, vale ver antes o vídeo "Energia, fase e superposição de MHS": a lei dos cossenos para a amplitude da soma está lá, e aqui a gente só usa. **Por fim, a intensidade de uma onda é proporcional ao quadrado da amplitude, como no vídeo sobre energia, potência e intensidade.** {A1.3 + A1.p4} Naquele vídeo, esse ângulo já vinha pronto; faltava descobrir **de onde vem o ângulo entre os dois ponteiros quando as ondas viajam pelo espaço.** {A1.p4}

---

### R1 · como você viu no ensino médio (ponte, passo 1)
**Tela:** cartão `ENSINO MÉDIO` (borda GEO) à esquerda com duas linhas: `CONSTRUTIVA: CRISTA COM CRISTA · Δr = nλ` e `DESTRUTIVA: CRISTA COM VALE · Δr = (n + ½)λ`; desenho pequeno de duas fontes e duas frentes de onda. No R1.p2 o cartão ganha, embaixo, a pergunta `E ENTRE OS DOIS EXTREMOS?` e encolhe para o mini-cartão do canto inferior direito.
**Coluna:**
- R1.1 `Δr = n λ → CONSTRUTIVA` [ensina]
- R1.2 `Δr = (n + ½) λ → DESTRUTIVA` [ensina]

**Palco:** R1.p1 cartão; R1.p2 pergunta e mini-cartão; R1.p3 seta do mini-cartão para o canto inferior direito.

**Fala:**
[calm] **No ensino médio a regra vem em duas linhas.** {R1.p1} **Se a diferença de caminho é um número inteiro de comprimentos de onda, crista encontra crista e a interferência é construtiva.** {R1.1} **Se sobra meio comprimento de onda, crista encontra vale e a interferência é destrutiva.** {R1.2}
[thoughtful] Para fontes batendo juntas, essa regra está certa e vai continuar valendo. **Só que ela fala dos dois extremos, o máximo e o zero.** {R1.p2} E a água, entre uma faixa parada e uma faixa de altura dobrada, também sobe: mas quanto exatamente? **É esse "quanto" que a gente vai calcular, e a regra do ensino médio vai sair como caso particular.** {R1.p3}

---

### B1-1 · uma boia, duas ondas
**Tela:** à esquerda, a cuba (esquema sem a escala do B2-3): `F₁`, `F₂`, uma boia `X` num ponto qualquer, segmentos GEO `r₁` e `r₂`. Embaixo, o gráfico da boia (convenção): primeiro a curva laranja-claro de `y₁(t)`, depois a laranja-escuro de `y₂(t)` com um **atraso visível** (a segunda cruza o zero um pouco depois), as duas com a mesma amplitude e o mesmo período.
**Coluna:**
- B1-1.1 `UMA BOIA, DUAS ONDAS` [ensina]
- B1-1.2 `y₁(t) = A cos(ωt − k r₁)` [mecânica]
- B1-1.3 `y₂(t) = A cos(ωt − k r₂)` [mecânica]
- B1-1.4 `MESMA A · MESMA ω · CAMINHOS DIFERENTES` [ensina]

**Palco:** B1-1.p1 a boia X e os caminhos; B1-1.p2 curva de `y₁`; B1-1.p3 curva de `y₂`; B1-1.p4 seta âmbar entre os dois cruzamentos do zero (o atraso); B1-1.p5 chave `k r` no termo de fase de cada linha.

**Fala:**
[calm] **Vamos olhar uma boia só, num ponto qualquer da água.** {B1-1.1 + B1-1.p1} **Se só a primeira pontinha estivesse batendo, a boia faria um movimento harmônico simples, na frequência da pontinha.** {B1-1.2 + B1-1.p2} **Se só a segunda batesse, também: mesma frequência e mesma amplitude, porque as duas pontinhas são iguais.** {B1-1.3 + B1-1.p3}
[thoughtful] **E o que muda de uma para outra? Só o instante em que a onda chega.** {B1-1.4 + B1-1.p4} A onda leva tempo para viajar, então a boia repete o movimento da pontinha com um atraso, e **quanto mais longe a pontinha, maior o atraso.** {B1-1.p4} **Na tela, o único número que muda entre as duas linhas é o termo de fase: k vezes a distância que a onda percorreu.** {B1-1.p5} Esse k é o número de onda, dois pi sobre o comprimento de onda: ele converte distância em radianos e diz quanta fase a onda "gastou" na viagem. E tem um detalhe que parece óbvio, mas faz toda a diferença: a boia só oscila na frequência das pontinhas. A água responde ao ritmo de quem a empurra; por isso as duas ondas chegam com a mesma frequência, e a soma vai ficar tão limpa. Pensa num balanço empurrado por duas pessoas no mesmo ritmo: ele vai e volta nesse compasso, e o que muda é só quem empurra primeiro.

---

### B1-2 · a diferença de fase tem endereço
**Tela:** na coluna à esquerda, a diferença das duas fases escrita na caneta (`δ = k r₂ − k r₁ = k Δr`), depois `= 2π Δr / λ` e, num segundo ramo, `Δr = v Δt ⇒ δ = ω Δt`. À direita, a **tabela de cinco linhas** nasce: primeiro a coluna `Δr (cm)` com 0; 1,0; 1,5; 2,0; 3,0; depois a coluna `δ`, linha por linha, cada uma com a conta (`2π·1,0/6,0 = π/3`, …). Um anel de comprimento de onda λ = 6,0 cm (lima) vira "uma volta de fase".
**Coluna:**
- B1-2.1 `Δr = r₂ − r₁` [ensina]
- B1-2.2 `δ = k Δr = 2π Δr / λ` [ensina]
- B1-2.3 `1 λ = 1 VOLTA · ½ λ = ½ VOLTA` [ensina]
- B1-2.4 tabela: coluna `Δr` [ensina]
- B1-2.5 linhas `Δr = 0 → δ = 0` e `1,0 cm → 2π·1,0/6,0 = π/3` [mecânica]
- B1-2.6 linhas `1,5 → π/2` · `2,0 → 2π/3` · `3,0 → π` [mecânica]
- B1-2.7 `Δt = Δr / v = 0,030/0,30 = 0,10 s` e `ω Δt = 10π · 0,10 = π` [mecânica]

**Palco:** B1-2.p1 as duas fases e a diferença (arco âmbar entre ponteiros); B1-2.p2 anel lima de uma volta; B1-2.p3 tabela; B1-2.p4 a boia X recua e a onda mais longa chega depois (atraso em segundos); B1-2.p5 o relógio de ponteiros (dois ponteiros âmbar, um fixo e outro girando com a posição da boia).

**Fala:**
[thoughtful] **A diferença entre as duas fases de chegada é a diferença de fase, e ela tem endereço: depende de onde a boia está.** {B1-2.1 + B1-2.p1} **Ela é k vezes a diferença de caminho, ou seja, dois pi vezes a diferença de caminho dividida pelo comprimento de onda.** {B1-2.2} Pensa assim: **cada comprimento de onda de diferença é uma volta inteira de fase, meio comprimento é meia volta, um sexto é um sexto de volta.** {B1-2.3 + B1-2.p2}
[calm] **Na nossa cuba, cinco hertz, trinta centímetros por segundo, comprimento de onda de seis centímetros. Vamos montar uma tabela com cinco diferenças de caminho: zero, um, um e meio, dois e três centímetros.** {B1-2.4 + B1-2.p3} **Zero dá fase zero. Um centímetro é um sexto de volta: pi sobre três.** {B1-2.5} **Um e meio é um quarto de volta, pi sobre dois. Dois centímetros, um terço de volta: dois pi sobre três. E três centímetros, meia volta: pi.** {B1-2.6}
[thoughtful] **Tem um jeito equivalente de enxergar a mesma coisa: a onda que andou mais chega mais tarde.** {B1-2.7 + B1-2.p4} Três centímetros a trinta centímetros por segundo dão um décimo de segundo de atraso, e a frequência angular ômega vezes esse atraso devolve exatamente o mesmo pi. **Diferença de caminho e diferença de tempo são a mesma coisa vista de dois lados: fase.** {B1-2.p5} Dá para sentir isso no relógio da tela: um ponteiro fica parado e o outro gira conforme a boia muda de lugar. Andar meio comprimento de onda a mais faz esse ponteiro dar meia volta; andar um centímetro a mais faz ele girar sessenta graus. Vai aproximando a boia de uma fonte e afastando da outra: a diferença de fase gira continuamente junto, e é assim que as faixas se espalham pela água inteira.

---

### B2-1 · a soma em cada ponto: duas A cosseno de delta sobre dois
**Tela:** coluna: soma das duas linhas, identidade da soma de cossenos, resultado; à esquerda os **ponteiros** (δ = 2π/3 de exemplo, arco âmbar) e o **losango** tracejado cuja diagonal é a resultante. A tabela ganha a terceira coluna `2A cos(δ/2) (mm)` com A = 4,0 mm. Embaixo, o gráfico da boia agora com a **soma** laranja cheio em cima das duas componentes.
**Coluna:**
- B2-1.1 `y = y₁ + y₂ = A[cos(ωt − k r₁) + cos(ωt − k r₂)]` [mecânica]
- B2-1.2 `cos a + cos b = 2 cos((a − b)/2) · cos((a + b)/2)` [ensina]
- B2-1.3 `(a − b)/2 = δ/2 · (a + b)/2 = ωt − k(r₁ + r₂)/2` [mecânica]
- B2-1.4 `y = 2A cos(δ/2) · cos(ωt − k r̄)` moldura; `AMPLITUDE: 2A |cos(δ/2)|` [ensina]
- B2-1.5 conferência pelos ponteiros: `A_res² = 2A²(1 + cos δ) = 4A² cos²(δ/2)` [mecânica]
- B2-1.6 `δ = 0 → 2A` · `δ = π → 0` [mecânica]
- B2-1.7 coluna da tabela: `8,0 · 6,9 · 5,7 · 4,0 · 0` mm [mecânica]

**Palco:** B2-1.p1 soma escrita; B2-1.p2 identidade (`TransformByGlyphMap` da soma para o produto); B2-1.p3 destaque da metade da diferença e da média; B2-1.p4 a onda resultante com envelope tracejado laranja-escuro; B2-1.p5 losango e diagonal; B2-1.p6 casos δ = 0 e δ = π; B2-1.p7 coluna da tabela; B2-1.p8 fileira de cinco boias em linha, cada uma com a sua altura (esquema 2D).

**Fala:**
[calm] **Agora a soma. Na boia, a soma das duas oscilações é a amplitude vezes a soma de dois cossenos.** {B2-1.1 + B2-1.p1} **E existe uma identidade da trigonometria que transforma soma de cossenos em produto: duas vezes o cosseno da metade da diferença dos ângulos, vezes o cosseno da média.** {B2-1.2 + B2-1.p2} **A metade da diferença é exatamente a metade da diferença de fase. E a média é ômega t menos k vezes a distância média.** {B2-1.3 + B2-1.p3}
[thoughtful] **Olha o que sobrou: uma onda que ainda oscila na frequência ômega, só que a amplitude agora é dois A vezes o cosseno de metade da diferença de fase.** {B2-1.4 + B2-1.p4} A boia continua subindo e descendo no ritmo das pontinhas; o que muda de ponto para ponto é **a altura que ela alcança.** {B2-1.p8} Isso responde a uma dúvida comum: a soma de duas ondas que viajam continua sendo uma onda viajando. Nessa fileira de boias da tela, a onda passa por todas elas, mas cada uma sobe até um teto diferente, desenhado pela diferença de fase daquele ponto. E o sinal do cosseno? Quando ele fica negativo, a boia não tem altura negativa: ela só oscila invertida em relação às outras; por isso a amplitude é sempre o módulo, o valor sem sinal.
[calm] **O mesmo resultado, nos ponteiros: dois ponteiros iguais separados pela diferença de fase. A soma é a diagonal do losango, e a diagonal mede dois A vezes o cosseno de metade da diferença de fase.** {B2-1.5 + B2-1.p5} Por que metade da diferença? Porque num losango a diagonal corta o ângulo entre os ponteiros bem ao meio: cada ponteiro projeta A vezes o cosseno dessa metade sobre a diagonal, e os dois juntos dão o dobro. **Diferença de fase zero: os ponteiros coincidem e a soma é dois A. Diferença de fase igual a pi: são opostos e a soma é zero.** {B2-1.6 + B2-1.p6}
[curious] **Completando a tabela, com A igual a quatro milímetros: oito milímetros, seis vírgula nove, cinco vírgula sete, quatro, e zero.** {B2-1.7 + B2-1.p7} **Repara na quarta linha: com dois centímetros de diferença de caminho, as duas pontinhas juntas fazem a boia subir exatamente o que uma pontinha só faria.** {B2-1.p7}

---

### B2-2 · intensidade: quatro, três, dois, um, zero
**Tela:** coluna: `I ∝ A² ⇒ I = I₀ · 4cos²(δ/2)`; as cinco contas na caneta, uma por linha, e a quarta coluna da tabela `I/I₀ = 4 · 3 · 2 · 1 · 0` aparece enquanto as contas rodam. O mini-cartão `ENSINO MÉDIO` volta ao centro, ganha ✓ e a frase `É A MESMA REGRA, AGORA COM A CONTA INTEIRA`.
**Coluna:**
- B2-2.1 `I = I₀ · (2cos(δ/2))² = 4 I₀ cos²(δ/2)` [ensina]
- B2-2.2 `δ = 0: 4·1 = 4` · `δ = π/3: 4·(√3/2)² = 4·¾ = 3` [mecânica]
- B2-2.3 `δ = π/2: 4·(√2/2)² = 4·½ = 2` · `δ = 2π/3: 4·(½)² = 4·¼ = 1` · `δ = π: 4·0 = 0` [mecânica]
- B2-2.4 coluna da tabela: `4 · 3 · 2 · 1 · 0` (moldura ciano) [ensina]
- B2-2.5 `Δr = nλ ⇒ cos²(nπ) = 1 ⇒ 4I₀` · `Δr = (n + ½)λ ⇒ cos²((n+½)π) = 0` [mecânica]

**Palco:** B2-2.p1 fórmula; B2-2.p2 e .p3 as contas; B2-2.p4 coluna; B2-2.p5 cartão com ✓; B2-2.p6 realce da coluna do meio; B2-2.p7 a moldura `4` pisca uma vez em ciano (sem brilho: só a cor).

**Fala:**
[calm] **A intensidade é proporcional ao quadrado da amplitude. Então, comparada com uma pontinha sozinha, a intensidade das duas é quatro vezes o cosseno ao quadrado de metade da diferença de fase.** {B2-2.1 + B2-2.p1} **Com fase zero, quatro. Com pi sobre três, o cosseno de trinta graus ao quadrado é três quartos, e quatro vezes três quartos dá três.** {B2-2.2 + B2-2.p2} **Pi sobre dois dá dois. Dois pi sobre três dá um. E pi dá zero.** {B2-2.3 + B2-2.p3}
[excited] **Quatro, três, dois, um, zero: números inteiros de graça, só porque os ângulos da tabela são bonitos.** {B2-2.4 + B2-2.p4}
[thoughtful] **E aqui o cartão do começo volta com um visto: a regra do ensino médio está dentro da fórmula.** {B2-2.5 + B2-2.p5} Se a diferença de caminho é um número inteiro de comprimentos de onda, a diferença de fase é um múltiplo de dois pi, a metade dela cai num múltiplo de pi, e o cosseno ao quadrado vale um, dando intensidade quatro. Já com meio comprimento de onda sobrando, metade da fase cai em pi sobre dois, onde o cosseno zera. A diferença é que agora você tem **tudo o que existe entre o máximo e o zero.** {B2-2.p6}
[curious] E chama atenção uma coisa estranha: **o máximo é quatro, e não dois.** {B2-2.p7} Na conta, o motivo é direto: o que se soma na água são as amplitudes, não as intensidades; dobrar a amplitude quadruplica a intensidade, do mesmo jeito que dobrar a velocidade de um carro quadruplica a energia de movimento dele. Mesmo assim, isso acende um alerta físico: duas pontinhas entregando quatro vezes a intensidade? Guarda essa pergunta, porque já já ela tem resposta.

---

### B2-3 · o mapa da cuba inteira
**Tela:** a cuba vista de cima, escala 1 u = 3,0 cm. O mapa de intensidade nasce por cursor das fontes para fora (ImageMobject ciano sobre azul-petróleo, de `I/I₀ = 0` a `4`), com a escala de cores como barra fina à direita (0 → 4). Hipérboles GEO tracejadas finas (Δr = ±3,0; ±9,0 cm para os zeros; 0 e ±6,0 cm para os máximos). As três boias do gancho aparecem com o valor de `I/I₀` ao lado: `Q 4`, `R 1`, `P 0`. Depois, um semicírculo GEO longe das fontes com os ângulos de 0°, 30°, 14,5° e 48,6°.
**Coluna:**
- B2-3.1 `Δr = const → HIPÉRBOLE → MESMA FASE → MESMA INTENSIDADE` [ensina]
- B2-3.2 `Q: Δr = 0 → 4 I₀` · `R: Δr = 2,0 cm → I₀` · `P: Δr = 3,0 cm → 0` [mecânica]
- B2-3.3 `LONGE: Δr ≈ d sen θ` e `d sen θ = nλ → sen θ = n/2 → 0°, 30°` [mecânica]
- B2-3.4 `d sen θ = (n + ½)λ → sen θ = ¼, ¾ → 14,5°, 48,6°` [mecânica]

**Palco:** B2-3.p1 o mapa nasce; B2-3.p2 hipérboles; B2-3.p3 as três boias e os valores; B2-3.p4 semicírculo e ângulos dos máximos; B2-3.p5 ângulos dos zeros; B2-3.p6 retrato de Young (esquema com anteparo e dois furos, uma linha só). B2-3.p7 (8 s) dois alto-falantes `A` e `B` em esquema simples com a frase `QUINHENTOS HERTZ: SOMBRA · MIL HERTZ: FORTE` (Sears, Ex. 16.13).

**Fala:**
[curious] **Agora dá para pintar a cuba inteira.** {B2-3.p1} **Cada ponto da água tem a sua diferença de caminho, a sua diferença de fase e a sua intensidade, de zero a quatro.** {B2-3.p1} **Os pontos com a mesma diferença de caminho formam uma hipérbole, e ao longo de cada hipérbole a intensidade é a mesma.** {B2-3.1 + B2-3.p2} Uma hipérbole é a curva dos pontos com a mesma diferença de distância até as duas fontes; por isso cada linha tracejada do mapa acompanha uma faixa inteira. As faixas claras, de intensidade quatro, são as de crista com crista; as escuras, de zero, são as que a gente já tinha visto no vídeo sobre reflexão, transmissão e ondas em duas dimensões. **Isso não é um truque da água:** {B2-3.p7} com dois alto-falantes ligados ao mesmo amplificador, tocando uma nota pura, você anda pela sala e encontra lugares onde o som quase some e lugares onde ele fica forte. Se você fica trinta e cinco centímetros mais perto de uma caixa do que da outra, a nota de quinhentos hertz tem meio comprimento de onda nessa diferença e quase some, enquanto a de mil hertz completa uma onda inteira e fica forte.
[calm] **Agora as três boias do começo.** {B2-3.p3} **A primeira, equidistante das duas pontinhas, está numa faixa de intensidade quatro. A segunda, com dois centímetros de diferença, na de intensidade um. A terceira, com três centímetros, na de zero.** {B2-3.2 + B2-3.p3} Era para isso que a gente queria a fórmula: prever o número antes de olhar a água.
[thoughtful] **Longe das fontes, o desenho fica simples: a diferença de caminho é a distância entre as fontes vezes o seno do ângulo.** {B2-3.3 + B2-3.p4} Lá longe os dois caminhos ficam quase paralelos, e com as fontes separadas por dois comprimentos de onda, **os máximos saem a zero e a trinta graus, e os zeros a catorze e meio e a quarenta e oito vírgula seis graus.** {B2-3.4 + B2-3.p5} **Foi com luz, num arranjo desse tipo, que Thomas Young mostrou em mil oitocentos e dois que a luz é uma onda.** {B2-3.p6} Medindo o ângulo dessas faixas escuras, descobre-se o comprimento de onda; foi assim que se mediu pela primeira vez o da luz visível: cerca de meio micrômetro, entre quatrocentos e setecentos nanômetros.

---

### B3-1 · para onde vai a energia
**Tela:** o gráfico de `I/I₀` contra `δ` (de 0 a 4π; eixo δ em múltiplos de π, 1 u = π/2; eixo I com 1 u = 1 I₀), curva ciano `4cos²(δ/2)` e a linha tracejada **I = 2** (`I₁ + I₂`). As duas áreas (acima e abaixo da linha) pintadas em ciano e magenta fraco e depois "deslocadas" uma sobre a outra para mostrar que são iguais. Coluna: a média escrita na caneta. À direita embaixo, a cuba com setas ciano finas saindo das faixas claras (nada saindo das escuras).
**Coluna:**
- B3-1.1 `UMA FONTE: I₀ · DUAS FONTES: 2 I₀?  MÁXIMO: 4 I₀` [ensina]
- B3-1.2 `⟨I⟩ = (1/2π) ∫₀^{2π} 4 I₀ cos²(δ/2) dδ` [mecânica]
- B3-1.3 `= (1/2π) ∫₀^{2π} 2 I₀ (1 + cos δ) dδ` [mecânica]
- B3-1.4 `= (1/2π) [2 I₀ δ + 2 I₀ sen δ]₀^{2π} = (1/2π)(4π I₀) = 2 I₀` [mecânica]
- B3-1.5 `⟨I⟩ = I₁ + I₂` moldura ciano [ensina]
- B3-1.6 `A INTERFERÊNCIA NÃO CRIA NEM DESTRÓI ENERGIA: DECIDE PARA ONDE ELA VAI` [ensina]

**Palco:** B3-1.p1 gráfico e linha em 2; B3-1.p2 média na coluna; B3-1.p3 áreas deslocadas; B3-1.p4 setas de fluxo na cuba; B3-1.p5 faixa de texto `MÉDIA AO LONGO DE VÁRIAS FRANJAS` sob o gráfico.

**Fala:**
[curious] **Mas duas pontinhas dando quatro vezes a intensidade? Não era para dar o dobro?** {B3-1.1 + B3-1.p1} **Uma pontinha entrega uma certa potência; duas entregam o dobro. E mesmo assim, no melhor ponto, a água recebe quatro vezes.** {B3-1.p1} A energia estaria sendo criada?
[thoughtful] **Não, e a conta mostra por quê: é preciso olhar a média sobre todos os pontos, e não um ponto só.** {B3-1.2 + B3-1.p2} **Pega a intensidade em função da diferença de fase e tira a média numa volta completa: o cosseno ao quadrado vira um mais o cosseno da diferença de fase, tudo sobre dois, e esse cosseno tem média zero.** {B3-1.3} **Sobra quatro vezes um meio: dois.** {B3-1.4} **E dois é exatamente a soma das intensidades das duas fontes: uma mais uma.** {B3-1.5}
[calm] **No gráfico: a parte que passa da linha do dois tem a mesma área da parte que fica abaixo.** {B3-1.p3} **O que as faixas escuras deixam de receber, as faixas claras recebem a mais. A interferência não cria nem destrói energia: ela decide para onde a energia vai.** {B3-1.6 + B3-1.p4} As setas de fluxo na cuba mostram isso: nos pontos mortos a energia não é absorvida nem desaparece; o fluxo simplesmente é desviado para as faixas claras, onde a água carrega mais energia. Com os alto-falantes na sala acontece a mesma coisa: onde o som some, ele não virou calor, só foi canalizado para outras direções.
[thoughtful] Um cuidado de honestidade: **essa média vale olhando uma faixa com muitas franjas.** {B3-1.p5} Essa média igual a dois vale exatamente como média sobre a diferença de fase. Com as duas pontinhas perto uma da outra, a dois comprimentos de onda, a potência total tem um ajuste de uns dezesseis por cento, porque a onda de uma empurra a água onde a outra está batendo; quando as fontes ficam bem afastadas, o ajuste some. A ideia não muda: a energia só muda de lugar.

---

### B3-2 · e se as fontes não batem juntas?
**Tela:** a cuba de novo, agora com `F₂` batendo **meio período depois** de `F₁` (rótulo `F₂ ATRASADA ½ T`). O mapa de intensidade **se refaz por cursor**: as faixas claras e escuras trocam de lugar (a faixa do meio, que era clara, fica escura). A tabela ganha uma segunda coluna de resultado ao lado: `δ = kΔr + π`. As três boias reaparecem com os novos valores. Um ícone do fone (do B4-2, que aparece depois) fica só como seta curta `A ANTIRRUÍDO É ISSO: FONTE INVERTIDA`.
**Coluna:**
- B3-2.1 `δ = k Δr + Δφ_fontes` [ensina]
- B3-2.2 `Δφ_fontes = π: Q → δ = 0 + π = π ⇒ I = 0` [mecânica]
- B3-2.3 `P → δ = π + π = 2π ⇒ I = 4I₀` · `R → 2π/3 + π = 5π/3 ⇒ 4cos²(5π/6) = 3 I₀` [mecânica]

**Palco:** B3-2.p1 `F₂` atrasada; B3-2.p2 o mapa se refaz; B3-2.p3 as três boias com os novos valores; B3-2.p4 seta para o fone.

**Fala:**
[thoughtful] **Até aqui as duas pontinhas batiam juntas. E se uma delas bater meio período depois da outra?** {B3-2.1 + B3-2.p1} **Então a diferença de fase na boia ganha um termo a mais: a parte do caminho, mais a diferença de fase entre as próprias fontes.** {B3-2.1} Nada muda na fórmula, só o ponto de partida da contagem.
[surprised] **Com as fontes defasadas de meia volta, a boia do meio, que estava na faixa de intensidade quatro, agora vê as duas ondas opostas e não se mexe.** {B3-2.2 + B3-2.p2} **A boia que estava parada passa para a intensidade quatro, subindo o dobro, e a do meio-termo vai da intensidade um para três.** {B3-2.3 + B3-2.p3} O mapa inteiro da cuba inverte: onde antes era faixa clara agora fica escuro, e onde era escuro acende.
[curious] **E essa é exatamente a ideia do fone de ouvido que vem a seguir: uma segunda fonte feita de propósito para chegar meia volta defasada.** {B3-2.p4}

---

### B4-1 · quando as amplitudes são diferentes (um problema clássico)
**Tela:** à esquerda, o **fio de aço** tensionado (vista de cima, estilo da bancada: fio aço, contas rosa) com **dois vibradores na mesma ponta**, dois botões `GERADOR 1` e `GERADOR 2`; as duas ondas viajam no mesmo sentido, uma laranja-claro de amplitude 2 mm, outra laranja-escuro de amplitude 4 mm. Embaixo, o diagrama de **fasores com triângulo** (dois ponteiros somados ponta com cauda, ângulo π/3 entre eles, resultante √7 · 2 mm). Coluna: a conta inteira.
**Coluna:**
- B4-1.1 `FIO DE AÇO: Ø 1 mm · ρ = 8 g/cm³ · F_T = 500 N · f = 100 Hz` [ensina]
- B4-1.2 `y₁ = A cos(kx − ωt + π/6)` · `y₂ = 2A sen(ωt − kx)` · `A = 2 mm` [ensina]
- B4-1.3 `sen(ωt − kx) = cos(kx − ωt + π/2)` e `δ₁₂ = π/2 − π/6 = π/3` [mecânica]
- B4-1.4 `A_res² = A² + (2A)² + 2·A·2A·cos(π/3) = 7A²` e `A_res = √7 · 2 mm = 5,3 mm` [mecânica]
- B4-1.5 `tg δ = (A sen π/6 + 2A sen π/2)/(A cos π/6 + 2A cos π/2) = (½ + 2)/(√3/2) = 5/√3 ⇒ δ = 71°` [mecânica]
- B4-1.6 `μ = ρ π d²/4 = 8000·π·(1,0·10⁻³)²/4 = 6,3 g/m` [mecânica]
- B4-1.7 `v = √(F_T/μ) = √(500/6,3·10⁻³) = 282 m/s` e `I = ½ μ v ω² A_res² ≈ 9,8 W` [mecânica]
- B4-1.8 `I_máx ∝ (A + 2A)² = 9A²` · `I_mín ∝ (2A − A)² = A²` · `RAZÃO = 9` [mecânica]
- B4-1.9 `AMPLITUDES DIFERENTES ⇒ O MÍNIMO NÃO É ZERO` [ensina]

**Palco:** B4-1.p1 fio e os dois geradores; B4-1.p2 conversão seno → cosseno; B4-1.p3 fasores e ângulo; B4-1.p4 triângulo (lei dos cossenos) e resultante; B4-1.p5 fase da resultante; B4-1.p6 massa por metro e velocidade; B4-1.p7 intensidade; B4-1.p8 ponteiros girando, δ varre uma volta e a resultante vai de 6 mm a 2 mm; B4-1.p9 o menor valor marcado em tracejado e a frase; B4-1.p10 selo `AMPLITUDES E FASES QUAISQUER` ao lado da resultante.

**Fala:**
[calm] **Até aqui as duas ondas tinham a mesma amplitude. E quando não têm? Vamos a um problema clássico: um fio de aço fino, tensionado, com dois vibradores mandando ondas no mesmo sentido, na mesma frequência.** {B4-1.1 + B4-1.p1} **A primeira tem dois milímetros de amplitude e fase de trinta graus. A segunda tem o dobro da amplitude e está escrita com seno, que a gente converte para cosseno.** {B4-1.2 + B4-1.p2} **Convertendo, as fases são pi sobre seis e pi sobre dois, e a diferença entre elas é pi sobre três.** {B4-1.3 + B4-1.p3} Em tempo, pi sobre três é um sexto do período: a cem hertz, o período é dez milissegundos, ou seja, uma onda está cerca de um vírgula sete milissegundo na frente da outra.
[thoughtful] **A amplitude da soma sai da lei dos cossenos, a mesma dos ponteiros: raiz de sete vezes dois milímetros, cinco vírgula três milímetros.** {B4-1.4 + B4-1.p4} **A fase da soma sai de onde o ponteiro resultante aponta: setenta e um graus.** {B4-1.5 + B4-1.p5} No ensino médio quase sempre aparecem amplitudes iguais; **aqui é o caso geral, com amplitudes e fases quaisquer.** {B4-1.p10}
[calm] **Agora a intensidade, que a gente já sabe calcular: um meio, vezes a massa por metro, vezes a velocidade da onda, vezes ômega ao quadrado, vezes a amplitude ao quadrado.** {B4-1.6 + B4-1.p6} **Com o fio de um milímetro de diâmetro e o aço a oito gramas por centímetro cúbico, a massa por metro sai seis vírgula três gramas por metro, a velocidade, duzentos e oitenta e dois metros por segundo, e a intensidade, quase dez watts.** {B4-1.7 + B4-1.p7}
[thoughtful] **E se a gente variar a diferença de fase? A amplitude vai de seis milímetros, quando as ondas se somam, até dois, quando se opõem. A razão entre a maior e a menor intensidade é nove.** {B4-1.8 + B4-1.p8} **Repara: com amplitudes diferentes o mínimo não é zero. Para zerar, as amplitudes precisam ser iguais.** {B4-1.9 + B4-1.p9} Nos ponteiros da tela isso salta aos olhos: mesmo quando o ponteiro de dois milímetros aponta exatamente contra o de quatro, o maior vence e ainda sobram dois milímetros.

---

### B4-2 · o fone de cancelamento de ruído
**Tela:** à esquerda, o ruído (curva laranja-escuro) e o antirruído (laranja-claro) com meia volta de fase; a soma (laranja cheio) quase uma reta. À direita embaixo, o gráfico `I_resto/I_ruído` contra a frequência, de 0 a 25 kHz (eixo f com 1 u = 4 kHz), curva `4 sen²(π f Δt)` com Δt = 20 µs; linha tracejada em 1 (`SEM FONE`) e a região abaixo pintada em ciano fraco (`AJUDA`), acima em vermelho-laranja fraco (`PIORA`). Pontos marcados em 1 kHz e 10 kHz.
**Coluna:**
- B4-2.1 `ANTIRRUÍDO: δ = π ⇒ SOMA = 0` [ensina]
- B4-2.2 `AMPLITUDE 90 %: RESTO = 1 − 0,9 = 0,10 A ⇒ I = 1 %` [mecânica]
- B4-2.3 `ATRASO Δt = 20 µs ⇒ ε = ω Δt` [ensina]
- B4-2.4 `1 kHz: ε = 2π·1000·20·10⁻⁶ = 0,13 rad ⇒ RESTO 2A sen(ε/2) = 0,13 A ⇒ 1,6 %` [mecânica]
- B4-2.5 `10 kHz: ε = 1,26 rad ⇒ RESTO 1,18 A ⇒ 138 %` [mecânica]
- B4-2.6 `I_resto/I_ruído = 4 sen²(π f Δt)` [ensina]

**Palco:** B4-2.p1 ruído e antirruído; B4-2.p2 resto de 10 %; B4-2.p3 atraso como fase; B4-2.p4 ponto em 1 kHz; B4-2.p5 ponto em 10 kHz; B4-2.p6 curva inteira com as duas regiões; B4-2.p7 pequeno ícone de fone com a legenda `GRAVE: AJUDA · AGUDO: A ESPUMA`.

**Fala:**
[curious] **Agora uma aplicação que você provavelmente tem no bolso: o fone com cancelamento de ruído.** {B4-2.p1} **Um microfone ouve o ruído, o circuito inverte a onda, e o alto-falante do fone toca o ruído de cabeça para baixo: meia volta de fase, soma zero.** {B4-2.1 + B4-2.p1}
[thoughtful] **Só que nada é perfeito. Se o antirruído sai com noventa por cento da amplitude, sobram dez por cento da amplitude e um por cento da intensidade.** {B4-2.2 + B4-2.p2} Como a intensidade vai com o quadrado, um pequeno erro de volume ainda deixa o cancelamento muito bom. **E tem o atraso: o fone leva um tempinho, digamos vinte microssegundos, entre ouvir e tocar. Esse atraso é uma diferença de fase, ômega vezes o atraso.** {B4-2.3 + B4-2.p3} **Em mil hertz, são treze centésimos de radiano, e sobra um vírgula seis por cento do ruído.** {B4-2.4 + B4-2.p4} **Em dez mil hertz, o mesmo atraso vira mais de um radiano, e o que sobra passa de cem por cento: o fone piora o ruído.** {B4-2.5 + B4-2.p5}
[calm] **O gráfico mostra por que esses fones funcionam melhor no grave: a diferença de fase cresce com a frequência, e o mesmo atraso fica cada vez mais crítico para a soma.** {B4-2.6 + B4-2.p6} Claro que isso aqui é um modelo simples, não o projeto real de um fone: os de verdade usam controle adaptativo e muito mais engenharia; mas **a ideia de fase é essa,** {B4-2.p7} e nos sons agudos quem protege o ouvido é a própria espuma da concha. Por isso, num avião, o fone tira aquele zumbido grave e constante do motor, fácil de prever, e quase não apaga uma conversa ao lado, que tem frequências mais altas e muda a todo instante.

---

### S1 · síntese (paga o gancho)
**Tela:** a cuba do gancho de volta (H1) com as três boias e, ao lado de cada uma, a linha de conta em moldura: `Q: Δr = 0 ⇒ 4`, `R: Δr = 2,0 cm ⇒ 1`, `P: Δr = 3,0 cm ⇒ 0`. No centro, a moldura dupla: `δ = 2π Δr/λ` (âmbar) e `A_res = 2A|cos(δ/2)|`, `I = 4I₀cos²(δ/2)` (laranja e ciano), com a faixa `⟨I⟩ = I₁ + I₂`.
**Coluna:**
- S1.1 `Q · R · P` e os três valores [ensina]
- S1.2 `δ = 2π Δr / λ` [ensina]
- S1.3 `A_res = 2A|cos(δ/2)| · I = 4 I₀ cos²(δ/2)` [ensina]
- S1.4 `⟨I⟩ = I₁ + I₂` [ensina]

**Palco:** S1.p1 boias; S1.p2 a diferença de fase; S1.p3 amplitude e intensidade; S1.p4 a média; S1.p5 faixa do mínimo diferente de zero; S1.p6 a frase final em maiúsculas.

**Fala:**
[calm] **Voltando às três boias: uma sobe o dobro, uma sobe o que uma pontinha só faria, e uma não se mexe.** {S1.1 + S1.p1} **O que decide é a diferença de fase, dois pi vezes a diferença de caminho sobre o comprimento de onda.** {S1.2 + S1.p2} **Com ela, a amplitude é dois A vezes o cosseno de metade da diferença de fase, e a intensidade é quatro vezes o cosseno ao quadrado.** {S1.3 + S1.p3} **E a energia não some: a média é a soma das duas fontes, e as faixas escuras emprestam para as claras.** {S1.4 + S1.p4} **Com amplitudes diferentes, o mínimo deixa de ser zero.** {S1.p5} Se tiver que levar uma frase deste vídeo, leva esta: **onde duas ondas se encontram, quem manda é a diferença de fase, e ela é só a diferença de caminho medida em voltas.** {S1.p6}

---

### S2 · CTA com prévia
**Tela:** cuba com `F₂` batendo só um pouquinho mais rápido que `F₁` (diferença de ~2 %): uma boia no meio sobe e desce com altura que pulsa (curva laranja com envelope tracejado). Cartão `PRÓXIMO VÍDEO · BATIMENTOS` e `CURTA · COMPARTILHE · INSCREVA-SE`.
**Coluna:** nenhuma.
**Palco:** S2.p1 prévia; S2.p2 cartão.

**Fala:**
[curious] **E se uma das pontinhas bater só um pouquinho mais rápido que a outra? A diferença de fase deixa de ser fixa e cresce com o tempo: a boia sobe e desce, e o tamanho da subida pulsa.** {S2.p1} **No próximo vídeo, os batimentos.** {S2.p2}
[happy] Se este vídeo ajudou, deixa o like, compartilha com quem estuda ondas e se inscreve para não perder o próximo.

---

## (c) Matemática linha a linha

Tudo conferido em `verificacao/verifica_25t1.py` (**39/39 OK**; sympy + numpy + scipy). Notação: duas fontes iguais e em fase; `r₁`, `r₂` distâncias da fonte 1 e da fonte 2 ao ponto; `Δr = r₂ − r₁`; mesmas ω e k nas duas ondas; mesma amplitude `A` (C1–C6); amplitudes diferentes em C7.

**C1 · Soma e amplitude (B1-1 a B2-1).**
1. `y₁(t) = A cos(ωt − k r₁)` e `y₂(t) = A cos(ωt − k r₂)`: a fase de chegada é `−k r` (a onda gasta `k r` radianos na viagem).
2. `y = y₁ + y₂ = A[cos(ωt − k r₁) + cos(ωt − k r₂)]`.
3. Identidade `cos a + cos b = 2 cos((a − b)/2) cos((a + b)/2)` com `a = ωt − k r₁`, `b = ωt − k r₂`.
4. `(a − b)/2 = k(r₂ − r₁)/2 = δ/2`, com `δ = k Δr`; `(a + b)/2 = ωt − k(r₁ + r₂)/2`.
5. `y = 2A cos(δ/2) cos(ωt − k(r₁ + r₂)/2)`: oscilação em ω com amplitude `2A|cos(δ/2)|`.
6. Conferência pelos ponteiros (lei dos cossenos, vídeo de MHS): `A_res² = A² + A² + 2A² cos δ = 2A²(1 + cos δ)`; e `1 + cos δ = 2cos²(δ/2)` ⇒ `A_res² = 4A² cos²(δ/2)` ✓ (mesmo resultado; checado simbolicamente).

**C2 · Bancada (B1-2).** `λ = v/f = 0,30/5,0 = 6,0 cm`; `ω = 2πf = 10π rad/s`; `k = 2π/λ`.

**C3 · Escada (B1-2, B2-1, B2-2).** `δ = 2π Δr/λ`; `A_res = 2A cos(δ/2)` com `A = 4,0 mm`; `I/I₀ = 4cos²(δ/2)`:

| Δr (cm) | Δr/λ | δ | 2A cos(δ/2) (mm) | I/I₀ |
|---|---|---|---|---|
| 0 | 0 | 0 | 8,0 | 4 |
| 1,0 | 1/6 | π/3 | 6,93 | 3 (4·(√3/2)² = 4·3/4) |
| 1,5 | 1/4 | π/2 | 5,66 | 2 (4·(√2/2)² = 4·1/2) |
| 2,0 | 1/3 | 2π/3 | 4,0 | 1 (4·(1/2)² = 4·1/4) |
| 3,0 | 1/2 | π | 0 | 0 |

**C4 · Fase pelo tempo (B1-2).** `Δt = Δr/v = 0,030/0,30 = 0,10 s`; `ωΔt = 10π·0,10 = π = kΔr` ✓ (`δ = kΔr = ωΔt`, pois `Δr = vΔt` e `ω = kv`).

**C5 · As três boias (H1, B2-3, S1).** Fontes em x = ∓6,0 cm; `x = (r₁² − r₂²)/(4·6)`, `y = √(r₁² − (x + 6)²)`:
- Q: r₁ = r₂ = 15,0 ⇒ (0; 13,75) cm, `Δr = 0`, `I/I₀ = 4`;
- R: r₁ = 15,0; r₂ = 17,0 ⇒ (−2,67; 14,63) cm, `δ = 2π·2/6 = 2π/3`, `I/I₀ = 1`;
- P: r₁ = 15,0; r₂ = 18,0 ⇒ (−4,13; 14,88) cm, `δ = π`, `I/I₀ = 0`.

**C6 · Energia (B3-1).**
1. `⟨I⟩ = (1/2π) ∫₀^{2π} 4I₀cos²(δ/2) dδ`.
2. `4cos²(δ/2) = 2(1 + cos δ)`.
3. `∫₀^{2π} 2(1 + cos δ) dδ = [2δ + 2 sen δ]₀^{2π} = 4π`.
4. `⟨I⟩ = 4π I₀/(2π) = 2I₀ = I₁ + I₂` ✓ (Moysés 5.5.5: o termo de interferência tem média zero). As áreas acima e abaixo de `2I₀` são iguais (checado numericamente).
5. **Limite honesto (para o Kaio, não para a tela):** para duas fontes de **deslocamento fixo** num plano, a média angular da intensidade em toda a volta é `2I₀[1 + J₀(kd)]`; com `d = 2λ` (`kd = 4π`) isso dá **2,32 I₀** e não 2 I₀ (+16 %), porque cada fonte sente a onda da outra. Só para `d ≫ λ` (`J₀ → 0`) a potência total é a soma. A frase do vídeo vale como **média sobre a fase** (exata) e a nota do B3-1.p5 diz isso; ver decisão 6.

**C7 · Problema 6 do Moysés (B4-1).** `y₁ = A cos(kx − ωt + π/6)`, `y₂ = 2A sen(ωt − kx)`, `A = 2 mm`, `f = 100 Hz`, fio `Ø 1 mm`, `ρ = 8 g/cm³`, `F_T = 500 N`.
1. `sen(ωt − kx) = cos(ωt − kx − π/2) = cos(kx − ωt + π/2)` ⇒ `δ₂ = π/2` (e `δ₁ = π/6`).
2. `δ₁₂ = δ₂ − δ₁ = π/3`.
3. `A_res² = A² + (2A)² + 2·A·2A·cos(π/3) = A² + 4A² + 2A² = 7A²` ⇒ `A_res = √7·A = 5,29 mm`.
4. `tg δ = (A sen δ₁ + 2A sen δ₂)/(A cos δ₁ + 2A cos δ₂) = (1/2 + 2)/(√3/2 + 0) = 5/√3` ⇒ `δ = 70,9° = 1,237 rad`. A onda resultante: `y = 5,29 mm · cos(kx − ωt + 1,24 rad)` (soma numérica confere).
5. `μ = ρπd²/4 = 8000·π·(1,0·10⁻³)²/4 = 6,28·10⁻³ kg/m`; `v = √(F_T/μ) = √(500/6,28·10⁻³) = 282 m/s`; `ω = 200π rad/s`.
6. `I = ½μvω²A_res² = ½·6,28·10⁻³·282·(200π)²·(5,29·10⁻³)² = 9,8 W`.
7. Máx e mín: `A_res,máx = A + 2A = 6 mm`, `A_res,mín = 2A − A = 2 mm` ⇒ `I_máx/I_mín = ((A₁ + A₂)/(A₂ − A₁))² = 9` (`I_máx = 12,6 W`, `I_mín = 1,40 W`).

**C8 · Fone de cancelamento (B4-2).** Modelo: ruído `A cos ωt`; antirruído `−A' cos(ω(t − Δt))`, com ganho `A'/A` e atraso Δt.
1. Ideal: `A' = A`, `Δt = 0` ⇒ soma 0.
2. Erro de amplitude (`A' = 0,9A`, `Δt = 0`): resto `0,1A`, intensidade `0,1² = 1 %`.
3. Atraso: `ε = ωΔt`; resto `A|1 − e^{−iε}| = 2A sen(ε/2)`; `I_resto/I_ruído = 4 sen²(ε/2) = 4 sen²(πfΔt)`.
4. `Δt = 20 µs`: 1 kHz ⇒ `ε = 0,1257 rad`, resto `0,1256A`, **1,58 %**; 10 kHz ⇒ `ε = 1,2566 rad`, resto `1,1756A`, **138 %** (pior que sem fone); a curva cruza 100 % em `f = 1/(6Δt) = 8,33 kHz` e tem máximo 4 em `f = 1/(2Δt) = 25 kHz`.
5. Aviso: é um **modelo** (os fones reais são adaptativos e combinam isolamento passivo com controle em malha), dito na fala.

**C9 · Longe das fontes (B2-3).** `Δr ≈ d sen θ`, `d = 12 cm = 2λ`, `δ = k d sen θ = 4π sen θ`, `I = 4I₀cos²(2π sen θ)`.
- Máximos: `d sen θ = nλ` ⇒ `sen θ = n/2` ⇒ `θ = 0°, 30°` (e 90°, rasante, que não se desenha);
- Zeros: `d sen θ = (n + ½)λ` ⇒ `sen θ = 1/4, 3/4` ⇒ `θ = 14,48°, 48,59°` (as 4 linhas paradas do EP. 17: `|Δr| ≤ d`, `(n + ½)·6 < 12 ⇒ n = 0, 1`).

**C10 · Fontes defasadas (B3-2).** Fonte 2 atrasada de meio período: `y₂ = A cos(ωt − k r₂ − π)`; a diferença de fase na boia é `δ = k Δr + Δφ` com `Δφ = π` (a fórmula do B2 vale igual, só muda a conta de δ).
- Q (Δr = 0): `δ = π` ⇒ `I/I₀ = 4cos²(π/2) = 0`;
- P (Δr = 3,0 cm, `kΔr = π`): `δ = 2π` ⇒ `4cos²(π) = 4`;
- R (Δr = 2,0 cm, `kΔr = 2π/3`): `δ = 5π/3` ⇒ `4cos²(5π/6) = 4·(3/4) = 3`.
O mapa se desloca (a faixa central, antes clara, vira escura).

---

## (d) Cobertura dos livros, seção a seção

| Livro / seção | O que entra | O que fica fora e por quê |
|---|---|---|
| Moysés §5.3(c) superposição (p. 106) | A1: a soma das soluções é solução (uma frase) | dedução: já no vídeo da equação de onda em cordas |
| Moysés §5.5(a) ondas no mesmo sentido, (5.5.1)–(5.5.8), Fig. 5.15 (p. 109–110) | B1-2, B2-1, B2-2, B3-1, B4-1: δ₁₂ como "diferença de fase", A² com o termo cruzado, I = I₁ + I₂ + 2√(I₁I₂) cos δ₁₂ (como Imax/Imin do B4-1), I_máx = 4I₁ e I_mín = 0 para I₁ = I₂, a média (5.5.5 ⇒ I₁ + I₂ no B3-1) | a forma geral (5.5.5) com I₁ ≠ I₂ aparece só como as razões de B4-1 (decisão 8); Fig. 5.15 vira o gráfico do B3-1 |
| Moysés §5.5(b) sentidos opostos (p. 110–111) | — | EP. 22 (ondas estacionárias); o A1 não as menciona |
| Moysés §5.5(c) batimentos, velocidade de grupo (p. 111–112) | S2 (só a prévia) | EP. 21 e EP. 18 |
| Moysés cap. 5, Problema 6 (p. 120) | **B4-1 inteiro** (a), (b), (c) | os outros problemas do cap. 5 ficam para o integrador (P4 batimentos: EP. 21; P5 velocidade de grupo: EP. 18) |
| Moysés §6.8 interferência em mais dimensões, (6.8.1)–(6.8.10), Fig. 6.26–6.28 (p. 145–147) | B2-1 (6.8.5 pelo mesmo caminho), B1-2 e B2-2 (6.8.6 e 6.8.8), B2-3 (hipérboles = linhas nodais, 6.8.9–10, Young em uma frase) | a dedução das distâncias R ≫ d com r₁ ≈ r₂ ≈ R (6.8.2–6.8.4) fica como "longe, Δr ≈ d sen θ" (C9); o decaimento 1/R das amplitudes é ignorado no mapa (decisão 7) |
| Moysés §6.5 ondas em mais dimensões | — (já no EP. 17) | — |
| Moysés cap. 6 problemas de interferência (p. 152 em diante) | — | **não conferidos nesta etapa**: serão listados na proposta do integrador (EP. 23) |
| Sears §15.6 (Fig. 15.20–15.22, eq. 15.27, p. 132–134) | A1 (superposição linear) | pulsos que se cruzam: já no EP. 14 e 17 |
| Sears §16.6 (p. 175–177): Fig. 16.21–16.22, **ATENÇÃO** (p. 175), Ex. 16.13, fone (Fig. 16.24) | B3-1 (energia "canalizada", frase do ATENÇÃO), B2-3 (Ex. 16.13 em uma frase: d = 0,35 m, construtiva em 1000 e 2000 Hz, destrutiva em 500 e 1500 Hz), B3-2 e B4-2 (fone de redução de ruído, Fig. 16.24) | a resolução completa do Ex. 16.13 (Pitágoras 4,47 − 4,12 m) fica para o integrador (EP. 23) |
| Sears problemas 15.30–15.35 e 16.34–16.37 | — | integrador (EP. 23) |
| Sears vol. 4 cap. 35 (interferência da luz, intensidade 35.3) | — | **não conferido** (os PDFs do projeto só têm os volumes 1 e 2); só como pista de que a conta do B2-2 é a mesma da luz |
| Feynman vol. 1 cap. 29 | consulta (soma de fasores) | **não conferido** nesta etapa |

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

- **EP. 02 (energia, fase e superposição de MHS, yt_0074):** ponteiros, A² = A₁² + A₂² + 2A₁A₂cos(φ₂ − φ₁) e batimentos de MHS. **Aqui só são usados** (A1 em uma frase; B2-1.5 confere a amplitude pelos ponteiros; B4-1 aplica a lei dos cossenos sem deduzir).
- **EP. 09 e EP. 11 (batimento como troca de energia; dois osciladores acoplados):** nada aqui.
- **EP. 15 e EP. 16 (equação de onda, energia e intensidade):** `y = y₁ + y₂` e `I ∝ A²` retomados no A1 em uma frase cada; a potência `½μvω²A²` aparece em B4-1 como ferramenta.
- **EP. 17 (reflexão, transmissão e ondas 2D, yt_0089):** duas fontes como "onde a água fica parada" com Δr = nλ e (n + ½)λ, **sem** intensidade 4I₀cos²(δ/2). **Aqui entra a intensidade, o mapa e a escada**; o EP. 17 é citado no B2-3 só pelo título e a geometria (d = 12 cm, 4 linhas) é reaproveitada, não refeita.
- **EP. 18 (dispersão e velocidade de grupo):** nada.
- **EP. 21 (batimentos, 2.5-T2):** só a prévia no S2 (a diferença de fase deixa de ser fixa). Nenhuma conta de frequências próximas.
- **EP. 22 (ondas estacionárias, 2.5-T3):** nenhuma menção às ondas de sentidos opostos.
- **EP. 23 (integrador do módulo 2.5):** Ex. 16.13, alto-falantes com números, mais pulsos (Sears 15.30–15.35), outras razões de intensidade, interferência por reflexão.
- **Módulo 2.6 (som):** nível sonoro em dB não aparece (o B4-2 usa porcentagem de intensidade), cancelamento ativo só como aplicação da fase.
- **Fora:** coerência parcial, difração por fenda, filmes finos (Sears vol. 4).

---

## (f) Duração e decisões

**Duração:** contagem em `fonte/contagem.txt` (`conta_fala.py`): fala com **2.865 palavras ≈ 15:55** a 3 palavras/s, **98 gatilhos** em 14 âncoras (H1, A1, R1, B1-1, B1-2, B2-1, B2-2, B2-3, B3-1, B3-2, B4-1, B4-2, S1, S2), todos os intervalos entre 5 palavras e 40 s (maior intervalo: 90 palavras ≈ 30 s). Dentro de 15–20 min; folga de ≈ 4 min para o que o refino acrescentar. Nada a cortar.

**Livros:** conferidos nos PDFs (Moysés §5.5, §6.8 e o Problema 6 do cap. 5; Sears §15.6, §16.6 e os problemas de interferência). **Não conferidos:** Moysés, problemas de interferência do cap. 6; Sears vol. 4 cap. 35; Feynman. As citações de página acima são as dos livros.

**Decisões do Kaio (com a minha recomendação; sigo a recomendação se você não disser nada):**
1. **Número:** yt_0092 · FÍSICA II · EP. 20, como na tabela. *Recomendo confirmar.*
2. **Ideia única e escopo:** "a diferença de fase tem endereço" (δ = kΔr), com amplitude, intensidade e energia; **sem** batimentos e **sem** estacionárias; amplitudes diferentes só no B4-1. *Recomendo manter.*
3. **Aparato:** a cuba do EP. 17 (mesmos números) como aparelho principal e o fio de aço só no B4-1 (problema clássico do Moysés). O padrão prevê "duas cordas / corda presa" para o 2.5; aqui a cuba é melhor porque o δ muda de ponto a ponto e dá o mapa. *Recomendo cuba.*
4. **Three.js:** **uma só cena** (H1, reaproveitada no S1 como retorno rápido): o aparelho "campo de altura" do EP. 17 com três boias. Todo o resto no Manim 2D (mapa de intensidade como imagem). *Recomendo.* Alternativa: H1 também em 2D (vista de cima com boias que sobem e descem em círculos de raio proporcional à amplitude) e **zero Three.js**.
5. **Escada 4, 3, 2, 1, 0:** é o fio condutor do vídeo (tabela que cresce coluna a coluna). Os números inteiros vêm de Δr = 0; 1,0; 1,5; 2,0; 3,0 cm com λ = 6,0 cm. *Recomendo manter.*
6. **Energia (B3-1):** a frase "média = soma das duas fontes" é exata como **média sobre a fase** (C6.4). A potência total das duas fontes na cuba (d = 2λ) difere dessa média em +16 % (C6.5); o vídeo diz isso em uma frase ("um pequeno ajuste de uns dezesseis por cento"). *Recomendo manter a frase; alternativa: cortar a frase e deixar só "média ao longo de muitas franjas" (−15 s).*
7. **Mapa sem queda 1/√r:** o mapa e as boias usam amplitudes iguais em todos os pontos (esquema), dito no handoff como "mapa de intensidade relativa" (sem rótulo de escala absoluta). *Recomendo.*
8. **Amplitudes diferentes (B4-1):** usar o Problema 6 do Moysés inteiro (≈ 2:30) em vez de uma versão com números da cuba. *Recomendo.* Alternativa: cortar a conta da fase (B4-1.5) e a intensidade em watts (B4-1.6/7) e deixar só amplitude, razão 9 e "o mínimo não é zero" (−1:15).
9. **Eletromagnetismo (≤ 5):** só **1** comparação: Young com luz e a medida do comprimento de onda da luz (B2-3, duas frases). Camada antirreflexo e filmes finos ficaram de fora. *Recomendo.*
10. **Ensino médio (≤ 5):** **3** (cartão do R1, ✓ do B2-2 e a frase do B4-1). *Recomendo.*
11. **Fone (B4-2):** modelo simples de atraso e ganho, com Δt = 20 µs e resultados 1,6 % (1 kHz) e 138 % (10 kHz). É uma ilustração, não um projeto de fone; o aviso fica na fala. *Recomendo manter.*
13. **Fontes defasadas (B3-2, 47 s):** extensão curta que prepara o fone (a segunda fonte invertida). Se o Kaio achar que foge da "uma ideia", corta-se sem perder nada do resto (≈ 15:10). *Recomendo manter.*
12. **Prévia no S2:** batimentos (próximo vídeo) em ~15 s: cuba com `F₂` 2 % mais rápida e a boia pulsando. *Recomendo.*

**Próximo passo (etapa 2, só se você mandar seguir):** quadros-alvo (imagem do estado final de cada beat importante), com a **escada 4-3-2-1-0**, o mapa de intensidade, o fasor-losango e o gráfico do fone.
