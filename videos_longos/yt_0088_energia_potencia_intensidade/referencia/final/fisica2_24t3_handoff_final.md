# HANDOFF FINAL · yt_0088 · FÍSICA II · EP. 16 · Energia, potência e intensidade de uma onda
## 14 correções finais do preview v2 + voz + sync + 1080p + entrega

> Para o **Claude Code** no repositório. Tudo está aqui, no `AGENTS.md` e no zip `fisica2_24t3_handoff_final_completo.zip`.
> **Estado:** o preview v2 (`videos_longos/yt_0088_*/renders/v2/yt_0088_preview_v2_540p15.mp4`, ≈ 16:44) foi avaliado e **aprovado com 14 microcorreções** (§2). Corda, mão, caneta, conta inteira, coluna, cores e as cenas não citadas estão certas e **não mudam** (§7). A narração está **fechada**: `referencia/fisica2_24t3_narracao_v3.md` (80 gatilhos idênticos aos da v2, 3.155 palavras ≈ 17:32 a 3 palavras/s; **estimativa, não alvo**). A narração v2 não vale mais.
> **Fases, nesta ordem:** (A) correções com preview 540p → (B) voz → (C) sync → (D) 540p com voz → (E) 1080p → (F) QA → (G) entrega. Só pare nas paradas do §6. Sem commit, branch ou push.
> **Unidade:** `videos_longos/yt_0088_energia_potencia_intensidade/`. **FÍSICA II · EP. 16** (provisório; se o Kaio mudar, troque só pasta e ficha). A numeração interna ("2.4-T3") nunca aparece na tela, na fala nem na legenda.

## 0. Como trabalhar
1. `git status --short` (guarde no relatório); preserve tudo; altere só a unidade `yt_0088`. Nada global.
2. Descompacte o zip fora do repositório; copie para `referencia/` só o que faltar. **Precedência:** este handoff > narração v3 (fala e gatilhos) > `fisica2_24t3_handoff_v2.md` (base: física, contas, §4 gestos, §4.1 posições, portões 1–10 e N1–N7) > alvos (`quadros_alvo_v2/`) > proposta v2 §(c) (matemática; `verificacao/saida.txt`, 71/71).
   - **Não foram redesenhados alvos v3.** As posições novas estão em números no §2; onde o §2 e `qa24t3.py` divergirem, vale o §2.
3. **Se a unidade ainda não existir** no seu checkout (o preview v2 veio de outro ambiente): recrie pelo handoff v2 §0.0 e §2 e rode os lotes pelas correções abaixo; não invente nada além delas.
4. **Liberdade de acabamento (pedido do Kaio: faça algo top e bonito).** Os alvos e este texto fixam o quê, onde e de que cor; o acabamento é seu e o pedido é que você o use: contas, mão, fio, o pedaço rosa, setas, o medidor em degraus, barras empilhadas, varal, tubo, mini-desenhos do S1, easing, respiro de rótulos (até ~0,3 u sem sobreposição). **Travados:** física e números, origens na grade de 0,25 u, coluna em x = 0,6 passo 1,0, paleta, ordem dos gatilhos, conta inteira na caneta, texto ≥ 18 px a 1080p (eixos 16; legendas e mini-cartão ≥ 14). **Proibido efeito novo** (brilho, partícula, sombra, reflexo, rastro, câmera passeando, fundo animado). Diga no relatório o que melhorou além dos alvos.
5. 1 u = 120 px a 1080p (x_px = 960 + 120 x; y_px = 540 − 120 y). Folga mínima de 12 px, **medida em pixel**, entre rótulo, seta, linha, curva e conta.
6. **Provas:** `referencia/preview_v2_erros/` traz os still (esquerda) e o alvo (direita) dos beats afetados do preview v2 (`NN_<cena>.jpg`) + `emendas_v2.jpg`. Compare antes e depois.

## 1. Fala: o que mudou da v2 para a v3 (e o que toca a tela)
v3 = v2 + refino externo filtrado (`fisica2_24t3_refino_filtrado.md`). Os 80 negritos são literais e na mesma ordem; só mudou o texto entre eles. Nada de tela nova. O que a fala agora diz e a tela **já mostra** (não acrescente nada):
- B1-1: sinal de menos nos dois sentidos (corda sobe/desce); B1-2: "força vertical e velocidade apontam sempre no mesmo sentido" (as setas da correção 8 têm de provar isso);
- B2-2: nota da aproximação binomial ("o um é o pedaço deitado…"); B3-2: "o pico de uma preenche o vale da outra, faixa de altura um" (correção 2 faz isso legível);
- B3-4: com 4F_T, λ dobra e a inclinação cai pela metade (o alvo 16 já mostra v ×2 e λ ×2); B4-1: "mais de cinquenta vezes a potência da nossa corda" (nada na tela);
- Duração: +5,7 % sobre a v2 (≈ 17:32). Conte o WAV e relate a razão voz/estimativa.

## 2. As 14 correções (cada uma com o erro, a troca e o aceite medível)
Posições em unidades do Manim (1 u = 120 px). "Alvo" = still de `preview_v2_erros/`.

**1. B3-3 · medidor × curva (alvo 15).** Erro: `0,0493 J` do degrau (x ≈ −1,42…−0,67) cai sobre a última crista de u(x), e o `x` do eixo (≈ −0,7) encosta na chave do medidor.
Troca: eixo e curva de u(x) terminam em **x = −1,75** (no cruzamento mais próximo); `x` do eixo em −1,5; o `0,0493 J` do degrau e sua chave ficam **entre x = −1,25 e −0,3**, no nível do degrau (y ≈ −1,45), alinhado à direita em −0,4; área sombreada do λ e o `0,0493 J` de baixo (y = −2,05) ficam como estão. A coluna (x = 0,6) não muda.
Aceite: folga ≥ 12 px entre esse rótulo e a curva, o eixo, o `x` e a chave; nenhum glifo cortado por linha.

**2. B3-2 · cos² ilegível (alvo 14).** Erro: o cos² tracejado virou dezenas de riscos cruzando sen² e a linha de ½.
Troca: cos² **contínuo**, 1,5 px, cor GEO a 60 % de opacidade; a faixa constante (sen² + cos² = 1) em branco fino; a linha de ½ tracejada **só** entre as duas curvas, parando 0,15 u antes de cada cruzamento.
Aceite: nenhum traço tracejado de comprimento < 6 px sobre a sen²; legível em 960×540.

**3. B1-3 · rótulo antes do dado (alvo 07).** Erro: `0,080 W` já flutua com o eixo vazio.
Troca: o rótulo nasce junto com o **primeiro patamar** (quando o pulso passa pelo anel em x = 2,0 m) e uma tracejada horizontal fina em 0,080 W (1,0 u acima do eixo, 12,5 u/W) o liga ao patamar.
Aceite: nenhum quadro com `0,080 W` visível e sem curva no painel; still do alvo 07 com o bico em x = 2,15 m, **os dois patamares desenhados** e o zero no bico.

**4. B1-3 · buraco entre pulsos (QA N4 FALHA, 24 quadros).** Erro: o pulso sai pela direita e volta ~0,75 s depois, com a corda reta e vazia.
Troca: o pulso é reciclado de modo que o próximo bico entre pela esquerda **≤ 0,3 s** depois que o anterior sai; o painel P × t recomeça junto com o pulso novo (cursor volta a 0). Se preferir: dois pulsos só, e a cena segue sem repetir (o gatilho B1-3.5 cai depois do segundo).
Aceite: `onda_em_cena` (N4) = **0 falhas**; sem trecho com corda reta > 0,3 s fora dos congelamentos explícitos.

**5. B4-1 · contas demais (alvo 18).** Erro: ~60 contas de 12 px ("carreira de miçangas"); rótulos μ, F_T, f, A soltos e medidor fora dos postes.
Troca: contas a cada **0,5 m** (18 contas entre os postes), raio 0,09 u; rótulos `μ`, `F_T`, `f`, `A` em **uma linha só**, y = −1,0, espaçados 1,25 u a partir de x = −6,5; medidor `P_méd` **entre o poste direito e a coluna**, x = −0,5 → mantenha a barra em x = −0,5, de y = −2,5 a −0,5, mas leve o rótulo para dentro (x ≥ −0,9, à esquerda da barra).
Aceite: contagem de contas = 18; nenhuma sobreposição; medidor dentro de x ≤ 0,0.

**6. A1 retomada, R1 e B1-1 · palco pequeno (alvos 03, 04, 05).** Erro: desenho só no quarto superior esquerdo; terço de baixo e canto direito vazios.
Troca: **A1 e R1:** palco largo (x de −6,0 a +6,0, eixo y = 0,5); fórmula/cartão no alto (cartão do R1 em x 1,0…6,0, y −0,3…1,3 mantido, mas a corda larga passa **abaixo**: eixo y = −0,75, legenda em y = −2,0); coluna em x = 0,6 inalterada. **B1-1:** ampliar o desenho 1,3× e descer o centro para y = 0,0 (parábola `y = 0,09(u + 6,5)² − 0,9` escalada 1,3× em torno de (−4,0; 0,0)).
Aceite: N1 (bbox cobre y ≤ −1,8 e ≥ +1,8) passa em B1-1; A1 retomada e R1 continuam exceções declaradas, mas o desenho não pode ficar só no quarto superior esquerdo (bbox da corda ≥ 8 u de largura).

**7. B1-1 · triângulo e F_T (alvo 05).** Erro: triângulo de θ e hipotenusa passam por cima da curva e de uma conta; `F_T` longe da ponta; curva termina seca sem conta.
Troca: triângulo **fora** da curva (cateto horizontal sob a parábola, y 0,3 u abaixo do ponto), hipotenusa tracejada **tangente** sem cruzar conta (afaste a conta vizinha ≥ 0,25 u ao longo da curva); rótulo `F_T` a ≤ 0,2 u da ponta da seta; uma conta termina a curva em x = −1,5.
Aceite: folga ≥ 12 px entre triângulo/rótulos e as contas; `tg θ` ainda voa do triângulo para a B1-1.2.

**8. B1-2 · setas minúsculas (alvo 06).** Erro: `F_y`, `∂y/∂t` e `P` com ~10 px; tracejada vertical atravessa o rótulo `∂y/∂t`.
Troca: setas `F_y` (azul) e `∂y/∂t` (violeta) com comprimento = **0,5 u** no máximo da conta (proporcionais ao valor exato); rótulos **fora** da vertical (à esquerda de `F_y`, à direita de `∂y/∂t`, 0,15 u de folga); a tracejada para antes do rótulo ou passa por trás com corte de 12 px; `P` (ciano, para a direita) cresce de 0 até o valor atual, ≥ 0,4 u no pico, nunca para a esquerda.
Aceite: setas ≥ 24 px a 1080p no pico; folga ≥ 12 px; `F_y` e `∂y/∂t` sempre para o mesmo lado.

**9. S1 · desenhos miúdos (alvo 20).** Erro: mini-desenhos de 300 px; fórmulas de uma linha deixam topo, rodapé e terço direito vazios.
Troca: mini-desenhos **1,5×** (≈ 450 px) em x de −7,25 a −3,0; uma etiqueta curta Space Grotesk maiúscula por linha à direita da fórmula (ex.: `FORÇA × VELOCIDADE`, `CINÉTICA = POTENCIAL`, `P MÉDIA E ENERGIA POR BATIDA`); as três linhas em y = **1,5; 0,0; −1,5** centradas em x = −2,75 como no handoff v2.
Aceite: bbox do conteúdo cobre y ≤ −1,8 e ≥ +1,8; texto ≥ 18 px.

**10. B2-2 · nota solta (alvo 09).** Troca: a nota `√(1 + ε) ≈ 1 + ε/2` encosta na linha da aproximação (à direita da B2-2.3, mesma altura, folga 0,3 u), nascendo junto com ela, e **a fala v3 a descreve** ("o um é o pedaço deitado…").
Aceite: distância nota–linha ≤ 0,5 u; folga ≥ 12 px.

**11. B3-1 · painel vazio (alvo 13).** Troca: o painel P × t **não aparece** no B3-1 (só a corda, a coluna e o slot); ele nasce no B3-2.p1. Se o gatilho B3-1.5 (fórmula ao slot) exigir o painel, mantenha-o mas com o cursor traçando sen² desde o B3-1.3 (nunca eixo vazio por mais de 4 s).
Aceite: `tela_parada` e "painel vazio" = 0 trechos ≥ 4 s.

**12. B5-1 · corda e tubo desligados (alvo 19).** Troca: a corda cresce para x de −7,0 a −1,0 (mesma escala do palco padrão) e a seta ciano `P_méd` sai da corda e **entra no tubo** (tubo x −6,5…−2,5 mantido, y −2,5…−1,0), ligando as duas.
Aceite: seta cruza de y = 1,0 a y = −1,0 sem encostar em rótulo; corda ≥ 6 u de largura.

**13. B2-3 · cartão do ✓ (alvo 10).** Troca: no mini-cartão do ✓ as duas linhas de texto ficam a **0,25 u** uma da outra (hoje ~0,6 u).
Aceite: espaçamento entrelinhas ≤ 0,3 u; texto ≥ 14 px.

**14. Emenda PB3 → PB4 (`emendas_v2.jpg`).** Erro: o medidor ciano do varal aparece sozinho sob o título antigo.
Troca: o medidor do varal só entra **junto** com o varal (mesmo `FadeIn`/escrita, depois do título novo); nada do B3-4 permanece.
Aceite: `SOBREPOSIÇÃO NA EMENDA` = 0 nessa emenda; prancha ±0,5 s regenerada.

## 3. Voz, sync e render (usar a skill `gerar-narracao`; voz e modelo fixos do projeto)
1. **Texto:** a fala da v3, **sem** `**`, com as tags `[ ]` como estão, **uma tag emocional por trecho**, nunca `[slowly]` nem `[pause]`. Ignore linhas de cabeçalho (`#`, `>`). Parágrafo por linha, na ordem do arquivo.
2. **Sem teste prévio para o Kaio.** A voz (Dioke, `eleven_v4`) está validada. Depois do WAV, confira por transcrição: "ômega", "phi", "lâmbda", "gama", "téta" (só no B1-1), "pi", "miliwatts", "milijoules". Se alguma sair errada, ajuste a grafia só **nessa** palavra, regenere e relate.
3. **WAV contínuo:** a cena segue a voz, nunca silêncio inserido e nunca corte por âncora. Gatilhos pelo tempo real das palavras (transcrição com timestamps); **atraso ≤ 0,2 s**. Se a voz for mais longa que a estimativa, a cena se estica (caneta e cursores acompanham); nunca acelere a fala. Congelamentos (H.2, B2-3.p2, S2) continuam esperando o t ímpar ≥ 7,0 s.
4. Render 540p com voz, conferir, depois **1080p nativo**; CRF 14 vem de `template/qualidade.py` (não configure). Sem Three.js: relate o custo por quadro do 1080p.
5. Master: voz colada sem recompressão (`videos/montar_master.py`/`montar_final.py`). Legenda **`.srt` separada** (sem legendado embutido), do texto sem tags, tempos do WAV, ≤ 2 linhas por faixa. Conferir `crf=14.0` no master.

## 4. QA final (`renders/final/qa/`; relatório obrigatório do AGENTS.md)
Portões 1–10 e N1–N7 do handoff v2, mais:
- **N8 · rótulo × curva:** nenhuma caixa de texto (rótulo, chave, valor) a < 12 px de uma curva, eixo ou conta, medido **em pixel por quadro nos beats finais** (não só still). O QA antigo media só texto × texto e deixou passar as colisões do B3-3.
- **N9 · rótulo antes do dado:** nenhum rótulo de valor visível antes de existir a curva/barra que ele nomeia (B1-3 `0,080 W`, B3-3 `0,0493 J`).
- **N10 · relatórios coerentes:** todos os relatórios regenerados com sufixo `_final`; `montagem_final.txt` aponta para o arquivo certo; **nenhum FALHA sem explicação**; "21/21 comparados" (não 22/21). N4 e N7 devem passar.
- **15** gatilhos ≤ 0,2 s com a voz; 80/80.
- **16** duração do WAV = duração do vídeo (± 1 quadro); nenhum silêncio inserido; nenhum trecho parado ≥ 4 s.
- **17** cada uma das 14 correções com antes (`preview_v2_erros/`), depois, e a medida do aceite.
- **18** sobreposição por quadro nas emendas, principalmente PB3 → PB4, PB1 → PB2 e PB5 → PS; rótulos duplicados = 0.
- Pranchas ±0,5 s nas emendas; `crf=14.0`.

## 5. Estimativa e referência de tempo
≈ 3.155 palavras ≈ 17:32 (3 palavras/s; cadência real do Kaio ≈ 3 p/s). Por âncora: B3-1 e B3-2 são as que mais cresceram (+11 %).

## 6. Paradas inevitáveis (só estas)
- Chave/cota do ElevenLabs ausente ou esgotada.
- WAV **mais de 15 % maior** que a estimativa (> 20:10): relate e peça decisão (não corte, não acelere).
- Bloqueio real de ambiente. Nunca simule evidência.

## 7. Não mexer
Física e números (`verificacao/saida.txt` 71/71; três algarismos 0,0493 e 0,0247; 157,9 no varal); a caneta e a conta inteira, ordem das linhas; paleta; grade e origens fora das citadas; coluna em x = 0,6, passo 1,0; mini-cartão só em R1 e B2-3; **a fala (a v3 está fechada)**; H1 congelando em t = 7,0 s; telas não citadas (01, 02, 08, 11, 12, 16, 17, 21); outras unidades (yt_0086, yt_0087, yt_0089); `docs/` e `template/`.

## 8. Entrega e parada
1. Fechar com a skill `fechar-versao-final` e escrever o relatório com `relatorio-entrega`: `uv run python videos/entregar.py yt_0088` (cópia); informe a pasta em `entregas/` (`FÍSICA II - EP 16 - Energia, potência e intensidade de uma onda - 0088`: master, legenda `.srt`, `audio/`, `texto/`, manifesto; **sem capa**).
2. **Não** rode `limpar_rastro.py --apagar` antes de o Kaio aprovar o master.
3. **Relatório final** (AGENTS.md): arquivos alterados; cada portão com resultado; caminhos do master, do `.srt` e da prancha; razão voz/estimativa; custo por quadro do 1080p; o que melhorou com a liberdade de acabamento; "sem Three.js nem sólido do arsenal neste vídeo"; limitações reais.
4. **Pare** aí: sem commit, branch ou push, sem publicação.
