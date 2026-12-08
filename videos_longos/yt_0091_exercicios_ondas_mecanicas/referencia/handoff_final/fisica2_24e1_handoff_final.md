# HANDOFF FINAL · yt_0091 · FÍSICA II · EP. 19 · Exercícios do módulo: ondas mecânicas
## 8 microcorreções do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24e1_handoff_final_completo.zip`.
> **Estado:** preview v2 (`renders/v2/yt_0091_preview_v2_540p15.mp4`, 38:44,53, 13/13 portões, tela parada 4,3 %, 0 trechos ≥ 6 s) avaliado e **aprovado com 8 microcorreções** (§2). Física, conta inteira, caneta, emendas, retícula (origens inteiras), cores e movimento **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24e1_narracao_v3.md` (154 gatilhos, 7.487 palavras ≈ 41:36 a 3 palavras/s; **estimativa, não alvo**). A narração v2 não vale mais.
> **Fases, nesta ordem:** (A) correções com re-render só das âncoras afetadas, 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. Só pare nas paradas do §6. Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0091_*` (a pasta que já existe; não crie outra). **FÍSICA II · EP. 19** (número provisório: se a `ficha.md` trouxer outro, siga a ficha). Numeração interna ("2.4-E1") nunca na tela, na fala nem na legenda. Livros só na descrição.

## 0. Como trabalhar
1. `git status --short` (guarde no relatório); preserve tudo; altere só a unidade `yt_0091`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. **Precedência:** este handoff > narração v3 (fala e gatilhos) > `fisica2_24e1_handoff_v2.md` (base: física, contas, gatilhos, portões, §4.1) > alvos `quadros_alvo_v1/` (onde este handoff não corrige) > proposta v1.2 §(c) (matemática; `verificacao/saida.txt` 144/144).
3. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: desenho das contas e dos aparatos, setas, easing e fluidez, respiro de rótulos (até ~0,3 u sem sobreposição). **Travados:** física e números, origens e centros em cruzamentos inteiros da retícula (1 u = 120 px a 1080p), coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 18 px a 1080p (rótulos de eixo 16, legendas 14). **Proibido efeito novo** (brilho, partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
4. Folga mínima de 12 px, medida em pixel, entre rótulo, seta, linha e conta.
5. Provas: `referencia/preview_v2_erros/` traz os stills 1080p do preview v2 dos beats afetados (`still_NN_<cena>.jpg`). Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
v3 = v2 + trocas de uma 2ª rodada de refino externo filtrada pela física (lista e motivos em `referencia/fisica2_24e1_refino_filtro_v3.md`). 154 gatilhos, mesma ordem, mesmas âncoras. **8 gatilhos tiveram o texto ajustado** (a tela dispara igual; a tabela está em `fisica2_24e1_gatilhos_v3.md`): n.º 14 (frequência angular ômega e radianos por segundo), 56 e 58 (g nomeado; "a raiz de sete, menos um"), 71 (E6-2: "trocando os dois últimos fios, na ordem um, três, dois", porque a energia de 57 % só vale quando o fio de velocidade intermediária fica fora do meio), 87 ("pouco mais de sete centímetros"), 131 e 133 ("duas vezes o comprimento da corda"; "seis mil e trezentos"), 136 ("vinte e três acima da fundamental"). O que toca a tela:
- **E6-2:** a coluna continua `ORDEM 1, 3, 2: τ₁₃ · τ₃₂ = (4/3)(2/5) = 8/15` e a energia 57 %. Nada novo na tela.
- **E12-1:** a coluna continua `HARMÔNICOS ACIMA DO FUNDAMENTAL: 24 − 1 = 23`.
- Duração: +6,8 % sobre a v2. Conte o WAV e relate a razão voz/estimativa.

## 2. As 8 microcorreções (tempos do preview v2; aceite medível)
Todas são de leiaute/movimento; nenhuma mexe em física nem em gatilhos.

**Alta**
1. **E1-2 (A FUNÇÃO OBEDECE À EQUAÇÃO DE ONDA?):** `CURVATURA ∂²y/∂x²` (âmbar) está ~2,5 u abaixo da curva e `∂y/∂x` solto no canto superior direito, a ~2 u da tangente (`still_05_E1-2`). Leve `∂y/∂x` para a ponta da tangente (chamada de 0,4 u) e `CURVATURA` para junto da curva, a 0,3 u do ponto de inflexão (x = −7 + 1,5; y = 0). *Aceite:* distância rótulo × ponto ≤ 0,6 u; folga ≥ 12 px.
2. **E4-1/E4-2:** `3,3 N` e `529 N` estão em 14 px com setas de 0,2 u (`still_10_E4-1`, `still_11_E4-2`). Rótulos a 18 px e setas de 0,5 u. O pulso do E4-1 (um "S" de ~0,3 u) sobe para 0,5 u de amplitude ilustrativa; se ainda não existir, ponha o selo `AMPLITUDE AMPLIADA`. *Aceite:* texto ≥ 18 px; seta ≥ 0,5 u; o cronômetro continua indo de 0 a 0,0492 s a cada passagem.
3. **E10-3:** o palco está denso: 4 setas, 2 pictogramas de onda, colchete 9 : 1, gráfico I(r) e círculos (`still_24_E10-3`). As ondas encostam em x ≈ 0,25 (limite 0,4). Encolher as ondas 20 % e levá-las para x ≤ −0,3; um colchete `9 : 1` só. *Aceite:* nada além de x = 0,4; folga ≥ 12 px.
4. **H2 (cartão da receita, `still_03_H2`):** a linha das cinco fórmulas fica a ~24 px do passo 3 e com letra ~12 px (abaixo do mínimo de 14). O cartão tem ~60 px livres no fundo: fórmulas em 2 linhas de 16 px, com 0,3 u antes do passo 3. *Aceite:* letra ≥ 16 px; ≥ 12 px entre linhas; o cartão continua dentro do quadro.

**Média**
5. **Parados residuais (3–8 s; antes de qualquer outra coisa, ver o aceite):** A1 103–111 s (cada chip acende, em cor de realce, quando a fala o cita); E1-1 ≈ 180,5 s (a onda do y(x) já se move no 1º segundo; o ponto do cursor visível desde o começo); E11-2 ≈ 1910 s (a corda fixa–livre vibra desde o 1º segundo, amplitude ilustrativa). *Aceite:* nenhum trecho ≥ 3 s parado nessas âncoras (script a 2 quadros/s, limiar < 8 px alterados em 240×135).
6. **E10-2 (`still_23_E10-2`):** `ESQUEMA · ESCALA DE x AMPLIADA 7×` está longe do palco, a 0,3 u do DADOS; suba para 0,3 u abaixo da seta do eixo x. *Aceite:* distância ao eixo ≤ 0,5 u.

**Baixa**
7. **E8-1 (`still_18_E8-1`) e E13-1 (`still_30_E13-1`):** as tracejadas de P̄ e P̄/4 disputam ~40 px de altura com a curva de P: afine a tracejada P̄/4 para 1,2 px, curva P na cor de energia do padrão (e não branca), tracejadas atrás (z menor). Em E13-1, v, v_φ e v_g continuam com chamada de 0,4 u e cor própria; só confira a folga ≥ 12 px. *Aceite:* folga ≥ 12 px medida em pixel.
8. **Todas as âncoras:** rode de novo, no preview, o QA `FLASH POR QUADRO`, `Q-VAZIO`, folga ≥ 12 px e retícula nas âncoras 1–7 acima; as demais não precisam de novo render, só do QA já existente.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão (só da lista permitida: [curious], [thoughtful], [excited], [happy], [calm]), **uma tag por trecho**, nunca `[slowly]` nem tags combinadas. Ignore cabeçalhos (`#`, `##`) e o parágrafo introdutório. Um parágrafo por linha, na ordem do arquivo (117 parágrafos, ≈ 42.100 caracteres com tags).
2. **Sem teste prévio para o Kaio.** A voz está validada. Confira por transcrição, depois do WAV: "ômega", "lâmbda", "pi", "téta" (se houver), "phi", "quilohertz", "tsunami", "cravelha", "épsilon", "estaiadas". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere o trecho e relate.
3. **WAV contínuo:** a cena segue a voz, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta, cursores e pulsos acompanham; os instantes simulados seguem o relógio da cena); nunca acelere a fala.
4. **Chave do ElevenLabs:** use primeiro a credencial que já está configurada no seu ambiente. Se não houver cota, o Kaio forneceu uma chave própria no arquivo `chave_elevenlabs.env` deste zip (variável `ELEVENLABS_API_KEY`). Ela foi consultada em 2026-12-07: plano Creator, ativo, ≈ 104.700 caracteres restantes; a geração inteira precisa de ≈ 42.100 (cabe 2 vezes, com ~20 mil de reserva para trechos refeitos). Regras: nunca imprima a chave em log, relatório ou manifesto; não a grave em arquivo versionado; delete o `.env` copiado ao terminar e escreva no relatório só "usada: sim/não". Meça o consumo e informe quantos caracteres sobraram.
5. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Sem 3D: relate o custo por quadro do 1080p.
6. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), do texto sem tags, tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os portões 1–13 do handoff v2 (§6), mais:
- **14** gatilhos ≤ 0,2 s com a voz; 154/154.
- **15** duração do WAV = duração do vídeo (± 1 quadro); nenhum silêncio inserido; nenhum trecho parado ≥ 4 s (script).
- **16** cada uma das 8 microcorreções com antes (still de `preview_v2_erros/`) e depois, e a medida do aceite.
- **17** palco vazio: ocupação por faixa a cada 2 s; faixa y 290–490 (540p) vazia em ≤ 2 s seguidos, em qualquer âncora.
- Pranchas ±0,5 s nas 6 emendas entre lotes; `crf=14.0`.

## 5. Estimativa e referência de tempo
7.487 palavras ≈ 41:36 (3 palavras/s; cadência real do Kaio ≈ 3 p/s). O preview v2 tem 38:44 de tela; a cena se estica até a voz.

## 6. Paradas inevitáveis (só estas)
- Nenhuma das duas chaves do ElevenLabs (§3.4) tem cota.
- WAV **mais de 15 % maior** que a estimativa (> 47:50): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 144/144); caneta e ordem dos degraus; paleta; origens inteiras e coluna em x = 0,6; E3-1, E4-1 (exceto item 2), E5-2, E6-2, E7-1, E9-1, E10-1, E11-1/E11-3, E12-1/E12-2, E13-2, S1, S2 (aprovados); a fala (a v3 está fechada); outras unidades (yt_0086…yt_0090); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0091` (cópia); informe a pasta em `entregas/` (`FÍSICA II - EP 19 - Exercícios do módulo ondas mecânicas - 0091`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
