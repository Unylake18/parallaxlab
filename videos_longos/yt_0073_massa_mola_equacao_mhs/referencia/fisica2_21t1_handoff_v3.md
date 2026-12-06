# HANDOFF v3 · yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS · PREVIEW v3

> Handoff para o **Claude Code** no repositório. **Delta sobre o v2** (`fisica2_21t1_handoff_v2.md`, no zip) e, por baixo dele, sobre o v1. Tudo o que este arquivo não muda continua valendo.
> **Fase aberta: preview silencioso v3, 960×540 / 15 fps.** Sem voz, SRT, 1080p, master, entrega, commit, branch nem push. Stills 1920×1080 só para o QA.
> **Por que existe:** o Kaio avaliou o preview v2 quadro a quadro (`referencia/avaliacao_preview_v2/avaliacao_preview_v2.md` + `problemas_v2.jpg`). A estrutura, a conta inteira e a caneta estão certas. Sobraram 11 correções de desenho e de vida do palco e 1 gatilho de narração.
> **Fontes novas:** narração **v1.4** (`fisica2_21t1_narracao_v1_4.md`, 115 de coluna + **52** de palco) e quadros-alvo **v3** (`quadros_alvo_v3/`, 21 alvos; o trailer 02_01–02_12 continua o de `quadros_alvo_v2/`, que não mudou).

---

## 0. Como trabalhar

### 0.0 Estado inicial
1. `git status --short` e guarde a saída no relatório.
2. Continue em `videos_longos/yt_0073_massa_mola_equacao_mhs/`. **Não apague o preview v2.** Saídas novas com `_v3`.
3. Descompacte o zip fora do repositório e copie para `referencia/`: este handoff, a narração v1.4, `quadros_alvo_v3/` e `avaliacao_preview_v2/`. Mantenha v1 e v2 como histórico.

### 0.1 Precedência
1. `AGENTS.md`.
2. Narração v1.4 (fala, gatilhos de coluna em **negrito**, gatilhos de palco `{{…}}`).
3. `quadros_alvo_v3/` + `qa21_v3.py` (posição, tamanho, cor) e, para o trailer, `quadros_alvo_v2/`. Se um número do texto divergir do `qa21_v3.py`, vale o `qa21_v3.py`.
4. Este handoff, depois o v2 e o v1.

### 0.2 ATENÇÃO: nomes das cenas
Na avaliação v2 os rótulos "B2-1", "B3-1", "B4-3", "B4-4" etc. foram escritos na ordem de exibição e **estavam errados**. Vale esta tabela (título na tela → âncora → alvo → tempo no preview v2):

| Título na tela | Âncora | Alvo v3 | Tempo v2 |
|---|---|---|---|
| A EQUAÇÃO DO MHS | B1-4 | 07b | ≈ 6:40–8:10 |
| POR QUE DUAS CONSTANTES | B2-3 | 10 | 10:12–11:42 |
| PERÍODO E FREQUÊNCIA | B3-1 | 11 | 11:42–12:42 |
| O PUXÃO NÃO IMPORTA | **B3-2** | 12 | 12:48–14:00 |
| MASSA E MOLA | **B3-3** | 11b | 14:06–15:00 |
| RELAÇÃO ENTRE x, v E a | B4-1 | 13 | 15:00–16:10 |
| QUEM VEM ANTES DE QUEM | B4-2 | 14 | 16:12–17:12 |
| QUASE UMA GRAVIDADE | B4-3 | 15 | 17:18–18:00 |
| E SE A MOLA ESTIVER PENDURADA? | **B5-1** | 16 | 18:06–19:06 |
| A SUSPENSÃO DO CARRO | **B5-2** | 17 | 19:12–20:12 |
| SÍNTESE | S1 | 18 | 20:18–20:42 |
| CTA e gancho da roda | S2 | 19 | 20:42–21:19 |

---

## 1. Regra global nova

**G11 · Piso de texto.** Nenhum texto abaixo de **19 pt no gerador = 26 px de fonte a 1080p (13 px a 540p)**; altura de maiúscula ≥ 18 px a 1080p. Vale para rótulos, selos, etiquetas de cartão, eixos, legendas. O `qa21_v3.py` já aplica o piso (`PISO = 19`); nos alvos, é o tamanho que o Manim tem de igualar. O que não couber sai (ex.: o rótulo `PICOS: A, Aω, Aω²…` do B4-1 foi cortado no alvo).

**G12 · Margem direita.** Nenhuma linha da coluna, selo, moldura ou cartão passa de **x = 7,0** (1800 px a 1080p). No preview v2 as linhas chegavam a x ≈ 7,8 porque o MathTex saiu maior que o do alvo; ajuste a escala até a largura medida bater com a do alvo (±5%).

---

## 2. Correções (C1–C11 + N1)

Cada item: onde, o que está errado, o que fazer, aceite medido.

**C1 · B3-2 (13:30–14:00): bloco atravessa a parede.**
- Erro: as amplitudes 1/2/3 u passam da parede (x = −7); o bloco entra na parede e a mola some.
- Fazer (alvo 12): equilíbrio único em **x = −4**; amplitudes **A = 0,4 / 0,8 / 1,2 u** (razão 1:2:3 mantida); pisos em y = 2, 0, −2; parede de y = −2 a 3. Gráfico com origem em (−2, 0) e **2 u de comprimento**, picos 0,4/0,8/1,2; ponto branco no zero em t = 1 quadradinho. Rótulo `MESMO ZERO,` / `NO MESMO INSTANTE` em (−0,5; −1,75) e (−0,5; −2,1), centrado. O texto antigo "A CADA 2 QUADRADINHOS" sai da tela; a fala continua igual.
- Aceite: distância mínima bloco–parede durante a oscilação **≥ 1 u** nas três bancadas (medir em pixel em 1 quadro a cada 0,25 s); a mola nunca some; Q-SOBRE sem violação entre o eixo (x = −2) e os blocos.

**C2 · B5-1 (18:54–19:06): cartão estoura a borda.**
- Fazer (alvo 16): a moldura fica só com `MESMO ω = √(k/m)` (vaga LIN[5], caixa de x = 1 a ≈ 5,5); a frase `A GRAVIDADE SÓ MUDA O CENTRO` vira texto simples na vaga LIN[7] (y = −2,25), sem moldura.
- Aceite: borda direita da moldura ≤ x = 7,0.

**C3 · B5-1: a mola do bloco "OSCILANDO" não encosta no bloco.**
- Erro: folga de ~20 px a 540p entre a ponta da mola e o topo do bloco.
- Fazer: ponta da mola = topo do bloco em todo quadro (a mola se estica junto com o bloco).
- Aceite: folga = 0 px em 1 quadro a cada 0,25 s no trecho da oscilação.

**C4 · Margem direita (G12).** Linhas que passaram: B2-3 (`v(0) = … φ = −π/2`), B4-2 (1ª linha), B5-2 (`ω = √98 000/1500…`). Aceite: Q-MARGEM (§4) sem violação.

**C5 · Q-VAZIO: S1 e S2.**
- **S1 (20:18–20:28 vazio)** — alvo 18 novo: bancada (piso 1, bloco em d = +1) e gráfico x(t) (origem (−7, −2), 6 u, cosq) **vivos desde o primeiro quadro**, cursor sincronizado. Coluna: três linhas em y = 1,5 / 0 / −1,5 (tamanho 34), cada uma com o rótulo cinza 0,8 u acima (`FORÇA QUE PUXA DE VOLTA`, `RESPOSTA`, `RITMO, SEM A AMPLITUDE`). As linhas entram nos gatilhos de coluna de sempre.
- **S2 (20:55–21:03 só a roda)** — alvo 19 não muda. A bancada (bloco parado no centro, apagada) **entra junto da roda**, no gatilho `uma roda girando sempre no mesmo ritmo`. A oscilação do bloco só começa no gatilho da sombra.
- Aceite: Q-VAZIO sem trecho > 1,5 s em todo o vídeo.

**C6 · B3-3 (14:06–14:36): bancadas quase paradas.**
- Fazer: as duas bancadas oscilam **continuamente**, a de cima com período P e a de baixo com 2P (P = 2 s de vídeo), em câmera lenta declarada. Rótulos novos (alvo 11b): `IDA E VOLTA EM T` e `IDA E VOLTA EM 2T` **à esquerda, sob cada piso** (x = −6,5; y = 0,5 e −2,5), porque no v2 batiam na coluna.
- Aceite: diferença de quadros do palco > 0 em todo intervalo de 0,5 s do trecho (script `mhs_v3.txt`).

**C7 · B1-4 (≈ 7:18–7:54): bancada e gráfico parados na conversão de unidades.** Manter bloco e cursor se movendo, no período de vídeo da cena, até o fim do trecho. Mesmo aceite do C6.

**C8 · Rótulos pequenos (G11).** Lista de conferência: `IDA E VOLTA EM T/2T`, `RELAXADA/EQUILÍBRIO/OSCILANDO`, `MESMO ZERO…`, `A 0,020 m (AMPLIADO)`, `3,0 cm (AMPLIADO)`, selo, etiqueta `ENSINO MÉDIO`, eixos `t`/`x`, legendas `a/v/x` nas pontas das curvas do B4-1, `CENTRO: a = 0, |v| MÁXIMA` (B4-1 sobe para y = oy + 1,5 no alvo). Aceite: Q-TAMANHO (§4).

**C9 · Palco pequeno / vazio embaixo.**
- Feito no alvo: **B4-3** desce 1 u (piso em y = −1; setas e rótulos junto); **S1** ganha palco (C5).
- Não mudei a escala das demais bancadas: ampliar ×1,25–1,5 quebraria o "1 u = 1 quadradinho" que a narração usa. O vazio embaixo das outras cenas fica para o Kaio decidir depois de ver o v3 (opção: escala 1,25 com a retícula de 1 u mantida e mola mais longa).

**C10 · B2-3 (10:12–10:36): minigráficos tardios.** Os dois minigráficos (origens (−3, 1,5) e (−3, −1,5)) entram **no 1º gatilho de palco da âncora**, com o cursor junto do bloco, não só aos 10:36.

**C11 · B5-2 (19:54): lombada por cima da roda.** Lombada de meia-elipse (0,3 u) no alvo 17, **atrás do pneu** (z menor), à frente da roda dianteira; o carro sobe nela. Rótulo `(AMPLIADO)` em x = −0,5 (alvo 17), sem encostar na coluna.

**N1 · Narração: trecho de 52 palavras sem gatilho (B5-2).**
- Novo gatilho de palco **#47a**, na frase `Só que, se fosse só a mola, o carro ia ficar balançando` (já no v1.4): *o balanço da lombada continua sem decair (a lombada já passou)*.
- O antigo **#47** (`Quem impede isso é o amortecedor`) passa a: *o balanço para (corte seco para a âncora seguinte no fim)*.
- Total: **115 de coluna + 52 de palco**.

---

## 3. Não mexer
- B3-2 (isocronismo), exceto C1; B4-1 e B4-2 (v adiantada de π/2) como estão; a álgebra de φ do B2-3; trailer H2 (vinhetas 02_01–02_12); CTA; gancho da roda; conta inteira; caneta.
- Nenhum efeito (Q-EFEITO continua valendo).

---

## 4. QA v3 (acrescenta ao §5 do v2)

| Portão | Critério |
|---|---|
| Gatilhos | 115 de coluna + **52** de palco; nenhum trecho > 50 palavras |
| Q-VAZIO | nenhum trecho > 1,5 s (listar em `vazio_v3.txt`) |
| Q-MARGEM (novo) | bounding box de toda linha, selo, moldura e cartão com x_dir ≤ 7,0; lista em `margem_v3.txt` |
| Q-TAMANHO (novo) | altura de maiúscula de todo texto ≥ 18 px a 1080p; lista dos menores em `tamanho_v3.txt` |
| Q-PAREDE (novo) | B3-2: distância bloco–parede ≥ 1 u em todo o trecho; B5-1: folga mola–bloco = 0 |
| Q-SOBRE | 12 px, como no v2 |
| Q-ALVOS | 21 comparações still × alvo v3 + 12 do trailer (v2), desvio ≤ 0,1 u |

Demais portões iguais ao v2. **Prancha:** `prancha_v3.jpg`, pares still × alvo, na ordem de `00_folha_contato_v3.jpg`.

## 5. O que entregar
`renders/yt_0073_preview_v3_540p15.mp4`, `qa/` com os stills v3 a 1080p, a prancha, os relatórios (`gatilhos_v3`, `grade_v3`, `vazio_v3`, `margem_v3`, `tamanho_v3`, `sobre_v3`, `texto_v3`, `palco_v3`, `mhs_v3`, `sincronia_v3`), o zip `yt_0073_preview_v3_gpt.zip` e o relatório do `AGENTS.md` (arquivos alterados, portões com resultado, caminhos, tempo de render, pendências, `git status --short` do começo e do fim; "Three.js: nenhuma cena").

## 6. Condição de parada
Pare com o preview v3 montado, os portões com resultado e a prancha pronta. **Não comece voz, SRT, 1080p, master nem entrega.** A voz sai no HANDOFF FINAL, depois que o Kaio aprovar o preview v3 e o refino da narração (e do trailer).
