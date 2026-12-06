# HANDOFF v3 · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes · PREVIEW v3

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22t1_handoff_v3_completo.zip`.
> **Fase aberta: preview silencioso v3, 960×540 / 15 fps.** Rodada de **correção** sobre o preview v2 que já existe na unidade. Não faça voz, SRT, 1080p, master, entrega, commit, branch nem push. Exceção: stills nativos 1920×1080 só para o QA.
> **A narração v1.1 não muda** (100 gatilhos, ≈ 20:47).
> **Este handoff é um DELTA sobre o `fisica2_22t1_handoff_v2.md`** (no zip). Tudo o que a v2 mandou e a v2 já cumpriu continua valendo (grade §1, espiral ortográfica §3, correções por âncora §4, degraus de conta §5, instantes §6). Aqui entram: (1) o movimento, que a v2 não resolveu, (2) a legibilidade dos itens P2 da `fisica2_22t1_avaliacao_preview_v2.md`, (3) os portões novos.
> **Fonte de posição:** `quadros_alvo_v3/` (24 jpg + `00_folha_contato_v3.jpg` + `qa22t1.py`/`base22.py`). Os alvos v2 ficam **revogados** onde diferem.

---

## 0. O que a v2 resolveu e NÃO se mexe

Emendas sem sobreposição, gráficos com cursor, corrida do B4-3 correndo (12 s), H1 a 0,224× (RMS 1,4 px), retícula, espiral ortográfica com três líquidos, carro andando, motor puxando o suporte, degraus das contas, kerning. Não regrida nada disso.

## 1. A queixa que sobrou: tela parada (v2 = 73 %, meta ≤ 25 %)

Dois mecanismos novos, combinados com o Kaio (2026-12-02). **Nenhum é efeito novo**: um é a física repetindo, o outro é a caneta acompanhando a fala.

### 1.1 Caneta no ritmo da fala (regra nova, vale para todas as âncoras)

Hoje a caneta escreve a linha no tempo que a v2 achou conveniente e a tela fica parada até o próximo gatilho. Na v3 a caneta **ocupa o tempo da fala do gatilho**:

- Duração da fala do gatilho: `dur = palavras / 3,0` s (3 palavras por segundo, cadência medida do Kaio). Conte as palavras de cada gatilho em `fisica2_22t1_narracao_v1_1.md`.
- Tempo de escrita da linha: `t_pena = clamp(0,65 · dur, 0,8 s, 7,0 s)`. A caneta começa no início do gatilho.
- **Dentro da linha a velocidade acompanha o conteúdo:** trecho que a fala vai detalhar (termo novo, conversa) escreve mais devagar; trecho mecânico, mais rápido. Implemente com um `ritmo` por sublinha (lista de pesos, padrão uniforme) e `rate_func` suave. Pode acelerar e desacelerar dentro da mesma linha.
- Sobra de `dur − t_pena` é o tempo de **laço** (§1.2) ou, se não há laço, de tela parada curta (< 6 s).
- Cada `pena` deve ser parametrizada por `dur_fala` vindo de uma tabela única (`ritmo_gatilhos.json`: id do gatilho → palavras, dur, t_pena, pesos). **Na fase de voz** essa tabela é regenerada com a duração REAL do áudio ElevenLabs e o vídeo é refeito sem mexer na cena. Construa já pensando nisso.
- Duração total do preview ≈ narração (±3 %, ≈ 20:47). Cena nunca é cortada nem esticada à força.

### 1.2 Laço de física enquanto a fala continua

Quando a linha já terminou e a fala segue explicando o mesmo fenômeno, o **fenômeno se repete** (a física roda de novo). Regras:

- Repetir = soltar de novo a bancada (bloco volta ao ponto de partida em ≤ 0,5 s e roda) com o **cursor t** revarrendo o gráfico **que já está desenhado**. Não redesenhe a curva, não faça FadeIn dela; só o ponto/cursor e o bloco andam de novo. Ver tabela §1.3.
- Período do laço = duração física mostrada + 0,5 s de pausa. Mesma câmera lenta já usada na âncora.
- O laço **para** (congela no equilíbrio, cursor no fim) na emenda para a próxima âncora, e nunca corta no meio de um ciclo: termina o ciclo corrente se faltar ≤ 1,5 s, senão congela suave.
- Só o que é causa física repete. Nada de pulso, brilho, partícula, respingo.
- Gatilho em que algo NOVO ainda está sendo escrito: a física pode rodar junto (já fazia), sem repetir.

### 1.3 Tabela de laços por âncora

| Âncora | O que repete | Período |
|---|---|---|
| H1 | nada (a pergunta é o congelamento; mantém a regra v2) | — |
| B1-1 | bloco + setas v e F_b oscilando (mesmo b da água) | T_d ≈ 1,0 s ×0,5 |
| B1-2 | bloco da bancada à esquerda segue oscilando, setas F_b e F_mola ligadas | idem |
| B1-3 | solta de novo: E(t), barra K/U e bloco juntos | ≈ 6 s |
| B2-1 | cursor varre as três candidatas de x(t) em sequência (exponencial, cosseno, produto), cada uma sobre a bancada | 3 × 2 s |
| B2-2 | os três mini-gráficos (sub, crítico, super) são traçados **um após o outro** pelo cursor, repetindo o trio | ≈ 8 s |
| B3-1 | água solta de novo; cursor sobre a envoltória e a curva | ≈ 6 s |
| B3-2 | o ponto sobre o quarto de círculo vai e volta em γ (0 → ω₀ → 0), com o triângulo ω_d mudando | ≈ 5 s |
| B3-3 | as duas partidas (v₀ = 0 e v₀ = 40 cm/s) soltam em alternância na bancada, cursor nas duas curvas | ≈ 6 s |
| B3-4 | água solta de novo, marca de t = 1/γ passando | ≈ 8 s |
| B3-5 | picos sucessivos marcados com x₁, x₂ e a razão; repete a varredura dos picos | ≈ 5 s |
| B4-1 | mel solta de novo, cursor | ≈ 6 s |
| B4-2 | óleo solta de novo a 0,5× | ≈ 6 s |
| B4-3 | a corrida reinicia (as três bancadas e as três curvas, cursor 0 → 12 s); placar escrito 1 vez, só os triângulos reaparecem | 12 s + 1 s |
| B4-4 | o carro dá vários **passes** na lombada, na ordem da fala: **gasto (quica) → duro demais (arrasta) → no ponto (para)**; a cada passe só o mini-gráfico do regime vira o painel ativo | ≈ 5 s cada |
| B5-1 | giro de lado ↔ frente ↔ funil pela câmera ortográfica, parando seco em cada vista; a hélice da água gira ao longo de t | giro 4 s + parada |
| B5-2 | o cursor γ na barra varre **0 → 4 ω₀** e volta; as raízes andam (círculo, depois eixo real); marcas ÁGUA, ÓLEO, MEL passam | ≈ 10 s |
| S1 | o bloco do 3º gancho (água) oscila ao lado das fórmulas | T_d |
| S2 | o motor puxa o suporte da mola e o bloco entra em movimento forçado visível | ≈ 4 s |

### 1.4 Meta e medição
- Fração de tela parada ≤ 25 % (portão 13); nenhum trecho > 6 s sem pixel mudando, exceto o congelamento do H1 (portão 17).
- Mesmo método da v2: diff entre quadros a 240×135 cinza, limiar 0,02/255 (isto é, ruído de compressão não conta como movimento). `movimento_v3.txt` com a fração, a lista dos trechos > 6 s e o motivo de cada um.
- Congelamento só vale quando **é a mensagem** (H1; o último segundo antes de uma emenda).

## 2. Legibilidade e composição (lista P2 da avaliação v2, já resolvida nos alvos v3)

Siga `quadros_alvo_v3/`. Resumo do que mudou e que o vídeo deve refletir:

| # | Onde | Correção |
|---|---|---|
| 1 | Mini-cartão `ENSINO MÉDIO` | slot `x 4,0 · y 3,2 · 3,6 × 1,2 u`; 4 linhas com passo igual; ✓ em coluna própria a 0,22 u da borda direita; **texto nunca vaza da moldura** |
| 2 | Tracejada do equilíbrio | **atrás** do bloco e do pistão (B3-1, B4-1, B4-2, S2, A1): não atravessa o bloco |
| 3 | Números do eixo t | halo escuro (`#081A22`, contorno 4 px) para não serem cortados pela curva (B3-1, B3-3, B4-3) |
| 4 | Largura da bancada | **a mesma** em B1, B3 e B4 (parede a parede, igual aos alvos) |
| 5 | Three.js (aparatos) | **sem brilho metálico** nem reflexo; material fosco; **líquidos translúcidos chapados** nas cores ÁGUA #6EC6FF / ÓLEO #F2D16B / MEL #C97A2B (opacidade suficiente para os três se distinguirem) |
| 6 | B3-2 | marca `0,2 ω₀` em branco (a da ÁGUA fica na cor da água, não laranja) |
| 7 | B3-3 | 2ª curva **tracejada**, rótulos `v₀ = 0` e `v₀ = 40 cm/s` junto das pontas; bancada da água embaixo (`A MESMA BANCADA, SOLTA DE DOIS JEITOS`, legenda abaixo da bancada, não sobre a tracejada) |
| 8 | B4-1 | título do recorte `PRIMEIROS 0,1 s` com `s` em fonte matemática; rótulos `C₁`, `C₂` presentes |
| 9 | B4-2 | linha tracejada branca (equilíbrio) presente |
| 10 | B4-3 | rótulos das bancadas pequenas fora do trilho; lupa mostrando o óleo ainda **em curso** (não o final) |
| 11 | B4-4 | carro 1,5× maior; **corte da suspensão** num círculo com mola `k` (azul) e amortecedor `b` (vermelho), ligado por duas linhas finas à roda; estrada parando 0,5 u antes da coluna; os 3 mini-gráficos na ordem da fala: **GASTO · DURO DEMAIS · NO PONTO** |
| 12 | B5-1 | curva da água forte (não pálida); `v/ω₀` fora do anel; hélice fantasma t 0→3 s, alfa 0,12; guias não cruzam a espiral; marcas de tique nos eixos |
| 13 | B5-2 | ponto branco sem rótulo = o ponto ÁGUA ganha rótulo; eixos com setas; Re em vermelho (γ) e Im em violeta (ω_d) como nos alvos; `← MEL (rápida): −49 s⁻¹` na borda esquerda; marca do mel alinhada a −24 s⁻¹ ± 1 px |
| 14 | S1 | três equações em y = −1,75; −2,5; −3,25 (rótulos ≥ 0,25 u das equações) |
| 15 | A1, R1 | equilíbrio em cruzamento inteiro; ícones do R1 sem brilho |
| 16 | Linhas que começam com `=` | prender o `=` ao termo anterior (quebra de linha só antes de um termo, não de um `=`) |
| 17 | Metades vazias (B2-1, B2-2, B3-3, B3-4, B4-2) | ocupadas pelo laço do §1.3, não por elemento novo |

## 3. Resto da spec

Valem do HANDOFF v2: §1 (grade), §3 (P3D), §4 (por âncora), §5 (contas), §6 (instantes dos alvos). Exceção: B5-2 deixa de ter o ponto branco solto; B4-4 ganha o corte da suspensão (alvo 18) e a ordem dos passes do §1.3.

## 4. QA: 18 portões

Os 16 da v2 (`fisica2_22t1_handoff_v2.md` §7), com o 13 reformulado, mais:

| # | Portão | Critério |
|---|---|---|
| 13 | Tela parada | fração ≤ 25 %; trechos > 6 s listados (`movimento_v3.txt`) |
| **17** | **Trecho parado** | nenhum trecho > 6 s sem mudança de pixels, exceto o congelamento do H1; lista com o motivo de cada exceção |
| **18** | **Caneta × fala** | `ritmo_gatilhos.json` com os 100 gatilhos; para cada um, `t_pena` dentro de ±15 % de `0,65·dur` (ou do clamp); nenhuma linha termina antes de 0,35·dur nem depois de 0,95·dur; `pena_ritmo_v3.txt` |
| **19** | **Laços** | tabela do §1.3 cumprida e listada com os tempos (`lacos_v3.txt`); nenhum laço corta ciclo no meio; curva não é redesenhada no laço (prancha `lacos_v3.jpg`: 3 quadros por laço) |
| **20** | **Halo, brilho, largura** | `halo_v3.jpg` (números do eixo legíveis sobre a curva); nenhum brilho metálico nos 3D; largura da bancada igual em B1/B3/B4 |

(O portão 12 "Emendas", 14, 15 e 16 da v2 continuam; renumere como quiser, mas devolva os 20.)

## 5. O que entregar

| Saída | Caminho |
|---|---|
| Preview v3 inteiro, silencioso (960×540, 15 fps) | `renders/v3/yt_0078_preview_v3_540p15.mp4` |
| QA | `renders/v3/qa/` (os da v2 com sufixo `_v3` + `movimento_v3.txt`, `pena_ritmo_v3.txt`, `lacos_v3.txt`, `lacos_v3.jpg`, `halo_v3.jpg`, `ritmo_gatilhos.json`) |
| Comparações | `renders/v3/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos_v3.jpg` |
| Zip para o Kaio avaliar | `renders/v3/yt_0078_v3_revisao.zip`, com: preview, `ancoras.json`, **a pasta `qa/` inteira** (na v2 o zip veio sem `qa/` e sem `ancoras.json`: não repita), stills 1080p dos 24 alvos, a prancha e o relatório. **Fora** de `entregas/` |

Não apague `renders/v1/` nem `renders/v2/`. Ao fechar cada lote, anote na `ficha.md` (Estado) o lote, o tempo e o QA.

## 6. Relatório obrigatório (no fim, uma vez)

Segue o `AGENTS.md`: arquivos alterados; resultado de cada portão; caminhos do preview, da prancha e do zip; tempo de render por lote; limitações reais; `git status --short` do início e do fim. No lugar do "Teste do arsenal": cenas Three.js, resolução, custo por quadro, alinhamento (px) e o que faltou.

## 7. Liberdade de acabamento

Além dos alvos, você tem liberdade para deixar o resultado **bonito e profissional**: suavizar easings, acertar o fôlego entre uma ação e a próxima, equilibrar visualmente cada tela, alinhar milimetricamente, refinar espessuras, tamanhos e espaçamentos. **Travado:** física, retícula (origens em cruzamento inteiro), paleta e cores das grandezas, gatilhos, textos, ordem. **Proibido:** efeito novo (brilho, pulso, partícula, sombra, reflexo, respingo), elemento novo sem causa física, câmera passeando.

## 8. O que não fazer

- Voz, SRT, 1080p, master, entrega, commit, branch ou push.
- Edição global; mexer em outras unidades; apagar renders anteriores.
- Reescrever a fala ou mudar o número de gatilhos.
- Câmera em perspectiva; `ThreeDScene`; Blender.
- FadeIn de linha pronta; redesenhar curva em laço; esticar a cena para "caber" a fala (a cena segue a fala, não o contrário).
- Nome de ferramenta na tela; "sin" na tela; livro citado na tela.

## 9. Condição de parada

Pare quando o preview v3 inteiro estiver montado, os 20 portões tiverem resultado (passou, ou falhou com o motivo) e o zip de revisão estiver pronto, com `qa/` e `ancoras.json`. Entregue o relatório do §6. A voz entra só no HANDOFF FINAL, depois que o Kaio aprovar a v3.
