# yt_0074 · FÍSICA II · EP. 02 — Avaliação do preview v1 e HANDOFF v2 (só preview, 960×540 / 15 fps)

## 1. Veredito

**Ainda não vai para a narração.** A implementação seguiu bem os meus quadros-alvo (desvio ≤ 0,2 u, MHS com erro 0 px, 3D × Manim ≤ 1,5 px). O problema está em grande parte **nos próprios alvos v1**: origens e equilíbrios fora do cruzamento da grade, metade de baixo vazia, escalas misturadas, três cartões/rótulos sobrepostos e duas cenas 3D fracas. Vale o que o Kaio pediu: 3D alinhado na grade, sem poluir, legível, sem sobreposição. Memória relacionada: feedback-3d-grade-legivel (repeti o erro de conferir o alvo só depois).

Duração do preview: 22:20 (estimado 22:07). Aceitável; não cortar âncora.

## 2. Regras globais do v2 (valem para TODAS as cenas)

G1. **Tudo no cruzamento da grade.** Retícula do fundo: x = 0 ± n u, y = 0 ± n u (1 u = 120 px a 1080p). Origem dos eixos, posição de equilíbrio (x = 0 da mola), centro de círculo, cantos de cartão e de papel: **inteiros em u** (ou meio-inteiro só para texto). Hoje o equilíbrio fica em x = −3,5 u (entre linhas) e várias origens em (−6,8; −0,55), (−5,2; 1,1), (−3,5; −3,2): mover tudo para inteiros (ex.: equilíbrio em x = −3 ou −4).
G2. **Equilibrar o quadro.** Desenho ocupa x de −7 a +1 e y de +2,5 a −3,5 quando a coluna de conta está à direita (x ≥ 0,6). Proibido desenho só no terço superior esquerdo com a metade de baixo vazia (B1-2, B1-3, B1-6, B1-7, B3-1, B3-5, S1): centralizar o desenho verticalmente em y ≈ −0,5 ou aumentar a escala (×1,3–1,5).
G3. **Uma escala por cena.** Bancada e gráfico da mesma cena na mesma escala (1 u = 1 cm ou 1 u = 2 cm, nunca os dois). Bloco sempre **na mesma vertical** do marcador do gráfico/ponto do círculo.
G4. **Zero sobreposição.** Medir em pixel: rótulo × traço ≥ 12 px; cartão × linha de conta = 0 px de interseção. Rótulo de curva = junto da curva, na cor dela.
G5. Nada de elemento decorativo novo (sem partículas, brilho, sombra pesada). Cartão ENSINO MÉDIO e ✓ continuam como estão no padrão.

## 3. Correções por cena (tempo no preview v1 → o que mudar → aceite)

**H1 (0–37 s).** Roda pequena no canto, coluna central vazia, "LUZ" e setas minúsculas, sombra quase invisível, "COINCIDÊNCIA?" solto, painel Lissajous bege chapado. → Roda de raio 1,5 u com centro em (−4; 0,5); trilho/anteparo em y = −1,5; bloco-mola abaixo na vertical do ponto, equilíbrio em x = −4; setas de luz de 1 u e "LUZ" legível (≥ 20 px); sombra = traço grosso âmbar sobre o trilho. Painel Lissajous em moldura fina com a cor do fundo (sem bege), 3 × 3 u com canto em inteiro, em x ∈ [1; 4]. "COINCIDÊNCIA?" alinhado na coluna (x = 0,6; linha 1). Aceite: nada fora de inteiro; centro da roda em cruzamento.

**B1-1.** Gráfico em escala diferente da bancada; rótulo F longe do eixo. → mesma escala, F colado ao vetor (a ≤ 0,3 u do eixo).

**B1-2 (≈ 126–200 s).** O cartão ENSINO MÉDIO **corta a linha B1-2.1** (E = K + U = ½mv² + ½kx…). Defeito real. → cartão sobe para y = 3,3 (acima da linha 1 = 2,5) ou vai para a esquerda sobre o desenho; interseção com a conta = 0 px. Desenho desce para centralizar (G2).

**B1-3 (284–336 s).** Caixa final "dE/dt = 0" fora da coluna (x ≈ 0,3 em vez de 0,6) e metade de baixo vazia. → caixa alinhada à coluna x = 0,6 (mesma margem das linhas); bancada + barra E descem para y ≈ −1 e crescem ×1,3.

**B1-4.** Rótulo K cobre o segmento ciano/parábola; bloco acima ≈ +0,55 u fora do marcador do gráfico; cena carregada (2 parábolas + reta E + tracejados + grade). → bloco **diretamente sobre** o marcador (mesma escala, G3); rótulos K e U ao lado de cada parábola, na cor; remover um tracejado de cada par.

**B1-5.** "x" colide com o piso; gráfico x(t) colado no piso; "K, U" no eixo vertical; parte de baixo apertada. → x(t) com eixo próprio acima (origem em inteiro), legenda K/U à direita das curvas.

**B1-6.** Três barras sem ligação com o bloco; linha de texto chega a x ≈ 7,5. → bloco pequeno acima das barras na mesma vertical; texto ≤ 7,0 u.

**B1-7.** "MOLA REAL" e "U = ½kx²" desligados das curvas; metade direita vazia. → rótulos junto das curvas; conta/legenda na coluna da direita.

**B2-2 (fase/quadrante).** X vermelho grande + fantasma tracejado: agressivo e desalinhado. → fantasma = triângulo tracejado no 2º quadrante com ✗ pequeno e "cos φ > 0 não vale" em uma linha; eixos em (−5; −0,5) → **(−5; −1)**; rótulos dos quatro quadrantes (I–IV) com 20 px; caixa da calculadora na coluna.

**B2-3.** Seta verde a_Q sobrepõe o raio laranja. → a_Q sai do ponto Q para o centro **deslocada 0,15 u por rótulo** ou desenhada no lado externo; setas da sombra com rótulos v e a; vertical de projeção até o bloco.

**B2-4 (hélice 3D, 806–848 s) — a pior.** Órbita (823–828 s) parece ciclóide em laço, não hélice; texto do título "DE FRENTE: C…" aparece embaralhado enquanto escreve; depois da parada lateral (≈ 828,5 s) ficam **~17 s de cosseno parado** (828–845) sem Q em movimento. → (a) câmera oblíqua com elevação ≈ 25° e azimute ≈ 35°, **parada de 2,5 s** na vista em que a hélice lê como mola; (b) parede de fundo com o cosseno projetado, Q (e o ponto da projeção) continuam girando e subindo; (c) marcar T uma volta (chave tracejada na parede); (d) título só aparece escrito por inteiro, nunca em estado parcial sobreposto; (e) piso quadriculado em z = 0, origem em cruzamento; (f) no trecho 828–845 s, o ponto percorre o cosseno o tempo todo. Aceite: alinhamento 3D × Manim ≤ 2 px (mantido), nenhum quadro estático > 4 s sem ponto em movimento nesse trecho.

**B2-5.** "RAIO" sobre a seta do raio e o ponto; bloco no canto superior esquerdo fora da vertical do ponto; origem fora da grade. → origem (−4; −0,5); bloco sobre o ponto, equilíbrio na vertical do eixo; "RAIO" deslocado 0,3 u para fora.

**B2-6.** Só um estado (π/2) e metade direita-baixo vazia; círculo pequeno; x₁/x₂ sem legenda. → círculo ×1,4, dois ponteiros com cores x₁/x₂ e legenda colorida junto às curvas; segundo estado (π) mostrado depois do primeiro.

**B3-1.** "GIRA RÍGIDO" com seta curva é invenção minha: remover. Diagrama de fasores pequeno (×1,5), os dois pontos de sombra quase sobrepostos → separar verticalmente 0,5 u; baixo-direita ocupado pela soma.

**B3-2.** Rótulos A, A₁, A₂ ambíguos/soltos; mini-caixas grandes, setas pequenas, sem curva resultante. → triângulo de fasores maior (A₁ laranja claro, A₂ escuro, A em branco), cada rótulo ao lado do seu vetor; mini-caixas viram só 3 pequenas legendas; mostrar a curva resultante x = A cos(ωt + φ) ao lado.

**B3-3 (batimentos).** Triângulo de fasores minúsculo; "O ESCURO ULTRAPASSA DEVAGAR" solto; diapasões = dois palitos; "439 HZ E 441 HZ" encosta no "1 s"; onda de −7 a +7 u com duas curvas finas poluindo; ponto branco na envoltória sem sentido. → onda em x ∈ [−6; 0] (cabe na coluna), curvas finas rotuladas "439 Hz" e "441 Hz" na cor delas, envoltória pontilhada, chave "1 s" 0,5 u abaixo do texto; remover ponto branco; diapasões desenhados como U com cabo, em inteiros.

**B3-4 (Elipse, 1145–1211 s).** Pequena e carregada; círculos de referência só com seta; blocos rosa **sem mola** (sem sentido); numerais 0–7 minúsculos; δ solto; metade de baixo vazia. → escala ×1,4 com origem em (−4; −0,5); círculos de referência **ligados** ao eixo por tracejado; trocar caixas rosa por blocos curtos sobre trilho com mola; numerais ≥ 18 px; δ na coluna do desenho. Nos tempos 1165–1180 s a segunda linha de conta aparece **sobreposta** (transformação em curso com duas linhas em y = 2,5 e ≈ 1,9): garantir que a linha antiga some antes de a nova aparecer. A caixa verde "x²/A² + y²/B²…" é escrita à vista (ok).

**B3-5.** Só mostra o círculo (laranja + tracejado branco "contas"): falta mostrar que ele **é a soma de dois MHS** (projeções em x e y, bloquinhos). → manter, adicionar as duas projeções sobre os eixos e dois pequenos blocos nas bordas, cada um na vertical/horizontal do ponto.

**B3-6 grade (1240–1275 s).** Ok; metade da direita vazia, rótulos de δ e de razão pequenos (≥ 18 px). Observação: razões abertas (2:3 com δ = 0 ou π/2) lembrar que são pontas abertas; o texto de aceite é "figura fecha se ω₁/ω₂ racional".

**B3-6 harmonógrafo 3D (1275–1292 s) — fraco.** Retângulos escuros pesados, papel bege chapado, braço da caneta como barra que vai ao trilho lateral, "PAPEL ↔" / "CANETA ↕" soltos fora da máquina, traço denso (≥ 15 laços sobrepostos). → máquina limpa: mesa fina, papel claro com borda, **caneta = ponta vertical** que só se move em y, **papel = prancheta** que só se move em x (movimento óbvio); rótulos PAPEL ↔ e CANETA ↕ **colados** à peça (≤ 0,3 u); traço com no máx. 6 laços visíveis (decaimento mais rápido ou apagar laços antigos); bordas da mesa/papel em múltiplos inteiros; câmera: diagonal → vista de cima em 3 s e **parada** até o fim. Aceite: alinhamento 3D × Manim ≤ 2 px; ver o traço desenhando.

**S1.** Ok, mas esparso: aumentar tamanho e centralizar em y ≈ 0 (G2).

**S2 (1310–1340 s).** O mini-harmonógrafo está cortado (barra da caneta cortada na borda do papel); a seta F ao lado não sugere pêndulo, então o gancho "COM GRAVIDADE NO LUGAR DA MOLA, AINDA É MHS?" não se entende. Além disso, **1328 s tem tela vazia** (≈ 4–5 s sem nada entre CTA e S2). → desenho do gancho: bloco-na-mola (esquerda) × **massa pendurada em fio** (direita) com F e "GRAVIDADE", sem L, g nem fórmula; sem harmonógrafo; tela do S2 entra no máx. 0,5 s depois do CTA (Q-VAZIO ≤ 0,5 s). **Mudança de desenho do gancho**: alinhada com o T3 (yt_0075 · EP. 03), que paga a pergunta.

## 4. Telas estáticas (só candidatas, não é portão)

Mais de 8 s sem movimento: 55–76 s, 141–150, 153–166, 172–186, 323–340 (16 s), 561–571, 597–611, 1059–1072. Cada uma só é defeito se a tela estiver vazia ou a voz falar de algo ainda não desenhado; checar com a narração v1.1 (as linhas já têm gatilho). Prioridade: 323–340 s e 828–845 s (hélice).

## 5. O que NÃO mexer

Cartão ENSINO MÉDIO/✓ (forma e selo), cores das grandezas, caneta glifo a glifo, ordem das cenas (PH → PA → PB1 → PB2 → PB3 → PS), narração v1.1, fundo 43. P0 já aplicado pelo yt_0073.

## 6. Entrega do v2 (preview 960×540 / 15 fps; só as cenas afetadas)

Reaproveitar o render dos lotes não afetados. Lotes: PB1 (B1-1…B1-7), PB2 (B2-2…B2-6), PB3 (B3-1…B3-6), PH, PS. Relatório: por cena, antes/depois, medição de pixel das sobreposições (G4), lista "fora do cruzamento" zerada em `grade_v2.txt`, alinhamento 3D (≤ 2 px). Parar no preview; **sem voz, SRT, 1080p ou entrega.**

## 7. Pendências com o Kaio

1. Confirmar numeração yt_0074 · EP. 02.
2. Mudar o desenho do gancho do S2 para massa em fio (recomendado)?
3. (Resolvido em 2026-11-29: Kaio aprovou S2 com massa em fio e EP. 02.)

## 8. Quadros-alvo v2 (pasta quadros_alvo_v2/)
Novos na grade: 01 H1, 05 B1-2, 12 B2-2, 14 B2-4, 15 B2-5, 23 B3-6 harmonógrafo, 25 S2 (S2 já com massa em fio, decisão do Kaio). Os alvos 14 e 23 são mocks 2D: valem para **posições** (origem em cruzamento, eixo t, parede com o cosseno, chave T, trilhos, papel 6×4 u, caneta/papel) e para a lista de elementos; a **forma** da hélice e do traço vem do Three.js (hélice legível como mola: 4 voltas de passo 2,4 u, ≥ 3 voltas visíveis, câmera parada 2,5 s). Os outros 18 alvos são os do v1: aplicar G1–G5 e o §3 por cima.
Ordem sugerida dos lotes: PB1 → PB2 (com a hélice) → PB3 (com o harmonógrafo) → PH → PS. Só preview; sem voz, SRT, 1080p ou entrega.
