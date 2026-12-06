# HANDOFF v2 · yt_0088 · FÍSICA II · EP. 16 · Energia, potência e intensidade de uma onda · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_24t3_handoff_v2_completo.zip`. **Substitui o handoff v1** (que não chegou a ser rodado): a v2 incorpora a auditoria externa do pacote v1 (bugs físicos dos alvos, divergências entre documentos, grade, paleta, sublinhas e pronúncia). Resumo das mudanças no fim (§10).
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração v2 (`referencia/fisica2_24t3_narracao_v2.md`, igual à fala da proposta v2 §(b)) só marca gatilhos e tempos. A voz só vem no HANDOFF FINAL, depois do preview aprovado e da narração refinada. Exceção: stills nativos 1920×1080 só para o QA (§6).
> **Números:** `yt_0088` · **FÍSICA II · EP. 16** (provisórios; irmãos: yt_0086 · EP. 14, yt_0087 · EP. 15, yt_0089 · EP. 17). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **16:34** de fala (2.984 palavras a 3 palavras/s, 80 gatilhos, 18 âncoras). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **nenhum.** Tudo é corda de contas vista de cima + gráficos 2D no Manim. O tubo do B5-1 é desenho 2D.
> **Leiaute com as lições do preview do EP. 15:** palco que ocupa a tela de cima a baixo, coluna com passo 1,0 u e tamanho único, mini-cartão só quando é assunto, onda sempre andando, nenhum rótulo duplicado. Os portões N1–N7 do §6 cobram isso, e os alvos v2 já passam neles.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0088_*`:
   - se não existe, crie `videos_longos/yt_0088_energia_potencia_intensidade/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0088_energia_potencia_intensidade/referencia/` só o que faltar.
4. **Padrão da Física II:** `assets/fisica2/` e a seção "Série Física II · Oscilações e Ondas" de `docs/padrao_video_longo.md` **já existem** no repositório. Use `aplicar_fundo_fisica2`. (Se por algum motivo não estiverem no seu checkout, não crie nada global: use `referencia/padrao_fisica2/fundo_oficial/fundo_fisica2_1920x1080.png` só dentro da unidade e anote.)
5. **Kit da série:** copie o kit de **`videos_longos/yt_0087_equacao_onda_cordas/`** (EP. 15, mesma bancada e mesmo leiaute): caneta, coluna, slot de cima com moldura, mini-cartão, painéis com cursor, corda de contas vista de cima com a mão, montagem e QA. Na falta de algo, `yt_0086_pulsos_ondas_progressivas/`. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa").
2. `referencia/fisica2_24t3_energia_potencia_intensidade_proposta_v2.md` §(b): âncoras, **Tela**, **Coluna**, **Palco** e fala. As convenções (notação, cores, palcos, coluna) estão na tabela do início do §(b).
3. `referencia/fisica2_24t3_gatilhos_v2.md` (+ `fonte/gatilhos_v2.json`): **tabela canônica negrito → gatilho** (80 linhas). Um negrito pode disparar uma linha da coluna, um evento de palco `.pN` ou os dois (`B3-4.2a + B3-4.p1`). Vale a tabela, não a contagem de linhas da proposta.
4. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**. 21 jpg 1920×1080, `00_folha_contato_v2.jpg` e o gerador `qa24t3.py` + `base24t3.py` (matplotlib em unidades do Manim, 1 u = 120 px; curvas e barras calculadas pelas fórmulas exatas do §3). Se proposta e `qa24t3.py` divergirem numa posição, **vale o `qa24t3.py`** (§4.1). Para rodar o gerador: `PARALLAX_REPO=<raiz do repo> python qa24t3.py <saida>` (o fundo é procurado em `../padrao_fisica2/fundo_oficial/` e em `assets/fisica2/`).
5. Proposta §(c): **matemática** (linhas 1–42), conferida em `referencia/verificacao/verifica_24t3.py` → `saida.txt` (sympy + numpy, **71/71 OK**).
6. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: fundo, paleta, cabeçalho, voz.
7. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| O que se fala, a ordem e o momento | narração v2 + tabela de gatilhos v2 |
| Aparência e posição | alvos v2 (`qa24t3.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0088_energia_potencia_intensidade/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB1`** (B1-1 a B1-3): calibra fundo, caneta, coluna em x = 0,6, slot de cima, corda em regime, painel P × t com cursor, pulso da bancada. Alvos 05–07.
   2. **`PB2`** (B2-1 a B2-4): painel de energia u(x), barras por conta, o pedaço que estica, o balanço. Alvos 08–12.
   3. **`PB3`** (B3-1 a B3-4): senoide, média, números da bancada com o medidor, alavancas e as quatro cordas. Alvos 13–17.
   4. **`PB4`** (B4-1, varal) e **`PB5`** (B5-1, tubo). Alvos 18–19.
   5. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2). Alvos 01–04, 20, 21.
   6. Por último: `montar.py`, `qa_emendas88.py`, `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real:** não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso de luz, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Corda viva:** sempre que a corda estiver na tela ela anda pela fórmula exata da âncora, em 1×. **Fora do H1 a corda já está em regime** (cheia de onda de ponta a ponta, sem frente visível, sem degrau). No H1 a mão **liga com envelope** (§3). "Congelar" (H.2, B2-3.p2, S2) é um gatilho explícito; fora dele, a corda anda.
   - **Relógio em 1×:** a onda do H1 anda em tempo real desde o primeiro quadro. O congelamento do H.2 acontece **no primeiro t ímpar ≥ 7,0 s depois do gatilho** (t é o tempo da onda, não o do vídeo): nesse instante as cristas estão em x = 1,0 e 3,0 m e a corda inteira já está em regime. Nada de salto no relógio nem câmera lenta.
   - **Gráfico nasce com o tempo ou com o cursor:** P × t traçado por cursor t junto com o filme; u(x) traçado por cursor x da mão para a direita e depois **andando com a onda**. Nada pronto no 1º quadro da âncora.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (corda do palco padrão, fórmula no slot de cima, painel de energia entre B2-1 e B2-3, mini-cartão dentro do B2-3) fica parado no mesmo lugar e não pisca.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de painéis, eixo da corda, mão, medidor, barras, postes e tubo em múltiplos de 0,25 u (1 u = 120 px); nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos 16 px; mini-cartão e legendas ≥ 14 px). **Coluna em tamanho único** (o do kit do EP. 15, equivalente ao 24 dos alvos): nunca encolher por escala; linha longa quebra em sublinha com o mesmo gatilho (§4.1).

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** contas (brancas com borda rosa), fio aço, a mão, o pedaço rosa em destaque, o triângulo Δx/Δy/Δs, o medidor `ENTREGUE PELA MÃO` (degraus nítidos), as barras de energia empilhadas (ciano embaixo, magenta em cima, cantos levemente arredondados), varal e postes, o tubo com as frentes planas, os mini-desenhos do S1, a emenda de cordas do S2.
- **Gráficos:** espessura e suavidade das curvas, eixos, marcas, a faixa constante do B3-2 (sen² + cos²), a área sombreada de um λ no B3-3, as setas `F_y` e `∂y/∂t` que mudam de tamanho na conta, o painel de barras das alavancas.
- **Animação:** easing, ritmo dos cursores, o congelar/descongelar do gancho, o esticão do pedaço no B2-2, a barrinha do balanço que enche e esvazia, as barras das alavancas crescendo, a amplitude caindo no varal.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos para respirar, sem sobreposição e sem sair da grade de 0,25 u nos elementos do §4.1.

O que **não** muda: física e números (§3), posições do §4.1, coluna em x = 0,6 com passo 1,0, paleta (§6, portão 9), ordem dos gatilhos, conta inteira na caneta e a lista do §8. Registre no relatório o que você melhorou.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 16,5 min, 960×540, 15 fps) | `renders/v1/yt_0088_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 21 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `ocupacao_v1.txt`, `sobreposicao_v1.txt`, `cores_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

(É o primeiro preview desta unidade, por isso `renders/v1/`; o "v2" é do pacote de produção.) `self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0088_energia_potencia_intensidade/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k88.py                   (kit: corda vista de cima com contas e ampliação; mão com envelope; senoide em regime;
                            pulso da bancada; barras de energia por conta; medidor ENTREGUE PELA MÃO; painel P × t
                            e painel u(x) com cursor; setas F_y e ∂y/∂t na conta; caneta, coluna, slot, mini-cartão)
  cena.py                  (PH, PA, PB1…PB5, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa88.py · qa_emendas88.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 16**
# ENERGIA, POTÊNCIA E INTENSIDADE DE UMA ONDA
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.4 Ondas mecânicas
modulo: 2.4-T3 (teoria)
referencia: Moysés vol. 2 §5.4 (p. 107–108); Sears vol. 2 §15.5 (p. 129–132; Ex. 15.4 e Teste da Seção 15.5)
3d_threejs: nenhum (corda vista de cima e gráficos 2D explicam melhor)
solido_3d: nenhum do arsenal Blender
valores: corda F_T = 2,0 N (e 8,0 N), μ = 2,0 kg/m, v = 1,0 m/s (2,0 m/s); mão f = 0,50 Hz, A = 5,0 cm, T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m; P_máx = 0,0493 W, P_méd = 0,0247 W, u_méd = 0,0247 J/m; vista de cima, mesa lisa
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

- **Corda (bancada da série, igual ao EP. 14 e 15):** deitada numa mesa lisa, **vista de cima**. F_T = 2,0 N, μ = 2,0 kg/m ⇒ v = 1,0 m/s. Corda de 8,0 N (B3-4.p3) ⇒ v = 2,0 m/s, λ = 4,0 m. Corda "longa": a onda sai pela direita, **sem reflexão**.
- **Mão e senoide:** y(x, t) = A cos(kx − ωt), A = 0,050 m, ω = π rad/s, k = π rad/m (2A no B3-4.p1; 2f ⇒ ω = 2π, λ = 1,0 m no B3-4.p2).
- **Envelope do H1 (só no H1 e no B2-3.p2, que repete o gancho):** y = A·e(τ)·cos(kx − ωt), τ = t − x/v, e = smoothstep de τ = −0,5 s a 1,5 s (0 antes, 1 depois). **Congela no primeiro t ímpar ≥ 7,0 s depois do gatilho H.2** (alvos 01 e 11: t = 7,0 s): cristas em x = 1,0 e 3,0 m, vales em 0, 2,0 e 4,0 m, corda inteira em regime ⇒ barras **zero exato** em todas as cristas e vales. (Em t = 5,0 s o vale de 4,0 m ainda estaria no envelope, com barra de 3 % do pico: reprovaria o portão 5.) O medidor do H1 é a integral da potência na mão com o mesmo envelope.
- **Potência e energia (exatas, em regime):** ∂y/∂t = ωA sen(kx − ωt); ∂y/∂x = −kA sen(kx − ωt).
  - P(x, t) = −F_T (∂y/∂x)(∂y/∂t) = μ v ω² A² sen²(kx − ωt) ≥ 0; **P_máx = 0,0493 W; P_méd = 0,0247 W**.
  - u_K = ½ μ (∂y/∂t)², u_U = ½ F_T (∂y/∂x)², **u_K = u_U em todo x e t**; u = μ(∂y/∂t)²; u_máx = 0,0493 J/m; u_méd = 0,0247 J/m; **P = v·u**.
  - **Barra de cada conta** (H1, B2-3.p2, S2): altura ∝ u da conta (ciano = u_K embaixo, magenta = u_U em cima, metades iguais); **zero exato nas contas da crista e do vale**, máxima no cruzamento por zero.
  - **Medidor da mão:** E(t) = ∫ P(0, t) dt = P_méd·t − (P_máx/4ω) sen(2ωt) ⇒ sobe em degraus, dois por batida, **0,0493 J por período** (= u_méd·λ).
- **Pulso da bancada (B1-3 e S2):** triângulo de 6,0 cm, meia-base 0,30 m (inclinação ±0,20), quinas arredondadas por janela triangular de 10 cm, a 1,0 m/s. Potência em x = 2,0 m: **dois patamares de 0,080 W** (rampas) com mergulho a **zero no bico**. No S2 o bico congela a **1,0 m da emenda** (x = −3,0 u no palco largo, sobre uma conta): barra zero no bico e duas rampas iguais.
- **Varal (B4-1, Sears Ex. 15.4):** μ = 0,250 kg/m, F_T = 36,0 N ⇒ v = 12,0 m/s; f = 2,00 Hz (ω = 4π rad/s), A = 0,075 m ⇒ P_máx = 2,66 W, P_méd = 1,33 W; A/10 ⇒ P_méd = 13,3 mW (barra cai para 1/100). λ = 6,0 m, 9 m entre postes.
- **Quatro cordas (B3-4.p4, Sears Teste 15.5):** todas iguais em μ e f = 10 Hz; (i) 10 N, 1,0 mm; (ii) 40 N, 1,0 mm; (iii) 10 N, 4,0 mm; (iv) 20 N, 2,0 mm. **λ ∝ v ∝ √F_T ⇒ λ na razão 1 : 2 : 1 : √2** (desenhe assim: o alvo 16 acabou de mostrar que 4F_T dobra v e λ). Barra ∝ √F_T·A² ⇒ 1 : 2 : 16 : 4√2 ≈ 5,66. Ordem iii > iv > ii > i.
- **Tubo (B5-1, números ilustrativos):** P_méd = 1,0 mW, S = 2,0 cm² ⇒ I = 5,0 W/m². Frentes planas, área constante, nada se espalhando.
- **Escalas de desenho** (legenda GEO 14 px em y = −3,1 sempre que a corda estiver na tela):
  - **Palco padrão:** corda de 4,0 m de x = −7,0 a −1,0 u (1,5 u/m), eixo y = 1,5, deslocamento 15 u/m ⇒ `VISTA DE CIMA · MESA LISA · DESLOCAMENTO AMPLIADO 10×`; 25 contas a cada 1/6 m (raio 0,09 u); mão = caixinha arredondada GEO à esquerda da primeira conta, sem encostar no anel dela.
  - **Palco largo (H1, B2-3.p2, S2):** corda de x = −6,0 a +6,0 (3 u/m), eixo y = 1,0, 15 u/m ⇒ `AMPLIADO 5×`; barras com base em y = −1,5, altura máxima 1,25 u (= 0,0493 J/m); no S2, 12,5 u por J/m (o pulso tem u até 0,080 J/m).
  - **Painel de energia u(x):** embaixo da corda, mesma escala horizontal, eixo em y = −1,5, 25 u por J/m.
  - **Painel P × t:** origem **(−7; −2,25)**, 1 u = 1 s, **25 u por W**; **no B1-3, 12,5 u por W** (0,080 W = 1,0 u); no B3-2, origem (−7; −2,5), altura 2,5 u, eixo P/P_máx.
  - **Varal:** postes em x = −7,0 e −1,0 (9 m ⇒ 2/3 u/m), deslocamento 20/3 u/m ⇒ `AMPLIADO 10×` exato.
  - **Barras P_méd das alavancas (B3-4):** painel embaixo da corda, base em y = −2,5, 0,35 u por unidade do original; barras em x = −6,0 (original, tracejada), −4,5, −3,0, −1,5. Quatro cordas: barras a partir de x = −1,25, 0,075 u por unidade.

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta v2 §(b). Pontos que mudam a implementação:

- **H1:** palco largo; mão liga com envelope; medidor ciano fino em x = −7,0, y de −1,5 a +0,5 (rótulo em duas linhas embaixo), sobe em degraus. **H.2 congela** (primeiro t ímpar ≥ 7,0 s) e as barras crescem do zero (0,6 s). H.3 anéis âmbar na crista x = 1,0 m (`u = 0`) e na conta em x = 1,5 m (`u MÁXIMO`). **H.p1** descongela: as barras andam com a onda; uma conta ganha seta âmbar dupla curta (só sobe e desce). Coluna centrada em (0; −2,6), uma linha por vez; H.4 `QUEM LEVA A ENERGIA NUMA ONDA?` sobe para (0; 3,05) e fica até o fim do H1 (alvo 01).
- **A1:** título padrão do template (logo, `BEM-VINDOS…`, `FÍSICA II · EP. 16` turquesa, título, `NESTE VÍDEO…`); some em ~3 s; retomada no palco padrão com anel âmbar numa conta (seta dupla âmbar à **esquerda** do anel, sem encostar nas vizinhas) e seta violeta `v`; coluna A.2–A.4 em quatro linhas (alvos 02, 03).
- **R1:** cartão `ENSINO MÉDIO` de x = 1,0 a 6,0 e y de −0,3 a 1,3 (centro (3,5; 0,5)), `ONDA TRANSPORTA ENERGIA, NÃO MATÉRIA`; R.2 `QUANTA? POR ONDE? EM QUE RITMO?` em GEO embaixo; o cartão encolhe para o **mini-cartão** (x de 4,5 a 7,5, topo −2,25, altura 1,25 u, texto ≥ 14 px) e sai no fim do R1 (alvo 04). Volta só no B2-3 para o ✓.
- **B1-1:** zoom sem escala (parábola `y = 0,09(u + 6,5)² − 0,9` em u de tela, x de −7,0 a −1,5), `PONTO x` (x em MathTex) em x = −4,0 com tracejada vertical; **B1-1.p1** F_T azul (1,6 u, para trás e para baixo, rótulo abaixo da ponta, longe da tracejada) e componentes `F_x` e `F_y` **com ponta de seta**; **B1-1.p2** triângulo com θ âmbar; `tg θ` **voa** do triângulo para a B1-1.2 (alvo 05). Legenda `TRECHO AMPLIADO, SEM ESCALA`.
- **B1-2:** palco padrão em regime; conta em x = 1,5 m com anel âmbar; **B1-2.p1** setas verticais na conta, azul `F_y` e violeta `∂y/∂t`, pela fórmula exata, com rótulos sem encostar em contas vizinhas (folga ≥ 12 px); setinha ciano `P` para a direita, comprimento ∝ P, **nunca para a esquerda**; painel P × t (origem (−7; −2,25)) traçado pelo cursor. B1-2.3 ganha moldura e sobe para o **slot de cima** (centro y = 2,8), onde fica até o fim do B1-3 (alvo 06).
- **B1-3:** a mão sai, a corda fica reta e o pulso entra pela esquerda; anel âmbar em x = 2,0 m; o painel (12,5 u/W) traça os dois patamares de 0,080 W e o zero do bico; rótulo `0,080 W` (alvo 07, still com o bico em x = 2,15 m). A coluna (6 linhas: B1-3.1, B1-3.2, B1-3.3, B1-3.4 em duas sublinhas, B1-3.5) sobe ao passar de 5; no alvo aparecem as 4 últimas.
- **B2-1:** a mão volta; pedaço rosa de x = 1,5 a 1,67 m com chave `Δx` logo acima (y = 2,5) e `Δm = μΔx` ao lado da chave; **B2-1.p1** o painel de energia nasce embaixo (eixo −1,5) e o cursor x traça u_K(x) ciano; depois a curva anda com a onda (alvo 08).
- **B2-2:** zoom sem escala com o desenho centrado em (−4,0; 0,5): pedaço inclinado `Δs` (GEO), catetos `Δx` GEO e `Δy` laranja, F_T azul nas duas pontas (as duas rotuladas); repouso tracejado 0,75 u abaixo, rotulado só `EM REPOUSO: Δx` (sem `Δx` duplicado); **B2-2.p1** o pedaço estica (1,0 s); nota `√(1 + ε) ≈ 1 + ε/2` em MathTex GEO ≥ 16 px à direita da B2-2.3; a coluna sobe a partir da 6ª linha (no alvo, B2-2.2 a B2-2.6) (alvo 09).
- **B2-3:** palco padrão + painel; **B2-3.p1** u_U magenta tracejado por cima do u_K (coincidem); B2-3.3 curva branca u (o dobro); B2-3.4 escreve os três membros na coluna e só `P = v·u` emoldurada vai ao slot de cima; o mini-cartão volta com ✓ turquesa (alvo 10); **B2-3.p2** a tela vai para o palco largo do gancho congelado (envelope, t = 7,0 s, **com a mão**), slot `P = v·u` centrado em x = 0, barras e anéis, legenda `NA CRISTA: CONTA PARADA E CORDA DEITADA`, mini-cartão ainda lá (alvo 11). O mini-cartão sai no fim do B2-3.
- **B2-4:** pedaço rosa de x = 1,0 a 1,5 m com tracejadas rotuladas `x` e `x + Δx` (MathTex, y = 2,55); `P(x)` entrando e `P(x + Δx)` saindo (setas ciano horizontais, comprimento ao vivo); barrinha branca `ENERGIA DO PEDAÇO` (rótulo ≥ 14 px) em (−2,25; −2,25) que enche e esvazia com u do pedaço (alvo 12).
- **B3-1:** palco padrão; painel P × t **vazio esperando** (origem (−7; −2,25)) enquanto a coluna faz a conta inteira (7 linhas com as sublinhas; sobe); B3-1.5 emoldurada (moldura justa) vai ao slot (alvo 13).
- **B3-2:** corda com eixo em y = 2,0, **anel ciano** na conta da mão (x = 0) sem encostar na mão, `P NA MÃO (x = 0)`; painel embaixo, origem (−7; −2,5), altura 2,5 u, eixo `P/P_máx` com marcas `1` e `½`. **B3-2.p1** cursor traça sen²(ωt) ciano com chave violeta `T = 2,0 s`; **B3-2.p2** cos² GEO tracejado por cima, faixa constante em branco fino; B3-2.5 linha tracejada branca na metade, rotulada `½`, e a fórmula de P_méd substitui a do slot. Legenda de ampliação em y = −3,1 (alvo 14).
- **B3-3:** palco padrão + painel de energia com u(x) (eixo termina em −0,75, `x` em −0,55); medidor em **x = 0,0** (y de −1,5 a 0,5, rótulo em duas linhas acima); **B3-3.p1** chave lima `λ = 2,0 m`, área de um λ sombreada (branco 15 %) com `0,0493 J` embaixo do eixo (y = −2,05) e um degrau duplo do medidor marcado por dois traços brancos e uma chave à esquerda com o mesmo `0,0493 J` (alvo 15).
- **B3-4:** três momentos curtos (p1 2A, p2 2f, p3 8,0 N); em cada um uma barra nova no painel de barras embaixo da corda (×4, ×4, ×2, com o fator no topo; a original tracejada fica). No p3, `F_T = 8,0 N` e `u_méd IGUAL · ANDA 2× MAIS RÁPIDO` em MathTex no alto, **uma vez só** (a legenda de ampliação não repete a tensão). B3-4.1 troca a fórmula do slot para a forma com √(μF_T) (alvo 16). **B3-4.p4** a corda e o painel saem e entram as quatro cordinhas (amplitude em escala, **λ ∝ √F_T**, rótulos de F_T azul e A laranja); depois da pausa cada uma ganha a barra com o fator `1×, 2×, 16×, 5,7×`; slot continua; coluna em x = 0,6 com B3-4.4 e B3-4.5 (romanos em `\mathrm`) (alvo 17).
- **B4-1:** **B4-1.p1** varal entre postes em x = −7,0 e −1,0, corda no eixo y = 1,0, senoide andando (`AMPLIADO 10×`); rótulos `μ`, `F_T`, `f`, `A` em y = −0,25 e −1,0; medidor `P_méd` em x = −0,5 (y de −2,5 a −0,5); **B4-1.p2** a amplitude cai suavemente para 1/10 (2 s), a curva de antes fica tracejada apagada e a barra vai a 1/100 (alvo 18). Legenda `VARAL LONGO (9 m À MOSTRA) · DESLOCAMENTO AMPLIADO 10×`.
- **B5-1:** corda encolhida (x de −7,0 a −3,0, eixo 1,5, **com as contas**) com anel e seta ciano `P_méd`; **B5-1.p1** tubo embaixo da corda (x de −6,5 a −2,5, y de −2,5 a −1,0), frentes planas como elipses brancas finas paralelas à seção, andando para a direita; seção `S` GEO em x = −3,5 e seta ciano `I` (alvo 19). Legenda `TUBO: FRENTES PLANAS, ÁREA CONSTANTE`.
- **S1:** três linhas em x = −2,75 (y = 1,5; 0,0; −1,5) com mini-desenhos animados à esquerda: ponto no cruzamento descendente com `F_y` e `∂y/∂t` **as duas para cima** (P > 0); painel u_K = u_U andando; corda com a mão, a chave λ e o medidor (alvo 20).
- **S2:** palco largo com corda fina (x −6 a 0) emendada numa grossa (0 a 6, contas maiores, borda mais grossa); o pulso da bancada vem pela fina e **congela** com o bico a 1,0 m da emenda (x = −3,0 u), barras embaixo; `PRÓXIMO VÍDEO · REFLEXÃO, TRANSMISSÃO E ONDAS EM 2D` turquesa em (0; 2,75); pergunta em (0; −2,4) (alvo 21).

### 4.1 Posições que valem (alvo prevalece sobre a proposta)

| Âncora | Posição |
|---|---|
| H1, B2-3.p2, S2 | palco largo: x de −6,0 a 6,0, eixo y = 1,0; barras com base em y = −1,5; medidor do H1 em x = −7,0 (y −1,5 a 0,5); slot do B2-3.p2 centrado em x = 0 |
| A1, R1, B1-2, B1-3, B2-1, B2-3, B2-4, B3-1, B3-3, B3-4 | palco padrão: x de −7,0 a −1,0, eixo y = 1,5 |
| Painel P × t | origem (−7; −2,25); no B3-2 corda com eixo y = 2,0 e painel (−7; −2,5), altura 2,5 u |
| Painel u(x) | eixo em y = −1,5, alinhado com a corda |
| R1 | cartão x de 1,0 a 6,0, y de −0,3 a 1,3 |
| Mini-cartão | x de 4,5 a 7,5, topo −2,25, altura 1,25 u (só R1 e B2-3) |
| B1-1 | parábola de x = −7,0 a −1,5; ponto em x = −4,0 |
| B2-1 | chave Δx em y = 2,5 |
| B2-2 | desenho centrado em (−4,0; 0,5) (pé do pedaço em (−6,0; −0,25)); repouso em y = −1,0 |
| B2-4 | barrinha em (−2,25; −2,25), 0,25 × 1,5 u |
| B3-3 | medidor em x = 0,0 (y −1,5 a 0,5); eixo do painel até −0,75; `0,0493 J` da área em y = −2,05 |
| B3-4 | painel de barras com base y = −2,5, barras em x = −6,0; −4,5; −3,0; −1,5 |
| B3-4.p4 | cordinhas de x = −6,5 a −2,75, eixos em y = 1,5; 0,35; −0,8; −1,95; barras a partir de x = −1,25 |
| B4-1 | postes em x = −7,0 e −1,0; corda y = 1,0; rótulos y = −0,25 e −1,0; medidor x = −0,5 |
| B5-1 | corda x de −7,0 a −3,0; tubo x de −6,5 a −2,5, y de −2,5 a −1,0 |
| S1 | linhas em x = −2,75, y = 1,5; 0,0; −1,5; mini-desenhos de x = −7,25 a −3,75 |
| S2 | cartão PRÓXIMO VÍDEO em (0; 2,75); pergunta em (0; −2,4); bico em x = −3,0 |
| Coluna | x = 0,6; linhas em 2,0; 1,0; 0,0; −1,0; −2,0. Com o slot de cima ocupado (centro y = 2,8): 1,6; 0,6; −0,4; −1,4; −2,4. Mais de 5 linhas: a coluna sobe (o alvo mostra as últimas que cabem) |
| Slot de cima | B1-2.3 → fim do B1-3; B2-3.4 → fim do B2-4; B3-1.5 → B3-2.5 (troca) → B3-4.1 (troca) → fim do B3-4 |

**Sublinhas** (mesmo gatilho; a seguinte desce um passo da coluna): B1-3.4, B2-2.4, B2-3.1, B2-3.2, B2-3.4, B2-4.3, B2-4.4, B3-1.3, B3-3.3, B3-3.5, B3-4.1, B4-1.2, B4-1.3, B5-1.3, e qualquer outra linha que passar de x = 7,6 u em 1080p no tamanho único. O gerador dos alvos avisa no terminal quando uma linha passa de 7,6 u (os alvos v2 não têm nenhuma).

### 4.2 Gatilhos e instantes
- **Gatilhos:** use a tabela de `referencia/fisica2_24t3_gatilhos_v2.md` (80 linhas, negrito → `X.n` e/ou `X.pN`). O instante estimado de cada gatilho = início da frase em negrito na contagem a 3 p/s; grave em `ancoras.json` e em `gatilhos_v1.txt`. Novidade da v2: B3-4.2 nasce em duas metades na mesma linha, `2A → ×4` no gatilho `B3-4.2a + B3-4.p1` e `· 2f → ×4` no `B3-4.2b + B3-4.p2`.
- **Alvos (`self.marca`):**

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | congelado (t = 7,0 s), H.3 escrita (barras e anéis), antes do H.p1 |
| 02 | A1 | título |
| 03 | A1 | retomada completa (A.4) |
| 04 | R1 | cartão grande completo com R.2, antes de encolher |
| 05–07 | B1-1 a B1-3 | última linha (07 com o bico em x = 2,15 m) |
| 08, 09 | B2-1, B2-2 | última linha |
| 10 | B2-3 | B2-3.4 com o ✓, antes do B2-3.p2 |
| 11 | B2-3 | gancho congelado do B2-3.p2 (t = 7,0 s, com a mão e o mini-cartão) |
| 12 | B2-4 | última linha |
| 13–15 | B3-1 a B3-3 | última linha |
| 16 | B3-4 | B3-4.3 (corda de 8,0 N, três barras novas), antes do B3-4.p4 |
| 17 | B3-4 | quatro cordas com barras, B3-4.5 |
| 18, 19 | B4-1, B5-1 | última linha (18 depois do B4-1.p2) |
| 20 | S1 | as três linhas |
| 21 | S2 | cartão + pergunta, pulso congelado |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta v2 §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.1 → 1.4:** `F_y = −F_T sen θ` → `sen θ ≈ tg θ = ∂y/∂x` (tg θ voa do triângulo) → `F_y = −F_T ∂y/∂x` → números do erro (0,196, 2 %).
- **B1-2.1 → 2.4:** `P = F_y v_y` → `v_y = ∂y/∂t` → `P(x, t) = −F_T (∂y/∂x)(∂y/∂t)` (glyph map substituindo F_y e v_y) → `P = 0 onde…`.
- **B1-3.1 → 3.5:** `y = f(x − vt)` → as duas derivadas com a regra da cadeia → `∂y/∂t = −v ∂y/∂x` → `P = −F_T(∂y/∂x)(−v ∂y/∂x)` / `= F_T v (∂y/∂x)² ≥ 0` (glyph map, os dois menos se cancelando) → rampa `2,0·1,0·(0,20)² = 0,080 W`.
- **B2-1.1 → 1.3:** Δm → ΔK → `u_K = ΔK/Δx` (Δx some por glyph map).
- **B2-2.1 → 2.6:** Pitágoras → Δx para fora da raiz → aproximação com a nota ε → `ΔU = F_T(Δs − Δx)` / `= ½ F_T (∂y/∂x)² Δx` → `u_U` → números (`√1,04 = 1,0198`).
- **B2-3.1 → 3.4:** ∂y/∂x trocado por `−(1/v)∂y/∂t` → `F_T/v² = μ` → `u_U = u_K` → `u = μ(∂y/∂t)²` → `P = F_T v(∂y/∂x)²` / `= μ v (∂y/∂t)² = v·u` (três membros na coluna; `P = v·u` sobe ao slot).
- **B2-4.1 → 4.4:** frase → balanço com Δt e Δx → `÷ ΔxΔt, Δ → 0:` / `∂u/∂t = −∂P/∂x` → `u = u(x − vt), P = v·u` / `⇒ ∂u/∂t = −v u′ = −∂P/∂x ✓`.
- **B3-1.1 → 1.5:** y → ∂y/∂x e ∂y/∂t (k lima e ω violeta também dentro do seno) → `P = −F_T(−kA sen)(ωA sen)` / `= F_T kωA² sen²(kx − ωt)` → `F_T k = μv²·ω/v = μvω` → P(x, t) emoldurada.
- **B3-2.1 → 2.5:** P na mão → P_máx → `sen² + cos² = 1` com as médias → `⟨sen²⟩ = ½` → P_méd emoldurada.
- **B3-3.1 → 3.5:** μv → ω²A² com `π²·(0,050)²` → `P_máx = 2,0·0,0247 = 0,0493 W` / `P_méd = 0,0247 W` → `u_méd = 0,0247 J/m` → `UMA BATIDA: P_méd·T = 0,0493 J` / `= u_méd·λ`. **Na tela sempre 3 algarismos** (0,0493 e 0,0247): com 0,025 e 0,049 a conta 0,025 × 2,0 daria 0,050.
- **B3-4.1 → 4.5:** `μv = √(μF_T)` (slot troca) → `2A → ×4` (2a) `· 2f → ×4` (2b) → `4F_T → v×2 → ×2` → razões `1 · 2 · 16 · 4√2 ≈ 5,7` → ordem.
- **B4-1.1 → 1.5:** v com `√(36,0/0,250) = √144` → `μv = 3,00 kg/s` / `ω = 4π rad/s` → `P_máx = 3,00·(4π)²·(0,075)²` / `= 3,00·157,9·0,005625 = 2,66 W` (**157,9**, não 158, que daria 2,67) → P_méd → A/10.
- **B5-1.1 → 1.5:** frase → definição I = P_méd/S → números com a conversão de cm² (sublinha) → I = 5,0 W/m² → `I ∝ A²ω²`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): tg θ do triângulo (B1-1.2), Δx da chave (B2-1.1), Δx/Δy/Δs do triângulo (B2-2.1), os números do varal (B4-1.1), `0,0493 J` da área para a B3-3.5.

## 6. QA (rode `qa88.py`, `qa_emendas88.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `aplicar_fundo_fisica2`; retícula em x = 960 ± 120n px (erro ≤ 1 px); posições do §4.1 em múltiplos de 0,25 u (`grade_v1.txt`); nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 80 gatilhos ↔ tabela v2, na ordem; `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | período de uma conta 2,000 s (± 0,5 %), λ medido 2,00 m (4,00 m na de 8,0 N; 1,00 m no 2f); P × t: pico 0,0493 W e média 0,0247 W (± 1 %), nunca negativo; escala do B1-3 = 12,5 u/W; u_K = u_U ponto a ponto (≤ 1 %); barras zero (< 2 %) nas contas de crista e vale no congelamento do H1 e do B2-3.p2 (t ímpar ≥ 7,0 s); medidor do H1/B3-3 com 0,0493 J por período (± 1 %); B1-3: patamar 0,080 W (± 3 %) e zero no bico; S2: barra zero no bico, rampas iguais (± 2 %), bico a 1,00 m da emenda; B3-4: barras 4,0×, 4,0×, 2,0×; quatro cordas: λ 1 : 2 : 1 : 1,41 e barras 1 : 2 : 16 : 5,66; varal: barra final 1/100; ampliação exatamente 10× / 5× conforme o palco (varal 10×) |
| 6 | Gráficos | curvas dos painéis passam pelas fórmulas (≤ 2 px); tudo traçado por cursor; u(x) alinhado com a corda (picos nos cruzamentos por zero, ≤ 2 px) |
| 7 | Emendas | `SOBREPOSIÇÃO NA EMENDA` = 0; ≤ 1 px entre lotes; prancha ±0,5 s; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |
| 8 | Ensino médio | só 2 menções: cartão do R1 e ✓ do B2-3.4; sem selo de ensino superior; nenhum livro na tela; nenhuma numeração interna de módulo na tela |
| 9 | Cores (`cores_v1.txt`) | y, A laranja; v, ∂y/∂t, ω, f, T violeta; F_T, F_y azul; μ, Δm rosa; λ, k lima (também dentro de `sen(kx − ωt)`); θ âmbar; P, P_máx, P_méd, I, u_K ciano `#35D9FF` (só o símbolo e o subscrito); u_U magenta `#EA63FF`; u, u_méd branco; Δx, Δs, S, chaves GEO; **x, t, ∂, números, unidades, parênteses, radicais e operadores brancos `#F5F7FF`**; "sen", "tg" (nunca "sin", "tan"); nenhum `_` literal em texto (subscrito sempre em MathTex) |
| 10 | Tamanhos e alvos | altura do MathTex da coluna igual no vídeo inteiro (± 2 %); texto ≥ 18 px (eixos 16; legendas e mini-cartão ≥ 14); nada além de x = 7,6 u; 21 comparações still × alvo com desvio ≤ 0,1 u nos elementos principais (fonte/traço não contam) |
| N1 | Ocupação | por script, em todas as âncoras com palco: bbox do conteúdo cobre y de ≤ −1,8 u a ≥ +1,8 u. Exceções: A1 (título e retomada de ~30 s), R1 e S2. `ocupacao_v1.txt` |
| N2 | Grade | origens de painéis, eixo da corda, mão, medidor, barras, postes e tubo em múltiplos de 0,25 u (≤ 1 px a 1080p); `grade_v1.txt` |
| N3 | Sobreposição | folga ≥ 12 px entre quaisquer duas caixas de texto/seta/conta; **rótulo duplicado = 0** (mesmo texto duas vezes na mesma cena, inclusive na legenda); `sobreposicao_v1.txt` |
| N4 | Onda sempre em cena | em todo trecho de fala com corda, deslocamento > 1 px em todo quadro, fora dos congelamentos explícitos (H.2–H.p1, B2-3.p2, S2) |
| N5 | Mini-cartão | aparece só no R1 e no B2-3 (log de quadros) |
| N6 | Tela parada | `tela_parada_v1.txt`: trechos ≥ 4 s sem pixel mudando = 0 (exceto título e pergunta final); % parado informativo |
| N7 | Alvos | comparação still × alvo nos 21 alvos v2 (desvio ≤ 0,1 u nos elementos principais) |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais; `git status --short` do início e do fim; de onde veio o kit (yt_0087, yt_0086 ou desenhado aqui); o que você melhorou com a liberdade de acabamento. **No lugar do "Teste do arsenal":** "sem Three.js nem sólido do arsenal neste vídeo".

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios (copie o kit).
- Fundo violeta, `papel(ax)` do Cálculo fora de painel, fundo animado.
- Three.js, `ThreeDScene`, Blender, `Solido3D`; câmera passeando.
- Corda pendurada, reflexão na ponta direita (a emenda do S2 é só a prévia, congelada antes de chegar), onda se espalhando, **1/r²**, cuba, decibéis, impedância (o nome e a letra Z ficam para o EP. 17).
- Mini-cartão fora do R1/B2-3; selo de ensino superior; citar livro na tela.
- Frente de onda visível ou degrau de velocidade fora do H1; congelar o H1 em t = 5,0 s.
- Seta de potência apontando para trás; barra de energia diferente de zero na crista; quatro cordas com o mesmo λ.
- Encolher texto para caber; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- Efeitos novos (brilho, partícula, sombra, glow).

## 9. Condição de parada
Preview `renders/v1/yt_0088_preview_v1_540p15.mp4` montado, todos os portões (1–10 e N1–N7) rodados com resultado no relatório, prancha das 21 comparações gerada. **Pare aí:** sem voz, 1080p nem entrega. O Kaio avalia o preview e só depois vem a narração refinada e o HANDOFF FINAL.

## 10. O que mudou da v1 para a v2 (auditoria externa filtrada)
- **Física dos alvos:** quatro cordas com λ ∝ √F_T; gancho congelado em t = 7,0 s (em 5,0 s um vale ficava com barra de 3 %); S2 com o pulso da bancada a 1,0 m da emenda; S1 com F_y e ∂y/∂t no cruzamento por zero (na crista os dois são zero).
- **Números na tela:** 3 algarismos no B3-3 (0,0493 / 0,0247); `157,9` no varal; B2-4.4 na forma `u = u(x − vt), P = v·u ⇒ ∂u/∂t = −v u′ = −∂P/∂x`.
- **Documentos alinhados:** tubo do B5-1 embaixo da corda; painel do B1-3 em 12,5 u/W; parábola do B1-1 com o −0,9; cartão do R1 em (3,5; 0,5); desenho do B2-2 em (−4,0; 0,5).
- **Grade e leiaute:** tudo em múltiplos de 0,25 u (P × t em −2,25, B3-2 em −2,5, medidor do B3-3 em 0,0, barrinha do B2-4 em −2,25, postes em −7,0/−1,0); mini-cartão maior e legível; colisão eixo × medidor do B3-3 resolvida; barras das alavancas num painel embaixo da corda; S1 ocupando a tela; rótulo duplicado do B3-4 removido.
- **Paleta:** números, operadores, unidades, x e t brancos; Δs GEO; k e ω coloridos dentro do seno.
- **Coluna:** tamanho único; lista de sublinhas ampliada; passos intermediários e rótulos que faltavam (Δm, F_T, x e x + Δx, medidor do varal).
- **Narração v2 / gatilhos v2:** "onda da torcida no estádio"; "pequeno led indicador"; "o ângulo téta" uma vez; miliwatts e milijoules; menos leitura de símbolos no B3-1, B3-2, S1, B4-1 e B2-4; `[short pause]` e `[excited]` na resolução do gancho; B3-4.2 dividida em 2a/2b. Continua com 80 gatilhos; 2.984 palavras ≈ 16:34.
- **Verificação:** 71/71 (5 checagens novas da auditoria).
