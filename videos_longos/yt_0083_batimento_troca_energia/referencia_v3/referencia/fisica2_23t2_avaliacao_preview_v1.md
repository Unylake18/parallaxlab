# Avaliação do preview v1 · yt_0083 · FÍSICA II · EP. 11 · Batimento como troca de energia

Preview avaliado: `renders/v1/yt_0083_preview_v1_540p15.mp4` (1180,67 s, 960×540, 15 fps) + stills 1080p + relatórios de QA do Claude Code. Vi o vídeo inteiro em pranchas de 6 quadros (≈ 1 quadro a cada 10–40 s, mais as emendas) e os stills em resolução cheia.

## Veredito: NÃO está pronto para a narração (nem para a voz)

A física, a álgebra e o rigor estão certos. O que falta é **composição e didática**: o preview seguiu fielmente os meus alvos v2, e os alvos é que usavam mal a tela. Por isso o QA automático deu 12/13 e eu ainda reprovo: o QA mede o que está escrito no handoff, não se a tela está bonita e legível.

**O que está sólido (não mexer):** solução exata nos gráficos (folga ≤ 0,71 px), contabilidade de energia (±0,0000 %), conta inteira com 81 degraus na ordem, caneta sem flash, cores por grandeza, retícula e fundo, emendas sem sobreposição (6/6 ≤ 1 px), 113/113 gatilhos, Wilberforce com 243,1° e 99,99 %, massa a 0,00 px do alvo.

**O que reprova**, em ordem de peso:
1. **Uso da tela.** Em quase toda cena com coluna de conta, a metade esquerda de baixo fica vazia (B3-1, B3-4, B4-1, A1, R1, B1-1) e as bancadas/miniaturas ficam pequenas (B3-2: 2 u de largura; B4-2: 3,2 u; B3-5, A1).
2. **O Wilberforce (único 3D)** não lê bem: fora de cruzamento inteiro, sem referência de ângulo, braços e sentido do giro difíceis de ver, os dois modos não parecem hélices, miniaturas minúsculas, barras longe do objeto.
3. **Palcos vazios enquanto a fala corre:** A1 ≈ 10 s, B2-1 (painel de energia vazio ≈ 20 s), B3-3 (três eixos vazios), B3-4 (palco da esquerda vazio durante 60 s de álgebra) e a escala do gráfico do B2-3 muda no meio.
4. **Tela parada:** 11 trechos ≥ 4 s (10,5 % dos quadros). O pior é o B1-3 (11,3 s + 6,9 s + 5,9 s + 4,8 s), com a caneta só até 59 % da âncora.
5. **Falhas pontuais de didática** (lista por âncora abaixo).
6. **Texto pequeno:** portão 12 FALHOU (menor texto 12 px a 1080p; rótulos de eixo, "SIMULAÇÃO", legendas).

## Correções por âncora

**H1 (abertura).** (a) Falta a troca da mola do meio: o preview começa com a mola fraca e a pergunta aparece sem mostrar por que a mola importa. Mostrar primeiro a mola FORTE (os blocos andam juntos) e depois TROCAR por uma fraca (alvos 01a → 01b). (b) O relógio "t = …" não casa com a fala: soltar o bloco no gatilho 3 (≈ 15 s) para que 6,7 s caia em ≈ 21,7 s; e, no refino da narração, o "13,3 s" cai em ≈ 28 s (conferir a frase). (c) Compor em 1,4× centrado (paredes em ±4,9 u): hoje ocupa 7 u no canto.

**A1.** Vazio ≈ 10 s e miniaturas minúsculas. Duas bancadas a 0,8× (5,6 u cada), entrando junto com a fala dos modos, fórmulas de ω₁ e ω₂ em 28 px (alvo 03).

**R1.** Ícones (diapasões, curva) minúsculos e cartão grande e vazio. Cartão de 9 × 3,5 u, diapasões de 0,95 u, curva de 0,9 u, selo ENSINO SUPERIOR em 20 px (alvo 04).

**B1-1.** Restos órfãos do passo anterior (seta e traços) e a seta A colide com o rótulo "1". Limpar o palco antes de entrar; seta A 0,25 u acima do rótulo.

**B1-3.** (a) A soma e a diferença como vetores **não aparecem**: mostrar os dois ponteiros EM CADEIA (ponta de um na origem do outro), com a soma (A₁) e a diferença (A₂) desenhadas como diagonais, comprimentos legíveis; (b) os ponteiros giram rápido demais e o resto da âncora fica parado: usar t virtual 0 → 6,654 s espalhado em ≥ 45 s (≤ 0,35 volta/s) e a caneta ocupando a âncora até ≥ 80 %. Elimina os trechos parados.

**B1-5.** O cursor reinicia (laço) e o gráfico fica vazio; há uma faixa solta. Cursor MONÓTONO 0 → 9 s, sem reinício; a faixa amarela de 6,654 s só nasce quando o cursor passa por ela.

**B1-6.** Texto "PASSAGEM"/"E A VOLTA" em cima do eixo (12 px). Subir as chaves para y = 0,6 e o texto para 16 px, 0,3 u acima da chave.

**B2-1.** Painel de energia vazio ≈ 20 s. E₁ e E₂ nascem desde o gatilho 1 e o cursor corre; a linha de E total aparece com E₁ + E₂.

**B2-3.** A escala do gráfico muda durante a cena (eixo de 1,6 u → 8 u). Eixo de 7 u fixo desde o início; as curvas E₁(t), E₂(t) por cursor. Depois do gatilho "Em hertz", a tela fica só com a conta (OK).

**B3-1 (mola é motor).** Metade de baixo vazia, e o gráfico de P₂ não existe. Acrescentar P₂(t) = F₂v₂ nascendo com o cursor sob a bancada (alvo 14); as setas F₂ e v₂ são cada uma de 1 u, com rótulo fora da seta.

**B3-2 (90°).** Bancada de 2 u no alto. Bancada a 0,6× (4,2 u) ou retirar (os gráficos x₁, x₂, v₂ já mostram os 90°). Marca "90°" e a seta ficam como estão.

**B3-3.** Três eixos vazios no começo (≈ 10 s). Os eixos só nascem junto com a 1ª curva. Rótulos "2 ATRÁS" / "1 ATRÁS" confundem: trocar por "ANTES: O 2 ESTÁ 90° ATRÁS DO 1" e "DEPOIS: O 1 ESTÁ 90° ATRÁS DO 2" (16 px, na faixa de cada lado da passagem).

**B3-4.** Palco da esquerda vazio durante os 60 s da álgebra. Desde o 1º gatilho: bancada viva + barras + E₂(t) com a tangente (a potência) correndo; as três molas só entram em "Três molas do meio" (alvo 17). Trechos parados de 5,6 s e 4,1 s somem.

**B3-5.** Bancadas pequenas e "SIMULAÇÃO" a 12 px. 0,9× (paredes −7 e 0), pisos em 0,5 e −2,5, legenda de massa em 16 px. Barras e o "54 %" ficam como estão.

**B4-1 (pêndulos).** Ocupam um terço da tela e não oscilam durante a fala. Pêndulos a 1,5× (ℓ = 4 u), eles oscilam pela mesma solução exata da bancada (alvo 19).

**B4-2 (som × acoplados).** A curva do som já nasce pronta (viola a regra "o gráfico nasce com o tempo") e a bancada tem 3,2 u. A curva do SOM nasce com cursor; bancada a 0,6×; rótulos de eixo ≥ 16 px.

**B4-3 (Wilberforce).** Ver §3 do HANDOFF v3: ortográfica, cruzamentos inteiros, piso com marcas de 1 u, referência de 0°, ponta do braço colorida, barras junto do objeto, e os dois modos como hélices reais (alvos 21a–c).

**B4-4 (prédio).** Ícones e barras pequenos (PRÉDIO / MASSA / CALOR) e o "MASSA" da legenda é escrito por cima de si mesmo. Barras 0,4 × 2,4 u; a linha da legenda só começa depois da anterior terminar.

**S1/S2.** Sem correção estrutural; o cartão PRÓXIMO VÍDEO está bom. Texto do cartão ≥ 18 px.

## Parada
Não passar para a narração agora. Próxima rodada: preview v2 (HANDOFF v3), reavaliação; só então refino Gemini/GPT da narração e o HANDOFF FINAL (voz, 1080p, entrega).
