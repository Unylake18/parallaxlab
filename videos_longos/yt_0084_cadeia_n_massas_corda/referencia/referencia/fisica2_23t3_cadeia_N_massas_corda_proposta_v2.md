# Proposta v2 · Física II 2.3-T3 · Cadeia de N massas e o limite contínuo (a corda)
**yt_0084 · FÍSICA II · EP. 12** (provisórios, da tabela `pautas/fisica2_padrao/numeracao_2.1_a_2.6.md`; irmãos: 2.3-T1 = yt_0082 · EP. 10, 2.3-T2 = yt_0083 · EP. 11; confirmar com o Kaio) · Atlas F2-2.3-T3 · teoria · 15–20 min · 2026-12-03

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 07 e EP. 08 (`pautas/fisica2_22t2/`, `pautas/fisica2_22t3/`), com as lições dos previews já embutidas: origem de todo gráfico num cruzamento inteiro da retícula, gráfico nasce com o tempo ou com o cursor (nunca pronto), palco novo no 1º gatilho de cada lote, a caneta ocupa a âncora (nada de conta pronta esperando a fala), nada abaixo de y = −3,6 u, coluna em x = +0,6 u, selo em y = +3,05. Fundo 43 "fio de luz" parado.

**Aparato do vídeo:** o módulo 2.3 é "duas massas e três molas" (padrão §3). Aqui ele cresce: (1) abre com a **bancada do T1** (parede, k, m, κ, m, k, parede; m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m, 1 u = 12 cm, combinada com a thread do T1); (2) vira a **corda de contas**: um fio leve esticado com tensão F_T = 2,0 N entre dois suportes a 1,0 m, com N contas iguais igualmente espaçadas, que oscilam na vertical (Moysés Fig. 4.19–4.22 e Fig. 5.23). A corda de contas é o aparato do módulo 2.4 ("a corda com contas brancas"), então o vídeo entrega a bancada para o módulo seguinte.

Base (conferida nos PDFs de `docs\livros` em 2026-12-03; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed.:**
  - **§4.6 Oscilações acopladas**, p. 88–94. *Interpretação física* (p. 90: coordenadas normais, "nas coordenadas normais, o sistema se desacopla", **modo normal de vibração** = as partículas "oscilam com a mesma frequência, e estão sempre em fase ou em oposição de fase", "a solução geral… superposição dos modos normais"); *Outros exemplos* (p. 92: **oscilações longitudinais**, Fig. 4.16–4.18, ω₀² = k/m e ω₂² = 3k/m com molas iguais; **oscilações transversais**, Fig. 4.19, "as 3 molas estão igualmente esticadas", tensão T₀ = k(a − d)); p. 93: Fig. 4.20, **pequenas oscilações**, |y| ≪ a, "o comprimento das molas sofre uma variação desprezível… a tensão continua tendo magnitude ≈ T₀, mas a direção passa a ter uma componente vertical", (4.6.28) F₁ = −T₀ sen θ₁ ≈ −T₀ tg θ₁ = −T₀ y₁/a, (4.6.30) F₁₂ ≈ −T₀(y₁ − y₂)/a, (4.6.31), (4.6.32) **ω₀² = T₀/ma**; p. 94: (4.6.33) ω² = 3T₀/ma, **"Um sistema com N graus de liberdade tem N modos normais de vibração, cada um deles associado a uma frequência de oscilação comum de todas as partículas. A solução geral é a superposição de todos os modos normais."**, Fig. 4.22 (4 modos transversais de 4 partículas, "numerados em ordem de frequência crescente… quanto maiores os ângulos formados pelas molas com o eixo horizontal, maior a força restauradora por unidade de deslocamento e massa").
  - **§5.7 Modos normais de vibração**, p. 114–115: Fig. 5.23 **"Corda como limite de osciladores acoplados"**, "como foi mostrado por **Lagrange em 1759**, podemos considerar a corda como caso limite de um sistema de N osciladores acoplados, de massas μl/N e comprimento total l, igualmente espaçados, quando N → ∞. Os modos normais de vibração deste sistema tendem aos da corda, neste limite"; (5.7.2) y = A(x) cos(ωt + δ); (5.7.8) k_n = nπ/l; frequências dos modos. O Moysés **não faz** a conta da cadeia finita (só enuncia o limite); ela é a conta clássica de Lagrange, feita aqui linha a linha e conferida na verificação.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 15:** **§15.8 Modos normais de uma corda** (p. 139–143): λ_n = 2L/n (15.31), **f_n = n v/2L = n f₁** (15.33), "série harmônica", **"Um modo normal de um sistema oscilante é um movimento no qual todas as partículas do sistema se movem senoidalmente com a mesma frequência"**, "um oscilador harmônico, que contém apenas uma partícula oscilante, possui apenas um modo normal… Essa corda… possui um número infinito de modos normais porque ela é constituída por um número muito grande (efetivamente infinito) de partículas", "É possível representar qualquer movimento da corda como uma superposição de modos normais" (Fig. 15.28, corda puxada a L/4), v = √(F/μ) (15.14), f₁ = (1/2L)√(F/μ) (15.35); **Exemplo 15.7** (contrabaixo gigante: L = 5,00 m, μ = 40,0 g/m, f₁ = 20,0 Hz, F = 1.600 N); **Teste de compreensão da Seção 15.8** (tocar no meio da corda: que modos somem?). O Sears não trata a cadeia discreta.
- **Feynman, *Lições* vol. 1** (consulta): **§49-4 Pêndulos acoplados** ("uma coisa mecânica simples com apenas dois graus de liberdade… tem somente dois modos", tentativa com a mesma frequência e amplitudes A, B, "a necessidade de que ambas as equações sejam consistentes é uma exigência que a frequência seja algo muito especial", A = B e A = −B); **§49-5 Sistemas lineares** ("o princípio mais geral e maravilhoso da física matemática", **"qualquer sistema linear vibrante é equivalente a um conjunto de osciladores harmônicos independentes, com as frequências naturais correspondendo aos modos"**, ponte para a mecânica quântica); §49-2 (modos da corda presa).

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras com tela, coluna e fala (gatilhos em **negrito**), (c) matemática linha a linha, (d) cobertura dos livros, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_23t3.py` + `saida.txt`: sympy + numpy + scipy (EDO da cadeia integrada), **104/104 OK** (90 da v1 + 14 dos degraus novos);
- `fonte/conta_fala.py` + `contagem.txt`: palavras, gatilhos e intervalos;
- `quadros_alvo_v2/` e `fisica2_23t3_handoff_v2.md` + zip;
- seção **(g) O que mudou da v1 para a v2** no fim deste arquivo (refino do Kaio filtrado em 2026-12-03).

Fase: **proposta v2 + quadros-alvo v2 + handoff do preview v1 silencioso** (o preview ainda não rodou; esta v2 incorpora o refino do Kaio antes do primeiro render). Sem voz, sem entrega.

---

## (a) Ideia única e gancho

**Ideia única.** *Um modo normal é um padrão de deslocamentos que a matriz das molas só estica, sem torcer: um autovetor. Com N contas num fio esticado, os autovetores são senos amostrados nas contas, há exatamente N deles, e as frequências seguem ω_n = 2ω₀ sen(nπ/2(N+1)). Quando as contas ficam muitas e coladas, com a massa espalhada pelo fio, os primeiros modos viram sen(nπx/L) e as frequências viram a escada f_n = n v/2L, com v = √(F_T/μ): a corda é a cadeia vista de longe.*

**Gancho (objeto que gera a equação).** Abre com `E SE FOSSEM TRÊS MASSAS? E CEM?` no topo (a pergunta que o EP. 11 deixa no CTA, sem citar o vídeo; a thread do T2 confirmou a frase). Uma corda de contas: fio de 1,0 m, tensão 2,0 N, e a massa de 2,0 kg dividida igualmente entre as contas (cada conta carrega o pedaço de fio à sua volta, μ = 2,0 kg/m). A corda balança no seu modo mais baixo e um mostrador marca o **período**. A corda é trocada, mantendo comprimento, tensão e massa por metro: 1 conta → 2,22 s; 2 contas → 2,09 s; 3 contas → 2,05 s; 7 → 2,01 s; 15 → 2,00 s; 47 → 2,000 s. Ao lado, o segundo e o terceiro modo da corda de 3 contas (1,11 s e 0,85 s) e da corda de 47 (1,00 s e 0,668 s): com 47 contas os períodos ficam 2 : 1 : ⅔, a escada de uma corda de violão; com 3 contas, não. Pergunta: **`QUANTAS CONTAS FAZEM UMA CORDA?`** (a linha do topo se transforma nela).

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação (combinada com o T1) | Bancada longitudinal: `x₁, x₂`, `m`, `k` (molas da parede), `κ` (mola do meio), ω₁ = 4,0 e ω₂ = 8,0 rad/s. Matriz das molas **K** e matriz das massas **M** (letras retas em negrito, para não colidir com o k da mola). Corda de contas: deslocamento vertical da conta j = `y_j` (j = 1 … N), espaçamento `a`, massa de cada conta `m = μ a`, tensão `F_T`, comprimento `L = (N + 1) a`. **ω₀² = F_T/(m a)** (Moysés 4.6.32). Número do modo `n`. Grandeza auxiliar adimensional **c = 2 − ω²/ω₀²** (no B3 vira c = 2 cos φ). Coeficientes da projeção no B2-5: **α₁, α₂, α₃** (não c₁…c₃, para não colidir com o c). Passo de fase de uma conta para a outra **φ** (âmbar; fala "phi"); **θ** fica só para o ângulo do fio no B2-1 (fala "téta"). Nada de λ para autovalor (λ é comprimento de onda, lima, e aparece só no B4-3, λ_n = 2L/n, e no S1, λ ≫ a). Nada de k para número de onda: o vídeo não usa número de onda (isso é do módulo 2.4). ξ não aparece |
| Cores (padrão §2) | x₁ laranja-claro `#F2A65E`, x₂ laranja-escuro `#B8692E` (superposição A, igual ao T1); `y_j`, vetor do modo **v**, amplitudes `A_j`, forma sen(nπx/L) laranja `#D2823A`; ω, ω₀, ω_n, f, f_n, T, v (velocidade da onda) violeta `#9C8CFF`; aceleração verde `#3FE08B`; F_T e forças azul `#5AA2FF`; k, κ e a matriz **K** azul-gelo `#9CC7FF`; m, μ e a matriz **M** rosa `#FF7EB6`; θ (ângulo do fio) e φ (passo de fase) âmbar `#FFC24D`; a, L cinza GEO `#B8C4DA`; c, n, N, números e det brancos `#F5F7FF`; λ lima `#B4F05A` (B4-3 e S1) |
| Fala | "ômega", "ômega zero", "ômega ene", "téta" (só o ângulo do fio), "phi" (o passo de fase), "alfa um, alfa dois, alfa três", "kappa" (a constante da mola do meio), "a tensão no fio", "a massa por metro" (μ), "a distância entre as contas" (a), "o comprimento" (L), "o número do modo" (n), "o número de contas" (N), "a matriz das molas" (**K**), "a matriz das massas" (**M**), "o determinante"; c é "o número c"; nunca a letra solta; nenhuma menção a vídeo anterior; "No próximo vídeo" só no S2 |
| Coluna | alinhada à esquerda em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (com selo: selo em +3,05 e linhas a partir de 2,25). Mais de 8 linhas: sobe e ficam as 3 últimas. Desenho e gráficos à esquerda (x ≤ 0). Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe. Matrizes em MathTex com colchetes, entradas brancas e a letra da matriz na cor dela |
| Corda de contas (B2–B4) | suportes com face em x = −7,0 e x = −1,0 (L = 1,0 m = 6 u; 1 u = 16,7 cm na horizontal), fio em **y = 1,5**; contas com raio 0,13 u (fundo `#2A3442`, borda rosa); fio aço `#7A8696` 2 px; tensão `F_T` em azul nas pontas, só quando citada. **Altura ampliada 3×** (pequenas oscilações de verdade: amplitude real de 4 cm, desenhada como 12 cm = 0,72 u; legenda GEO 14 px `ALTURA AMPLIADA 3×` em (−4, 2,55)). Contas andam pela EDO da cadeia (RK4) em 1× |
| Painel ω × n (B3-4, B4-1, B4-2) | origem em (−7, −3), n na horizontal com **0,5 u por modo** (n até 12 em x = −1), ω na vertical com **1 u = 8 rad/s** (até 24 rad/s em y = 0); grade própria via `papel(ax, area)` só dentro do painel, na cor #1A4A58, porque a escala de n não é 1 u |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap`; nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela** (o que aparece), **Coluna** (uma linha por gatilho, `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.p`), **Fala** (gatilhos em **negrito**, na ordem do texto).

---

### H1 · quantas contas fazem uma corda?
**Tela:** abre com `E SE FOSSEM TRÊS MASSAS? E CEM?` no topo (y = 3,05), **fixa durante H.1–H.3**; no H.4 a linha se transforma (`TransformMatchingStrings`) em `QUANTAS CONTAS FAZEM UMA CORDA?`. Corda de contas larga (suportes com face em x = −6,5 e x = +2,5; fio em y = 1,0), balançando no modo 1 pela fórmula exata; mostrador à direita (x = 4,8): `N = 1` e `T₁ = 2,22 s` (violeta). A cada troca, a corda some para cima (0,4 s) e a nova desce no lugar já balançando; o mostrador conta N = 1, 2, 3, 7, 15, 47 e o período 2,22; 2,09; 2,05; 2,01; 2,00; 2,000 s; abaixo da frase do mostrador, uma régua de pontinhos violeta guarda os seis períodos (o histórico encosta em 2). Embaixo (y = −1,6 a −3,2), duas faixas pequenas lado a lado: `3 CONTAS` com os modos 2 e 3 (períodos 1,11 s e 0,85 s) e `47 CONTAS` com os modos 2 e 3 (1,00 s e 0,668 s), cada uma com a razão dos períodos `2,05 : 1,11 : 0,85` e `2,00 : 1,00 : 0,668`. A régua do histórico fica em y ≈ −1,8 (à direita, abaixo da frase de y = −0,6) enquanto as faixas não existem; no H.p2 ela sobe para y = 0,1, entre o mostrador e a frase, e as faixas ocupam y = −1,7 a −3,4 com 0,3 u de folga entre elas.
**Coluna (centrada em x = 4,8, uma linha por vez em y = −0,6):**
- H.1 `MESMO FIO, MESMA TENSÃO, MESMA MASSA POR METRO` [ensina]
- H.2 `MAIS CONTAS: O PERÍODO ENCOSTA EM 2 s` [ensina]
- H.3 `47 CONTAS: 2 : 1 : ⅔, COMO NUM VIOLÃO` [ensina]
- H.4 `QUANTAS CONTAS FAZEM UMA CORDA?` (a linha do topo se transforma) [ensina]

**Palco:** H.p1 ("troca por duas contas") começam as trocas; H.p2 ("os outros dois jeitos") as faixas de baixo nascem.

**Fala:**
[curious] Um fio de um metro, bem esticado, com contas penduradas. Toda a massa do fio está nas contas: cada conta carrega o pedaço de fio que está em volta dela. **Mesmo fio, mesma tensão, a mesma massa por metro.** Com uma conta só, ela sobe e desce e leva dois segundos e vinte e dois centésimos para ir e voltar.
[thoughtful] **Agora troca por duas contas, depois três, sete, quinze, quarenta e sete.** O comprimento é o mesmo, a tensão é a mesma, a massa só foi dividida em pedaços menores. **E o período vai encostando num número redondo: dois segundos.** Mais contas, e ele quase não muda mais.
[curious] Mas o mais bonito não é esse. **Olha os outros dois jeitos de balançar.** Com três contas, os períodos não têm nada de especial. **Com quarenta e sete, eles ficam dois, um e dois terços de segundo: a mesma escada de uma corda de violão,** o dobro, o triplo da frequência.
[curious] **Então em algum momento uma fileira de contas vira uma corda. Quantas contas fazem uma corda? E de onde sai essa escada?**

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 12` (pequeno, turquesa) sobre `CADEIA DE N MASSAS E A CORDA` e `NESTE VÍDEO: DE DUAS CONTAS A UMA CORDA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: a bancada do T1 (parede, k, m, κ, m, k, parede) entra à esquerda e mostra, um depois do outro, o modo em fase e o modo em oposição (1 u = 12 cm, amplitudes de 6 cm, pela fórmula exata), com os rótulos `ω₁ = 4,0 rad/s` e `ω₂ = 8,0 rad/s` voando para baixo de cada um.
**Coluna:**
- A.1 título + `NESTE VÍDEO: DE DUAS CONTAS A UMA CORDA`
- A.2 bancada com o modo em fase e `ω₁ = 4,0 rad/s`
- A.3 modo em oposição e `ω₂ = 8,0 rad/s`
- A.4 `DOIS GRAUS DE LIBERDADE, DOIS MODOS` (y = −3,0, centrado) [ensina]

**Fala:**
[happy] Fala, pessoal! Bem-vindos ao Parallax Lab. **Hoje a gente sai de duas massas presas por molas e chega numa corda de violão, sem pular nenhum degrau.**
[thoughtful] Começa com um sistema simples: duas massas presas por três molas. **Quando as duas saem juntas, para o mesmo lado, a mola do meio nem trabalha, e elas balançam a quatro radianos por segundo.** **Quando saem em sentidos opostos, a mola do meio é esticada dos dois lados, e o ritmo dobra: oito radianos por segundo.**
[thoughtful] **Dois graus de liberdade, dois modos.** Esses dois saíram de um truque: somar e subtrair as equações. Só que com três massas, ou quarenta e sete, não existe truque à vista. Hoje a gente troca o truque por uma receita, e a receita tem nome: autovetor.

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO), título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado; três linhas com desenhinho à esquerda (corda com 1, 2, 3 barrigas; uma régua com F e μ; um violão de traço simples). No 4º gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `DE ONDE VEM O n? E A RAIZ?`; o cartão encolhe para o slot fixo do canto inferior direito (mini-cartão) e some antes do B1-1. ✓ depois: as linhas 1 e 2 no B4-3; a linha 3 também no B4-3 (o seno que zera nas pontas).
**Coluna (dentro do cartão):**
- R.1 `f_n = n v / 2L` (n = 1, 2, 3, …) [ensina]
- R.2 `v = √(F_T/μ)` "DADA PRONTA" [ensina]
- R.3 `ONDA ESTACIONÁRIA: NÓS NAS PONTAS` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `DE ONDE VEM O n? E A RAIZ?` [ensina]

**Fala:**
[thoughtful] Essa escada você já viu no ensino médio. **A frequência do harmônico de número n é n vezes a velocidade da onda sobre duas vezes o comprimento da corda.** **A velocidade vem pronta: raiz da tensão sobre a massa por metro.** **E a figura é uma onda estacionária, com nós presos nas pontas.**
[curious] Tudo certo, e tudo decorado. **Por que só números inteiros? E de onde sai essa raiz?** No ensino médio a corda já nasce contínua. Hoje a gente constrói a corda conta por conta, e as duas fórmulas vão aparecer sozinhas no fim da conta.

---

### B1-1 · as equações em forma de matriz
**Tela:** bancada do T1 à esquerda, em cima (piso em y = 1,5; paredes com face em x = −7,0 e 0,0; blocos 0,8 u com equilíbrio em x = −5 e −2), andando num movimento qualquer (x₁ = 6 cm, x₂ = 0 soltos do repouso: a mistura dos dois modos, pela fórmula exata), com setas de força finas em azul `#5AA2FF` sobre cada bloco no 1º gatilho (−k x₁ e −κ(x₁ − x₂), rótulos voando para a coluna). As equações chegam na coluna.
**Coluna:**
- B1-1.1 `m ẍ₁ = −k x₁ − κ(x₁ − x₂)` [ensina] (os termos voam das molas)
- B1-1.2 `m ẍ₂ = −k x₂ − κ(x₂ − x₁)` [mecânica]
- B1-1.3 `m ẍ₁ = −(k + κ) x₁ + κ x₂` · `m ẍ₂ = κ x₁ − (k + κ) x₂` [mecânica] (glyph map: abre o parêntese e junta)
- B1-1.4 `M ẍ = −K x` com `M = [[m, 0],[0, m]] = [[0,50, 0],[0, 0,50]] kg` e `K = [[k + κ, −κ],[−κ, k + κ]]` [ensina] (as entradas voam das duas linhas)
- B1-1.5 `K = [[20, −12],[−12, 20]] N/m` (unidade fora do colchete) [mecânica]

**Palco:** B1-1.p1 ("solta só a primeira") a bancada recomeça com x₁ = 6 cm e x₂ = 0.

**Fala:**
[thoughtful] Começa pela força em cada massa. **Na primeira, a mola da parede puxa de volta na proporção do deslocamento dela, e a mola do meio puxa com kappa vezes o quanto ela foi esticada, que é a diferença entre os dois deslocamentos.** **Na segunda é a mesma história, só trocando os papéis.**
[thoughtful] **Abrindo os parênteses e juntando os termos parecidos,** cada linha vira um número vezes o deslocamento da primeira mais um número vezes o da segunda. Repara no padrão: na diagonal aparece a soma das duas constantes, fora dela aparece menos kappa, igualzinho nas duas linhas. **Isso é uma matriz.** A gente guarda as massas numa matriz das massas, as molas numa matriz das molas, e as duas equações viram uma linha só: matriz das massas vezes a aceleração é menos a matriz das molas vezes o deslocamento. **Colocando os números do nosso sistema, a matriz das molas sai simétrica, com o mesmo menos doze dos dois lados da diagonal:** simétrica porque a mola do meio puxa as duas massas com a mesma força, ação e reação.
[curious] **Agora solta só a primeira massa.** O movimento é uma bagunça: uma balança, passa a energia para a outra, volta. Dentro dessa bagunça estão escondidos os dois modos. A matriz vai entregar os dois de uma vez.

---

### B1-2 · o que é um modo: a aceleração aponta de volta
**Tela:** à esquerda, embaixo, o **plano de configuração** (x₁ na horizontal, x₂ na vertical; origem em (−3,5, −1,5); eixos ±1,8 u; 1 u = 4 cm), o mesmo plano que o T1 usa. Um ponto P laranja (o par (x₁, x₂)) e, saindo dele, a seta verde da aceleração `a = −M⁻¹K x` (seta em u = 0,65 · (M⁻¹K x)/40, ou seja, 1 u ≈ 2,5 m/s², para a seta nunca sair do plano). O ponto P gira devagar num círculo de raio 1,2 u (palco); a seta verde quase sempre aponta "torto" (não para a origem); nas duas diagonais ela aponta exatamente para a origem e a diagonal acende (laranja cheio). Linha tracejada branca de P até a origem para comparar as direções.
**Coluna:**
- B1-2.1 `x(t) = v cos ωt` [ensina] (v laranja: o vetor do padrão)
- B1-2.2 `ẍ = −ω² v cos ωt` [mecânica]
- B1-2.3 `−ω² M v = −K v` [mecânica] (cos ωt sai dos dois lados)
- B1-2.4 `K v = ω² M v` [ensina] (moldura turquesa; chave `AUTOVETOR`; ω² é o autovalor do problema generalizado, que é o mesmo que autovalor de M⁻¹K)

**Palco:** B1-2.p1 ("gira o ponto") P começa a girar e a seta verde segue a física; B1-2.p2 ("Só em duas direções") P para na diagonal (1, 1), depois na (1, −1), e cada diagonal acende em laranja cheio com o rótulo `(1, 1)` / `(1, −1)`.

**Fala:**
[thoughtful] O que é um modo? **É um padrão de deslocamentos, um vetor v, que balança inteiro num ritmo só:** cada massa faz um cosseno com a mesma frequência, cada uma com o seu tamanho. **Derivando duas vezes, a aceleração é menos ômega ao quadrado vezes o mesmo padrão.** **Colocando na equação, o cosseno sai dos dois lados.**
[thoughtful, emphatic] **E sobra a condição: a matriz das molas aplicada no padrão dá o mesmo padrão, só multiplicado por ômega ao quadrado e pela massa.** Um vetor que a matriz só estica, sem torcer, tem nome: autovetor. E o ômega ao quadrado que aparece ali é o autovalor. Com a matriz das massas no meio, o nome completo é autovalor generalizado, que é a mesma coisa que o autovalor da inversa das massas vezes as molas.
[curious] Dá para ver isso no plano das configurações. Cada ponto aqui é uma foto das duas massas. A seta verde é a aceleração que as molas dão para aquela foto. **Gira o ponto:** quase sempre a seta aponta torto, fora da direção do centro, e o movimento entorta. **Só em duas direções ela aponta reto de volta para o centro:** as duas diagonais. Ali cada massa é puxada de volta na proporção exata do próprio deslocamento, e o padrão inteiro vai e volta sem mudar de forma. Isso é um modo normal.


---

### B1-3 · o determinante escolhe as frequências
**Tela:** o plano de configuração continua à esquerda (P parado na diagonal (1, −1), seta verde reta). Coluna limpa; a condição `K v = ω² M v` sobe para o topo da coluna, pequena (y = 3,05), de onde os termos voam.
**Coluna:**
- B1-3.1 `(K − ω² M) v = 0` [ensina]
- B1-3.2 `det(K − ω² M) = 0` [ensina]
- B1-3.3 `| 20 − 0,5 ω²   −12 ; −12   20 − 0,5 ω² | = 0` [mecânica] (entradas voam da K numérica e da M)
- B1-3.4 `(20 − 0,5 ω²)² − 144 = 0` [mecânica]
- B1-3.5 `20 − 0,5 ω² = ± 12` · `0,5 ω² = 8` ou `0,5 ω² = 32` [mecânica] (duas sublinhas: o degrau que isola 0,5ω² antes de dividir)
- B1-3.6 `ω² = 16 → ω = 4,0 rad/s` · `ω² = 64 → ω = 8,0 rad/s` [ensina] (duas sublinhas; os rótulos `ω₁ = 4,0` e `ω₂ = 8,0` do A1, guardados pequenos no canto inferior esquerdo, ganham ✓ turquesa)

**Fala:**
[thoughtful] **Passa tudo para o mesmo lado: a matriz das molas menos ômega ao quadrado vezes a matriz das massas, aplicada no padrão, dá zero.** Agora pensa: se essa matriz tivesse inversa, a gente multiplicava pela inversa e o padrão dava zero, ou seja, nada se mexe. Para existir um padrão de verdade, a matriz não pode ter inversa. **E matriz sem inversa é matriz com determinante zero.**
[thoughtful] **Coloca os números do nosso sistema:** na diagonal entra o meio quilo de cada massa multiplicando ômega ao quadrado, fora dela fica a mola do meio. **Determinante dois por dois, aquele de sempre: produto da diagonal principal menos o produto da outra.** Aparece um quadrado menos cento e quarenta e quatro, e cento e quarenta e quatro é doze ao quadrado. **Um quadrado que vale doze ao quadrado só tem duas saídas: o que está dentro vale mais doze ou menos doze.** Daí é isolar o ômega ao quadrado, uma conta de primeiro grau em cada caso. [short pause]
[thoughtful, emphatic] **E saem as duas frequências: quatro e oito radianos por segundo.** Exatamente os dois ritmos do começo, sem truque nenhum. O determinante é uma peneira: de todos os ritmos possíveis, ele deixa passar só os que têm um padrão que acompanha.

---

### B1-4 · e o determinante entrega os padrões
**Tela:** o plano de configuração à esquerda com as duas diagonais acesas; a bancada volta pequena em cima (escala 0,6), mostrando o modo da linha atual. Na coluna, as duas matrizes substituídas.
**Coluna:**
- B1-4.1 `ω² = 16: [[12, −12],[−12, 12]] v = 0` [mecânica]
- B1-4.2 `12 v₁ − 12 v₂ = 0 → v = (1, 1)` [mecânica] (a diagonal (1, 1) acende de novo)
- B1-4.3 `ω² = 64: [[−12, −12],[−12, −12]] v = 0` [mecânica]
- B1-4.4 `−12 v₁ − 12 v₂ = 0 → v = (1, −1)` [mecânica]
- B1-4.5 `N MASSAS → N × N → N MODOS` [ensina] (y = −3,0 à esquerda, centrado em x = −3,5)

**Palco:** B1-4.p1 ("a bancada mostra") a bancada pequena faz o modo (1, 1) e depois o (1, −1).

**Fala:**
[thoughtful] Com a frequência escolhida, o padrão sai da própria matriz. **Para a primeira frequência, sobra doze na diagonal e as duas linhas da matriz ficam iguais.** **E as duas dizem a mesma coisa: a amplitude da primeira massa é igual à da segunda. O padrão é um, um:** as duas para o mesmo lado. **Para a segunda frequência, a matriz fica toda com menos doze.** **E a linha agora diz que uma amplitude é menos a outra: um, menos um,** as duas em oposição. **A bancada mostra os dois,** e são as duas diagonais do plano.
[thoughtful] Repara que o tamanho do padrão não sai da conta, só a proporção. Faz sentido: um modo pode ser balançado grande ou pequeno, quem escolhe é o jeito que você solta.
[curious] **E agora a receita escala: N massas dão uma matriz N por N, o determinante dá uma equação de grau N em ômega ao quadrado, e saem N modos.** Vamos usar isso numa coisa que vai crescer até virar corda.

---

### B2-1 · contas num fio esticado: a força da tensão
**Tela:** troca de palco (FadeOut da bancada e do plano; entra a corda de contas com N = 3, suportes com face em x = −7,0 e −1,0, fio em y = 1,5, contas em x = −5,5, −4,0 e −2,5). No 1º gatilho, zoom suave (escala 1,8 em torno da conta 2, com as vizinhas) num retângulo à esquerda: a conta j com as vizinhas j − 1 e j + 1 deslocadas (y_{j−1} = 0,4; y_j = 0,8; y_{j+1} = 0,2 em cm ampliados), os dois pedaços de fio com F_T azul nas pontas, os ângulos θ_esq e θ_dir em arco âmbar fino, e o triângulo de catetos a (GEO) e y_j − y_{j−1} (laranja). A conta j está **acima das duas vizinhas** (no pico), então os dois pedaços de fio puxam para baixo: as duas setas F_T verticais apontam para baixo, coerentes com a fala.
**Coluna:**
- B2-1.1 `F = −F_T sen θ ≈ −F_T tg θ` [ensina] (ângulo pequeno)
- B2-1.2 `tg θ = (y_j − y_{j−1}) / a` [ensina] (voa do triângulo)
- B2-1.3 `F_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1})` [mecânica]
- B2-1.4 `F_j = (F_T/a)(y_{j+1} − 2 y_j + y_{j−1})` [mecânica]
- B2-1.5 `F_j = (2F_T/a)[(y_{j+1} + y_{j−1})/2 − y_j]` [ensina] (chave `MÉDIA DAS VIZINHAS` só sob a fração (y_{j+1} + y_{j−1})/2)

**Palco:** B2-1.p1 ("olha de perto") o zoom abre.

**Fala:**
[thoughtful] Agora o aparato que vai crescer, e ele é o fio do começo: um metro de fio leve, esticado com dois newtons, e três contas de meio quilo dividindo esse metro em quatro pedaços de vinte e cinco centímetros. As contas sobem e descem. **Olha de perto uma conta e as duas vizinhas.**
[thoughtful] O fio puxa a conta ao longo dele mesmo, com a força da tensão. Quando o fio inclina, aparece um pedaço vertical dessa força. **Para ângulo pequeno, o seno do ângulo téta é praticamente a tangente,** e o comprimento do fio quase não muda, então a tensão fica a mesma. **E a tangente sai do triângulo: a diferença de altura sobre a distância entre as contas.**
[thoughtful] **Cada pedaço de fio puxa a conta para cima se a vizinha daquele lado estiver mais alta, e para baixo se estiver mais baixa,** sempre com a tensão vezes a inclinação daquele pedaço. Aqui no desenho a conta está mais alta que as duas vizinhas, então os dois pedaços puxam para baixo. **Juntando os dois, aparece a altura da vizinha da frente, menos duas vezes a altura da conta, mais a altura da vizinha de trás.**
[thoughtful, emphatic] **E isso tem uma leitura linda: cada conta é puxada para a média das duas vizinhas.** Se ela está acima da média, desce; se está abaixo, sobe; se está exatamente na média, a força é zero, mesmo com o fio todo torto. Guarda essa frase, ela é a corda inteira no fim.

---

### B2-2 · três contas: a matriz da corda
**Tela:** zoom fecha; a corda de 3 contas fica em cima, andando devagar numa mistura qualquer dos três modos (pela fórmula exata, amplitude total ≤ 0,5 u; números 1, 2, 3 fixos embaixo), para a tela não ficar parada; ela segue assim até o fim do B2-3. Coluna nova. As três equações e a matriz tridiagonal; as entradas "2" e "−1" voam da frase da média (B2-1.4). O fator `F_T/(m a)` ganha nome `ω₀²` e o número 16 voa de `2,0 / (0,50 · 0,25)`.
**Coluna:**
- B2-2.1 `m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1})`, pontas `y₀ = y₄ = 0` [ensina]
- B2-2.2 `ÿ = −ω₀² [[2, −1, 0],[−1, 2, −1],[0, −1, 2]] y` [mecânica]
- B2-2.3 `ω₀² = F_T/(m a) = 2,0 / (0,50 · 0,25) = 16 s⁻²` [mecânica]
- B2-2.4 `y_j = A_j cos ωt → (2 − ω²/ω₀²) A_j − A_{j−1} − A_{j+1} = 0` [mecânica]
- B2-2.5 `c = 2 − ω²/ω₀²` [ensina]

**Fala:**
[thoughtful] **Para cada conta vale a mesma equação, e as pontas presas são contas que nunca se mexem: altura zero.** **Escrevendo as três de uma vez, aparece uma matriz com dois na diagonal e menos um logo do lado,** zero no resto. Cada conta só conversa com as vizinhas, por isso o resto é zero.
[thoughtful] **O fator da frente é a tensão sobre massa vezes distância, que tem unidade de ômega ao quadrado, e com o nosso fio dá dezesseis por segundo ao quadrado,** um ômega zero de quatro radianos por segundo. É o mesmo papel da constante da mola sobre a massa, só que agora quem faz o papel de mola é a tensão.
[thoughtful] **Procurando um modo, cada conta faz um cosseno com a mesma frequência; e a equação de cada conta vira: um número vezes a amplitude dela, menos as amplitudes das vizinhas, igual a zero.** **Esse número aparece tanto que merece um nome: c, dois menos ômega ao quadrado sobre ômega zero ao quadrado.** Ele é adimensional, e cada valor de c é uma frequência.

---

### B2-3 · o determinante três por três, linha a linha
**Tela:** corda em cima, ainda na mistura de modos do B2-2; na coluna, o determinante só com as barras verticais (sem a palavra "det" na frente), com c na diagonal, expandido pela primeira linha (expansão por cofatores: o elemento escolhido da 1ª linha ganha um contorno branco fino e o menor 2 × 2 correspondente ganha um retângulo GEO translúcido, 15 %).
**Coluna:**
- B2-3.1 `det [[c, −1, 0],[−1, c, −1],[0, −1, c]] = 0` [ensina]
- B2-3.2 `c · (c · c − 1) − (−1) · ((−1) · c − 0) + 0 = 0` [mecânica] (os dois menores 2 × 2 destacados)
- B2-3.3 `c³ − c − c = c³ − 2c = c (c² − 2) = 0` [mecânica]
- B2-3.4 `c = √2 · c = 0 · c = −√2` [mecânica]
- B2-3.5 `ω² = ω₀² (2 − c)` e três sublinhas com o mesmo gatilho: `ω₁² = 16(2 − √2) = 9,37 → ω₁ = 3,06 rad/s` · `ω₂² = 16 · 2 = 32 → ω₂ = 5,66 rad/s` · `ω₃² = 16(2 + √2) = 54,6 → ω₃ = 7,39 rad/s` [ensina]

**Fala:**
[thoughtful] **Para existir um modo, o determinante dessa matriz tem que ser zero, como antes.** Agora ele é três por três. **A gente abre pela primeira linha: c vezes o determinante pequeno que sobra, menos o menos um vezes o outro determinante pequeno, e o zero não contribui.** Cada determinante pequeno é produto da diagonal menos produto de fora, que a gente já sabe fazer.
[thoughtful] **Juntando os termos: sobra c ao cubo menos dois c, e o c sai em evidência.** **Um produto só dá zero se um dos fatores for zero: ou o próprio c é zero, ou c ao quadrado é dois, e aí vale raiz de dois com os dois sinais.**
[thoughtful, emphatic] **Voltando para ômega: ômega ao quadrado é ômega zero ao quadrado vezes dois menos c, e com o dezesseis do nosso fio saem as três frequências, uma perto de três, outra perto de cinco e meio e a última perto de sete e meio radianos por segundo.** Repara que a primeira é a do gancho: dois pi dividido por ela dá os dois segundos e cinco centésimos da corda de três contas. Três contas, três frequências, exatamente como a receita prometeu.

---

### B2-4 · os três modos de três contas
**Tela:** a corda de 3 contas em cima; ao lado direito da corda, nada. No 1º gatilho, a corda faz o modo 1 (pela fórmula exata, em 1×) com o padrão `(1, √2, 1)` escrito em laranja abaixo das contas (y = 0,4) e um contador de barrigas; nos gatilhos seguintes, modo 2 e modo 3. Uma curva-guia tracejada laranja fina passa pelas contas (é o seno que o B3-1 vai revelar; aqui ela ainda não tem nome). Embaixo à esquerda (y = −1,2 a −3,2), as três "fotos" dos modos ficam empilhadas pequenas, cada uma com o seu ω.
**Coluna:**
- B2-4.1 `c = √2: A₂ = c A₁ → v₁ = (1, √2, 1)` [mecânica] (modo 1 balança)
- B2-4.2 `c = 0: A₂ = 0, A₃ = −A₁ → v₂ = (1, 0, −1)` [mecânica] (modo 2)
- B2-4.3 `c = −√2: v₃ = (1, −√2, 1)` [mecânica] (modo 3)
- B2-4.4 `MAIS DOBRAS, MAIS FORÇA, MAIS FREQUÊNCIA` [ensina]

**Fala:**
[thoughtful] Cada valor de c entrega o seu padrão, e a conta é curtinha: a primeira linha diz que a amplitude do meio é c vezes a da ponta. **Para c igual a raiz de dois: um, raiz de dois, um. As três sobem juntas, a do meio mais alto. É o modo mais grave,** três vírgula zero seis radianos por segundo.
[thoughtful] **Para c igual a zero: a do meio fica parada e as das pontas vão em oposição.** A conta do meio vira um nó. **Para c igual a menos raiz de dois: as das pontas sobem e a do meio desce, mais fundo.** É o modo mais agudo.
[thoughtful] **Quanto mais o fio dobra entre as contas, maior a inclinação, maior a força que puxa cada conta de volta, e mais rápido o modo balança.** É por isso que os modos se ordenam pelo número de dobras.

---

### B2-5 · padrões perpendiculares: puxar o meio
**Tela:** corda de 3 contas em cima. No palco, a conta do meio é puxada para cima (4 cm reais, 0,72 u ampliado) e solta; a corda anda pela EDO (RK4) e embaixo, à esquerda, dois mini-painéis em t (origem (−7, −1,5) e (−7, −3,0); 1 u = 1 s, t até 6 s) traçam com o cursor a altura do meio (laranja) e a das pontas (laranja-claro, as duas coincidem). Ao lado direito da corda, as três barras de "quanto de cada modo": `α₁ = √2/4`, `α₂ = 0`, `α₃ = −√2/4` (laranja, a do meio vazia).
**Coluna:**
- B2-5.1 `v₁ · v₂ = 1 + 0 − 1 = 0` · `v₁ · v₃ = 1 − 2 + 1 = 0` · `v₂ · v₃ = 0` [ensina]
- B2-5.2 `y(0) = (0, 1, 0) = α₁ v₁ + α₂ v₂ + α₃ v₃` [ensina]
- B2-5.3 `α_n = (y(0) · v_n) / (v_n · v_n)` [mecânica]
- B2-5.4 `α₁ = √2/4 · α₂ = 0 · α₃ = −√2/4` [mecânica]
- B2-5.5 `ω₃ / ω₁ = 1 + √2 = 2,41` [ensina] (chave `NÃO É INTEIRO`)

**Palco:** B2-5.p1 ("puxa só a conta do meio") a conta sobe e é solta; os mini-painéis começam.

**Fala:**
[thoughtful] Os três padrões têm uma propriedade escondida. **Multiplica entrada por entrada e soma: o produto escalar de dois modos diferentes dá zero.** Eles são perpendiculares, como os eixos de um gráfico, só que num espaço de três dimensões.
[curious] E isso serve para uma coisa muito prática. **Puxa só a conta do meio e solta.** **Esse começo, zero, um, zero, é uma soma dos três modos,** e o quanto entra de cada um sai por projeção, igual a achar a sombra de um vetor num eixo: **produto escalar com o modo, dividido pelo tamanho do modo ao quadrado.**
[thoughtful] **Entra um pouco do primeiro, a mesma quantidade com o sinal trocado do terceiro, e nada do segundo.** O segundo modo tem um nó bem no meio, então puxar o meio não consegue excitá-lo. Olha os gráficos: as duas pontas fazem exatamente o mesmo movimento o tempo todo.
[curious] Agora repara no ritmo. **O terceiro modo é um mais raiz de dois vezes mais rápido que o primeiro: dois vírgula quarenta e um, um número quebrado.** Por isso esse movimento nunca se repete direitinho. Uma corda de violão tocada no meio também perde o segundo harmônico, mas o som dela se repete. Três contas ainda desafinam; a corda não. Segura essa diferença.

---

### B3-1 · o palpite: os modos são senos amostrados
**Tela:** a corda de 3 contas em cima faz o modo 1; por cima, a curva laranja **contínua** sen(πx/L) desenhada da ponta esquerda à direita pelo cursor (a curva-guia do B2-4 ganha nome), e as contas caem exatamente nela. Depois o modo 2 com sen(2πx/L), o modo 3 com sen(3πx/L). Abaixo das contas, as alturas `sen 45°, sen 90°, sen 135°` = `0,71 · 1 · 0,71` (âmbar nos ângulos, laranja nos valores), proporcionais a `(1, √2, 1)`.
**Coluna (com selo `N CONTAS` em +3,05):**
- B3-1.1 `(1, √2, 1) ∝ (sen 45°, sen 90°, sen 135°)` [ensina]
- B3-1.2 `(1, 0, −1) ∝ (sen 90°, sen 180°, sen 270°)` [mecânica]
- B3-1.3 `(1, −√2, 1) ∝ (sen 135°, sen 270°, sen 405°)` [mecânica]
- B3-1.4 `palpite: A_j = sen(j φ)` [ensina] (φ âmbar: o passo de ângulo de uma conta para a próxima)
- B3-1.5 `c A_j − A_{j−1} − A_{j+1} = 0` [mecânica] (a equação de uma conta qualquer, voando do B2-2.4)

**Palco:** B3-1.p1 ("desenha um seno") o cursor traça sen(πx/L) sobre o modo 1.

**Fala:**
[curious] Agora olha esses três padrões com outros olhos. **Desenha um seno por cima do primeiro modo, de uma ponta presa à outra.** As três contas caem em cima dele. **As alturas são o seno de quarenta e cinco, de noventa e de cento e trinta e cinco graus:** as duas das pontas iguais e a do meio raiz de dois vezes maior, exatamente a proporção do primeiro modo.
[thoughtful] **O segundo modo é um seno que dá uma volta inteira: noventa, cento e oitenta, duzentos e setenta graus.** **E o terceiro, um seno ainda mais apertado.** As contas estão amostrando senos, como fotos tiradas de um seno em três pontos.
[thoughtful, emphatic] Então a aposta para N contas é natural: **a amplitude da conta de número j é o seno de j vezes um ângulo phi,** o quanto o seno anda de uma conta para a próxima. **E a equação que cada conta tem que cumprir é a mesma de antes:** c vezes a amplitude dela menos as das duas vizinhas, igual a zero. Vamos ver se o seno passa no teste.

---

### B3-2 · o seno passa no teste
**Tela:** à esquerda, um seno grande (amplitude 1,2 u, de x = −7 a −1, eixo em y = −1,0) com três contas marcadas em jφ − φ, jφ, jφ + φ (âmbar nos ângulos); duas setas finas brancas mostram que a soma das vizinhas fica alinhada com a do meio (chave `2 cos φ × a do meio`). A corda de 3 contas sai em fade (volta no B3-3).
**Coluna:**
- B3-2.1 `sen((j+1)φ) + sen((j−1)φ) = 2 sen(jφ) cos φ` [ensina] (a soma dos senos, desenhada)
- B3-2.2 `c sen(jφ) − 2 sen(jφ) cos φ = 0` [mecânica]
- B3-2.3 `c = 2 cos φ` [ensina] (moldura turquesa)
- B3-2.4 `ω²/ω₀² = 2 − 2 cos φ = 4 sen²(φ/2)` [mecânica] (usa 1 − cos φ = 2 sen²(φ/2))
- B3-2.5 `ω = 2 ω₀ sen(φ/2)` [mecânica]

**Palco:** B3-2.p1 ("soma as duas vizinhas") as duas setas das vizinhas se juntam numa só, sobre a do meio.

**Fala:**
[thoughtful] O teste é uma identidade de trigonometria que você usa desde o ensino médio. **O seno de um ângulo mais phi, somado com o seno do mesmo ângulo menos phi, dá duas vezes o seno do ângulo vezes o cosseno de phi.** **No desenho: soma as duas vizinhas** e dá a do meio, esticada pelo fator dois cosseno de phi.
[thoughtful] **Colocando na equação da conta, o seno de j phi aparece nos dois termos e sai em evidência.** Pode cortar sem medo: num modo de verdade esse seno não é zero em todas as contas, então não é divisão por zero. E sobra uma condição que não depende de j: vale para todas as contas ao mesmo tempo, o que era exatamente o que a gente precisava. **O número c é dois cosseno de phi.**
[thoughtful] **Voltando para ômega: ômega ao quadrado sobre ômega zero ao quadrado é dois menos dois cosseno de phi, que pela fórmula do arco metade é quatro seno ao quadrado de phi sobre dois.** **Tirando a raiz: ômega é duas vezes ômega zero vezes o seno de phi sobre dois.** O seno passou no teste. Falta dizer quais phis são permitidos.

---

### B3-3 · as pontas presas escolhem os ângulos: N contas, N modos
**Tela:** a corda volta (N = 3, em cima). Embaixo à esquerda (y = −0,6 a −3,0), um eixo x de 0 a L com a ponta esquerda e a direita marcadas por traços verticais (os suportes); um seno de n = 1, 2, 3 é traçado de 0 até L, sempre com nó nas duas pontas, e as três contas são pontos sobre ele. No palco, n = 4: o seno passa por zero em todas as contas (as três ficam no eixo; `TUDO ZERO`); n = 5: o seno apertado passa pelas contas nas mesmas alturas do modo 3 com o sinal trocado (as três contas em laranja ficam iguais às do modo 3 invertido; `REPETE O 3`).
**Coluna:**
- B3-3.1 `y₀ = sen(0) = 0` ✓ [ensina]
- B3-3.2 `y_{N+1} = sen((N + 1) φ) = 0` [ensina]
- B3-3.3 `φ_n = n π / (N + 1)` [mecânica]
- B3-3.4 `n = 1, 2, …, N` [ensina] (chave `N CONTAS, N MODOS`)

**Palco:** B3-3.p1 ("tenta n igual a quatro") n = 4 dá tudo zero; B3-3.p2 ("e cinco") n = 5 repete o modo 3 invertido.

**Fala:**
[thoughtful] Numerando as contas de um até N, os dois suportes ficam nas posições zero e N mais um: são como duas contas extras, pregadas, que nunca se mexem. **Na ponta da esquerda, a conta zero, o seno de zero já é zero: de graça.** **Na ponta da direita, a conta N mais um, o seno de N mais um vezes phi também tem que dar zero.** **Isso só acontece quando N mais um vezes phi é um múltiplo de pi: phi é n pi sobre N mais um.**
[curious] E agora um detalhe bonito. Com três contas, **tenta n igual a quatro:** o seno passa por zero bem em cima de cada conta, nada se mexe, não é modo nenhum. **E cinco:** o seno é mais apertado, mas nas contas ele cai exatamente nas alturas do modo três, de cabeça para baixo. É o mesmo movimento das contas. Ondulação mais fina que o espaço entre as contas simplesmente não existe para elas.
[thoughtful, emphatic] **Então n vai de um até N, e acabou: N contas, N modos,** como a receita da matriz tinha prometido. Só que agora a gente tem a fórmula de todos de uma vez.

---

### B3-4 · a fórmula de todos os modos e o teto
**Tela:** painel ω × n à esquerda, embaixo (origem (−7, −3); 0,5 u por n; 1 u = 8 rad/s; grade própria no painel). No 1º gatilho, o cursor n traça o arco 2ω₀ sen(nπ/2(N+1)) para N = 3 (ω₀ = 4), de n = 0 a n = 4, e os três pontos n = 1, 2, 3 acendem com 3,06; 5,66; 7,39 (voam do B2-3.5). Linha tracejada branca no teto `2ω₀ = 8 rad/s`. A corda em cima faz o modo n = 3. No palco, N = 10 com o mesmo ω₀ = 4 (só para ver o teto): arco com 10 pontos, o último quase no teto, e a corda em cima troca para 10 contas no modo n = 10 (vizinhas em oposição, ziguezague).
**Coluna:**
- B3-4.1 `ω_n = 2 ω₀ sen( n π / 2(N + 1) )` [ensina] (moldura turquesa)
- B3-4.2 `N = 3: 2·4·sen(π/8) = 3,06 · 8·sen(π/4) = 5,66 · 8·sen(3π/8) = 7,39` [mecânica]
- B3-4.3 `ω_n < 2 ω₀` [ensina] (chave `TETO`)
- B3-4.4 `n = N: VIZINHAS EM OPOSIÇÃO` [ensina]

**Palco:** B3-4.p1 ("com dez contas") o painel e a corda trocam para N = 10.

**Fala:**
[short pause] [thoughtful, emphatic] **Juntando tudo: a frequência do modo n é duas vezes ômega zero vezes o seno de n pi sobre duas vezes N mais um.** Essa é a fórmula de Lagrange para a cadeia de contas.
[thoughtful] **Conferindo com três contas, cada seno fazendo a sua parte, saem os mesmos três números do determinante,** agora sem determinante nenhum. No gráfico de ômega contra o número do modo, os pontos caem num arco de seno.
[curious] E esse arco tem um teto. **O seno nunca passa de um, então nenhum modo passa de duas vezes ômega zero.** **Com dez contas** dá para ver melhor. Aqui as contas são as mesmas, com a mesma massa e o mesmo espaçamento, então ômega zero continua quatro: a fila só ficou mais comprida. O arco sobe e achata. **O modo mais alto é aquele em que cada conta vai contra as vizinhas, um ziguezague:** é o fio mais dobrado possível. Não tem como dobrar mais com aquelas contas. Uma cadeia de contas tem uma frequência máxima; guarda isso, porque a corda vai perder esse teto.

---

### B4-1 · encher a corda de contas
**Tela:** troca de palco (palco novo: o painel ω × n continua no mesmo lugar, a corda em cima volta a N = 3 no modo 1). Agora o número de contas cresce **com o fio fixo**: L = 1,0 m, F_T = 2,0 N, μ = 2,0 kg/m, então a = L/(N + 1), m = μ a e ω₀ = (N + 1)·1 rad/s. Mostrador pequeno à direita da corda (x = −0,5, y = 2,3): `N`, `a`, `m`. A cada troca, o arco do painel é redesenhado pelo cursor (N = 3 → 7 → 15 → 47) e a **reta** `ω = n π v / L` (violeta tracejada, inclinação π rad/s por modo) é traçada pelo cursor no B4-1.4; os pontos dos primeiros modos colam na reta. O valor do 1º modo de cada N fica na coluna.
**Coluna:**
- B4-1.1 `a = L / (N + 1) · m = μ a` [ensina]
- B4-1.2 `m a = μ a² = μ L² / (N + 1)²` · `ω₀ = √(F_T / m a) = (N + 1) √(F_T / μ L²) = (N + 1) · 1,0 rad/s` [mecânica] (duas sublinhas, mesmo gatilho)
- B4-1.3 `N = 3: 3,06 · N = 7: 3,12 · N = 15: 3,137 · N = 47: 3,141` [ensina] (ω₁ em rad/s, cada valor no seu gatilho de troca)
- B4-1.4 `→ π = 3,1416` [ensina]

**Palco:** B4-1.p1 ("sete contas") troca para N = 7; B4-1.p2 ("quinze") N = 15; B4-1.p3 ("quarenta e sete") N = 47.

**Fala:**
[thoughtful] Agora a parte que responde à pergunta do começo. A gente vai encher o fio de contas sem mudar o fio: o mesmo metro, a mesma tensão, os mesmos dois quilos por metro. **Então a distância entre as contas é o comprimento sobre N mais um, e a massa de cada conta é a massa por metro vezes essa distância.** Contas menores e mais leves, mais coladas.
[thoughtful] **O ômega zero cresce: a massa vezes a distância cai com o quadrado de N mais um, então a raiz da tensão sobre ela cresce com N mais um, e com o nosso fio dá N mais um radianos por segundo.** Contas mais leves e mais perto são puxadas com mais força por unidade de massa. Mas o argumento do seno diminui. Quem ganha?
[curious] **Olha o modo mais grave com três contas:** um pouquinho acima de três. **Com sete contas,** sobe um pouco. **Com quinze,** sobe bem menos. **Com quarenta e sete,** quase parou de mudar.
[excited] **O número está encostando em pi!** E no gráfico, os primeiros pontos colam numa reta que sai da origem. A corda está nascendo.

---

### B4-2 · a conta do limite: de onde saem o n e a raiz
**Tela:** a corda de 47 contas em cima, no modo 1, com a curva contínua sen(πx/L) por cima; o painel continua embaixo com a reta. Na coluna, a escada do limite. No palco, a corda troca para o modo 2 e o modo 3 (47 contas, cada uma com a sua curva contínua).
**Coluna:**
- B4-2.1 `n ≪ N: sen u ≈ u` [ensina] (nota GEO pequena ao lado: `u em radianos`) (u = nπ/2(N + 1), pequeno; uma mini-figura: seno e reta coladas perto da origem)
- B4-2.2 `ω_n ≈ 2 ω₀ · n π / 2(N + 1) = ω₀ a · n π / L` [mecânica] (N + 1 = L/a)
- B4-2.3 `ω₀ a = √(F_T a / m) = √(F_T / μ)` [mecânica] (m = μ a; o a some)
- B4-2.4 `ω_n = n π / L · √(F_T / μ)` [ensina] (moldura turquesa)
- B4-2.5 `sen(j φ_n) = sen(n π x_j / L)` [ensina] (x_j = j a: a forma vira a curva contínua)

**Palco:** B4-2.p1 ("os outros modos") a corda de 47 contas faz o modo 2 e depois o 3, cada um com a curva contínua sen(nπx/L).

**Fala:**
[thoughtful] Vamos fazer essa conta. **Para os primeiros modos, n bem menor que N, o ângulo dentro do seno é pequeno, e seno de um ângulo pequeno é o próprio ângulo,** em radianos. **Então ômega ene fica duas vezes ômega zero vezes n pi sobre duas vezes N mais um, e N mais um é o comprimento sobre a distância entre as contas:** aparece ômega zero vezes a distância.
[excited] **E aqui está a mágica: ômega zero vezes a distância é a raiz da tensão vezes a distância sobre a massa da conta. Mas a massa da conta é a massa por metro vezes a distância, e a distância some.** Sobra raiz da tensão sobre a massa por metro. Nenhum detalhe das contas sobreviveu: nem quantas são, nem quanto pesa cada uma.
[thoughtful] **Resultado: ômega ene é n pi sobre o comprimento, vezes a raiz da tensão sobre a massa por metro.** A frequência cresce em degraus iguais: um, dois, três vezes a primeira. **E a forma: o seno de j phi ene vira o seno de n pi x sobre L,** porque j vezes a distância é a posição x da conta. **Olha os outros modos:** um seno com uma barriga, com duas, com três, e as contas viram pontos de uma curva lisa.

---

### B4-3 · a ponte se fecha: a fórmula do ensino médio, deduzida
**Tela:** o cartão `ENSINO MÉDIO` volta do slot para o centro da direita (x = 3,5, y = 1,2), grande; à esquerda dele, a linha do B4-2.4 fica em cima. A escada leva até `f_n = n v / 2L` e `v = √(F_T/μ)`; as linhas 1 e 2 do cartão ganham ✓ turquesa no B4-3.2 e a linha 3 (`NÓS NAS PONTAS`) ganha o ✓ no B4-3.3, quando a fala lembra que sen(nπx/L) zera em x = 0 e x = L. Depois, o exemplo do contrabaixo gigante (figura simples de um contrabaixo de traço com a corda de 5,00 m em GEO; rótulos `L = 5,00 m`, `μ = 40,0 g/m`, `F_T = 1.600 N`).
**Coluna:**
- B4-3.1 `f_n = ω_n / 2π = n / 2L · √(F_T / μ)` [mecânica]
- B4-3.2 `v = √(F_T / μ) → f_n = n v / 2L` ✓ ✓ [ensina] (o cartão ganha os dois ✓)
- B4-3.3 `λ_n = v / f_n = 2L / n` ✓ [ensina] (λ em lima; o cartão ganha o 3º ✓)
- B4-3.4 `μ = 40,0 g/m = 0,0400 kg/m` · `v = √(1.600 / 0,0400) = √40.000 = 200 m/s` [mecânica] (duas sublinhas)
- B4-3.5 `f₁ = 200 / (2 · 5,00) = 20,0 Hz · f₂ = 40,0 Hz · f₃ = 60,0 Hz` [mecânica]

**Palco:** B4-3.p1 ("um contrabaixo gigante") o contrabaixo e os rótulos entram.

**Fala:**
[short pause] [thoughtful] **Para passar para frequência em hertz, divide por dois pi: n sobre duas vezes o comprimento, vezes a raiz da tensão sobre a massa por metro.** **Chama essa raiz de v, e olha o cartão: é a fórmula do ensino médio, e a velocidade da onda que vinha pronta.** O n inteiro vem das pontas presas, a raiz vem da conta do limite, e as duas ganham o seu certinho.
[thoughtful] **E o comprimento de onda de cada modo é a velocidade sobre a frequência: duas vezes o comprimento da corda sobre n.** Uma barriga é meio comprimento de onda, como no desenho. E o seno de n pi x sobre L zera nas duas pontas: são os nós presos do cartão, que também ganham o seu certinho.
[happy] **Testa num contrabaixo gigante:** uma corda de cinco metros, quarenta gramas por metro, esticada com mil e seiscentos newtons. **Passa os gramas para quilos, e a velocidade da onda sai duzentos metros por segundo,** mais da metade da velocidade do som no ar. **A fundamental é essa velocidade sobre duas vezes o comprimento: vinte hertz,** o som mais grave que um ouvido humano escuta, e os harmônicos quarenta e sessenta. A escada do violão, saindo de uma fileira de contas.

---

### B4-4 · o que a corda ganha e o que a cadeia guarda
**Tela:** à esquerda, o painel ω × n de N = 47 (arco que segue a reta e só lá longe se curva, até o teto 2ω₀ = 96 rad/s fora do quadro; uma seta para cima com `TETO: 96 rad/s` em GEO). Duas fichas à direita, em sequência: (1) `CORDA DE AÇO, 65 cm` com uma fileira de bolinhas minúsculas (átomos) e `≈ 2,6 BILHÕES DE ÁTOMOS EM FILA`; (2) `CRISTAL` com uma rede de átomos ligados por molas e `f_máx ≈ 5 × 10¹² Hz` (ordem de grandeza). No 1º gatilho entra o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em (−4, 3,05), borda GEO, o mesmo selo do EP. 08 (a coluna começa em y = 2,25).
**Coluna:**
- B4-4.1 `erro do 1º modo ≈ π² / 24(N + 1)²` [ensina] (N = 3: 2,6 %; N = 47: 0,02 %; nota GEO pequena embaixo: `sen u ≈ u − u³/6 → erro ≈ u²/6`)
- B4-4.2 `CORDA: INFINITOS MODOS, ESCADA EXATA, SEM TETO` [ensina]
- B4-4.3 `CRISTAL: CADEIA DE ÁTOMOS COM TETO` [ensina]
- B4-4.4 `A CORDA É A CADEIA VISTA DE LONGE` [ensina] (moldura turquesa)

**Palco:** B4-4.p1 ("uma corda de aço de violão") ficha 1; B4-4.p2 ("num cristal") ficha 2.

**Fala:**
[thoughtful] Agora dá para responder quantas contas fazem uma corda. **O erro do modo mais grave cai com o quadrado do número de contas: com três, dois vírgula seis por cento; com quarenta e sete, dois centésimos de por cento.** Esse erro é exatamente o pedaço do seno que a gente jogou fora quando trocou o seno pelo ângulo. Para os modos de cima precisa de mais contas, porque cada barriga tem que ter várias contas dentro. A regra é: o comprimento de onda tem que ser muito maior que a distância entre as contas.
[curious] **E uma corda de aço de violão,** de sessenta e cinco centímetros, é uma fila de uns dois bilhões e meio de átomos. Para o ouvido, isso é infinito: o erro some de vez. **A corda ganha infinitos modos, a escada de harmônicos exata, e perde o teto.** É por isso que o violão soa afinado e as três contas desafinavam.
[thoughtful] Mas o teto não some da natureza. **Num cristal,** os átomos são contas e as ligações químicas são molas, a distâncias de um terço de nanômetro. **Ali a cadeia aparece de verdade: as vibrações têm frequência máxima,** na casa de trilhões de vezes por segundo, e isso aparece no calor que um sólido consegue guardar.
[thoughtful, emphatic] **Então a corda é a cadeia vista de longe,** quando a ondulação é tão comprida que não enxerga mais as contas.

---

### S1 · síntese
**Tela:** três linhas centradas, cada uma com um mini-desenho à esquerda (plano com as diagonais; senos amostrados; contas virando curva), e embaixo a pergunta do H1 com a resposta.
**Coluna:**
- S.1 `MODO NORMAL = AUTOVETOR: K v = ω² M v` [ensina]
- S.2 `N CONTAS: SENOS AMOSTRADOS, ω_n = 2ω₀ sen(nπ/2(N+1))` [ensina]
- S.3 `QUANTAS CONTAS? QUANDO λ ≫ a: f_n = n v / 2L` [ensina] (λ lima)

**Fala:**
[calm, satisfied] Recapitulando. **Um modo normal é um padrão que a matriz das molas só estica: um autovetor, com ômega ao quadrado como autovalor, e o determinante escolhe as frequências.** **Numa fileira de N contas, os autovetores são senos amostrados nas contas, há exatamente N deles, e as frequências caem num arco de seno com teto.**
[thoughtful, emphatic] **E quantas contas fazem uma corda? Tantas que a ondulação não enxerga mais o espaço entre elas.** Aí o arco vira reta, o n vira a escada dos harmônicos e a raiz da tensão sobre a massa por metro vira a velocidade da onda. Lagrange fez essa conta em mil setecentos e cinquenta e nove, e é ela que conecta tudo o que oscila com tudo o que ondula.

---

### S2 · CTA e prévia
**Tela:** a corda de 47 contas balançando no modo 1; no palco final, uma conta perto da ponta esquerda é puxada sozinha e solta: o pulso começa a andar pelo fio (EDO da cadeia, RK4, N = 47) e a câmera não se mexe. `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO` em turquesa pequeno; desafio no centro: `E COM 4 CONTAS? QUAL É O ω₁ DO MODO MAIS GRAVE?` (mesmo fio: resposta 3,09 rad/s, não mostrada).
**Coluna:** sem coluna; cartão `PRÓXIMO VÍDEO` no gatilho.
- S2.1 cartão `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO` + desafio

**Fala:**
[curious] **No próximo vídeo, a gente junta tudo do módulo em exercícios: duas massas, batimento e a cadeia de contas.** Já fica um desafio: com quatro contas no mesmo fio, qual é a frequência angular do modo mais grave, em radianos por segundo? Deixa a sua conta nos comentários.
[thoughtful] E repara no que acontece se você puxa uma conta só, perto da ponta. A perturbação não fica ali: ela anda pelo fio, de conta em conta, como uma fila de dominós. Essa caminhada é uma onda, e é dela que o próximo módulo inteiro vai tratar. Se curtiu, se inscreve no canal e até a próxima.

---

## (c) Matemática linha a linha

Tudo conferido em `verificacao/verifica_23t3.py` (104/104 na v2). Valores: bancada longitudinal m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m (T1); corda de contas F_T = 2,0 N, μ = 2,0 kg/m, L = 1,0 m, v = √(F_T/μ) = 1,0 m/s.

**C1. Duas massas em matriz (B1-1).**
m ẍ₁ = −k x₁ − κ(x₁ − x₂) = −(k + κ) x₁ + κ x₂; m ẍ₂ = −k x₂ − κ(x₂ − x₁) = κ x₁ − (k + κ) x₂.
M ẍ = −K x, M = m·I, K = [[k + κ, −κ], [−κ, k + κ]] = [[20, −12], [−12, 20]] N/m. M⁻¹K = [[40, −24], [−24, 40]] s⁻².

**C2. Modo = autovetor (B1-2).** x(t) = v cos ωt ⇒ ẍ = −ω² v cos ωt ⇒ −ω² M v cos ωt = −K v cos ωt ⇒ **K v = ω² M v** (problema de autovalor generalizado; equivale a M⁻¹K v = ω² v, ω² autovalor de M⁻¹K). No plano (x₁, x₂): a = −M⁻¹K x. Em x = (1, 0): a = (−40, 24) m/s² por metro, não paralela a x. Em (1, 1): a = −16 (1, 1); em (1, −1): a = −64 (1, −1).

**C3. Determinante (B1-3).** (K − ω²M) v = 0 com v ≠ 0 ⇔ det(K − ω²M) = 0 (se a matriz tivesse inversa, v = 0).
det = (k + κ − mω²)² − κ² ⇒ com números (20 − 0,5ω²)² − 144 = 0 ⇒ 20 − 0,5ω² = ±12 ⇒ 0,5ω² = 8 ou 32 ⇒ ω² = 16 (ω = 4,0 rad/s) ou ω² = 64 (ω = 8,0 rad/s). Literal: ω² = k/m e (k + 2κ)/m.

**C4. Padrões (B1-4).** ω² = 16: K − 16M = [[12, −12], [−12, 12]] ⇒ v₁ = v₂ ⇒ (1, 1). ω² = 64: [[−12, −12], [−12, −12]] ⇒ v₁ = −v₂ ⇒ (1, −1).

**C5. Força transversal na conta j (B2-1; Moysés 4.6.28–4.6.30).** Ângulo pequeno: |F_y| = F_T sen θ ≈ F_T tg θ, tg θ = Δy/a, tensão ≈ F_T constante (comprimento varia em 2ª ordem).
F_j = (F_T/a)(y_{j+1} − y_j) − (F_T/a)(y_j − y_{j−1}) = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}) = (2F_T/a)[(y_{j+1} + y_{j−1})/2 − y_j].
Amplitude real de 4 cm com a = 25 cm: θ ≲ 9°, sen θ/tg θ = 0,988 (erro ≈ 1 %).

**C6. Três contas (B2-2).** m ÿ_j = (F_T/a)(y_{j+1} − 2y_j + y_{j−1}), y₀ = y₄ = 0. ÿ = −ω₀² T₃ y, T₃ = [[2, −1, 0], [−1, 2, −1], [0, −1, 2]], ω₀² = F_T/(m a) = 2,0/(0,50 · 0,25) = 16 s⁻² (ω₀ = 4,0 rad/s; igual ao ω₁ do T1, por coincidência de números escolhida).
y_j = A_j cos ωt ⇒ −ω² A_j = −ω₀²(2A_j − A_{j−1} − A_{j+1}) ⇒ (2 − ω²/ω₀²) A_j − A_{j−1} − A_{j+1} = 0; **c ≡ 2 − ω²/ω₀²**.

**C7. Determinante 3 × 3 (B2-3).** det [[c, −1, 0], [−1, c, −1], [0, −1, c]] pela 1ª linha:
c·(c·c − (−1)(−1)) − (−1)·((−1)·c − (−1)·0) + 0 = c(c² − 1) − c = c³ − 2c = c(c² − 2) = 0 ⇒ c ∈ {√2, 0, −√2}.
ω² = ω₀²(2 − c): 16(2 − √2) = 9,37 ⇒ 3,06 rad/s; 32 ⇒ 5,66 rad/s; 16(2 + √2) = 54,6 ⇒ 7,39 rad/s.

**C8. Padrões de 3 contas (B2-4).** 1ª linha: c A₁ − A₂ = 0 ⇒ A₂ = c A₁; 3ª linha: A₃ = A₁ se c ≠ 0 (por simetria) e, para c = 0, a 2ª linha dá A₃ = −A₁.
v₁ = (1, √2, 1), v₂ = (1, 0, −1), v₃ = (1, −√2, 1). Conferido T₃ v = (2 − c) v.

**C9. Ortogonalidade e projeção (B2-5).** v₁·v₂ = 0, v₁·v₃ = 1 − 2 + 1 = 0, v₂·v₃ = 0. y(0) = (0, 1, 0) = Σ α_n v_n, α_n = (y(0)·v_n)/(v_n·v_n): α₁ = √2/4, α₂ = 0, α₃ = −√2/4.
y_meio(t) = ½ (cos ω₁t + cos ω₃t), y_pontas(t) = (√2/4)(cos ω₁t − cos ω₃t) (× 4 cm). EDO integrada (10 s) bate com a soma (erro < 10⁻⁷ m); pontas sempre iguais.
ω₃/ω₁ = √((2 + √2)/(2 − √2)) = 1 + √2 = 2,414; ω₂/ω₁ = 1,848: não inteiros ⇒ movimento não periódico.

**C10. Senos amostrados (B3-1).** N = 3: (sen(jnπ/4))_{j=1,2,3} ∝ v_n para n = 1, 2, 3 (sen 45°, 90°, 135° = 0,707; 1; 0,707).

**C11. Teste do seno (B3-2).** (Divide por sen(jφ): num modo não trivial ele não é zero em todas as contas.) sen((j + 1)φ) + sen((j − 1)φ) = 2 sen(jφ) cos φ ⇒ c sen(jφ) − 2 sen(jφ) cos φ = 0 ⇒ c = 2 cos φ (para todo j).
ω²/ω₀² = 2 − c = 2 − 2 cos φ = 4 sen²(φ/2) (1 − cos φ = 2 sen²(φ/2)) ⇒ ω = 2ω₀ sen(φ/2).

**C12. Pontas (B3-3).** y₀ = sen 0 = 0 automático; y_{N+1} = sen((N + 1)φ) = 0 ⇒ φ_n = nπ/(N + 1). n = N + 1: todas as contas em zero; n = N + 1 + m dá −(modo N + 1 − m) nas contas (N = 3, n = 5 ⇒ −modo 3). Logo n = 1, …, N: **N modos** (conferido N = 2, 3, 5, 10 contra os autovalores numéricos; senos amostrados ortogonais).

**C13. Fórmula geral (B3-4).** ω_n = 2ω₀ sen(nπ/2(N + 1)). N = 3: 8 sen(π/8) = 3,06; 8 sen(π/4) = 5,66; 8 sen(3π/8) = 7,39. Sempre ω_n < 2ω₀. n = N: sen(jNπ/(N + 1)) = (−1)^{j+1} sen(jπ/(N + 1)): vizinhas com sinais opostos.

**C14. Fio fixo, contas aumentando (B4-1).** a = L/(N + 1), m = μa, m a = μa² = μL²/(N + 1)², ω₀ = √(F_T/(μa²)) = (N + 1)√(F_T/(μL²)) = (N + 1) v/L = (N + 1) rad/s.
ω₁(N) = 2(N + 1) sen(π/2(N + 1)): N = 1: 2,828; 2: 3,000; 3: 3,061; 7: 3,121; 15: 3,137; 47: 3,141 → π. Períodos do gancho T₁ = 2π/ω₁: 2,22; 2,09; 2,05; 2,01; 2,00; 2,000 s. N = 3: T₂ = 1,11 s, T₃ = 0,85 s; N = 47: T₂ = 1,001 s, T₃ = 0,668 s.

**C15. Limite (B4-2).** u = nπ/2(N + 1) ≪ 1 ⇒ sen u ≈ u − u³/6 ≈ u.
ω_n ≈ 2ω₀·nπ/2(N + 1) = ω₀ nπ a/L; ω₀ a = √(F_T/(m a))·a = √(F_T a/m) = √(F_T/μ) ⇒ **ω_n = (nπ/L)√(F_T/μ)** (limite exato N → ∞ conferido no sympy). Forma: sen(jφ_n) = sen(nπ j a/L) = sen(nπ x_j/L).

**C16. Ponte (B4-3).** f_n = ω_n/2π = (n/2L)√(F_T/μ) = n v/2L; λ_n = v/f_n = 2L/n. Contrabaixo (Sears Ex. 15.7): μ = 40,0 g/m = 0,0400 kg/m; v = √(1.600/0,0400) = √40.000 = 200 m/s; f₁ = 200/(2·5,00) = 20,0 Hz; f₂ = 40,0; f₃ = 60,0 Hz.

**C17. Erro e escalas (B4-4).** 1 − ω_n/(nπv/L) ≈ u²/6 = n²π²/24(N + 1)²: N = 3, n = 1: 2,6 % (exato 2,55 %); N = 7: 0,64 %; N = 15: 0,16 %; N = 47: 0,02 %; N = 47, n = 3: 0,16 %; N = 3, n = 3: 22 %. Corda de 65 cm com átomos a 0,25 nm: ≈ 2,6 × 10⁹ átomos, erro ~10⁻¹⁹. Cristal (ordem de grandeza): f_máx = 2v_som/(2πa) com v_som ≈ 5 km/s e a ≈ 0,3 nm ⇒ ≈ 5 × 10¹² Hz. **Não é um valor medido de um cristal específico; na tela vai com `≈` e na fala "na casa de trilhões".**

**C18. Desafio do S2.** N = 4 no mesmo fio: ω₀ = 5 rad/s, ω₁ = 10 sen(π/10) = 10 sen 18° = 3,09 rad/s (não mostrado no vídeo; resposta para o integrador).

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | O que diz | Onde entra |
|---|---|---|
| Moysés §4.6 p. 90 (*Interpretação física*) | coordenadas normais desacoplam; modo normal = mesma frequência, em fase ou oposição; solução geral = superposição dos modos | A1 (retomada), B1-2 |
| Moysés §4.6 p. 92 (*Oscilações longitudinais*, Fig. 4.16–4.18) | duas massas, três molas; ω₀² = k/m e 3k/m com molas iguais | B1-1 a B1-4 com os números do T1 (κ ≠ k) |
| Moysés §4.6 p. 92–93 (*Oscilações transversais*, Fig. 4.19–4.20, (4.6.27)–(4.6.32)) | molas igualmente esticadas, tensão T₀; pequenas oscilações, sen θ ≈ tg θ, tensão constante em módulo; F = −T₀ y/a; ω₀² = T₀/ma | B2-1, B2-2 (com fio leve em vez de molas: mesma física; a tensão F_T faz o papel de T₀) |
| Moysés §4.6 p. 94 ((4.6.33), Fig. 4.21–4.22) | ω² = 3T₀/ma; "N graus de liberdade, N modos normais"; solução geral = superposição; 4 modos transversais de 4 partículas em ordem de frequência; mais ângulo, mais força | B2-4 (ordem pelas dobras), B3-3 (N modos), S2 (desafio com 4 contas) |
| Moysés §5.7 p. 114–115 (Fig. 5.23) | corda como limite de N osciladores (Lagrange, 1759), massas μl/N; modos tendem aos da corda; y = A(x) cos(ωt + δ); k_n = nπ/l | B4-1, B4-2, S1 (Lagrange) |
| Sears §15.8 p. 139–141 | λ_n = 2L/n, f_n = n v/2L, série harmônica; definição de modo normal; uma partícula = um modo, corda = infinitos; superposição de modos (corda puxada) | R1, B4-3, B4-4 |
| Sears §15.8 p. 142, Exemplo 15.7 | contrabaixo gigante: 5,00 m, 40,0 g/m, 20,0 Hz, 1.600 N | B4-3 (exemplo numérico) |
| Sears §15.8, Teste de compreensão | tocar no meio da corda tira os modos sem nó no meio | B2-5 (o inverso: puxar o meio não excita o modo com nó no meio) |
| Feynman §49-4 | dois pêndulos: a frequência é "algo muito especial" para as duas equações serem consistentes; A = B e A = −B | B1-3 (o determinante como "peneira") |
| Feynman §49-5 | "qualquer sistema linear vibrante é equivalente a um conjunto de osciladores harmônicos independentes" | B2-5 (decomposição), S1 |

O que **não** está nos livros e foi feito aqui (conferido no sympy): a conta da cadeia finita (senos amostrados, ω_n = 2ω₀ sen(nπ/2(N + 1)), teto, n = N + 1 zero, n > N repetindo), o erro n²π²/24(N + 1)², o plano de configuração com a seta da aceleração e a ordem de grandeza do cristal. Referência externa clássica para a cadeia (só para o Kaio, não vai na descrição se ele preferir manter Moysés + Sears): A. P. French, *Vibrations and Waves*, cap. 5.

---

## (e) Divisão com os vizinhos (combinada com as threads do T1 e do T2 em 2026-12-03)

- **T1 (yt_0082 · EP. 10):** bancada longitudinal parede–k–m–κ–m–k–parede, m = 0,50 kg, k = 8,0 N/m, κ = 12 N/m, ω₁ = 4,0 e ω₂ = 8,0 rad/s, coordenadas normais q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2 (Moysés 4.6.7), plano de configuração com as diagonais, padrões "(1, 1)" e "(1, −1)" sem matriz. Deixa para o T3: matriz, det(K − ω²M), a palavra "autovetor" e a frase "N graus de liberdade, N modos" (o T1 diz só "dois graus de liberdade, dois modos"). Aqui: A1 retoma a bancada sem citar o vídeo; B1-2 usa o mesmo plano, mas com a novidade da **seta da aceleração** (o modo é onde ela aponta reto para o centro).
- **T2 (yt_0083 · EP. 11):** batimento e troca de energia; não toca em matriz, autovetor, ω(n) nem corda. O CTA dele termina com `E SE FOSSEM TRÊS MASSAS? E CEM?` e "No próximo vídeo, a gente põe três massas, depois cem, e vê a energia passar de uma para a outra até virar uma onda numa corda": o H1 abre com essa linha no topo. Aqui o batimento aparece só de passagem no B1-1 ("passa a energia para a outra, volta"), sem conta.
- **E1 (yt_0085 · EP. 13):** integrador do módulo; recebe o desafio do S2 (4 contas, 3,09 rad/s) e pode usar a corda de contas com massas diferentes, a cadeia longitudinal e o pulso que anda.
- **Módulo 2.4:** a **equação de onda não é montada** aqui. O B2-1 deixa a frase "cada conta é puxada para a média das vizinhas" e o S2 mostra o pulso andando, sem equação; a leitura "a diferença das vizinhas vira a curvatura" fica para a dedução da equação de onda em cordas (EP. 15). Número de onda, y(x, t) como função de duas variáveis e ondas progressivas também ficam para lá. A série harmônica em tubos e cordas (EP. 22) reaproveita o B4-3 sem repetir a dedução.

---

## (f) Duração e decisões

**Contagem** (`fonte/contagem_v2.txt`): 22 âncoras, **3.999 palavras ≈ 22:13** a 3 palavras/s (v1: 3.665 ≈ 20:21), **116 gatilhos** (os mesmos da v1), todos os intervalos entre 5 palavras e 40 s. O aumento vem da troca da leitura de números por conversa de professor (regra "a tela mostra, a voz conversa": a duração não cai) e das frases novas pedidas no refino (fio do gancho no B2-1, divisão por zero no B3-2, pontas 0 e N + 1, N = 10 no B3-4, erro do seno no B4-4). Sem corte (regra "sempre completo").

**Decisões (todas aprovadas no refino do Kaio, 2026-12-03):**
1. **Número e EP:** yt_0084 · FÍSICA II · EP. 12 (tabela de numeração). Recomendo confirmar junto com o T1 e o T2.
2. **Aparato:** corda de contas com **fio leve** em vez de molas esticadas (Moysés usa molas; a física é idêntica e o fio já é o aparato do módulo 2.4). Recomendo o fio.
3. **Altura ampliada 3×** com legenda pequena (`ALTURA AMPLIADA 3×`): sem ela, as oscilações de 4 cm somem na tela; com amplitudes reais maiores, a hipótese de ângulo pequeno fica falsa. Recomendo ampliar e avisar.
4. **3D:** nenhuma cena Three.js. O padrão da série (§5) põe "cadeia de massas" e "corda" no 2D, e aqui nada ganha com câmera. `solido_3d: nenhum do arsenal Blender (cadeia e corda são 2D por natureza)`. Se o Kaio quiser 3D, o único candidato honesto seria uma superfície y(x, t) dos modos, mas ela é do EP. 15 e foi reservada lá; recomendo não usar aqui.
5. **c = 2 − ω²/ω₀²** como nome auxiliar (em vez de λ, que é comprimento de onda na série), com α₁…α₃ na projeção e φ no passo de fase. Aprovado no refino.
6. **Cristal no B4-4** como ordem de grandeza (5 × 10¹² Hz com `≈`). Recomendo manter, porque é o que dá sentido físico ao teto; alternativa: cortar a ficha e deixar só a frase.
7. **CTA:** "No próximo vídeo" + desafio das 4 contas (a exceção da série numerada). Recomendo manter.

---

## (g) O que mudou da v1 para a v2 (refino do Kaio, filtrado em 2026-12-03)

**Entrou (física, rigor e notação):**
- H1: razões dos períodos corrigidas para `2,05 : 1,11 : 0,85` (3 contas) e `2,00 : 1,00 : 0,668` (47 contas); a v1 escrevia "2 :" nas duas.
- B2-1: a fala dizia "o pedaço da direita puxa para cima", mas no zoom a conta j está no pico (as duas vizinhas mais baixas) e os dois pedaços puxam para baixo. A fala agora é geral ("para cima se a vizinha daquele lado estiver mais alta, para baixo se estiver mais baixa") e diz o que acontece no desenho; a chave `MÉDIA DAS VIZINHAS` fica só sob a fração.
- Colisões de símbolo: os coeficientes da projeção (B2-5) viraram **α₁, α₂, α₃**; o passo de fase (B3-1 a B4-2) virou **φ** ("phi"); θ fica só no ângulo do fio (B2-1). Matemática (c) e verificação atualizadas.
- B1-2: ω² é autovalor do problema generalizado K v = ω² M v (= autovalor de M⁻¹K), na coluna e na fala.
- B3-4: frase dizendo que o N = 10 usa as mesmas contas e o mesmo espaçamento (ω₀ = 4 fixo, a fila só cresce), diferente do B4-1, em que o fio é fixo.

**Entrou (degraus de conta na tela):** B1-3.5 com `0,5ω² = 8 / 32`; B2-3.5 com as três sublinhas `16(2 − √2) = 9,37 → 3,06` etc.; B4-1.2 com `m a = μa² = μL²/(N + 1)²`; B4-3.4 com `40,0 g/m = 0,0400 kg/m` e `√40.000`; B4-4.1 com a nota `sen u ≈ u − u³/6 → erro ≈ u²/6`; B3-2 com a frase de que não há divisão por zero.

**Entrou (ponte com o ensino médio):** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no B4-4 (borda GEO, igual ao EP. 08); o ✓ da linha 3 do cartão (`NÓS NAS PONTAS`) passou para o B4-3, junto com a fala de que sen(nπx/L) zera nas pontas.

**Entrou (narração):** leitura de números trocada por conversa (B1-1, B1-3, B1-4, B2-3, B2-5, B3-1, B3-4, B4-1, B4-3); letras soltas trocadas pelo nome da grandeza ("x um", "v um", "y da vizinha"); A1 com "Fala, pessoal! Bem-vindos ao Parallax Lab." e "Começa com um sistema simples" (sem "Lembra"); B2-1 ligado ao fio do gancho (os quatro pedaços de 25 cm); B2-3 liga ω₁ ao período de 2,05 s do gancho; B2-5 "dois vírgula quarenta e um"; B3-3 explica as pontas 0 e N + 1; S2 pergunta "a frequência angular do modo mais grave, em radianos por segundo" e a tela diz `QUAL É O ω₁ DO MODO MAIS GRAVE?`. Tags: `[excited]` no B4-1 (encosta em π) e no B4-2 (a distância some); `[short pause]` antes do resultado do B1-3, da fórmula do B3-4 e de f_n no B4-3; `[calm, satisfied]` no S1. Saiu também o "com uma conta só" do A1 (ambíguo num vídeo de contas).

**Entrou (quadros-alvo, ver `quadros_alvo_v2/`):** alvo 01 com a frase em y = −0,6 e o histórico mais baixo; folga nas faixas do alvo 02; alvo 06 com N/m fora do colchete, a matriz **M** e a 2ª linha do B1-1.3, acelerações em verde; alvo 09 com a seta da aceleração em escala 0,65/40 e números brancos com ω violeta; alvos 12–13 com a corda andando numa mistura de modos (em vez de parada por ~100 s), determinante só com barras e rad/s dentro de x ≤ 7,6; alvo 15 com a chave centrada; alvo 16 com o grau certo (`^\circ`); alvos 19–23 com o eixo ω do painel só para cima, `N = 10` separado de `2ω₀ = 8`, rótulo da reta afastado e os N alinhados sob os ω₁; alvo 22 com F_T subscrito, frações verticais e um contrabaixo menor acima de y = −3,3.

**Adaptado:** o selo do B4-4 usa a borda GEO do EP. 08, não turquesa (turquesa é a moldura de resultado na série); o [short pause] entra como tag isolada antes do trecho, sem acumular duas tags de emoção.

**Não entrou:** nenhum item do refino foi recusado na física. Não acrescentei efeitos visuais.
