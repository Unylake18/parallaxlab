# Avaliação do preview v2 · yt_0083 · FÍSICA II · EP. 11 · Batimento como troca de energia

Preview: `renders/v2/yt_0083_preview_v2_540p15.mp4` (1180,67 s). Vi o vídeo inteiro em pranchas (a1–a8, w1–w2 em `avaliacao_v2/`), a prancha do Wilberforce, as emendas e os relatórios.

## Veredito: QUASE PRONTO. Falta uma rodada curta de acabamento, sem mexer em física, álgebra ou estrutura
Melhorou muito: bancadas grandes, P₂(t) no B3-1, palco do B3-4 vivo, pêndulos em 1,5×, Wilberforce legível (hélice, 0°, arco, barras junto do objeto, 0,00 px na retícula), cursor sem laço, texto ≥ 16 px, 0 trechos parados ≥ 4 s. Não passou: o Wilberforce tem **quadros com duas massas**, o B3-4 tem **fórmula por cima do palco**, a moldura do B2-2 **colide** com o bloco 2 e há cenas com metade da tela vazia. São correções de acabamento (lista abaixo) e vão no HANDOFF FINAL, junto com a voz, **depois do refino da narração**.

## Correções (ordem de peso)

**Wilberforce (B4-3)**
- **W1. Massa duplicada.** Em t ≈ 1032–1034 s o quadro mostra DUAS massas (uma em cima da outra, com o contorno rosa em dobro; ex.: 1033 s). No modo duplo (1058–1076 s) o cilindro aparece com duas elipses e os braços formam um "X" confuso. Investigar a camada 3D (dois quadros do render sobrepostos? cilindro transparente?). Cilindro **opaco** (preenchido na cor do bloco), um disco só, e um teste por script que detecte duas massas no mesmo quadro.
- **W2. Eixo tracejado cortando a legenda** dos modos (o traço vertical passa por "MODO 1: SOBE GIRANDO…"). Parar o eixo 0,4 u acima da legenda.
- **W3. Ponta âmbar em dobro:** a ponta do braço e a cabeça do arco são duas bolinhas âmbar coladas (1040 s). Deixar só a ponta do braço; o arco termina sem bolinha.
- **W4. Metade direita vazia** (só 3 linhas de texto). Preencher o canto direito-baixo com **E_sobe/desce(t) e E_gira(t)** correndo pelo cursor (as mesmas duas barras, vistas no tempo), 5 × 2,5 u, com cursor em 1×. É a troca de energia desenhada, igual à da bancada.
- **W5. Arrumação do arco âmbar:** no giro grande (1040 s) o arco envolve o disco e cruza a mola; usar a elipse do disco (raio 1,4 u), fina, atrás da mola.

**B3-4 (mola mais fraca, troca mais lenta)**
- **C1. Sobreposição real (800 s):** o ⟨P⟩ ≈ ¼κω̄A² sen Δωt e o "¼κω̄A²" ficam em cima do palco (sobre os números 1 e 2 dos blocos e o rótulo E₂). A origem do voo deve ser a linha ⟨P⟩ **da coluna** (que já existe de graça no B3-3), não uma cópia solta no palco; o voo parte dela e pousa na linha "½EΔω = ¼κω̄A²".
- **C2. Curva E₂(t) e tangente.** A curva aparece começando no **máximo** (E₂(0) deveria ser 0: E₂ = E sen²(Δωt/2)), e o trecho visível parece uma janela que desliza; a tangente é um traço minúsculo na ponta. Desenhar E₂(t) do 0 com o cursor (eixo de 13,3 s fixo), a tangente com 2,4 u de comprimento e o rótulo "dE₂/dt = potência" junto dela.

**B2-2 (e a mola do meio?)** 
- **C3.** A moldura azul em volta da mola do meio é fixa e o bloco 2 entra nela (520 e 545 s). A moldura tem de acompanhar a mola (de bloco a bloco) ou ficar só no rótulo κ; nunca cruzar um bloco.

**B2-1 (energia de cada bloco)**
- **C4.** O painel de energia (450–480 s) tem preenchimentos marrons escuros e serrilhados, com o E₁ e o E₂ quase da mesma cor. Trocar por duas curvas finas (E₁ em X1, E₂ em X2) com preenchimento de 25 % e a linha reta de E total tracejada; a ondinha de 5,6 % continua, mas fina.
- **C5. Palco nasce:** o eixo aparece antes da curva (emenda de PB2, PB3 e PS: eixos vazios no 1º quadro). O QA 15 passou porque só olha a ordem entre cenas; passar a medir quadro a quadro: nenhum eixo sem curva por mais de 0,3 s.

**B1-4 (da soma ao produto, 293–345 s)**
- **C6.** Metade de baixo vazia durante a conta. Ao lado da conta, mostrar **cos ω₁t, cos ω₂t** (violeta fino) e a **soma** (laranja grosso) nascendo por cursor com a envoltória 2 cos(Δωt/2) tracejada, ocupando o terço de baixo (7 × 2,5 u). É a figura que a conta explica.

**B1-2 (cada modo no seu ritmo, 175–225 s)**
- **C7.** Os dois ponteiros são minúsculos e a metade direita fica vazia até a conta chegar (≈ 215 s). Ponteiros de raio 1 u à direita das bancadas, girando desde o início; a conta entra embaixo/ao lado sem tapar.

**B1-3 (ponteiros)**
- **C8. Legibilidade.** Ponteiros ω₁ e ω₂ quase colineares com a soma, rótulos ω₁/ω₂ sob o arco e sob a seta A₁. Ponteiros em violeta (VEL) finos; soma A₁ (X1) e diferença A₂ (X2) grossas; legenda SOMA/DIFERENÇA com as cores trocadas para as duas distintas (hoje são dois laranjas quase iguais); rótulos fora do arco (0,3 u de folga). Círculo de 1,5 u → 2 u.

**H1 (abertura)**
- **C9.** O 1º quadro (5 s) mostra a mola do meio quase invisível (fantasma): a mola FORTE tem de aparecer inteira, em aço, desde 0 s, com o "MOLA DO MEIO FORTE" nascendo; a troca para a fraca é uma saída/entrada limpa. Hoje o passo "forte" não se lê.

**Pequenas**
- **C10. B1-5:** a faixa âmbar da passagem é um bloco opaco que come a curva; usar duas linhas verticais finas âmbar (e 10 % de preenchimento).
- **C11. B1-6:** o rótulo "1" do bloco encosta na chave "PASSAGEM"; subir a chave 0,2 u.
- **C12. B3-2:** setas de v₂ e F₂ na bancada minúsculas; 1 u cada, com a bancada em 0,6× e o rótulo fora da seta.
- **C13. B4-1:** o rótulo x₁ tem um traço solto ao lado (965 s); o terço de baixo da tela fica vazio: subir o suporte de y = 3 para y = 3,5 e ℓ = 4,5 u (bolas em y = −1).
- **C14. R1:** o cartão fica quase todo vazio enquanto a 1ª linha é escrita (110 s). Escrever as três linhas no ritmo da fala e mostrar as figurinhas (diapasões, curva) junto de cada linha.
- **C15. Caneta:** vários cisquinhos de glifo ficam parados antes da linha começar (o "~" do B1-1 aos 135 s; o "→" do B3-4 aos 830 s). Só iniciar a linha no instante do gatilho; nenhum glifo isolado por mais de 0,3 s.
- **C16. Gatilho B1-3:** atraso +1,33 s (informativo; ficará sob a voz real).
- **C17. QA 14 (aproveitamento):** reprovou com 48 sequências vazias, mas a maioria é o canto direito-baixo ao lado da coluna de conta (normal). Trocar o critério: só contar células do **lado esquerdo e do centro** (colunas x −8…4) vazias por > 3 s; hoje o único falso positivo grande é o B1-4 (C6), o B1-2 (C7) e o B4-3 (W4).

## O que está certo (não mexer)
Física e números; solução exata; contabilidade de energia; 81 degraus na ordem; caneta sem flash; cores por grandeza; retícula; emendas limpas (6/6); 113/113 gatilhos; Wilberforce a 0,00 px da retícula, giro 243,1° e 99,99 %; H1 com troca de mola e relógio casado com a fala; B1-3 com ponteiros lentos; B1-5 monótono; B3-1 com P₂(t); B3-3 com as faixas novas; B3-5 e B4-2 legíveis; texto ≥ 16 px; 0 trechos parados ≥ 4 s.

## Próximos passos
1. Kaio leva a **narração v2** (`fisica2_23t2_narracao_v2.md`) ao Gemini/GPT; trazendo o refino, eu confronto, fecho a narração e entrego o **HANDOFF FINAL** (estas 17 correções + voz + 1080p + entrega).
2. Nada disso muda a fala, exceto o B3-4 (C1: a origem do voo) e o W4 (novo gráfico no B4-3), que já têm gatilho correspondente.
