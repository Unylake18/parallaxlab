# HANDOFF v2 · yt_0091 · FÍSICA II · EP. 19 · Exercícios do módulo: ondas mecânicas · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24e1_handoff_v2_completo.zip`.
>
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push.
> - A narração é a **v2** (`referencia/fisica2_24e1_narracao_v2.md`, igual à fala da proposta v1.2 §(b), sem os marcadores `[EM×SUP n]`). Aqui ela só marca gatilhos e tempos.
> - A voz vem no HANDOFF FINAL, depois que o preview for aprovado e a narração refinada.
> - Única exceção: stills nativos 1920×1080, só para o QA (§6).
>
> **Números (provisórios):** `yt_0091` · **FÍSICA II · EP. 19**. Vizinhos do módulo: 2.4-T1 = yt_0086 · EP. 14, T2 = yt_0087 · EP. 15, T3 = yt_0088 · EP. 16, T4 = yt_0089 · EP. 17, T5 = yt_0090 · EP. 18.
>
> **Duração:** ≈ **38:28** de fala (6.924 palavras a 3 palavras/s, **154 gatilhos**, 33 âncoras). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
>
> **O que mudou na v2 (refino externo filtrado, 2026-12-06).** A narração v1 passou pelo refino do Gemini (58 trocas; 52 entraram; filtro em `referencia/fisica2_24e1_refino_filtro_v2.md`). Nada do repositório foi feito ainda, então não há o que desfazer.
> - **Gatilhos:** continuam **154**, na mesma ordem. A tabela `gatilhos_v2` agora **inclui as 26 linhas ✓ e ⚠** da coluna (a v1 as tinha perdido) e os alvos mostram essas linhas.
> - **Correções de fala que mexem na tela:** o E10-2 chama a cena `DUAS FONTES: ONDE A ONDA SE CANCELA E ONDE SE REFORÇA` (era "some … dobra"); as etiquetas do A1 e do S1 seguem a ordem real `OS MODOS` → `O PIANO`; o cabeçalho de cada cena **não** leva mais `(Sears …)`/`(Moysés …)` (livro nunca na tela); o A1 cita também o vídeo de Dispersão; o S1 lista o tsunami.
> - **Correções de fala (sem efeito na tela):** E2-2 (1.000× na velocidade da água), E7-1 (rampa longa de 10 m atrás, curta de 5 m na frente), E1-2, E6-2, E4, E10-2/E10-3 (anéis concêntricos no plano perpendicular a AB; razões de amplitude em vez de `a sobre d`), E11-3, E12-1, E12-2.
>
> **3D:** nenhuma cena com câmera e **nenhuma obrigação de Three.js.** Todos os palcos deste vídeo são vistas ortográficas simples (corda de lado ou de cima, cuba de cima, gráficos). Faça-os em Manim 2D, como nos alvos. Se algum aparato ganhar clareza em Three.js ortográfico por quadro (a corda pendurada do H1/E5 e a cuba do E10-1 são os candidatos), use o laço de `videos_longos/yt_0016_sistemas_momento/threejs/` e o `alinhamento ≤ 2 px`; senão não force. Divergência consciente da decisão 14 da proposta (que previa a camada ortográfica): vale o 2D, porque os alvos já resolvem a leitura.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short`, guarde a saída para o relatório e preserve tudo o que existe.
2. Procure `videos_longos/yt_0091_*`:
   - se não existe, crie `videos_longos/yt_0091_exercicios_ondas_mecanicas/` (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `referencia/` da unidade só o que faltar.
4. **Padrão da Física II:** `assets/fisica2/` **já existe** no repositório; use o fundo e a paleta de lá. Confira também a seção "Série Física II · Oscilações e Ondas" em `docs/padrao_video_longo.md`.
   - Só se `assets/fisica2/` não estiver no seu checkout: **não crie nada global**; use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit:** parta do kit do **yt_0085** (2.3-E1, o integrador anterior: esquema à esquerda, cartão DADOS, coluna em x = 0,6, ✓/⚠, moldura, montagem e QA). Para a corda de contas, o pulso e o motor de onda, traga dos vizinhos só o necessário: **yt_0086** (pulsos, corda deitada na mesa, f(x − vt)), **yt_0087** (corda senoidal, cascata), **yt_0088** (barras de potência, painel P × t), **yt_0089** (emenda de duas cordas, cuba, reflexão na parede) e **yt_0090** (cadeia de contas, painel ω × k). Se algum ainda não tiver preview aprovado, use o mais avançado e anote. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. **`AGENTS.md`:** ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF).
2. **`referencia/fisica2_24e1_integrador_proposta_v1_2.md` §(b):** âncoras, **Tela**, **Coluna** (texto exato de cada linha), **Palco** e fala.
   - Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna ou 1 evento de palco `.pN`, na ordem. A tabela canônica gatilho → tela está em `referencia/fisica2_24e1_gatilhos_v2.md` (e `.json`): é a **distribuição padrão** (itens da coluna e do palco repartidos em ordem pelos negritos da âncora). Você pode deslocar um item para o gatilho vizinho quando a fala disser a coisa antes, mas **não muda a ordem nem a quantidade de gatilhos**.
   - No H1, A1, H2, S1 e S2, os negritos disparam textos e cartões (`H.1…`, `A.1…`, `H2.0…`, `S1.1…`).
3. **`referencia/quadros_alvo_v1/`:** **posição, tamanho e cor.** São 33 jpg 1920×1080, mais `00_folha_contato_v1.jpg` e o gerador `qa24e1.py` + `base24e1.py` (matplotlib em unidades do Manim; a coluna e o DADOS saem do próprio texto da proposta).
   - Os alvos são **esquemas**: valem posição, escala e cor, **não o traço**. A coluna aparece em texto simples (no vídeo é MathTex colorido, cada símbolo na cor da grandeza); algumas linhas aparecem reduzidas para caber.
   - **Texto das linhas da coluna: vale a proposta** (conta inteira). Linha que não cabe até x = 7,6 u quebra em sublinha com o mesmo gatilho (nunca encolha por escala).
   - Se a proposta e o `qa24e1.py` divergirem numa **posição**, vale o `qa24e1.py` (lista no §4.1).
   - Algumas curvas dos alvos usam números ilustrativos (H1, E5-2, E12-1, E12-2, E13-1); no vídeo vale a física do §4.
4. **Proposta §(c): matemática**, conferida em `referencia/verificacao/verifica_24e1.py` → `saida.txt` (sympy + numpy + scipy, **144/144**).
5. **`referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`:** padrão da série (fundo, paleta, cabeçalho, voz).
6. **Este handoff:** implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) e `saida.txt` |
| Texto das linhas, o que se fala, a ordem e o momento | proposta §(b), narração v1, gatilhos v1 |
| Aparência e posição | alvos v1 (`qa24e1.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0091_exercicios_ondas_mecanicas/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem. Cada lote só começa quando o anterior passou no QA do §6.

   | Ordem | Lote | Âncoras | Alvos | Observação |
   |---|---|---|---|---|
   | 1 | **`PK`** | kit | — | Motor de onda (corda, pulso, senoide, emenda), coluna, cartão DADOS, ✓/⚠, moldura, painel com cursor, caneta. Todos os lotes dependem dele. |
   | 2 | **`PE1`** | E1-1 a E4-2 | 04–11 | Calibra fundo, caneta, coluna em x = 0,6 e cartão DADOS. |
   | 3 | **`PE2`** | E5-1 a E7-2 | 12–17 | Corda pesada, emenda, paredes. |
   | 4 | **`PE3`** | E8-1 a E10-3 | 18–24 | Potência, formiga, cuba. |
   | 5 | **`PE4`** | E11-1 a E13-2 | 25–31 | Estacionárias, piano, dispersão. |
   | 6 | **`PH`**, **`PA`**, **`PS`** | H1; A1 e H2; S1 e S2 | 01–03, 32, 33 | Nessa ordem. |
   | 7 | montagem | — | — | `montar.py`, `qa_emendas91.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px). |

   - **Ordem montada:** PH, PA, PE1, PE2, PE3, PE4, PS (a numeração dos alvos acima é a da ordem do vídeo; H1 = 01, A1 = 02, H2 = 03, E1-1 = 04 … E13-2 = 31, S1 = 32, S2 = 33).
   - **Lote reprovado:** corrija só esse lote. **Bloqueio real:** não simule evidência; entregue o parcial verificável e diga o que falta.
   - Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada** (meta de tela parada ≤ 25 %).
   - **Aparato vivo:** todo corpo/onda na tela anda pela fórmula exata do exercício (§4) ou pela integração numérica indicada, em 1×, salvo onde o §4 manda câmera lenta (selo GEO).
   - **Gráfico nasce com o tempo:** toda curva em t é traçada por um cursor, junto com o corpo quando ele está na tela. A curva **nunca** está pronta no 1º quadro da âncora.
   - **Palco novo no 1º gatilho de cada âncora**, com o primeiro gesto escrito no §4.
   - **Emendas sem sobreposição:** o que sai, sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua entre duas âncoras do mesmo exercício (corda, cuba, fio com bloco) fica parado no mesmo lugar e não pisca.
   - **Cada âncora limpa a coluna:** as linhas da anterior saem juntas, sem flash.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de gráfico, pivôs, equilíbrios e centros caem nos cruzamentos da tabela do §4.1 (1 u = 120 px). Nada abaixo de y = −3,6 u.
   - Texto ≥ 18 px a 1080p; eixos, unidades e etiquetas ≥ 14 px.
   - Linha que passaria de x = 7,6 u quebra em sublinha com o mesmo gatilho.
7. **Pronúncia e fala** não são tarefa sua: a narração v1 já vem pronta; você só marca os gatilhos.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib, com recursos limitados. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor do que nos alvos:
- **Desenho dos objetos:** corda de contas (esferas com borda rosa e fio de aço), mão, poste, suportes hachurados, anel livre na haste, fio de aço com bloco, cuba (borda, vidro, frentes de onda), diapasão, cavaletes do piano, cadeia de contas, tempestade e praia. Proporções, espessuras, cantos, detalhes de construção, profundidade sutil por tom (não por sombra).
- **Gráficos:** espessura e suavidade das curvas, eixos, marcas, cursores, a parábola do H1 e a envoltória do batimento.
- **Animação:** easing, ritmo dos cursores, entrada e saída dos palcos, as etiquetas do A1 e o ✓ do S1.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos e legendas, desde que nada se sobreponha.

O que **não** muda: a física e os números (§4), as origens do §4.1 e a coluna em x = 0,6, a paleta das grandezas, a ordem dos gatilhos, a conta inteira na caneta e a lista do §8. Liberdade de acabamento não é licença para efeito novo. Registre no relatório o que você melhorou em relação aos alvos.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 38–42 min, 960×540, 15 fps) | `renders/v1/yt_0091_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 33 alvos (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s em cada emenda) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0091_exercicios_ondas_mecanicas/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k91.py                   (kit: coluna, cartão DADOS, ✓/⚠, moldura, corda de contas, pulso, mão, poste,
                            painel com cursor, cuba, painel ω × k, caneta, soluções exatas)
  cena.py                  (PH, PA, PE1…PE4, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa91.py · qa_emendas91.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 19**
# EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-E1 (exercícios integradores)
referencia: Moysés vol. 2 cap. 5 problemas P1, P2, P4, P8, P9 e cap. 6 P9; Sears vol. 2 cap. 15: 15.3, 15.8, 15.9, 15.12, 15.17, 15.20 (+Q15.12), 15.22, 15.26, 15.40, 15.51, 15.52, 15.58, 15.63, 15.66; dado externo: profundidade do oceano ≈ 5 km. Livros só na descrição, nunca na tela nem na fala.
3d_threejs: nenhum (palcos 2D ortográficos); aparatos candidatos a camada Three.js ortográfica: corda pendurada (H1, E5) e cuba (E10-1), a critério do Claude Code
solido_3d: nenhum do arsenal Blender
## Estado
(uma linha por lote)
```

## 3. Lote PK: o kit

- **Corda de contas** (palco): contas brancas (raio 0,085 u, borda rosa `#FF7EB6`, fio aço `#7A8696` de 2 px), deitada (vista de cima) nos exercícios de pulso e de lado no H1/E5. Mão: círculo GEO com seta violeta; poste/suporte: aço com hachura; anel livre: círculo na haste vertical.
- **Motor de onda:** funções exatas por âncora (§4): `y(x, t)` para senoide, pulso (rampa) com imagem, emenda de três fios, modos estacionários, cadeia dispersiva. Uma fonte só para o desenho e para os gráficos.
- **Painel com cursor:** gráfico em cruzamento inteiro, curva traçada por um cursor sincronizado com o corpo; o ponto do cursor visível.
- **Cartão DADOS:** painel `#0B2A36` a 85 %, borda GEO fina, x de −7,4 a −0,5, topo em y = −2,55 (altura pela quantidade de linhas), rótulo `DADOS`. Mesmo cartão dos integradores anteriores.
- **Caneta e coluna:** igual ao yt_0085.
- **Fallback:** se uma peça travar o laço, desenhe-a mais simples e anote no relatório. Não pare o vídeo por isso.

## 4. Gestos de tela (por âncora)

A Tela de cada âncora está na proposta §(b). Abaixo, só os pontos que mudam a implementação: posições, escalas e a física de cada aparato. Valores do cartão DADOS e linhas da coluna: proposta §(b).

**Layout fixo dos exercícios**
- Cabeçalho: linha 1 `OSCILAÇÕES E ONDAS · EXERCÍCIOS DO MÓDULO: ONDAS MECÂNICAS` (apagada); linha 2 (branca) com o nome do alvo (`LER A FUNÇÃO DE ONDA`…). No H1 e no A1, S2: sem cabeçalho (o alvo mostra).
- Cartão DADOS: ver §3. Coluna: x = 0,6, linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75.
  - **Mais de 8 sublinhas:** na 9ª a coluna sobe e ficam as 3 últimas nas linhas 1–3; as seguintes continuam da linha 4. Os alvos mostram o estado final.
- **Cores:** y, A, f(·) laranja `#D2823A`; v, v_y, ω, f, T violeta `#9C8CFF`; F_T, peso e setas de força azul `#5AA2FF`; μ e a massa rosa `#FF7EB6`; λ, k e raios lima `#B4F05A`; fase φ e ângulos âmbar `#FFC24D`; P̄, I e barras de potência ciano `#35D9FF`; g, s, r, d, Δr, L cinza GEO `#B8C4DA`; ρ, τ, números e operadores brancos. Nas derivadas em x o y fica laranja e o resto branco. "sen", nunca "sin".
- **Escalas honestas** (selos GEO 14 px): `AMPLITUDE AMPLIADA ×N`, `CÂMERA LENTA`, `TEMPO ACELERADO`, `ESCALA DE x AMPLIADA 50×`, `ALTURAS ILUSTRATIVAS`, `FREQUÊNCIA REDUZIDA` onde indicado.

### H1 · gancho (alvo 01)
- Sem cabeçalho. Corda de 6,0 m pendurada do teto em x = −4,5 (teto y = 3,0 a 3,2; ponta livre y = −3,0; 1 u = 1 m), contas rosa. Painel s × t com origem em (1,0; −3,0): t 0…1,6 s a 3,5 u/s; s 0…6 m a 1 u/m. A pergunta no topo (x = 1,0; y = 3,55) nasce no H.3.
- Física (corda sem massa na ponta): `s(t) = g t²/4`, `t(s) = 2√(s/g)`; marcas `0,64 · 0,90 · 1,11 · 1,28 · 1,43 · 1,56 s` em s = 1…6 m. O pulso nasce na ponta de baixo (tapinha, seta laranja) e sobe com a cadeia dos pontos entrando no gráfico, que **nasce com o pulso** (parábola; nunca pronta antes).
- Instante `marca`: pergunta escrita, parábola completa, seis marcas.

### A1 e H2 (alvos 02, 03)
- A1: logo + `BEM-VINDOS AO PARALLAX LAB`; depois título (52 px), `NESTE VÍDEO:` e **13 etiquetas** (sete e seis) em duas fileiras; fileira 1 acende no A.2, fileira 2 no A.3 (A.1 título, A.4 módulos). Quatro faixas de módulo embaixo (MHS, AMORTECIDAS E FORÇADAS, ACOPLADAS com ✓ turquesa; ONDAS MECÂNICAS âmbar acendendo) e a seta GEO para `SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS`. `marca`: todas as etiquetas e as faixas.
- H2: cartão `#0B2A36` x −6,6…6,6, y −2,8…2,6, faixa meio (violeta) × fonte (violeta-claro), mão e corda no meio, quatro passos numerados em círculos turquesa; as cinco ferramentas aparecem uma por vez (gatilho H2.2). `marca`: os quatro passos e as ferramentas.

### E1 · ler a função de onda (alvos 04, 05)
- **E1-1:** dois mini-gráficos em (−6,8; 1,6) y(x) com λ em lima e (−6,8; −0,4) y(t) com T em violeta, 4,0 u de largura, h = 1,0. `y = 6,50 mm cos 2π(x/0,280 m − t/0,0360 s)`; cursor em t = 0 → mostra λ; no segundo painel o cursor percorre T. Escala: λ = 2,0 u no gráfico (ilustrativa).
- **E1-2:** painel y(x) em (−6,8; 1,0) com tangente branca (∂y/∂x) e arco de curvatura; as três funções do cartão testadas na coluna. Cursor lento deslocando a curva (a função anda) mostra por que (a) e (b) são ondas e (c) não.

### E2 · tsunami (alvos 06, 07)
- Onda de água longa vista de lado, `λ = 800 km` com chave lima (esquema sem escala); boia ampliada em (−4,0; −0,2). A onda anda para a direita; a boia só sobe e desce (`y = A cos ωt`, ω = 2π/3 600 s, A = 1,0 m; selo `TEMPO ACELERADO`). E2-2: seta violeta `v_y,máx` e gráfico ∂y/∂x em (−2,4; −1,2). Física: v = 222,2 m/s; ẏ_máx = ωA = 1,745 mm/s.

### E3 · corda de 20 m (alvos 08, 09)
- Corda deitada de x = −7,0 a −0,6 (1 u = 3 m; selo `AMPLITUDE AMPLIADA ×35` e `CÂMERA LENTA 0,2×`); mão à esquerda, poste à direita (a onda é tratada como semi-infinita; o poste é só o fim do desenho). `y = 0,030 cos(10πt − πx − π/3)` (m), x em m: λ = 2,0 m (chave lima), v = 10 m/s, f = 5,0 Hz. E3-2: mini-gráfico y(t) em x = 0, origem (−6,4; −0,5), com o ponto (0; 1,5 cm) e a tangente; `φ = −π/3` (subindo; a coluna mostra as duas soluções ±π/3 e escolhe a que dá ẏ > 0).

### E4 · fio de aço (alvos 10, 11)
- Fio vertical de 3,80 m preso no teto em x = −5,0 (teto y = 3,2), bloco de 54,0 kg embaixo; pulso sobe com v = 77,24 m/s em **câmera lenta** (selo) com cronômetro `0,0492 s` ao lado (0 → 0,0492 s no ritmo do pulso). E4-2: régua de incerteza GEO em (−3,2…−0,6; −0,4); as incertezas aparecem no DADOS. Física: F_T = 529,2 N, μ = 0,08871 kg/m, m_fio = 0,337 kg; Δm/m = 2,5 % ⇒ ±0,009 kg.

### E5 · a corda pesada (alvos 12, 13)
- Corda de 6,00 m (peso 29,4 N) pendurada em x = −5,2 (teto y = 3,2; massa de 0,500 kg em y = −1,6; régua `s` lateral em x = −6,0, de baixo para cima, 0,8 u/m). Setas azuis de tensão em s = 0, 3,0, 6,0 m: `4,9 · 19,6 · 34,3 N` (comprimentos 0,1 u/N × 0,5 no alvo; use escala 0,05 u/N). Física: `F_T(s) = mg + μ g s`, `v(s) = √(F_T/μ)`: 3,13; 6,26; 8,28 m/s.
- **E5-2:** painel s × t com origem em (−3,7; −1,6) (2,9 u de largura = 1,6 s; 4,8 u = 6 m). Pulso com massa de 0,500 kg: `s(t) = g t²/4 + √(g s₀) t`, s₀ = m/μ = 1,00 m ⇒ **t = 1,05 s**; depois, corda sem massa ao lado (x = −0,8; s₀ = 0): `s = g t²/4`, **t = 1,565 s**, **a = g/2 constante** (o alvo desenha só a parábola s₀ = 0, ilustrativa; no vídeo as duas curvas). Selo `CÂMERA LENTA` se precisar.

### E6 · três fios em série (alvos 14, 15)
- Três fios de comprimento L de x = −7,0 a −0,4 (cada um 2,2 u): μ₁ (fino, 2 px), 4μ₁ (grosso, 5 px), μ₁/4 (finíssimo, 1,2 px); nós GEO nas emendas. Velocidades relativas `v₁, v₂ = v₁/2, v₃ = 2v₁`: o pulso gasta `1, 2, ½` unidades de tempo (t = 3,5 L/v₁).
- **E6-2:** pulso cruzando as emendas, **alturas à escala**: 1ª emenda ρ = −1/3 (refletido, invertido), τ = 2/3; 2ª emenda ρ = 3/5, τ = 8/5; amplitude final 16/15; energia `4v₁v₂/(v₁+v₂)²` por emenda.

### E7 · o pulso e as paredes (alvos 16, 17)
- **E7-1:** corda de x = −7,2 a −0,4 (1 u = 3 m) a y = 1,6; mão à esquerda, poste à direita; painéis `y_mão(t)` em (−6,6; −1,0) e `y(x)` em (−2,9; −1,0). Mão: `y_mão = 0,20 t` (0 ≤ t ≤ 0,5 s) e `0,10 − 0,10(t − 0,5)` (0,5 ≤ t ≤ 1,5 s). Corda semi-infinita `y(x,t) = y_mão(t − x/v)`, v = 10 m/s; **t = 1,7 s**: zeros em 2 e 17 m, pico +10 cm em 12 m. **t = 2,6 s** com a ponta fixa em 20 m (método das imagens `y = y_mão(t − x/v) − y_mão(t − (40 − x)/v)`): zeros em 11, 17 e 20 m, **pico +3,0 cm em 14 m, vale −2,0 cm em 19 m**. A corda de mentira (imagem) desenhada a 40 % de opacidade além do poste.
- **E7-2:** suporte fixo em x = −7,0 (hachura), anel livre em x = −0,9 numa haste; pulso triangular indo para a direita; linha do tempo `0 · 2l/v · 4l/v` com as três miniaturas (original, invertida, original), em (−6,8; −0,2). Física: l = 20 m, v = 10 m/s ⇒ 2l/v = 4,0 s, 4l/v = 8,0 s.

### E8 · potência (alvos 18, 19)
- **E8-1:** corda de 0,800 m com senoide (A = 1,6 mm, selo `AMPLITUDE AMPLIADA`), painel P × t em (−6,8; −0,6) com `P(t) = P_máx sen²(ωt − kx)` ≥ 0 e a linha tracejada de P̄ = 0,223 W (nasce com o tempo). **E8-2:** onda desenhada com a tangente de inclinação máxima âmbar (kA = 2,22, ⚠); `A = 7,07 cm`; `P̄ → 8 P̄ = 400 W` na coluna. Física: μ = 3,75 g/m, v = 81,65 m/s, ω = 754 rad/s (15.22); 15.63: μ = 0,750 g/m, ω = 942,5 rad/s.

### E9 · a formiga (alvos 20, 21)
- Corda de lado `y = 0,7 u cos(kx)` (escala ilustrativa) com a formiga (círculo com traços) na crista; seta azul `mg` e seta verde `a` para baixo; `ω²A = g` no canto. **E9-2:** medidor GEO: barra laranja `24,8 µm` (0,99 u) contra barra cinza `1 fio de cabelo (~70 µm)` (2,8 u) em (−7,0; −0,1) e (−7,0; −0,8). Física: F_T = 100 N, μ = 10,0 g/m, λ = 1,00 m ⇒ v = 100 m/s, f = 100 Hz, ω = 628,3 rad/s, A_mín = 24,8 µm; kA = 1,56·10⁻⁴.

### E10 · a cuba (alvos 22, 23, 24)
- **E10-1:** cuba de cima, faixa funda (esquerda) e faixa rasa sobre o vidro (direita), fronteira em x = −3,8; frentes laranja com 45° de incidência e 20,7° de refração, raio lima, normal âmbar tracejada. Escala `1 u = 3,0 cm` (λ₁ = 2,0 u, λ₂ = 1,0 u); frentes andando em **câmera lenta** (5 Hz). Física: v₁ = 0,30, v₂ = 0,15 m/s; sen θ₂ = 0,354 ⇒ θ₂ = 20,7°; θ_c = 30°.
- **E10-2:** esquema de A, O e B na mesma linha (A em x = −6,4; O em −4,6; B em −0,7): **posições horizontais esquemáticas** (d = 3,40 m real não cabe; chaves `d` e `2d`), eixo x vertical em O (amarelo tracejado), selo `ESCALA DE x AMPLIADA 50×`. Mínimos em 0,34 e 0,59 m, máximos em 0,48 e 0,69 m (raízes exatas 0,3407; 0,4829; 0,5928; 0,6860).
- **E10-3:** setas de amplitude no mínimo `a/d` e `a/2d` (diferença desenhada), gráfico I × r (1/r²) em (−6,4; −0,8) e fonte pontual `R = 7,5 m` em (−2,0; −0,4) com o raio de 2,49 m. Física: razão 9; r = 2,49 m; P = 78 W.

### E11 · ondas estacionárias (alvos 25, 26, 27)
- **E11-1:** três cordas presas (suportes hachurados) com os modos n = 1, 4, 5 em y = 2,6; 1,2; −0,2 (x de −6,6 a −2,4), nós GEO, ventres laranja; os modos **oscilam** (`y = A sen(nπx/L) cos(ω_n t)`, em câmera lenta com selo). `f₁ = 156 Hz`, `v = 249,6 m/s`, `F_T = 467 N`.
- **E11-2:** fixa à esquerda, anel livre à direita; três modos `l = λ/4, 3λ/4, 5λ/4` empilhados (n = 0, 1, 2) em y = 2,4; 1,0; −0,4; `ν = 0,125; 0,375; 0,625 Hz`; no gatilho E11-2.5 o pulso do E7-2 passa de novo e o cronômetro marca 8,0 s.
- **E11-3:** corda presa de 2,20 m no modo fundamental (A = 12,8 mm, selo `AMPLITUDE AMPLIADA`), seta violeta `v_y,máx = 9,00 m/s` no meio e seta verde `a_máx` no extremo (a_máx = 6,3·10³ m/s²).

### E12 · piano e afinação (alvos 28, 29)
- **E12-1:** corda de piano de 0,400 m (senoide fina, câmera lenta) e espectro de barras: harmônicos n·408 Hz, n = 1…24 laranja, depois cinza; limite `10 kHz` tracejado GEO em n = 24,5; as barras **nascem uma a uma**. Alturas ilustrativas (selo).
- **E12-2:** diapasão de 440 Hz (haste de aço) ao lado da corda; gráfico do batimento em (−6,8; 0,0): sinal `cos` com **envoltória** de período **0,5 s** (selo `FREQUÊNCIA REDUZIDA`), chave `0,5 s` entre máximos; o cursor percorre. Física: f_bat = 2 Hz; ΔF_T/F_T = 0,0091.

### E13 · dispersão (alvos 30, 31)
- **E13-1:** cadeia de 11 contas (a = 5,0 cm, chave `a`) em y = 2,6; painel ω × k em (−6,5; −1,2) com quadrado de 5,0 × 3,4 u: curva `ω = 2ω₀ sen(ka/2)` (ka 0…2π no eixo), teto tracejado `2ω₀`, tangente na origem (violeta, v) e, em **ka = 2π/3** (λ = 3a), a tangente (ciano, v_g) e a secante (âmbar, v_φ); a curva nasce com o cursor. Física: ω₀ = 20 rad/s, v = 1,0 m/s; v_g = 0,50; v_φ = 0,827 m/s; λ = 15 cm; k = 41,9 rad/m; ω = 34,6 rad/s. Cores: v_g ciano, v_φ âmbar (como no EP. 18).
- **E13-2:** mapa: tempestade (elipse violeta) em x = −6,2, praia em x = −1,2, chave `3 000 km`; ondulação `λ = 100 m` entre elas; no E13-2.2/.3 as cristas ultrapassam o grupo (grupo a v_φ/2); cronômetro vai de 0 a **5,6 dias** (selo `TEMPO ACELERADO`). Física: v_φ = 12,5 m/s, T = 8,0 s, v_g = 6,24 m/s, t = 4,8·10⁵ s.

### S1 e S2 (alvos 32, 33)
- S1: cartão da receita (H2) com as 13 etiquetas do A1 acendendo ✓ turquesa, cada uma com a ferramenta usada ao lado; faixa final `O MEIO MANDA NA VELOCIDADE · A FONTE MANDA NA FREQUÊNCIA`. `marca`: todas com ✓.
- S2: logo + `PRÓXIMO VÍDEO` + cartão `SUPERPOSIÇÃO E ONDAS ESTACIONÁRIAS`; prévia: dois pulsos de sinais opostos se cruzando e depois a corda com o poste (nós parados); caixa `INSCREVA-SE · SINO`; minicartão `DESAFIO: E SE OS DOIS PULSOS FOREM IGUAIS E PARA O MESMO LADO?`. `marca`: pulso a ~1/3 da corda, cartão e logo.

### 4.1 Origens, escalas e divergências conscientes (vale o alvo)

| Âncora | Origem(s) / posição |
|---|---|
| H1 | corda em x = −4,5; painel s × t em (1,0; −3,0) |
| E1-1 | painéis em (−6,8; 1,6) e (−6,8; −0,4) |
| E1-2 | painel em (−6,8; 1,0) |
| E3-2 | painel y(t) em (−6,4; −0,5) |
| E5-2 | painel s × t em (−3,7; −1,6) (**não** em (1,0; −3,0): a coluna começa em x = 0,6 e o painel não pode passar dela) |
| E7-1 | painéis em (−6,6; −1,0) e (−2,9; −1,0) |
| E8-1 | painel P × t em (−6,8; −0,6) |
| E9-2 | medidor em (−7,0; −0,1) e (−7,0; −0,8) (**não** à direita: a coluna ocupa) |
| E10-3 | gráfico I × r em (−6,4; −0,8); fonte pontual em (−2,0; −0,4) |
| E12-1 | espectro em (−6,8; −0,6) |
| E12-2 | gráfico do batimento em (−6,8; 0,0) |
| E13-1 | painel ω × k em (−6,5; −1,2) |

**Outras divergências**
1. **Textos reduzidos nos alvos** (vale a proposta, com sublinha quando não couber): E7-1 (as duas últimas linhas), E10-2 (a coluna é longa; sublinhas), E5-2 (a cadeia da integral).
2. **E10-2:** posições horizontais esquemáticas (A/O/B em −6,4/−4,6/−0,7) com a legenda de escala; a proposta citava `1 u = 0,40 m` (d = 8,5 u não cabe).
3. **Alvos que usam curvas ilustrativas:** H1 (parábola calibrada pelos números da proposta), E5-2 (só s₀ = 0), E12-1 (alturas), E12-2 (frequência da portadora), E13-1 (desenho da curva ω(k) sem escala nos eixos). No vídeo vale o §4.
4. **E1-2:** o alvo ilustra a tangente num ponto qualquer; no vídeo a tangente anda com o cursor.
5. **Selos** (E3, E4, E8-1, E9-1, E10-1, E11, E12, E13-2): honestos, GEO 14 px; nenhum selo de nível.
6. **Âncoras sem cartão DADOS** (de propósito, os dados vêm da âncora anterior): E3-2 (`(mesmos dados)` em uma linha), E4-2 (cartão do E4-1 mais as incertezas).
7. **Altura da coluna:** E7-1 e E10-2 passam de 8 sublinhas; use a rolagem do §4 (a 9ª sobe, ficam as 3 últimas).

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | parábola completa, seis marcas, pergunta escrita |
| 02 | A1 | as 13 etiquetas, as faixas e a seta |
| 03 | H2 | os quatro passos e as cinco ferramentas |
| 04–31 | E1-1 a E13-2 | última linha da âncora (rolagem: estado final) |
| 32 | S1 | todas as etiquetas com ✓ e a faixa |
| 33 | S2 | pulso a ~1/3 do caminho, cartão e logo |

## 5. Contas (o que a tela escreve)

A conta de cada linha é a da proposta §(b) (coluna), verificada em `verifica_24e1.py`. Cada degrau separado, na ordem, com o tempo no `pena_ordem_v1.txt`. Pontos de atenção:
- **E3-1/E3-2:** as duas fases ±π/3 aparecem, e a escolha (ẏ > 0 ⇒ sen φ < 0 ⇒ φ = −π/3) é mostrada; potência P̄ = 0,444 W.
- **E4-2:** `Δm/m = ΔF_T/F_T + 2Δt/t = 2,5 %`; sempre as duas contribuições separadas.
- **E5-1/E5-2:** a integral `∫ ds/√(g(s + s₀))` escrita inteira, com a primitiva `(2/√g)√(s + s₀)` entre colchetes e os limites substituídos.
- **E6-2:** ρ e τ **só como símbolos escritos** na tela; na voz são "o coeficiente de reflexão/transmissão".
- **E7-1:** as imagens: `y = y_mão(t − x/v) − y_mão(t − (40 − x)/v)` com os valores nos três pontos (11, 14, 17, 19, 20 m).
- **E8-2:** o ⚠ de `kA = 2,2` depois de `A = 7,07 cm`.
- **E10-2:** a aproximação `Δr ≈ d − x²/4d` com a expansão passo a passo; a tabela dos quatro x (m = 1…4).
- **E11-1:** `F_T = μ v² = 7,50·10⁻³ · (249,6)² = 467 N` e a conferência pela raiz.
- **E13-1:** `cos(ka/2) = 1/2 ⇒ ka/2 = π/3 ⇒ k = 2π/3a ⇒ λ = 2π/k = 3a = 15 cm`.

## 6. QA (rode `qa91.py`, `qa_emendas91.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II. Retícula em x = 960 ± 120n px, erro ≤ 1 px. Origens conforme §4/§4.1 (`grade_v1.txt`). Nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 154 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`). `gatilhos_v1.txt` com o tempo estimado (3 p/s). Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada âncora). Sublinhas sem negrito próprio disparam com a linha-mãe |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho. `FLASH POR QUADRO` = 0. Nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`), ± 1 % | H1: t(s) = 0,64; 0,90; 1,11; 1,28; 1,43; 1,56 s; E1: λ = 0,280 m, T = 0,0360 s; E2: v = 222,2 m/s; E3: v = 10 m/s, λ = 2,0 m; E4: v = 77,24 m/s, tempo 0,0492 s; E5: t = 1,05 s (com massa) e 1,565 s (sem massa), a = g/2; E6: tempos 1 : 2 : ½, ρ, τ (−1/3, 2/3, 3/5, 8/5); E7: pico +3,0 cm em 14 m e vale −2,0 cm em 19 m em t = 2,6 s, 4l/v = 8,0 s; E8: P̄ = 0,223 W e 400 W, A = 7,07 cm; E9: A_mín = 24,8 µm; E10: θ₂ = 20,7°, mínimos 0,3407 e 0,5928, máximos 0,4829 e 0,6860 m, razão 9, r = 2,49 m; E11: f₁ = 156 Hz, F_T = 467 N, ν = 0,125; 0,375; 0,625 Hz, A = 12,8 mm; E12: f₁ = 408 Hz, 24 harmônicos, 0,91 %; E13: λ = 15 cm, v_φ = 0,827 m/s, v_g = 0,50 m/s; mar: 5,6 dias |
| 6 | Gráficos | curvas exatas (fórmulas do §4); nenhuma curva cortada na borda |
| 7 | Movimento (`tela_parada_v1.txt`) | listar todo trecho ≥ 6 s sem nenhum pixel mudando (meta: nenhum, fora o título e o CTA); % de tela parada **≤ 25 %**; curva nunca pronta no 1º quadro |
| 8 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s em cada emenda; ordem PH, PA, PE1–PE4, PS; duração total no `montagem_v1.txt` |
| 9 | Selos honestos | selos do §4 onde mandam; nenhum livro na tela; nenhum selo de nível |
| 10 | Cores | paleta do §4; "sen" na tela; Φ/φ conforme a proposta |
| 11 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos, unidades e etiquetas ≥ 14 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px; nenhum rótulo sobreposto a outro rótulo, curva ou seta |
| 12 | Alvos | 33 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte e traço não contam |
| 13 | Painéis × coluna | nenhum painel, medidor ou curva passa de x = 0,4 u (a coluna começa em 0,6) |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada":
- arquivos alterados;
- verificações e renders, com o resultado de cada portão;
- caminhos do preview, da prancha e dos relatórios;
- tempo de render por lote;
- limitações reais.

**No lugar do "Teste do arsenal":**
- se usou Three.js em algum aparato (qual, resolução, custo por quadro, alinhamento em px) ou se ficou tudo 2D;
- `git status --short` do início e do fim;
- se o padrão da Física II já estava no repositório ou veio da `referencia/`;
- o que você melhorou em relação aos alvos (§0.3).

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`, câmera em perspectiva ou em movimento.
- Animar a onda com fórmula aproximada quando o §4 dá a exata (E5: integral exata; E7: imagem exata; E13: ω(k) exata).
- Livro ou selo de nível na tela. Os vídeos anteriores do módulo **podem** ser citados pelo título (o H1/A1/S1 já fazem isso na fala; o A1 cita os cinco).
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando.
- `Text` com matemática (em linha mista, o símbolo vai em MathTex e só o texto em `txt()`); `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; ξ ou η; reescrever a fala.
- Reproduzir erros de gabarito de livro (o gabarito do Moysés confere com as nossas contas neste módulo; o da P9 do cap. 6 não foi conferido na página seguinte, vale o script).

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 13 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 33 comparações estiverem na prancha.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração passar pelo refino.
