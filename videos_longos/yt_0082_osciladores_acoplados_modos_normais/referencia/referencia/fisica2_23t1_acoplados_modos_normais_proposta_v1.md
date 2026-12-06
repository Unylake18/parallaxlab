# Proposta v1 · Física II 2.3-T1 · Dois osciladores acoplados e modos normais
**yt_0082 · FÍSICA II · EP. 10** (provisórios, seguem a tabela `pautas/fisica2_padrao/numeracao_2.1_a_2.6.md`; confirmar com o Kaio) · Atlas F2-2.3-T1 · teoria · 15–20 min · 2026-12-03

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 07 e EP. 08 (`pautas/fisica2_22t2/`, `pautas/fisica2_22t3/`), com as lições das avaliações de preview já embutidas: origem de todo gráfico num cruzamento inteiro da retícula, gráfico nasce com o tempo, palco novo no 1º gatilho de cada lote, emendas sem sobreposição, nada abaixo de y = −3,6 u, coluna em x = +0,6 u, selo em y = +3,05. Fundo 43 "fio de luz" parado. **Aparato do módulo 2.3 (padrão §3): duas massas e três molas** na mesma bancada da série (escala 1 u = 12 cm), parede – k – m – κ – m – k – parede.

Base (conferida nos PDFs de `docs\livros` em 2026-12-03; Moysés escaneado, página do PDF = página do livro + 9):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 4, §4.6 Oscilações acopladas (p. 88–94):** pêndulos acoplados (Fig. 4.12–4.13), deformação da mola x₂ − x₁, equações (4.6.2) e (4.6.4) com K = k/m, "2 graus de liberdade… 2 × 2 = 4 constantes arbitrárias", soma (4.6.5) e diferença (4.6.6), **coordenadas normais (4.6.7) q₁ = ½(x₁ + x₂), q₂ = ½(x₁ − x₂)**, equações desacopladas (4.6.8)–(4.6.9), ω₂ = √(ω₀² + 2K) (4.6.10), soluções (4.6.11)–(4.6.13); *Interpretação física* (p. 90: q₁ = deslocamento do centro de massa, 2q₂ = deslocamento relativo, "nas coordenadas normais, o sistema se desacopla"; modos (4.6.14)–(4.6.15), "as duas partículas oscilam com a mesma frequência… em fase ou em oposição", **modo normal de vibração**, Fig. 4.14, modo simétrico "como se ela não existisse", antissimétrico "a força restauradora da mola soma-se", "superposição dos modos normais"); *Ajuste das condições iniciais* (4.6.16)–(4.6.17); (4.6.18)–(4.6.24) e Fig. 4.15 (um só deslocado, batimentos: **fica para o EP. 11**); *Outros exemplos* (p. 92–94): **oscilações longitudinais, Fig. 4.16–4.18 (a nossa montagem, com as três molas iguais: ω₂² = 3ω₀²)**, transversais (4.6.27)–(4.6.33) e "N graus de liberdade, N modos", Fig. 4.22 (**ficam para o EP. 12**). Problemas p. 96: **P.14** (pêndulos, impulso no 2) e **P.15** (exatamente a nossa montagem k–K–k, impulso no 2): **ficam para o integrador do 2.3**.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13:** **Exemplo 13.7 Vibração molecular (p. 59–60)**: Ar₂, k = 72U₀/R₀² = 0,829 N/m, f = 5,63 × 10¹¹ Hz com um átomo fixo, e o *Avaliar*: "o centro de massa da molécula não acelera… os dois átomos oscilam com a mesma amplitude em sentidos opostos… substituindo m por m/2… f aumenta por um fator √2", f = 7,96 × 10¹¹ Hz. O Sears **não trata osciladores acoplados** no cap. 13 (conferido no texto inteiro); os modos normais dele são os da corda (§15.8, EP. 12) e dos tubos (§16.4, módulo 2.5).
- **Feynman, *Lições* vol. 1** (consulta): §48-7 *Modos normais* (p. 48-10 e 48-11: dois pêndulos com mola fraca; "há maneiras de se iniciar o movimento de modo que nada se modifique"; em fase "a mola então não está fazendo nada"; em oposição "a mola somente acrescenta um pouco à força restauradora… o sistema um pouco mais 'rijo'"; "o movimento real… pode ser representado como uma superposição das duas"); §49-4 *Pêndulos acoplados* (p. 49-5 a 49-7: "uma coisa mecânica simples com apenas dois graus de liberdade… tem somente dois modos"; ensaio com A e B e a "forma do modo" A = B, A = −B); §49-5 *Sistemas lineares* (p. 49-7 e 49-8: "qualquer sistema linear vibrante é equivalente a um conjunto de osciladores harmônicos independentes, com as frequências naturais correspondendo aos modos").

Pacote desta etapa:
- este arquivo: (a) ideia e gancho, (b) roteiro por âncoras com tela, coluna e fala (gatilhos em **negrito**), (c) matemática linha a linha, (d) cobertura dos livros, (e) divisão com os vizinhos, (f) duração e decisões;
- `verificacao/verifica_23t1.py` + `saida.txt`: sympy + scipy (EDO acoplada integrada), **48/48 OK**;
- `fonte/conta_fala.py` + `contagem_v1.txt`: palavras, gatilhos e intervalos.

Fase: **etapas 1 a 3 (proposta v1, quadros-alvo v1 e handoff v1 do preview silencioso)**. Sem voz. A narração desta v1 ainda passa pelo refino Gemini/GPT antes da voz.

---

## (a) Ideia única e gancho

**Ideia única.** *Dois blocos presos um no outro parecem fazer uma bagunça, mas o sistema esconde dois osciladores independentes: na média e na metade da diferença das posições (as coordenadas normais) as equações se desacoplam em dois MHS, cada um com o seu ritmo (os modos normais), e qualquer movimento é a soma desses dois.* Com m = 0,50 kg, k = 8,0 N/m e κ = 12 N/m: ω₁ = √(k/m) = 4 rad/s (em fase, a mola do meio não trabalha) e ω₂ = √((k + 2κ)/m) = 8 rad/s (em oposição, o meio da mola do meio fica parado e cada bloco sente meia mola, de constante 2κ).

**Gancho (objeto que gera a equação).** A bancada do módulo: parede, mola, bloco, mola do meio, bloco, mola, parede. (1) Puxa os dois 6 cm para a direita e solta: vão juntos, um MHS perfeito, 1,57 s por volta, para sempre. (2) Puxa um para cada lado, 6 cm cada: viram espelho e o ritmo **dobra** (0,79 s por volta). (3) Puxa de um jeito qualquer, o primeiro 6 cm e o segundo 2 cm: bagunça, o primeiro vai até 6 cm de um lado e só 3 do outro, o segundo o contrário; nenhum faz um vaivém de mola. Pergunta: **`QUANTOS RITMOS ESSE SISTEMA TEM?`** Resposta no S1: `DOIS. O RESTO É SOMA.`

(O caso "só um bloco puxado", com troca de energia e batimento, é do EP. 11; aqui ele só aparece na prévia do CTA, sem resolver.)

---

## (b) Roteiro por âncoras

### Convenções

| Tema | Decisão proposta |
|---|---|
| Notação (combinada com os threads do EP. 11 e EP. 12) | x₁, x₂ medidos do equilíbrio de cada bloco (molas no comprimento natural no equilíbrio); constante das molas de parede **k**, da mola do meio **κ** (o Moysés usa k para a do meio e K = k/m; a ficha registra a conversão); aceleração **ẍ₁, ẍ₂** (verde, família da aceleração; a primeira aparição tem a chave `ẍ = ACELERAÇÃO`); **coordenadas normais do Moysés (4.6.7), com o meio: q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2**, de modo que x₁ = q₁ + q₂ e x₂ = q₁ − q₂; **ω₁ = √(k/m) (modo em fase), ω₂ = √((k + 2κ)/m) (modo em oposição)**. Sem matriz, sem determinante, sem a palavra "autovetor" (EP. 12) |
| Cores (padrão §2) | x₁ laranja-claro `#F2A65E`, x₂ laranja-escuro `#B8692E` (decisão A do padrão: o par vale para x₁, x₂ dos acoplados); q₁, q₂ laranja cheio `#D2823A` (no painel de componentes, q₁ tracejado longo e q₂ pontilhado; a resultante é a cheia grossa); ẍ verde `#3FE08B`; k e κ azul-gelo `#9CC7FF` (a mola do meio se distingue pelo desenho: mais espiras e o rótulo κ); m rosa `#FF7EB6`; F azul `#5AA2FF`; ω₁, ω₂, T₁, T₂, t violeta `#9C8CFF`; fase φ âmbar `#FFC24D`; números e operadores brancos; selos e ✓ turquesa |
| Fala | "x um", "x dois" (letra + índice: a pronúncia testada lê a letra latina certa); "ômega um", "ômega dois"; κ é sempre "a constante da mola do meio" (nunca a letra); k é "a constante da mola" ou "da parede"; q₁ e q₂ são "a primeira coordenada normal" e "a segunda coordenada normal" (ou "a média" e "a metade da diferença"); φ é "a fase" ("phi" só se for preciso dizer a letra); nenhuma menção a vídeo anterior por número; ξ não aparece; numeração interna nunca |
| Coluna | alinhada à esquerda em x = +0,6 u, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (com selo: selo em +3,05 e linhas a partir de 2,25). Mais de 8 linhas: sobe e ficam as 3 últimas. Desenho e gráficos à esquerda (x ≤ 0). Linha longa quebra em duas sublinhas com o mesmo gatilho, nunca encolhe |
| Bancada | 1 u = 12 cm. Blocos 0,8 × 0,8 u com **equilíbrio em x = −5 (bloco 1) e x = −2 (bloco 2)**; face da parede esquerda em x = −7,0 e da direita em x = 0,0; molas de parede com 1,6 u e mola do meio com 2,2 u no equilíbrio; **piso padrão y = 1**. Amplitudes de 6 cm (0,5 u) |
| Painéis | **1 u vertical = 4 cm** em todo painel de deslocamento (x, q) e no plano de configuração do B3-3; eixo t com **1 u = 0,5 s** (6 u = 3 s); origens em cruzamentos inteiros: painel x(t) **(−7, −2)**; painéis q₁(t) **(−7, −1)** e q₂(t) **(−7, −3)** |
| Escrita | caneta finíssima glifo a glifo no gatilho; termo que vem do desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap` (cancelamento dos κ na soma, troca de sinal na diferença, divisão por 2); nunca `FadeIn` de linha pronta |

Formato de cada âncora: **Tela**, **Coluna** (uma linha por gatilho, `[ensina]` = a voz explica, `[mecânica]` = a voz diz a ação e o resultado), **Palco** (gatilhos que mexem no desenho, `.pN`), **Fala** (gatilhos em **negrito**, na ordem do texto).

---

### H1 · quantos ritmos esse sistema tem?
**Tela:** a bancada do módulo, piso y = 1, viva pela EDO acoplada (m = 0,50; k = 8; κ = 12). Painel x(t) com origem (−7, −2), x₁ laranja-claro e x₂ laranja-escuro traçados por cursor junto com os blocos (1 u = 4 cm, 1 u = 0,5 s; quando o cursor chega ao fim, o painel rola). Mostrador em caixa à direita (x de 3 a 6, y de 1 a 2,2) com o tempo atual: `EM FASE` / `1,57 s POR VOLTA`; `EM ESPELHO` / `0,79 s POR VOLTA`; `UM JEITO QUALQUER` / `6 cm E 2 cm`. A linha da coluna fica centrada em (3,5, −0,8), uma por vez. Pergunta final no topo (y = 3,05).
(1) x₁ = x₂ = 6 cm, soltos: as duas curvas coincidem (x₂ tracejado por cima de x₁).
(2) x₁ = 6, x₂ = −6 cm: curvas espelhadas, ritmo dobrado.
(3) x₁ = 6, x₂ = 2 cm: curvas tortas (x₁ entre −3 e 6; x₂ entre −6 e 3).
**Coluna (centrada em x = 3,5, y = −0,8, uma por vez):**
- H.1 `JUNTOS: UM VAIVÉM PERFEITO` [ensina]
- H.2 `EM ESPELHO: O RITMO DOBRA` [ensina]
- H.3 `UM JEITO QUALQUER: BAGUNÇA` [ensina]
- H.4 `QUANTOS RITMOS ESSE SISTEMA TEM?` (topo, y = 3,05) [ensina]

**Palco:** H.p1 ("puxa os dois… juntos") tempo 1; H.p2 ("um para cada lado") tempo 2; H.p3 ("de um jeito qualquer") tempo 3. Em cada tempo o painel recomeça vazio.

**Fala:**
[curious] Dois blocos iguais e três molas: uma presa em cada parede e uma no meio, ligando um bloco ao outro. **Puxa os dois seis centímetros para a direita, juntos, e solta.** **Eles vão e voltam colados, como se fossem um bloco só, uma volta a cada um vírgula cinquenta e sete segundo, e esse ritmo não muda nunca.**
[thoughtful] **Agora puxa um para cada lado, seis centímetros cada, e solta.** **Eles viram espelho um do outro, e o ritmo dobrou: uma volta a cada zero vírgula setenta e nove segundo.**
[curious] Dois jeitos limpinhos de balançar. **Agora puxa de um jeito qualquer: o primeiro seis centímetros, o segundo só dois.** **E aí vira bagunça. O primeiro vai até seis centímetros de um lado e só três do outro; o segundo faz o contrário. Nenhum dos dois faz aquele vaivém de mola que a gente conhece.**
[curious] **Então, afinal, quantos ritmos esse sistema tem?**

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 10` (pequeno, turquesa) sobre `DOIS OSCILADORES ACOPLADOS E MODOS NORMAIS` e `NESTE VÍDEO: DOIS RITMOS POR TRÁS DE QUALQUER BAGUNÇA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: **um bloco só** (parede em x = −7, mola, bloco com equilíbrio em −5, piso y = 1), vivo em MHS de 6 cm, e o painel x(t) (−7, −2) traçado por cursor; depois entra o segundo bloco com a mola do meio e a mola da direita (a bancada do módulo se completa, parada no equilíbrio).
**Coluna:**
- A.1 título + `NESTE VÍDEO: DOIS RITMOS POR TRÁS DE QUALQUER BAGUNÇA`
- A.2 `UM BLOCO, UMA MOLA, UM RITMO: ω = √(k/m)` (coluna, y = 1,0) [ensina]
- A.3 `DOIS BLOCOS PRESOS: OSCILADORES ACOPLADOS` (coluna, y = 0,25; o segundo bloco entra) [ensina]

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre que, por trás de qualquer bagunça desse sistema, existem só dois movimentos simples, os modos normais, e que todo o resto é a soma deles.**
[thoughtful] **Até aqui, o personagem foi um bloco preso numa mola: um bloco, uma mola e um ritmo só, a raiz da constante da mola sobre a massa.** **Agora entra um segundo bloco, preso no primeiro por outra mola, e cada um passa a puxar e empurrar o outro.** Isso tem nome: osciladores acoplados. E aparece em todo canto: nos átomos de uma molécula, nos andares de um prédio balançando, nas peças de um motor.

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO), título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado; três linhas com desenhinho à esquerda (bloco na mola, duas setas de tamanhos diferentes com o mesmo relógio, dois blocos com um "?"). No 4º gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `DOIS BLOCOS, TRÊS MOLAS: QUANTOS RITMOS?`; o cartão encolhe para o slot fixo (canto inferior direito) e some antes do B1-1. ✓ depois: linha 1 no B3-1, linha 2 no B3-3.
**Coluna (dentro do cartão):**
- R.1 `UM BLOCO NUMA MOLA: T = 2π√(m/k)` [ensina]
- R.2 `O PERÍODO NÃO DEPENDE DA AMPLITUDE` [ensina]
- R.3 `DOIS BLOCOS PRESOS UM NO OUTRO? NÃO APARECE` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `DOIS BLOCOS, TRÊS MOLAS: QUANTOS RITMOS?` [ensina]

**Fala:**
[thoughtful] No ensino médio, **um bloco numa mola tem período dois pi vezes a raiz da massa sobre a constante da mola.** **E esse período não depende de quanto você puxa: puxou mais, o bloco vai mais longe, mas leva o mesmo tempo para voltar.** **Agora, dois blocos presos um no outro, isso não aparece.**
[curious] **E é aí que a coisa fica boa: com dois blocos e três molas, quantos ritmos existem, e como a gente acha cada um?** A resposta vem da segunda lei de Newton e de um truque de soma e diferença.

---

### B1-1 · a montagem: duas coordenadas
**Tela:** bancada do módulo, piso y = 1, parada no equilíbrio. Rótulos: `k` sobre as molas de parede, `κ` sobre a do meio (azul-gelo, y = 2,1), `m` nos blocos. Tracejados brancos verticais nos equilíbrios (x = −5 e x = −2) com `x₁ = 0` e `x₂ = 0` embaixo do piso (y = 0,65). Ficha de valores em (−3,5, −0,4), centrada: `m = 0,50 kg · k = 8,0 N/m · κ = 12 N/m` (cada símbolo na sua cor). No B1-1.p1 os blocos deslizam até o **instante congelado** x₁ = 3 cm (0,25 u) e x₂ = 6 cm (0,5 u), com as setas laranja-claro `x₁` e laranja-escuro `x₂` saindo do equilíbrio (y = 2,55).
**Coluna:**
- B1-1.1 `x₁, x₂: DESLOCAMENTOS A PARTIR DO EQUILÍBRIO` [ensina]
- B1-1.2 `NO EQUILÍBRIO, AS TRÊS MOLAS RELAXADAS` [ensina]
- B1-1.3 `2 COORDENADAS = 2 GRAUS DE LIBERDADE` [ensina]

**Palco:** B1-1.p1 ("congela um instante qualquer") os blocos vão a 3 cm e 6 cm e param; as setas x₁ e x₂ crescem.

**Fala:**
[thoughtful] Vamos montar o problema com calma. Os números da nossa bancada são estes: blocos de meio quilo, molas de parede de oito newtons por metro e a mola do meio, mais dura, de doze. **Cada bloco ganha a sua coordenada: x um para o primeiro, x dois para o segundo, sempre medidas a partir da posição de equilíbrio de cada um.** **Para fazer as contas, a gente congela um instante qualquer: o primeiro bloco três centímetros para a direita, o segundo, seis.** **No equilíbrio, as três molas estão no comprimento natural, nem esticadas, nem comprimidas.** Então toda força vem de quanto cada mola mudou de tamanho.
[thoughtful] **E são duas coordenadas que podem mudar uma sem a outra: o sistema tem dois graus de liberdade.** Guarda esse número, porque ele vai contar quantos ritmos existem.

---

### B1-2 · as forças no bloco da esquerda
**Tela:** o instante congelado continua. Chave azul-gelo sobre a mola do meio (y = 2,25): `x₂ − x₁ = 3 cm` no B1-2.2. Setas de força **embaixo do piso** saindo do centro do bloco 1 (x = −4,75): `−k x₁` azul para a esquerda em y = 0,45 (0,24 N; 1 u = 0,3 N ⇒ 0,8 u) e `+κ(x₂ − x₁)` azul para a direita em y = −0,05 (0,36 N ⇒ 1,2 u); cada uma nasce no seu gatilho. A mola que faz a força acende (traço azul-gelo mais forte) enquanto a seta nasce.
**Coluna:**
- B1-2.1 `F_esq = −k x₁` [mecânica] (k voa do rótulo da mola)
- B1-2.2 `ALONGAMENTO DO MEIO = x₂ − x₁` [ensina]
- B1-2.3 `F_meio = +κ (x₂ − x₁)` [ensina] (κ voa do rótulo)
- B1-2.4 `m ẍ₁ = −k x₁ + κ (x₂ − x₁)` [mecânica] (chave pequena `ẍ₁: ACELERAÇÃO DO BLOCO 1`)

**Fala:**
[thoughtful] Começa pelo bloco da esquerda. **A mola da parede esticou x um, então puxa o bloco de volta: menos a constante da mola vezes x um,** a lei de Hooke de sempre.
[thoughtful] Agora a mola do meio, que é a novidade. Ela liga os dois blocos, então o tamanho dela depende dos dois. **O alongamento dela é x dois menos x um:** se o segundo bloco andou mais que o primeiro, ela esticou. **Esticada, ela puxa o bloco da esquerda para a direita, na direção do outro: mais a constante da mola do meio vezes x dois menos x um.** No nosso instante essa força é até maior que a da parede, e o bloco está sendo puxado para longe do equilíbrio.
[thoughtful] **Juntando as duas na segunda lei: massa vezes a aceleração do primeiro bloco é igual a menos a constante da mola vezes x um, mais a constante da mola do meio vezes x dois menos x um.**

---

### B1-3 · as forças no bloco da direita e o sistema
**Tela:** as setas do bloco 1 saem (FadeOut 0,4 s). Setas embaixo do bloco 2 (centro x = −1,5): `−κ(x₂ − x₁)` azul para a esquerda em y = 0,45 (0,36 N ⇒ 1,2 u) e `−k x₂` azul para a esquerda em y = −0,05 (0,48 N ⇒ 1,6 u). No B1-3.4 a B1-2.4 desce e as duas equações ficam com uma chave `{` à esquerda.
**Coluna:**
- B1-3.1 `F_meio = −κ (x₂ − x₁)` [ensina]
- B1-3.2 `F_dir = −k x₂` [mecânica]
- B1-3.3 `m ẍ₂ = −k x₂ − κ (x₂ − x₁)` [mecânica]
- B1-3.4 o sistema: `m ẍ₁ = −k x₁ + κ(x₂ − x₁)` / `m ẍ₂ = −k x₂ − κ(x₂ − x₁)` com chave [ensina]

**Fala:**
[thoughtful] **No bloco da direita, a mesma mola do meio puxa com a mesma força, só que para o outro lado: menos a constante da mola do meio vezes x dois menos x um.** É a terceira lei: uma mola esticada puxa as duas pontas para dentro.
[thoughtful] **E a mola da parede da direita foi comprimida de x dois, então empurra de volta: menos a constante da mola vezes x dois.** **Segunda lei de novo: massa vezes a aceleração do segundo bloco é igual a menos a constante da mola vezes x dois, menos a constante da mola do meio vezes x dois menos x um.**
[thoughtful] **Aqui estão as duas equações do movimento, uma embaixo da outra.** Repara que elas têm a mesma cara, só com o termo da mola do meio de sinal trocado.

---

### B1-4 · acopladas: um bloco sozinho não funciona
**Tela:** a bancada volta a andar. No B1-4.p1 uma trava cinza (duas garras de aço) prende o bloco 2 no equilíbrio, o bloco 1 parte de 6 cm e oscila em √40 ≈ 6,32 rad/s (EDO com x₂ ≡ 0); painel x(t) (−7, −2) com x₁ traçado por cursor. No B1-4.p2 a trava sai no instante em que x₁ passa por 6 cm de novo, os dois blocos seguem pela EDO completa e a curva de x₂ começa a nascer; a de x₁ muda de cara. Chave HEAT-free: o termo `κ(x₂ − x₁)` da B1-2.4 ganha um sublinhado turquesa fino no B1-4.1.
**Coluna:**
- B1-4.1 `ẍ₁ DEPENDE DE x₂: EQUAÇÕES ACOPLADAS` [ensina]
- B1-4.2 `SEGURANDO O BLOCO 2: m ẍ₁ = −(k + κ) x₁` [mecânica]
- B1-4.3 `ω = √((k + κ)/m) = √(20/0,50) = √40 ≈ 6,3 rad/s` [mecânica] (duas sublinhas)
- B1-4.4 `MAS O BLOCO 2 NÃO FICA PARADO` [ensina]
- B1-4.5 `4 CONSTANTES: 2 POSIÇÕES + 2 VELOCIDADES INICIAIS` [ensina]

**Palco:** B1-4.p1 ("segura o bloco da direita") a trava entra e o bloco 1 oscila sozinho; B1-4.p2 ("é só soltar") a trava sai.

**Fala:**
[curious] Agora o problema. **Na equação do primeiro bloco aparece x dois: a aceleração de um depende de onde está o outro.** É isso que quer dizer acoplado. Não dá para resolver uma equação sem a outra.
[thoughtful] Vamos testar a tentação de estudar um bloco de cada vez. **Segura o bloco da direita parado.** **Com x dois igual a zero, a equação do primeiro vira massa vezes aceleração igual a menos a soma das duas constantes vezes x um,** um MHS comum, só que com uma mola mais dura. **Colocando os números, dá raiz de quarenta, uns seis vírgula três radianos por segundo.**
[curious] **Só que é só soltar a mão para esse ritmo sumir.** **O segundo bloco começa a se mexer, a mola do meio muda de tamanho, e a força no primeiro muda junto.** Esse ritmo de seis vírgula três não bate com nenhum dos dois ritmos do começo. Estudar um bloco sozinho não funciona.
[thoughtful] **E para prever o movimento dos dois, a gente precisa de quatro informações do começo: as duas posições e as duas velocidades.** Duas equações de segunda ordem, quatro constantes.

---

### B2-1 · a soma: a mola do meio some
**Tela:** bancada viva no caso 3 do gancho (x₁ = 6, x₂ = 2 cm, soltos do repouso), desde o 1º quadro. Painel x(t) (−7, −2) com x₁ e x₂ tortos traçados por cursor. O sistema da B1-3.4 fica pequeno no topo da coluna (y = 3,05, duas linhas a 0,45 u). No B2-1.p1 nasce sobre a bancada um ponto laranja cheio (r = 0,09 u) em y = 2,3, na **média das posições** (x = −3,5 + q₁·(1/12 u por cm)), com uma haste fina até o piso; ele anda liso enquanto os blocos fazem a bagunça.
**Coluna:**
- B2-1.1 `m ẍ₁ + m ẍ₂ = −k x₁ + κ(x₂ − x₁) − k x₂ − κ(x₂ − x₁)` [mecânica] (duas sublinhas; os termos voam das duas equações do topo)
- B2-1.2 os dois termos κ riscados por glyph map (`+κ(x₂ − x₁)` e `−κ(x₂ − x₁)` somem juntos) [ensina]
- B2-1.3 `m (ẍ₁ + ẍ₂) = −k (x₁ + x₂)` [mecânica]
- B2-1.4 `A MOLA DO MEIO SUMIU` [ensina]

**Palco:** B2-1.p1 ("olha esse ponto laranja") nasce o ponto da média.

**Fala:**
[thoughtful] Agora o truque que desembaraça tudo. **Soma as duas equações, lado com lado: à esquerda, a massa vezes as duas acelerações; à direita, os quatro termos de força.** **E olha os dois termos da mola do meio: um com mais, o outro com menos, exatamente iguais. Eles se cancelam.** **Sobra massa vezes a soma das acelerações igual a menos a constante da mola vezes a soma das posições.**
[thoughtful] Faz sentido físico: a mola do meio puxa um bloco para cá e o outro para lá com a mesma força, então, para o conjunto, ela não conta. **Olha esse ponto laranja entre os dois blocos:** ele marca a média das duas posições. Enquanto os blocos fazem a bagunça, ele vai e volta liso, como um bloco numa mola comum. **Na equação da soma, a mola do meio sumiu.**

---

### B2-2 · a diferença: a mola do meio conta em dobro
**Tela:** a mesma bancada viva e o mesmo painel (o ponto da média continua). No B2-2.p1 a mola do meio acende em laranja cheio e um leitor ao lado dela (y = 2,3, x = −3,5, centrado) mostra `x₁ − x₂ = … cm` em tempo real (de −4 a +4 cm).
**Coluna:**
- B2-2.1 `m ẍ₁ − m ẍ₂ = −k x₁ + κ(x₂ − x₁) + k x₂ + κ(x₂ − x₁)` [mecânica] (duas sublinhas)
- B2-2.2 `= −k (x₁ − x₂) + 2κ (x₂ − x₁)` [mecânica]
- B2-2.3 `2κ (x₂ − x₁) = −2κ (x₁ − x₂)` [mecânica] (glyph map: os dois termos trocam de lugar e o sinal sai)
- B2-2.4 `m (ẍ₁ − ẍ₂) = −(k + 2κ)(x₁ − x₂)` [ensina]

**Palco:** B2-2.p1 ("essa leitura ao lado da mola do meio") o leitor da diferença nasce.

**Fala:**
[thoughtful] **Agora a diferença: a primeira equação menos a segunda.** O termo da mola do meio, que tinha sinal trocado, agora aparece duas vezes com o mesmo sinal. **Agrupando: menos a constante da mola vezes x um menos x dois, mais duas vezes a constante da mola do meio vezes x dois menos x um.** **Inverter a ordem dentro do parêntese só troca o sinal, e os dois termos ficam com o mesmo parêntese.**
[thoughtful] **E essa leitura ao lado da mola do meio mostra x um menos x dois: quanto o primeiro bloco está à frente do segundo.** **Fica massa vezes a diferença das acelerações igual a menos a constante da mola mais duas vezes a constante do meio, tudo vezes a diferença das posições.** Aqui a mola do meio conta em dobro: quando os blocos se afastam, ela puxa os dois de volta ao mesmo tempo, e a distância entre eles sente as duas puxadas.

---

### B2-3 · as coordenadas normais: dois MHS escondidos
**Tela:** a bancada viva continua; o painel x(t) sai (FadeOut 0,4 s) no B2-3.p1 e nascem os painéis **q₁(t) com origem (−7, −1)** e **q₂(t) com origem (−7, −3)** (1 u = 4 cm, 1 u = 0,5 s), traçados por cursor junto com os blocos: q₁ = 4 cos 4t (laranja cheio, amplitude 1 u) e q₂ = 2 cos 8t (laranja cheio, 0,5 u). Rótulos `q₁` e `q₂` no topo de cada eixo. O ponto da média continua; o leitor da diferença passa a mostrar `q₂ = … cm`.
**Coluna:**
- B2-3.1 `q₁ = (x₁ + x₂)/2` com chave `MÉDIA: CENTRO DE MASSA` [ensina]
- B2-3.2 `q₂ = (x₁ − x₂)/2` com chave `METADE DA DIFERENÇA` [ensina]
- B2-3.3 `m q̈₁ = −k q₁` [mecânica] (glyph map: a equação da soma dividida por 2)
- B2-3.4 `m q̈₂ = −(k + 2κ) q₂` [mecânica] (idem, a da diferença)
- B2-3.5 `DOIS MHS, CADA UM SOZINHO` [ensina]

**Palco:** B2-3.p1 ("olha as duas embaixo") os painéis q₁ e q₂ nascem e começam a traçar.

**Fala:**
[thoughtful] Agora dá nome a essas duas combinações. **A primeira coordenada normal é a média das posições, x um mais x dois sobre dois: é o centro de massa, o nosso ponto laranja.** **A segunda é a metade da diferença, x um menos x dois sobre dois.** O meio está ali para a volta ficar bonita: x um é a soma das duas coordenadas e x dois é a diferença.
[thoughtful] **Olha as duas embaixo, desenhadas com o tempo, enquanto os blocos continuam na bagunça.** **Dividindo a equação da soma por dois: massa vezes a aceleração da primeira coordenada igual a menos a constante da mola vezes ela mesma.** **E a da diferença: massa vezes a aceleração da segunda igual a menos a constante da mola mais duas vezes a do meio, vezes ela.**
[happy] **São duas equações de MHS, e cada uma fala só de si mesma.** O sistema acoplado esconde dois osciladores independentes: nos blocos é bagunça, mas nessas duas coordenadas são dois cossenos limpinhos. Por isso elas se chamam coordenadas normais.

---

### B2-4 · os dois ritmos
**Tela:** os painéis q₁ e q₂ continuam traçando (rolam quando o cursor chega ao fim). Os símbolos `m`, `k`, `κ` com os valores voam da ficha de valores (que volta pequena embaixo da bancada, y = 0,3) para as contas. No B2-4.p1, chaves violeta sobre os painéis marcam um período: `T₁ ≈ 1,57 s` em q₁ (de t = 0 a 3,14 u) e `T₂ ≈ 0,785 s` em q₂ (de 0 a 1,57 u).
**Coluna:**
- B2-4.1 `ω₁ = √(k/m) = √(8,0/0,50) = √16 = 4 rad/s` [mecânica]
- B2-4.2 `T₁ = 2π/ω₁ = 2π/4 ≈ 1,57 s` [mecânica]
- B2-4.3 `ω₂ = √((k + 2κ)/m) = √((8 + 24)/0,50) = √64 = 8 rad/s` [mecânica] (duas sublinhas)
- B2-4.4 `T₂ = 2π/8 ≈ 0,785 s` [mecânica]
- B2-4.5 `ω₂ = 2 ω₁` [ensina]

**Palco:** B2-4.p1 ("olha os períodos marcados") as chaves T₁ e T₂ nascem.

**Fala:**
[thoughtful] E cada equação de MHS já entrega o seu ritmo. **A primeira é a raiz da constante da mola sobre a massa. Com os números, raiz de dezesseis: quatro radianos por segundo.** **Um período de dois pi sobre quatro, mais ou menos um vírgula cinquenta e sete segundo.**
[thoughtful] **A segunda é a raiz da constante da mola mais duas vezes a do meio, sobre a massa. Aqui dentro dá sessenta e quatro, e a raiz é oito radianos por segundo.** **Um período de mais ou menos zero vírgula setenta e nove segundo.**
[curious] **Olha os dois períodos marcados nos gráficos.** **E a segunda frequência é exatamente o dobro da primeira. São os dois ritmos do começo:** os blocos juntos levavam um vírgula cinquenta e sete segundo por volta, e os blocos em espelho, a metade. Escolhi as molas para essa conta fechar redonda: a mola do meio tem uma vez e meia a constante das paredes.

---

### B3-1 · o primeiro modo normal: em fase
**Tela:** a bancada (piso 1) recomeça no B3-1.p1 em x₁ = x₂ = 6 cm, soltos: **modo em fase puro**, x₁ = x₂ = 6 cos 4t. A mola do meio anda inteira sem mudar de tamanho, com o rótulo `NÃO DEFORMA` em turquesa fino sobre ela (y = 2,3). Painel x(t) (−7, −2) com x₁ e x₂ traçados por cursor e coincidentes (x₂ tracejado sobre x₁). O ponto da média anda junto com os blocos.
**Coluna:**
- B3-1.1 `q₂ = 0 ⇒ x₁ = x₂ = q₁` [mecânica]
- B3-1.2 `x₁ = x₂ = A₁ cos(ω₁ t + φ₁)` [ensina] (A₁ laranja cheio, φ₁ âmbar)
- B3-1.3 `x₂ − x₁ = 0: A MOLA DO MEIO NÃO FAZ FORÇA` [ensina]
- B3-1.4 `ω₁ = √(k/m): O RITMO DE UM BLOCO SOZINHO` [ensina] (mini-cartão ✓ linha 1)
- B3-1.5 `COMEÇA ASSIM: x₁₀ = x₂₀ E v₁₀ = v₂₀` [ensina]

**Palco:** B3-1.p1 ("solta os dois… juntos") o modo em fase começa.

**Fala:**
[thoughtful] Agora a pergunta ao contrário: dá para o sistema balançar usando só uma das coordenadas normais? **Solta os dois blocos seis centímetros para a direita, juntos.** **Aí a segunda coordenada é zero o tempo todo, e cada bloco é igual à primeira.** **Os dois fazem o mesmo cosseno, com a amplitude e a fase que o começo escolher, no ritmo de quatro radianos por segundo.**
[thoughtful] **Repara na mola do meio: ela anda junto, sem mudar de tamanho. Não estica, não comprime, não faz força.** É como se ela nem existisse. **Por isso o ritmo é a raiz da constante da mola sobre a massa, exatamente o de um bloco sozinho na mola:** aquele período do ensino médio vale aqui, sem tirar nem pôr. **E esse movimento acontece quando os dois começam do mesmo jeito: mesma posição e mesma velocidade.** Esse é o primeiro modo normal, o modo em fase.

---

### B3-2 · o segundo modo normal: em oposição
**Tela:** a bancada recomeça no B3-2.p1 em x₁ = 6, x₂ = −6 cm, soltos: **modo em oposição puro**, x₁ = −x₂ = 6 cos 8t. Painel x(t) (−7, −2) com as curvas espelhadas. O ponto da média fica parado em x = −3,5. No B3-2.p2 nasce um ponto branco (r = 0,07) **no meio da mola do meio** (x = −3,5, y = 1,4), com um tracejado branco vertical; as duas metades da mola acendem em azul-gelo forte com `2κ` sobre cada uma (y = 2,3; x = −4,05 e x = −2,95).
**Coluna:**
- B3-2.1 `q₁ = 0 ⇒ x₁ = q₂, x₂ = −q₂` [mecânica]
- B3-2.2 `x₁ = −x₂ = A₂ cos(ω₂ t + φ₂)` [ensina]
- B3-2.3 `O MEIO DA MOLA DO MEIO FICA PARADO` [ensina]
- B3-2.4 `MEIA MOLA: CONSTANTE 2κ` [ensina]
- B3-2.5 `F₁ = −k x₁ − 2κ x₁ = −(k + 2κ) x₁` [mecânica]
- B3-2.6 `COMEÇA ASSIM: x₁₀ = −x₂₀ E v₁₀ = −v₂₀` [ensina]

**Palco:** B3-2.p1 ("um seis centímetros para a direita e o outro seis para a esquerda") o modo em oposição começa; B3-2.p2 ("o pontinho bem no meio da mola do meio") o ponto do meio e as duas metades acendem.

**Fala:**
[thoughtful] **Agora solta um seis centímetros para a direita e o outro seis para a esquerda.** **Aí quem é zero é a primeira coordenada: o centro de massa fica parado, e um bloco é sempre o negativo do outro.** **Os dois fazem o mesmo cosseno com sinais trocados, no ritmo de oito radianos por segundo.**
[curious] E por que mais rápido? **Olha o pontinho bem no meio da mola do meio.** **Ele não sai do lugar, porque a mola é apertada pelos dois lados por igual.** Então cada bloco sente só meia mola, presa num ponto fixo. **E meia mola é duas vezes mais dura: puxa com a mesma força e ela estica só a metade. A constante dobra.** **A força no primeiro bloco fica a da parede mais a dessa meia mola: menos a constante da parede mais duas vezes a do meio, vezes x um.** Duas molas puxando para o mesmo lado: o sistema fica mais duro, e o ritmo, mais rápido.
[thoughtful] **Esse é o segundo modo normal, o modo em oposição, e ele acontece quando os dois começam em espelho: posições opostas e velocidades opostas.**

---

### B3-3 · o que é um modo normal (definição com figura)
**Tela:** a bancada fica em cima (piso 1), viva. Embaixo, à esquerda, o **plano de configuração** com centro **(−4, −2)** e 1 u = 4 cm: eixo `x₁` horizontal de x = −5,6 a −2,4, eixo `x₂` vertical de y = −3,6 a −0,4 (ponta de seta), marcas em ±4 cm; as duas diagonais tracejadas GEO finas (`x₂ = x₁` e `x₂ = −x₁`). No B3-3.p1 a bancada roda o modo em fase (6 cm) e um ponto branco (r = 0,08) com rastro curto vai e volta **sobre a diagonal** x₂ = x₁ entre (±1,5, ±1,5) u do centro, sempre no par (x₁, x₂) dos blocos de cima; rótulo `MODO 1 · (1, 1)` em laranja cheio perto da ponta superior direita (−2,2, −0,6). No B3-3.p2 a bancada roda o modo em oposição e o ponto vai e volta **sobre a outra diagonal**; rótulo `MODO 2 · (1, −1)` perto da ponta inferior direita (−2,2, −3,3).
**Coluna:**
- B3-3.1 `MODO NORMAL: TODAS AS PARTES NO MESMO RITMO` [ensina]
- B3-3.2 `EM FASE OU EM OPOSIÇÃO, PROPORÇÃO FIXA` [ensina]
- B3-3.3 `MODO 1: (x₁, x₂) ∝ (1, 1)` [ensina]
- B3-3.4 `MODO 2: (x₁, x₂) ∝ (1, −1)` [ensina]
- B3-3.5 `2 GRAUS DE LIBERDADE ⇒ 2 MODOS` [ensina] (mini-cartão ✓ linha 2)

**Palco:** B3-3.p1 ("põe x um na horizontal e x dois na vertical") o plano nasce e o ponto corre na diagonal (modo em fase); B3-3.p2 ("agora troca para o modo em oposição") a bancada troca de modo e o ponto corre na outra diagonal.

**Fala:**
[thoughtful] Agora a definição, com um desenho para guardar. **Um modo normal é um movimento em que todas as partes do sistema oscilam no mesmo ritmo,** **sempre em fase ou em oposição, e com uma proporção fixa entre elas.** O tamanho do movimento pode ser qualquer um; a proporção, não.
[thoughtful] **Para enxergar isso, põe x um na horizontal e x dois na vertical: cada instante dos dois blocos vira um ponto nesse plano.** **No modo em fase, x dois é igual a x um, e o ponto vai e volta em cima da diagonal: proporção um para um.** **Agora troca para o modo em oposição.** **Aí x dois é menos x um, e o ponto vai e volta na outra diagonal: proporção um para menos um.**
[thoughtful] **Dois graus de liberdade, dois modos normais, um ritmo para cada uma dessas direções.** E cada modo é um MHS de verdade, então o período dele também não depende da amplitude, igualzinho ao bloco do ensino médio.

---

### B3-4 · por que o segundo é mais rápido: os extremos
**Tela:** a bancada sai (FadeOut 0,4 s). Painel **ω × κ** com origem **(−7, −3)**: κ de 0 a 24 N/m em 6 u (1 u = 4 N/m, marcas 12 e 24), ω de 0 a 12 rad/s em 4 u (1 u = 3 rad/s, marcas 4 e 8). No B3-4.p1 um cursor κ (violeta fino vertical) traça da esquerda para a direita: ω₁ = 4 (reta violeta clara, rótulo `ω₁ · EM FASE` à direita) e ω₂ = √((8 + 2κ)/0,5) (curva violeta cheia, rótulo `ω₂ · OPOSIÇÃO`). Ponto branco em κ = 12 (x = −4), ω₂ = 8 (y = −0,33) com `NOSSA BANCADA`; ponto onde as duas nascem juntas em κ = 0 (x = −7, y = −1,67) com `κ = 0: IGUAIS`. Abaixo do painel, nada (piso do conteúdo em −3,6).
**Coluna:**
- B3-4.1 `ω₂² = ω₁² + 2κ/m` [mecânica]
- B3-4.2 `κ → 0: ω₂ → ω₁` [ensina]
- B3-4.3 `κ → ∞: O MODO 2 TRAVA; O MODO 1 NÃO MUDA` [ensina]
- B3-4.4 `ω₂ > ω₁: A MOLA DO MEIO SÓ SOMA FORÇA` [ensina]

**Palco:** B3-4.p1 ("olha o gráfico das duas frequências") o cursor κ traça as duas curvas.

**Fala:**
[thoughtful] **Elevando ao quadrado, o segundo ritmo é o primeiro mais duas vezes a constante da mola do meio sobre a massa.** **Olha o gráfico das duas frequências enquanto a mola do meio vai ficando mais dura.** A do modo em fase é uma reta deitada: ela nem percebe a mola do meio. A do modo em oposição sobe.
[thoughtful] Testa os extremos, que é onde fórmula errada se entrega. **Sem mola no meio, os dois ritmos ficam iguais: são dois blocos independentes, cada um na sua parede.** **Com uma mola do meio duríssima, o modo em oposição fica rápido demais e trava; e o modo em fase continua igual, porque os dois blocos viram uma barra só, com o dobro da massa e duas molas puxando.** **E entre os extremos, o segundo ritmo é sempre o mais rápido, porque a mola do meio só soma força.** Com doze newtons por metro, a nossa bancada está bem aqui: o dobro.

---

### B4-1 · o movimento geral: soma dos modos
**Tela:** a bancada volta (piso 1) viva no caso 3 do gancho (6 e 2 cm), com o painel x(t) (−7, −2) traçando. No B4-1.p1, embaixo da B4-1.2 e da B4-1.3, chaves finas: `MODO 1` (laranja cheio) sob o termo em ω₁ e `MODO 2` sob o termo em ω₂.
**Coluna:**
- B4-1.1 `EQUAÇÕES LINEARES: SOMA DE SOLUÇÕES É SOLUÇÃO` [ensina]
- B4-1.2 `x₁ = q₁ + q₂ = A₁ cos(ω₁t + φ₁) + A₂ cos(ω₂t + φ₂)` [mecânica] (duas sublinhas)
- B4-1.3 `x₂ = q₁ − q₂ = A₁ cos(ω₁t + φ₁) − A₂ cos(ω₂t + φ₂)` [mecânica] (duas sublinhas)
- B4-1.4 `4 CONSTANTES ↔ 4 CONDIÇÕES INICIAIS` [ensina]

**Palco:** B4-1.p1 ("embaixo de cada termo") as chaves MODO 1 e MODO 2 nascem.

**Fala:**
[thoughtful] E a bagunça? Aqui entra a superposição, que vocês já conhecem. **As equações são lineares, então a soma de duas soluções também é solução.** **Como x um é a soma das duas coordenadas normais, ele é o cosseno do modo em fase mais o cosseno do modo em oposição.** **E x dois é a diferença: o mesmo modo em fase, menos o modo em oposição.** **Embaixo de cada termo, o modo de onde ele veio.**
[thoughtful] **São quatro constantes, duas amplitudes e duas fases, e quem fixa as quatro são as quatro informações do começo: as duas posições e as duas velocidades.** Bate com a conta lá de trás: duas equações de segunda ordem, quatro constantes.

---

### B4-2 · desmontando a bagunça do começo
**Tela:** no B4-2.p1 os blocos voltam deslizando para x₁ = 6 cm e x₂ = 2 cm e **param** (o painel sai); setas `x₁₀ = 6 cm` (laranja-claro) e `x₂₀ = 2 cm` (laranja-escuro) acima dos blocos (y = 2,55); os números voam para a coluna na B4-2.1. A bancada fica parada até o fim da âncora (é o instante inicial).
**Coluna:**
- B4-2.1 `x₁₀ = 6 cm, x₂₀ = 2 cm, SOLTOS DO REPOUSO` [ensina]
- B4-2.2 `q₁(0) = (6 + 2)/2 = 4 cm` [mecânica]
- B4-2.3 `q₂(0) = (6 − 2)/2 = 2 cm` [mecânica]
- B4-2.4 `DO REPOUSO ⇒ φ₁ = φ₂ = 0` [ensina]
- B4-2.5 `x₁ = 4 cos 4t + 2 cos 8t` [mecânica]
- B4-2.6 `x₂ = 4 cos 4t − 2 cos 8t` [mecânica]

**Palco:** B4-2.p1 ("volta para aquele instante") os blocos voltam a 6 e 2 cm e param.

**Fala:**
[thoughtful] Vamos desmontar a bagunça do começo. **Volta para aquele instante: o primeiro bloco a seis centímetros, o segundo a dois, os dois parados.** **Essas são as condições iniciais.** **A primeira coordenada normal começa na média: seis mais dois sobre dois, quatro centímetros.** **A segunda começa na metade da diferença: seis menos dois sobre dois, dois centímetros.** **E como os dois partem do repouso, as duas fases são zero: os dois cossenos começam no topo.**
[thoughtful] **Então x um é quatro cosseno de quatro t, mais dois cosseno de oito t.** **E x dois é o mesmo modo em fase, menos o mesmo modo em oposição.** Pronto: a bagunça tem fórmula, e ela é a soma dos dois modos.

---

### B4-3 · três bancadas: modo 1, modo 2 e a soma
**Tela:** três bancadas completas empilhadas, **pisos y = 1, −1 e −3** (blocos de 0,8 u; equilíbrios em x = −5 e −2; paredes em −7 e 0; sem rótulos k/κ/m nesta âncora). Títulos à esquerda, em cima de cada piso, em x = −7,0 (alinhados à esquerda, y = piso + 1,15): `MODO 1 · 4 cm · EM FASE` (cima), `MODO 2 · 2 cm · EM OPOSIÇÃO` (meio), `SOMA · A BANCADA DE VERDADE` (baixo). Tracejados brancos verticais finos nos equilíbrios atravessando as três. No B4-3.p1 as três começam juntas: cima x₁ = x₂ = 4 cos 4t; meio x₁ = −x₂ = 2 cos 8t; baixo x₁ = 4 cos 4t + 2 cos 8t, x₂ = 4 cos 4t − 2 cos 8t (EDO completa a partir de 6 e 2, que coincide com a soma). Setinhas laranja-claro/laranja-escuro do equilíbrio até cada bloco, vivas, em y = piso + 0,95.
**Coluna:**
- B4-3.1 `MODO 1: 4 cm EM FASE, T₁ ≈ 1,57 s` [ensina]
- B4-3.2 `MODO 2: 2 cm EM OPOSIÇÃO, T₂ ≈ 0,785 s` [ensina]
- B4-3.3 `SOMA: CADA BLOCO = CIMA + MEIO` [ensina]
- B4-3.4 `x₁ VAI DE −3 A 6 cm; x₂, DE −6 A 3 cm` [mecânica]

**Palco:** B4-3.p1 ("as três bancadas ao mesmo tempo") as três começam juntas.

**Fala:**
[thoughtful] **Agora olha as três bancadas ao mesmo tempo.** **Em cima, só o modo em fase, com quatro centímetros, no ritmo lento.** **No meio, só o modo em oposição, com dois centímetros, no ritmo dobrado.** **E embaixo, a bancada de verdade: cada bloco está exatamente na soma das posições dos dois de cima.** Acompanha o primeiro bloco: quando os dois modos empurram para o mesmo lado, ele vai longe; quando um empurra e o outro puxa, ele mal sai do lugar.
[thoughtful] **Por isso o primeiro bloco vai até seis centímetros de um lado e só três do outro, e o segundo faz o contrário.** O vaivém torto não tem bagunça nenhuma: são dois MHS tocando juntos.

---

### B4-4 · a bagunça no plano: soma de duas setas
**Tela:** limpa à esquerda. Plano de configuração com centro **(−4, −1)** e **1 u = 3 cm** (marcas em ±3 e ±6 cm): eixo `x₁` de x = −6,3 a −1,7, eixo `x₂` de y = −3,3 a 1,3; diagonais tracejadas GEO. No B4-4.p1 o ponto branco percorre a trajetória pela fórmula (4 cos 4t + 2 cos 8t, 4 cos 4t − 2 cos 8t), deixando o rastro laranja cheio fino que vira o **arco de parábola**; duas setas vivas: `q₁ (1, 1)` laranja cheio do centro até (q₁, q₁) e `q₂ (1, −1)` laranja cheio tracejado de (q₁, q₁) até o ponto. O ponto vai e volta sempre sobre o mesmo arco (vértice em q₁ = 0, q₂ = −2 cm, isto é, (x₁, x₂) = (−2, 2) cm; pontas em (6, 2) e (−2, −6) cm).
**Coluna:**
- B4-4.1 `(x₁, x₂) = q₁ (1, 1) + q₂ (1, −1)` [ensina]
- B4-4.2 `q₁ = 4 cos 4t; q₂ = 2 cos 8t` [mecânica]
- B4-4.3 `cos 8t = 2 cos² 4t − 1` [mecânica]
- B4-4.4 `q₂ = 2 (2 cos² 4t − 1) = q₁²/4 − 2: PARÁBOLA` [ensina] (duas sublinhas)

**Palco:** B4-4.p1 ("olha o desenho que a bagunça faz") o ponto e as setas começam.

**Fala:**
[curious] **E no plano dos dois deslocamentos, olha o desenho que a bagunça faz.** **Cada instante é a soma de duas setas: a do modo em fase, ao longo de uma diagonal, e a do modo em oposição, ao longo da outra.** **A primeira vai e volta com quatro centímetros, no ritmo lento; a segunda, com dois, no ritmo dobrado.** **E como o segundo ritmo é o dobro do primeiro, o cosseno do ângulo dobrado se escreve com o cosseno simples ao quadrado,** **e a segunda coordenada vira uma parábola da primeira.** O ponto passeia para lá e para cá sempre em cima do mesmo arco de parábola.
[thoughtful] É a mesma família das figuras de Lissajous: dois movimentos simples em direções diferentes, desenhando juntos. Com outras molas, a razão entre os ritmos muda, e o desenho muda junto.

---

### B4-5 · aplicação: a molécula de dois átomos
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em (−4, 3,05). Duas esferas rosa (círculos r = 0,4 u, borda `#FF7EB6`, rótulo `Ar` branco) com centros em x = −5 e x = −2, y = 1, ligadas por uma mola azul-gelo com `κ: LIGAÇÃO` (y = 1,75); sem paredes e sem piso; etiqueta GEO `FORA DE ESCALA` em (−3,5, 0,2). No B4-5.p1 as duas andam juntas para a direita com velocidade constante (0,4 u/s, por 2,5 s) e voltam ao lugar com FadeOut/FadeIn de 0,4 s (modo em fase = translação); no B4-5.p2 vibram em oposição (amplitude 0,35 u, ritmo de exibição 1 Hz) com o ponto do centro branco parado (x = −3,5) e o tracejado vertical.
**Coluna:**
- B4-5.1 `SEM PAREDES: k = 0` [ensina]
- B4-5.2 `ω₁ = 0: A MOLÉCULA ANDA INTEIRA` [ensina]
- B4-5.3 `ω₂ = √(2κ/m)` [mecânica]
- B4-5.4 `Ar₂: κ ≈ 0,83 N/m, m ≈ 6,6 × 10⁻²⁶ kg` [ensina]
- B4-5.5 `f = ω₂/2π ≈ 8,0 × 10¹¹ Hz` [mecânica]
- B4-5.6 `= √2 × (UM ÁTOMO PRESO)` [ensina]

**Palco:** B4-5.p1 ("olha o que acontece com o modo em fase") translação; B4-5.p2 ("olha agora a vibração") vibração em oposição.

**Fala:**
[thoughtful] Para fechar, uma aplicação de verdade: uma molécula de dois átomos iguais. Para pequenas oscilações, a ligação química funciona como uma mola entre eles. **Só que não tem parede nenhuma: a constante das molas de parede é zero.** **Olha o que acontece com o modo em fase:** **o ritmo dele vira zero. Os dois átomos andam juntos e não voltam mais: é a molécula inteira se deslocando.** **O único ritmo que sobra é o do modo em oposição: a raiz de duas vezes a constante da ligação sobre a massa.**
[thoughtful] **Olha agora a vibração:** o centro fica parado, e os átomos vão e voltam em espelho. **Numa molécula de argônio, a ligação equivale a uma mola de uns zero vírgula oito newton por metro, e cada átomo tem uns seis vírgula seis vezes dez à menos vinte e seis quilos.** **Isso dá uns oito vezes dez à onze vaivéns por segundo, na faixa dos terahertz.** **E é raiz de dois vezes o que sairia se um átomo estivesse preso:** quem esquece que o outro átomo também se mexe erra a conta em quase trinta por cento.

---

### S1 · síntese
**Tela:** a bancada (piso 1) viva no caso 3 (6 e 2 cm), o ponto da média, e os painéis q₁ (−7, −1) e q₂ (−7, −3) traçando. Coluna à direita; a última linha em turquesa, centrada em (3,5, −2,75).
**Coluna:**
- S.1 `q₁ = (x₁ + x₂)/2 · q₂ = (x₁ − x₂)/2` [ensina]
- S.2 `ω₁ = √(k/m) · ω₂ = √((k + 2κ)/m)` [ensina]
- S.3 `QUALQUER MOVIMENTO = MODO 1 + MODO 2` [ensina]
- S.4 `DOIS RITMOS. O RESTO É SOMA.` [ensina]

**Fala:**
[thoughtful] Então, quantos ritmos esse sistema tem? **Dois blocos, duas coordenadas normais: a média das posições e a metade da diferença.** **Cada uma é um MHS sozinho: quatro radianos por segundo no modo em fase, oito no modo em oposição.** **E qualquer movimento, por mais torto que pareça, é a soma desses dois modos, com as amplitudes e as fases que o começo escolher.**
[happy] **Dois ritmos. O resto é soma.** E esse truque vale muito além de dois blocos: todo sistema que faz pequenas oscilações tem os seus modos normais, e por trás de qualquer vibração complicada está uma soma de movimentos simples.

---

### S2 · CTA e prévia do próximo
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): `NO PRÓXIMO VÍDEO` turquesa pequeno em (3,5, 2,6); a bancada (piso 1) com a **mola do meio trocada por uma fraquinha** (traço fino, poucas espiras, rótulo `κ FRACA`), x₁ = 6 cm e x₂ = 0, soltos (EDO com κ = 1,0 N/m); painel x(t) (−7, −2) com **1 u = 1,25 s** (7,5 s em 6 u), x₁ e x₂ traçados por cursor: x₁ some e x₂ cresce até ≈ 6,6 s. Pergunta em duas linhas à direita (centradas em x = 3,5, y = 0,9 e 0,3): `PARA ONDE FOI O MOVIMENTO` / `DO PRIMEIRO BLOCO?`. Resposta nunca escrita nem dita. A prévia nunca se sobrepõe à logo.
**Coluna:**
- S2.1 CTA (tempo 1)
- S2.2 a prévia nasce (bancada + painel) [ensina]
- S2.3 a pergunta [ensina]

**Fala:**
[happy] **Se esse truque da soma e da diferença fez sentido para você, se inscreve no Parallax Lab, ativa o sininho e me conta nos comentários onde mais você acha que tem modo normal escondido.**
[curious] **No próximo vídeo, a gente troca a mola do meio por uma bem fraquinha e puxa só o primeiro bloco: ele vai perdendo o balanço, e o segundo, que estava parado, começa a balançar cada vez mais.** **Para onde foi o movimento do primeiro bloco? E por que, depois, ele volta?**
[happy] Até a próxima!

---

## (c) Matemática linha a linha

**Montagem.** Parede – k – m – κ – m – k – parede, horizontal, sem atrito; x₁, x₂ medidos a partir do equilíbrio de cada bloco; no equilíbrio as três molas têm o comprimento natural (Moysés Fig. 4.16, com d = comprimento natural). Deformações: mola da esquerda +x₁ (esticada se x₁ > 0); mola do meio **x₂ − x₁** (esticada se x₂ > x₁); mola da direita **−x₂** (comprimida se x₂ > 0). Energia potencial U = ½k x₁² + ½κ(x₂ − x₁)² + ½k x₂² [verificação 1].

**B1 · equações.**
1. Bloco 1: F_esq = −k x₁ (puxa de volta); F_meio = +κ(x₂ − x₁) (mola do meio esticada puxa para o bloco 2) ⇒ **m ẍ₁ = −k x₁ + κ(x₂ − x₁)** [1].
2. Bloco 2: F_meio = −κ(x₂ − x₁) (3ª lei: mesma mola, sentido oposto); F_dir = −k x₂ (mola da direita comprimida de x₂ empurra de volta) ⇒ **m ẍ₂ = −k x₂ − κ(x₂ − x₁)** [1b, 1c].
3. Instante congelado do B1-2/B1-3 (x₁ = 3 cm, x₂ = 6 cm): F_esq = −0,24 N, F_meio no 1 = +0,36 N (resultante +0,12 N, para fora do equilíbrio); no 2: −0,36 N e −0,48 N (resultante −0,84 N). Desenho: 1 u = 0,3 N.
4. Segurando o 2 (x₂ ≡ 0): m ẍ₁ = −(k + κ) x₁ ⇒ ω = √((k + κ)/m) = √(20/0,50) = √40 ≈ 6,32 rad/s [1d, 1e]. Não é ritmo do sistema (não coincide com 4 nem com 8).
5. Duas equações de 2ª ordem ⇒ 4 constantes ↔ x₁₀, x₂₀, v₁₀, v₂₀ [4b].

**B2 · desacoplamento.**
6. Soma: m(ẍ₁ + ẍ₂) = −k x₁ + κ(x₂ − x₁) − k x₂ − κ(x₂ − x₁) = **−k(x₁ + x₂)** (os κ se cancelam) [2].
7. Diferença: m(ẍ₁ − ẍ₂) = −k x₁ + κ(x₂ − x₁) + k x₂ + κ(x₂ − x₁) = −k(x₁ − x₂) + 2κ(x₂ − x₁); com 2κ(x₂ − x₁) = −2κ(x₁ − x₂) [2c]: **m(ẍ₁ − ẍ₂) = −(k + 2κ)(x₁ − x₂)** [2b].
8. q₁ = (x₁ + x₂)/2, q₂ = (x₁ − x₂)/2 ⇒ x₁ = q₁ + q₂, x₂ = q₁ − q₂ [2d]. Dividindo 6 e 7 por 2: **m q̈₁ = −k q₁**, **m q̈₂ = −(k + 2κ) q₂** [2e, 2f].
9. ω₁ = √(k/m) = √(8,0/0,50) = √16 = **4 rad/s**, T₁ = 2π/4 = π/2 ≈ **1,571 s** [2g, 2j]; ω₂ = √((k + 2κ)/m) = √(32/0,50) = √64 = **8 rad/s**, T₂ = π/4 ≈ **0,785 s** [2h, 2j]; ω₂ = 2ω₁ ⇔ κ = 1,5 k [2i]. Unidades: √((N/m)/kg) = 1/s [2k].
10. Conferência independente (Feynman §49-4, não vai para a tela): ensaio x₁ = A e^{iωt}, x₂ = B e^{iωt} ⇒ (k + κ − mω²)² = κ² ⇒ ω² = k/m ou (k + 2κ)/m, com B = ±A [2l].

**B3 · modos.**
11. Modo 1 (q₂ ≡ 0): x₁ = x₂ = A₁ cos(ω₁t + φ₁) resolve as duas equações; x₂ − x₁ ≡ 0 (mola do meio sem força) [3, 3b]. Condições: x₁₀ = x₂₀ e v₁₀ = v₂₀ (Moysés 4.6.16).
12. Modo 2 (q₁ ≡ 0): x₁ = −x₂ = A₂ cos(ω₂t + φ₂) resolve [3c]; o meio da mola do meio, (x₁ + x₂)/2, fica parado [3e]; meia mola tem constante 2κ (mesma força, metade do alongamento) [3f]; força no bloco 1 = −k x₁ − 2κ x₁ = −(k + 2κ)x₁ [3d]. Condições: x₁₀ = −x₂₀ e v₁₀ = −v₂₀ (4.6.17).
13. Uma frequência qualquer não serve (ex.: 6 rad/s em fase não resolve) [3g]; proporção fixa x₂/x₁ = +1 e −1 [3h].
14. ω₂² = ω₁² + 2κ/m ⇒ ω₂ > ω₁ sempre [3k]; κ → 0: ω₂ → ω₁ [3i]; κ → ∞: ω₂ → ∞ e ω₁ inalterado (barra 2m com 2k: √(2k/2m) = √(k/m)) [3j].
15. Painel ω × κ: ω₂(κ) = √((8 + 2κ)/0,5): ω₂(0) = 4, ω₂(12) = 8, ω₂(24) = √112 ≈ 10,58 rad/s.

**B4 · movimento geral.**
16. x₁ = A₁ cos(ω₁t + φ₁) + A₂ cos(ω₂t + φ₂), x₂ = A₁ cos(ω₁t + φ₁) − A₂ cos(ω₂t + φ₂) resolve para quaisquer constantes [4]; as 4 constantes são únicas para quaisquer x₁₀, x₂₀, v₁₀, v₂₀ [4b], com q₁(0) = (x₁₀ + x₂₀)/2 e q₂(0) = (x₁₀ − x₂₀)/2 [4c]; do repouso, fases zero [4d].
17. Gancho, tempo 3: q₁(0) = (6 + 2)/2 = 4 cm, q₂(0) = (6 − 2)/2 = 2 cm [4e] ⇒ **x₁ = 4 cos 4t + 2 cos 8t, x₂ = 4 cos 4t − 2 cos 8t** (cm, s) [4f, 4g].
18. Faixas: com c = cos 4t, x₁ = 4c² + 4c − 2 ∈ [−3, 6] (mínimo em c = −½) e x₂ = −4c² + 4c + 2 ∈ [−6, 3] (máximo em c = ½) [4h]; período π/2 s [4i].
19. Plano de configuração: (x₁, x₂) = q₁(1, 1) + q₂(1, −1); com q₁ = 4 cos 4t e q₂ = 2 cos 8t = 2(2cos² 4t − 1) = q₁²/4 − 2: arco de parábola com q₁ ∈ [−4, 4] [4j]. Pontas: q₁ = ±4 ⇒ q₂ = 2 ⇒ (x₁, x₂) = (6, 2) e (−2, −6); vértice q₁ = 0 ⇒ q₂ = −2 ⇒ (−2, 2).
20. Conferência numérica: EDO acoplada integrada (RK45, tol 10⁻¹¹) para os três tempos do gancho coincide com as fórmulas (erro < 4 × 10⁻¹⁰ cm) [4k]. Geometria: com 6 cm, a mola do meio vai a 1,2 u no mínimo e as de parede a 1,1 u [4l].

**Aplicação e prévia.**
21. Sem paredes (k = 0): ω₁ = 0 (translação), ω₂ = √(2κ/m) [5]. Ar₂ (Sears Ex. 13.7): κ = 72U₀/R₀² = 0,829 N/m, m = 39,948 u = 6,63 × 10⁻²⁶ kg; ω₂ = √(2·0,829/6,63 × 10⁻²⁶) ≈ 5,0 × 10¹² rad/s; f = ω₂/2π ≈ 7,96 × 10¹¹ Hz = √2 × 5,63 × 10¹¹ Hz [5b–5d]. "Erra em quase 30 %": 5,63/7,96 = 0,707.
22. Prévia (κ = 1,0 N/m): ω₂ = √20 ≈ 4,47 rad/s; com x₁ = 6, x₂ = 0 do repouso, em t = π/(ω₂ − ω₁) ≈ 6,65 s o bloco 1 está quase parado e o 2 com ≈ 6 cm [6, 6b]. Nada disso é dito; só mostrado.

---

## (d) Cobertura dos livros, seção a seção

| Livro · seção | Conteúdo | Entra? | Onde / por quê |
|---|---|---|---|
| Moysés §4.6, p. 88 (Fig. 4.12–4.13, 4.6.1–4.6.2) | pêndulos acoplados, deformação x₂ − x₁, forças −mω₀²x e ±k(x₂ − x₁) | **Entra** com a montagem longitudinal | B1-2, B1-3 (forças), com a bancada do módulo no lugar dos pêndulos (o próprio Moysés diz na p. 92 que é "um sistema muito semelhante"). Os pêndulos ficam para o EP. 11 |
| Moysés p. 89 (4.6.3)–(4.6.6) | K = k/m, sistema acoplado, "2 graus de liberdade… 4 constantes", soma e diferença | **Entra** | B1-1.3, B1-4, B2-1, B2-2 (conta inteira na tela) |
| Moysés p. 89 (4.6.7)–(4.6.13) | coordenadas normais com o ½, equações desacopladas, ω₂ = √(ω₀² + 2K), soluções, volta a x₁ e x₂ | **Entra** | B2-3, B2-4, B4-1 |
| Moysés p. 90 *Interpretação física* | q₁ = centro de massa, 2q₂ = deslocamento relativo, "o sistema se desacopla", modos (4.6.14)–(4.6.15), definição de modo normal, Fig. 4.14, simétrico "como se ela não existisse", antissimétrico "soma-se", superposição | **Entra** | B2-3 (centro de massa), B3-1, B3-2, B3-3 (definição com figura), B4-1. "Simétrico/antissimétrico" vira "em fase/em oposição" na fala (os dois nomes aparecem uma vez) |
| Moysés p. 90 *Ajuste das condições iniciais* (4.6.16)–(4.6.17) | condições para cada modo | **Entra** | B3-1.5, B3-2.6 |
| Moysés p. 90–92 (4.6.18)–(4.6.24), Fig. 4.15 | um só deslocado, batimentos em quadratura, acoplamento fraco, troca de energia como ressonância | **Fora** | EP. 11 (combinado com o thread). Aqui só a prévia do CTA, sem conta |
| Moysés p. 92 *Oscilações longitudinais* (Fig. 4.16–4.18, 4.6.25–4.6.26) | a nossa montagem com três molas iguais: ω₂² = 3ω₀² | **Entra** generalizada | B1 a B3 com κ ≠ k; a ficha registra que κ = k dá ω₂ = √3 ω₁ (o Moysés) e que escolhemos κ = 1,5 k (ω₂ = 2ω₁, decisão 3) |
| Moysés p. 92–94 *Oscilações transversais* (4.6.27)–(4.6.33), Fig. 4.19–4.22, "N graus de liberdade, N modos" | tensão T₀, modos transversais, 4 partículas | **Fora** | EP. 12 (cadeia de N massas). Aqui só "dois graus de liberdade, dois modos" (B3-3.5) |
| Moysés Problemas p. 96: P.14, P.15, P.16 | pêndulos com impulso; a nossa montagem k–K–k com impulso no 2; pêndulos forçados | **Fora** | integrador do 2.3 (P.15 é a nossa bancada com v₁₀ ≠ v₂₀: ótimo exercício de fases) |
| Sears Ex. 13.7 *Vibração molecular* (p. 59–60) | Ar₂, k = 72U₀/R₀², f = 5,63 × 10¹¹ Hz com átomo fixo, correção m → m/2 e fator √2 | **Entra** | B4-5 (aplicação): o modo em oposição com k = 0 explica o fator √2 do Sears sem "massa reduzida" |
| Sears §15.8 e §16.4 | modos normais da corda e dos tubos | **Fora** | EP. 12 e módulo 2.5 |
| Feynman §48-7 (p. 48-10, 48-11) | dois pêndulos com mola fraca, os dois movimentos "perfeitos", mola "não está fazendo nada" / "mais rijo", superposição | Consulta | B3-1 e B3-2 (intuição da mola parada e do sistema mais duro), B4-1. A troca de energia fica no EP. 11 |
| Feynman §49-4 (p. 49-5 a 49-7) | "dois graus de liberdade… somente dois modos", ensaio A e B, forma do modo A = ±B | Consulta | B3-3 (proporção fixa); o ensaio fica na verificação [2l] e no EP. 12 (com a matriz) |
| Feynman §49-5 (p. 49-7, 49-8) | "qualquer sistema linear vibrante é equivalente a um conjunto de osciladores harmônicos independentes" | Consulta | S1 (última frase da fala) |

---

## (e) Divisão com os vizinhos (o que este vídeo NÃO trata)

| Vídeo | Trata | Aqui |
|---|---|---|
| **2.3-T2** batimento como troca de energia (yt_0083 · EP. 11) | x₁ = a, x₂ = 0; produto cos·cos; energia passando de um bloco para o outro; acoplamento fraco; período da troca; pêndulos acoplados (com "a gravidade no lugar da mola da parede"); Wilberforce em Three.js | Só a prévia do CTA, com a **mesma bancada** e κ = 1,0 N/m, x₁ = 6 cm, x₂ = 0 (o EP. 11 abre com esse puxão). Nenhuma palavra sobre energia, batimento ou produto de cossenos. O gancho daqui usa x₁ = 6, x₂ = 2 (soma de modos com 4 e 2 cm), que não é o caso "só um puxado" |
| **2.3-T3** cadeia de N massas e a corda (yt_0084 · EP. 12) | M ẍ = −K x, det(K − ω²M) = 0, "modo normal = autovetor", cadeia, ω(k) = 2ω₀|sen(ka/2)|, limite contínuo, f_n = n v/2L | Nada de matriz, determinante ou "autovetor". Os modos saem pela soma/diferença. O plano de configuração mostra as duas diagonais (1, 1) e (1, −1) como "direções" (o EP. 12 pode chamá-las de autovetores). "N graus, N modos" fica para lá |
| **2.3-E1** integrador | exercícios | Moysés P.14 e P.15 (impulso, fases), κ = k (ω₂ = √3 ω₁), molécula de CO₂ como desafio |
| 2.1 (MHS), 2.2 | MHS, energia, superposição, amortecimento, forçado | Usados como dados: ω = √(k/m), período independente da amplitude, superposição de MHS. Sem atrito aqui (as acopladas amortecidas não entram) |

---

## (f) Duração e decisões

**Duração.** Contagem por `fonte/conta_fala.py` sobre a fala deste arquivo (sem as tags), em `fonte/contagem_v1.txt`. **Total: 3.095 palavras ≈ 17:11 de fala** a 3 palavras/s (a cadência medida com a voz atual); o render costuma sair ~1 min maior, ~18 min. **118 gatilhos** na fala (coluna + palco), todos batendo âncora a âncora com a coluna e o palco, e todos os intervalos entre 5 e 49 palavras (≤ 17 s), conferidos pelo script. Versão completa, sem corte de âncora; 22 âncoras, uma ideia só.

**Decisões que dependem de você:**
1. **Número e EP:** yt_0082 · FÍSICA II · EP. 10 (segue a tabela de numeração; os threads irmãos usam yt_0083 · EP. 11 e yt_0084 · EP. 12). Confirmar.
2. **Sem Three.js:** osciladores em linha são 2D por natureza (padrão §5), e o 3D da série no 2.3 é o Wilberforce do EP. 11. O "objeto novo" daqui é o **plano de configuração** em 2D no Manim (B3-3 e B4-4). `solido_3d: nenhum do arsenal Blender; 3d_threejs: nenhuma`. Recomendo assim.
3. **Acoplamento forte, κ = 1,5 k (ω₂ = 2ω₁ exato):** dá contas redondas (√16 e √64), o "ritmo dobra" visível no gancho, o arco de parábola no plano e evita que o caso geral pareça batimento (assunto do EP. 11, que usa a mesma bancada com κ = 1,0 N/m). Alternativa: as três molas iguais do Moysés (ω₂ = √3 ω₁ = 6,93 rad/s), mais fiel ao livro e com movimento geral que nunca repete. Recomendo κ = 1,5 k e a variante do Moysés como exercício do integrador.
4. **Amplitude de 6 cm** (não 10 cm como nos episódios anteriores): na escala de 12 cm por unidade, 10 cm em oposição esmagava a mola do meio. Recomendo 6 cm.
5. **Coordenadas normais com o meio (convenção do Moysés):** q₁ é o centro de massa, o que dá o "ponto laranja" visível no palco. Sem o meio, a volta x₁ = (q₁ + q₂)/2 fica mais feia. Combinado com o thread do EP. 11.
6. **"Segurando o bloco 2" (B1-4):** mostra por que não dá para estudar um bloco sozinho (√40 ≈ 6,3 rad/s, que não é ritmo do sistema). Custa ~40 s. Recomendo manter.
7. **Plano de configuração e parábola (B3-3, B4-4):** a definição de modo com figura própria (regra do canal) e a bagunça vista como soma de duas setas. A parábola só existe porque ω₂ = 2ω₁ (decisão 3). Recomendo manter.
8. **Molécula de argônio (B4-5):** aplicação do Sears que fecha com o fator √2 do próprio livro. Recomendo manter.
9. **CTA com prévia do EP. 11** ("No próximo vídeo": bancada com mola do meio fraca, x₁ = 6, x₂ = 0), sem responder. Pode, porque a série é publicada em ordem de EP.
