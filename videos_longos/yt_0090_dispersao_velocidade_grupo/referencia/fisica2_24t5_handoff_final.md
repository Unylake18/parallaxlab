# HANDOFF FINAL · yt_0090 · FÍSICA II · EP. 18 · Dispersão e velocidade de grupo
## 11 microcorreções do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24t5_handoff_final_completo.zip`.
> **Estado:** preview v2 (`renders/v2/yt_0090_preview_v2_540p15.mp4`, 1091,8 s, portões 1–11 passando, tela parada 1,7 %) avaliado e **aprovado com 11 microcorreções** (§2). Física, movimento (motor `cadeia_modos.py`), caneta, conta inteira, painéis na retícula, emendas e cores estão certos e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24t5_narracao_v3.md` (79 gatilhos, 3.464 palavras ≈ 19:15 a 3 palavras/s; **estimativa, não alvo**). A narração v2 não vale mais.
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. Só pare nas paradas do §6. Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0090_dispersao_velocidade_grupo/`. **FÍSICA II · EP. 18** (número provisório: se a `ficha.md` já trouxer outro, siga a ficha). Numeração interna ("2.4-T5") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde no relatório); preserve tudo; altere só a unidade `yt_0090`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar (o `cadeia_modos.py` v2 já está na raiz da unidade). **Precedência:** este handoff > narração v3 (fala e gatilhos) > `fisica2_24t5_handoff_v2.md` (base: física, contas, motor, gatilhos, portões, §4.1 posições) > alvos `quadros_alvo_v2/` (onde este handoff não corrige) > proposta v2 §(c) (matemática; `verificacao/saida.txt` 74/74).
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: desenho das contas e do fio, das setas e do oscilador, a cascata (espessura, ordem e ritmo em que as fotos voam), o painel de água, o anel do lago, easing e fluidez, respiro de rótulos (até ~0,3 u sem sobreposição). **Travados:** física e números, origens na retícula (inteiras), colunas na linha 1020 px, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 18 px a 1080p (eixos 16, legendas 14). **Proibido efeito novo** (brilho, partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
4. 1 u = 120 px a 1080p (x_px = 960 + 120 x; y_px = 540 − 120 y). Folga mínima de 12 px, medida em pixel, entre rótulo, seta, linha e conta.
5. Provas: `referencia/preview_v2_erros/` traz os stills 1080p do preview v2 dos beats afetados (`still_NN_<cena>.png`) e frames 960×540 com o tempo no nome (`NN_<tempo>s_<cena>.png`). Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
v3 = v2 + 37 trocas de um refino externo filtrado pela física (lista e motivos em `referencia/fisica2_24t5_refino_filtro_v3.md`). Os 79 gatilhos (negritos) são literais e na mesma ordem; só o texto entre eles mudou. O que toca a tela:
- **B1-1:** a fala diz "componente transversal de cada puxão" e descreve a equação da conta ("quanto ela está fora do ponto médio entre as duas vizinhas") sem ler símbolo por símbolo. A tela continua igual (linha `m ÿ_j = …` inteira).
- **B1-3:** a fala acrescenta "em ciclos por segundo, isso dá três vírgula dezoito hertz". Nada novo na tela do B1-3 (o 3,18 Hz já aparece no B3-3).
- **B2-2:** a fala explica que o ponto do reencontro das cristas é o que anda com Δω/Δk. A tela continua igual.
- **B3-3:** a fala diz que o teto é uma "frequência de corte, não uma ressonância". Sem texto novo na tela.
- **B5-1:** a fórmula dada é dita em forma curta; o cancelamento do dois pi é explicado. A tela continua igual.
- **S1/S2:** o gancho extra para outro módulo saiu; o "No próximo vídeo" (exercícios do módulo) fica.
- Duração: +6,8 % sobre a v2 (≈ 19:15). Conte o WAV e relate a razão voz/estimativa.

## 2. As 11 microcorreções (tempos do preview v2; aceite medível)
Todas são de leiaute; nenhuma mexe na física, no motor ou nos gatilhos.

**Alta**
1. **B2-2 (528–556 s): a cascata ainda nasce de uma vez.** Entre os gatilhos 528 e ~554 s só existem a cadeia viva e as seis prateleiras vazias (rótulo `t = …` sem foto); as seis fotos aparecem juntas por volta de 556 s. Cada foto deve **voar por cópia da cadeia viva até a sua prateleira** (voo = origem no desenho), uma a uma, ao ritmo da fala: a primeira ≤ 3 s depois do gatilho 528 e as seis em ≤ 26 s; a prateleira (e o rótulo `t = …`) só existe quando a foto chega. Acabamento: linhas âmbar/ciano cortadas em 8 px onde cruzam uma conta; a pilha sobe 0,2 u (base da foto de t = 0 em y = −2,8) e a legenda `FOTOS A CADA 0,4 s…` desce para y = −3,4 (hoje a ~10 px da foto de baixo). *Aceite:* nenhum quadro 528–556 s com prateleira sem foto; folga ≥ 12 px legenda × foto; `dinamica_v3.txt`: fotos em t = 0; 0,4; …; 2,0 s simulados (erro ≤ 1 quadro).
2. **B3-3 (745–790 s): sobreposição nova.** A elipse do oscilador e a primeira conta cobrem o rótulo `4,0 Hz > 3,18 Hz`. Leve o rótulo para centro em (−6,0; −2,1) u (240, 792 px) ou onde ficar com ≥ 12 px de folga da elipse e da conta. Nos primeiros 6 s (738–744 s) só existe a cadeia de cima: o rótulo, a cadeia de baixo e o painel nascem **no 1º gatilho da âncora**, não depois. *Aceite:* folga ≥ 12 px em todos os quadros do beat; nenhum quadro 738–790 s com a faixa y 290–490 (540p) vazia por mais de 2 s.
3. **B3-1 (≈ 624–680 s): texto encostado na caixa.** Com a coluna em 1020 px, `v_φ = ω/k · v_g = dω/dk` encosta na borda esquerda da caixa (borda em 1019). Caixa em x = 1001 (como as demais), padding de 19 px à esquerda e à direita. *Aceite:* ≥ 12 px entre o texto e as quatro bordas.
4. **B1-1 (≈ 181–230 s): lupa.** Melhorou (raio 216 px, rótulos dentro), mas o rótulo `j + 1` cai sobre a tracejada e a barra laranja (≈ 640–690, 664 px) e as três setas continuam saindo do mesmo ponto j. Leve `j + 1` para a direita da conta (+30 px) e abra a seta da resultante vertical num offset de 14 px à esquerda do nó (comprimento ≥ 28 px). *Aceite:* folga ≥ 12 px entre `j + 1`, tracejada, barra e conta; as três setas distinguíveis (ângulo entre elas ≥ 15° ou separação ≥ 12 px na ponta).

**Média**
5. **B5-1 e B5-2 (901–1000 s): água.** (a) As "sombras" escuras acima da linha da água em x < 400 px (leem como uma segunda onda sem origem) saem: sem preenchimento escuro acima da linha. (b) O ponto ciano flutua sem ligação: trace um fio fino vertical (40 px, ciano) do ponto até a superfície, sob o envelope do pacote, e mantenha o rótulo `0,62 m/s` (B5-2). (c) B5-1 deixa y 700–1000 px vazio: painel de água com 3,0 u de altura (topo na linha d'água y = 1,0 → base y = −2,0) e a pilha de fórmulas 0,5 u mais para baixo, passo de 96 px. Anéis do B5-2 ficam como estão (centro (4,5; −1,5), raio externo 1,5 u). *Aceite:* nenhum pixel de preenchimento acima da linha da água; faixa y 700–1000 com conteúdo no B5-1; folga ≥ 12 px.
6. **S1 (1010–1062 s): cadeia do canto parece cortada.** As 25 contas (520 px, pulso só na ponta) leem como trecho cortado e o canto inferior direito (y 700–1000) fica vazio. Mostre o pacote do B3-2 em loop de 3 s (âmbar crista, ciano grupo) ocupando o palco largo (x −7 a 7 em y = 1,5, no topo da cena, antes das linhas de texto) **ou** mantenha a cadeia mas com as 52 contas inteiras; espace as quatro linhas de síntese com passo de 132 px (302, 434, 566, 698). *Aceite:* nenhuma cadeia truncada; nenhum trecho ≥ 3 s parado no S1; folga ≥ 12 px.
7. **B2-3 (≈ 586–624 s): topo vazio.** O gráfico fica nos 360 px de baixo; y 120–530 inteiro vazio. Estique o eixo ω para 600 px (ω = 20 em y = 300 px) mantendo o k em 6 u; as razões desenhadas devem bater: inclinação da tangente / inclinação da secante = 0,79 (0,71/0,90) em k = 15,7, ± 2 %. Reposicione os rótulos `v_φ = INCLINAÇÃO` (âmbar) e `v_g = TANGENTE` (ciano) na área nova, sem tocar a curva (folga ≥ 12 px). *Aceite:* medido nos dados desenhados; faixa y 120–530 com conteúdo.
8. **B1-2 (234–300 s): serrilha.** Com 4 contas por λ a cadeia lê como dente de serra (no B1-4 já existe a senoide fina atrás). Ponha a senoide fina cinza tracejada (#5C6B84) atrás das contas; use o canto inferior esquerdo (hoje vazio, y 440–900 px) para o destaque: bracket âmbar sobre 4 contas consecutivas e a legenda `λ = 0,40 m · QUATRO CONTAS POR COMPRIMENTO DE ONDA` (hoje no rodapé, y ≈ 943) subida para o centro do bracket. *Aceite:* senoide visível, folga ≥ 12 px, canto inferior esquerdo com conteúdo.

**Baixa**
9. **B1-4 (400–460 s): marcador âmbar.** O ponto âmbar fica ~27 px acima da conta-crista: troque por um **anel âmbar em volta da conta** (e o ciano pelo mesmo critério, se houver). *Aceite:* centro do anel = centro da conta (≤ 1 px) em todos os quadros.
10. **B4-1 (794–857 s): topo vazio.** Suba a cadeia para y = 1,5 u (eixo), amplitude 6×; barras K/U com altura ×1,4 e 6 px de largura; baseline em y = −1,8 u (hoje 786 px) como está. *Aceite:* faixa y 120–390 px com conteúdo; legenda e rótulo `CONTORNO` a ≥ 12 px das barras.
11. **S2 (1062–1091 s): começo vazio.** Nos primeiros 8 s só há a cadeia: comece a escrever o texto da cena (na ordem do handoff v2 §4, âncora S2) já no gatilho 1062 s, e não depois dele. *Aceite:* nenhum quadro 1062–1070 s com a faixa y 290–490 (540p) vazia.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão (inclusive as quatro `[short pause]`), **uma tag por trecho**, nunca `[slowly]` nem tags combinadas. Ignore cabeçalhos (`#`, `##`) e o parágrafo introdutório. Um parágrafo por linha, na ordem do arquivo.
2. **Sem teste prévio para o Kaio.** A voz está validada. Confira por transcrição, depois do WAV: "ômega", "ômega zero", "lâmbda", "pi", "ziguezague", "três vírgula dezoito hertz", "zero vírgula sete um", "raio X". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere e relate. Pronúncia fixa: letras latinas como a própria letra; gregas pelo nome; a letra a nunca falada sozinha.
3. **WAV contínuo:** a cena segue a voz, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta, trens e cursores acompanham; o motor de movimento continua exato: o instante simulado segue o relógio da cena); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Sem 3D neste vídeo: relate o custo por quadro do 1080p.
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), do texto sem tags, com os tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os portões 1–11 do handoff v2 (§6), mais:
- **12** gatilhos ≤ 0,2 s com a voz; 79/79.
- **13** duração do WAV = duração do vídeo (± 1 quadro); nenhum silêncio inserido; nenhum trecho parado ≥ 4 s (script).
- **14** cada uma das 11 microcorreções com antes (still de `preview_v2_erros/`) e depois, e a medida do aceite.
- **15** metade de baixo vazia: medir a ocupação por faixa a cada 2 s; a faixa y 290–490 (540p) vazia em ≤ 2 s seguidos, em qualquer âncora.
- **16** sobreposição por quadro (não só stills) em B2-2, B3-3 e B1-1; folga ≥ 12 px.
- Pranchas ±0,5 s nas emendas B2-1→B2-2, B3-2→B3-3 e B4-2→B5-1; `crf=14.0`.

## 5. Estimativa e referência de tempo
3.464 palavras ≈ 19:15 (a 3 palavras/s; cadência real do Kaio ≈ 3 p/s). O preview v2 tem 18:12 de tela; a cena se estica até a voz.

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- WAV **mais de 15 % maior** que a estimativa (> 22:10): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 74/74); o motor `cadeia_modos.py` v2 (sem `sign(k)`; classe `Fila`; trem sempre na tela; ziguezague parado); caneta e ordem dos degraus; paleta (âmbar crista, ciano grupo; K ciano, U magenta); colunas em 1020 px e painéis ω × k só com a retícula do fundo; ω = 20 e ticks já corrigidos (fonte única); o B2-1, o B4-2, o H1 e o B3-2 (aprovados); a fala (a v3 está fechada); mini-cartão só onde já existe; outras unidades (yt_0086…yt_0091); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0090` (cópia); informe a pasta em `entregas/` (`FÍSICA II - EP 18 - Dispersão e velocidade de grupo - 0090`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
