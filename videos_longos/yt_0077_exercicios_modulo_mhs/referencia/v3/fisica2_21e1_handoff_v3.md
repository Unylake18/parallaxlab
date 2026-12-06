# HANDOFF v3 · yt_0077 · FÍSICA II · EP. 05 · Exercícios do módulo: movimento harmônico simples · CORREÇÃO DE TELA (preview, sem voz)

> Para o **Claude Code** no repositório. Esta é uma rodada **só de tela** sobre o preview v2 que o Kaio já viu. Nada de voz, SRT, 1080p, master, entrega, commit, branch ou push.
> **Continua valendo o handoff v2** (`fisica2_21e1_handoff_v2.md` e o zip v2): fundo, caneta, coluna, gatilhos, narração v2.1, contas, estrutura de lotes. **Este v3 só troca o que está escrito abaixo.** Onde v2 e v3 divergirem, vale o v3.
> Por quê: o QA automático do v2 passou 10 de 10, mas o Kaio reprovou a tela: 3D chapado e pequeno, vetores soltos, rótulos cruzando bordas, palco usado só embaixo, uma cena apertada (E5-2), artefatos e dois vazios. A narração v2.1 **não muda**.
> Medidas em unidades do Manim (1 u = 120 px a 1080p; x_px = 960 + 120x, y_px = 540 − 120y).

## 1. Fontes de verdade desta rodada

1. `referencia/quadros_alvo_v3/*.jpg` (13 alvos novos) + `00_folha_contato_v3_alterados.jpg`. **Posição, tamanho e cor.** O gerador é `qa21e1_v3.py` (mesmo uso do v2: `TRES_RUN=<pasta com three@0.160.0 e playwright> python3 qa21e1_v3.py <saida> [chaves]`).
2. As 18 cenas que **não** têm alvo novo continuam com `quadros_alvo_v2/`, mais as microcorreções do §4.
3. `referencia/fisica2_21e1_avaliacao_preview_v2.md`: o que o Kaio reprovou e por quê.
4. A camada Three.js mudou em **duas** coisas (arquivo `quadros_alvo_v3/three/cena.html`): `bloco` agora é caixa de cantos chanfrados (`RoundedBoxGeometry`, raio ≤ 0,045 u, 4 segmentos), para ter aresta clara e não parecer chapado; material `placa` mais claro (`#6C7B96`, metalness 0,45, roughness 0,40). Sem sombra, sem brilho, sem partícula, como antes. **Use esse `cena.html` no vídeo.**

## 2. Regras gerais da v3 (valem em todas as cenas, inclusive as sem alvo novo)

- **G1 · Palco ocupado.** Aparato do lado esquerdo na caixa x ∈ [−7,2; −0,8] × y ∈ [2,4; −2,2]. Nada abaixo de y = −3,6 (como antes).
- **G2 · Grade de 1 u.** Cantos de parede, piso, centro de círculo e topo de suporte em múltiplos de 0,5 u; tolerância 1 px no 1080p. **Piso sob a parede:** o piso começa 0,18 u antes do pé da parede (corrigido em `banc3d`); a parede nunca passa do piso.
- **G3 · Vetor encostado.** Toda seta nasce na face ou no centro do corpo, comprimento ≥ 0,5 u. Para velocidade de corpo largo, pode ficar ao lado a ≤ 0,35 u da face. Duas setas da mesma direção ficam a 0,3 u uma da outra.
- **G4 · Rótulo fora do corpo.** Nenhum texto cruza borda de sólido, régua ou tracejado; folga 0,2 u (24 px).
- **G6 · Molas.** Passo ≥ 0,4 u (48 px), no máximo 10 voltas, raio 0,13–0,30 u (já nos alvos: `n` de cada `helice`).
- **G7 · Tracejados.** No máximo 2 por quadro, cada um ≤ 3 u. Exceção: a comparação do E10-4.
- **G8 · Cartão DADOS.** Topo em y = −2,45 (antes −2,55); título a 0,16 u do topo; linhas em y1 − 0,55 e y1 − 0,94. Texto nunca passa da borda do cartão (E5-1 tinha 1 linha de 6,9 u num cartão de 6,6 u: agora são 2 linhas).
- **G9 · Vazios.** Nenhum quadro com palco vazio > 0,5 s; palco novo no 1º gatilho.

## 3. Cenas com alvo novo (o que mudou)

| Alvo | Lote | Mudança | Medidas (u) |
|---|---|---|---|
| 01 H1 | PH | Calhas maiores e mais altas; **sem tracejado amarelo**; fórmula centrada; bloco de 0,5 u com chanfro, esfera r = 0,30 | calhas R = 3,0, centros em x = ∓3,6, cy = 3,6 (fundo y = 0,6); DESLIZA/ROLA y = −0,05; fórmula x = 0, y = −0,95; pergunta y = −1,95 |
| 04 E1-1 | PE1 | Bancada maior, parede encostada no piso | piso y = −0,6; bloco 1,0 × 1,0 em x = −2,9; parede x = −6,9 (h 1,9); eixo y = −1,15 |
| 05 E1-2 | PE1 | v sai do topo do bloco; a e F saem da face direita, 0,3 u entre elas; círculo mais alto | piso y = −2,0; bloco 0,75; círculo (−3,8; 1,4) r = 1,85; v em y = −1,23 de x_b para a esquerda 1,0; a em y = −1,48, F em y = −1,8, ambas 0,7 u |
| 06 E2 | PE2 | Água e cais sem cortar a régua; água e cais acabam em y = −2,15 (antes −2,45, encostavam no DADOS) | cais x ∈ [−7,2; −6,1]; água x ∈ [−6,1; −4,2]; barco x = −5,15; régua x = −3,9; círculo (−1,3; 0) |
| 07 E3 | PE3 | Bloco M 1,5 × 0,9, bloquinho m 0,6 × 0,6; f e a saem da face esquerda de m; NO EXTREMO sobre o bloco | piso y = −1,2; M em x = −2,8; f em y = +0,15, a em y = −0,15, 0,8 u para a esquerda, saindo de x = −3,1 |
| 08 E4-1 | PE4 | **Um só "A"** (laranja, no eixo, rótulo −A); sem "A" branco no fantasma; diagrama NA ESFERA com esfera 3D e setas saindo dela; texto do DADOS troca "(PONTO A)" por "(EM −A)" e a coluna "ACIMA DO PONTO A" por "ACIMA DE −A" | diagrama em (−1,5; 2,2), r = 0,30, setas 0,62 u |
| 09 E4-2 | PE4 | Mesmo que o 08 (sem "A" no fantasma, mola com 8 voltas) | — |
| 10 E5-1 | PE5 | Tudo ×1,5 (1 u = 16,7 cm), h = 2,4 u; v ao lado da carne a 1,4 u do centro, sem tocar o rótulo m_c; DADOS em 2 linhas | chão y = −2,2; prato y = −0,6 (w 1,7); carne 1,0 × 0,6 em x = −4,6, y = 2,16; v em x = −3,2 |
| 11 E5-2 | PE5 | **Cena refeita:** aparato à esquerda e círculo grande à direita da área de desenho (antes, mini-círculo espremido); níveis com rótulos curtos (EQ. ANTIGO / EQ. NOVO); sem seta y (a coluna já diz "y para baixo") | chão y = −1,6; prato y = 0,0; novo equilíbrio y = −0,32; círculo (−2,0; 0,5) r = 1,236; y₀ = 0,323 vertical, v₀/ω = 1,194 horizontal |
| 13 E6-2 | PE6 | **Sem a esfera no ponto de junção** (era o artefato): vira um traço branco de 0,4 u; mola cortada alinhada à principal (mesmo topo e mesma base) com teto próprio; CORTE no meio exato | TETO 2,9; base y = −0,95; corte y = 0,975; molas n = 4 / 3 (esquerda) e n = 7 (direita) |
| 19 E10-1 | PE10 | Chaves L e d **verticais**, fora do sino | d em x = −5,5 (y de 0,7 a 2,7); L em x = −6,2 (y de −0,24 a 2,7) |
| 21 E10-3 | PE10 | "l" vira colchete vertical colado à régua | x = −3,62, y de 0,90 a 3,44 |
| 23 E11-1 | PE11 | Três aparatos maiores, espalhados; q e energia sob cada um | bloco-mola x ∈ [−7,1; −5,0]; pêndulo pivô (−3,5; 2,8) L = 2,0; calha cx = −1,0, R = 1,7; q em y = −0,45; energia em y = −1,2 |

## 4. Microcorreções sem alvo novo (use o alvo v2 e aplique)

- **PH · H1, aos 51,73 s (Q-VAZIO 0,60 s) e 52 s:** no preview v2 há um objeto minúsculo e ilegível em ≈ (380, 185) px do 960×540, resíduo da limpeza do palco. Limpe o grupo antes do fade e acrescente o QA **Q-ARTEFATO** (§5). O 1º gatilho de H2 já deve ter o palco novo.
- **PE7 · E7:** "MARCA DO EQUILÍBRIO" 0,2 u mais à esquerda (hoje encosta no tracejado); a seta ρgAy nasce do fundo do bulbo.
- **PE8 · E8-1:** círculo r = 0,9 u centrado em cruzamento da grade; "−147°" fora do arco. **E8-2:** legenda em duas linhas.
- **PE9 · E9-1:** esferas com as setas v₁, v₂ saindo do centro.
- **PE10 · E10-1:** haste do badalo em 2 px a 60 % de opacidade dentro do sino (hoje cruza o corpo como uma risca branca; precisa de alteração no objeto `sino`, parâmetro `haste_alpha`). E10-2: rótulos (l/2)θ e l/2 a 0,3 u da haste.
- **PE11 · E11-4, aos 2.445,60 s (+106,78 s do lote):** vazio de 0,53 s; o gráfico U(r) entra no **mesmo gatilho** em que o desenho sai.
- **PE12 · E12-1:** ondas 0,3 u mais para cima; "t" fora da última crista. **E12-2:** "1 s DE SOM" em x = −6,9.
- **PS · S2:** os dois tracinhos laranja soltos recebem rótulo A ou saem.

## 5. QA da rodada (rode no fim, uma vez)

1. Os 10 portões do v2 continuam (atraso 0,00 s, FLASH = 0, ordem da caneta, alinhamento 3D ≤ 2 px, sem rótulo de nível, Q-VAZIO ≤ 0,5 s).
2. **Q-GRADE:** para cada alvo novo, cantos de parede/piso/suporte e centros de círculo em múltiplos de 0,5 u ± 1 px (lista no relatório).
3. **Q-SETA-CORPO:** distância entre a origem de cada seta e a borda do corpo ≤ 0,35 u (medida em pixel, não "por construção").
4. **Q-SOBRE:** nenhum rótulo cruza borda de sólido, régua ou tracejado; folga ≥ 24 px, medida em pixel nos 13 quadros.
5. **Q-ARTEFATO:** diferença de quadro a quadro no palco no instante da limpeza (H1, 51–53 s; E11-4, 2.445–2.447 s): nenhum objeto com área < 400 px² sobra no palco.
6. Re-renderize **só** PH, PE1, PE2, PE3, PE4, PE5, PE6, PE10, PE11, e os lotes com microcorreção (PE7, PE8, PE9, PE12, PS). Depois `montar.py` e `qa_emendas77.py`; emenda ≤ 1 px.
7. Mande o zip do preview v3 igual ao do v2 (mp4 540p15, stills 1080p dos 31 pontos, `quadros_1fps`, QA, comparação com os alvos).

## 6. Relatório (uma vez, no fim)

Arquivos alterados; resultado de cada portão com os números; quadros do preview v3 ao lado dos alvos v3 dos 13 pontos; custo por quadro da camada Three.js (o `bloco` chanfrado não deve passar de +5 %); o que faltou.

## 7. Condição de parada

Parar no preview v3, sem voz, sem 1080p e sem entrega. Se o Kaio aprovar a tela, o próximo passo é o **HANDOFF FINAL** (microajustes + voz v2.1 + 1080p + entrega).
