# HANDOFF · PREVIEW v2 · yt_0084 · FÍSICA II · EP. 12 · Cadeia de N massas e a corda

> Rodada de **correções do preview v1** (avaliado pelo Kaio e pela Produção em 2026-12-03). Para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_23t3_handoff_preview_v2_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, 1080p, master, entrega, commit, branch nem push. A narração segue a **v2** (só marca gatilhos). A voz vem depois, no HANDOFF FINAL, quando o preview v2 for aprovado e a narração refinada.
> **Este handoff é um delta.** O handoff anterior (`referencia/fisica2_23t3_handoff_v2.md`, o do preview v1) continua valendo em tudo o que não for mudado aqui: unidade, kit, física, §0.2 (regras), §3 (números), §6 (portões de QA) e §8 (o que não fazer). Física, números, gatilhos, paleta e a coluna em x = 0,6 **não mudam**. Fundo, retícula e Física II idem.
> **Escopo:** só o que está na tabela do §1. Não rerenderize lote que não mudou: PB3 só muda em B3-2; PB1 só muda nos começos de âncora do §2.

---

## 0. Antes de começar
1. `git status --short` e preserve tudo. A unidade `videos_longos/yt_0084_cadeia_n_massas_corda/` já existe com o preview v1 em `renders/v1/`. Escreva o v2 em `renders/v2/` (não apague o v1).
2. Descompacte o zip fora do repositório; copie para `referencia/` só `quadros_alvo_v3/` e este handoff.
3. Os alvos novos são `referencia/quadros_alvo_v3/` (26 jpg, 1920×1080). Alterados: **05, 11, 15, 17, 20, 22, 23, 24** (o restante é igual ao v2). Em divergência de posição entre este texto e o `qa23t3.py` do v3, **vale o `qa23t3.py` v3**.

## 1. O que muda (resumo por prioridade)

| # | Âncora | Problema visto no preview v1 | Correção |
|---|---|---|---|
| 1 | B2-1 | corda viva se mexe enquanto a lupa fica estática: uma contradiz a outra | §3.1 |
| 2 | B2-5 | o puxão da conta do meio não tem gesto; barras α colidem com a fórmula | §3.2 |
| 3 | B3-2 | seno animado cruza os rótulos; barra da soma sem legenda | §3.3 |
| 4 | R1 | ícone do violão cruza a borda do cartão | §3.4 |
| 5 | A1, B1-1, B1-2, B1-3, B2-2, B2-3, H1 | metades de tela vazias no começo | §2 |
| 6 | várias | rótulos ω₁/ω₂ órfãos | §2.2 |
| 7 | B4-3 | moldura nasce vazia; violão apertado e solto | §3.5 |
| 8 | B4-4 | mini-cartão minúsculo; ficha em cima do eixo ω; TETO fora do eixo | §3.6 |
| 9 | B4-1 | falta marcar ω₁ → π | §3.7 |
| 10 | S1, S2 | metade de baixo vazia; começo parado | §3.8 |

## 2. Regras novas da passada (valem para o vídeo todo)

### 2.1 Começo de âncora nunca vazio
- **Primeira linha da coluna nasce no máximo 1,5 s depois do primeiro quadro da âncora.** Se a primeira linha é longa, ela começa a ser escrita logo, na caneta; o palco já está em movimento (bancada, corda, plano de configuração).
- **Nunca uma moldura, cartão, painel ou eixo sozinho, vazio, esperando conteúdo.** A moldura entra **junto com o primeiro conteúdo** (mesmo gatilho). Eixos de gráficos entram junto com a primeira curva que os usa.
- Onde o palco é grande (A1, B1-1, B1-2, B1-3, B2-2, B2-3): o objeto principal (bancadas, plano de configuração, corda) já está desenhado e **se movendo** no 1º quadro da âncora, vindo da âncora anterior quando possível, sem sumir e voltar.
- H1: a corda larga já está em movimento no 1º quadro, o mostrador `N = …` nasce em ≤ 1,0 s.
- Medida de aceite: no QA de tela parada (portão 7 do handoff anterior), medir a **fração de área sem nenhum objeto** nos primeiros 3 s de cada âncora; meta: nenhuma metade (esquerda ou direita) da tela inteiramente vazia por mais de 2 s, exceto S2 e título.

### 2.2 Rótulos ω₁/ω₂ não ficam órfãos
Um rótulo `ω₁ = …` ou `ω₂ = …` só existe enquanto o modo correspondente está na tela, ou guardado pequeno no canto (A1, regra do handoff anterior §4). Ao sair o modo, sai o rótulo no mesmo gatilho (FadeOut 0,3 s). Conferir em B1-2 a B1-4 e B2-4.

## 3. Correções por âncora

### 3.1 B2-1 (alvo 11, 409–492 s no v1)
- Quando a lupa abre, **a corda de cima congela** na foto (conta j = a do meio, no pico, alturas 0,25 / 0,55 / 0,10 u). Um círculo fino (GEO, raio 0,34 u) envolve a conta j no desenho de cima; duas **chamadas tracejadas** (GEO 70 %) ligam o círculo aos cantos superiores da caixa da lupa. A caixa mostra a **mesma conta, com os mesmos vizinhos e as mesmas alturas relativas**, em zoom: a lupa é essa foto ampliada, não outro desenho.
- Enquanto a lupa estiver aberta a corda de cima fica **parada** (é a foto). Ao fechar a lupa (fim da âncora, antes da saída), a corda volta a andar.
- Rótulo `j` ao lado do círculo, à direita (não em cima: colide com `ALTURA AMPLIADA 3×`).
- Triângulo, setas F_T e arco θ da caixa: como no alvo 11 (nada muda). As duas setas F_T puxam para baixo, a conta j está no pico (fala v2 coerente).

### 3.2 B2-5 (alvo 15, 667–737 s)
- **Gesto do puxão (novo):** no 1º gatilho do palco, a conta do meio é **puxada para cima 4 cm** (0,72 u) em ~1,2 s por uma seta laranja vertical (`PUXA 4 cm`, 12 pt, ao lado) e fica um instante parada no alto; é **solta** e a corda passa a andar pela EDO (RK4). No alvo: seta laranja sólida de y = fio a fio + 0,67 u, ao lado direito da conta (x + 0,45), círculo tracejado laranja no ponto de partida (fantasma), e a corda no instante t = 3,7 s.
- Mini-painéis em t (origens (−7, −1,5) e (−7, −3,0)): **só começam a ser traçados quando a conta é solta** (t = 0 do cursor).
- **Barras α em moldura própria** no canto inferior direito: moldura GEO/DIM de x = 3,9 a 7,3 e y = −3,55 a −1,75; barras em x = 4,6; 5,7; 6,8, linha-base y = −2,65, altura = α × 1,6 (α₁ = +0,566, α₃ = −0,566 u); rótulos α₁, α₂, α₃ em y = −3,35. Cada barra **cresce de zero** no gatilho do seu α escrito na coluna; α₂ é só uma marca vazia. Nenhuma barra toca a coluna (última linha da coluna em y = −0,5; chave NÃO É INTEIRO em y ≈ −1,35 abaixo de x ≈ 3,05).

### 3.3 B3-2 (alvo 17, 797–862 s)
- Seno grande como no alvo (eixo y = −1,0, de x = −7 a −1). **Rótulos** `(j−1)φ`, `jφ`, `(j+1)φ` ficam **abaixo do eixo** (y = −1,55) sobre uma **placa escura** (fundo do cartão, 90 %) — nenhuma curva, barra ou cursor passa por eles.
- **Barra da soma com legenda:** no B3-2.p1 as barras das duas vizinhas (laranja-claro) se somam e a barra resultante (laranja-claro tracejada, 3 px) aparece **ao lado** da barra do meio (x + 0,35 u), esticada para 2 cos φ · sen jφ; legenda `SOMA DAS VIZINHAS` (laranja-claro, 11–12 pt) ao lado da ponta.
- **A frase da identidade sobe para (−4,0, 2,3)** (acima da barra da soma, que pode chegar a y ≈ 1,2). Nada se cruza com ela.

### 3.4 R1 (alvo 05)
- Cartão: x de −4,4 a 4,4 e **y de −1,8 a 2,6** (mais alto que no v1). Ícone do violão **inteiro dentro do cartão com margem ≥ 0,25 u** em todos os lados (alvo: corpo no centro do cartão, abaixo da linha 2). Selo `ENSINO SUPERIOR` e a pergunta continuam em (0, −2,3) e (0, −2,95). Detalhe do desenho do violão é livre (§4), desde que caiba.

### 3.5 B4-3 (alvo 22, 1123–1190 s)
- A **moldura do cartão ENSINO MÉDIO nasce junto com a primeira linha** (não antes).
- **Contrabaixo maior** (escala 0,8), centrado em (−5,2, −2,0), com **chamada** (linha tracejada DIM) da corda até `μ = 40,0 g/m` e `F_T = 1.600 N` (à direita do contrabaixo, em (−3,95, −1,15) e (−3,95, −1,7)); `L = 5,00 m` acima do instrumento, em GEO. Nada abaixo de y = −3,6.
- O resto (coluna, ✓, sublinhas) igual ao alvo 22.

### 3.6 B4-4 (alvo 23, 1193–1267 s)
- **Mini-cartão ENSINO MÉDIO maior:** escala 0,65, canto superior esquerdo em **(5,0, −2,0)** (largura ≈ 2,15 u; texto ≥ 14 px). Ele aparece com as três ✓.
- **Fichas CORDA DE AÇO e CRISTAL** sobem: y de **0,8 a 2,65** (antes 0,45 a 2,55), para não encostar no rótulo `ω` do eixo (em y ≈ 0,12). O conteúdo das fichas sobe junto (bolinhas em y = 1,75; texto em 1,1; rede de átomos a partir de 1,45; título em 2,4).
- **TETO:** o gráfico vai só até 24 rad/s; o teto (96) não cabe. **Sem seta.** Texto GEO 12 pt `↑ TETO: 96 rad/s, FORA DO GRÁFICO` centrado em (−1,0, 0,12).
- Cada ficha só entra depois que sai o que estiver sobre aquela região; nada nasce em cima do `ω` do eixo.

### 3.7 B4-1 (alvo 20)
- No gatilho que escreve o `3,141` (N = 47), um **anel turquesa** (raio 0,16 u) cerca o ponto n = 1 do arco N = 47 e o rótulo `ω₁` (violeta, 13 pt) fica ao lado esquerdo do ponto, sem tocar a reta. A linha final é `→ π = 3,1416` com **π em violeta** (π = ω₁ L/v neste fio) e o resto branco.

### 3.8 S1 e S2 (alvos 24 e 25)
- **S1:** três linhas em y = 2,4; 0,75; −0,9 (mais espaçadas), mini-desenhos à esquerda correspondentes, frase final maior (19 pt) em (0, −2,5). A primeira linha começa ≤ 1,0 s depois do primeiro quadro.
- **S2:** o cartão `PRÓXIMO VÍDEO` e a corda de 47 contas **já no 1º quadro**; a corda ondula (EDO, pulso perto da ponta) desde o primeiro quadro; `E COM 4 CONTAS?` nasce em ≤ 1,5 s. A resposta (3,09 rad/s) **nunca** na tela. Alvo 25 igual ao v2.

## 4. Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os alvos são em matplotlib, com recursos limitados. Fixam **o quê, onde e de que cor**, não o acabamento. Você tem liberdade, e o pedido é que use, para deixar tudo melhor que nos alvos. Pontos onde o v1 pediu mais capricho:
- **Desenho dos objetos:** contas (borda com pequeno tom, sem sombra), fio, suportes, bancada, ícones do R1 e o contrabaixo do B4-3 (o violão dos alvos é rudimentar: desenhe um instrumento reconhecível, só traço), fichas do B4-4 (corda de átomos e rede do cristal), os ícones de mini-desenho do S1.
- **Gráficos:** espessura e suavidade das curvas, pontos, marcas, grade do painel ω × n, plano de configuração.
- **Animação:** easing e ritmo dos cursores, a troca de cordas no H1 e no B4-1 (a corda nova pode nascer conta a conta), o gesto do puxão do B2-5, o zoom e as chamadas do B2-1, o crescimento das barras α e a barra da soma do B3-2.
- **Diagramação fina:** ajustes de até ~0,3 u para respirar melhor, desde que nada se sobreponha.

Continua travado: a física e os números (EDO, fórmulas, valores), as origens na retícula, a coluna em x = 0,6, a paleta das grandezas, a ordem dos gatilhos, a conta inteira na caneta e a lista de proibições do §8 do handoff anterior (sem brilho, pulso, partícula, sombra, reflexo, câmera passeando, fundo animado). Registre no relatório o que melhorou em relação aos alvos.

## 5. Render e QA
1. Ordem: **PB2** (B2-1, B2-5), **PB3** (só B3-2), **PA** (R1 e começos de A1), **PB1** (começos de âncora do §2.1), **PB4** (B4-1, B4-3, B4-4), **PH** (começo do H1), **PS** (S1, S2); depois `montar.py`, `qa_emendas84.py` e `qa_montagem.py`. Se um `fim_*()` mudar, rerenderize o lote seguinte (emenda ≤ 1 px). Rerenderize **só** lotes tocados.
2. **QA mínimo desta rodada:** os 12 portões do §6 do handoff anterior, mais:
   - **Começo de âncora:** prancha com os quadros em 0 s, 1 s, 2 s e 3 s de cada âncora do §2.1, e a fração de área vazia por metade.
   - **Comparação com os 8 alvos alterados** (05, 11, 15, 17, 20, 22, 23, 24), still 1920×1080 ao lado do alvo, no instante de `self.marca`; desvio ≤ 0,1 u nos elementos principais.
   - **B2-1:** quadro da lupa aberta com a corda de cima parada e o mesmo valor da altura da conta j nos dois desenhos (diferença ≤ 2 px).
   - **B2-5:** 4 quadros do gesto (antes, puxando, no alto, solta) e o primeiro quadro em que os mini-painéis começam a ser traçados.
   - **B3-2:** nenhum pixel de curva/barra dentro das placas dos rótulos (ver quadro).
   - **B4-4:** nenhum elemento sobre `ω`; mini-cartão com texto ≥ 14 px a 1080p.
3. Prancha ±0,5 s só nas emendas que mudaram. Relatório do §7 do handoff anterior (sem repetir o que não mudou).

## 6. Condição de parada
Pare quando o preview v2 inteiro estiver montado em `renders/v2/yt_0084_preview_v2_540p15.mp4`, os portões e os QA do §5 tiverem resultado e as comparações dos 8 alvos estiverem na prancha. Entregue o relatório. **Não** faça voz, 1080p, master, entrega, commit nem push.
