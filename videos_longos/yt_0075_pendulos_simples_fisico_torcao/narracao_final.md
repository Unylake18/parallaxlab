# Narração v1.2 (refino Gemini filtrado; base v1.1) · Física II 2.1-T3 (yt_0075 · EP. 03) · Pêndulos: simples, físico e de torção

22 âncoras, 92 gatilhos em **negrito** (literais; um alterado: B2-2, "ômega vezes o tempo", sem t solto), 4.066 palavras ≈ 22,6 min a 3 palavras/s (v1.1: 3.662 ≈ 20,3 min).

## H1 · com gravidade no lugar da mola, ainda é MHS?

[curious] Fica a pergunta: no lugar da mola, coloca a gravidade. Um fio, uma bolinha, e mais nada. Isso ainda é movimento harmônico simples? Vamos testar com dois pêndulos idênticos, mesmo fio, mesma bolinha. **Um eu solto de dez graus, o outro de setenta.**
[thoughtful] No começo parece que tudo bem: eles passam pelo meio quase juntos. Mas repara no da direita, a cada volta ele chega um pouquinho depois. **Uma, duas, três... e na quinta, um está indo enquanto o outro volta.** Descompassaram. Com a mola, puxão grande ou pequeno dava sempre o mesmo ritmo. Aqui, não.
[curious] Agora outro teste: dois pêndulos de ângulo pequeno, só que **um com uma bola de aço e o outro com uma bola de madeira**, bem mais leve. E eles seguem juntinhos, volta após volta.
[thoughtful, emphatic] Então a resposta honesta é: quase. O tamanho do balanço importa; a massa da bola, não. Hoje a gente vai descobrir exatamente por quê.

## A1 · bem-vindos e título

[happy] Bem-vindos ao Parallax Lab. **Hoje é dia de pêndulo: o simples, o físico e o de torção.**
[thoughtful] Até aqui a nossa bancada foi a mola: **uma força que puxa de volta na proporção do afastamento, aceleração igual a menos ômega ao quadrado vezes a posição, e o resultado é o movimento harmônico simples.** A pergunta de hoje é quem faz o papel da mola quando não tem mola nenhuma, e quem faz o papel da massa.

## R1 · como você viu no ensino médio

[thoughtful] No ensino médio o pêndulo chega com uma fórmula pronta: **o período é dois pi raiz do comprimento do fio sobre a aceleração da gravidade.**
[thoughtful] E vem com duas frases de prova. **A primeira: o período não depende da massa.** Bola leve ou bola pesada, tanto faz. **A segunda: não depende da amplitude**, solta de longe ou de perto, o tempo é o mesmo.
[curious] A primeira frase é verdade sempre. Já a segunda, você acabou de ver na tela os dois pêndulos se desencontrarem: ela só é verdade às vezes. **Então hoje a pergunta tem duas partes: de onde essa fórmula sai, e até onde ela vale.**

## B1-1 · o pêndulo ideal

[thoughtful] Vamos montar o pêndulo mais simples possível. Um fio preso no teto, uma bolinha na ponta. A posição dela fica inteira num número só: **o ângulo téta que o fio faz com a vertical, medido em radiano.** Bolinha para a direita, positivo; para a esquerda, negativo.
[thoughtful] E por que radiano? Porque com ele o caminho percorrido sai de graça: **o arco é o comprimento do fio vezes o ângulo téta.** Esse arco faz o papel da posição do bloco: é a distância andada ao longo da trajetória, desde o ponto mais baixo.
[thoughtful] E as simplificações de sempre: **o fio não tem massa e não estica, a bolinha é um ponto, e não tem ar nem atrito no pivô.** Uma chumbada pequena num fio fino chega muito perto disso.

## B1-2 · as forças

[thoughtful] Quem age na bolinha? Só duas forças: o peso, para baixo, e a tração no fio, apontando para o pivô. E aqui tem um detalhe bonito: **a tração está sempre em cima do fio, e o fio é sempre perpendicular ao caminho da bolinha.** Ela mantém a trajetória circular, mas nunca acelera nem freia o movimento ao longo da curva.
[thoughtful] Então quem faz o vaivém é o peso. Repara no desenho que o mesmo ângulo téta se repete entre o peso vertical e a direção do fio, então decompõe o peso em duas partes. **Uma ao longo do fio, o peso vezes o cosseno de téta**, que só briga com a tração.
[thoughtful, emphatic] E a outra ao longo do caminho: **a força tangencial é menos o peso vezes o seno de téta.** O sinal de menos faz o papel da mola: a bolinha está para a direita, a força puxa para a esquerda, e vice-versa. Aí está a nossa força restauradora. Só que repara: ela tem um seno.

## B1-3 · Newton na tangente

[thoughtful] Agora é a segunda lei de Newton, só que na direção do caminho: **massa vezes a aceleração tangencial é a força tangencial.**
[thoughtful] E quem é essa aceleração? **A aceleração ao longo do arco é a derivada segunda do arco**, e como o comprimento do fio é fixo, é o comprimento do fio vezes a derivada segunda do ângulo.
[thoughtful] **Coloca as duas coisas na equação:** de um lado entra a inércia do movimento ao longo do arco, e do outro entra a componente do peso que puxa de volta.
[thoughtful] **Agora corta a massa dos dois lados e passa o comprimento do fio dividindo:** a aceleração angular fica proporcional ao seno de téta, com sinal negativo, multiplicada pela razão entre a gravidade e o comprimento do fio. Essa é a equação exata do pêndulo, sem aproximação nenhuma.
[thoughtful, emphatic] E olha o que sumiu. **A massa cancelou.** Do lado esquerdo ela é a inércia, a teimosia de sair do lugar; do lado direito ela é o que a gravidade puxa. Bola pesada é mais difícil de acelerar, mas é puxada mais forte na mesma proporção. É o mesmo motivo de tudo cair junto no vácuo. Newton testou isso com pêndulos de materiais diferentes, e eles não se desencontravam. É a bola de aço e a de madeira lado a lado: a primeira frase do ensino médio, confirmada de vez, sem aproximar nada.

## B1-4 · a outra direção: a tração

[thoughtful] E a outra direção, a do fio? Ali a bolinha está descrevendo um arco de círculo, então a resultante ao longo do fio aponta para o centro: **a tração menos a parte do peso ao longo do fio é igual à massa vezes a aceleração centrípeta.** Essa equação não decide o movimento, ela só diz quanto o fio precisa aguentar.
[thoughtful] E dá uma surpresa: **no ponto mais baixo, a tração é maior que o peso.** Justo onde a bolinha passa mais rápida, o fio puxa mais forte, porque além de sustentar o peso inteiro ele precisa puxar a bolinha para cima para curvar a trajetória: olha a seta verde da aceleração centrípeta apontando para o pivô. Se a corda de um balanço de parque vai sofrer em algum lugar, é lá embaixo, não nas pontas.

## B2-1 · não é MHS: o seno e a reta

[thoughtful] Compara com a mola. Lá a aceleração era proporcional ao afastamento. Aqui a aceleração angular é proporcional ao seno do ângulo, **e o seno não é uma reta. Então, a rigor, o pêndulo não faz movimento harmônico simples.**
[thoughtful] Mas olha o gráfico perto do zero: o seno e a reta praticamente se colam. Isso tem conta por trás, **o seno escrito como uma série: téta, menos téta ao cubo sobre seis, mais téta à quinta sobre cento e vinte**, e assim vai. E isso vale com o ângulo em radianos: para um décimo de radiano, o cubo já é um milésimo, dividido por seis vira quase nada, e sobra só o primeiro termo.
[thoughtful] Quanto se erra trocando o seno pelo ângulo? **Em cinco graus, um décimo de por cento; em dez, meio por cento; em quinze, pouco mais de um por cento.**
[curious] Só que o erro cresce rápido quando o balanço abre. **Em trinta graus o erro já passa de quatro por cento, e em quarenta e cinco chega a onze.** Guarda essa tabela, porque ela é a resposta dos dois pêndulos lá do começo.

## B2-2 · pequenos ângulos: nasce o MHS

[thoughtful] Então a gente assume ângulo pequeno: **téta bem menor que um radiano, e o seno de téta vira o próprio téta.**
[thoughtful] Troca o seno na equação do pêndulo. **A equação fica: a derivada segunda de téta é menos a gravidade sobre o comprimento do fio, vezes téta.** E essa forma vocês já conhecem de cor: é a equação da mola, letra por letra.
[thoughtful] Então a resposta também é a mesma. **Ômega ao quadrado é a gravidade sobre o comprimento do fio, e o ângulo é a amplitude angular vezes o cosseno de ômega vezes o tempo mais phi.** Um cosseno, igualzinho ao bloco.
[thoughtful] E o período sai direto desse ritmo. **E o período é dois pi sobre ômega: dois pi raiz do comprimento do fio sobre a gravidade.** Chegamos na fórmula do ensino médio, agora sabendo exatamente de onde ela nasce, e o cartão ganha o visto.
[thoughtful] E vale sempre conferir a unidade, porque ela pega erro de conta: **metro sobre metro por segundo ao quadrado, o metro cancela e sobra segundo.** Tira a raiz do segundo ao quadrado e dá segundo certinho: garantia de que ninguém inverteu a fração.
[thoughtful] E dá para ver quem faz o papel de quê. Trocando téta pelo arco sobre o comprimento do fio, a força tangencial vira uma constante vezes o deslocamento. Então **a "constante da mola" do pêndulo é o peso sobre o comprimento do fio.** A gravidade virou mola, e quanto maior o fio, mais macia essa mola fica.
[thoughtful, emphatic] Um cuidado com o nome. **Esse ômega é constante, é o ritmo do vaivém. A velocidade angular do fio, a derivada de téta, muda o tempo todo:** é máxima lá embaixo e zero nas pontas. Mesma unidade, coisas diferentes.

## B2-3 · números

[thoughtful] Vamos pôr número. Um fio de um metro, gravidade nove vírgula oito. **Substitui na fórmula.** O comprimento vai no numerador, a gravidade no denominador.
[thoughtful] **A raiz dá zero vírgula trinta e dois segundos, vezes dois pi, e o período fica em dois vírgula zero zero sete segundos.** Cada ida dura praticamente um segundo cravado: o famoso tique, um segundo, taque. Por isso os relógios de pêndulo antigos, aqueles altos de chão, têm um pêndulo de quase um metro.
[thoughtful] E o período cresce com a raiz do comprimento. **Quer dobrar o período? Não basta dobrar o fio, tem que quadruplicar.** Fio longo, balanço lento; é por isso que o sino grande da igreja balança devagar e o pendente da chave do carro chacoalha rápido.
[thoughtful] E a gravidade entra no denominador: na Lua ela é cerca de seis vezes menor, então puxa com bem menos força. **Leva o mesmo pêndulo para a Lua, e ele demora quase cinco segundos por ciclo.** Um pêndulo é, no fundo, um medidor de gravidade.

## B3-1 · o que o ensino médio não mostra: amplitude grande

[curious] E se o ângulo não for pequeno? Olha o gráfico de novo. **Para qualquer ângulo positivo, o seno fica abaixo da reta.**
[thoughtful] Traduzindo para força: olha as duas setas verticais ali em setenta graus, a âmbar é mais curta que a branca, ou seja, **a força que puxa a bolinha de volta é menor do que seria num movimento harmônico simples perfeito.** O pêndulo é uma mola que vai ficando mole quando você estica demais.
[thoughtful] Força menor, aceleração menor, **então a volta demora mais: o período cresce com a amplitude.** Foi isso que fez o pêndulo de setenta graus ficar para trás.
[thoughtful, emphatic] Então a frase do ensino médio precisa de um complemento. **Não depende da amplitude, desde que o ângulo seja pequeno.** É aqui que a faculdade começa.

## B3-2 · a conta exata do período

[thoughtful] Dá para calcular esse período sem aproximar nada? Dá, e o caminho é a conservação da energia. **A energia da bolinha é a cinética, um meio da massa vezes o quadrado do comprimento vezes o quadrado da velocidade angular, mais a potencial gravitacional, peso vezes a altura que ela subiu.** Medida desde o ponto mais baixo, essa altura é o comprimento do fio vezes um menos o cosseno de téta. E nas pontas ela para, então a energia inteira vira potencial na amplitude.
[thoughtful] **Isola a velocidade angular:** a massa cancela de novo, o um da altura cancela na subtração, e a velocidade em cada ponto depende só da diferença entre o cosseno de téta e o cosseno da amplitude.
[thoughtful] E se eu sei a velocidade em cada ângulo, sei o tempo: **o tempo de ir de uma ponta à outra, meio período, é a soma de cada pedacinho de ângulo dividido pela velocidade naquele ponto.** Isso vira essa integral, de menos a amplitude até a amplitude.
[thoughtful] Primeiro o caso fácil, ângulo pequeno, que serve de teste: perto do zero, o cosseno é praticamente um menos metade do ângulo ao quadrado. **Usando a série do cosseno, a diferença dos cossenos vira metade da diferença dos quadrados.**
[thoughtful] Aquele fator de meio dentro da raiz no denominador sobe como uma raiz de dois, na medida certa. **A raiz de dois cancela com a de baixo, e o que sobra é uma integral clássica: dá o arco-seno.**
[thoughtful, emphatic] Falta só avaliar nos dois extremos do balanço. **Substitui os limites: arco-seno de um menos arco-seno de menos um, pi sobre dois mais pi sobre dois, dá pi.** Dobra para ter o ciclo inteiro e volta intacta a fórmula clássica. Duas estradas diferentes, a força e a energia, chegando exatamente no mesmo lugar.
[curious] E o caso grande? **Aí essa integral não tem primitiva entre as funções que a gente conhece: é o que se chama de integral elíptica.** Não é que ninguém saiba resolver; é que a resposta é uma função nova, que se calcula numericamente ou por série.

## B3-3 · a série, a tabela e o relógio (paga o hook)

[thoughtful] Resolvendo essa integral por série, aparece a fórmula corrigida: **o período do ensino médio vezes um mais a amplitude ao quadrado sobre dezesseis, mais um termo menor ainda, e assim vai.** Lembrando que essa amplitude entra em radianos. No gráfico, a curva violeta é o período exato da integral elíptica, e esses pontinhos brancos são a equação completa resolvida no computador, sem aproximação: caem cravados em cima da curva.
[thoughtful] **Em dez graus a correção é de dois décimos de por cento.** Ninguém percebe, nem com cronômetro de celular.
[thoughtful] **Em uns vinte e três graus ela chega a um por cento.** É a régua prática: abaixo de uns vinte graus, a fórmula simples está ótima.
[excited] **E em setenta graus, o período fica dez por cento maior.** A cada oscilação do pêndulo mais aberto, o de dez graus ganha um décimo de volta de vantagem. [short pause] Depois de cinco oscilações do de setenta, essa vantagem chega a meia volta: um indo, o outro voltando. Mistério resolvido.
[calm, satisfied] E isso salva o relógio de pêndulo: a amplitude dele é pequena e vai diminuindo com o atrito, mas a correção é tão minúscula que o ritmo quase não muda. Por isso mesmo ele trabalha com balanço curto.

## B4-1 · o pêndulo físico

[thoughtful] O pêndulo do relógio de verdade não é uma bolinha num fio: é uma haste, um disco, um corpo com tamanho. Esse é o pêndulo físico. Pendura um corpo qualquer por um ponto fora do centro de massa, porque se pendurar no próprio centro de massa não há braço de alavanca e ele nem oscila. O peso age no centro de massa, puxando com aquele braço tracejado no desenho, e **faz um torque: menos o peso vezes essa distância vezes o seno de téta.**
[thoughtful] Para corpo que gira, a segunda lei vira **momento de inércia vezes aceleração angular igual ao torque.**
[thoughtful] E agora entra o mesmo atalho do pêndulo simples. **Ângulo pequeno de novo, o seno vira téta**, e voltamos direitinho à equação do movimento harmônico simples.
[thoughtful] **Ômega ao quadrado é o peso vezes a distância, dividido pelo momento de inércia.** Em cima, quem puxa de volta; embaixo, quem resiste a girar.
[thoughtful] Tira a raiz, inverte e multiplica por dois pi. **E o período é dois pi raiz do momento de inércia sobre o peso vezes a distância.**
[calm, satisfied] E ela engole a do pêndulo simples. **Uma bolinha num fio tem momento de inércia massa vezes comprimento ao quadrado, e a distância é o próprio comprimento:** a massa e um dos comprimentos cancelam, e volta exatamente a fórmula clássica.

## B4-2 · a régua de 1 m

[thoughtful] Vamos testar com uma régua de um metro pendurada pela ponta. A gente conhece o momento de inércia da barra pelo centro, aquele clássico com doze no denominador. Como o pivô está na ponta, entra o teorema dos eixos paralelos: **soma a massa vezes o quadrado da metade da régua, e dá um terço da massa vezes o comprimento ao quadrado.**
[thoughtful] O outro ingrediente é fácil, porque a régua é uniforme. **A distância do pivô ao centro de massa é metade da régua.**
[thoughtful] Agora é só levar os dois para a fórmula do período. **Coloca tudo na fórmula: a massa cancela de novo, e sobra dois pi raiz de dois terços do comprimento sobre a gravidade.**
[thoughtful] E com a gravidade de nove vírgula oito: **para um metro, um vírgula sessenta e quatro segundos.**
[curious] Compara com aquele fio de um metro de antes. **E um pêndulo simples do mesmo tamanho leva dois vírgula zero um.** A régua é bem mais rápida. Faz sentido: no pêndulo simples a massa inteira está lá na ponta, longe do eixo; na régua, boa parte da massa fica perto do pivô, onde custa muito menos para girar. É como se a régua fosse um pêndulo simples mais curto.

## B4-3 · comprimento equivalente e centro de oscilação

[thoughtful] Essa ideia de "pêndulo simples mais curto" tem nome. Todo pêndulo físico se comporta igual a um pêndulo simples de um certo comprimento: **o comprimento equivalente, momento de inércia sobre massa vezes distância.** Compara as duas fórmulas de período e ele aparece sozinho.
[thoughtful] **Para a régua, um terço sobre um meio: dois terços do comprimento, sessenta e sete centímetros.** Olha a bolinha fantasma: com esse fio, ela anda junto com a régua o tempo inteiro.
[thoughtful] Esse ponto da régua, a dois terços do pivô, onde poderia estar a bolinha equivalente, **é o centro de oscilação.** Quem descobriu isso foi Huygens, estudando relógios no século dezessete.
[curious] E ele tem uma propriedade que parece mágica. Vira a régua e **pendura ela justamente pelo centro de oscilação. A distância até o centro de massa agora é dois terços menos meio, um sexto de metro.**
[thoughtful] E o momento de inércia muda, porque o eixo mudou. **O momento de inércia nesse novo ponto sai do teorema dos eixos paralelos, um nono da massa, e o comprimento equivalente dá de novo dois terços.**
[thoughtful, emphatic] Dois terços de novo, exatamente o mesmo número. **O período é o mesmo pendurando pelo pivô ou pelo centro de oscilação.** Os dois pontos trocam de papel. Isso virou instrumento de laboratório: você ajusta dois pontos de apoio até os dois períodos ficarem iguais. A distância entre eles já é o comprimento equivalente, sem precisar achar o centro de massa nem calcular momento de inércia, e com uma régua comum você mede a gravidade com muita precisão.

## B4-4 · a perna é um pêndulo

[curious] E esse pêndulo físico está dentro de você. Quando você anda sem pressa, a perna que vai para a frente quase não usa músculo: ela balança do quadril como um pêndulo. **Modelo mais simples: a perna é uma régua pendurada pela ponta.**
[thoughtful] Dá para estimar até o passeio de um dinossauro. **Um tiranossauro com perna de uns três metros: o período dá perto de três segundos.**
[thoughtful] Pelas pegadas fósseis, cada ciclo completo de caminhada avança uns quatro metros. **Quatro metros a cada ciclo de três segundos: um vírgula quatro metro por segundo, uns cinco quilômetros por hora.** O passo tranquilo de uma pessoa caminhando!
[thoughtful] E a fórmula diz que **o ritmo cai com a raiz do comprimento da perna.** Por isso um cachorrinho de perna curta dá aqueles passinhos rápidos e um cachorro grande anda com calma. O modelo é grosseiro: a perna real é mais grossa na coxa, concentrando massa perto do quadril, o que encurta um pouco o período, mas a ordem de grandeza bate certinho. E essa mesma lógica funciona ao contrário na engenharia: para descobrir o momento de inércia de uma peça irregular, basta pendurar, medir o período e deixar a fórmula devolver a resposta.

## B5-1 · o pêndulo de torção (Three.js)

[curious] O terceiro pêndulo nem balança: ele gira. Um disco pendurado pelo centro num fio. Você torce o disco, repara na faixa pintada no fio se enrolando em hélice, solta, e ele gira para um lado e para o outro. Quem puxa de volta é o próprio fio torcido, e **para torção pequena o torque é proporcional ao ângulo, com sinal trocado: menos a constante de torção vezes téta.** É a lei de Hooke girando.
[thoughtful] **Essa constante de torção depende do fio: fio longo e fino torce fácil; curto e grosso é duro.** E depende do material.
[thoughtful] Daqui em diante a receita já é conhecida, a segunda lei da rotação: **momento de inércia vezes aceleração angular igual ao torque**, que devolve imediatamente a equação do movimento harmônico simples.
[thoughtful] **Ômega é raiz da constante de torção sobre o momento de inércia, e o período é dois pi raiz do momento de inércia sobre a constante de torção.** A mola virou o fio, a massa virou o momento de inércia.
[thoughtful, emphatic] E aqui tem uma diferença importante. **Não tem seno nenhum nessa conta: a lei do fio já nasce linear.** O limite não é geométrico, é o do material, até onde o fio volta ao normal. Por isso o pêndulo de torção é o mais "harmônico" dos três.
[thoughtful] **Confere a unidade: quilograma metro quadrado sobre newton metro, e sobra segundo.** Abre o newton em quilograma metro por segundo ao quadrado, cancela tudo e tira a raiz: segundo cravado.

## B5-2 · números e aplicações da torção

[thoughtful] Número. Um disco de dois quilos e dez centímetros de raio: **o momento de inércia é meia massa vezes raio ao quadrado, um centésimo de quilograma metro quadrado.**
[thoughtful] Ele leva dois segundos por ciclo. **Isola a constante de torção na fórmula do período: dá quase um décimo de newton metro por radiano.** Um fio bem molinho.
[curious] Agora o truque útil. Troca o disco por uma peça de formato complicado, que ninguém sabe calcular, e mede: três segundos. **Como o período vai com a raiz do momento de inércia, a razão dos períodos ao quadrado dá a razão dos momentos de inércia: zero vírgula zero dois dois cinco.** Quilograma metro quadrado, medido só com um cronômetro, sem nem precisar da constante de torção do fio, bastando comparar com o disco conhecido.
[thoughtful] No pulso você mexe o braço o tempo todo, então um pêndulo de gravidade não serviria. **E o relógio mecânico de pulso é um pêndulo de torção:** a roda de balanço com uma mola espiral. E precisa ser movimento harmônico simples: se o ritmo dependesse da amplitude, o relógio adiantaria ou atrasaria conforme a corda fosse acabando.
[thoughtful] **E como um fio fino torce com quase nada, a balança de torção mede forças minúsculas:** foi com ela que Cavendish mediu, dentro de um laboratório, a atração gravitacional entre bolas de chumbo, a gravidade entre objetos do dia a dia.

## B5-3 · sem pêndulo nenhum: a água no tubo em U

[curious] Última, e sem pêndulo nenhum: água num tubo em U. Empurra a água de um lado e solta: ela fica subindo e descendo. Se um lado sobe um pouquinho, o outro desce o mesmo tanto, e **o desnível, o dobro desse deslocamento, é uma coluna de água sobrando, cujo peso puxa tudo de volta.**
[thoughtful] Quem resiste é a água inteira, a coluna toda de ponta a ponta. **Massa da coluna toda vezes a aceleração é igual a menos o peso da sobra.**
[thoughtful] Como o líquido tem a mesma densidade em todo o tubo e a seção é uniforme, tanto faz se é água ou mercúrio, tubo fino ou largo. **A densidade e a seção cancelam: ômega ao quadrado é duas vezes a gravidade sobre o comprimento da coluna.** É o mesmo ritmo de um pêndulo simples com metade desse comprimento.
[thoughtful] **Meio metro de água no tubo balança com um segundo de período.** E isso não é curiosidade de laboratório: o líquido dentro de um caminhão-tanque balança desse jeito, e o engenheiro precisa conhecer esse ritmo para evitar que o balanço desequilibre o veículo nas curvas e nas frenagens.

## S1 · síntese

[calm, satisfied] Então a resposta da pergunta do começo: sim, com gravidade no lugar da mola ainda é movimento harmônico simples, quando o ângulo é pequeno. E o vídeo inteiro cabe numa linha: **ômega ao quadrado é quem puxa de volta dividido por quem resiste.** Cada sistema de hoje entra nessa mesma frase. **A mola sobre a massa, a gravidade sobre o fio, o peso vezes a distância sobre o momento de inércia, o fio torcido sobre o disco, a gravidade sobre a coluna de água.** E o preço de chamar tudo isso de harmônico é um só: **desvio pequeno.** Nos pêndulos de gravidade, é o seno virando o ângulo; na mola e no fio torcido, é não passar do limite elástico.

## S2 · CTA e gancho

[happy] Se o pêndulo fez sentido hoje, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que decorou a fórmula do pêndulo sem saber de onde ela veio.
[curious] E repara numa coisa estranha. O pêndulo virou mola quando o ângulo foi pequeno. A água no tubo também. Agora pega uma bolinha numa tigela torta, de qualquer formato: **empurra de leve, e ela também faz movimento harmônico simples.** Por que o fundo de todo vale, mesmo todo assimétrico, vira uma mola quando a gente olha de perto? É o que vamos ver no próximo vídeo: as pequenas oscilações em torno de um mínimo.
[happy] Até a próxima!
