# HANDOFF FINAL · yt_0083 · FÍSICA II · EP. 11 · Batimento como troca de energia
## correções finais do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code**. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_23t2_handoff_final_completo.zip`.
> **Estado:** preview v2 avaliado e **aprovado com 22 correções de acabamento** (§2). Física, álgebra, caneta, cores, retícula e emendas estão certas e **não mudam** (§6). A narração está fechada: `referencia/fisica2_23t2_narracao_v3.md` (113 gatilhos, ≈ 3.710 palavras de fala ≈ 20:30 a 3 palavras/s; **estimativa, não alvo**).
> **Fases deste handoff, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. **Só pare nas paradas inevitáveis** (§5). Sem commit, branch ou push.
> **Números:** `yt_0083` · **FÍSICA II · EP. 11**. **Numeração interna ("2.3-T2") nunca na tela, na fala ou na legenda.**

## 0. Como trabalhar
1. `git status --short` (guarde a saída no relatório); preserve tudo. Só altere `videos_longos/yt_0083_batimento_troca_energia/`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. O que vale: narração v3 (fala e gatilhos), este handoff (correções), alvos v3 e v2 (posição, tamanho, cor), proposta v2 §(c) (matemática), `avaliacao_v2/` (imagens do erro).
3. **Liberdade de acabamento (pedido do Kaio):** os alvos fixam o quê, onde, de que tamanho e de que cor; o acabamento é seu. Melhore o desenho de molas, blocos, barras, ponteiros, pêndulos, diapasões, prédio, a hélice, a massa e os braços do Wilberforce, a suavidade das curvas, o easing, o ritmo dos cursores, com ajustes de até ~0,3 u. **Travados:** física e números, origens na retícula, coluna em x = 0,6, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 16 px. **Proibido efeito novo** (brilho, pulso, partícula, sombra, reflexo, rastro, câmera passeando). Diga no relatório o que melhorou.
4. Regras de movimento do v2 continuam: bancada viva pela solução exata, curva por cursor em 1×, caneta ocupando a âncora, emenda sem sobreposição.

## 1. Fala: o que mudou da v2 para a v3 (os gatilhos não mudam)
Mesma ordem e mesma quantidade (113) por âncora. A v3 é a v2 com oralidade melhor. Três mudanças tocam a tela: **B1-3** (a fala agora cita "quatro voltas e um quarto" × "quatro e três quartos": o contador VOLTAS 4,24 / 4,74 já existe, deve estar visível quando a frase é dita), **B3-4** (a origem do voo do ¼κω̄A² é a linha ⟨P⟩ da coluna, C1) e **B4-3** (W4, gráfico novo no canto). No B4-1 o acoplamento caseiro é "elástico fraquinho" (só fala).

## 2. As 22 correções (cada uma com o que ver e o aceite medível)
Quadros do erro: `referencia/avaliacao_v2/a1…a8.jpg`, `w1.jpg`, `w2.jpg` (tempos do preview v2). **Aceite** = ver o still 1920×1080 nativo no mesmo instante e medir por script quando houver número.

### Wilberforce (B4-3, ≈ 1031–1090 s do v2)
- **W1 · massa duplicada.** t ≈ 1032–1034 s: duas massas ao mesmo tempo e contorno rosa em dobro (`w1.jpg`); no modo duplo (1058–1076 s) o cilindro tem duas elipses e os braços formam um "X" (`w2.jpg`). Causa provável: dois quadros 3D sobrepostos ou cilindro transparente. **Faça:** cilindro **opaco** (preenchido na cor do bloco, tampa de cima visível, base escondida), um disco só, braços como uma barra reta por cima. **Aceite:** script que conta componentes conexos da cor do bloco em cada quadro do Wilberforce (deve ser 1) e zero "contorno em dobro"; prancha de 12 quadros (1031–1040 s a cada 0,75 s) sem duplicação.
- **W2 · eixo cortando a legenda** dos modos (1060–1080 s). Pare o eixo tracejado 0,4 u acima da legenda. **Aceite:** nenhum pixel do eixo dentro da caixa do texto.
- **W3 · ponta âmbar em dobro** (1040 s): ponta do braço e cabeça do arco âmbar coladas. Deixe só a ponta do braço; o arco termina sem bolinha.
- **W4 · metade direita vazia.** Com o Wilberforce em cena (exceto o modo duplo), ponha no canto direito-baixo, 5 × 2,5 u (x 2,5…7,5; y −3…−0,5), **E_sobe-desce(t) e E_gira(t)** (cores X e ANG, as mesmas das barras) por cursor em 1×, com eixo de 13,3 s fixo e origem em cruzamento inteiro. Sai de `timeline.json`. Nasce junto com a primeira curva.
- **W5 · arco âmbar** (giro grande, ~1040 s) envolve o disco e cruza a mola: use a elipse do disco (raio 1,4 u), fina, passando **atrás** da mola. **Aceite:** o arco não cruza a hélice.

### Contas e palcos
- **C1 · B3-4, 800 s (`a6.jpg`).** ⟨P⟩ ≈ ¼κω̄A² sen Δωt e "¼κω̄A²" aparecem em cima do palco (sobre os números 1 e 2 dos blocos e o rótulo E₂). **Faça:** o voo para a linha "½EΔω = ¼κω̄A²" parte da linha ⟨P⟩ **da coluna** (do B3-3, mantida em x = 0,6), nunca de uma cópia no palco. **Aceite:** nenhum texto de conta na região do palco (x < 0) em 780–850 s.
- **C2 · B3-4, E₂(t) e tangente (800 e 830 s).** A curva começa no máximo e parece uma janela deslizante; a tangente é minúscula. **Faça:** E₂(t) = E sen²(Δωt/2) do **0**, por cursor, eixo de 13,3 s fixo; tangente de 2,4 u (ANG) colada na curva, com o rótulo "dE₂/dt = A POTÊNCIA". **Aceite:** valor da curva em t = 0 igual a 0; a inclinação desenhada = (½)EΔω sen(Δωt) nos instantes t = 3 s e t = 6,65 s (erro < 2 px).
- **C3 · B2-2, 520 e 545 s.** A moldura azul da mola do meio é fixa e o bloco 2 entra nela. **Faça:** a moldura acompanha a mola (de bloco a bloco) ou fica só no rótulo κ. **Aceite:** nenhum bloco dentro da moldura em todos os quadros.
- **C4 · B2-1, 450–480 s.** Painel de energia escuro e serrilhado, E₁ e E₂ quase da mesma cor. **Faça:** duas curvas finas (E₁ em X1, E₂ em X2) com preenchimento de 25 %, E total em linha tracejada reta; a ondinha de 5,6 % fica fina. **Aceite:** contraste entre E₁ e E₂ visível a 540p.
- **C5 · palco nasce.** Eixos aparecem antes da curva nas emendas de PB2 (B2-1), PB3 (B3-1) e PS (S1) (`qa/emendas_v2.jpg`). **Faça:** eixo e curva nascem no mesmo gatilho (curva no 1º quadro do eixo). **Aceite (QA 15 novo, quadro a quadro):** nenhum eixo sem curva por mais de 0,3 s.
- **C6 · B1-4, 293–345 s.** Metade de baixo vazia durante a conta. **Faça:** no terço de baixo (7 × 2,5 u, x −7…0, y −3,5…−1): **cos ω₁t, cos ω₂t** (violeta VEL fino) e a **soma** (X1 grosso) por cursor, com a envoltória 2 cos(Δωt/2) tracejada. Os gráficos acompanham os gatilhos (soma → produto). **Aceite:** a soma toca a envoltória nos picos (folga ≤ 1 px).
- **C7 · B1-2, 175–225 s.** Ponteiros minúsculos e metade direita vazia até a conta chegar. **Faça:** ponteiros de raio 1 u à direita das bancadas, girando desde o início (pelas frequências reais, t virtual lento); a conta entra por baixo/ao lado sem tapar. **Aceite:** nenhuma célula de 6 × 3 u do centro ou da esquerda vazia por > 3 s.
- **C8 · B1-3, 225–293 s (`a3.jpg`).** Ponteiros ω₁, ω₂ e a soma quase colineares; rótulos ω sob o arco e sob A₁; legenda SOMA/DIFERENÇA em dois laranjas quase iguais. **Faça:** ponteiros em **VEL** finos; soma A₁ em **X1** e diferença A₂ em **X2**, grossas; legenda com essas duas cores; rótulos fora do arco (≥ 0,3 u de folga); círculo de 2 u. Contador VOLTAS 4,24 / 4,74 visível na fala nova (§1). **Aceite:** nenhum rótulo sobre arco ou seta.
- **C9 · H1, 0–15 s.** A mola do meio do passo "forte" aparece quase invisível no 1º quadro (fantasma). **Faça:** mola FORTE inteira, em aço, desde 0 s; "MOLA DO MEIO FORTE: OS DOIS BLOCOS VIRAM UM SÓ" nasce com a fala; a troca para a fraca é saída/entrada limpa; bloco 1 solto no gatilho 3. **Aceite:** a mola forte com contraste ≥ da mola da parede em t = 1 s.

### Pequenas
- **C10 · B1-5** faixa âmbar da passagem é um bloco opaco que come a curva: duas linhas verticais finas âmbar com 10 % de preenchimento.
- **C11 · B1-6** o rótulo "1" do bloco encosta na chave PASSAGEM: subir a chave 0,2 u.
- **C12 · B3-2** setas v₂ e F₂ minúsculas: 1 u cada, bancada em 0,6×, rótulo fora da seta.
- **C13 · B4-1** traço solto ao lado de x₁ (965 s) e terço de baixo vazio: suporte em y = 3,5, ℓ = 4,5 u (bolas em y = −1). Ainda oscilam pela solução exata.
- **C14 · R1** cartão quase vazio enquanto a 1ª linha é escrita (110 s): as três linhas no ritmo da fala, cada uma com sua figurinha (diapasões, curva).
- **C15 · caneta** cisquinhos de glifo parados antes da linha (o "~" do B1-1 aos 135 s; o "→" do B3-4 aos 830 s): só iniciar a linha no instante do gatilho. **Aceite:** nenhum glifo isolado por mais de 0,3 s.
- **C16 · gatilho do B1-3** (atraso +1,33 s no preview): fecha sozinho com a voz real (§3).
- **C17 · QA 14 (aproveitamento):** novo critério, só colunas x −8…4 (esquerda e centro); falha se uma célula de 6 × 3 u fica vazia por > 3 s de fala (ignorando o CTA).
- **C18–C22 · do preview v2, nada a fazer além de conferir:** texto ≥ 16 px; nenhum trecho parado ≥ 4 s; cursor monotônico no B1-5; emendas ≤ 1 px; 113/113 gatilhos.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala v3, **sem** `**`, com as tags `[ ]` do ElevenLabs v4 como estão, **uma por trecho**, nunca `[slowly]`. Antes de gerar o WAV inteiro, **tomada curta** de teste das palavras "milijoules", "milivatts" e "Wilberforce" (e "ômega", "delta ômega", "pi"); se alguma sair errada, ajuste só a grafia nessa palavra e relate.
2. **Pronúncia:** letras como estão; nada de ξ; "ômega", "phi" (não "fi"), "téta" não aparece aqui. Se a voz errar uma palavra, regenere só o trecho.
3. **WAV contínuo** (um arquivo, mesma voz): a **cena segue a voz**, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso do gatilho ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (a caneta e os cursores acompanham); nunca acelere a fala.
4. Render 540p com voz, conferir, depois **1080p nativo**: CRF 14 vem de `template/qualidade.py` (não configure nada). Three.js em 1920×1080 (≈ 19–24 ms/quadro).
5. Master: voz colada ao render sem recompressão (`videos/montar_master.py`/`montar_final.py`); legenda **`.srt` separada** (sem legendado embutido), a partir do texto da fala (sem tags), com os tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/v3/qa/`; relatório de entrega obrigatório do AGENTS.md)
Os 15 portões de antes, com: **12** texto ≥ 16 px; **7** zero parados ≥ 4 s; **14** com o critério novo (C17); **15** quadro a quadro (C5); **16 (novo)** Wilberforce com **1** massa em todos os quadros (W1), eixo fora das legendas (W2); **17 (novo)** nenhum glifo isolado > 0,3 s (C15); **18 (novo)** gatilhos ≤ 0,2 s com a voz; **19 (novo)** duração do WAV = duração do vídeo (± 1 quadro) e nenhum silêncio inserido. Ainda: prancha de emendas ±0,5 s, pranchas do Wilberforce, `crf=14.0`, relatório com custo por quadro do Three.js e alinhamento medido (px).

## 5. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- Um WAV que fique **mais de 15 % maior** que a estimativa (≈ 23:40): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 6. Não mexer
Física e números (`verificacao/saida.txt`, 71/71); solução exata das bancadas; contabilidade de energia; as 81 linhas da conta e sua ordem; caneta (parâmetros do v2); paleta; retícula e origens; emendas sem sobreposição; o texto dos gatilhos; a fala (a v3 já está fechada); outras unidades; `docs/` e `template/`.

## 7. Entrega e parada
1. Fechar com a skill `fechar-versao-final`: `uv run python videos/entregar.py yt_0083` (cópia, não move nem apaga); informe a pasta em `entregas/` (`FÍSICA II - EP 11 - Batimento como troca de energia - 0083`; master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Pare** aí: sem commit, branch ou push, sem publicação.
