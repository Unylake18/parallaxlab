# HANDOFF FINAL · yt_0089 · FÍSICA II · EP. 17 · Reflexão, transmissão e ondas em 2D
## 10 microcorreções do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24t4_handoff_final_completo.zip`.
> **Estado:** preview v2 (`renders/v2/yt_0089_preview_v2_540p15.mp4`, 18:00,2, portões passando, tela parada 1,1 %) avaliado e **aprovado com 10 microcorreções** (§2). Física, pés da reflexão e da refração (0 px), caneta e degraus, mini-cartão, emendas a 0 px, cuba do Manim (B3-3/B3-4), CTA e o 3D no geral estão certos e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24t4_narracao_v3.md` (102 gatilhos, 3.469 palavras ≈ 19:16 a 3 palavras/s; **estimativa, não alvo**). A narração v2 não vale mais.
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. Só pare nas paradas do §6. Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0089_reflexao_transmissao_ondas_2d/`. **FÍSICA II · EP. 17** (número provisório: se a `ficha.md` já trouxer outro, siga a ficha). Numeração interna ("2.4-T4") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde no relatório); preserve tudo; altere só a unidade `yt_0089`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. **Precedência:** este handoff > narração v3 (fala e gatilhos) > `fisica2_24t4_handoff_v2.md` (base: física, contas, gatilhos, portões, §4.1 posições) > alvos `quadros_alvo_v2/` (onde este handoff não corrige) > proposta v2 §(c) (matemática; `verificacao/saida.txt` 83/83).
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: desenho do fio e das contas, da cuba (borda, brilho da água dentro do que já existe), do mapa de amplitude, das setas e dos zooms, easing e fluidez, respiro de rótulos (até ~0,3 u sem sobreposição), a leitura dos mini-desenhos do S1. **Travados:** física e números, origens na retícula (inteiras), colunas e painéis, paleta, ordem dos 102 gatilhos, conta inteira na caneta, texto ≥ 18 px a 1080p (legendas e rótulos de zoom ≥ 14 px). **Proibido efeito novo** (partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
4. 1 u = 120 px a 1080p (x_px = 960 + 120 x; y_px = 540 − 120 y). Folga mínima de 12 px, medida em pixel, entre rótulo, seta, linha e conta.
5. Provas: `referencia/preview_v2_erros/` traz stills 1080p do preview v2 (`still_NN_<cena>.png`) e frames 960×540 com o tempo no nome (`f_<tempo>s.png`). Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
v3 = v2 + 29 trocas de um refino externo filtrado (lista e motivos em `referencia/fisica2_24t4_refino_filtro_v3.md`). Os 102 gatilhos (negritos) são literais e na mesma ordem; só o texto entre eles mudou. O que toca a tela:
- **Nada novo é escrito na tela.** Os acréscimos da voz (hipótese de inclinações pequenas, por que a mão e a corda têm sinais que se cancelam, 1/9 + 8/9 na emenda pesada, os valores ±3 e ±9 cm, o passo de 12 cm) já estão nas contas e nos desenhos da v2.
- **Duas conferências para a legenda e a prova:** no B2-6 a fala diz que a emenda pesada divide a energia igual à leve (um nono volta, oito nonos passam); no B3-5 diz "São as de três e de nove centímetros, uma de cada lado": as quatro linhas paradas (Δr = ±3,0 e ±9,0 cm) devem estar em cena nesse momento.
- Duração: +7,9 % sobre a v2 (≈ 19:16). Conte o WAV e relate a razão voz/estimativa.

## 2. As 10 microcorreções (tempos do preview v2; aceite medível)
Todas são de leiaute; nenhuma mexe na física, no motor ou nos gatilhos.

**Alta**
1. **B3-5, mapa de amplitude (≈ 925–950 s).** (a) **Legenda nova** (GEO, ≥ 14 px, sob o mapa): `CLARO = A ÁGUA SOBE E DESCE MUITO · ESCURO = FICA PARADA`. Claro é **ventre** e escuro é **nó**; o relatório do preview v2 dizia "claro = nó", o que está errado: corrija o texto do relatório e do manifesto. (b) As quatro linhas tracejadas: espessura 2,4 px a 80–90 % de branco, para ler sobre o mapa. (c) O anel âmbar do P (a 15,0 e 18,0 cm) quase some no bege: anel mais grosso (≥ 3,5 px) com pílula escura (#0B1B2B, 80 %) atrás do rótulo. (d) As linhas-guia de `r₁` e `r₂` são longas e cruzam a água e a faixa marrom: rótulos logo abaixo da cuba e fio só até o segmento. *Aceite:* legenda presente e legível; contraste das linhas sobre o mapa ≥ 3:1; folga ≥ 12 px; nenhuma linha-guia mais longa que 1,6 u. Prova: `still_19`, `still_20`, `f_925s`, `f_935s`.
2. **Câmera baixa (B3-1 ≈ 668–690 s; B3-5 ≈ 925–935 s).** A cuba fica no terço esquerdo, mais alta que o centro, com o terço de baixo vazio. Desça e amplie para ocupar a mesma moldura da vista de cima: **x −7,6 … −0,8 u, y −2,9 … 3,3 u** (px 48 … 864 de largura; 144 … 888 de altura). Mantenha a subida 35° → 90° sem girar e sem salto de escala (a moldura final é a da vista de cima). *Aceite:* nos quadros 668–690 s e 925–935 s a cuba cobre a moldura (± 12 px) e a faixa y 700–1000 px tem conteúdo. Prova: `f_668s`, `f_686s`, `f_925s`, `still_13`, `still_19`.
3. **B3-3, zoom ilegível (≈ 700–790 s).** O círculo mostra só dois traços minúsculos. Desenhe o triângulo **(λ, λ/sen téta, a parede)** como no zoom do B3-4: catetos e hipotenusa em traço ≥ 2 px, rótulos `λ`, `λ / sen θ` e `θ` ≥ 14 px a 1080p, `θ` em arco branco fino. *Aceite:* os três rótulos legíveis com folga ≥ 12 px; ângulo do triângulo = ângulo da cuba (± 0,3°). Prova: `still_17`.
4. **B3-4, zoom (≈ 860–900 s).** `λ₁`, `λ₂` e `12 cm` estão com ~10 px: ≥ 14 px (1080p). `λ₂` afastado do tracejado vertical (≥ 12 px). *Aceite:* medido em pixel. Prova: `still_18`, `f_885s`, `f_900s`.
5. **B3-4, mini-cartão (≈ 885–915 s).** A linha `sen θ₂ = (0,15/0,30)…` termina a ~14 px do topo do cartão. Abra **0,3 u**: cartão 0,3 u mais baixo **ou** linha mais curta. *Aceite:* folga ≥ 36 px entre a linha e o cartão (14 + 0,3 u). Prova: `f_885s`, `f_915s`.
6. **S1, mini-desenhos (≈ 1010–1062 s).** Os três têm ~240 px (25 % da largura) e o terceiro (duas fontes) é só dois pontos e dois tracejados. Ampliar para **~440 px** de largura; no terceiro use a mesma imagem do mapa de amplitude em miniatura (claro/escuro, com as quatro linhas). Reorganize a coluna de texto para caber (passo mínimo 132 px entre linhas). *Aceite:* cada mini-desenho entre 420 e 460 px; o terceiro mostra o mapa; folga ≥ 12 px; nada fora do quadro. Prova: `still_21`.
7. **B2-4, linha de agrupamento (≈ 490 s).** Os glifos do agrupamento nascem sobre a linha de cima (colisão de ~0,1 u durante a caneta). Abra **0,15 u** de fato (o 0,07 do v2 não bastou). *Aceite:* nenhum quadro da escrita do agrupamento com glifo a menos de 12 px da linha de cima. Prova: `f_490s`, `still_10`.

**Média**
8. **`EMENDA` fora do nó (B2-1, B2-3 e B2-4).** O rótulo está ~0,5 u à esquerda do nó (x 365 contra 480 no still do B2-4). Centralize o rótulo **sob o nó** (x do rótulo = x do nó, ± 2 px) em altura fixa abaixo de qualquer conta, nas três âncoras. *Aceite:* medido nos quadros de cada âncora. Prova: `still_07`, `still_09`, `still_10`, `f_490s`.
9. **H1, ponta esquerda da corda (≈ 50–56 s).** A corda visível vai só de −2,3 a +2,3 u e o pulso nasce cortado na ponta esquerda. Estenda a corda até a borda das setas (**±6,5 u**) ou, se quiser manter o corte, esmaeça a ponta em 0,5 u. Física inalterada: o pulso incidente continua com 5,0 cm e o fim de 1,7 / 6,7 cm medidos no quadro congelado. *Aceite:* nenhum quadro 50–56 s com o pulso cortado por uma borda dura. Prova: `f_50s`, `f_52s`, `f_54s`, `still_01`.
10. **B2-2, painel sem números (≈ 500–560 s).** A janela fixa de 6 s só tem marcas: ponha `0 … 5 s` (rótulos pequenos, ≥ 14 px) nas marcas. *Aceite:* números legíveis, folga ≥ 12 px. Prova: `still_08`.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão, **uma tag por trecho**, nunca `[slowly]` nem tags combinadas. Ignore cabeçalhos (`#`, `##`) e o parágrafo introdutório. Um parágrafo por linha, na ordem do arquivo.
2. **Sem teste prévio para o Kaio.** A voz está validada. Confira por transcrição, depois do WAV: "ômega", "lâmbda", "téta", "pi", "Thomas Young", "Snell", "alto-falantes", "hipérboles", "hipotenusa". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere e relate. Pronúncia fixa: letras latinas como a própria letra (Z, R, P...); gregas pelo nome (ômega, lâmbda, pi; **téta**, nunca o símbolo); ρ, τ e Δr nunca são pronunciados.
3. **WAV contínuo:** a cena segue a voz, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta, corda, água e cursores acompanham; o 3D e a solução exata seguem o relógio da cena); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Relate o custo por quadro do 3D (cuba) a 1080p e o alinhamento 3D × Manim medido (px).
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), do texto sem tags, tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os portões 1–12 do handoff v2 (§6), mais:
- **13** gatilhos ≤ 0,2 s com a voz; 102/102.
- **14** duração do WAV = duração do vídeo (± 1 quadro); nenhum silêncio inserido; nenhum trecho parado ≥ 4 s fora dos congelamentos explícitos (script).
- **15** cada uma das 10 microcorreções com antes (still/frame de `preview_v2_erros/`) e depois, e a medida do aceite.
- **16** metade de baixo vazia: ocupação por faixa a cada 2 s; a faixa y 700–1000 px (1080p) vazia em ≤ 2 s seguidos em qualquer âncora, em especial B3-1 e B3-5.
- **17** sobreposição por quadro (não só stills) em B3-4 (zoom e mini-cartão), B2-4 e S1; folga ≥ 12 px.
- **18** alinhamento 3D × Manim ≤ 2 px (F₁, F₂, P e hipérboles do B3-5 sobre o novo enquadramento).
- Pranchas ±0,5 s nas emendas B2-6→B3-1, B3-1→B3-2 e B3-4→B3-5; `crf=14.0`.

## 5. Estimativa e referência de tempo
3.469 palavras ≈ 19:16 (3 palavras/s; cadência real do Kaio ≈ 3 p/s). O preview v2 tem 18:00 de tela; a cena se estica até a voz.

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- WAV **mais de 15 % maior** que a estimativa (> 22:10): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente (por exemplo, o Three.js não renderiza). Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 83/83; pés da reflexão e da refração a 0 px; φ_r = 0,3 + 2·y·sen 60°; P a 15,0 e 18,0 cm); o aparelho Three.js (altura 2×, r₀ só no denominador, elevação 90°) além do enquadramento do item 2; caneta e ordem dos degraus; mini-cartão (6 âncoras, 2 slots); os 102 gatilhos; as três parcelas `y_i`, `y_r`, `y_t` do B2-4; B2-5 e B2-6 (aprovados); o CTA; paleta (impedância Z rosa-claro #FFB3D1); outras unidades (yt_0086…yt_0090); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0089` (cópia); informe a pasta em `entregas/` (`FÍSICA II - EP 17 - Reflexão, transmissão e ondas em 2D - 0089`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
