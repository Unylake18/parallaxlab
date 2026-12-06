# Narração v1.1 · yt_0078 · FÍSICA II · EP. 06 · Oscilações amortecidas: os três regimes

Base: fala v1 da proposta + refino do Gemini (2026-12-01) filtrado (lista no §11 da proposta v1.1). Gatilhos em **negrito**, os mesmos 100 da v1, na mesma ordem. Tags só da lista validada (`[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[excited]` ×2, `[short pause]` ×3, `[happy]`, `[calm, satisfied]`). Ainda não é o texto da voz: a voz só sai no handoff final, depois do preview aprovado.

### H1
[curious] Olha essas três bancadas. **Mesmo bloco, mesma mola, e os três puxados exatamente os mesmos dez centímetros.** **A única diferença é o líquido** onde mergulha esse pistão preso no bloco: em cima água, no meio óleo, embaixo mel.
[curious] **Agora solta os três juntos.** A água passa direto, vai e volta, vai e volta. O mel mal se mexe, escorre bem devagarinho. E o óleo... volta e fica.
[thoughtful] **Então, qual deles para primeiro?** Se o mel freia muito mais, parece óbvio apostar nele. Mas quem chuta o mel vai se surpreender. E o mais bonito: os três obedecem à mesma equação. Muda um número só, e a natureza troca completamente de comportamento.

### A1
[happy] Bem-vindos ao Parallax Lab. **Hoje o assunto é o fim de toda oscilação: como ela para, e de quantos jeitos diferentes.**
[thoughtful] Até aqui, o bloco na mola oscilava para sempre, sempre com a mesma amplitude. **Aquela equação do movimento harmônico simples está aí na tela: só a mola puxando o bloco de volta, sem perda nenhuma.** Lindo no papel, mas no mundo real nada balança para sempre: o balanço para, o sino silencia, a corda do violão apaga. Hoje a gente coloca o freio nessa equação.

### R1
[thoughtful] No ensino médio essa história aparece em três frases soltas. **Com atrito, a amplitude vai diminuindo.**
[thoughtful] **Como o atrito trabalha contra o movimento, a energia mecânica não se conserva**: ela vai virando calor.
[thoughtful] **E o amortecedor do carro existe para a suspensão não ficar balançando** depois da lombada.
[curious] Tudo verdade. Só que ficam no ar as melhores perguntas: essa amplitude diminui como? Em linha reta, pela metade a cada volta? **E por que existem três jeitos completamente diferentes de parar, sendo que um deles é o que os engenheiros escolhem de propósito?**

### B1-1
[thoughtful] Vamos abrir o amortecedor para ver o que acontece lá dentro. **Dentro do cilindro tem um líquido, e o pistão tem uns furinhos.** Quando o bloco anda, o pistão precisa empurrar o líquido através desses furos, e o líquido resiste.
[thoughtful] E resiste do jeito mais simples possível: **a força do amortecedor é proporcional à velocidade, com um sinal de menos na frente.**
[thoughtful] **Esse sinal de menos diz que ela aponta sempre contra o movimento:** o bloco vai para a direita, a força puxa para a esquerda; ele volta, ela inverte. Repara na seta: ela some lá na ponta, onde o bloco para por um instante, e é máxima bem no meio, onde ele passa mais rápido.
[thoughtful] **A constante de amortecimento mede o quanto o líquido segura.** Água segura pouco, mel segura muito.
[thoughtful] **E a unidade sai direto da fórmula: força dividida por velocidade**, que simplificando dá quilograma por segundo.
[thoughtful] **Esse modelo linear vale para fluido viscoso e velocidade pequena**, que é justamente o regime das pequenas oscilações. Em velocidade alta o escoamento vira turbulento e o arrasto passa a crescer com o quadrado da velocidade; e o atrito seco, de bloco arrastando na mesa, é outra história, com força constante. Aqui, o freio cresce juntinho com a velocidade.

### B1-2
[thoughtful] Agora vamos montar a segunda lei de Newton com as duas forças agindo juntas. **Massa vezes aceleração igual à força da mola, que puxa para o equilíbrio, somada à força do amortecedor, que vai contra a velocidade.**
[thoughtful] **Divide a equação inteira pela massa** e traz tudo para o mesmo lado. Aparecem duas frações, e cada uma delas ganha um nome próprio.
[thoughtful] **A constante de amortecimento dividida por duas vezes a massa a gente chama de gama, a taxa de amortecimento.** Esse dois no denominador parece estranho agora, mas guarda ele: daqui a pouco ele vai deixar a solução muito mais limpa.
[thoughtful] **E a constante da mola sobre a massa você já conhece: é ômega zero ao quadrado**, o quadrado da frequência natural, aquela que o bloco teria sem freio nenhum.
[thoughtful] **Pronto, essa é a equação do oscilador amortecido**: a aceleração, o termo do freio proporcional à velocidade e o termo da mola proporcional à posição, tudo somando zero.
[curious] Agora repara numa coisa linda: **gama e ômega zero têm exatamente a mesma unidade, um por segundo.** Os dois são taxas. Um mede quão rápido o freio come o movimento; o outro mede quão rápido a mola puxa o bloco de volta. Como têm a mesma unidade, dá para comparar um diretamente com o outro, e é essa disputa que vai decidir tudo neste vídeo.

### B1-3
[thoughtful] Para onde vai a energia desse movimento? **A energia mecânica total você já conhece: energia cinética do bloco mais energia potencial elástica da mola.**
[thoughtful] **Deriva no tempo, aplicando a regra da cadeia em cada termo**, como a gente faz sempre para ver a taxa de variação.
[thoughtful] **A velocidade aparece multiplicando os dois termos, então coloca a velocidade em evidência.**
[thoughtful] **E o que sobrou dentro do parêntese acabou de sair da segunda lei de Newton:** a parte da aceleração mais a da mola é exatamente a força do amortecedor.
[thoughtful, emphatic] **Resultado: a energia cai a uma taxa igual à constante de amortecimento vezes a velocidade ao quadrado.** Isso nada mais é do que a potência do freio, força vezes velocidade. E como a velocidade está ao quadrado, essa taxa nunca é positiva: o amortecedor só tira energia, nunca devolve. É aquilo que o ensino médio chamava de energia que não se conserva, agora com a taxa exata de quanto vira calor no líquido a cada instante.
[curious] **E olha o gráfico em cima: a energia não desce numa rampa lisa, ela desce em escada.** Nos extremos, onde o bloco inverte o sentido, a velocidade zera e a perda zera junto. Os degraus planos são exatamente os pontos de volta. O amortecedor só trabalha enquanto o bloco se mexe.

### B2-1
[thoughtful] Como a gente resolve uma equação diferencial dessas? Truque clássico: procurar uma função que, quando você deriva, continua parecida com ela mesma. **E quem faz isso melhor do que ninguém é a exponencial**, com uma taxa ainda desconhecida multiplicando o tempo, esse expoente que aparece na tela.
[thoughtful] **A grande vantagem da exponencial é que cada derivada só derruba essa taxa para fora:** a primeira derivada puxa uma vez, a segunda puxa ao quadrado.
[thoughtful] **Substitui a posição e as duas derivadas na equação do movimento.**
[thoughtful] **Como a exponencial aparece em todos os termos, coloca ela em evidência.**
[thoughtful] **E uma exponencial nunca é zero, em instante nenhum, então quem tem que zerar é o parêntese.** Olha o milagre: uma equação diferencial virou uma equação do segundo grau comum, dessas que você resolve desde o nono ano.
[thoughtful] **Ela tem nome: equação característica.** Cada raiz dela representa um jeito possível de o sistema evoluir no tempo. Se a raiz for real e negativa, a exponencial só apaga suavemente. Se tiver parte imaginária, você vai ver que nasce uma oscilação lá dentro.

### B2-2
[thoughtful] **Aplica Bhaskara direto nessa equação do segundo grau.** Repara no que aparece dentro da raiz: um fator quatro multiplicando os dois termos.
[thoughtful] **O quatro sai da raiz como dois, e aí o numerador inteiro tem um dois que cancela com o dois de baixo.** Olha aquele dois do gama pagando a promessa: as raízes ficaram limpinhas, menos gama, mais ou menos a raiz da diferença dos quadrados.
[thoughtful, emphatic] **E agora a física inteira depende do sinal do que está lá dentro da raiz: gama ao quadrado menos ômega zero ao quadrado.** É o placar da disputa entre o freio e a mola.
[curious] **Três sinais possíveis, três regimes completamente diferentes.** Se o freio perde, a raiz é de número negativo e o bloco oscila apagando: é o subcrítico. Se o freio ganha, a raiz é real e o bloco escorre sem oscilar: é o supercrítico. E no empate exato, a raiz zera: é o amortecimento crítico. Isso o ensino médio não mostra: não é só o movimento ficando um pouco mais devagar; existe uma fronteira exata onde a natureza da solução muda.
[thoughtful] **Voltando para os parâmetros da bancada, esse empate acontece quando a constante de amortecimento vale duas vezes a raiz do produto da constante da mola pela massa.** Esse valor limite é o amortecimento crítico.

### B3-1
[thoughtful] Vamos olhar o primeiro caso, o da água: **o freio é fraco, gama é menor que ômega zero, então o que fica dentro da raiz é negativo.**
[thoughtful] **Raiz de número negativo traz a unidade imaginária:** a parte real continua sendo menos gama, e a parte imaginária ganha o nome de frequência amortecida.
[thoughtful] **Essa frequência amortecida é a raiz de ômega zero ao quadrado menos gama ao quadrado.** Guarda essa expressão, porque ela vai dar uma surpresa já já.
[curious] **E aqui entra a fórmula de Euler: a exponencial de um ângulo imaginário vira cosseno mais a unidade imaginária vezes seno.** Traduzindo para o movimento real: a parte imaginária da raiz faz o bloco oscilar, e a parte real faz a amplitude decair.
[thoughtful, emphatic] **Juntando as duas, a posição é um cosseno de verdade, multiplicado por uma exponencial decrescente**, com uma amplitude e uma fase ajustadas pelo começo do movimento.
[thoughtful] **Essas duas curvas tracejadas que abraçam o gráfico são a envoltória.** O cosseno fica preso entre elas, encostando perto de cada pico. E é assim que o ensino médio se completa: a amplitude não cai em linha reta, ela cai exponencialmente, perdendo sempre a mesma fração a cada intervalo igual de tempo.

### B3-2
[curious] E tem um segundo efeito que o ensino médio nem menciona: **o freio não só derruba a amplitude, ele também deixa a oscilação mais lenta.** A frequência amortecida é sempre menor que a frequência natural.
[thoughtful] **E olha que geometria bonita sai daquela raiz: a frequência amortecida ao quadrado mais gama ao quadrado dá exatamente ômega zero ao quadrado.** É Pitágoras. Os dois são catetos de um triângulo retângulo de hipotenusa fixa, então conforme você aumenta o freio, o ponto vai escorregando por esse quarto de círculo.
[thoughtful] **Com os números da nossa bancada com água, a frequência cai só um fiozinho:** de seis vírgula trinta e dois e meio para seis vírgula trinta e um radianos por segundo.
[thoughtful] **A diferença é de apenas dois décimos de por cento.** Na prática, quando o freio é fraco, o ritmo quase não muda, e é por isso que um relógio de pêndulo bem feito quase não atrasa por causa do ar.
[thoughtful, emphatic] **Mas quando gama encosta em ômega zero, a frequência amortecida despenca até zero.** O período explode para o infinito: o bloco não consegue mais completar nenhuma volta. É a porta de saída do regime subcrítico.

### B3-3
[thoughtful] Na prática, ninguém te entrega a amplitude e a fase prontas: te dizem de onde o bloco saiu e com que velocidade. **Para encaixar isso sem sofrimento, vale escrever a mesma solução separando cosseno e seno**, cada um com o seu coeficiente.
[thoughtful] **No instante inicial, a exponencial vale um, o cosseno vale um e o seno some: o primeiro coeficiente é direto a posição inicial.**
[thoughtful] **Agora deriva a posição e olha de novo o começo do movimento:** pela regra do produto aparecem dois termos, e a soma deles tem que bater com a velocidade inicial.
[thoughtful] **Isolando o segundo coeficiente, ele junta a velocidade inicial com o empurrão extra do amortecimento, dividido pela frequência amortecida.**
[thoughtful] **Pronto, a fórmula geral para qualquer partida.** Olha as duas curvas no gráfico: o mesmo bloco saindo da mesma posição, um solto parado e o outro recebendo um empurrãozinho. Eles começam com inclinações diferentes, mas os dois morrem dentro da mesma envoltória, exatamente no mesmo ritmo. Quem manda no decaimento é o aparelho, não o jeito que você soltou.

### B3-4
[thoughtful] Quanto tempo leva para essa oscilação apagar? **A envoltória da amplitude cai exponencialmente, com gama vezes o tempo no expoente.** Como uma exponencial nunca zera de verdade, a gente mede pelo tempo que leva para sobrar uma fração fixa.
[thoughtful] **Esse tempo característico é um sobre gama:** é o tempo para a amplitude cair a um sobre o número de Euler, cerca de trinta e sete por cento do valor inicial.
[thoughtful] **Na bancada da água, essa divisão dá dois segundos e meio.**
[curious] Agora, e a energia? **Para amortecimento fraco, olhando a média em cada ciclo, a energia vai com o quadrado da amplitude, então o expoente dobra.**
[thoughtful, emphatic] **Por isso a energia some duas vezes mais depressa: em um segundo e vinte e cinco.** Esse fator dois pega muita gente de surpresa. Quando a amplitude ainda está em trinta e sete por cento, a energia já despencou para menos de catorze. É por isso que um sino parece silenciar antes de você parar de ver a vibração dele: o som que chega no seu ouvido acompanha a energia.

### B3-5
[curious] E se você só tiver o gráfico na mão, sem saber nada sobre o líquido? Dá para medir o amortecimento com uma régua e um cronômetro. **De um pico ao seguinte passa exatamente um período amortecido, então cada altura é a anterior multiplicada pelo mesmo fator exponencial.**
[thoughtful] **Tirando o logaritmo da razão entre dois picos seguidos, nasce o decremento logarítmico, chamado de delta:** ele é simplesmente gama vezes o período. Mediu dois picos e o tempo entre eles, você descobre gama na hora.
[thoughtful] **Na nossa água, a taxa de amortecimento vezes o período dá um decremento de quase zero vírgula quatro.**
[thoughtful] **Jogando esse valor na exponencial, a razão entre picos sai direto:** cada pico tem sessenta e sete por cento da altura do anterior, perdendo um terço do tamanho a cada volta.
[thoughtful] **Com o logaritmo de dois, a amplitude cai pela metade em menos de duas oscilações.** É exatamente assim que engenheiros medem o amortecimento de uma ponte, de um prédio ou de um diapasão: filma, mede dois picos e faz a conta. E quantas oscilações cabem antes de a energia se apagar vira uma nota de qualidade do oscilador, que a gente vai estudar ainda neste módulo.

### B4-1
[thoughtful] Agora vamos para o outro extremo, o do mel: **aqui o freio vence a disputa, gama é maior que ômega zero, e a raiz da diferença dos quadrados, que a gente chama de beta, é um número real, sempre menor que gama.**
[thoughtful] **Por isso as duas raízes continuam negativas:** uma mais perto de zero, menos gama mais beta, e outra bem mais negativa, menos gama menos beta.
[thoughtful] **A solução vira a soma de duas exponenciais decrescentes**, cada uma com a sua constante ajustada pela partida. Não aparece seno nem cosseno em lugar nenhum: o bloco não oscila.
[thoughtful] **No mel, a taxa de amortecimento é quase quatro vezes a frequência natural, então beta fica coladinho em gama**, como mostra a conta aí na tela.
[thoughtful] **Olha o abismo entre as duas raízes:** uma despenca a quase cinquenta por segundo, enquanto a outra fica arrastada, abaixo de um por segundo.
[curious] A exponencial rápida some num piscar de olhos; quem domina a curva quase o tempo todo é a lenta, que leva mais de um segundo só para cair a trinta e sete por cento. **E quando o freio é muito forte, essa taxa lenta encolhe para ômega zero ao quadrado sobre duas vezes gama.** Olha gama no denominador: quanto mais freio você coloca, mais devagar o bloco consegue voltar. O mel trava tanto que a mola quase não vence o líquido.

### B4-2
[thoughtful] E exatamente no empate? **Beta zera e as duas raízes viram uma só, menos gama.** Só que uma equação de segunda ordem precisa de duas soluções independentes, para poder ajustar tanto a posição quanto a velocidade iniciais. Falta uma peça.
[curious] O jeito elegante de achar essa segunda solução é olhar o supercrítico bem pertinho do empate. Como a equação é linear, a diferença entre as duas exponenciais dividida por duas vezes beta continua sendo solução. **E quando beta vai para zero, essa razão converge exatamente para o próprio tempo.**
[thoughtful] **Então o tempo vezes a exponencial também resolve a equação, e a solução geral do crítico é uma função do primeiro grau multiplicada pela exponencial.**
[thoughtful] **Ajustando os dois coeficientes pela posição e pela velocidade iniciais, exatamente como fizemos antes, a fórmula fecha bonita aí na tela.**
[thoughtful] **Com os números do óleo, solto parado de dez centímetros, dá para ver os dois fatores em ação:** na frente, uma reta que começa em dez centímetros e tenta crescer; atrás, a exponencial que puxa tudo de volta para zero. E a exponencial sempre ganha. Solto parado, o bloco volta suave e nunca cruza o equilíbrio.

### B4-3
[curious] Agora sim, dá para pagar a pergunta lá do começo. **Primeiro, combinar o que significa parar: entrar de vez numa faixa bem estreita, de um milímetro em volta do equilíbrio.**
[thoughtful] **Para o óleo, dá para resolver na mão: a curva igual a um centésimo do deslocamento inicial crava pouco mais de um segundo.**
[short pause]
[excited] **E olha o placar da corrida: óleo em um vírgula zero cinco segundo, mel em quase seis, e água em onze e meio!** A água até chega primeiro no zero, em um quarto de segundo, mas passa direto e fica balançando. O mel nunca passa, mas se arrasta. Isso o ensino médio não mostra: mais freio não significa parar mais rápido. Passou do crítico, aumentar o freio só atrasa o retorno.
[thoughtful, emphatic] **Solto parado, o amortecimento crítico é o mais rápido de todos entre os que nunca passam do zero.** É a medida exata: freio forte o bastante para matar a oscilação, e nada além disso.
[curious] Agora dá uma olhada na lupa, porque tem um segredo que os engenheiros adoram. **Se você aceitar que o bloco passe um único milímetro do zero e volte, dá para ser ainda mais rápido: com oitenta e três por cento do crítico, ele estaciona em dois terços de segundo.** Por isso muita máquina real é projetada um tiquinho abaixo do crítico.

### B4-4
[thoughtful] O exemplo mais famoso disso está debaixo do seu carro. **Imagina um carro com motorista, mil e cem quilos, apoiado numa suspensão equivalente a uma mola de trinta e cinco mil newtons por metro.**
[thoughtful] **Calculando a frequência natural dessa suspensão, ela oscilaria um pouco menos de uma vez por segundo**: sem amortecedor, o carro ficaria num balanço bem enjoativo.
[thoughtful] **Jogando massa e mola na fórmula do crítico, o projeto pede uma constante de amortecimento na casa dos doze mil e quatrocentos quilogramas por segundo.**
[thoughtful] **Amortecedor gasto vira subcrítico: você passa a lombada e a carroceria fica quicando.** Já um amortecedor duro demais vira supercrítico: a suspensão volta tão devagar que, se vier uma segunda lombada logo na frente, a mola ainda está comprimida da primeira e o tranco vai direto para você.
[thoughtful, emphatic] **Por isso o amortecedor de carro é projetado no crítico ou um pouquinho abaixo, exatamente como a gente acabou de ver na corrida.** É o amortecedor do ensino médio, agora com projeto e número. A mesma lógica vale para o ponteiro de um instrumento de medida e para a balança de precisão: você quer ler rápido, sem o ponteiro tremer. Já o violão e o diapasão são o oposto: subcríticos de propósito, com o mínimo de freio, para o som durar.

### B5-1
[curious] Tem um jeito de enxergar os três regimes de uma vez só. Coloca a posição, a velocidade dividida pela frequência natural e o tempo em três eixos no espaço. **Olhando de lado, a curva é exatamente aquele gráfico da posição no tempo que você já domina.**
[short pause]
[curious] **Agora gira a câmera noventa graus e olha bem de frente, ao longo do eixo do tempo.** O tempo sai de cena e você vê só posição e velocidade: o chamado plano de fase.
[thoughtful] **O subcrítico vira uma espiral, mergulhando para o centro.** Cada volta é uma oscilação completa, e cada volta fecha pela mesma fração que a anterior.
[thoughtful] **Já o crítico e o supercrítico não dão volta nenhuma: mergulham direto para o centro**, que é o bloco parado no equilíbrio, posição zero e velocidade zero.
[excited] **Afasta a câmera e o desenho inteiro se revela: um funil.** Sem freio nenhum, essa curva seria uma hélice de raio constante, girando para sempre. O amortecimento agarra essa hélice e vai estrangulando, até ela colapsar num ponto. Toda oscilação amortecida termina no mesmo destino: o centro desse funil.

### B5-2
[curious] Última imagem, e é a que amarra a aula inteira. **Desenha as duas raízes da equação característica num plano: na horizontal a parte real, que diz quão rápido apaga; na vertical a parte imaginária, que diz quão rápido oscila.**
[thoughtful] Sem freio, as duas raízes ficam lá em cima e lá embaixo no eixo vertical: oscilação pura, sem apagar nada. **Aumenta o freio, e elas caminham sobre um círculo de raio igual à frequência natural**, exatamente aquele Pitágoras de antes.
[thoughtful, emphatic] **No amortecimento crítico, as duas raízes colidem no eixo real.** Acabou a parte imaginária, acabou a oscilação.
[curious] Aumenta o freio mais um pouco, e elas se separam andando pelo eixo real negativo. **Só que o produto dessas duas raízes continua travado em ômega zero ao quadrado**: se uma dispara para longe à esquerda, a outra é obrigada a voltar para perto do zero.
[short pause]
[thoughtful] **E uma raiz colada no zero significa uma exponencial que quase não decai: é o mel.** Isso o ensino médio não mostra: subcrítico, crítico e supercrítico não são três assuntos separados, são três trechos do mesmo caminho de duas raízes. E essa mesma figura vale para um circuito elétrico com resistor, indutor e capacitor, e para qualquer sistema na natureza que oscila e perde energia.

### S1
[calm, satisfied] Então, amarrando tudo. **Uma força de freio proporcional à velocidade produz uma única equação, controlada pela disputa entre duas taxas: a do amortecimento e a da mola.**
[calm, satisfied] **O sinal do discriminante decide o destino do movimento, separando os três regimes.**
[calm, satisfied] **Freio fraco oscila dentro de uma envoltória exponencial, um pouco mais lento que sem freio; no empate, o crítico volta o mais rápido possível sem cruzar o zero; e freio demais escorre cada vez mais devagar.** A pergunta lá do começo está respondida: nem o menos freado nem o mais freado. Quem para primeiro é o óleo, bem na fronteira. A amplitude cai em um sobre gama, a energia na metade desse tempo, e dois picos num gráfico já entregam o amortecimento do sistema.

### S2
[happy] Se depois de hoje você nunca mais vai olhar para o amortecedor de um carro do mesmo jeito, se inscreve no Parallax Lab, ativa o sininho e manda esse vídeo para aquele amigo que acha que quanto mais freio, melhor.
[curious] E antes de ir, fica uma pergunta. Até agora a gente soltou o bloco e deixou o freio vencer. **Mas e se alguém continuar empurrando esse bloco, num ritmo fixo, para sempre?** O freio vai continuar tirando energia, e o empurrão vai continuar devolvendo. Quem ganha essa briga, e o que acontece quando o ritmo do empurrão bate certinho com o ritmo da mola? No próximo vídeo, o oscilador forçado.
[happy] Até a próxima!
