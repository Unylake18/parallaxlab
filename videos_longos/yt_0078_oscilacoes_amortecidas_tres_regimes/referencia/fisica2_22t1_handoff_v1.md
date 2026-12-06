# HANDOFF v1 · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_22t1_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v1.1** da proposta (§5), já com o refino do Gemini filtrado (§11 da proposta). A voz só vem no handoff final, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0078` · **FÍSICA II · EP. 06** (o 2.2-T2 fica com yt_0079 · EP. 07). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **20:47** de fala (3.740 palavras a 3 palavras/s, 100 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau e não estique cena.
> **3D:** **uma cena Three.js em perspectiva**, a espiral de fase (x, v/ω₀, t) do B5-1, com a câmera trabalhando. Os outros aparatos (bancadas com amortecedor, carro, motor do S2) são camada Three.js **ortográfica** por quadro, como no EP. 03–04. Gráficos, setas, rótulos e contas são Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0078_*`:
   - se não existe, crie `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/` (§2);
   - se existe vazia, reutilize; se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe.
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não faça o P0 aqui**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` como `camera.background_image`, só dentro da unidade, e anote no relatório.
5. **Kit da série:** parta do kit do longo mais recente da Física II já fechado (yt_0077, senão yt_0076, senão yt_0075): caneta, coluna, gatilhos, cartão/selos, camada Three.js ortográfica (`threejs/cena.html`, laço de render), montagem e QA. **Copie; não altere as unidades de origem.**

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_22t1_amortecidas_tres_regimes_proposta_v1_1.md` §5: âncoras, **fala v1.1**, **Tela** e **Coluna** (com o y de cada linha). Gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna, na ordem. Os gatilhos de palco (`pN`) disparam o desenho descrito na Tela. No H1, A1, R1, S1 e S2 os negritos disparam textos e cartões. A fala também está separada em `fisica2_22t1_narracao_v1_1.md` (mesmo texto).
3. `referencia/quadros_alvo_v1_1/`: **posição, tamanho e cor**. São 24 jpg 1920×1080, `00_folha_contato_v1_1.jpg` e o gerador `qa22t1.py` + `base22.py` (matplotlib em unidades do Manim).
   - Os aparatos nos alvos são 2D chapado só como referência de posição e escala; no vídeo são a camada Three.js ortográfica do kit.
   - A espiral 3D nos alvos 19–21 é um esboço em projeção do matplotlib: vale o enquadramento, a ordem e as cores; a geometria e a câmera seguem o §3.
   - Se proposta e `qa22t1.py` divergirem numa posição, **vale o `qa22t1.py`** (divergências conscientes no §4.1). Fontes e traço são os do Manim (Space Grotesk; MathTex).
4. Proposta §2: **matemática**, conferida em `referencia/verificacao/verifica_22t1.py` → `saida.txt` (sympy + scipy, **50/50**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão da série (fundo, paleta, cabeçalho, ponte, voz, 3D).
6. Este handoff: implementação, lotes, restrições e QA.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §2 |
| O que se fala, a ordem e o momento | proposta §5 (fala v1.1) |
| Aparência e posição | alvos v1.1 |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem (cada lote só começa quando o anterior passou no QA do §6):
   1. **`P3D`**: a espiral de fase em Three.js (§3), com `timeline.json`. Sai primeiro porque o PB5 depende dela.
   2. **`PB1`** (B1-1 a B1-3): calibra fundo, caneta, coluna em x = 0,6, a bancada com amortecedor em corte, as setas v e F_b, a escada de E(t) e o mini-cartão `ENSINO MÉDIO` com ✓. Alvos 05–07.
   3. **`PB2`** (B2-1, B2-2): o chute exponencial com e^{rt} riscado, a Bhaskara e a árvore dos três regimes. Alvos 08–09.
   4. **`PB3`** (B3-1 a B3-5): envoltória, quarto de círculo, condições iniciais, tempos de decaimento, decremento. Alvos 10–14.
   5. **`PB4`** (B4-1 a B4-4): supercrítico, crítico, a corrida com a lupa, o carro. Alvos 15–18.
   6. **`PB5`** (B5-1, B5-2): a espiral 3D e o mapa das raízes. Alvos 19–22.
   7. **`PH`** (H1), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01–04, 23 e 24.
   8. Por último: `montar.py`, `qa_emendas78.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte (emenda ≤ 1 px).

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Lote reprovado: corrija só esse lote. **Bloqueio real**: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito: brilho, pulso, partícula, sombra projetada, reflexo, respingo no líquido, câmera passeando, fundo animado.

   **Movimento permitido:**
   - blocos integrando a EDO `ẍ + 2γẋ + ω₀²x = 0` com os valores congelados (RK4, passo ≤ 1/240 s): bancadas do H1 (água, óleo, mel), bancada da água (B1-3, B3-1), bancadas pequenas do B4-1/B4-2, carro (B4-4, três regimes);
   - setas v e F_b acompanhando a velocidade (F_b proporcional e oposta a v; zero nos extremos);
   - barra K + U e a escada de E(t) acompanhando a mesma integração;
   - o ponto deslizando no quarto de círculo (B3-2) e as raízes andando no plano complexo (B5-2), com o cursor γ;
   - a espiral se desenhando e a câmera do B5-1 (§3);
   - o motor com biela no S2 (ritmo fixo, só a prévia);
   - a caneta; o cartão `ENSINO MÉDIO` entrando, encolhendo e o mini-cartão no slot fixo.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo do mesmo instante, em resolução cheia.
5. **Retícula manda:** origens de gráfico, equilíbrios das bancadas e centros de círculo caem em cruzamentos da retícula previstos na proposta (inteiros, ou os meios-inteiros escritos lá, como (−3,2, −0,3) no B5-2). Nada abaixo de y = −3,6 u. Texto ≥ 18 px a 1080p (eixos e unidades 16 px; o mini-cartão é a única exceção, 11–12 px), nunca encolher por escala: linha longa quebra em sublinha com o mesmo gatilho.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 20:47, 960×540, 15 fps) | `renders/v1/yt_0078_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Quadros Three.js + `timeline.json` | `threejs/` e `renders/v1/espiral/` |
| QA (§6) | `renders/v1/qa/` |
| Comparação com os 24 alvos (still 1920×1080 ao lado do alvo no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas | `renders/v1/qa/emendas_v1.jpg` + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Relatórios | `tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `dinamica_v1.txt`, `alinhamento3d_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k78.py                   (kit: bancada com amortecedor e líquido, setas v/F_b, painel x(t) na retícula,
                            envoltória, escada E(t), quarto de círculo, plano complexo, lupa, caneta, coluna,
                            cartão/selos, integrador RK4 da EDO amortecida)
  cena.py                  (PH, PA, PB1…PB5, PS)
  threejs/                 (cena.html, espiral em perspectiva, aparatos ortográficos, render por quadro, timeline.json)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa78.py · qa_emendas78.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só portar; não altere):** o longo mais recente fechado da Física II (§0.0 item 5); `videos_longos/yt_0016_sistemas_momento/threejs/` e `yt_0015_momento_impulso/threejs/` para o laço Three.js.

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p). `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6, com `3d_threejs:` e `solido_3d:` como estão lá.
- Seção `## Estado` com uma linha por lote.
- No topo: `Série pública: **FÍSICA II · EP. 06**` e `# OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES`.

## 3. Lote P3D: a espiral de fase em Three.js

**O que só o 3D mostra:** que o gráfico x(t) e a espiral do plano de fase são a mesma curva vista de dois lados, e que a oscilação amortecida é a hélice do MHS apertada num funil.

**Geometria (unidades da cena: x e v/ω₀ em metros de oscilação ampliados, t em segundos):**
- Três tubos finos (raio ~1,5 % da amplitude) ao longo de `(t, x(t), v(t)/ω₀)`, integrados pela EDO com ω₀ = 6,32 rad/s, x₀ = 10 cm, v₀ = 0, t de 0 a 8 s:
  - subcrítico **γ = 0,15 ω₀** (laranja `#D2823A`), o principal;
  - crítico γ = ω₀ (laranja claro `#F2A65E`);
  - supercrítico **γ = 2,0 ω₀** (laranja escuro `#B8692E`).
- Fantasma do MHS sem freio: hélice de raio x₀, GEO `#B8C4DA` a 30 %.
- Eixos finos: t branco, x laranja, v/ω₀ violeta `#9C8CFF`. Escala do eixo t escolhida para que, de lado, a curva coincida com o painel Manim do alvo 19 (≤ 2 px).
- Material sem luz (`MeshBasicMaterial`) ou com luz plana. **Sem sombra, brilho, reflexo ou partícula.**

**Câmera (perspectiva leve, fov ~20–25):**
1. De lado, perpendicular ao plano (t, x): o tubo do subcrítico se desenha de t = 0 a 8 s e coincide com o painel x(t) do Manim (alvo 19). Gatilho B5-1.1.
2. Gira **90° em torno do eixo vertical (x), sem roll**, em 4 s, no gatilho B5-1.2, até olhar ao longo do eixo t: x fica na vertical, v/ω₀ na horizontal; a curva vira a espiral (alvo 20). **Para** exatamente no fim do giro.
3. B5-1.4: nessa vista entram o crítico e o supercrítico, indo direto para a origem.
4. B5-1.5: a câmera recua para três-quartos e mostra o funil inteiro com a hélice fantasma (alvo 21). Para.
- Fundo transparente sobre o fundo da Física II; enquanto o 3D está na tela, a retícula sai em fade (padrão §1). Legenda `γ = 0,15 ω₀` e as linhas da coluna são Manim.

**Render:** PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro.

**`timeline.json`:** por quadro, as coordenadas de tela (px a 1080p) da origem, das pontas dos três eixos e do ponto atual de cada tubo. Alinhamento Manim × 3D ≤ 2 px (`alinhamento3d_v1.txt`).

## 4. Gestos de tela (por âncora)
A Tela de cada âncora está na proposta §5. Pontos que mudam a implementação:

- **Valores congelados:** m = 0,50 kg, k = 20 N/m (ω₀ = 6,32 rad/s, b_c = 6,32 kg/s); água b = 0,40 kg/s (γ = 0,40 s⁻¹); óleo b = b_c; mel b = 25 kg/s (γ = 25 s⁻¹); x₀ = 10 cm = 1,2 u na tela do H1. Mesma bancada do 2.2-T2 (yt_0079).
- **H1:** três bancadas (pisos y = 1,6; −0,4; −2,4; equilíbrio x = −2; cilindros de x = −0,6 a 2,6; rótulos `ÁGUA`, `ÓLEO`, `MEL` em x = 3,6). Rastro laranja de 0,5 s acima de cada bloco. Solta no H1.p1 e **congela aos 2,1 s** (água 4,3 cm de envoltória, mel 1,8 cm, óleo parado). Cronômetro violeta `t = 2,1 s` no canto superior direito, abaixo da marca d'água.
- **A1:** bancada sem amortecedor oscilando sem fim + `ẍ + ω₀² x = 0`; no fim o amortecedor encaixa no bloco.
- **R1:** cartão grande; no 4º gatilho o selo `ENSINO SUPERIOR` e o cartão sai.
- **Mini-cartão `ENSINO MÉDIO` (B1-3.5, B3-1.6, B4-4.5):** slot fixo x de 4,4 a 7,6, y de 2,15 a 3,15; entra no gatilho do ✓, fica ~3,5 s e sai em FadeOut. Nessas âncoras a coluna começa em y = 1,75.
- **B1-1:** zoom do pistão na moldura turquesa (x −6,9 a −2,2, y −0,6 a 2,3) com o líquido passando pelos furos (setinhas finas); F_b HEAT proporcional e oposta a v; no B1-1.4 o mini gráfico F_b × v (reta pela origem) pode ocupar o canto inferior esquerdo do zoom.
- **B1-2:** setas `−kx` (azul, saindo do bloco para o equilíbrio) e `−bẋ` (HEAT, no pistão); a balancinha γ × ω₀ é só um desenho parado (não pende).
- **B1-3:** painel E(t) com origem (−7, 0,2), 1 u = 0,5 s, 0,10 J = 2,0 u; escada com pontinhos laranja nos instantes de v = 0; barra U magenta + K ciano ao lado do bloco.
- **B2-1/B2-2:** `e^{rt}` riscado por glyph map (`e^{rt} ≠ 0`); o 4 sai da raiz e o 2 cancela por glyph map; árvore com caixa `γ² − ω₀²` em (−4, 1,6) e três mini painéis.
- **B3-1:** envoltórias ±A₀e^{−γt} HEAT tracejadas, tangentes à curva perto dos picos.
- **B3-2:** quarto de círculo centro (−6, −2,0), raio 3,2 u; marcas `ÁGUA` (0,063) e `SEARS 0,2`.
- **B3-3:** duas curvas da água a partir de x₀ = 6 cm (v₀ = 0 laranja; v₀ = 40 cm/s laranja claro) com as tangentes iniciais.
- **B3-4:** dois painéis com a mesma escala de t e a régua tracejada ligando as marcas 1/e (2,5 s e 1,25 s); a energia instantânea em escada fininha por baixo da média.
- **B3-5:** picos reais (ẋ = 0), não pontos de tangência; contador `1 · 0,67 · 0,45 · 0,30 …`.
- **B4-1/B4-2:** as duas exponenciais (ou a reta e a exponencial) tracejadas como fatores; o produto/soma cheio.
- **B4-3:** painel 0–12 s (1 u = 1/0,55 s, ver alvo 17), três curvas + a de 83 % do crítico (turquesa fina). Faixa ±1 mm = **±0,02 u** (invisível sem ampliação). **Lupa obrigatória** ×10: círculo raio 1,15 u em (−2,3, 1,55), t de 0,4 a 1,4 s, ±5 mm, ligada ao trecho por duas linhas GEO finas; dentro, a faixa, o óleo entrando sem cruzar e a turquesa passando 1 mm e voltando. Placar `ÓLEO 1,05 s · MEL 5,7 s · ÁGUA 11,5 s · 83 % DO CRÍTICO: 0,66 s`.
- **B4-4:** carro com mola e amortecedor na roda; três passes pela lombada, um por regime (o duro com a segunda lombada); mini-gráficos na faixa x 0,6 a 7,4, y −3,4 a −1,8.
- **B5-2:** plano complexo origem (−3,2, −0,3), raio 2,2 u; raízes de `np.roots([1, 2γ, ω₀²])` a cada quadro, com rastro; cursor γ na barra HEAT (y = −3,2); marcas `ÁGUA`, `ÓLEO` (na colisão), `MEL` (raiz lenta perto da origem).
- **S1:** três mini painéis + as duas fórmulas + a regra dos sinais.
- **S2:** CTA em dois tempos (padrão), depois a bancada do óleo com o motor e a biela, `E SE ALGUÉM EMPURRAR?` e o cartão `PRÓXIMO VÍDEO: OSCILADOR FORÇADO`.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)
1. **B2-2:** a coluna fica mais alta (y de 2,3 a −0,8) para a árvore caber embaixo à esquerda.
2. **B4-3:** a coluna fica embaixo à direita (x = 1,9, y de −1,6 a −3,1) e o placar à direita do painel (x = −0,5).
3. **B4-4:** coluna de y = 1,75 a −1,25 (o mini-cartão ocupa o topo).
4. **Linhas longas** (B3-3.5, B4-1.1, B4-1.3, B4-3.4, B4-4.1, B4-4.3, S.3): se passarem de x = 7,6 u em 1080p, quebram em duas sublinhas com o mesmo gatilho e as seguintes descem.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | 0,45 s depois de soltar, `SÓ MUDA O LÍQUIDO` |
| 02 | H1 | congelado aos 2,1 s, `QUAL PARA PRIMEIRO?` |
| 03 | A1 | título |
| 04 | R1 | cartão completo + selo `ENSINO SUPERIOR` |
| 05–07 | B1-1 a B1-3 | última linha de cada âncora (07 com o mini-cartão ✓) |
| 08–09 | B2-1, B2-2 | última linha |
| 10–14 | B3-1 a B3-5 | última linha |
| 15–18 | B4-1 a B4-4 | última linha (17 com a lupa e a curva turquesa) |
| 19 | B5-1 | câmera de lado, tubo inteiro |
| 20 | B5-1 | câmera parada de frente, três trajetórias |
| 21 | B5-1 | funil, câmera recuada |
| 22 | B5-2 | raízes no meio do círculo, última linha |
| 23 | S1 | as duas fórmulas e a regra dos sinais |
| 24 | S2 | pergunta + motor + cartão `PRÓXIMO VÍDEO` |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §5. Degraus que **não** podem ser fundidos:
- **B1-2.1 → 2.5:** `mẍ = −kx − bẋ` → dividida por m → `γ = b/2m` e `ω₀² = k/m` em linhas próprias → `ẍ + 2γẋ + ω₀²x = 0` por glyph map (b/m vira 2γ).
- **B1-3.1 → 3.5:** tudo em ẋ: `E = ½mẋ² + ½kx²` → `dE/dt = mẋẍ + kxẋ` → `dE/dt = ẋ(mẍ + kx)` → `mẍ + kx = −bẋ` (voa da B1-2.1) → `dE/dt = −bẋ² = −bv² ≤ 0`. Nenhuma linha começando por `=`.
- **B2-1.1 → 1.5:** as duas derivadas numa linha → substituição com os três termos → evidência → `e^{rt}` riscado.
- **B2-2.1 → 2.2:** Bhaskara com o 4 dentro da raiz → `−γ ± √(γ² − ω₀²)`.
- **B3-3.1 → 3.5:** com `C₁, C₂` (nunca a, c): `x(0) = C₁ = x₀` → `ẋ(0) = −γC₁ + ω_dC₂ = v₀` → `C₂ = (v₀ + γx₀)/ω_d` → fórmula final.
- **B3-2.3 → 2.4, B3-4.3, B3-5.3 → 5.5, B4-1.4 → 1.5, B4-4.2 → 4.3:** números substituídos antes do resultado.
- **B4-2.2 → 2.5:** o limite β → 0 com a sublinha da linearidade → `(C₁ + C₂t)e^{−γt}` → fórmula com x₀ e v₀ → números do óleo.
- **B4-3.2:** `(1 + ω₀t)e^{−ω₀t} = 0,01 ⇒ t = 1,05 s`.

`TransformByGlyphMap` nos casos marcados; todo o resto na caneta (glifo a glifo, traço finíssimo). Termos com origem no desenho voam (`TransformFromCopy`): `k`, `b`, `m` da bancada (B1-2), `γ` e `ω₀` das etiquetas (B1-2.5), `x_n`/`x_{n+1}` das chaves (B3-5), os tempos do placar (B4-3).

## 6. QA (rode `qa78.py`, `qa_emendas78.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo e retícula | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px; origens e equilíbrios conforme §0.2 item 5 (`grade_v1.txt`); nada abaixo de y = −3,6 u; retícula em fade durante o 3D |
| 2 | Gatilhos | 100 gatilhos ↔ linhas/eventos na ordem (coluna + palco `pN`); `gatilhos_v1.txt` com o tempo estimado (3 p/s); Q-VAZIO ≤ 0,5 s (palco no 1º gatilho de cada lote) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0; nenhum `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v1.txt` |
| 5 | Dinâmica (`dinamica_v1.txt`) | EDO por RK4 ≤ 1/240 s: entrada de vez na faixa ±1 mm em 1,05 s (óleo) / 5,7 s (mel) / 11,5 s (água) / 0,66 s (0,83 b_c), ± 1 %; água cruza o zero em 0,26 s; óleo e mel (soltos parados) nunca cruzam; razão entre picos da água 0,67; ω_d da água 6,312 rad/s; H1 congelado aos 2,1 s; F_b = 0 nos extremos |
| 6 | Gráficos | envoltória tangente perto dos picos (≤ 2 px); degraus da escada nos instantes de v = 0; quarto de círculo com raio exato; colisão das raízes em (−5,4, −0,3); lupa ×10 exata; nenhuma curva cortada na borda do painel |
| 7 | Three.js | espiral com γ = 0,15 / 1,0 / 2,0 ω₀; giro sem roll parando no fim; vista de lado coincidindo com o painel Manim ≤ 2 px; custo por quadro registrado; sem sombra/brilho/partícula |
| 8 | Ponte | cartão R1 com selo GEO; mini-cartão no slot fixo; ✓ turquesa na linha 2 no B1-3.5, linha 1 no B3-1.6, linha 3 no B4-4.5; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05 em B2-2, B3-2, B4-3 e B5-2; nenhum livro na tela |
| 9 | Cores | b, γ, β, F_b HEAT; ω₀, ω_d, v, τ, T_d violeta; x, A₀, x₀ laranja; k azul-gelo; m rosa; F_mola azul; K ciano; U magenta; ẍ verde; constantes C₁, C₂, r, δ brancas; líquidos só nos cilindros (35 %); "sen" na tela |
| 10 | Tamanhos | altura do MathTex da coluna igual no vídeo todo (± 2 %); texto ≥ 18 px (eixos/unidades 16 px; mini-cartão 11–12 px); nenhuma linha além de x = 7,6 u; seta × rótulo ≥ 12 px |
| 11 | Alvos | 24 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; fonte/traço não contam |
| 12 | Emendas | ≤ 1 px entre lotes; ordem PH, PA, PB1–PB5, PS; duração total no `montagem_v1.txt` |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão; caminhos do preview, da prancha e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a cena Three.js (espiral de fase: geometria nova, nada portado do arsenal), as camadas ortográficas usadas, a resolução, o custo por quadro, o alinhamento medido (px) e o que faltou; `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Qualquer edição global; alterar unidades de outros episódios.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`.
- Animar os blocos com fórmula aproximada em vez da EDO; mostrar crítico ou supercrítico cruzando o zero a partir do repouso.
- Força externa, ressonância ou fator Q na tela (ficam para o 2.2-T2 e o 2.2-T3).
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, respingo, câmera passeando.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela; livro citado na tela; reescrever a fala (letra solta, tags e pronúncia já estão limpas na v1.1).

## 9. Condição de parada
Pare quando o preview silencioso inteiro estiver montado, os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo) e as 24 comparações estiverem na prancha. Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
