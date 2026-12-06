# yt_0079 · FÍSICA II · EP. 07 · Avaliação do preview v1 (2026-12-02)

Base: yt_0079_preview_v1_540p15.mp4 (960×540, 15 fps, 17:27), quadro a quadro em resolução cheia, âncora por âncora (H1 a S2), mais os relatórios de QA da pasta qa/ do v1.

## Veredito

**Ainda não está pronto para a narração.** A física e a ordem didática estão certas e a retícula das origens foi respeitada, mas o desenho é o ponto fraco, como o Kaio suspeitou: palcos pequenos encostados no canto, metade da tela vazia em várias âncoras, 3D da taça e da bancada sem acabamento, textos miúdos, eixos sem padrão e três pontos em que o rótulo contradiz a curva. Proponho um **preview v2** (sem voz) antes do refino final da narração.

## A. Erros (têm de sair no v2)
1. **B4-4 (batimento), rótulo errado.** "SEM ATRITO" fica fixo sobre a curva laranja, que muda de significado (primeiro batimento, depois amortecida). A curva passa duas vezes (830–848 s e de novo a partir de 851 s) e o texto vermelho "O ATRITO MATA O BATIMENTO" aparece antes da segunda passada. Regra para o v2: um rótulo por curva, na cor dela (SEM ATRITO e COM ATRITO), a conclusão só depois da curva que a prova.
2. **B4-4, rótulos de tempo cortados pela curva** (o 5, o 10 e o 25 ficam por baixo do traço) e o fantasma cinza sobe até o rótulo.
3. **B4-3 sem marcas no eixo t**, enquanto B4-4 tem 5/10/15/20/25 s. Padronizar os eixos em todo o vídeo (mesma fonte, mesmo tamanho, unidade no fim do eixo).
4. **B4-3, espaço antes da vírgula** em "COMEÇO: 6,3 cm/s , COMO SEM ATRITO" e γ vermelho ainda truncado quando a caneta passa (conferir se termina limpo).
5. **B5-1, máquina de lavar ainda inclinada a 1 200 rpm** (886 e 897 s), quando a frase na tela é "inércia manda, calma". A caixa tem de ficar praticamente parada e só o miolo tremer.
6. **B5-2, o "rachado" é um zigue-zague branco solto no meio da taça**, sem relação com o modo da borda. Ou vira trinca real saindo da borda (estático, sem efeito novo) ou sai.
7. **B5-3, texto do cartão "ENSINO MÉDIO" com ~11 px em 540p** (cerca de 12 px a 1080p): ilegível no celular. Subir para o mesmo tamanho dos rótulos dos objetos ou dividir em duas linhas.
8. **Pontos e glifos soltos** (cursor lilás do gráfico em B1/S2 fora da curva por alguns quadros, traços de caneta que sobram no fim de linha): varrer e eliminar.

## B. Grade, 3D e legibilidade (o ponto que o Kaio levantou)
1. **Bancada e motor (H1, B1, B2).** Ocupam só a metade esquerda da tela, o disco do motor encosta na borda esquerda (cortado em 58 s) e a metade direita fica vazia. No v2: bancada de ponta a ponta numa largura útil de 1,0 a 15,0 u (x do apoio e do bloco em cruzamentos inteiros), motor com margem de pelo menos 0,5 u da borda, hastes e cilindro do amortecedor com espessura única.
2. **Gráficos usam ~80 % da largura e ~35 % da altura** (B4-3, B4-4: curva de 120 px de altura, 100 px vazios embaixo). Esticar a altura do palco do gráfico para 3,0 u e centralizar o bloco gráfico + legenda na retícula.
3. **B3-1 (fasores).** O diagrama é pequeno para a conta que carrega (F₀, kx, bẋ, mẍ). Subir o diagrama para o tamanho do alvo (raio da circunferência ≥ 1,6 u) e alinhar as origens à cruz inteira da grade.
4. **B5-1 (máquina).** A caixa tem 180 px de largura em 960: pequena. Dobrar a escala, centralizar na coluna e deixar o gráfico "curva esquemática" na direita com o mesmo eixo padrão (A e ω com ticks).
5. **B5-2 (taça, o 3D que o Kaio apontou).**
   - 904 s: vista de cima é só anéis concêntricos pequenos à esquerda, parece um disco de vinil; a deformação que o rótulo promete ("DEFORMAÇÃO EXAGERADA") não se vê.
   - 916 a 942 s: taça de 180 px de largura, vazada e chapada, haste fina, base sem espessura; flutua fora do centro com 60 % do quadro vazio.
   - A linha tracejada diagonal da borda até o ponto do gráfico atravessa quase a tela inteira (≈ 400 px) e passa a poucos px do texto "POUCO ATRITO".
   - O texto "MODO DA BORDA..." termina a 28 px da borda direita (margem menor que a das outras cenas).
   Para o v2: taça ao dobro do tamanho, centrada em x de cruz inteira, material translúcido com espessura de parede visível, anel da borda desenhado deformado (modo de 2 lóbulos) por cima do anel em repouso numa vista de cima fixa, gráfico de ressonância ao lado alinhado à retícula, sem linha-guia longa (um ponto na curva e um ponto no anel basta, ligados por cor).
6. **B5-3 (quatro objetos).** Ícones de tamanhos diferentes (o carro é bem menor que a ponte), tudo na metade de cima, rótulos na linha 333/360 e depois 873/900 (sobem e descem de posição durante a cena). Padronizar altura dos ícones (1,2 u), fixar a linha dos rótulos e centralizar o conjunto na vertical.
7. **S2 (fecho).** O cartão "PRÓXIMO VÍDEO" fica a ~12 px do rótulo ω₀; sem marcas no eixo. Dar respiro de 0,4 u e usar o eixo padrão.
8. **Margens.** Padronizar a margem útil (cabeçalho 18 px, borda direita 40 px, rodapé acima da onda) e conferir que nenhum texto fica a menos disso.

## C. Movimento
- **Tela parada:** o QA do thread de Código reporta 12,2 % (limite 25 %). Medindo por conta própria a 2 fps nos 2 094 quadros (diferença média < 0,15 na região útil), o parado dá ≈ 35 %, com trechos de 3 a 10 s sem mudança (por exemplo 102 s, 203 s, 527 s, 806 s). Os critérios são diferentes, então **não é contradição provada**; peço ao Claude Code que reporte os dois critérios no v2 e justifique cada trecho acima de 4 s (caneta lenta de texto conta como movimento, bloco em oscilação conta).
- **Caneta:** em vários textos (B5-3 e B4-4) a caneta é lenta e deixa meia palavra visível por segundos; manter o ritmo da fala (já pedido no EP. 06).
- **Balanço e mão do B2:** o empurrão da mão é só um ponteiro; mostrar a mão/haste do motor realmente puxando a mola, com o braço da manivela ligado ao disco.

## D. Construção didática
- Boa: gancho com 15,8 cm × 2,2 cm, ordem repouso → regime → ressonância → batimento, taça e máquina como aplicações, síntese com A(ω) e δ(ω) alinhados.
- Melhorar: (i) mostrar, em B4-3, o envelope e a assíntota **na mesma cor** que a legenda de 15,8 cm; (ii) em B4-4 deixar a curva sem atrito inteira primeiro (cinza), depois a com atrito por cima, e só então o texto; (iii) em B5-3 numerar a ordem de aparição (carro, alto-falante, rádio, ponte) com a mesma entrada para os quatro; (iv) em S1 repetir o ponto lilás nas duas curvas com a linha vertical única (já está bom, só dar o mesmo tamanho dos pontos).

## E. O que está bom e fica
Retícula e origens inteiras respeitadas, paleta e fundo do Física II, título de canto, gráficos A(ω) e δ(ω) da síntese, máquina de lavar (desenho da caixa e das molas), caneta nas fórmulas, ordem e tempos das 28 âncoras.

## F. Próximo passo
1. O Kaio confirma (ou não) o preview v2.
2. Eu entrego os alvos v2 (bancada larga, B3-1, B4-4, B5-1, B5-2 e B5-3 refeitos) e o handoff v2, com seção **Liberdade de acabamento**.
3. Só depois do v2 aprovado entra a narração refinada e o handoff final (voz, 1080p, entrega).
