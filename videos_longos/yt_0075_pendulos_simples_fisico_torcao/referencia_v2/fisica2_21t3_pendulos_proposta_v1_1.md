# Proposta v1.1 · Física II 2.1-T3 · Pêndulos: simples, físico e de torção
**yt_0075 · FÍSICA II · EP. 03** (numeração combinada com a thread do 2.1-T2, que é yt_0074 · EP. 02; confirmar com o Kaio) · Atlas F2-2.1-T3 · teoria · 15–20 min · 2026-11-29

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 01 (`pautas/fisica2_21t1/..._proposta_v1_2.md`), **sem** a abertura de estreia: aqui é gancho curto de episódio + bem-vindos + retomada de 1 frase + ponte do ensino médio. Fundo 43 "fio de luz" parado, retícula de 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, aparato à esquerda e conta à direita, paleta da §2.

Base (conferida nos PDFs de `docs\livros` em 2026-11-29, ver §10):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 3, §3.3 Exemplos e aplicações (p. 47–56):** (a) pêndulo de torção, (b) pêndulo simples (com a discussão para grandes amplitudes, a integral do período e a correção θ₀²/16), (c) pêndulo físico (comprimento equivalente, centro de oscilação, reciprocidade, pêndulo de Kater), (d) líquido no tubo em U. A (e) (duas partículas, massa reduzida) fica para o T4.
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13:** §13.4 (só o "MHS angular", roda de balanço), §13.5 O pêndulo simples (Ex. 13.8, série 13.35), §13.6 O pêndulo físico (Ex. 13.9 barra, Ex. 13.10 caminhada do T. rex).

Pacote:
- este arquivo: decisões, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação, cobertura dos dois livros e pontos para o Kaio;
- `verificacao/verifica_21t3.py` + `saida.txt`: sympy + scipy (integral elíptica e EDO completa integrada numericamente), **58/58 OK**.

Fase: proposta v1.1 + quadros-alvo v1 (`quadros_alvo_v1/`, gerador `qa23.py`) + HANDOFF v1 do preview (`fisica2_21t3_handoff_v1.md`). Sem voz.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia única | **"Todo pêndulo é um oscilador harmônico disfarçado: muda só quem faz o papel da mola e quem faz o papel da massa, e o disfarce só cai quando o ângulo é pequeno."** Tudo sai de `ω² = (restauração por unidade de desvio) / (inércia)` |
| Divisão com o 2.1-T2 (combinada por mensagem em 2026-11-29) | T2 = energia do massa–mola, fase, MCU, Lissajous, harmonógrafo e pêndulo cônico **sem** L nem g; "pequenas oscilações" no T2 só como ideia geral (Hooke vale em deformação pequena). **T3 (este) tem o pêndulo inteiro**: sen θ ≈ θ, período, correção de amplitude, energia do pêndulo para o período exato, físico, centro de oscilação, torção e tubo em U. **T4** fica com o mínimo geral de U(x), a parábola de qualquer vale, as vibrações moleculares e a massa reduzida |
| Gancho de entrada | Paga a pergunta que o CTA do T2 deixa: **`COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?`**. Mostrado como pergunta na tela (sem "no vídeo anterior"), respondido com dois pêndulos iguais soltos de 10° e de 70°: começam juntos e, depois de umas cinco idas e voltas, estão em oposição. E uma terceira cena: bola de aço × bola de madeira, mesmo fio, mesmo ângulo pequeno: juntas para sempre. **Resposta do vídeo: "quase"** (sim para ângulo pequeno; não para ângulo grande; a massa nunca importa) |
| Ponte ensino médio → superior | **Passo 1 (R1):** cartão com `T = 2π √(L/g)`, `NÃO DEPENDE DA MASSA`, `NÃO DEPENDE DA AMPLITUDE`. **Passo 2:** ✓ turquesa na massa (B1-3) e na fórmula (B2-2). **Passo 3:** a terceira linha do cartão ganha um **"só para ângulo pequeno"** (B3-1) com o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`; o selo volta no B3-2 (período exato), B4-3 (centro de oscilação) e B5-1 (torção) |
| Energia | Usada só onde o Moysés usa: a conservação de energia do pêndulo dá a velocidade angular e a integral do período (B3-2). Energia já é conhecida pelo público do EP. 02, mas a fala não cita o vídeo; diz "a conservação da energia". O potencial U(θ) comparado com a parábola fica para o T4 (é o tema dele); aqui o argumento visual de por que o período cresce é o da **força** (sen θ abaixo da reta θ, figura do Sears) |
| Conta exata do período | Mostrada inteira até onde é elementar: energia → dθ/dt → dt = dθ/(dθ/dt) → integral → caso pequeno com `cos θ − cos θ₀ ≈ ½(θ₀² − θ²)` e o arco-seno dando π → volta `2π√(L/g)`. Para ângulo grande, a tela escreve a integral e o selo `INTEGRAL ELÍPTICA: SEM PRIMITIVA ELEMENTAR`; a série `1 + θ₀²/16 + 11θ₀⁴/3072 + …` entra como resultado da expansão, conferida contra a EDO completa resolvida no computador (curva T/T₀ × θ₀ desenhada a partir dos pontos numéricos). É o único degrau "dado", e a fala diz isso com honestidade |
| Hipóteses | fio inextensível e sem massa; corpo pontual (simples) ou rígido (físico); pivô sem atrito; sem resistência do ar; g = 9,8 m/s² uniforme; θ medido da vertical, positivo com a bolinha à direita (anti-horário); torção no regime elástico do fio; líquido ideal no tubo em U sem atrito nas paredes |
| Notação e cores (padrão §2) | θ, θ₀ âmbar `#FFC24D` (ângulo); arco s, z do tubo laranja `#D2823A` (deslocamento); ω, T, f e também dθ/dt violeta `#9C8CFF` (ritmo e velocidade); g verde `#3FE08B`; m, M, I, I_cm rosa `#FF7EB6`; L, d, d_C, l_eq, R, l do tubo, S (seção) cinza GEO; passada Δx laranja `#B8C4DA`; peso, tração F_T e torque τ azul `#5AA2FF` (τ entra na família da força: "força que gira"); κ azul-gelo `#9CC7FF` (como o k da mola: é a "mola de torção"); U magenta `#EA63FF`, E branco; números, operadores, t, d, ∫, π brancos. **Tração = F_T** (T é só período, regra da série); na fala "a tração no fio" |
| ω × velocidade angular | Cuidado explícito (Sears Q13.18): **ω é a frequência angular do vaivém, constante; dθ/dt é a velocidade angular do fio, que muda o tempo todo.** Uma linha de tela e uma frase no B2-2 |
| Aparatos | **Pêndulo simples** (B1–B3): pivô em (−3,5; 2,6), fio aço fino, L = 3,0 u na tela, bolinha de raio 0,22 u com borda rosa; linha vertical tracejada branca pelo pivô; arco θ âmbar de raio 0,9 u; arco s laranja sobre a trajetória (circunferência tracejada cinza apagada de raio 3 u, só o trecho de ±75°). **Pêndulo físico** (B4): régua aço 3,0 u × 0,18 u, pivô na ponta em (−3,5; 2,6), CM marcado com ⊕ branco, d cinza. **Torção** (B5-1, B5-2): Three.js. **Tubo em U** (B5-3): 2D no Manim |
| Layout | Coluna da conta alinhada à esquerda em x = +0,6 u, linhas até x ≤ +7,6 u, y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u). Mais de 8 linhas: as de cima sobem e somem (ficam as últimas 3). Gráficos embaixo do aparato quando houver, sobre a retícula |
| Cabeçalho | Linha 1 (pequena, apagada): `OSCILAÇÕES E ONDAS · PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO`; linha 2 (branca): título da cena. Watermark à direita. Série pública: `FÍSICA II · EP. 03 · PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO`. Sem número de módulo na tela |
| 3D | **Uma cena Three.js (a do padrão):** pêndulo de torção, disco pendurado num fio vertical girando em torno do fio, câmera em três-quartos de cima, com uma faixa pintada no fio que mostra a torção. O resto é 2D (pêndulo simples e físico oscilam num plano; tubo em U é corte) |
| `solido_3d:` | `nenhum do arsenal Blender; geometria de pendulo_simples usada só como referência de estilo para o pêndulo de torção portado para Three.js` |
| Gancho do próximo | S2: três coisas balançando lado a lado (o pêndulo, a água no tubo em U, uma bolinha no fundo de uma tigela torta): todas viram MHS quando o desvio é pequeno. Pergunta `POR QUE O FUNDO DE TODO VALE VIRA MOLA?` e cartão `PRÓXIMO VÍDEO: PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO`. Resposta não dita; paga no 2.1-T4 |

## 2. Questão e solução verificada

**Questão.** Um pêndulo não tem mola: quem puxa de volta é a gravidade. Ele faz movimento harmônico simples? Qual é o período, quando a fórmula do ensino médio vale, e o que muda quando o corpo é rígido (pêndulo físico) ou quando quem puxa de volta é um fio torcido (pêndulo de torção)?

**Solução.**

1. **Forças no pêndulo simples.** Peso `mg` e tração `F_T` no fio. A tração aponta ao longo do fio, perpendicular à trajetória circular: não tem componente tangencial (sympy: velocidade ⟂ direção do fio). ✔ Componente tangencial do peso: `F_tan = −mg sen θ` (sinal: puxa para θ = 0). ✔
2. **Newton na tangente.** Arco `s = Lθ` ⇒ `a_tan = L d²θ/dt²`. `m L d²θ/dt² = −mg sen θ` ⇒ **`d²θ/dt² = −(g/L) sen θ`**. A massa cancela: a mesma m é inércia (lado esquerdo) e peso (lado direito). ✔
3. **Radial (tração).** Aceleração centrípeta `L (dθ/dt)²` para o pivô: `F_T − mg cos θ = m L (dθ/dt)²`. No ponto mais baixo, `F_T = mg + m v²/L > mg`; solto de θ₀: `F_T = mg(3 − 2 cos θ₀)`. ✔ (só qualitativo na fala)
4. **Não é MHS.** `sen θ = θ − θ³/6 + θ⁵/120 − …` ✔. Erro relativo `(θ − sen θ)/sen θ`: 5° → 0,13 %; 10° → 0,51 %; 15° → 1,15 %; 20° → 2,06 %; 30° → 4,72 %; 45° → 11,07 %. ✔ (0,1 rad: sen = 0,0998, 0,2 %.) ✔
5. **Pequenos ângulos.** `sen θ ≈ θ` (θ em radianos) ⇒ `d²θ/dt² = −(g/L) θ`: é a equação do MHS com `ω² = g/L`. `θ = θ₀ cos(ωt + φ)` resolve. ✔ `T = 2π/ω = 2π√(L/g)`; `[√(L/g)] = √(m/(m/s²)) = s`. ✔ Leitura de mola: `F_tan = −mgθ = −(mg/L) s` ⇒ "k" = `mg/L`, e `ω² = (mg/L)/m = g/L`. ✔
6. **Números.** L = 1,000 m, g = 9,80 m/s²: `T = 2π√(1,000/9,80) = 2π·0,3194 = 2,007 s`, `f = 0,498 Hz`; cada ida (meio período) ≈ 1,00 s. ✔ 4L ⇒ 2T. ✔ Na Lua (g = 1,62 m/s²) o mesmo pêndulo: 4,94 s. ✔
7. **Amplitude grande (força).** Para θ > 0, `sen θ < θ`: a força restauradora real é **menor** que a do MHS de mesmo ω₀, então a volta é mais lenta e o período cresce com θ₀. ✔ (o argumento do Moysés, Fig. 3.12, em versão força, Fig. 13.22 do Sears)
8. **Período exato (energia).** `E = ½ m L² (dθ/dt)² + m g L (1 − cos θ)`, e nos extremos `E = mgL(1 − cos θ₀)` ⇒ `dθ/dt = ±√((2g/L)(cos θ − cos θ₀))`. ✔ De −θ₀ a θ₀ leva meio período: `T/2 = √(L/2g) ∫_{−θ₀}^{θ₀} dθ / √(cos θ − cos θ₀)`. ✔ (conferido por quadratura em 10° e 70° contra a integral elíptica, erro < 10⁻⁵)
   - Pequeno: `cos θ − cos θ₀ ≈ ½(θ₀² − θ²)` ✔ ⇒ `T/2 = √(L/2g)·√2 ∫ dθ/√(θ₀² − θ²) = √(L/g)·[arcsen(θ/θ₀)]_{−θ₀}^{θ₀} = √(L/g)·(π/2 − (−π/2)) = π√(L/g)` ⇒ `T = 2π√(L/g)`. ✔
   - Grande: a integral é elíptica (sem primitiva elementar). `T/T₀ = 2K(sen(θ₀/2))/π`. Série: `T = T₀[1 + ¼ sen²(θ₀/2) + (9/64) sen⁴(θ₀/2) + …] = T₀[1 + θ₀²/16 + 11θ₀⁴/3072 + …]`. ✔ (sympy)
   - Tabela T/T₀ (exata): 5° 1,0005; 10° 1,0019; 15° 1,0043; 30° 1,0174; 45° 1,0400; 60° 1,0732; 70° 1,1021; 90° 1,1803. ✔ 1 % de correção em θ₀ ≈ 0,40 rad ≈ 23°. ✔ A EDO completa integrada numericamente dá os mesmos valores (10° e 70°, erro < 10⁻⁶). ✔
9. **Gancho.** 70° × 10°: razão dos períodos 1,100 ⇒ oposição de fase quando o de 10° abriu meia volta: `N₇₀ (1,100 − 1) = 0,5 ⇒ N₇₀ = 5,0` oscilações do de 70° (= 5,5 do de 10°; com T₀ = 2,0 s, t ≈ 11,0 s). ✔
10. **Pêndulo físico.** Torque do peso no pivô O, com o CM a d: `τ = −mgd sen θ`; `I d²θ/dt² = −mgd sen θ` ✔; pequeno: `ω² = mgd/I`, **`T = 2π√(I/(mgd))`** ✔. Caso simples: `I = mL², d = L` ⇒ `2π√(L/g)` ✔.
11. **Régua de 1,00 m pela ponta.** Steiner: `I = mL²/12 + m(L/2)² = mL²/3` ✔, `d = L/2` ⇒ `T = 2π√((mL²/3)/(mgL/2)) = 2π√(2L/3g) = 1,64 s` ✔ (pêndulo simples de 1 m: 2,007 s; razão √(2/3) = 0,816) ✔.
12. **Comprimento equivalente e centro de oscilação.** `l_eq = I/(md)` (o pêndulo físico tem o mesmo período que um simples de comprimento l_eq) ✔. Régua: `l_eq = 2L/3 = 0,667 m` ✔. Centro de oscilação C na reta pivô–CM, a l_eq do pivô. Reciprocidade: pendurada em C, `d_C = l_eq − d = 1/6 m`, `I_C = I_cm + M d_C² = M(1/12 + 1/36) = M/9`, `l_eq,C = (1/9)/(1/6) = 2/3 m` ✔: mesmo período. Raio de giração: `k² = l_eq·d = 1/3` ✔.
13. **Caminhada (Sears, Ex. 13.10).** Perna como barra pela ponta: `T = 2π√(2L/3g)`. T. rex, L = 3,1 m: `T = 2π√(6,2/29,4) = 2,9 s`; passada Δx = 4,0 m por período ⇒ `v = 4,0/2,9 = 1,4 m/s ≈ 5,0 km/h`. ✔ Ritmo ∝ 1/√L (pernas curtas, passinhos rápidos). Limite do modelo: perna afunilada (CM mais alto, I menor) dá período menor.
14. **Pêndulo de torção.** Fio torcido de θ devolve `τ = −κθ` (Hooke da torção; κ depende de comprimento, diâmetro e material do fio; linear dentro do regime elástico, sem seno nenhum) ✔. `I d²θ/dt² = −κθ` ⇒ `ω = √(κ/I)`, `T = 2π√(I/κ)` ✔; `[√(I/κ)] = √(kg·m²/(N·m)) = s` ✔.
15. **Números da torção.** Disco de 2,0 kg, R = 0,10 m: `I = ½MR² = 0,010 kg·m²` ✔. Período medido 2,0 s ⇒ `κ = 4π² I / T² = 4π²·0,010/4,0 = 0,0987 N·m/rad` ✔. Corpo desconhecido no mesmo fio com T = 3,0 s: `I₂ = I₁ (T₂/T₁)² = 0,010·2,25 = 0,0225 kg·m²` ✔.
16. **Tubo em U.** Coluna de comprimento total l, seção S, densidade ρ. Desce z de um lado, sobe z do outro: desnível 2z, peso da sobra `ρ S (2z) g` puxa de volta: `ρ S l d²z/dt² = −2ρ S g z` ⇒ `ω² = 2g/l` ✔ (mesmo que um pêndulo de comprimento l/2). l = 0,50 m ⇒ `T = 2π√(0,25/9,8) = 1,00 s` ✔.
17. **Síntese.** `ω² = restauração / inércia`: mola `k/m`; simples `(mg/L)/m = g/L`; físico `mgd/I`; torção `κ/I`; tubo `(2ρSg)/(ρSl) = 2g/l`. ✔

## 3. O fio do vídeo (22 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho: gravidade no lugar da mola; 10° × 70° descompassam; aço × madeira juntos | 153 | 0:51 |
| A1 | bem-vindos, EP. 03, título, `NESTE VÍDEO`, retomada em 1 frase | 76 | 0:25 |
| R1 | ponte: como você viu no ensino médio (`T = 2π√(L/g)`, sem massa, sem amplitude) | 103 | 0:34 |
| B1-1 | o pêndulo ideal: fio, bolinha, ângulo em radianos, arco s = Lθ | 127 | 0:42 |
| B1-2 | as forças: peso decomposto; a tração não empurra ao longo do caminho | 144 | 0:48 |
| B1-3 | Newton na tangente: `θ'' = −(g/L) sen θ`; a massa cancela (✓) | 208 | 1:09 |
| B1-4 | a outra direção: a tração é maior que o peso lá embaixo | 110 | 0:37 |
| B2-1 | não é MHS: sen θ × θ, a série e a tabela do erro | 173 | 0:58 |
| B2-2 | pequenos ângulos: `ω² = g/L`, `T = 2π√(L/g)` (✓); ω não é dθ/dt | 247 | 1:22 |
| B2-3 | números: 1 m dá 2,007 s; 4× o fio, 2× o período; na Lua | 145 | 0:48 |
| B3-1 | o que o EM não mostra: amplitude grande puxa menos, demora mais | 113 | 0:38 |
| B3-2 | a conta exata: energia → integral → arco-seno → π | 289 | 1:36 |
| B3-3 | a série, a tabela de T/T₀ e o relógio (paga o hook) | 178 | 0:59 |
| B4-1 | pêndulo físico: torque, `T = 2π√(I/mgd)`, o simples como caso | 194 | 1:05 |
| B4-2 | a régua de 1 m: 1,64 s | 192 | 1:04 |
| B4-3 | comprimento equivalente, centro de oscilação e a reciprocidade | 237 | 1:19 |
| B4-4 | a perna é um pêndulo: o passeio do T. rex | 182 | 1:01 |
| B5-1 | pêndulo de torção (Three.js): `τ = −κθ`, `T = 2π√(I/κ)` | 215 | 1:12 |
| B5-2 | números, medir I pelo período, roda de balanço e Cavendish | 195 | 1:05 |
| B5-3 | sem pêndulo nenhum: a água no tubo em U | 158 | 0:53 |
| S1 | síntese: a tabela `ω² = restauração / inércia` | 120 | 0:40 |
| S2 | CTA + gancho do vale | 103 | 0:34 |
| **Total** | | **3.662** | **≈ 20:21** |

(Contagem por script da fala do §5, sem as tags; 3 palavras/s. v1.1: 92 gatilhos, todos os intervalos entre gatilhos em 5–40 palavras, nenhuma letra solta na fala.)

## 4. Definição ↔ figura

| # | Definição ou resultado | Figura própria | Âncora |
|---|---|---|---|
| D1 | pêndulo simples ideal; θ em radianos, `s = Lθ` | pêndulo com arco θ âmbar no pivô e arco s laranja na trajetória; chave cinza L no fio | B1-1 |
| D2 | componente tangencial `−mg sen θ`; tração ⟂ trajetória | peso azul na bolinha, decomposto em `mg cos θ` (ao longo do fio, tracejada) e `mg sen θ` (tangente, cheia); ângulo θ âmbar repetido entre o peso e a direção do fio; tração azul ao longo do fio com um pequeno ⟂ branco entre ela e a tangente | B1-2 |
| D3 | `sen θ ≈ θ` para θ pequeno | gráfico sobre a retícula: reta y = θ (branca) e curva sen θ (âmbar) de −π/2 a π/2; faixa turquesa clara de ±0,26 rad (15°) onde as duas quase coincidem; cursor com a diferença em % | B2-1 |
| D4 | aproximação e período `T = 2π√(L/g)` | θ(t) sobre a retícula, chave violeta de pico a pico | B2-2 |
| D5 | período cresce com a amplitude | força tangencial real × força do MHS: no gráfico D3 as setas verticais da reta e da curva lado a lado em θ = 70°; depois a curva T/T₀ × θ₀ (de 0° a 90°, pontos numéricos brancos sobre a curva violeta) | B3-1, B3-3 |
| D6 | pêndulo físico `T = 2π√(I/mgd)` | corpo rígido irregular (placa aço com furo) e depois a régua; pivô O, CM ⊕, chave d cinza, braço `d sen θ` tracejado | B4-1 |
| D7 | comprimento equivalente e centro de oscilação | régua oscilando ao lado de um pêndulo simples fantasma de comprimento 2L/3 (bolinha em C): os dois em fase o tempo todo; marca C na régua | B4-3 |
| D8 | pêndulo de torção `τ = −κθ` | Three.js: disco pendurado num fio vertical, faixa pintada no fio torcendo; o Manim põe θ âmbar no disco (vista de cima, inserto) e a seta curva τ azul | B5-1 |
| D9 | tubo em U `ω² = 2g/l` | corte do tubo com líquido ciano-acinzentado; níveis ±z laranja; desnível 2z com chave; a "sobra" de 2z hachurada em azul (o peso que puxa de volta) | B5-3 |

## 5. Storyboard âncora por âncora

Formato do EP. 01: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado. Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Fala: θ **"téta"**, ω **"ômega"**; sempre o nome da grandeza ("o comprimento do fio", "a aceleração da gravidade", "o período", "a tração no fio", "o momento de inércia", "a constante de torção"); nunca a letra solta.

---

### H1 · com gravidade no lugar da mola, ainda é MHS?
**Tela (sem fórmula):** pergunta no topo `COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?`. Dois pêndulos iguais lado a lado (pivôs em x = −3,2 e +3,2, y = 2,8; fios de 3,0 u; bolinhas aço com borda rosa), soltos juntos: o da esquerda de 10°, o da direita de 70°. Tempo real com T₀ = 2,0 s. Um metrônomo branco discreto no topo marca o ritmo do de 10°. Nas primeiras idas os dois passam pela vertical quase juntos; a cada passagem o de 70° chega um pouco depois; em t ≈ 10,5 s os dois cruzam a vertical em sentidos opostos e em t ≈ 11,0 s (5 oscilações do de 70° = 5,5 do de 10°) estão em oposição exata, um numa ponta e o outro na outra (câmera lenta 0,5× nesse trecho). A animação integra a equação completa. Corte: dois pêndulos de 10°, bola de aço (cinza escura, maior) e bola de madeira (castanha clara), soltos juntos: seguem juntos até o fim da cena.
**Coluna (centrada embaixo, y = −1,6, uma linha por vez; em y = 2,0 o fio e a bolinha de 70° passam por (0,38; 1,77) e bateriam no texto):**
- H.1 `10° × 70°` (âmbar) [ensina]
- H.2 `DESCOMPASSAM` (branco) [ensina]
- H.3 `AÇO × MADEIRA: JUNTOS` (branco) [ensina]

**Fala:**
[curious] Fica a pergunta: no lugar da mola, coloca a gravidade. Um fio, uma bolinha, e mais nada. Isso ainda é movimento harmônico simples? Vamos testar com dois pêndulos idênticos, mesmo fio, mesma bolinha. **Um eu solto de dez graus, o outro de setenta.**
[thoughtful] No começo parece que tudo bem: eles passam pelo meio quase juntos. Mas repara no da direita, a cada volta ele chega um pouquinho depois. **Uma, duas, três... e na quinta, um está indo enquanto o outro volta.** Descompassaram. Com a mola, puxão grande ou pequeno dava sempre o mesmo ritmo. Aqui, não.
[curious] Agora outro teste: dois pêndulos de ângulo pequeno, só que **um com uma bola de aço e o outro com uma bola de madeira**, bem mais leve. E eles seguem juntinhos, para sempre.
[thoughtful, emphatic] Então a resposta honesta é: quase. O tamanho do balanço importa, o peso da bola não. Hoje a gente vai descobrir exatamente por quê.

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 03` (pequeno, turquesa) sobre `PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO` e `NESTE VÍDEO: QUEM FAZ O PAPEL DA MOLA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: a bancada massa–mola aparece pequena à esquerda oscilando, com `a = −ω² x` (laranja/verde/violeta) ao lado, por 4 s.
**Coluna:** (só os gatilhos de tela)
- A.1 título + `NESTE VÍDEO: QUEM FAZ O PAPEL DA MOLA`
- A.2 retomada: `a = −ω² x`

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje é dia de pêndulo: o simples, o físico e o de torção.**
[thoughtful] Até aqui a nossa bancada foi a mola: **uma força que puxa de volta na proporção do afastamento, aceleração igual a menos ômega ao quadrado vezes a posição, e o resultado é o movimento harmônico simples.** A pergunta de hoje é quem faz o papel da mola quando não tem mola nenhuma, e quem faz o papel da massa.

---

### R1 · como você viu no ensino médio
**Tela:** cartão com selo `ENSINO MÉDIO` (borda cinza GEO) e título `COMO VOCÊ VIU NO ENSINO MÉDIO`; três linhas, uma por gatilho, com as cores das grandezas. No último gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `DE ONDE ISSO VEM? E ATÉ ONDE VALE?`; o cartão encolhe para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1.
**Coluna (dentro do cartão):**
- R.1 `T = 2π √(L/g)` [ensina]
- R.2 `NÃO DEPENDE DA MASSA` [ensina]
- R.3 `NÃO DEPENDE DA AMPLITUDE` [ensina]
- R.4 `DE ONDE ISSO VEM? E ATÉ ONDE VALE?` (selo ENSINO SUPERIOR) [ensina]

**Fala:**
[thoughtful] No ensino médio o pêndulo chega com uma fórmula pronta: **o período é dois pi raiz do comprimento do fio sobre a aceleração da gravidade.**
[thoughtful] E vem com duas frases de prova. **A primeira: o período não depende da massa.** Bola leve ou bola pesada, tanto faz. **A segunda: não depende da amplitude**, solta de longe ou de perto, o tempo é o mesmo.
[curious] A primeira frase é verdade sempre. A segunda, você acabou de ver os dois pêndulos se desencontrarem, só é verdade às vezes. **Então hoje a pergunta tem duas partes: de onde essa fórmula sai, e até onde ela vale.**

---

### B1-1 · o pêndulo ideal
**Tela:** monta o aparato do pêndulo simples: suporte aço curto no topo, pivô, linha vertical tracejada branca, fio, bolinha. Chave cinza `L` ao longo do fio. A bolinha é levada para a direita, θ = 25° (na tela; exagerado para ler): arco θ âmbar no pivô, arco s laranja sobre a trajetória tracejada. Etiquetas pequenas: `FIO SEM MASSA, NÃO ESTICA`, `BOLINHA PONTUAL`, `SEM AR, SEM ATRITO NO PIVÔ`.
**Coluna:**
- B1-1.1 `θ: ÂNGULO COM A VERTICAL (EM RADIANOS)` (2,5) [ensina]
- B1-1.2 `s = L θ` (θ voa do arco, L da chave) (1,75) [ensina]
- B1-1.3 `FIO SEM MASSA; BOLINHA PONTUAL; SEM ATRITO` (1,0) [ensina]

**Fala:**
[thoughtful] Vamos montar o pêndulo mais simples possível. Um fio preso no teto, uma bolinha na ponta. A posição dela fica inteira num número só: **o ângulo téta que o fio faz com a vertical, medido em radiano.** Bolinha para a direita, positivo; para a esquerda, negativo.
[thoughtful] E por que radiano? Porque com ele o caminho percorrido sai de graça: **o arco é o comprimento do fio vezes o ângulo téta.** Esse arco faz o papel da posição do bloco: é a distância andada ao longo da trajetória, desde o ponto mais baixo.
[calm] E as simplificações de sempre: **o fio não tem massa e não estica, a bolinha é um ponto, e não tem ar nem atrito no pivô.** Um pêndulo de relógio real chega muito perto disso.

---

### B1-2 · as forças
**Tela:** na bolinha, peso azul para baixo (`mg`, com m rosa e g verde no rótulo) e tração `F_T` azul ao longo do fio, para o pivô. O peso se decompõe: tracejada ao longo do fio (`mg cos θ`) e cheia ao longo da tangente (`mg sen θ`), com o ângulo θ âmbar repetido entre o peso e o prolongamento do fio. Marquinha ⟂ branca entre F_T e a tangente.
**Coluna:**
- B1-2.1 `F_T PERPENDICULAR À TRAJETÓRIA` (2,5) [ensina]
- B1-2.2 `PESO: mg cos θ (AO LONGO DO FIO)` (1,75) [ensina]
- B1-2.3 `F_tan = −mg sen θ` (voa da componente) (1,0) [ensina]

**Fala:**
[thoughtful] Quem age na bolinha? Só duas forças: o peso, para baixo, e a tração no fio, apontando para o pivô. E aqui tem um detalhe bonito: **a tração está sempre em cima do fio, e o fio é sempre perpendicular ao caminho da bolinha.** Ela segura a bolinha no círculo, mas nunca empurra a bolinha ao longo dele.
[thoughtful] Então quem faz o vaivém é o peso. Decompõe ele em duas partes. **Uma ao longo do fio, o peso vezes o cosseno de téta**, que só briga com a tração.
[thoughtful, emphatic] E a outra ao longo do caminho: **a força tangencial é menos o peso vezes o seno de téta.** O sinal de menos faz o papel da mola: a bolinha está para a direita, a força puxa para a esquerda, e vice-versa. Aí está a nossa força restauradora. Só que repara: ela tem um seno.

---

### B1-3 · Newton na tangente
**Tela:** coluna em foco; a bolinha segue oscilando devagar. No gatilho B1-3.5, o cartão `ENSINO MÉDIO` volta pequeno no canto com `NÃO DEPENDE DA MASSA` e ganha ✓ turquesa.
**Coluna:**
- B1-3.1 `m a_tan = F_tan` (1,75 → topo da nova coluna 2,5) [ensina]
- B1-3.2 `a_tan = d²s/dt² = L d²θ/dt²` (1,75) [mecânica]
- B1-3.3 `m L d²θ/dt² = −m g sen θ` (1,0) [mecânica]
- B1-3.4 `d²θ/dt² = −(g/L) sen θ` (glyph map: os dois m somem juntos, o L atravessa e vai para o denominador) (0,25) [mecânica]
- B1-3.5 ✓ `A MASSA CANCELA` (−0,5) [ensina]

**Fala:**
[thoughtful] Agora é a segunda lei de Newton, só que na direção do caminho: **massa vezes a aceleração tangencial é a força tangencial.**
[thoughtful] E quem é essa aceleração? **A aceleração ao longo do arco é a derivada segunda do arco**, e como o comprimento do fio é fixo, é o comprimento do fio vezes a derivada segunda do ângulo.
[thoughtful] **Coloca as duas coisas na equação:** massa, comprimento do fio, derivada segunda de téta de um lado; menos massa, gravidade, seno de téta do outro.
[thoughtful] **Agora corta a massa dos dois lados e passa o comprimento do fio dividindo:** a derivada segunda de téta é menos a gravidade sobre o comprimento do fio, vezes o seno de téta. Essa é a equação do pêndulo, completa, sem aproximação nenhuma.
[thoughtful, emphatic] E olha o que sumiu. **A massa cancelou.** Do lado esquerdo ela é a inércia, a teimosia de sair do lugar; do lado direito ela é o que a gravidade puxa. Bola pesada é mais difícil de acelerar, mas é puxada mais forte na mesma proporção. É o mesmo motivo de tudo cair junto no vácuo. Newton testou exatamente isso com pêndulos de materiais diferentes, e eles não se desencontravam. É a bola de aço e a de madeira lado a lado.

---

### B1-4 · a outra direção: a tração
**Tela:** a bolinha passa pelo ponto mais baixo em câmera lenta; seta F_T azul cresce e fica maior que o peso; seta verde fina da aceleração centrípeta apontando para o pivô.
**Coluna:**
- B1-4.1 `F_T − mg cos θ = m L (dθ/dt)²` (−1,25) [ensina]
- B1-4.2 `EMBAIXO: F_T > mg` (−2,0) [ensina]

**Fala:**
[thoughtful] E a outra direção, a do fio? Ali a bolinha faz curva, então a resultante aponta para o centro: **a tração menos a parte do peso ao longo do fio é igual à massa vezes a aceleração centrípeta.** Essa equação não decide o movimento, ela só diz quanto o fio precisa aguentar.
[calm] E dá uma surpresa: **no ponto mais baixo, a tração é maior que o peso.** Justo onde a bolinha está mais rápida, o fio puxa mais forte, porque além de segurar o peso ele tem que fazer a curva. Se a corda de um balanço de parque vai sofrer em algum lugar, é lá embaixo, não nas pontas.

---

### B2-1 · não é MHS: o seno e a reta
**Tela:** aparato encolhe para a esquerda alta; embaixo à esquerda, gráfico sobre a retícula: eixo θ de −π/2 a π/2 (1 u = 0,5 rad), eixo vertical idem. Reta y = θ branca, curva sen θ âmbar. Faixa turquesa clara entre −15° e 15°. Um cursor anda de 0 a 45° e mostra a diferença crescendo.
**Coluna:**
- B2-1.1 `sen θ ≠ θ ⇒ NÃO É MHS` (2,5) [ensina]
- B2-1.2 `sen θ = θ − θ³/6 + θ⁵/120 − …` (1,75) [ensina]
- B2-1.3 tabela `5°: 0,13 %   10°: 0,51 %   15°: 1,15 %` (1,0) [mecânica]
- B2-1.4 `30°: 4,7 %   45°: 11 %` (0,25) [mecânica]

**Fala:**
[thoughtful] Compara com a mola. Lá a aceleração era proporcional à posição. Aqui ela é proporcional ao seno da posição, **e o seno não é uma reta. Então, a rigor, o pêndulo não faz movimento harmônico simples.**
[thoughtful] Mas olha o gráfico perto do zero: o seno e a reta praticamente se colam. Isso tem conta por trás, **o seno escrito como uma série: téta, menos téta ao cubo sobre seis, mais téta à quinta sobre cento e vinte**, e assim vai. Quando o ângulo é pequeno, o cubo de um número pequeno é muito menor ainda, e sobra só o primeiro termo.
[thoughtful] Quanto se erra trocando o seno pelo ângulo? **Em cinco graus, um décimo de por cento; em dez, meio por cento; em quinze, pouco mais de um por cento.**
[curious] Só que o erro cresce rápido quando o balanço abre. **Em trinta graus o erro já passa de quatro por cento, e em quarenta e cinco chega a onze.** Guarda essa tabela, porque ela é a resposta dos dois pêndulos lá do começo.

---

### B2-2 · pequenos ângulos: nasce o MHS
**Tela:** gráfico θ(t) sob o aparato (eixo t em y = −2,2, 1 u = T/4), curva âmbar; chave violeta pico a pico. No gatilho B2-2.4, o cartão `ENSINO MÉDIO` volta com `T = 2π√(L/g)` e ganha ✓.
**Coluna:**
- B2-2.1 `θ ≪ 1 ⇒ sen θ ≈ θ` (2,5) [ensina]
- B2-2.2 `d²θ/dt² = −(g/L) θ` (glyph map: sen θ → θ) (1,75) [mecânica]
- B2-2.3 `ω² = g/L ⇒ θ = θ₀ cos(ωt + φ)` (1,0) [ensina]
- B2-2.4 `T = 2π/ω = 2π √(L/g)` (0,25) [mecânica]
- B2-2.5 `[√(L/g)] = √(m/(m/s²)) = s` (−0,5) [mecânica]
- B2-2.6 `"k" = mg/L` (−1,25) [ensina]
- B2-2.7 `ω CONSTANTE ≠ dθ/dt (MUDA O TEMPO TODO)` (−2,0) [ensina]

**Fala:**
[thoughtful] Então a gente assume ângulo pequeno: **téta bem menor que um radiano, e o seno de téta vira o próprio téta.**
[thoughtful] Troca o seno na equação do pêndulo. **A equação fica: a derivada segunda de téta é menos a gravidade sobre o comprimento do fio, vezes téta.** E essa forma vocês já conhecem de cor: é a equação da mola, letra por letra.
[thoughtful] Então a resposta também é a mesma. **Ômega ao quadrado é a gravidade sobre o comprimento do fio, e o ângulo é a amplitude angular vezes o cosseno de ômega t mais phi.** Um cosseno, igualzinho ao bloco.
[thoughtful] E o período sai do mesmo jeito. **E o período é dois pi sobre ômega: dois pi raiz do comprimento do fio sobre a gravidade.** Chegamos na fórmula do ensino médio, agora com origem.
[calm] E vale sempre conferir a unidade, porque ela pega erro de conta: **metro sobre metro por segundo ao quadrado, o metro cancela e sobra segundo.**
[thoughtful] E dá para ver quem faz o papel de quê. A força tangencial é menos o peso vezes téta, e téta é o arco sobre o comprimento do fio. Então **a "constante da mola" do pêndulo é o peso sobre o comprimento do fio.** A gravidade virou mola.
[thoughtful, emphatic] Um cuidado com o nome. **Esse ômega é constante, é o ritmo do vaivém. A velocidade angular do fio, a derivada de téta, muda o tempo todo:** é máxima lá embaixo e zero nas pontas. Mesma unidade, coisas diferentes.

---

### B2-3 · números
**Tela:** o pêndulo ganha `L = 1,000 m` na chave; um relógio de pêndulo estilizado (caixa aço vertical, mostrador simples) aparece à esquerda com o mesmo fio. Depois, fio 4× (chave cresce) e a curva θ(t) estica 2× no tempo. Por fim um selo `LUA: g = 1,62 m/s²`.
**Coluna:**
- B2-3.1 `T = 2π √(1,000 m / 9,80 m/s²)` (2,5) [mecânica]
- B2-3.2 `T = 2π · 0,3194 s = 2,007 s` (1,75) [mecânica]
- B2-3.3 `4L ⇒ 2T` (1,0) [ensina]
- B2-3.4 `LUA: T = 4,94 s` (0,25) [mecânica]

**Fala:**
[thoughtful] Vamos pôr número. Um fio de um metro, gravidade nove vírgula oito. **Substitui na fórmula.** O comprimento vai no numerador, a gravidade no denominador.
[thoughtful] **A raiz dá zero vírgula trinta e dois segundos, vezes dois pi, e o período fica em dois vírgula zero zero sete segundos.** Cada ida dura praticamente um segundo cravado. Por isso os relógios de pêndulo altos, de chão, têm um pêndulo perto de um metro.
[thoughtful] E o período cresce com a raiz do comprimento. **Quer dobrar o período? Não basta dobrar o fio, tem que quadruplicar.** Fio longo, balanço lento; é por isso que o sino grande da igreja balança devagar e o pendente da chave do carro chacoalha rápido.
[calm] E a gravidade entra no denominador. **Leva o mesmo pêndulo para a Lua, e ele demora quase cinco segundos por ciclo.** Um pêndulo é, no fundo, um medidor de gravidade.

---

### B3-1 · o que o ensino médio não mostra: amplitude grande
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`. Volta o gráfico D3; no θ = 70° (1,22 rad), duas setas verticais lado a lado: até a reta (força do MHS, branca) e até a curva (força real, âmbar), a âmbar menor. Cartão `ENSINO MÉDIO` volta no canto e a linha `NÃO DEPENDE DA AMPLITUDE` ganha `SÓ PARA ÂNGULO PEQUENO` em turquesa (sem ✓).
**Coluna:**
- B3-1.1 `θ > 0: sen θ < θ` (2,5) [ensina]
- B3-1.2 `FORÇA REAL < FORÇA DO MHS` (1,75) [ensina]
- B3-1.3 `⇒ VOLTA MAIS DEVAGAR: T CRESCE COM θ₀` (1,0) [ensina]
- B3-1.4 cartão: `NÃO DEPENDE DA AMPLITUDE → SÓ PARA ÂNGULO PEQUENO` [ensina]

**Fala:**
[curious] E se o ângulo não for pequeno? Olha o gráfico de novo. **Para qualquer ângulo positivo, o seno fica abaixo da reta.**
[thoughtful] Traduzindo para força: lá em setenta graus, **a força que puxa a bolinha de volta é menor do que seria num movimento harmônico simples perfeito.** O pêndulo é uma mola que vai ficando mole quando você estica demais.
[thoughtful] Força menor, aceleração menor, **então a volta demora mais: o período cresce com a amplitude.** Foi isso que fez o pêndulo de setenta graus ficar para trás.
[thoughtful, emphatic] Então a frase do ensino médio precisa de um complemento. **Não depende da amplitude, desde que o ângulo seja pequeno.** É aqui que a faculdade começa.

---

### B3-2 · a conta exata do período
**Tela:** coluna em foco; o pêndulo pequeno à esquerda com θ₀ marcado e a bolinha indo de −θ₀ a +θ₀ (chave violeta `T/2` sobre o arco). Último gatilho: selo `INTEGRAL ELÍPTICA: SEM PRIMITIVA ELEMENTAR` sobre a integral original.
**Coluna:**
- B3-2.1 `E = ½ m L² (dθ/dt)² + m g L (1 − cos θ) = m g L (1 − cos θ₀)` (2,5) [ensina]
- B3-2.2 `dθ/dt = √((2g/L)(cos θ − cos θ₀))` (1,75) [mecânica]
- B3-2.3 `T/2 = ∫ dt = √(L/2g) ∫_{−θ₀}^{θ₀} dθ / √(cos θ − cos θ₀)` (1,0) [ensina]
- B3-2.4 `θ PEQUENO: cos θ − cos θ₀ ≈ ½(θ₀² − θ²)` (0,25) [mecânica]
- B3-2.5 `T/2 = √(L/g) ∫_{−θ₀}^{θ₀} dθ / √(θ₀² − θ²) = √(L/g) [arcsen(θ/θ₀)]_{−θ₀}^{θ₀}` (−0,5) [mecânica]
- B3-2.6 `= √(L/g) (π/2 − (−π/2)) = π √(L/g) ⇒ T = 2π √(L/g)` (−1,25) [mecânica]
- B3-2.7 `θ GRANDE: INTEGRAL ELÍPTICA` (selo sobre B3-2.3) (−2,0) [ensina]

**Fala:**
[thoughtful] Dá para calcular esse período sem aproximar nada? Dá, e o caminho é a conservação da energia. **A energia da bolinha é a cinética, um meio da massa vezes o quadrado do comprimento vezes o quadrado da velocidade angular, mais a potencial gravitacional, peso vezes a altura que ela subiu.** Nas pontas ela para, então a energia toda é a potencial na amplitude.
[thoughtful] **Isola a velocidade angular:** raiz de duas vezes a gravidade sobre o comprimento, vezes cosseno de téta menos cosseno da amplitude.
[thoughtful] E se eu sei a velocidade em cada ângulo, sei o tempo: **o tempo de ir de uma ponta à outra, meio período, é a soma de cada pedacinho de ângulo dividido pela velocidade naquele ponto.** Isso vira essa integral, de menos a amplitude até a amplitude.
[thoughtful] Primeiro o caso fácil, ângulo pequeno, que serve de teste. **Usando a série do cosseno, a diferença dos cossenos vira metade da diferença dos quadrados.**
[thoughtful] Agora olha a raiz que estava na frente. **A raiz de dois cancela com a de baixo, e o que sobra é uma integral clássica: dá o arco-seno.**
[thoughtful, emphatic] Falta só avaliar nos dois extremos do balanço. **Substitui os limites: arco-seno de um menos arco-seno de menos um, pi sobre dois mais pi sobre dois, dá pi.** Meio período é pi raiz do comprimento sobre a gravidade, e o período inteiro é a fórmula de novo. Duas estradas diferentes, a força e a energia, chegando no mesmo lugar.
[curious] E o caso grande? **Aí essa integral não tem primitiva entre as funções que a gente conhece: é o que se chama de integral elíptica.** Não é que ninguém saiba resolver; é que a resposta é uma função nova, que se calcula numericamente ou por série.

---

### B3-3 · a série, a tabela e o relógio (paga o hook)
**Tela:** gráfico T/T₀ × θ₀ (θ₀ de 0° a 90° em 6 u; T/T₀ de 1,00 a 1,20, 1 u = 0,05): curva violeta **exata** (integral elíptica, `T/T₀ = 2K(sen(θ₀/2))/π`) e pontos brancos da solução numérica da equação completa por cima; tracejada fina opcional para `1 + θ₀²/16` (descola visivelmente acima de ~50°: na escala 1 u = 0,05, a série de 2 termos de correção erra 2 px em 70° e 10 px em 90°, e não pode ser a curva dos pontos). Marcas em 10°, 23° e 70°. Depois os dois pêndulos do H1 voltam pequenos no topo, descompassando.
**Coluna:**
- B3-3.1 `T = 2π √(L/g) [1 + θ₀²/16 + 11θ₀⁴/3072 + …]` (2,5) [ensina]
- B3-3.2 `10°: T/T₀ = 1,0019` (1,75) [mecânica]
- B3-3.3 `23°: +1 %` (1,0) [mecânica]
- B3-3.4 `70°: T/T₀ = 1,10 ⇒ OPOSIÇÃO EM 5 OSCILAÇÕES DO DE 70°` (0,25) [mecânica]

**Fala:**
[thoughtful] Resolvendo essa integral por série, aparece a fórmula corrigida: **o período do ensino médio vezes um mais a amplitude ao quadrado sobre dezesseis, mais um termo menor ainda, e assim vai.** Esses pontinhos brancos são a equação completa resolvida no computador, sem aproximação: caem em cima da curva.
[thoughtful] **Em dez graus a correção é de dois décimos de por cento.** Ninguém percebe, nem com cronômetro de celular.
[thoughtful] **Em uns vinte e três graus ela chega a um por cento.** É a régua prática: abaixo de uns vinte graus, a fórmula simples está ótima.
[excited] **E em setenta graus, o período fica dez por cento maior.** A cada oscilação dele, o pêndulo de dez graus abre um décimo de volta de vantagem; depois de cinco oscilações do de setenta, a vantagem chegou a meia volta: um indo, o outro voltando. Mistério resolvido.
[calm] E isso salva o relógio de pêndulo: a amplitude dele é pequena e vai diminuindo com o atrito, mas a correção é tão minúscula que o ritmo quase não muda. Por isso mesmo ele trabalha com balanço curto.

---

### B4-1 · o pêndulo físico
**Tela:** o pêndulo simples sai; entra uma placa aço irregular pendurada por um furo O (pivô). O CM ⊕ branco, chave d cinza de O a ⊕, linha vertical tracejada, θ âmbar entre a vertical e a reta O–CM; peso azul no CM; braço `d sen θ` tracejado branco. A placa oscila. No fim, o pêndulo simples volta fantasma ao lado (B4-1.6).
**Coluna:**
- B4-1.1 `τ = −m g d sen θ` (2,5) [ensina]
- B4-1.2 `I d²θ/dt² = −m g d sen θ` (1,75) [mecânica]
- B4-1.3 `θ ≪ 1: d²θ/dt² = −(m g d / I) θ` (1,0) [mecânica]
- B4-1.4 `ω² = m g d / I` (0,25) [mecânica]
- B4-1.5 `T = 2π √(I / (m g d))` (−0,5) [mecânica]
- B4-1.6 `SIMPLES: I = mL², d = L ⇒ T = 2π √(L/g)` (−1,25) [ensina]

**Fala:**
[thoughtful] O pêndulo do relógio de verdade não é uma bolinha num fio: é uma haste, um disco, um corpo com tamanho. Esse é o pêndulo físico. Pendura um corpo qualquer por um ponto que não seja o centro de massa. O peso age no centro de massa, que fica a uma certa distância do pivô, e **faz um torque: menos o peso vezes essa distância vezes o seno de téta.**
[thoughtful] Para corpo que gira, a segunda lei vira **momento de inércia vezes aceleração angular igual ao torque.**
[thoughtful] E agora vem o mesmo truque de antes. **Ângulo pequeno de novo, o seno vira téta**, e aparece a mesma equação de sempre.
[thoughtful] **Ômega ao quadrado é o peso vezes a distância, dividido pelo momento de inércia.** Em cima, quem puxa de volta; embaixo, quem resiste a girar.
[thoughtful] Inverte e multiplica por dois pi. **E o período é dois pi raiz do momento de inércia sobre o peso vezes a distância.**
[calm] E ela engole a do pêndulo simples. **Uma bolinha num fio tem momento de inércia massa vezes comprimento ao quadrado, e a distância é o próprio comprimento:** sobra dois pi raiz do comprimento sobre a gravidade.

---

### B4-2 · a régua de 1 m
**Tela:** a placa vira uma régua aço de 1,00 m (3 u na tela), pendurada pela ponta; ⊕ no meio; chave `L/2`. Ao lado, o pêndulo simples de 1,00 m fantasma. Soltos juntos de 8°: a régua vai mais rápido.
**Coluna:**
- B4-2.1 `I = mL²/12 + m(L/2)² = mL²/3` (2,5) [mecânica]
- B4-2.2 `d = L/2` (voa da chave) (1,75) [ensina]
- B4-2.3 `T = 2π √((mL²/3) / (m g L/2)) = 2π √(2L/3g)` (1,0) [mecânica]
- B4-2.4 `L = 1,00 m: T = 1,64 s` (0,25) [mecânica]
- B4-2.5 `SIMPLES DE 1 m: 2,01 s (RAZÃO √(2/3) ≈ 0,82)` (−0,5) [ensina]

**Fala:**
[thoughtful] Vamos testar com uma régua de um metro pendurada pela ponta. O momento de inércia em torno do centro é a massa vezes o comprimento ao quadrado sobre doze, e o eixo está na ponta, então entra o teorema dos eixos paralelos: **soma a massa vezes o quadrado da metade da régua, e dá um terço da massa vezes o comprimento ao quadrado.**
[thoughtful] O outro ingrediente é fácil, porque a régua é uniforme. **A distância do pivô ao centro de massa é metade da régua.**
[thoughtful] Agora é só levar os dois para a fórmula do período. **Coloca tudo na fórmula: a massa cancela de novo, e sobra dois pi raiz de dois terços do comprimento sobre a gravidade.**
[thoughtful] E com a gravidade de nove vírgula oito: **para um metro, um vírgula sessenta e quatro segundos.**
[curious] Compara com aquele fio de um metro de antes. **E um pêndulo simples do mesmo tamanho leva dois vírgula zero um.** A régua ganha. Faz sentido: a massa dela está espalhada pelo caminho todo, boa parte bem perto do pivô, onde ela custa pouco para girar. É como se a régua fosse um pêndulo simples mais curto.

---

### B4-3 · comprimento equivalente e centro de oscilação
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`. Ao lado da régua, um pêndulo simples fantasma de comprimento 2/3 m (bolinha rosa em C); os dois oscilam em fase o tempo todo. Marca `C` na régua a 2/3 do pivô. Depois a régua é virada e pendurada em C (pequeno furo): oscila com o mesmo período (cronômetro branco igual nas duas montagens).
**Coluna:**
- B4-3.1 `l_eq = I / (m d)` (2,5) [ensina]
- B4-3.2 `RÉGUA: l_eq = (mL²/3)/(m L/2) = 2L/3 = 0,667 m` (1,75) [mecânica]
- B4-3.3 `C: CENTRO DE OSCILAÇÃO` (1,0) [ensina]
- B4-3.4 `PENDURADA EM C: d_C = 2/3 − 1/2 = 1/6 m` (0,25) [mecânica]
- B4-3.5 `I_C = m(1/12 + 1/36) = m/9 ⇒ l_eq = (1/9)/(1/6) = 2/3 m` (−0,5) [mecânica]
- B4-3.6 `MESMO PERÍODO: O ↔ C` (−1,25) [ensina]

**Fala:**
[thoughtful] Essa ideia de "pêndulo simples mais curto" tem nome. Todo pêndulo físico se comporta igual a um pêndulo simples de um certo comprimento: **o comprimento equivalente, momento de inércia sobre massa vezes distância.** Compara as duas fórmulas de período e ele aparece sozinho.
[thoughtful] **Para a régua, um terço sobre um meio: dois terços do comprimento, sessenta e sete centímetros.** Olha a bolinha fantasma: com esse fio, ela anda junto com a régua o tempo inteiro.
[thoughtful] Esse ponto da régua, a dois terços do pivô, onde poderia estar a bolinha equivalente, **é o centro de oscilação.** Quem descobriu isso foi Huygens, estudando relógios no século dezessete.
[curious] E ele tem uma propriedade que parece mágica. Vira a régua e **pendura ela justamente pelo centro de oscilação. A distância até o centro de massa agora é dois terços menos meio, um sexto de metro.**
[thoughtful] E o momento de inércia muda, porque o eixo mudou. **O momento de inércia nesse novo ponto sai do teorema dos eixos paralelos, um nono da massa, e o comprimento equivalente dá de novo dois terços.**
[thoughtful, emphatic] Dois terços de novo, exatamente o mesmo número. **O período é o mesmo pendurando pelo pivô ou pelo centro de oscilação.** Os dois pontos trocam de papel. Isso virou instrumento: um pêndulo com dois pontos de apoio, ajustado até os dois períodos ficarem iguais, mede o comprimento equivalente com uma régua comum, e daí sai a gravidade com muita precisão.

---

### B4-4 · a perna é um pêndulo
**Tela:** silhueta 2D simples de perna (barra cinza com pivô no quadril) balançando; depois silhueta lateral de um T. rex andando, a perna traseira destacada como barra de 3,1 m, passada `Δx = 4,0 m` com chave laranja no chão.
**Coluna:**
- B4-4.1 `PERNA ≈ RÉGUA PELA PONTA: T = 2π √(2L/3g)` (2,5) [ensina]
- B4-4.2 `T. REX: L = 3,1 m ⇒ T = 2π √(6,2/29,4) = 2,9 s` (1,75) [mecânica]
- B4-4.3 `v = Δx/T = 4,0 m / 2,9 s = 1,4 m/s ≈ 5 km/h` (1,0) [mecânica]
- B4-4.4 `RITMO ∝ 1/√L` (0,25) [ensina]

**Fala:**
[curious] E esse pêndulo físico está dentro de você. Quando você anda sem pressa, a perna que vai para a frente quase não usa músculo: ela balança do quadril como um pêndulo. **Modelo mais simples: a perna é uma régua pendurada pela ponta.**
[thoughtful] Dá para estimar até o passeio de um dinossauro. **Um tiranossauro com perna de uns três metros: o período dá perto de três segundos.**
[thoughtful] Com passadas de uns quatro metros. **Quatro metros a cada ciclo de três segundos: um vírgula quatro metro por segundo, uns cinco quilômetros por hora.** O passo de uma pessoa caminhando!
[calm] E a fórmula diz que **o ritmo cai com a raiz do comprimento da perna.** Por isso um cachorrinho de perna curta dá aqueles passinhos rápidos e um cachorro grande anda com calma. O modelo é grosseiro, a perna real é mais grossa em cima, o que deixa o período um pouco menor, mas a ordem de grandeza está certa. E é assim que se mede o momento de inércia de peças complicadas: pendura, mede o período, e a fórmula devolve o momento de inércia.

---

### B5-1 · o pêndulo de torção (Three.js)
**Tela:** cena Three.js: suporte no topo, fio vertical fino aço com uma faixa turquesa pintada ao longo dele, disco aço pendurado na horizontal pelo centro. Câmera em três-quartos de cima. O disco gira em torno do fio e volta; a faixa no fio se torce em hélice. Manim por cima (presos pelo `timeline.json`): seta curva τ azul no disco, contrária ao giro; inserto de vista de cima no canto com θ âmbar. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA`.
**Coluna:**
- B5-1.1 `τ = −κ θ` (κ voa do fio) (2,5) [ensina]
- B5-1.2 `κ: DEPENDE DO COMPRIMENTO, DA ESPESSURA E DO MATERIAL DO FIO` (1,75) [ensina]
- B5-1.3 `I d²θ/dt² = −κ θ` (1,0) [mecânica]
- B5-1.4 `ω = √(κ/I);  T = 2π √(I/κ)` (0,25) [mecânica]
- B5-1.5 `SEM sen θ: MHS DENTRO DO REGIME ELÁSTICO` (−0,5) [ensina]
- B5-1.6 `[√(I/κ)] = √(kg·m² / (N·m)) = s` (−1,25) [mecânica]

**Fala:**
[curious] O terceiro pêndulo nem balança: ele gira. Um disco pendurado pelo centro num fio. Você torce o disco, solta, e ele gira para um lado e para o outro. Quem puxa de volta é o próprio fio torcido, e **para torção pequena o torque é proporcional ao ângulo, com sinal trocado: menos a constante de torção vezes téta.** É a lei de Hooke girando.
[thoughtful] **Essa constante de torção depende do fio: fio longo e fino torce fácil; curto e grosso é duro.** E depende do material.
[thoughtful] Daqui em diante é o roteiro de sempre, a segunda lei da rotação: **momento de inércia vezes aceleração angular igual ao torque**, e de novo cai na equação de sempre.
[thoughtful] **Ômega é raiz da constante de torção sobre o momento de inércia, e o período é dois pi raiz do momento de inércia sobre a constante de torção.** A mola virou o fio, a massa virou o momento de inércia.
[thoughtful, emphatic] E aqui tem uma diferença importante. **Não tem seno nenhum nessa conta: a lei do fio já nasce linear.** O limite não é geométrico, é o do material, até onde o fio volta ao normal. Por isso o pêndulo de torção é o mais "harmônico" dos três.
[calm] **Confere a unidade: quilograma metro quadrado sobre newton metro, e sobra segundo.**

---

### B5-2 · números e aplicações da torção
**Tela:** Three.js continua; o disco ganha `M = 2,0 kg`, `R = 0,10 m`; cronômetro mostra 2,0 s por ciclo. Depois troca o disco por uma peça irregular (engrenagem aço simples): cronômetro 3,0 s. Por fim duas vinhetas 2D rápidas: roda de balanço de relógio com a mola espiral; balança de torção (haste com duas bolinhas, duas esferas grandes ao lado, um feixe fino refletido num espelhinho no fio).
**Coluna:**
- B5-2.1 `I = ½ M R² = ½ · 2,0 · 0,10² = 0,010 kg·m²` (2,5) [mecânica]
- B5-2.2 `κ = 4π² I / T² = 4π² · 0,010 / 2,0² = 0,099 N·m/rad` (1,75) [mecânica]
- B5-2.3 `PEÇA NOVA, T = 3,0 s: I = 0,010 · (3,0/2,0)² = 0,0225 kg·m²` (1,0) [mecânica]
- B5-2.4 `RELÓGIO: RODA DE BALANÇO + MOLA ESPIRAL` (0,25) [ensina]
- B5-2.5 `BALANÇA DE TORÇÃO: FORÇAS MINÚSCULAS` (−0,5) [ensina]

**Fala:**
[thoughtful] Número. Um disco de dois quilos e dez centímetros de raio: **o momento de inércia é meia massa vezes raio ao quadrado, um centésimo de quilograma metro quadrado.**
[thoughtful] Ele leva dois segundos por ciclo. **Isola a constante de torção na fórmula do período: dá quase um décimo de newton metro por radiano.** Um fio bem molinho.
[curious] Agora o truque útil. Troca o disco por uma peça de formato complicado, que ninguém sabe calcular, e mede: três segundos. **Como o período vai com a raiz do momento de inércia, a razão dos períodos ao quadrado dá a razão dos momentos de inércia: zero vírgula zero dois dois cinco.** Mediu o momento de inércia com um cronômetro.
[thoughtful] **E o relógio mecânico de pulso é um pêndulo de torção:** a roda de balanço com uma mola espiral. E precisa ser movimento harmônico simples: se o ritmo dependesse da amplitude, o relógio adiantaria ou atrasaria conforme a corda fosse acabando.
[thoughtful] **E como um fio fino torce com quase nada, a balança de torção mede forças minúsculas:** foi com ela que se mediu a atração gravitacional entre bolas de chumbo num laboratório, a gravidade entre objetos do dia a dia.

---

### B5-3 · sem pêndulo nenhum: a água no tubo em U
**Tela:** corte 2D de um tubo em U (aço), líquido de cor ciano-acinzentada; níveis de equilíbrio tracejados; o líquido oscila: um lado sobe z (seta laranja), o outro desce z; chave `2z` mostra o desnível; a coluna "sobrando" fica hachurada azul. Chave cinza `l` ao longo do líquido (comprimento total da coluna), `S` cinza na seção.
**Coluna:**
- B5-3.1 `PESO QUE SOBRA: ρ S (2z) g` (2,5) [ensina]
- B5-3.2 `ρ S l d²z/dt² = −2 ρ S g z` (1,75) [mecânica]
- B5-3.3 `ω² = 2g/l` (glyph map: ρ e S somem) (1,0) [mecânica]
- B5-3.4 `l = 0,50 m: T = 2π √(0,25 m / 9,8 m/s²) = 1,00 s` (0,25) [mecânica]

**Fala:**
[curious] Última, e sem pêndulo nenhum: água num tubo em U. Empurra a água de um lado e solta: ela fica subindo e descendo. Se um lado sobe um pouquinho, o outro desce o mesmo tanto, e **o desnível, o dobro desse deslocamento, é uma coluna de água sobrando, cujo peso puxa tudo de volta.**
[thoughtful] Quem resiste é a água inteira, a coluna toda de ponta a ponta. **Massa da coluna toda vezes a aceleração é igual a menos o peso da sobra.**
[thoughtful] E os dois lados têm a mesma densidade e a mesma seção. **A densidade e a seção cancelam: ômega ao quadrado é duas vezes a gravidade sobre o comprimento da coluna.** É um pêndulo simples com metade desse comprimento.
[calm] **Meio metro de água no tubo balança com um segundo de período.** E isso não é curiosidade de laboratório: o líquido dentro do tanque de um caminhão balança desse jeito, e o engenheiro precisa conhecer esse ritmo.

---

### S1 · síntese
**Tela:** limpa (retícula). Tabela centrada, uma linha por gatilho: ícone pequeno à esquerda (bloco, pêndulo, régua, disco, tubo) e `ω²` à direita.
**Coluna (centro):**
- S.1 `ω² = RESTAURAÇÃO / INÉRCIA` (2,0)
- S.2 `k/m · g/L · m g d / I · κ/I · 2g/l` (0,75)
- S.3 `DESVIO PEQUENO: sen θ ≈ θ · REGIME ELÁSTICO` (−0,5)

**Fala:**
[calm, satisfied] Então a resposta da pergunta do começo: sim, com gravidade no lugar da mola ainda é movimento harmônico simples, quando o ângulo é pequeno. E o vídeo inteiro cabe numa linha: **ômega ao quadrado é quem puxa de volta dividido por quem resiste.** Cada sistema de hoje entra nessa mesma frase. **A mola sobre a massa, a gravidade sobre o fio, o peso vezes a distância sobre o momento de inércia, o fio torcido sobre o disco, a gravidade sobre a coluna de água.** E o preço de chamar tudo isso de harmônico é um só: **desvio pequeno.** Nos pêndulos de gravidade, é o seno virando o ângulo; na mola e no fio torcido, é não passar do limite elástico.

---

### S2 · CTA e gancho
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): três quadros lado a lado, o pêndulo, a água no tubo em U e uma bolinha rolando no fundo de uma tigela torta (curva cinza assimétrica), todos balançando pouco. Pergunta `POR QUE O FUNDO DE TODO VALE VIRA MOLA?` e cartão `PRÓXIMO VÍDEO: PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO`. A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se o pêndulo fez sentido hoje, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que decorou a fórmula do pêndulo sem saber de onde ela veio.
[curious] E repara numa coisa estranha. O pêndulo virou mola quando o ângulo foi pequeno. A água no tubo também. Agora pega uma bolinha numa tigela torta, de qualquer formato: **empurra de leve, e ela também faz movimento harmônico simples.** Por que o fundo de todo vale, de qualquer formato, vira uma mola quando a gente olha de perto? No próximo vídeo, as pequenas oscilações em torno de um mínimo.
[happy] Até a próxima!

## 6. Ficha (proposta para `videos_longos/yt_0075_pendulos_simples_fisico_torcao/ficha.md`)

```
id: yt_0075
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T3
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.3 (a)–(d); Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.4 (MHS angular), §13.5 e §13.6 (Exemplos 13.8, 13.9 e 13.10). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 03 · PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO
abertura: gancho de episódio (paga "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?": 10° × 70° descompassam; aço × madeira juntos) + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B1-3 e B2-2; "só para ângulo pequeno" no B3-1; selos no B3-1, B4-3, B5-1)
título: PÊNDULOS: SIMPLES, FÍSICO E DE TORÇÃO
pergunta narrativa: com a gravidade no lugar da mola, ainda é MHS? por que dois pêndulos iguais soltos de 10° e 70° se desencontram, e os de aço e de madeira não?
pergunta_central: quando um pêndulo faz MHS, qual é o seu período, qual o erro da aproximação de pequenos ângulos, e como a mesma ideia vale para o pêndulo físico, o de torção e a água no tubo em U?
pre_requisitos: equação do MHS e sua solução; segunda lei de Newton para rotação (Iα = τ); momento de inércia e eixos paralelos; conservação da energia; derivada e integral (arco-seno)
payoff_principal: θ'' = −(g/L) sen θ; sen θ ≈ θ com erro tabelado; T = 2π√(L/g) sem a massa; período exato pela integral da energia e T = T₀(1 + θ₀²/16 + …); T = 2π√(I/mgd), l_eq = I/(md), centro de oscilação recíproco; τ = −κθ, T = 2π√(I/κ); tubo em U ω² = 2g/l; ω² = restauração/inércia
aplicações/exemplos: pêndulo de 1,000 m (2,007 s; relógio de pêndulo); 4L ⇒ 2T; Lua (4,94 s); 10°/23°/70° (0,19 %, 1 %, 10 %); régua de 1 m pela ponta (1,64 s; l_eq = 0,667 m; pendurada em C, mesmo período); perna e T. rex (2,9 s; 1,4 m/s); disco de 2,0 kg e 10 cm (κ = 0,099 N·m/rad; I de peça nova = 0,0225 kg·m²); roda de balanço; balança de torção; tubo em U de 0,50 m (1,00 s)
duracao_alvo: ≈ 20:21 (versão completa, v1.1)
3d_threejs: pêndulo de torção (B5-1, B5-2): disco no fio vertical com faixa que torce, câmera três-quartos de cima; timeline.json com o centro do disco, um ponto da borda (para θ) e a ponta do fio
solido_3d: nenhum do arsenal Blender; geometria de pendulo_simples só como referência de estilo para o pêndulo de torção portado para Three.js
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: θ da vertical, positivo com a bolinha à direita (anti-horário), em radianos; fio inextensível sem massa; sem ar nem atrito; g = 9,80 m/s² (9,8 nos números arredondados); tração = F_T; série T = T₀(1 + θ₀²/16 + 11θ₀⁴/3072); régua com I_cm = mL²/12; torção no regime elástico
hipóteses: oscilações num plano (simples, físico); eixo fixo; corpo rígido; líquido ideal no tubo em U
cores: θ, θ₀ âmbar #FFC24D; s, z laranja #D2823A; ω, T, f, dθ/dt violeta #9C8CFF; g verde #3FE08B; m, M, I rosa #FF7EB6; L, d, l_eq, R, l, S cinza #B8C4DA; peso, F_T, τ azul #5AA2FF; κ azul-gelo #9CC7FF; U magenta #EA63FF; E branco; corpos aço #7A8696
gancho do próximo: pêndulo, tubo em U e bolinha numa tigela torta oscilando pouco; "POR QUE O FUNDO DE TODO VALE VIRA MOLA?"; resposta não dita; cumprir no 2.1-T4
```

## 7. QA (pontos para o handoff)

0. **H1 sem fórmula:** 10° × 70° integrando a equação completa, T₀ = 2,0 s, razão 1,100: cruzamento em sentidos opostos em t ≈ 10,5 s e oposição exata em t ≈ 11,0 s (5 oscilações do de 70°); rótulos H.1–H.3 em y = −1,6 (nunca na faixa das bolinhas); aço × madeira juntos até o fim.
0b. **Ponte:** cartão R1 com selo cinza GEO; ✓ turquesa nos gatilhos B1-3.5 e B2-2.4; na linha "NÃO DEPENDE DA AMPLITUDE" entra `SÓ PARA ÂNGULO PEQUENO` (sem ✓) no B3-1.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em B3-1, B4-3, B5-1; nenhum livro citado.
1. **Conta inteira:** B1-3.2 → 3.3 → 3.4 (massa cancela por glyph map); B2-2.2 (sen θ → θ por glyph map); B3-2.1 → 2.6 com os limites do arco-seno substituídos (π/2 − (−π/2)); B4-1.2 → 1.5; B4-2.1 (Steiner escrito); B4-3.4 → 3.5 com 1/12 + 1/36 = 1/9 (pode ganhar sublinha `= 3/36 + 1/36 = 4/36`); B5-2.1 → 2.3 com os números substituídos; B5-3.2 → 3.3.
2. **Gráficos na retícula:** D3 (1 u = 0,5 rad nos dois eixos, então a reta y = θ tem inclinação 1 na tela); θ(t) com 1 u = T/4; T/T₀ × θ₀: curva pela integral elíptica exata, pontos numéricos sobre ela (≤ 1 px); a série só como tracejada opcional.
3. **Física na animação:** o pêndulo do H1 e do B3-3 integra a equação **completa** (não o cosseno); régua × pêndulo simples fantasma de 2/3 m em fase o tempo todo (B4-3); régua pendurada em C com o mesmo período (cronômetro).
4. **Three.js (B5):** a faixa no fio torce proporcional a θ ao longo do comprimento (ponta de cima parada); alinhamento Manim × 3D ≤ 2 px; parar a rotação no quadro da transição para o 2D; fundo igual ou transparente.
5. **Cores:** θ âmbar sempre (também na torção); F_T e peso azul; κ azul-gelo nunca no azul de τ; ω e dθ/dt violeta (a linha B2-2.7 deixa claro que são diferentes); g verde.
6. **Narração:** "téta", "ômega", nunca "T" solto (sempre "o período" ou "a tração no fio"), nunca "L" solto ("o comprimento do fio"), nunca "I" solto ("o momento de inércia"); tags só `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[happy]`, `[excited]`; sem `[slowly]`; "No próximo vídeo" só no S2; nenhuma menção a vídeo anterior (a retomada é genérica).
7. **Largura:** B3-2.1, B3-2.3, B3-2.5 e B5-1.2 são as mais longas; se passarem de x = 7,6 u, quebram em duas sublinhas com o mesmo gatilho.
8. `FLASH POR QUADRO` zero; CTA em dois tempos.

## 8. Verificação

`verificacao/verifica_21t3.py` (sympy + scipy), saída em `saida.txt`: **58/58 OK**. Cobre: equação tangencial e cancelamento da massa; tração ⟂ velocidade; série do seno e a tabela de erros (5° a 45°); solução e período em pequenos ângulos, unidades; 1 m → 2,007 s, 4L → 2T, Lua; T/T₀ exato pela integral elíptica, conferido contra a EDO completa integrada (10° e 70°) e contra a quadratura da integral da energia; série em sen²(θ₀/2) ⇒ 1 + θ₀²/16 + 11θ₀⁴/3072; 1 % em ~23°; os números do livro (15° < 0,5 %, 0,1 rad); oposição de fase em ~5 oscilações; dθ/dt pela energia; aproximação do cosseno e a integral do arco-seno = π; tração no ponto mais baixo; pêndulo físico e o caso simples; régua (Steiner, 1,64 s, √(2/3), l_eq = 2/3, reciprocidade em C, raio de giração); T(d) mínimo no raio de giração; perna e T. rex; torção (equação, solução, unidades, κ, I por razão de períodos); tubo em U (equação e 1,00 s); síntese.

Plausibilidade: relógio de pêndulo de parede ~1 m ⇒ ida de ~1 s ✔; T. rex a ~5 km/h é a estimativa do próprio exemplo do Sears ✔; κ ~ 0,1 N·m/rad é fio fino de laboratório ✔.

## 9. Pontos para o Kaio

1. **Número/EP:** yt_0075 · FÍSICA II · EP. 03 (combinado com a thread do T2, que ficou com yt_0074 · EP. 02). Confirmar.
2. **Divisão com o T2 e o T4: combinada.** O T2 não usa pêndulo para energia nem período (só o cônico como MCU e o harmonógrafo como Lissajous). Aqui a energia aparece só para o período exato (B3-2), como no Moysés; o U(θ) contra a parábola, as vibrações de molécula do Sears e a massa reduzida do Moysés ficam para o T4, que é justamente "todo mínimo vira parábola".
3. **Conta exata do período (B3-2/B3-3):** mostrei a integral inteira até o arco-seno; a série com θ₀²/16 entra como resultado conferido no computador (é o único degrau dado; a expansão da integral elíptica é pesada demais para a tela). Se preferir mais curto, o B3-2 pode parar no B3-2.3 e pular para a série (−1 min), mas pela regra "sempre completo" deixei.
4. **Tubo em U (B5-3):** não é pêndulo, mas o Moysés trata junto e ele fecha a síntese (gravidade como mola sem fio). ~50 s.
5. **Pêndulo de Kater:** citado em uma frase no fim do B4-3 (sem nome nem figura). Pode virar problema do 2.1-E1 junto com a régua de período mínimo (Moysés P.15), a placa no fio de torção (P.6), o aro e o disco (P.14), o "sino silencioso" e os dados do problema 13.91 do Sears (T² × L e o desvio em amplitude grande).
6. **Gancho:** paguei a pergunta do T2 na tela ("COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?") sem dizer "no vídeo anterior", então funciona mesmo se o EP. 03 sair antes. O meu gancho para o T4 é a tigela torta.
7. **Fluxo:** depois de você aprovar, refino Gemini/GPT da narração, depois quadros-alvo + handoff de preview.

## 10. Cobertura dos dois livros (regra do Kaio: nada de fora)

| Livro · seção | Conteúdo | Onde entra |
|---|---|---|
| Moysés §3.3(a) | τ = −Kφ, Hooke da torção, válida para ângulo pequeno (regime elástico); K depende de comprimento, diâmetro, material; ω² = K/I; Cavendish, galvanômetro, volante de relógio | B5-1, B5-2 (galvanômetro não citado; cabe uma frase se quiser) |
| Moysés §3.3(b) | equações radial e tangencial; θ'' = −(g/l) sen θ; sen θ ≈ θ (10° → 0,5 %); ω² = g/l; τ = 2π√(l/g); isocronismo (Galileu); Newton e a igualdade das massas inercial e gravitacional | B1-2, B1-3, B1-4, B2-1, B2-2 (Galileu: o isocronismo aparece sem o nome) |
| Moysés §3.3(b), energia | T = ½ml²θ̇², U = mgl(1 − cos θ), U ≈ ½mglθ² | B3-2 (U(θ) contra parábola fica para o T4) |
| Moysés §3.3(b), grandes amplitudes | E com qualquer θ; equilíbrio estável e instável; integral do período (3.3.18); caso pequeno pelo arco-seno; integral elíptica; τ = τ₀(1 + θ₀²/16), 1 % em ~22°; movimento ilimitado (E > 2mgl) | B3-1, B3-2, B3-3. **Equilíbrio instável e o pêndulo que dá a volta completa ficam para o T4** (são leitura de U(θ)) |
| Moysés §3.3(c) | torque −Mgs sen θ; comprimento equivalente l = I/(Ms); centro de oscilação (Huygens); raio de giração k² = ls; reciprocidade O ↔ C; pêndulo de Kater | B4-1, B4-3 (k² = ls fica na verificação; Kater em uma frase) |
| Moysés §3.3(d) | tubo em U, ω² = 2g/l, pêndulo de l/2 | B5-3 |
| Moysés §3.3(e) | duas partículas, massa reduzida | T4 |
| Sears §13.4 (MHS angular) | roda de balanço, τ = −κθ, ω = √(κ/I), por que precisa ser MHS (relógio não adianta com a corda) | B5-1, B5-2 |
| Sears §13.4 (vertical, molécula) | mola vertical (feito no EP. 01), Lennard-Jones e Ar₂ | T4 |
| Sears §13.5 | pêndulo ideal; F = −mg sen θ; "k" = mg/L; massa cancela; T = 2π√(L/g); série 13.35 com 15° < 0,5 %; relógio; Ex. 13.8 (1,000 m → 2,007 s); aceleração para cima no ponto mais baixo | B1-1 a B3-3 |
| Sears §13.6 | pêndulo físico; T = 2π√(I/mgd); medir I de corpos complicados; Ex. 13.9 (barra, 1,64 s, √(2/3)); Ex. 13.10 (T. rex, caminhada) | B4-1, B4-2, B4-4 |
| Sears, questões | Q13.12 (L para dobrar T), Q13.13 e Q13.11 (montanha, elevador = g efetivo), Q13.14 (amplitude grande), Q13.15 (chihuahua × dogue), Q13.16 (tração máxima), Q13.18 (ω × velocidade angular) | B2-3, B3-1, B4-4, B1-4, B2-2. Elevador/montanha: E1 |
| Exercícios dos dois | P.4, 6, 7, 13–16, 19, 20 (Moysés); 13.40–13.58, 13.71, 13.73, 13.85–13.88, 13.91 (Sears) | 2.1-E1 |

## 11. v1.1 (2026-11-29): correções vindas do refino externo (Gemini), conferidas uma a uma

Base = v1; do relatório do refino entraram só os pontos que procedem (conferidos por conta):
- **B3-3, curva T/T₀:** na escala 1 u = 0,05, a série `1 + θ₀²/16 + 11θ₀⁴/3072` descola 2,1 px em 70° e 10,4 px em 90° dos pontos numéricos e reprovaria o QA de ≤ 1 px. A curva passa a ser a **integral elíptica exata**; a série vira tracejada opcional.
- **H1:** com os rótulos em y = 2,0, a bolinha de 70° (que chega a (0,38; 1,77)) bateria no texto: rótulos descem para y = −1,6. Corrigido também um erro meu: a oposição de fase vem em **5 oscilações do pêndulo de 70°** (= 5,5 do de 10°, t ≈ 11,0 s; cruzamento em sentidos opostos em t ≈ 10,5 s), não "5 do de 10°" (§2 item 9, tela, QA e fala do B3-3).
- **S1:** "ângulo pequeno" como condição geral contradizia a torção e o tubo em U → **"desvio pequeno"** (seno ≈ ângulo nos pêndulos de gravidade; regime elástico na mola e no fio).
- **Notação:** `s_C` → `d_C` (é a distância ao centro de massa, como o d); a passada do T. rex vira `Δx` (laranja, deslocamento), deixando o `S` só para a seção do tubo.
- **Narração:** os 92 gatilhos ficaram com 5–40 palavras de intervalo (a v1 tinha 19 fora, 16 colados); saíram as letras soltas ("o x do pêndulo", "uma altura z", "de comprimento l", "distância d", "dois pi raiz de L sobre g" no CTA). Total 3662 palavras ≈ 20:21.
- O texto novo da narração do refino não estava acessível (ficou só no PC do Kaio); a fala da v1.1 é a v1 com essas correções. Se o Kaio mandar o arquivo, frases que somam podem entrar numa v1.2 sem mexer nos gatilhos.
