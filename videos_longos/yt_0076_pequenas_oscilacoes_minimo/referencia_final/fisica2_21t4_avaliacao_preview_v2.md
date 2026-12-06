# yt_0076 · 2.1-T4 · Avaliação do preview v2 (960×540, 15 fps, 19:48,67)

Revisado: os 81 quadros de 15 em 15 s (14 pranchas em resolução cheia), mais quadros 1 a 1 nos trechos suspeitos (728–740 s, 1113/1118 s) e os 13 relatórios do QA. Não vi cada segundo dos 19 min; a lista abaixo é o que apareceu nos pontos amostrados.

## Veredito
**Desenho aprovado, com 8 microcorreções.** A rodada v2 resolveu o que mais incomodava: a tigela agora é fosca, pequena e com o gelo sempre visível; x(t) com T grande e cosseno fantasma; B2-3 e B2-4 sem corte; lupa 2D no B2-5; pêndulos com ponto em U(θ); legenda e eixo λ no B4-4. Portões novos todos passaram (nada cortado, FadeIn = 0, cubo visível em 717 quadros, texto ≥ 20 px, 3D × Manim 0,015 px).
Já dá para seguir para a narração **depois** das microcorreções, sem nova rodada de preview inteira: só os beats afetados.

## Microcorreções (M1–M8)
- **M1, terço inferior vazio (o mais visível).** Em 0120–0300 s (B1-1, B1-2, B1-3, B2-1), 0750–0800 s (B4-1/B4-2) e 0990–1020 s (B5-1) o eixo x fica em y ≈ −2,0 e o último terço da tela (até y = −3,6) não é usado. Ampliar o gráfico principal ~1,25× e descer o eixo para y ≈ −3,0.
- **M2, caixa do R1 (0075–0105 s).** Conteúdo só na metade de cima, terço inferior da caixa vazio. Reduzir a altura ou centralizar (já pedido na v2, não feito).
- **M3, LJ pequeno (B4-1, 0750–0795 s).** Poço ocupa ~40 % da largura. Ampliar (r de 0,85 a 2 R₀ em ≥ 7 u). No B4-2 manter o inset de zoom e ampliá-lo.
- **M4, receita (0555–0570 s).** "COMPRIMENTO NATURAL" ainda encosta na linha de g/L: levar para a direita da mola, abaixo do tracejado.
- **M5, conta no arame (0465 s).** "PÊNDULO DE COMPRIMENTO R" toca o tracejado do pêndulo: afastar ≥ 8 px.
- **M6, topo (0675 s).** O arco amarelo de φ passa sobre a base da haste: mover arco e rótulo para o lado oposto.
- **M7, B2-3 (0390–0405 s).** Os painéis ×1/×4/×16 não estão ligados às janelas da curva: tracejados finos de cada janela ao seu painel; curva da esquerda ~1,3× maior.
- **M8, AFM (1095–1125 s).** As duas curvas (haste × haste + superfície) quase coincidem, a diferença de 0,25 % não se enxerga. Opção: exagerar a diferença no desenho com a etiqueta "ESCALA EXAGERADA". Se o Kaio preferir o desenho fiel, só trocar a legenda por cores (tracejado azul-gelo × branco).

## Observações sem ação
- Quadro 735 s: palco vazio por ≤ 0,5 s na troca B3-4 → B4-1 (portão passou). Se for fácil, desenhar o palco novo antes de trocar o título.
- Escritas parciais (0345, 0465, 0795 s) são a caneta no meio do traço, não defeito.
- A grade do fundo está alinhada (erro 0 px nos stills); os eixos dos gráficos nascem nela.

## Decisões pendentes do Kaio
EP. 04 (provisório); M8 (exagerar ou não); se traz refino do GPT da narração v1.1 antes da voz.
