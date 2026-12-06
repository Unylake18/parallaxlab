# Narração v1.4 (refinada e conferida) · yt_0080 · FÍSICA II · EP. 08 · Fator de qualidade, largura e energia

Base: a v1.2 (minha), com o refino Gemini filtrado e conferido com a física e com a tela do preview v3. Mesmas 22 âncoras e os mesmos 120 gatilhos em **negrito**, na mesma ordem (1 gatilho = 1 linha da coluna ou 1 evento de palco). Tags do ElevenLabs v4 entre colchetes, uma por trecho.

**Aproveitado do refino:** troca da letra solta pelo nome "fator de qualidade" em quase toda a fala; "a eme" para a sigla AM; menos leitura literal de fórmula em B1-1, B1-3, B1-4, B1-6, B2-1, B3-1 e B4-1; números falados mais naturais ("zero vírgula dois", "zero vírgula oito"); "Agora olha o título aí em cima" no B3-4; fecho "A pergunta do começo está respondida" no S1.
**Recusado ou corrigido por mim:** (1) B4-2 dizia "na frente os de pouco atrito, altos e finos": na cena a profundidade é b = 2,0 na frente e b = 0,10 ao fundo, então o texto agora diz o contrário; (2) B1-4: o seno do atraso é o cosseno do ângulo entre força e velocidade, então "equivale ao fator de potência" e não "é o fator de potência"; (3) B3-1: "pela letra quê" força fonética (regra do Kaio: letra como aparece); virou "pela letra Q"; (4) B3-4: "bem acima de dois pi" soava errado (dois pi é uns seis); (5) B4-1: "exatamente a meia largura" é aproximação, tirei "exatamente"; (6) A1: "Fala, pessoal!" não consta do padrão do canal, ficou "Bem-vindos ao Parallax Lab."

**Contagem:** ver `fonte/contagem_v1_4.txt` (≈ 3.74 mil palavras ≈ 20:49 a 3 palavras/s; 120 gatilhos).
**Pronúncia:** "ômega", "gama", "Bhaskara", "Euler". Conferir na amostra de voz: "Breit-Wigner" (B4-1) e "a eme" (B4-3). Nenhum téta, nenhum ξ.

---

## H1 · por que quem demora a parar é exigente com o ritmo?

[curious] Olha essas duas bancadas iguaizinhas: mesmo bloco, mesma mola, mesmo motor. A única diferença está no amortecedor. Em cima, o pistão mexe dentro da água. Embaixo, dentro do ar. **Agora puxa os dois blocos dez centímetros e solta.**
[thoughtful] **Depois de oito idas e voltas, o da água praticamente parou:** sobrou só quatro por cento. Enquanto isso, o do ar continua balançando com quase metade do tamanho inicial.
[thoughtful] **Agora liga o motor** nas duas bancadas, sacudindo a ponta da mola com meio centímetro de curso, bem no ritmo próprio do bloco. **O do ar balança quatro vezes mais que o da água:** quase dezesseis centímetros contra apenas quatro.
[curious] Até aqui, nenhuma surpresa: menos atrito, mais balanço. Só que agora o motor erra o ritmo, só cinco por cento mais devagar. **O da água quase nem percebe, continua com oitenta e dois por cento. Já o do ar despenca para menos de um terço.**
[curious] **Então quem demora mais para parar sozinho é justamente quem fica mais exigente com o ritmo. Por quê?**

---

## A1 · bem-vindos e título

[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre que um número só responde às duas perguntas: quanto tempo o oscilador toca sozinho e quão exigente ele é com o ritmo.**
[thoughtful] No vídeo passado, vimos o efeito do motor. **Quando ele sacode um oscilador com atrito, a amplitude forma um pico perto da frequência natural.** **E com menos atrito esse pico não fica só mais alto: ele fica mais fino.** Hoje vamos medir essa largura, descobrir para onde vai a energia que o motor gasta e juntar tudo num número só, a régua que os engenheiros usam para avaliar um oscilador.

---

## R1 · como você viu no ensino médio

[thoughtful] No ensino médio, essa história aparece em três frases curtas. **A ressonância é o lugar onde a amplitude fica máxima.** **O atrito é quem transforma energia mecânica em calor.** **E sintonizar o rádio é escolher uma frequência e deixar as outras de fora.**
[curious] Tudo certo. Só que ficam no ar três perguntas sem resposta. **Máxima quanto? Larga quanto? E quanta energia o motor gasta para manter aquilo balançando?** É isso que a gente vai medir agora.

---

## B1-1 · para onde vai a energia: motor contra amortecedor

[thoughtful] Daqui em diante a gente fica com a bancada da água, agora com o motor no curso de dois centímetros, onde o bloco balança quase dezesseis centímetros no ritmo. Vamos começar pela energia. **A energia mecânica do bloco é a soma que você já conhece: a cinética do movimento mais a potencial elástica guardada na mola.**
[thoughtful] Para ver como ela varia, **deriva no tempo.** A regra da cadeia derruba o quadrado, corta o fator meio e faz a velocidade multiplicar os dois termos. **Coloca a velocidade em evidência.** **E dentro do parêntese aparece um pedaço da própria equação do movimento:** massa vezes aceleração mais força da mola é igual à força do motor menos o freio do amortecedor.
[thoughtful, emphatic] **Resultado: a energia muda pela potência que o motor entrega, força vezes velocidade, menos a potência que o amortecedor queima, proporcional ao quadrado da velocidade.** Pensa numa conta de banco: entra o depósito do motor, sai o saque contínuo do atrito. **Olha o medidor do lado do bloco:** ele não dispara nem zera, mesmo com o motor empurrando e o amortecedor freando o tempo todo. Então quanto entra e quanto sai, em média?

---

## B1-2 · a média de um ciclo

[thoughtful] Antes dessa conta, vale um atalho visual para duas médias que vão aparecer o tempo todo. **Você já conhece a identidade fundamental: cosseno ao quadrado mais seno ao quadrado dá um, em qualquer instante.** Repara que os dois gráficos são o mesmo desenho deslocado de um quarto de volta, então num ciclo inteiro eles têm a mesma média. **Se as duas médias são iguais e somam um, cada uma vale meio.** **Dá para ver direto no desenho: as sobras de cima** encaixam certinho nos buracos de baixo, deixando uma faixa reta bem na altura de meio.
[thoughtful] Agora a segunda média. **O produto do seno pelo cosseno é meio seno do dobro do ângulo.** Ele passa metade do ciclo positivo e metade negativo, com a mesma área de cada lado. **Por isso, a média dele num ciclo é zero.** Guarda esse par: média do quadrado vale meio, média do produto cruzado vale zero.

---

## B1-3 · quanto o amortecedor queima

[thoughtful] Vamos começar pelo amortecedor. **No regime estacionário, o bloco faz um cosseno no ritmo do motor, com aquela amplitude e aquele atraso que a gente já sabe calcular.** **Derivando no tempo, a frequência ômega cai para fora e o cosseno vira menos seno:** essa é a velocidade.
[thoughtful] **Elevando ao quadrado, a potência do amortecedor junta a constante de amortecimento com o quadrado da frequência, o quadrado da amplitude e o seno ao quadrado.** Repara que ela nunca fica negativa: o amortecedor só tira energia, nunca devolve. **E na média de um ciclo, o seno ao quadrado vira meio:** ou seja, ele queima, em média, metade da constante de amortecimento vezes o quadrado da frequência e o quadrado da amplitude, a cada segundo. Esse é o calor que vai esquentando o líquido do cilindro.

---

## B1-4 · quanto o motor deposita (e por que é igual)

[thoughtful] Agora o outro lado: o motor. **A potência dele é simplesmente a força do motor vezes a velocidade.** **Abre o seno da diferença:** a conta se parte em dois pedaços, um com seno vezes cosseno e outro com cosseno ao quadrado. **Na média de um ciclo, o produto cruzado zera e o cosseno ao quadrado vira meio.**
[thoughtful] **Sobra a potência média entregue pelo motor: metade da força máxima vezes ômega, vezes a amplitude, vezes o seno do atraso.** Esse seno mede o alinhamento entre a força e a velocidade, e equivale ao que os circuitos elétricos chamam de fator de potência.
[thoughtful] **Agora olha o triângulo dos ponteiros** que a gente montou: **nele, o cateto do atrito é a constante de amortecimento vezes ômega vezes a amplitude, e a hipotenusa é a força máxima.** Logo, o seno do atraso é um sobre o outro. **Substituindo, a força máxima cancela e a potência média do motor fica idêntica à do amortecedor.**
[thoughtful, emphatic] No regime estacionário, o motor não acumula nada no bloco: ele só paga a conta do atrito. Tudo o que entra sai como calor, volta após volta. É o ensino médio dizendo que o atrito vira calor, agora com a conta exata de quanto.

---

## B1-5 · na ressonância, instante a instante

[thoughtful] E na ressonância dá para ir além da média, olhando instante por instante. **Bem no ritmo natural, o atraso é um quarto de volta, então o deslocamento vira um seno.** **Derivando, a velocidade vira um cosseno, andando exatamente no passo da força.** **Assim, a potência do motor fica cosseno ao quadrado o tempo todo, sempre positiva ou zero.**
[thoughtful, emphatic] **E como na ressonância a força máxima empata com o termo do atrito, o motor entrega, a cada instante, exatamente o que o amortecedor queima.** Olha os dois gráficos na tela: são a mesmíssima curva.
[thoughtful] **Com entrada e saída empatadas, a energia guardada trava parada:** a cinética oscila com cosseno ao quadrado, a potencial com seno ao quadrado, e como a constante da mola é massa vezes ômega zero ao quadrado, a soma fecha num valor constante. **A mola e a inércia trocam energia entre si em perfeito compasso,** e o motor só cobre o atrito.
[curious] **E fora do ritmo?** Aí a energia guardada sobe e desce, e o motor entra num cabo de guerra: passa parte da volta dando energia e parte pegando de volta. Quanto mais longe do ritmo, maior esse vai e volta. **É isso que o ensino médio não mostra:** a ressonância é o único ritmo em que o motor nunca recebe energia de volta.

---

## B1-6 · a curva da potência: pico exato

[thoughtful] Agora dá para desenhar quanto o motor gasta em cada ritmo. **A potência média usa a constante de amortecimento, o quadrado da frequência e o quadrado da amplitude.** **E do vídeo anterior, a amplitude ao quadrado do oscilador forçado traz a força máxima ao quadrado sobre o denominador com mola, inércia e atrito.** **Substituindo, surge essa fração.** Grande, mas não assusta.
[thoughtful] **Agora olha o truque: divide em cima e embaixo por ômega ao quadrado.** A frequência some do numerador e, embaixo, fica trancada num único parêntese ao quadrado: a disputa entre a mola e a inércia.
[thoughtful, emphatic] Como um quadrado nunca é negativo, o denominador é mínimo quando esse parêntese zera. **E ele zera exatamente na frequência natural, cravando ali o pico da potência.** Sem "quase": o pico da amplitude escorrega um pouquinho para a esquerda, mas o da potência fica cravado em ômega zero. **Olha a curva** nascendo da esquerda para a direita. **Na nossa bancada com água, o pico é a força máxima ao quadrado sobre duas vezes a constante de amortecimento: zero vírgula dois watt.** Um quinto de watt, e é só isso que mantém o bloco balançando quase dezesseis centímetros.

---

## B2-1 · a largura: onde a potência cai à metade

[curious] Agora, como medir com rigor se um pico é largo ou fino? A convenção mais usada na física e na engenharia é olhar onde a potência cai **à metade da altura.** Essa é a nossa régua.
[thoughtful] **Igualando a potência à metade do máximo,** o raciocínio é direto: para a fração cair pela metade, o denominador precisa dobrar. **Então o colchete de baixo tem que valer o dobro do quadrado da constante de amortecimento.** Tira um quadrado de cada lado: **o termo da inércia menos o da mola, ao quadrado, empata com o quadrado do atrito, logo ele mesmo vale mais ou menos a constante de amortecimento.**
[thoughtful] **Multiplicando por ômega, nascem duas equações do segundo grau,** uma para cada sinal. **Bhaskara nas duas, ficando só com a raiz positiva:** repara que a frequência de baixo e a de cima têm o mesmo bloco com a raiz quadrada, mudando apenas o sinal do atrito.
[excited] **Então, na hora de subtrair, a raiz quadrada inteira vai embora e a largura do pico sobra limpíssima: só a constante de amortecimento sobre a massa.** Exato, sem aproximação nenhuma, e a mola nem aparece: quem dita a largura é só o atrito por unidade de massa.

---

## B2-2 · números: água e ar; o centro é a média geométrica

[thoughtful] Ainda sai um detalhe bonito dessas duas raízes: **multiplicando a frequência de baixo pela de cima, os termos com o atrito se cancelam e sobra ômega zero ao quadrado.** A frequência natural fica no centro do pico, no sentido da média geométrica.
[thoughtful] Vamos aos números da bancada. **Na água, divide o atrito pela massa e a largura dá zero vírgula oito radiano por segundo.** **O pico se espalha em volta da frequência natural, de pouco menos de seis até pouco mais de seis vírgula sete.** **Agora olha a curva do ar:** **como o atrito é um quarto, a largura também é um quarto, zero vírgula dois radiano por segundo.** **É exatamente o que a bancada do começo mostrou:** errar o ritmo em cinco por cento, pouco mais de zero vírgula três radiano por segundo, ainda cai dentro do pico largo da água, mas já joga o bloco fora do pico fino do ar.
[thoughtful] **E como a potência média é proporcional ao quadrado da velocidade máxima, que é ômega vezes a amplitude, metade da potência equivale a dividir a velocidade por raiz de dois, cerca de setenta e um por cento do máximo.** Por isso muita gente mede a largura de uma ressonância a setenta e um por cento da altura.

---

## B2-3 · largura vezes tempo dá um

[curious] Agora a virada que responde à pergunta do começo. **Desliga o motor e deixa o bloco sozinho.** Lembra das oscilações amortecidas? **Com pouco atrito, a amplitude cai como uma exponencial com taxa gama, que é a constante de amortecimento sobre duas vezes a massa.** **Como a energia vai com o quadrado da amplitude, o expoente dobra:** a energia cai com a taxa constante de amortecimento sobre massa. **Por isso, o tempo para a energia cair a trinta e sete por cento, um sobre o número de Euler, é a massa sobre a constante de amortecimento:** um vírgula vinte e cinco segundo na água, cinco segundos no ar.
[excited] **Agora multiplica esse tempo pela largura do pico: dá exatamente um.** [short pause] A mesmíssima razão, constante de amortecimento sobre massa, aparece nos dois lados. Quem demora quatro vezes mais para parar tem, obrigatoriamente, um pico quatro vezes mais fino. Essa é a resposta que o ensino médio não mostra: o tempo que um oscilador toca sozinho e a largura da ressonância dele são a mesma informação.

---

## B3-1 · o fator de qualidade: energia guardada contra energia perdida

[thoughtful] Então vamos dar nome a essa informação. **Os físicos definem o fator de qualidade, que aparece na tela pela letra Q, como dois pi vezes a energia guardada no oscilador dividida pela energia que ele perde a cada ciclo.** Esse dois pi parece detalhe agora, mas já já limpa todas as contas. **Pensa num reservatório:** de um lado, quanta energia fica guardada balançando; do outro, quanto vaza por volta. Um oscilador bom guarda muito e perde pouco.
[thoughtful] **Na ressonância, a energia guardada é aquela metade da constante da mola vezes amplitude ao quadrado, parada no tempo.** **E a perda por ciclo é a potência média vezes o período:** trocando o período por dois pi sobre ômega zero, um ômega corta e sobra pi vezes a constante de amortecimento, vezes ômega zero, vezes amplitude ao quadrado.
[thoughtful] **Na nossa água, com quase dezesseis centímetros, o reservatório guarda zero vírgula vinte e cinco joule.** **E a cada volta escoam zero vírgula dois joule pelo amortecedor**, que o motor repõe. Quase tudo o que está guardado vaza numa volta: a água é um oscilador bem ruinzinho.

---

## B3-2 · a conta do fator de qualidade

[thoughtful] Agora vamos juntar os dois pedaços. **Monta a fração** com energia guardada em cima e perda por ciclo embaixo. **O dois pi corta com o pi e o meio, e a amplitude ao quadrado sai de cima e de baixo:** sobra a constante da mola sobre a constante de amortecimento vezes ômega zero. Como a amplitude cancelou, esse número é do próprio oscilador, não depende do motor. **Trocando a constante da mola por massa vezes ômega zero ao quadrado, um ômega cancela:** o fator de qualidade fica massa vezes ômega zero sobre a constante de amortecimento.
[thoughtful, emphatic] **Ou, escrito só com o que a gente mede na bancada: raiz da constante da mola vezes a massa, sobre a constante de amortecimento.** Mola dura e bloco pesado guardam energia; amortecedor forte joga fora.
[thoughtful] **Na água, essa conta fecha em sete vírgula nove.** **No ar, com um quarto do atrito, sobe para trinta e um vírgula seis: quatro vezes mais.** Um número puro, sem unidade, que agora vai responder tudo o que a gente viu.

---

## B3-3 · as três caras do fator de qualidade

[curious] Esse número aparece com três caras diferentes. **Primeira cara: altura.** Olha o primeiro painel. **A amplitude no ritmo dividida pela amplitude bem devagar, quando o bloco só acompanha o curso da mão, devolve exatamente a mesma fração: o fator de qualidade.** **Na bancada com curso de dois centímetros, o pico era quase dezesseis: sete vírgula nove vezes mais.** A ressonância multiplica o curso do motor exatamente pelo fator de qualidade. Está respondido o "máxima quanto".
[thoughtful] **Segunda cara: largura.** Passa para o segundo painel. **A frequência natural dividida pela largura do pico cai na mesma fórmula: massa vezes ômega zero sobre a constante de amortecimento.** **Divide a frequência natural pela largura na água e cai, de novo, em sete vírgula nove.** Um oscilador com fator de qualidade igual a mil tem um pico com apenas um milésimo da frequência de largura.
[thoughtful] E a **terceira cara: o tempo.** Volta para o oscilador sozinho. **Quanto ele decai durante tantas idas e voltas quanto vale o fator de qualidade? Gama vezes essa quantidade de períodos dá exatamente pi.** **Então, depois desse número de idas e voltas, a amplitude cai para a exponencial de menos pi, cerca de quatro por cento.** Água, fator perto de oito: oito idas e voltas e acabou. Ar, perto de trinta e dois: trinta e duas idas e voltas. É o contador lá do começo.

---

## B3-4 · "quando apropriado": fator grande, fator pequeno

[curious] Agora olha o título aí em cima: "quando apropriado". Por que essa ressalva? **A razão entre gama e ômega zero é um sobre duas vezes o fator de qualidade.** Com isso, tudo o que o atrito faz vira conta com esse fator. **A frequência da oscilação livre fica um pouco abaixo da natural,** **e o pico da amplitude também escorrega: os dois desvios caem com o inverso do fator de qualidade ao quadrado.** Na água, com fator perto de oito, isso dá menos de meio por cento. Invisível.
[thoughtful] **Mas começa a descer esse fator. Em um meio, chegamos ao amortecimento crítico: não oscila mais. Abaixo de zero vírgula setenta e um, a amplitude nem tem pico.**
[thoughtful] **Olha a tabela:** com fator cem ou trinta, a perda real por ciclo praticamente bate com dois pi dividido pelo fator de qualidade. **Com fator oito, já desvia:** com motor, a conta do reservatório segue exata; sem motor, a energia já cai bastante numa única volta, e a perda real fica menor que dois pi sobre o fator. **Só quando o fator de qualidade passa de uns dez,** com dois pi lá embaixo, perto de seis, a fração por volta fica pequena e as três caras dizem a mesma coisa. Com fator igual a um, não faz sentido nenhum contar idas e voltas.
[thoughtful, emphatic] **O que sobrevive para qualquer atrito é a largura: a largura do pico de potência é sempre ômega zero sobre o fator de qualidade.** Por isso ele funciona como régua para oscilador bom: de uns dez para cima, as três caras coincidem, e aí esse número vira a nota oficial do oscilador.

---

## B4-1 · perto do pico, todo oscilador tem a mesma forma

[thoughtful] Para quem trabalha com fator de qualidade alto, existe uma versão bem mais limpa da curva. **O termo da mola e da inércia vira massa vezes a diferença de quadrados entre ômega zero e ômega, tudo sobre ômega, e diferença de quadrados abre em soma vezes diferença.** **Bem perto do pico, ômega está colado em ômega zero, então a soma sobre ômega vale praticamente dois:** sobra duas vezes a massa vezes a distância até o pico.
[thoughtful] **Com isso, a potência vira o máximo vezes uma fração simples, somando a distância até o pico ao quadrado com meia largura ao quadrado.** **Metade da potência, a meia largura de cada lado.** Essa forma tem nome famoso: na óptica é a curva lorentziana, e na física nuclear é o pico de Breit-Wigner. Um átomo absorvendo luz, um núcleo capturando um nêutron, uma antena ou a nossa bancada: perto da ressonância, todo mundo desenha a mesma curva, mudando só dois números: onde fica o pico e quão largo ele é.

---

## B4-2 · a cordilheira da ressonância (Three.js; decisão 2)

[curious] Agora imagina juntar todos os amortecedores possíveis numa figura só. Para cada constante de amortecimento, levantamos a curva da potência; enfileirando todas, nasce uma cordilheira. **Olhando de frente,** aparece a família inteira de picos: na frente os de muito atrito, baixos e largos; lá atrás os de pouco atrito, altos e finos.
[thoughtful] **De lado,** a crista vai descendo: a altura do pico é a força máxima ao quadrado dividida por duas vezes a constante de amortecimento.
[thoughtful, emphatic] **E olhando de cima, as duas linhas de meia potência abrem em cunha.** **Elas seguem essa expressão aí na coluna,** com a frequência natural e meia largura para cada lado, **e a distância entre as duas cresce em linha reta perfeita com o atrito: sempre a constante de amortecimento sobre a massa,** em qualquer ponto da cordilheira. Nem a mola nem o motor mudam essa largura.

---

## B4-3 · rádio: seletividade

[curious] E por que alguém quer um pico tão fino? Pensa no rádio. **A largura em frequência comum é a frequência da estação dividida pelo fator de qualidade:** o dois pi cancela em cima e embaixo, então a conta vale direto em hertz. **As estações de rádio a eme ficam separadas por dez quilohertz umas das outras, ali perto de mil quilohertz.** Para escutar uma emissora e deixar a vizinha de fora, **a largura precisa ficar abaixo de dez quilohertz: fator de qualidade de cem para cima.** Com fator cinquenta, as vizinhas já invadem o som com metade da potência. É a sintonia do ensino médio, agora com a conta exata de quão fino o pico precisa ser.
[thoughtful] **E o rádio nem tem mola: ele usa bobina, resistor e capacitor, mas a equação é a mesma: a bobina faz o papel da massa, o resistor faz o papel do amortecedor, e o inverso do capacitor faz o papel da mola.** **Por isso, o fator de qualidade do circuito sai da mesma conta: um sobre a resistência vezes a raiz da indutância sobre a capacitância.** Esse circuito a gente vai ver no módulo de corrente alternada.

---

## B4-4 · o preço da seletividade

[thoughtful] Só que existe um preço, e ele mora naquela conta de largura vezes tempo dar um. **Pico fino quer dizer tempo longo:** um oscilador muito seletivo demora para embalar quando o sinal chega e demora para parar quando ele sai.
[thoughtful] **O relógio de quartzo transforma isso em vantagem: o cristal vibra trinta e duas mil setecentas e sessenta e oito vezes por segundo, que é dois elevado a quinze**, fácil de dividir por dois quinze vezes até dar um pulso por segundo, **e tem um fator de qualidade na casa das dezenas de milhares.** Ele só aceita um ritmo e guarda essa cadência volta após volta: é por isso que marca bem a hora.
[thoughtful] **Já a suspensão do carro quer o contrário: fator de qualidade perto de meio, o crítico.** Ela tem que responder a qualquer buraco e parar logo. Um alto-falante também quer fator de qualidade baixo, senão zumbe numa nota só. Nenhum é melhor: cada oscilador escolhe o fator de qualidade do trabalho que tem que fazer.

---

## S1 · síntese

[calm, satisfied] A pergunta do começo está respondida. **No regime estacionário, o motor só paga o atrito: a potência que ele entrega é idêntica à que o amortecedor queima, e bem na ressonância isso vale a cada instante.** **O pico dessa potência fica cravado na frequência natural, e a largura dele é a constante de amortecimento sobre a massa, o mesmo número que diz quão depressa a energia de um oscilador livre vai embora.** **E o fator de qualidade junta tudo: ele é a altura do pico em relação ao curso do motor, a frequência natural em larguras e o número de idas e voltas até o oscilador se calar.** [short pause] Quem demora a parar é exigente com o ritmo porque guarda muito e perde pouco, e isso é uma coisa só.

---

## S2 · CTA e desafio (decisão 6)

[happy] Se agora você entende por que quem demora a parar é exigente com o ritmo, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que sintonizar rádio é só girar um botão.
[curious] E antes de sair, fica um desafio. **Um diapasão de quatrocentos e quarenta hertz tem fator de qualidade mil.** Quantas idas e voltas ele faz até a energia cair a trinta e sete por cento, e quanto tempo isso dura? Deixa a conta nos comentários.
[happy] Até a próxima!
