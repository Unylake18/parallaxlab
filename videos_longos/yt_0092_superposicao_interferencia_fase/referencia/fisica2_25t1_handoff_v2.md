# HANDOFF v2 · yt_0092 · FÍSICA II · EP. 20 · Superposição, interferência e diferença de fase · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_25t1_handoff_v2_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração v2 (`referencia/fisica2_25t1_narracao_v2.md`, igual à fala da proposta v2 §(b)) só serve para marcar gatilhos e tempos. A voz vem no HANDOFF FINAL, depois do preview aprovado e da narração refinada. Exceção: stills nativos 1920×1080 só para o QA (§6).
> **Números:** `yt_0092` · **FÍSICA II · EP. 20** (provisórios; irmãos: 2.4-T5 = yt_0090 · EP. 18, 2.4-E1 = yt_0091 · EP. 19, 2.5-T2 = yt_0093 · EP. 21). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **17:23** de fala (3.130 palavras a 3 palavras/s, **98 gatilhos**, 14 âncoras). É estimativa, **não** alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D / 2D / 2,5D (decisão do Kaio, 2026-12-06): quem decide é o Claude Code.** O plano base é uma cena Three.js (campo de altura da cuba, três boias) no H1 e no S1, e o resto em Manim 2D. Mas, em **qualquer** âncora, escolha o que explicar melhor e ficar mais bonito (3D com câmera, 2D ou 2,5D, por exemplo a cuba com perspectiva leve e o mapa de intensidade como superfície inclinada) e **tente melhorar tudo**, desde que física, números, posições do §4.1 e gatilhos fiquem iguais e o alinhamento 3D × Manim seja ≤ 2 px. Registre no relatório cada âncora em que você trocou a técnica e por quê.
> **O que mudou da v1 para a v2:** só a narração (refino filtrado, +9 %: explicações do k, do cosseno de metade da diferença com o losango, do alerta do 4 × 2, hipérbole, alto-falantes, ponteiros do B4-1, modelo simples do fone) e três correções de fala nos gatilhos (B3-2 "intensidade quatro, subindo o dobro"; B4-1 "gramas por metro" e "quase dez watts"; sem "delta" falado). Os 98 gatilhos continuam na mesma ordem e a tela é a mesma. Leia `referencia/fisica2_25t1_refino_filtro_v2.md`.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0092_*`:
   - se não existe, crie `videos_longos/yt_0092_superposicao_interferencia_fase/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0092_superposicao_interferencia_fase/referencia/` só o que faltar.
4. **Padrão da Física II:** `assets/fisica2/` e a seção "Série Física II · Oscilações e Ondas" de `docs/padrao_video_longo.md` devem existir (use `aplicar_fundo_fisica2`). Só se tiverem sumido, use `referencia/padrao_fisica2/fundo_oficial/` dentro da unidade e anote. Nunca crie nada global.
5. **Kit da série (copie; não altere as unidades de origem):**
   - cuba de ondas vista de cima, caneta, coluna, mini-cartão ENSINO MÉDIO, painéis com cursor, tabela: parta do **yt_0089** (EP. 17) se existir; senão do **yt_0087**.
   - fasores/losango e gráfico da boia: parta do **yt_0074** (EP. 02, soma de MHS) se existir.
   - **Three.js:** o "campo de altura" da cuba do **yt_0089** (`threejs/`); senão `videos_longos/yt_0016_sistemas_momento/threejs/` (ou `yt_0015_momento_impulso/threejs/`): render por quadro com câmera controlada + `timeline.json`.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", Three.js).
2. `referencia/fisica2_25t1_superposicao_interferencia_fase_proposta_v2.md` §(b): âncoras, **Tela**, **Coluna** (o texto exato de cada linha), **Palco** e fala; §(c): matemática.
3. `referencia/fisica2_25t1_gatilhos_v2.md` (+ `.json`): **tabela canônica negrito → gatilho** (98 linhas). Um negrito pode disparar uma linha da coluna (`B2-1.3`), um evento de palco (`B2-1.p2`) ou os dois (`B2-1.3 + B2-1.p2`).
4. `referencia/quadros_alvo_v1/`: **posição, tamanho e cor**. 17 jpg 1920×1080, `00_folha_contato_v1.jpg`, o gerador `qa25t1.py` + `base25.py` (matplotlib em unidades do Manim, curvas pelas fórmulas exatas) e `divergencias_conscientes.md`. Se proposta e `qa25t1.py` divergirem numa **posição**, vale o `qa25t1.py` (§4.1). Se divergirem no **texto** de uma linha da coluna, vale a proposta (alguns alvos abreviam). O quadro 01 é amostra em mplot3d do que o Three.js faz.
5. Proposta §(c): **matemática**, conferida em `referencia/verificacao/verifica_25t1.py` → `saida.txt` (sympy + numpy + scipy, **39/39**).
6. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: fundo, paleta, cabeçalho.
7. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §(c) |
| Texto da coluna | proposta §(b) |
| O que se fala, a ordem e o momento | narração v2 + tabela de gatilhos v2 |
| Aparência e posição | alvos v1 (`qa25t1.py`) |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0092_superposicao_interferencia_fase/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`PB1`** (B1-1, B1-2): cuba-esquema com `F₁`, `F₂`, boia X; gráfico da boia com atraso; tabela de cinco linhas coluna a coluna. Alvos 05, 06.
   2. **`PB2`** (B2-1, B2-2, B2-3): soma → produto (glyph map), ponteiros e losango, fileira de boias, escada 4-3-2-1-0, mapa de intensidade, hipérboles, longe das fontes (Young, alto-falantes). Alvos 07–11.
   3. **`PB3`** (B3-1, B3-2): média de `4cos²(δ/2)`, áreas deslocadas, setas de fluxo; fontes defasadas. Alvos 12, 13.
   4. **`PB4`** (B4-1, B4-2): fio de aço (Problema 6 do Moysés), triângulo de fasores; fone de cancelamento. Alvos 14, 15.
   5. **`T3D`** (Three.js: cuba com três boias) + **H1** e **S1**. Alvos 01, 16.
   6. **`PA`** (A1, R1) e **`PS`** (S2). Alvos 02, 03, 04, 17.
   7. Por último: `montar.py`, `qa_emendas92.py`, `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** H1, A1, R1, B1-1, B1-2, B2-1, B2-2, B2-3, B3-1, B3-2, B4-1, B4-2, S1, S2.

   Lote reprovado: corrija só esse lote. **Bloqueio real** (por exemplo, Three.js sem Chromium): não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, bloom, partícula, sombra projetada, reflexo, câmera passeando, fundo animado.
4. **Movimento:** vem só da física ou do gatilho, mas a tela **não fica parada**.
   - **Água viva:** na cuba (Manim ou Three.js), as frentes andam na velocidade da cena: câmera lenta 10× indicada na legenda (0,30 m/s real ⇒ 0,030 m/s na tela; a 1 u = 3,0 cm isso é 1 u/s) e as boias sobem e descem na própria frequência (5,0 Hz real, 0,5 Hz na tela).
   - **Gráfico nasce com o tempo ou com o cursor:** o gráfico da boia (B1-1, B2-1), a curva `I × δ` (B3-1), a curva do fone (B4-2) e o mapa de intensidade (B2-3) são traçados por cursor/varredura. Nada pronto no 1º quadro da âncora.
   - **Tabela cresce coluna a coluna** (B1-2 → B2-1 → B2-2): as colunas já escritas ficam paradas no mesmo lugar e não piscam.
   - **Emendas sem sobreposição:** entre âncoras, o que sai sai inteiro (FadeOut 0,4 s) e só depois o novo entra. O que continua (tabela, mini-cartão) fica parado e não pisca.
   - Na dúvida, faça o mais simples e anote.
5. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
6. **Retícula manda:** origens de painéis em cruzamentos inteiros (1 u = 120 px); nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos 16 px; mini-cartão e legendas ≥ 14 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

### 0.3 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os quadros-alvo foram feitos em matplotlib. Eles fixam **o quê, onde e de que cor**, não o acabamento. Use a liberdade para deixar cada representação melhor que nos alvos:
- **Desenho dos objetos:** pinos das fontes, boias de cortiça (corpo, listra, sombra de contato suave), parede e borda da cuba, o fio de aço com contas rosa e os dois geradores do B4-1, o ícone do fone, o retrato do experimento de Young e os dois alto-falantes.
- **Fasores:** círculo, ponteiros, arco âmbar do δ, losango tracejado e triângulo do B4-1, com setas finas e ponta limpa.
- **Mapa de intensidade (B2-3):** gradiente suave azul-petróleo → ciano, hipérboles tracejadas finas, barra de escala fina; a varredura das fontes para fora com easing.
- **Tabela:** colunas alinhadas, linhas finas GEO, moldura ciano do `4` e do `0`, realce da coluna do meio.
- **Gráficos:** `I × δ` com as duas áreas (acima e abaixo da linha em 2) e o "deslocamento" delas com easing; curva do fone com as regiões `AJUDA` e `PIORA` bem legíveis.
- **Three.js (H1/S1):** água translúcida e suave (laranja `#D2823A`, escuro no vale, claro na crista), malha fina sem serrilhado, iluminação simples, três boias com réguas âmbar finas ao lado, câmera só faz o movimento escrito.
- **Animação:** easing, ritmo dos cursores, o voo de `1,0`, `1,5`… da coluna para a tabela, a troca de lugar das faixas no B3-2.
- **Diagramação fina:** ajustes de até ~0,3 u em rótulos para respirar, sem sobreposição.

O que **não** muda: física e números (§3), posições do §4.1, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta e a lista do §8. Registre no relatório o que você melhorou.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 17–18 min, 960×540, 15 fps) | `renders/v1/yt_0092_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros do Three.js (540p, PNG) + `timeline.json` | `threejs/out_540/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 17 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` (±0,5 s) + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `tela_parada_v1.txt`, `alinhamento3d_v1.txt`, `fisica_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0092_superposicao_interferencia_fase/
  ficha.md                 (§2.1 + seção Estado)
  referencia/              (o pacote do zip)
  k92.py                   (kit: cuba vista de cima com fontes, boias e mapa de intensidade (ImageMobject);
                            gráfico da boia; fasores/losango/triângulo; tabela que cresce; fio de aço com
                            dois geradores; gráfico I×δ; curva do fone; caneta, coluna, mini-cartão ENSINO MÉDIO)
  cena.py                  (PH, PA, PB1, PB2, PB3, PB4, PS)
  threejs/                 (cuba com três boias: cena, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa92.py · qa_emendas92.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
```
Série pública: **FÍSICA II · EP. 20**
# SUPERPOSIÇÃO, INTERFERÊNCIA E DIFERENÇA DE FASE
formato: longo_horizontal
disciplina: Física II · Oscilações e Ondas
bloco: 2.5 Superposição e interferência
modulo: 2.5-T1 (teoria)
referencia: Moysés vol. 2 §5.3(c), §5.5(a) (p. 106, 109–110), Problema 6 do cap. 5 (p. 120), §6.8 (p. 145–147); Sears vol. 2 §15.6, §16.6 (p. 175–177, Ex. 16.13); Feynman vol. 1 cap. 29 (consulta)
3d_threejs: cuba de ondas (campo de altura) com três boias: H1 (câmera baixa) e retorno curto no S1
solido_3d: nenhum do arsenal Blender (geometria nova simples: campo de altura, reuso do EP. 17)
valores: cuba f = 5,0 Hz, v = 0,30 m/s, λ = 6,0 cm, d = 12 cm = 2λ, A = 4,0 mm; boias Q/R/P a r₁ = 15,0 cm com Δr = 0; 2,0; 3,0 cm ⇒ I/I₀ = 4; 1; 0; escada Δr = 0; 1,0; 1,5; 2,0; 3,0 cm ⇒ δ = 0, π/3, π/2, 2π/3, π; fio de aço (Moysés cap. 5 P6) A_res = 5,3 mm, δ = 71°, I ≈ 9,8 W, razão 9; fone Δt = 20 µs
## Estado
(uma linha por lote)
```

## 3. Física e números (congelados)

**Cuba (bancada do EP. 17):** duas fontes **em fase**, f = 5,0 Hz, v = 0,30 m/s, λ = 6,0 cm, ω = 10π rad/s, k = 2π/λ; d = 12 cm = 2λ; amplitude de uma fonte sozinha A = 4,0 mm. Escala do palco **1 u = 3,0 cm** (λ = 2 u, d = 4 u); `F₁` em (−6,0; −2,8) u, `F₂` em (−2,0; −2,8) u; cuba de x = −7,2 a −0,8 e de y = −3,4 a 3,3 u.
**Boias (todas a r₁ = 15,0 cm de `F₁`, arco de raio 5,0 u):** Q em (−4,00; 1,78) u (Δr = 0, amplitude 8,0 mm, I = 4I₀); R em (−4,89; 2,07) u (Δr = 2,0 cm, 4,0 mm, I = I₀); P em (−5,38; 2,16) u (Δr = 3,0 cm, 0, I = 0). Coordenadas em u: `x = −4 + x_cm/3`, `y = −2,8 + y_cm/3`.
**Identidade e fórmulas:** `δ = kΔr = 2πΔr/λ = ωΔt`; `y = 2A cos(δ/2) cos(ωt − k r̄)`; `A_res = 2A|cos(δ/2)|`; `I = 4I₀cos²(δ/2)`; `⟨I⟩ = 2I₀ = I₁ + I₂` (média sobre a fase, exata; a potência total das duas fontes a d = 2λ é 2(1 + J₀(kd)) = 2,32 P₀, dito em uma frase no B3-1).
**Escada (a tabela cresce coluna a coluna):**

| Δr (cm) | 0 | 1,0 | 1,5 | 2,0 | 3,0 |
|---|---|---|---|---|---|
| δ | 0 | π/3 | π/2 | 2π/3 | π |
| 2A cos(δ/2) (mm) | 8,0 | 6,9 | 5,7 | 4,0 | 0 |
| I/I₀ | 4 | 3 | 2 | 1 | 0 |

`Δt = Δr/v = 0,030/0,30 = 0,10 s` e `ωΔt = 10π·0,10 = π` para Δr = 3,0 cm.
**Longe das fontes:** `d sen θ = nλ` ⇒ sen θ = n/2 ⇒ 0° e 30° (90° rasante); zeros em `sen θ = ¼, ¾` ⇒ 14,5° e 48,6°. Hipérboles: zeros Δr = ±3,0; ±9,0 cm; máximos Δr = 0, ±6,0, ±12,0 cm.
**B3-2 (fontes defasadas, cortável):** Δφ = π: Q ⇒ 0, P ⇒ 4I₀, R ⇒ 3I₀ (5π/3).
**B4-1 (Moysés cap. 5, Problema 6):** y₁ = A cos(kx − ωt + π/6), y₂ = 2A sen(ωt − kx), A = 2 mm; δ₁₂ = π/3; A_res = √7·2 mm = 5,3 mm; tg δ = 5/√3 ⇒ δ = 71°; μ = ρπd²/4 = 6,3 g/m (6,28); v = √(F_T/μ) = 282 m/s; I = ½μvω²A_res² ≈ 9,8 W; I_máx/I_mín = (3A)²/A² = 9 (12,6 W / 1,40 W).
**B4-2 (fone, ilustração):** atraso Δt = 20 µs; resto relativo `4 sen²(πfΔt)`: 1 kHz ⇒ 1,58 % (ε = 0,13 rad); 10 kHz ⇒ 138 % (ε = 1,26 rad); cruza 100 % em 8,33 kHz; máximo 4 em 25 kHz; amplitude de 90 % do antirruído ⇒ resto 1 %.
**Cores:** y/A laranja `#D2823A` (componentes `#F2A65E` e `#B8692E`); δ âmbar `#FFC24D`; ω violeta `#9C8CFF`; λ e k lima `#B4F05A`; I ciano `#35D9FF`; geometria GEO `#B8C4DA`; massa por metro rosa `#FF7EB6`; F_T azul `#5AA2FF`; fundo 43 "fio de luz" parado.

## 4. Gestos de tela (por âncora)
A Tela, a Coluna (texto exato) e o Palco de cada âncora estão na proposta §(b). Pontos que mudam a implementação:

- **H1 (Three.js):** câmera baixa (elevação ≈ 18°), duas pontinhas batendo em fase, três boias no arco de 5,0 u. **H1.p1** a câmera sobe um pouco; **H1.p2** régua âmbar ao lado de Q (`8,0 mm`, o dobro); **H1.p3** régua em R (`4,0 mm`, igual a uma fonte só); **H1.p4** P parada (`0`); **H1.p5** pergunta em maiúsculas (`QUEM DECIDE QUANTO CADA BOIA SOBE?`). Selo `DUAS ONDAS · QUANTO A ÁGUA SOBE?`. Sem fórmula, sem coluna (alvo 01 = amostra mplot3d).
- **A1:** título padrão do template (`FÍSICA II · EP. 20`), cabeçalho `OSCILAÇÕES E ONDAS · SUPERPOSIÇÃO E INTERFERÊNCIA`; `NESTE VÍDEO` com 3 linhas em caneta; retomada: duas curvas somadas, dois ponteiros somados ponta com cauda, `I ∝ A²` (alvos 02, 03).
- **R1:** cartão `ENSINO MÉDIO` à esquerda com as duas regras e desenho pequeno; **R1.p2** a pergunta `E ENTRE OS DOIS EXTREMOS?` e o cartão encolhe para o mini-cartão do canto inferior direito (alvo 04).
- **B1-1:** cuba-esquema à esquerda (`F₁`, `F₂`, boia X, `r₁`, `r₂` GEO); gráfico da boia embaixo com origem (−7,0; −1,5) u, T = 3 u: **B1-1.p2** curva laranja-claro, **B1-1.p3** laranja-escuro com atraso visível, **B1-1.p4** seta âmbar entre os dois cruzamentos do zero (alvo 05).
- **B1-2:** `δ = kΔr`, `= 2πΔr/λ`, ramo `Δr = vΔt ⇒ δ = ωΔt`; tabela no slot de cima à direita (x de +0,6 a +7,2 u, topo y ≈ 3,3): primeiro a coluna `Δr (cm)`, depois `δ` linha a linha com a conta de cada uma; anel lima de uma volta; relógio de dois ponteiros âmbar (alvo 06).
- **B2-1:** soma → produto por `TransformByGlyphMap` (B2-1.p2); à esquerda ponteiros (δ = 2π/3 de exemplo, arco âmbar) e losango tracejado; a tabela ganha a 3ª coluna `2A cos(δ/2) (mm)`; embaixo o gráfico da boia com a **soma** laranja cheio e envelope tracejado; **B2-1.p8** fileira de cinco boias em linha, cada uma com a sua altura (alvos 07, 08).
- **B2-2:** `I = 4I₀cos²(δ/2)`; as cinco contas na caneta, uma por linha; 4ª coluna `I/I₀ = 4 · 3 · 2 · 1 · 0` com moldura ciano (o `4` pisca uma vez em ciano, **só a cor**); mini-cartão volta ao centro com ✓ e `É A MESMA REGRA, AGORA COM A CONTA INTEIRA` (alvo 09).
- **B2-3:** cuba de cima (1 u = 3,0 cm); o **mapa de intensidade** nasce por cursor das fontes para fora (`ImageMobject` azul-petróleo `#05121A` → ciano `#35D9FF`, `I/I₀` de 0 a 4, barra fina à direita), hipérboles GEO tracejadas, boias `Q 4`, `R 1`, `P 0` (alvo 10); depois semicírculo longe das fontes com 0°, 30°, 14,5°, 48,6° (alvo 11); esquema de Young (uma linha) e, em ~8 s, dois alto-falantes `A`, `B` com `QUINHENTOS HERTZ: SOMBRA · MIL HERTZ: FORTE`. O mapa mostra **intensidade relativa**, sem queda 1/√r e sem escala absoluta.
- **B3-1:** gráfico `I/I₀ × δ` de 0 a 4π (1 u = π/2; I com 1 u = 1 I₀), curva ciano `4cos²(δ/2)` traçada por cursor e linha tracejada `I = 2`; áreas acima e abaixo pintadas (ciano e magenta fraco) e **deslocadas** uma sobre a outra; coluna com a média na caneta (ver §5); cuba pequena embaixo à direita com setas ciano finas saindo só das faixas claras; faixa `MÉDIA AO LONGO DE VÁRIAS FRANJAS` sob o gráfico (alvo 12).
- **B3-2:** cuba com `F₂ ATRASADA ½ T`; o mapa se refaz por cursor e as faixas claras/escuras trocam de lugar (a do meio fica escura); tabela com `δ = kΔr + π`; boias com os novos valores (Q 0, P 4, R 3); seta curta para o fone (alvo 13).
- **B4-1:** à esquerda o fio de aço (vista de cima, fio GEO, contas rosa) com dois geradores na mesma ponta (`GERADOR 1`, `GERADOR 2`); embaixo o diagrama de fasores com triângulo (ângulo π/3, resultante √7·2 mm); coluna com a conta inteira (§5); **B4-1.p8** ponteiros giram, δ varre uma volta e a resultante vai de 6 mm a 2 mm; menor valor marcado tracejado; selo `AMPLITUDES E FASES QUAISQUER` (alvo 14).
- **B4-2:** à esquerda ruído (laranja-escuro), antirruído (laranja-claro) com meia volta de fase e soma (laranja cheio) quase reta; à direita embaixo o gráfico `I_resto/I_ruído × f` de 0 a 25 kHz (1 u = 4 kHz), curva `4 sen²(πfΔt)`, linha tracejada em 1 (`SEM FONE`), regiões `AJUDA` (ciano fraco) e `PIORA` (vermelho-laranja fraco), pontos em 1 kHz e 10 kHz (alvo 15).
- **S1:** a cuba do H1 de volta (Three.js, retorno curto) com `Q: Δr = 0 ⇒ 4`, `R: Δr = 2,0 cm ⇒ 1`, `P: Δr = 3,0 cm ⇒ 0`; moldura dupla: `δ = 2πΔr/λ` (âmbar), `A_res = 2A|cos(δ/2)|`, `I = 4I₀cos²(δ/2)`, faixa `⟨I⟩ = I₁ + I₂` (alvo 16).
- **S2:** cuba com `F₂` ~2 % mais rápida que `F₁`; uma boia no meio com altura que pulsa (curva laranja com envelope tracejado); cartão `PRÓXIMO VÍDEO · BATIMENTOS` e `CURTA · COMPARTILHE · INSCREVA-SE` (alvo 17).

### 4.1 Posições que valem (alvo prevalece sobre a proposta)

| Âncora | Posição |
|---|---|
| Cuba (todas) | x de −7,2 a −0,8; y de −3,4 a 3,3; `F₁` (−6,0; −2,8), `F₂` (−2,0; −2,8) |
| Boias | Q (−4,00; 1,78), R (−4,89; 2,07), P (−5,38; 2,16) |
| B1-1, B2-1 | gráfico da boia com origem (−7,0; −1,5), T = 3 u |
| B1-2 → B2-2 | tabela no slot de cima à direita (x +0,6 a +7,2; topo y ≈ 3,3); cresce coluna a coluna |
| R1 | mini-cartão no canto inferior direito |
| B3-1 | gráfico I×δ com 1 u = π/2 no eixo δ |
| B4-1 | fio à esquerda, fasores embaixo, coluna a partir de x = 0,6 |
| B4-2 | gráfico do fone embaixo à direita, eixo f com 1 u = 4 kHz |
| Coluna | x = 0,6; linhas em 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (mais de 8 linhas: sobe e ficam as 3 últimas) |

Sublinhas (mesmo gatilho, a seguinte desce 0,75 u): B2-1.1, B2-3.3, B3-1.2, B4-1.4, B4-1.5, B4-1.7, B4-2.4, B4-2.5 e qualquer outra que passar de x = 7,6 u em 1080p. A tabela e a coluna não se sobrepõem: se a coluna encostar na tabela, desça a coluna.

### 4.2 Gatilhos e instantes
- **Gatilhos:** use a tabela de `referencia/fisica2_25t1_gatilhos_v2.md` (98 linhas, negrito → `X.n` e/ou `X.pN`). O instante estimado de cada gatilho = início da frase em negrito na contagem a 3 p/s; grave em `ancoras.json` e em `gatilhos_v1.txt`.
- **Alvos (`self.marca`):**

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | três boias, réguas, antes da pergunta |
| 02 | A1 | título |
| 03 | A1 | retomada completa |
| 04 | R1 | cartão grande completo, antes de encolher |
| 05 | B1-1 | última linha, atraso âmbar na tela |
| 06 | B1-2 | tabela com Δr e δ completas |
| 07 | B2-1 | produto escrito, ponteiros e losango |
| 08 | B2-1 | fileira de cinco boias |
| 09 | B2-2 | escada completa 4-3-2-1-0 com cartão ✓ |
| 10 | B2-3 | mapa completo, hipérboles, três boias |
| 11 | B2-3 | longe das fontes, ângulos |
| 12 | B3-1 | média escrita, áreas deslocadas |
| 13 | B3-2 | mapa refeito, três boias com os novos valores |
| 14 | B4-1 | triângulo de fasores e coluna completa |
| 15 | B4-2 | curva do fone com as duas regiões |
| 16 | S1 | três linhas das boias e moldura dupla |
| 17 | S2 | prévia dos batimentos e cartão |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §(b); a dedução, na §(c). Degraus que **não** podem ser fundidos:
- **B1-1.2 → 1.4:** `y₁(t) = A cos(ωt − k r₁)` → `y₂(t) = A cos(ωt − k r₂)` → mesma A, mesma ω, caminhos diferentes (chave `k r` no termo de fase de cada linha).
- **B1-2:** `Δr = r₂ − r₁` → `δ = k r₂ − k r₁ = kΔr = 2πΔr/λ` → uma volta = λ → tabela: Δr, depois cada δ **com a conta** (`2π·1,0/6,0 = π/3`, `2π·1,5/6,0 = π/2`, `2π·2,0/6,0 = 2π/3`, `2π·3,0/6,0 = π`) → ramo `Δt = Δr/v = 0,030/0,30 = 0,10 s` e `ωΔt = 10π·0,10 = π`.
- **B2-1.1 → 1.7:** soma das duas linhas → identidade `cos a + cos b = 2cos((a−b)/2)cos((a+b)/2)` (soma → produto por `TransformByGlyphMap`) → `(a−b)/2 = δ/2` e `(a+b)/2 = ωt − k(r₁+r₂)/2` em linhas separadas → moldura `y = 2A cos(δ/2) cos(ωt − k r̄)` → conferência pelos ponteiros `A_res² = 2A²(1 + cos δ) = 4A²cos²(δ/2)` → casos δ = 0, π → coluna da tabela `8,0 · 6,9 · 5,7 · 4,0 · 0` com cada `2·4,0·cos(δ/2)` calculado na caneta.
- **B2-2.1 → 2.5:** `I ∝ A²` → `I = I₀(2cos(δ/2))² = 4I₀cos²(δ/2)` → cada uma das cinco contas com `cos(δ/2)` escrito (`4·(√3/2)² = 4·¾ = 3` etc.) → coluna `4 · 3 · 2 · 1 · 0` → regra do ensino médio como caso particular (`cos²(nπ) = 1`, `cos²((n+½)π) = 0`).
- **B2-3.3 → 3.4:** `Δr ≈ d sen θ` → `d sen θ = nλ ⇒ sen θ = n/2 ⇒ 0°, 30°` (com `d = 2λ` escrito) → `d sen θ = (n+½)λ ⇒ sen θ = ¼, ¾ ⇒ 14,5°, 48,6°`.
- **B3-1.2 → 3.5:** `⟨I⟩ = (1/2π)∫₀^{2π} 4I₀cos²(δ/2) dδ` → `2I₀(1 + cos δ)` → primitiva em colchete `[2I₀δ + 2I₀ sen δ]₀^{2π}` → `F(b) − F(a)` com os valores substituídos → `(1/2π)(4πI₀) = 2I₀` → `⟨I⟩ = I₁ + I₂`.
- **B3-2:** `δ = kΔr + Δφ` → Q: `0 + π = π ⇒ 0`; P: `π + π = 2π ⇒ 4I₀`; R: `2π/3 + π = 5π/3 ⇒ 4cos²(5π/6) = 3I₀`.
- **B4-1.3 → 4.8:** conversão `sen(ωt − kx) = cos(kx − ωt + π/2)` → `δ₁₂ = π/2 − π/6 = π/3` → `A_res² = A² + (2A)² + 2·A·2A·cos(π/3) = 7A²` → `A_res = √7·2 mm = 5,3 mm` → `tg δ = (A sen π/6 + 2A sen π/2)/(A cos π/6 + 2A cos π/2) = (½ + 2)/(√3/2) = 5/√3 ⇒ δ = 71°` → `μ = ρπd²/4 = 8000·π·(1,0·10⁻³)²/4 = 6,3 g/m` → `v = √(F_T/μ) = 282 m/s` → `I = ½μvω²A_res² ≈ 9,8 W` → `I_máx ∝ (A + 2A)² = 9A²`, `I_mín ∝ (2A − A)² = A²`, razão 9.
- **B4-2:** `δ = π ⇒ soma = 0` → amplitude 90 %: `1 − 0,9 = 0,10 ⇒ I = 1 %` → `ε = ωΔt` → 1 kHz: `ε = 2π·1000·20·10⁻⁶ = 0,13 rad ⇒ resto 2A sen(ε/2) = 0,13A ⇒ 1,6 %` → 10 kHz: `ε = 1,26 rad ⇒ 1,18A ⇒ 138 %` → `I_resto/I_ruído = 4 sen²(πfΔt)`.

`TransformByGlyphMap` só onde marcado (soma → produto no B2-1; F_T não aparece aqui); todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): os valores `1,0 · 1,5 · 2,0 · 3,0` das legendas da cuba para a coluna da tabela; `4 · 3 · 2 · 1 · 0` da coluna para a moldura; `Δr = 2,0 cm` e `3,0 cm` dos segmentos da cuba para as linhas do B2-3.2. Nunca `FadeIn` de linha pronta; nada na tela antes do seu gatilho.

## 6. QA (portões; cada lote passa antes do próximo)
1. **Física por quadro** (`fisica_v1.txt`): em 5 instantes de cada âncora com água ou gráfico, compare as alturas das boias e as curvas com a fórmula do §3 (erro ≤ 1 px a 1080p); no H1 as réguas `8,0`, `4,0` e `0 mm` na razão 2 : 1 : 0 (±2 %); no B2-1 a soma pontual = y₁ + y₂ em 5 instantes (≤ 1 px); no B4-1 a resultante varre de 6 mm a 2 mm.
2. **Escada** (`gatilhos_v1.txt`): a tabela cresce na ordem Δr → δ → 2A cos(δ/2) → I/I₀ e cada célula aparece na caneta no seu gatilho; valores exatamente os do §3.
3. **Mapa e hipérboles (B2-3):** o mapa em Q, R, P vale 4, 1, 0 (±2 % na cor da escala); as hipérboles tracejadas caem sobre as faixas escuras e claras do mapa (≤ 2 px) e ficam recortadas na borda da cuba.
4. **Alinhamento 3D × Manim** (`alinhamento3d_v1.txt`): no H1 e no S1, rótulos e réguas presos às boias do Three.js (`timeline.json`) ≤ 2 px.
5. **Gatilhos** (`gatilhos_v1.txt`): 98 eventos na ordem da tabela, cada um no seu instante ± 0,2 s; nenhum termo na tela antes do gatilho.
6. **Caneta** (`pena_ordem_v1.txt`): toda linha escrita glifo a glifo da esquerda para a direita; FLASH POR QUADRO com zero eventos.
7. **Tamanhos e grade** (`tamanhos_v1.txt`, `grade_v1.txt`): texto ≥ 18 px (legendas ≥ 14 px); origens de painéis em cruzamentos inteiros; nada abaixo de y = −3,6 u nem fora do quadro; nenhuma sobreposição de texto com texto ou com desenho, **em especial tabela × coluna** (bounding boxes).
8. **Tela parada** (`tela_parada_v1.txt`): nenhum trecho parado > 2 s fora de congelamentos explícitos (não há congelamento previsto neste vídeo).
9. **Dinâmica** (`dinamica_v1.txt`): a água e as boias andam em toda âncora em que aparecem; gráficos nascem por cursor.
10. **Emendas** (`emendas_v1.jpg`, `emendas_deslocamento_v1.txt`): deslocamento ≤ 1 px do que continua; nada piscando; FadeOut completo antes do novo entrar.
11. **Comparação com os alvos:** 17 pares lado a lado + `prancha_alvos.jpg`; liste as diferenças intencionais (liberdade de acabamento) e as não intencionais corrigidas. Leia antes `divergencias_conscientes.md`.
12. **Montagem** (`montagem_v1.txt`): duração total, duração por âncora vs. `ancoras.json`, 960×540, 15 fps, sem áudio.

## 7. Relatório (obrigatório, ao final)
1. Saída do `git status --short` inicial e lista de arquivos criados/alterados (só dentro da unidade).
2. Lotes, tempo de render de cada um e resultado dos 12 portões (com os números medidos).
3. Caminho do preview e dos artefatos de QA.
4. Three.js: resolução, custo por quadro, alinhamento medido (px), o que foi reaproveitado do EP. 17 e o que faltou.
5. O que você melhorou na liberdade de acabamento (§0.3).
6. Pendências reais e verificações que não puderam ser concluídas.

## 8. Não fazer
- Voz, SRT, 1080p, master, legendado, `entregar.py`, commit, branch, push.
- Alterar `template/`, `assets/`, `docs/`, `AGENTS.md`, `pyproject.toml`, `uv.lock` ou outra unidade.
- Efeitos novos (brilho, bloom, partículas, sombras, reflexos, câmera passeando, fundo animado).
- Encurtar contas, fundir degraus, `FadeIn` de linha pronta, preview do destino dentro de `Succession`/`AnimationGroup`.
- Numeração interna na tela (2.5-T1, yt_0092) ou citação de vídeo anterior na tela; o cartão do S2 diz só `PRÓXIMO VÍDEO · BATIMENTOS`.
- Escrever `δ`, `Δr` ou o símbolo da diferença como "delta r" em qualquer texto falado (não há voz nesta fase, mas não crie legenda com isso).
- Queda 1/√r no mapa ou escala absoluta de intensidade (é mapa relativo).
- Cores novas além da paleta do §3.
- Blender, `ponte.py`, `Solido3D`.

## 9. Condição de parada
Pare quando o preview silencioso do vídeo inteiro estiver em `renders/v1/yt_0092_preview_v1_540p15.mp4`, os 12 portões do §6 tiverem resultado registrado e o relatório do §7 estiver escrito. Não comece voz, refino de narração nem outra rodada sem novo handoff.
