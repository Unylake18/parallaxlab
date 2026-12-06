# HANDOFF FINAL · yt_0074 · FÍSICA II · EP. 02 · Energia, fase e superposição de MHS (sobras do v3 + voz + sincronia + 1080p + entrega)

Autocontido. Longo horizontal 1920×1080, unidade `videos_longos/yt_0074_energia_fase_superposicao_mhs/` (a que já tem o preview v3 aprovado pelo Kaio em 2026-11-29). `yt_0074` e `EP. 02` são os números combinados; use-os. A narração é a **v1.2** (v1.1 + refino Gemini filtrado; o Kaio liberou a voz em 2026-11-29). Este handoff vence os handoffs v1, v2 e v3 e as avaliações onde divergirem; no resto (retícula, quadros-alvo, contas, cena a cena, cores, caneta, Three.js, QA) eles continuam valendo.

## 0. Como trabalhar
1. `git status --short`; preserve tudo. Descompacte o zip fora do repositório, sem executar nada do pacote.
2. Arquivos do zip:
   - **`fisica2_21t2_narracao_v1_2.md` = TEXTO FINAL** (4.405 palavras ≈ 24:30 a 3 p/s; 116 gatilhos). Copie para a unidade como `narracao_final.md` e **não o edite**. **Negrito** = gatilho; ele sai do texto (e os cabeçalhos `###`, a tabela e as notas também) antes de ir ao ElevenLabs. Tags permitidas: `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[calm]`, `[calm, satisfied]`, `[happy]`, `[excited]`, `[short pause]`.
   - `fisica2_21t2_gatilhos_v1_2.md`: os **116 gatilhos literais**, na ordem. São idênticos aos da v1.1, **exceto o R1.5** (agora "hoje a gente vai deduzir as três últimas"; era "...as quatro"). Troque esse texto no `self.gat` do R1. A ação de tela do R1.5 não muda (o cartão de 4 itens continua, só 3 recebem ✓).
   - `fisica2_21t2_refino_v1_2_o_que_entrou.md`: o que mudou da v1.1 para a v1.2 (só leitura).
   - Tudo o que valia antes: `fisica2_21t2_handoff_v1.md` (§0.2 regras, §4 gestos e alvos, §5 contas, §6 portões), avaliação v1/v2 (`..._v1_e_handoff_v2.md`, `..._v2_e_handoff_v3.md`), proposta v1.1, `verificacao/`, `quadros_alvo_v2/` (e v1 para os 18 alvos iguais).
3. Fases abertas: sobras de tela (§3), conferência do texto, voz (ElevenLabs v4), sincronia, preview 540p com voz, render 1080p, QA completo, `.srt`, entrega. Não abertas: capa, publicação, branch, commit, push, mudanças em `template/`, `assets/`, `docs/`, `AGENTS.md`, `pyproject.toml`, `uv.lock` ou outras unidades.

## 1. Fluxo (nesta ordem, sem encerrar a vez entre etapas)
1. **Sobras de tela** (§3), re-renderizando só as cenas afetadas em 960×540 / 15 fps.
2. **Conferência do texto:** os 116 gatilhos de `fisica2_21t2_gatilhos_v1_2.md` aparecem literalmente, na ordem, no `narracao_final.md` (116/116). Se um sumiu ou mudou, **pare** e relate; não ajuste a fala. Intervalo entre gatilhos consecutivos de uma âncora: 5 a 40 palavras (já conferido; relate o maior).
3. **Voz (skill `gerar-narracao`):** ElevenLabs v4, voz e modelo fixos do projeto (Dioke), **um WAV contínuo** (ou por lote, como nos outros longos), tags como no texto, nunca `[slowly]`. Gere direto, sem teste prévio para o Kaio ouvir. Se `docs/roteiro_voz_elevenlabs_v4.md` não aceitar uma tag, o doc vence: troque e registre. Sem silêncio inserido nem corte por âncora. **Pronúncia:** ω "ômega", **φ "phi" (nunca "fi")**, δ "delta", θ "téta", π "pi", Δφ "delta phi", letras latinas como a letra (x, v, a, T, k, m, A); nunca soltar A, a, K, U ou E como letra avulsa. Não há ξ neste vídeo. Se "phi" ou "ômega" saírem diferentes, relate (não edite o texto).
4. **Sincronia:** a cena segue a voz; atraso do gatilho ≤ 0,2 s nos 116; a animação nunca espera parada. O preview v3 silencioso (22:20,3) está provisório: a voz da v1.2 dura ≈ 24:30 de fala, ≈ 2 min a mais. **Reencaixe as esperas ao WAV**, estendendo a escrita da caneta e o tempo de cada gesto dentro da sua âncora (escrita sem pressa); o tempo extra recebe movimento contínuo conforme o §3b (pedido do Kaio). Nada de cortar fala, acelerar tela, pulso, tracer, brilho, efeito novo nem conteúdo novo: as frases novas da v1.2 são só fala. Nenhuma tela vazia nem estática enquanto a fala descreve algo que ainda não está nela (a fala cobre só o que já está na tela).
5. **Preview 540p com voz** conferido por gatilho; depois **render 1080p** (CRF 14 automático por `template/qualidade.py`; confira `crf=14.0` no master). Hélice e harmonógrafo: re-renderize os quadros Three.js em 1920×1080 com a mesma câmera e re-meça o alinhamento.
6. **QA completo no fechamento** (§5).
7. **Legenda:** `.srt` separado (longo: sem legendado embutido). Capa só se o Kaio pedir.
8. **Entrega:** `uv run python videos/entregar.py yt_0074` e informe o caminho em `entregas/`. Depois da aprovação: `limpar_rastro.py` (simula; só `--apagar` se o Kaio mandar).

## 2. Paradas permitidas
1. `ELEVENLABS_API_KEY` ausente: peça ao Kaio; nunca grave a chave em arquivo, log ou relatório.
2. WAV acima do limite do serviço: pare e reporte.
3. Gatilho que some ou muda na conferência do texto: pare, não ajuste a fala.
4. Uma exigência do QA não fecha após duas tentativas: reporte qual e o número medido.
Qualquer outra dúvida: escolha a leitura mais provável, diga qual e siga.

## 3. Sobras de tela (poucas; o v3 foi aprovado)
**S1 · Harmonógrafo, papel e mesa (B3-6).** O v3 fechou M1/M2, mas o Claude Code reaproveitou o relatório do v2 em alguns portões. Confira no quadro final do harmonógrafo (câmera de cima) que (a) a mesa é só contorno fino (≈ 1,6 px) e o papel é claro translúcido como em `quadros_alvo_v2/23_…` (nenhum retângulo preenchido opaco), (b) só **uma** vertical no quadro (a guia da caneta em x = 0), (c) papel só em x e caneta só em y. Se algo divergir, corrija; se estiver certo, diga "conferido".
**S2 · Alinhamento 3D re-medido no master.** `threejs_alinhamento_final.txt`: hélice (rastro × cosseno do Manim) e harmonógrafo (figura × 2D), ambos ≤ 2 px a 1080p, medidos sobre os quadros finais com os rótulos presos pelo `timeline.json`. (No v3 o relatório do alinhamento foi o do v2.)
**S3 · Estáticas > 8 s (M7 do v3).** Com a voz, confirme que a fala de cada trecho cobre o que está na tela; relate os trechos estáticos > 8 s depois do reencaixe (o CTA é a exceção).
Fora isso, só o dinamismo do §3b muda na tela.

## 3b. Dinamismo no tempo extra (pedido do Kaio em 2026-11-29: "animações mexendo, tela não pode ficar muito parada")
A v1.2 trouxe ≈ 2 min de fala a mais. **Todo o tempo extra deve ter movimento na tela**, sem conteúdo novo e sem efeito. Regras:
1. **Permitido (movimento que explica a física que a fala está dizendo):**
   - o oscilador da cena **continua oscilando**, em loop com a fase contínua (nunca reinicia nem pula), enquanto a fala segue: blocos, mola, barra K/U, cursor nos gráficos de energia, ponto do plano de fase, ponteiros/fasores girando, pêndulo de referência;
   - **a barra de energia, o segmento do gráfico, o cursor e a sombra andam juntos com o bloco, no mesmo quadro** (sincronia portão 8);
   - ponteiros de fase **giram devagar** quando a fala fala de fase (B2-2 a B2-6, B3-1 a B3-5), no ritmo do ω da cena;
   - a hélice (B2-4) e o harmonógrafo (B3-6) **continuam girando/desenhando** durante a fala extra: B2-4 repete o giro de câmera de ida e volta suave até o quadro da transição (parada oblíqua de 3 s e vista lateral final mantidas); B3-6 continua traçando a figura e depois alterna razões 1:2, 2:3, com δ variando devagar;
   - as setas e vetores da cena (F, v, a) acompanham o bloco em escala fixa;
   - a escrita da caneta mais lenta e contínua (já prevista no §1.4).
2. **Proibido:** pulso, brilho, rastro novo, partícula, sombra, zoom, câmera tremida, novo objeto, novo texto ou fórmula, cor nova, mudança de escala das cenas. Nada que o preview v3 aprovado não tenha.
3. **Por âncora (o que mexe quando a fala se estende):**
   - **H1/A1:** pino, sombra e blocos do gancho em loop; no A1, os dois blocos (ensino médio e superior) oscilam.
   - **R1:** o bloco do cartão oscila pequeno ao lado; os três ✓ já são eventos.
   - **B1-1 a B1-7:** bloco oscila entre −A e +A, com barra K/U, cursor e gráfico de U(x) acompanhando; B1-1 repete a puxada até 1,5 u e a volta; B1-3 e B1-4 com v e a (setas) variando; B1-5 com o cursor varrendo o gráfico K e U sem parar; B1-6 com o bloco passando por A/√2 e a barra K = U se cruzando.
   - **B2-1 a B2-3:** bloco largando de x₀ com v₀ e oscilando com a amplitude nova (2,5 cm); no B2-3, Q girando no círculo com a sombra e o bloco juntos, e a calculadora/quadrante parados só enquanto a conta é escrita.
   - **B2-4:** ver acima (hélice).
   - **B2-5:** ponto do plano de fase percorrendo a elipse/círculo no sentido horário, com o bloco ao lado.
   - **B2-6:** os dois blocos oscilando com Δφ constante (em fase, quadratura, oposição), fasores girando juntos.
   - **B3-1 a B3-3:** fasores somando, o triângulo de fasores girando rígido, e a resultante pulsando no gráfico, na batida, como o estado da fala.
   - **B3-4/B3-5:** o ponto da trajetória (Lissajous) percorrendo a curva continuamente, com as duas projeções.
   - **B3-6 e S1/S2:** harmonógrafo traçando; massa no fio do S2 oscilando.
4. **Aceite:** em toda janela de 1,0 s do vídeo final (exceto os 3 s de câmera parada oblíqua da hélice, o CTA e o instante exato de cada escrita de linha), há ao menos um elemento de física se movendo além da caneta. Relate em `paradas_final.txt` as janelas de 1 s com tela estática e justifique cada uma. Nada de movimento "para encher": se não houver o que mover, diga e deixe como está.

## 4. Conferência de leitura da voz (só escuta; não edite o texto)
- R1: "Hoje a gente vai deduzir as três últimas" (a primeira, energia cinética, o aluno já conhece da Física I).
- Pronúncia: "ômega", "phi", "delta", "téta"; π como "pi"; nunca "fi".
- B1-6: "amplitude dividida por raiz de dois" e "um vírgula quarenta e um centímetro" (a conta K = U).
- B2-2: a tangente vale menos quatro terços (o mesmo valor de 127°), e a fala explica por que a calculadora engana.
- B3-3: "o ouvido sente a intensidade, não o sinal": som some só com amplitudes iguais em oposição.
- Nenhuma frase cita vídeo como existente; só "no módulo seguinte" no S2, sem a resposta do gancho.

## 5. QA completo (fechamento)
Os 16 portões do `fisica2_21t2_handoff_v1.md` §6, mais: gatilhos 116/116 (atraso máx. ≤ 0,2 s); FLASH por quadro 0; nenhum trecho vazio; retícula (desvio ≤ 1 px; origens em cruzamentos); sobreposição ≥ 12 px; MHS ≤ 1 px (posição de cada bloco = A cos(ωt+φ) a cada quadro); alinhamento 3D ≤ 2 px; emendas ≤ 1 px; `crf=14.0` no master. Relatórios em `renders/final/qa/`: `gatilhos_final`, `grade_final`, `sobreposicao_final`, `tamanhos_final`, `sincronia_final`, `mhs_final`, `threejs_alinhamento_final`, `paradas_final`, `emendas_final`.

## 6. O que NÃO mexer
Os 116 gatilhos e as ações de tela deles; a álgebra inteira e a caneta; todas as cenas aprovadas no v3 (H1, A1, R1, B1-1 a B2-6, B3-1 a B3-5, S1, S2); a hélice (câmera oblíqua parada 3 s, parede, T chave); o cartão ENSINO MÉDIO/✓; cores; fundo 43 "fio de luz"; retícula; ordem PH → PA → PB1 → PB2 → PB3 → PS. Nenhum efeito (pulso, brilho, rastro, partícula); o §3b só autoriza movimento contínuo da própria física.

## 7. Relatório de entrega (obrigatório, uma vez)
Arquivos alterados; verificações e resultados (conferência 116/116, atraso máximo, S1–S3, QA completo com os números, `crf` do master); **cenas Three.js:** as duas, resolução, custo por quadro, alinhamento medido (px) e o que faltou; duração final da voz e do master; caminho do master, do `.srt` e da pasta em `entregas/`; limitações reais (inclusive o que não fechou). Pare ao entregar.
