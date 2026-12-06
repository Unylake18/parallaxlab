# HANDOFF v2 · yt_0090 · FÍSICA II · EP. 18 · Dispersão e velocidade de grupo · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24t5_handoff_v2_completo.zip`.
> **v2 substitui a v1 inteira** (refino externo filtrado: motor do ziguezague corrigido, trem sempre na tela, painéis na retícula, alvos e fala alinhados; lista no §10). Se a v1 já começou na unidade, continue dali aplicando o §10; nada da v1 que contradiga a v2 vale.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração v2 (`referencia/fisica2_24t5_narracao_v2.md`, igual à fala da proposta v2 §(b)) marca gatilhos e tempos estimados. A voz só vem no HANDOFF FINAL, depois do preview aprovado e da narração refinada. Exceção: stills nativos 1920×1080 só para o QA (§6).
> **Números:** `yt_0090` · **FÍSICA II · EP. 18** (provisórios; irmãos: EP. 14 = yt_0086, EP. 15 = yt_0087, EP. 16 = yt_0088, EP. 17 = yt_0089, EP. 19 = yt_0091). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **18:01** de fala (3.243 palavras a 3 palavras/s, 79 gatilhos). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **nenhum.** Tudo Manim 2D. A "cascata de fotos" do B2-2 é 2D oblíquo, como no EP. 15 v3.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0090_*`:
   - se não existe, crie `videos_longos/yt_0090_dispersao_velocidade_grupo/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0090_dispersao_velocidade_grupo/referencia/` só o que faltar. Copie `referencia/cadeia_modos.py` (**v2**) para a raiz da unidade (é o motor do movimento; §3). Se uma cópia v1 já estiver lá, substitua: a v1 parte o ziguezague em dois.
4. **Padrão da Física II no repositório:** use `assets/fisica2/` e a seção "Série Física II · Oscilações e Ondas" de `docs/padrao_video_longo.md` (`aplicar_fundo_fisica2`). Só se tiverem sumido, use `referencia/padrao_fisica2/fundo_oficial/` dentro da unidade e anote. Nunca crie nada global.
5. **Kit da série:** parta da unidade mais recente da Física II com preview aprovado ou quase pronto, nesta ordem de preferência: **yt_0087** (EP. 15), **yt_0086** (EP. 14), **yt_0084** (EP. 12). Reaproveite caneta, coluna em x = 0,6, cartão/mini-cartão `ENSINO MÉDIO`, painéis com cursor e `papel(ax, area)` só no painel, a corda de contas vista de cima, a mão, montagem e QA (`qa_emendas`, `qa_montagem`, `tela_parada`). **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa").
2. `referencia/fisica2_24t5_dispersao_velocidade_grupo_proposta_v2.md` §(b): âncoras, **Tela**, **Coluna**, **Palco** e fala.
3. `referencia/fisica2_24t5_gatilhos_v2.md` (+ `fonte/gatilhos_v2.json`): **tabela canônica negrito → gatilho** (79 linhas, com o instante estimado). Um negrito dispara uma linha da coluna `X.n` ou um evento de palco `X.pN`.
4. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. 20 jpg 1920×1080, `00_folha_contato_v2.jpg` e o gerador `qa26.py` + `base26.py` (+ `folha.py`) (matplotlib em unidades do Manim; a corda já sai do mesmo motor `pacote()` = `cadeia_modos.py`). Se proposta e `qa26.py` divergirem numa posição, **vale o `qa26.py`** (§4.1). Exceção: **cor de radical e de número**. O matplotlib não colore por token dentro de tudo; no Manim, cada símbolo tem a cor da grandeza (F_T azul, m e μ rosa, a GEO, k e λ lima, g verde) e todo número e operador é branco, inclusive dentro de raiz. Não copie blocos monocromáticos de nenhum alvo.
5. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_24t5.py` → `saida.txt` (sympy + numpy + `cadeia_modos.py`, **74/74**).
6. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: fundo, paleta, cabeçalho, voz.
7. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| Movimento da corda e da água | `cadeia_modos.py` (exato, pelos modos) |
| O que se fala, a ordem e o momento | narração v2 + tabela de gatilhos v2 |
| Aparência e posição | alvos v2 (cores por token: §0.1 item 4) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0090_dispersao_velocidade_grupo/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB1`** (B1-1 a B1-4): calibra fundo, caneta, coluna em x = 0,6, a **cadeia** no palco estreito (fio em segmentos retos, contas com borda rosa), a lupa, o painel ω × k com cursor, o mini-cartão. Alvos 05–08.
   2. **`PB2`** (B2-1 a B2-3): três andares, soma e envoltória, cascata de fotos, secante × tangente. Alvos 09–11.
   3. **`PB3`** (B3-1 a B3-3): triângulo de 45°, trem no palco largo com os dois marcadores e a régua do grupo, ziguezague parado, evanescente. Alvos 12–14.
   4. **`PB4`** (B4-1, B4-2) e **`PB5`** (B5-1, B5-2): barras de energia, palco extra-largo do espalhamento, lago em corte, pedra vista de cima. Alvos 15–18.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2). Alvos 01–04, 19 e 20.
   6. Por último: `montar.py`, `qa_emendas90.py`, `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real:** não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso de luz, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva pelo motor exato:** sempre que a cadeia estiver na tela, ela anda por `cadeia_modos.py` v2 em 1× (sem acelerar nem desacelerar).
   - **Trem sempre na tela (v2):** a fala dura 40–62 s nas cenas de trem, e um trem atravessa os 6 m em ~10 s. Por isso, em **H1 (de H.2 ao fim), B3-2, B4-1, B5-1 e B5-2 (lago)** a mão manda trens iguais em fila: `Fila(lam, sig, x0, D)` (superposição exata; D = 6,5 m na cadeia ⇒ um trem a cada 9,2 s; água: `Fila(1.0, 1.2, −1.0, D=9.0, rel="agua", dx=0.02, L=200, x_min=−150)` ⇒ um a cada ~14 s, testado: sempre 1 trem no lago de 8 m), sempre 1 ou 2 trens no palco, nunca misturados; cada trem tem os seus dois pontos (ciano = `centro_grupo` do próprio trem; âmbar = `SeguidorCrista` que nasce na traseira de cada trem). **B4-2:** ciclo de 10 s (8,0 s de física, 1,5 s parado com a chave `MAIS LARGO E MAIS BAIXO`, 0,5 s de reinício limpo na linha `SAÍDA`) durante a fala. **Pedra do B5-2:** loop contínuo de 6 s até o fim da âncora. Os trens "mandados pela mão" são pacotes que entram pela esquerda; a mão desenhada segue o y da conta 0 (x = 0 m). **Nada de spline, de forma que desliza rígida ou de "senoide multiplicada por uma gaussiana que anda":** na cadeia o trem se deforma, as cristas atravessam a envoltória e o trem alarga; isso tem que sair da física, não de animação.
   - **Marcadores:** ponto **ciano** = `centro_grupo()` (máximo calculado da envoltória, não x₀ + v_g t); ponto **âmbar** = `SeguidorCrista` (uma crista, quadro a quadro; apaga com anel âmbar fino que se desfaz em 0,4 s quando a crista cai abaixo de 18 % do máximo). Crista nova na traseira ganha um ponto âmbar novo só onde a âncora pede (H.p1, B3-2.3, B5-2). **No ziguezague (B3-3) não há ponto âmbar:** ali a onda é parada (y_j = A(−1)^j cos ωt), nenhuma crista anda.
   - **Gráfico nasce com o cursor:** o arco ω(k) do B1-3.1 é traçado pelo cursor k; a reta da corda lisa nasce da origem; as retas âmbar (secante) e ciano (tangente) nascem do ponto. Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (cadeia do palco estreito ao longo do B1, moldura `ω = 2ω₀ sen(ka/2)` no slot de cima do B1-3 ao B1-4, painel ω × k do B1-3 ao B1-4 e do B2-3 ao B3-1, mini-cartão do R1 ao B1-4) fica parado no mesmo lugar e não pisca. O par `v_φ`/`v_g` emoldurado no slot de cima existe **só no B3-1** (do B3-2 ao B4-2 o palco é largo e ocupa o topo).
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens dos painéis em cruzamentos inteiros (1 u = 120 px); nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos 16 px; mini-cartão e legendas ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** contas (brancas com borda rosa, levemente maiores no palco estreito; na corda lisa, marcadores pequenos de borda GEO), fio fino em segmentos retos, a mão (traço simples), a lupa do B1-1 (círculo fino, conteúdo recortado), o lago em corte (superfície laranja, água azul-petróleo translúcida), a pedra vista de cima (anéis finos).
- **Gráficos:** espessura e suavidade das curvas, eixos, marcas, os triangulinhos de inclinação na secante e na tangente, a cascata de fotos (espessura, contas pequenas, linhas âmbar e ciano bem legíveis).
- **Barras de energia (B4-1):** largura, cantos, o contorno liso ciano por cima; as duas cores K/U bem separadas.
- **Animação:** easing dos cursores, o nascer e o apagar dos pontos (anel âmbar que se desfaz), a régua que passa a andar com o grupo, a lupa que abre e fecha, o fio que afina e as contas que engordam (B1-1.p1).
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos para respirar, sem sobreposição.

O que **não** muda: física e números (§3), posições do §4.1, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta e a lista do §8. Registre no relatório o que você melhorou.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 17 min, 960×540, 15 fps) | `renders/v1/yt_0090_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 20 alvos v2 (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0090_dispersao_velocidade_grupo/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  cadeia_modos.py          (motor exato v2: cadeia, corda lisa, água; Fila; marcadores; energia; evanescente; duas ondas)
  k90.py                   (kit: cadeia vista de cima com fio em segmentos retos; mão; lupa; painel ω × k com cursor;
                            cascata de fotos; barras de energia; lago em corte; caneta, coluna, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1…PB5, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa90.py · qa_emendas90.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 18**
# DISPERSÃO E VELOCIDADE DE GRUPO
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T5 (teoria, complemento)
referencia: Moysés vol. 2 §5.5(c) (p. 111–112) e Problema 5 do cap. 5; §4.6 (p. 92–94); Sears vol. 2 §15.2–15.3; Feynman vol. 1 §48-4 e §51-4 (consulta)
3d_threejs: nenhuma (cascata de fotos 2D no B2-2)
solido_3d: nenhum do arsenal Blender (tudo 2D)
valores: cadeia F_T = 2,0 N, a = 0,10 m, m = 0,20 kg (μ = 2,0 kg/m), ω₀ = 10 rad/s, v = 1,0 m/s, teto 20 rad/s (3,18 Hz), λ_mín = 0,20 m; onda-vitrine λ = 0,40 m: ω = 14,1 rad/s, v_φ = 0,90 m/s, v_g = 0,71 m/s; duas ondas 0,38/0,42 m; água λ = 1,0 m: v_φ = 1,25, v_g = 0,62 m/s; vista de cima, mesa lisa
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

- **Cadeia (bancada da série):** deitada numa mesa lisa, **vista de cima**; fio leve com F_T = 2,0 N; contas de m = 0,20 kg a cada a = 0,10 m (μ = 2,0 kg/m). ω₀ = √(F_T/(m a)) = 10 rad/s; relação de dispersão **ω(k) = 2ω₀ sen(ka/2) = 20 sen(0,05 k)** (k em rad/m); v = ω₀a = 1,0 m/s; v_φ = ω/k; **v_g = v cos(ka/2)**. Teto 20 rad/s em k = π/a = 31,4 rad/m (λ = 0,20 m). Corda "longa": nada reflete (domínio periódico de 60 m no motor, 120 m na `Fila`; só 6 m na tela). **v2:** ω(k) ≥ 0 sem sign(k) (contínua e de derivada nula em ±π/a); para os trens que andam nada muda, e o ziguezague fica parado.
- **Corda lisa (A1, R1, B4-2 de baixo):** ω = v k, tudo anda a 1,0 m/s sem deformar. Desenho: fio contínuo, contas pequenas só como marcadores (raio 0,05 u, borda GEO fina).
- **Motor:** `cadeia_modos.Pacote(lam, sig, x0, rel, dx, L, amp)`: `.em(t)` devolve `xs, y, env, ydot` (metros). Na cadeia, uma amostra por conta (dx = a). Autoteste (`python cadeia_modos.py`): v_g medido 0,706 m/s, v_φ 0,897 m/s, água 0,628 m/s, evanescente 0,246 por conta, **ziguezague com deriva 0,0000 m em 6 s, contas soltas do repouso, fila com 1 a 2 trens no palco**.
- **Trens de cada âncora** (amplitude real 5,0 cm salvo indicação; x₀ em metros, conta 0 da tela em x = 0):

| Âncora | Trem | λ (m) | σ (m) | x₀ (m) em t = 0 da âncora | Relação |
|---|---|---|---|---|---|
| H1 (H.1) | longo | 2,0 | 1,5 | −4,5 (entra pela esquerda) | cadeia |
| H1 (H.2 → fim) | curto em fila (`Fila`, D = 6,5 m) | 0,40 | 0,50 | −1,5 | cadeia |
| A1 retomada | duas senoides infinitas, andares y = 2,2 e 0,6 | 2,0 e 0,50 | — | crista comum em x = v t + 1,3 − 1,3 (as duas cristas marcadas coincidem) | lisa |
| B1-2, B1-3, B3-1 | senoide infinita na cadeia | 0,40 (B1-3.3: 0,20; B1-3.4: 2,0) | — | — | cadeia: y_j = A cos(k x_j − ω t) |
| B1-4 | senoide infinita, troca de λ a cada gatilho (2,0 → 0,40 → **0,25**) | — | — | — | cadeia, com senoide-guia contínua GEO a 35 % e a linha tracejada branca da corda lisa (1,0 m/s) partindo da crista marcada |
| B2-1, B2-2 | `duas_ondas()` 0,38 + 0,42 m, 2,5 cm cada, em fase em x = 1,5 m (B2-1, congelado em t = 0) e x = 0,9 m (B2-2, andando) | — | — | — | cadeia |
| B3-2 | curto em fila | 0,40 | 0,50 | −1,5 | cadeia |
| B3-3 (1–2) | ziguezague solto do repouso | 0,20 | 0,60 | 3,0 (já no meio da tela) | cadeia v2: onda parada, contas vizinhas em oposição; ponto ciano parado (deriva 0,0 mm); envoltória só alarga (0,42 → 0,55 m em 6 s); sem ponto âmbar |
| B3-3 (3) | `evanescente(t, f=4,0)` | — | — | mão em x = 0, rampa de 1,5 s | perfil estacionário, 0,25 por conta, sinal trocado |
| B4-1 | curto em fila | 0,40 | 0,50 | −0,5 | cadeia + barras (`energia_por_conta`) + contorno (`energia_media`) |
| B4-2 | estreito, palco extra-largo 12 m, amplitude real **5,0 cm desenhada 8×** | 0,40 | 0,25 | 1,0 nos dois andares | cima cadeia, baixo lisa (dx = 0,02 m); ciclos de 10 s; em 8,0 s a largura do de cima cresce **4,6×**, a do de baixo 1,00× |
| B5-1, B5-2 | ondas do lago em fila (D = 9 m), dx = 0,02 m, amplitude 6 cm desenhada 6× | 1,0 | 1,2 | −1,0 | água: ω = √(g k) |
| S1, S2 | curto | 0,40 | 0,40–0,50 | −0,5 | cadeia |

- **Escalas de desenho** (legenda GEO 14 px sempre que a corda estiver na tela):
  - **Palco estreito** (A1, R1, B1, B2): corda de 3,0 m de x = −7,0 a −0,6 u (1 u = 0,469 m), eixo y = 1,5; deslocamento ampliado 4× (5 cm = 0,43 u); 31 contas, raio 0,09 u.
  - **Palco largo** (H1, B3-2, B3-3, B4-1, S2): 6,0 m de x = −7,0 a +7,0 u (1 u = 0,429 m), eixo y = 0,6 (B3-3: cadeia em y = 1,6 e evanescente em y = −0,9); ampliado 4× (5 cm = 0,47 u); 61 contas, raio 0,07 u.
  - **Palco extra-largo** (B4-2): 12,0 m de x = −7,0 a +7,0 u (1 u = 0,857 m), andares y = 1,7 (cadeia) e −0,7 (lisa); 121 contas, raio 0,045 u; amplitude real 5,0 cm desenhada 8× (`AMPLIADO 8×` na legenda); corda lisa com fio contínuo e marcadores de raio 0,03 u, borda GEO.
  - **Lago** (B5): 8,0 m de x = −7,0 a −0,6 u, nível y = 1,0; deslocamento ×6.
  - **Painel ω × k (v2, origens em cruzamentos inteiros):** origem **(−7,0; −3,0)**, k até 31,4 rad/m em 6,0 u, ω até 20 rad/s em 2,3 u (topo do arco em y ≈ −0,88), marcas `15,7` e `31,4` abaixo do eixo em y ≈ −3,42 (acima da zona livre) e `20` no eixo ω; `papel(ax, area)` só dentro do painel (12 × 5 células), em #1A4A58. B2-3: 1,25× com origem **(−7,0; −3,0)** e eixo k em **6,5 u** (termina em x = −0,5, sem invadir a coluna). B3-3: 0,48× com origem **(4,0; −3,0)** (termina em x = 6,88). S1: 0,75× com origem **(−7,0; −3,0)**.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §(b). Pontos que mudam a implementação:

- **H1:** palco largo; H.1 o trem longo entra pela esquerda (x₀ = −4,5 m) e atravessa; pontos âmbar e ciano andam juntos; o trem sai pela direita (ou some com FadeOut quando o centro passar de 6,5 m). H.2 o trem curto entra (x₀ = −1,5 m), o primeiro de uma `Fila`: a 1ª passagem casa com H.2 → H.3 → H.p1, e trens iguais continuam passando em 1× enquanto H.4 fica no topo. **H.3** quando o centro do grupo passar de x = 2,5 m: o âmbar já está à frente; a crista dele morre na frente (anel). **H.p1** crista nova na traseira ganha um ponto âmbar (a 2º). **H.4** a pergunta nasce em y = −2,4 e sobe para (0; 3,05), onde fica até o fim do H1. Coluna centrada em (0; −2,4), uma linha por vez.
- **A1:** título padrão do template (logo, `BEM-VINDOS…`, `FÍSICA II · EP. 18` turquesa, título, `NESTE VÍDEO…`). Retomada no palco estreito com a corda **lisa**: duas senoides (λ = 2,0 m em y = 2,2 e λ = 0,50 m em y = 0,6) andando a 1,0 m/s, ponto âmbar numa crista de cada uma, as duas cristas marcadas sempre no mesmo x, com uma linha vertical tracejada branca que anda com elas (alvo 03).
- **R1:** cartão `ENSINO MÉDIO` grande centrado em (3,5; 0,5), duas linhas; R.3 o cartão encolhe para o **slot do mini-cartão** (v2: x de 5,2 a 7,58, topo −2,35, base −3,59; texto ≥ 14 px a 1080p) e `E SE v DEPENDER DE λ?` em GEO embaixo. O mini-cartão fica até o fim do B1-4; no B1-4.5 a 2ª linha ganha um **✗ âmbar** pequeno; sai no fim do B1-4. Sem selo de ensino superior.
- **B1-1:** (alvo 05 v2: rótulos `j − 1`, `j` acima das contas e `j + 1` à direita; os dois desníveis com o seu cateto laranja, `y_j − y_{j−1}` à esquerda e `y_{j+1} − y_j` sob a conta da direita; as duas `F_T` rotuladas; setas curtas ao longo dos fios, sem cruzar rótulos) **B1-1.p1** a corda lisa do R1 vira cadeia: o fio afina de 2,2 para 1,4 px e as contas crescem de 0,05 para 0,09 u com borda rosa (1,0 s). Chave GEO `a = 0,10 m`, rótulo `m = 0,20 kg`. A corda congela numa forma suave (y = 0,06 sen(2πx/1,6)·e^{−((x−1,5)/1,4)²}, alvo 05) enquanto a lupa está aberta. **B1-1.p2** lupa circular (centro (−3,8; −1,35), raio 1,55 u, fundo #06161E) com três contas `j − 1`, `j`, `j + 1`, os fios retos, as duas F_T azuis ao longo dos fios, o triângulo da inclinação (cateto GEO `a`, cateto laranja `y_j − y_{j−1}`). A equação do B1-1.4 ganha **moldura turquesa**.
- **B1-2:** lupa fecha (0,4 s), a cadeia volta a andar com a senoide λ = 0,40 m (três contas com anel GEO fino); a equação moldurada sobe para o **slot de cima** (topo em y ≈ 3,3) e as linhas começam em 2,25 (passo 0,66; 8 linhas; a linha 5 tem `y_j` dos dois lados; a identidade `cos(P + Q) + cos(P − Q) = 2 cos P cos Q` em branco pequeno à direita da linha 3, com seta; sublinha da linha 8: `ω₀ = √(F_T/(m a)) = √(2,0/0,020) = 10 rad/s`; alvo 06). Quando o B1-3 começa, as linhas do B1-2 saem e fica só a moldura final `ω = 2ω₀ sen(ka/2)` no slot de cima (troca com a do B1-1).
- **B1-3:** moldura `ω = 2ω₀ sen(ka/2)` no slot de cima e coluna a partir de y = 2,0 (passo 0,7); painel ω × k (§3); rótulo `ω = v k` colado acima da reta tracejada; B1-3.6 com `λ ≫ a:` em MathTex e o resto em texto; B1-3.1 cursor k traça o arco; B1-3.2 reta tracejada `ω = vk`; B1-3.3 teto tracejado + ponto no teto; a cadeia troca para o ziguezague (λ = 0,20 m) com chave lima `λ = 2a = 0,20 m`; B1-3.4 lupa retangular GEO sobre o começo do gráfico (k < 5) mostrando arco e reta colados; a cadeia troca para λ = 2,0 m; B1-3.5–3.6 nas linhas (alvo 07).
- **B1-4:** moldura de cima e coluna a partir de 2,0; reta âmbar da origem até o ponto do λ da vez, com o ponto marcado; a cadeia (senoide infinita, não pacote) troca de λ a cada uma das linhas B1-4.2/3/4 (2,0 → 0,40 → **0,25 m**), com uma senoide-guia contínua fina GEO a 35 % passando pelas contas, o ponto âmbar na crista da guia e a linha vertical tracejada branca `CORDA LISA` que parte da mesma crista a 1,0 m/s (a crista vai ficando para trás). **Não usar λ = 0,20 m aqui:** no teto as contas só sobem e descem, não há crista que ande. B1-4.5 moldura turquesa + ✗ no mini-cartão (alvo 08).
- **B2-1:** três andares no palco estreito (y = 3,0; 2,05; 0,6), congelados em t = 0, **em fase em x = 0,5 m** e **em oposição em x = 2,5 m** (nó da envoltória, dentro dos 3 m); soma com envoltória tracejada laranja-claro; duas linhas GEO verticais finas com `EM FASE` e `EM OPOSIÇÃO` (alvo 09). Chave `ENVOLTÓRIA` exatamente sob `2A cos(Δk x/2 − Δω t/2)` e `PORTADORA` exatamente sob `cos(k̄x − ω̄t)`.
- **B2-2:** os andares 1 e 2 saem; a soma anda (`duas_ondas`, em fase em x = 0,9 m) com os dois pontos. **B2-2.3** a soma de cima sai (FadeOut 0,4 s) e entra a **cascata**: origem **(−7,0; −3,0)**, 6 fotos de t = 0 a 2,0 s a cada 0,4 s, cada foto deslocada (0,24; **0,58**) u da anterior, 5,0 u de largura para 3,2 m, amplitude da soma desenhada 0,28 u; contas pequenas (0,035 u); linha âmbar ligando a crista seguida (x = 0,9 + v_φ t, ponto na altura da crista) e linha ciano ligando o máximo da envoltória (x = 0,9 + v_g t, ponto no topo da envoltória); as duas saem do **mesmo ponto** na foto de baixo e abrem em V, a âmbar sempre à direita (nunca se cruzam); rótulos `t = 0,0 s … 2,0 s` em DIM à direita de cada foto; legenda GEO embaixo em y ≈ −3,42 (alvo 10). As fotos nascem uma por vez, de baixo para cima (0,3 s cada), e as linhas são traçadas por cursor depois.
- **B2-3:** painel 1,25× (origem (−7,0; −3,0), eixo k em 6,5 u); no ponto k̄ = 15,7: secante âmbar (origem → ponto, um pouco além) e tangente ciano (±9 rad/m em torno do ponto) com **triangulinhos de inclinação obrigatórios** (âmbar para trás do ponto, ciano para a frente); rótulos `v_φ = INCLINAÇÃO` (sob a secante) e `v_g = TANGENTE` (sob o arco, à direita), nenhum cruzado pela reta branca; `CORDA LISA` na ponta da reta tracejada; B2-3.2 a reta da corda lisa acende branca e os dois rótulos piscam uma vez sobre ela (troca de opacidade 100 → 60 → 100 %, não é brilho) (alvo 11).
- **B3-1:** par `v_φ = ω/k · v_g = dω/dk` no **slot de cima** (x de 0,5 a 6,2; y de 2,85 a 3,6) com **moldura GEO discreta** (referência), **só nesta âncora**; turquesa só na linha nova B3-1.2; linhas a partir de y = 2,0 (passo 0,8). Painel ω × k com a tangente ciano no ponto; cadeia com λ = 0,40 m andando; triângulo 45° em **(−4,4; −0,25), lado 1,05 u** (o rótulo de baixo não encosta na grade do painel), arco âmbar `45°`, catetos `√2/2`, hipotenusa `1`; os `√2/2` **voam** do triângulo para a linha B3-1.4 (alvo 12).
- **B3-2:** palco largo, o trem curto de novo, com rótulos que andam presos aos pontos (`0,90 m/s` âmbar acima, `0,71 m/s` ciano abaixo). **B3-2.p1** régua GEO (−0,9 a +0,9 m em torno do centro do grupo, **y = −1,15**, marcas a cada 0,1 m, longe do rótulo `0,71 m/s`) passa a andar com o grupo; a pergunta do H1 volta ao topo e ganha ✓ turquesa logo depois do `?` (x ≈ 4,05; mesma posição no S1) (alvo 13). Fila de trens durante a âncora.
- **B3-3:** cadeia de cima (y = 1,6) com o ziguezague **parado** (cada conta só sobe e desce ao contrário da vizinha; ponto ciano parado, rótulo `v_g = 0`; sem ponto âmbar); painel 0,48× com origem (4,0; −3,0) e a tangente ciano deitada no teto; **B3-3.3** nasce a cadeia de baixo (y = −0,9) com a mão a 4,0 Hz (`evanescente`, rampa 1,5 s) e o rótulo GEO `4,0 Hz > 3,18 Hz`. Coluna à esquerda-centro (x = −2,6; y = −2,0; −2,62; −3,24) (alvo 14).
- **B4-1:** palco largo; barras por conta de y = −2,05 para cima (largura 4 px a 1080p, K ciano embaixo, U magenta em cima, escala comum tal que o pico do contorno fique em ≈ −0,85); **contorno liso** ciano (2 px) = `energia_media` (média num período ∝ |ψ|²) por cima das barras; rótulo GEO `CONTORNO = MÉDIA NUM PERÍODO`; as barras instantâneas pulsam com as cristas, **o contorno anda liso com o ponto ciano**. B4-1.3: linha `v_φ PODE PASSAR DE c; O SINAL NÃO` centrada em (0,1; −3,3) e o cartão `RAIO X NO VIDRO: v_φ > c · v_g < c` em (4,0…7,5; −3,55…−2,93) (alvo 15). Fila de trens durante a âncora.
- **B4-2:** palco extra-largo (§3), os dois andares partindo juntos de x = 1,0 m (linha GEO pontilhada `SAÍDA`), ciclos de 10 s (8,0 s de física em 1× + 1,5 s de leitura + 0,5 s de reinício limpo) durante toda a fala; chave laranja-clara `MAIS LARGO E MAIS BAIXO` sobre o trem de cima no fim; **B4-2.p1** cartão `FIBRA ÓPTICA: O PULSO ALARGA` em (4,3…7,5; −3,6…−2,98), com dois pulsinhos (estreito → largo) se couber (alvo 16).
- **B5-1:** lago em corte (§3), trens em fila andando pela relação da água, pontos âmbar (crista) e ciano (grupo), o âmbar a 2× o ciano; linhas da coluna com a raiz em verde (g) e λ/k lima; B5-1.5 moldura turquesa (alvo 17).
- **B5-2:** o mesmo lago, rótulos `1,25 m/s` (âmbar) e `0,62 m/s` (ciano) presos aos pontos; o âmbar atravessa e some; **B5-2.3** à direita, a pedra vista de cima: centro **(4,3; −1,35)**, anel do grupo ciano tracejado crescendo a 0,62 m/s (desenhado em escala 1 u = 1 m, de r = 0,6 u até **1,55 u**), anéis laranja de crista nascendo dentro dele (opacidade sobe do centro do anel) e sumindo **ao alcançar o anel ciano** (nunca do lado de fora), crescendo a 1,25 m/s; **loop contínuo de 6 s** até o fim da âncora; legenda `ÁGUA PROFUNDA · CORTE DE LADO` no lago (alvo 18).
- **S1:** três faixas: cadeia pequena à esquerda em cima (x de −7,3 a −3,0) com o trem e os dois pontos; painel 0,75× embaixo (−7,0; −3,0) com secante e tangente; linhas em x = −1,6 (y = 1,9; 0,95; 0,0; −0,95); pergunta do topo com ✓ logo depois do `?` (alvo 19).
- **S2:** palco largo com um trem andando; `PRÓXIMO VÍDEO · EXERCÍCIOS DO MÓDULO` turquesa em (0; 2,6); desafio em duas linhas em (0; −1,4) e (0; −2,25) (alvo 20). Sem resposta na tela.

### 4.1 Posições que valem (alvo prevalece sobre a proposta)

| Âncora | Posição |
|---|---|
| H1, B3-2, B4-1, S2 | palco largo: corda de −7,0 a 7,0 u, eixo y = 0,6; coluna/legenda centrada em (0; −2,4) (B3-2: (0; −2,0) e (0; −2,75); B4-1: (0; −2,75)); pergunta em (0; 3,05) |
| A1, R1, B1, B2-1, B2-2 | palco estreito: x de −7,0 a −0,6, eixo y = 1,5 (A1: andares 2,2 e 0,6; B2-1: 3,0; 2,05; 0,6) |
| R1 | cartão centrado em (3,5; 0,5); mini-cartão x de 5,2 a 7,58, topo −2,35 |
| B1-1 | lupa centro (−3,8; −1,35), raio 1,55 |
| B1-3, B1-4, B3-1 | painel ω × k com origem (−7,0; −3,0) |
| B2-2 | cascata com origem (−7,0; −3,0), passo (0,24; 0,58) |
| B2-3 | painel 1,25× com origem (−7,0; −3,0), eixo k em 6,5 u |
| B3-3 | cadeias em y = 1,6 e −0,9; painel 0,48× com origem (4,0; −3,0) |
| B4-2 | andares y = 1,7 e −0,7 (12 m) |
| B5 | lago x de −7,0 a −0,6, nível y = 1,0; pedra em (4,3; −1,35), raio máximo 1,55 |
| S1 | painel 0,75× com origem (−7,0; −3,0); ✓ em x ≈ 4,05, y = 3,05 (também no B3-2) |
| Coluna | x = 0,6; linhas em 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (B1-2: slot de cima + linhas de 2,25 com passo 0,66; B1-3: slot de cima + linhas de 2,0 com passo 0,7; B1-4 e B3-1: slot de cima + linhas de 2,0; o par do B3-1 em x de 0,5 a 6,2, y de 2,85 a 3,6) |
| Mini-cartão | x de 5,2 a 7,58, topo −2,35, base −3,59; só do R1 ao fim do B1-4 |

Sublinhas (mesmo gatilho, a seguinte desce um passo): B1-3.5, B2-1.3, B2-2.1, B2-2.2 se passarem de x = 7,6 u; qualquer outra linha que passar de x = 7,6 u em 1080p quebra também.

### 4.2 Gatilhos e instantes
- **Gatilhos:** use a tabela de `referencia/fisica2_24t5_gatilhos_v2.md` (79 linhas, negrito → `X.n` ou `X.pN`, com o instante estimado a 3 p/s). Grave em `ancoras.json` e em `gatilhos_v1.txt` (o nome do relatório segue a rodada do preview: v1).
- **Alvos (`self.marca`):**

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | H.3 escrita, crista âmbar já à frente do grupo, anel da crista que morreu, antes do H.4 (o alvo mostra a pergunta só para posição) |
| 02 | A1 | título |
| 03 | A1 | retomada completa (A.4) |
| 04 | R1 | cartão grande completo, antes de encolher |
| 05 | B1-1 | última linha, lupa aberta |
| 06 | B1-2 | última linha |
| 07 | B1-3 | última linha (o vídeo está em λ = 2,0 m nesse instante; o alvo mostra o ziguezague parado do B1-3.3 para fixar a chave) |
| 08 | B1-4 | última linha, cadeia em λ = 0,25 m com a guia, ✗ no mini-cartão |
| 09–11 | B2-1 a B2-3 | última linha |
| 12 | B3-1 | última linha |
| 13 | B3-2 | B3-2.3 escrita |
| 14 | B3-3 | B3-3.3, evanescente em regime; ziguezague de cima num extremo (t = π/2 s) |
| 15 | B4-1 | B4-1.3 com o cartão |
| 16 | B4-2 | t = 8,0 s de física de um ciclo, cartão da fibra |
| 17, 18 | B5-1, B5-2 | última linha (18 com a pedra) |
| 19 | S1 | as quatro linhas |
| 20 | S2 | cartão + desafio |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.1 → 1.4:** μ com `0,20/0,10` → `sen θ ≈ tg θ = desnível/a` (o desnível e o a **voam** do triângulo da lupa) → F_y com as duas parcelas → Newton (glyph map juntando as parcelas em `(y_{j+1} − 2y_j + y_{j−1})`).
- **B1-2.1 → 2.8:** y_j → y_{j±1} → soma = `2 cos(ka) y_j` (chave branca com a identidade embaixo) → ÿ_j = −ω²y_j → substituição (os termos **voam** das linhas de cima) → y_j cancelado dos dois lados (glyph map) → ω² isolado (glyph map: −m atravessa) → identidade do arco metade → `ω = 2ω₀ sen(ka/2)` com ω₀ = √(F_T/ma) = 10 rad/s ao lado (o 2,0 e o 0,020 escritos: `√(2,0/0,020)`).
- **B1-3.4 → 3.5:** `sen(ka/2) ≈ ka/2` → `ω ≈ ω₀ a k` → `ω₀a = √(F_T/(ma))·a = √(F_T/μ) = v` (sublinha; o a entra na raiz por glyph map, m/a vira μ).
- **B1-4.1 → 4.4:** v_φ geral → três números, cada um com a divisão escrita e `≈` (`3,13/3,14 ≈ 0,996`, `14,1/15,7 ≈ 0,90`, `19,0/25,1 ≈ 0,76`).
- **B2-1.1 → 1.4:** y₁, y₂ → identidade → as duas metades (sublinhas) → produto (os dois ângulos **voam** das linhas de cima para dentro dos cossenos).
- **B2-2.1 → 2.4:** fase da portadora constante → v_φ; fase da envoltória constante → v_g = Δω/Δk (glyph map: os ½ se cancelam) → limite → números `1,11/1,57 ≈ 0,71` (ω₁, ω₂ saem do painel ou da tabela C7 da proposta).
- **B3-1.1 → 1.5:** derivada (regra da cadeia com o fator a/2 escrito) → `ω₀ a cos(ka/2) = v cos(ka/2)` (o 2 e o /2 riscados por glyph map) → ângulo `15,7·0,10/2 = π/4` → `1,0·cos(π/4) = √2/2 ≈ 0,71` (√2/2 voa do triângulo) → comparação.
- **B3-3.1:** `v cos(π/2) = 0`.
- **B5-1.1 → 1.5:** dada → troca λ por 2π/k (glyph map) → ω = k v_φ (k entra na raiz) → derivada (`g/(2√(gk))`) → `½√(g/k)` → `v_g = ½ v_φ`.
- **B5-2.1 → 2.2:** `√(9,8·1,0/2π) = 1,25` → `1,25/2 ≈ 0,62`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): o desnível e o a da lupa (B1-1.2), os números do painel (B1-4), os √2/2 do triângulo (B3-1.4), os ω₁, ω₂ (B2-2.4).

## 6. QA (rode `qa90.py`, `qa_emendas90.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px (erro ≤ 1 px); origens do §4.1 em cruzamentos inteiros (`grade_v1.txt`); nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 79 gatilhos ↔ tabela v2, na ordem; `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco já desenhado no 1º gatilho de cada âncora) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | medido nos dados desenhados: ponto ciano a 0,71 m/s (± 2 %) e âmbar a 0,90 m/s (± 2 %) no trem curto; trem longo do H1: os dois a ≈ 0,99 m/s (diferença < 1 %); B2-2: Δω/Δk dos dados = 0,71 (± 2 %); B3-3: ponto ciano parado (deriva < 3 cm em 6 s; o motor v2 dá 0,0 mm), contas vizinhas do ziguezague sempre em oposição (onda parada, sem crista andando) e razão de amplitude 0,25 ± 0,01 entre contas vizinhas do evanescente, com sinal trocado; fila: nunca 0 nem 3 trens no palco depois do 1º; B1-4 com λ = 0,25 m: ponto âmbar a 0,76 m/s (± 3 %); B4-1: centro do contorno a 0,71 m/s (± 2 %), barras somam a energia conservada (± 0,1 %); B4-2: largura do trem de cima cresce 4,6× (± 10 %) em 8 s, o de baixo mantém a forma (erro ≤ 1 px); B5: v_g = ½ v_φ (± 3 %); amplitude exatamente 4× (8× no B4-2; 6× no lago) |
| 6 | Gráficos | arco ω(k) passa pela fórmula (≤ 2 px); secante e tangente no ponto certo (≤ 2 px), tangente com inclinação v cos(π/4); tudo traçado por cursor; cascata com as linhas âmbar/ciano passando pelas cristas/máximos das fotos (≤ 2 px) |
| 7 | Movimento (`tela_parada_v1.txt`) | todo trecho ≥ 6 s sem pixel mudando (meta: nenhum, fora título, B2-1 congelado de propósito e CTA) e % de tela parada (informativo); cadeia sempre andando fora dos congelamentos (B1-1 com a lupa, B2-1); nenhuma cena de trem com o palco vazio por mais de 1 s (fila, ciclo do B4-2, loop da pedra) |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |
| 9 | Ensino médio e EM | ensino médio só 2× (cartão do R1 com ✗ no B1-4; a fala do B1-4 não tem selo); comparações com o Eletromagnetismo só as 3 da proposta (prisma/arco-íris na fala, cartão do raio X, cartão da fibra); nenhum livro na tela |
| 10 | Cores | (v2) cor por token também dentro de raízes e frações; números brancos sempre (nada de `v_φ = 0,90 m/s` todo violeta: só `v_φ` é violeta);  y_j, y, A, envoltória laranja (y₁ `#F2A65E`, y₂ `#B8692E`, envoltória tracejada `#F2A65E`); ω, ω₀, f, v, v_φ, v_g, Δω, ω̄ violeta; k, λ, Δk, k̄ lima; F_T azul; m, μ rosa; a GEO; g verde; K ciano, U magenta; pontos: âmbar = crista, ciano = grupo, sempre; números e operadores brancos; "sen", "tg", "cos" (nunca "sin", "tan") |
| 11 | Tamanhos e alvos | altura do MathTex da coluna igual no vídeo (± 2 %); texto ≥ 18 px (eixos 16; legendas e mini-cartão ≥ 14); nada além de x = 7,6 u; nenhum rótulo sobreposto; 20 comparações still × alvo v2 com desvio ≤ 0,1 u nos elementos principais (fonte e traço não contam; a forma exata do trem depende do instante, compare a composição) |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`; de que unidade veio o kit (yt_0087, yt_0086 ou yt_0084). **No lugar do "Teste do arsenal":** "sem Three.js neste vídeo; cascata 2D no B2-2".

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (copie o kit).
- Fundo violeta, `papel(ax)` do Cálculo fora de painel, fundo animado, câmera andando (o B4-2 usa o palco extra-largo justamente para não andar).
- Three.js, `ThreeDScene` do Manim, Blender, `Solido3D`.
- Animar o trem como "gaussiana × cosseno que desliza": o movimento sai de `cadeia_modos.py` v2.
- Usar o `cadeia_modos.py` v1 (com `sign(k)`): parte o ziguezague em dois.
- Dizer ou mostrar crista andando no ziguezague (λ = 0,20 m): é onda parada.
- Palco de trem vazio esperando a fala acabar (use a fila, o ciclo ou o loop).
- Recriar `Mobject`s a cada quadro com `always_redraw` nas cenas de muitas contas (B4-1: 61 contas + 122 barras; B4-2: 242 contas): atualize posições e vértices no lugar (`move_to`, `set_points_as_corners`) num `updater` só.
- Fio em spline entre as contas (é reto de conta a conta); contas sem borda rosa na cadeia.
- Fórmula de potência, intensidade ou energia em número (EP. 16); reflexão/transmissão (EP. 17); batimento no tempo, estacionárias (módulo de superposição); a conta do perfil evanescente (cosh); relação geral da água (tanh), tsunami, ondas capilares, rastro do barco.
- θ falado; citar vídeo que não está no ar (o cartão `PRÓXIMO VÍDEO` do S2 é a exceção da série numerada); numeração interna (2.4, T5) na tela; a palavra "Complemento" na tela.
- Efeitos não escritos: brilho, pulso de luz, partícula, sombra, reflexo.
- `Text` com matemática (em linha mista o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- Livro citado na tela; reescrever a fala; "1 u" ou qualquer escala interna escrita na tela.

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 11 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 20 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.

## 10. O que mudou da v1 para a v2 (para quem já começou)
1. `cadeia_modos.py` v2: ω(k) sem `sign(k)` e classe `Fila`. Troque o arquivo; nenhuma assinatura mudou.
2. Trem sempre na tela: fila em H1 (de H.2 ao fim), B3-2, B4-1, B5-1, B5-2; ciclo de 10 s no B4-2; loop contínuo da pedra.
3. B1-4: λ = 0,25 m no lugar de 0,20 m (`19,0/25,1 ≈ 0,76 m/s`), senoide infinita com guia GEO e linha tracejada branca; `≈` nas três divisões.
4. B3-3: ziguezague parado, sem ponto âmbar; fala nova (narração v2).
5. Painéis em (−7; −3) e (4; −3); B2-3 com eixo de 6,5 u; mini-cartão em x 5,2–7,58, topo −2,35.
6. Par emoldurado só no B3-1 (moldura GEO); moldura `ω = 2ω₀ sen(ka/2)` no slot de cima no B1-3/B1-4.
7. B1-2: `y_j` dos dois lados na linha 5, identidade ao lado da linha 3, sublinha `√(2,0/0,020)`.
8. B2-1: em fase em 0,5 m e oposição em 2,5 m; chaves sob cada cosseno. B2-2: soma sai quando entra a cascata; retas em V do mesmo ponto; `≈`.
9. B2-3: triangulinhos obrigatórios; rótulos fora da reta branca. B3-2: régua em y = −1,15; ✓ depois do `?`.
10. B4-1: linha B4-1.3 `v_φ PODE PASSAR DE c; O SINAL NÃO`; fala do contorno. B4-2: 5 cm desenhados 8×, corda lisa com marcadores GEO, largura 4,6×.
11. B5-2: pedra em (4,3; −1,35), anéis morrem no anel ciano (r ≤ 1,55), `≈ 0,62`.
12. Cores: radicais e números por token (não copiar os blocos monocromáticos dos alvos).
13. Narração v2 (3.243 palavras, 79 gatilhos, mesma ordem e mesmos `X.n`). Vários negritos mudaram de palavra (ex.: B1-4.4 agora é `E com vinte e cinco centímetros, duas contas e meia por onda, para zero vírgula sete seis.`): use a tabela de gatilhos v2 inteira.

