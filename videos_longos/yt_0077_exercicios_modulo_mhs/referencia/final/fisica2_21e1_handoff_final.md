# HANDOFF FINAL · yt_0077 · FÍSICA II · EP. 05 · Exercícios do módulo: movimento harmônico simples
## correções de tela v4 + voz da narração v2.2 + 1080p + master + entrega

> Para o **Claude Code** no repositório. O Kaio aprovou a tela do preview v3 (com um pacote curto de correções milimétricas, abaixo) e a narração passou pelo refino do Gemini (duas rodadas). Esta é a rodada **final, tudo de uma vez**: correções, preview de conferência, voz, sincronia, 1080p, master, legenda e entrega.
> **Leia o `AGENTS.md` primeiro.** Onde este arquivo e o `AGENTS.md` divergirem, vale o `AGENTS.md`.
> **Precedência entre os pacotes do zip:** este handoff > `handoff_v3` > `handoff_v2`. Alvos: `quadros_alvo_v4` > `quadros_alvo_v3` > `quadros_alvo_v2` (use o mais novo que existir para a cena). Fala: **`fisica2_21e1_narracao_v2_2.md`** (substitui a v2.1 e o §5 da proposta v2 no que diz respeito à fala; tela, coluna, gatilhos e matemática continuam os da proposta v2 §2/§5).
> **Número:** `yt_0077` · **FÍSICA II · EP. 05** (provisório: se o Kaio mudar, troque só o nome da pasta e a ficha).
> **Duração:** ≈ **48:40** de fala (8.761 palavras a 3 p/s, 31 âncoras, 202 gatilhos). Estimativa, não alvo. "Sempre completo": não corte âncora, não acelere a escrita, não tire degrau.
> Não faça commit, branch nem push, salvo se o Kaio pedir.

---

## 0. Estado inicial

1. `git status --short`; guarde a saída. Preserve tudo.
2. Reutilize `videos_longos/yt_0077_exercicios_modulo_mhs/` (criada no preview v3). Se não existir, siga o §2 do handoff v2.
3. Descompacte este zip **fora** do repositório, sem executar nada dele. Copie para `referencia/` só o que faltar. O preview v3 que o Kaio avaliou é a base: **não refaça o que não mudou**.
4. Padrão Física II (`docs/padrao_video_longo.md`, `assets/fisica2/`): use o que existir; senão, o fundo de `padrao_fisica2/fundo_oficial/` dentro da unidade (como no v3).

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação entre elas)

| Fase | O que | Saída |
|---|---|---|
| F1 | Correções de tela do §2 (alvos v4) | cenas corrigidas |
| F2 | Preview 960×540 / 15 fps **só dos lotes mexidos** + `montar.py` + `qa_emendas77.py` + QA do §3 | `qa/` e stills 1080p dos pontos alterados |
| F3 | Voz da narração v2.2 (§4) | WAV contínuo + marcas dos gatilhos |
| F4 | Sincronia: a tela segue a voz (§4.3) | tempos por gatilho |
| F5 | Render 1080p (CRF 14, automático pelo template) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final (§5) e `uv run python videos/entregar.py yt_0077` (confira se aceita `yt_` com o registro; se não, relate e entregue manualmente seguindo `docs/entregas.md`) | pasta em `entregas/` |

Se F2 reprovar em algum portão, corrija **antes** de gastar voz. Se travar numa fase, pare nela e relate; não pule para a seguinte.

---

## 2. Correções de tela (F1)

O gerador novo é `quadros_alvo_v4/qa21e1_v4.py` (mesmo uso: `TRES_RUN=<pasta com three@0.160.0 e playwright> python3 qa21e1_v4.py <saida> [chaves]`; `quadros_alvo_v4/three/` é a camada Three.js, igual à do v3). **Os 15 alvos novos estão em `quadros_alvo_v4/*.jpg`** (04, 05, 06, 07, 09, 10, 11, 12, 13, 14, 16, 19, 21, 23, 25) e `00_folha_contato_v4_alterados.jpg`. Posição, tamanho e cor valem o alvo; fonte e traço são os do Manim.

### 2.1 Regras que mudam em relação ao v3
- **Grade de 0,5 u (G2):** todo canto de parede/piso/teto, centro de círculo, pivô e topo de suporte em múltiplos de 0,5 u, tolerância 1 px a 1080p. Aplicado nos alvos v4 (lista no §2.3). Posição de bloco em movimento e fases (ângulos) não entram.
- **Seta encostada (G3):** origem da seta a ≤ 0,35 u (42 px) da borda do corpo que ela descreve, medido em pixel.
- **Rótulo fora (G4):** folga ≥ 12 px de qualquer borda, régua ou tracejado (portão); 24 px é meta, vira aviso.

### 2.2 Cena por cena (v3 → v4)

| Cena | Mudança | Medidas (u) |
|---|---|---|
| **E1-1** (04) | Grade | piso y = −0,5; parede x = −7,0; EQ = −4,0; "k" em x = −5,5 |
| **E1-2** (05) | Grade; "v" 0,15 u mais longe da seta | piso −2,0; parede −7,0; círculo (−4,0; 1,5), r = 1,85; rótulo v em x_b − 1,3 |
| **E2** (06) | Círculo de fase em cruzamento; "x" afastado do tracejado | círculo (−1,5; 0); "x" em x = −4,2 |
| **E3** (07) | Grade; "k" mais perto da mola | piso −1,0; parede −7,0 (centro do 3D em −7,09); EQ = −4,0 (bloco M em −3,0) |
| **E4-2** (09) | Círculo em cruzamento | círculo (−2,5; 0,4) |
| **E5-1** (10) | **Seta v nasce na base da carne** (x = −4,5, de y = base da carne − 0,02 para baixo 0,9 u), "v" à direita dela (+0,2 u); sem o tracejado vertical; grade | chão −2,0; prato y = −0,5; XC = −4,5; colchete h à esquerda como antes. **Animação:** na colisão a seta v **e o colchete h somem** (fade rápido, no gatilho "Agora a colisão"); depois do pouso, "m_c" vai para x = XC + 1,25, y = prato + 0,45 e "m_p" fica em XC + 1,05, y = prato − 0,1 (nunca no mesmo y) |
| **E5-2** (11) | Seta V ao lado do prato, nunca sobre a mola; grade | chão −1,5; prato y = 0; seta V em x = XC + 0,8, de y = prato + 0,33 para baixo 0,8; "V" em XC + 0,95. Círculo (−2,0; 0,5) já estava na grade |
| **E6-1** (12) | **Mola de baixo e a de cima com n = 5 voltas** (regra G6: passo ≥ 0,4 u); fantasma tracejado sobe para tocar a borda de cima do bloco, deslocamento y = 0,72 u (seta y do mesmo comprimento) | teto 3,0; chão −2,0; bloco em y = 0,4 |
| **E6-2** (13) | Setas F coladas na mola (x = −5,1, cauda a 0,3 u da borda); F em x = −5,4 (à esquerda); k₁, k₂ em x = −6,1; teto 3,0 | n = 4 / 3 (esquerda) e n = 7 (direita) como no v3 |
| **E7** (14) | Seta ρgAy nasce a 0,22 u do bulbo (x = D_X + 0,62); "A" ligado à haste por um traço de 0,3 u; "MARCA DO EQUILÍBRIO" mais à esquerda (x = D_X − 0,75) | — |
| **E8-2** (16) | **Correção de matemática na tela:** a linha das quatro respostas passa de «φ = ±π/6 ± π» (que só gera ±5π/6) para «**φ = ±π/6 + nπ**: QUATRO RESPOSTAS». O **gatilho falado muda junto** (ver §4.1) | — |
| **E10-1** (19) | Pivô em (−4,0; 2,5); "CM" 0,15 u mais longe; **haste do badalo dentro do sino em 2 px a 60 % de opacidade** (parâmetro `haste_alpha` no objeto `sino`, só no 3D; o alvo v4 ainda mostra a haste cheia porque o objeto não foi alterado) | — |
| **E10-3** (21) | Suporte do pivô em (−4,5; 2,5); "CM" 0,15 u mais longe | — |
| **E11-1** (23) | Grade: parede x = −7,0; pêndulo com pivô em (−3,5; 3,0) | — |
| **E11-3** (25) | "v" e "θ" afastados 0,15 u; calha em (−4,0; 2,5), R = 3,0 | — |
| **E12-2** (sem alvo) | **Alto-falante com aresta:** trocar a caixa chata por duas peças `bloco` com chanfro (caixa 0,95 × 1,2 × 0,6 + cone/placa frontal 0,5 u de lado, material `placa`); o violino está bom. Medidas: centro em (−2,0; 1,0) | — |
| **E1-2, E2, E3, E4-1 etc. sem item acima** | Sem mudança além da grade, se houver | — |

Rótulos que o QA do v3 achou a menos de 12 px (todos tratados acima ou abaixo): E6-1 "m", E11-3 "v" e "θ", E2 "x", E10-4 "d" (afastar 0,2 u), E10-3 "CM", E1-2 "v", E4-2 legenda do círculo (0,2 u mais longe da borda), E10-1 "CM", E4-1 "0" (0,15 u).

### 2.3 Lista da grade (Q-GRADE)
parede x = −7,0 (E1-1, E1-2, E3, E11-1); pisos/tetos y = −0,5 (E1-1), −2,0 (E1-2, E5-1, E6-1 chão), −1,0 (E3), −1,5 (E5-2), 3,0 (E6-1, E6-2 teto); suporte E10-1 y = 2,5, E10-3 (−4,5; 2,5); círculos E1-2 (−4,0; 1,5), E2 (−1,5; 0), E4-2 (−2,5; 0,4), E5-2 (−2,0; 0,5); EQ = −4,0 (E1-1, E1-2, E3); calha E11-3 (−4,0; 2,5).

### 2.4 Antes de renderizar
Confira **cada** alvo v4 contra a lista acima, em resolução cheia, e meça por script os desvios de grade e seta-corpo. O Kaio pediu isso mais de uma vez: legibilidade, grade, sem sobreposição, e olhar quadro a quadro, inclusive as transições.

---

## 3. QA da conferência (F2)

1. Os 10 portões do v2 (atraso 0,00 s, ordem da caneta, FLASH = 0, alinhamento 3D ≤ 2 px, sem rótulo de nível, Q-VAZIO ≤ 0,5 s etc.).
2. **Q-GRADE** (cantos e centros do §2.3 em 0,5 u ± 1 px), **Q-SETA-CORPO** (≤ 0,35 u, em pixel), **Q-SOBRE** (portão **12 px**, aviso até 24 px; conte os que ficam entre 12 e 24 e liste).
3. **Q-ARTEFATO:** ignore (a) o primeiro glifo de texto em escrita pela caneta e (b) cena saindo em fade. Antes do ajuste ele acusava 4 falsos alarmes (52,13 s e 2.445,60 s).
4. **Q-VAZIO** ≤ 0,5 s (no v3: 0 trechos).
5. Preview 540p dos lotes mexidos: PE1, PE2, PE3, PE4, PE5, PE6, PE7, PE8, PE10, PE11, PE12; os demais ficam como no v3 (não renderize de novo). `qa_emendas77.py`: emenda ≤ 1 px.
6. Quadros do preview ao lado dos alvos v4 nas cenas alteradas, no relatório.

---

## 4. Voz (F3 e F4)

Use a skill `gerar-narracao` e o `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags de áudio `[ ]` em inglês. Se o ambiente não tiver a voz, relate e **pare na F2**; não substitua por outra voz.

### 4.1 Texto
Texto = **`fisica2_21e1_narracao_v2_2.md`** (todas as 31 âncoras). Gatilhos = trechos em **negrito**, literais e na mesma ordem (202). Em relação à v2.1:
- 1 troca de tag ([warm] → [happy] no A1);
- 5 trocas de frase (E5-2, E8-2, E9-2, E11-2, E11-3) e 16 acréscimos curtos, listados em `fisica2_21e1_refino_v2_2_o_que_entrou.md`;
- **um único gatilho mudou:** E8-2, «mais ou menos pi sobre seis, **mais um múltiplo de pi**» (era «mais ou menos pi»), para acompanhar a correção da tela (§2.2). O restante dos 202 gatilhos é idêntico à v2.1.

### 4.2 Pronúncia (regras do projeto)
Letras latinas como na tela; **θ = "téta"**; **φ = "phi"** (não "fi"); ω = "ômega"; λ = "lâmbda"; γ = "gama"; "decibéis". **Não pronunciar ξ** (aqui nem aparece). Nada de ler número por número: a tela mostra a álgebra inteira, a voz conversa (`docs/regra_narracao_tela_voz.md`).
Antes de gerar tudo, faça **uma amostra curta** de 3 trechos (um com "phi/ômega/téta", um com decimais "um vírgula cinquenta e um" e um com "um terço") e confira a pronúncia. Se algo sair estranho, relate com o trecho; não improvise grafia.

### 4.3 Sincronia (regras permanentes dos longos)
- **WAV contínuo:** a cena segue a voz; **nunca** silêncio inserido e **nunca** corte por âncora para encaixar a tela.
- Atraso de cada gatilho ≤ **0,2 s** (o preview tinha 0,00 s; mantenha). Se a voz ficar mais longa que a animação em algum trecho, **estenda a espera da tela**, não acelere a caneta.
- Cadência esperada ≈ 3 p/s; é só conferência. Reporte a duração real da voz e a diferença para 48:40.

---

## 5. Render, master, legenda e entrega (F5–F7)

- **1080p** pelo template (CRF 14 automático, H.264, yuv420p); nada de configurar CRF. Master = render com a voz colada **sem recompressão** (`videos/montar_master.py` ou o fluxo dos longos anteriores). Confira `crf=14.0` no stream (comando do `AGENTS.md`).
- Longo: **legenda `.srt` separada**, sem legendado embutido. Gere do texto e da temporização reais da voz; sem emojis.
- QA final do fechamento: os portões do §3 sobre o render final, mais: nenhum quadro com tinta fora do enquadramento; nada abaixo de y = −3,6 u; sem índices/`show_indices`/debug; áudio sem clipping, sem silêncio > 1,2 s fora das pausas previstas; duração do master = duração da voz ± 0,1 s.
- Entrega: `uv run python videos/entregar.py yt_0077` (ou o equivalente do registro de longos; ver `docs/entregas.md`); informe o caminho em `entregas/`. Série/EP/assunto: `FÍSICA II · EP. 05`, "Exercícios do módulo: movimento harmônico simples" (ficha). **Não** rode `limpar_rastro.py` nem apague nada: o Kaio aprova a versão antes.
- Capas: não gere (o Kaio faz no gerador de capas).

## 6. Restrições que continuam valendo
Sem efeito visual novo (rastro, brilho, sombra, partícula); 3D = camada Three.js ortográfica (nada de Blender, nada de câmera trabalhando); fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; conta inteira na tela; caneta glifo a glifo; sem rótulo de nível na tela e na fala; sem citar livro, autor ou vídeo anterior (só "no próximo vídeo" no S2).

## 7. Relatório (uma vez, no fim, em pt-BR)
Arquivos alterados; resultado de cada portão com os números; quadros do preview ao lado dos alvos v4; amostra de voz e pronúncia; duração real da voz e do master; `crf=` conferido; caminho da pasta em `entregas/`; custo por quadro da camada Three.js; o que faltou ou não pôde ser verificado. Depois **pare**: sem nova fase, sem publicação.
