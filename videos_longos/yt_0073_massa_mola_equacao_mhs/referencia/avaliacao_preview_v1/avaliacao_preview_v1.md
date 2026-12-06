# Avaliação do preview v1 · yt_0073 · FÍSICA II · EP. 01 · Massa–mola e a equação do MHS

Data: 2026-11-29. Material: `yt_0073_preview_v1_gpt.zip`, com o vídeo 540p15 de 21:09,5, 30 stills 1920×1080 e o QA (15 portões "PASSOU").

Como conferi:
- os 30 stills em resolução cheia, comparados com os alvos;
- o vídeo inteiro, um quadro a cada 3 s (423 quadros);
- quadros extras nas transições;
- a medição de movimento no trecho do carro.

Prancha com os 10 problemas mais visíveis: `problemas_v1.jpg`.

## Veredito

**Ainda não dá para ir para a voz.** A física está certa, a escrita é com caneta e os 115 gatilhos batem. Os problemas estão em outros três pontos.

1. **Um bug de LaTeX visível** no B3-3, descrito no item C1.
2. **Telas vazias ou paradas** enquanto a voz fala: cerca de 17 s no começo do B2-1, 17 s no B2-3 e 8 s no B3-2. O B1-4 inteiro (cerca de 1 min) não tem desenho nenhum, e o B4-2 é 1 min de gráfico parado. A causa está em parte na narração: há 31 trechos com mais de 40 palavras entre um gatilho e o próximo (o pior tem 131).
3. **Grade e acabamento.** Quase nada encosta na retícula; o erro é meu, explicado no item G1. Há também sobreposições, textos soltos longe do que explicam e caixas largas demais.

Então são duas coisas, que podem andar em paralelo:
- **Preview v2**, com as correções abaixo.
- **Narração v1.3:** marcar gatilhos novos nos trechos longos (só negrito em frases que já existem, sem trocar palavras) e mandar o trailer novo (H2, A1 e S2 da v1.2) para o refino Gemini/GPT, porque ele ainda não passou por refino.

A voz entra só depois disso, no HANDOFF FINAL.

Obs.: este episódio não tem cena 3D. Li o pedido "representações gráficas do 3D, alinhado na grade, sem poluir, legível, sobreposições" como valendo para todos os desenhos.

---

## G · Regras globais da v2 (valem para todas as cenas)

**G1. Tudo na retícula.** A retícula do fundo tem passo de 1 u (120 px), com origem no centro, então as linhas caem nas coordenadas inteiras do Manim.
- O handoff v1 mandou usar parede em x = −6,8, piso em y = 0,4 e eixos dos gráficos em (−6,8; −2,2). Tudo isso fica 0,2 u fora das linhas. O Claude Code até anotou isso em `grade_v1.txt`. O erro é meu.
- Na v2, todo elemento estrutural cai em coordenada inteira:
  - paredes, pisos, tetos e trilhos;
  - eixos dos gráficos e a origem de cada um;
  - bordas de cartões, molduras e selos;
  - centros das rodas;
  - a linha de equilíbrio.
- Bloco: lado de 1 u, com as bordas nas linhas quando parado no equilíbrio (centro em x meio-inteiro).
- Valores novos:
  - parede em x = −7;
  - piso das bancadas em y = 0 (B1/B2/B4) ou y = 1 (quando há gráfico embaixo);
  - eixo t em y = −2;
  - eixo vertical do gráfico em x = −7;
  - 1 u = T/4.
- Isso muda os pontos de verificação do portão MHS/Grade; o portão continua igual.

**G2. A linha tracejada de equilíbrio passa por trás do bloco.** Hoje ela corta a letra *m*. Vale também para o cursor do gráfico, que passa por trás dos textos.

**G3. Rótulo junto do que ele nomeia.**
- Distância máxima de 0,3 u entre o rótulo e a coisa: seta, chave, curva ou bloco.
- Nenhum texto explicativo solto a mais de 1 u do desenho. Hoje ficam soltos "PARA COMPARAR", "SEMPRE SOBRA CALOR PERDIDO", "MARCAS A CADA…", "A ÁGUA EMPURRA…", a legenda "x v a" e "0,020 m (AMPLIADO)".

**G4. Nenhuma sobreposição medida em pixel.** Afastamento mínimo de 12 px entre traço e texto, traço e seta, e texto e texto. O portão de sobreposição tem de medir em pixel; o QA v1 passava "por construção".

**G5. Cartão `ENSINO MÉDIO` e selo no topo, acima da coluna.**
- Hoje o cartão cola na 1ª linha da coluna (27 px no B3-1) e o selo encosta no logo.
- Na v2:
  - o cartão desce para o canto inferior direito (borda direita em x = 7, borda de baixo em y = −3), sempre no mesmo lugar;
  - o selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` fica no topo da coluna, com a borda de cima em y = 3, e a coluna começa em y = 2,25.

**G6. Molduras e caixas abraçam o conteúdo:** 0,3 u de folga em cada lado, com as bordas arredondadas para a linha inteira mais próxima. Hoje "MHS: …", "ISOCRONISMO…" e "MESMO ω…" têm meia caixa vazia.

**G7. Palco presente desde o primeiro quadro da âncora.**
- O desenho da cena entra no início da âncora, não no 1º gatilho.
- A caneta da coluna continua esperando o seu gatilho.
- Portão novo, Q-VAZIO: nenhum trecho com mais de 1,5 s em que só haja cabeçalho, selo ou uma linha de título.
- Medir por script (pixels fora do cabeçalho, do logo e da faixa de baixo).

**G8. Desenho vivo onde a voz fala do movimento.**
- Bancada com o bloco oscilando (no período de vídeo da cena) sempre que a voz fala de "solta", "vai e volta" ou "passa pelo centro".
- Nos gráficos estáticos, um cursor percorrendo a curva sincronizado com o bloco.
- Hoje o B2-3, o B3-3 e o B4-2 ficam parados.
- Sem efeito: nada de pulso, brilho ou rastro.

**G9. Fórmula no padrão da casa.**
- Espaço fino entre coeficiente e função: `−Aω\,\mathrm{sen}`. Hoje sai "Aωsen".
- Parênteses de texto viram parênteses do MathTex: `NA PONTA (x = ±A):`, sem os espaços "( x".
- `√(m/k)` passa a `\sqrt{m/k}`, com a barra dentro e na mesma altura em todas as cenas.
- ✓ sempre turquesa (hoje alterna branco e turquesa).

**G10. Densidade das molas.** No máximo 10 voltas por mola nas bancadas curtas (B2-3 e B3-2). Hoje passam de 13 em 2 u e viram uma faixa cinza.

---

## C · Correções por âncora

**C1 · B3-3 (bug).**
- A linha B3-3.5 aparece como `mimes4 ⇒ Times2; kimes4 ⇒ T ÷ 2`: o `\t` de `\times` virou tabulação, porque a string não é raw.
- Correto: `m \times 4 \Rightarrow T \times 2;\quad k \times 4 \Rightarrow T \div 2`, com `r"..."`.
- Conferir por grep todas as strings com `\t`, `\f`, `\r`, `\b` e `\n` dentro de MathTex.
- Portão novo: o texto renderizado de cada linha não pode conter "imes", "rac" nem "heta" soltos.

**C2 · H1.**
- Os três rótulos `v` ficam em alturas diferentes e longe das setas. Pôr cada um colado à cauda da sua seta.
- Rótulos `PUXÃO 1/2/3` em x = 4, alinhados à esquerda.
- Os fantasmas tracejados do puxão 1 se sobrepõem ao bloco. Desenhar só a parte que não coincide, ou o fantasma inteiro atrás do bloco, com alfa 0,45.

**C3 · Trailer (H2), vinhetas.** O desenho segue os alvos 02_01–02_12, com estes ajustes:
- **Harmonógrafo:**
  - o braço da caneta nasce de um pivô visível acima do papel (círculo de 0,08 u), sem atravessar a pergunta;
  - as pontas soltas da curva ficam dentro do papel;
  - no final, a curva fecha num ponto perto do centro: mais voltas, com o amortecimento chegando a 15% da amplitude.
- **Taça:** os arcos de som param 0,5 u antes da taça.
- **Pêndulos:** `ENERGIA` fica 0,25 u abaixo da seta curva.
- **Corda:**
  - a seta âmbar dupla fica centrada na conta âmbar (hoje está 0,35 u à esquerda) e a tracejada sai;
  - o conjunto desce 1 u para centrar na tela (hoje a metade de baixo fica vazia).
- **Violão:**
  - `1º`, `2º` e `3º` em Space Grotesk, com o ordinal "º" (hoje é o "°" de fórmula);
  - o texto "OS NÓS, ONDE A CORDA NÃO SE MEXE" está saindo "ONDEA": usar `Text` com espaço normal.
- **Mach:**
  - avião com 25% a menos, para as asas ficarem dentro do cone;
  - `FRENTES DE SOM DEIXADAS PARA TRÁS` vai junto do círculo maior, com seta fina até ele.
- **Navio:**
  - a linha d'água não passa por dentro do casco: são dois trechos, um de cada lado;
  - a água vai de borda a borda da tela, sem retângulo com quinas;
  - rótulo `EMPUXO` junto da seta grande;
  - o texto "A ÁGUA EMPURRA MAIS…" fica a 0,3 u da seta mais funda.
- **Filete:**
  - `ÁREA` encostado nas elipses (a 0,2 u);
  - as marcas de tempo viram pontinhos sobre o próprio filete, porque hoje parecem uma régua solta;
  - o filete termina num pequeno respingo ou numa linha de pia em y = −3, e não cortado no ar.
- **Temperatura:**
  - moléculas distribuídas por igual: grade 4×3 com sorteio de ±0,3 u e no mínimo 0,4 u da borda (hoje o meio da caixa fria está vazio);
  - setas sem cruzar outras moléculas.
- **Bomba:**
  - setinhas das moléculas sem se cruzar e sem sair do cilindro;
  - `SEM ESQUENTAR` acima da tracejada, sem tocar a curva laranja.
- **Motor:**
  - os cantos do ciclo se fecham (hoje a curva azul passa do canto de baixo à direita);
  - larguras coerentes com Q_quente = W + Q_frio: seta quente 0,6 u, trabalho 0,25 u, fria 0,35 u (hoje o trabalho é a mais fina e a fria quase do tamanho da quente);
  - `SEMPRE SOBRA CALOR PERDIDO` colado na seta azul.
- **Metal × madeira:**
  - as setas de calor começam na ponta do dedo e entram na placa, sem nascer dentro do dedo;
  - `OS DOIS NA MESMA TEMPERATURA` desce para y = −3,1, entre as placas.

**C4 · A1.**
- Hoje são cerca de 55 s de cartão de texto.
- Os selos `A CONTA INTEIRA NA TELA` e `EXERCÍCIOS EM TODO MÓDULO` estão embaixo de cada cartão e parecem pertencer a "ensino médio" e "superior". Na v2 eles ficam numa fileira própria, centrada, em y = −2,5, com ícones simples de linha:
  - uma coluna de três traços com ✓ para a conta inteira;
  - uma folha com três itens para os exercícios.
- Para a tela não ficar parada, a bancada pequena do cartão final do trailer continua oscilando no canto inferior esquerdo durante a A1, sempre a mesma.
- "BEM-VINDOS AO PARALLAX LAB" (2:15) está pequeno demais. Usar o tamanho do subtítulo, 0,4 u.

**C5 · R1.**
- O cartão grande diz "ENSINO MÉDIO" duas vezes (etiqueta e título). Manter só o título `COMO VOCÊ VIU NO ENSINO MÉDIO`.
- Moldura de x = −5 a x = 3 e de y = 2,5 a y = −3, nas linhas.
- `ENSINO SUPERIOR` e `DE ONDE ISSO VEM?` alinhados ao topo da moldura, em x = 4…7.

**C6 · B1-1 e B1-2.**
- Hoje a bancada ocupa só o quarto de cima à esquerda e a metade de baixo fica vazia por 1:30.
- No B1-1 e no B1-2, onde não há gráfico, a bancada cresce 1,25× e desce para o piso em y = 0.
- O eixo x laranja fica em y = −0,75, com a régua `0,030 m` sobre ele, embaixo do bloco, e não solta em y = −1,6.

**C7 · B1-3.**
- Gráfico a × x com a origem em (−3, −2).
- `INCLINAÇÃO −k/m` encostado na reta, com uma chave de inclinação (degrau de 1 u na horizontal e k/m na vertical).
- Moldura justa (G6).

**C8 · B1-4: entra um desenho (hoje não existe).**
- Durante 1 min a tela tem só a cópia de `a = −(k/m)x` e a coluna.
- Proposta: o gráfico x(t) embaixo, com a bancada oscilando em cima e, sobre a curva, uma parábola tangente curta (o "arco" da segunda derivada) que acompanha o cursor:
  - âmbar em cima, quando x > 0, a curva se dobra para baixo;
  - verde embaixo, quando x < 0, a curva se dobra para cima.
- Rótulo: `a = d²x/dt²: QUANTO A CURVA SE DOBRA`.
- É a imagem de "a aceleração é sempre contra o deslocamento" em linguagem de gráfico, e paga o "derivada segunda da posição" da fala.
- Também me parece certo pôr um gatilho em "derivada segunda" (ver N1).

**C9 · B2-1.**
- Nos primeiros 17 s a tela só tem a pergunta. A roda das derivadas entra no início da âncora, sem as setas, e cada seta acende no seu gatilho.
- As pontas das setas da roda param 0,15 u antes da borda dos painéis; hoje entram no painel e tocam a curva.
- `DUAS DERIVADAS = MEIA VOLTA` fica numa linha só, sem o "=" começando a segunda linha.
- Painéis com as bordas nas linhas (2 × 1 u cada).

**C10 · B2-2 (erro de sinal no desenho).**
- A curva cheia está **atrasada** em relação à tracejada (φ = 0), o que é φ < 0. A seta âmbar e o rótulo `φ` sugerem φ > 0.
- Para x = A cos(ωt + φ) com φ > 0, a curva cheia fica **adiantada**: o pico vem antes de t = 0.
- Correção: usar φ = +π/6 (a curva cheia começa em A cos 30° ≈ 0,87 A, descendo) e chave âmbar de φ/ω entre o pico da tracejada (t = 0) e o pico da cheia (t = −T/12), com a seta para a esquerda.

**C11 · B2-3.**
- 17 s vazios no começo: as duas bancadas e os eixos entram no início da âncora.
- Os blocos oscilam junto com os cursores dos mini-gráficos (G8).
- Tirar os rótulos dos mini-gráficos, que repetem os títulos da coluna.
- Molas com 8 voltas (G10).

**C12 · B3-1.**
- Rótulo `x` do eixo fica acima do eixo (hoje encosta na ponta da chave T).
- Cartão `ENSINO MÉDIO` na posição nova (G5).

**C13 · B3-2.**
- Os primeiros 8 s só têm a fórmula de T: as bancadas entram no início da âncora.
- Os blocos ganham o *m* e voltam ao lado de 1 u, iguais aos das outras cenas (hoje medem 0,6 u).
- As três paredes viram uma só, contínua.
- O texto `MESMOS ZEROS, A CADA 2 QUADRADINHOS` não pode ser cortado pela tracejada: subir para y = −0,6, à direita de x = −3.
- **Conta inteira:** a linha B3-2.6 pula degraus. Escrever:
  - `T = 2π √(1,0/10) = 2π √0,10`;
  - `≈ 2π · 0,316 ≈ 1,99 s`.
  - São duas linhas, e a voz continua igual.

**C14 · B3-3.**
- Além do C1: as duas bancadas oscilam no ritmo certo, com a de cima a T e a de baixo a T/2 quando a mola é 4k. É o que a linha B3-3.5 afirma.
- **Conta inteira:** `f = 20/2π ≈ 20/6,28 ≈ 3,18 Hz`.

**C15 · B4-1.**
- O cursor branco atravessa o texto `PICOS: …`. O texto vai para fora do gráfico (y = −3,4) ou o cursor para em y = −3,0.
- A legenda `x v a` sai; cada curva ganha o seu rótulo na ponta direita, na sua cor.
- `CENTRO: a = 0, |v| MÁXIMA` fica ao lado do cursor e se move com ele.

**C16 · B4-2.**
- Hoje é 1 min de gráfico parado.
- O cursor anda e para no pico de v, depois no pico de x (1 quadradinho depois) e por fim no pico de a, no ritmo dos gatilhos.
- As chaves T/4 e T/2 entram cada uma no seu gatilho.
- Eixo em x = −7 e y = 0.
- A frase de baixo fica em duas linhas curtas, sem os ";".

**C17 · B4-3.**
- Comparação a_max × g: a seta g vira horizontal, logo abaixo da seta a_max e com a mesma origem, para a comparação de comprimentos ficar direta (0,82). `PARA COMPARAR` sai; basta o rótulo `g = 9,8 m/s²` na seta.
- `0,020 m (AMPLIADO)` vai junto da seta A.
- **Conta inteira:** `a_max = Aω² = 0,020 · 20² = 0,020 · 400 = 8,0 m/s²`.

**C18 · B5-1.**
- `kΔL` vai ao lado da seta para cima, à esquerda dela; hoje está em cima da tracejada e longe da seta.
- A chave `ΔL` se afasta 0,3 u da seta.
- Teto e linhas de equilíbrio nas linhas inteiras.
- Os rótulos `RELAXADA / EQUILÍBRIO / OSCILANDO` sobem para 0,4 u abaixo do bloco mais baixo.
- Aos 18:03 um bloco aparece sozinho no ar antes da mola: a mola tem de nascer antes do bloco.

**C19 · B5-2.**
- A mola por cima dos raios da roda polui. Na v2:
  - roda sem raios (só pneu e aro);
  - a mola sobe do cubo até o arco da carroceria por dentro de uma "janela" de corte (retângulo arredondado escuro no arco), para ficar legível.
- **A lombada não existe:** o carro balança no ar. Desenhar a lombada passando por baixo da roda dianteira (meia-elipse de 0,3 u na estrada), da direita para a esquerda, no gatilho.
- Estrada em y = −1, numa linha inteira.
- `3,0 cm` fica a 0,3 u da coluna; hoje encosta em "MASSA SOBRE AS MOLAS".

**C20 · S1.**
- Rótulos e fórmulas a 500 px de distância. Rótulos alinhados à direita em x = −0,5 e fórmulas à esquerda em x = 0,5, um par por linha, nas linhas y = 1, 0 e −1.

**C21 · S2.**
- O texto `SOMBRA` fica a 0,2 u do traço tracejado (hoje encosta).
- A bancada e a roda aparecem juntas no início do S2 (hoje a bancada só aparece 15 s depois).
- O conjunto inteiro sobe 0,5 u.

---

## N · Narração (antes da voz)

**N1. Gatilhos novos, só negrito, sem trocar palavras.** Nos 31 intervalos com mais de 40 palavras, marcar frases que já existem como gatilhos, um a cada 25–35 palavras, ligados a algo que a tela faz: uma seta acende, o cursor para, o bloco é solto. Os piores casos:

| Âncora | Palavras até o gatilho |
|---|---|
| B4-2 | 131 |
| B2-3 | 104 |
| H2 | 95 |
| S2 | 84 |
| S1 | 82 |
| B1-1 | 77 |
| B1-2 | 75 |
| B1-3 | 72 |
| B4-1 | 73 |
| B1-4 | 65 |
| B4-3 | 65 |
| B5-2 | 65 |

Eu faço isso numa narração v1.3 junto com o handoff v2.

**N2. Refino do trailer.** O texto novo de H2, A1 e S2 (v1.2) não passou pelo Gemini/GPT. Recomendo mandar só esses três trechos para o refino agora, em paralelo com o preview v2.

**N3.** A fala do B1-4 ganha uma frase curta para o desenho novo do C8 ("é por isso que, no gráfico, a curva sempre se dobra de volta para o eixo"). Fica dentro do +10%.

## Próximo passo

1. HANDOFF v2 do preview, com G1–G10 e C1–C21, alvos v2 refeitos na grade e narração v1.3 com os gatilhos novos.
2. Refino do trailer (N2) em paralelo.
3. HANDOFF FINAL com voz, 1080p e entrega.
