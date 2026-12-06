# HANDOFF v1 · yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS · PREVIEW

> Handoff para o **Claude Code** no repositório. Tudo o que você precisa está aqui, no `AGENTS.md` e no zip `fisica2_21t1_handoff_v1_completo.zip`.
> **Fase aberta: preview silencioso 960×540 / 15 fps.** Não faça voz, SRT, vídeo 1080p, master, entrega, commit, branch nem push. A narração **v1.2** (v1.1 = refino externo filtrado; v1.2 = trailer do curso inteiro); a voz só vem no handoff final, depois do preview aprovado. Stills nativos 1920×1080 são a única exceção, e servem só para o QA (§1).
> **Números confirmados pelo Kaio:** `yt_0073` · **FÍSICA II · EP. 01**. A duração ≈ **20:57** de fala (3.772 palavras a 3 p/s) é estimativa, **não** alvo: não acelere a escrita, não tire degrau e não estique cena para chegar num número.
> É o **primeiro vídeo da série Física II · Oscilações e Ondas**, e ele inaugura três coisas:
> 1. o **fundo oficial da Física II** (43 "fio de luz", azul-petróleo com retícula de osciloscópio, parado na câmera);
> 2. a **ponte ensino médio → ensino superior** (cartão, ✓ e selos);
> 3. a **abertura de estreia** (gancho frio + trailer do **curso inteiro de Física II**, 13 módulos em três atos).
>
> O lote **P0** registra esse padrão no repositório antes do primeiro render. Este vídeo **não tem 3D** (`3d_threejs: nenhuma`): tudo é 2D no Manim.

---

## 0. Como trabalhar (leia primeiro)

### 0.0 Estado inicial
1. Rode `git status --short` e guarde a saída no relatório. Preserve tudo o que existe.
2. Procure `videos_longos/yt_0073_*`:
   - não existe → crie (§2);
   - existe vazia → reutilize;
   - tem trabalho desta produção → continue dali;
   - tem trabalho de origem incerta → **não apague nem substitua**; relate e pare só a operação afetada.
3. Descompacte o zip numa pasta temporária **fora** do repositório (sem executar nada do pacote) e copie para `videos_longos/yt_0073_massa_mola_equacao_mhs/referencia/` só o que falta.
4. Se faltar um arquivo indispensável, aquela etapa fica bloqueada. Não recrie alvo nem trecho de narração por aproximação.

### 0.1 Fontes de verdade e precedência
1. `AGENTS.md`: ambiente, Git e regras do canal (caneta, conta inteira, "a tela mostra, a voz conversa", CRF).
2. `referencia/fisica2_21t1_narracao_v1_2.md` + a proposta v1.2 §5: âncoras, **fala v1.1**, **Tela**, **Coluna** (`[ensina]`/`[mecânica]`, centro y de cada linha) e gatilhos em **negrito**.
   - Regra geral: 1 gatilho ↔ 1 linha da coluna, na ordem.
   - No H1, H2, A1, R1 e S2 os negritos disparam textos, vinhetas e cartões.
3. `referencia/quadros_alvo_v1/` (20 jpg 1920×1080 + `00_folha_contato_v1.jpg` + o gerador `qa21.py`, em matplotlib): **posição, tamanho e cor**.
   - O `qa21.py` tem uma chave por alvo e os helpers `bancada`, `vet`, `eixos`, `curva`, `chave_h`/`chave_v`, `moldura`, `selo`, `cartao_em`, todos em unidades do Manim.
   - Se a proposta e o `qa21.py` divergirem numa posição, **vale o `qa21.py`** (lista das divergências conscientes no §4.1).
   - O alvo fixa geometria e cor. As fontes e o traço são os do Manim (Space Grotesk para texto, MathTex para matemática).
4. `referencia/fisica2_21t1_massa_mola_equacao_mhs_proposta_v1_2.md` §2 e §5: **matemática** e conta inteira. Conferida em `referencia/verificacao/verifica_21t1.py` → `saida.txt` (sympy **56/56**).
5. `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md`: o padrão aprovado da série (fundo, paleta, cabeçalho, ponte, voz).
6. Este handoff: implementação, lotes, restrições e QA.
7. As unidades-base (§2): só para portar infraestrutura.

**Precedência por assunto:**

| Assunto | Fonte |
|---|---|
| Matemática | proposta |
| O que se fala, a ordem e o momento | narração v1.2 |
| Aparência e posição | alvos |
| Procedimento e QA | este handoff |
| Ambiente e Git | `AGENTS.md` |

Se houver conflito objetivo de matemática: preserve a proposta e a narração, registre a âncora e a expressão e **pare a parte dependente**.

### 0.2 Regras da passada
1. Arquivos que você pode alterar:
   - `videos_longos/yt_0073_massa_mola_equacao_mhs/`;
   - os arquivos globais do lote **P0** (§3), que este handoff autoriza explicitamente.

   Nada mais fora disso.
2. **Escopo: o vídeo inteiro numa passada só**, lote a lote, nesta ordem. Cada lote começa quando o anterior passou no QA do §6.
   1. **`P0`**: registrar o padrão da Física II (§3). Sem render.
   2. **`PB1`** (B1-1 a B1-4) primeiro. Ele calibra:
      - o fundo novo como `background_image` e a retícula alinhada;
      - a caneta e a coluna em x = 0,6;
      - a bancada padrão e as setas;
      - o gráfico a × x;
      - a volta do cartão `ENSINO MÉDIO` com ✓.

      Compare com os alvos 06 e 07 antes de seguir.
   3. **`PB2`** (B2-1 a B2-3): a roda das derivadas, a solução geral com o fantasma de φ e as duas bancadas pequenas com os dois casos. Alvos 08–10.
   4. **`PB3`** (B3-1 a B3-3): o período no gráfico (T = 4 quadradinhos), as três bancadas do isocronismo com as três curvas, e as bancadas 4m e 4k. Alvos 11–12.
   5. **`PB4`** (B4-1 a B4-3): o cursor sobre x, v e a, as defasagens com chaves, e os números. Alvos 13–15.
   6. **`PB5`** (B5-1, B5-2): a mola pendurada em três estados e a suspensão do carro. Alvos 16–17.
   7. **`PH`** (H1, H2), **`PA`** (A1, R1) e **`PS`** (S1, S2), nessa ordem. Alvos 01, 02_01–02_12, 03–05, 18 e 19.
   8. `montar.py`, `qa_emendas73.py` e `qa_montagem.py`. Se um `fim_*()` mudar, re-renderize o lote seguinte para a emenda ficar ≤ 1 px.

   **Ordem montada:** PH, PA, PB1, PB2, PB3, PB4, PB5, PS.

   Se um lote for reprovado, corrija só esse lote. Se houver **bloqueio real**, não simule evidência: entregue o parcial verificável e diga o que falta. Ao fechar cada lote, anote na `ficha.md` (seção Estado) o lote, o tempo de render e o resultado do QA.
3. **Não invente.** Nada de efeito que não esteja escrito aqui: brilho, pulso, partícula, sombra projetada, reflexo, câmera passeando, fundo animado, 3D.

   **Movimento permitido:**
   - os blocos oscilando em MHS exato (x = A cos(ωt + φ), com o tempo do vídeo);
   - a mola esticando junto com o bloco;
   - as setas crescendo (`GrowArrow`) e acompanhando o valor;
   - o cursor e o ponto andando no gráfico;
   - a caneta e os fenômenos simples das doze vinhetas do trailer (§4.3);
   - a roda das derivadas acendendo arco a arco;
   - o carro descendo 0,3 u (3,0 cm exagerados);
   - a roda do S2 girando em ritmo constante;
   - o cartão `ENSINO MÉDIO` entrando, encolhendo para o canto e voltando.

   Na dúvida, faça o mais simples e anote.
4. **Olhe os quadros.** Cada lote termina com stills 1920×1080 nativos lado a lado com o alvo v1 do mesmo instante, em resolução cheia.

## 1. O que entregar

| Saída | Caminho |
|---|---|
| Preview silencioso do vídeo inteiro (≈ 20:57, 960×540, 15 fps) | `renders/v1/yt_0073_preview_v1_540p15.mp4` |
| Um mp4 por lote | `media_<LOTE>/videos/cena/540p15/<LOTE>.mp4` |
| QA (relatórios do §6) | `renders/v1/qa/` |
| Comparação com os 31 alvos (01, 02_01–02_12, 03–19) (still 1920×1080 ao lado do alvo, no instante de `self.marca`) | `renders/v1/qa/comparacao/NN_<cena>.jpg` + `prancha_alvos.jpg` |
| Emendas entre lotes | `renders/v1/qa/emendas_v1.jpg` + `emendas_deslocamento_v1.txt` + `montagem_v1.txt` |
| Tamanhos, gatilhos, grade, ordem da caneta, sincronia, MHS | `renders/v1/qa/tamanhos_v1.txt`, `gatilhos_v1.txt`, `grade_v1.txt`, `pena_ordem_v1.txt`, `sincronia_v1.txt`, `mhs_v1.txt` |
| `ficha.md` com a seção Estado | na unidade |
| Diff do P0 (docs + asset) | `renders/v1/qa/p0_diff.txt` |

Os stills de comparação são **renderizados nativamente em 1920×1080** (fluxo `still.sh` + `compara.py` da base). Isso não autoriza master nem vídeo 1080p.

`self.marca` = o estado estabilizado depois da última ação da âncora e antes da saída seguinte. A tabela do §4 dá o instante de cada alvo.

## 2. Criar a unidade

```
videos_longos/yt_0073_massa_mola_equacao_mhs/
  ficha.md                 (da proposta §6 + seção Estado)
  referencia/              (o pacote do zip)
  k73.py                   (kit da unidade: bancada, setas, gráfico, caneta, coluna, cartão/selos)
  cena.py                  (PH, PA, PB1…PB5, PS)
  ancoras.json             (tempos estimados por âncora, 3 p/s, e o instante de cada gatilho)
  montar.py · qa73.py · qa_emendas73.py · qa_montagem.py · still.sh · compara.py
  renders/v1/…
```

**Unidades-base (só para portar infraestrutura; não altere nenhuma):**
- **Infraestrutura de longo:** o longo mais recente já fechado no seu checkout (yt_0070 ou yt_0069).
  - Copie e adapte: caneta glifo a glifo, coluna, gatilhos por palavra estimada, `montar.py`, `still.sh`, `compara.py`, `qa_montagem.py`, `qa_emendas`, `FLASH POR QUADRO`.
  - **Não** traga o fundo violeta, o `papel(ax)` do Cálculo nem a projeção oblíqua.
- **Vocabulário de física (bancada, setas finas, cores da Mecânica):** `videos_longos/yt_0025_momento_angular_corpo_rigido/`.

**Config:** `template/config_horizontal.py` (quadro 16 × 9 u, 1 u = 120 px a 1080p). Conversão: `x_m = (x_px − 960)/120`; `y_m = (540 − y_px)/120`.

### 2.1 ficha.md
- Copie o bloco da proposta §6 (id, formato, disciplina, bloco, módulo, referência, série pública, abertura, pergunta, payoff, cores, `3d_threejs: nenhuma`, `solido_3d: nenhum do arsenal Blender`, gancho).
- Acrescente `## Estado`, com uma linha por lote.
- `Série pública: **FÍSICA II · EP. 01**`; `# MASSA–MOLA E A EQUAÇÃO DO MHS`.

## 3. Lote P0: registrar o padrão da Física II no repositório (sem render)

Primeiro vídeo da série, por isso o padrão entra agora. Este handoff **autoriza** estas edições globais. Ninguém mais deve estar editando `docs/` ou `assets/` ao mesmo tempo; se estiver, pare o P0 e relate.

1. **Asset do fundo:** copie para `assets/fisica2/`:
   - `referencia/padrao_fisica2/fundo_oficial/fundo_fisica2_1920x1080.png`
   - `fundo_fisica2_960x540.png`
   - `gerar_fundo.py`

   Confira que o PNG de 1920×1080 tem a retícula com passo de 120 px e origem no centro: as linhas ficam em x = 960 ± 120n e y = 540 ± 120n, com erro ≤ 1 px. Grave a medição em `p0_diff.txt`.
2. **Helper:** `assets/fisica2/fundo.py`, com `aplicar_fundo_fisica2(scene)`. Ele:
   - põe `camera.background_image` no PNG da resolução do render (1920 para ≥ 1080p, 960 para o preview);
   - não desenha nada animado.

   Use-o no `cena.py` da unidade.
3. **`docs/padrao_video_longo.md`:** crie a seção `## Série Física II · Oscilações e Ondas (exceção de fundo)`, logo depois da seção da série Cálculo I–IV, com:
   - **Fundo:** o fundo é a opção 43 "fio de luz", parado na câmera. Nada abaixo de y = −3,6 u. Os eixos dos gráficos ficam sobre a retícula, com origem num cruzamento e 1 u (ou múltiplo de 0,5).
   - **Paleta:** a tabela da proposta §6, linha `cores`.
   - **Cabeçalho:** `OSCILAÇÕES E ONDAS · TÍTULO`; série pública `FÍSICA II · EP. NN · TÍTULO`.
   - **Ponte ensino médio → ensino superior (3 passos):**
     - cartão `ENSINO MÉDIO` com borda GEO #B8C4DA;
     - ✓ turquesa quando a construção chega na fórmula;
     - selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` com borda #2EE6D0;
     - nunca citar livro na tela ou na fala.
   - **Pronúncia:** ω "ômega", φ "phi", λ "lâmbda", γ "gama". ξ nunca é pronunciado: na tela tem a legenda "ξ: deslocamento do ar"; na fala é "o deslocamento do ar".
   - **Notação:** T só para período; a tensão da corda é F_T.
   - **3D:** em Three.js só onde a câmera trabalha.

   Fonte do texto: `referencia/padrao_fisica2/PADRAO_fisica2_oscilacoes_ondas_v1.md` §1–§3. Resuma; não cole o arquivo inteiro.
4. **`AGENTS.md`:** na lista "Consulte conforme necessidade", uma linha:

   > `docs/padrao_video_longo.md` seção "Série Física II · Oscilações e Ondas" + `assets/fisica2/` — fundo azul-petróleo com retícula, paleta e ponte ensino médio → superior; ler ao implementar qualquer longo dos módulos 2.1–2.6.
5. Não mexa em mais nada global: nem em outras seções, nem em `template/`, nem em outros vídeos.

   A didática global (conta inteira + voz que conversa nos docs) é de **outro** handoff (`HANDOFF_registrar_didatica_global.md`). Se ele já tiver sido aplicado, só não o desfaça.

## 4. Gestos de tela (por âncora)

O que cada âncora faz está na proposta §5 (**Tela**). Aqui vão o alvo, o instante do alvo e o que costuma dar errado.

**Aparato padrão (B1 a B4), em u do Manim:**

| Elemento | Posição e forma |
|---|---|
| Parede | aço em x = −6,8, de y = 0,4 a 2,2 |
| Piso | aço, y = 0,4, de x = −6,8 a −0,4 |
| Bloco | 1 × 1 u, preenchimento #2A3442, borda rosa, `m` rosa no centro; centro em x = −3,5 no equilíbrio |
| Equilíbrio | linha tracejada branca fina vertical; `x = 0` **acima** da linha (y ≈ 1,9), ver §4.1 |
| Mola | 10 espiras em zigue-zague da parede à face do bloco, esticando junto; `k` azul-gelo acima |
| Setas finas | x laranja em y = 2,4; a verde em 2,65; v violeta em 2,9; F azul em y = −0,1. O rótulo fica sempre **além da ponta**, nunca sobre a mola ou o bloco |
| Gráfico | eixo t de x = −6,8 a −0,8 em y = −2,2; 1 u = T/4; pico 1 u; rótulo `x` no topo do eixo vertical |

### 4.1 Divergências conscientes entre proposta e alvos (vale o alvo)

| Âncora | Proposta | Alvo v1 | Por quê |
|---|---|---|---|
| H1 | pisos em y = 2,0 / 0,2 / −1,6 | pisos em **1,25 / −0,5 / −2,25** | dá espaço ao texto em y = 3,0 e às setas v acima de cada bloco |
| B1 a B4 | `x = 0` embaixo da linha | `x = 0` **acima** (y ≈ 1,9) | embaixo fica a seta F (y = −0,1) |
| B2-3 | pisos em y = 2,0 / −0,6 | pisos em **1,55 / −1,3**, bancadas de x = −7,2 a −3,7, mini-gráficos de x = −3,3 a +0,1 | as 8 linhas da coluna e o selo à direita |
| B3-2 | pisos em y = 2,4 / 1,2 / 0,0 | pisos em **2,2 / 1,1 / 0,0**; gráfico com eixo em **y = −2,0** | pico de 1,5 u sem passar de y = −3,6 |
| Selos `O QUE O ENSINO MÉDIO NÃO MOSTRA` | topo do palco | **acima da coluna**, centro (3,4; 3,3) | o palco esquerdo está ocupado pelas bancadas |
| B5-1 | suporte em y = 2,6 | suporte em **2,8**; colunas em x = −6,0 / −4,3 / −2,6 | a chave ΔL e as duas forças sem cruzar a mola |
| B5-2 | piso em y = 0,0 | estrada em **y = −0,4**; chave `3,0 cm` à direita da carroceria | as rodas apoiadas na estrada |
| S1 | três linhas centradas | rótulo à esquerda (x = −6,5, cinza) + fórmula na coluna (x = 0,6) | mesmo conteúdo e gatilhos; leitura em duas colunas |
| S2 | "traços finos verticais apagados" como luz | três setinhas creme `#FFF3C4` com `LUZ`; seta curva de giro; `SOMBRA` sob o trilho | a luz e o sentido de giro ficam explícitos, sem efeito |

### 4.2 Alvos e instantes (`self.marca`)

| Alvo | Âncora | Instante |
|---|---|---|
| 01 | H1 | 3ª passagem, câmera lenta: os três blocos no centro, fantasmas tracejados nas posições de largada, setas v na razão 1 : 2 : 3 (v_max ∝ A), texto H.3 |
| 02_01–02_12 | H2 | as doze vinhetas, **cada uma em tela cheia** e no tamanho final (copie a composição do alvo): pergunta em branco no topo (y ≈ 3,05), **só o nome do ato** em turquesa pequeno no canto superior esquerdo (`OSCILAÇÕES E ONDAS`, `FLUIDOS`, `CALOR E TERMODINÂMICA`). **Nenhum número de módulo na tela** (nada de `2.7`). `02_00_folha_trailer.jpg` é só a folha de consulta das doze |
| 03 | H2 | cartão final do trailer: `FÍSICA II` · `OSCILAÇÕES · ONDAS · FLUIDOS · TERMODINÂMICA` · `DO BLOCO NA MOLA AO MOTOR TÉRMICO` · `13 MÓDULOS · TEORIA E EXERCÍCIOS`, com a bancada pequena oscilando embaixo |
| 04 | A1 | depois do último selo (`EXERCÍCIOS EM TODO MÓDULO`) |
| 05 | R1 | depois de R.4, antes de o cartão encolher |
| 06 | B1-2 | depois de B1-2.6: bloco em x = +1, seta F de −1 u, dinamômetro `6,0 N`, régua `0,030 m`, cartão no canto com ✓ |
| 07 | B1-3 | depois da moldura B1-3.4: bloco em x = +0,75, ponto (0,75; −0,5625) na reta |
| 08 | B2-1 | depois de B2-1.6: só os dois arcos cos → −sen → −cos acesos (turquesa); os outros dois apagados |
| 09 | B2-2 | depois de B2-2.7: curva com φ < 0 (pico deslocado 0,35 u), fantasma φ = 0 tracejado, chave A, ponto no instante em que o bloco está em x = +0,7 |
| 10 | B2-3 | depois de B2-3.8 |
| 11 | B3-1 | depois de B3-1.6, com o cartão ✓ |
| 12 | B3-2 | depois de B3-2.6 |
| 13 | B4-1 | pausa (2): bloco no centro indo para a esquerda; cursor em t = T/4; x = 0, v no vale, a = 0; só a seta v (x e a nulos, sem seta) |
| 14 | B4-2 | depois da moldura B4-2.6 |
| 15 | B4-3 | depois de B4-3.6 |
| 16 | B5-1 | depois da moldura B5-1.6, com os três estados visíveis |
| 17 | B5-2 | depois de B5-2.6, carro parado no equilíbrio novo |
| 18 | S1 | depois de S.3 |
| 19 | S2 | prévia (2º tempo), pino a 35° |

### 4.3 Pontos de atenção por âncora
- **H1:**
  - Os três blocos são o **mesmo** MHS com amplitudes 0,5 / 1,0 / 1,5 u e T = 2,0 s de vídeo.
  - Os três cruzam x = 0 no mesmo quadro. Prove nas 3 passagens no `mhs_v1.txt`.
  - A câmera lenta (0,25×) é só a mudança da taxa do tempo do MHS. Não use zoom.
  - O "pisca" da linha central é uma troca de opacidade de 1 quadro para 2 quadros, **sem brilho**.
- **H2 (trailer do curso inteiro, ~1:35, 13 gatilhos):** três atos, doze vinhetas, uma por gatilho (proposta v1.2 §5 e §11). O último gatilho (`Isso é Física Dois.`) dispara o cartão.
  - Cortes secos. Cada vinheta desenha com `Create` ou com a caneta e anima o fenômeno de forma simples.
  - **Ato 1 · Oscilações e ondas (alvos 02_01–02_06):**
      - Lissajous: um ponto deixando o rastro;
      - taça: a elipse da borda alternando entre os dois eixos;
      - pêndulos: a amplitude passando de um para o outro;
      - corda: o pulso andando e só a conta âmbar subindo e descendo;
      - violão: 1º, 2º e 3º harmônicos um depois do outro;
      - Mach: círculos nascendo com o ponto andando mais rápido que eles; o V é a envoltória e fica tangente aos círculos (mesma geometria do alvo 02_06: vértice do cone no nariz do avião; nenhum círculo abaixo de y = −3,5).
  - **Ato 2 · Fluidos e Ato 3 · Calor e termodinâmica (alvos 02_07–02_12):**
    - 2.7 navio: casco em corte, setinhas de pressão crescendo com a profundidade, a seta grande do empuxo nasce por último;
    - 2.8 filete: o filete afina ao cair; as marquinhas de mesmo intervalo de tempo se espaçam; as duas fatias mostram a seção menor embaixo;
    - 2.9 temperatura: duas caixas de moléculas (bolinhas brancas lisas com setinha de velocidade), borda azul (frio) e laranja (quente), as da direita mais rápidas;
    - 2.10–2.11 bomba: o pistão desce, as moléculas aceleram, a curva da compressão é traçada no P × V (eixos sem números);
    - 2.12 motor: ciclo **esquemático** (formato de Carnot exagerado para leitura) percorrido por um ponto âmbar; ao lado, setas QUENTE (larga) → motor → TRABALHO (fina) e FRIO;
    - 2.13 metal × madeira: dois dedos em contorno sobre aço e madeira, `MESMA TEMPERATURA`; as setas de calor saindo do dedo são bem maiores no aço.
  - Nenhuma fórmula, brilho ou sombra. As moléculas da 2.9 e da 2.10 são conteúdo (bolinhas lisas), não efeito de partícula.
- **A1:** usar o logo do repositório (`assets/branding/overlays/parallax_lab_logo_horizontal.png`, recortado no conteúdo). Os selos entram um por gatilho.
- **R1:**
  - O cartão `ENSINO MÉDIO` é um `VGroup` reutilizável (`cartao_em(...)` em `k73.py`).
  - Ele volta no B1-2.2, B2-2.4 e B3-1.4 pequeno em (4,3 … 7,1; topo 3,45), sem cobrir a coluna (a coluna começa em y = 2,5 + meia altura).
  - O ✓ é turquesa e entra com a caneta.
  - No B1-2 o cartão chega com `F = k x` e o sinal de menos entra por `TransformByGlyphMap`.
- **B1-2:**
  - O F voa da seta para a linha B1-2.1.
  - A seta F tem comprimento = |x| (1 u para 1 u, 1,5 u para 1,5 u) e aponta sempre para o equilíbrio.
  - O dinamômetro é uma caixinha com gancho e `6,0 N`, sem ponteiro animado.
- **B1-3:** o ponto do gráfico a × x anda **na reta** (é a definição); a reta não se mexe. O m atravessa a igualdade por glyph map.
- **B1-4:** só a coluna (proposta §5); a chave branca sob o `a` da B1-3.3 continua da âncora anterior.
- **B2-1:**
  - Os quatro painéis da roda ficam em cruz em torno de (−3,6; −0,2): cos em cima, −sen à direita, −cos embaixo, sen à esquerda.
  - As setas curvas `d/dt` vão no sentido **horário**.
  - Texto central: `DUAS DERIVADAS` / `= MEIA VOLTA`.
  - Nas legendas é **sen**, nunca sin (em toda a tela do vídeo).
- **B2-2:**
  - Fantasma de φ = 0 tracejado (alpha 0,5).
  - A seta âmbar φ vai do pico fantasma ao pico real.
  - A chave A fica à esquerda do eixo vertical, com a linha pontilhada do pico.
  - O ponto na curva e o bloco ficam no mesmo instante.
- **B2-3:** as duas bancadas pequenas (bloco 0,75 u) com os mini-gráficos. O caso 2 começa no zero **subindo** (φ = −π/2 ⇒ +sen).
- **B3-1:** chave violeta de pico a pico = **4 quadradinhos** exatos, com pontos brancos nos dois picos.
- **B3-2:** as três curvas com os zeros comuns marcados por pontos brancos a cada 2 quadradinhos.
- **B3-3** (sem alvo): duas bancadas, pisos em y = 2,0 e 0,0. Bloco `4m` de 1,4 × 1,4 u com borda 1,5× mais grossa; mola `4k` com traço 1,6× mais grosso. A razão de tempos (1 : 2) é exata.
- **B4-1:** o cursor branco e o bloco ficam sincronizados. As setas x, v e a crescem e encolhem com o valor; somem quando ele é 0.
- **B4-2:** a legenda `x v a` fica no topo do gráfico. As chaves `T/4 = π/2` (de pico de v a pico de x) e `T/2 = π` (de pico de x a pico de a) cobrem 1 e 2 quadradinhos exatos.
- **B4-3:** a amplitude real (2 cm) aparece ampliada para 1 u, com a etiqueta `0,020 m (AMPLIADO)`. A seta g (1,6 u) e a seta a_max (1,3 u) mantêm a razão 0,82 ≈ 8,0/9,8.
- **B5-1:**
  - A chave ΔL vai da ponta relaxada (tracejado cinza) ao topo do bloco em equilíbrio.
  - `kΔL` para cima (deslocada 0,3 u da mola) e `mg` para baixo, com o mesmo comprimento.
  - A chave `y` laranja à direita do 3º estado.
- **B5-2:**
  - Copie o desenho do alvo 17: sedã de perfil com contorno suavizado (arcos sobre as rodas, capô e porta-malas inclinados), carroceria `BLOCO` com borda rosa, duas janelas escuras, linha da porta, maçanetas, farol branco e lanterna rosa; quatro cabeças GEO nas janelas.
  - Rodas de raio 0,5 u com centro em y = 0,1, apoiadas na estrada (y = −0,4), aro e raios finos; uma mola por eixo, do cubo até a carroceria.
  - Fantasma tracejado rosa da carroceria 0,3 u acima (posição antes das pessoas); chave `3,0 cm` + `(AMPLIADO)` à direita.
  - Desce 0,3 u.
  - Na lombada balança 4 vezes com T = 0,78 s de vídeo e para por corte.
- **S2:**
  - CTA padrão com `self.clear()`, sozinho.
  - Depois a prévia: a roda (raio 1,2 u) gira em ritmo **constante** (ω de vídeo = 2π/2,0 s); a sombra do pino no trilho e o bloco da bancada embaixo ficam em fase perfeita (mesmo x a cada quadro).
  - A resposta não é dita.

## 5. Contas (o que a tela escreve, linha a linha)

Uma linha por gatilho, na ordem. O número entre parênteses é o centro y da linha na coluna (x = 0,6, alinhada à esquerda, até x ≤ 7,6). `[mecânica]` = a voz diz ação e resultado; `[ensina]` = a voz explica. Linha que passar de 7,6 u quebra em duas sublinhas com o mesmo gatilho (candidatas: B2-3.6 e B4-2.1). Pontuação depois de fórmula mora dentro do MathTex. ⇒, ×, ✔ e algarismos nunca vão em `Text`.

**H1 · três blocos, um compasso (gancho frio)**
- H.1 `MESMA MASSA, MESMA MOLA` (branco) [ensina]
- H.2 `PUXÕES: 1, 2 E 3` (laranja) [ensina]
- H.3 `QUEM CHEGA PRIMEIRO?` (branco) [ensina]

**H2 · trailer: o que é Oscilações e Ondas**


**R1 · como você viu no ensino médio (ponte, passo 1)**
- R.1 `F = k x` [ensina]
- R.2 `x = A cos(ωt + φ)` [ensina]
- R.3 `T = 2π √(m/k)` [ensina]
- R.4 `DE ONDE ISSO VEM?` (selo ENSINO SUPERIOR) [ensina]

**B1-1 · a bancada**
- B1-1.1 `x: POSIÇÃO A PARTIR DO EQUILÍBRIO` (2,5) [ensina]
- B1-1.2 `x > 0: À DIREITA; x < 0: À ESQUERDA` (1,75) [ensina]
- B1-1.3 `SEM ATRITO; MOLA IDEAL (SEM MASSA)` (1,0) [ensina]

**B1-2 · a lei de Hooke**
- B1-2.1 `F = −k x` (F voa da seta) (2,5) [ensina]
- B1-2.2 `x > 0 ⇒ F < 0;  x < 0 ⇒ F > 0` (1,75) [ensina]
- B1-2.3 `k = |F| / |x|` (1,0) [mecânica]
- B1-2.4 `k = 6,0 N / 0,030 m` (0,25) [mecânica]
- B1-2.5 `k = 200 N/m` (−0,5) [mecânica]
- B1-2.6 `k: NEWTONS POR METRO DE DEFORMAÇÃO` (−1,25) [ensina]

**B1-3 · Newton e a definição de MHS**
- B1-3.1 `ΣF = m a` (2,5) [ensina]
- B1-3.2 `−k x = m a` (F voa da linha B1-2.1) (1,75) [mecânica]
- B1-3.3 `a = −(k/m) x` (glyph map: m atravessa a igualdade) (1,0) [mecânica]
- B1-3.4 moldura: `MHS: a = −(CONSTANTE) · x` (0,0) [ensina]

**B1-4 · a equação diferencial**
- B1-4.1 `a = d²x/dt²` (2,5) [ensina]
- B1-4.2 `d²x/dt² = −(k/m) x` (1,75) [mecânica]
- B1-4.3 `k/m > 0 ⇒ ω² = k/m` (1,0) [ensina]
- B1-4.4 `[k/m] = (N/m)/kg` (0,25) [mecânica]
- B1-4.5 `= (kg·m/s²)/(m·kg) = 1/s²` (−0,5) [mecânica]
- B1-4.6 moldura: `d²x/dt² = −ω² x` (−1,5) [ensina]

**B2-1 · quem, derivado duas vezes, volta com sinal trocado?**
- B2-1.1 `QUEM, DERIVADO DUAS VEZES, VOLTA COM −ω²?` (2,5) [ensina]
- B2-1.2 `x = cos(ωt)` (1,75) [ensina]
- B2-1.3 `dx/dt = −ω sen(ωt)` (1,0) [mecânica]
- B2-1.4 `d²x/dt² = −ω · ω cos(ωt)` (0,25) [mecânica]
- B2-1.5 `= −ω² cos(ωt) = −ω² x ✔` (−0,5) [mecânica]
- B2-1.6 `x = sen(ωt): d²x/dt² = −ω² sen(ωt) ✔` (−1,25) [ensina]

**B2-2 · a solução geral**
- B2-2.1 `x(t) = A cos(ωt + φ)` (2,5) [ensina]
- B2-2.2 `dx/dt = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B2-2.3 `d²x/dt² = −A ω² cos(ωt + φ)` (1,0) [mecânica]
- B2-2.4 `= −ω² · A cos(ωt + φ) = −ω² x ✔` (0,25) [mecânica]
- B2-2.5 `A: AMPLITUDE (m)` (−0,5) [ensina]
- B2-2.6 `ω = √(k/m): FREQUÊNCIA ANGULAR (rad/s)` (−1,25) [ensina]
- B2-2.7 `φ: CONSTANTE DE FASE (rad)` (−2,0) [ensina]

**B2-3 · por que duas constantes**
- B2-3.1 `SOLTO DO REPOUSO EM x = A:` (2,5) [ensina]
- B2-3.2 `x(0) = A cos φ = A ⇒ cos φ = 1 ⇒ φ = 0` (1,75) [mecânica]
- B2-3.3 `v(0) = −A ω sen 0 = 0 ✔  ⇒  x = A cos(ωt)` (1,0) [mecânica]
- B2-3.4 `PETELECO NO CENTRO, v₀ > 0:` (0,25) [ensina]
- B2-3.5 `x(0) = A cos φ = 0 ⇒ φ = ±π/2` (−0,5) [mecânica]
- B2-3.6 `v(0) = −A ω sen φ = v₀ > 0 ⇒ sen φ < 0 ⇒ φ = −π/2` (−1,25) [mecânica]
- B2-3.7 `A ω = v₀ ⇒ A = v₀/ω` (−2,0) [mecânica]
- B2-3.8 `x = (v₀/ω) cos(ωt − π/2) = (v₀/ω) sen(ωt)` (−2,75) [ensina]

**B3-1 · período e frequência**
- B3-1.1 `O cos SE REPETE A CADA 2π` (2,5) [ensina]
- B3-1.2 `ω(t + T) + φ = ωt + φ + 2π` (1,75) [mecânica]
- B3-1.3 `ωT = 2π ⇒ T = 2π/ω` (1,0) [mecânica]
- B3-1.4 `T = 2π √(m/k)` (glyph map: 1/√(k/m) vira √(m/k)) (0,25) [mecânica]
- B3-1.5 `f = 1/T = ω/2π   [f] = 1/s = Hz` (−0,5) [ensina]
- B3-1.6 `ω = 2π f` (−1,25) [ensina]

**B3-2 · cadê a amplitude? (paga o hook)**
- B3-2.1 `T = 2π √(m/k): CADÊ O A?` (o T voa de B3-1.4) (2,5) [ensina]
- B3-2.2 `PUXÃO ×2 ⇒ F ×2 ⇒ a ×2` (1,75) [ensina]
- B3-2.3 `CAMINHO ×2 COM ACELERAÇÃO ×2 ⇒ MESMO TEMPO` (1,0) [ensina]
- B3-2.4 `d²(2x)/dt² = 2(−ω² x) = −ω² (2x) ✔` (0,25) [mecânica]
- B3-2.5 moldura: `ISOCRONISMO: T NÃO DEPENDE DE A` (−0,75) [ensina]
- B3-2.6 `m = 1,0 kg, k = 10 N/m ⇒ T = 2π √(1,0/10) ≈ 1,99 s` (−2,0) [mecânica]

**B3-3 · massa e mola**
- B3-3.1 `k = 200 N/m,  m = 0,50 kg` (2,5) [ensina]
- B3-3.2 `ω = √(200 / 0,50) = √400 = 20 rad/s` (1,75) [mecânica]
- B3-3.3 `f = 20 / 2π ≈ 3,18 Hz` (1,0) [mecânica]
- B3-3.4 `T = 1/f ≈ 0,314 s` (0,25) [mecânica]
- B3-3.5 `m ×4 ⇒ T ×2;   k ×4 ⇒ T ÷2` (−0,5) [ensina]

**B4-1 · x, v e a no mesmo gráfico**
- B4-1.1 `x(t) = A cos(ωt + φ)` (2,5) [ensina]
- B4-1.2 `v(t) = −A ω sen(ωt + φ)` (1,75) [mecânica]
- B4-1.3 `a(t) = −A ω² cos(ωt + φ) = −ω² x(t)` (1,0) [mecânica]
- B4-1.4 `NA PONTA (x = ±A): v = 0,  |a| = A ω²` (0,25) [ensina]
- B4-1.5 `NO CENTRO (x = 0): |v| = A ω,  a = 0` (−0,5) [ensina]

**B4-2 · quem vem antes de quem**
- B4-2.1 `cos(θ + π/2) = cos θ cos(π/2) − sen θ sen(π/2)` (2,5) [mecânica]
- B4-2.2 `= cos θ · 0 − sen θ · 1 = −sen θ` (1,75) [mecânica]
- B4-2.3 `v(t) = A ω cos(ωt + φ + π/2)` (1,0) [mecânica]
- B4-2.4 `−cos θ = cos(θ + π)` (0,25) [mecânica]
- B4-2.5 `a(t) = A ω² cos(ωt + φ + π)` (−0,5) [mecânica]
- B4-2.6 moldura: `v ADIANTADA DE π/2 (T/4); a EM OPOSIÇÃO A x (π)` (−1,5) [ensina]

**B4-3 · números**
- B4-3.1 `A = 0,020 m,  ω = 20 rad/s` (2,5) [ensina]
- B4-3.2 `v_max = A ω = 0,020 · 20 = 0,40 m/s` (1,75) [mecânica]
- B4-3.3 `a_max = A ω² = 0,020 · 400 = 8,0 m/s²` (1,0) [mecânica]
- B4-3.4 `8,0 / 9,8 ≈ 0,82 g` (0,25) [ensina]
- B4-3.5 `F_max = k A = 200 · 0,020 = 4,0 N` (−0,5) [mecânica]
- B4-3.6 `= m a_max = 0,50 · 8,0 = 4,0 N ✔` (−1,25) [mecânica]

**B5-1 · e se a mola estiver pendurada?**
- B5-1.1 `EQUILÍBRIO: k ΔL = m g ⇒ ΔL = m g / k` (2,5) [ensina]
- B5-1.2 `y PARA BAIXO, A PARTIR DO EQUILÍBRIO` (1,75) [ensina]
- B5-1.3 `ΣF = m g − k (ΔL + y)` (1,0) [mecânica]
- B5-1.4 `= m g − k ΔL − k y` (0,25) [mecânica]
- B5-1.5 `= −k y   (m g − k ΔL = 0)` (glyph map: m g e −k ΔL se anulam) (−0,5) [mecânica]
- B5-1.6 moldura: `MESMO ω = √(k/m): A GRAVIDADE SÓ MUDA O CENTRO` (−1,5) [ensina]

**B5-2 · a suspensão do carro**
- B5-2.1 `+300 kg ⇒ O CARRO DESCE 3,0 cm` (2,5) [ensina]
- B5-2.2 `k = m g / ΔL = 300 · 9,8 / 0,030` (1,75) [mecânica]
- B5-2.3 `= 2940 / 0,030 = 98 000 N/m` (1,0) [mecânica]
- B5-2.4 `MASSA SOBRE AS MOLAS: 1200 + 300 = 1500 kg` (0,25) [mecânica]
- B5-2.5 `ω = √(98 000 / 1500) = √65,3 ≈ 8,08 rad/s` (−0,5) [mecânica]
- B5-2.6 `f = 8,08 / 2π ≈ 1,29 Hz;  T ≈ 0,78 s` (−1,25) [mecânica]

**S1 · síntese**
- S.1 `FORÇA QUE PUXA DE VOLTA: a = −ω² x` (1,5)
- S.2 `RESPOSTA: x = A cos(ωt + φ),  ω = √(k/m)` (0,25)
- S.3 `RITMO: T = 2π √(m/k), SEM A AMPLITUDE` (−1,0)

H2, A1 e S2 não têm coluna: os negritos disparam as vinhetas, os selos, o CTA e o cartão (proposta §5).

## 6. QA (rode `qa73.py`, `qa_emendas73.py`, `qa_montagem.py`) e critérios de aceite

| # | Portão | Critério |
|---|---|---|
| 1 | Fundo | `background_image` = PNG da Física II; nenhum fundo violeta ou espacial; retícula em x = 960 ± 120n px (1080p) com erro ≤ 1 px nos stills; nada abaixo de y = −3,6 u |
| 2 | Gatilhos | 115 gatilhos ↔ linhas/eventos na ordem; `gatilhos_v1.txt` com tempo estimado (3 p/s) de cada um; intervalo entre gatilhos coerente com 5–40 palavras |
| 3 | Caneta | toda linha nasce glifo a glifo, da esquerda para a direita, no seu gatilho; `FLASH POR QUADRO` = 0 eventos; nada de `FadeIn` de linha pronta |
| 4 | Conta inteira | cada degrau do §5 aparece separado, na ordem, com o tempo no `pena_ordem_v1.txt` (em especial B1-2.3→2.4→2.5, B1-4.4/4.5, B2-1.3/1.4 com o ω da regra da cadeia antes de virar ω², B4-2.1→2.2 com cos(π/2) = 0 e sen(π/2) = 1 substituídos, B5-2.2→2.3 com o 2940) |
| 5 | Glyph maps | B1-2 (o − entra no `F = k x` do cartão), B1-3.2→3.3 (m atravessa), B3-1.3→3.4 (1/√(k/m) → √(m/k)), B5-1.4→1.5 (mg e −kΔL somem juntos) |
| 6 | Ponte | cartão R1 com selo GEO; ✓ turquesa exatamente em B1-2.2, B2-2.4, B3-1.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em B2-3 (início), B3-2 (gatilho 3-2.4), B4-2 (início); nenhum livro na tela |
| 7 | MHS (`mhs_v1.txt`) | posição do bloco = A cos(ωt + φ) amostrada a cada quadro, erro ≤ 1 px; H1: os três cruzam x = 0 no mesmo quadro nas 3 passagens; B3-3: 4m faz 1 ciclo enquanto m faz 2, e 4k o inverso; S2: sombra e bloco com o mesmo x a cada quadro (≤ 1 px) |
| 8 | Sincronia (`sincronia_v1.txt`) | bloco × ponto/cursor no gráfico (B2-2, B3-1, B4-1) no mesmo instante; setas x, v, a proporcionais ao valor (v = 0 sem seta na ponta, a = 0 sem seta no centro); B1-2 setas F na razão 1 : 1,5 |
| 9 | Grade (`grade_v1.txt`) | origem dos eixos num cruzamento da retícula; 1 quadradinho = T/4; T = 4 quadradinhos; v adiantada 1 quadradinho; x e a separados por 2 |
| 10 | Cores | k azul-gelo #9CC7FF nunca no azul de F #5AA2FF; ω, T, f, v₀ violeta; φ âmbar; g verde; laranjas do isocronismo só no B3-2; "sen" em toda a tela |
| 11 | Tamanhos (`tamanhos_v1.txt`) | altura do MathTex da coluna igual em todo o vídeo (± 2 %); nenhuma linha além de x = 7,6 u; sobreposição seta × rótulo ≥ 12 px |
| 12 | Alvos | 20 comparações still × alvo; desvio de posição ≤ 0,1 u (12 px) nos elementos principais; diferenças de fonte/traço não contam |
| 13 | Trailer | doze vinhetas em tela cheia (três atos), cortes secos, cada pergunta no seu gatilho, sem fórmula, sem efeito; cartão final com as quatro áreas legível no celular (altura de `FÍSICA II` ≥ 64 px a 1080p) |
| 14 | Emendas | entre lotes ≤ 1 px (`emendas_deslocamento_v1.txt`); ordem montada PH, PA, PB1–PB5, PS; duração total registrada no `montagem_v1.txt` |
| 15 | P0 | diff só nas linhas autorizadas (§3); asset no lugar; medição da retícula do PNG |

## 7. Relatório obrigatório (no fim, uma vez)
Siga o `AGENTS.md`, "Escopo e parada":
- arquivos alterados (unidade + P0);
- verificações e renders com os resultados de cada portão do §6;
- caminho do preview, da prancha de alvos e dos relatórios;
- tempo de render por lote;
- limitações reais e o que ficou pendente.

Sem 3D: escreva "Three.js: nenhuma cena neste vídeo". Inclua a saída do `git status --short` do início e do fim.

## 8. O que não fazer
- Voz, SRT, 1080p, master, entrega, commit, branch, push.
- Fundo violeta, `papel(ax)` do Cálculo, retícula própria por cima da do fundo, fundo animado.
- 3D, `ThreeDScene`, Blender, `Solido3D`.
- Efeitos não escritos: brilho, pulso, partícula, sombra, reflexo, câmera passeando, zoom no H1.
- `Text` com matemática; `FadeIn` de linha pronta; preview do destino dentro de `Succession`/`AnimationGroup`.
- "sin" na tela (é **sen**).
- Livro citado na tela.
- Alterar outros vídeos, `template/`, ou docs fora do §3.

## 9. Condição de parada
Pare quando:
- o preview silencioso inteiro estiver montado;
- os 15 portões do §6 tiverem resultado (passou, ou falhou com o motivo);
- as 20 comparações com os alvos estiverem na prancha;
- o P0 estiver aplicado com o diff.

Entregue o relatório do §7. Não comece voz nem 1080p: isso vem no HANDOFF FINAL, depois que o Kaio aprovar o preview.
