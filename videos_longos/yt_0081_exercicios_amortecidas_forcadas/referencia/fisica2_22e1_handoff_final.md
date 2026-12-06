# HANDOFF FINAL · yt_0081 · FÍSICA II · EP. 09 · Exercícios do módulo: oscilações amortecidas e forçadas
## correções de tela (alvos v3) + voz da narração v1.2 + sincronia + 1080p + master + legenda + entrega

> Para o **Claude Code** no repositório. O Kaio avaliou o preview v2 (desenho aprovado, "quase pronto", 11 microcorreções) e a narração passou pelo refino do Gemini (filtrado). Esta é a rodada **final, tudo de uma vez**: correções, preview de conferência dos lotes mexidos, voz, sincronia, 1080p, master, legenda e entrega.
> **Leia o `AGENTS.md` primeiro.** Onde este arquivo e o `AGENTS.md` divergirem, vale o `AGENTS.md`.
> **Precedência entre os pacotes do zip:** este handoff > `handoff_v2` (geometria por âncora, contas do §5 e portões 1–17 continuam valendo no que não mudou aqui). Alvos: **`quadros_alvo_v3/` > `quadros_alvo_v2/`** (use o mais novo que existir para a cena). Fala: **`fisica2_22e1_narracao_v1_2.md`** (substitui a v1.1 no que diz respeito à fala; tela, coluna, gatilhos e matemática continuam os da proposta v1.1 §(b)/§(c) e do handoff v2 §4/§5, exceto o que está no §2 abaixo).
> **Número:** `yt_0081` · **FÍSICA II · EP. 09** (provisório: se o Kaio mudar, troque só o nome da pasta e a ficha).
> **Duração:** ≈ **36:12** de fala (6.512 palavras a 3 p/s, 28 âncoras, **197 gatilhos**, os mesmos 197 do preview v2). Estimativa, não alvo (a v1.1 orçava 33:05; a v1.2 acrescenta conversa de professor, não tela). "Sempre completo": não corte âncora, não acelere a caneta, não tire degrau.
> Não faça commit, branch nem push, salvo se o Kaio pedir.

---

## 0. Estado inicial

1. `git status --short`; guarde a saída. Preserve tudo.
2. Reutilize `videos_longos/yt_0081_exercicios_amortecidas_forcadas/` (criada no preview v1/v2; o preview v2 está em `renders/v2/`). **Não apague `renders/v1` nem `renders/v2`.** O preview v2 que o Kaio avaliou é a base: **não refaça o que não mudou**. Se a unidade não existir, siga o §2 do `handoff_v2`.
3. Descompacte este zip **fora** do repositório, sem executar nada dele. Copie para `referencia/` só o que faltar.
4. Padrão Física II (`docs/padrao_video_longo.md`, `assets/fisica2/`): use o que existir; senão, o fundo de `referencia/padrao_fisica2/fundo_oficial/` dentro da unidade (como no v2). Não altere arquivos globais.

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação entre elas)

| Fase | O que | Saída |
|---|---|---|
| F1 | Correções de tela do §2 (alvos v3) | cenas corrigidas |
| F2 | Preview 960×540 / 15 fps **só dos lotes mexidos** + `montar` + `qa_emendas81.py` + QA do §3 (inclui o portão novo 18: as 23 curvas) | `qa/` e stills 1080p dos pontos alterados |
| F3 | Voz da narração v1.2 (§4): amostra de 3 trechos, depois a geração completa | WAV contínuo + marcas dos gatilhos |
| F4 | Sincronia: a tela segue a voz (§4.3) | tempos por gatilho |
| F5 | Render 1080p (CRF 14, automático pelo template) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final (§5) e `uv run python videos/entregar.py yt_0081` (se não aceitar `yt_` com o registro, relate e entregue manualmente seguindo `docs/entregas.md`) | pasta em `entregas/` |

Se F2 reprovar em algum portão, corrija **antes** de gastar voz. Se travar numa fase, pare nela e relate; não pule para a seguinte.

---

## 2. Correções de tela (F1)

Os **6 alvos novos** estão em `referencia/quadros_alvo_v3/` (01, 11, 16, 22, 23, 25; os outros 22 são os mesmos da v2, copiados para a mesma pasta para o conjunto ficar completo; `00_folha_contato_v3.jpg` marca os alterados). O gerador é `qa22e1_v3.py` (+ `base22e1.py` + `eqs22e1.json`; `python3 qa22e1_v3.py <saida> [chaves]`). **Posição, tamanho e cor valem o alvo**; fonte e traço são os do Manim. Dois desvios do preview v2 em relação ao alvo **não eram erro do alvo**: no **E7-2** o rótulo `z_eq` e no **E8-2** as setas saíram diferentes do alvo; em ambos **vale o alvo** (E8-2: sem setas, ver item 6).

### 2.1 As 11 correções (tabela de aceite; cada uma com a âncora, o que mudar e o aceite medível)

| # | Âncora (alvo) | O que mudar | Aceite |
|---|---|---|---|
| 1 | **E5-1** (11) | Painel com origem (−6, −1) e escala **0,5 u/m** (eixo até y = 1,0; pico 3,68 m em y ≈ 0,84). O rótulo `3,68 m EM 1 s` fica **à direita do ponto** (dx +0,3; dy +0,12), fora do piso. O eixo `x` não pode tocar piso nem mola. Bloco anda com **escala visual ×0,2** (0,74 u para 3,68 m) e o selo (GEO 13 px, em (−2,5; 3,25)) passa a `ESCALA ×0,2`. | rótulo e eixo a ≥ 12 px de piso, mola e hachura; selo igual ao alvo |
| 2 | **E5-1** (11), linhas 5 e 6 da coluna | Troque as duas linhas finais pelo texto abaixo (cores por símbolo: `x` laranja, `v₀` violeta, `γ` HEAT): linha 5 `x_máx = v₀ · (1/γ) · e⁻¹ = v₀/(γ e) = 3,68 m`; linha 6 `v₀ = 3,68 m · 1 s⁻¹ · e = 3,68 · 2,718 = 10,0 m/s`. A unidade fica escrita (alerta de física do refino). Conta inteira, caneta glifo a glifo. | as duas linhas cabem na coluna (≤ 7,6 u), altura do MathTex igual ao resto (±2 %) |
| 3 | **E11-1** (23) | Painel de tempo mostra F (azul), x (laranja) e v (violeta). **Quando entram as parcelas C cos ωt e S sen ωt (nos gatilhos que as nomeiam), F e v caem para 35 % de opacidade**; no painel de P, as parcelas só entram nos gatilhos que as nomeiam. `ω = 18 rad/s` (16 px) **centrado em (−4,65; −2,05)**, sob o triângulo dos ponteiros (nada solto à direita). | no máximo 3 curvas em cheio por painel; `ω = 18 rad/s` na posição do alvo ± 0,1 u |
| 4 | **E12-1** (25) | Barra de dB: retângulo x −7…−1, **y −2,2…−1,2** (1 u = 10 dB). **Preenchida só da esquerda até o cursor** (ciano a 35 %), crescendo com o tempo. Cursor (triângulo turquesa, ápice em y = −1,15) em x = −4,6 em t = 2,0 s, rótulo `t = 2,0 s`. Rótulos `0 dB` e `−60 dB` em y = −2,65; `−4,3` em y = −3,1 com **linha-guia pontilhada** até o ponto da barra (nada abaixo de y = −3,6). **O diapasão vibra em câmera lenta enquanto E(t) cai** (amplitude ∝ √E, a mesma lei do gráfico), selo `CÂMERA LENTA` mantido. | preenchimento termina exatamente no cursor; rótulos ≥ 12 px da borda da barra |
| 5 | **E12-2** (26) | **Um ponto só** sobre a curva (laranja, em 439 Hz); o ponto branco passa a ser o **cursor que percorre a curva** (não fica parado). `21,5 %` nasce **ao lado do diapasão da direita** (−0,75; 2,3) no E12-2.p2, não flutuando acima da coluna. `Q = 10` fica **onde está no alvo** (conferido: não toca a curva; a crítica do preview estava errada). | um ponto marcado; `21,5 %` a ≤ 0,5 u do diapasão |
| 6 | **E8-2** (18) | **Retirar as setas** `f` e `−kx` do palco; manter só a legenda das duas curvas (alvo vale). | nenhuma seta no E8-2 |
| 7 | **E7-2** (16) | `−k u` em (cx − 0,65; cy + 0,5) e `−b u̇` em (cx + 0,65; cy − 0,65), onde cx, cy = centro do cubo; `z_eq` **como no alvo** (lado esquerdo do recipiente, fora da coluna). | rótulos a ≥ 12 px da borda do cubo; `z_eq` a ≥ 12 px da coluna |
| 8 | **E10-2** (22) | Painel principal com 1,0 u abaixo do eixo (hneg 1,0). Mini-painéis com origens **(−6, −2), (−4, −2), (−2, −2)**, largura 1,6 u, altura 1,4 u acima, t até 1,45 s; **legendas `β → 0`, `β = ω₀`, `β → ∞` ACIMA de cada mini** (em y ≈ −0,3, centradas em ox + 0,9). O cursor branco **sem linha vertical**. | legenda de cada mini dentro do bloco do próprio mini; nada toca o cursor |
| 9 | **E9-2, E10-1, E12-2** | **A curva nasce no gatilho da linha que a descreve** e é traçada por um cursor (nunca pronta antes da conta). **E10-1:** F e x nascem **juntos**, com o movimento do bloco. **E9-2:** F(t) nasce no gatilho "força que a mão faz". **E12-2:** a curva A(f) nasce no gatilho da fórmula da ressonância. | portão 18 (abaixo): curva ausente no quadro anterior ao gatilho |
| 10 | **H1** (01) | Diapasões em **escala 1,1** (miolo cheio); selo `CÂMERA LENTA` **sob** o texto `COM UM CLIPE: 439 Hz` (centrado em (0; 0,45)); arcos de onda em (−2,75; −0,05) e (−4; 1,6) como no alvo. | selo a ≥ 12 px do texto; nada abaixo de y = −3,6 |
| 11 | **H2** (03) | Hoje a receita entra pronta e 7,7 s ficam parados (≈109–116,7 s do preview). Acender **cada pergunta no gatilho dela**: círculo ①–④ + frase + fórmula pela caneta, nunca a linha pronta. | nenhum trecho ≥ 6 s parado em H2 |

### 2.2 Verificações transversais novas (já nos portões do §3)
- Conferir **todas** as 23 curvas contra o instante do gatilho (o QA do v2 só cobria E4-2 e E12-1).
- 1080p nativo: texto ≥ 14 px, folga ≥ 0,1 u em todo rótulo.
- Do que **não** mexer: origens e centros em cruzamentos, escalas (1 u = 1 s, 2 u por Hz, 10 rad/s por u), bloco 1 × 1, bobina única, bancada padrão com amortecedor, cores por curva, coluna idêntica em altura, caneta no ritmo da fala, 197 gatilhos.

### 2.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os alvos são gerados em matplotlib e **fixam o quê, onde e de que cor**; o acabamento é seu. Fique à vontade para melhorar: o desenho dos objetos e ícones (diapasão, amortecedor, cubo, taça, mola), a espessura e a suavidade das curvas, a malha e o material do 3D da camada Three.js, o easing e a fluidez dos movimentos, e ajustes finos de posição de até **~0,3 u** para legibilidade. **Travado:** a física e os números; origens e centros na retícula; a coluna; a paleta; os gatilhos; a conta inteira na caneta; e **nenhum efeito novo** (brilho, partícula, sombra, pulso, rastro, câmera passeando). Relate no fim o que melhorou.

---

## 3. QA da conferência (F2)

1. **Portões 1–17 do `handoff_v2` §6** (retícula, gatilhos, caneta, conta inteira, dinâmica ±1 %, gráficos, movimento ≤ 20 % de tela parada, emendas, Three.js ≤ 2 px, selos, cores, tamanhos, alvos, nada riscado, curva depois da conta, caneta no ritmo ±25 %), agora com os alvos v3 onde existirem.
2. **Portão 18 (novo): as 23 curvas** — para cada âncora com curva (liste por âncora), o primeiro pixel da curva aparece **só depois** do tempo do gatilho da linha que a descreve; zero exceções. Entregue a tabela `curvas_gatilho.txt` (âncora, gatilho, t do gatilho, t do 1º pixel).
3. **Portão 19 (novo): 1080p** — textos ≥ 14 px, folga ≥ 0,1 u (12 px) em todo rótulo, medidos nos stills nativos dos pontos alterados.
4. **Q-VAZIO** ≤ 0,5 s; tela parada ≤ 20 % e nenhum trecho ≥ 8 s (fora título e CTA).
5. Preview 540p **só dos lotes que contêm** H1, H2, E5-1, E7-2, E8-2, E9-2, E10-1, E10-2, E11-1, E12-1, E12-2; os demais ficam como no v2. `qa_emendas81.py`: emenda ≤ 1 px, `SOBREPOSIÇÃO NA EMENDA` = 0.
6. Quadros do preview ao lado dos alvos v3 nas cenas alteradas, no relatório.

---

## 4. Voz (F3 e F4)

Use a skill `gerar-narracao` e o `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags de áudio `[ ]` em inglês, **só estas**: `[curious]`, `[thoughtful]`, `[thoughtful, emphatic]`, `[excited]`, `[happy]`, `[calm, satisfied]`, `[short pause]`. Se o ambiente não tiver a voz, relate e **pare na F2**; não substitua por outra voz.

### 4.1 Texto
Texto = **`fisica2_22e1_narracao_v1_2.md`** (todas as 28 âncoras). Gatilhos = trechos em **negrito**, literais e na mesma ordem (**197**, mesma contagem da v1.1). Em relação à v1.1 mudaram **3 gatilhos**, por causa da tela:
- **E5-1** (2): «o máximo é a velocidade inicial **vezes um sobre a taxa de amortecimento, dividido pelo número e**» (linha 5 do item 2 do §2.1) e «a velocidade inicial é **três vírgula sessenta e oito metros, vezes a taxa de um por segundo, vezes e**: dez metros por segundo» (linha 6).
- **E12-2** (1): «a largura **em frequência angular** vezes o tempo característico dá um, sempre», porque a tela mostra Δω · τ_E = 1 em rad/s (em hertz sai 1/2π ≈ 0,16, dito depois do gatilho, sem linha nova).
O resto foi o refino: 39 trocas de frase (conversa, exemplos, unidade, veredito), sem nova linha de coluna nem novo evento de palco. Lista em `referencia/fisica2_22e1_refino_v1_2_o_que_entrou.md`.

### 4.2 Pronúncia (regras do projeto)
Letras latinas como na tela; **θ = "téta"**; **φ = "phi"** (não "fi"); ω = "ômega"; λ = "lâmbda"; γ = "gama"; "decibéis". **Não pronunciar ξ** (aqui nem aparece). Nada de ler número por número: a tela mostra a álgebra inteira, a voz conversa (`docs/regra_narracao_tela_voz.md`).
Antes de gerar tudo, faça **uma amostra curta de 3 trechos**: (a) um com "gama / ômega zero" (E7-1 ou E11-1); (b) um com decimais "três vírgula sessenta e oito" e "dois vírgula quinze" (E5-1 e E7-2); (c) um com "quatrocentos e trinta e nove hertz" (H1 ou E12-2). Confira a pronúncia. Se algo sair estranho, relate com o trecho; não improvise grafia.

### 4.3 Sincronia (regras permanentes dos longos)
- **WAV contínuo:** a cena segue a voz; **nunca** silêncio inserido e **nunca** corte por âncora para encaixar a tela.
- **Tempo de cada gatilho = o instante em que a voz diz aquela frase** (use a marcação por palavra da geração ou, se a skill não a entregar, transcreva o WAV com timestamps por palavra e case com os gatilhos). A duração da escrita de cada linha acompanha a fala daquele gatilho (portão 17: ±25 %). A cadência real pode diferir de 3 p/s; **reporte a duração real e a diferença para 36:12**.
- Atraso de cada gatilho ≤ **0,2 s**. Se a voz ficar mais longa que a animação em algum trecho, **estenda a espera da tela**, não acelere a caneta. Se ficar mais curta, a caneta encolhe junto com a fala (nunca a linha pronta esperando).
- Em pausas longas de conversa, o aparato refaz o movimento físico em loop (mesma solução; já previsto no `handoff_v2` §0.4 item 7). Nada de efeito novo.

---

## 5. Render, master, legenda e entrega (F5–F7)

- **1080p** pelo template (CRF 14 automático, H.264, yuv420p); nada de configurar CRF. Master = render com a voz colada **sem recompressão** (`videos/montar_master.py` ou o fluxo dos longos anteriores). Confira `crf=14.0` no stream (comando do `AGENTS.md`).
- Longo: **legenda `.srt` separada**, sem legendado embutido. Gere do texto e da temporização reais da voz; sem emojis.
- QA final do fechamento: os portões do §3 sobre o render final, mais: nenhum quadro com tinta fora do enquadramento; nada abaixo de y = −3,6 u; sem índices/`show_indices`/debug; áudio sem clipping e sem silêncio > 1,2 s fora das pausas previstas; duração do master = duração da voz ± 0,1 s; `FLASH POR QUADRO` = 0.
- Entrega: `uv run python videos/entregar.py yt_0081`; informe o caminho em `entregas/`. Série/EP/assunto: `FÍSICA II · EP. 09`, "Exercícios do módulo: oscilações amortecidas e forçadas" (ficha). **Não** rode `limpar_rastro.py` nem apague nada: o Kaio aprova a versão antes.
- Capas: não gere (o Kaio faz no gerador de capas).

## 6. Restrições que continuam valendo
Sem efeito visual novo (rastro, brilho, sombra, partícula); 3D = camada Three.js ortográfica por quadro (nada de Blender, nada de câmera trabalhando); fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; conta inteira na tela; caneta glifo a glifo; sem numeração interna ("3.1" e afins) na tela, na fala e na ficha pública; sem rótulo de nível; sem citar livro, autor nem vídeo não publicado (só "no próximo vídeo", no S2, na forma já escrita); grade: 1 u = 120 px a 1080p (x_m = (x_px − 960)/120; y_m = (540 − y_px)/120).

## 7. Relatório (uma vez, no fim, em pt-BR)
Arquivos alterados; resultado de cada portão (1–19) com os números e a tabela `curvas_gatilho.txt`; quadros do preview ao lado dos alvos v3; amostra de voz e pronúncia; duração real da voz e do master (e a diferença para 36:12); `crf=` conferido; caminho da pasta em `entregas/`; custo por quadro da camada Three.js; o que foi melhorado na liberdade de acabamento; o que faltou ou não pôde ser verificado. Depois **pare**: sem nova fase, sem publicação.
