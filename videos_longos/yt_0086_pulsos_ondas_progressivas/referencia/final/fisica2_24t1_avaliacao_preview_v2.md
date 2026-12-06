# Avaliação do preview v2 · yt_0086 · FÍSICA II · EP. 14 · Pulsos e ondas progressivas

Data: 2026-12-04. Material avaliado: `yt_0086_preview_v2_540p15.mp4`, os stills 1920×1080, as pranchas de B2-1, B3-3, B1-1 e B4-2 e os relatórios de QA do zip.

## Veredito

**Quase pronto.** Os problemas grandes do v1 (3D chapado, tela parada, degraus faltando) foram resolvidos. O que sobra é acabamento de rótulos e folgas. Pode seguir para a narração refinada, com as 10 microcorreções abaixo indo junto no HANDOFF FINAL. Não precisa de outra rodada de preview só para isso.

## O que melhorou (confirmado em quadro)

- **Slinky (B2-1):** a planta oblíqua funcionou. As duas mesas caem na grade, a mola se lê como mola, compressão na frente e rarefação atrás, pulso sempre em cena nas duas.
- **B3-3:** a rampa está viva em laço (mede ~3,3 s por ciclo, mais lenta que os 2,4 s pedidos, mas boa) e a coluna é escrita linha a linha. Acabou o trecho de 15 s parado.
- **B4-2:** voltaram as linhas μ, v e MÃO, e o pulso é um triângulo de segmentos retos.
- **Degraus:** conferi B3-2, B3-3, B3-5, B4-1 e B3-4. A conta inteira está na tela.
- **Gráficos do B1-1:** nascem com o tempo, com os pontos turquesa ligando corda e gráfico.

## Microcorreções (vão no HANDOFF FINAL)

1. **B2-1, rótulo `u`:** cortado pela borda da mesa de baixo. Levar para dentro da mesa, ou abaixo da borda, com ≥ 12 px de folga.
2. **B2-1, mão:** sai para fora da mesa pela esquerda. Encostar a mão na borda da mesa (x = −7).
3. **B2-1, vão entre as mesas:** o espaço entre y = −1 e y = 1 fica vazio. Pôr aí o mini-cartão (já previsto) ou aproximar as mesas.
4. **B3-5:** o rótulo `2/3` é cortado pela parede do tanque (x = −1). Mover para fora da parede. `ρ_água` está colado no `P`: afastar ≥ 12 px.
5. **B3-4:** o colchete em L em x = −1,6 lê como terceira parede ao lado da parede em x = −2. Trocar por cota simples. `m = 20,0 kg` fica longe da caixa: trazer para junto. O cronômetro fica longe da seta v: aproximar.
6. **B1-4:** `SUBIDA` encosta no pico da curva. Subir o rótulo ≥ 12 px.
7. **B1-3:** o ✗ ainda fica a ~145 px da corcova. Trazer para junto (≤ 40 px).
8. **B4-2:** os rótulos 2, 12 e 17 m ficam longe das linhas tracejadas. Colar cada um na sua linha (≤ 30 px).
9. **B4-1:** `∂y/∂x` está a ~80 px da tangente. Colar na tangente. O canto inferior esquerdo está vazio: entra um mini-gráfico v_y(x) embaixo da corda, na grade, em #C9B8FF. Isso reforça v_y = −v ∂y/∂x sem efeito novo.
10. **B3-3, reset do laço:** a rampa some por um instante a cada ciclo (fade). Em vez de apagar, recomeçar do zero sem quadro em branco, ou fazer o laço ir e voltar.

## Não investigado

Os acertos `texto×linha` do `sobreposicao_v2.txt` em B3-2 e B3-3. Quem implementar confere esses dois quadros e corrige se for texto sobre linha de verdade.

## Próximo passo

Duas rotas, a escolha é do Kaio:

- **A.** Kaio manda a 2ª rodada do refino da narração; eu filtro e entrego o HANDOFF FINAL (10 correções + voz + 1080p + entrega) num zip só.
- **B.** Entrego já o HANDOFF FINAL com a narração v2 atual, e o refino fica para depois da voz (menos recomendado, porque a voz só começa depois do refino).
