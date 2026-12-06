# Narração v1.2 · yt_0079 · FÍSICA II · EP. 07 · Oscilador forçado, transiente e ressonância

Mesmo texto da fala da v1.1 com a 2ª rodada de refino (Gemini, filtrado: 26 trocas de frase, 1 recusada; lista em `fisica2_22t2_refino_v1_2_o_que_entrou.md`). Gatilhos em **negrito**, literais e na mesma ordem (112). Tags do ElevenLabs v4 em inglês, uma por trecho.

## H1 · por que só um ritmo faz o bloco enlouquecer?

[curious] E se alguém empurrar? Pega um bloco preso numa mola e segura a outra ponta da mola com a mão. Agora vai sacudindo a mão pra lá e pra cá, sempre com o mesmo tamanho de movimento, só mudando o ritmo. **Olha o traço da mão** em azul e o do bloco em laranja.
[thoughtful] **Bem devagar, o bloco simplesmente copia a mão:** vai junto, praticamente do mesmo tamanho, como se a mola fosse uma barra rígida.
[thoughtful] **Agora bem rápido. O bloco quase nem sai do lugar, e o pouco que ele mexe é ao contrário da mão:** a mão vai para a direita, o bloco vai para a esquerda.
[excited] **E agora o ritmo certo, mais ou menos uma ida e volta por segundo.** A mão continua mexendo os mesmos dois centímetros... [short pause] **E o bloco vai crescendo, crescendo, até passar de quinze centímetros, mais de sete vezes o movimento da mão.**
[curious] A mão é a mesma, a mola é a mesma, o bloco é o mesmo. Por que só um ritmo faz o bloco enlouquecer?

## A1 · bem-vindos e título

[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre quem manda no ritmo quando alguém sacode o oscilador.**
[thoughtful] Até aqui, o oscilador vivia sozinho. Com atrito, largado de um lado, ele vai morrendo: **a amplitude cai como uma exponencial, e cada vez balança menos.** Pensa num balanço de parquinho: sozinho, ele vai parando. Com alguém empurrando, ele não para nunca. Hoje entra um motor que não deixa o oscilador morrer. E aí o oscilador vai ter que escolher entre o ritmo dele e o ritmo do motor. Quem ganha essa briga?

## R1 · como você viu no ensino médio

[thoughtful] No ensino médio a ressonância aparece numa frase: **quando a frequência da força bate com a frequência natural do sistema,** **a amplitude fica máxima.**
[thoughtful] E vem com os exemplos famosos: **a cantora que quebra a taça com a voz, o balanço que vai cada vez mais alto, a tropa que precisa quebrar o passo para atravessar a ponte.**
[curious] Tudo isso faz sentido. Mas fica um monte de pergunta no ar. **Máxima quanto? Vai para o infinito? O bloco acompanha a força junto ou atrasado? E nos primeiros segundos, enquanto ainda está crescendo, o que acontece?** É aqui que a faculdade começa.

## B1-1 · a bancada com motor: a equação

[thoughtful] Vamos montar isso na nossa bancada. O bloco com a mola e o amortecedor de sempre, o pistão no óleo, preso no chão. Só que agora **o motor gira** numa frequência que a gente vai chamar de ômega. Ele empurra a ponta da mola pra lá e pra cá num cosseno, sempre com o mesmo curso, igual à mão do começo.
[thoughtful] **A mola agora puxa o bloco com a constante da mola vezes a diferença entre onde está a ponta e onde está o bloco.** **E o amortecedor freia com a constante de amortecimento vezes a velocidade**, sempre contra o movimento.
[thoughtful] **Segunda lei de Newton:** massa vezes aceleração é a soma dessas forças. **Passando tudo que tem o deslocamento para o lado esquerdo**, aparece a equação do oscilador amortecido, igualzinha, só que agora com a força do motor do lado direito.
[curious] E repara quem é a força máxima do motor: **a constante da mola vezes o curso da mão.** A força chega no bloco pela própria mola. Microfone, tímpano, balanço, elétron sacudido pela luz: todos obedecem a essa mesma equação.

## B1-2 · equação com segundo membro: x = x_h + x_p

[thoughtful] Essa equação tem uma coisa nova: um segundo membro que não depende do deslocamento. **Olha só para tudo o que está do lado esquerdo.** É o mesmo oscilador de antes: o termo da inércia, o do amortecimento e o da mola.
[thoughtful] **O oscilador livre, que vocês já conhecem, é a solução que zera esse lado.** **E suponha que alguém ache uma solução qualquer, uma só, que dê exatamente a força do motor.**
[thoughtful] Como derivar e multiplicar por constante são operações lineares, **a soma das duas dá zero mais a força do motor: também é solução.** **É como uma receita em que dá para somar ingredientes:** o que dá zero somado ao que reproduz a força continua reproduzindo a força. Como a solução livre já carrega as duas constantes para acertar a posição e a velocidade iniciais, não falta mais nada.
[thoughtful, emphatic] **toda solução é a solução livre mais uma solução particular.**

## B1-3 · dois ritmos: o próprio morre, o do motor fica

[thoughtful] As duas partes têm personalidades bem diferentes. **A solução livre é a de sempre: o oscilador no ritmo próprio dele, com uma exponencial que vai matando tudo.** **Depois de alguns segundos ela some.** Por isso tem nome: transiente, a parte que passa.
[thoughtful, emphatic] **A solução particular não morre nunca, porque o motor está o tempo todo repondo a energia que o atrito come.** Ela se chama estacionária. Não porque o bloco parou, mas porque a amplitude e o ritmo não mudam mais. Pensa numa corda de violão: você belisca, ela soa na nota dela e vai apagando. Mas se uma caixa de som do lado fica tocando outra nota, a corda passa a vibrar fraquinho na nota da caixa, enquanto a caixa tocar. Então, depois que o transiente vai embora, quem sobra é só a resposta ao motor. E é ela que a gente vai procurar agora.

## B2-1 · sem atrito: a tentativa C cos ωt

[thoughtful] Para enxergar a ideia, **primeiro tira o atrito.** Depois ele volta.
[curious] Se o motor mexe num ritmo, o mais natural é o bloco mexer no mesmo ritmo. **Então chuta um cosseno com a frequência do motor e uma amplitude que a gente ainda não sabe.**
[thoughtful] **Deriva duas vezes: o cosseno volta com menos ômega ao quadrado na frente.** **Substitui na equação e junta o que multiplica o cosseno.** Dos dois lados tem o mesmo cosseno, então é só igualar o que está na frente.
[thoughtful] **A amplitude é a força máxima do motor dividida pela constante da mola menos massa vezes ômega ao quadrado.** **E dividindo em cima e embaixo pela massa, aparece a frequência natural**, o ômega zero, deixando lá embaixo a diferença dos quadrados: ômega zero ao quadrado menos ômega ao quadrado. O chute funcionou. Esse jeito de resolver tem até nome bonito, solução particular por tentativa, mas no fundo é bom senso: o bloco dança na música que está tocando.

## B2-2 · devagar segue, rápido se opõe, no ritmo explode

[thoughtful] Agora lê essa fórmula nos três ritmos do começo. **Bem devagar, o ômega ao quadrado é pequeno e o termo da massa some: sobra a força dividida pela constante da mola, que é o próprio curso da mão.** **O bloco vai junto com a força.** Aqui **a mola manda**: o bloco tem tempo de sobra para acompanhar.
[thoughtful] **Bem rápido, quem some é a constante da mola: sobra menos a força dividida por massa vezes ômega ao quadrado.** O sinal de menos quer dizer que o bloco está do lado contrário da força, **e o ômega ao quadrado embaixo deixa ele cada vez menor.** Aqui **a inércia manda**: o motor troca de lado antes do bloco conseguir reagir. É por isso que a mola do carrinho de bebê funciona: as pedrinhas da calçada sacodem rápido demais, e o bebê quase não sente.
[curious] **E quando a frequência do motor chega na frequência natural, o denominador vai a zero, e a amplitude vai para infinito.** [short pause] Infinito? Calma, que a física não deixa.

## B2-3 · ressonância sem atrito: cresce em linha reta

[thoughtful] Vamos ver o que acontece de verdade, com o bloco **começando parado na posição de equilíbrio.** Como a solução do motor sozinha já começaria fora do zero, a parte livre entra com a mesma amplitude e o sinal trocado, para o bloco partir do repouso. **Somando a solução livre que acerta essas condições, a resposta completa fica assim**: a diferença de dois cossenos, um no ritmo do motor e outro no ritmo próprio.
[thoughtful] No ritmo exato, em cima e embaixo dá zero, uma indeterminação que a regra de L'Hôpital resolve. **Então deriva em relação à frequência do motor os dois, em cima e embaixo, e toma o limite.** Os dois sinais de menos se cancelam, e **sobra o tempo multiplicando um seno**: uma oscilação cuja amplitude **cresce em linha reta, sem parar**, volta após volta.
[thoughtful] **Na nossa bancada, seis vírgula três centímetros a mais a cada segundo, sem parar.** O motor empurra no momento certo em toda volta, e nada tira energia.
[curious] Repara que **fora do ritmo**, mas ainda perto dele, a mesma fórmula dá um batimento: os dois cossenos ora se somam, ora se cancelam. E **se o crescimento não para nunca**, algo tem que segurar: ou o atrito, ou a mola deixa de seguir a lei de Hooke e quebra.

## B3-1 · com atrito: quatro ponteiros e Pitágoras

[thoughtful] Agora com o atrito de volta. O bloco continua no ritmo do motor, mas não precisa mais estar junto ou do lado contrário: **ele pode estar atrasado de um ângulo qualquer, o atraso.** Na tela, esse ângulo é o delta.
[thoughtful] E aqui entra aquela ideia de que **cada termo é um ponteiro** girando. **Derivar um cosseno é girar o ponteiro um quarto de volta para a frente e multiplicar pelo ômega.** **Derivar de novo é girar mais um quarto: meia volta, oposto ao deslocamento.** É a mesma conta da derivada, só que desenhada.
[thoughtful] **Então o lado esquerdo da equação são três ponteiros:** o da mola, na direção do deslocamento; o do atrito, um quarto de volta adiantado; e o da massa, oposto ao da mola. E **a soma dos três** tem que ser o ponteiro da força do motor.
[excited] Os ponteiros da mola e da massa apontam em sentidos opostos, na mesma reta, então um desconta o outro, e o do atrito faz o ângulo reto. Um triângulo retângulo! **Pitágoras: a força ao quadrado é a soma dos dois catetos ao quadrado.** **Isola a amplitude: a força máxima dividida pela raiz da soma dos dois quadrados.** **E a tangente do atraso é o cateto do atrito sobre o cateto da mola menos a massa.**

## B3-2 · a curva A(ω): pico finito

[thoughtful] Agora a gente pode desenhar a amplitude para qualquer ritmo do motor. **Bem devagar, volta a força sobre a constante da mola, o bloco copiando a mão.** **Bem rápido, vai a zero.**
[thoughtful, emphatic] E no ritmo próprio acontece uma coisa linda: **a constante da mola menos massa vezes ômega zero ao quadrado dá exatamente zero.** Os ponteiros da mola e da inércia ficam do mesmo tamanho e se anulam, e o motor só tem que brigar com o atrito. **A amplitude no pico é a força dividida pela constante de amortecimento vezes ômega zero.** **Na nossa bancada, quinze vírgula oito centímetros**: aquele bloco enlouquecido do começo.
[thoughtful] Então o pico existe, mas é finito, e **a altura dele é inversamente proporcional ao atrito.** Olha o que acontece com **menos atrito**: o pico sobe. Com atrito grande, ele quase desaparece.

## B3-3 · o atraso δ(ω)

[thoughtful] E tem o atraso, que no ensino médio nem aparece. **Bem devagar, atraso zero: o bloco está junto com a força.** **Bem rápido, atraso de meia volta: o bloco está do lado oposto**, como a gente viu na bancada.
[thoughtful] Entre os dois, **o atraso desliza** de zero até meia volta, e quanto menor o atrito, mais brusca é essa virada. Na nossa bancada, devagar, o atraso é de dois graus e meio; rápido, de cento e setenta e seis graus. **No ritmo próprio, o denominador da tangente zera, a tangente vai a infinito, e o atraso é exatamente um quarto de volta.** E repara: **passando da frequência natural**, esse denominador fica negativo, o cateto troca de sentido e o ângulo passa de um quarto de volta; por isso o atraso não volta para zero, ele continua subindo até meia volta.
[thoughtful, emphatic] **E isso vale para qualquer atrito**, pequeno ou grande. Todas as curvas passam pelo mesmo ponto: um quarto de volta, na frequência natural. Guarda esse um quarto de volta, porque ele é o segredo da ressonância.

## B3-4 · por que a ressonância empurra a favor

[thoughtful] Olha o que um quarto de volta de atraso faz com o cosseno. **O deslocamento fica um seno.** **A velocidade, derivando, vira um cosseno.** **E a força do motor também é um cosseno: a força anda exatamente junto com a velocidade.**
[thoughtful] Quer dizer que o motor empurra sempre no mesmo sentido em que o bloco está indo. Nunca contra. **Ele só dá energia, em toda volta, e o atrito é o único que tira.** Fora do ritmo, em parte de cada volta o motor empurra a favor e em parte ele freia.
[happy] E é exatamente o que você faz **no balanço**: você não empurra quando a criança está vindo na sua direção, você empurra quando ela está indo embora. No ritmo dela e junto com a velocidade dela. [short pause] Isso é ressonância.

## B3-5 · onde fica o pico exato

[thoughtful] Um detalhe que o ensino médio passa por cima: **o pico da amplitude não fica exatamente na frequência natural.** A amplitude é máxima onde o que está dentro da raiz, no denominador, é mínimo. **Deriva em relação à frequência do motor e iguala a zero.** **Cancela o ômega e arruma:** **o pico fica na raiz de ômega zero ao quadrado menos duas vezes gama ao quadrado**, onde gama é o b sobre dois m, a medida do amortecimento. Isso fica um pouco abaixo da frequência natural. Lembra da oscilação livre amortecida? **Ela tirava um gama ao quadrado**; o pico da amplitude tira dois. E se o atrito for grande demais, o que está dentro da raiz fica negativo: o pico some e a curva só desce a partir do zero.
[thoughtful] Com atrito exagerado dá para enxergar o pico escorregando para a esquerda. **Na nossa bancada**, a diferença é de menos de meio por cento: some na espessura do traço. E se em vez do deslocamento a gente olhar a velocidade, **o pico fica exatamente na frequência natural**, sem correção nenhuma, porque é ali que a força anda junto com a velocidade o tempo todo. Então a frase do ensino médio está **quase certa**, e agora você sabe em que sentido.

## B4-1 · a solução completa: transiente + estacionário

[thoughtful] Agora junta tudo. **O movimento de verdade, desde que o motor liga, é a solução livre mais a estacionária.** Duas frequências misturadas: o ritmo próprio, morrendo, e o ritmo do motor, que fica.
[thoughtful] **A amplitude e a fase da parte livre se ajustam para acertar a posição e a velocidade do começo.** **Já a amplitude e o atraso da parte estacionária não dependem de nada disso: só do motor e do oscilador.** Olha **a soma**: no começo ela é bagunçada, uma mistura dos dois ritmos. Depois de uns segundos, a parte livre some, e a soma fica idêntica à estacionária. Os engenheiros chamam essa parte final de regime permanente: é o que um aparelho faz depois de ligado há um tempo.

## B4-2 · o motor apaga a memória

[thoughtful] Dá para ver isso começando o bloco de **três jeitos diferentes**: parado, puxado de um lado, ou jogado com velocidade. Logo que o motor liga, cada um vai para um lado.
[thoughtful] Mas o transiente cai com a exponencial. **Na nossa bancada, em dois segundos e meio sobra pouco mais de um terço; em dez segundos, dois por cento.** **Depois disso, os três estão fazendo exatamente o mesmo movimento.**
[thoughtful, emphatic] O motor apagou a memória de como tudo começou. Tanto faz se você ligou o ventilador com a hélice parada ou já girando: um minuto depois, ele está fazendo a mesma coisa. É por isso que, na prática, quase sempre só interessa a solução estacionária.

## B4-3 · no ritmo, partindo do repouso: cresce e satura

[thoughtful] E lembra daquele crescimento em linha reta, sem atrito? **Com atrito, partindo do repouso no ritmo certo, a amplitude cresce assim: a altura do pico vezes um menos a exponencial.**
[thoughtful] **No começo, ela sobe com a mesma inclinação do caso sem atrito, seis vírgula três centímetros por segundo**, porque nos primeiros instantes o bloco ainda mal se mexe e o atrito quase não freia nada. **Mas quanto maior a amplitude, mais rápido o bloco anda e mais o atrito tira.** Até que tudo que o motor entrega em uma volta, o atrito dissipa na mesma volta, e a amplitude **satura** nos quinze vírgula oito centímetros. Repara: o mesmo atrito que mata o transiente é o que segura o pico.

## B4-4 · fora do ritmo: o batimento que morre

[thoughtful] E fora do ritmo, partindo do repouso? Agora os dois ritmos são diferentes, mas parecidos. **Somados, eles ora se reforçam, ora se cancelam: o bloco faz um batimento**, cresce e encolhe, cresce e encolhe, como a gente viu sem atrito.
[thoughtful] Só que com atrito, **a parte do ritmo próprio vai morrendo, e o batimento vai sumindo junto.** Depois de uns dez segundos, sobra uma oscilação regular, no ritmo do motor, com cinco centímetros. É o mesmo vai e vem no volume que você escuta quando você está afinando um violão e duas cordas quase na mesma nota tocam juntas. Batimento no começo de um oscilador forçado é a assinatura do transiente.

## B5-1 · máquina de lavar: passar pela ressonância

[curious] Você já viu isso na sua casa. A máquina de lavar começa a centrifugar e, por alguns segundos, chacoalha a ponto de andar no chão. Depois acalma, mesmo girando mais rápido. Por quê?
[thoughtful] A roupa embolada de um lado é o motor: uma força que gira no ritmo do tambor. **A suspensão do tambor tem uma frequência natural baixinha, de alguns hertz.** **Na centrifugação, o tambor vai a mil e duzentas rotações por minuto, vinte voltas por segundo.**
[thoughtful] Acelerando, o tambor **passa pelo pico** da ressonância da suspensão: é o chacoalhão. **Lá em cima, o ritmo do motor está muito acima do natural: a inércia manda, e a resposta é pequena.** A máquina é projetada para passar rápido pelo pico e trabalhar bem acima dele.

## B5-2 · a taça de cristal (Three.js)

[curious] E a taça de cristal? Bate de leve com a unha e ela canta uma nota pura. **Essa nota é a frequência natural da borda, algumas centenas de hertz.** O que vibra é a borda, que **vira elipse**, volta a ser círculo e vira elipse para o outro lado.
[thoughtful] **O cristal tem muito pouco atrito interno, então o pico é altíssimo.** **Se alguém canta exatamente nessa nota**, forte e por vários segundos, cada onda de som empurra a borda junto com a velocidade dela, e a deformação vai crescendo, igualzinho ao nosso bloco.
[thoughtful, emphatic] **Até que a deformação fica tão grande que o vidro deixa de se comportar como mola**, e aí a nossa equação não vale mais... [short pause] ele trinca. Não é fácil, viu? Precisa de um som muito forte, bem afinado. Mas é a mesma física da bancada.

## B5-3 · carro, alto-falante, rádio, ponte

[thoughtful] E a ressonância aparece em todo canto. **O carro que vibra o painel numa rotação certa do motor, e passa quando você acelera.** **O alto-falante barato que zumbe numa nota específica**, a nota em que a caixa ressoa.
[thoughtful] **O rádio é ressonância de propósito: um circuito elétrico com a mesma equação, ajustado para responder forte à frequência de uma estação e quase nada às outras.** **E a tropa que atravessa uma ponte quebra o passo**, para a marcha não virar o motor no ritmo da ponte. Os três exemplos do ensino médio estavam certos. Agora você sabe a conta por trás deles.

## S1 · síntese

[calm, satisfied] Então a resposta da pergunta do começo. **Quando alguém sacode um oscilador, o movimento é a soma de dois: o ritmo próprio, que o atrito apaga em alguns segundos, e o ritmo do motor, que fica.** **E quanto o bloco responde depende de como o ritmo do motor se compara com o natural.** **Devagar, ele copia a força; rápido, ele fica do lado oposto e quase parado; e no ritmo próprio, a mola e a inércia se anulam, o atraso é um quarto de volta, a força empurra sempre a favor, e só o atrito segura a amplitude.** Por isso só um ritmo faz o bloco enlouquecer.

## S2 · CTA e gancho

[happy] Se agora você sabe por que só um ritmo faz o bloco enlouquecer, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que ressonância é só a taça quebrando.
[curious] E fica uma pergunta. **Com menos atrito, o pico não fica só mais alto: ele fica mais fino.** O rádio precisa disso para não pegar duas estações juntas. Quem decide a largura do pico, e quanta energia o motor gasta para manter tudo isso? No próximo vídeo, a gente mede.
[happy] Até a próxima!
