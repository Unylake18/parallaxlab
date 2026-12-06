# yt_0084 · FÍSICA II · EP. 12 — Avaliação do preview v2 (2026-12-04)

Preview 960×540 / 15 fps, 22:24,7, 22 âncoras. Conferi 22 pranchas 2×3 em resolução cheia, um corte de 12 quadros do B2-5 (678–710 s), a prancha de emendas e os relatórios do QA.

## Veredito
**Quase pronto.** Os 8 alvos refeitos entraram bem e nada estrutural sobrou. O preview está pronto para seguir ao refino da narração. Restam 12 microcorreções, que vão no HANDOFF FINAL junto com voz, 1080p e entrega. Física e desenho continuam aprovados.

## O que ficou bom (v1 → v2)
- **B2-1:** a lupa agora é a mesma conta congelada, com círculo e chamadas tracejadas; a corda volta a andar ao fechar.
- **B3-2:** rótulos em placa abaixo do eixo, sem curva passando; barra "SOMA DAS VIZINHAS" legendada.
- **R1:** violão inteiro dentro do cartão, com margem.
- **B4-3:** contrabaixo maior, com chamada até μ e F_T; ✓ ✓ ✓ corretos; 200 m/s e 20/40/60 Hz batem.
- **B4-4:** mini-cartão legível; fichas acima do `ω`; teto em texto, sem seta.
- **B4-1:** anel no ω₁ e π em violeta.
- **A1 e H1:** começo cheio, sem silêncio visual.
- **Emendas:** 0 px, sem sobreposição; tela parada só 4,2 % dos quadros e nenhum trecho ≥ 6 s.

## Correções (prioridade alta primeiro)

### Alta
1. **B2-5 (667–737 s): o gesto fica depois de soltar.** A seta `PUXA 4 cm` e o círculo fantasma continuam na tela por ~50 s com a corda já oscilando, e leem como força contínua; o rótulo ainda bate na conta 3 (686–690 s). O puxão em si dura menos de 2 s (a conta já aparece no alto em 684 s). Corrigir: gesto de ~1,5 s com pausa de 0,5 s no alto; seta e rótulo saem (FadeOut 0,3 s) no instante da soltura; o fantasma pode ficar como legenda `t = 0` em 35 %; rótulo à esquerda da seta, longe da conta 3.
2. **B4-1 (987–1050 s): painel ω × n nasce vazio e fica vazio ~48 s** (até ~1036 s), e o lado direito fica vazio até ~1000 s. O B3-4 termina com os arcos N = 3 e N = 10 e eles somem na emenda. Corrigir: o painel entra junto com o arco N = 3 (o mesmo do B3-4, 30 %), não vazio; os arcos N = 7, 15 e 47 nascem nos seus gatilhos.
3. **Metade da tela vazia no começo de várias âncoras** (o QA do próprio preview lista 17; a 1ª linha da coluna só nasce ~10–14 s depois do começo em B1-2, B1-3, B2-1 a B2-5, B3-1, B3-2, B4-1 e B4-4; aqui a causa é o tempo da fala antes do 1º gatilho). Corrigir sem texto novo: o **palco começa centralizado** (corda, bancada ou plano) e **desliza para a esquerda (0,8 s, easing) no instante em que a 1ª linha nasce**; a coluna entra no espaço aberto. Onde já há um objeto na direita (B4-1, B4-4) basta o painel entrar cedo (item 2).
4. **B2-2 e B2-3 (492–617 s): a metade inferior esquerda fica vazia por 125 s seguidos** (corda pequena no topo, nada embaixo). Corrigir: embaixo da corda, um **vetor y em barras** (três barras verticais, alturas y₁, y₂, y₃ ao vivo, as mesmas da corda, laranja, base em y = −2,2, escala 1 u = 1 u da corda ampliada, rótulos 1 2 3); liga direto à equação `ÿ = −ω₀² K y`. No B2-3 as barras continuam e o elemento do cofator não muda.

### Média
5. **B1-1 a B1-4 (137–409 s): bancada pequena e metade inferior vazia.** No B1-1 a bancada fica só no topo (72 s com a parte de baixo vazia); no B1-2 a B1-4 ela está com escala 0,55, sem `m` e `k` legíveis, e some no B1-3. Corrigir: B1-1 com um **painel x₁(t) e x₂(t) traçado por cursor** (laranja-claro e laranja-escuro, origem em cruzamento inteiro) abaixo da bancada; B1-2 a B1-4 com a bancada em escala 0,8 (largura ≈ 5,6 u), plano de configuração mais abaixo (origem em (−3,5, −2,0) ou conforme couber na retícula) e a bancada **permanecendo no B1-3** (sem sumir).
6. **Molduras vazias antes do conteúdo:** R1 (105 s: cartão vazio; 123,9 s: selo `ENSINO SUPERIOR` sem texto), B3-1 (737 s: selo `N CONTAS` vazio), B3-4 (928–940 s: painel de eixos vazio). A moldura/selo nasce junto com o primeiro texto ou curva (regra do §2.1 do handoff anterior, que o R1 e o B3-1 ainda quebram).
7. **B3-2 (797–862 s): desenho pequeno e a soma confusa.** O seno ocupa só a faixa baixa, o topo-esquerdo fica vazio, e três verticais quase coladas (jφ, a barra esticada e a tracejada) se misturam. Corrigir: seno com amplitude 1,6 u (eixo em y = −0,5), a barra da soma afastada 0,8 u à direita, com chave e rótulo `2 cos φ × barra do meio`.
8. **B2-1 (442–475 s): o rótulo `y_j − y_{j−1}` da lupa é cortado pelo fio que vai à conta j+1.** Mover o rótulo para a esquerda do cateto vertical.

### Baixa
9. **B1-2 (254–270 s):** com P perto da origem a seta `a` e o rótulo `a` ficam colados ao ponto; afastar o rótulo 0,25 u ao longo da seta.
10. **H1 (0–45 s):** a metade inferior esquerda fica vazia até as faixas de baixo (3 e 47 contas) entrarem; deixar as faixas entrarem com o N = 7 (fala permite) ou centralizar a corda até lá.
11. **S1 (1268–1280 s):** só 1 linha nos primeiros 10 s; espaçar um pouco mais as duas primeiras entradas do desenho.
12. **QA:** o portão 12 compara com o alvo v2 em vez do v3; apontar `renders/v2/qa/comparacao` para `quadros_alvo_v3` no próximo relatório.

## Próximo passo
Refino da narração (2ª rodada) com o Gemini, usando o prompt `fisica2_23t3_prompt_refino_narracao.md`. Depois eu filtro e entrego o HANDOFF FINAL (12 microcorreções + voz + sync + 1080p + legendado + entrega, com a seção de liberdade de acabamento).
