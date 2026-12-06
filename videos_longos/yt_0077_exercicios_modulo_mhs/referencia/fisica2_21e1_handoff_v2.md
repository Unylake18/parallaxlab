# HANDOFF v2 · yt_0077 · FÍSICA II · EP. 05 · Exercícios do módulo: movimento harmônico simples · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_21e1_handoff_v2_completo.zip`.
> **v2 substitui a v1** (nada da v1 foi renderizado): escada nova de 12 exercícios com cinco problemas mais difíceis, **sem selos de nível** na tela e sem rótulo de nível na fala.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração é a **v2.1** da proposta (§5, já com o refino Gemini filtrado); a voz só vem no HANDOFF FINAL, depois que o preview for aprovado. A única exceção são stills nativos 1920×1080, que servem só para o QA (§6).
> **Números:** `yt_0077` · **FÍSICA II · EP. 05** (combinado com o EP. 04 = yt_0076, pequenas oscilações). Se o Kaio mudar o número, troque só o nome da pasta e a ficha.
> **Duração:** ≈ **46:40** de fala (8.401 palavras a 3 palavras/s, 31 âncoras, 202 gatilhos). É uma estimativa, **não** um alvo: não acelere a escrita, não tire degrau, não estique cena.
> **3D:** **nenhuma cena com câmera trabalhando.** Os aparatos (bancadas, molas, bandeja e esfera, prato, carne, barco, cais, recipiente e densímetro, sino, pêndulo com mola, régua, arame em V, calha, bolinha, molécula, violino, alto-falante, cilindro de óleo) são **camada Three.js ortográfica por quadro**, como no EP. 03.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0077_*`:
   - se não existe, crie a pasta (§2);
   - se existe vazia, reutilize;
   - se tem trabalho desta produção, continue dali;
   - se tem trabalho de origem incerta, **não apague nem substitua**: relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório, sem executar nada do pacote. Copie para `videos_longos/yt_0077_exercicios_modulo_mhs/referencia/` só o que faltar.
4. **Padrão da Física II no repositório:** confira se `docs/padrao_video_longo.md` já tem a seção "Série Física II · Oscilações e Ondas" e se `assets/fisica2/` existe (lote P0 do EP. 01, yt_0073).
   - Se existir: use o que está lá (`aplicar_fundo_fisica2`).
   - Se não existir: **não faça o P0 aqui**. Use o fundo de `referencia/padrao_fisica2/fundo_oficial/` direto, como `camera.background_image`, só dentro da unidade, e anote no relatório.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e as regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF, 3D em Three.js).
2. `referencia/fisica2_21e1_exercicios_integradores_proposta_v2.md` §5. É a fonte de:
   - âncoras, **fala v2.1**, **Tela** e **Coluna** (`[ensina]`/`[mecânica]`, com o centro y de cada linha);
   - gatilhos em **negrito**: 1 gatilho ↔ 1 linha da coluna, na ordem. No H1, A1, H2, S1 e S2 os negritos disparam textos e cartões. A palavra **nunca** em negrito no E10-1 é ênfase, não gatilho.
   - `referencia/fisica2_21e1_narracao_v2_1.md` tem a mesma fala corrida, com a contagem por âncora (já refinada; não divergem).
3. `referencia/quadros_alvo_v2/`: **posição, tamanho e cor**.
   - São 31 jpg 1920×1080 + `00_folha_contato_v2.jpg` + o gerador `qa21e1.py` (matplotlib em unidades do Manim, base no `qa23.py` do EP. 03).
   - **Os aparatos são Three.js**: saem de `quadros_alvo_v2/three/cena.html` (câmera **ortográfica** com o mesmo quadro do Manim, −8…8 × −4,5…4,5, fundo transparente, sem sombra projetada, sem brilho, sem partícula). Objetos novos deste EP: `helice` (mola helicoidal entre dois pontos), `esfera` (com faixa âmbar opcional para ver o giro), `toro`, `disco`, `calha`, `sino` (com badalo no mesmo eixo), `barco`, `cais`, `agua`, `violino`, `falante`, `oleo`; e `bloco` aceita `rz` e `alpha`. O densímetro e o arame em V usam `barra` (cilindro entre dois pontos) e `agua`. Os parâmetros de cada quadro estão em `three_specs/NN_*.json` e as camadas prontas em `three_png/`.
   - **No vídeo, faça igual:** copie `cena.html` para `videos_longos/yt_0077_*/threejs/` e anime passando o estado do Manim a cada quadro (`window.montar({objs:[...]})` + screenshot com fundo transparente; `render3d.js` é o modelo do laço). Câmera ortográfica nas unidades do Manim ⇒ centro do bloco, pivô, centro da bolinha e CM caem nas coordenadas da conta, alinhamento ≤ 2 px **sem** `timeline.json`. Setas, rótulos, arcos, círculos de referência, chaves, contornos coloridos (o fino rosa da massa), gráficos e contas são do Manim, por cima.
   - Gerar de novo: `TRES_RUN=<pasta com node_modules de three@0.160.0 e playwright> python3 qa21e1.py .` (renderiza só as camadas cujo JSON mudou).
   - Se a proposta e o `qa21e1.py` divergirem numa posição, **vale o `qa21e1.py`**. Divergências conscientes no §4.1.
   - O alvo fixa geometria e cor. Fonte e traço são os do Manim (Space Grotesk no texto, MathTex na matemática, unidades em romano, **sen** e **tg**, nunca "sin"/"tan").
4. A proposta §2: **matemática**, conferida em `referencia/verificacao/verifica_21e1.py` → `saida.txt` (sympy + numérico, **140/140**; os exercícios novos são os blocos N1–N5).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: padrão aprovado da série (fundo, paleta, cabeçalho, voz, 3D). **A ponte "ensino médio → superior" do padrão não vale neste EP:** o Kaio pediu sem rótulos de nível.
6. Este handoff: implementação, lotes, restrições e QA.
7. Unidades-base (§2): só para portar infraestrutura.

| Assunto | Fonte |
|---|---|
| Matemática | proposta §2 |
| O que se fala, a ordem e o momento | proposta §5 (fala v2.1) |
| Aparência e posição | alvos |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Conflito objetivo de matemática: preserve a proposta, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. **O que você pode alterar:** só `videos_longos/yt_0077_exercicios_modulo_mhs/`. Nada global.
2. **Escopo:** o vídeo inteiro numa passada, lote a lote, nesta ordem. Cada lote só começa quando o anterior passou no QA do §6.
   1. **`PE1`** (E1-1, E1-2) e **`PE2`** (E2). Calibra fundo, caneta, coluna em x = 0,6 com troca de coluna por âncora, cabeçalho `EXERCÍCIO N · NOME` (**sem selo**), cartão DADOS, bancada Three.js e o **círculo de referência** com projeção; barco e cais com o círculo de eixo vertical. Alvos 04–06.
   2. **`PE3`** (E3) e **`PE4`** (E4-1, E4-2): disco + bloquinho; bandeja com esfera numa mola vertical, diagrama de forças da esfera e círculo de eixo vertical começando embaixo. Alvos 07–09.
   3. **`PE5`** (E5-1, E5-2) e **`PE6`** (E6-1, E6-2): balança de prato com a queda, a colisão e o novo equilíbrio; molas associadas e mola cortada. Alvos 10–13.
   4. **`PE7`** (E7): recipiente com líquido e densímetro (fora de escala, com a etiqueta). Alvo 14.
   5. **`PE8`** (E8-1, E8-2) e **`PE9`** (E9-1, E9-2): gráfico de U, barras K/U, mini-círculo com o ponteiro fantasma riscado; círculo grande com as quatro largadas; duas partículas em espelho. Alvos 15–18.
   6. **`PE10`** (E10-1 a E10-4): sino com badalo, pêndulo com mola no meio, régua com gráfico T(s), arame em V com o pêndulo simples equivalente. Alvos 19–22.
   7. **`PE11`** (E11-1 a E11-4): miniaturas, mola com massa (rampa de velocidades), calha com bolinha rolando, molécula de HCl com o gráfico U(r). Alvos 23–26.
   8. **`PE12`** (E12-1 a E12-3): ponteiros + curvas no tempo, violino e batimento, Lissajous pelos dois círculos. Alvos 27–29.
   9. **`PH`** (H1), **`PA`** (A1, H2) e **`PS`** (S1, S2). Alvos 01–03, 30, 31.
   10. Por último: `montar.py`, `qa_emendas77.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte para a emenda ficar ≤ 1 px.

   **Ordem montada:** PH, PA, PE1, PE2, …, PE12, PS.

   Se um lote for reprovado, corrija só esse lote. Bloqueio real: não simule evidência; entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o QA.
3. **Não invente.** Nada de efeito que não esteja escrito aqui: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado, mãos, personagens.

   **Movimento permitido (todo ele com a física exata, ver §4):**
   - corpos em MHS (bancadas, bandeja, prato, barco, densímetro, partículas, molas esticando junto), pêndulos e calha com a equação do exercício;
   - ponteiros girando anti-horário com ω da cena, projeções e arcos acompanhando;
   - a esfera que solta da bandeja no E4 (depois, lançamento vertical livre) e a queda e a colisão do E5 (queda livre, depois o MHS a partir de y₀ e v₀);
   - setas acompanhando o valor; a caneta.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos, lado a lado com o alvo do mesmo instante, em resolução cheia.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 46:40, 960×540, 15 fps) | `renders/v2/yt_0077_preview_v2_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| Camadas Three.js (PNG por quadro) | `threejs/` e `renders/v2/camadas/` |
| QA (relatórios do §6) | `renders/v2/qa/` |
| Comparação com os 31 alvos: still 1920×1080 ao lado do alvo, no instante de `self.marca` | `renders/v2/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas entre lotes | `renders/v2/qa/emendas_v2.jpg` + `emendas_deslocamento_v2.txt` + `montagem_v2.txt` |
| Tamanhos, gatilhos, grade, ordem da caneta, movimento, alinhamento 3D | `renders/v2/qa/tamanhos_v2.txt`, `gatilhos_v2.txt`, `grade_v2.txt`, `pena_ordem_v2.txt`, `movimento_v2.txt`, `alinhamento3d_v2.txt` |
| `ficha.md` com a seção Estado | na unidade |

`self.marca` = estado estabilizado depois da última ação da âncora e antes da saída seguinte.

## 2. Criar a unidade

```
videos_longos/yt_0077_exercicios_modulo_mhs/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k77.py                   (kit: coluna com troca por âncora, cabeçalho, cartão DADOS, círculo de referência,
                            setas finas, chaves, gráficos, caneta, ponte Manim ↔ camada Three.js, integradores)
  cena.py                  (PH, PA, PE1…PE12, PS)
  threejs/                 (cena.html + render por quadro)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa77.py · qa_emendas77.py · qa_montagem.py · still.sh · compara.py
  renders/v2/…
```

**Unidades-base (só portar; não altere nenhuma):**
- **Infraestrutura de longo e da Física II:** parta do kit mais recente da série no seu checkout (`k75.py` do EP. 03 ou `k73.py` do EP. 01): caneta glifo a glifo, coluna e gatilhos, `montar.py`, `still.sh`, `compara.py`, `qa_montagem.py`, `qa_emendas`, `FLASH POR QUADRO` e a ponte com a camada Three.js ortográfica do EP. 03.
- **Molde de integrador** (cabeçalho `EXERCÍCIO N`, coluna que limpa por âncora, ✓ turquesa): o integrador mais recente fechado (yt_0072 ou yt_0068).
- **Vocabulário de física (setas finas, cores):** `videos_longos/yt_0025_momento_angular_corpo_rigido/`.

**Config:** `template/config_horizontal.py` (16 × 9 u; 1 u = 120 px a 1080p): `x_m = (x_px − 960)/120`, `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6, com `3d_threejs:` e `solido_3d:` como estão lá.
- Acrescente `## Estado`, uma linha por lote.
- No topo: `Série pública: **FÍSICA II · EP. 05**` e `# EXERCÍCIOS DO MÓDULO: MOVIMENTO HARMÔNICO SIMPLES`.

## 3. Camada Three.js (vale para todos os lotes)
- **Uma cena por quadro**, câmera ortográfica −8…8 × −4,5…4,5, z = 30, fundo transparente. Luz: hemisférica + duas direcionais, como em `cena.html`. Sem sombra projetada, sem brilho.
- O estado (posição do bloco, ângulo do pêndulo, comprimento da mola) vem do **Manim**, que calcula a física; o Three.js só desenha. A mola `helice` é re-gerada a cada quadro entre a parede e a face do bloco (o número de espiras não muda; o passo muda).
- **Custo:** registre o tempo médio por quadro por lote. Renderize só os trechos em que o aparato se mexe; trechos parados usam um PNG fixo.
- Esfera que rola (H1, E11-3): a faixa âmbar gira com `Ω = v/r` (rolamento sem deslizar), no sentido certo.

## 4. Gestos de tela e física do movimento (por âncora)
A Tela de cada âncora está na proposta §5. Pontos que mudam a implementação:

- **H1:** as duas calhas têm o mesmo R (2,6 u na tela). O bloquinho desliza com `θ'' = −(g/R) sen θ`; a bolinha rola com `θ'' = −(5g/7R) sen θ` (centro em R − r; use (5/7)·g/(R − r) com r = 0,22 u). θ₀ = 15° nos dois. Ajuste g na escala da tela para o período deslizando ser ≈ 2,4 s; o gatilho 3 cai quando o descompasso é visível (≥ 15° de diferença de fase), por volta da 4ª ida e volta. Registre os dois períodos no `movimento_v2.txt` (razão = 1,183 ± 0,5 %).
- **E1-2:** ponteiro em 1,74 rad (99,7°) no `self.marca`; projeção tracejada cai no centro do bloco (≤ 2 px); a escala do eixo x e o raio do círculo são a mesma (1 u = 4 cm, A = 1,85 u).
- **E2:** 1 u = 12,5 cm (A = 1,6 u). O barco e a água sobem e descem juntos com x = A cos θ; com θ = 0 o convés fica na altura do cais. O arco turquesa de ±60° em torno do topo do círculo (eixo de referência vertical). Período na tela = 3,5 s real (ou ilustrativo, anote).
- **E3:** o conjunto oscila junto com A = 1,0 u antes do 4.1 e congela em x = +A no 4.1. No 4.7 volta a oscilar e a seta do atrito f acompanha `f = m·a` (zero no centro, máxima nos extremos, sempre para o centro).
- **E4-1/E4-2 (novo):** 1 u = 10 cm; equilíbrio em y = 0,4; ponto A em y = −1,1; marca `y = g/ω²` em y = 1,34; topo em y = 1,9. A bandeja (com a esfera) faz `y = −A cos ωt` a partir do A com ω = 10,21 rad/s (desacelere na tela e anote o fator). O diagrama de forças da esfera (N para cima, mg para baixo) fica à parte, em (−2,3; 2,3), como no alvo 08; no E4-2 o círculo de referência (centro (−2,4; 0,4), raio 1,5 u, eixo **vertical**, ponteiro começando **para baixo**) entra no lugar do diagrama. A esfera se separa da bandeja **exatamente** no quadro em que o ponteiro passa 128,8° (y = 1,34) com v = 1,19 m/s e segue em lançamento vertical livre (sobe 0,73 u), enquanto a bandeja continua o MHS; corte a cena antes de a esfera cair de volta.
- **E5-1/E5-2:** a carne cai em queda livre (1 u = 25 cm, h = 1,6 u), gruda e o conjunto segue em MHS em torno do **novo equilíbrio** (0,22 u abaixo) com y₀ = −0,0539 m e v₀ = +2,57 m/s ⇒ A = 0,206 m = 0,82 u na tela. Não deixe o prato atravessar a base: no fundo do curso ele fica 0,82 + 0,22 = 1,04 u abaixo do equilíbrio antigo (y = −1,24), acima da base (−2,2). O círculo tem eixo de referência **vertical**.
- **E6-1:** o bloco desce y e as duas setas F (cima/baixo) apontam para cima com comprimentos proporcionais a k₁ e k₂ (1 : 3). **E6-2:** a junção entre as molas desce menos que o bloco: y₁/y = k₂/(k₁ + k₂) = 3/4 (a mola mais mole estica mais).
- **E7 (novo):** esquema fora de escala (haste engrossada), com a etiqueta `FORA DE ESCALA`. No 11.2 o densímetro afunda 0,35 u e o pedaço extra da haste ganha contorno laranja; no 11.6 ele é solto e faz MHS com T = 2,20 s de tela (amplitude 0,35 u, sem amortecer). A superfície do líquido fica parada.
- **E8-1:** escalas do gráfico: 1 u = 0,10 m em x e 1 u = 0,10 J em U; a parábola é exatamente ½kx² com k = 10 N/m. Barras K ciano / U magenta exatas. O ponteiro fantasma do arco-tangente (33° no 1º quadrante, tracejado) aparece riscado em âmbar no 12.8.
- **E8-2:** as quatro largadas em ±30° e ±150° (âmbar finos), os quatro ponteiros girados de 90° (laranja) com as sombras caindo exatamente em ±A/2.
- **E9:** escala 1 u = 1,25 cm; partículas em espelho exato (`x₁ = −x₂`); toque no centro em t = π/120 s do tempo da física; na tela, desacelere (fator registrado no `movimento_v2.txt`), porque 26 ms não se veem. O ponteiro 2 anda os 150° com o arco âmbar.
- **E10-1:** sino e badalo oscilam com o **mesmo ângulo** o tempo todo (o badalo é desenhado preso no mesmo eixo, comprimento L = 2,94 u); θ₀ = 10°; a casca do sino fica translúcida para ver o badalo (como no alvo).
- **E10-2 (novo):** 1 u = 25 cm (haste de 4,0 u, pino em (−4,6; 2,6)); a mola horizontal é re-gerada a cada quadro entre o ponto do meio da haste e a parede (x = −1,1), relaxada na vertical. Equação completa `m l² θ'' = −m g l sen θ − k (l/2)² sen θ cos θ` (RK4), θ₀ = 10°; período de tela proporcional ao real (1,41 s) e anotado.
- **E10-3:** a régua oscila presa no furo a s* do CM; no 18.5 o furo **desliza** ao longo da régua até s* (corte seco entre posições é aceito). A curva T(s) do gráfico é a fórmula exata.
- **E10-4 (novo):** 1 u = 12,5 cm; vértice em (−4,4; 2,4), braços de 4,0 u a ±30°; CM do V a d = 1,73 u do vértice. No 19.7 entra o pêndulo simples de 3,08 u em (−1,6; 2,4) e os dois oscilam **juntos** (θ₀ = 8°, mesma equação completa; a linha âmbar liga a bolinha ao centro de oscilação no eixo do V).
- **E11-2 (novo):** a bancada pode oscilar devagar; as cinco setas de velocidade crescem em linha reta de zero (parede) até a do bloco, acompanhando o valor de v a cada quadro. Use ω = 19,07 desacelerado (anote o fator); sem efeito de "massa" na mola além do traço um pouco mais grosso.
- **E11-3:** igual ao H1, só a calha da direita, grande (R = 3,0 u, r = 0,35 u); no 22.7 a calha da esquerda volta pequena e as duas rodam juntas com contador de idas e voltas.
- **E11-4:** a molécula vibra com amplitude pequena (≤ 0,08 u), H se mexendo 35 vezes mais que o Cl (centro de massa parado). A parábola tracejada encosta no fundo do poço com a curvatura exata k = U″(r₀).
- **E12-1:** a soma gira rígida com os dois ponteiros (ω de tela = 2π/3 rad/s); as curvas no tempo embaixo são as mesmas três funções.
- **E12-2:** o gráfico mostra 1 s de som com portadora ilustrativa e envelope com **3** pulsos; no 25.5 troca para **4** pulsos.
- **E12-3:** o ponto traça a figura (b) a partir dos dois círculos (ω e 2ω); a figura (a) no inset pequeno.
- **A1:** doze etiquetas em duas fileiras de seis, na ordem do vídeo; no gatilho 3 uma seta GEO fina cresce da esquerda para a direita embaixo das fileiras (a escada), sem texto.
- **S2:** a bancada de cima em MHS; a de baixo em MHS amortecido ilustrativo (o pistão no óleo) que para em ~4 ciclos; sem número nem fórmula. Depois `self.clear()`, CTA sozinho, depois a prévia pequena.

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)
1. **E5-1:** a mola fica **embaixo** do prato (balança de prato), não presa no teto.
2. **E5-2:** sem "escala ampliada"; mesma escala de 1 u = 25 cm (Δ = 0,22 u). Rótulos `EQUILÍBRIO ANTIGO` e `NOVO EQUILÍBRIO` acima/abaixo de cada linha, à esquerda.
3. **E12-2:** sem mão; a cravelha só gira.
4. **E2:** escala 1 u = 12,5 cm (A = 1,6 u); eixo x em x = −3,95; círculo em (−1,6; 0,0).
5. **E11-3, 22.6:** a fração de ω² fica em linha (`÷`), não em fração dupla, para caber na coluna.
6. **Tamanho do MathTex da coluna:** 24 px de referência; algumas âncoras longas usam 22 ou 21 (anotado no `qa21e1.py`, parâmetro `size`). Mantenha a mesma altura dentro de cada âncora.
7. **E12-1, 24.5:** encurtada para `√(3/4 + 9/4) = √3; tg = −√3 NO 4º QUADRANTE ⇒ −60°` (a divisão (−3/2)/(√3/2) fica na fala).
8. **E4-1:** as setas N e mg ficam num diagrama de forças à parte (`NA ESFERA`, em (−2,3; 2,3)), não em cima da esfera, para não cruzar a bandeja.
9. **E7:** o densímetro do alvo já está afundado (estado do 11.2 em diante); a linha `MARCA DO EQUILÍBRIO` marca na haste o ponto que ficava na superfície.
10. **E10-4:** o alvo mostra o V e o pêndulo simples na vertical (θ = 0) para a geometria ficar legível; no vídeo os dois oscilam juntos.

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | gatilho 3: bloquinho adiantado, `QUEM É MAIS LENTA, E QUANTO?` |
| 02 | A1 | título com as doze etiquetas acesas e a seta da escada |
| 03 | H2 | as quatro perguntas |
| 04–05 | E1-1, E1-2 | última linha |
| 06 | E2 | última linha (θ = 40°) |
| 07 | E3 | última linha (conjunto congelado no extremo) |
| 08–09 | E4-1, E4-2 | última linha (08: bandeja na marca `g/ω²`; 09: esfera recém-solta, ponteiro em 128,8°) |
| 10–11 | E5-1, E5-2 | última linha (10: carne ainda no alto, como referência de h) |
| 12–13 | E6-1, E6-2 | última linha |
| 14 | E7 | última linha (densímetro afundado) |
| 15–16 | E8-1, E8-2 | última linha |
| 17–18 | E9-1, E9-2 | última linha (18: no toque) |
| 19–22 | E10-1 a E10-4 | última linha |
| 23–26 | E11-1 a E11-4 | última linha |
| 27–29 | E12-1 a E12-3 | última linha |
| 30 | S1 | as quatro etiquetas |
| 31 | S2 | cartão `PRÓXIMO VÍDEO` (antes do CTA) |

## 5. Contas (o que a tela escreve)
A coluna linha a linha está na proposta §5, cada linha com o seu y e o seu tipo; o número da linha (ex.: 5.4) é o índice da âncora (5 = E4-1) e a linha. **Cada âncora limpa a coluna** (as linhas anteriores saem juntas, num `FadeOut` de grupo, sem flash). Degraus que **não** podem ser fundidos:
- E1-1: 1.3 → 1.4 (`k = mω²` escrito antes dos números; `17,3` escrito antes de `26,0`);
- E1-2: 2.1 (a fase `1,74 rad` antes de `99,7°`), 2.2 (`cos(1,74)` → `−0,168` → `−1,25 cm`);
- E3: 4.2 → 4.4 (a massa do bloquinho cancela por glyph map; a desigualdade isola A por glyph map);
- E4-1: 5.2 (N = 0 antes de a = −g), 5.3 (ω² com a massa total), 5.4 (`a = −ω²y = −g` isola y por glyph map) → 5.6 (soma com A numa linha própria);
- E4-2: 6.1 → 6.2 (y substituído) → 6.3 (`2,249 rad` antes de `128,8°`) → 6.4 (ω antes de t); 6.5 (a raiz com os dois quadrados escritos) → 6.6; 6.7 (o outro caminho, com `0,778`);
- E5-1: 7.2 → 7.3 (momento literal antes dos números); E5-2: 8.2, 8.5, 8.6 (Pitágoras com os dois quadrados escritos);
- E6-2: 10.1 → 10.3 (soma dos esticamentos, divide por F por glyph map);
- E7: 11.1 (M = ρV₀ antes de tudo), 11.3 (k_ef identificado), 11.4 (ρ cancela por glyph map, riscado em diagonal fina), 11.5 (potências de dez escritas) → 11.6;
- E8-1: 12.6 → 12.7 (sinais antes do quadrante) e 12.8 (a armadilha numa linha própria);
- E8-2: 13.2 → 13.3 (divide por cos² e sen² por glyph map) → 13.4 → 13.5;
- E9-1: 14.4/14.5 (cos e sen com sinais antes do φ); E9-2: 15.2 (a equação antes de `π/120`) e 15.4 (o mesmo resultado pelo círculo);
- E10-1: 16.3 → 16.4 (o g cancela por glyph map);
- E10-2: 17.1 (sen θ ≈ θ visível), 17.3 (o braço l/2 e o esticamento l θ/2 multiplicados), 17.4 (os dois torques somados) → 17.5 → 17.6 (9,8 + 10 escritos);
- E10-3: 18.2 (a massa cancela) → 18.4 (derivada) → 18.6;
- E10-4: 19.2 (cos 30° antes de √3 l/4), 19.4 (m cancela por glyph map) → 19.5 (as duas formas do período) → 19.6;
- E11-1: 20.2 → 20.3 (2a q̇ em evidência por glyph map);
- E11-2: 21.1 → 21.2 → 21.3 (a integral com L³/3 escrito) → 21.4 (L³ cancela por glyph map) → 21.5; 21.6 (0,40 + 0,04 escrito);
- E11-3: 22.3 (as duas cinéticas somadas) e 22.4 (o Taylor de 1 − cos θ numa linha própria); E11-4: 23.3 → 23.4 (B substituído; −2 + 11 = 9 visível);
- E12-1: 24.3, 24.4 separadas; E12-3: 26.2 → 26.3 → 26.4 (sen ωt → x/A por glyph map) e 26.6 → 26.7.

Termos com origem no desenho voam (`TransformFromCopy`): números do cartão DADOS para a coluna (E1-1.1 e os dados de cada exercício), A da chave, θ e φ dos arcos, h, d, L, l, s das chaves, k da mola, `R − r` da calha, A e V₀ do densímetro. Todo o resto entra na caneta (glifo a glifo, traço finíssimo).

## 6. QA (rode `qa77.py`, `qa_emendas77.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo | `background_image` = PNG da Física II; retícula em x = 960 ± 120n px com erro ≤ 1 px nos stills; **nada abaixo de y = −3,6 u** (cartão DADOS termina em −3,55) |
| 2 | Gatilhos | 202 gatilhos ↔ linhas/eventos na ordem; `gatilhos_v2.txt` com o tempo estimado (3 p/s); do início de um ao do próximo ≥ 8 palavras e tela parada ≤ 40 palavras (conferido no texto; reportar exceções) |
| 3 | Caneta | toda linha nasce glifo a glifo no seu gatilho; `FLASH POR QUADRO` = 0 eventos; nenhum `FadeIn` de linha pronta; troca de coluna sem flash |
| 4 | Conta inteira | cada degrau do §5 separado, na ordem, com o tempo no `pena_ordem_v2.txt` |
| 5 | Movimento (`movimento_v2.txt`) | H1/E11-3 razão de períodos 1,183 ± 0,5 %; E3 atrito = m·a em 5 instantes; E4 a esfera solta no quadro com y = 0,094 m (± 1 quadro) e com v = 1,19 m/s; E5 prato nunca abaixo de y = −1,30 nem atravessando a base; E2 convés = cais em θ = 0 (≤ 2 px); E9 `x₁ = −x₂` (≤ 1 px) e toque no tempo da física × fator de tela; E6-2 junção em 3/4 do deslocamento; E7 período de tela 2,20 s × fator; E10-1 sino e badalo com o mesmo ângulo (≤ 0,5°); E10-4 V e simples em fase (≤ 1° por 3 ciclos); E11-2 setas proporcionais à distância da parede (≤ 2 %); E12-2 3 e 4 pulsos por segundo de tela |
| 6 | Círculos de referência | giro anti-horário; raio = A na escala do esquema; projeção no centro do corpo ≤ 2 px; eixo vertical no E2, no E4-2 (começando embaixo) e no E5-2 |
| 7 | Three.js | câmera ortográfica = quadro do Manim; alinhamento Manim × camada ≤ 2 px nos pontos de amarração (centro do bloco, pivô, centro da bolinha, CM); custo por quadro registrado; sem sombra/brilho |
| 8 | Sem rótulo de nível | nenhum selo no cabeçalho nem na coluna; nenhum livro na tela |
| 9 | Cores | paleta da proposta §1 (x/A laranja; v, ω, f, T violeta; a, g verde; F e atrito azul; k azul-gelo, inclusive no HCl; m, M (bandeja e mola), I, μ rosa; N e empuxo azul de força; ρ branco; φ, θ âmbar; K ciano; U magenta; L, d, l, R, r, s, h, A e V₀ do densímetro cinza); "sen" e "tg" em toda a tela; ✓ turquesa e ⚠ âmbar no começo da linha |
| 10 | Tamanhos | altura do MathTex da coluna igual dentro da âncora (± 2 %); nenhuma linha além de x = 7,6 u; sobreposição seta × rótulo ≥ 12 px |
| 11 | Alvos | 31 comparações still × alvo; desvio ≤ 0,1 u (12 px) nos elementos principais; diferenças de fonte/traço não contam |
| 12 | Emendas | ≤ 1 px entre lotes; ordem PH, PA, PE1–PE12, PS; duração total no `montagem_v2.txt` |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada": arquivos alterados; verificações e renders com o resultado de cada portão do §6; caminhos do preview, da prancha de alvos e dos relatórios; tempo de render por lote; limitações reais.

**No lugar do "Teste do arsenal":** a camada Three.js ortográfica (objetos usados por lote), resolução, custo por quadro, alinhamento medido (px) e o que faltou; o `git status --short` do início e do fim; se o padrão da Física II já estava no repositório ou veio da `referencia/`.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- O lote P0 do EP. 01 ou qualquer edição global.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D dentro do Manim (`ThreeDScene`), Blender, `Solido3D`, câmera em perspectiva passeando.
- Pêndulo ou calha animados com o cosseno no H1 e no E11-3 (o descompasso é o conteúdo: equação completa).
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, mãos.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin"/"tan" na tela; livro citado na tela; selo `ENSINO MÉDIO`/`ENSINO SUPERIOR` (saiu na v2); reescrever a fala (o refino vem depois, por fora).
- Citar outro vídeo como existente ("no vídeo anterior"): a fala não cita; não acrescente.

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 12 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 31 comparações com os alvos estiverem na prancha.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview e a narração refinada.
