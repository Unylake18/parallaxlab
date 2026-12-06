# yt_0075 · FÍSICA II · EP. 03 · Pêndulos: simples, físico e de torção · HANDOFF FINAL (microajustes + voz + sincronia + 1080p + entrega)

Autocontido. Longo horizontal 1920×1080, unidade `videos_longos/yt_0075_pendulos_simples_fisico_torcao/` (já existe, com o preview v3). Número `yt_0075` e série/EP (FÍSICA II · EP. 03) confirmados pelo Kaio em 2026-11-29. A narração é a **v1.2** (v1.1 + refino filtrado; o Kaio liberou a voz em 2026-11-29). Este handoff vence os handoffs v1 a v3 e as avaliações onde divergirem; no resto, valem eles.

## 0. Como trabalhar
1. `git status --short`; preserve tudo. Descompacte o zip fora do repositório.
2. Arquivos do zip:
   - **`fisica2_21t3_narracao_v1_2.md` = TEXTO FINAL** (≈ 4.066 palavras ≈ 22:34 a 3 palavras/s, 92 gatilhos em negrito). Copie para a unidade como `narracao_final.md` e **não o edite**. A física da fala foi relida contra a proposta e a verificação (58/58): sem erro.
   - `fisica2_21t3_gatilhos_v1_2.md`: lista numerada dos 92 gatilhos literais; o único alterado em relação ao preview v3 está marcado (§3.0).
   - `fisica2_21t3_refino_filtrado.md` (o que mudou da v1.1 para a v1.2 e por quê; só leitura).
   - `fisica2_21t3_pendulos_proposta_v1_1.md` (contas, storyboard, ficha), `verificacao/`, `fisica2_21t3_handoff_v1.md`, `fisica2_21t3_handoff_v2_correcoes.md`, `fisica2_21t3_handoff_v3_microcorrecoes.md`, `avaliacao_preview_v1.md`, `_v2.md`, `_v3.md`, `quadros_alvo_v1/` (alvos v2 e `three/`), `padrao_fisica2/`.
3. Fases abertas: microajustes, conferência do texto, voz (ElevenLabs v4), sincronia, preview 540p com voz, render 1080p, QA completo, `.srt`, entrega. Não abertas: capa, publicação, branch, commit, push, mudanças em `template/`, `assets/`, `docs/`, `AGENTS.md`, `pyproject.toml`, `uv.lock` ou outras unidades.

## 1. Fluxo (nesta ordem, sem encerrar a vez entre etapas)
1. **Microajustes de tela** (§3), renderizando só as cenas afetadas em 960×540/15 fps, conferindo cada aceite.
2. **Conferência do texto:** os negritos do `narracao_final.md` têm de ser exatamente os 92 de `fisica2_21t3_gatilhos_v1_2.md`, na ordem. Esperado: 92/92. Se um gatilho sumiu ou mudou, **pare** e relate; não ajuste a fala.
3. **Gatilhos da animação:** atualize o `self.gat("…")` do gatilho alterado (§3.0); os outros 91 continuam como no preview v3 (92/92, dentro de ±0,2 s). Nenhuma ação de tela muda por causa da voz.
4. **Voz (skill `gerar-narracao`):** ElevenLabs v4, voz e modelo fixos do projeto (Dioke), **gere direto, sem teste prévio**, **um WAV contínuo** (ou por lote, como nos outros longos), tags de áudio como no texto, nunca `[slowly]`. Tags usadas: `[curious]`, `[thoughtful]`, `[thoughtful, emphatic]`, `[calm, satisfied]`, `[excited]`, `[happy]`, `[short pause]`. Se `docs/roteiro_voz_elevenlabs_v4.md` não aceitar uma, o doc vence e você relata qual trocou. Pronúncia: θ "téta"; ω "ômega"; φ "phi"; letras só como estão no texto (já escrito).
5. **Sincronia:** a cena segue a voz (WAV contínuo, nunca silêncio inserido nem corte por âncora); atraso do gatilho ≤ 0,2 s nos 92; a animação nunca espera parada. As durações do preview v3 (silencioso, 20:33,3) são provisórias: reencaixe as esperas ao WAV (a narração dá ≈ 22:30, ≈ 2 min a mais que o preview; isso é esperado e **não** se corta: "sempre completo"); nada de acelerar tela. Sem pulso, tracer nem palco vivo. Q-VAZIO ≤ 0,5 s também com a voz mais longa: onde a fala crescer, a coluna/aparato continua em movimento (o aparato oscila; a coluna escreve), sem tela vazia.
6. **Preview 540p com voz** conferido por gatilho; depois **render 1080p** (CRF 14 automático por `template/qualidade.py`; confira `crf=14.0` no master).
7. **QA completo no fechamento:** os do v3 (15 portões do `resumo_portoes`, incluindo texto mínimo ≥ 16,7 px) **mais os do §3**.
8. **Legenda:** `.srt` separado (longo: sem legendado embutido). Capa só se o Kaio pedir.
9. **Entrega:** `uv run python videos/entregar.py yt_0075` e informe o caminho em `entregas/`. Depois da aprovação: `limpar_rastro.py` (simula; só `--apagar` se ele mandar).

## 2. Paradas permitidas
1. `ELEVENLABS_API_KEY` ausente na sessão: peça ao Kaio; nunca grave a chave em arquivo, log ou relatório.
2. WAV acima do limite do serviço: pare e reporte.
3. Gatilho que some ou muda na conferência do texto: pare, não ajuste a fala.
4. Uma exigência do QA não fecha após duas tentativas: reporte qual e o número medido.
Qualquer outra dúvida: escolha a leitura mais provável, diga qual e siga.

## 3. Microajustes de tela, com aceite medido (px de 1920×1080; 1 u = 120 px)

### 3.0 Gatilho alterado pela v1.2 (só trocar o texto do `self.gat`; a ação de tela é a mesma)
| Âncora | Antes (v1.1) | Agora (v1.2) |
|---|---|---|
| B2-2 | …vezes o cosseno de ômega t mais phi. | …vezes o cosseno de ômega vezes o tempo mais phi. |
A linha da coluna que o gatilho acende não muda (θ = θ₀ cos(ωt + φ) continua na tela).

### 3.1 Cinco ajustes (tempos do preview v3)
1. **Torção, B5-1 (≈ 16:20 a 17:20):** o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` cobre a barra do suporte. Mover o selo para o centro **x = +3,0 u, y = +3,05 u** (sobre a coluna direita, acima da primeira linha em y = 2,5). *Aceite:* ≥ 12 px de qualquer suporte, fio ou texto, medido em pixel.
2. **Torção, B5-1 (≈ 16:20 a 17:20):** o inset `VISTA DE CIMA` encosta no arco azul de τ. Descer o círculo e o ponteiro 0,4 u (centro de y = −2,0 para **y = −2,4**); o rótulo `VISTA DE CIMA` desce junto (não abaixo de y = −3,6). *Aceite:* folga ≥ 12 px até o arco τ e até a seta curva; θ no inset continua ≥ 16 px.
3. **Selos de B3-2 (≈ 9:00 a 10:20) e B4-3 (≈ 14:00 a 14:40):** folga justa (≈ 10–12 px) até a barra do suporte. Deslocar cada selo 0,25 u para longe do suporte (para a direita no B3-2 e no B4-3; mantendo y = +3,05). *Aceite:* ≥ 16 px até o suporte e o `O`.
4. **Pêndulo físico, B4-1 (≈ 12:00 a 12:20):** o rótulo `d sen θ` está sobre o tracejado do centro de massa. Mover para a esquerda do tracejado, fora do corpo azul, texto ≥ 18 px. *Aceite:* ≥ 12 px do tracejado e do corpo.
5. **T. rex, B4-4 (≈ 15:00 a 15:40), OPCIONAL (só se custar pouco):** reduzir o raio da coxa em 15% (primeiro trecho do perfil de cada perna em `three/cena.html`, função `rex`). *Aceite:* alinhamento 3D × Manim inalterado (≤ 2 px); chave Δx e passada ±40,2° iguais.

### 3.2 Medidas do QA que precisam fechar no vídeo final
- Texto mínimo ≥ 16,7 px (igual ao v3) em todos os quadros-alvo e no vídeo.
- Q-VAZIO: 0 trechos de palco vazio > 0,5 s, **com a voz**.
- Gatilhos: 92/92, atraso ≤ 0,2 s.
- Voz contínua: sem borda abrupta, sem silêncio inserido, sem tela congelada.
- Alinhamento Three.js ≤ 2 px (rex, torção, tubo em U, relógio, roda de balanço).

## 4. Detalhes da fala que merecem atenção (só conferência de leitura; não edite)
- B1-4: a fala diz que a resultante **ao longo do fio** aponta para o centro (correção do refino): a tela mostra `a_c` verde, que é o que a voz cita.
- B2-2: a voz fala "ômega vezes o tempo" onde a tela escreve ωt.
- B3-3: a voz diz que a curva violeta é a integral exata e que os pontos brancos caem sobre ela; a tracejada `1 + θ₀²/16` é a série.
- B4-4: as "pegadas fósseis" são estimativa (passada ≈ 4 m): não escrever isso na tela.
- B5-1: a faixa turquesa pintada no fio torce em hélice (a fala cita "faixa pintada no fio").

## 5. O que NÃO mexer
Fundo "fio de luz", retícula, paleta, cenas Three.js, ordem das âncoras, gatilhos (exceto o §3.0), contas na tela, numeração `FÍSICA II · EP. 03`, aspecto dos aparatos que o Kaio já aprovou no v3. Nenhum efeito novo (partículas, brilho, sombra, pulso, tracer).

## 6. Relatório de entrega (obrigatório, uma vez, no fim)
Arquivos alterados; os 5 ajustes com o aceite medido; conferência do texto (92/92); duração do WAV e do vídeo; gatilhos (atraso máx.); QA completo (15 portões + os do §3.2); `crf=14.0` do master; caminho do preview com voz, do master 1080p, do `.srt` e da pasta em `entregas/`; cenas Three.js e custo por quadro; pendências reais. Depois pare.
