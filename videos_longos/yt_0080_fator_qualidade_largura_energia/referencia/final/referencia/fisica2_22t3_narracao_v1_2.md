# Narração v1.2 · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia

Mesmo texto da fala da proposta v1.2 (seção (b)), separado por âncora. Gatilhos em **negrito** (1 gatilho = 1 linha da coluna ou 1 evento de palco `.pN`, na ordem). Tags do ElevenLabs v4 entre colchetes, uma por trecho. Pronúncia já limpa: "ômega", "gama", "téta" não aparece, ξ não aparece, nenhuma letra solta.

**Contagem:** 3.422 palavras ≈ 19:00 de fala a 3 palavras/s; 120 gatilhos (`fonte/contagem_v1_2.txt`). Esta é a narração para o **preview silencioso** (marca os gatilhos e o tempo de cada âncora). Ela ainda passa pelo refino Gemini/GPT antes da voz, que só vem no HANDOFF FINAL.

---

## H1 · por que quem demora a parar é exigente com o ritmo?

[curious] Duas bancadas iguaizinhas: mesmo bloco, mesma mola, mesmo motor. A única diferença é o amortecedor. Em cima, o pistão mexe dentro da água. Embaixo, dentro do ar. **Agora puxa os dois blocos dez centímetros e solta.**
[thoughtful] **Depois de oito idas e voltas, o da água praticamente parou:** sobrou quatro por cento. O do ar continua balançando com quase metade do tamanho inicial.
[thoughtful] **Agora liga o motor** das duas, sacudindo a ponta da mola com meio centímetro de curso, no ritmo próprio do bloco. **O do ar balança quatro vezes mais que o da água:** quase dezesseis centímetros contra quatro.
[curious] Até aqui, nada de estranho: menos atrito, mais balanço. Mas agora o motor erra o ritmo, só cinco por cento mais devagar. **O da água quase nem percebe, continua com oitenta e dois por cento. O do ar despenca para menos de um terço.**
[curious] **Então quem demora mais para parar sozinho é justamente quem fica mais exigente com o ritmo. Por quê?**

---

## A1 · bem-vindos e título

[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre que um número só responde às duas perguntas: quanto tempo o oscilador toca sozinho e quão exigente ele é com o ritmo.**
[thoughtful] **Quando um motor sacode um oscilador com atrito, a amplitude tem um pico perto da frequência natural.** **E com menos atrito esse pico não fica só mais alto: ele fica mais fino.** Hoje a gente vai medir essa largura, descobrir para onde vai a energia que o motor gasta e juntar tudo num número só, que os engenheiros usam para dizer se um oscilador é bom ou ruim.

---

## R1 · como você viu no ensino médio

[thoughtful] No ensino médio, **a ressonância é o lugar onde a amplitude fica máxima.** **O atrito é quem transforma energia mecânica em calor.** **E sintonizar o rádio é escolher uma frequência e deixar as outras de fora.**
[curious] Tudo certo. Só que ficam três perguntas sem resposta. **Máxima quanto? Larga quanto? E quanta energia o motor gasta para manter aquilo balançando?** É isso que a gente vai medir agora.

---

## B1-1 · para onde vai a energia: motor contra amortecedor

[thoughtful] Daqui em diante a gente fica com a bancada da água, agora com o motor no curso de dois centímetros, onde o bloco balança quase dezesseis centímetros no ritmo. E vamos começar pela energia. **A energia mecânica do bloco é a de sempre: a cinética, meia massa vezes velocidade ao quadrado, mais a potencial da mola, meia constante da mola vezes deslocamento ao quadrado.**
[thoughtful] **Deriva no tempo.** A regra da cadeia faz descer o quadrado e aparece a velocidade multiplicando tudo. **Coloca a velocidade em evidência.** **E dentro do parêntese está um pedaço da própria equação do movimento:** massa vezes aceleração mais mola vezes deslocamento é a força do motor menos o freio do amortecedor.
[thoughtful, emphatic] **Resultado: a energia muda pela potência do motor, força vezes velocidade, menos a potência do amortecedor, a constante de amortecimento vezes a velocidade ao quadrado.** Conta de banco: entra o depósito do motor, sai o que o amortecedor queima. **Olha o medidor do lado do bloco:** ele não cresce nem vai embora, mesmo com o motor empurrando e o amortecedor freando o tempo todo. Então quanto entra e quanto sai, em média?

---

## B1-2 · a média de um ciclo

[thoughtful] Para falar de média, a gente precisa de duas médias que vão aparecer o tempo todo. **Cosseno ao quadrado mais seno ao quadrado dá um, em qualquer instante.** E os dois gráficos são o mesmo desenho deslocado de um quarto de volta, então num ciclo inteiro eles têm a mesma média. **Se as duas médias são iguais e somam um, cada uma vale meio.** **Dá para ver no desenho: as sobras de cima** encaixam certinho nos buracos de baixo e sobra uma faixa reta na altura de meio.
[thoughtful] **E o produto do seno pelo cosseno é meio seno do dobro do ângulo.** Ele passa metade do tempo positivo e metade negativo, com a mesma área. **A média dele num ciclo é zero.** Guarda essas duas: média do quadrado é meio, média do produto cruzado é zero.

---

## B1-3 · quanto o amortecedor queima

[thoughtful] **No regime estacionário, o bloco faz um cosseno no ritmo do motor, com a amplitude e o atraso que a gente já sabe calcular.** **Derivando, a velocidade é menos ômega vezes a amplitude vezes o seno.**
[thoughtful] **Elevando ao quadrado, a potência do amortecedor fica a constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado vezes seno ao quadrado.** Repara que ela nunca é negativa: o amortecedor só tira, nunca devolve. **Na média, o seno ao quadrado vira meio:** o amortecedor queima, em média, meia constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado, a cada segundo. Esse é o calor que vai para o líquido do cilindro.

---

## B1-4 · quanto o motor deposita (e por que é igual)

[thoughtful] Agora o lado do motor. **A potência dele é a força do motor vezes a velocidade.** **Abre o seno da diferença:** aparece um pedaço com seno vezes cosseno e um pedaço com cosseno ao quadrado. **Na média, o produto cruzado zera e o cosseno ao quadrado vira meio.**
[thoughtful] **Sobra a potência média do motor: meia força máxima vezes ômega vezes amplitude vezes o seno do atraso.** Esse seno do atraso é tão importante que nos circuitos ele tem nome: fator de potência.
[thoughtful] **No triângulo dos ponteiros**, que a gente desenha aqui, **o cateto do atrito é a constante de amortecimento vezes ômega vezes a amplitude, e a hipotenusa é a força máxima.** Então o seno do atraso é um sobre o outro. **Substituindo, a força máxima cancela e a potência média do motor fica exatamente igual à do amortecedor.**
[thoughtful, emphatic] No regime estacionário, o motor não guarda nada a mais: ele só paga o atrito. Tudo o que entra sai como calor, volta após volta. É o ensino médio dizendo que o atrito vira calor, agora com a conta de quanto.

---

## B1-5 · na ressonância, instante a instante

[thoughtful] E dá para ir além da média. **Bem no ritmo, o atraso é um quarto de volta: o deslocamento vira um seno.** **E a velocidade vira um cosseno, exatamente no passo da força.** **A potência do motor fica cosseno ao quadrado o tempo todo, nunca negativa.**
[thoughtful, emphatic] **E como na ressonância a força máxima é a constante de amortecimento vezes ômega zero vezes a amplitude, o motor entrega, a cada instante, exatamente o que o amortecedor queima.** Olha os dois gráficos: são a mesma curva.
[thoughtful] **E a energia guardada fica parada:** cinética com cosseno ao quadrado, potencial com seno ao quadrado, e como a constante da mola é massa vezes ômega zero ao quadrado, as duas somam meia constante da mola vezes amplitude ao quadrado. **A mola e a inércia trocam energia entre si,** e o motor só cobre o atrito.
[curious] **E fora do ritmo?** Aí a energia guardada sobe e desce, e o motor passa parte de cada volta dando energia e parte pegando de volta. Quanto mais longe do ritmo, mais vai e volta. **É isso que o ensino médio não mostra:** a ressonância é o único ritmo em que o motor nunca recebe energia de volta.

---

## B1-6 · a curva da potência: pico exato

[thoughtful] Agora dá para desenhar quanto o motor gasta em cada ritmo. **A potência média é meia constante de amortecimento vezes ômega ao quadrado vezes amplitude ao quadrado.** **E a amplitude ao quadrado do oscilador forçado é a força máxima ao quadrado sobre aquele denominador com a mola, a inércia e o atrito.** **Substituindo, fica essa fração.** Grande, mas não assusta.
[thoughtful] **Agora um truque: divide em cima e embaixo por ômega ao quadrado.** O ômega some de cima e, embaixo, sobra um termo só que depende do ritmo: a constante da mola sobre ômega menos massa vezes ômega.
[thoughtful, emphatic] **Esse termo zera exatamente quando ômega é a frequência natural, e é aí que a potência é máxima.** Sem "quase": o pico da amplitude escorrega um pouquinho para a esquerda, mas o pico da potência fica cravado em ômega zero. **Olha a curva** nascendo da esquerda para a direita. **Na nossa bancada com água, o pico é a força máxima ao quadrado sobre duas vezes a constante de amortecimento: zero vírgula vinte watt.** Um quinto de watt, e é só isso que mantém o bloco balançando quase dezesseis centímetros.

---

## B2-1 · a largura: onde a potência cai à metade

[curious] Agora, como medir se um pico é largo ou fino? A convenção mais útil é olhar onde a potência cai **à metade da altura.** É a régua mais usada.
[thoughtful] **Igualando a potência à metade do máximo**, a gente cruza as frações: **o colchete de baixo tem que valer o dobro da constante de amortecimento ao quadrado.** **Então o termo da inércia menos o da mola, ao quadrado, vale a constante de amortecimento ao quadrado: ele mesmo vale mais ou menos a constante de amortecimento.**
[thoughtful] **Multiplicando por ômega, aparecem duas equações do segundo grau,** uma para cada sinal. **Bhaskara nas duas, ficando só com a raiz positiva:** a raiz de baixo e a raiz de cima têm o mesmo pedaço com a raiz quadrada, e só muda o sinal da constante de amortecimento.
[excited] **Então, na hora de subtrair, a raiz quadrada vai embora inteira e a largura do pico fica só a constante de amortecimento sobre a massa.** Exato, sem aproximação nenhuma, e a mola nem aparece: quem decide a largura é o atrito por unidade de massa.

---

## B2-2 · números: água e ar; o centro é a média geométrica

[thoughtful] Um detalhe bonito: **multiplicando a frequência de baixo pela de cima, os pedaços com o atrito se cancelam e sobra ômega zero ao quadrado.** A frequência natural fica no meio do pico, no sentido da média geométrica.
[thoughtful] **Na água, divide o atrito pela massa e dá zero vírgula oitenta radiano por segundo.** **O pico se espalha em volta da frequência natural, de um pouco menos de seis até um pouco mais de seis vírgula sete.** **Agora olha a curva do ar:** **o atrito é um quarto, então a largura é um quarto, zero vírgula vinte.** **É exatamente o que a bancada do começo mostrou:** errar o ritmo em cinco por cento, uns trinta centésimos de radiano por segundo, ainda cai dentro do pico largo da água e já fica fora do pico fino do ar.
[thoughtful] **E como a potência média é proporcional ao quadrado da velocidade máxima, que é ômega vezes a amplitude, metade da potência quer dizer velocidade com setenta e um por cento do máximo.** Por isso muita gente mede a largura de uma ressonância a setenta e um por cento da altura.

---

## B2-3 · largura vezes tempo dá um

[curious] Agora a pergunta do começo. **Desliga o motor e deixa o bloco sozinho.** **Com pouco atrito, a amplitude cai como uma exponencial com taxa gama, que é a constante de amortecimento sobre duas vezes a massa.** **A energia vai com o quadrado da amplitude, então o expoente dobra:** a energia cai com a constante de amortecimento sobre a massa. **E o tempo para a energia cair a trinta e sete por cento é a massa sobre a constante de amortecimento:** um vírgula vinte e cinco segundo na água, cinco segundos no ar.
[excited] **Agora multiplica esse tempo pela largura do pico: dá exatamente um.** [short pause] A mesma razão, constante de amortecimento sobre massa, aparece nos dois lados. Quem demora quatro vezes mais para parar tem um pico quatro vezes mais fino. Essa é a resposta da pergunta do começo, e o ensino médio não mostra: o tempo que um oscilador toca sozinho e a largura da ressonância dele são a mesma informação.

---

## B3-1 · o fator de qualidade: energia guardada contra energia perdida

[thoughtful] Então vamos dar nome a essa informação. **Os físicos definem o fator de qualidade como dois pi vezes a energia guardada no oscilador dividida pela energia que ele perde a cada ciclo.** **Pensa num reservatório:** de um lado, quanta energia está guardada balançando; do outro, quanto vaza por volta. Um oscilador bom guarda muito e perde pouco.
[thoughtful] **Na ressonância, a energia guardada é aquela meia constante da mola vezes amplitude ao quadrado, parada no tempo.** **E a perda por ciclo é a potência média vezes o período:** o dois pi sobre ômega zero corta um ômega, e fica pi vezes a constante de amortecimento vezes ômega zero vezes amplitude ao quadrado.
[thoughtful] **Na nossa água, com quase dezesseis centímetros, o reservatório tem zero vírgula vinte e cinco joule.** **E a cada volta saem zero vírgula vinte joule pelo amortecedor**, que o motor repõe. Quase tudo o que está guardado escoa em uma volta: a água é um oscilador bem ruinzinho.

---

## B3-2 · a conta do Q

[thoughtful] **Monta a fração** com as duas coisas. **O dois pi com o pi e o meio se cancelam, e a amplitude ao quadrado sai de cima e de baixo:** sobra a constante da mola sobre a constante de amortecimento vezes ômega zero. **Trocando a constante da mola por massa vezes ômega zero ao quadrado, um ômega cancela:** o fator de qualidade é massa vezes ômega zero sobre a constante de amortecimento.
[thoughtful, emphatic] **Ou, escrito só com o que a gente mede na bancada: raiz da constante da mola vezes a massa, sobre a constante de amortecimento.** Mola dura e bloco pesado guardam energia; amortecedor forte joga fora.
[thoughtful] **Na água, essa conta fecha em sete vírgula nove.** **No ar, com um quarto do atrito, sobe para trinta e um vírgula seis: quatro vezes mais.** Um número puro, sem unidade, que vai responder tudo o que a gente viu.

---

## B3-3 · as três caras do Q

[curious] **Primeira cara: altura.** Olha o primeiro painel. **A amplitude no ritmo dividida pela amplitude bem devagar dá, de novo, a constante da mola sobre a constante de amortecimento vezes ômega zero. É o fator de qualidade.** **Na bancada com curso de dois centímetros, o pico era quase dezesseis: sete vírgula nove vezes mais.** A ressonância multiplica o curso da mão exatamente por Q. É a resposta do "máxima quanto".
[thoughtful] **Segunda cara: largura.** Agora o segundo painel. **A frequência natural dividida pela largura do pico também é massa vezes ômega zero sobre a constante de amortecimento.** **Divide a frequência natural pela largura na água e cai, de novo, em sete vírgula nove.** Um oscilador com Q igual a mil tem um pico com um milésimo da frequência de largura.
[thoughtful] E a **terceira cara: o tempo.** Volta para o oscilador sozinho. **Quanto o oscilador livre decai durante Q idas e voltas? Gama vezes Q períodos dá exatamente pi.** **Então, depois de Q idas e voltas, a amplitude cai para a exponencial de menos pi, cerca de quatro por cento.** Água, Q quase oito: oito idas e voltas e acabou. Ar, Q trinta e dois: trinta e duas idas e voltas. É exatamente o contador do começo.

---

## B3-4 · "quando apropriado": Q grande, Q pequeno

[curious] Agora o "quando apropriado" do nome. **A razão entre gama e ômega zero é um sobre duas vezes Q.** Com isso, tudo o que o atrito faz vira uma conta com Q. **A frequência da oscilação livre fica um pouco abaixo da natural,** **e o pico da amplitude também: os dois desvios caem com o inverso do fator de qualidade ao quadrado.** Na água, com o Q perto de oito, isso dá menos de meio por cento. Invisível.
[thoughtful] **Mas desce o Q. Em um meio, é o amortecimento crítico: não oscila mais. Abaixo de zero vírgula setenta e um, a amplitude nem tem pico.**
[thoughtful] **Olha a tabela:** com Q cem ou trinta, a perda real por ciclo praticamente bate com dois pi sobre Q. **Com Q oito, já desvia:** com motor, a conta do reservatório é exata; sem motor, a energia cai bastante dentro de uma única volta, e a perda real fica menor que dois pi sobre Q. **Só quando o fator de qualidade passa de uns dez,** bem acima de dois pi, a fração por volta fica pequena e as três caras dizem a mesma coisa. Com Q um, não faz sentido nenhum contar idas e voltas.
[thoughtful, emphatic] **O que sobrevive sempre é a largura: a largura do pico de potência é ômega zero sobre Q para qualquer atrito.** Por isso a gente diz que o fator de qualidade é uma régua para oscilador bom. De uns dez para cima, as três caras dizem a mesma coisa, e é aí que ele vira a nota de um oscilador.

---

## B4-1 · perto do pico, todo oscilador tem a mesma forma

[thoughtful] Para quem trabalha com Q grande, existe uma versão mais simples da curva. **O termo da mola e da inércia é a massa vezes ômega zero ao quadrado menos ômega ao quadrado, sobre ômega, e a diferença de quadrados abre em soma vezes diferença.** **Perto do pico, a soma sobre ômega é praticamente dois:** fica duas vezes a massa vezes a distância até o pico.
[thoughtful] **A potência vira o máximo vezes uma fração com a distância até o pico ao quadrado mais meia largura ao quadrado.** **Metade da potência exatamente a meia largura de cada lado.** Essa forma tem nome: na óptica é a curva lorentziana, e na física nuclear é o pico de Breit-Wigner. Um átomo absorvendo luz, um núcleo capturando um nêutron, uma antena, a nossa bancada: perto da ressonância, todo mundo desenha a mesma curva, e só dois números mudam, onde fica o pico e quão largo ele é.

---

## B4-2 · a cordilheira da ressonância (Three.js; decisão 2)

[curious] Junta todos os amortecedores possíveis numa figura só. Para cada constante de amortecimento, a curva da potência; enfileirando as curvas, nasce uma cordilheira. **Olhando de frente,** é a família de picos: os de pouco atrito na frente, altos e finos; os de muito atrito atrás, baixos e largos.
[thoughtful] **De lado,** a crista desce: a altura do pico é a força máxima ao quadrado sobre duas vezes a constante de amortecimento.
[thoughtful, emphatic] **E de cima, as duas linhas de meia potência abrem em cunha.** **Elas ficam nessa fórmula,** com a frequência natural e meia largura, **e a distância entre as duas cresce em linha reta com o atrito: a constante de amortecimento sobre a massa,** em qualquer ponto da cordilheira. A largura não depende da mola nem do motor.

---

## B4-3 · rádio: seletividade

[curious] E por que alguém quer um pico fino? Por causa do rádio. **A largura em frequência é a frequência da estação dividida pelo Q:** o dois pi corta em cima e embaixo, então vale direto em hertz. **As estações de AM ficam a dez quilohertz uma da outra, perto de mil quilohertz.** Para escutar uma e deixar a vizinha de fora, **a largura tem que ser menor que dez quilohertz: Q de cem para cima.** Com Q cinquenta, as vizinhas entram com metade da potência. É a sintonia do ensino médio, com a conta de quão fino o pico precisa ser.
[thoughtful] **E o rádio não tem mola: ele tem bobina, resistor e capacitor, e a equação é a mesma: a bobina faz o papel da massa, o resistor o do amortecedor, e o inverso do capacitor o da mola.** **O fator de qualidade do circuito sai da mesma conta: um sobre a resistência vezes a raiz da indutância sobre a capacitância.** Esse circuito a gente vai ver no módulo de circuitos de corrente alternada.

---

## B4-4 · o preço da seletividade

[thoughtful] Mas existe um preço, e ele está naquela conta de largura vezes tempo dar um. **Pico fino quer dizer tempo longo:** um oscilador muito seletivo demora para começar a responder e demora para parar.
[thoughtful] **O relógio de quartzo aproveita isso: o cristal vibra trinta e duas mil setecentas e sessenta e oito vezes por segundo, que é dois elevado a quinze,** **e tem um Q na casa das dezenas de milhares.** Ele só aceita um ritmo e guarda esse ritmo volta após volta: é por isso que ele marca bem a hora.
[thoughtful] **Já a suspensão do carro quer o contrário: Q perto de meio, o crítico.** Ela tem que responder a qualquer buraco, de qualquer tamanho, e parar logo. Um alto-falante também quer Q baixo, senão ele zumbe numa nota só. Nenhum é melhor: cada oscilador escolhe o Q do trabalho que tem que fazer.

---

## S1 · síntese

[calm, satisfied] Então, a pergunta do começo. **No regime estacionário, o motor só paga o atrito: a potência que ele entrega é exatamente a que o amortecedor queima, e na ressonância isso vale a cada instante.** **O pico dessa potência fica cravado na frequência natural, e a largura dele é a constante de amortecimento sobre a massa, o mesmo número que diz quão depressa a energia de um oscilador livre vai embora.** **E o fator de qualidade junta tudo: ele é a altura do pico em relação ao curso do motor, a frequência natural em larguras e o número de idas e voltas até o oscilador se calar.** Quem demora a parar é exigente com o ritmo porque guarda muito e perde pouco, e isso é uma coisa só.

---

## S2 · CTA e desafio (decisão 6)

[happy] Se agora você entende por que quem demora a parar é exigente com o ritmo, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que sintonizar rádio é só girar um botão.
[curious] E fica um desafio. **Um diapasão de quatrocentos e quarenta hertz tem fator de qualidade mil.** Quantas idas e voltas ele faz até a energia cair a trinta e sete por cento, e quanto tempo isso dura? Deixa a conta nos comentários.
[happy] Até a próxima!
