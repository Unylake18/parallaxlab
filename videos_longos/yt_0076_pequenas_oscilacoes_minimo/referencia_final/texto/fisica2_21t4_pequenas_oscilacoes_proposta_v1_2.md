# Proposta v1.2 · Física II 2.1-T4 · Pequenas oscilações em torno de um mínimo de U(x)
**yt_0076 · FÍSICA II · EP. 04** (numeração combinada com a thread do 2.1-E1, que fica com yt_0077 · EP. 05; confirmar com o Kaio) · Atlas F2-2.1-T4 · teoria · 15–20 min · 2026-11-29

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 03 (`pautas/fisica2_21t3/fisica2_21t3_pendulos_proposta_v1_1.md`) com as lições dos previews v1–v3 dele já embutidas (palco no 1º gatilho, texto ≥ 18 px a 1080p, estrutura em coordenada inteira, selo fixo em y = +3,05, rótulo de ângulo pequeno do lado oposto ao fio). Gancho curto de episódio + bem-vindos + retomada de 1 frase + ponte do ensino médio. Fundo 43 "fio de luz" parado, retícula de 1 u = 120 px com origem no centro, nada abaixo de y = −3,6 u, desenho à esquerda e conta à direita, paleta da §2 do padrão.

Base (conferida nos PDFs de `docs\livros` em 2026-11-29, ver §10):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 3:** §3.1 Introdução (p. 39–40: poço de potencial, F = −dU/dx, "num entorno suficientemente pequeno de um mínimo, U é uma parábola", Hooke aproximado, correções não lineares), §3.3(b) energia do pêndulo, discussão para grandes amplitudes, equilíbrio estável e instável, movimento ilimitado (p. 49–51, Figs. 3.10–3.12), §3.3(d) tubo em U pela energia (p. 52–53), **§3.3(e) oscilações de duas partículas, massa reduzida, molécula diatômica, CO** (p. 53–56, Fig. 3.17).
- **Moysés vol. 1, 5ª ed., cap. 6:** §6.4 F = −dU/dx (p. 113–116), **§6.5 discussão qualitativa do movimento unidimensional** (p. 116–120: equilíbrio estável, instável e indiferente, regiões acessíveis, pontos de inversão, poço e barreira, Lennard-Jones, energia de dissociação), §6.6 oscilador harmônico pela energia (p. 120–122).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 1, 14ª ed., §7.5 Diagramas de energia** (p. 247–249: cavaleiro no trilho de ar, bola de gude na tigela e na bola de boliche, acrobatas em equilíbrio instável, "a força não vem do sinal de U, vem da inclinação").
- **Sears vol. 2, 14ª ed., cap. 13, §13.4 "Vibrações das moléculas"** (p. 58–60: Lennard-Jones, Eq. 13.25–13.29 pela binomial, Exemplo 13.7 da molécula Ar₂) e os **problemas com contexto 13.94–13.96** (microscópio de força atômica: a superfície muda a constante efetiva e a frequência).

Pacote:
- este arquivo: decisões, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação, pontos para o Kaio e cobertura dos livros;
- `verificacao/verifica_21t4.py` + `saida.txt`: sympy + scipy (tigela torta integrada pela equação exata da conta no arame, período do pêndulo perto da separatriz por quadratura, oscilação de Lennard-Jones integrada numericamente), **58/58 OK**;
- `quadros_alvo_v1/` (gerador `qa24.py`, camada Three.js em `three/`) e `fisica2_21t4_handoff_v1.md` (preview silencioso).

Fase: proposta v1 + quadros-alvo v1 + HANDOFF v1 do preview. **Sem voz** (a narração vai ao refino Gemini/GPT antes; voz só no handoff final).

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia única | **"De perto, o fundo de todo vale é uma parábola. A curvatura do fundo é a constante da mola: k_ef = U''(x₀) e ω² = U''(x₀)/m."** Tudo no vídeo é essa frase aplicada, verificada nos sistemas que já conhecemos, e depois o que acontece quando ela falha (topo, vale achatado, vale torto) |
| Gancho de entrada | Paga a pergunta que o CTA do EP. 03 deixou na tela: **`POR QUE O FUNDO DE TODO VALE VIRA MOLA?`**, sem dizer "no vídeo anterior". Cena Three.js: um cubinho de gelo numa tigela torta (um lado íngreme, o outro suave). Empurrão de leve: vaivém regular e o traço da posição no tempo é um cosseno limpo. Solto de longe: vai muito mais longe no lado suave, demora mais lá, o traço sai torto e o período fica 19 % maior. **Cubo de gelo desliza, não rola** (o rolamento é o gancho que o 2.1-E1 paga) |
| Divisão com o T3 e o E1 (combinada por mensagem em 2026-11-29) | T3 já fez o pêndulo inteiro pela força, a integral exata e o tubo em U. Aqui o pêndulo volta só **pela energia** (U(θ), U''(0) = mgL, a mesma resposta g/L por outro caminho), mais o que o T3 deixou: U(θ) contra a parábola, o equilíbrio instável e o pêndulo que dá a volta. O E1 fica com a bolinha rolando na calha (Moysés P.13, 5g/7R), o Moysés P.12 (energia quadrática genérica) e a molécula de HCl (P.21). Aqui: conta deslizando no arame, Ar₂ (Sears Ex. 13.7), CO (Moysés §3.3e), molas frouxas, microscópio de força atômica |
| Ponte ensino médio → superior | **Passo 1 (R1):** cartão `COMO VOCÊ VIU NO ENSINO MÉDIO` com `BOLA NO FUNDO DO VALE: ESTÁVEL`, `BOLA NO TOPO: INSTÁVEL`, `MHS: F = −k x (MOLA)`. **Passo 2:** ✓ turquesa nas duas primeiras linhas no B1-2 (agora com U'' > 0 e U'' < 0) e na terceira no B2-2 (`k = U''(x₀)`). **Passo 3:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (sempre em y = +3,05) no B2-3 (de perto todo vale é parábola), B3-4 (o pêndulo que dá a volta), B4-3 (massa reduzida) e B5-1 (o vale torto e a dilatação) |
| Retomada | Uma frase, sem citar vídeo: "até aqui, cada sistema tinha o seu jeito de puxar de volta: a mola, a gravidade no pêndulo, o fio torcido, a água no tubo", com a linha `ω² = RESTAURAÇÃO / INÉRCIA` na tela por 4 s |
| Notação e cores (padrão §2) | U, U'', U₀ (profundidade do poço) magenta `#EA63FF`; K ciano `#35D9FF`; E branco; **k_ef, k, k_sup azul-gelo `#9CC7FF`** (a cor da mola: `k_ef = U''(x₀)` mostra na cor que a mola "vem" do U); F azul `#5AA2FF`; x, x₀, r, R₀, A laranja `#D2823A`; m, μ (massa reduzida), M_ef rosa `#FF7EB6`; ω, T, f, ẋ violeta `#9C8CFF`; θ âmbar; g verde; geometria fixa (raio da calha R, altura do arame h(x), distância a das molas, curvatura h'') cinza GEO `#B8C4DA`; comprimento de onda λ lima `#B4F05A` (só no B4-4). Números, operadores, `d`, `t`, `e` brancos. **O formato do arame chama h(x)**, não f, porque f é frequência. A taxa de fuga do topo não ganha letra (escrita como `e^{√(g/L) t}`), porque λ é do comprimento de onda |
| Hipóteses | movimento numa dimensão (uma coordenada); força conservativa (U existe); sem atrito nem ar; conta pontual no arame (sem rolar); haste rígida sem massa no pêndulo que dá a volta (fio dobraria); átomos clássicos, sem rotação da molécula (a fala avisa que a escala atômica pede mecânica quântica e que a ordem de grandeza sobrevive) |
| Conta inteira | Taylor escrito até o termo cúbico e o termo linear apagado por glyph map; U' e U'' de Lennard-Jones derivados termo a termo, substituídos em r = R₀, (156 − 84) = 72; massa reduzida pela subtração das acelerações com o 1/m₁ + 1/m₂ escrito; Ar₂ com os números substituídos antes do resultado; ω² = g h''(x₀) com a energia escrita antes |
| 3D | **Uma cena Three.js (a "tigela elíptica", que estava na reserva do padrão §5):** tigela torta com um cubo de gelo, usada no H1 (vista de lado, traço x(t)) e no B2-5 (vista de cima: duas curvaturas, duas frequências, Lissajous 3:2). Recomendação: aprovar (é o que só o 3D mostra: o fundo de uma tigela é um paraboloide com duas curvaturas). Se o Kaio não quiser, o H1 vira corte 2D (o arame do B2-4) e o B2-5 sai (−45 s). Os aparatos 2D (arame, pêndulo com haste, dois átomos com mola, massa entre molas, ponta do microscópio) são camada Three.js ortográfica por quadro, como no EP. 03; setas, rótulos, gráficos e contas são Manim |
| `solido_3d:` | `nenhum do arsenal Blender; tigela torta é geometria nova em Three.js (h(x,y) = x²/2Rx + y²/2Ry + c x³)` |
| Gancho do próximo | S2: a calha circular com a conta deslizando (a mesma do B2-4) e, ao lado, uma bolinha de verdade que **rola**. Pergunta `E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?` e cartão `PRÓXIMO VÍDEO: EXERCÍCIOS DO MÓDULO`. Resposta não dita; o 2.1-E1 abre pagando com o Moysés P.13 (combinado com a thread do E1) |

## 2. Questão e solução verificada

**Questão.** Um sistema qualquer, com uma coordenada x e uma energia potencial U(x) de formato arbitrário, está parado no fundo de um vale. Empurrado de leve, ele oscila. Por que esse movimento é harmônico simples, qual é a frequência, e quando essa conclusão deixa de valer?

**Solução.**

1. **Força a partir da energia.** `F(x) = −dU/dx` (Moysés vol. 1 (6.4.12)). A força é a inclinação de U com o sinal trocado; uma constante somada a U não muda nada. ✔
2. **Equilíbrios.** F = 0 onde U'(x₀) = 0. Mínimo (U'' > 0): estável. Máximo (U'' < 0): instável. Trecho plano (U' = 0 numa vizinhança): indiferente. ✔ (Moysés Fig. 6.15; Sears Fig. 7.24)
3. **Diagrama de energia.** `E = ½ m v² + U(x)` constante ⇒ `K = E − U(x) ≥ 0`: o movimento só acontece onde `U(x) ≤ E`; nos pontos de inversão `U = E` e a velocidade troca de sinal; `v = ±√((2/m)(E − U))`. Preso num poço, o movimento é periódico entre os dois pontos de inversão. ✔
4. **Taylor em torno do mínimo.** `U(x) = U(x₀) + U'(x₀)(x − x₀) + ½ U''(x₀)(x − x₀)² + ⅙ U'''(x₀)(x − x₀)³ + …` ✔. No mínimo U'(x₀) = 0 ⇒ `U(x) ≈ U(x₀) + ½ U''(x₀)(x − x₀)²`. ✔
5. **A mola escondida.** `F = −dU/dx ≈ −U''(x₀)(x − x₀)`: é a lei de Hooke com **`k_ef = U''(x₀)`**. `m ẍ = −k_ef (x − x₀)` ⇒ **`ω = √(U''(x₀)/m)`**, `x(t) = x₀ + A cos(ωt + φ)`. ✔ Unidades: [U''] = J/m² = N/m. ✔
6. **O que é "pequeno".** O termo cúbico é desprezível frente ao quadrático quando `|x − x₀| ≪ 3 U''(x₀)/|U'''(x₀)|`. Não existe "pequeno" absoluto: é pequeno comparado com a escala em que a curvatura muda. ✔
7. **Conta no arame (receita na prática).** Conta de massa m num arame sem atrito com formato `y = h(x)`: `U = m g h(x)`. A energia cinética é `½ m (1 + h'²) ẋ²`, mas no fundo h'(x₀) = 0 e, para desvio pequeno, `K ≈ ½ m ẋ²`. Logo `k_ef = m g h''(x₀)` e **`ω² = g h''(x₀)`**: a massa cancela e a frequência só depende da curvatura do arame no fundo. ✔
   - Calha circular de raio R: `h = R − √(R² − x²)`, `h''(0) = 1/R` ⇒ `ω² = g/R`, **a mesma de um pêndulo de comprimento R** (a conta na calha é um pêndulo sem fio). ✔ R = 0,50 m ⇒ `T = 2π√(0,50/9,8) = 1,42 s`. ✔
   - Tigela torta `h = x²/(2R) + c x³` (R = 0,50 m, c = 0,8 m⁻²): `h''(0) = 1/R` ⇒ empurrão de 5 mm dá 1,419 s, igual à calha redonda (integrado pela equação exata `(1 + h'²) ẍ + h' h'' ẋ² + g h' = 0`). ✔ Solta de +30 cm (lado íngreme): volta até −40,7 cm (lado suave), período **1,69 s (+19 %)**, passa 58 % do tempo do lado suave, posição média −7,3 cm. ✔ (gancho)
8. **Tigela de verdade (2D).** `h(x, y) ≈ x²/(2Rx) + y²/(2Ry)` nos eixos principais ⇒ duas frequências `ωx² = g/Rx`, `ωy² = g/Ry`. É a mesma tigela do H1: Rx = 0,50 m (o perfil do arame) e Ry = Rx/2,25 = 0,222 m ⇒ `Tx = 1,42 s`, `Ty = 0,946 s`, razão exata **3 : 2** ⇒ vista de cima, figura de Lissajous 3:2. ✔
9. **Receita geral pela energia.** Se `E = ½ M_ef q̇² + U(q)` (q = qualquer coordenada: ângulo, nível, distância), então `ω² = U''(q₀)/M_ef`. Confere: mola `k/m`; pêndulo `mgL/(mL²) = g/L`; físico `mgd/I`; torção `κ/I`; tubo em U `2ρSg/(ρSl) = 2g/l`. ✔ (5/5, sympy)
10. **Mola vertical.** `U(y) = ½ k y² − m g y` (y para baixo, a partir do comprimento natural): mínimo em `y₀ = mg/k`, `U''(y₀) = k`. A gravidade só muda onde fica o fundo, não a curvatura. ✔
11. **Pêndulo pela energia.** `U(θ) = mgL(1 − cos θ)` (Moysés (3.3.14)), `M_ef = mL²` ⇒ `U''(0) = mgL`, `ω² = mgL/(mL²) = g/L`. ✔ Série `U = ½mgLθ² − mgLθ⁴/24 + …` e `1 − cos θ ≤ θ²/2` sempre: U fica **abaixo** da parábola (em 70°, 88 % dela), a força restauradora é menor que a de Hooke e o período cresce com a amplitude (Moysés Fig. 3.12). ✔
12. **Equilíbrio instável.** θ = π: `U'(π) = 0`, `U''(π) = −mgL < 0`. Com `θ = π + φ`: `φ̈ = +(g/L) φ` ⇒ `φ ∝ e^{√(g/L) t}`: o desvio cresce em vez de oscilar. L = 1,0 m: multiplica por e a cada **0,32 s**. ✔ ("ω² negativo" = exponencial)
13. **Pêndulo que dá a volta (haste rígida).** Topo: `E₀ = 2mgL` (Moysés (3.3.17)). `E < 2mgL`: oscila; `E > 2mgL`: gira sem parar (movimento ilimitado em θ); `E = 2mgL`: separatriz, o período cresce sem limite (L = 1 m: 3,29 / 4,72 / 6,19 / 7,66 s para E = 90 / 99 / 99,9 / 99,99 % de 2mgL). Para girar, a velocidade embaixo precisa passar de `√(4gL) = 6,26 m/s` (L = 1,0 m). ✔ Fio no lugar da haste afrouxa antes do topo (Moysés).
14. **Lennard-Jones.** `U(r) = U₀[(R₀/r)¹² − 2(R₀/r)⁶]` (Sears (13.25), Moysés (3.3.48)). `U(R₀) = −U₀`, `U → 0` com r → ∞ (U₀ = energia de dissociação). ✔ Derivadas: `U' = U₀(−12 R₀¹²/r¹³ + 12 R₀⁶/r⁷)` ✔, `U'' = U₀(156 R₀¹²/r¹⁴ − 84 R₀⁶/r⁸)` ✔ ⇒ **`U''(R₀) = (156 − 84) U₀/R₀² = 72 U₀/R₀²`** ✔ (é o k = 72U₀/R₀² que o Sears acha pela binomial). `U'''(R₀) = −1512 U₀/R₀³` ⇒ `U ≈ −U₀ + 36 U₀ x²/R₀² − 252 U₀ x³/R₀³` ✔.
15. **Massa reduzida.** `m₁ ẍ₁ = +k X`, `m₂ ẍ₂ = −k X` (X = deformação). Subtraindo: `Ẍ = ẍ₂ − ẍ₁ = −k X (1/m₁ + 1/m₂)` ⇒ **`μ Ẍ = −k X`**, `μ = m₁m₂/(m₁ + m₂)`; o centro de massa não acelera (`m₁ẍ₁ + m₂ẍ₂ = 0`). ✔ Massas iguais: μ = m/2; uma massa muito maior (parede): μ → m₁. ✔
16. **Ar₂ (Sears Ex. 13.7).** U₀ = 1,68·10⁻²¹ J, R₀ = 3,82·10⁻¹⁰ m ⇒ `k = 72·1,68·10⁻²¹/(3,82·10⁻¹⁰)² = 0,829 N/m` (mola de brinquedo!). ✔ m = 39,948 u = 6,63·10⁻²⁶ kg, μ = 3,32·10⁻²⁶ kg ⇒ `f = (1/2π)√(k/μ) = 7,96·10¹¹ Hz` (5,63·10¹¹ com um átomo preso; ×√2), período 1,26 ps, comprimento de onda da luz que casa com essa vibração c/f ≈ 0,38 mm (infravermelho distante). ✔
17. **CO (Moysés §3.3e).** D ≈ 10 eV = 1,6·10⁻¹⁸ J, a ≈ 1,1·10⁻¹⁰ m ⇒ `k ≈ 9,5·10³ N/m` (1 kg pendurado esticaria 1 mm) ✔; μ = 12·16/28 u = 6,86 u = 1,14·10⁻²⁶ kg ⇒ `f ≈ 1,4·10¹⁴ Hz`, λ ≈ 2 μm, contra 4,7 μm medidos: a ordem de grandeza bate, o número exato pede mecânica quântica (e um potencial melhor que o Lennard-Jones). ✔
18. **O vale torto (anarmonicidade).** O termo cúbico do Lennard-Jones é negativo: o poço é mais duro para comprimir e mais mole para esticar. Integração numérica (unidades R₀, U₀): E = −0,99 U₀ vai de 0,984 a 1,018 R₀ (estica 1,8 %, comprime 1,6 %), `⟨r⟩ = 1,0015 R₀`, período 1,006 T₀; E = −0,90 U₀ ⇒ `⟨r⟩ = 1,0155 R₀`, período 1,069 T₀; E = −0,50 U₀ ⇒ `⟨r⟩ = 1,109 R₀`, 1,55 T₀. ✔ **Mais energia ⇒ distância média maior**: é a origem microscópica da dilatação térmica (num potencial parabólico perfeito, a média ficaria em R₀ a qualquer temperatura). Também: o período cresce com a energia (o poço amolece), como na tigela torta e no pêndulo. ✔
19. **Vale achatado (U'' = 0).** Massa no meio de duas molas de constante k, presas a uma distância a de cada lado, **sem tensão** (comprimento natural = a). Deslocamento transversal y: `U = k(√(a² + y²) − a)² ≈ k y⁴/(4a²)`: `U''(0) = 0`, não há parábola, não é MHS; força ∝ y³ e o período cai com a amplitude (`T ∝ 1/A`, conferido: T·A constante). ✔ Pré-esticando as molas (comprimento natural l₀ < a): `U''(0) = 2k(1 − l₀/a) > 0` e a parábola volta. ✔ (as oscilações transversais da corda partem daqui no módulo 2.3/2.4)
20. **Microscópio de força atômica (Sears 13.94–96).** A ponta é um oscilador (haste com k = 1000 N/m, f₀ = 100 kHz). Perto da amostra a superfície soma a sua energia potencial, com curvatura negativa (atração que cresce ao aproximar): `k_ef = k − k_sup`. Com k_sup = 5 N/m, `f = f₀√(1 − 5/1000)`: cai **0,25 %**, 250 Hz. Medindo a frequência ponto a ponto, mede-se a curvatura da energia de interação, e com ela o relevo da superfície. ✔
21. **Síntese.** `k_ef = U''(x₀)`; `ω² = U''(q₀)/M_ef`; vale (U'' > 0) oscila, topo (U'' < 0) foge exponencialmente, plano (U'' = 0) não é harmônico; "pequeno" = longe da escala em que a curvatura muda. ✔

## 3. O fio do vídeo (24 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho: gelo na tigela torta; leve = cosseno; forte = torto e mais lento | 141 | 0:47 |
| A1 | bem-vindos, EP. 04, título, `NESTE VÍDEO`, retomada | 77 | 0:26 |
| R1 | ponte: estável, instável, F = −kx do ensino médio | 98 | 0:33 |
| B1-1 | o gráfico da energia: a força é a inclinação | 153 | 0:51 |
| B1-2 | três equilíbrios: vale, topo, plano (✓✓) | 148 | 0:49 |
| B1-3 | o diagrama de energia: E, K = E − U, pontos de volta | 133 | 0:44 |
| B2-1 | Taylor em volta do fundo: o termo linear some | 152 | 0:51 |
| B2-2 | a mola escondida: k_ef = U''(x₀), ω = √(U''/m) (✓) | 160 | 0:53 |
| B2-3 | de perto todo vale é parábola; o que é "pequeno" | 135 | 0:45 |
| B2-4 | a conta no arame: ω² = g h''(x₀); calha = pêndulo; 1,42 s | 222 | 1:14 |
| B2-5 | a tigela de verdade (3D): duas curvaturas, Lissajous | 106 | 0:35 |
| B3-1 | a receita pela energia: ω² = U''/M_ef; mola vertical | 159 | 0:53 |
| B3-2 | o pêndulo pela energia: g/L de novo; U abaixo da parábola | 181 | 1:00 |
| B3-3 | o topo: U'' negativo vira exponencial | 141 | 0:47 |
| B3-4 | o pêndulo que dá a volta: 2mgL e a separatriz | 158 | 0:53 |
| B4-1 | dois átomos: o poço de Lennard-Jones | 134 | 0:45 |
| B4-2 | a curvatura do fundo: 72U₀/R₀² | 136 | 0:45 |
| B4-3 | os dois átomos se mexem: massa reduzida | 187 | 1:02 |
| B4-4 | números: Ar₂ e CO, infravermelho | 197 | 1:06 |
| B5-1 | o vale torto: termo cúbico e dilatação térmica | 203 | 1:08 |
| B5-2 | o vale achatado: U'' = 0 não é MHS | 136 | 0:45 |
| B5-3 | medir curvatura: o microscópio de força atômica | 118 | 0:39 |
| S1 | síntese | 104 | 0:35 |
| S2 | CTA + gancho do E1 | 90 | 0:30 |
| **Total** | | **3.469** | **≈ 19:16** |

(Contagem por script da fala do §5, sem as tags; 3 palavras/s. 116 gatilhos (coluna + palco), todos os intervalos entre gatilhos em 5–40 palavras; nenhuma letra solta na fala.)

## 4. Definição ↔ figura

| # | Definição ou resultado | Figura própria | Âncora |
|---|---|---|---|
| D1 | `F = −dU/dx` | gráfico U(x) magenta com dois vales e um morro sobre a retícula; uma bolinha-cursor anda pela curva com a reta tangente branca e, embaixo, a seta F azul de tamanho proporcional à inclinação, apontando morro abaixo | B1-1 |
| D2 | equilíbrio estável, instável, indiferente | três pontos marcados na mesma curva (vale, topo, trecho plano) com setinhas de "empurrão" e a resposta da força: volta, foge, fica | B1-2 |
| D3 | diagrama de energia, região acessível, pontos de inversão | reta horizontal E branca; barra vertical ciano K = E − U no cursor; pontos de inversão laranja onde E corta U; trecho proibido (U > E) hachurado cinza | B1-3 |
| D4 | série de Taylor e a parábola osculadora | zoom no vale: curva U magenta, parábola tracejada azul-gelo encostada no fundo; chave GEO "curvatura = U''(x₀)" | B2-1, B2-2 |
| D5 | "de perto todo vale é parábola" | janela de zoom que fecha sobre o fundo em três passos (×1, ×4, ×16): a curva e a parábola se separam menos a cada passo até coincidirem na espessura do traço | B2-3 |
| D6 | conta no arame, `ω² = g h''(x₀)` | arame aço com o perfil da tigela torta, conta rosa deslizando; o gráfico de U ao lado é o mesmo desenho (U = mgh) | B2-4 |
| D7 | duas curvaturas | Three.js: tigela vista de cima com o traço do gelo (Lissajous 3:2) e os dois cortes principais em 2D ao lado | B2-5 |
| D8 | `ω² = U''(q₀)/M_ef` | tabela pequena com 5 ícones (bloco, pêndulo, régua, disco, tubo) e a receita | B3-1 |
| D9 | U(θ) × parábola | gráfico U(θ) de −π a π sobre a retícula com a parábola tracejada; diferença hachurada clara | B3-2 |
| D10 | equilíbrio instável e separatriz | U(θ) periódico de −2π a 2π com as retas E < 2mgL, E = 2mgL, E > 2mgL; pêndulo de haste ao lado em três estados (oscila, para no topo, gira) | B3-3, B3-4 |
| D11 | Lennard-Jones, R₀, U₀ | dois átomos (esferas aço com borda rosa) ligados por uma mola fina azul-gelo; gráfico U(r) com a parede, o poço e o platô; R₀ e −U₀ marcados | B4-1, B4-2 |
| D12 | massa reduzida | os dois átomos se mexendo em oposição com o CM ⊕ parado; depois um átomo de massa μ ligado a uma parede, oscilando igual | B4-3 |
| D13 | anarmonicidade | o poço de Lennard-Jones com três níveis de E: o segmento entre os pontos de inversão e o ponto médio ⟨r⟩ (laranja) que se desloca para a direita | B5-1 |
| D14 | vale achatado | massa entre duas molas horizontais, deslocamento vertical; gráfico U(y) achatado (quártico) ao lado de uma parábola | B5-2 |
| D15 | k_ef = k − k_sup | haste do microscópio com a ponta sobre uma superfície de átomos; o poço da ponta (parábola azul-gelo) somado ao poço da superfície (curva magenta) dá uma parábola mais aberta | B5-3 |

## 5. Storyboard âncora por âncora

Formato do EP. 01–03: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado. Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Fala: θ **"téta"**, ω **"ômega"**, φ "phi", λ "lâmbda"; sempre o nome da grandeza ("a energia potencial", "a posição de equilíbrio", "a curvatura do fundo", "a profundidade do poço", "a distância de equilíbrio", "a massa reduzida"); nunca a letra solta.

**Coluna padrão:** alinhada à esquerda em x = +0,6 u, até x ≤ +7,6 u; linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u, nunca apertar). Mais de 8 linhas: a coluna sobe e as de cima somem (ficam as últimas 3). **Painel padrão do gráfico:** eixos com origem em cruzamento inteiro da retícula, à esquerda (x de −7 a −1), em cima da retícula, sem grade própria; escala em 1 u ou 0,5 u.

---

### H1 · por que o fundo de todo vale vira mola?
**Tela (Three.js + Manim):** pergunta no topo `POR QUE O FUNDO DE TODO VALE VIRA MOLA?` (branco, y = 3,05). Cena Three.js em tela cheia, câmera de lado e um pouco de cima: tigela torta de aço escovado (lado direito íngreme, esquerdo suave), cubo de gelo translúcido no fundo. (1) Empurrão de leve: o gelo vai e volta 2 cm; embaixo, em Manim, o traço x(t) laranja vai se desenhando num painel (origem (−6, −2,5), 1 u = 1 s, ±0,5 u), um cosseno limpo; cronômetro violeta: `1,42 s`. (2) Corte: o gelo solto de longe no lado íngreme: vai muito mais longe no lado suave e demora lá; o traço sai torto (vales rasos e largos de um lado); cronômetro `1,69 s`. A animação integra a equação exata da conta no arame (§2.7). Cubo sem rolar.
**Gatilho de palco:** H.p1 ("Repara no traço") abre o painel x(t) e o cronômetro.
**Coluna (centrada embaixo, y = −1,6, uma linha por vez; nunca na faixa do gelo):**
- H.1 `EMPURRÃO DE LEVE: COSSENO` (branco) [ensina]
- H.2 `DE LONGE: TORTO E MAIS LENTO` (branco) [ensina]
- H.3 `E O FORMATO DA TIGELA?` (branco) [ensina]

**Fala:**
[curious] Pega uma tigela torta, de um lado mais íngreme, do outro mais raso, e coloca um cubinho de gelo lá no fundo. O gelo escorrega quase sem atrito. **Agora dá um empurrãozinho de leve.** **Repara no traço da posição no tempo:** um cosseno perfeito, igualzinho ao do bloco na mola. Uma ida e volta a cada um vírgula quatro segundos, sempre.
[thoughtful] Agora solta ele lá de longe, do lado íngreme. **Ele sobe muito mais do lado raso, fica mais tempo por lá, e o vaivém sai torto e mais lento.** Quase vinte por cento mais lento.
[curious] E o mais estranho: eu escolhi a tigela de qualquer jeito. **Torta, sem formato especial nenhum.** E mesmo assim, de leve, ela vira uma mola perfeita. Por quê? Por que o fundo de todo vale, de qualquer formato, vira mola quando a gente olha de perto?

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 04` (pequeno, turquesa) sobre `PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO` e `NESTE VÍDEO: TODO VALE, DE PERTO, É UMA PARÁBOLA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: quatro ícones pequenos em fila na altura y = 0 (bloco na mola, pêndulo, disco de torção, tubo em U; camada Three.js) com `ω² = RESTAURAÇÃO / INÉRCIA` embaixo (y = −1,5), por 4 s.
**Coluna:**
- A.1 título + `NESTE VÍDEO: TODO VALE, DE PERTO, É UMA PARÁBOLA`
- A.2 ícones + `ω² = RESTAURAÇÃO / INÉRCIA`

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje a gente vai responder por que quase tudo que vibra, vibra igual.**
[thoughtful] Até aqui, cada sistema teve o seu jeito de puxar de volta: **a mola, a gravidade no pêndulo, o fio torcido, a água no tubo.** E a frequência sempre saiu da raiz de quem puxa de volta dividido por quem resiste. Hoje a gente troca a força pela energia, e aí aparece uma regra só, que vale para todos de uma vez.

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO) com título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado (x de −3,5 a 3,5, y de −1,5 a 2,5); três linhas, uma por gatilho. Desenhinhos 2D à esquerda de cada linha (bola num vale, bola num morro, bloco na mola). No 4º gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `POR QUE TODO VALE VIRA MOLA? E QUEM É O k?`; o cartão encolhe para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1.
**Coluna (dentro do cartão):**
- R.1 `BOLA NO FUNDO DO VALE: EQUILÍBRIO ESTÁVEL` [ensina]
- R.2 `BOLA NO TOPO DO MORRO: INSTÁVEL` [ensina]
- R.3 `MHS: F = −k x (MOLA)` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `POR QUE TODO VALE VIRA MOLA? E QUEM É O k?` [ensina]

**Fala:**
[thoughtful] No ensino médio o equilíbrio aparece com uma bolinha. **Bolinha no fundo de um vale: equilíbrio estável**, você empurra e ela volta.
[thoughtful] **Bolinha no topo de um morro: instável**, qualquer sopro e ela vai embora.
[thoughtful] E o movimento harmônico simples aparece amarrado na mola: **a força é menos a constante da mola vezes o deslocamento.**
[curious] Tudo verdade. Só que ninguém conta que essas duas histórias são a mesma. **Hoje a pergunta é: por que o fundo de qualquer vale se comporta como uma mola, e quem faz o papel da constante da mola quando não tem mola nenhuma?**

---

### B1-1 · o gráfico da energia: a força é a inclinação
**Tela:** painel U(x) à esquerda: eixos com origem (−7, −2), eixo x até −0,5, eixo U até +2,5 (rótulo `U` magenta, `x` laranja). Curva magenta com dois vales (fundos em x = −5,5 e −2,5; o da direita mais fundo) e um morro entre eles, mais um trecho plano à direita (de −1,6 a −0,8). Bolinha-cursor aço com borda rosa andando pela curva; tangente branca fina de 1,2 u; seta F azul horizontal embaixo do cursor (em y = −2,6), comprimento ∝ −U', apontando morro abaixo.
**Coluna:**
- B1-1.1 `U(x): ENERGIA POTENCIAL` (2,5) [ensina]
- B1-1.2 `F = −dU/dx` (U voa da curva) (1,75) [ensina]
- B1-1.3 `INCLINAÇÃO + ⇒ F PARA TRÁS` (1,0) [ensina]
- B1-1.4 `U + CONSTANTE: MESMA FORÇA` (0,25) [ensina]

**Gatilho de palco:** B1-1.p1 ("Sempre morro abaixo") o cursor desce e para no fundo do vale da direita; no B1-1.4 a curva inteira sobe 0,5 u e as setas F não mudam.

**Fala:**
[thoughtful] Esquece um pouco a força e olha para a energia. **Toda força conservativa tem a sua energia potencial, e dá para desenhar ela como um gráfico em função da posição.** Vale, morro, trecho plano.
[thoughtful] E a força sai desse gráfico de um jeito muito simples: **a força é menos a derivada da energia potencial em relação à posição.** Em português: a força é a inclinação da curva, com o sinal trocado.
[thoughtful] Olha o cursor andando. **Onde a curva sobe para a direita, a força empurra para a esquerda; onde a curva desce, a força empurra para a direita.** **Sempre morro abaixo**, como uma bolinha numa montanha-russa.
[calm] E um detalhe que confunde muita gente: o que manda é a inclinação, não a altura. **Se eu somar uma constante na energia potencial inteira, a curva sobe toda junto e a força não muda nada.** Por isso o zero da energia potencial é uma escolha nossa.

---

### B1-2 · três equilíbrios
**Tela:** mesmo painel. Três marcadores: no fundo do vale da direita (x = −2,5), no topo do morro (x = −4,0) e no trecho plano (x = −1,2), cada um com a tangente horizontal (branca). Para cada um, um empurrãozinho: no vale a bolinha volta (setas F azuis apontando para o fundo dos dois lados); no topo ela foge (setas para fora); no plano ela fica. O cartão `ENSINO MÉDIO` volta pequeno no canto (x = 4,3, y = −1,6, escala 0,6) e as duas primeiras linhas ganham ✓.
**Coluna:**
- B1-2.1 `EQUILÍBRIO: dU/dx = 0` (2,5) [ensina]
- B1-2.2 `VALE: d²U/dx² > 0 ⇒ ESTÁVEL` (1,75) [ensina]
- B1-2.3 `TOPO: d²U/dx² < 0 ⇒ INSTÁVEL` (1,0) [ensina]
- B1-2.4 `PLANO: INDIFERENTE` (0,25) [ensina]
- B1-2.5 ✓ ✓ no cartão (sem linha nova) [ensina]

**Gatilho de palco:** B1-2.p1 ("como a bolinha em cima") o marcador do topo recebe o empurrão e foge pela encosta até o vale da esquerda.

**Fala:**
[thoughtful] Onde a bolinha pode ficar parada? **Onde a força é zero, ou seja, onde a curva da energia fica deitada, com derivada zero.** Tem três jeitos disso acontecer.
[thoughtful] **No fundo de um vale, a curva tem a boca para cima: derivada segunda positiva.** Empurra para um lado, a força puxa de volta; empurra para o outro, puxa de volta também. Estável.
[thoughtful] **No topo de um morro, a boca é para baixo: derivada segunda negativa.** Qualquer desvio e a força empurra ainda mais para longe. Instável, **como a bolinha em cima de uma bola de boliche**, ou um equilibrista que precisa corrigir o tempo todo.
[calm] **E num trecho plano a força é zero ali e em volta.** Desloca de lugar e solta: ela fica onde você deixou. Equilíbrio indiferente, uma bolinha numa mesa.
[satisfied] **Então as duas frases do ensino médio estão certas**, e agora elas têm um critério: o sinal da derivada segunda.

---

### B1-3 · o diagrama de energia
**Tela:** só o vale da direita, ampliado (painel novo: origem (−7, −2), curva de x = −7 a −1, fundo em (−4, −1,5)). Reta E branca horizontal em y = 0,5. Pontos de inversão laranja onde E corta U (x ≈ −5,6 e −2,6); fora deles hachura cinza `U > E: PROIBIDO`. Bolinha indo e voltando entre os pontos de inversão; barra vertical ciano K entre a curva e a reta, no cursor, crescendo no fundo e zerando nas pontas.
**Coluna:**
- B1-3.1 `E = ½ m v² + U(x)` (2,5) [ensina]
- B1-3.2 `K = E − U(x) ≥ 0` (1,75) [ensina]
- B1-3.3 `v = ±√( (2/m)(E − U) )` (1,0) [mecânica]
- B1-3.p1 (palco, "a bolinha só anda onde a curva fica abaixo da reta") entram as faixas cinza `U > E: PROIBIDO` dos dois lados
- B1-3.4 `U = E: PONTO DE VOLTA` (0,25) [ensina]

**Fala:**
[thoughtful] Agora coloca energia no jogo. **Sem atrito, a energia total, cinética mais potencial, fica constante.** No gráfico ela é uma reta horizontal.
[thoughtful] E a distância vertical entre essa reta e a curva é justamente a energia cinética: **a energia total menos a potencial.** Energia cinética nunca é negativa, então **a bolinha só anda onde a curva fica abaixo da reta.** O resto é proibido.
[thoughtful] Isola a velocidade: **ela é mais ou menos a raiz de dois sobre a massa vezes a diferença.** Mais ou menos, porque passa indo e passa voltando.
[calm] **Onde a reta corta a curva, a diferença zera, a velocidade zera e a bolinha volta.** São os pontos de volta. Presa entre dois deles, ela vai e volta para sempre. Isso já é uma oscilação. A pergunta é: quando ela é harmônica?

---

### B2-1 · Taylor em volta do fundo
**Tela:** o vale do B1-3 continua à esquerda; ponto x₀ laranja no fundo com tracejado vertical; distância `x − x₀` com chave laranja embaixo. A coluna é o centro da cena.
**Coluna:**
- B2-1.1 `x = x₀ + (x − x₀)` (2,5) [ensina]
- B2-1.2 `U(x) = U(x₀) + U'(x₀)(x − x₀)` (1,75) [mecânica]
- B2-1.3 `   + ½ U''(x₀)(x − x₀)² + ⅙ U'''(x₀)(x − x₀)³ + …` (1,0) [ensina]
- B2-1.p1 (palco) chave branca fina sob os termos, decrescendo: `CADA VEZ MENORES` (0,55, 19 px)
- B2-1.4 `U'(x₀) = 0` (0,25) [mecânica]
- B2-1.p2 (palco) o termo linear da linha B2-1.2 é riscado e some por glyph map; as linhas fecham o espaço
- B2-1.5 `U(x) ≈ U(x₀) + ½ U''(x₀)(x − x₀)²` (−0,5) [ensina]

**Fala:**
[thoughtful] Para descobrir o formato do fundo, a gente usa a ferramenta que o cálculo dá para olhar uma função de perto: a série de Taylor. **Chama de posição de equilíbrio o ponto do fundo, e mede tudo a partir dele.**
[thoughtful] **A energia perto do fundo é o valor no fundo, mais a derivada primeira vezes o afastamento**, **mais metade da derivada segunda vezes o afastamento ao quadrado, mais um sexto da derivada terceira vezes o afastamento ao cubo**, e assim por diante. **Cada termo é menor que o anterior quando o afastamento é pequeno**: um décimo ao quadrado vira um centésimo, ao cubo vira um milésimo.
[thoughtful, emphatic] **Só que no fundo do vale a derivada primeira é zero**, é a condição de equilíbrio. **Então o termo linear simplesmente some.**
[thoughtful] **O que sobra, para afastamento pequeno: a energia no fundo, mais metade da derivada segunda vezes o afastamento ao quadrado.** Repara na forma disso. Uma constante, mais alguma coisa vezes um quadrado. Isso é uma parábola.

---

### B2-2 · a mola escondida
**Tela:** no vale, a parábola osculadora tracejada azul-gelo nasce do fundo e encosta na curva magenta. Chave GEO no fundo: `CURVATURA`. O cartão `ENSINO MÉDIO` volta pequeno com `F = −k x` e ganha ✓ no gatilho B2-2.3, quando a lei de Hooke aparece na coluna (o k azul-gelo voa de `k_ef = U''(x₀)` para o cartão). Ao lado do vale, um bloco pequeno numa mola (camada Three.js, x de −6,5 a −4, y = 1,2) começa a oscilar em fase com a bolinha do vale.
**Coluna (a coluna do B2-1 sobe; ficam B2-1.5 em 2,5):**
- B2-2.1 `U(x) ≈ U(x₀) + ½ k_ef (x − x₀)²` (1,75) [ensina]
- B2-2.2 `k_ef = U''(x₀)` (U'' magenta = k_ef azul-gelo) (1,0) [ensina]
- B2-2.3 `F = −dU/dx ≈ −U''(x₀)(x − x₀)` (0,25) [mecânica]
- B2-2.4 `m ẍ = −U''(x₀)(x − x₀)` (−0,5) [mecânica]
- B2-2.5 `ω = √( U''(x₀) / m )` (−1,25) [ensina]

**Fala:**
[thoughtful] Compara com a energia da mola: metade da constante vezes o deslocamento ao quadrado. Tirando a constante do fundo, que não muda a força, é a mesma forma. **Então dá para escrever a energia do fundo como a de uma mola, com uma constante efetiva no lugar.**
[thoughtful, emphatic] **E quem é essa constante? A derivada segunda da energia potencial no fundo, que é a curvatura do vale.** Vale apertado, curvatura grande, mola dura. Vale aberto, curvatura pequena, mola mole.
[thoughtful] Confere pela força: **menos a derivada da parábola dá menos a curvatura vezes o afastamento.** É a lei de Hooke, nascendo sozinha, sem mola nenhuma. E o cartão do ensino médio ganha o certinho: a constante da mola naquela fórmula é a curvatura.
[thoughtful] **Segunda lei de Newton:** massa vezes aceleração igual a menos a curvatura vezes o afastamento. É a equação do movimento harmônico simples, que a gente já sabe resolver.
[calm, satisfied] **E a frequência angular sai direto: ômega é a raiz da curvatura do fundo sobre a massa.** Essa é a frase do vídeo.

---

### B2-3 · de perto, todo vale é parábola
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 (entra no B2-3.p3). Uma janela quadrada (moldura turquesa clara `#8CFFD2`) fecha três vezes sobre o fundo do vale da tigela torta (curva assimétrica magenta e parábola azul-gelo); a cada passo a janela é ampliada no painel da direita (x de 1 a 7, y de −2 a 2): ×1 as duas curvas se separam claramente nas bordas, ×4 quase nada, ×16 coincidem na espessura do traço. Rótulos `×1`, `×4`, `×16` brancos.
**Coluna (abaixo do painel, centrada em x = 4):**
- B2-3.p0 (palco, "Olha o que acontece") a janela ×1 aparece sobre o fundo e o painel da direita mostra a ampliação
- B2-3.p1 (palco, "Aproxima quatro vezes") janela ×4
- B2-3.p2 (palco, "Aproxima dezesseis") janela ×16
- B2-3.p3 (palco, "não existe vale") entra o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05)
- B2-3.1 `DE PERTO: PARÁBOLA ⇒ QUASE TUDO VIBRA IGUAL` (−2,6) [ensina]
- B2-3.2 `PEQUENO: |x − x₀| ≪ 3U''/|U'''|` (−3,2) [ensina]

**Fala:**
[curious] **Olha o que acontece quando a gente aproxima o fundo de um vale torto, bem torto.** De longe, a curva e a parábola são bem diferentes. **Aproxima quatro vezes**, já quase não dá para separar. **Aproxima dezesseis**, viraram a mesma linha.
[thoughtful] É isso que o ensino médio não conta: **não existe vale que, de perto, não seja uma parábola.** Qualquer curva lisa com curvatura diferente de zero no fundo, olhada perto o bastante, só mostra essa parábola. **Por isso quase tudo que vibra pouco vibra igual**: a corda do violão, o prédio no vento, o átomo no cristal.
[thoughtful] E "de perto" quer dizer quanto? **O afastamento tem que ser pequeno comparado com a distância em que a curvatura começa a mudar, que é a razão entre a derivada segunda e a terceira.** Não existe "pequeno" absoluto. É pequeno para aquele vale.

---

### B2-4 · a conta no arame
**Tela:** painel esquerdo: arame aço com o perfil da tigela torta (`h(x) = x²/2R + c x³`, escala 1 u = 0,1 m, fundo em (−4, −2), x de −8 a 0 → −0,4 m a +0,4 m), conta rosa deslizando com amplitude pequena. Ao lado da conta, chave GEO `h(x)` (altura). Por cima, em magenta e com alfa 50 %, a curva U = m g h(x) do mesmo formato (o arame é o gráfico). Depois a curva troca por um arco de circunferência (calha redonda de raio 0,50 m, cinza tracejado) que encosta no mesmo fundo, e um pêndulo fantasma de comprimento R (fio tracejado GEO preso no centro da calha (−4, 3)) oscila junto com a conta.
**Coluna:**
- B2-4.1 `U = m g h(x)` (2,5) [ensina]
- B2-4.2 `K = ½ m (1 + h'²) ẋ²` (1,75) [ensina]
- B2-4.2b `≈ ½ m ẋ²` (continua a mesma linha) [ensina]
- B2-4.3 `U'' = m g h''(x₀)` (1,0) [mecânica]
- B2-4.4 `ω² = m g h''(x₀) / m = g h''(x₀)` (glyph map: os dois m somem) (0,25) [mecânica]
- B2-4.5 `CALHA DE RAIO R: h''(0) = 1/R ⇒ ω² = g/R` (−0,5) [ensina]
- B2-4.p1 (palco, "Olha o pêndulo fantasma") pêndulo fantasma de comprimento R oscila junto com a conta
- B2-4.6 `R = 0,50 m: T = 2π √(0,50/9,8) = 1,42 s` (−1,25) [mecânica]
- B2-4.p2 (palco, "a minha tigela torta") o perfil torto volta por cima da calha: os dois fundos coincidem

**Fala:**
[thoughtful] Vamos testar a frase no gelo da tigela. Para ficar num plano, troca o gelo por uma continha que desliza sem atrito num arame dobrado no formato do fundo da tigela. **A energia potencial é peso vezes altura, então o gráfico da energia tem o formato do próprio arame.**
[thoughtful] **A energia cinética tem um detalhe:** a conta anda na horizontal e na vertical, e isso põe na parcela horizontal um fator de um mais a inclinação ao quadrado. Mas no fundo a inclinação é zero, e **para desvio pequeno esse fator vira um.**
[thoughtful] **A curvatura da energia é peso vezes a curvatura do arame.** **Divide pela massa e a massa cancela: ômega ao quadrado é a gravidade vezes a curvatura do arame no fundo.** Só isso. O resto do formato não entra.
[thoughtful] Agora pega uma calha redonda de raio fixo. **A curvatura do fundo de um círculo é um sobre o raio, então ômega ao quadrado é a gravidade sobre o raio.** **Olha o pêndulo fantasma:** é exatamente a fórmula de um pêndulo com fio do tamanho do raio. A continha na calha é um pêndulo sem fio.
[calm] **Raio de cinquenta centímetros: período de um vírgula quatro segundos.** **E a minha tigela torta tem a mesma curvatura no fundo**, por isso o gelo, de leve, tinha o mesmo período de um vírgula quatro segundos do começo do vídeo.

---

### B2-5 · a tigela de verdade (Three.js)
**Tela:** Three.js, a tigela do H1 vista de cima em três-quartos, câmera parando de cima (ortogonal ao fundo) no 2º gatilho. Duas linhas finas pelo fundo, nos eixos principais (laranja-claro x, laranja-escuro y, cores da superposição). O gelo, empurrado na diagonal, desenha no fundo um traço fino laranja que fecha uma figura de Lissajous 3:2. Em Manim à direita (coluna).
**Coluna:**
- B2-5.1 `DUAS CURVATURAS: 1/R_x E 1/R_y` (2,5) [ensina]
- B2-5.2 `ω_x² = g/R_x   ω_y² = g/R_y` (1,75) [mecânica]
- B2-5.3 `R_x = 0,50 m: 1,42 s   R_y = 0,22 m: 0,95 s` (1,0) [mecânica]
- B2-5.4 `RAZÃO 3 : 2 ⇒ LISSAJOUS` (0,25) [ensina]

**Fala:**
[curious] E a tigela de verdade não é um arame, ela tem duas direções. **O fundo de uma tigela, de perto, é uma parábola em cada direção, com uma curvatura em cada uma.**
[thoughtful] Então são duas molas: **uma frequência para o vaivém comprido e outra para o vaivém curto.** **Nessa tigela, o raio comprido é o de cinquenta centímetros do arame e o curto é de vinte e dois, e dão um segundo e quatro e menos de um segundo.**
[happy] **A razão é três para dois, e o gelo, empurrado na diagonal, desenha uma figura de Lissajous no fundo.** Duas oscilações perpendiculares saindo de um vale só.

---

### B3-1 · a receita pela energia
**Tela:** tela limpa (retícula); à esquerda, cinco ícones em coluna (camada Three.js, x = −6, y = 2,0; 1,0; 0,0; −1,0; −2,0): bloco na mola, pêndulo, régua pendurada, disco de torção, tubo em U; ao lado de cada ícone, na hora em que a fala cita, a coordenada (`x`, `θ`, `θ`, `θ`, `z`) e a fração `U''/M_ef` com o resultado (`k/m`, `g/L`, `mgd/I`, `κ/I`, `2g/l`). Depois, um sexto ícone: mola vertical com bloco pendurado (x = −2,5, y = 0), com o comprimento natural tracejado e o novo fundo `y₀ = mg/k`.
**Coluna:**
- B3-1.1 `E = ½ M_ef q̇² + U(q)` (2,5) [ensina]
- B3-1.2 `ω² = U''(q₀) / M_ef` (1,75) [ensina]
- B3-1.p1 (palco, "E ela devolve") os cinco resultados escrevem-se ao lado dos ícones, um por vez
- B3-1.p2 (palco, "Cinco sistemas") moldura fina em volta da linha B3-1.2
- B3-1.3 `MOLA VERTICAL: U = ½ k y² − m g y` (1,0) [mecânica]
- B3-1.4 `dU/dy = 0 ⇒ y₀ = mg/k;  U''(y₀) = k` (0,25) [mecânica]

**Fala:**
[thoughtful] A receita fica ainda mais geral. A coordenada nem precisa ser uma posição: pode ser um ângulo, um nível de água, uma distância entre átomos. **Se a energia é metade de uma inércia efetiva vezes a velocidade dessa coordenada ao quadrado, mais uma energia potencial dela**, **então ômega ao quadrado é a curvatura da energia potencial no fundo dividida pela inércia efetiva.**
[thoughtful] **E ela devolve tudo o que a gente já sabe:** o bloco na mola, o pêndulo simples, o pêndulo físico, o fio torcido, a água no tubo. **Cinco sistemas, uma receita.**
[thoughtful] Um teste rápido: o bloco pendurado numa mola vertical. **A energia é a da mola menos a do peso, porque o bloco desce.** **A derivada zera mais embaixo, no ponto em que a mola segura o peso, mas a derivada segunda continua sendo a constante da mola.** A gravidade só muda onde fica o fundo do vale; a curvatura é a mesma, e o período também.

---

### B3-2 · o pêndulo pela energia
**Tela:** pêndulo (camada Three.js, pivô em (−4, 3), L = 3 u, bolinha aço com borda rosa) à esquerda alta, oscilando ±25°; embaixo, painel U(θ): origem (−4, −3), eixo θ de −3,14 a 3,14 em 1 u = 1 rad (de −7,14 a −0,86), eixo U até +2 (escala 1 u = mgL). Curva U(θ) magenta e parábola ½θ² tracejada azul-gelo; entre as duas, hachura clara. Em θ = 70° (1,22 rad), duas setinhas verticais mostrando a altura de cada uma (88 %).
**Coluna:**
- B3-2.1 `U(θ) = m g L (1 − cos θ)` (2,5) [ensina]
- B3-2.2 `M_ef = m L²` (1,75) [ensina]
- B3-2.3 `U''(0) = m g L cos 0 = m g L` (1,0) [mecânica]
- B3-2.4 `ω² = m g L / (m L²) = g/L` (glyph map: m e um L somem) (0,25) [mecânica]
- B3-2.5 `1 − cos θ ≤ θ²/2: U ABAIXO DA PARÁBOLA` (−0,5) [ensina]

**Fala:**
[thoughtful] Agora o teste de verdade: o pêndulo, sem desenhar nenhuma força. **A energia potencial é peso vezes a altura que a bolinha sobe, e essa altura é o comprimento do fio vezes um menos o cosseno de téta.**
[thoughtful] **A inércia efetiva, para a coordenada téta, é a massa vezes o comprimento do fio ao quadrado**, porque a velocidade da bolinha é o comprimento do fio vezes a velocidade angular.
[thoughtful] **A derivada segunda de um menos o cosseno, em zero, dá um, e a curvatura é peso vezes comprimento do fio.** **Divide pela inércia efetiva, a massa cancela, um comprimento cancela, e sobra a gravidade sobre o comprimento do fio.** A mesma resposta que a gente achou pela força, por um caminho completamente diferente.
[thoughtful, emphatic] E o gráfico mostra uma coisa a mais. **Um menos o cosseno é sempre menor que metade de téta ao quadrado: a curva fica abaixo da parábola.** O vale real é mais aberto que a parábola, puxa mais fraco, e por isso o período do pêndulo cresce quando a amplitude cresce. Em setenta graus a curva está em oitenta e oito por cento da parábola.

---

### B3-3 · o topo: curvatura negativa
**Tela:** o painel U(θ) se estende (escala 0,5 u = 1 rad, de −2π a 2π, x de −7,14 a +... centrado em (−4, −3) com θ = ±π marcados): agora é periódico, vales em 0 e ±2π, topos em ±π. O pêndulo troca o fio por uma haste rígida (cinza mais grosso) e é posto quase em pé, θ = 179°: começa a cair devagar e acelera (exponencial). Marcador no topo do gráfico.
**Coluna:**
- B3-3.1 `θ = π: dU/dθ = 0, U''(π) = −m g L < 0` (2,5) [mecânica]
- B3-3.2 `θ = π + φ:  φ̈ = + (g/L) φ` (1,75) [mecânica]
- B3-3.3 `φ ∝ e^{√(g/L) t}` (1,0) [ensina]
- B3-3.4 `L = 1 m: ×e A CADA 0,32 s` (0,25) [mecânica]

**Fala:**
[thoughtful] O mesmo gráfico tem um topo, em téta igual a pi, o pêndulo em pé. **Lá a derivada é zero, então é equilíbrio, mas a curvatura é negativa: menos peso vezes comprimento do fio.**
[thoughtful] O que a receita faz com curvatura negativa? **Chamando de phi o pequeno desvio a partir do topo, a equação fica com o sinal trocado: a aceleração tem o mesmo sinal do desvio.** Ela não puxa de volta, ela empurra para longe.
[thoughtful, emphatic] **E a solução deixa de ser cosseno e vira exponencial.** Ômega ao quadrado negativo não dá oscilação, dá fuga.
[calm] **Com um metro de haste, o desvio se multiplica por dois vírgula sete a cada trinta e dois centésimos de segundo.** Um milímetro de erro vira um palmo em menos de dois segundos. É por isso que ninguém consegue deixar um lápis em pé na ponta.

---

### B3-4 · o pêndulo que dá a volta
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05). Painel U(θ) periódico com três retas: E₁ (abaixo de 2mgL, branco), E₀ = 2mgL (turquesa, tocando os topos), E₂ (acima, branco). Para cada uma, o pêndulo de haste ao lado (pivô (−4, 2), L = 1,5 u): com E₁ oscila; com E₀ sobe e vai parando no topo, cada vez mais devagar; com E₂ gira sem parar. Pontos de inversão laranja em E₁.
**Coluna:**
- B3-4.1 `NO TOPO: E₀ = U(π) = 2 m g L` (2,5) [mecânica]
- B3-4.2 `E < 2mgL: OSCILA` (1,75) [ensina]
- B3-4.3 `E > 2mgL: DÁ A VOLTA` (1,0) [ensina]
- B3-4.p1 (palco, "É o balanço") rótulo `HASTE RÍGIDA` (GEO, 19 px) ao lado do pêndulo que gira
- B3-4.4 `½ m v² > 2 m g L ⇒ v > √(4gL) = 6,26 m/s` (0,25) [mecânica]
- B3-4.5 `E = 2mgL: PERÍODO → ∞` (−0,5) [ensina]

**Fala:**
[thoughtful] O diagrama de energia agora conta a história inteira do pêndulo. **No topo, a energia potencial vale duas vezes peso vezes comprimento.** Essa é a linha divisória.
[thoughtful] **Com energia menor que isso, a reta corta a curva em dois pontos de volta: o pêndulo oscila.**
[excited] **Com energia maior, a reta passa por cima de todos os morros: não tem ponto de volta.** O pêndulo dá a volta completa e continua girando, sempre no mesmo sentido. **É o balanço do parque dando a volta por cima.** Para esse limite valer, precisa de haste rígida: passando devagar assim, um fio afrouxaria antes do topo.
[thoughtful] **De quanto precisa? A energia cinética lá embaixo tem que passar de duas vezes peso vezes comprimento.** Para um metro, mais de seis metros por segundo.
[calm] **E bem em cima da linha divisória, ele sobe, sobe, cada vez mais devagar, e leva um tempo infinito para chegar no topo.** O período cresce sem limite. É a fronteira entre balançar e girar.

---

### B4-1 · dois átomos: o poço de Lennard-Jones
**Tela:** à esquerda alta, dois átomos (camada Three.js: esferas aço com borda rosa de raio 0,35 u em (−6, 2) e (−3,5, 2)) ligados por uma mola fina azul-gelo tracejada, distância r laranja com chave. Painel U(r) embaixo: origem (−7, 0), eixo r até −0,5 (1 u = 0,25 R₀, R₀ em x = −3), eixo U de −2,4 a +1,5 (1 u = 0,5 U₀; −U₀ em y = −2). Curva magenta com a parede à esquerda (cortada em y = 1,5), o poço e o platô em zero. Linhas tracejadas em R₀ (laranja) e −U₀ (magenta). A distância dos átomos acompanha um cursor que percorre a curva.
**Coluna:**
- B4-1.1 `U(r) = U₀ [ (R₀/r)¹² − 2 (R₀/r)⁶ ]` (2,5) [ensina]
- B4-1.2 `(R₀/r)¹²: REPULSÃO DE PERTO` (1,75) [ensina]
- B4-1.3 `−2 (R₀/r)⁶: ATRAÇÃO DE LONGE` (1,0) [ensina]
- B4-1.4 `U(R₀) = −U₀ (FUNDO);  U(∞) = 0` (0,25) [mecânica]

**Fala:**
[curious] Agora o vale mais importante da natureza: o que segura dois átomos numa molécula. **Os físicos descrevem essa energia com uma fórmula chamada potencial de Lennard-Jones.**
[thoughtful] **Ela tem um termo com potência doze, que explode quando os átomos chegam muito perto: é a repulsão das nuvens de elétrons, a parede do gráfico.**
[thoughtful] **E um termo com potência seis e sinal de menos, a atração fraca entre os átomos quando estão afastados.** É a mesma atração que segura uma lagartixa na parede.
[calm] **No meio, um poço. O fundo fica na distância de equilíbrio, com energia igual a menos a profundidade do poço, e lá longe a energia vai a zero.** Essa profundidade é a energia que você precisa dar para separar os dois átomos de vez. Entre a parede e o platô, os átomos vibram.

---

### B4-2 · a curvatura do fundo
**Tela:** o painel continua; parábola osculadora azul-gelo tracejada no fundo do poço. Coluna é o centro.
**Coluna:**
- B4-2.1 `U' = U₀ ( −12 R₀¹²/r¹³ + 12 R₀⁶/r⁷ )` (2,5) [mecânica]
- B4-2.2 `U'(R₀) = U₀ (−12 + 12)/R₀ = 0  ✓ FUNDO` (1,75) [mecânica]
- B4-2.3 `U'' = U₀ ( 156 R₀¹²/r¹⁴ − 84 R₀⁶/r⁸ )` (1,0) [mecânica]
- B4-2.4 `U''(R₀) = (156 − 84) U₀/R₀² = 72 U₀/R₀²` (0,25) [mecânica]
- B4-2.5 `k_ef = 72 U₀ / R₀²` (−0,5) [ensina]

**Fala:**
[thoughtful] Para achar a mola da molécula, é derivar duas vezes. **Na primeira derivada, a regra da potência desce os expoentes nos dois termos, e cada potência fica um grau mais forte.**
[thoughtful] **Testando em cima da distância de equilíbrio, as duas parcelas empatam com sinais opostos e a soma dá zero.** Confirma que o fundo está mesmo ali.
[thoughtful] **Deriva de novo: os expoentes descem mais uma vez e multiplicam os números que já estavam lá**, e por isso aparecem esses dois números grandes na tela.
[thoughtful] **Avaliando no fundo do poço, as frações viram um e a diferença deixa um número limpo: setenta e dois.**
[calm, satisfied] **Então a constante da mola da molécula é setenta e duas vezes a profundidade do poço sobre a distância de equilíbrio ao quadrado.** Poço fundo e átomos colados dão uma ligação dura. E repara: ninguém precisou de mola nenhuma, só da curvatura.

---

### B4-3 · os dois átomos se mexem: massa reduzida
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05). Os dois átomos (massas m₁ e m₂ rosa, um maior) com a mola azul-gelo, numa linha em y = 1; marcador ⊕ branco do centro de massa parado no meio enquanto os dois oscilam em oposição (o menor anda mais). Depois um "átomo equivalente" de massa μ preso numa parede (y = −1,5) oscilando junto, em fase com a distância entre os dois de cima.
**Coluna:**
- B4-3.1 `m₁ ẍ₁ = + k X     m₂ ẍ₂ = − k X` (2,5) [ensina]
- B4-3.2 `Ẍ = ẍ₂ − ẍ₁ = − k X (1/m₁ + 1/m₂)` (1,75) [mecânica]
- B4-3.3 `μ Ẍ = − k X,   μ = m₁ m₂ / (m₁ + m₂)` (1,0) [ensina]
- B4-3.p1 (palco, "e o centro de massa fica parado") aparece o átomo equivalente μ preso à parede (y = −1,5) oscilando em fase
- B4-3.4 `MASSAS IGUAIS: μ = m/2` (0,25) [mecânica]
- B4-3.5 `m₂ ≫ m₁ (PAREDE): μ → m₁` (−0,5) [ensina]

**Fala:**
[thoughtful] Só que numa molécula ninguém está preso na parede: os dois átomos se mexem. **Quando a ligação estica, ela puxa um átomo para um lado e o outro para o outro, com a mesma força.**
[thoughtful] O que interessa é a distância entre eles. **A aceleração dessa distância é uma aceleração menos a outra, e isso dá menos a constante vezes a deformação, vezes um sobre a primeira massa mais um sobre a segunda.**
[thoughtful, emphatic] **Isso é a equação de uma partícula só, com uma massa especial, a massa reduzida: o produto das massas sobre a soma.** O problema de dois corpos virou um oscilador de um corpo, **e o centro de massa fica parado**, como o marcador branco.
[thoughtful] **Para dois átomos iguais, a massa reduzida é metade da massa de um átomo.** Massa menor, vibração mais rápida, por um fator raiz de dois.
[calm] **E se um dos dois for muito mais pesado, a massa reduzida vira a do mais leve**: o pesado faz o papel da parede. Foi isso que a gente fez a vida inteira com o bloco na mola, sem perceber: a parede é a Terra.

---

### B4-4 · números: argônio e monóxido de carbono
**Tela:** os dois átomos de argônio (esferas aço borda rosa) e um cartão de dados à esquerda baixa (x de −7 a −1, y de −3 a −0,5): `U₀ = 1,68·10⁻²¹ J`, `R₀ = 3,82·10⁻¹⁰ m`, `m = 6,63·10⁻²⁶ kg`. Depois, uma régua de espectro na base (x de −7 a 7, y = −3,1): visível (faixa colorida fina), infravermelho (lima) com marcadores `CO ~ 2 μm (MEDIDO 4,7 μm)` e `Ar₂ ~ 0,4 mm`.
**Coluna:**
- B4-4.1 `k = 72 · 1,68·10⁻²¹ / (3,82·10⁻¹⁰)² = 0,829 N/m` (2,5) [mecânica]
- B4-4.2 `μ = m/2 = 3,32·10⁻²⁶ kg` (1,75) [mecânica]
- B4-4.3 `f = (1/2π) √(k/μ) = 7,96·10¹¹ Hz` (1,0) [mecânica]
- B4-4.p1 (palco, "Uma molécula de verdade") os átomos de argônio trocam por C e O (raios 0,28 e 0,30 u, mais próximos) e o cartão de dados troca para `D ≈ 1,6·10⁻¹⁸ J  a ≈ 1,1·10⁻¹⁰ m  μ = 6,86 u`
- B4-4.4 `CO: k ≈ 9,5·10³ N/m` (0,25) [mecânica]
- B4-4.4b `f ≈ 1,4·10¹⁴ Hz` (na mesma linha, à direita) [mecânica]
- B4-4.5 `λ = c/f ≈ 2 μm: INFRAVERMELHO` (−0,5) [ensina]

**Fala:**
[thoughtful] Vamos pôr números. Dois átomos de argônio podem formar uma molécula fraquinha. **Com a profundidade e a distância de equilíbrio medidas, a constante dá oito décimos de newton por metro.** É uma mola de brinquedo, daquelas que descem escada.
[thoughtful] **A massa reduzida é metade da massa de um átomo de argônio.** **E a frequência sai quase oitocentos bilhões de vibrações por segundo.** Mesmo fraquinha, a ligação vibra num ritmo absurdo, porque a massa de um átomo é minúscula.
[thoughtful] **Uma molécula de verdade, como o monóxido de carbono**, tem um poço muito mais fundo e átomos mais próximos. **A mola fica dez mil vezes mais dura**, **e a frequência vai a uns cento e quarenta trilhões de vibrações por segundo.**
[curious, emphatic] **E é aí que a coisa fica bonita: luz com essa frequência tem comprimento de onda de uns dois micrômetros, é infravermelho.** A medida real é quatro vírgula sete, então a ordem de grandeza bate; a diferença vem de usar Lennard-Jones numa ligação química, que tem um poço mais aberto. Mas a ideia é exatamente essa: as moléculas vibram no infravermelho, absorvem infravermelho, e é assim que um laboratório identifica uma molécula pela luz que ela engole. É também por isso que alguns gases seguram calor na atmosfera.

---

### B5-1 · o vale torto: termo cúbico e dilatação
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05). Painel U(r) do B4-1 ampliado no poço (origem (−7, −2,5), r de 0,9 a 1,3 R₀ em 1 u = 0,05 R₀... eixo até x = 1; U de −U₀ a −0,4 U₀ em 1 u = 0,1 U₀ → topo em y = 3,5 recortado em 2,6). Três retas E (−0,99, −0,90, −0,70 U₀), cada uma com o segmento entre os pontos de inversão (laranja) e o ponto médio ⟨r⟩ (bolinha laranja cheia) andando para a direita a cada nível; uma seta laranja fina liga os três pontos médios. Parábola tracejada azul-gelo para comparação (simétrica: o ponto médio dela ficaria parado em R₀).
**Coluna (x = 1,6, à direita do painel):**
- B5-1.1 `U ≈ −U₀ + 36 U₀ x²/R₀² − 252 U₀ x³/R₀³` (2,5) [mecânica], com a sublinha GEO `x = r − R₀` (2,05, mesmo gatilho)
- B5-1.2 `CÚBICO < 0: ESTICAR É MAIS FÁCIL` (1,75) [ensina]
- B5-1.3 `MAIS ENERGIA ⇒ ⟨r⟩ MAIOR` (1,0) [ensina]
- B5-1.4 `⟨r⟩: 1,0015 R₀ → 1,016 R₀ → 1,054 R₀` (0,25) [mecânica]
- B5-1.5 `⇒ DILATAÇÃO TÉRMICA` (−0,5) [ensina]

**Fala:**
[thoughtful] Até aqui a gente jogou fora o termo cúbico de propósito. Agora vamos olhar para ele, porque é ele que guarda o que a parábola esquece. **Abrindo o poço de Lennard-Jones em torno do fundo, o termo cúbico aparece com sinal negativo e um coeficiente bem grande.**
[thoughtful] **O sinal de menos diz: para o lado de esticar, o poço é mais mole; para o lado de comprimir, mais duro. Os átomos se afastam mais do que se aproximam**, como o gelo na tigela torta.
[thoughtful, emphatic] **Então, quanto mais energia de vibração, mais a distância média entre os átomos escorrega para fora.** **Olha os três níveis subindo no gráfico: a média sai de menos de dois décimos de por cento acima da distância de equilíbrio e passa de cinco por cento.**
[excited] E mais temperatura significa mais energia de vibração. **Esquentar um sólido aumenta a distância média entre os átomos: isso é a dilatação térmica.** Num vale que fosse parábola perfeita, o trilho do trem não precisaria de folga, porque a média nunca sairia do lugar. É o vale torto que dilata a ponte. E de bônus: o poço amolece, então o período cresce com a energia, igual ao gelo solto de longe e ao pêndulo em ângulo grande.

---

### B5-2 · o vale achatado: quando U'' = 0
**Tela:** à esquerda, massa (bloco aço com borda rosa) no meio de duas molas horizontais presas em paredes a x = −7 e x = −1 (centro em (−4, 1)), sem tensão; a massa desloca na vertical y laranja. Embaixo, painel U(y): origem (−4, −2,5), eixo y de −1,5 a 1,5 (horizontal), U até +1. Curva U ∝ y⁴ magenta (fundo achatado) e, para comparação, uma parábola tracejada. Depois as molas ganham pré-tensão (paredes se afastam 0,5 u e as molas esticam): a curva troca de forma e ganha fundo de parábola.
**Coluna:**
- B5-2.1 `U = k ( √(a² + y²) − a )²` (2,5) [mecânica]
- B5-2.2 `≈ k y⁴ / (4a²);   U''(0) = 0` (1,75) [mecânica]
- B5-2.3 `F ∝ −y³: NÃO É MHS (T ∝ 1/A)` (1,0) [ensina]
- B5-2.4 `PRÉ-ESTICADAS: U''(0) = 2k (1 − l₀/a) > 0` (0,25) [mecânica]

**Fala:**
[curious] E existe vale sem parábola? Existe. Pega uma massa no meio de duas molas, deitadas numa mesa lisa, **com as molas no comprimento natural, sem tensão nenhuma, e puxa a massa de lado, na perpendicular.** Cada mola estica pela diagonal, e como são duas molas iguais, as duas energias se somam.
[thoughtful] **Para desvio pequeno, a energia cresce com a quarta potência do desvio, e a curvatura no fundo é zero.** O vale é achatado.
[thoughtful] Sem curvatura, não tem mola efetiva. **A força restauradora cresce com o cubo do desvio, e o período depende da amplitude: quanto menor o empurrão, mais lento o vaivém.** Isso não é movimento harmônico simples, nem de perto.
[calm] **Agora estica as molas antes de prender: a curvatura no fundo fica positiva e a parábola volta.** É exatamente o que a gente faz ao afinar um violão: tensão na corda é curvatura no fundo do vale, e curvatura é frequência.

---

### B5-3 · medir a curvatura: o microscópio de força atômica
**Tela:** à esquerda, haste do microscópio (régua fina aço presa num bloco à esquerda, x de −7 a −3, y = 1) com a ponta (cone pequeno) sobre uma fileira de átomos (esferas pequenas aço, y = −0,5), a ponta oscilando na vertical. Embaixo, painel: parábola azul-gelo da haste + curva magenta da superfície (curvatura negativa) = parábola mais aberta (branca). Leitura de frequência violeta: `100 000 Hz → 99 750 Hz`.
**Coluna:**
- B5-3.1 `k_ef = k − k_sup` (2,5) [ensina]
- B5-3.2 `f = f₀ √(1 − k_sup/k)` (1,75) [mecânica]
- B5-3.3 `k = 1000 N/m, k_sup = 5 N/m: −0,25 % (−250 Hz)` (1,0) [mecânica]

**Fala:**
[curious] E dá para virar a frase do vídeo ao contrário: medir a frequência para descobrir a curvatura. É assim que funciona o microscópio de força atômica, que enxerga átomo por átomo. **A ponta fica numa hastezinha que vibra como uma mola, e quando chega perto da amostra, a atração da superfície, que cresce quando a ponta se aproxima, soma uma curvatura negativa na energia.**
[thoughtful] **As curvaturas se somam, a mola efetiva amolece e a frequência cai.**
[thoughtful] **Com uma haste de mil newtons por metro e uma superfície que tira cinco, a frequência cai um quarto de por cento: duzentos e cinquenta hertz em cem mil.** Pouco, mas mensurável. Varrendo a amostra e anotando a frequência ponto a ponto, o aparelho desenha a superfície.

---

### S1 · síntese
**Tela:** limpa (retícula). Três vales pequenos lado a lado em y = 1 (x = −5, 0, 5): vale (U'' > 0, bolinha oscilando), topo (U'' < 0, bolinha fugindo), plano/achatado (U'' = 0). Embaixo, a frase.
**Coluna (centro):**
- S.1 `k_ef = U''(x₀)` (−0,75)
- S.2 `ω² = U''(q₀) / M_ef` (−1,5)
- S.3 `> 0 OSCILA · < 0 FOGE · = 0 NÃO É MHS` (−2,25)

**Fala:**
[calm, satisfied] Então a resposta da pergunta do começo: o fundo de todo vale com curvatura vira mola porque, de perto, ele é uma parábola. **E a constante dessa mola é a curvatura do fundo, a derivada segunda da energia potencial.** **Ômega ao quadrado é essa curvatura dividida pela inércia**, seja a coordenada uma posição, um ângulo ou a distância entre dois átomos. **Curvatura positiva oscila, curvatura negativa foge, curvatura zero não é harmônico.** E o resto da série de Taylor é o que deixa o mundo interessante: o vale torto que dilata o trilho e o vale que amolece e deixa o pêndulo em ângulo grande mais lento.

---

### S2 · CTA e gancho
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): duas calhas circulares iguais lado a lado (camada Three.js, centros em x = −3,5 e +3,5, y = −0,5, raio 2 u), na da esquerda a conta deslizando, na da direita uma bolinha de verdade **rolando** (faixa pintada mostra o giro), as duas soltas juntas; a da direita vai ficando para trás. Pergunta `E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?` (y = 2,6) e cartão `PRÓXIMO VÍDEO: EXERCÍCIOS DO MÓDULO` (y = −2,6). A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se hoje você entendeu por que quase tudo vibra igual, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que movimento harmônico simples é coisa de mola.
[curious] E fica um desafio. A continha na calha deslizava sem girar. **Agora troca por uma bolinha de verdade, que rola sem escorregar.** Mesma calha, mesmo raio, mesma curvatura no fundo. Ela oscila no mesmo ritmo? Repara que uma vai ficando para trás. No próximo vídeo, os exercícios do módulo, a gente descobre por quê.
[happy] Até a próxima!

## 6. Ficha (proposta para `videos_longos/yt_0076_pequenas_oscilacoes_minimo/ficha.md`)

```
id: yt_0076
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.1-T4
modulo: 2.1 Movimento harmônico simples
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 3, §3.1, §3.3(b), (d), (e); Moysés vol. 1 (5ª ed.), cap. 6, §6.4–6.6; Sears e Zemansky, Física Universitária vol. 1 (14ª ed.), §7.5; vol. 2 (14ª ed.), cap. 13, §13.4 (vibrações das moléculas, Exemplo 13.7) e problemas 13.94–13.96. Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 04 · PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO
abertura: gancho de episódio (paga "POR QUE O FUNDO DE TODO VALE VIRA MOLA?": gelo na tigela torta, leve = cosseno, de longe = torto e 19 % mais lento) + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B1-2 e B2-2; selo no B2-3, B3-4, B4-3, B5-1)
título: PEQUENAS OSCILAÇÕES EM TORNO DE UM MÍNIMO
pergunta narrativa: por que o fundo de todo vale, de qualquer formato, vira uma mola quando o desvio é pequeno?
pergunta_central: qual é a frequência das pequenas oscilações em torno de um mínimo de U(x), de onde ela vem, e o que acontece no topo, no vale achatado e no vale torto?
pre_requisitos: equação do MHS e sua solução; energia potencial e F = −dU/dx; conservação da energia; derivadas até a terceira; série de Taylor (uma linha); pêndulo simples
payoff_principal: F = −dU/dx; critério de equilíbrio pelo sinal de U''; diagrama de energia; U ≈ U(x₀) + ½U''(x₀)(x − x₀)²; k_ef = U''(x₀); ω = √(U''(x₀)/m); ω² = U''(q₀)/M_ef; conta no arame ω² = g h''(x₀); pêndulo por U(θ); instável = exponencial; E = 2mgL separatriz; Lennard-Jones k = 72U₀/R₀²; massa reduzida; anarmonicidade e dilatação; U'' = 0 não é MHS; AFM k_ef = k − k_sup
aplicações/exemplos: gelo na tigela torta (1,42 s; solto de 30 cm 1,69 s); calha de 0,50 m (1,42 s; = pêndulo de 0,50 m); mesma tigela de lado (Rx 0,50 m, Ry 0,22 m: 1,42 s e 0,95 s, Lissajous 3:2); mola vertical; pêndulo (88 % da parábola em 70°); lápis em pé (×e a cada 0,32 s); balanço que dá a volta (6,26 m/s em 1 m); Ar₂ (0,829 N/m, 7,96·10¹¹ Hz); CO (9,5·10³ N/m, 1,4·10¹⁴ Hz, infravermelho, medido 4,7 μm); dilatação térmica; massa entre molas frouxas; afinação do violão; microscópio de força atômica (−0,25 %)
duracao_alvo: ≈ 19:16 (3 palavras/s; versão completa)
3d_threejs: tigela torta com cubo de gelo (H1 de lado com traço x(t); B2-5 de cima com Lissajous 3:2); timeline.json com o centro do gelo projetado e os dois eixos principais; aparatos 2D como camada Three.js ortográfica por quadro (arame e conta, pêndulo de haste, átomos e mola, massa entre molas, ponta do microscópio, calhas do S2)
solido_3d: nenhum do arsenal Blender; tigela torta é geometria nova em Three.js (h(x,y) = x²/2Rx + y²/2Ry + c x³)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: F = −dU/dx; Taylor até o cúbico; k_ef = U''(x₀); ω² = U''(q₀)/M_ef; h(x) = x²/2R + c x³ com R = 0,50 m, c = 0,8 m⁻² (equação exata da conta: (1 + h'²)ẍ + h'h''ẋ² + gh' = 0); g = 9,8 m/s²; U(θ) = mgL(1 − cos θ); Lennard-Jones U₀[(R₀/r)¹² − 2(R₀/r)⁶], U''(R₀) = 72U₀/R₀², U'''(R₀) = −1512U₀/R₀³; μ = m₁m₂/(m₁ + m₂); Ar₂ U₀ = 1,68·10⁻²¹ J, R₀ = 3,82·10⁻¹⁰ m, m = 6,63·10⁻²⁶ kg; molas frouxas U = k(√(a² + y²) − a)²; AFM k = 1000 N/m, f₀ = 100 kHz, k_sup = 5 N/m
hipóteses: uma coordenada; forças conservativas; sem atrito; gelo e conta deslizam sem rolar; haste rígida sem massa no pêndulo que gira; átomos clássicos (ordem de grandeza)
cores: U, U'', U₀ magenta #EA63FF; K ciano #35D9FF; E branco; k_ef, k, k_sup azul-gelo #9CC7FF; F azul #5AA2FF; x, x₀, y, r, R₀, A laranja #D2823A; m, μ, M_ef rosa #FF7EB6; ω, T, f violeta #9C8CFF; θ, φ âmbar #FFC24D; g verde #3FE08B; R, h(x), a, l₀ cinza #B8C4DA; λ lima #B4F05A; corpos aço #7A8696
gancho do próximo: calha com conta deslizando × bolinha rolando; "E SE A BOLINHA ROLAR EM VEZ DE DESLIZAR?"; cartão "PRÓXIMO VÍDEO: EXERCÍCIOS DO MÓDULO"; pago no 2.1-E1 (Moysés P.13)
```

## 7. QA (pontos para o handoff)

0. **H1:** o gelo integra a equação exata da conta no arame (§2.7) com h(x) da tigela torta; leve (2 cm) = 1,42 s e cosseno; de longe (+30 cm) = volta em −40,7 cm, 1,69 s, 58 % do tempo do lado suave; o gelo nunca gira (desliza); rótulos H.1–H.3 em y = −1,6, fora do trajeto.
0b. **Ponte:** cartão R1 com selo cinza GEO; ✓ turquesa nas linhas 1 e 2 no gatilho B1-2.5 e na linha 3 no B2-2.3; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` sempre em y = +3,05 (B2-3, B3-4, B4-3, B5-1); nenhum livro citado.
1. **Conta inteira:** B2-1.2 → 2.5 (termo linear riscado por glyph map); B2-4.3 → 4.4 (m cancela); B3-2.3 → 2.4 (m e L cancelam); B3-4.4; B4-2.1 → 2.5 com 156 − 84 = 72 escrito; B4-3.1 → 3.3 com 1/m₁ + 1/m₂ escrito; B4-4.1 → 4.3 com os números substituídos antes do resultado; B5-2.1 → 2.2.
2. **Gráficos na retícula:** origem de cada painel num cruzamento inteiro; escalas de 1 u ou 0,5 u (exceto onde a §5 dá outra, sempre com eixos em inteiros); a parábola osculadora toca o fundo com erro ≤ 1 px; U(θ) = 88 % da parábola em 70°; separatriz tangente aos topos; zoom do B2-3 com fator exato ×1/×4/×16.
3. **Física na animação:** conta e gelo pela equação exata; pêndulo de haste integrando θ̈ = −(g/L) sen θ (RK4, passo ≤ 1/240 s) nos três regimes; topo começando de 179° (nunca exatamente 180°); átomos com CM parado e amplitudes na razão inversa das massas; massa entre molas pela força exata; ponta do microscópio em MHS com a frequência nominal só para a tela (não real).
4. **Three.js (H1, B2-5):** uma tigela só, h(x, y) = x²/2Rx + y²/2Ry + c x³ com Rx = 0,50 m, Ry = 0,222 m, c = 0,8 m⁻² (o corte em y = 0 é o arame do B2-4); Lissajous 3:2 fechando; alinhamento Manim × 3D ≤ 2 px pelo `timeline.json`; parar a câmera no quadro da transição para o 2D; fundo igual ou transparente; sem sombra, brilho ou partícula.
5. **Cores:** U magenta sempre (inclusive U'' e U₀); k_ef azul-gelo; na linha `k_ef = U''(x₀)` as duas cores ficam lado a lado; K ciano só na barra do B1-3; ω e f violeta; λ lima só no B4-4.
6. **Narração:** "téta", "ômega", "phi"; nunca letra solta (sempre "a energia potencial", "a curvatura do fundo", "a posição de equilíbrio", "a massa reduzida", "a profundidade do poço", "a distância de equilíbrio", "o comprimento do fio"); tags só `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[satisfied]`, `[happy]`, `[excited]`, `[curious, emphatic]`; sem `[slowly]`; "No próximo vídeo" só no S2; nenhuma menção a vídeo anterior.
7. **Texto:** mínimo 18 px a 1080p (eixos e unidades 16 px); linhas longas (B2-1.3, B4-2.1, B4-2.3, B4-4.1, B5-1.1, B5-3.3) quebram em duas sublinhas com o mesmo gatilho se passarem de x = 7,6 u; nunca encolher por escala.
8. `FLASH POR QUADRO` zero; Q-VAZIO ≤ 0,5 s (palco novo no 1º gatilho de cada lote); seta × rótulo ≥ 12 px medido em pixel; CTA em dois tempos.

## 8. Verificação

`verificacao/verifica_21t4.py` (sympy + scipy), saída em `saida.txt`: **58/58 OK**. Cobre: Taylor até o cúbico, Hooke da parábola, constante aditiva, solução do MHS; conta no arame (calha circular h'' = 1/R, 1,42 s; tigela torta pela equação exata: 1,419 s de leve, 1,69 s de longe, volta em −40,7 cm, 58 % do tempo do lado suave, média −7,3 cm); mola vertical; pêndulo por U(θ) (U'', g/L, série, U abaixo da parábola, 88 % em 70°); topo instável, exponencial e 0,32 s; E₀ = 2mgL, 6,26 m/s, período divergindo na separatriz, rotação acima; tubo em U pela receita; Lennard-Jones (U(R₀) = −U₀, U', U'', 72U₀/R₀², U''' = −1512U₀/R₀³, série, limite); Ar₂ (0,829 N/m, massas, 5,63·10¹¹ e 7,96·10¹¹ Hz, 0,38 mm); CO (9,5·10³ N/m, μ, 1,4·10¹⁴ Hz, 2,1 μm, 1 mm por kg); LJ anarmônico integrado (pontos de volta, ⟨r⟩ e período crescendo com E); massa reduzida (equação, CM, m/2, limite); molas frouxas (y⁴/4a², U'' = 0, pré-tensão 2k(1 − l₀/a), T·A constante); tigela 2D (1,42/0,95 s, 3:2); AFM (−0,25 %, 250 Hz); receita ω² = U''/M_ef para mola, simples, físico e torção.

Plausibilidade: gelo em tigela de cozinha com fundo de 50 cm de raio ⇒ ~1,4 s ✔; k ≈ 0,8 N/m para van der Waals ("mola maluca", Sears) ✔; vibração de CO no infravermelho ✔; lápis cai em ~1 s ✔.

## 9. Pontos para o Kaio

1. **Número/EP:** yt_0076 · FÍSICA II · EP. 04 (o 2.1-E1 fica com yt_0077 · EP. 05, combinado com aquela thread). Confirmar.
2. **3D:** a tigela torta com o gelo é a cena "tigela elíptica" que estava na reserva do padrão. Recomendo aprovar: no H1 ela dá o gancho de uma vez, e no B2-5 mostra que o fundo de uma tigela tem duas curvaturas (Lissajous 3:2). Sem ela, o H1 vira o arame 2D do B2-4 e o B2-5 sai (−45 s).
3. **Duração:** ≈ 19 min de fala (o render costuma sair ~1 min maior), dentro dos 15–20, mesmo com tudo o que o Moysés e o Sears tratam do tema e o que o T3 deixou (U(θ), topo, pêndulo que gira, molécula, massa reduzida). Nada foi cortado.
4. **Uma tigela só:** o H1, o arame do B2-4 e a vista de cima do B2-5 usam a mesma tigela (raio de 0,50 m no fundo no sentido comprido, lado íngreme à direita; 0,22 m no sentido curto, razão 3:2).
5. **Divisão com o E1:** combinada. O E1 abre pagando a pergunta do S2 (bolinha rolando, Moysés P.13) e usa P.12 e P.21 (HCl); aqui não entra nenhum dos três.
6. **Fluxo:** depois de você aprovar, refino Gemini/GPT da narração (em paralelo com o preview), e o handoff final com voz só depois do preview aprovado.

## 10. Cobertura dos livros (regra do Kaio: nada de fora)

| Livro · seção | Conteúdo | Onde entra |
|---|---|---|
| Moysés v2 §3.1 | poço de potencial, pontos de retorno, F = −dU/dx, Hooke aproximado perto do mínimo, U ≈ ½kx², "qualquer sistema com um grau de liberdade", correções não lineares (x², x³) e limite elástico | B1-1, B1-3, B2-1, B2-2, B2-3, B5-1 |
| Moysés v2 §3.3(b) energia e grandes amplitudes | U(θ) = mgl(1 − cos θ), U ≈ ½mglθ², E com qualquer θ, gráfico periódico, equilíbrio estável (0) e instável (π), E₀ = 2mgl, haste rígida, movimento ilimitado, integral do período, aproximação parabólica × U(θ) e o período que cresce | B3-2, B3-3, B3-4 (a integral exata e θ₀²/16 já estão no EP. 03; aqui só a leitura pelo gráfico) |
| Moysés v2 §3.3(d) | tubo em U pela energia (ρAgz², ½ρAlż²) | B3-1 (entra na receita) |
| Moysés v2 §3.3(e) | duas partículas e mola, CM com V constante, μ = m₁m₂/(m₁ + m₂), energia interna ½μẋ² + ½kx², molécula diatômica (Lennard-Jones), k = 72D/a², ω = √(k/μ), CO (k ≈ 9,5·10³ N/m, ν ≈ 1,4·10¹⁴ s⁻¹, λ ≈ 2 μm × 4,7 μm medido), "precisa de mecânica quântica" | B4-1 a B4-4 (a energia ½μẋ² entra na fala do B4-3 como "uma partícula só") |
| Moysés v1 §6.4 | F = −dU/dx, constante de integração | B1-1 |
| Moysés v1 §6.5 | estável, instável, indiferente; Hooke perto de qualquer equilíbrio estável; |F| máxima nos pontos de inflexão; regiões acessíveis e proibidas; pontos de inversão; poços e barreira; movimento limitado e ilimitado; montanha-russa; Lennard-Jones, raio da molécula, energia de dissociação | B1-1, B1-2, B1-3, B3-4, B4-1 (a "força máxima na inflexão" cabe numa frase do B1-1 se quiser) |
| Moysés v1 §6.6 | oscilador pela energia, v(x), integral até o arco-seno | já no EP. 02/03 (B1-3 só a v(x)) |
| Sears v1 §7.5 | diagrama de energia, cavaleiro no trilho, bola de gude na tigela e na bola de boliche, acrobatas, "a força vem da inclinação e não do sinal de U" | B1-1, B1-2, B1-3 |
| Sears v2 §13.4 (moléculas) | van der Waals, Eq. 13.25–13.29 pela binomial (aqui pela derivada segunda, mesmo resultado), k = 72U₀/R₀², U = ½kx² + C, Ex. 13.7 Ar₂ (0,829 N/m, 5,63·10¹¹ Hz, ×√2 = 7,96·10¹¹ Hz, "mola maluca", mecânica quântica) | B4-1, B4-2, B4-4 |
| Sears v2 13.94–13.96 | microscópio de força atômica, k_ef = k − k_sup, variação de frequência | B5-3 |
| Problemas | Moysés P.9 (densímetro), P.10 (trampolim), P.12 (energia quadrática), P.13 (bolinha rolando), P.21 (HCl); Sears 13.72 (objeto flutuando), 13.74 (gráfico de U), 13.94–13.96 | 2.1-E1 (combinado: P.12, P.13 e P.21 lá) |

## 11. Refino v1 → v1.1 (Gemini, filtrado sobre esta base)

Base mantida; entraram só as correções reais e as frases que somam. Gatilhos: os mesmos 116, na mesma ordem. 3.526 palavras ≈ 19:36; todos os intervalos entre gatilhos ficaram entre 5 e 40 palavras.

**Entrou (erro real):**
1. B3-2: "a derivada segunda do cosseno em zero dá um" estava errado (dá −1) → "de um menos o cosseno, em zero, dá um".
2. B2-2: letra solta "o k da fórmula" → "a constante da mola naquela fórmula".
3. B4-4: "uns cem trilhões" não batia com 1,4·10¹⁴ Hz na tela → "uns cento e quarenta trilhões de vibrações por segundo".
4. B4-1: "com profundidade igual a menos a profundidade" → "com energia igual a menos a profundidade".
5. B1-3.p1 não estava listado na coluna (o 3º negrito do B1-3): agora são as faixas `U > E: PROIBIDO`.
6. ✓ da linha 3 do cartão: B2-2.2 → B2-2.3, onde a voz fala do certinho.
7. B5-2: "empurra a massa para cima" sem dizer onde está o peso → molas deitadas numa mesa lisa, massa puxada na perpendicular, "as duas energias se somam" (explica o k sem ½); B5-2.3 na tela vira `F ∝ −y³` (restauradora).
8. B5-1: `x` sem definição → sublinha `x = r − R₀`; a fala deixa de ler três decimais e fala em porcentagem ("de menos de dois décimos de por cento a mais de cinco por cento"); "meio do vaivém" → "distância média".
9. Alvos: espectro do B4-4 estava com o violeta encostado no infravermelho (corrigido, λ crescendo para a direita) e sem a troca para C e O do B4-4.p1; sobreposições no 09, 11, 13, 14; ±π e `HASTE RÍGIDA` no 16; rótulos x e y na tigela do 12.

**Entrou (soma):** "sem formato especial nenhum" no H1; "segundos" no plural; B2-1 "um décimo ao quadrado vira um centésimo, ao cubo vira um milésimo"; B4-2 sem ler 13·12 e 7·12 (fala a ação: "os expoentes descem e multiplicam os números que já estavam lá", "as frações viram um e a diferença deixa setenta e dois"); B4-4 "quase oitocentos bilhões de vibrações por segundo" no lugar de "oito vezes dez à décima primeira"; B5-1 "como o gelo na tigela torta"; B5-3 por que a curvatura da superfície é negativa (a atração cresce quando a ponta chega perto).

**Não entrou:** "até a unidade fecha: joule por metro quadrado é newton por metro" (bom, mas estourava o intervalo do B2-2 para 46 palavras); as trocas de tags e os `[short pause]` (as tags da v1 já seguem o padrão testado); a reescrita completa das âncoras que não tinham erro (R1, A1, B1-1, B1-2, B2-3, B2-5, B3-1, B3-3, B3-4, B4-3, S1, S2 ficam como na v1, salvo o plural de "segundos").


## 12. Refino v1.1 → v1.2 (Gemini, 2026-11-30)
14 trocas pontuais, todas aceitas após conferir com a física: tigela 'íngreme/rasa'; frequência 'da raiz'; equilíbrio indiferente (desloca e solta, 1ª lei de Newton); 'distância vertical' (K); constante do fundo some da força; B2-3 só vale com curvatura ≠ 0 (coerente com o vale achatado); fator (1+h'²) na parcela horizontal; fechamento do B2-4 com 'período de 1,42 s'; 'que a gente achou pela força'; haste rígida para o limite exato 2mgL (fio exige E ≥ 5/2 mgL); CO: a diferença 2 µm × 4,7 µm vem do Lennard-Jones 12-6 numa ligação covalente (a frase quântica estava errada: a transição fundamental absorve na frequência clássica); 'mais temperatura = mais energia de vibração'; síntese 'com curvatura' e 'pêndulo em ângulo grande'. Gatilhos 116/116 intactos.
