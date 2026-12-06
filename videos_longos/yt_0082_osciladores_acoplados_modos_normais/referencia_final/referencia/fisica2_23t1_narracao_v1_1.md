# Narração v1.1 · yt_0082 · FÍSICA II · EP. 10 · Dois osciladores acoplados e modos normais

Base: a narração v1 (proposta v1 §(b)). Refino Gemini filtrado: entraram só as frases que somam (lista no fim). Gatilhos em **negrito**: os mesmos 118, na mesma ordem, um para um com a coluna e o palco. Uma tag do ElevenLabs v4 por trecho, em inglês. Pronúncia: "ômega", "phi"; κ nunca é lido como letra ("a constante da mola do meio"); q um e q dois são lidos como aparecem.

## H1 · quantos ritmos esse sistema tem?
[curious] Olha essa montagem: dois blocos iguais e três molas, uma presa em cada parede e outra no meio, ligando um bloco ao outro. **Puxa os dois seis centímetros para a direita, juntos, e solta.** **Eles vão e voltam colados, como se fossem um bloco só, uma volta a cada um vírgula cinquenta e sete segundo, e esse ritmo não muda nunca.**
[thoughtful] **Agora puxa um para cada lado, seis centímetros cada, e solta.** **Eles viram espelho um do outro, e o ritmo dobrou: uma volta a cada zero vírgula setenta e nove segundo, mais ou menos.**
[curious] Até aqui, dois jeitos limpinhos de balançar. **Agora puxa de um jeito qualquer: o primeiro seis centímetros para a direita, o segundo só dois.** **E aí vira bagunça. O primeiro vai até seis centímetros de um lado e só três do outro; o segundo faz exatamente o contrário. Nenhum dos dois faz aquele vaivém de mola que a gente conhece.**
[curious] **Então, afinal, quantos ritmos esse sistema tem?**

## A1 · bem-vindos e título
[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre que, por trás de qualquer bagunça desse sistema, existem só dois movimentos simples, os modos normais, e que todo o resto é a soma deles.**
[thoughtful] **Até aqui, o personagem foi um bloco preso numa mola: um bloco, uma mola e um ritmo só, a raiz da constante da mola sobre a massa.** **Agora entra um segundo bloco, preso no primeiro por outra mola, e cada um passa a puxar e empurrar o outro.** Isso tem nome: osciladores acoplados. E aparece em todo canto: nos átomos de uma molécula vibrando, nos andares de um prédio balançando, nas peças de um motor.

## R1 · como você viu no ensino médio
[thoughtful] No ensino médio, **você aprendeu que um bloco numa mola tem período dois pi vezes a raiz da massa sobre a constante da mola.** **E que esse período não depende de quanto você puxa: puxou mais longe, o bloco corre mais rápido, mas leva exatamente o mesmo tempo para fechar a volta.** **Agora, dois blocos presos um no outro, isso não aparece: é novidade da faculdade.**
[curious] **E é aqui que a faculdade começa: com dois blocos e três molas, quantos ritmos existem, e como a gente acha cada um?** A resposta vem da segunda lei de Newton e de um truque de soma e diferença.

## B1-1 · a montagem: duas coordenadas
[thoughtful] Vamos montar o problema com calma, com as hipóteses na mesa: bancada sem atrito e três molas ideais, que obedecem à lei de Hooke. Os números da nossa bancada são estes: blocos de meio quilo, molas de parede de oito newtons por metro e a mola do meio, mais dura, de doze. **Cada bloco ganha a sua coordenada: x um para o primeiro, x dois para o segundo, sempre medidas a partir da posição de equilíbrio de cada um.** **Para escrever as forças sem errar sinal, a gente congela um instante qualquer: o primeiro bloco três centímetros para a direita, o segundo, seis.** **No equilíbrio, as três molas estão no comprimento natural, nem esticadas, nem comprimidas.** Então toda força vem de quanto cada mola mudou de tamanho.
[thoughtful] **E são duas coordenadas que podem mudar uma sem a outra: o sistema tem dois graus de liberdade.** Guarda esse número, porque ele vai contar quantos ritmos existem.

## B1-2 · as forças no bloco da esquerda
[thoughtful] Começa pelo bloco da esquerda, uma mola de cada vez. **A mola da parede esticou x um, então puxa o bloco de volta para a esquerda: menos a constante da mola vezes x um,** a lei de Hooke de sempre.
[thoughtful] Agora a mola do meio, que é a novidade. Ela liga os dois blocos, então o tamanho dela depende das duas posições juntas. **O alongamento dela é x dois menos x um:** se o segundo bloco andou mais para a direita que o primeiro, ela esticou. **Esticada, ela puxa o bloco da esquerda para a direita, na direção do vizinho, com a constante da mola do meio vezes esse alongamento.** Repara no tamanho das setas: no nosso instante, essa força é até maior que a da parede, e o bloco está sendo puxado para longe do equilíbrio.
[thoughtful] **Juntando as duas forças na segunda lei, sai a equação do primeiro bloco.** E aqueles dois pontinhos em cima do x são só o jeito curto de escrever a aceleração: a segunda derivada da posição no tempo.

## B1-3 · as forças no bloco da direita e o sistema
[thoughtful] **No bloco da direita, a mesma mola do meio faz a mesma força, só que para o outro lado: agora com sinal de menos, puxando para a esquerda.** É a terceira lei: uma mola esticada puxa as duas pontas para dentro, sempre em sentidos opostos.
[thoughtful] **E a mola da parede da direita foi comprimida de x dois, então empurra o bloco de volta, de novo com sinal de menos.** **Colocando essas duas forças na segunda lei, sai a equação do segundo bloco, com a mesma estrutura da primeira.**
[thoughtful] **Aqui estão as duas equações do movimento, uma embaixo da outra.** Repara que elas são quase gêmeas: a única diferença é que o termo da mola do meio entra somando na primeira e subtraindo na segunda. Essa simetria vai ser a chave de tudo daqui a pouco.

## B1-4 · acopladas: um bloco sozinho não funciona
[curious] Agora o nó do problema. **Na equação do primeiro bloco aparece x dois: a aceleração de um depende o tempo todo de onde está o outro.** É isso que quer dizer acoplado. Não dá para resolver uma equação ignorando a outra.
[thoughtful] Vamos testar a tentação de estudar um bloco de cada vez. **Imagina que você trava o bloco da direita parado no equilíbrio.** **Com x dois igual a zero, a equação do primeiro simplifica: as duas molas trabalham juntas contra ele, como uma mola só com a soma das duas constantes,** um MHS comum, só que mais duro. **Colocando os números: oito mais doze dá vinte, sobre meio quilo dá quarenta, e a raiz de quarenta é uns seis vírgula três radianos por segundo.**
[curious] **Só que é só tirar a trava para esse ritmo sumir.** **O segundo bloco começa a se mexer, a mola do meio muda de tamanho, e a força no primeiro muda junto.** E repara: seis vírgula três não bate com nenhum dos dois ritmos do começo. Estudar um bloco sozinho não funciona.
[thoughtful] **E para prever o movimento dos dois, a gente precisa de quatro informações do começo: as duas posições e as duas velocidades.** Duas equações de segunda ordem, quatro constantes.

## B2-1 · a soma: a mola do meio some
[thoughtful] Agora o truque que desembaraça tudo. Olha o par de equações lá em cima: o termo da mola do meio tem sinais opostos nas duas. **Então soma as duas equações, lado com lado: à esquerda, as duas acelerações; à direita, os quatro termos de força.** **E olha os dois termos da mola do meio: um com mais, o outro com menos, exatamente iguais. Eles se cancelam.** **Sobra uma equação limpa: a soma das acelerações depende só da soma das posições, sem a mola do meio.**
[thoughtful] Faz sentido físico: a mola do meio é uma força interna. Ela puxa um bloco para cá e o outro para lá com a mesma força, então, para o conjunto, ela se anula. **Olha esse ponto laranja acima da bancada:** ele marca a média das duas posições. Enquanto os blocos fazem a bagunça, ele vai e volta liso, como um bloco numa mola comum. **Na equação da soma, a mola do meio sumiu.**

## B2-2 · a diferença: a mola do meio conta em dobro
[thoughtful] **Agora a diferença: a primeira equação menos a segunda.** O termo da mola do meio, que antes se cancelava, agora troca de sinal na subtração e aparece duas vezes, somando. **Agrupando quem multiplica cada constante, repara num detalhe: o primeiro parêntese é x um menos x dois, e o segundo está invertido, x dois menos x um.** **Inverter a ordem dentro do parêntese só troca o sinal, e os dois termos ficam com o mesmo parêntese.**
[thoughtful] **E essa leitura ao lado da mola do meio mostra x um menos x dois, ao vivo: quanto o primeiro bloco está à frente do segundo.** **Juntando os dois termos num só, sai a equação da diferença: a rigidez agora é a da mola da parede mais o dobro da mola do meio.** Aqui a mola do meio conta em dobro: quando os blocos se afastam, ela puxa os dois de volta ao mesmo tempo, e a distância entre eles sente as duas puxadas.

## B2-3 · as coordenadas normais: dois MHS escondidos
[thoughtful] Agora dá nome a essas duas combinações, porque elas são as protagonistas. **A primeira coordenada normal, q um, é a média das posições: exatamente o centro de massa, o nosso ponto laranja.** **A segunda, q dois, é a metade da diferença entre as duas posições.** E por que esse dividido por dois? Para a volta ficar limpa: somando q um com q dois você recupera x um, e subtraindo, recupera x dois.
[thoughtful] **Olha as duas embaixo, desenhadas com o tempo, enquanto os blocos continuam na bagunça.** **Dividindo a equação da soma por dois, ela vira a equação de um MHS só para a primeira coordenada normal.** **E fazendo o mesmo com a equação da diferença, nasce outro MHS só para a segunda, com uma mola mais dura.** Cada uma tem a sua própria mola efetiva, e nenhuma das duas sabe que a outra existe.
[happy] **São duas equações de MHS, e cada uma fala só de si mesma.** O sistema acoplado esconde dois osciladores independentes: nos blocos é bagunça, mas nessas duas coordenadas são dois cossenos limpinhos. Por isso elas se chamam coordenadas normais.

## B2-4 · os dois ritmos
[thoughtful] E cada equação de MHS já entrega o seu ritmo, pela fórmula que você conhece. **O primeiro, ômega um, é a raiz da constante da mola sobre a massa: oito sobre meio dá dezesseis, e a raiz fecha em quatro radianos por segundo.** **Um período de dois pi sobre quatro, mais ou menos um vírgula cinquenta e sete segundo.**
[thoughtful] **O segundo, ômega dois, leva a constante da parede mais o dobro da mola do meio: oito mais vinte e quatro dá trinta e dois, sobre meio dá sessenta e quatro, e a raiz é oito radianos por segundo.** **O período cai pela metade: mais ou menos zero vírgula setenta e nove segundo.**
[curious] **Olha os dois períodos marcados nos gráficos.** **E a segunda frequência é exatamente o dobro da primeira. São os dois ritmos do começo:** os blocos juntos levavam um vírgula cinquenta e sete segundo por volta, e os blocos em espelho, a metade. Escolhi as molas para essa conta fechar redonda: a mola do meio tem uma vez e meia a constante das paredes.

## B3-1 · o primeiro modo normal: em fase
[thoughtful] Agora a pergunta ao contrário: dá para o sistema balançar usando só uma das coordenadas normais? **Solta os dois blocos seis centímetros para a direita, juntos.** **Aí a diferença fica zerada: a segunda coordenada é zero o tempo todo, e cada bloco acompanha a primeira.** **Os dois fazem o mesmo cosseno, com a amplitude e a fase que o começo escolher, no ritmo de quatro radianos por segundo.**
[thoughtful] **Repara na mola do meio: ela anda junto, sem mudar de tamanho. Não estica, não comprime, não faz força.** É como se ela nem existisse. **Por isso o ritmo é a raiz da constante da mola sobre a massa, exatamente o de um bloco sozinho na mola:** aquele período do ensino médio vale aqui, sem tirar nem pôr. **E esse movimento acontece quando os dois começam do mesmo jeito: mesma posição e mesma velocidade.** Esse é o primeiro modo normal, o modo em fase, também chamado de modo simétrico.

## B3-2 · o segundo modo normal: em oposição
[thoughtful] **Agora solta um seis centímetros para a direita e o outro seis para a esquerda.** **Aí quem é zero é a primeira coordenada: o centro de massa fica pregado no meio, e um bloco é sempre o espelho negativo do outro.** **Os dois fazem o mesmo cosseno com sinais trocados, agora no ritmo de oito radianos por segundo.**
[curious] E por que mais rápido? **Olha o pontinho branco bem no meio da mola do meio.** **Ele não sai do lugar, porque a mola é apertada e esticada pelos dois lados por igual.** É como se ali tivesse uma parede invisível, e cada bloco ficasse preso em só meia mola. **E meia mola é duas vezes mais dura: com a mesma força, ela estica só a metade. A constante dobra.** **A força no primeiro bloco fica a da parede mais a dessa meia mola, as duas puxando para o mesmo lado, e as constantes se somam.** O sistema fica mais duro, e o ritmo, mais rápido.
[thoughtful] **Esse é o segundo modo normal, o modo em oposição, ou antissimétrico, e ele acontece quando os dois começam em espelho: posições opostas e velocidades opostas.**

## B3-3 · o que é um modo normal (definição com figura)
[thoughtful] Agora a definição, com um desenho para guardar. **Um modo normal é um movimento em que todas as partes do sistema oscilam no mesmo ritmo,** **sempre em fase ou em oposição, e com uma proporção fixa entre elas.** O tamanho do movimento pode ser qualquer um; a proporção entre os blocos, não.
[thoughtful] **Para enxergar isso de uma vez, põe x um na horizontal e x dois na vertical: cada instante dos dois blocos vira um único ponto nesse plano.** **No modo em fase, x dois é igual a x um, e o ponto vai e volta em cima da diagonal: proporção um para um.** **Agora troca para o modo em oposição.** **Aí x dois é menos x um, e o ponto vai e volta na outra diagonal: proporção um para menos um.**
[thoughtful] **Dois graus de liberdade, dois modos normais, um ritmo para cada uma dessas direções.** E cada modo é um MHS de verdade, então o período dele também não depende da amplitude, igualzinho ao bloco do ensino médio.

## B3-4 · por que o segundo é mais rápido: os extremos
[thoughtful] Vamos comparar os dois ritmos mexendo só na mola do meio. **Elevando ao quadrado, o segundo ritmo é o primeiro mais duas vezes a constante da mola do meio sobre a massa.** **Olha o gráfico das duas frequências enquanto a mola do meio vai ficando mais dura.** A do modo em fase é uma reta deitada: ela nem percebe a mola do meio. A do modo em oposição sobe o tempo todo.
[thoughtful] Testa os extremos, que é onde fórmula errada se entrega. **Sem mola no meio, os dois ritmos ficam iguais: são dois blocos independentes, cada um na sua parede.** **Com uma mola do meio duríssima, o modo em oposição fica rápido demais e trava; e o modo em fase continua igual, porque os dois blocos viram uma barra só, com o dobro da massa e duas molas puxando.** **E entre os extremos, o segundo ritmo é sempre o mais rápido, porque a mola do meio só soma força.** Com doze newtons por metro, a nossa bancada está bem aqui: o dobro.

## B4-1 · o movimento geral: soma dos modos
[thoughtful] E a bagunça? Aqui entra um velho conhecido, o princípio da superposição. **As equações são lineares, então a soma de duas soluções também é solução.** **Como x um é a soma das duas coordenadas normais, ele é o cosseno do modo em fase mais o cosseno do modo em oposição.** **E x dois é a diferença: o mesmo modo em fase, menos o modo em oposição.** **Embaixo de cada termo, o modo de onde ele veio.**
[thoughtful] **São quatro constantes, duas amplitudes e duas fases, e quem fixa as quatro são as quatro informações do começo: as duas posições e as duas velocidades.** Bate com a conta lá de trás: duas equações de segunda ordem, quatro constantes.

## B4-2 · desmontando a bagunça do começo
[thoughtful] Vamos desmontar a bagunça do começo. **Volta para aquele instante: o primeiro bloco a seis centímetros, o segundo a dois, os dois parados.** **Essas são as condições iniciais.** **A primeira coordenada normal começa na média: seis mais dois sobre dois, quatro centímetros.** **A segunda começa na metade da diferença: seis menos dois sobre dois, dois centímetros.** **E como os dois partem do repouso, com as duas coordenadas positivas, as duas fases são zero: os dois cossenos começam no topo.**
[thoughtful] **Então o primeiro bloco soma o modo lento, de quatro centímetros, com o modo rápido, de dois.** **E o segundo bloco pega o mesmo modo lento, mas subtrai o mesmo modo rápido.** Pronto: a bagunça tem fórmula, e ela é a soma dos dois modos.

## B4-3 · três bancadas: modo 1, modo 2 e a soma
[thoughtful] **Agora olha as três bancadas ao mesmo tempo.** **Em cima, só o modo em fase, com quatro centímetros, no ritmo lento.** **No meio, só o modo em oposição, com dois centímetros, no ritmo dobrado.** **E embaixo, a bancada de verdade: cada bloco está exatamente na soma das posições dos dois de cima.** Acompanha o primeiro bloco: quando os dois modos empurram para o mesmo lado, ele vai longe; quando um empurra e o outro puxa, ele mal sai do lugar.
[thoughtful] **Por isso o primeiro bloco vai até seis centímetros de um lado e só três do outro, e o segundo faz o contrário.** O vaivém torto não tem bagunça nenhuma: são dois MHS tocando juntos.

## B4-4 · a bagunça no plano: soma de duas setas
[curious] **E no plano dos dois deslocamentos, olha o desenho que a bagunça faz.** **Cada instante é a soma de duas setas perpendiculares: a do modo em fase, ao longo de uma diagonal, e a do modo em oposição, ao longo da outra.** **A primeira vai e volta com quatro centímetros, no ritmo lento; a segunda, com dois, no ritmo dobrado.** **E como o segundo ritmo é o dobro do primeiro, o cosseno do ângulo dobrado se escreve com o cosseno simples ao quadrado,** **e trocando esse cosseno simples pela primeira coordenada sobre quatro, a segunda coordenada vira uma parábola da primeira.** O ponto passeia para lá e para cá sempre em cima do mesmo arco de parábola, sem nunca sair dele.
[thoughtful] É a mesma família das figuras de Lissajous: dois movimentos simples em direções diferentes, desenhando juntos. Com outras molas, a razão entre os ritmos muda, e o desenho muda junto.

## B4-5 · aplicação: a molécula de dois átomos
[thoughtful] Para fechar, uma aplicação de verdade: uma molécula de dois átomos iguais, como a de argônio. Para pequenas oscilações, a ligação química funciona como uma mola entre eles. **Só que não tem parede nenhuma: a constante das molas de parede é zero.** **Olha o que acontece com o modo em fase:** **o ritmo dele vira zero. Os dois átomos andam juntos e não voltam mais: é a molécula inteira se deslocando.** **O único ritmo que sobra é o do modo em oposição: a raiz de duas vezes a constante da ligação sobre a massa.**
[thoughtful] **Olha agora a vibração:** o centro fica parado, e os átomos vão e voltam em espelho. **No argônio, a ligação equivale a uma mola de uns zero vírgula oitenta e três newton por metro, e cada átomo tem uns seis vírgula seis vezes dez à menos vinte e seis quilos.** **Isso dá uns oitocentos bilhões de vaivéns por segundo, quase um terahertz.** **E repara no fator raiz de dois: lembra quando a gente travou o segundo bloco? Com um átomo preso, sairiam uns quinhentos e sessenta bilhões.** Quem esquece que o outro átomo também se mexe erra a conta em quase trinta por cento.

## S1 · síntese
[thoughtful] Então, quantos ritmos esse sistema tem? **Dois blocos, duas coordenadas normais: a média das posições e a metade da diferença.** **Cada uma é um MHS sozinho: quatro radianos por segundo no modo em fase, oito no modo em oposição.** **E qualquer movimento, por mais torto que pareça, é a soma desses dois modos, com as amplitudes e as fases que o começo escolher.**
[happy] **Dois ritmos. O resto é soma.** E esse truque vale muito além de dois blocos: todo sistema que faz pequenas oscilações tem os seus modos normais, e por trás de qualquer vibração complicada está uma soma de movimentos simples.

## S2 · CTA e prévia do próximo
[happy] **Se esse truque da soma e da diferença fez sentido para você, se inscreve no Parallax Lab, ativa o sininho e me conta nos comentários onde mais você acha que tem modo normal escondido.**
[curious] **No próximo vídeo, a gente troca a mola do meio por uma bem fraquinha e puxa só o primeiro bloco: ele vai perdendo o balanço, e o segundo, que estava parado, começa a balançar cada vez mais.** **Para onde foi o movimento do primeiro bloco?** Pensa nisso, e a gente responde lá.
[happy] Até a próxima!

---

## O que entrou do refino Gemini e o que ficou de fora

**Entrou:** hipóteses ditas no B1-1 (sem atrito, molas ideais); "para escrever as forças sem errar sinal"; o tamanho das setas no B1-2; os dois pontinhos da aceleração apresentados no B1-2; B1-3 e B2-1 a B2-3 com menos leitura de fórmula (a tela já mostra); "força interna" no B2-1; "trava" no lugar de "segura" (casa com a tela); a conta do B1-4 e do B2-4 falada como conversa, acompanhando as sublinhas novas; "ômega um", "ômega dois", "q um", "q dois" apresentados; modo simétrico e antissimétrico (uma vez cada); a parede invisível no B3-2; a fase zero do B4-2 com a condição das coordenadas positivas; "quatro t" e "oito t" saíram da fala do B4-2; o degrau q₁/4 no B4-4; "oitocentos bilhões, quase um terahertz", 0,83 e a ligação do fator raiz de dois com o bloco travado no B4-5; "é novidade da faculdade" no R1 (é a frase da ponte no padrão da série).

**Ficou de fora:** "Fala, pessoal!" (não está no padrão do canal; o A1 segue "Bem-vindos ao Parallax Lab."); as tags em dobro num mesmo trecho e o `[short pause]` (regra: uma tag por trecho); "meia mola: para esticar a metade do comprimento o mesmo tanto, precisa do dobro da força" (a v1 diz isso de um jeito mais limpo); "E por que, depois de um tempo, ele volta todo para o primeiro?" no S2 (antecipa o EP. 11; a pergunta fica só a da tela).

**Período do modo 2:** π/4 = 0,7854 s. Na tela fica `≈ 0,785 s` em todo o vídeo (H1, B2-4, B4-3); a fala arredonda para "zero vírgula setenta e nove".
