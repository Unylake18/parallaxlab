# Narração v3 · yt_0084 · FÍSICA II · EP. 12 · Cadeia de N massas e a corda

Fala FECHADA para a voz. É a v2 com o refino do Gemini (2ª rodada) filtrado pela Produção contra a física e as regras (2026-12-04). Gatilhos em **negrito** (1 negrito = 1 linha da coluna ou 1 evento de palco, na ordem); 116 gatilhos, 22 âncoras, mesma ordem da v2. Dois gatilhos mudaram de texto (B1-1 e B1-4, ver no fim). Tags do ElevenLabs v4 só destas: [curious], [thoughtful], [excited], [happy], [calm, satisfied], [short pause]; uma por trecho; nunca [slowly] nem [pause]. Pronúncia: letras latinas como a própria letra; "ômega", "phi" (passo de fase), "téta" (só no ângulo do fio, B2-1), "capa" (constante da mola do meio), "alfa", "mu", "pi". Esta é a fala que vai para a voz no HANDOFF FINAL.

## H1 · quantas contas fazem uma corda?

[curious] Um fio de um metro, bem esticado, com contas penduradas. Toda a massa que se mexe está nas contas: cada conta carrega o pedaço de fio que está em volta dela. **Mesmo fio, mesma tensão, a mesma massa por metro.** Com uma conta só, ela sobe e desce e leva dois segundos e vinte e dois centésimos para ir e voltar.
[thoughtful] **Agora troca por duas contas, depois três, sete, quinze, quarenta e sete.** O comprimento é o mesmo, a tensão é a mesma, a massa só foi dividida em pedaços menores. **E o período vai encostando num número redondo: dois segundos.** Mais contas, e ele quase não muda mais.
[curious] Mas o mais bonito não é esse. **Olha os outros dois jeitos de balançar.** Com três contas, os períodos saem quebrados, sem nenhuma relação simples entre si. **Com quarenta e sete, eles ficam dois, um e dois terços de segundo: a mesma escada de uma corda de violão,** o dobro, o triplo da frequência.
[curious] **Então em algum momento uma fileira de contas vira uma corda. Quantas contas fazem uma corda? E de onde sai essa escada?**

## A1 · bem-vindos e título

[happy] Fala, pessoal! Bem-vindos ao Parallax Lab. **Hoje a gente sai de duas massas presas por molas e chega numa corda de violão, sem pular nenhum degrau.**
[thoughtful] Começa com um sistema simples: duas massas presas por três molas. **Quando as duas saem juntas, para o mesmo lado, a mola do meio nem trabalha, e elas balançam a quatro radianos por segundo.** **Quando saem em sentidos opostos, a mola do meio é esticada dos dois lados, e o ritmo dobra: oito radianos por segundo.**
[thoughtful] **Dois graus de liberdade, dois modos.** Com duas massas, ainda dá para achar esses dois modos num truque: somando e subtraindo as equações. Só que com três massas, ou quarenta e sete, não existe truque à vista. Hoje a gente troca o truque por uma receita que vale para qualquer número de massas, e essa receita tem nome: autovetor.

## R1 · como você viu no ensino médio

[thoughtful] Essa escada você já viu no ensino médio. **A frequência do harmônico de número n é n vezes a velocidade da onda sobre duas vezes o comprimento da corda.** **A velocidade vem pronta: raiz da tensão sobre a massa por metro.** **E a figura é uma onda estacionária, com nós presos nas pontas.**
[curious] Tudo certo, e tudo decorado. **Por que só números inteiros? E de onde sai essa raiz?** No ensino médio a corda já nasce contínua. Hoje a gente constrói a corda conta por conta, e as duas fórmulas vão aparecer sozinhas no fim da conta.

## B1-1 · as equações em forma de matriz

[thoughtful] Começa pela força em cada massa, chamando de k a constante das molas das paredes e de capa a constante da mola do meio. **Na primeira, a mola da parede puxa de volta na proporção do deslocamento dela, e a mola do meio puxa com capa vezes o quanto ela foi esticada, que é a diferença entre os dois deslocamentos.** **Na segunda é a mesma história, só trocando os papéis.**
[thoughtful] **Abrindo os parênteses e juntando os termos parecidos,** cada linha vira um número vezes o deslocamento da primeira mais um número vezes o da segunda. Note o padrão: na diagonal aparece a soma das duas constantes, e fora dela aparece menos capa, igualzinho nas duas linhas. **Isso é uma matriz.** A gente empilha os deslocamentos num vetor, guarda as massas na matriz das massas e as constantes na matriz das molas. Assim, as duas equações viram uma linha só: matriz das massas vezes o vetor aceleração, igual a menos a matriz das molas vezes o vetor deslocamento. **Colocando os números do nosso sistema, a matriz das molas sai simétrica, com o mesmo menos doze dos dois lados da diagonal:** simétrica porque a mola do meio puxa as duas massas com a mesma intensidade, em sentidos opostos: ação e reação.
[curious] **Agora solta só a primeira massa.** O movimento é uma bagunça: uma balança, passa a energia para a outra, volta. Dentro dessa bagunça estão escondidos os dois modos. A matriz vai entregar os dois de uma vez.

## B1-2 · o que é um modo: a aceleração aponta de volta

[thoughtful] O que é um modo? **É um padrão de deslocamentos, um vetor v, que balança inteiro num ritmo só:** cada massa faz um cosseno com a mesma frequência angular ômega, cada uma com a sua amplitude. **Derivando duas vezes, a aceleração é menos ômega ao quadrado vezes o mesmo padrão.** **Colocando na equação, o cosseno sai dos dois lados.**
[thoughtful] **E sobra a condição: a matriz das molas aplicada no padrão dá o mesmo padrão, só multiplicado por ômega ao quadrado e pela massa.** Um vetor que a matriz só estica, sem girar a direção dele, tem nome: autovetor. E o ômega ao quadrado que aparece ali é o autovalor. Com a matriz das massas no meio, o nome completo é autovalor generalizado, que é a mesma coisa que o autovalor da inversa da matriz das massas vezes a matriz das molas.
[curious] Dá para ver isso no plano das configurações. Cada ponto aqui é uma foto das duas massas: na horizontal o deslocamento da primeira, na vertical o da segunda. A seta verde é a aceleração que as molas dão para aquela foto. **Gira o ponto:** quase sempre a seta aponta torto, fora da direção do centro, e o movimento entorta. **Só em duas direções ela aponta reto de volta para o centro:** as duas diagonais. Ali cada massa é puxada de volta na proporção exata do próprio deslocamento, e o padrão inteiro vai e volta sem mudar de forma. Isso é um modo normal.

## B1-3 · o determinante escolhe as frequências

[thoughtful] **Passa tudo para o mesmo lado: a matriz das molas menos ômega ao quadrado vezes a matriz das massas, aplicada no padrão, dá zero.** Agora pensa: se essa matriz tivesse inversa, a gente multiplicava pela inversa e o padrão dava zero, ou seja, nada se mexe. Para existir um padrão de verdade, a matriz não pode ter inversa. **E matriz sem inversa é matriz com determinante zero.**
[thoughtful] **Coloca os números do nosso sistema:** na diagonal entra o meio quilo de cada massa multiplicando ômega ao quadrado, fora dela fica a mola do meio. **Determinante dois por dois, aquele de sempre: produto da diagonal principal menos o produto da outra.** Aparece um quadrado menos cento e quarenta e quatro, e cento e quarenta e quatro é doze ao quadrado. **Um quadrado que vale doze ao quadrado só tem duas saídas: o que está dentro vale mais doze ou menos doze.** Daí é isolar o ômega ao quadrado, uma conta de primeiro grau em cada caso, e tirar a raiz positiva, porque a frequência angular é sempre maior que zero.
[happy] **E saem as duas frequências: quatro e oito radianos por segundo.** Exatamente os dois ritmos do começo, sem truque nenhum. O determinante é uma peneira: de todos os ritmos possíveis, ele deixa passar só os que têm um padrão que acompanha.

## B1-4 · e o determinante entrega os padrões

[thoughtful] Com a frequência escolhida, o padrão sai da própria matriz. **Para a primeira frequência, sobra doze na diagonal e uma linha da matriz vira menos a outra.** **E as duas dizem a mesma coisa: a amplitude da primeira massa é igual à da segunda. O padrão é um, um:** as duas para o mesmo lado. **Para a segunda frequência, a matriz fica toda com menos doze.** **E a linha agora diz que uma amplitude é menos a outra: um, menos um,** as duas em oposição. **A bancada mostra os dois,** e são as duas diagonais do plano.
[thoughtful] Note que a amplitude geral do padrão não sai da conta, só a proporção entre as massas. Faz sentido: um modo pode vibrar grande ou pequeno, e quem escolhe isso é o jeito que você solta o sistema.
[curious] **E agora a receita escala: N massas dão uma matriz N por N, o determinante dá uma equação de grau N em ômega ao quadrado, e saem N modos.** Vamos usar isso numa coisa que vai crescer até virar corda.

## B2-1 · contas num fio esticado: a força da tensão

[thoughtful] Agora o aparato que vai crescer, e ele é o fio do começo: um metro de fio leve, esticado com dois newtons, e três contas de meio quilo dividindo esse metro em quatro pedaços de vinte e cinco centímetros. As contas sobem e descem. **Olha de perto uma conta e as duas vizinhas.** A lupa dá zoom numa conta qualquer do meio, a conta j, entre a vizinha de trás e a vizinha da frente.
[thoughtful] O fio puxa a conta ao longo dele mesmo, com a força da tensão. Quando o fio inclina, o pedaço vertical dessa força é a tensão vezes o seno do ângulo téta. **Para ângulo pequeno, o seno do ângulo téta é praticamente a tangente,** porque o cosseno fica praticamente igual a um, e pelo mesmo motivo o fio quase não estica, então a tensão fica a mesma. **E a tangente sai do triângulo: a diferença de altura sobre a distância entre as contas.**
[thoughtful] **Cada pedaço de fio puxa a conta para cima se a vizinha daquele lado estiver mais alta, e para baixo se estiver mais baixa,** sempre com a tensão vezes a inclinação daquele pedaço, que é a altura da vizinha menos a altura da conta, sobre a distância. Aqui no desenho a conta está mais alta que as duas vizinhas, então os dois pedaços puxam para baixo. **Juntando os dois, aparece a altura da vizinha da frente, menos duas vezes a altura da conta, mais a altura da vizinha de trás.**
[thoughtful] Põe o dois em evidência, e sobra a média das duas vizinhas menos a altura da conta. **E isso tem uma leitura linda: cada conta é puxada para a média das duas vizinhas.** Se ela está acima da média, desce; se está abaixo, sobe; se está exatamente na média, a força é zero, porque ali o fio está reto, só inclinado. Guarda essa frase, ela é a corda inteira no fim.

## B2-2 · três contas: a matriz da corda

[thoughtful] **Para cada conta vale a mesma equação, e as pontas presas são contas que nunca se mexem: altura zero.** **Escrevendo as três de uma vez, aparece uma matriz com dois na diagonal e menos um logo do lado,** zero no resto, multiplicando o vetor y, que são as três alturas, as mesmas das barras aqui embaixo. A primeira conta não toca a terceira, elas não conversam direto, e por isso os cantos da matriz são zero.
[thoughtful] **O fator da frente é a tensão sobre massa vezes distância, que tem unidade de ômega ao quadrado, e com o nosso fio dá dezesseis por segundo ao quadrado,** um ômega zero de quatro radianos por segundo. É o mesmo papel da constante da mola sobre a massa, só que agora quem faz o papel de mola é a tensão.
[thoughtful] **Procurando um modo, cada conta faz um cosseno com a mesma frequência; e a equação de cada conta vira: um número vezes a amplitude dela, menos as amplitudes das vizinhas, igual a zero.** **Esse número aparece tanto que merece um nome: c, dois menos ômega ao quadrado sobre ômega zero ao quadrado.** Ele é adimensional, e cada valor de c fixa uma frequência: quanto maior o c, menor o ômega. E é isso que deixa a diagonal da matriz limpa, só com c.

## B2-3 · o determinante três por três, linha a linha

[thoughtful] **Para existir um modo, o determinante dessa matriz tem que ser zero, como antes.** Agora ele é três por três. **A gente abre pela primeira linha: c vezes o determinante pequeno que sobra, menos o menos um vezes o outro determinante pequeno, e o zero não contribui.** Cada determinante pequeno é produto da diagonal menos produto de fora, que a gente já sabe fazer.
[thoughtful] **Juntando os termos: sobra c ao cubo menos dois c, e o c sai em evidência.** **Um produto só dá zero se um dos fatores for zero: ou o próprio c é zero, ou c ao quadrado é dois, e aí vale raiz de dois com os dois sinais.**
[thoughtful] **Voltando para ômega: ômega ao quadrado é ômega zero ao quadrado vezes dois menos c, e com o dezesseis do nosso fio saem as três frequências, uma perto de três, outra perto de cinco e meio e a última perto de sete e meio radianos por segundo.** Como o c entra subtraindo, o c positivo, raiz de dois, dá a frequência mais baixa, e o c negativo, menos raiz de dois, dá a mais alta. E a mais baixa é exatamente a daquele fio do começo: dois pi dividido por ela dá os dois segundos e cinco centésimos da corda de três contas. Três contas, três frequências, exatamente como a receita prometeu.

## B2-4 · os três modos de três contas

[thoughtful] Cada valor de c entrega o seu padrão, e a conta é curtinha: a primeira linha diz que a amplitude do meio é c vezes a da ponta. **Para c igual a raiz de dois: um, raiz de dois, um. As três sobem juntas, a do meio mais alta. É o modo mais grave,** três vírgula zero seis radianos por segundo.
[thoughtful] **Para c igual a zero: a do meio fica parada e as das pontas vão em oposição.** A conta do meio vira um nó: as duas vizinhas estão em lados opostos, a média delas é zero, e a conta fica exatamente na média, sem força nenhuma. **Para c igual a menos raiz de dois: as das pontas sobem e a do meio desce, mais fundo.** É o modo mais agudo.
[thoughtful] **Quanto mais o fio dobra entre as contas, maior a inclinação, maior a força que puxa cada conta de volta, e mais rápido o modo balança.** É por isso que os modos se ordenam pelo número de dobras.

## B2-5 · padrões perpendiculares: puxar o meio

[thoughtful] Os três padrões têm uma propriedade escondida. **Multiplica entrada por entrada e soma: o produto escalar de dois modos diferentes dá zero.** Eles são perpendiculares, como os eixos de um gráfico em três dimensões. E isso não é sorte: a matriz é simétrica, e matriz simétrica sempre dá autovetores perpendiculares quando as frequências são diferentes.
[curious] E isso serve para uma coisa muito prática: prever o movimento quando você desloca quatro centímetros só no centro. **Puxa só a conta do meio e solta.** **Esse começo, zero, um, zero, é uma soma dos três modos,** e o quanto entra de cada um sai por projeção, igual a achar a sombra de um vetor num eixo: **produto escalar com o modo, dividido pelo tamanho do modo ao quadrado.**
[thoughtful] **Entra um pouco do primeiro, a mesma quantidade com o sinal trocado do terceiro, e nada do segundo.** O segundo modo tem um nó bem no meio, então puxar o meio não consegue excitá-lo. Acompanha nas barras e nos gráficos: só entram o primeiro e o terceiro modos, e os dois têm as pontas iguais, então as duas contas das pontas fazem exatamente o mesmo movimento o tempo todo.
[curious] Falta ver o ritmo. **O terceiro modo é um mais raiz de dois vezes mais rápido que o primeiro: dois vírgula quarenta e um, um número quebrado.** Por isso os dois modos nunca voltam juntos ao mesmo ponto, e esse movimento nunca se repete direitinho. Uma corda de violão tocada no meio também perde o segundo harmônico, mas o som dela se repete. Três contas ainda desafinam; a corda não. Segura essa diferença.

## B3-1 · o palpite: os modos são senos amostrados

[curious] Vamos olhar esses três padrões de um jeito novo. **Desenha um seno por cima do primeiro modo, de uma ponta presa à outra.** As três contas caem em cima dele. **As alturas são o seno de quarenta e cinco, de noventa e de cento e trinta e cinco graus:** as duas das pontas iguais e a do meio raiz de dois vezes maior, exatamente a proporção do primeiro modo.
[thoughtful] **O segundo modo é um seno que dá uma volta inteira: noventa, cento e oitenta, duzentos e setenta graus.** **E o terceiro, um seno ainda mais apertado.** As contas estão amostrando senos, como fotos tiradas de um seno em três pontos.
[thoughtful] Então a aposta para N contas é natural: **a amplitude da conta de número j é o seno de j vezes um ângulo phi,** que é o passo de fase phi, o quanto o seno avança de uma conta para a próxima. **E a equação que cada conta tem que cumprir é a mesma de antes:** c vezes a amplitude dela menos as das duas vizinhas, igual a zero. Vamos ver se o seno passa no teste.

## B3-2 · o seno passa no teste

[thoughtful] O teste usa uma identidade clássica da trigonometria, a soma de senos. **O seno de um ângulo mais phi, somado com o seno do mesmo ângulo menos phi, dá duas vezes o seno do ângulo vezes o cosseno de phi.** **No desenho: soma as duas vizinhas** e dá a do meio, esticada, ou invertida se o cosseno for negativo, pelo fator dois cosseno de phi.
[thoughtful] **Colocando na equação da conta, o seno de j phi aparece nos dois termos e sai em evidência.** Num modo de verdade esse seno precisa ser diferente de zero em pelo menos uma conta, senão nada se mexe, então quem é obrigado a zerar é o outro fator. E sobra uma condição que não depende de j: vale para todas as contas ao mesmo tempo, o que era exatamente o que a gente precisava. **O número c é dois cosseno de phi.**
[thoughtful] **Voltando para ômega: ômega ao quadrado sobre ômega zero ao quadrado é dois menos dois cosseno de phi, que pela fórmula do arco metade é quatro seno ao quadrado de phi sobre dois.** **Tirando a raiz: ômega é duas vezes ômega zero vezes o seno de phi sobre dois.** O seno passou no teste. Falta dizer quais phis são permitidos.

## B3-3 · as pontas presas escolhem os ângulos: N contas, N modos

[thoughtful] Numerando as contas de um até N, os dois suportes ficam nas posições zero e N mais um: são como duas contas extras, pregadas, que nunca se mexem. **Na ponta da esquerda, a conta zero, o seno de zero já é zero: de graça.** **Na ponta da direita, a conta N mais um, o seno de N mais um vezes phi também tem que dar zero.** **Isso só acontece quando N mais um vezes phi é um múltiplo de pi: phi é n pi sobre N mais um.**
[curious] E agora um detalhe bonito. Com três contas, **tenta n igual a quatro:** o seno passa por zero bem em cima de cada conta, nada se mexe, não é modo nenhum. **E cinco:** o seno é mais apertado, mas nas contas ele cai exatamente nas alturas do modo três, de cabeça para baixo. É o mesmo movimento das contas. O zero também deixa todas as contas paradas, e qualquer n maior que N repete algum padrão de antes, de cabeça para baixo ou não, ou zera tudo. Ondulação mais fina que o espaço entre as contas simplesmente não existe para elas.
[thoughtful] **Então n vai de um até N, e acabou: N contas, N modos,** como a receita da matriz tinha prometido. Só que agora a gente tem a fórmula de todos de uma vez.

## B3-4 · a fórmula de todos os modos e o teto

[thoughtful] **Juntando tudo: a frequência do modo n é duas vezes ômega zero vezes o seno de n pi sobre duas vezes N mais um.** Essa é a fórmula de Lagrange para a cadeia de contas.
[thoughtful] **Conferindo com três contas, cada seno fazendo a sua parte, saem os mesmos três números do determinante,** agora sem determinante nenhum. No gráfico de ômega contra o número do modo, os pontos caem num arco de seno.
[curious] E esse arco tem um teto. **O seno nunca passa de um, então nenhum modo passa de duas vezes ômega zero.** **Com dez contas** dá para ver melhor. Aqui as contas são as mesmas, com a mesma massa e o mesmo espaçamento, então ômega zero continua quatro: a fila só ficou mais comprida. O arco sobe e achata. **O modo mais alto é aquele em que cada conta vai contra as vizinhas, um ziguezague:** é o fio mais dobrado possível. Não tem como dobrar mais com aquelas contas: com cada vizinha indo sempre para o lado oposto, a força de volta por deslocamento é a maior possível, e é isso que crava o teto em duas vezes ômega zero. Uma cadeia de contas tem uma frequência máxima; guarda isso, porque a corda vai perder esse teto.

## B4-1 · encher a corda de contas

[thoughtful] Chegou a parte que responde à pergunta do começo. A gente vai encher o fio de contas sem mudar o fio: o mesmo metro, a mesma tensão, os mesmos dois quilos por metro. **Então a distância entre as contas é o comprimento sobre N mais um, e a massa de cada conta é a massa por metro vezes essa distância.** Contas menores e mais leves, mais coladas.
[thoughtful] **O ômega zero cresce: a massa vezes a distância cai com o quadrado de N mais um, então a raiz da tensão sobre ela cresce com N mais um, e com o nosso fio dá N mais um radianos por segundo.** Contas mais leves e mais perto são puxadas com mais força por unidade de massa, e isso faz ômega zero crescer; mas dentro do seno o ângulo encolhe, e na mesma proporção. Nessa disputa, quem ganha?
[curious] **Olha o modo mais grave com três contas:** um pouquinho acima de três. **Com sete contas,** sobe um pouco. **Com quinze,** sobe bem menos. **Com quarenta e sete,** quase parou de mudar, e na tela as contas já estão tão juntas que quase parecem um fio contínuo.
[excited] **O número está encostando em pi!** E no gráfico, os primeiros pontos colam numa reta que sai da origem. A corda está nascendo.

## B4-2 · a conta do limite: de onde saem o n e a raiz

[thoughtful] Vamos fazer essa conta. **Para os primeiros modos, n bem menor que N, o ângulo dentro do seno é pequeno, e seno de um ângulo pequeno é o próprio ângulo,** em radianos. **Então ômega ene fica duas vezes ômega zero vezes n pi sobre duas vezes N mais um, e N mais um é o comprimento sobre a distância entre as contas:** aparece ômega zero vezes a distância. O dois de cima corta com o dois de baixo.
[excited] **E aqui está a mágica: ômega zero vezes a distância é a raiz da tensão vezes a distância sobre a massa da conta. Mas a massa da conta é a massa por metro vezes a distância, e a distância some.** Sobra raiz da tensão sobre a massa por metro. É o empate da disputa de antes: o que fazia o ômega zero crescer compensa o que fazia o ângulo encolher. Nenhum detalhe das contas sobreviveu: nem quantas são, nem quanto pesa cada uma.
[thoughtful] **Resultado: ômega ene é n pi sobre o comprimento, vezes a raiz da tensão sobre a massa por metro.** A frequência cresce em degraus iguais: um, dois, três vezes a primeira. **E a forma: o seno de j phi ene vira o seno de n pi x sobre L,** porque j vezes a distância é a posição x da conta. **Olha os outros modos:** um seno com uma barriga, com duas, com três, e as contas viram pontos de uma curva lisa.

## B4-3 · a ponte se fecha: a fórmula do ensino médio, deduzida

[thoughtful] **Para passar para frequência em hertz, divide por dois pi: n sobre duas vezes o comprimento, vezes a raiz da tensão sobre a massa por metro.** **Chama essa raiz de v, e olha o cartão: é a fórmula do ensino médio, e a velocidade da onda que vinha pronta.** O n inteiro vem das pontas presas, a raiz vem da conta do limite, e as duas ganham o seu certinho.
[thoughtful] **E o comprimento de onda de cada modo é a velocidade sobre a frequência: duas vezes o comprimento da corda sobre n.** Uma barriga é meio comprimento de onda, como no desenho. E o seno de n pi x sobre L zera nas duas pontas: são os nós presos do cartão, que também ganham o seu certinho.
[happy] **Testa num contrabaixo gigante:** uma corda de cinco metros, quarenta gramas por metro, esticada com mil e seiscentos newtons. **Passa os gramas para quilos, e a velocidade da onda sai duzentos metros por segundo,** mais da metade da velocidade do som no ar. **A fundamental é essa velocidade sobre duas vezes o comprimento: vinte hertz,** o som mais grave que um ouvido humano escuta, e os harmônicos quarenta e sessenta. A mesma escada do violão, só que num contrabaixo, e saindo de uma fileira de contas.

## B4-4 · o que a corda ganha e o que a cadeia guarda

[thoughtful] Agora dá para responder quantas contas fazem uma corda. **O erro do modo mais grave cai com o quadrado do número de contas: com três, dois vírgula seis por cento; com quarenta e sete, dois centésimos de por cento.** Esse erro é exatamente o pedaço do seno que a gente jogou fora quando trocou o seno pelo ângulo. Para os modos de cima precisa de mais contas, porque cada barriga tem que ter várias contas dentro. A regra é: o comprimento de onda tem que ser muito maior que a distância entre as contas.
[curious] **E uma corda de aço de violão,** de sessenta e cinco centímetros, é uma fila de perto de dois vírgula seis bilhões de átomos. Para o ouvido, isso é infinito: o erro some de vez. **A corda ganha infinitos modos, a escada de harmônicos exata, e perde o teto.** É por isso que o violão soa afinado e as três contas desafinavam.
[thoughtful] No modelo de corda contínua o teto some, mas na natureza ele não some. **Num cristal,** os átomos são contas e as ligações químicas são molas, a distâncias de um terço de nanômetro. **Ali a cadeia aparece de verdade: as vibrações têm frequência máxima,** na casa de cinco trilhões de vezes por segundo, e isso aparece no calor que um sólido consegue guardar.
[thoughtful] **Então a corda é a cadeia vista de longe,** quando a ondulação é tão comprida que não enxerga mais as contas.

## S1 · síntese

[calm, satisfied] Recapitulando. **Um modo normal é um padrão que a matriz das molas só estica: um autovetor, com ômega ao quadrado como autovalor, e o determinante escolhe as frequências.** **Numa fileira de N contas, os autovetores são senos amostrados nas contas, há exatamente N deles, e as frequências caem num arco de seno com teto.**
[thoughtful] **E quantas contas fazem uma corda? Tantas que a ondulação não enxerga mais o espaço entre elas.** Aí o arco vira reta, o n vira a escada dos harmônicos e a raiz da tensão sobre a massa por metro vira a velocidade da onda. Lagrange fez essa conta em mil setecentos e cinquenta e nove, e é ela que conecta tudo o que oscila com tudo o que ondula.

## S2 · CTA e prévia

[curious] **No próximo vídeo, a gente junta tudo do módulo em exercícios: duas massas, batimento e a cadeia de contas.** Já fica um desafio: com quatro contas no mesmo fio, qual é a frequência angular do modo mais grave, em radianos por segundo? Deixa a sua conta nos comentários.
[thoughtful] E imagina o que acontece se você der um puxão rápido numa conta só, perto da ponta. A perturbação não fica ali: ela anda pelo fio, de conta em conta, como uma fila de dominós. Essa caminhada é uma onda, e é dela que o próximo módulo inteiro vai tratar. Se curtiu, se inscreve no canal e até a próxima.

---

## Registro do refino (Gemini, 2ª rodada, 43 propostas + 2 alertas)

**Entraram como vieram (ou quase):** 1, 2, 3, 6, 8, 10, 12, 16, 19 (reescrita curta), 21, 24, 25, 26, 27, 28, 29, 30, 31, 33, 35, 37, 39, 40, 41, 42.
**Entraram adaptadas (a física ou a fala pediu ajuste):**
- 4 e 5 (B1-1): "kappa" virou "capa" (letra grega pelo nome); "Nota" virou "Note"; "mesma força" virou "mesma intensidade, em sentidos opostos: ação e reação"; a definição de k e capa entrou antes do gatilho.
- 7 (B1-2): tag e "girar a direção" entram; "inversa da matriz das massas vezes a matriz das molas" entra.
- 9 (B1-3): travessões viraram vírgulas (a voz respira melhor); a raiz positiva entra.
- 11 (B1-4): "Note", "amplitude geral", "proporção entre as massas".
- 13 (B2-1): reescrita ("o pedaço vertical é a tensão vezes o seno do ângulo téta"); a explicação do cosseno ≈ 1 entra.
- 14 (B2-1): a convenção de sinal entra como a inclinação "altura da vizinha menos a altura da conta, sobre a distância" (sem repetir o gatilho).
- 15 (B2-1): "Põe o dois em evidência" (o texto do Gemini estava truncado); "fio todo torto" virou "o fio está reto, só inclinado" (conta na média = três pontos alinhados).
- 17 (B2-2): sem o "lâmbda solto" (o λ nunca aparece no vídeo); fica "quanto maior o c, menor o ômega" e "diagonal limpa, só com c".
- 18 (B2-3): "raiz positiva/negativa" era ambíguo; virou "c positivo, raiz de dois" e "c negativo, menos raiz de dois"; sai "do gancho".
- 20 (B2-5): sem "x, y e z" (para não confundir com o vetor y); entra a razão da perpendicularidade (matriz simétrica).
- 22 (B2-5): redigida de forma direta (só entram o 1º e o 3º modos, de pontas iguais).
- 23 (B2-5): "Falta ver o ritmo" no lugar de "presta atenção"; entra o porquê de nunca se repetir.
- 32 (B3-4): entra a explicação do ziguezague (cada vizinha para o lado oposto: ω² = 4ω₀²).
- 34 (B4-1): o "cabo de guerra" entra, sem o "sem parar" (ω₀ cresce, mas o produto é finito).
- 36 (B4-2): o "empate da disputa" foi para depois de "a distância some", onde ele é verdade (antes seria spoiler da mágica).
- 38 (B4-3): "A mesma escada do violão, só que num contrabaixo".
- 43 (S2): "imagina o que acontece" no lugar de "presta atenção".
**Alertas dentro de gatilhos (aceitos):**
- **B1-4:** `[[12, −12], [−12, 12]]` tem linhas OPOSTAS, não iguais; só a 2ª frequência dá linhas iguais. O gatilho passa a **"Para a primeira frequência, sobra doze na diagonal e uma linha da matriz vira menos a outra."** Erro meu da v2, corrigido.
- **B1-1:** "kappa" virou "capa" no gatilho (`...e a mola do meio puxa com capa vezes o quanto ela foi esticada...`). Outras grafias não mudam.
**Erro meu pego pelo refino:** a v2 tinha `[thoughtful, emphatic]` em 9 trechos e `[short pause]` somada a outra tag em 3 (B1-3, B3-4, B4-3). Todos corrigidos nesta v3 (uma tag por trecho, só da lista).
**Menções ao ensino médio na fala:** R1 (2), B3-2 (0, trocada por "identidade clássica"), B4-3 (1) + os cartões da tela. Dentro do limite (≤ 5).
