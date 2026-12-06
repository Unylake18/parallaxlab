# HANDOFF FINAL · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes
## correções de tela v4 + voz da narração v1.1 + sincronia real + 1080p + master + entrega

> Para o **Claude Code** no repositório. O Kaio viu o preview v3 e a tela está aprovada com o pacote de correções abaixo (6 de prioridade 1 e 8 de acabamento). A narração v1.1 já passou pelo refino do Gemini (filtrado) e não muda. Esta é a rodada **final, tudo de uma vez**: correções, preview de conferência, voz, sincronia, 1080p, master, legenda e entrega.
> **Leia o `AGENTS.md` primeiro.** Onde este arquivo e o `AGENTS.md` divergirem, vale o `AGENTS.md`.
> **Precedência no zip:** este handoff > `handoff_v3` > `handoff_v2`. Alvos: `quadros_alvo_v3` (os v2 ficam revogados onde diferem). Fala: **`fisica2_22t1_narracao_v1_1.md`** (100 gatilhos, 21 âncoras, ≈ 20:47 a 3 p/s; estimativa, não alvo). Tela, coluna e matemática: proposta v1.1 e os handoffs anteriores. Avaliações no zip: `fisica2_22t1_avaliacao_preview_v3.md` (esta rodada) e as anteriores.
> **Número:** `yt_0078` · **FÍSICA II · EP. 06** (provisório; se o Kaio mudar, troque só o nome da pasta e a ficha).
> "Sempre completo": não corte âncora, não tire degrau de conta, não acelere a escrita para caber.
> Não faça commit, branch nem push, salvo se o Kaio pedir.

---

## 0. Estado inicial

1. `git status --short`; guarde a saída. Preserve tudo (não apague `renders/v1`, `v2`, `v3`).
2. Reutilize `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/`, onde está o preview v3. A saída desta rodada vai em `renders/final/` (preview de conferência em `renders/v4/`).
3. Descompacte o zip **fora** do repositório, sem executar nada. Copie para `referencia/` só o que faltar. O preview v3 que o Kaio avaliou é a base: **não refaça o que não mudou**.
4. Padrão Física II, fundo "fio de luz" nº 43, caneta, coluna, mini-cartão e camada Three.js ortográfica: **os mesmos da v3**.

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação entre elas)

| Fase | O que | Saída |
|---|---|---|
| F1 | Correções de tela do §2 (P1 e P2) | cenas corrigidas |
| F2 | Preview 540p **só dos lotes mexidos** + `montar.py` + QA do §3 | `renders/v4/qa/` e stills 1080p dos pontos alterados |
| F3 | Voz da narração v1.1 (§4) | WAV contínuo + marcas dos 100 gatilhos |
| F4 | Sincronia real: a tela segue a voz (§4.3), `ritmo_gatilhos.json` regenerado com as durações **medidas** | tempos por gatilho |
| F5 | Render 1080p (CRF 14, automático pelo template) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final (§5) e entrega com `uv run python videos/entregar.py yt_0078` (se não aceitar `yt_`, relate e entregue seguindo `docs/entregas.md`) | pasta em `entregas/` |

Se F2 reprovar em algum portão, corrija **antes** de gastar voz. Se travar numa fase, pare nela e relate; não pule para a seguinte.

---

## 2. Correções de tela (F1)

### 2.1 P1: obrigatórias

| # | Onde | Problema | Correção |
|---|---|---|---|
| P1-1 | H1 (≈ 22,8–25,2 s) | A legenda nova `QUAL PARA PRIMEIRO?` é escrita por cima da antiga `SÓ MUDA O LÍQUIDO` enquanto esta ainda some (≈ 2 s de texto sobreposto) | FadeOut da antiga em 0,3 s; só depois a caneta começa a nova. **Regra geral:** vale para toda troca de legenda, rótulo ou linha dentro de uma âncora. Novo portão **Q-TROCA-TEXTO** (§3) |
| P1-2 | B4-3 | A linha-guia da lupa cruza `MEL` e `LUPA ×10`; `FAIXA ±1 mm` cai sobre o eixo t e é cortada pela curva azul; o triângulo do mel cobre o número `6` e o da água encosta no `12` | Legenda da lupa **abaixo** do círculo, longe do eixo; a guia sai pelo lado oposto aos rótulos; triângulos 0,3 u acima do eixo, nunca sobre os números; `MEL` e `ÁGUA` junto da ponta da própria curva com folga de 0,25 u |
| P1-3 | B4-1 | `SÓ ARREDONDA A LARGADA` é cortado pela linha-guia vertical do cursor (t ≈ 6 s) e fica sobre a cauda da curva | Mover para a área livre à direita do gráfico (sob o recorte `PRIMEIROS 0,1 s`), fora da trajetória do cursor |
| P1-4 | B4-4 | Carro pequeno (1,2×); as linhas do corte cruzam o teto; `k` e `b` encostam na borda do círculo; nos quadros amostrados a mola e o amortecedor do corte não reagem à lombada | Carro **1,5×** (ocupar x ≈ −7,5 a −2, estrada 0,5 u antes da coluna); linhas do corte saindo pelo lado, sem cruzar a carroceria; `k` e `b` 0,3 u **dentro** do círculo; mola comprimindo e êmbolo andando quando a roda sobe na lombada (mesmo movimento do carro); ordem dos passes: gasto → duro demais → no ponto |
| P1-5 | B5-1, funil | Ponto cinza solto com um arco (≈ (950, 287) a 1080p) sem função; a hélice azul corta o `v/ω₀`; os ticks viraram `+` minúsculos | Remover o ponto; `v/ω₀` na ponta do eixo, fora da hélice; ticks com ≥ 8 px |
| P1-6 | S2 | A avaliação sugeriu tirar o cartão `PRÓXIMO VÍDEO: OSCILADOR FORÇADO`. **Retirado:** a narração v1.1 diz "No próximo vídeo, o oscilador forçado" (padrão dos longos anteriores) e o cartão fica **coerente com a fala** | **Mantenha o cartão** como está. Nada a mudar aqui |

### 2.2 P2: acabamento

1. **Metade da tela vazia no início das âncoras** (B2-1, B2-2, B3-2, B3-4, B4-1, B4-2): ampliar o gráfico ≈ 1,4× nesses casos (origens em cruzamento inteiro; o laço continua) ou entrar já com a bancada maior; sem elemento novo.
2. **B3-2:** o rótulo `0,2 ω₀` é cortado pela vertical de ω_d e pelo ponto; quarto de círculo 1,3×; rótulo 0,3 u acima do arco.
3. **B3-1 e B3-3:** as tracejadas da envoltória e a 2ª curva ainda atravessam os números `4`, `5`, `1,5`, `2,5` do eixo; subir os números para 0,3 u abaixo do eixo (halo mantido).
4. **B1-1:** `v` e `F_b` com comprimento mínimo de 0,25 u e rótulo fixo; a bancada, com o terço superior vazio até o zoom do pistão: use o mesmo tratamento do item 1.
5. **B5-2:** `ÓLEO` encosta no arco (folga 0,2 u); rotular `MEL` desde o começo da varredura (o ponto da borda esquerda deve ter o rótulo `← MEL` sempre que aparecer).
6. **S1:** bloco da água oscilando ao lado das fórmulas (era a tabela de laços da v3 e ficou pendente). Sem elemento novo além do bloco.
7. **Caneta:** o contorno do glifo seguinte não pode ser traçado por cima do glifo anterior ainda sendo preenchido (ex.: "SEMPR" + "E" no B1-1 lê como "SEMPRF"). Subir o `lag_ratio` / iniciar o contorno só depois do preenchimento anterior, **mantendo o tempo total da linha** (o ritmo da fala).
8. **Mola 3D** com realce brilhante nas bancadas pequenas: tirar o realce, material fosco como o resto (portão "sem brilho metálico" da v3).

### 2.3 Pendências declaradas no relatório da v3 (feche)
`lacos_v3.jpg` (gere `lacos_v4.jpg`); `qa78.py` integrado (rode); PB5 com 37 % parado: a hélice gira ao longo de t no final do B5-1, nenhum trecho > 6 s.

### 2.4 Liberdade de acabamento
Os alvos fixam o quê, onde e de que cor; o acabamento é livre. Dentro destes limites, deixe o resultado **bonito e profissional**: easing e fluidez, fôlego entre uma ação e a próxima, equilíbrio de cada tela, espessuras, espaçamentos, desenho dos objetos e ícones, ajustes de até ~0,3 u. **Travados:** física e números, origens na retícula, coluna, paleta e cores das grandezas, gatilhos, textos, ordem, conta inteira na caneta. **Proibido:** brilho, pulso, partícula, sombra, reflexo, respingo, câmera passeando, elemento novo sem causa física. Diga no relatório o que melhorou.

---

## 3. QA da conferência (F2)

1. Os 20 portões do `handoff_v3` (tela parada ≤ 25 %; nenhum trecho > 6 s exceto o congelamento do H1; caneta × fala; laços; halo; largura da bancada; kerning etc.).
2. **Q-TROCA-TEXTO (novo):** em nenhuma troca de legenda/rótulo/linha existe um quadro com o texto antigo e o novo ao mesmo tempo. Prancha `troca_texto_v4.jpg`: 3 quadros por troca, em **todas** as âncoras (o QA da v3 deu 0 e deixou passar o caso do H1).
3. **Q-SOBRE:** nenhum texto cortado por curva, seta, guia ou outro texto; liste os casos entre 12 e 24 px. Confira especialmente B4-3, B4-1, B3-2, B5-1 e B5-2.
4. **Q-VAZIO** ≤ 0,5 s (na v3 o maior foi 0,93 s no CTA; reduza).
5. Preview 540p dos lotes mexidos; os demais ficam como na v3. Emenda ≤ 1 px.
6. Quadros do preview ao lado dos alvos v3 nas cenas alteradas, no relatório.

---

## 4. Voz (F3 e F4)

Use a skill `gerar-narracao` e o `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags `[ ]` em inglês. Se o ambiente não tiver a voz, relate e **pare na F2**; não substitua por outra voz.

### 4.1 Texto
Texto = **`fisica2_22t1_narracao_v1_1.md`** (21 âncoras). Gatilhos = trechos em **negrito**, literais, na ordem (100). Não reescreva a fala.

### 4.2 Pronúncia
Letras latinas como na tela; **θ = "téta"**; **φ = "phi"**; ω = "ômega"; λ = "lâmbda"; γ = "gama"; "decibéis". **Não pronunciar ξ** (aqui não aparece). Nada de ler número por número: a tela mostra a álgebra inteira e a voz conversa. Antes de gerar tudo, faça **uma amostra curta** de 3 trechos (um com "ômega/gama", um com decimais "seis vírgula trinta e dois" e um com "ômega zero ao quadrado") e confira. Se algo sair estranho, relate com o trecho; não improvise grafia.

### 4.3 Sincronia
- **WAV contínuo:** a cena segue a voz; **nunca** silêncio inserido e **nunca** corte por âncora.
- Atraso de cada gatilho ≤ **0,2 s**. Se a voz ficar mais longa que a animação, **estenda a espera da tela** (laço de física), não acelere a caneta.
- **Regenere `ritmo_gatilhos.json` com as durações reais do áudio** (o da v3 foi estimado a 3 p/s). Regra da caneta e dos laços (handoff v3 §1): `t_pena = clamp(0,65 · dur, 0,8 s, 7,0 s)`, a caneta começa no início do gatilho; sobra vira laço; laço termina o ciclo se faltar ≤ 1,5 s, senão congela suave.
- Reporte a duração real da voz e a diferença para ≈ 20:47 (3 p/s).

---

## 5. Render, master, legenda e entrega (F5–F7)

- **1080p** pelo template (CRF 14 automático, H.264, yuv420p); nada de configurar CRF. Master = render com a voz colada **sem recompressão** (`videos/montar_master.py` ou o fluxo dos longos anteriores). Confira `crf=14.0` no stream (comando do `AGENTS.md`).
- Longo: **legenda `.srt` separada**, sem legendado embutido; gere do texto e da temporização reais da voz; sem emojis.
- QA final: os portões do §3 sobre o render final, mais: nenhum quadro com tinta fora do enquadramento; nada abaixo de y = −3,6 u; sem debug/índices; áudio sem clipping e sem silêncio > 1,2 s fora das pausas previstas; duração do master = duração da voz ± 0,1 s.
- Entrega: `uv run python videos/entregar.py yt_0078`; informe o caminho em `entregas/`. Série/EP/assunto: `FÍSICA II · EP. 06`, "Oscilações amortecidas: os três regimes" (ficha). **Não** rode `limpar_rastro.py` nem apague nada: o Kaio aprova a versão antes.
- Capas: não gere (o Kaio faz no gerador de capas).

## 6. Restrições que continuam valendo
Sem efeito visual novo; 3D = camada Three.js **ortográfica** (nada de Blender, nada de `ThreeDScene`); fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; origens em cruzamento inteiro; conta inteira na tela; caneta glifo a glifo, nada de FadeIn de linha pronta; sem rótulo de nível, sem livro, autor ou vídeo anterior citados (só "no próximo vídeo" no S2); sem Q, ressonância ou força externa na tela antes do S2.

## 7. Relatório (uma vez, no fim, em pt-BR)
Arquivos alterados; resultado de cada portão com os números (incluindo Q-TROCA-TEXTO); quadros do preview ao lado dos alvos v3; amostra de voz e pronúncia; duração real da voz e do master; `crf=` conferido; caminho da pasta em `entregas/`; custo por quadro da camada Three.js; o que melhorou no acabamento; o que faltou ou não pôde ser verificado. Inclua o `git status --short` do início e do fim. Depois **pare**: sem nova fase, sem publicação.
