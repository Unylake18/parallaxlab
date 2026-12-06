# HANDOFF v2 · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia · PREVIEW (correções)

> Para o **Claude Code**, no repositório. A unidade `videos_longos/yt_0080_fator_qualidade_largura_energia/` já existe com o preview v1 (kit `k80.py`, `cena.py`, lotes PH, PA, PB1…PB4, PS). **Este handoff corrige a v1; não recomece.** Leia também o `HANDOFF v1` (no zip, em `referencia/`) só para consultar o que não mudou: matemática, gatilhos, âncoras, regras de movimento (§0.2), kit e QA.
> **Fase aberta: preview silencioso 960×540 / 15 fps** → `renders/v2/yt_0080_preview_v2_540p15.mp4`. Nada de voz, SRT, 1080p, master, entrega, commit, branch ou push. Stills nativos 1920×1080 só para o QA. Narração continua a v1.2 (só marca gatilhos).
> **Por que v2:** o Kaio viu a v1 e pediu: melhorar muito as representações do 3D, tudo alinhado na grade, sem poluir, legível, sem sobreposição, e caça de melhorias quadro a quadro. Medi a v1: 11 de 13 portões; **18,1 % de tela parada** (12 trechos ≥ 6 s); borda violada em mais quadros do que o QA acusou. Parte dos problemas do 3D vem do **meu** desenho da v1 (teto cortado, curva de meia potência fora da superfície); o §3 o substitui.

---

## 0. Como trabalhar

### 0.0 Estado inicial
1. `git status --short`; guarde a saída. Preserve tudo. Só altere a unidade yt_0080.
2. Descompacte o zip numa pasta temporária fora do repositório (sem executar nada); copie para `referencia/v2/` só o que faltar.
3. **Rotina por lote:** corrija, renderize só o lote afetado, confira stills 1920×1080 **em resolução cheia** ao lado do alvo/descrição, rode os QAs do §6. Lote a lote, nesta ordem: **P3D → PB4 (B4-2, B4-3, B4-4) → PB1 → PB2 → PB3 → PH → PA → PS → montagem**. Re-renderize o lote seguinte se um `fim_*()` mudar.

### 0.1 Fontes de verdade
| Assunto | Fonte |
|---|---|
| Matemática e números | proposta v1.2 §(c) (69/69 no `verifica_22t3.py`); **não muda** |
| O que se fala e quando | narração v1.2 / proposta §(b); **não muda** |
| Aparência dos quadros que não estão neste handoff | alvos v1 (`quadros_alvo_v1/`) |
| **Cordilheira (B4-2)** | **alvos v2** (`quadros_alvo_v2/`, 3 jpg + `qa22t3_3d_v2.py`) e o §3 |
| Correções por quadro | §2 e §4 |

### 0.2 Liberdade de acabamento (pedido permanente do Kaio: faça algo top e bonito)
Os alvos (v1 e v2) são matplotlib: fixam **o quê, onde e de que cor**, não o acabamento. Você **tem liberdade, e o pedido é usá-la**, para deixar tudo melhor que os alvos:
- **Desenho:** bancada (motor, biela, mola, bloco, pistão, cilindro, líquido), ícones do R1, reservatório do B3-1, fichas do B4-4, diapasão, medidores. Mais capricho: proporções, espessuras, cantos, detalhes de construção, profundidade sutil **por tom** (não sombra).
- **Gráficos e 3D:** espessura e suavidade das curvas, preenchimentos, eixos, marcas, material dos perfis, transição da câmera.
- **Animação:** easing, ritmo de cursores, entrada e saída de palcos, o escorrer do reservatório, a troca de pergunta do H1.
- **Diagramação fina:** até ~0,3 u em rótulos e legendas para respirar, **desde que nada se sobreponha** e tudo continue na retícula.
Continua **travado**: física e números; origens, pisos e centros em cruzamentos inteiros; coluna em x = +0,6; paleta das grandezas (AR #C9D6E3, ÁGUA ciano, ω₋/ω₊/Δω violeta, b laranja-vermelho, m rosa, k azul, ⟨P⟩ ciano, A âmbar); ordem e momento dos gatilhos; conta inteira na caneta; e a proibição de efeito novo (brilho, partícula, sombra projetada, reflexo, pulso, câmera passeando). Registre no relatório o que melhorou além do pedido.

### 0.3 Regras globais novas na v2 (valem para todos os lotes)
1. **Borda:** nada fora de x ±7,65 e y −3,6…4,0 u, **medido pela caixa de tinta real em pixels** (não pela caixa lógica do Mobject). O QA da v1 deixou passar o disco do motor (começa em x ≈ −7,9 no B1-5, B3-1, B3-2, S1) e o texto "TOCA MILHARES DE VOLTAS" que vaza do cartão. Troque a auditoria por varredura de tinta no still 1080p: nenhum pixel de conteúdo (diferente do fundo) fora da área, exceto cabeçalho e marca.
2. **Texto dentro de fórmula:** nunca `Text` solto no meio de MathTex (fonte e altura diferentes). Use `\text{}` em MathTex na mesma linha ou um rótulo próprio **na altura da linha**, mesmo tamanho (ver B2-2).
3. **Rótulo preso ao que nomeia:** cada número/rótulo fica a ≤ 0,3 u do elemento nomeado (pontilhado, ponto, curva); nenhum rótulo sobre curva ou linha (≥ 0,15 u de folga). Conferir por pixel.
4. **Sem elemento órfão:** todo ponto, linha, ícone ou número na tela tem origem na fala ou na conta. Sem origem: sai (lista no §2).
5. **Tela nunca parada (portão 7 mais duro):** zero trechos ≥ 4 s (a v1 admitia 6 s) e ≤ 5 % de quadros parados. O que persiste fica parado, mas **algo sempre se move com sentido físico** (§5).

---

## 1. O que entregar
`renders/v2/yt_0080_preview_v2_540p15.mp4` (≈ 19–20 min), mp4 por lote, `threejs/` e `renders/v2/cordilheira/` regerados, QA em `renders/v2/qa/` (os de `v1` com sufixo `_v2` + `tela_parada_v2.txt` com o mapa de movimento por trecho), `comparacao/NN_*.jpg` e `prancha_alvos.jpg` (alvos v2 para 21–23, v1 para o resto), `emendas_v2.jpg`, e a `ficha.md` com a seção Estado atualizada (uma linha por lote).

---

## 2. Correções por quadro (cada item: onde, o quê, aceite)

### H1 (alvos 01–03) · A1/R1 (04–05)
- **H1, t = 0–9 s (parado 1,7→8,9 s):** as bancadas ficam em repouso quando a pergunta entra, então o movimento do trecho vem de: a pergunta escrita em caneta (letra a letra, ≥ 4 s), os rótulos ÁGUA e AR entrando um a um e a régua de 10 cm se desenhando ao lado de cada bloco. Aceite: nenhum trecho ≥ 4 s sem diferença entre quadros.
- **Disco do motor fora da borda** (x ≈ −7,9): desloque a bancada do H1 e do B3 para a direita ou reduza o disco; ver §0.3.1.
- **A1:** remova o ponto e a linha brancos sem origem; troque o ícone "chama" (parece sino) por uma chama de verdade (gota de contorno com língua, laranja) ou por "calor" com três ondas sobre o bloco; remova o rótulo "RETOMADA".
### B1 (alvos 06–11)
- **B1-2:** remova o `⟨cos² ωt⟩ = ½` solto no canto superior direito. Ele só aparece se for escrito **na conta**, na linha em que a fala fala de "média igual a meio" (gatilho 22), na caneta, na coluna.
- **B1-5 (alvo 10):** alinhe o início dos dois gráficos ao mesmo x (−7) e ao mesmo t = 0 do cursor; "E" do medidor na mesma altura do título do medidor de baixo. Resto aprovado.
- **B1-6 (alvo 11):** o ponto branco no eixo, sem bancada, não tem origem. Duas saídas, escolha uma: (a) mini-bancada pequena (0,5×) no canto inferior direito cujo ω é o do cursor, que anda a curva de ⟨P⟩; (b) sem ponto, a curva é traçada por um cursor **que é a ponta do traço** (ponta destacada com círculo branco de 0,08 u). Prefira (b). Aceite: a curva nasce do eixo à esquerda com a fala (curva tracejada **nunca** pronta no quadro 1).
- **Parada 406→430 s (B1-6, 21 s):** é a conta (4 linhas) lida com o gráfico vazio. O gráfico não pode ficar vazio: depois da primeira linha da conta, o traço da curva ⟨P⟩ já corre da esquerda ao pico enquanto a conta continua; cada linha nova da conta (A², ⟨P⟩, ⟨P⟩ em b/ω) vem com o traço crescendo **em câmera lenta com o ponto marcador no ω que a linha destaca** (ω₀ marcado só na linha do boxe `ω = ω₀`). Aceite: entre 406 e 430 s nenhum trecho ≥ 4 s com diferença < 30 px.
### B2 (alvos 12–14)
- **B2-1 (12):** a chave de Δω embaixo de ω₀ sai. **Seta dupla `<->` branca na altura de Pmáx/2 (y = 0,10 W na escala do gráfico), de ω₋ a ω₊, com `Δω` violeta acima do centro** (≥ 0,15 u da curva). ω₋ e ω₊ ≥ 20 px, nas posições dos pontos, abaixo do eixo, não sobre a curva. O ponto branco do cursor sai (mesma regra do B1-6). A seta dupla nasce do centro para fora quando a conta chega a Δω.
- **B2-2 (13):**
  - **"CADA UMA NA PRÓPRIA ALTURA"** não pode passar de x = +0,3: quebre em duas linhas, rótulo curto "ÁGUA E AR: PRÓPRIA ALTURA" acima da curva (y = +2,4 u), x −6…−2.
  - **5,94 e 6,74** ficam colados aos pontilhados da ÁGUA (≤ 0,3 u) e em **ciano**; os do AR (6,225 e 6,425) entram em **cinza AR**, 18 px, com `ω₋`/`ω₊` pequenos junto (como no B2-1). Os rótulos de ar e água não se tocam.
  - **"NO PICO" e "NA MEIA POTÊNCIA:"** são `Text` dentro de fórmula. Refaça as duas linhas inteiras em MathTex: `v_\text{máx} = \omega A \;\Rightarrow\; \text{na meia potência:}` e `v_\text{máx} = (v_{\text{máx, no pico}})/\sqrt2 \approx 71\,\%`.
  - O `≈` junto do ponto do cursor na origem (x ≈ −7) é lixo de zoom: o ícone `≈` fica **acima do eixo**, em x = −7,3 (fora da curva), ou sai.
- **B2-3 (14):** as curvas de energia têm **degraus** (ondulação em 2ω da energia mecânica instantânea). Para a figura, trace E(t) como a **envoltória** `E₀ e^{−(b/m)t}` em traço grosso e a oscilação real em traço fino (cursor t, bancada se estiver); os degraus são físicos mas poluem. Marque τ_E com ponto + pontilhado vertical até o eixo; os rótulos `Δω = 0,80` e `Δω = 0,20` do gráfico de baixo ficam **colados ao topo de cada curva**, na cor da curva, e a seta dupla da largura (como no B2-1) aparece em cada uma. Alinhe os dois gráficos (x = −7 para ambos).
### B3 (alvos 15–19)
- **B3-1 (15):** reorganize em coluna única à esquerda, retícula inteira: bancada em cima (y = +1,0, equilíbrio x = −5, disco dentro da borda), abaixo o esquema **MOTOR → bloco do medidor → AMORTECEDOR** em y = −1,5, com setas 0,6 u de comprimento, sem "VOLTA 42" solto. "VOLTA 42" vira rótulo da seta do ciclo: `1 volta = 2π/ω₀` + contador "volta N" no próprio medidor (gatilho do roteiro), na cor do tempo. O texto "GUARDADA 0,25 J / 0,20 J POR VOLTA ENTRA E SAI" passa a **uma linha** sobre o medidor e a segunda ao lado do medidor (x +1,5). O cilindro da bancada fica a ≥ 0,3 u da coluna (x = +0,6).
- **B3-2 (16):** mesma borda do disco. A mola da água e a do ar **têm o mesmo comprimento de equilíbrio** (o desenho da v1 tem a mola da água esticada diferente). Mantenha o cancelamento em caneta (aprovado).
- **B3-3 altura (17):** `A(0) = 2 cm` não bate na curva: leve o rótulo para a **esquerda do eixo, acima da curva** (x −6,3, y −2,0) com `│` até o ponto. O cartão `ALTURA / Q` sai do meio do gráfico: vai para o canto superior direito do painel (x −2,5, y +3,0) e só chega ligado por seta ao pico (de ω₀ ao cartão) quando a fala disser "altura". O canto inferior direito livre (vazio) recebe o mini-cartão `ENSINO MÉDIO` como já está.
- **B3-3 tempo (18):** `4 %` e `IDAS E VOLTAS` ficam ≥ 0,3 u dos pontilhados; as duas curvas (água e ar) na mesma **escala em número de idas e voltas** (eixo n, não t) para o ar caber; marcas n = 7,9 e n = 31,6 (o "Q idas e voltas"). Água e ar em cores distintas (ciano e cinza AR); os miniaturas LARGURA/ALTURA ficam.
- **B3-4 (19):** tabela parada 14 s e régua log densa. A **régua log** perde os ticks pequenos (só 0,5, 1, 2, 5, 10, 20, 50, 100 com rótulo em 1, 10, 100); "0,71 SEM PICO" e "½ CRÍTICO" ficam um acima do outro com 0,3 u de folga (não colados). **Movimento:** cada linha da tabela (Q = 100, 31,6, 7,9, 1) é **escrita em caneta, uma por vez, na fala**, e o marcador da régua (um tracinho vertical branco de 0,3 u) **desliza** até o Q da linha corrente. Parada ≥ 4 s proibida: o realce da linha (caixa teal) também anda de uma para outra.
### B4 (alvos 20–25)
- **B4-1 (20):** troque `-0,6` por `−0,6` (sinal de menos U+2212). A legenda `EXATA / LORENTZIANA` ganha **amostra de linha** (traço cheio ciano e tracejado branco, 0,6 u) ao lado de cada palavra. O resto aprovado.
- **B4-2 (21–23) → refazer pelo §3.**
- **B4-3 (24):** (a) a régua de ticks e as duas curvas do rádio: **uma só unidade de escala** (as duas têm o mesmo ω₀ = 1.000 kHz, picos de alturas diferentes, como na proposta); (b) **pontos brancos sem rótulo** saem; ficam só os quatro pontos que marcam as "vizinhas" (900 e 1.100 kHz) sobre cada curva, com o rótulo `6 %` / `50 %` junto; (c) o ícone da bobina, do resistor e do capacitor com a **mesma altura de traço**, no alinhamento y = −2,5. **Parada 988→995 s:** o gráfico some do 991 s (só uma régua). O gráfico do rádio tem de **estar desenhado desde o primeiro gatilho**, na caneta (picos traçados por cursor ω), enquanto a conta `Q = f₀/Δf` vem na coluna; em seguida as vizinhas.
- **B4-4 (25):** três cartões **dentro da borda**: largura 2,4 u, x centros −6,2 / −3,4 / −0,6 (todos ≥ −7,4 e ≤ 0,6 − 0,3), altura 4,0 u (y −3,0…+1,0), pisos na retícula; o rótulo de baixo (`VOLTA DE UMA VEZ`, `OSCILA ALGUMAS VEZES`, `TOCA MILHARES DE VOLTAS`) em duas linhas se precisar, **dentro** do cartão; o desenho do cartão da suspensão em escala maior (o carro com amortecedor legível); o que é "0,1" e "10⁵" na régua pequena vira `Q = 0,1` e `Q = 10⁵`, ≥ 14 px, dentro do cartão. O gráfico de baixo de cada cartão (x(t)) é **traçado por cursor** na fala (volta de uma vez = meia volta; bancada = 3 ciclos; quartzo = muitos ciclos). Aceite: auditoria de tinta zero fora da borda.
### PS (alvos 26–27)
- **S1 (26):** as duas bancadas 0,5× e o gráfico não podem se tocar; bancadas em y = +2,0 e +0,0 e gráfico em y ≤ −1,0, com o disco dentro da borda. O gráfico nasce com a fala (cursor ω); as três linhas finais do boxe entram em caneta uma a uma.
- **S2 (27):** diapasão e gráfico ok. **Parada 1126→1133 s:** a pergunta fica na tela e o diapasão **vibra** (as duas hastes com `D cos 2π·f t` em câmera lenta fixa de 5 Hz de tela, amplitude 0,04 u) e a envoltória do gráfico se desenha. O cartão final de inscrição não é movimento do Manim aqui: se existir no padrão, mantenha.

---

## 3. Lote P3D (refazer): a cordilheira em Three.js, versão limpa
**O que muda e por quê.** A v1 tinha malha densa 81×39 (moiré de frente), pico cortado no teto de 0,25 W (parece defeito), curva roxa de meia potência fora da superfície e o objeto só na metade esquerda. A v2 troca por **perfis sólidos opacos** (cortinas de b) em teto de 0,80 W, e pelo fim do corte.

**Geometria (unidades de mundo = unidades do Manim; origem do mundo → tela (−3,0; −2,9) na vista de frente, em cruzamento inteiro):**
- ⟨P⟩(ω, b) = F₀² b / (2[(k/ω − mω)² + b²]) com D = 2 cm (F₀ = 0,40 N), m = 0,50, k = 20. **Teto = 0,80 W** (o pico de b = 0,10), sem corte.
- `X = (ω/ω₀ − 1)·10` (ω/ω₀ de 0,7 a 1,3 → X de −3 a +3); `Y = ⟨P⟩/0,80·3`; `Z = (2,0 − b)/1,9·5` (**b = 2,0 na frente, b = 0,10 ao fundo**; ordem escolhida para os picos altos e finos aparecerem atrás dos baixos e largos).
- **Não use malha.** Use **6 perfis** em b = 2,0 · 1,2 · 0,8 · **0,40 (água)** · 0,20 · **0,10 (ar)**: cada um é uma **cortina opaca** (face preenchida sob a curva, azul-petróleo #0C3347, **opaca** para ocultar o que está atrás, sem transparência) com a **linha da curva** por cima (ciano #2AA7C9 fino; **água** #35D9FF grossa; **ar** #C9D6E3 grossa). Amostragem de ω não uniforme, mais densa perto de ω₀ (passo ≤ 0,0015 em ω/ω₀ para b = 0,10), para o pico fino não virar serrilhado.
- **Pontos de meia potência** em violeta #9C8CFF (esferas 0,06 u) sobre cada perfil, em ω±(b) = (±b + √(b²+4mk))/2m, na altura ⟨P⟩ = F₀²/(4b) (só onde ω/ω₀ ∈ [0,7; 1,3]); **crista** = linha branca fina em ω = ω₀ ligando os picos. **Nada em y negativo.**
- Eixos DIM #8FA3C4 de (−3, 0, 0): ω/ω₀ até X = 3,4; ⟨P⟩ até Y = 3,4; b implícito na profundidade (rótulo Manim). Rótulos (`ω/ω₀`, `⟨P⟩`, `b`) são Manim presos às pontas por `timeline.json` (erro ≤ 2 px). `0,80 W` é rótulo Manim no pico do ar (não no eixo).
- Sem malha, sombra, brilho, reflexo, névoa. `MeshBasicMaterial`.

**Câmera ortográfica (1 u mundo = 120 px × escala), com origem do objeto sempre em cruzamento inteiro da retícula:**
1. **De frente** (B4-2.p1): azimute 0, **elevação 32°**, escala 1,0; origem (−3,0, 0) → tela (−3,0; −2,9) *(o alvo v2 `21_B4-2_frente_v2.jpg` usa exatamente isso)*.
2. **De lado** (B4-2.p2): azimute 90°, **elevação 0°** (b da esquerda para a direita, ⟨P⟩ para cima, pura lateral, nada de elevação), escala 1,0; origem → tela (−6,0; −2,9). Alvo 22. Mostra a **crista ∝ 1/b** em branco grosso e as linhas ω ≠ ω₀ (0,98 · 0,95 · 0,90 · 0,80 · 0,70) em ciano fino.
3. **De cima** (B4-2.p3): elevação 90°, escala 1,0; origem → (−3,0; −2,9). Sem preenchimento de face: **curvas de nível** em ⟨P⟩ = 0,05 · 0,10 · 0,20 · 0,40 · 0,80 W (tons crescentes de ciano; 0,80 W branca) e as **duas linhas de meia potência** em violeta (V), crista branca fina. Alvo 23.
- Transições: 3 s, suave no começo e **parando seco**; a câmera fica parada em cada vista até o gatilho seguinte.
- **Movimento sem câmera passeando (a parada de 940→946 e 966→973 s):** em cada vista, um **perfil marcador** — uma cópia branca fina de uma curva a uma b que **desliza** da b = 2,0 à b = 0,10 em ~6 s e **volta**, repetindo enquanto o gatilho não vem (de frente: um perfil que passa pela cordilheira; de cima: um traço horizontal que sobe pelo V; de lado: um ponto que anda pela crista, `b` e `⟨P⟩` instantâneos junto em cinza). É o mesmo parâmetro b da fala, não efeito.
- **De cima, as réguas `<->`** em b = 1,5 e b = 0,6, com `Δω = 3,0 rad/s (b = 1,5)` e `Δω = 1,2 rad/s (b = 0,6)` em violeta à direita de cada uma, **sobre as curvas de nível sem encostá-las** (rótulo fora do V, ≥ 0,2 u).
- Render: PNG por quadro com alfa, 1920×1080 (stills) e 960×540 (preview), 15 fps. Grave o custo por quadro. **Alinhamento 3D × Manim ≤ 2 px** (`alinhamento3d_v2.txt`) com os pontos de `timeline.json`: eixo ω, eixo ⟨P⟩, origem, ω± e crista em b = 1,5 e 0,6.

Rótulos de apoio (Manim): `A CORDILHEIRA DA RESSONÂNCIA` já no cabeçalho; subtítulo da vista (`DE FRENTE` / `DE LADO` / `DE CIMA`); na frente, `AR b = 0,10` e `ÁGUA b = 0,40` colados ao perfil (≥ 0,15 u da linha), `b = 2,0 na frente · b = 0,10 ao fundo` em uma linha de 14 px na ponta direita. **Remova** `PICOS CORTADOS NO TETO` e `b PEQUENO: ALTO E FINO` do preview v1 se não couberem sem sobreposição; a fala já diz "alto e fino", então só o segundo pode ficar, colado ao pico do ar.

---

## 4. Movimento: mapa dos 12 trechos parados da v1 e o que se move em cada um
| Trecho (s) | Cena | O que passa a mover |
|---|---|---|
| 1,7→8,9 | H1, pergunta | caneta da pergunta, rótulos, régua de 10 cm (§2 H1) |
| 406→416 e 419→430 | B1-6, conta | traço da curva ⟨P⟩ corre com as linhas (§2 B1-6) |
| 786→792 | B3-3 tempo | duas curvas em n traçadas por cursor; `4 %` aparece no cursor |
| 810→817, 835→846, 850→860, 867→879 | B3-4 | linhas da tabela em caneta uma a uma + marcador da régua + caixa teal que anda |
| 940→946 | B4-2 frente | perfil marcador desliza em b |
| 966→973 | B4-2 cima | traço horizontal sobe pelo V |
| 989→995 | B4-3 | gráfico desenhado por cursor ω e vizinhas |
| 1126→1133 | S2 | diapasão vibra, envoltória se desenha |
Cada movimento acima é **física ou a própria escrita da conta**; nenhum é efeito.

---

## 5. Regras de movimento já valendo (não mudam)
Bancada viva pela EDO (RK4), gráfico nasce com o tempo ou com o cursor ω, emendas sem sobreposição (sai tudo e entra o novo), medidores com a física, caneta glifo a glifo. O que a v1 já cumpriu e **não deve mudar**: B1-5, B1-6 (curva), B4-1 (exceto o sinal de menos e a legenda), a conta com cancelamento do B3-2, as contas do B2-1 (Bhaskara), os valores e fórmulas de todas as coluna.

## 6. QA e critérios de aceite da v2
Rode `qa80.py` (atualize), `qa_emendas80.py`, `qa_montagem.py`, e **adicione**:
1. **Varredura de tinta fora da borda (§0.3.1)** nos stills 1080p de todas as âncoras: zero pixels.
2. **Tela parada:** zero trechos ≥ 4 s; ≤ 5 % dos quadros parados (diferença < 30 px com |Δ| > 6/255). Relatório lista, por trecho, **o que se move**.
3. **Sobreposição por pixel:** nenhum rótulo/texto cruza curva, pontilhado ou outro rótulo (folga ≥ 0,15 u); nenhum `Text` dentro de MathTex.
4. **Alinhamento 3D × Manim ≤ 2 px** (§3) e cordilheira **sem pixel de superfície cortado no teto**.
5. **Retícula:** origens inteiras; `grade_v2.txt` sem violação.
6. **Gatilhos:** 120/120; atraso máximo ≤ 1,0 s (a v1 teve +1,27 s no B1-3).
7. Pranchas de ±0,5 s em cada emenda (6 emendas) e **dois quadros por trecho de movimento do §4**.
8. Comparação lado a lado com alvos (21–23 = v2).

## 7. Relatório obrigatório (uma vez, no fim)
Arquivos alterados; saída do `git status --short`; verificações e resultados (cada portão: passou/falhou, com números); caminhos do preview, dos QAs, da prancha; **o que você melhorou além dos alvos** (§0.2); **o que não fez e por quê**; e, para o 3D, o relatório do `AGENTS.md` (cenas Three.js, o que foi portado, resolução, custo por quadro, alinhamento medido em px e o que faltou). Pare aí.

## 8. O que não fazer
Voz, SRT, 1080p de master, entrega, commit, branch, push. Mexer em `template/`, `assets/`, docs globais. Mexer em outras unidades. Reescrever a matemática ou a fala. Efeito novo (brilho, partícula, sombra projetada, reflexo, pulso, névoa, câmera passeando). Recriar o ambiente. Corrigir "de passagem" o que não está aqui: reporte.

## 9. Condição de parada
Preview v2 renderizado e conferido, QA do §6 rodado, relatório do §7 entregue. Não inicie a fase seguinte (narração refinada, voz, entrega).
