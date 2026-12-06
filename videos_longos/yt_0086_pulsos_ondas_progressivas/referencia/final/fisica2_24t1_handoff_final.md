# HANDOFF FINAL · yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas
## 10 correções finais do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24t1_handoff_final_completo.zip`.
> **Estado:** preview v2 avaliado e **aprovado com 10 microcorreções** (§2). Slinky em planta oblíqua, laço da rampa, contas inteiras, grade e emendas estão certos e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24t1_narracao_v3.md` (99 gatilhos, ≈ 3.680 palavras de fala ≈ 20:30 a 3 palavras/s; **estimativa, não alvo**).
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. **Só pare nas paradas inevitáveis** (§6). Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0086_pulsos_ondas_progressivas/` (preview v2 em `renders/`). **FÍSICA II · EP. 14.** A numeração interna ("2.4-T1") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde a saída no relatório); preserve tudo. Só altere a unidade `yt_0086`. Nada global (`template/`, `assets/`, `docs/`, `AGENTS.md`).
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. O que vale, nesta ordem: **este handoff** (correções e voz) > **narração v3** (fala e gatilhos) > `fisica2_24t1_handoff_preview_v2.md` (regras do preview v2, que continuam valendo: slinky §1, movimento §2, correções §3) > `fisica2_24t1_handoff_v2.md` (handoff base: kit, lotes, números, portões) > alvos v3 (`quadros_alvo_v3/`; em divergência vale o `qa24t1_v3.py`) > proposta v2 §(c) (matemática, `verificacao/saida.txt` 55/55). A **narração v2** não vale mais para a fala.
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: desenho da mola, da mão, do poço, da polia, do tanque e dos ícones; espessura e suavidade das curvas; easing e fluidez dos laços; ajustes de até ~0,3 u para respirar melhor, **desde que nada se sobreponha**. **Travados:** física e números, origens na grade, coluna em x = 0,6 u (3,6 no B3-1), paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 16 px. **Proibido efeito novo** (brilho, partícula, sombra, reflexo, pulso de luz, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
4. Unidades: 1 u = 120 px a 1080p (x_px = 960 + 120·x; y_px = 540 − 120·y); a grade do fundo está nos inteiros. Folga mínima de 12 px, medida em pixel, entre rótulo, seta, linha e conta.
5. Provas: `referencia/preview_v2_erros/` traz os stills 1920×1080 do preview v2 dos beats afetados (nomes `s_NN_*.png`). Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
A v3 é a v2 mais frases aproveitadas de um refino externo, filtradas pela física. Os 99 gatilhos são os mesmos, na mesma ordem e nos mesmos eventos. Só mudou o texto **entre** gatilhos. O que toca a tela:
- **B2-1:** a fala cita a "setinha y" (transversal) e a "setinha u" (longitudinal) e a "mola de baixo". As setas já existem; confira que `y` e `u` estão rotuladas e legíveis (correções 1–3).
- **B3-3:** a fala comenta a rampa que "cresce do zero e recomeça" (o laço) e o passo do meio `F_T/v = μ v` já escrito na coluna. Nada novo na tela; a correção 10 só tira o branco no reset.
- **B4-1:** a fala descreve o **gráfico de v_y(x) abaixo da corda**: "desenho da inclinação com o sinal invertido, subindo na frente da onda e descendo atrás". Esse gráfico entra na correção 9.
- **B4-2:** a fala diz que o pulso é "um triângulo de segmentos retos" e que a inclinação vale "para a rampa inteira". Já é assim.
- Todo o resto é conversa de professor sobre o que já está na tela.

## 2. As 10 correções (cada uma com o que ver e o aceite medível)
Todas em coordenadas de grade. "Folga" = distância mínima medida em pixel a 1920×1080.

**Alta**
1. **B2-1, rótulo `u` (still `s_11`).** Está cortado pela borda da mesa de baixo. Leve-o para dentro da mesa ou para baixo da borda. *Aceite:* rótulo inteiro visível, folga ≥ 12 px da borda e da espira pintada, em todos os quadros do beat.
2. **B2-1, mão (still `s_11`).** A mão sai para fora da mesa pela esquerda. Encoste a mão na borda da mesa (x = −7 u), sem passar. *Aceite:* nenhum pixel da mão em x < −7 u (±2 px) em nenhum quadro.
3. **B2-1, vão entre as mesas (still `s_11`).** O espaço entre y = −1 e y = 1 está vazio. Ponha o mini-cartão previsto no §1.5 do handoff do preview v2 nesse vão (ou aproxime as mesas em múltiplos de 0,5 u e centralize o cartão). *Aceite:* nenhum retângulo vazio maior que 1,0 u de altura entre as mesas e nenhuma sobreposição de cartão com mola.
4. **B3-5 (still `s_18`).** O rótulo `2/3` é cortado pela parede do tanque (x = −1 u): mova para fora da parede, na grade. `ρ_água` está colado no `P`: afaste. *Aceite:* `2/3` sem cruzar nenhuma linha; folga ≥ 12 px entre `ρ_água`, `P` e as setas.

**Média**
5. **B3-4 (still `s_17`).** (a) O colchete em L em x = −1,6 lê como terceira parede ao lado da parede em x = −2: troque por uma cota simples (traço reto com setas nas pontas) ou alinhe a x = −2. (b) `m = 20,0 kg` fica longe da caixa: levar para ≤ 30 px dela. (c) O cronômetro fica longe da seta v: aproximar para ≤ 60 px. *Aceite:* nenhuma forma que se leia como parede a mais; as três distâncias medidas.
6. **B1-4 (still `s_10`).** `SUBIDA` encosta no pico da curva. Suba o rótulo. *Aceite:* folga ≥ 12 px da curva em todos os quadros.
7. **B1-3 (still `s_09`).** O ✗ ainda está a ~145 px da corcova. Traga para ≤ 40 px dela, sem tocá-la. *Aceite:* distância ≤ 40 px e ≥ 12 px.
8. **B4-2 (still `s_20`).** Os rótulos 2, 12 e 17 m estão longe das linhas tracejadas. Cole cada um na sua linha (≤ 30 px, folga ≥ 12 px de seta e conta). *Aceite:* as três distâncias medidas; as setas de cima continuam com o dobro do comprimento das de baixo.

**Baixa**
9. **B4-1 (still `s_19`).** (a) `∂y/∂x` está a ~80 px da tangente: colar na tangente (≤ 30 px, folga ≥ 12 px das setas v_y). (b) O canto inferior esquerdo está vazio: entra um **mini-gráfico v_y(x)** embaixo da corda, na grade (origem inteira, passo 0,5 u), curva em violeta-claro `#C9B8FF`, valor negativo da inclinação vezes v (positivo na frente do pulso, negativo atrás, zero no pico), traçado por cursor junto com a fala. Eixos finos, sem legenda extra além de `v_y`. *Aceite:* gráfico dentro da grade, sem cruzar corda, seta ou rótulo (folga ≥ 12 px); máximo ≈ +0,33 m/s em pico de inclinação; nasce com o tempo, não pronto.
10. **B3-3, reset do laço (still `s_16`).** A rampa some por um instante (≈ 0,5 s em branco) a cada ciclo de ~3,3 s. Recomece do zero **sem quadro em branco** (a rampa nasce de comprimento ≈ 0 no mesmo quadro em que a anterior termina), ou faça o laço ir e voltar. *Aceite:* a medição de área laranja no recorte da rampa nunca chega a 0 entre 667 s e 760 s do preview v2 (use o mesmo script de medida que mostrou os zeros).

Conferir também, e corrigir só se for texto sobre linha de verdade: os acertos `texto×linha` do `sobreposicao_v2.txt` em B3-2 e B3-3.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão, **uma por trecho**, nunca `[slowly]` nem `[pause]`. Ignore as linhas de cabeçalho (`#` e `>`). Parágrafo por linha, na ordem do arquivo.
2. **Sem teste prévio para o Kaio ouvir.** A voz está validada. Só confira por transcrição, depois do WAV, estas leituras: "v y" (letras soltas), "f de x menos v t", "g de x mais v t", "x linha", "ola", "sismógrafo". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere e relate. Pronúncia fixa do projeto: letras latinas como a própria letra; sem símbolos gregos nesta fala.
3. **WAV contínuo** (um arquivo, uma voz): a **cena segue a voz**, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso do gatilho ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta e cursores acompanham); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Three.js em 1920×1080 (reporte o custo por quadro e o alinhamento 3D × Manim em px).
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), a partir do texto da fala sem tags, com os tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os portões do §5 do handoff do preview v2 e do handoff base, mais:
- **15 (novo)** gatilhos ≤ 0,2 s com a voz; 99/99.
- **16 (novo)** duração do WAV = duração do vídeo (± 1 quadro) e nenhum silêncio inserido; texto ≥ 16 px; nenhum trecho parado ≥ 4 s (medir por script).
- **17 (novo)** cada uma das 10 correções com antes (still do `preview_v2_erros/`) e depois, e a medida do aceite.
- **18 (novo)** laço do B3-3 sem branco (correção 10) e gráfico v_y do B4-1 nascendo com o tempo (correção 9).
- Pranchas ±0,5 s só nas emendas que mudaram; `crf=14.0`; custo por quadro do Three.js e alinhamento medido (px) no relatório.

## 5. Estimativa e referência de tempo
≈ 3.680 palavras ≈ 20:30 (a 3 palavras/s). Cadência real do Kaio ≈ 3 p/s. Conte o WAV e relate a razão voz/estimativa.

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- Um WAV que fique **mais de 15 % maior** que a estimativa (≈ 23:40): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 55/55); a planta oblíqua do slinky e sua geometria; a conta inteira e a ordem das linhas; caneta; paleta; grade e origens; coluna em x = 0,6; as 22 telas não citadas nas correções; emendas sem sobreposição; a fala (a v3 está fechada); outras unidades (yt_0085, yt_0087); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0086` (cópia, não move nem apaga); informe a pasta em `entregas/` (`FÍSICA II - EP 14 - Pulsos e ondas progressivas - 0086`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
