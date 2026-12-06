# HANDOFF FINAL · yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas
## 11 correções finais do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24t2_handoff_final_completo.zip`.
> **Estado:** preview v2 (`renders/v2/yt_0087_preview_v2_540p15.mp4`, 1023,33 s, 12/12 portões + N1–N7) avaliado e **aprovado com 11 microcorreções** (§2). A cascata oblíqua (B1-1/B1-2), a corda, a caneta, a conta inteira, as emendas e as cores estão certas e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24t2_narracao_v3.md` (96 gatilhos, ≈ 3.440 palavras ≈ 19:07 a 3 palavras/s; **estimativa, não alvo**). A narração v2 não vale mais.
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. Só pare nas paradas do §6. Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0087_equacao_onda_cordas/`. **FÍSICA II · EP. 15.** A numeração interna ("2.4-T2") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde no relatório); preserve tudo; altere só a unidade `yt_0087`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. **Precedência:** este handoff > narração v3 (fala e gatilhos) > `fisica2_24t2_handoff_v3.md` (leiaute v2: cascata, palco em y = 0, coluna passo 1,0, QA N1–N7) > `fisica2_24t2_handoff_v2.md` (base: física, contas, gatilhos, portões) > alvos (`quadros_alvo_v3/` e, onde não mudou, `quadros_alvo_v2/`) > proposta v2 §(c) (matemática; `verificacao/saida.txt` 80/80).
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: contas, mão, fio, a cascata (espessura, ordem e ritmo em que as fotos nascem, voo das curvas para os painéis), setas, mini-desenhos do S1, easing, respiro de rótulos (até ~0,3 u sem sobreposição). **Travados:** física e números, origens na grade (inteiras), coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 18 px a 1080p (eixos 16, legendas 14). **Proibido efeito novo** (brilho, partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
4. 1 u = 120 px a 1080p (x_px = 960 + 120 x; y_px = 540 − 120 y). Folga mínima de 12 px, medida em pixel, entre rótulo, seta, linha e conta.
5. Provas: `referencia/preview_v2_erros/` traz os stills do preview v2 (960×540, nome `NN_<tempo>s_<cena>.png`) dos beats afetados, com o tempo no nome. Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
v3 = v2 + 28 trocas aproveitadas de um refino externo, filtradas pela física. Os 96 gatilhos (negritos) são literais e na mesma ordem; só o texto entre eles (e frases depois de alguns negritos) mudou. O que toca a tela:
- **B1-1:** a fala continua dizendo "inclinação dessa reta é a velocidade da onda" (casa com o rótulo `INCLINAÇÃO = v`); não mude o rótulo.
- **B3-1/B3-2:** a fala explica o cancelamento das componentes horizontais e os sinais opostos com a imagem de uma rampa subindo (o desenho do pedaço já mostra; não acrescente nada).
- **B3-4:** a fala diz que a aceleração do bico vem da virada brusca da corda, não de a conta estar no alto; as quinas da base "começam a dobrar" (as setas já mostram).
- **B4-2:** a fala acrescenta o exemplo do violão (tarraxa = tensão, corda grossa = massa por metro). Nada novo na tela.
- **B5-1:** a fala explica "metade mais metade, três centímetros com três centímetros" no instante zero. A tela continua igual.
- Duração: +13 % sobre a v2 (≈ 19:07). Conte o WAV e relate a razão voz/estimativa.

## 2. As 11 correções (cada uma com o que ver e o aceite medível)
Tempos do preview v2; coordenadas em u (grade).

**Alta**
1. **Terço de baixo vazio (B2-1 a B5-1).** B2-1 (≈ 262 s), B2-2 (335 s), B3-1 a B3-3 (565–625 s), B3-4 (672 s), B3-5 (700 s), B4-1 (735 s), B4-2 (785 s), B4-3 (840 s), B5-1 (925 s): o desenho termina em y ≈ −2,0 e o terço inferior fica sem nada; a N1 passou só por causa da legenda. Corrija assim: (a) **B3-1/3-2/3-3:** desça o grupo desenho+legenda em **0,5 u** (parábola, pedaço, chave, rótulos x e x+Δx; legenda `PESO FORA…` em y = −3,0). (b) **B2-1/B2-2/B4-1/B4-2/B4-3:** palco de corda com eixo em **y = −0,5** (antes 0,0) no B4-x e painel/segunda corda do B2 descidos em 0,5 u (origem do painel em **(−7; −2,5)**), legenda de ampliação em y = −3,1. (c) **B3-4/B3-5:** desça o conjunto em 0,5 u (B3-5: contas em (−6; −0,9), (−4; 0,3), (−2; −0,2); chaves `a` em y = −2,5); no B3-4 o painel da curvatura em origem **(−7; −2,5)** e a legenda em y = −3,4 (pico de −8,0 ≥ −3,3). (d) **B5-1:** a corda de contas única com eixo em **y = 0,0** (antes 1,9), mão no bico (+0,95), chave `b` em y = −0,3 e rótulo em y = −0,55; legenda em y = −2,7; escala vertical mantida. *Aceite (N1 endurecido, `ocupacao_v3.txt`, **sem contar a legenda**):* em cada uma dessas âncoras o desenho+coluna cobre de **y ≤ −2,2 u até y ≥ +1,8 u**; nada abaixo de −3,6 u; coluna e slot da equação inalterados (x = 0,6; passo 1,0).
2. **B3-1 (≈ 560 s), `+F_T` duplicado.** Aparece `+F_T+F_T` sobreposto na entrada das forças. *Aceite:* rótulo `+F_T` uma única vez em todos os quadros 555–575 s (`sobreposicao_v3.txt`: rótulos duplicados = 0, medido por quadro, não só por still).
3. **Emenda B3-2 → B3-3 (≈ 586–592 s).** A 1ª linha nova (μΔx ∂²y/∂t² = …) nasce sobre as linhas antigas ainda em fade. Regra da emenda: **sai tudo (FadeOut 0,4 s) e só depois entra o novo**; as linhas antigas não podem existir no quadro em que a caneta começa. *Aceite:* nos quadros 586–592 s, zero pixel de tinta das linhas antigas dentro da caixa da 1ª linha nova; `SOBREPOSIÇÃO NA EMENDA` = 0 por quadro.
4. **B3-4 (≈ 672 s), `BASE:` colado ao `x` do eixo.** A linha `BASE: a_y ≈ +4,0 m/s²` nasce rente ao rótulo `x` do eixo do painel (folga < 12 px). Leve o rótulo `x` para a ponta do eixo com 0,3 u de folga ou recue o início do eixo. *Aceite:* folga ≥ 12 px entre `BASE:` e o rótulo `x` em todos os quadros do beat.

**Média**
5. **B4-2 (≈ 760 s), pulso reinicia e a corda fica reta.** Quando o B4-2 começa, o pulso `f(x − vt)` volta ao início pela esquerda e a corda fica quase reta por ~4 s. O pulso do B4-1 deve **continuar do ponto em que está** (mesma posição, mesma fase) ao entrar no B4-2, andando a 1,0 m/s até sair pela direita; só depois a corda pode ficar reta, e o `g(x + vt)` entra pela direita no B4-2.p1 sem lacuna. *Aceite:* `pulso_sempre_v3.txt`: em B4-2 nenhum trecho ≥ 2 s com deslocamento máximo < 3 px; posição do pulso contínua na emenda (≤ 1 px entre o último quadro do B4-1 e o primeiro do B4-2).
6. **B5-1 (≈ 905–950 s), mão e chave.** Depois de soltar, a mão (caixinha) continua pairando e a chave `b = 0,30 m` fica fixa no centro enquanto as metades se afastam. A mão sai com FadeOut (0,3 s) no instante em que solta (B5-1.p1); a chave `b` e o rótulo saem junto com a mão. *Aceite:* nenhum pixel da mão/chave após 0,3 s depois do B5-1.p1; uma única ocorrência de `b = 0,30 m` na cena.
7. **B1-1 (≈ 128 s), corda de abertura rente ao título.** As cristas da corda de contas que aparece antes da cascata chegam a y ≈ +3,4 u, encostando na zona do título. Desça o eixo dessa corda para **y = 1,5** (cristas ≤ +2,5 u). *Aceite:* folga ≥ 12 px entre qualquer conta e o texto do título/cabeçalho em todos os quadros do beat.
8. **B1-2 (≈ 188 s), rótulo `FOTO t = 1,0 s`.** Está a < 12 px da borda do preenchimento da foto de t = 1. Afaste 0,3 u para a direita, mantendo-o na altura da foto. *Aceite:* folga ≥ 12 px.
9. **S1 (≈ 970 s), mini-desenhos parados.** Os três mini-desenhos da síntese ficam estáticos enquanto a caneta escreve. Anime-os enquanto a linha correspondente é escrita: cristas inclinadas deslizando (linha 1), o pedaço Δx respirando com as duas F_T (linha 2), a senoide andando com a chave λ fixa (linha 3). Sem efeito novo. *Aceite:* `tela_parada_v3.txt`: nenhum trecho ≥ 3 s sem pixel mudando no S1; os desenhos nascem junto da linha (não antes).

**Baixa**
10. **B2-1 (≈ 262 s), legenda `CONTA …` sobre `MÃO`.** No início do beat, as duas legendas do painel se sobrepõem. Afaste 0,3 u (legenda de cima `MÃO (x = 0)` em y = −0,55 u acima, `CONTA EM x = 1,0 m` embaixo dela). *Aceite:* folga ≥ 12 px entre as duas, em todos os quadros.
11. **B3-1/B3-2 (≈ 565–575 s), espaçamento de `x+Δx`.** No colchete de F_y e no rótulo da base, o `x+Δx` tem espaços irregulares. Monte o rótulo como um só MathTex (`x+\Delta x`). *Aceite:* um único MathTex por rótulo; folga ≥ 12 px do colchete.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão (inclusive os quatro `[short pause]`), **uma tag emocional por trecho**, nunca `[slowly]` nem `[pause]`. Ignore as linhas de cabeçalho (`#`, `##`, `>`). Parágrafo por linha, na ordem do arquivo.
2. **Sem teste prévio para o Kaio.** A voz está validada. Confira por transcrição, depois do WAV: "ômega", "lâmbda", "phi zero", "téta", "Euler", "D'Alembert", "x menos v t", "k x menos ômega t", "violão". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere e relate. Pronúncia fixa: letras latinas como a própria letra; gregas pelo nome; téta só no ângulo do fio.
3. **WAV contínuo:** a cena segue a voz, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso do gatilho ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta e cursores acompanham); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Não há Three.js neste vídeo (a cascata é Manim): relate o custo por quadro do 1080p.
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), do texto sem tags, com os tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os 12 portões do handoff v2 e N1–N7 do handoff v3 (com N1 endurecido pela correção 1), mais:
- **15** gatilhos ≤ 0,2 s com a voz; 96/96.
- **16** duração do WAV = duração do vídeo (± 1 quadro); nenhum silêncio inserido; nenhum trecho parado ≥ 4 s (script).
- **17** cada uma das 11 correções com antes (still de `preview_v2_erros/`) e depois, e a medida do aceite.
- **18** sobreposição por quadro (não só stills) nas emendas B3-1→B3-2→B3-3 e B4-1→B4-2; rótulos duplicados = 0.
- Pranchas ±0,5 s nas emendas que mudaram; `crf=14.0`.

## 5. Estimativa e referência de tempo
≈ 3.440 palavras ≈ 19:07 (a 3 palavras/s). Cadência real do Kaio ≈ 3 p/s.

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- WAV **mais de 15 % maior** que a estimativa (> 22:00): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 80/80); a cascata oblíqua (projeção, origem (−7,0; −2,5), 5 fotos) e seus rótulos; a conta inteira e a ordem das linhas; caneta; paleta; grade e origens fora das citadas nas correções; coluna em x = 0,6, passo 1,0; mini-cartão só em R1, B2-2 e B4-2; a fala (a v3 está fechada); as telas não citadas; outras unidades (yt_0086, yt_0088); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0087` (cópia); informe a pasta em `entregas/` (`FÍSICA II - EP 15 - Equação de onda em cordas - 0087`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
