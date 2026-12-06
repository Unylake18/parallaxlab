# HANDOFF FINAL · yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS (4 microcorreções + voz + sincronia + 1080p + entrega)

Autocontido. Longo horizontal 1920×1080, unidade `videos_longos/yt_0073_massa_mola_equacao_mhs/` (a que já tem o preview v3 aprovado). `yt_0073` e `EP. 01` são os números combinados com o Kaio; use-os. A narração é a **v1.5** (v1.4 + refino Gemini/GPT filtrado; o Kaio liberou a voz em 2026-11-29). Este handoff vence os handoffs v1, v2 e v3 e as avaliações onde divergirem; no resto (retícula, quadros-alvo, contas, cena a cena, cores, caneta, gatilhos de palco, G11/G12, QA) eles continuam valendo.

## 0. Como trabalhar
1. `git status --short`; preserve tudo. Descompacte o zip fora do repositório.
2. Arquivos do zip:
   - **`fisica2_21t1_narracao_v1_5.md` = TEXTO FINAL** (≈ 4.023 palavras ≈ 22:21 a 3 p/s; tags `[curious]`, `[thoughtful]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[excited]`, `[happy]`, `[short pause]`). Copie para a unidade como `narracao_final.md` e **não o edite**. **Negrito** = gatilho de coluna; `{{…}}` = gatilho de palco; ambos saem do texto antes de ir ao ElevenLabs. Matemática da fala conferida (sympy 77/77 da proposta; a v1.5 só trocou um contraexemplo, ver §4).
   - `fisica2_21t1_gatilhos_v1_5.md`: os **167 gatilhos literais** (115 de coluna + 52 de palco), **idênticos** aos da v1.4 (conferido por script). Nenhum `self.gat("…")` muda. A numeração desse arquivo é só a ordem no texto; vale o literal.
   - `fisica2_21t1_refino_v1_5_o_que_entrou.md`: o que mudou da v1.4 para a v1.5 (só leitura).
   - `avaliacao_preview_v3/` (M1–M4 com origem e `problemas_v3.jpg`), `fisica2_21t1_handoff_v3.md` (§0.2: tabela tela → âncora → alvo), v2 e v1 (base do que não muda), proposta v1.3, `verificacao/`, `padrao_fisica2/`.
   - `quadros_alvo_v3/` (21 alvos, `qa21_v3.py`) e `quadros_alvo_v2/` (trailer 02_01–02_12, `vinhetas_v2.py`).
3. Fases abertas: 4 microcorreções, conferência do texto, voz (ElevenLabs v4), sincronia, preview 540p com voz, render 1080p, QA completo, `.srt`, entrega. Não abertas: capa, publicação, branch, commit, push, mudanças em `template/`, `assets/`, `docs/`, `AGENTS.md`, `pyproject.toml`, `uv.lock` ou outras unidades.
4. **Fechado pelo Kaio:** o palco das bancadas **não** é ampliado (M5, "seguir sem ampliar"). Não mexa na escala de nenhuma bancada.

## 1. Fluxo (nesta ordem, sem encerrar a vez entre etapas)
1. **Correções de tela** (§3), renderizando só as cenas afetadas em 960×540 / 15 fps, conferindo cada aceite.
2. **Conferência do texto:** os 167 gatilhos de `fisica2_21t1_gatilhos_v1_5.md` têm de aparecer literalmente, na ordem, no `narracao_final.md` (115 em negrito, 52 entre `{{ }}`). Esperado 167/167. Se um sumiu ou mudou, **pare** e relate; não ajuste a fala. Nenhum trecho sem gatilho passa de 50 palavras (maior vão esperado: 44).
3. **Voz (skill `gerar-narracao`):** ElevenLabs v4, voz e modelo fixos do projeto (Dioke), **um WAV contínuo** (ou por lote, como nos outros longos), tags como no texto, nunca `[slowly]`. Gere direto, sem teste prévio para o Kaio ouvir. Se `docs/roteiro_voz_elevenlabs_v4.md` não aceitar uma tag, o doc vence: troque e registre. Sem silêncio inserido nem corte por âncora. **Pronúncia:** ω "ômega", **φ "phi" (nunca "fi")**, θ "téta", π "pi", letras latinas como a letra (x, v, a, T, k, m, A). Não há ξ neste vídeo. Se "phi" ou "ômega" saírem diferentes, relate (não edite o texto).
4. **Sincronia:** a cena segue a voz; atraso do gatilho ≤ 0,2 s nos 167; a animação nunca espera parada. O preview v3 (silencioso, 21:19,5) está provisório: a voz da v1.5 dura ≈ 1 min a mais; **reencaixe as esperas ao WAV** estendendo a escrita da caneta e o tempo de cada gesto dentro da sua âncora (escrita sem pressa). Os movimentos já existentes no palco (oscilações do B1-4, B3-3, S1 e a roda do S2) continuam rodando enquanto a fala segue. Nada de cortar fala, acelerar tela, pulso, tracer, brilho, efeito novo nem conteúdo novo: as frases novas da v1.5 são só fala. Q-VAZIO (nenhum trecho parado > 1,5 s) continua valendo com a voz.
5. **Preview 540p com voz** conferido por gatilho; depois **render 1080p** (CRF 14 automático por `template/qualidade.py`; confira `crf=14.0` no master).
6. **QA completo no fechamento** (§5).
7. **Legenda:** `.srt` separado (longo: sem legendado embutido). Capa só se o Kaio pedir.
8. **Entrega:** `uv run python videos/entregar.py yt_0073` e informe o caminho em `entregas/`. Depois da aprovação: `limpar_rastro.py` (simula; só `--apagar` se o Kaio mandar).

## 2. Paradas permitidas
1. `ELEVENLABS_API_KEY` ausente: peça ao Kaio; nunca grave a chave em arquivo, log ou relatório.
2. WAV acima do limite do serviço: pare e reporte.
3. Gatilho que some ou muda na conferência do texto: pare, não ajuste a fala.
4. Uma exigência do QA não fecha após duas tentativas: reporte qual e o número medido.
Qualquer outra dúvida: escolha a leitura mais provável, diga qual e siga.

## 3. As 4 microcorreções (tempos do preview v3 silencioso, ±3 s; com voz, localize pela cena)

**M1 · Moldura nasce antes do texto (A1 ≈ 2:36–2:42; R1 ≈ 3:09–3:18).**
- Erro: as caixas `ENSINO MÉDIO` e `ENSINO SUPERIOR` do A1 e o cartão grande do R1 aparecem **vazios** antes do primeiro termo. Quebra a regra "nada existe antes da vez".
- Fazer: o contorno de cada caixa e do cartão é traçado pela caneta **junto com o primeiro termo** que ele contém (mesmo gatilho, mesmo quadro de início), ou a caixa entra já com o conteúdo. Nada de moldura sozinha.
- Aceite: varredura quadro a quadro; em nenhum quadro existe contorno de caixa/cartão sem ao menos um glifo do conteúdo já iniciado dentro ou ao lado. Relate os tempos de nascimento da caixa e do primeiro glifo dos três casos. Ver `avaliacao_preview_v3/problemas_v3.jpg`, quadros 1 e 2.

**M2 · Quatro linhas encolhidas por escala (B2-3, B3-2, B4-2, B5-2).**
- Erro: o MathTex foi reduzido para caber (×0,86–0,91) e ficou menor que as vizinhas:
  - B2-3 `v(0) = −Aω sen φ = v₀ > 0 ⇒ … φ = −π/2` (×0,905);
  - B3-2 `T = 2π√(1,0/10) = … ≈ 1,99 s` (×0,864);
  - B4-2 `cos(θ + π/2) = cos θ cos(π/2) − sen θ sen(π/2)` (×0,893);
  - B5-2 `ω = √(98 000/1500) = √65,3 ≈ 8,08 rad/s` (×0,889).
- Fazer: cada uma vira **duas linhas**, no **mesmo gatilho**: a 2ª entra 0,6 s depois da 1ª (a caneta da 2ª começa 0,6 s depois do início da 1ª) e **as vagas seguintes da coluna descem uma vaga**. Quebre no último `=`, `⇒` ou `≈` que deixe as duas metades dentro de x ≤ 7,0 sem reduzir; a 2ª linha começa com o sinal. **Tamanho único de 27 pt em toda a coluna** (escala 1,0). Já foi feito assim nas contas do B3-2.6 e do B4-3.3: use-as como modelo.
- Aceite: em toda a coluna do vídeo, nenhuma linha com escala < 0,97 do tamanho padrão (lista em `escala_final.txt`); nenhuma linha passa de x = 7,0; Q-SOBRE ≥ 12 px depois das descidas; a coluna não invade o rodapé nem o cartão `ENSINO MÉDIO` do B2-3/B4-2 (x 4–7, y −3…−2).

**M3 · Troca de cena com dois títulos empilhados (B2-1 → B2-2, ≈ 9:03; B1-3 → B1-4, ≈ 6:51).**
- Erro: por alguns quadros o título antigo e o novo ficam sobrepostos, e sobra um fantasma do desenho anterior.
- Fazer: **corte seco no título**: o título antigo sai no quadro N, o novo entra no quadro N+1 (sem fade e sem cruzamento); todo o desenho da cena anterior sai no mesmo quadro N.
- Aceite: nenhum quadro com dois títulos, nem com resquício do desenho anterior, nas duas trocas; confira por diferença de quadros nos 10 quadros em torno de cada troca. Ver `problemas_v3.jpg`, quadros 3 e 4. Aplique a mesma regra a qualquer outra troca de cena em que o QA ache dois títulos.

**M4 · Trailer H2 com texto abaixo do piso de 19 pt.**
- Erro: 27 textos do trailer (vinhetas 02_01–02_12) ficam entre 11 e 16 pt, abaixo do piso G11. O Kaio decidiu **seguir com o trailer como está** (sem novo refino) e aplicar só o piso.
- Fazer: suba **todo** texto do trailer a **19 pt** (26 px de fonte a 1080p, maiúscula ≥ 18 px). Se não couber a menos de 0,5 u da borda ou sem sobrepor (≥ 12 px), quebre em duas linhas, sem abreviar. Lista de partida (tamanho no `vinhetas_v2.py`): nome do ato (15), `ENERGIA` (16), `A FORMA ANDA` (14), `A CONTA SÓ SOBE E DESCE` (14), `PONTOS BRANCOS: OS NÓS, ONDE A CORDA NÃO SE MEXE` (13), `FRENTES DE SOM DEIXADAS PARA TRÁS` (13), `EMPUXO` (15), `A ÁGUA EMPURRA MAIS ONDE É MAIS FUNDO` (14), `ÁREA` (11), `UM PONTO A CADA MESMO INTERVALO DE TEMPO` (12), `FRIO: DEVAGAR` / `QUENTE: RÁPIDO` (14), `APERTANDO RÁPIDO: O GÁS ESQUENTA` (14), `SEM ESQUENTAR (TRACEJADA)` (11), `FONTE QUENTE` / `FONTE FRIA` (16), `TRABALHO` (14), `SEMPRE SOBRA CALOR PERDIDO` (12), nomes dos materiais (15), `O CALOR FOGE RÁPIDO` / `DEVAGAR` (13), `OS DOIS NA MESMA TEMPERATURA` (15) e qualquer outro que o relatório de tamanhos achar. Só se **não houver jeito** após duas tentativas, e apenas para estes cinco rótulos que a fala do trailer já diz, é permitido removê-los: `UM PONTO A CADA MESMO INTERVALO DE TEMPO`, `PONTOS BRANCOS: OS NÓS, ONDE A CORDA NÃO SE MEXE`, `FRENTES DE SOM DEIXADAS PARA TRÁS`, `SEM ESQUENTAR (TRACEJADA)`, `A CONTA SÓ SOBE E DESCE`. Diga no relatório quais saíram. Os desenhos das vinhetas **não** mudam de tamanho nem de lugar.
- Aceite: `tamanho_final.txt` com 0 textos < 19 pt no vídeo inteiro (trailer incluído); Q-SOBRE ≥ 12 px nas 12 vinhetas; Q-ALVOS do trailer com desvio ≤ 0,1 u nos desenhos (os textos reposicionados ficam fora dessa comparação).

## 4. Conferência de leitura da voz (só escuta; não edite o texto)
- Pronúncia: "ômega", "phi", "téta" (aparece só como letra na tela), "dois pi raiz de m sobre k" (dois pi, raiz, m, sobre, k).
- B3-2: a v1.5 trocou "proporcional ao quadrado da posição" por "se crescesse com o **cubo** da posição, puxar mais longe já encurtaria o período" (F = −c·x² não é restauradora). Confira que a voz diz "cubo".
- B2-2: a v1.5 diz "o seno volta a ser cosseno, e cai o segundo ômega" (a segunda derivada na tela continua `−Aω² cos(ωt + φ)`).
- B3-3: "perto de um terço de segundo por ciclo" para 0,31 s.
- Nenhuma frase cita vídeo como existente; "No próximo vídeo" só no S2, sem a resposta do gancho.

## 5. QA completo (fechamento)
Gatilhos 167/167 (atraso máximo ≤ 0,2 s); FLASH por quadro 0; Q-VAZIO ≤ 1,5 s; Q-MARGEM x ≤ 7,0; Q-TAMANHO 0 textos < 19 pt (trailer incluído); Q-PAREDE (B3-2 ≥ 1 u; B5-1 folga mola–bloco 0); Q-SOBRE ≥ 12 px; Q-EFEITO 0; Q-PALCO e `mhs`: palco com movimento em toda janela de 0,5 s nas cenas de bancada; retícula (15 linhas, desvio ≤ 1 px); Q-ALVOS 21 + 12; quadro preto/vazio 0; PARADOS; `crf=14.0` no master; **mais os aceites de M1–M4**. Relatórios em `qa/`: `gatilhos_final`, `vazio_final`, `margem_final`, `tamanho_final`, `escala_final`, `sobre_final`, `palco_final`, `sincronia_final`.

## 6. O que NÃO mexer
Os 167 gatilhos e as ações de tela deles; a álgebra inteira e a caneta; as cenas aprovadas no v3 (C1–C11 e N1: B3-2 sem bloco na parede, B5-1 com cartão e mola encostada, S1 e S2 com palco vivo, B3-3 e B1-4 em movimento, minigráficos do B2-3 desde o início, lombada atrás do pneu); B4-1 e B4-2 (v adiantada de π/2); retícula; cores; fundo; cartão `ENSINO MÉDIO`; CTA; gancho da roda; escala das bancadas (M5 fechado). Nenhum efeito (pulso, brilho, rastro, partícula).

## 7. Relatório de entrega (obrigatório, uma vez)
Arquivos alterados; verificações e resultados (conferência 167/167, atraso máximo dos gatilhos, aceite numérico de M1–M4, QA completo com os números, `crf` do master); cenas Three.js: nenhuma; duração final da voz e do master; caminho do master, do `.srt` e da pasta em `entregas/`; quais rótulos do trailer foram removidos, se algum; limitações reais (inclusive o que não fechou). Pare ao entregar.
