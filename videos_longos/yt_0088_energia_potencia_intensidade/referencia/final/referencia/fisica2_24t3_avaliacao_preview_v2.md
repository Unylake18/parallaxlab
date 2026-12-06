# Avaliação do preview v2 · yt_0088 · FÍSICA II · EP. 16 · Energia, potência e intensidade

Base: pacote do GPT (preview v2 de 16:44, 21 stills 1080p, relatórios, prancha de emendas). Comparei cada still com o da v1 (diferença de pixels), vi os 21 em resolução cheia e amostrei o vídeo em passos de 0,6 a 0,75 s no B1-3, no H1 e nas emendas.

## Veredito

**Quase pronto.** Os quatro P0 da v1 foram resolvidos e o vídeo melhorou de verdade. Restam colisões novas, três cenas que ainda estão vazias ou miúdas e uma lista de microcorreções. **O refino da narração pode seguir agora**: a ordem dos 80 gatilhos não muda e nada do que falta altera o texto. As correções de tela vão no HANDOFF FINAL (a voz só depois do refino, como combinado).

O que o GPT **não** tocou (ficou igual à v1, exceto a legenda que cresceu): cenas 03, 04, 05, 09, 13, 19, 21 e a maior parte da 06. O pacote também traz relatórios com defeito (item E).

## A. Corrigido e aprovado

- **B1-3 sincronizado:** o cursor do painel P × t anda junto com o pulso; os dois patamares (0,080 W) só nascem quando o pulso passa pelo anel e o zero aparece no bico. Eixo, rampa e patamares conferem.
- **Títulos nas emendas:** o título antigo sai antes do novo ser escrito (só em PB5 → PS o antigo apaga devagar, aceitável).
- **H1:** a pergunta é escrita direto no topo, sem passar por cima da corda.
- **B3-4 (16 e 17):** textos em Space Grotesk, rodapé com folga, tracejado de equilíbrio nas quatro cordas, barras limitadas a x ≤ 0 (o "16×" não encosta mais na coluna).
- **B2-1 (08):** o pedaço Δx agora fica no cruzamento por zero (u_K máximo). **B2-4 (12):** barrinha embaixo do pedaço e setas P(x) e P(x + Δx) alinhadas às tracejadas.
- **B3-2 (14):** `T = 2,0 s` com folga. **B4-1 (18):** corda com contas e postes mais curtos. Legendas de ampliação maiores (≈ 24 px).

## B. Defeitos novos ou que sobraram nas cenas mexidas (P1)

1. **B3-3 (15), colisão nova.** O medidor saiu da coluna, mas o rótulo `0,0493 J` (x ≈ 790–880) fica **em cima da última crista da curva de u(x)** (o "0" é cortado pela linha branca) e o "x" do eixo (x ≈ 872) encosta na chave do medidor (880–935). Correção: `0,0493 J` do medidor à esquerda da chave só depois do fim da curva (ou acima dela, y ≈ 0,5 u acima do eixo, em x de 0,75 a 1,5 u à direita), "x" do eixo no fim da seta com 0,3 u de folga da chave; ou encurtar a curva em 0,25 u.
2. **B3-2 (14): o cos² tracejado virou ruído.** Em vez de uma curva legível são dezenas de riscos "/ \" cruzando a sen² e a linha de ½. Correção: cos² contínuo, fino (1,5 px), cor GEO a 60 % de opacidade, sem tracejar; a linha de ½ tracejada só entre as duas curvas, nunca atravessando os cruzamentos.
3. **B1-3 (07): `0,080 W` aparece antes de existir dado** (já com o eixo vazio, o rótulo flutua). Correção: o rótulo nasce junto com o primeiro patamar, com uma tracejada horizontal em 0,080 W ligando-o ao patamar.
4. **B1-3: buraco entre os pulsos.** O pulso sai pela direita e volta pela esquerda a cada 4,5 s com ~0,75 s de corda reta e vazia (o próprio QA N4 deu **FALHA**, 24 quadros parados). Correção: o painel P × t recomeça com o pulso, mas a corda entra com o próximo pulso sem lacuna maior que 0,3 s, ou o pulso passa só duas vezes e a cena segue sem repetir.
5. **B4-1 (18): contas demais.** São ~60 contas de 12 px de diâmetro, uma "carreira de miçangas" que polui. Correção: contas a cada 0,5 m (18 contas) e raio 0,09 u como nas outras cenas; rótulos μ, F_T, f, A em uma linha só sob o eixo e o medidor entre o poste e a coluna (hoje fica solto abaixo e fora dos postes, x = −0,5).

## C. Ainda abertos da avaliação v1 (não tocados)

6. **A1 retomada (03), R1 (04) e B1-1 (05):** palco só no quarto superior esquerdo, terço inferior e canto direito vazios. Proposta: palco largo (x de −6 a +6, eixo em y = 0,5) com o cartão do R1 e a fórmula do A1 no alto e corda e legenda ocupando a faixa de baixo; no B1-1 ampliar o desenho em 1,3× e descer o centro para y = 0,0.
7. **B1-1 (05):** o triângulo de θ e a hipotenusa tracejada passam por cima da curva e de uma conta; o rótulo `F_T` está longe da ponta; a curva termina seca à direita, sem conta.
8. **B1-2 (06):** setas `F_y` e `∂y/∂t` e a seta `P` minúsculas (~10 px) e a tracejada vertical atravessa o rótulo `∂y/∂t`. Setas com ≥ 0,5 u e rótulos fora da vertical; `P` cresce de 0 até o valor atual.
9. **S1 (20):** os três mini-desenhos continuam miúdos (300 px) e as fórmulas de uma linha deixam o terço direito, o topo e o rodapé vazios. Proposta: desenhos 1,5× maiores, uma etiqueta curta em Space Grotesk por linha, grade das três linhas centrada em y = 1,5; 0,0; −1,5 como no handoff.
10. **B2-2 (09):** a nota `√(1+ε) ≈ 1 + ε/2` flutua no canto, longe da linha em que é usada. Encostar na linha da aproximação.
11. **B3-1 (13):** o painel P × t fica vazio (só eixos) por ~35 s. Nascer junto com a formula emoldurada ou entrar só no B3-2.
12. **B5-1 (19):** a corda é metade da largura e o tubo parece outra cena. Ligar as duas com a seta `P_méd` entrando no tubo.
13. **B2-3 (10):** no cartão do ✓ as duas linhas de texto ficam muito separadas.
14. **Emenda PB3 → PB4:** o medidor ciano do varal aparece sozinho sob o título antigo. Só entrar junto com o varal.

## D. O que passa no QA e é preciso olhar com cuidado

- Os stills de comparação (21) mostram o instante do alvo, mas a 07 mostra o pulso **antes** de passar pelo anel (bico em x ≈ 1,5 m, não 2,15 m) e o painel com um ponto e nenhum patamar. Para o alvo valer, o still da 07 tem de ficar com o pulso depois do anel e os dois patamares desenhados.
- N1 passa por script mas S1, A1, R1 e B1-1 estão pesadas no terço de baixo; a regra de 1,8 u mede o bbox, não a densidade.

## E. Relatórios do pacote com erro

- `portoes_v2.txt` mostra **FALHA em N4 (24 quadros) e N7 (8/22 alvos ≤ 0,1 u)**; o resumo diz "22/21 comparados". O pacote está sendo apresentado sem explicar as falhas.
- `montagem_v2.txt` continua com "preview: renders/v1/yt_0088_preview_v1_540p15.mp4" e o mesmo tamanho (15.067 quadros, 16:44,47) da v1; o arquivo do vídeo é outro, mas o relatório não foi regenerado.
- `ocupacao`, `grade`, `cores`, `tamanhos`, `gatilhos`, `sobreposicao`, `tela_parada`, `dinamica` e `alvos` seguem com o sufixo `_v1`.
- `sobreposicao`: menor folga 12,5 px (o limite é 12), e o teste não pega as colisões de rótulo × curva (item 1).

## F. Proposta de fechamento

1. **Agora:** refino da narração (Gemini/GPT) com o prompt e a narração v2 que já estão na pasta.
2. **Em paralelo comigo:** alvos v3 só das cenas 03, 04, 05, 07, 14, 15, 18 e 20 (as que mexem em leiaute) + HANDOFF FINAL com os itens 1 a 14, os portões novos (rótulo × curva, `rótulo antes do dado`, relatórios regenerados com `_v2`) e a liberdade de acabamento.
3. Depois do refino aprovado, o handoff final já traz voz, sincronização, 1080p e entrega.
