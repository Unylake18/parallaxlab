# yt_0077 · 2.1-E1 · Avaliação do preview v2 (540p/15 fps, 46:58)

Avaliado em 2026-11-30 sobre `yt_0077_preview_v2_540p15.mp4`, os 31 stills 1080p, os 2.819 quadros de 1 fps, as emendas e os QAs automáticos.

## Veredito

**Ainda não estamos prontos para a voz.** A matemática, a ordem das contas, o sincronismo (202/202 gatilhos, atraso 0,00 s), a escrita a caneta (186 passos em ordem, FLASH = 0) e o alinhamento 3D × Manim (0,013 px) estão corretos. O que falta é a **tela**: o Kaio tem razão. As peças 3D estão chapadas e pequenas, vários vetores flutuam soltos do corpo, há rótulos cortando bordas, e quase todas as cenas deixam a metade de cima do palco vazia enquanto o desenho se espreme embaixo à esquerda. A narração v2.1 já está refinada e não muda; falta **uma rodada v3 só de tela (sem voz)**, e então o HANDOFF FINAL com voz.

QA automático (todos os 10 portões passam) não pega isto: ele mede atraso, ordem, vazio, alinhamento, não legibilidade.

## Regras gerais da v3 (valem para todas as cenas)

- **G1 · Palco ocupa o palco.** Aparato à esquerda ocupa a caixa x ∈ [−7,2; −0,8] u × y ∈ [2,4; −2,2] u (≈ 5,4 × 4,6 u). Hoje as cenas E1, E3, E5, E6, E9, E11-1 usam só a faixa de baixo (~1,5 u de altura). Escalar o aparato (×1,6 a ×2) para ocupar a altura.
- **G2 · Grade de 1 u (120 px).** Cantos de parede, chão, centros de círculo, base de molas e topo de suporte em múltiplos de 0,5 u. Medido por script: tolerância ≤ 1 px do 1080p (hoje paredes saem 22 px do chão, caixa d'água fora da régua, etc.).
- **G3 · Vetor nasce no corpo.** Toda seta (v, a, F, mg, N) começa na borda ou no centro do corpo que ela descreve, comprimento ≥ 0,5 u, nunca solta no ar nem empilhada sobre outra seta da mesma direção (a e F redundantes: mostrar uma por vez ou lado a lado com 0,3 u de folga).
- **G4 · Rótulo fora do corpo.** Nenhum texto cruza borda de sólido, linha de régua ou tracejado; folga mínima 0,2 u (24 px). QA por pixel, não "por construção".
- **G5 · Material.** Sólidos (bloco, bandeja, carne, prato, caixa d'água, régua, cais, esfera) em Three.js com 2 tons de face (frente + lateral superior) e borda clara de 2 px; nada de caixa cinza lisa. Sem sombra, sem brilho, sem partícula.
- **G6 · Molas.** Hélice com passo ≥ 0,4 u (48 px) e no máximo 10 voltas; mola longa vira mola com menos voltas, não mais densa. Raio 0,16–0,20 u.
- **G7 · Sem tracejado atravessando o palco.** Linhas-guia ≤ 2 por quadro, cada uma ≤ 3 u, exceto a de comparação do E10-4 (CM do V × bolinha), que fica.
- **G8 · Cartão DADOS.** Título "DADOS" com 0,15 u de folga da 1ª linha (hoje encosta); manter y −2,55…−3,55.
- **G9 · Vazios.** Nenhum quadro com palco vazio > 0,5 s; palco novo no 1º gatilho.

## Correções por cena

| Cena | O que vi (still 1080p / quadro) | Correção v3 |
|---|---|---|
| **H1** bolinha rola | Linha tracejada amarela inclinada cruza a tela entre bloco e esfera. Calhas pequenas no canto de cima, metade de baixo vazia. Fórmula "DESLIZA SEM ATRITO" fora de centro (x ≈ −7,2). Bloco é caixa cinza inclinada, chata. **Vazio de 0,60 s em 51,73 s e um objeto minúsculo ilegível em ≈ (380, 185) px do quadro 540p aos 52 s** (resíduo de limpeza do palco) | Tirar a tracejada. Duas calhas lado a lado, cada uma com 2,6 u de largura, centradas em x = −5,0 e x = −1,6 u, y do fundo = 0,6 u, ocupando o palco da esquerda. Bloco como sólido com face frontal. Fórmula centrada sob "DESLIZA". Eliminar o resíduo: limpar o grupo antes do fade (conferir no quadro 52 s e no 51,73–52,33). |
| **A1** | OK | — |
| **H2** receita | OK (cartão ocupa o palco). Os 4 círculos poderiam ter o número em Space Grotesk 600 | Só conferir o alinhamento da coluna em x = 2,4 u. |
| **E1-1** | DADOS colado ao título; parede passa 22 px do chão | G8; parede termina no chão (y de topo do chão = base da parede). |
| **E1-2** | Círculo toca o topo da parede e a seta v; v flutua solta do bloco; a e F empilhadas | Subir círculo 0,5 u; v sai do centro do bloco; mostrar a e F em quadros diferentes (a ao ler a equação, F ao ligar a F = −kx). |
| **E2** barco | Caixa d'água colada na borda esquerda (x ≈ 0) e a borda direita (x ≈ 516 px do 960) corta "+10 cm / 0 / −20 cm"; pernas do cais dentro da água | Caixa d'água de x = −6,6 a −1,4 u; régua fora dela, em x = −1,0 u; cais ancorado no fundo, não no meio da água; círculo continua em cruzamento da grade. |
| **E3** bloquinho | Setas a e f flutuam longe do bloco pequeno; "NO EXTREMO" flutua | Setas saindo do bloco m (a de cima do centro, f da borda inferior com folga 0,1 u); rótulo ao lado do ponto extremo com tracinho de 0,3 u. |
| **E4-1** esfera × prato | Dois "A" diferentes (laranja no eixo, branco no fantasma); diagrama "NA ESFERA" flutua com disco escuro vazio; esfera cinza chata | Um só "A" (laranja, no eixo); o diagrama vira esfera real com setas N e mg saindo dela; esfera com sombreamento de duas faces. |
| **E4-2** | Bom (equilíbrio alinhado ao centro do círculo) | Manter; conferir no quadro τ = 0,22 s o destaque do desprendimento (ok em medida). |
| **E5-1** | Carne e prato como caixas cinza; diagrama só embaixo à esquerda, resto vazio | G1 e G5: prato e carne maiores (×1,6), mola com 8 voltas, h marcado com colchete fora do corpo. |
| **E5-2** | **Mais apertada de todas.** Mini-círculo pequeno, rótulos y₀, v₀/ω, A em cima de tracejados, da seta V e do prato | Dividir em dois: (1) palco = prato + mola + 3 linhas de nível (nível natural, equilíbrio novo, equilíbrio velho) com rótulos à direita; (2) círculo de fase em tamanho cheio (raio 1,2 u) em x = −2,6 depois que o aparato sobe (o aparato sai do palco, não fica espremido). |
| **E6-1** | Bom; hélice densa, setas de força pequenas | G6; setas de força ≥ 0,7 u. |
| **E6-2** | **Pequena esfera/artefato sobre a mola na junção** (≈ x 408, y 455 do 540p); linha "CORTE" e "MEIA MOLA" fora do eixo da mola principal | Remover o artefato (marcador da junção deve ser um tracinho vertical de 0,3 u, não esfera); alinhar CORTE e MEIA MOLA ao eixo y da mola principal. |
| **E7** densímetro | Bom; haste com escala OK; "MARCA DO EQUILÍBRIO" sobrepõe o tracejado | Mover o texto 0,2 u para a esquerda; seta ρgAy sai do fundo do bulbo, não flutua na água. |
| **E8-1** | Gráfico U(x) claro, bom. Círculo de fase pequeno fora do grid | Círculo raio 0,9 u centrado em cruzamento; rótulo −147° fora do arco. |
| **E8-2** | Bom; barra U/K ok. Legenda inferior comprida | Quebrar em duas linhas (4 largadas / depois de T/4). |
| **E9-1** | Bom; mola das esferas bem fina | G6; esferas sólidas com as duas setas v₁, v₂ saindo do centro. |
| **E9-2** | (não revisado em still; só movimento medido OK) | Conferir colisão e x₁ = −x₂ no quadro do toque (t de tela 103,07 s). |
| **E10-1** sino | Haste branca cruza o corpo do sino; chaves L e d inclinadas, ilegíveis; cor do sino enlameada | Haste em 2 px a 60 % de opacidade dentro do sino; chaves L e d redesenhadas na vertical (projeção) com rótulo fora do sino; sino com 2 tons (ouro + sombra), sem textura. |
| **E10-2** | Boa; "MOLA NO MEIO" ok | Estiramento (l/2)θ e braço l/2 com rótulos mais distantes da haste (0,3 u). |
| **E10-3** régua | Régua de 2,6 u, inclinada, no canto de cima; "l" solto no ar, sem medida | "l" vira colchete vertical colado à régua (do topo à ponta); gráfico T(s) fica, sobre a grade. |
| **E10-4** arame V | Bom; só o ponto CM e o tracejado | Manter. Folga entre pivô e "d" (0,2 u). |
| **E11-1** atalho | Três aparatos pequenos no meio, metade de baixo vazia | Escala ×1,6; aparatos em y ≈ 0; q rótulos sob cada um; E de massa-mola sob o primeiro. |
| **E11-2** mola com massa | Setas v em escala visível; ok; dm sobre a espira | Manter; dm com colchete 0,2 u acima da espira, sem tocar. |
| **E11-3** calha | Boa; sólida | Manter. Tracejado do pêndulo ≤ 3 u. |
| **E11-4** HCl | Boa. **Vazio de 0,53 s em 2445,60 s** (+106,78 s do lote) | Entrar com o gráfico U(r) no mesmo gatilho em que o desenho sai. |
| **E12-1** | Ok, mas ondas embaixo apertadas contra o "t" | Subir as ondas 0,3 u, "t" fora da última crista. |
| **E12-2** violino | Bom; envelope claro; "1 s DE SOM" no limite da borda esquerda | Mover para x = −6,9 u. |
| **E12-3** | Bom; (a) e (b) ok | Círculos com raio 0,9 u em cruzamentos de grade. |
| **S1, S2** | Ok; S2 ainda com os tracinhos laranja soltos sem rótulo | Rótulo "A" ou tirar os tracinhos. |

## Didática e animação

1. **E5-2** é a cena com mais informação e menos espaço: tirar o aparato antes do círculo resolve a densidade sem tirar conteúdo.
2. **E1-2**: a e F lado a lado desde o início dá ideia de duas grandezas; mostrar F = −kx primeiro e só depois a, como na receita.
3. **E4-1/E4-2**: manter a sequência "onde" → "quando" com o mesmo eixo y; já funciona.
4. Transições entre lotes (emendas): todas passam pelo fundo limpo com título entrando, sem cortes secos, sem quadro vazio > 0,5 s exceto os dois acima.
5. Nada de efeito novo: sem rastro, pulso ou brilho, como pediu o Kaio.

## Próximo passo

Se o Kaio concordar, entrego: (1) handoff v3 de tela, sem voz, com alvos v3 das cenas mais mexidas (H1, E1-2, E2, E3, E4-1, E5-1, E5-2, E6-2, E10-1, E10-3, E11-1); (2) depois do preview v3 aprovado, o HANDOFF FINAL com voz v2.1, 1080p e entrega.
