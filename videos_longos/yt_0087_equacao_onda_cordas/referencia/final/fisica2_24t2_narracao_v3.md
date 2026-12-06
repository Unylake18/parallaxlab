# Narração v3 · yt_0087 · FÍSICA II · EP. 15 · Equação de onda em cordas

Narração v2 + refino externo (Gemini) filtrado pela física: 28 das 30 trocas aproveitadas (as trocas de "inclinação" do B1-1 ficam de fora para casar com a tela `INCLINAÇÃO = v`). 96 gatilhos em **negrito**, literais e na mesma ordem; tabela em `fisica2_24t2_gatilhos_v2.md` (inalterada). Pronúncia: "ômega", "lâmbda", "phi", "téta" (só o ângulo do fio no B3-1). Ouvir só depois do WAV: "Euler", "D'Alembert".

## H1 · quem acelera numa onda?

[curious] Uma corda comprida deitada numa mesa lisa, vista de cima, com contas marcando pontos dela. **Alguém dá um tranco na ponta, e um pulso em forma de triângulo sai correndo pela corda.** Cada conta só faz subir e descer quando o triângulo passa.
[curious] **Agora congela a imagem e desenha, em cada conta, a seta da aceleração.** Pensa antes de olhar: numa mola, quem está mais longe do equilíbrio sente mais força. Aqui acontece a mesma coisa, com a conta lá no alto?
[surprised] **Olha as rampas: aceleração zero.** Essas contas estão fora do lugar, três, quatro centímetros, e não sentem força resultante nenhuma. Toda a aceleração está nas quinas: o bico é puxado para baixo com força, e as duas quinas da base são puxadas para cima.
[thoughtful] **Volta o filme, e as setas andam junto com as quinas.** Então a pergunta deste vídeo é: [short pause] **quem acelera numa onda?** A resposta vai ser uma equação, e ela vai sair da segunda lei de Newton, aplicada num pedacinho de corda.

## A1 · bem-vindos e título

[happy] Fala, pessoal! Bem-vindos ao Parallax Lab. **Hoje a gente vai deduzir a equação de onda: a equação que manda em tudo o que ondula numa corda,** e que mais para frente vai mandar no som e até na luz.
[thoughtful] Vamos partir de duas ideias simples. **A primeira: numa onda, quem anda é a forma, não a corda.** A conta só sobe e desce, e o desenho escorrega para a direita com velocidade v. Para acompanhar o mesmo ponto da forma enquanto o tempo corre, a posição precisa avançar de v vezes t; por isso o deslocamento só depende de x menos v t: a posição, menos a velocidade da onda vezes o tempo.
[thoughtful] **A segunda: a nossa corda tem dois newtons de tensão e dois quilos por metro, e uma onda nela anda a um metro por segundo.** Guarda esses números, porque a corda vai ser a mesma até o fim.

## R1 · as duas fórmulas que vêm prontas

[thoughtful] **No ensino médio aparecem duas fórmulas: a velocidade da onda é o comprimento de onda vezes a frequência,** **e numa corda ela é a raiz da tensão sobre a massa por metro.** As duas estão certas. **Hoje a gente faz as duas aparecerem sozinhas,** a primeira sai só da geometria de uma senoide, e a segunda direto das leis de Newton.

## B1-1 · a onda é um terreno: y(x, t)

[thoughtful] **Para falar de onda, o deslocamento precisa de duas variáveis: onde na corda, que é o x, e quando, que é o t.** Um oscilador só tinha o tempo. A corda tem infinitas contas, uma em cada x, e cada uma tem a sua história.
[curious] **Então faz assim: tira uma foto da corda a cada instante e empilha as fotos uma atrás da outra, com o tempo indo para o fundo.** O que aparece é um terreno. A altura do terreno no ponto x, t é o deslocamento da corda ali, naquele instante.
[thoughtful] **Olha a crista desse terreno: é uma reta inclinada no chão.** A cada segundo ela avança um metro em x. A inclinação dessa reta é a velocidade da onda: uma forma que anda vira uma lombada torta no terreno.
[curious] **E se a mão ficar balançando, o terreno vira uma sequência de cristas paralelas,** todas com a mesma inclinação. É esse terreno que a gente vai cortar agora.

## B1-2 · dois cortes, duas derivadas parciais

[thoughtful] **Corta o terreno num instante fixo:** sobra uma curva, que é a foto da corda naquele instante. Derivar essa curva em x dá a inclinação da corda em cada ponto. **Corta agora num x fixo:** sobra a história de uma conta só, subindo e descendo. Derivar em t dá a velocidade dessa conta.
[thoughtful] **Esse d arredondado é a derivada parcial:** deriva em uma variável e segura a outra parada. A derivada parcial do deslocamento y em relação a x dá a inclinação da foto; em relação a t, dá a velocidade com que a conta sobe e desce.
[curious] São duas perguntas diferentes feitas ao mesmo terreno, e a equação de onda vai ser exatamente a ponte entre a história da conta no tempo e o desenho da corda no espaço.

## B1-3 · segundas derivadas: aceleração e curvatura

[thoughtful] **Deriva de novo no tempo e você tem a aceleração da conta,** a derivada segunda de y em relação a t. É ela que aparece na segunda lei de Newton.
[thoughtful] **E deriva de novo no espaço: a derivada segunda em x mede quanto a inclinação muda de um ponto para o outro.** Para inclinações pequenas, em português claro, é a curvatura da corda: positiva onde ela enverga num vale, negativa onde faz um morro. **E num trecho reto a inclinação não muda, então a curvatura é zero.** Anota essa pista: trecho reto, curvatura zero. Lembra das rampas do triângulo lá do começo? Segura essa.

## B2-1 · a mão em MHS desenha uma senoide

[thoughtful] Vamos construir a onda mais importante de todas. **A mão segura a ponta da corda e faz um movimento harmônico simples: a amplitude vezes o cosseno de ômega t.** É o oscilador que você já conhece, com frequência angular ômega, só que preso na ponta de uma corda.
[curious] **Olha uma conta a um metro da mão: ela faz exatamente o mesmo movimento, só que atrasada.** Atrasada quanto? O tempo que a onda leva para andar até ela: a distância sobre a velocidade da onda, aqui um segundo.
[thoughtful] **Então a conta no ponto x faz o que a mão fazia no instante t menos x sobre v.** **Distribui o ômega,** e o x passa a carregar esse fator, ômega sobre v, que mede quantos radianos a onda gira a cada metro. **Chama ômega sobre v de k, o número de onda.** Como o cosseno é função par e não muda quando trocamos o sinal de tudo lá dentro, a onda fica a amplitude vezes o cosseno de k x menos ômega t. E ela é uma forma que anda: só depende de x menos v t.

## B2-2 · os dois períodos: λ e T

[thoughtful] Essa função se repete de dois jeitos. **No espaço: andando um comprimento de onda, a fase dá uma volta completa, dois pi; então lâmbda é dois pi sobre k.** **No tempo: esperando um período, também dois pi; então o período é dois pi sobre ômega, um sobre a frequência.**
[thoughtful] **E a velocidade, ômega sobre k, vira o comprimento de onda sobre o período.** **Uma crista anda um comprimento de onda a cada período: velocidade é lâmbda vezes f,** a primeira fórmula do cartão, e ela ganha o seu certinho.
[happy] **Na nossa corda, a mão bate meio hertz: uma subida e uma descida a cada dois segundos. Com a onda andando um metro por segundo, cada crista vem dois metros atrás da outra,** e como a velocidade vale um, o número de onda k dá o mesmo pi radianos do ômega, só que contados por metro em vez de por segundo.

## B2-3 · quem escolhe o quê: fonte × meio

[curious] **Agora a mesma mão, no mesmo ritmo, numa corda esticada com quatro vezes mais tensão.** Pela fórmula do cartão, quadruplicar a tensão dobra a velocidade para dois metros por segundo, e a gente prova isso daqui a pouco. Assim a onda anda o dobro da distância antes de a mão completar o ciclo seguinte. **A frequência continua meio hertz, porque quem bate é a mão, e o comprimento de onda dobra: quatro metros.**
[thoughtful, emphatic] **A frequência é da fonte, a velocidade é do meio, e o comprimento de onda é a consequência.** É por isso que um som não muda de nota quando entra na água: o ar empurra a superfície da água no mesmo ritmo, então a frequência fica intacta; como o som corre bem mais rápido na água, o que estica é o comprimento de onda.

## B2-4 · a fase: o que anda e o que se compara

[thoughtful] **Tudo o que está dentro do cosseno tem nome: é a fase,** e o phi zero é a constante de fase, que marca em que ponto do ciclo a mão começou no instante zero. **Gruda o olho numa crista: ali a fase não muda. Então k vezes o quanto ela andou menos ômega vezes o tempo que passou dá zero,** **e a crista anda com ômega sobre k:** a mesma velocidade v. Por isso v também se chama velocidade de fase.
[curious] **E a fase serve para comparar duas contas: a diferença de fase é k vezes a distância entre elas.** Meio comprimento de onda dá pi: uma sobe enquanto a outra desce. Um comprimento de onda inteiro dá dois pi: elas andam juntas, como se fossem a mesma conta. **E meio metro na nossa corda dá pi sobre dois:** um quarto de ciclo de diferença: quando uma conta chega no pico, a outra está passando pelo meio.

## B2-5 · exemplo: a corda do varal

[happy] **Um exemplo com números: alguém sacode a ponta de um varal duas vezes por segundo, com sete centímetros e meio de amplitude, e a onda corre a doze metros por segundo.** **O comprimento de onda é a velocidade sobre a frequência: seis metros.** **Daí saem o número de onda e o ômega, cada um com o seu dois pi.** Seis metros de comprimento de onda num varal de nove metros: cabe só uma onda e meia entre os postes.
[thoughtful] **A função de onda fica montada,** e o sinal de menos entre o x e o t diz que ela corre para a direita, para longe da mão. **E olha a conta a três metros da mão: três metros é meio comprimento de onda, então k x dá exatamente pi.** **O cosseno de pi menos ômega t é menos o cosseno de ômega t:** essa conta faz o movimento da mão de cabeça para baixo. Quando a mão sobe, ela desce.

## B3-1 · um pedaço de corda e as suas duas forças

[thoughtful] Agora sim, Newton. **Pega um pedaço da corda de comprimento delta x: a massa dele é a massa por metro vezes delta x.** Como a corda quase não entorta, o trecho inclinado tem praticamente o mesmo comprimento delta x da sua sombra na horizontal, então essa massa fecha. **As únicas forças são as do resto da corda puxando as duas pontas,** e cada uma aponta ao longo da corda, tangente.
[thoughtful] Duas hipóteses: o peso fica fora, porque a corda está deitada na mesa, e as inclinações são pequenas. **Com inclinação pequena, a corda quase não estica, e a tensão tem o mesmo tamanho dos dois lados.**
[curious] **Olha o triângulo na ponta: a parte vertical da força é a tensão vezes o seno de téta, e para ângulo pequeno o seno é quase a tangente, que é cateto vertical sobre cateto horizontal: a inclinação da corda.** **Já a parte horizontal é a tensão vezes o cosseno, quase a tensão inteira, e ela cancela dos dois lados.** A ponta da direita puxa para a direita com quase toda a tensão, a da esquerda puxa para a esquerda com o mesmo tanto, e as duas se anulam. Por isso o pedaço não escorrega para o lado: só sobe e desce. **Na rampa do triângulo do começo, a inclinação é zero vírgula dois: trocar seno por tangente erra só dois por cento.**

## B3-2 · a força vertical é uma diferença de inclinações

[thoughtful] **Na ponta da esquerda, o resto da corda puxa para trás, então a parte vertical vem com sinal de menos: menos a tensão vezes a inclinação em x.** **Na ponta da direita, mais a tensão vezes a inclinação em x mais delta x.** Pensa numa rampa subindo: na ponta da esquerda o fio de fora está mais baixo e puxa para baixo; na da direita está mais alto e puxa para cima. Por isso os sinais são opostos.
[thoughtful, emphatic] **Somando, a força vertical é a tensão vezes a diferença entre as duas inclinações.** Se a inclinação é a mesma nas duas pontas, as forças verticais se anulam. O pedaço só é empurrado quando a inclinação muda, ou seja, quando a corda está curvada.

## B3-3 · Newton e o limite: nasce a equação de onda

[thoughtful] **Segunda lei: massa vezes aceleração igual à força. De um lado, a massa do pedaço vezes a aceleração dele; do outro, a tensão vezes a diferença das inclinações.** **Divide tudo por delta x,** para a lei não depender do tamanho do pedaço que a gente escolheu.
[curious] **E agora encolhe o pedaço,** fechando o intervalo até sobrar um ponto só. **A diferença das inclinações dividida pela distância entre elas é exatamente a definição da derivada da inclinação:** aqui, quem está variando de um ponto para o outro é a própria inclinação, então o limite dá a derivada da derivada: a derivada segunda de y em relação a x, a curvatura.
[excited] **Sobra a massa por metro vezes a aceleração igual à tensão vezes a curvatura.** [short pause] **Passa a massa por metro para o outro lado, e está aí a equação de onda: a aceleração de cada ponto da corda é a tensão sobre a massa por metro, vezes a curvatura da corda ali.** Euler e D'Alembert chegaram nela por volta de mil setecentos e cinquenta. **E repara na unidade: newton por quilo por metro dá metro ao quadrado por segundo ao quadrado.** Como newton é quilo vezes metro por segundo ao quadrado, o quilo cancela e o metro fica ao quadrado: tem uma velocidade ao quadrado escondida aí dentro.

## B3-4 · resposta do gancho: quem acelera é quem está na curva

[curious] **Agora a pergunta do começo. Nas rampas a corda é reta, a curvatura é zero, então a aceleração é zero,** não importa quanto a conta esteja deslocada. A tensão puxa os dois lados com a mesma inclinação e as forças se anulam.
[thoughtful] **No bico, a inclinação vira de subida para descida num trechinho de poucos centímetros:** é uma curvatura enorme, com sinal de morro, negativa. **Multiplica pela tensão sobre a massa por metro, que aqui dá um, e a aceleração sai oito metros por segundo ao quadrado, para baixo:** quase a gravidade, não por estar lá no alto, mas pela virada brusca da corda ali. **Nas quinas da base, metade disso, para cima.** Quatro metros por segundo ao quadrado em contas que mal saíram da reta, só porque ali a corda começa a dobrar.
[thoughtful, emphatic] Então quem acelera numa onda é quem está na curva. É a mesma coisa que puxa uma mola de volta, só que agora o "quanto está fora do lugar" virou "quanto a corda está dobrada".

## B3-5 · a mesma equação, conta por conta

[curious] Dá para enxergar essa mesma equação de outro jeito, imaginando a corda como uma fileira de contas ligadas por fiozinhos esticados. **Cada conta é puxada pelos dois pedaços de fio dos lados, cada um com tensão sobre a distância vezes a diferença de altura.** **Com a massa de cada conta igual à massa por metro vezes a distância, sobra a tensão sobre a massa por metro, vezes uma diferença da diferença.**
[thoughtful] **Quando as contas ficam coladas, essa diferença da diferença dividida pela distância ao quadrado é a curvatura.** A cadeia de contas e a corda contínua obedecem à mesma lei; a corda é só a cadeia vista de longe.

## B4-1 · teste: qualquer forma que anda resolve?

[curious] Hora do teste de verdade: pega uma função qualquer de x menos v t, triângulo, pulso torto, o desenho que você quiser deslizando sem deformar, e testa se ela resolve essa equação. **Chama x menos v t de u. Derivando u no tempo sai menos v; no espaço sai um.**
[thoughtful] **Pela regra da cadeia, cada derivada no tempo puxa um menos v para fora; na segunda, os dois sinais de menos se cancelam e sobra v ao quadrado vezes a curvatura da forma.** **No espaço não aparece nada: sobra só a curvatura da forma.** **Coloca as duas na equação de onda:** de um lado, v ao quadrado vezes a curvatura daquela forma; do outro, a tensão sobre a massa por metro vezes exatamente a mesma curvatura, não importa qual seja o desenho.

## B4-2 · a velocidade sai da equação

[excited] [short pause] **Para isso valer com qualquer forma, o v ao quadrado tem que ser a tensão sobre a massa por metro. A velocidade da onda é a raiz da tensão sobre a massa por metro:** a segunda fórmula do cartão, saindo direto da equação, e ela ganha o seu certinho. A raiz é o tamanho da velocidade; o sentido fica por conta do sinal dentro da forma, como a gente vê já já. **Na nossa corda, um metro por segundo,** como a gente já sabia. É a mesma lógica de um violão: apertar a tarraxa aumenta a tensão e acelera a onda; usar uma corda mais grossa aumenta a massa por metro e freia a onda.
[thoughtful] **E com x mais v t a conta é a mesma, porque o sinal some no quadrado:** um pulso indo para a esquerda também é solução. **Qualquer forma, nos dois sentidos, sempre com a mesma velocidade.** A equação não sabe se a onda é um triângulo, um calombo ou uma senoide. Ela só fixa a velocidade.

## B4-3 · a senoide: cada conta faz um MHS

[thoughtful] **E a senoide, que é a onda da mão.** **Derivando duas vezes no tempo, o cosseno volta com menos ômega ao quadrado: a aceleração de cada conta é menos ômega ao quadrado vezes o deslocamento.** Isso é o MHS, conta por conta. **Derivando duas vezes no espaço, volta com menos k ao quadrado.**
[thoughtful] **Na equação de onda, o deslocamento cancela dos dois lados e sobra ômega sobre k igual à raiz da tensão sobre a massa por metro:** a velocidade de fase da senoide é a mesma velocidade de qualquer pulso. **E não confunde as duas velocidades: a conta mais rápida da nossa corda anda a dezesseis centímetros por segundo, seis vezes mais devagar que a onda.** A velocidade da onda depende só da corda; a velocidade da conta depende de quão forte e rápido a mão sacode.

## B4-4 · exemplo: o sinal no poço da mina

[happy] **Agora uma aplicação: uma corda de dois quilos e oitenta metros desce pelo poço de uma mina, esticada por uma caixa de minério de vinte quilos.** Alguém lá no fundo sacode a corda para mandar um sinal para cima.
[thoughtful] **A tensão é o peso da caixa: cento e noventa e seis newtons.** **A massa por metro é a massa da corda sobre o comprimento,** **e a raiz da tensão sobre a massa por metro dá oitenta e oito e meio metros por segundo:** mais de trezentos quilômetros por hora; o sinal sobe o poço em menos de um segundo. **Sacudindo duas vezes por segundo, cada comprimento de onda tem uns quarenta e quatro metros,** do tamanho de um prédio de quinze andares, **e cabem um vírgula oito comprimentos de onda na corda.**
[thoughtful] Um detalhe honesto: aqui a gente desprezou o peso da própria corda. Como cada trecho de cima também segura o peso da corda pendurada abaixo, a tensão cresce um pouco rumo ao topo, e o sinal vai acelerando enquanto sobe.

## B5-1 · o que a equação prevê: a corda solta se divide em dois

[curious] **E a equação ainda prevê uma coisa que ninguém adivinha. Puxa a corda pelo meio, num triângulo, e segura parada.** O que acontece quando solta? O triângulo desce inteiro, de volta para a reta?
[surprised] [short pause] **Solta. Ele se divide em dois triângulos com a metade da altura, um correndo para cada lado.** **A solução é a média de duas cópias da forma inicial, uma indo para a direita e outra para a esquerda.** **No instante zero as duas velocidades se cancelam,** porque enquanto uma cópia puxa cada conta num sentido, a outra puxa no sentido oposto; assim a corda parte do repouso, como estava na mão. No instante zero as duas cópias estão empilhadas uma sobre a outra, então metade mais metade, três centímetros com três centímetros, devolve o triângulo inteiro que você segurou. **E em três décimos de segundo os dois já se separaram:** cada metade só precisa andar meia base, trinta centímetros, a um metro por segundo.
[thoughtful] Essa é a solução de D'Alembert: tudo o que acontece numa corda longa é uma soma de formas indo para a direita e formas indo para a esquerda. É o mesmo que acontece quando alguém toca uma corda de violão, antes das pontas entrarem na história.

## S1 · síntese

[calm, satisfied] Recapitulando. **Uma onda é um terreno de duas variáveis: derivar no tempo conta a história de uma conta, derivar no espaço descreve a foto da corda.** **Newton num pedacinho de corda diz que a aceleração é a tensão sobre a massa por metro vezes a curvatura:** quem acelera é quem está na curva.
[thoughtful, emphatic] **Daí sai que qualquer forma anda sem deformar, com a raiz da tensão sobre a massa por metro, e que na senoide o comprimento de onda e o período se amarram por essa mesma velocidade.** É sempre a mesma briga: uma força que quer endireitar, a tensão, contra uma inércia que atrasa, a massa por metro. No som, muda só quem puxa e quem resiste; e até na luz reaparece a mesmíssima equação de onda.

## S2 · CTA e prévia

[curious] **E fica uma pergunta: a mão faz força, gasta energia, e a energia vai embora pela corda. Mas nenhuma conta sai do lugar. Quem leva essa energia?** No próximo vídeo a gente calcula quanta energia uma onda carrega e com que potência, e é dessa conta que sai o quanto um som é forte.
[happy] Se essa equação fez sentido, se inscreve e segue a sequência de ondas mecânicas, que daqui a pouco chega nas cordas de violão e no som. Até a próxima.
