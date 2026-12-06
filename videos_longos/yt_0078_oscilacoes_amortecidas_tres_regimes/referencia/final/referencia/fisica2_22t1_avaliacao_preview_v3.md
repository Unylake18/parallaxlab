# Avaliação do preview v3 · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes

Material avaliado: `yt_0078_v3_revisao.zip` (preview 960×540 / 15 fps, 1257,5 s, silencioso; `ancoras.json`; `qa/` com 5 relatórios, `emendas_v3.jpg`, `halo_v3.jpg`; 27 stills 1080p; `relatorio_v3.md`). Revi quadro a quadro 4 instantes por âncora (21 pranchas), mais os stills nativos do B4-3 e do funil, a caneta do B1-1 em passos de 0,2 s e a legenda do H1 na emenda.

## Veredito

**Quase pronto para a voz.** A v3 resolveu a queixa principal (movimento) e a maior parte da legibilidade. Sobram 1 falha de sobreposição real, 6 colisões de rótulo e alguns itens de acabamento. **Recomendo não fazer uma v4 separada**: as microcorreções abaixo vão junto no HANDOFF FINAL (microajustes + voz + caneta sincronizada com o áudio real + 1080p + entrega), como o Kaio prefere quando o preview está perto.

## O que a v3 resolveu (conferido por mim)

| Item | Resultado |
|---|---|
| Tela parada | Medi de novo com o método da v2 (240×135, limiar 0,02/255): **15,5 %** (a v3 reportou 16,4 %; v2 era 73 %). Único trecho > 6 s: congelamento do H1 (29,3–37,0 s) |
| Laços | Presentes em quase todas as âncoras (bancada solta de novo, cursor, ponto em γ, corrida reinicia, passes do carro, cursor γ 0→4ω₀). A curva não é redesenhada |
| Caneta no ritmo da fala | `pena_ritmo_v3.txt`: 99 gatilhos dentro de ±15 %. A caneta ocupa o tempo da fala |
| Emendas | Trocas entre âncoras sem cena nova por cima da antiga; telas em branco entre âncoras ≤ 0,93 s |
| Física | Equações e números do B1-2, B3-2 (ω_d = 6,312), B3-4, B3-5, B4-1 (β = 24,19; r₁ = −0,81; r₂ = −49,2), B4-2, B4-3 (triângulos em 1,05 / 5,7 / 11,5 / 0,66 s no lugar certo do eixo) coerentes com a verificação |
| Legibilidade | Mini-cartão cabe na moldura; tracejada atrás do bloco; halo nos números do eixo; bancada com a mesma largura; líquidos distintos; B3-3 com bancada; B5-2 com eixos em seta, rótulos e nota do mel; S1 com as equações abaixo dos gráficos |
| Ordem dos passes do carro | gasto → duro demais → no ponto, como na fala |

## O que a medição não prova

A métrica conta como "movimento" qualquer pixel que mude. Com um limiar de 0,1 (movimento que se vê, não só cursor e caneta), 23 trechos ≥ 6 s têm só caneta ou um ponto andando (205 s ≈ 16 %). É aceitável, porque a física está rodando, mas explica por que várias âncoras ainda parecem "vazias" no início (item P2-6).

## P1: corrigir antes da voz

| # | Onde | Problema | Correção |
|---|---|---|---|
| 1 | H1, 22,8–25,2 s | A legenda nova "QUAL PARA PRIMEIRO?" é escrita **por cima** da antiga "SÓ MUDA O LÍQUIDO", que ainda está sumindo (≈ 2 s de texto sobreposto: "QUAL P" sobre "…DA O LÍQUIDO"). O QA marcou 0 sobreposições | FadeOut da antiga em 0,3 s e só então a caneta começa a nova. Vale para qualquer troca de legenda na mesma âncora |
| 2 | B4-3 (todos os quadros com a lupa) | Colisões no gráfico: a linha-guia da lupa atravessa o rótulo `MEL` e o `LUPA ×10`; `FAIXA ±1 mm` cai sobre o eixo t e é cortada pela curva azul; o triângulo do mel cobre o número `6` e o da água encosta no `12` | Legenda da lupa abaixo do círculo, fora do eixo; guia saindo pelo lado oposto aos rótulos; triângulos 0,3 u acima do eixo, nunca sobre os números; `MEL` e `ÁGUA` na ponta da própria curva, com 0,25 u de folga |
| 3 | B4-1 | `SÓ ARREDONDA A LARGADA` é cortado pela linha-guia vertical do cursor (t ≈ 6 s) e fica sobre a cauda da curva | Mover o texto para a área livre à direita do gráfico (sob o recorte), fora da trajetória do cursor |
| 4 | B4-4 | Carro ainda pequeno (1,2× em vez de 1,5×) numa metade de tela vazia; as duas linhas finas do corte cruzam o teto do carro; `k` e `b` encostam na borda do círculo; nos 4 quadros amostrados a mola e o amortecedor do corte aparecem iguais (não vi o corte reagindo à lombada) | Carro 1,5× (ocupar x ≈ −7,5 a −2); linhas do corte saindo pelo lado, sem cruzar a carroceria; `k` e `b` 0,3 u dentro do círculo; mola e êmbolo se movendo com o carro na lombada |
| 5 | B5-1, funil | Um ponto cinza solto com um arco (≈ (950, 287) a 1080p) sem rótulo nem função; `v/ω₀` é cortado pela hélice azul; marcas de tique viraram `+` minúsculos | Remover o ponto (ou, se é o início da hélice fantasma, apagar a bolinha); `v/ω₀` na ponta do eixo, fora da hélice; ticks legíveis (≥ 8 px) |
| 6 | S2 | O cartão `PRÓXIMO VÍDEO: OSCILADOR FORÇADO` cita um vídeo não publicado. **Erro meu**: foi o alvo 24 que mandou | Tirar o cartão; fica só a pergunta `E SE ALGUÉM EMPURRAR?` com o motor. (Se o Kaio quiser mesmo um cartão, escolher o texto na hora de publicar) |

## P2: acabamento

1. **Metade da tela vazia no começo de cada âncora** (B2-1, B2-2, B3-2, B3-4, B4-1, B4-2): o gráfico fica no quadrante superior esquerdo até a conta aparecer. Ampliar o gráfico ≈ 1,4× nessas âncoras (o laço continua) ou entrar já com a bancada maior; sem elemento novo.
2. **B3-2:** o rótulo `0,2 ω₀` é cortado pela vertical de ω_d e pelo ponto; o quarto de círculo é pequeno (≈ 25 % da largura). Rótulo 0,3 u acima do arco; círculo 1,3×.
3. **B3-1 e B3-3:** as tracejadas da envoltória e a 2ª curva ainda atravessam os números `4`, `5`, `1,5`, `2,5` do eixo (o halo ajuda, não resolve). Subir os números para 0,3 u abaixo do eixo.
4. **B1-1:** a bancada ocupa o canto inferior esquerdo e o terço superior fica vazio até o zoom do pistão; `v` e `F_b` ficam minúsculas perto dos extremos (correto fisicamente) mas ilegíveis; setas com comprimento mínimo de 0,25 u e rótulo fixo.
5. **B5-2:** `ÓLEO` encosta no arco; folga de 0,2 u. O ponto do mel na borda (−49) está explicado pela nota, mas o ponto branco sem rótulo na borda esquerda do quadro 3 passa por "sobrando": rotular `MEL` já a partir da varredura.
6. **S1:** sem bancada ao lado das fórmulas (a tabela de laços pedia o bloco da água oscilando). Pendência declarada pelo Claude Code; fica para o final.
7. **Caneta:** o contorno do glifo seguinte é traçado por cima do glifo anterior ainda preenchendo (ex.: "SEMPR" + "E" no B1-1, 120,6–121,8 s), o que lê como "SEMPRF". Baixar a sobreposição entre glifos (`lag_ratio` maior) ou iniciar o contorno só depois do preenchimento do glifo anterior, mantendo o ritmo da fala.
8. **Mola 3D** com realce brilhante nas bancadas pequenas (relatório do Claude Code admite): tirar o realce, material fosco como o resto.

## Pendências declaradas no relatório do Claude Code (conferidas)

- PB5 com 37,2 % parado (meta ≤ 25 %): a espiral fica parada entre giros. Aceitável se cada trecho < 6 s, mas o final deve rodar a hélice ao longo de t.
- `lacos_v3.jpg` não gerado; `qa78.py` integrado não rodado; carro 1,2× (item P1-4); S1 sem bancada (P2-6); B2-1 com 2 curvas (a spec do laço pedia varredura de 3: exponencial, cosseno, produto; hoje o laço percorre exponencial, envoltória e produto, o que serve).
- O zip desta vez veio com `qa/` e `ancoras.json`. 

## Sobre a narração

- A narração v1.1 está refinada (Gemini filtrado) e não muda. Os tempos da v3 foram **estimados** (palavras ÷ 3 + folga). Quem sincroniza de verdade é a voz ElevenLabs: o HANDOFF FINAL manda gerar o áudio, medir cada gatilho e **regenerar `ritmo_gatilhos.json` com a duração real**, refazendo caneta e laços sem mexer nas cenas.
- Duração estimada ≈ 20:57 com a v3 (o áudio real pode diferir de ±3 %).

## Próximo passo

HANDOFF FINAL: P1 (6 itens) + P2 (8 itens) + voz com sincronia real + 1080p + legendado/SRT + entrega + liberdade de acabamento. Só depois que o Kaio confirmar.
