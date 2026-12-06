# HANDOFF FINAL · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais
## 7 microcorreções + voz da narração v1.1 + sincronia + 1080p + master + legenda + entrega

> Para o **Claude Code** no repositório. O Kaio avaliou o preview v2 ("quase pronto"; desenho aprovado, 7 microcorreções em `referencia/fisica2_23t1_avaliacao_preview_v2.md`) e a narração v1.1 já passou pelo refino do Gemini (filtrado). Rodada **final, tudo de uma vez**.
> **Leia o `AGENTS.md` primeiro.** Onde divergir deste arquivo, vale o `AGENTS.md`.
> **Precedência:** este handoff > `handoff_v2` (§2: correções do preview) > `handoff_v1_1` (geometria, textos, contas, gatilhos, paleta, QA). Fala: **`fisica2_23t1_narracao_v1_1.md`** (118 gatilhos, os mesmos do preview v2; ≈ 3.303 palavras ≈ 18:21 a 3 p/s).
> **Número:** `yt_0082` · **FÍSICA II · EP. 10** (provisório: se o Kaio mudar, troque só nome da pasta e ficha).
> "Sempre completo": não corte âncora, não acelere a caneta, não tire degrau. Sem commit, branch nem push, salvo se o Kaio pedir.

## 0. Estado inicial
1. `git status --short`; preserve tudo.
2. Reutilize `videos_longos/yt_0082_osciladores_acoplados_modos_normais/`. O preview v2 (`renders/v2/`) é a base: **não refaça o que não mudou**; não apague `renders/v1` nem `renders/v2`.
3. Descompacte este zip **fora** do repositório e copie para `referencia/` só o que faltar.

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação entre elas)
| Fase | O que | Saída |
|---|---|---|
| F1 | 7 microcorreções do §2 | cenas corrigidas |
| F2 | Preview 960×540/15 fps **só dos lotes mexidos** (B1-3, B2-4, B4-2, B4-3, B4-4, B4-5, S2) + `montar` + `qa_emendas82.py` + QA do §3 | `qa/` e stills 1080p |
| F3 | Voz da narração v1.1 (§4): amostra de 3 trechos, depois geração completa | WAV contínuo + marcas |
| F4 | Sincronia: a tela segue a voz (§4.3) | tempos por gatilho |
| F5 | Render 1080p (CRF 14 automático) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final e `uv run python videos/entregar.py yt_0082` (se não aceitar, relate e entregue manualmente por `docs/entregas.md`) | pasta em `entregas/` |

Se F2 reprovar, corrija **antes** de gastar voz. Se travar numa fase, pare e relate.

## 2. Microcorreções (F1) — aceite medível
1. **B4-4 (≈ 942–981 s):** rótulos "q₁ (1, 1)" e "q₂ (1, −1)" ≥ 12 px de qualquer seta, ponto branco, curva e um do outro, do lado de fora do ângulo das duas setas. Quando as duas setas ficarem menores que 1 u (perto da origem), os rótulos saem (apagar) e voltam quando as setas crescem. Aceite: Q-SOBRE-SETA ≥ 12 px em todos os quadros (hoje −1 px).
2. **B4-3 (≈ 891–929 s):** "+" e "=" brancos, 32 px, no começo do rótulo da linha ("+ MODO 2 · 2 cm · EM OPOSIÇÃO", "= SOMA · A BANCADA DE VERDADE"), fora da parede hachurada; números das setas ("4 cm", "2 cm", "−2 cm", "6 cm") ≥ 14 px do título da linha e da seta. Aceite: nenhum texto a menos de 12 px de outro.
3. **B4-5 (≈ 985–1047 s):** translação da molécula ≥ 1 u (120 px) em ida e volta suave a cada ≈ 10 s, **no sentido das setas** (hoje ≈ 9 px e para o lado errado); centro da molécula em y = −1 (aproveita a metade de baixo); resto igual. Aceite: deslocamento medido por script ≥ 100 px entre os extremos; nenhum trecho ≥ 6 s parado.
4. **B2-4 (≈ 524–574 s):** chaves de T₁ e T₂ exatamente nas cristas (erro ≤ 3 px a 1080p; hoje 6 px na 1ª crista de q₁); "T₂ ≈ 0,785 s" ≥ 12 px da curva de q₂.
5. **B1-3 (≈ 241–279 s):** setas +κ(x₂−x₁) e −κ(x₂−x₁) afastadas para 36 px (y = −1,35 e −1,65), mantendo o mesmo comprimento (Q-PAR ≤ 1 px).
6. **B4-2 (≈ 852–891 s):** descer o piso da bancada para y = 0 só nesta cena (origem inteira; a emenda continua sem sobreposição) e usar a folga para as setas de x₁₀/x₂₀. Sem elemento novo.
7. **S2 (≈ 1093 s):** a etiqueta "1 u = 1,25 s" só depois dos eixos completos, ≥ 12 px do "t". Nada mais muda.

### 2.1 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Além das 7 correções, você pode refinar o que quiser dentro destes limites: física, retícula (1 u = 120 px), paleta e gatilhos travados; **nenhum efeito novo** (sem partícula, brilho, sombra, 3D); pode ajustar espessuras, espaçamentos, easings, alinhamento fino de rótulos. Se mexer em algo além do §2, **liste no relatório**; se exigir mudar física, texto ou tempo de gatilho, não faça e avise.

## 3. QA da conferência (F2)
1. Os 12 portões do preview v2 (retícula, gatilhos, caneta, conta inteira, dinâmica, gráficos, movimento, emendas, ponte, cores, tamanhos, alvos) + Q-PARADO, Q-SOMA, Q-ESPIRA, Q-CRISTA, Q-PAR, Q-SOBRE-SETA.
2. **Novo: 1080p** — textos ≥ 14 px e folga ≥ 12 px em todo rótulo, medidos nos stills nativos dos pontos alterados.
3. Tela parada: nenhum trecho ≥ 6 s (exceto leitura de álgebra ≤ 4 s e CTA); Q-VAZIO ≤ 0,5 s.
4. Pranchas ±0,5 s nas emendas dos lotes mexidos e quadros antes/depois por correção.

## 4. Voz (F3 e F4)
Use a skill `gerar-narracao` e `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags `[ ]` em inglês, uma por trecho, **só** `[curious]`, `[thoughtful]`, `[thoughtful, emphatic]`, `[excited]`, `[happy]`, `[calm, satisfied]`, `[short pause]`. Se o ambiente não tiver a voz, relate e **pare na F2**; não substitua por outra.

### 4.1 Texto
Texto = `referencia/fisica2_23t1_narracao_v1_1.md` (todas as âncoras). Gatilhos = trechos em **negrito**, literais e na mesma ordem (**118**, os do preview v2).

### 4.2 Pronúncia
Letras latinas como na tela; **θ = "téta"**; **φ = "phi"** (não "fi"); ω = "ômega"; κ = "capa"/"kapa" só se a narração já escrever assim (siga o texto); γ = "gama"; "decibéis". **Não pronunciar ξ** (não aparece). Nada de ler número por número: a tela mostra a álgebra inteira, a voz conversa (`docs/regra_narracao_tela_voz.md`). Amostra de 3 trechos antes de gerar tudo: (a) um com "ômega um / ômega dois"; (b) um com decimais ("zero vírgula cinquenta", "oito vírgula zero"); (c) o trecho do Ar₂ ("oito vezes dez à décima primeira hertz"). Se algo sair estranho, relate o trecho; não improvise grafia.

### 4.3 Sincronia (regras permanentes dos longos)
- **WAV contínuo:** a cena segue a voz; nunca silêncio inserido nem corte por âncora.
- Tempo de cada gatilho = o instante em que a voz diz aquela frase (marcação por palavra ou transcrição com timestamps). Duração da escrita de cada linha acompanha a fala (±25 %). **Reporte a duração real e a diferença para ≈ 18:21.**
- Atraso de cada gatilho ≤ 0,2 s. Voz mais longa que a animação: estender a espera da tela (os loops físicos da bancada continuam), nunca acelerar a caneta. Voz mais curta: a caneta encolhe junto.

## 5. Render, master, legenda e entrega (F5–F7)
- 1080p pelo template (CRF 14 automático). Master = render com a voz colada sem recompressão; confira `crf=14.0` (comando do `AGENTS.md`).
- Longo: legenda `.srt` separada, sem emojis, gerada da temporização real; sem legendado embutido.
- QA final: portões do §3 sobre o render final, mais nenhum quadro com tinta fora do enquadramento, nada abaixo de y = −3,6 u, sem debug/índices, áudio sem clipping e sem silêncio > 1,2 s fora das pausas previstas, duração do master = duração da voz ± 0,1 s, `FLASH POR QUADRO` = 0.
- Entrega: `uv run python videos/entregar.py yt_0082`; informe o caminho em `entregas/`. Série/EP/assunto: "FÍSICA II · EP. 10", "Dois osciladores acoplados e modos normais". **Não** rode `limpar_rastro.py` nem apague nada: o Kaio aprova antes. Não gere capa.

## 6. Restrições que continuam valendo
Sem efeito visual novo; sem Three.js neste vídeo; fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; conta inteira na tela; caneta glifo a glifo; sem numeração interna ("2.3" e afins) na tela, na fala e na ficha pública; sem citar livro, autor ou vídeo não publicado (só "no próximo vídeo", no S2, na forma já escrita); 1 u = 120 px a 1080p.

## 7. Relatório (uma vez, no fim, em pt-BR)
Arquivos alterados; resultado de cada portão com números; quadros antes/depois das 7 correções; amostra de voz e pronúncia; duração real da voz e do master (e diferença para ≈ 18:21); `crf=` conferido; caminho em `entregas/`; o que foi melhorado na liberdade de acabamento; o que faltou ou não pôde ser verificado. Depois **pare**: sem nova fase, sem publicação.
