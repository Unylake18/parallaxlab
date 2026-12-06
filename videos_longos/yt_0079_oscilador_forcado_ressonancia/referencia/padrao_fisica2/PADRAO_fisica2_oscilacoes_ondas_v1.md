# Padrão da série Física II · Oscilações e Ondas (módulos 2.1–2.6) · v1 APROVADO (2026-11-28)

2026-11-29 · fase: só padronização (sem roteiro, handoff ou render de vídeo).
Vale para todo `longo_horizontal` dos módulos 2.1 a 2.6 do Atlas. O que não está aqui segue `docs/padrao_video_longo.md`, a regra da caneta (§8), "a tela mostra, a voz conversa" e "conta inteira, sem pular".
Quadros-alvo: `amostras/01_paleta.png` … `05_superposicao_opcoes.png` (folha única: `amostras/folha_quadros_alvo.jpg`). São amostras em matplotlib para aprovar cor e fundo; o Manim vai desenhar com a caneta e as fontes de sempre.

---

## 1. Fundo (DECIDIDO pelo Kaio em 2026-11-28: opção 43 "fio de luz")

Arquivos: `fundo_oficial/fundo_fisica2_1920x1080.png` e `_960x540.png` (gerador: `fundo_oficial/gerar_fundo.py`, entrada `43_fio_de_luz`). Caminho até a escolha: `fundos_10/` → `fundos_10_v2/` → `fundos_10_v3/` → `fundos_10_v4/` → `fundos_v5/`.

- **Base:** azul-petróleo escuro, degradê vertical #08202C → #05121A, vinheta −22%, brilho central suave #0E3E4C. Cor de assinatura da Física II (lembra osciloscópio e água; separa do azul espacial da Mecânica e do violeta do Cálculo).
- **Retícula de osciloscópio:** linhas #1A4A58 (40%), traço ~1 px, **passo 120 px = 1 u do Manim, origem no centro da tela**.
- **Faixa de baixo:** horizonte turquesa da Física I (#2EE6D0 a 9%, subindo da borda) + três "fios de luz" ondulados (núcleo quase branco, halo turquesa, somem nas pontas), entre y ≈ 1018 e 1053 px.
- **Parado:** imagem da câmera (`camera.background_image`), sem estrelas nem poeira andando. Em ondas, um fundo que anda vira referencial falso; e o render fica ~2× mais rápido.
- **Zona livre:** nada de conteúdo abaixo de y = −3,6 u (faixa dos fios de luz).
- **Gráficos:** os eixos ficam em cima da retícula, com origem num cruzamento e unidade de 1 u (ou múltiplo de 0,5 u), e o gráfico não ganha grade própria. Se a escala precisar ser outra, o Manim desenha a grade a partir dos eixos (`papel(ax, area=...)`) na mesma cor #1A4A58, só dentro do painel. É a lição do milimetrado do Cálculo: grade em PNG só alinha se o eixo for posto nela.
- **3D (Three.js):** mesmo fundo, ou quadro transparente sobre a câmera; a retícula pode sair (fade) enquanto o 3D está na tela, como no Cálculo.

## 2. Paleta das grandezas

Regra-mãe: cor por **família de grandeza**, herdada da Mecânica (kit do yt_0025). Operadores, números, `t`, `d`, `∫` brancos. Ver `amostras/01_paleta.png`.

| Família | Símbolos | Cor | Hex | Situação |
|---|---|---|---|---|
| Deslocamento | x, y(x,t), ξ(x,t) (deslocamento do ar no som), **A** (amplitude é um valor de x) | laranja queimado | `#D2823A` (VETC) | herdada |
| Velocidade e ritmo no tempo | v, v_onda, **ω, ω₀, ω_d, Ω, f, T** | violeta | `#9C8CFF` | herdada (padrão já põe ω e período no violeta) |
| Aceleração | a, g | verde | `#3FE08B` (ACC) | herdada |
| Força e pressão | F, F_T (tensão da corda), Δp, p, B (módulo volumétrico) | azul-claro | `#5AA2FF` (FC) | herdada; pressão é força/área |
| Constante da mola e de torção | k, κ | azul-gelo | `#9CC7FF` | **nova** (era o impulso, que não aparece na Física II) |
| Massa e inércia | m, μ (densidade linear), ρ, I | rosa | `#FF7EB6` (MAS) | herdada |
| Fase e ângulo | φ, ωt + φ, Δφ, θ do pêndulo, arco no círculo de referência | âmbar | `#FFC24D` (ANG) | herdada |
| Energia cinética e fluxo de energia | K, P (potência), I (intensidade), β em dB | ciano | `#35D9FF` | herdada |
| Energia potencial | U | magenta | `#EA63FF` | **nova atribuição** (era p e B; nenhum dos dois é personagem aqui) |
| Amortecimento e energia dissipada | b, γ = b/2m, E_diss, P_diss | vermelho-laranja | `#FF5A36` (HEAT) | herdada: "o b é o que esquenta" |
| Ritmo no espaço | λ, número de onda k | verde-lima | `#B4F05A` | **nova** |
| Geometria fixa da montagem | L, d, r, comprimento do tubo | cinza-claro | `#B8C4DA` (GEO) | herdada |
| Totais e adimensionais | E = K + U, Q, números | branco | `#F5F7FF` | — |
| Corpos | bloco, mola, suporte, corda | aço | `#7A8696` + borda na cor da grandeza | herdada |

Três escolhas que fazem a didática:
1. **x, v, a = laranja, violeta, verde.** Os três gráficos defasados de 90° ficam legíveis sem legenda (`02_mhs_x_v_a.png`).
2. **K ciano ↔ U magenta** são as duas cores da marca: a energia "troca de cor" e o total branco fica (`03_energia_K_U.png`).
3. **Tempo violeta × espaço lima.** ω ↔ k e T ↔ λ ganham o mesmo par de cores em toda a série, e `v = λf = ω/k` mostra na cor que a velocidade é "espaço por tempo". De bônus, o k da mola (azul-gelo) e o k da onda (lima) nunca se confundem, mesmo com a mesma letra (`04_onda_e_som.png`).

No som, deslocamento laranja × pressão azul deixa a defasagem de um quarto de onda visível de longe (`04`).

**Superposição (2.1-T2, 2.3, 2.5):** duas opções em `05_superposicao_opcoes.png`. A (recomendada): componentes em laranja-claro `#F2A65E` e laranja-escuro `#B8692E`, resultante laranja cheio e grosso; tudo é deslocamento, então tudo é laranja. B: componentes ciano e magenta (mais contraste, mas quebra K/U, que reaparecem na energia da onda no 2.4-T3 e no 2.5-T3). O mesmo par vale para x₁, x₂ dos osciladores acoplados no 2.3.

Para registrar depois (via Claude Code, com handoff): linha nova na tabela "Definidas" do `padrao_video_longo.md` §4 para U, λ/k_onda, k/κ e Δp.

## 3. Tela, cabeçalho, voz

- **Cabeçalho (2 linhas, canto superior esquerdo):** `OSCILAÇÕES E ONDAS · TÍTULO DO VÍDEO` pequeno e apagado; título da cena em branco embaixo. Watermark no direito. "Oscilações e ondas" é a área no Atlas.
- **Um aparato por vídeo** que atravessa o vídeo todo: 2.1 massa–mola horizontal; 2.2 a mesma massa–mola com um amortecedor (pistão em óleo) e depois um motor; 2.3 duas massas e três molas; 2.4 a corda com contas brancas; 2.5 duas cordas / corda presa; 2.6 o tubo com partículas de ar. A série inteira fica uma "bancada" só, que cresce de módulo em módulo.
- **Esquerda = aparato, direita = conta** (coluna x ≈ 4,3), gráfico embaixo do aparato quando houver (como no quadro 02).
- **Voz:** mantém tudo o que já vale (professor de cursinho, nome completo da grandeza, tags em inglês, sem [slowly]). Pronúncia testada pelo Kaio no ElevenLabs (2026-11-28): escrever "ômega", "phi" (não "fi"), "lâmbda", "gama" (ou "gamma") e "decibéis". O ξ saiu ruim nas três grafias, então a letra nunca é pronunciada (decisão do Kaio): fica na tela, e na primeira aparição ganha a legenda em MathTex "ξ: deslocamento do ar"; na fala é só "o deslocamento do ar".
- **Notação:** T é só período. Tensão da corda é F_T (o Sears usa F; com F_T nada colide com o período nem com a força da mola). Fase com φ.

### Didática e comunicação (regra de todos os longos, reforçada pelo Kaio em 2026-11-28)
- **Conta inteira:** fórmula-mãe primeiro, origem de cada número (voa do desenho), escada completa sem degrau pulado, glyph map nas manipulações, unidades conferidas, número só depois da expressão literal.
- **Voz que conversa:** nunca lê termo a termo nem encurta; na conta mecânica diz a ação e o resultado; no resto explica o raciocínio com exemplos e aplicações palpáveis (o amortecedor do carro, a corda do violão, o fone com cancelamento), com intuição antes e interpretação depois.
- Registro global no repositório: `HANDOFF_registrar_didatica_global.md` (para o Kaio colar no Claude Code).

### Ponte ensino médio → ensino superior (Kaio, 2026-11-28; padrão da Física II, candidato a padrão de todos os longos)
O foco continua sendo o ensino superior (rigor do Moysés, didática do Sears). Quase toda a Física II, porém, o aluno já viu no ensino médio. Por isso, **todo vídeo que tem ligação com o ensino médio mostra essa versão primeiro e evolui a partir dela**. Assim, quem está no ensino médio aprende a sua matéria, e quem chega à faculdade vê a transição.

**Estrutura (logo depois da retomada, antes do desenvolvimento):**
1. **"COMO VOCÊ VIU NO ENSINO MÉDIO"**: a fórmula ou regra do jeito que costuma ser apresentada (decorada, caso particular, sem cálculo), num cartão com o selo `ENSINO MÉDIO`. Em 1 ou 2 frases a voz cita de forma respeitosa ("no ensino médio você aprendeu que o período é dois pi raiz de m sobre k"), sem desmerecer.
2. **"DE ONDE ISSO VEM"**: a construção de nível superior (derivada, integral, EDO), na escada da conta inteira, que **chega na mesma fórmula do cartão**. O cartão volta e ganha um ✓ ("é a mesma fórmula, agora você sabe por quê").
3. **"O QUE O ENSINO MÉDIO NÃO MOSTRA"**: o que só a ferramenta nova revela (fase, regime amortecido, ressonância com largura, energia transportada, onda como função de duas variáveis). Esse é o ganho do vídeo.

**Tela:** selo `ENSINO MÉDIO` em Space Grotesk, borda cinza-claro GEO, e selo `ENSINO SUPERIOR` com borda turquesa #2EE6D0 (a cor de assinatura da série); fórmulas sempre com as cores das grandezas. Os selos nunca citam livro: a regra de não citar livro na tela nem na fala continua, e as fontes ficam na descrição.

**Voz:** pontes curtas e naturais ("lembra da fórmula do ensino médio?", "agora você vai ver de onde ela sai", "é aqui que a faculdade começa"). A ponte é a regra, não uma exceção. Quando o tema não existe no ensino médio (oscilações acopladas, dispersão), a voz diz isso em uma frase ("isso não aparece no ensino médio, é novidade da faculdade").

**Pontes por módulo (candidatas):**
| Módulo | Como aparece no ensino médio | Para onde evolui |
|---|---|---|
| 2.1 | T = 2π√(m/k), T = 2π√(L/g), x = A cos(ωt + φ) decorados, MHS como projeção do MCU | m ẍ = −kx, solução da EDO, energia, pequenos ângulos (sen θ ≈ θ) e o erro dessa aproximação |
| 2.2 | quase nada (só "a amplitude diminui", "ressonância quebra a ponte/taça") | os três regimes, transiente, curva de ressonância, Q |
| 2.3 | não aparece | modos normais (a ponte é o batimento do 2.5) |
| 2.4 | v = λf, v = √(F/μ) dada pronta, onda transversal × longitudinal | y(x,t), equação de onda deduzida, energia e potência |
| 2.5 | interferência construtiva/destrutiva, harmônicos fₙ = nv/2L, tubo aberto × fechado | superposição com fase, batimento como produto, modos normais |
| 2.6 | nível sonoro em dB, Doppler f′ = f(v ± v₀)/(v ∓ v_f), "onda de choque" | onda de pressão, intensidade de onde vem o I ∝ A², Doppler deduzido e o cone de Mach |

## 4. Estrutura dos longos (2.1–2.6)

Formato fixado pelo Kaio em 2026-11-27: teoria 15–20 min, uma ideia por vídeo; um integrador de ~30 min por módulo. Pelo Atlas (v66): **21 teoria + 6 integradores = 27 longos**, ~8–10 h de vídeo.

| Módulo | Vídeos (Atlas) | Fio condutor / hook candidato |
|---|---|---|
| 2.1 MHS | T1 massa–mola e equação · T2 energia, fase e superposição (Lissajous) · T3 pêndulos simples, físico e de torção · T4 pequenas oscilações num mínimo de U(x) · E1 | "Por que quase tudo que vibra vibra igual?" (qualquer poço visto de perto é uma parábola) |
| 2.2 Amortecidas e forçadas | T1 três regimes · T2 forçado, transiente e ressonância · T3 Q, largura e energia · E1 | Amortecedor do carro (crítico de propósito); taça que quebra com a voz |
| 2.3 Acopladas | T1 dois osciladores e modos normais · T2 batimento como troca de energia · T3 cadeia de N massas → a corda · E1 | Dois pêndulos ligados por uma mola que "passam a bola" de energia |
| 2.4 Ondas mecânicas | T1 pulsos e ondas progressivas · T2 equação de onda em cordas · T3 energia e potência · T4 reflexão, transmissão e ondas em 2D (cuba) · T5 dispersão e velocidade de grupo (complemento) · E1 | A corda do 2.3 vira a estrela: o que "anda" numa onda se nenhuma conta sai do lugar? |
| 2.5 Superposição e estacionárias | T1 superposição e diferença de fase · T2 batimentos · T3 estacionárias em cordas e tubos · E1 | Por que o violão só toca certas notas |
| 2.6 Som | T1 onda de pressão, intensidade e dB · T2 velocidade, interferência, ressonância, timbre · T3 Doppler, Mach e ultra-som · E1 | Fone com cancelamento de ruído; o estrondo sônico |

Estrutura interna de cada teoria: hook (fenômeno, sem fórmula) → bem-vindos → título + `NESTE VÍDEO` → retomada → **ponte do ensino médio** (quando houver) → desenvolvimento (cada bloco responde uma sub-pergunta; definição formal sempre com figura) → síntese com a pergunta do hook → CTA com prévia do próximo. Integrador: escada Sears (base) → Moysés (cabeludo), esquema fixo à esquerda e álgebra à direita, gancho para o próximo módulo.

Ordem de produção = ordem do Atlas, 2.1 → 2.6, acompanhando o semestre.

## 5. Onde o 3D vale (Three.js, nunca dentro do Manim)

Critério: 3D só quando a câmera mostra algo que o 2D esconde. Ondas em corda e osciladores em linha são 2D por natureza e ficam no Manim. Seis cenas candidatas, todas com uma razão didática:

| Vídeo | Cena 3D | O que só o 3D mostra | Referência de geometria (arsenal, aprovado) |
|---|---|---|---|
| 2.1-T2 | **Hélice do tempo**: o ponto no círculo de referência deixa um rastro ao longo do eixo do tempo; a câmera gira de frente (vê-se o MCU) para de lado (vê-se o cosseno) | Que o MHS e o movimento circular são a **mesma curva vista de dois lados**; a fase é o ângulo | nenhuma (geometria nova simples) |
| 2.1-T3 | **Pêndulo de torção**: disco pendurado num fio girando em torno do fio | A torção não se desenha em 2D sem ambiguidade | `pendulo_simples` (só o estilo) |
| 2.4-T2 (reusa no 2.5-T3) | **Superfície y(x,t)**: a onda como um "terreno" sobre o plano x–t; um corte em t fixo é a foto da corda, um corte em x fixo é o MHS de uma conta | Que a onda é **uma função de duas variáveis** e de onde vêm λ e T; na estacionária, os nós viram vales retos | `onda_corda` (contas), `membrana_modos` (estilo da folha) |
| 2.4-T4 (reusa no 2.5-T1) | **Cuba de ondas / duas fontes**: superfície da água com cristas e vales cruzados, câmera baixa e depois de cima | As linhas de interferência e a refração na mudança de profundidade | `ondas_duas_fontes` |
| 2.4-T4 / 2.6-T1 | **Frentes esféricas e 1/r²**: cascas crescendo de uma fonte, a mesma potência espalhada em área 4πr² | Por que a intensidade cai com 1/r² (a área da esfera) | nenhuma |
| 2.6-T3 | **Cone de Mach**: avião supersônico deixando esferas de som; a envoltória vira um cone e a câmera gira em volta | Que o "estrondo" é uma superfície cônica que arrasta pelo chão, não um instante | nenhuma |

Opcional (só se o Kaio quiser mais 3D): 2.2-T3, **superfície da ressonância** A(ω, b): uma cordilheira que fica mais alta e mais fina quando o amortecimento cai, mostrando Q e largura numa imagem só.

Fica em 2D (Manim): massa–mola, gráficos x(t), retrato de fase, curvas de ressonância, cadeia de massas, corda, pulsos, reflexão na junção, batimentos, tubos com partículas, Doppler (círculos), nível sonoro.

**Extras (pedido do Kaio, 2026-11-28). APROVADAS: harmonógrafo (2.1-T2), Wilberforce (2.3-T2), slinky (2.4-T1), espiral de fase (2.2-T1), tubo transparente (2.5-T3). As outras ficam como reserva:**

| Vídeo | Cena 3D | O que só o 3D mostra |
|---|---|---|
| 2.1-T2 | **Pêndulo cônico**: visto de cima é um círculo, visto de lado é um MHS | A projeção do MCU num objeto real, não só no desenho |
| 2.1-T2 | **Harmonógrafo / pêndulo de areia** desenhando figuras de Lissajous no chão | Lissajous como dois MHS perpendiculares de verdade |
| 2.1-T4 | **Bola numa tigela elíptica**: perto do fundo, duas frequências e Lissajous | "Todo mínimo é uma parábola" em 2D, ligando T2 e T4 |
| 2.2-T1 | **Espiral de fase em 3D** (x, v, t): a hélice do T2 que vai encolhendo num funil | Os três regimes como três formas do mesmo funil |
| 2.2-T2 | **Taça de cristal** com a borda deformando no modo de ressonância | Ressonância num objeto que todo mundo conhece |
| 2.3-T2 | **Pêndulo de Wilberforce** (sobe e desce ↔ gira) | Troca de energia entre dois modos que não estão no mesmo plano |
| 2.4-T1 | **Mola "slinky"**: pulso transversal × longitudinal | A diferença entre os dois tipos de onda no mesmo objeto |
| 2.4-T5 | **Pacote de onda como superfície y(x,t)**: crista da envoltória × cristas da fase com inclinações diferentes | Velocidade de grupo × de fase como duas inclinações (reaproveita o campo de altura) |
| 2.5-T3 | **Tubo transparente** com o ar e a pressão em cor, aberto × fechado | Nós de deslocamento = ventres de pressão, dentro do tubo |
| 2.5-T3 (CTA ou extensão) | **Modos de uma membrana de tambor** | A ponte da corda (1D) para a membrana (2D); arsenal `membrana_modos` |

Cuidados: cada cena entra só onde o vídeo precisa dela (uma ideia por vídeo); sem brilho, partículas ou sombra além do que a física pede; a ponte de Tacoma fica de fora como exemplo de ressonância (o colapso foi instabilidade aeroelástica, não ressonância forçada simples).

Economia: três aparelhos Three.js servem às seis cenas. (1) **Campo de altura** (uma superfície z = f(x, y, t)) faz a superfície y(x,t), a cuba e as duas fontes. (2) **Hélice/fasor**. (3) **Cascas esféricas** fazem 1/r² e o cone de Mach. Valores, rótulos, setas e fórmulas continuam no Manim, presos pelo `timeline.json`, com as cores da §2.

## 6. Bibliografia: Moysés + Sears

**Opinião honesta sobre o Sears:** é uma ótima dupla com o Moysés, mas os dois não pesam igual em todo módulo.
- **Onde o Sears ganha:** exemplos resolvidos com números reais, a estratégia de resolução, figuras, e principalmente as **aplicações**: amortecedor de carro, terremotos, instrumentos musicais, audição, ultra-som, radar Doppler. É de onde vêm hooks, exemplos e a base dos integradores.
- **Onde o Moysés manda:** amortecido e forçado com a EDO resolvida de verdade (os três regimes, transiente, Q, largura), oscilações acopladas e modos normais (o Sears quase não trata; só os modos da corda), a dedução da equação de onda, notação complexa, dispersão e velocidade de grupo. Nesses pontos o Sears só dá o resultado.
- **Por vídeo:** a teoria segue a sequência e o rigor do Moysés; cada vídeo puxa do Sears 1–2 exemplos ou aplicações palpáveis. Integrador: Sears = base, Moysés = os cabeludos (regra que já usamos na Mecânica). Fontes só na descrição, nunca na tela ou na fala.
- **Consulta, sem virar referência principal:** o Kleppner, que já está nos arquivos do projeto, para o oscilador forçado e o Q; o Feynman vol. I para a intuição do oscilador e do som.

Por módulo: 2.1 e 2.6 equilibrados (Sears forte em exemplos); 2.2 e 2.3 Moysés prevalece; 2.4 e 2.5 Moysés na dedução, Sears nas cordas e nos tubos.

**Capítulos (conferidos nos PDFs de `docs\livros` em 2026-11-28 pela thread do 2.1-T1):**
- Sears e Zemansky vol. 2, 14ª ed. brasileira:
  - cap. 13, Movimento periódico (13.1–13.8): módulos 2.1 e 2.2;
  - cap. 15, Ondas mecânicas, com os modos normais da corda em 15.8: módulos 2.4 e 2.5;
  - cap. 16, Som (16.1–16.9), com o Doppler em 16.8 e a onda de choque em 16.9: módulos 2.5 (tubos) e 2.6.
- Moysés vol. 2, 5ª ed.:
  - cap. 3, O oscilador harmônico: módulo 2.1;
  - cap. 4, Oscilações amortecidas, forçadas e acopladas, com as acopladas na §4.6: módulos 2.2 e 2.3;
  - cap. 5, Ondas: módulos 2.4 e 2.5;
  - cap. 6, Som, com Doppler e Mach na §6.9: módulo 2.6.
  - O PDF é escaneado, sem camada de texto.

## 7. Capa e curtos

- Capa: gerador de capas dos longos, estilo acadêmico do yt_0003, fundo do tema Física II (já há `02-fisica-ii-a…d.png` na Biblioteca), cor de destaque = laranja do deslocamento.
- Curtos de divulgação (como no Cálculo III): um por módulo, no molde "equação famosa explicada de onde vem" (ω = √(k/m), v = √(F_T/μ), f_n = n v / 2L, Doppler). Só depois do primeiro lote de longos.

## 8. Decisões do Kaio (com recomendação)

1. ~~Fundo~~: DECIDIDO (opção 43, §1).
2. ~~Grade~~: resolvida pela retícula do fundo (§1).
3. Paleta: APROVADA para teste (Kaio: "ok, vamos ver"); confirmar no primeiro preview. Era: aprovar as novas (U magenta, λ e k_onda lima, k da mola azul-gelo). Alternativa para λ: cinza GEO, como comprimento comum (perde o par tempo × espaço).
4. Superposição: DECIDIDO A, família laranja.
5. Numeração: DECIDIDO `FÍSICA II · EP. NN · NOME DO EPISÓDIO`, contínua quando chegarem fluidos e termo; o nome do episódio vai sempre junto.
6. 3D: DECIDIDO 6 cenas + 5 extras (harmonógrafo, Wilberforce, slinky, espiral de fase, tubo transparente) = 11 cenas Three.js.
7. Tensão da corda: DECIDIDO F com índice T (na tela, $F_T$, T subscrito, sem underline; na fala "a tensão na corda").

Aprovado isso, o próximo passo é a proposta do 2.1-T1 (massa–mola e a equação do MHS) já no padrão.
