# HANDOFF FINAL · yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância
## 11 correções de tela + voz da narração v1.2 + sincronia + 1080p + master + legenda + entrega

> Para o **Claude Code** no repositório. O Kaio avaliou o preview v3 (desenho, grade e 3D aprovados, "quase pronto", 11 microcorreções) e a narração passou pela 2ª rodada de refino (Gemini, filtrado). Esta é a rodada **final, tudo de uma vez**: correções, conferência dos lotes mexidos, voz, sincronia, 1080p, master, legenda e entrega.
> **Leia o `AGENTS.md` primeiro.** Onde este arquivo e o `AGENTS.md` divergirem, vale o `AGENTS.md`.
> **Precedência no zip:** este handoff > `handoff_v3` > `handoff_v2` > `handoff_v1` (geometria por âncora, contas, retícula e portões continuam valendo no que não mudou aqui). Alvos: **`quadros_alvo_v3/`** (os mesmos do preview v3 aprovado). Fala: **`fisica2_22t2_narracao_v1_2.md`** (substitui a v1.1; tela, coluna, gatilhos e matemática são os da proposta v1.1 e dos handoffs anteriores).
> **Número:** `yt_0079` · **FÍSICA II · EP. 07** (se o Kaio mudar, troque só o nome da pasta e a ficha).
> **Duração:** ≈ **18:12** de fala (3.276 palavras a 3 p/s, 23 âncoras, **112 gatilhos**, os mesmos do preview v3). Estimativa, não alvo. "Sempre completo": não corte âncora, não acelere a caneta, não tire degrau.
> Não faça commit, branch nem push, salvo se o Kaio pedir.

---

## 0. Estado inicial e TEMPO

1. `git status --short`; guarde a saída. Preserve tudo.
2. Reutilize `videos_longos/yt_0079_oscilador_forcado_ressonancia/`. **Não apague `renders/v1`, `v2` nem `v3`.** O preview v3 é a base: **não refaça o que não mudou**.
3. Descompacte este zip **fora** do repositório, sem executar nada dele. Copie para `referencia/` só o que faltar.
4. Padrão Física II: use o que existir em `assets/fisica2/`; senão, o fundo de `referencia/padrao_fisica2/fundo_oficial/`. Não altere arquivos globais.

**Tempo (o v2 levou 20 h; o v3 levou 1 h 35 min com estas regras, mantenha-as):**
- **Orçamento: 5 horas de relógio** do início ao zip (F1–F2 ≤ 1 h 30; voz ≤ 45 min; 1080p ≤ 1 h 30; master, legenda, QA e entrega ≤ 1 h). Registre em `renders/final/qa/cronometragem_final.txt` a hora de início e fim de cada passo. Comando acima de 30 min (1080p: 45 min) ou total acima de 5 h: **pare e escreva o estado** no relatório, não espere.
- **Não fique parado.** Faça, sem perguntar, tudo que este handoff autoriza. Só pergunte ao Kaio por algo que ele não cobre.
- **Primeiro os portões baratos**, depois a passada cara: passada seca (`SO_AUDITORIA=1`) e `still.py` das âncoras afetadas. **PA não é re-renderizado no preview de conferência.** Lotes independentes em **3 ao mesmo tempo** (`&` e `wait`).
- **Zip de avaliação ≤ 250 MB, sem cache** (sem `media_*`, `Tex`, PNG de quadro cheio, `.npy`, mp4 de lote). O master 1080p vai para `entregas/`, **não** para o zip: no zip vai um `master_540p_para_avaliar.mp4` (reencode CRF 23, só para o Kaio e o GPT conferirem). Escreva no relatório o MD5 do master e do 540p.

## 1. Ordem de trabalho (uma fase por vez, na mesma sessão, sem pedir confirmação entre elas)

| Fase | O que | Saída |
|---|---|---|
| F1 | 11 correções de tela do §2 + 2 ajustes de tela pedidos pela fala (§2.2) | cenas corrigidas |
| F2 | Preview 960×540 / 15 fps **só dos lotes mexidos** + montagem + emendas + QA do §3 | `qa/` e stills dos pontos alterados |
| F3 | Voz da narração v1.2 (§4): amostra de 4 trechos, depois a geração completa | WAV contínuo + marcas dos gatilhos |
| F4 | Sincronia: a tela segue a voz (§4.3) | tempos por gatilho |
| F5 | Render 1080p (CRF 14, automático pelo template) e master com a voz colada sem recompressão | master |
| F6 | Legenda `.srt` separada (longo: sem legendado embutido) | `.srt` |
| F7 | QA final (§5) e `uv run python videos/entregar.py yt_0079` (se não aceitar `yt_`, relate e entregue seguindo `docs/entregas.md`) | pasta em `entregas/` |

Se F2 reprovar algum portão, corrija **antes** de gastar voz. Se travar numa fase, pare nela e relate.

---

## 2. Correções de tela (F1)

### 2.1 As 11 microcorreções (medidas no preview v3, 540p; aceite medível)

| # | Âncora | O que mudar | Aceite |
|---|---|---|---|
| 1 | **B4-2** (≈ 752,9 s e 774 s do v3) | A equação `γ = b/2m = …` sai por cima do `x` do eixo (o painel subiu 0,3 u): afaste a equação do eixo (≥ 0,3 u). Depois que ela some, o valor **`γ = 0,40 s⁻¹` tem de continuar visível** (pequeno, no canto do painel ou na linha final). A legenda `REPOUSO / 10 cm / −5 cm` é cortada pelo cursor aos 774 s: ponha a legenda em **pílula escura opaca acima do cursor** (ou acima do painel). | nenhum texto cruzado por eixo ou cursor; `γ = 0,40 s⁻¹` presente do gatilho até o fim da âncora |
| 2 | **B3-4** | Os rótulos `k`, `v`, `F` colidem (`k v`, `vk`) quando o bloco chega perto da parede, porque seguem o bloco. **`F` e `v` ficam ao lado das setas; `k` num ponto fixo sobre a mola.** O balanço hoje só entra aos 650,8 s (14 s antes do fim da âncora) e com ≈ 130 px de largura (o alvo tem 4 u): **entre junto com a fala (≈ 625 s do v3, no gatilho do balanço) e no tamanho do alvo (4 u).** | rótulos separados ≥ 12 px em todo o movimento; balanço a 4 u ± 0,2; entra no gatilho |
| 3 | **B5-1** (874,7 s) | **Remova o ponteirinho** em ≈ (537, 95) do quadro 960×540 (≈ (1074, 190) em 1080p) que persiste. Os rótulos `150 rpm` e `420 rpm` ficam sobre a curva: afaste do traço (≥ 12 px) com **linha de chamada** ou pílula escura opaca. | nenhum objeto solto; rótulos fora do traço |
| 4 | **S1** (1015,9 s) | O cursor atravessa o `15,8 cm`: **pílula escura opaca no rótulo, acima do cursor.** Folga entre o eixo do A e o topo do δ: de ≈ 0,33 u para **0,5 u**. | linha do cursor não passa por texto; folga 0,5 u ± 0,05 |
| 5 | **B2-1 e B3-1** | A coluna da conta (x = 1,0) começa a ≈ 20 px da parede do cilindro (x = 0,6). **Passe a coluna para x = 1,4** onde houver bancada (B1-x, B2-1, B3-1, B3-4; confira cada cena). Se a linha mais larga passar da borda direita (≤ 7,6 u), quebre em sublinhas com o mesmo gatilho, sem encolher abaixo do portão 12. | ≥ 0,45 u entre a parede e a coluna; texto ≥ 24 px |
| 6 | **B2-3** | Os números 2 a 6 s do eixo ficam sob a curva e o tracejado do envelope. **Leve o eixo de tempo para a base do painel** (como nos B4) com números a 0,3 u. | números fora da curva e do tracejado |
| 7 | **B2-2** | A miniatura da bancada do alto toca a curva que sobe (≈ 195, 665 da prancha). Leve-a para onde a curva é plana (à esquerda do ponto). | ≥ 12 px entre miniatura e curva |
| 8 | **R1** (≈ 101–111,5 s e 116,5–122,5 s do v3) | Tela parada de 10,5 s e 6 s no cartão `COMO VOCÊ VIU NO ENSINO MÉDIO`. **Dê movimento que explica, sem efeito novo:** a onda do ícone oscilando e a seta de amplitude crescendo. Cada linha do cartão nasce no seu gatilho (caneta), nunca pronta. | nenhum trecho ≥ 6 s parado em R1 |
| 9 | **B1-1** | A tracejada do equilíbrio sobe até atravessar `k(D cos ωt − x)` e `−bẋ`. **Limite a linha à altura da bancada (≤ piso + 1,15 u).** | nenhum texto cruzado pela tracejada |
| 10 | **B1-3** (236 s) | O cursor atravessa os dois painéis e cruza o número `5` do eixo. **Cursor só no painel que está sendo lido; número com halo acima do cursor.** | nenhum número cortado pelo cursor |
| 11 | **B4-1** | O selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` encosta no `x_h` (< 10 px). **Desça o painel 0,2 u.** | ≥ 12 px entre selo e `x_h` |

### 2.2 Dois ajustes de tela pedidos pela fala nova
12. **B3-1:** a fala agora diz "Na tela, esse ângulo é o delta" logo depois do gatilho `ele pode estar atrasado de um ângulo qualquer, o atraso.` O **δ** (com o arco do ângulo) tem de estar visível nesse instante. Se hoje só aparece depois, antecipe-o para o gatilho (caneta).
13. **B3-5:** a fala diz "onde gama é o b sobre dois m, a medida do amortecimento". **`γ = b/2m` tem de estar legível** do gatilho `o pico fica na raiz de ômega zero ao quadrado menos duas vezes gama ao quadrado` em diante (selo pequeno junto ao gráfico, sem criar linha nova na coluna se não couber).

### 2.3 Do que não mexer
Origens e centros em cruzamentos, escalas, 1 u = 120 px a 1080p, bloco e bancada, cores por curva, a coluna (exceto o x do item 5), caneta no ritmo da fala, **112 gatilhos**. Taça (Three.js), máquina de lavar, ícones e eixos de tempo desenhados (portão 16) estão aprovados.

### 2.4 Liberdade de acabamento (pedido do Kaio: faça algo top e bonito)
Os alvos fixam o quê, onde e de que cor; o acabamento é seu. Fique à vontade para melhorar: o desenho dos objetos e ícones (carro, alto-falante, rádio, ponte, bancada, motor, máquina de lavar, balanço, taça), a espessura e a suavidade das curvas, o material e a parede do vidro da taça, o easing e a fluidez, e ajustes finos de posição de até **~0,3 u** para legibilidade. Vale também ligar a amplitude do desenho à altura do ponto na curva (a máquina vibrando mais no ponto de 150 rpm do que no de 30 rpm). **Travado:** a física e os números; origens e centros na retícula; a coluna; a paleta; os gatilhos; a conta inteira na caneta; e **nenhum efeito novo** (brilho, partícula, sombra, pulso, rastro, estilhaço, câmera passeando). Relate no fim o que melhorou.

---

## 3. QA da conferência (F2)

1. **Portões 1–17 do `handoff_v2`/`handoff_v3`** (retícula, gatilhos, caneta, conta inteira, dinâmica, gráficos, movimento, emendas, Three.js ≤ 2 px, selos, cores, tamanhos, alvos, nada riscado, grade, cursor × texto). **Os portões 12 e 14 têm de PASSAR.**
2. **Portão 18 (novo): 1080p** — textos ≥ 24 px (≥ 14 px nos tiques), folga ≥ 0,1 u (12 px) em todo rótulo, medidos nos stills nativos das cenas alteradas.
3. **Portão 19 (novo): tela parada** pelos **dois critérios** (o do Code e o de 2 fps do handoff v2): ≤ 6 % no total e **nenhum trecho ≥ 6 s fora título e CTA**. Entregue a lista de trechos ≥ 4 s.
4. Preview 540p **só dos lotes mexidos**: `PH` (nada muda, só confira o MD5), `PA` (não), `PB1` (B1-1, B1-3), `PB2` (B2-1, B2-2, B2-3), `PB3` (B3-1, B3-4, B3-5), `PB4` (B4-1, B4-2), `PB5` (B5-1) e `PS` (S1), mais **R1**. Emendas: deslocamento ≤ 1 px, `SOBREPOSIÇÃO NA EMENDA` = 0.
5. Antes/depois das 11 correções, quadro a quadro, nos instantes citados (prancha `antes_depois_final.jpg`). **Confira o MD5 do mp4 contra o v1, v2 e v3** e escreva os quatro no relatório.

---

## 4. Voz (F3 e F4)

Use a skill `gerar-narracao` e o `docs/roteiro_voz_elevenlabs_v4.md`: voz e modelo fixos do projeto (a voz do Kaio no ElevenLabs, modelo v4), tags `[ ]` em inglês, **só estas**: `[curious]`, `[thoughtful]`, `[thoughtful, emphatic]`, `[excited]`, `[happy]`, `[calm, satisfied]`, `[short pause]`. Se o ambiente não tiver a voz, relate e **pare na F2**; não troque de voz.

### 4.1 Texto
Texto = **`fisica2_22t2_narracao_v1_2.md`** (as 23 âncoras). Gatilhos = trechos em **negrito**, literais e na mesma ordem, **os mesmos 112 da v1.1**. Em relação à v1.1 a fala ganhou conversa e três pontos de conteúdo (L'Hôpital no B2-3, "o delta" no B3-1, gama definido e fim do pico no B3-5); a lista está em `referencia/fisica2_22t2_refino_v1_2_o_que_entrou.md`. Nas âncoras B1-2 e B4-2 a frase enfática virou **trecho próprio** (linha nova com tag própria), sem mudar o gatilho.

### 4.2 Pronúncia
Letras latinas como na tela; **θ = "téta"** (não aparece aqui); **φ = "phi"**; ω = "ômega"; λ = "lâmbda"; γ = "gama"; δ = "delta"; "decibéis". **Não pronunciar ξ.** Nada de ler número por número: a tela mostra a álgebra inteira, a voz conversa.
**Amostra antes da geração completa, 4 trechos:** (a) B2-3 com **"regra de L'Hôpital"** (se sair estranho, relate e use "regra de Lopital" só no texto da voz; não mude a tela); (b) B3-5 com "gama" e "ômega zero ao quadrado menos duas vezes gama ao quadrado"; (c) B2-3 ou B4-3 com "seis vírgula três centímetros por segundo" e "quinze vírgula oito centímetros"; (d) B3-3 com "delta" e "cento e setenta e seis graus". Confira a pronúncia; se algo sair errado, relate com o trecho e não improvise grafia.

### 4.3 Sincronia (regras permanentes dos longos)
- **WAV contínuo:** a cena segue a voz; **nunca** silêncio inserido e **nunca** corte por âncora para encaixar a tela.
- **Tempo de cada gatilho = o instante em que a voz diz aquela frase** (marcação por palavra da geração ou transcrição do WAV com timestamps por palavra casada com os gatilhos). A escrita de cada linha acompanha a fala daquele gatilho (±25 %). A cadência real pode diferir de 3 p/s; **reporte a duração real e a diferença para 18:12**.
- Atraso de cada gatilho ≤ **0,2 s**. Se a voz for mais longa que a animação, **estenda a espera da tela**, não acelere a caneta; se for mais curta, a caneta encolhe junto com a fala (nunca a linha pronta esperando).
- Em pausas longas de conversa o aparato refaz o movimento físico em loop (mesma solução). Nada de efeito novo.

---

## 5. Render, master, legenda e entrega (F5–F7)

- **1080p** pelo template (CRF 14 automático, H.264, yuv420p); nada de configurar CRF. Master = render com a voz colada **sem recompressão** (`videos/montar_master.py` ou o fluxo dos longos anteriores). Confira `crf=14.0` no stream (comando do `AGENTS.md`). Render em lotes paralelos (§0).
- Longo: **legenda `.srt` separada**, sem legendado embutido; gerada do texto e da temporização real da voz; sem emojis.
- QA final sobre o render final: os portões do §3 e mais: nenhum quadro com tinta fora do enquadramento; nada abaixo de y = −3,6 u; sem índices/debug; áudio sem clipping e sem silêncio > 1,2 s fora das pausas previstas; duração do master = duração da voz ± 0,1 s; `FLASH POR QUADRO` = 0; 112/112 gatilhos.
- Entrega: `uv run python videos/entregar.py yt_0079`; informe o caminho em `entregas/`. Série/EP/assunto: `FÍSICA II · EP. 07`, "Oscilador forçado, transiente e ressonância". **Não** rode `limpar_rastro.py`: o Kaio aprova a versão antes. Capas: não gere.

## 6. Restrições que continuam valendo
Sem efeito visual novo; 3D = camada Three.js (ortográfica nos aparatos, perspectiva só na taça; nada de Blender); fundo "fio de luz" nº 43; nada abaixo de y = −3,6 u; conta inteira na tela; caneta glifo a glifo; **sem numeração interna** ("2.2", "T2", "yt_") na tela, na fala e na ficha pública; sem rótulo de nível; sem citar livro, autor nem vídeo não publicado (só "No próximo vídeo", no S2, como já escrito); 1 u = 120 px a 1080p (x_m = (x_px − 960)/120; y_m = (540 − y_px)/120).

## 7. Relatório (uma vez, no fim, em pt-BR)
Abra com **uma linha de tempo total e por etapa** e o que passou do orçamento. Depois: arquivos alterados; resultado de cada portão (1–19) com os números; antes/depois das 13 correções; amostra de voz e pronúncia (L'Hôpital); duração real da voz e do master (e a diferença para 18:12); os quatro MD5; `crf=` conferido; caminho em `entregas/`; custo por quadro da camada Three.js; o que melhorou na liberdade de acabamento; o que faltou ou não pôde ser verificado. Depois **pare**: sem nova fase, sem publicação.
