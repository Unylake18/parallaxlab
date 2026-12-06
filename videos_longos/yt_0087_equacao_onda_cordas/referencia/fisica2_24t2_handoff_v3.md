# HANDOFF v3 · yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas · PREVIEW (rodada 2)

> Para o **Claude Code** no repositório. Esta é a **rodada 2 do preview silencioso**: o preview v1 já existe (`renders/v1/yt_0087_preview_v1_540p15.mp4`, 1023,33 s, 12/12 portões) e foi avaliado pelo Kaio e pela Produção em 2026-12-04. **Não recomece do zero:** parta da unidade `videos_longos/yt_0087_equacao_onda_cordas/` como está, altere só o que este documento pede e gere o **preview v2** em `renders/v2/`.
> **Precedência:** este documento > `referencia/fisica2_24t2_handoff_v2.md` (base: física, contas, gatilhos, QA, tudo o que aqui não é mudado continua valendo) > `AGENTS.md`. Os alvos novos são `referencia/quadros_alvo_v3/` (substituem os v2 nas âncoras listadas no §3; as demais continuam com os alvos v2).
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Sem voz, SRT, 1080p, master, entrega, commit, branch nem push. A narração v2 não muda. A voz só vem no HANDOFF FINAL, depois do preview v2 aprovado e da narração refinada.
> **Pedido do Kaio (2026-12-04, literal):** "tem que melhorar muito as representações gráficas do 3D, ficar tudo alinhado na grade, sem poluir demais, deixando bem legível, sobreposições, etc; olha frame a frame e caça melhorias e ajustes, sempre tem algo a melhorar: construção didática, animação."

## 1. Diagnóstico do v1 (o que o QA automático não pegou)
O QA técnico passou (12/12, 3D a 0,01 px, 8,7 % de tela parada), mas a leitura quadro a quadro mostra:
1. **Metade de baixo vazia** em B3-4 a B5-1 (conteúdo só até y ≈ −1; os 25 % de baixo sem nada) e corda/contas pequenas.
2. **3D (terreno em perspectiva)** poluído: superfície translúcida + dois planos de corte + eixos 3D fora da retícula, números dos eixos sem relação com a grade.
3. **Sobreposições:** `b = 0,30 m` duplicado no B5-1 (~930 s), `+F_T` encostando na seta no B3-2 (~566 s), `QUALQUER FORMA, NOS DOIS SENTIDOS` colidindo com a caneta do texto anterior (~800 s).
4. **Tela parada/vazia:** corda de contas sem pulso no B4-2 (~760–780 s); B5-1 com salto brusco do triângulo parado para as duas metades (~900–915 s); ícones do S1 parados.
5. **Mini-cartão ENSINO MÉDIO** na tela durante todo o B1 (3D e painéis), onde não é assunto.
6. **Didática:** B3-3 não mostra as duas tangentes marcadas no desenho enquanto a caneta escreve `[∂y/∂x]ₓ₊Δₓ − [∂y/∂x]ₓ`.

## 2. Regra nova de leiaute (vale para o vídeo inteiro)
- **Palco de corda (A1-retomada, B4-1, B4-2, B4-3):** eixo em **y = 0,0** (antes 1,5), escala vertical **20 u/m** (antes 15; pulso de 5 cm = 1,0 u, senoide ±1,0 u), x de −7,0 a −1,0, legenda `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO …×` em **y = −2,6**. Contas com raio ≥ 0,085 u.
- **Coluna:** x = 0,6; **passo 1,0 u** (antes 0,75), linhas em 2,0; 1,0; 0,0; −1,0; −2,0 (B4-3: passo 0,8, seis linhas de 2,0 a −2,0). Nenhuma linha abaixo de −2,3 u (o mini-cartão ocupa x ≥ 5,6, topo em −2,55). Fonte da coluna ≥ 24 (alvo).
- **Ocupação:** em toda âncora de B3-4 a S1 o conteúdo (desenho + coluna) deve cobrir de y ≈ +2,5 até y ≈ −2,4. QA novo (§5).
- Todo o resto do §4.1 do handoff v2 continua (origens em cruzamentos inteiros, painéis, retícula).

## 3. Mudanças por âncora (alvo v3 indicado)
**B1-1 e B1-2 (alvos 05, 06): o terreno vira CASCATA em planta oblíqua, desenhada no Manim. Some a cena Three.js e o lote `T3D`.** Motivo: câmera parada, o objeto cabe na retícula e fica legível; a regra do projeto ("Three.js só onde a câmera trabalha") pede exatamente isso. Se o Kaio quiser o 3D de volta, é a rodada seguinte; **não** mantenha os dois.
- Projeção: `X = −7,0 + 1,25·x + 0,5·t`, `Y = −2,5 + 0,75·t + 7·y` (x em m, t em s, y em m; 1 m = 1,25 u; cada foto sobe 0,75 u e avança 0,5 u por segundo). Origem (−7,0; −2,5) em cruzamento da grade. Cinco fotos da corda: t = 0, 1, 2, 3, 4 s.
- Desenho de trás para a frente (oclusão): cada foto é uma curva `#B8C4DA` (GEO) de 1,3 px com preenchimento `#0B2733` até 0,75 u abaixo do seu eixo (a da frente, 0,12 u). Linha de base de cada foto fina e apagada.
- Eixos: x na frente (marcas `0 1 2 3 4`, rótulo `x (m)`), t na lateral esquerda diagonal (marcas `0 1 2 3 4`, rótulo `t (s)` no topo). Nada de eixo z, nada de pano translúcido, nada de planos de corte.
- **B1-1.p1:** as fotos nascem uma a uma (t = 0 → 4, cada uma em ~0,7 s, a mais próxima primeiro, as seguintes aparecem atrás) enquanto a fala diz "tira uma foto a cada instante". **B1-1.3:** a reta da crista no chão (tracejada violeta de (x = 0,5; t = 0) a (4,0; 3,5)) e o rótulo `INCLINAÇÃO = v` violeta em (0,6; −0,5). **B1-1.p2:** a cascata troca para a senoide (FadeOut 0,4 s e depois as fotos nascem de novo).
- **B1-2.1:** a foto t = 1 s ganha traço laranja-claro `#F2A65E` (3,6 px) e o rótulo `FOTO t = 1,0 s` à direita do fim da curva. **B1-2.2:** o corte x = 1,0 m: curva violeta que cruza as 5 fotos, com um ponto em cada, e o rótulo `CONTA x = 1,0 m` acima. **B1-2.p1:** a cascata sai (FadeOut 0,4 s) e as duas curvas **voam** para os painéis 2D do alvo 07 (laranja para o de cima, violeta para o de baixo).
- Retângulo esmaecedor `#08202C` e `timeline.json` do 3D deixam de existir. `alinhamento3d` fica "não se aplica"; no lugar, QA de grade da cascata (§5).
- `ficha.md`: `3d_threejs: nenhum (terreno em cascata oblíqua, Manim)`.

**Mini-cartão (todas as âncoras):** sai antes do B1-1 (FadeOut 0,4 s no início do B1-1) e **volta no B2-2** quando o `v = λ f` aparece, com o ✓ na linha 1 (B2-2.4); sai no fim do B2-2; volta no B4-2.1. Fora disso não aparece. Continuam 3 menções.

**A1-retomada (03), B4-1 (19), B4-2 (20), B4-3 (21):** palco e coluna pelo §2. No B4-2 o pulso `f(x − vt)` **continua em cena desde o primeiro gatilho** (vem do B4-1; a corda nunca fica reta mais de 2 s) e o pulso `g(x + vt)` entra pela direita no seu gatilho (B4-2.p1), ambos andando; rótulos `f(x − vt)` em y = +1,55 acima do pulso e `g(x + vt)` em y = −1,5 abaixo; setas violeta em y = +1,25 e −1,15. `✓` na linha 2 (y = 1,0).
**B3-4 (17):** coluna com passo 1,0 (5 linhas, de 2,0 a −2,0). **B3-5 (18):** desenho 0,9 u mais baixo: contas em (−6; −0,4), (−4; 0,8), (−2; 0,3), raio 0,2; fio de (−7,2; −0,8) a (−0,8; 0,0); setas F_T de 1,5 u; chaves `a` em y = −2,0; coluna 2,0; 1,0; 0,0; −1,0.
**B3-1 a B3-3 (14–16):** sem mudança de posição; **B3-3:** enquanto a caneta escreve `[∂y/∂x]ₓ₊Δₓ − [∂y/∂x]ₓ`, as duas tangentes do pedaço ganham o mesmo rótulo (na ponta x e na ponta x + Δx) e o termo correspondente **voa** da tangente; `+F_T` e `−F_T` do B3-2 a ≥ 12 px da seta e da curva.
**B5-1 (23):** três linhas de corda em y = 1,9; 0,2; −1,5 (uma corda de contas só, as outras duas são as "fotos" t = 0,15 s e 0,60 s no still); a mão no bico em y = 1,9 + 0,95; **`b = 0,30 m` aparece uma vez só** (chave em y = 1,6 com rótulo em y = 1,35, à direita); no vídeo, o triângulo **nasce do estado em repouso e se divide continuamente** (nada de saltar de triângulo parado para metades): a mão solta e as duas metades se afastam em 1× (0,30 s, medido), com as metades tracejadas aparecendo enquanto se sobrepõem; logo em seguida a mesma separação repete em câmera lenta 0,25×, com a legenda pequena `CÂMERA LENTA` (GEO) no canto do palco, para dar tempo de ver (se a fala do gatilho não comportar, só o 1×). Legenda de ampliação em y = −2,7.
**S1 (24):** três linhas em x = −2,6 (y = 0,8; −0,4; −1,6) com os mini-desenhos em x = −4,6, **animados** (cristas deslizam; o pedaço Δx respira; a senoide anda) enquanto a caneta escreve a linha correspondente; nada parado mais de 3 s.
**Quadros novos/ajustados:** 03, 05, 06, 17, 18, 19, 20, 21, 23, 24 (os demais, como no v2).

## 4. Animação e construção didática (caça-ajustes)
- Emenda B3-4 → B3-5 e B4-2 → B4-3: o que sai sai inteiro (0,4 s) antes de entrar o novo; a equação do slot e o mini-cartão não piscam.
- Tela parada: nenhum trecho ≥ 4 s sem pixel mudando fora o título (A1) e a pergunta final; contas sempre com movimento (corda andando, cursores, setas).
- Rótulos nascem junto do gesto que os cita (cursor, voo), nunca antes.
- Texto ≥ 18 px a 1080p (eixos 16, legendas 14); nenhuma caixa de texto/seta a menos de 12 px de outra.

## 5. QA desta rodada (acrescenta ao §6 do handoff v2; rode de novo todos os portões)
| # | Portão novo | Critério |
|---|---|---|
| N1 | Ocupação | por script, nas âncoras B3-4, B3-5, B4-1 a B4-4, B5-1, S1: bbox do conteúdo (diferença para o fundo) cobre y de ≤ −1,8 u a ≥ +1,8 u; relatório `ocupacao_v2.txt` |
| N2 | Grade da cascata e do aparato | origem da cascata em (−7,0; −2,5); todo ponto-chave (extremos das fotos, marcas dos eixos, ponto do corte) em múltiplos de 0,25 u (≤ 1 px a 1080p); idem origem de painéis, mão, poste, poço; `grade_v2.txt` |
| N3 | Sobreposição | caixas de texto/seta por script: folga ≥ 12 px entre quaisquer duas; **rótulo duplicado = 0** (mesmo MathTex/txt duas vezes na mesma cena); `sobreposicao_v2.txt` |
| N4 | Pulso sempre em cena | B4-1, B4-2, B5-1: corda com deslocamento > 1 px em todo quadro dos trechos de fala |
| N5 | Mini-cartão | aparece só R1, B2-2, B4-2 (log de quadros) |
| N6 | Tela parada | `tela_parada_v2.txt`: trechos ≥ 4 s parados = 0 (exceto título e pergunta final); % parado informativo |
| N7 | Alvos | comparação still × alvo v3 nos 10 alvos novos (desvio ≤ 0,1 u nos elementos principais) |

## 6. Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Fica travado: física, números, retícula, posições do §2/§3, paleta, gatilhos, conta inteira na caneta, e o que o §8 do handoff v2 proíbe (inclusive efeitos novos: brilho, partícula, sombra). Dentro disso, caprichar: espessura e suavidade das curvas da cascata, a ordem e o ritmo em que as fotos nascem, o voo das duas curvas para os painéis, desenho das contas e da mão, os mini-desenhos animados do S1, easing e respiro de rótulos (até ±0,3 u sem sobreposição). Registre no relatório o que melhorou.

## 7. Entrega e parada
Gere só os lotes afetados e remonte: **PB1** (cascata), **PA** (03), **PB3** (B3-3, B3-4, B3-5), **PB4**, **PB5**, **PS**; PH e PB2 só se o mini-cartão ou a emenda mudarem. Monte `renders/v2/yt_0087_preview_v2_540p15.mp4` e rode os 12 portões do v1 + N1–N7. Relatório obrigatório (AGENTS.md): arquivos alterados, resultado de cada portão, caminhos do preview, pranchas e relatórios, tempo de render por lote, limitações, `git status --short` inicial e final. **Pare aí:** sem voz, 1080p ou entrega.
