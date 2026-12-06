# yt_0078 · FÍSICA II · EP. 06 · Avaliação do preview v2 (2026-12-02)

**Veredito:** ainda **não** está pronto para a voz. A v2 corrigiu quase tudo o que era *desenho* (retícula, cores dos líquidos, 3D ortográfico, emendas, carro, motor, contas, kerning). Mas o problema número 1 da v1 **não foi resolvido: a tela parada subiu de 68 % para 73 %**. Falta uma v3 com duas frentes: **movimento durante a fala** e **polimento de legibilidade/sobreposição**.

Material avaliado: 8 mp4 por lote (PH, PA, PB1–PB5, PS; soma 20:57,7), 38 stills 1080p e quadros do próprio vídeo em cada lote. Não veio `ancoras.json`, nem pasta `qa/`, nem relatório. Portanto os 16 portões do handoff v2 **não foram provados**; medi por conta própria o que deu.

---

## 1. O que a v2 resolveu (conferido)

| Item | Como conferi |
|---|---|
| Emendas sem sobreposição | quadros a cada 0,6 s em B3-1→B3-2 (66–68 s) e B4-1→B4-2 (74–83 s): sai tudo em ≈ 0,6 s, depois entra |
| Gráficos nascem com o tempo | B1-3, B3-1, B4-1, B4-2: cursor traçando junto com o bloco, nenhuma curva pronta no 1º quadro |
| Corrida do B4-3 corre | 144,5 → 156,5 s (12 s em 1×), placar acende na chegada (óleo, mel, água) |
| H1 em câmera lenta | posição do bloco da água medida quadro a quadro: ajuste com RMS 1,4 px, escala **0,224×** (9,4 s de tela para 2,1 s físicos; pedi 0,25×, serve), congela aos 2,1 s |
| Física dos blocos | água 3,3 cm, mel 1,9 cm, óleo ≈ 0 aos 2,1 s; batem com a EDO |
| Origens na retícula | H1 (pisos 2/0/−2), B3-1, B3-2 (R = 3), B3-5, B4-1, B4-2, B5-1, B5-2 (R = 2, colisão em x = −5) caem em cruzamentos inteiros |
| 3D | câmera ortográfica, três líquidos, título `A ESPIRAL DE FASE`, sem "THREE.JS", vista de lado coincide com o gráfico |
| Carro | rodas dentro dos para-lamas, anda, roda sobe na lombada, carroceria inclina, 3º passe com duas lombadas |
| Motor do S2 | à esquerda, puxando o suporte da mola |
| Contas | todos os degraus da lista D da v1 estão (B2-2, B3-1, B3-2, B3-4, B3-5, B4-1, B4-2, `β → 0:`) |
| Kerning, aspas, `(THREE.JS)`, riscos ciano do H1, 2ª leitura da pergunta | corrigidos |

---

## 2. O que falta (por prioridade)

### P1 · A tela continua parada: 73 %

Medido por diferença entre quadros (240×135, cinza, limiar 0,02/255):

| Lote | Duração | Parado | Trechos ≥ 6 s |
|---|---|---|---|
| PH | 37 s | 61 % | 1 |
| PA | 61 s | 55 % | 3 |
| PB1 | 217 s | 58 % | 8 |
| PB2 | 131 s | **85 %** | 10 |
| PB3 | 315 s | **80 %** | 17 |
| PB4 | 286 s | 75 % | 12 |
| PB5 | 130 s | 75 % | 8 |
| PS | 80 s | 69 % | 4 |
| **Total** | **1.258 s** | **914 s = 73 %** (v1: 68 %) | **63** (v1: 53) |

**Causa:** o movimento acontece só nos primeiros segundos de cada âncora (caneta + cursor). Depois a tela espera a voz. O PB3 tem 83 s de movimento em 315 s; o PB2, 28 s em 131 s. O portão 13 do handoff v2 (≤ 25 %) falha por larga margem.

**Como fechar sem inventar efeito (proposta para a v3):**
1. **Caneta na velocidade da fala.** O tempo de escrita de cada linha passa a ser ≈ 60–70 % do tempo estimado da fala daquele gatilho (3 palavras/s). Hoje cada linha leva 2–3 s e a fala leva 6–10 s. A regra de "tela mostra, sem pressa" pede isso mesmo.
2. **Física em laço.** Bancada e gráfico **soltam de novo** quando a âncora ficaria parada: B1-1, B1-2, B1-3, B3-1, B4-1, B4-2. O cursor traça de novo e o bloco repete. Hoje a bancada fica congelada deslocada (B1-1/B1-2), no meio da oscilação.
3. **B3-2:** o ponto do quarto de círculo vai e volta em γ (0 → ω₀ → 0) enquanto a fala segue, com `ω_d` mudando.
4. **B5-2:** o cursor γ varre 0 → 4 ω₀ e volta, devagar, com as raízes andando e a barra acompanhando.
5. **B2-2:** os três mini-gráficos se desenham um depois do outro, no ritmo da fala; **B2-1:** `e^{rt}` com ponto percorrendo a curva.
6. **B4-4:** carro em laço de passes (só o gráfico novo a cada passe); **B5-1:** hélice desenhada mais devagar (≈ 10 s em vez de 6).
7. Regra: **nenhum trecho > 6 s sem pixel mudando**, exceto o congelamento do H1 (a pergunta).

### P2 · Legibilidade e sobreposição (lista caçada nos quadros)

| # | Onde | Problema | Correção |
|---|---|---|---|
| 1 | Mini-cartão `ENSINO MÉDIO` (B1-3, B3-1, B4-4) | a 3ª linha **vaza da moldura** (B3-1: texto até x = 1893, borda em 1873); linhas com espaçamento irregular; o ✓ **encosta** no texto ("CONSERVA✓") | moldura mais larga ou texto menor; 4 linhas com passo igual; ✓ em coluna própria, 0,3 u depois do fim da linha mais longa |
| 2 | Tracejada do equilíbrio **por cima do bloco** (B3-1, B4-1, B4-2, S2, A1) | o bloco deveria cobrir a linha (pedido C4 da v1) | z-order: bloco opaco acima da tracejada |
| 3 | Números do eixo t **cortados pela curva** | B3-1 (4 e 5), B3-3 (0,5 · 1,5 · 2,5), B4-3 (4, 6, 8, 10): a curva passa por cima do número | número com halo escuro de 4 px, ou linha fixa de números abaixo do mínimo da curva |
| 4 | B1 × B3/B4 | a bancada tem **larguras diferentes**: B1 vai de x = 50 a 820 px, B3-1/B4-1/B4-2 de 60 a 710 px. O handoff mandava a mesma | uma bancada só (mesma largura e piso) |
| 5 | Material 3D | **brilho metálico** nos cilindros, pistões e molas (reflexo especular) e líquidos opacos lavados: no H1 o óleo e o mel mal se distinguem (cinza-oliva × cinza-areia) | material plano; líquido translúcido 35 % **na cor combinada** (ÁGUA #6EC6FF, ÓLEO #F2D16B, MEL #C97A2B); sem especular |
| 6 | B3-2 | marcas `ÁGUA` e `0,2 ω₀` em **laranja**; deviam estar com a cor da água | `ÁGUA` em #6EC6FF |
| 7 | B3-3 | 2ª curva está **cheia** (pedi tracejada e mais clara); rótulos `v₀ = 0` e `v₀ = 40 cm/s` ficam longe das pontas (o de baixo, 140 px abaixo); a tangente passa pelo `x` do eixo | tracejada; rótulo colado na ponta de cada curva; tangente curta |
| 8 | B4-1 | janela `PRIMEIROS 0,1 S`: o **"S" em maiúscula** (é segundo) e o texto encosta na borda; os rótulos `LENTA`/`RÁPIDA` perdem `C₁`/`C₂` | `0,1 s` (minúscula, em fonte matemática); espaço de 0,2 u na borda; `C₁e^{−0,81t}` e `C₂e^{−49t}` |
| 9 | B4-2 | a **reta branca tracejada** `0,10(1 + 6,32t)` **não aparece**; o rótulo ficou solto | recortar a reta na altura do painel e mostrá-la |
| 10 | B4-3 | rótulos `ÓLEO`/`MEL` das mini-bancadas **batem no trilho** da bancada de baixo; as mini-bancadas foram para o lado **direito** (alvo: esquerdo); a lupa já mostra o óleo pronto antes de a corrida chegar lá; `MEL` e `ÁGUA` flutuam 60 px acima da marca | nome à direita da bancada, fora do trilho; lupa só desenha o que o cursor já passou; rótulo colado ao triângulo |
| 11 | B4-4 | o carro tem só **370 px** de largura numa metade de tela vazia (≈ 55 % da área vazia); mola/amortecedor **não aparecem**; a estrada termina colada na coluna (x = 1020 × 1030); a ordem dos passes é gasto → duro → no ponto (a fala vai gasto → no ponto → duro) | carro 1,5× maior, com corte mostrando mola e amortecedor; estrada parando 0,5 u antes da coluna; conferir a ordem contra a narração v1.1 |
| 12 | B5-1 | a **curva da água sai pálida/cinza**, não #6EC6FF como o rótulo; o `v/ω₀` do funil fica **sobre o anel azul**; o `t` do eixo cai no centro da espiral de frente; as linhas-guia de `ÓLEO`/`MEL` cruzam a espiral da água; a vista de lado **não tem marcas** de 1–6 s nem de ±10 cm; a hélice fantasma é densa demais (6 voltas) e polui | cor igual à do rótulo; rótulo do eixo fora do anel; `t` no fim do eixo; guias saindo para fora; marcas no eixo t; fantasma a 12 % e só 3 voltas |
| 13 | B5-2 | **ponto branco sem rótulo** em x = −7,2 (a raiz rápida do mel, forçada para dentro da tela); os eixos não têm setas; `Re r`/`Im r` em branco (pedi HEAT e violeta); `PARTE REAL: APAGA` está no lado direito, longe do eixo real; a marca `MEL` da barra γ está ≈ 23 px fora (3,82 em vez de 3,95) | tirar o ponto ou rotular `MEL (rápida, fora de escala)` com seta; setas nos eixos; cores pedidas; texto sob o eixo real; marca em 3,95 |
| 14 | S1 | os rótulos `ÁGUA/ÓLEO/MEL` ficam a **12 px** da primeira equação | descer as equações 0,3 u |
| 15 | S2 | a tracejada do equilíbrio cruza o bloco; piso em y = 664 px (pedi 660) | idem item 2; piso no cruzamento |
| 16 | A1 | equilíbrio em x = −0,6 u, **fora da retícula** (888 px) | x = −1 ou 0 |
| 17 | R1 | ícone da energia (dois quadradinhos) não diz nada; o do carro é tosco | barras K/U com altura diferente (a grande vira a pequena); carro de perfil com mola |
| 18 | Linhas que começam por `=` | B3-5 (`= 1,7 OSCILAÇÕES`), B4-1 (`= 40/50 = …`) | regra da conta inteira: sem linha começando por `=`; repetir o termo da esquerda ou fechar na linha de cima |
| 19 | Composição | B2-1, B2-2, B3-3, B3-4 e B4-2 deixam **metade da tela vazia** (gráficos de ≈ 380 px de altura, aparelho pequeno) | subir a bancada/gráfico para a metade de cima e aumentar 25–30 %, na retícula |

### P3 · Pequenos (se sobrar tempo)
- `+Ae^{−γt}` está no B3-1, mas falta o `−Ae^{−γt}` da envoltória de baixo.
- B1-1: as setas `v` e `F_b` ficam **abaixo do trilho**, pequenas; subir para a altura do bloco e do pistão.
- B1-1/B1-2: o `b` fica fora da parede direita.
- A hélice fantasma e o funil não têm escala (nem t nem v/ω₀): uma marca de 1 s no eixo t basta.

---

## 3. Sobre a narração

- A fala **v1.1 não precisa mudar**: o que cai mais pesado é a *tela esperando a voz*, e isso a voz até ajuda, mas só se o ritmo de cada gatilho estiver na tela.
- A voz **só entra depois da v3**, porque o ajuste de caneta ao tempo da fala (P1.1) depende do tempo de cada gatilho, que sai do ElevenLabs (e não da estimativa de 3 p/s). Plano: v3 (silenciosa, com o laço de física e a caneta calibrada) → aprovação → HANDOFF FINAL com voz, **sincronizando a caneta ao áudio real**.

## 4. Próximo passo

v3 = P1 (movimento) + P2 (legibilidade). Posso montar já os **quadros-alvo v3** (corrigindo os itens 5–19 acima) e o **HANDOFF v3**, no mesmo formato do v2, com a lista de portões e a medição de tela parada como critério.
