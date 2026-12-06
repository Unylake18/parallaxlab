# HANDOFF FINAL · yt_0084 · FÍSICA II · EP. 12 · Cadeia de N massas e a corda
## 12 correções finais do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_23t3_handoff_final_completo.zip`.
> **Estado:** preview v2 avaliado e **aprovado com 12 microcorreções** (§2). Física, álgebra, caneta, cores, retícula, emendas (0 px) e os 8 alvos refeitos estão certos e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_23t3_narracao_v3.md` (116 gatilhos, 22 âncoras, ≈ 4.470 palavras de fala ≈ 24:50 a 3 palavras/s; **estimativa, não alvo**).
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. **Só pare nas paradas inevitáveis** (§6). Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0084_cadeia_n_massas_corda/` (preview v2 em `renders/v2/`). **FÍSICA II · EP. 12.** A numeração interna ("2.3-T3") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde a saída no relatório); preserve tudo. Só altere a unidade `yt_0084`. Nada global (`template/`, `assets/`, `docs/`, `AGENTS.md`).
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. O que vale, nesta ordem: **este handoff** (correções e voz) > **narração v3** (fala e gatilhos) > `fisica2_23t3_handoff_preview_v2.md` (delta do preview v2: regras §2.1 e §2.2, que continuam valendo) > `fisica2_23t3_handoff_v2.md` (handoff base: §0.2 regras, §3 números, §6 portões, §8 proibições) > alvos v3 (`quadros_alvo_v3/`, posição, tamanho, cor; em divergência vale o `qa23t3.py` v3) > proposta v2 §(c) (matemática). A **narração v2** e os handoffs anteriores não valem mais para a fala.
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde, de que tamanho e de que cor; o acabamento é seu e o pedido é que você o use. Melhore o desenho das contas (borda com pequeno tom, sem sombra), do fio, dos suportes, da bancada, dos instrumentos (violão e contrabaixo reconhecíveis, só traço), das fichas de corda e cristal, dos ícones do S1; a espessura e a suavidade das curvas; o easing e o ritmo dos cursores; a troca de cordas no H1 e no B4-1 (a corda nova pode nascer conta a conta); o gesto do puxão do B2-5; o zoom da lupa do B2-1; o crescimento das barras α; ajustes de até ~0,3 u para respirar melhor, **desde que nada se sobreponha**. **Travados:** física e números, origens na retícula, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 16 px. **Proibido efeito novo** (brilho, pulso, partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou em relação aos alvos.
4. Regras de movimento do v2 continuam: corda viva pela EDO (RK4), curvas por cursor em 1×, caneta ocupando a âncora, emenda sem sobreposição, "começo de âncora nunca vazio" (preview v2 §2.1).

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
Mesma ordem, **116 gatilhos**. A v3 é a v2 com o refino filtrado, as tags corrigidas (uma por trecho, só `[curious]`, `[thoughtful]`, `[excited]`, `[happy]`, `[calm, satisfied]`, `[short pause]`) e **dois gatilhos com texto novo** (literais na v3):
- **B1-1, 1º gatilho:** "…e a mola do meio puxa com **capa** vezes o quanto ela foi esticada…" (era "kappa"; a letra grega κ se fala "capa").
- **B1-4, 1º gatilho:** "**Para a primeira frequência, sobra doze na diagonal e uma linha da matriz vira menos a outra.**" (a v2 dizia "as duas linhas ficam iguais", o que estava errado: `[[12, −12], [−12, 12]]` tem linhas **opostas**). Se algum rótulo da tela disser "linhas iguais" ali, troque por "uma linha é menos a outra"; a matriz em si não muda.

Frases novas que **tocam a tela** (a imagem precisa estar visível quando a frase é dita):
- **B1-1:** "A gente empilha os deslocamentos num vetor, guarda as massas na matriz das massas e as constantes na matriz das molas": o vetor coluna dos deslocamentos e as duas matrizes devem aparecer como objetos distintos na equação matricial.
- **B1-2:** "na horizontal o deslocamento da primeira, na vertical o da segunda": os dois eixos do plano de configuração com rótulo (x₁ e x₂) antes dessa frase.
- **B2-1:** "A lupa dá zoom numa conta qualquer do meio, a conta j": a lupa aberta nesse momento, com a conta j rotulada.
- **B2-2:** "multiplicando o vetor y, que são as três alturas, as mesmas das barras aqui embaixo": as **três barras** (correção 4) já na tela nesse momento.
- **B2-5:** "Acompanha nas barras e nos gráficos": barras α e mini-painéis visíveis.
- **B4-1:** "na tela as contas já estão tão juntas que quase parecem um fio contínuo": a corda de 47 contas visível com contas coladas.
- **B4-4:** "perto de dois vírgula seis bilhões de átomos" (a tela já diz ≈ 2,6 bilhões) e "na casa de cinco trilhões de vezes por segundo" (a ficha do cristal diz ≈ 5 × 10¹² Hz).
A fala cresceu ≈ 12 % (3.999 → 4.471 palavras): é conversa de professor, não encurtar.

## 2. As 12 correções (cada uma com o que ver e o aceite medível)
Referência de erro: `referencia/fisica2_23t3_avaliacao_preview_v2.md` (tempos do preview v2). **Aceite** = ver o still 1920×1080 nativo no mesmo instante e medir por script quando houver número.

### Alta
1. **B2-5 (667–737 s no v2): o gesto do puxão fica depois da soltura.** Hoje a seta `PUXA 4 cm` e o círculo fantasma ficam ~50 s na tela com a corda já oscilando, e leem como força contínua; o rótulo bate na conta 3. **Faça:** gesto de ~1,5 s (a conta do meio sobe 4 cm = 0,72 u) com **pausa de 0,5 s no alto**; no instante da soltura a **seta e o rótulo saem** (FadeOut 0,3 s); o **fantasma** fica como legenda `t = 0` a 35 % de opacidade; o rótulo `PUXA 4 cm` fica à **esquerda** da seta, longe da conta 3. Os mini-painéis começam a traçar só na soltura. **Aceite:** 4 quadros do gesto (antes, puxando, no alto, solta) e a prova de que depois de 1 s da soltura só resta o fantasma a 35 %; rótulo a ≥ 0,3 u de qualquer conta.
2. **B4-1 (987–1050 s): o painel ω × n nasce vazio e fica assim ~48 s; o B3-4 termina com os arcos N = 3 e N = 10 e eles somem na emenda.** **Faça:** o painel entra **junto com o arco N = 3** (o mesmo do B3-4, a 30 % de opacidade), nunca vazio; os arcos N = 7, 15 e 47 nascem nos seus gatilhos; o lado direito não fica vazio. **Aceite:** nenhum quadro do B4-1 com painel sem curva; prancha da emenda B3-4 → B4-1 (±0,5 s) mostrando o arco N = 3 contínuo.
3. **Metade da tela vazia no começo de várias âncoras** (o QA do preview v2 listou 17; a causa é a fala antes do 1º gatilho). **Faça, sem texto novo:** onde a 1ª linha da coluna nasce **mais de 2 s** depois do começo da âncora (medir com a voz real; esperados: B1-3, B2-1 a B2-5, B3-1, B3-2, B4-4), o **palco começa centralizado** (corda, bancada ou plano) e **desliza para a esquerda (0,8 s, easing) no instante em que a 1ª linha nasce**; a coluna entra no espaço aberto. Onde já há objeto na direita (B4-1, B4-4) basta o painel entrar cedo (correção 2). **Aceite:** nenhuma metade (esquerda ou direita) da tela sem nenhum objeto por mais de 2 s, medido por script a cada 0,5 s (ignorar S2 e o título).
4. **B2-2 e B2-3 (492–617 s): metade inferior esquerda vazia por 125 s.** **Faça:** abaixo da corda pequena, um **vetor y em barras**: três barras verticais (largura 0,5 u, x = −5,2; −4,2; −3,2), alturas y₁, y₂, y₃ **ao vivo** (as mesmas da corda ampliada, escala 1 u = 1 u da corda), laranja do deslocamento, **base em y = −2,2**, rótulos `1 2 3` abaixo e o rótulo `VETOR y` (GEO, 12 pt) acima à esquerda. **Nascem no 1º quadro do B2-2** (a fala do B2-2 diz "as barras aqui embaixo") e **continuam no B2-3** sem mudar. Liga direto à equação `ÿ = −ω₀² K y`. **Aceite:** altura de cada barra = altura da conta correspondente (erro ≤ 2 px) em 5 instantes; nenhuma célula de 6 × 3 u vazia > 3 s nas colunas x −8…4.

### Média
5. **B1-1 a B1-4 (137–409 s): bancada pequena e metade inferior vazia.** **Faça:** B1-1 ganha, abaixo da bancada, um **painel x₁(t) e x₂(t) traçado por cursor** (laranja-claro e laranja-escuro, origem em cruzamento inteiro da retícula, eixo de tempo fixo); B1-2 a B1-4 com a **bancada em escala 0,8** (largura ≈ 5,6 u) **permanecendo no B1-3** (hoje some), e o plano de configuração mais abaixo (origem em torno de (−3,5, −2,0) ou onde couber na retícula, sem sobreposição). Rótulos `m`, `k`, `κ` legíveis (≥ 16 px). **Aceite:** bancada visível em todos os quadros do B1-1 ao B1-4; texto ≥ 16 px; nenhuma célula de 6 × 3 u vazia > 3 s.
6. **Molduras que nascem vazias:** cartão do R1 (105 s) e selo `ENSINO SUPERIOR` do R1 (123,9 s), selo `N CONTAS` do B3-1 (737 s), eixos do B3-4 (928–940 s). **Faça:** moldura/selo/eixo nasce **junto com o primeiro texto ou a primeira curva** (regra do preview v2 §2.1, que o R1 e o B3-1 ainda quebram). **Aceite (QA quadro a quadro):** nenhuma moldura, selo ou eixo sem conteúdo por mais de 0,3 s.
7. **B3-2 (797–862 s): desenho pequeno e a soma confusa.** **Faça:** seno com **amplitude 1,6 u** (eixo em y = −0,5); as três verticais (jφ, a barra esticada e a tracejada) afastadas: a **barra da soma 0,8 u à direita**, com chave e rótulo `2 cos φ × barra do meio`; os rótulos `(j−1)φ`, `jφ`, `(j+1)φ` numa **placa escura** abaixo do ponto mais baixo do seno (y ≈ −2,5), ligados aos pontos por verticais tracejadas finas (GEO 50 %); nada cruza a placa. A frase da identidade fica em (−4,0, 2,3). **Aceite:** nenhum pixel de curva, barra ou cursor dentro da placa; as três verticais separadas por ≥ 0,4 u.
8. **B2-1 (442–475 s): o rótulo `y_j − y_{j−1}` da lupa é cortado pelo fio** que vai à conta j+1. **Faça:** mover o rótulo para a **esquerda do cateto vertical**. **Aceite:** nenhum pixel de fio dentro da caixa do rótulo.

### Baixa
9. **B1-2 (254–270 s):** com P perto da origem a seta `a` e o rótulo `a` ficam colados ao ponto; afastar o rótulo 0,25 u ao longo da seta.
10. **H1 (0–45 s):** a metade inferior esquerda fica vazia até as faixas de baixo (3 e 47 contas) entrarem. **Faça:** as faixas entram junto com o N = 7 (a fala permite) ou a corda fica centralizada até lá (mesma regra da correção 3).
11. **S1 (1268–1280 s):** só 1 linha nos primeiros 10 s; espaçar mais as duas primeiras entradas do desenho (a primeira linha ≤ 1,0 s depois do 1º quadro).
12. **QA:** o portão 12 compara com o alvo **v2**; apontar `renders/*/qa/comparacao` para `quadros_alvo_v3` (e, para os alvos que mudaram em 4, 5 e 7, aceitar desvio de posição porque estas correções redesenham a região; relatar o desvio, não falhar).

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão, **uma por trecho**, nunca `[slowly]` nem `[pause]`. Parágrafo por linha, na ordem do arquivo.
2. **Tomada curta de teste antes do WAV inteiro** (uma frase por item; se algum sair errado, ajuste só a grafia **nessa** palavra e relate): "capa" (a constante da mola do meio, "chamando de k a constante… e de capa a constante da mola do meio"), "k", "c", "j", "y", "v" (letras soltas), "ômega zero", "phi", "téta", "pi", "Lagrange", "contrabaixo", "alfa". Pronúncia fixa do projeto: letras latinas como a própria letra; "ômega", "phi" (nunca "fi"), "téta" (só no B2-1), "alfa", "pi". Se "capa" sair como a palavra comum "capa" (cobertura de livro), tente "kapa"; relate o que ficou.
3. **WAV contínuo** (um arquivo, uma voz): a **cena segue a voz**, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso do gatilho ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta e cursores acompanham); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Three.js em 1920×1080 (reporte o custo por quadro).
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), a partir do texto da fala sem tags, com os tempos do WAV, ≤ 2 linhas por faixa; **onde a fala diz "capa", escreva "kappa" na legenda** (o tempo vem da palavra falada). Conferir `crf=14.0` no master.
6. A resposta do desafio final (3,09 rad/s com 4 contas) **nunca** aparece na tela, na fala nem na legenda.

## 4. QA final (`renders/v3/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os 12 portões do §6 do handoff base e os do preview v2 §5, mais:
- **13 (novo)** começo de âncora: prancha 0 s, 1 s, 2 s e 3 s de cada âncora, e fração de área vazia por metade (correção 3).
- **14 (novo)** moldura sem conteúdo ≤ 0,3 s (correção 6) e nenhum glifo isolado de caneta parado > 0,3 s.
- **15 (novo)** gatilhos ≤ 0,2 s com a voz; 116/116.
- **16 (novo)** duração do WAV = duração do vídeo (± 1 quadro) e nenhum silêncio inserido; texto ≥ 16 px; nenhum trecho parado ≥ 4 s.
- Pranchas ±0,5 s só nas emendas que mudaram (B3-4 → B4-1, e as de palco deslizante); comparação com os alvos v3 (portão 12 corrigido); `crf=14.0`; custo por quadro do Three.js e alinhamento medido (px) no relatório.

## 5. Estimativa e referência de tempo
≈ 4.470 palavras ≈ 24:50 (a 3 palavras/s). Cadência real do Kaio ≈ 3 p/s; a v2 saiu com 22:24 de preview. Conte o WAV e relate a razão voz/estimativa.

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- Um WAV que fique **mais de 15 % maior** que a estimativa (≈ 28:30): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 104/104 e `saida_v3.txt` 26/26); EDO e solução exata da bancada; a conta inteira e a ordem das linhas; caneta (parâmetros do v2); paleta; retícula e origens; coluna em x = 0,6; os 8 alvos refeitos no v2 (05, 11, 15, 17, 20, 22, 23, 24) **exceto** onde as correções 1, 4, 7 e 8 os alteram; emendas sem sobreposição; a fala (a v3 está fechada); outras unidades; `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0084` (cópia, não move nem apaga); informe a pasta em `entregas/` (`FÍSICA II - EP 12 - Cadeia de N massas e a corda - 0084`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
