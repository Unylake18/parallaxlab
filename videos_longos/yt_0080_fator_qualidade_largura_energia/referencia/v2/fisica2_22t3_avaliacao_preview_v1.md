# F2-2.2-T3 (yt_0080 · EP. 08) — Avaliação do preview v1

Veredito: NÃO está pronto para a narração. Faltam uma rodada de correções (v2) e a refação do 3D. O desenho e a física estão certos; o problema é acabamento, tela parada e o 3D.

## A. Medidas (script do próprio QA + minha conferência)
1. Portões: 11 de 13. Falhou o 1 (borda) e o 7 (tela parada).
2. Tela parada: 18,1 % do vídeo; 12 trechos ≥ 6 s: 1,7→8,9 · 406→416 · 419→430 · 786→792 · 810→817 · 835→846 · 850→860 · 867→879 · 940→946 · 967→973 · 989→995 · 1126→1133. Alvo v2: zero trechos ≥ 6 s; o que persiste fica parado, mas algo (caneta, cursor, traço do gráfico, mola) sempre se move.
3. Borda: o QA acusou só 2 itens do B4-4 (cartão da suspensão x −7,85…−5,35 e o texto "0,1" em x −7,72). Eu achei mais: o disco do motor (B1-5, B3-1, B3-2, S1) começa em x ≈ −7,9, fora de ±7,65; "TOCA MILHARES DE VOLTAS" vaza do cartão do quartzo no B4-4. A auditoria não pega esses.
4. Atraso máximo de gatilho +1,27 s (limite combinado 0,2 s para voz contínua; no preview silencioso aceito, mas confira na v2).

## B. Quadro a quadro (o que mudar)
- H1/A1: ponto e linha brancos sem explicação; ícone "chama" lembra sino; rótulo "RETOMADA" desnecessário (a fala já situa).
- B1-2: `⟨cos² ωt⟩ = ½` solto no canto superior direito, sem origem; ou entra na conta ou sai.
- B1-5: bom. Só alinhar os dois gráficos ao mesmo x de partida e dar ao "E" o mesmo nível do rótulo.
- B1-6: o ponto branco sobre o eixo (cursor) aparece sem a bancada que o explica; ligar ao ω da bancada ou tirar.
- B2-1: Δω está numa chave embaixo de ω₀, longe dos dois pontos; vira uma seta dupla na altura de Pmáx/2 entre ω₋ e ω₊, com Δω ao lado. ω₋/ω₊ pequenos demais.
- B2-2: "CADA UMA NA PRÓPRIA ALTURA" invade a coluna da conta (termina em x≈990); "5,94" e "6,74" estão longe dos pontilhados que nomeiam e o ar não tem rótulo; "NO PICO" e "NA MEIA POTÊNCIA:" saem em fonte de texto dentro de fórmula (quebra o tamanho). Refazer em MathTex com `\text{}` na mesma altura.
- B2-3: curvas de energia com degraus feios (ondulação em 2ω); alisar a envoltória e mostrar só a exponencial com o traço fino da oscilação; rótulos Δω flutuando sem ligação com as curvas.
- B3-1: disco do motor na borda; diagrama MOTOR → medidor → AMORTECEDOR espalhado, "VOLTA 42" solto, sem ligação ao ciclo; duas linhas de texto coladas acima do medidor. A bancada encosta quase na coluna da conta.
- B3-2: mesma borda do disco; boa a conta com cancelamento, mas a mola da água parece comprimida sem motivo (comprimento de equilíbrio igual nas duas).
- B3-3 altura: "A(0) = 2 cm" bate na curva; o cartão "ALTURA / Q" flutua no meio do gráfico sem ligar a nada; canto inferior direito vazio.
- B3-3 tempo: "4 %" e "IDAS E VOLTAS" próximos demais dos pontilhados; os dois miniaturas LARGURA/ALTURA ótimas, mas o desenho da água e do ar na mesma escala de tempo some a água.
- B3-4: régua log densa, ticks minúsculos; "0,71 SEM PICO" e "½ CRÍTICO" colados; tabela legível, mas parada em 100 %.
- B4-1: bom. "-0,6" com hífen, usar sinal de menos; "LORENTZIANA" tracejado sem amostra de linha na legenda.
- B4-2 (3D, o pior): de frente, a malha vira uma cortina densa com moiré; o pico cortado no teto parece defeito (pede "PICOS CORTADOS NO TETO" como desculpa); a curva roxa dos meios de potência mergulha abaixo da superfície; o objeto ocupa só a metade esquerda; o rótulo "b" na altura da superfície confunde (b é a profundidade). De lado, a crista 1/b se perde entre a malha e duas curvas roxas. De cima, um quadrado azul chapado com um brilho embaixo; as setas Δω ótimas, mas faltam os valores de b ao lado de cada V.
- B4-3: bom; a régua de ticks e as duas curvas desiguais; os pontos brancos sem rótulo.
- B4-4: cartões fora da borda; "TOCA MILHARES DE VOLTAS" vaza; o cartão da suspensão pequeno demais para o desenho.
- S1: três blocos competem (bancadas pequenas + gráfico); legível, mas o gráfico encosta nas bancadas.
- S2: ok; só a pergunta sobre o diapasão e o gráfico.

## C. Plano do 3D (cordilheira) para a v2
- Câmera ortográfica, eixos sobre a retícula inteira (origem em cruzamento inteiro), objeto centralizado na metade esquerda e a conta na direita.
- Malha menos densa (linhas de ω e de b a cada passo inteiro de b da bancada, 8 a 12 linhas), sem moiré; a superfície preenchida com cor sólida translúcida e linhas finas.
- Teto: escolher a escala para o pico de b = 0,10 caber inteiro; sem "cortado no teto".
- Curvas dos meios de potência desenhadas SOBRE a superfície (altura Pmáx/2), não em y negativo.
- Rótulos pelo Manim, com b na profundidade, ⟨P⟩ na altura, ω/ω₀ na base.

## D. Decisão
Próximo: alvos v2 + handoff v2 (com a seção "Liberdade de acabamento") antes da narração. A narração v1.2 não muda, a não ser o ajuste do B2-2 que depende do que for decidido sobre "NO PICO".
