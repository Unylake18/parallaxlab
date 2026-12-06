# Proposta v1.1 · Física II 2.2-T2 · Oscilador forçado, transiente e ressonância
**yt_0079 · FÍSICA II · EP. 07** (provisórios, combinados com a thread do 2.2-T1, que fica com yt_0078 · EP. 06; confirmar com o Kaio) · Atlas F2-2.2-T2 · teoria · 15–20 min · 2026-12-01

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 03 e EP. 04 (`pautas/fisica2_21t3/`, `pautas/fisica2_21t4/`), com as lições dos previews deles já embutidas: palco no 1º gatilho de cada lote, texto ≥ 18 px a 1080p, estrutura em coordenada inteira da retícula, selo fixo em y = +3,05, coluna em x = +0,6 u, nada abaixo de y = −3,6 u. Fundo 43 "fio de luz" parado; desenho à esquerda e conta à direita; paleta da §2 do padrão. Aparato do módulo (padrão §3): **a mesma massa–mola com um amortecedor (pistão em óleo) e agora um motor**.

Base (conferida nos PDFs de `docs\livros` em 2026-12-01, ver §10):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 4:** §4.3 Oscilações forçadas. Ressonância (p. 77–81: (a) solução estacionária pela notação complexa, princípio de superposição para equações inomogêneas, transiente × estacionário; (b) interpretação física: baixas frequências "dominado pela força restauradora", altas "dominado pela inércia", ressonância com A → ∞ e o salto de fase 0 → −π, Fig. 4.6; (c) efeito das condições iniciais, Eq. 4.3.18 (batimento) e 4.3.20 (crescimento linear, Fig. 4.7), cálice de cristal e tropa de soldados); §4.4 Oscilações forçadas amortecidas (p. 81–85: (a) solução estacionária A²(ω), φ(ω), Eq. 4.4.6–4.4.8; (b) efeitos de ressonância (A_máx, pico, Fig. 4.8–4.10, transiente 4.4.17); Exemplos: circuito ressonante, sintonia, elétrons forçados pela luz, absorção e dispersão).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., §13.8 Oscilações forçadas e ressonância** (p. 66–68: força propulsora, balanço do primo, joaninha, Eq. 13.46 para A(ω_d), Fig. 13.28 com a família b = 0,2√(km) … 2,0√(km), limite A → F_máx/k, "ressonância e suas consequências": balanço, carro vibrando numa rotação, alto-falante barato, rádio, tropa na ponte, asa de avião, cão ofegante) e o problema 13.63.

Pacote:
- este arquivo: decisões, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação, pontos para o Kaio e cobertura dos livros;
- `verificacao/verifica_22t2.py` + `saida.txt`: sympy + scipy (EDO completa integrada numericamente), **36/36 OK**;
- `quadros_alvo_v1/` (gerador `qa22t2.py` + `base22.py`, 23 quadros, um por âncora, + `00_folha_contato_v1.jpg`; aparatos e taça em 2D chapado, no vídeo viram camada Three.js). São alvo de posição, tamanho e cor; o Manim desenha com a caneta e as fontes de sempre.

Fase: **proposta v1.1 (refino Gemini filtrado, 2026-12-02; mudanças na §11) + quadros-alvo v1.1 + handoff v1 do preview**. Sem voz. Depois: refino Gemini/GPT da narração, handoff v1 do preview silencioso, avaliação, correções, e só então o handoff final com voz.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia única | **"O motor impõe o ritmo; o oscilador só escolhe quanto responde e com quanto atraso."** A resposta é a soma de dois movimentos: o do ritmo próprio, que o atrito apaga (transiente), e o do ritmo do motor, que fica (estacionário). A ressonância é quando o ritmo do motor casa com o ritmo próprio: a mola e a inércia se anulam, a força empurra sempre a favor da velocidade e só o atrito segura a amplitude |
| Gancho de entrada | Paga a pergunta do CTA do EP. 06, `E SE ALGUÉM EMPURRAR?`, sem dizer "no vídeo anterior": ela aparece no topo por 2 s e vira a pergunta deste vídeo. Experimento que todo mundo pode fazer em casa, já na bancada do módulo: o motor sacode a ponta da mola com o mesmo curso (2 cm) em três ritmos. **Devagar:** o bloco copia a mão (2,2 cm, junto). **Rápido:** o bloco quase não sai do lugar (0,4 cm) e anda ao contrário da mão. **No ritmo próprio:** o bloco passa de 15 cm, sete vezes o curso da mão. Pergunta: `POR QUE SÓ UM RITMO FAZ O BLOCO ENLOUQUECER?` |
| Pressuposto e divisão com o T1 | O 2.2-T1 (três regimes) entrega o oscilador livre com atrito viscoso, a solução e^{−γt} cos(ω_d t + φ) e o regime subcrítico. Combinado com a thread do T1 (2026-12-01): mesma notação (γ = b/2m, ω_d = √(ω₀² − γ²)), o T1 não fala de força externa nem ressonância, e o CTA dele deixa `E SE ALGUÉM EMPURRAR?` com o pistão ganhando o motor. Aqui o oscilador livre aparece só na retomada (uma frase + o gráfico que morre, sem dizer "no vídeo anterior") e como "transiente" (B1-3, B4). Nenhum amortecedor de carro (é o exemplo do crítico no T1) |
| Divisão com o T3 (atlas: Q, largura e energia) | **Aqui:** força externa, equação inomogênea, x = transiente + estacionário, A(ω) e o atraso δ(ω), os três limites, ressonância sem atrito (cresce sem parar), com atrito (pico finito, altura ∝ 1/b, pico um pouco abaixo de ω₀ e sumindo com atrito grande), por que a força empurra a favor na ressonância, transiente (memória apagada, crescimento que satura, batimento que morre). **Fica para o T3:** fator de qualidade Q, largura do pico Δω = b/m, potência absorvida ⟨P⟩ e balanço de energia (Moysés §4.4(b) final e §4.5). O pico mais alto e mais fino com menos atrito é **mostrado** aqui (família do Sears), sem nomear Q nem medir a largura, e vira o gancho do CTA |
| Ponte ensino médio → superior | **Passo 1 (R1):** cartão `COMO VOCÊ VIU NO ENSINO MÉDIO` com `RESSONÂNCIA: FREQUÊNCIA DA FORÇA = FREQUÊNCIA NATURAL`, `A AMPLITUDE FICA MÁXIMA`, `TAÇA QUE QUEBRA, BALANÇO, PONTE`. **Passo 2:** ✓ na linha 2 no B3-2 (o pico existe e é finito) e ✓ na linha 1 no B3-5 com a ressalva "QUASE" (o pico fica um pouco abaixo; na velocidade é exato); linha 3 ganha ✓ no B5. **Passo 3:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05) no B3-3 (o atraso de fase), B3-4 (por que a força empurra a favor), B4-1 (o transiente) e B4-3 (o crescimento que satura) |
| Retomada | Uma frase, sem citar vídeo: "um oscilador com atrito, largado sozinho, vai morrendo: a amplitude cai como uma exponencial", com o gráfico e^{−γt} cos(ω_d t) se apagando por 4 s |
| Aparato (padrão §3) | Bancada da Física II: **suporte móvel** à esquerda (a "mão"), puxado por um **motor** com manivela (disco violeta com pino, biela aço); **mola** do suporte ao **bloco**; à direita do bloco, uma **haste** até o **pistão no cilindro de óleo** (amortecedor), preso ao chão. O motor desloca o suporte X_s(t) = D cos ωt; a mola então puxa o bloco com k(X_s − x) e o amortecedor, preso ao chão, freia com −b ẋ. Resultado: m ẍ + b ẋ + k x = k D cos ωt, ou seja, **F₀ = kD**: a força do motor chega ao bloco através da mola. Leitura de bônus: no limite lento a amplitude é F₀/k = D, "o bloco copia a mão" |
| Notação e cores (padrão §2) | x, A, D, x_h, x_p laranja `#D2823A` (x_h em laranja-claro `#F2A65E` tracejado, x_p em laranja-escuro `#B8692E`, soma laranja cheio, como a superposição do padrão); **ω (do motor), ω₀ (natural), ω_d (amortecida), T, f** violeta `#9C8CFF` (ω₀ e ω_d com índice para nunca colidir com ω); F, F₀, F(t) azul `#5AA2FF`; k azul-gelo `#9CC7FF`; m rosa `#FF7EB6`; **b e γ = b/2m** vermelho HEAT `#FF5A36`; **atraso δ e fase** âmbar `#FFC24D`; v violeta; potência (só no B3-4, em palavras) ciano; números e operadores brancos. **γ = b/2m** (HEAT, a mesma do T1 e do padrão) e **ω_d = √(ω₀² − γ²)** (violeta) só no transiente; A(ω) e δ(ω) escritos com b, m, k (forma do Sears), que é a forma que o triângulo dos ponteiros dá direto. O Moysés usa γ = b/m: na tela nunca aparece a convenção dele |
| Fase como atraso | x_p = A cos(ωt − δ) com **δ entre 0 e π, "o atraso"** (o Moysés escreve φ = −δ). Na tela e na fala é sempre "o atraso do bloco em relação ao motor", em ângulo e em fração de volta (¼ de volta na ressonância, ½ volta no rápido) |
| Hipóteses | atrito viscoso (força −b v); mola ideal e pequenas oscilações (lei de Hooke vale; a fala avisa que amplitudes enormes quebram o modelo, Moysés §4.3(b)); força senoidal pura; motor forte o suficiente para impor o movimento do suporte (não é freado pelo bloco); amortecedor preso ao chão |
| Números do aparato | m = 0,50 kg; k = 20 N/m ⇒ ω₀ = √40 = 6,32 rad/s, **T₀ = 0,99 s ≈ 1 s**; D = 2,0 cm ⇒ F₀ = 0,40 N; b = 0,40 kg/s ⇒ γ = b/2m = 0,40 s⁻¹ (transiente cai a 37 % em 2,5 s, a 2 % em 10 s). Lento ω = 2 rad/s: A = 2,22 cm, δ = 2,5°. Ressonância ω = ω₀: A = 15,8 cm, δ = 90°. Rápido ω = 15 rad/s: A = 0,43 cm, δ = 176° |
| Conta inteira | Na tela: derivadas do x_p escritas (ẋ, ẍ), substituição, coeficientes, a tentativa sem atrito com a fração montada passo a passo, os três limites tomados termo a termo, o limite ω → ω₀ com a derivada escrita, os quatro ponteiros com Pitágoras e a tangente, a derivada do denominador igualada a zero no pico, os números substituídos antes de cada resultado |
| 3D | **Uma cena Three.js: a taça de cristal** (estava na reserva do padrão §5 para este vídeo). B5-2: taça de revolução, borda deformando no modo de ressonância (elipse que gira 90° a cada meio período, amplitude exagerada e anunciada como exagerada), câmera de cima e depois inclinada; uma linha fina da borda vira, em Manim, o gráfico A(ω) com o pico. Recomendação: aprovar (é o que só o 3D mostra: a taça não "treme", ela vira elipse e a elipse gira). Sem ela, o B5-2 vira um corte 2D da borda (círculo ↔ elipse), −10 s. Todos os aparatos 2D (bancada, motor, amortecedor, balanço, máquina de lavar) são camada Three.js ortográfica por quadro, como no EP. 03–04; setas, rótulos, gráficos, ponteiros e contas são Manim |
| `solido_3d:` | `nenhum do arsenal Blender; taça de cristal é geometria nova em Three.js (perfil de revolução + deformação da borda r(φ, t) = R[1 + ε cos 2φ cos ωt])` |
| Gancho do próximo (CTA) | As curvas A(ω) para três atritos (a família do B3-2) piscam: a de menos atrito é mais alta **e mais fina**. Pergunta `POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?` e cartão `PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA` (título do atlas do 2.2-T3). Resposta não dita |

## 2. Questão e solução verificada

**Questão.** Um bloco de massa m, preso a uma mola de constante k e a um amortecedor de constante b, é sacudido por uma força senoidal F₀ cos ωt. Qual é o movimento, desde o instante em que o motor liga? Quanto o bloco oscila e com que atraso, para cada ritmo do motor? Por que um ritmo específico dá uma resposta enorme, e o que limita o tamanho dela?

**Solução.**

1. **Equação.** Segunda lei no bloco: `m ẍ = −k x − b ẋ + F₀ cos ωt` ⇒ **`m ẍ + b ẋ + k x = F₀ cos ωt`** (Moysés (4.4.1); Sears Eq. 13.46 no texto). Na bancada: o suporte anda D cos ωt, a mola faz k(D cos ωt − x), o amortecedor preso ao chão faz −b ẋ ⇒ F₀ = kD. ✔ Unidades: kD em N/m · m = N ✔.
2. **Superposição para equação inomogênea.** O lado esquerdo é linear: L[x₁ + x₂] = L[x₁] + L[x₂]. Se L[x_p] = F₀ cos ωt e L[x_h] = 0, então L[x_h + x_p] = F₀ cos ωt. Como x_h já tem as duas constantes livres, **toda solução é x = x_h + x_p** (Moysés p. 78). ✔ (sympy, item 2)
3. **Transiente × estacionário.** x_h é o oscilador livre amortecido (do T1): `x_h = B e^{−γt} cos(ω_d t + φ₀)`, ω_d = √(ω₀² − γ²), γ = b/2m, no caso subcrítico. Morre em alguns 1/γ = 2m/b. x_p não morre: o motor repõe energia sem parar. Para t ≫ 1/γ sobra só x_p, a **solução estacionária** (Moysés p. 78). ✔
4. **Sem atrito (b = 0), tentativa x_p = C cos ωt.** ẍ_p = −ω²C cos ωt. Substituindo: `(k − mω²) C cos ωt = F₀ cos ωt` ⇒ **`C = F₀/(k − mω²) = (F₀/m)/(ω₀² − ω²)`** (Moysés (4.3.8)–(4.3.10)). ✔
5. **Três limites (Moysés §4.3(b)).** ω ≪ ω₀: C → F₀/k (mola manda, bloco junto com a força; na bancada, C → D: copia a mão). ω ≫ ω₀: C ≈ −F₀/(mω²) (inércia manda, sinal trocado: oposição, e cai com 1/ω², sem depender da mola). ω → ω₀: C → ∞, e o sinal salta de + para − (fase 0 → π). ✔ (sympy, itens 4, 4b)
6. **Ressonância sem atrito, partindo do repouso.** Do repouso, `x = (F₀/m) (cos ωt − cos ω₀t)/(ω₀² − ω²)` (Moysés (4.3.18), mesma expressão) ✔. Limite ω → ω₀: o quociente vira a derivada de cos ωt em relação a ω, dividida pela derivada de ω₀² − ω²: `[−t sen ωt]/[−2ω] → t sen ω₀t / (2ω₀)` ⇒ **`x = (F₀/2mω₀) t sen ω₀t`** (Moysés (4.3.20)) ✔: a amplitude cresce **linearmente**, 6,3 cm a cada segundo na bancada, sem limite dentro do modelo. ✔ Fora da ressonância, a mesma expressão é a soma de dois cossenos de frequências próximas: **batimento** (ω = 5 rad/s: período do batimento 2π/(ω₀ − ω) = 4,74 s, picos de 10,7 cm). ✔
7. **Com atrito: x_p = A cos(ωt − δ).** Derivando: `ẋ_p = ωA cos(ωt − δ + π/2)`, `ẍ_p = ω²A cos(ωt − δ + π)` ✔ (sympy, item 8). Cada termo da equação é um ponteiro girando com ω (a linguagem do EP. 02): k x_p tem tamanho kA na direção do ponteiro de x; b ẋ_p tem tamanho bωA, adiantado 90°; m ẍ_p tem tamanho mω²A, adiantado 180° (oposto). A soma tem que ser o ponteiro da força, de tamanho F₀, adiantado δ em relação ao de x. Juntando os colineares: (k − mω²)A na direção de x e bωA perpendicular ⇒ Pitágoras e tangente:
   **`F₀² = (k − mω²)² A² + (bω)² A²` ⇒ `A = F₀ / √((k − mω²)² + (bω)²)`** (Sears 13.46; Moysés (4.4.6) com γ = b/m) ✔
   **`tg δ = bω / (k − mω²)`**, δ ∈ [0, π] (Moysés (4.4.7) com φ = −δ) ✔. Conferido substituindo em cos/sen: os dois coeficientes zeram (sympy 7, 7b).
8. **Leituras de A(ω).** ω = 0: A = F₀/k ✔. ω → ∞: A ≈ F₀/(mω²) → 0 ✔. b → 0: volta ao |C| do item 4 ✔. **ω = ω₀: k − mω₀² = 0, a mola e a inércia se anulam; sobra `F₀ = b ω₀ A` ⇒ `A(ω₀) = F₀/(b ω₀)`**: a altura do pico é **inversamente proporcional ao atrito** ✔. E **δ(ω₀) = 90° para qualquer b** ✔ (tg δ → ∞).
9. **Por que a ressonância "empurra a favor".** Com δ = 90°, x = A sen ω₀t e v = ω₀A cos ω₀t: **a força F₀ cos ω₀t está em fase com a velocidade**, empurra sempre no sentido do movimento. A potência média do motor é `⟨F v⟩ = ½ F₀ ω A sen δ ≥ 0` (sympy 14), máxima quando a força acompanha a velocidade. Na fala, só "o motor só dá energia, nunca tira" (a conta da potência é do T3). ✔ Lento (δ ≈ 0): força em fase com x, metade do ciclo a favor, metade contra. Rápido (δ ≈ π): força oposta a x, também meio a meio.
10. **Onde fica o pico exato.** Mínimo do denominador D(ω) = (k − mω²)² + b²ω²: `dD/dω = 2(k − mω²)(−2mω) + 2b²ω = 0` ⇒ `k − mω² = b²/2m` ⇒ **`ω_pico = √(k/m − b²/2m²)`**, um pouco abaixo de ω₀ ✔ (sympy 10, 10b). Some quando b² ≥ 2km (então A só diminui desde ω = 0) ✔. A **amplitude da velocidade** ωA tem o máximo **exatamente** em ω₀ (sympy 10d). Bancada: ω_pico = 6,299 rad/s (0,4 % abaixo de 6,325), A_máx = 15,84 cm contra 15,81 cm em ω₀: invisível na tela. Família do Sears (Fig. 13.28): b = 0,2√(km) ⇒ pico 5,0 F₀/k em 0,99 ω₀; 0,4√(km) ⇒ 2,6 F₀/k em 0,96 ω₀; 0,7√(km) ⇒ 1,5 em 0,87; 1,0√(km) ⇒ 1,15 em 0,71; 2,0√(km) ⇒ sem pico ✔. (Moysés deixa essa conta como problema P.10; aqui ela entra porque é "amplitude e fase" do atlas e responde ao "quase" da ponte.)
11. **Solução completa e o transiente (Moysés (4.4.17), Fig. 4.10).** `x(t) = B e^{−γt} cos(ω_d t + φ₀) + A cos(ωt − δ)`; B e φ₀ vêm das condições iniciais, A e δ só do motor e do oscilador. Três condições iniciais diferentes com ω = 4 rad/s: depois de 20 s, as três coincidem com o estacionário a menos de 0,04 mm ✔ (scipy). **O motor apaga a memória das condições iniciais.**
12. **Ressonância partindo do repouso, com atrito.** Integração numérica em ω = ω₀: os picos crescem 4,1 → 7,9 → 10,5 → 12,2 → 13,4 → 14,2 cm… e o envelope é **(F₀/bω₀)(1 − e^{−γt})** com erro < 0,1 cm ✔. Começo: inclinação F₀/(2mω₀) = 6,3 cm/s, **igual à do caso sem atrito** (item 6) ✔. Depois satura em 15,8 cm. É o mesmo atrito que mata o transiente que limita o pico.
13. **Batimento do transiente.** Do repouso em ω = 5 rad/s: no começo, batimento (o ritmo próprio e o do motor se somando e se desfazendo); com atrito, o batimento morre e depois de 25 s sobra só o estacionário de 5,15 cm ✔ (scipy).
14. **Aplicações (ordens de grandeza, sem número inventado).** Balanço: empurrar no ritmo do balanço e no instante em que ele passa a favor (força com a velocidade). Máquina de lavar: a suspensão do tambor tem frequência natural de alguns hertz; a centrifugação vai a ~1.200 rpm = 20 Hz (ω ≫ ω₀, a inércia manda e a máquina fica calma); na subida ela atravessa a ressonância e chacoalha por alguns segundos (transiente + passagem pelo pico). Taça: frequência natural de algumas centenas de hertz; quebra exige som muito forte e afinado no tom por vários segundos, e a quebra em si é não linear (o modelo de Hooke deixou de valer, Moysés p. 80). Carro vibrando numa rotação, alto-falante que zumbe numa nota, rádio que sintoniza uma estação, tropa que quebra o passo na ponte (Sears §13.8; Moysés p. 80, 85). Sem a ponte de Tacoma (padrão §5: não é ressonância forçada simples).
15. **Síntese.** `x = x_h + x_p`; `A = F₀/√((k − mω²)² + (bω)²)`, `tg δ = bω/(k − mω²)`; lento: segue (δ ≈ 0), rápido: oposto e pequeno (δ ≈ π), ressonância: δ = 90°, A = F₀/(bω₀); o transiente esquece as condições iniciais em alguns 1/γ. ✔

## 3. O fio do vídeo (23 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho: três ritmos do motor; copia, quase parado e ao contrário, enlouquece | 173 | 0:58 |
| A1 | bem-vindos, EP. 07, título, `NESTE VÍDEO`, retomada (o livre morre) | 90 | 0:30 |
| R1 | ponte: ressonância como você viu no ensino médio | 101 | 0:34 |
| B1-1 | a bancada com motor: F₀ = kD e a equação | 176 | 0:59 |
| B1-2 | equação com segundo membro: x = x_h + x_p | 144 | 0:48 |
| B1-3 | dois ritmos: o próprio morre, o do motor fica | 131 | 0:44 |
| B2-1 | sem atrito: a tentativa C cos ωt | 155 | 0:52 |
| B2-2 | devagar segue, rápido se opõe, no ritmo explode | 169 | 0:56 |
| B2-3 | ressonância sem atrito: cresce em linha reta; batimento | 187 | 1:02 |
| B3-1 | com atrito: quatro ponteiros e Pitágoras | 196 | 1:05 |
| B3-2 | a curva A(ω): pico finito, altura ∝ 1/atrito (✓) | 130 | 0:43 |
| B3-3 | o atraso δ(ω): de 0 a meia volta, ¼ de volta no pico | 155 | 0:52 |
| B3-4 | por que a ressonância empurra a favor: o balanço | 129 | 0:43 |
| B3-5 | onde fica o pico exato (✓ "quase") | 165 | 0:55 |
| B4-1 | a solução completa: transiente + estacionário | 121 | 0:40 |
| B4-2 | o motor apaga a memória | 109 | 0:36 |
| B4-3 | no ritmo, partindo do repouso: cresce e satura | 112 | 0:37 |
| B4-4 | fora do ritmo: o batimento que morre | 103 | 0:34 |
| B5-1 | máquina de lavar: passar pela ressonância | 124 | 0:41 |
| B5-2 | a taça de cristal (Three.js) | 138 | 0:46 |
| B5-3 | carro, alto-falante, rádio, ponte (✓ linha 3) | 101 | 0:34 |
| S1 | síntese | 107 | 0:36 |
| S2 | CTA + gancho do T3 | 88 | 0:29 |
| **Total** | | **3.104** | **≈ 17:15** |

(Contagem por `fonte/conta_fala.py` sobre a fala do §5, sem as tags; 3 palavras/s. 112 gatilhos na fala (coluna + palco), todos os intervalos entre gatilhos em 5–40 palavras; nenhuma letra solta na fala.)

## 4. Definição ↔ figura

| # | Definição ou resultado | Figura própria | Âncora |
|---|---|---|---|
| D1 | força externa periódica, F₀ = kD | bancada: motor com manivela → suporte móvel → mola → bloco → haste → amortecedor preso ao chão; seta D laranja no suporte; seta F(t) azul no bloco pulsando | B1-1 |
| D2 | equação inomogênea; x = x_h + x_p | três painéis x(t) empilhados: x_h (laranja-claro tracejado, morrendo), x_p (laranja-escuro, constante), soma (laranja cheio); sinal "+" e "=" entre eles | B1-2, B4-1 |
| D3 | solução estacionária sem atrito, C(ω) | gráfico de C(ω)/D sobre a retícula (positivo até ω₀, assíntota vertical tracejada, negativo depois) com os três ritmos marcados | B2-1, B2-2 |
| D4 | ressonância sem atrito, x ∝ t sen ω₀t | x(t) com o envelope ±(F₀/2mω₀) t em reta tracejada branca | B2-3 |
| D5 | ponteiros da equação | quatro ponteiros saindo da mesma origem: kA (azul-gelo, na direção do ponteiro de x), bωA (vermelho, +90°), mω²A (rosa, +180°), F₀ (azul, +δ); depois o retângulo (k − mω²)A × bωA com a hipotenusa F₀ | B3-1 |
| D6 | A(ω) com atrito e a família de curvas | painel A/D × ω/ω₀ com 3–5 curvas (b = 0,2; 0,4; 0,7; 1,0; 2,0 √(km)) | B3-2 |
| D7 | atraso δ(ω) | painel δ × ω/ω₀ (0, π/2, π) com as mesmas cores das curvas; linha vertical em ω₀ onde todas passam por π/2 | B3-3 |
| D8 | força em fase com a velocidade | bloco em ressonância com as setas v (violeta) e F (azul) sempre no mesmo sentido; lado a lado com o balanço e a mão empurrando | B3-4 |
| D9 | pico exato e velocidade | zoom no topo do pico: ω_pico um pouco à esquerda de ω₀ (exagerado com b grande) e a curva ωA com o máximo exatamente em ω₀ | B3-5 |
| D10 | transiente × estacionário com condições iniciais diferentes | três curvas x(t) partindo de lugares diferentes que se fundem numa só | B4-2 |
| D11 | crescimento que satura | x(t) em ressonância partindo do repouso, envelope (F₀/bω₀)(1 − e^{−γt}) tracejado, reta inicial F₀t/2mω₀ tangente | B4-3 |
| D12 | batimento do transiente | x(t) com batimento no começo e onda regular depois | B4-4 |
| D13 | modo da taça | Three.js: taça de revolução com a borda virando elipse e girando 90° a cada meio período | B5-2 |

## 5. Storyboard âncora por âncora

Formato do EP. 01–04: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado. Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Fala: ω **"ômega"**, ω₀ "ômega zero", δ "o atraso" (o nome grego não é dito), φ "phi"; sempre o nome da grandeza ("a frequência do motor", "a frequência natural", "a constante da mola", "a constante de amortecimento", "a força máxima do motor", "a amplitude", "o atraso"); nunca a letra solta.

**Coluna padrão:** alinhada à esquerda em x = +0,6 u, até x ≤ +7,6 u; linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u). Com selo: selo em y = +3,05 e linhas a partir de 2,25. Mais de 8 linhas: a coluna sobe e as de cima somem (ficam as últimas 3).
**Bancada padrão (à esquerda, em coordenada inteira):** piso em y = 0; placa do suporte móvel com face direita em x = −7,4 (curso D = 0,17 u); motor (disco violeta r = 0,4 u) em (−7,5, piso − 0,85) com biela até o suporte; mola da placa até o bloco (2,0 u no equilíbrio); **bloco 0,8 u × 0,8 u com equilíbrio em x = −5** (linha tracejada branca); haste de −4,6 até o pistão em −1,5; amortecedor (cilindro aço com óleo HEAT translúcido 20 %) **longo, de −3 a 0**, preso ao chão. **Escala física: 1 u = 12 cm** em toda cena com a bancada, deslocamentos em escala real: pico de 15,8 cm = 1,32 u, curso da mão 0,17 u, devagar 0,18 u, rápido 0,04 u. Conferido (verificação item 42): no pico a mola fica com 0,51 u, o bloco passa a 0,28 u do cilindro e o pistão fica 0,18 u dentro das pontas; tudo em x ≤ 0, livre da coluna em x = 0,6. Piso em y inteiro (0 ou 1, conforme a âncora; ver alvos v1.1). (A v1 tinha 1 u = 4 cm: o pico de 3,95 u atravessava o suporte e o cilindro.)
**Painel x(t) padrão:** embaixo da bancada, origem (−7, −2,0), t de 0 a 6 u (1 u = 1 s, ou outra escala indicada), x de −1 a +1 u, sem grade própria (a retícula do fundo é a grade).

---

### H1 · por que só um ritmo faz o bloco enlouquecer?
**Tela:** abre com `E SE ALGUÉM EMPURRAR?` no topo (branco, y = 3,05) por 2 s, sobre a bancada, que ganha o motor (a pergunta que o EP. 06 deixou, sem citar o vídeo); a linha se transforma (`TransformMatchingStrings`) em `POR QUE SÓ UM RITMO FAZ O BLOCO ENLOUQUECER?` no H.3. Bancada padrão (escala 1 u = 12 cm, posições da §5), com o amortecedor presente e discreto (opacidade 30 %, sem rótulo; acende em 100 % no B1-1), porque o atrito b = 0,40 kg/s está na conta. Embaixo, painel duplo (origem (−6, −2,2), 1 u = 0,5 s): traço da mão (D cos ωt, azul fino) e traço do bloco (laranja), sempre juntos no mesmo painel. Três tempos, cada um com o mostrador do motor (violeta, canto direito, x = 5, y = 1,5: `DEVAGAR`, `RÁPIDO`, `NO RITMO`, na ordem da fala) e a régua de amplitude (laranja, em cima do bloco).
(1) **Devagar** (ω = 2 rad/s): bloco e mão juntos, 2,2 cm, os dois traços quase coincidem. (2) **Rápido** (ω = 15 rad/s): a mão vibra, o bloco quase parado (0,4 cm), traço laranja oposto ao azul. (3) **No ritmo** (ω = ω₀): a mão com o mesmo curso, o bloco cresce até passar de 15 cm (sai do quadro da régua; a régua estica). Animação pela EDO completa (b = 0,40 kg/s), partindo do repouso em cada tempo (o tempo 3 começa do repouso e cresce, B4-3).
**Gatilhos de palco:** H.p1 ("o traço da mão") abre o painel e o traço azul; H.p2 ("E agora o ritmo certo") o mostrador vira `NO RITMO` e o bloco começa a crescer.
**Coluna (centrada, x = 3,5, uma linha por vez em y = −0,8):**
- H.1 `DEVAGAR: O BLOCO COPIA A MÃO` [ensina]
- H.2 `RÁPIDO: QUASE PARADO, AO CONTRÁRIO` [ensina]
- H.3 `NO RITMO: SETE VEZES O CURSO DA MÃO` [ensina]

**Fala:**
[curious] E se alguém empurrar? Pega um bloco preso numa mola e segura a outra ponta da mola com a mão. Agora vai sacudindo a mão pra lá e pra cá, sempre com o mesmo tamanho de movimento, só mudando o ritmo. **Olha o traço da mão** em azul e o do bloco em laranja.
[thoughtful] **Bem devagar, o bloco simplesmente copia a mão:** vai junto, do mesmo tamanho, como se a mola fosse uma barra rígida.
[thoughtful] **Agora bem rápido. O bloco quase nem sai do lugar, e o pouco que ele mexe é ao contrário da mão:** a mão vai para a direita, o bloco vai para a esquerda.
[excited] **E agora o ritmo certo, mais ou menos uma ida e volta por segundo.** A mão continua mexendo os mesmos dois centímetros... [short pause] **E o bloco vai crescendo, crescendo, até passar de quinze centímetros, mais de sete vezes o movimento da mão.**
[curious] A mão é a mesma, a mola é a mesma, o bloco é o mesmo. Por que só um ritmo faz o bloco enlouquecer?

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 07` (pequeno, turquesa) sobre `OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA` e `NESTE VÍDEO: QUEM MANDA NO RITMO É O MOTOR`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: a bancada pequena com o amortecedor, sem motor, solta de 1 u; embaixo (painel origem (−3, −2), 1 u = 1 s) o traço e^{−γt} cos(ω_d t) morrendo, com o envelope tracejado vermelho HEAT, por 4 s.
**Coluna:**
- A.1 título + `NESTE VÍDEO: QUEM MANDA NO RITMO É O MOTOR`
- A.2 painel do oscilador livre que morre + `SOZINHO, COM ATRITO: MORRE` (y = −3,0, centrado)

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje a gente descobre quem manda no ritmo quando alguém sacode o oscilador.**
[thoughtful] Até aqui, o oscilador vivia sozinho. Com atrito, largado de um lado, ele vai morrendo: **a amplitude cai como uma exponencial, e cada vez balança menos.** Pensa num balanço de parquinho: sozinho, ele vai parando. Com alguém empurrando, ele não para nunca. Hoje entra um motor que não deixa o oscilador morrer. E aí o oscilador vai ter que escolher entre o ritmo dele e o ritmo do motor. Quem ganha essa briga?

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO) com título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado (x de −3,5 a 3,5, y de −1,5 a 2,5); três linhas, uma por gatilho, com desenhinhos 2D à esquerda (duas ondinhas iguais, uma seta para cima, uma taça). No 4º gatilho entra o selo `ENSINO SUPERIOR` (borda turquesa) com `QUANTO CRESCE? COM QUE ATRASO? E ATÉ CRESCER?`; o cartão encolhe para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1.
**Coluna (dentro do cartão):**
- R.1 `RESSONÂNCIA: FREQUÊNCIA DA FORÇA = FREQUÊNCIA NATURAL` (duas sublinhas) [ensina]
- R.2 `A AMPLITUDE FICA MÁXIMA` [ensina]
- R.3 `TAÇA QUE QUEBRA, BALANÇO, PONTE` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `QUANTO CRESCE? COM QUE ATRASO? E ATÉ CRESCER?` [ensina]

**Fala:**
[thoughtful] No ensino médio a ressonância aparece numa frase: **quando a frequência da força bate com a frequência natural do sistema,** **a amplitude fica máxima.**
[thoughtful] E vem com os exemplos famosos: **a cantora que quebra a taça com a voz, o balanço que vai cada vez mais alto, a tropa que precisa quebrar o passo para atravessar a ponte.**
[curious] Tudo isso faz sentido. Mas fica um monte de pergunta no ar. **Máxima quanto? Vai para o infinito? O bloco acompanha a força junto ou atrasado? E nos primeiros segundos, enquanto ainda está crescendo, o que acontece?** É aqui que a faculdade começa.

---

### B1-1 · a bancada com motor: a equação
**Tela:** bancada padrão completa (motor, suporte móvel, mola, bloco em −4, haste, amortecedor preso ao chão). O motor gira; o suporte vai e vem com a seta D (laranja, curso ±0,5 u, rótulo `D cos ωt` em cima do suporte, y = 1,6). No bloco, **duas** setas de força em cima dele (y = 1,4, empilhadas): mola k(D cos ωt − x) azul-gelo e amortecedor −b ẋ vermelho HEAT (saindo da haste); sem seta de resultante. Amortecedor em 100 %. Rótulos em MathTex.
**Coluna:**
- B1-1.1 `MOLA: k (D cos ωt − x)` (2,5) [ensina] (D cos ωt voa do rótulo do suporte)
- B1-1.2 `AMORTECEDOR: −b ẋ` (1,75) [ensina]
- B1-1.3 `m ẍ = k D cos ωt − k x − b ẋ` (1,0) [mecânica]
- B1-1.4 `m ẍ + b ẋ + k x = F₀ cos ωt` (0,25) [mecânica] (glyph map: −kx e −bẋ atravessam a igualdade)
- B1-1.5 `F₀ = k D` (−0,5) [ensina] (chave azul embaixo de `k D`)

**Gatilho de palco:** B1-1.p1 ("o motor gira") liga o motor.

**Fala:**
[thoughtful] Vamos montar isso na nossa bancada. O bloco com a mola e o amortecedor de sempre, o pistão no óleo, preso no chão. Só que agora **o motor gira**, numa frequência que a gente vai chamar de ômega, e empurra a ponta da mola pra lá e pra cá, num cosseno, sempre com o mesmo curso, como a mão de antes.
[thoughtful] **A mola agora puxa o bloco com a constante da mola vezes a diferença entre onde está a ponta e onde está o bloco.** **E o amortecedor freia com a constante de amortecimento vezes a velocidade**, sempre contra o movimento.
[thoughtful] **Segunda lei de Newton:** massa vezes aceleração é a soma dessas forças. **Passando tudo que tem o deslocamento para o lado esquerdo**, aparece a equação do oscilador amortecido, igualzinha, só que agora com um termo do lado direito.
[curious] E repara quem é a força máxima do motor: **a constante da mola vezes o curso da mão.** A força chega no bloco pela própria mola. Microfone, tímpano, balanço, elétron sacudido pela luz: todos são essa equação.

---

### B1-2 · equação com segundo membro: x = x_h + x_p
**Tela:** a equação do B1-1.4 sobe para y = 3,0 (centro do lado direito). À esquerda (bancada encolhida para cima, escala 0,6), entram dois painéis pequenos: em cima `x_h` (laranja-claro tracejado) e embaixo `x_p` (laranja-escuro), cada um com a sua equação ao lado.
**Coluna:**
- B1-2.1 `L[x] = m ẍ + b ẋ + k x` (2,25) [ensina]
- B1-2.2 `L[x_h] = 0` (1,5) [ensina]
- B1-2.3 `L[x_p] = F₀ cos ωt` (0,75) [ensina]
- B1-2.4 `L[x_h + x_p] = 0 + F₀ cos ωt` (0,0) [mecânica]
- B1-2.5 `x = x_h + x_p` (−0,75, em moldura turquesa) [ensina]

**Gatilho de palco:** B1-2.p1 ("É como uma receita") os dois painéis pequenos se somam num terceiro (x_h + x_p) embaixo.

**Fala:**
[thoughtful] Essa equação tem uma coisa nova: um segundo membro que não depende do deslocamento. **Olha só para tudo o que está do lado esquerdo.** É a mesma conta de sempre: massa vezes aceleração, mais atrito vezes velocidade, mais mola vezes deslocamento.
[thoughtful] **O oscilador livre, que vocês já conhecem, é a solução que zera esse lado.** **E suponha que alguém ache uma solução qualquer, uma só, que dê exatamente a força do motor.**
[thoughtful] Como derivar e multiplicar por constante são operações lineares, **a soma das duas dá zero mais a força do motor: também é solução.** **É como uma receita em que dá para somar ingredientes:** o que zera mais o que dá a força continua dando a força. Como a solução livre já tem as duas constantes para acertar o começo, não falta nada: [thoughtful, emphatic] **toda solução é a solução livre mais uma solução particular.**

---

### B1-3 · dois ritmos: o próprio morre, o do motor fica
**Tela:** os dois painéis do B1-2 crescem (origem (−7, 1,0) e (−7, −1,5), 1 u = 1 s, de 0 a 6): x_h com o envelope e^{−γt} vermelho tracejado indo a zero; x_p com amplitude constante. Rótulos `RITMO PRÓPRIO: ω_d` (violeta) no painel de cima, `RITMO DO MOTOR: ω` no de baixo.
**Coluna:**
- B1-3.1 `x_h = B e^{−γt} cos(ω_d t + φ₀)` (2,25) [mecânica] (fórmula voa do painel)
- B1-3.2 `TRANSIENTE: MORRE` (1,5) [ensina]
- B1-3.3 `x_p: ESTACIONÁRIO, FICA` (0,75) [ensina]

**Fala:**
[thoughtful] As duas partes têm personalidades bem diferentes. **A solução livre é a de sempre: o oscilador no ritmo próprio dele, com uma exponencial que vai matando tudo.** **Depois de alguns segundos ela some.** Por isso tem nome: transiente, a parte que passa.
[thoughtful, emphatic] **A solução particular não morre nunca, porque o motor está o tempo todo repondo a energia que o atrito come.** Ela se chama estacionária. Pensa numa corda de violão: você belisca, ela soa na nota dela e vai apagando. Mas se uma caixa de som do lado fica tocando outra nota, a corda passa a vibrar fraquinho na nota da caixa, enquanto a caixa tocar. Então, depois que o transiente vai embora, quem sobra é só a resposta ao motor. E é ela que a gente vai procurar agora.

---

### B2-1 · sem atrito: a tentativa C cos ωt
**Tela:** bancada sem o amortecedor (apagado; legenda pequena `SEM ATRITO, POR ENQUANTO`, GEO, y = −0,6, x = −4). Lado direito, a conta.
**Coluna:**
- B2-1.1 `b = 0: m ẍ + k x = F₀ cos ωt` (2,5) [ensina]
- B2-1.2 `x_p = C cos ωt` (1,75) [ensina]
- B2-1.3 `ẍ_p = −ω² C cos ωt` (1,0) [mecânica]
- B2-1.4 `(k − m ω²) C cos ωt = F₀ cos ωt` (0,25) [mecânica]
- B2-1.5 `C = F₀ / (k − m ω²)` (−0,5) [mecânica]
- B2-1.6 `C = (F₀/m) / (ω₀² − ω²)` (−1,25) [mecânica] (com `k/m = ω₀²` em chave GEO ao lado)

**Fala:**
[thoughtful] Para enxergar a ideia, **primeiro tira o atrito.** Depois ele volta.
[curious] Se o motor mexe num ritmo, o mais natural é o bloco mexer no mesmo ritmo. **Então chuta um cosseno com a frequência do motor e uma amplitude que a gente ainda não sabe.**
[thoughtful] **Deriva duas vezes: o cosseno volta com menos ômega ao quadrado na frente.** **Substitui na equação e junta o que multiplica o cosseno.** Dos dois lados tem o mesmo cosseno, então é só igualar o que está na frente.
[thoughtful] **A amplitude é a força máxima do motor dividida pela constante da mola menos massa vezes ômega ao quadrado.** **E dividindo em cima e embaixo pela massa, aparece a frequência natural**, o ômega zero: ômega zero ao quadrado menos ômega ao quadrado. O chute funcionou. Esse jeito de resolver tem até nome bonito, solução particular por tentativa, mas no fundo é bom senso: o bloco dança na música que está tocando.

---

### B2-2 · devagar segue, rápido se opõe, no ritmo explode
**Tela:** painel C(ω) à esquerda: eixos com origem (−7, −0,5), ω de 0 a 6 u (ω₀ em x = −4, ou seja 3 u; 1 u = ω₀/3), C/D de −2,5 a +3,0 (1 u = 1·D). Curva laranja: positiva subindo até a assíntota vertical tracejada violeta em ω₀ (rótulo `ω₀` violeta), negativa depois, tendendo a zero. Três pontos marcados com os ritmos do H1: `DEVAGAR` (ω = 2, C/D = 1,1), `RÁPIDO` (ω = 15, C/D = −0,2). Miniaturas bloco+mão (Three.js ortográfico, 0,6 u) ao lado de cada ponto, se movendo em fase ou em oposição.
**Coluna:**
- B2-2.1 `ω ≪ ω₀: C ≈ F₀/k = D` (2,5) [mecânica] (m ω² riscado por glyph map)
- B2-2.2 `JUNTO COM A FORÇA` (1,75) [ensina]
- B2-2.3 `ω ≫ ω₀: C ≈ −F₀/(m ω²)` (1,0) [mecânica] (k riscado)
- B2-2.4 `AO CONTRÁRIO, E PEQUENO` (0,25) [ensina]
- B2-2.5 `ω → ω₀: |C| → ∞` (−0,5) [ensina]

**Gatilho de palco:** B2-2.p1 ("a mola manda") pisca a mola azul-gelo na miniatura do ponto DEVAGAR; B2-2.p2 ("a inércia manda") pisca o bloco rosa na miniatura do ponto RÁPIDO.

**Fala:**
[thoughtful] Agora lê essa fórmula nos três ritmos do começo. **Bem devagar, o ômega ao quadrado é pequeno e o termo da massa some: sobra a força dividida pela constante da mola, que é o próprio curso da mão.** **O bloco vai junto com a força.** Aqui **a mola manda**: o bloco tem tempo de sobra para acompanhar.
[thoughtful] **Bem rápido, quem some é a constante da mola: sobra menos a força dividida por massa vezes ômega ao quadrado.** O sinal de menos quer dizer que o bloco está do lado contrário da força, **e o ômega ao quadrado embaixo deixa ele cada vez menor.** Aqui **a inércia manda**: o motor troca de lado antes do bloco conseguir reagir. É por isso que a mola do carrinho de bebê funciona: as pedrinhas da calçada sacodem rápido demais, e o bebê quase não sente.
[curious] **E quando a frequência do motor chega na frequência natural, o denominador vai a zero, e a amplitude vai para infinito.** [short pause] Infinito? Calma, que a física não deixa.

---

### B2-3 · ressonância sem atrito: cresce em linha reta
**Tela:** painel x(t) largo (origem (−7, −1,0), t de 0 a 6,5 u, 1 u = 1 s; x de −2,5 a +2,5 u, 1 u = 6 cm). x(t) = (F₀/2mω₀) t sen ω₀t laranja, envelope ±(6,3 cm/s)·t em retas tracejadas brancas. No canto direito (x de 1 a 7), a conta.
**Coluna:**
- B2-3.1 `x(0) = 0, ẋ(0) = 0` (2,5) [ensina]
- B2-3.2 `x = (F₀/m) (cos ωt − cos ω₀t) / (ω₀² − ω²)` (1,75) [mecânica]
- B2-3.3 `ω → ω₀: (F₀/m) · (−t sen ω₀t)/(−2ω₀)` (1,0) [mecânica] (chave GEO "derivada em ω, em cima e embaixo")
- B2-3.4 `x = (F₀ / 2mω₀) · t sen ω₀t` (0,25, moldura) [mecânica]
- B2-3.5 `F₀/2mω₀ = 0,40 / (2 · 0,50 · 6,32) = 0,063 m/s = 6,3 cm/s` (−0,5, duas sublinhas: a conta e a troca de unidade) [mecânica]

**Gatilho de palco:** B2-3.p1 ("cresce em linha reta") desenha o traço e o envelope; B2-3.p2 ("fora do ritmo") troca o traço por ω = 5 rad/s do repouso: batimento (picos de 10,7 cm, período do batimento 4,7 s), por 5 s; B2-3.p3 ("se o crescimento não para nunca") volta o traço linear crescendo.

**Fala:**
[thoughtful] Vamos ver o que acontece de verdade, com o bloco **começando parado na posição de equilíbrio.** Para cancelar esse começo, a parte livre entra com a mesma amplitude e o sinal trocado. **Somando a solução livre que acerta essas condições, a resposta completa fica assim**: a diferença de dois cossenos, um no ritmo do motor e outro no ritmo próprio.
[thoughtful] No ritmo exato, em cima e embaixo dá zero. **Então deriva em relação à frequência do motor os dois, em cima e embaixo, e toma o limite.** Os dois sinais de menos se cancelam, e **sobra o tempo multiplicando um seno**: uma oscilação cuja amplitude **cresce em linha reta, sem parar**, volta após volta.
[thoughtful] **Na nossa bancada, seis vírgula três centímetros a mais a cada segundo, sem parar.** O motor empurra no momento certo em toda volta, e nada tira energia.
[curious] Repara que **fora do ritmo** a mesma fórmula dá um batimento: os dois cossenos ora se somam, ora se cancelam. E **se o crescimento não para nunca**, algo tem que segurar: ou o atrito, ou a mola deixa de obedecer a lei de Hooke e quebra.

---

### B3-1 · com atrito: quatro ponteiros e Pitágoras
**Tela:** amortecedor de volta na bancada (encolhida para o canto superior esquerdo, escala 0,55). Centro-esquerda: diagrama de ponteiros com origem em (−4, −1,0): o ponteiro de x (laranja, 2 u) girando devagar (para a leitura, ω na tela = 0,3 rad/s); kA (azul-gelo, comprimento 2,0 u, sobre o de x), bωA (vermelho HEAT, 0,8 u, +90°), mω²A (rosa, 1,4 u, +180°, oposto ao kA), e por fim F₀ (azul, hipotenusa) com o arco âmbar δ entre x e F₀. Depois a rotação para: kA e mω²A se juntam em (k − mω²)A (azul-gelo menos rosa: o trecho que sobra em azul-gelo), formando o retângulo com bωA; hipotenusa F₀. A sombra de cada ponteiro no eixo horizontal é o termo da equação naquele instante (pontinho na sombra).
**Coluna:**
- B3-1.1 `x_p = A cos(ωt − δ)` (2,5) [ensina]
- B3-1.2 `ẋ_p = ωA cos(ωt − δ + π/2)` (1,75) [mecânica]
- B3-1.3 `ẍ_p = ω²A cos(ωt − δ + π)` (1,0) [mecânica]
- B3-1.4 `F₀² = (k − mω²)² A² + (bω)² A²` (0,25) [mecânica]
- B3-1.5 `A = F₀ / √((k − mω²)² + (bω)²)` (−0,5, moldura) [mecânica]
- B3-1.6 `tg δ = bω / (k − mω²)` (−1,25, moldura) [mecânica]

**Gatilhos de palco:** B3-1.p1 ("cada termo é um ponteiro") nasce o ponteiro de x; B3-1.p2 ("Então o lado esquerdo da equação são três ponteiros") nascem kA, bωA e mω²A; B3-1.p3 ("a soma dos três") nasce F₀ fechando o polígono.

**Fala:**
[thoughtful] Agora com o atrito de volta. O bloco continua no ritmo do motor, mas não precisa mais estar junto ou do lado contrário: **ele pode estar atrasado de um ângulo qualquer, o atraso.**
[thoughtful] E aqui entra aquela ideia de que **cada termo é um ponteiro** girando. **Derivar um cosseno é girar o ponteiro um quarto de volta para a frente e multiplicar pelo ômega.** **Derivar de novo é girar mais um quarto: meia volta, oposto ao deslocamento.** É a mesma conta da derivada, só que desenhada.
[thoughtful] **Então o lado esquerdo da equação são três ponteiros:** o da mola, na direção do deslocamento; o do atrito, um quarto de volta adiantado; e o da massa, do lado oposto. E **a soma dos três** tem que ser o ponteiro da força do motor.
[excited] A mola e a massa estão na mesma reta, então se subtraem, e o atrito fica perpendicular. Um triângulo retângulo! **Pitágoras: a força ao quadrado é a soma dos dois catetos ao quadrado.** **Isola a amplitude: a força máxima dividida pela raiz da soma dos dois quadrados.** **E a tangente do atraso é o cateto do atrito sobre o cateto da mola menos a massa.**

---

### B3-2 · a curva A(ω): pico finito
**Tela:** painel A/D × ω/ω₀ à esquerda: origem (−7, −2,5), ω/ω₀ de 0 a 2 em 6 u (1 u = ω₀/3, ω₀ em x = −4), A/D de 0 a 8 em 4 u (1 u = 2·D). Primeiro a curva da bancada (b = 0,40 kg/s, pico 7,9·D em y = 1,45), laranja cheio; depois a família do Sears em laranja com opacidade decrescente (b = 0,2; 0,4; 0,7; 1,0; 2,0 √(km): picos 5,0; 2,6; 1,5; 1,15 D; a última sem pico). Linha vertical tracejada violeta em ω₀. Cartão `ENSINO MÉDIO` pequeno no canto (x = 4,3, y = −2,6, escala 0,6) ganha ✓ na linha 2.
**Coluna:**
- B3-2.1 `ω → 0: A → F₀/k` (2,5) [mecânica]
- B3-2.2 `ω → ∞: A → 0` (1,75) [ensina]
- B3-2.3 `ω = ω₀: k − m ω₀² = 0` (1,0) [mecânica]
- B3-2.4 `A(ω₀) = F₀ / (b ω₀)` (0,25, moldura) [mecânica]
- B3-2.5 `A(ω₀) = 0,40 / (0,40 · 6,32) = 0,158 m = 15,8 cm` (−0,5, duas sublinhas) [mecânica]
- B3-2.6 ✓ no cartão (sem linha nova) [ensina]

**Gatilho de palco:** B3-2.p1 ("menos atrito") desenha a família, da curva de b grande para a de b pequeno.

**Fala:**
[thoughtful] Agora a gente pode desenhar a amplitude para qualquer ritmo do motor. **Bem devagar, volta a força sobre a constante da mola, o bloco copiando a mão.** **Bem rápido, vai a zero.**
[thoughtful, emphatic] E no ritmo próprio acontece uma coisa linda: **a constante da mola menos massa vezes ômega zero ao quadrado dá exatamente zero.** A mola e a inércia se anulam, e o motor só tem que brigar com o atrito. **A amplitude no pico é a força dividida pela constante de amortecimento vezes ômega zero.** **Na nossa bancada, quinze vírgula oito centímetros**: aquele bloco enlouquecido do começo.
[thoughtful] Então o pico existe, mas é finito, e **a altura dele é inversamente proporcional ao atrito.** Olha o que acontece com **menos atrito**: o pico sobe. Com atrito grande, ele quase desaparece.

---

### B3-3 · o atraso δ(ω)
**Tela:** o painel A(ω) sai (fade) e no mesmo lugar entra o painel δ × ω/ω₀: origem (−7, −2,5), mesmo eixo ω (ω₀ em x = −4), δ de 0 a π em 3 u (1 u = π/3; marcas `π/2` em y = −1,0 e `π` em y = 0,5, âmbar). Curvas δ(ω) da mesma família, nas mesmas opacidades; todas cruzam π/2 na vertical de ω₀. Miniaturas de ponteiros (F azul e x laranja, raio 0,5 u) em (−5,5, 1,8), (−4, 1,8), (−2,5, 1,8) para δ ≈ 0, 90° e ≈ 180°.
Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05.
**Coluna (a partir de 2,25):**
- B3-3.1 `DEVAGAR: δ ≈ 0 (JUNTO)` (2,25) [ensina]
- B3-3.2 `RÁPIDO: δ ≈ π (MEIA VOLTA)` (1,5) [ensina]
- B3-3.3 `ω = ω₀: tg δ → ∞ ⇒ δ = π/2` (0,75) [mecânica]
- B3-3.4 `UM QUARTO DE VOLTA, PARA QUALQUER ATRITO` (0,0) [ensina]

**Gatilhos de palco:** B3-3.p1 ("o atraso desliza") um cursor percorre ω e os ponteiros das miniaturas se ajustam; B3-3.p2 ("passando da frequência natural") o trecho das curvas à direita de ω₀ acende, com `k − mω² < 0` pequeno em GEO junto do eixo, mostrando o atraso acima de π/2.

**Fala:**
[thoughtful] E tem o atraso, que no ensino médio nem aparece. **Bem devagar, atraso zero: o bloco está junto com a força.** **Bem rápido, atraso de meia volta: o bloco está do lado oposto**, como a gente viu na bancada.
[thoughtful] Entre os dois, **o atraso desliza** de zero até meia volta, e quanto menor o atrito, mais brusca é essa virada. Na nossa bancada, devagar, o atraso é de dois graus e meio; rápido, de cento e setenta e seis graus. **No ritmo próprio, o denominador da tangente zera, a tangente vai a infinito, e o atraso é exatamente um quarto de volta.** E repara: **passando da frequência natural**, esse denominador fica negativo, por isso o atraso não volta para zero; ele continua subindo até meia volta.
[thoughtful, emphatic] **E isso vale para qualquer atrito**, pequeno ou grande. Todas as curvas passam pelo mesmo ponto. Guarda esse um quarto de volta, porque ele é o segredo da ressonância.

---

### B3-4 · por que a ressonância empurra a favor
**Tela:** em cima, a bancada em ressonância (ω = ω₀, regime estacionário) com duas setas em cima do bloco: v (violeta) e F do motor (azul), mesmo y, mostrando que apontam sempre para o mesmo lado. Embaixo, painel com três traços (origem (−7, −2,2), 1 u = 0,25 s): x (laranja), v (violeta) e F (azul) — F e v coincidem no formato. À direita, depois, um balanço (camada Three.js ortográfica, 2 u de altura, x = 4,5) com uma mão empurrando sempre na hora em que a criança passa a favor. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05) continua.
**Coluna (a partir de 2,25, x = 0,6; o balanço ocupa x > 3,5 só a partir do B3-4.p1, coluna sobe):**
- B3-4.1 `x = A sen ω₀t` (2,25) [mecânica]
- B3-4.2 `v = ω₀ A cos ω₀t` (1,5) [mecânica]
- B3-4.3 `F = F₀ cos ω₀t: JUNTO COM v` (0,75) [ensina]
- B3-4.4 `O MOTOR SÓ DÁ ENERGIA` (0,0) [ensina]

**Gatilho de palco:** B3-4.p1 ("o balanço") entra o balanço.

**Fala:**
[thoughtful] Olha o que um quarto de volta de atraso quer dizer. **O deslocamento fica um seno.** **A velocidade, derivando, vira um cosseno.** **E a força do motor também é um cosseno: a força anda exatamente junto com a velocidade.**
[thoughtful] Quer dizer que o motor empurra sempre no mesmo sentido em que o bloco está indo. Nunca contra. **Ele só dá energia, em toda volta, e o atrito é o único que tira.** Fora do ritmo, em parte de cada volta o motor empurra a favor e em parte ele freia.
[happy] E é exatamente o que você faz **no balanço**: você não empurra quando a criança está vindo na sua direção, você empurra quando ela está indo embora. No ritmo dela e junto com a velocidade dela. [short pause] Isso é ressonância.

---

### B3-5 · onde fica o pico exato
**Tela:** painel A(ω) em zoom no topo (origem (−7, −2,5), ω/ω₀ de 0,6 a 1,2 em 6 u), A/D de 0,8 a 1,6 em 4 u (1 u = 0,2·D), com um atrito grande de propósito para enxergar (**b = 0,7√(km)**, uma das curvas da família do B3-2: pico de A em 0,869 ω₀ com 1,52·D, A(ω₀) = 1,43·D, A(0,6 ω₀) = 1,31·D, A(1,2 ω₀) = 1,05·D), curva laranja de A e curva violeta de ωA (eixo da direita, normalizada, pico exatamente em ω₀). Marcadores: topo de A em ω_pico (âmbar), topo de ωA exatamente em ω₀. Legenda `ATRITO EXAGERADO PARA ENXERGAR` (GEO, pequeno). No B3-5.p1 ("Na nossa bancada") a curva exagerada troca pela da bancada real (b = 0,40): a diferença some na espessura do traço. Cartão `ENSINO MÉDIO` pequeno volta e a linha 1 ganha `✓ QUASE` no B3-5.7.
**Coluna:**
- B3-5.1 `g(ω) = (k − mω²)² + b²ω²` (2,5) [ensina] (g, e não D: o D já é o curso da mão)
- B3-5.2 `dg/dω = 2(k − mω²)(−2mω) + 2b²ω = 0` (1,75) [mecânica]
- B3-5.3 `k − mω² = b²/2m` (1,0) [mecânica]
- B3-5.4 `ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²)` (0,25, moldura, duas sublinhas) [mecânica]
- B3-5.4b `ω_d = √(ω₀² − γ²)` (pequeno, GEO, ao lado da moldura, para comparar) [ensina]
- B3-5.5 `BANCADA: 6,299 × 6,325 rad/s` (−0,5) [mecânica]
- B3-5.6 `VELOCIDADE: PICO EXATO EM ω₀` (−1,25) [ensina]
- B3-5.7 `✓ QUASE` no cartão `ENSINO MÉDIO` (sem linha nova) [ensina]

**Gatilho de palco:** B3-5.p1 ("Na nossa bancada") troca a curva exagerada pela curva real.

**Fala:**
[thoughtful] Um detalhe que o ensino médio passa por cima: **o pico da amplitude não fica exatamente na frequência natural.** A amplitude é máxima onde o denominador é mínimo. **Deriva em relação à frequência do motor e iguala a zero.** **Cancela o ômega e arruma:** **o pico fica na raiz de ômega zero ao quadrado menos duas vezes gama ao quadrado**, um pouco abaixo da frequência natural. Lembra da oscilação livre amortecida? **Ela tirava um gama ao quadrado**; o pico da amplitude tira dois. E se o atrito for grande demais, essa raiz deixa de existir e o pico some.
[thoughtful] Com atrito exagerado dá para enxergar o pico escorregando para a esquerda. **Na nossa bancada**, a diferença é de menos de meio por cento: some na espessura do traço. E se em vez do deslocamento a gente olhar a velocidade, **o pico fica exatamente na frequência natural**, sem correção nenhuma. Então a frase do ensino médio está **quase certa**, e agora você sabe em que sentido.

---

### B4-1 · a solução completa: transiente + estacionário
**Tela:** os três painéis do D2 empilhados à esquerda (origens (−7, 2,0), (−7, 0,0), (−7, −2,3); t de 0 a 6,5 u, 1 u = 2 s; x de ±0,8 u): em cima x_h (laranja-claro tracejado, morrendo, com envelope vermelho), no meio x_p (laranja-escuro, regular, ω = 4 rad/s, 3,3 cm), embaixo a soma (laranja cheio), com `+` e `=` entre os painéis (x = −7,4). Condição: partindo do repouso. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05.
**Coluna (a partir de 2,25):**
- B4-1.1 `x = B e^{−γt} cos(ω_d t + φ₀) + A cos(ωt − δ)` (2,25, duas sublinhas) [ensina]
- B4-1.2 `B, φ₀: CONDIÇÕES INICIAIS` (1,0) [ensina]
- B4-1.3 `A, δ: SÓ O MOTOR E O OSCILADOR` (0,25) [ensina]

**Gatilho de palco:** B4-1.p1 ("a soma") desenha a soma, ponto a ponto, em sincronia com as duas de cima.

**Fala:**
[thoughtful] Agora junta tudo. **O movimento de verdade, desde que o motor liga, é a solução livre mais a estacionária.** Duas frequências misturadas: o ritmo próprio, morrendo, e o ritmo do motor, que fica.
[thoughtful] **A amplitude e a fase da parte livre se ajustam para acertar a posição e a velocidade do começo.** **Já a amplitude e o atraso da parte estacionária não dependem de nada disso: só do motor e do oscilador.** Olha **a soma**: no começo ela é bagunçada, uma mistura dos dois ritmos. Depois de uns segundos, a parte livre some, e a soma fica idêntica à estacionária. Os engenheiros chamam essa parte final de regime permanente: é o que um aparelho faz depois de ligado há um tempo.

---

### B4-2 · o motor apaga a memória
**Tela:** um painel largo (origem (−7, −0,5), t de 0 a 12,5 u, 1 u = 2 s, x de ±2 u): três condições iniciais (repouso; 10 cm parado; −5 cm com 0,5 m/s) em laranja-claro, laranja médio e laranja-escuro, convergindo para a mesma curva em ~10 s. Régua de tempo embaixo com `1/γ = 2,5 s` marcada a cada múltiplo e o percentual que resta do transiente: `37 %`, `14 %`, `5 %`, `2 %`.
**Coluna (centrada embaixo, y = −2,6, duas linhas):**
- B4-2.1 `e^{−γt}: 37 % EM 2,5 s · 2 % EM 10 s` (com `γ = b/2m = 0,40 s⁻¹` em chave) [mecânica]
- B4-2.2 `DEPOIS, SÓ O ESTACIONÁRIO` [ensina]

**Gatilho de palco:** B4-2.p1 ("três jeitos diferentes") os três traços começam juntos.

**Fala:**
[thoughtful] Dá para ver isso começando o bloco de **três jeitos diferentes**: parado, puxado de um lado, ou jogado com velocidade. No começo, cada um faz uma coisa.
[thoughtful] Mas o transiente cai com a exponencial. **Na nossa bancada, em dois segundos e meio sobra pouco mais de um terço; em dez segundos, dois por cento.** **Depois disso, os três estão fazendo exatamente o mesmo movimento.** [thoughtful, emphatic] O motor apagou a memória de como tudo começou. Tanto faz se você ligou o ventilador com a hélice parada ou já girando: um minuto depois, ele está fazendo a mesma coisa. É por isso que, na prática, quase sempre só interessa a solução estacionária.

---

### B4-3 · no ritmo, partindo do repouso: cresce e satura
**Tela:** painel x(t) largo (origem (−7, −0,5), t de 0 a 12,5 u, 1 u = 1 s, x de ±2,5 u, 1 u = 6,4 cm): x(t) em ω₀ partindo do repouso (integração numérica), envelope (F₀/bω₀)(1 − e^{−γt}) tracejado branco, reta inicial F₀t/2mω₀ (a do B2-3) tracejada GEO que encosta no envelope no começo e depois se afasta; linha horizontal tracejada laranja em 15,8 cm. Selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` em y = +3,05.
**Coluna (centrada embaixo, y de −2,3 a −3,0):**
- B4-3.1 `ENVELOPE: (F₀/bω₀) (1 − e^{−γt})` [ensina]
- B4-3.2 `COMEÇO: 6,3 cm/s, COMO SEM ATRITO` [ensina]

**Gatilhos de palco:** B4-3.p1 ("Mas quanto maior a amplitude") a reta inicial tracejada se separa do envelope; B4-3.p2 ("satura") a linha de 15,8 cm acende.

**Fala:**
[thoughtful] E lembra daquele crescimento em linha reta, sem atrito? **Com atrito, partindo do repouso no ritmo certo, a amplitude cresce assim: a altura do pico vezes um menos a exponencial.**
[thoughtful] **No começo, ela sobe com a mesma inclinação do caso sem atrito, seis vírgula três centímetros por segundo**, porque nos primeiros instantes o atrito quase não come nada. **Mas quanto maior a amplitude, mais rápido o bloco anda e mais o atrito tira.** Até que tudo que o motor dá em uma volta, o atrito come na mesma volta, e a amplitude **satura** nos quinze vírgula oito centímetros. Repara: o mesmo atrito que mata o transiente é o que segura o pico.

---

### B4-4 · fora do ritmo: o batimento que morre
**Tela:** painel x(t) largo (origem (−7, −0,5), t de 0 a 12,5 u, 1 u = 2 s, x de ±2 u, 1 u = 6 cm): do repouso em ω = 5 rad/s, com atrito: batimento nos primeiros ~10 s (envelope respirando) e depois onda regular de 5,15 cm. Em cima do painel, o traço sem atrito (GEO, 30 %, só os primeiros 10 s) para comparar.
**Coluna (centrada embaixo, y = −2,6):**
- B4-4.1 `TRANSIENTE + ESTACIONÁRIO = BATIMENTO` [ensina]
- B4-4.2 `O ATRITO MATA O BATIMENTO` [ensina]

**Fala:**
[thoughtful] E fora do ritmo, partindo do repouso? Agora os dois ritmos são diferentes, mas parecidos. **Somados, eles ora se reforçam, ora se cancelam: o bloco faz um batimento**, cresce e encolhe, cresce e encolhe, como a gente viu sem atrito.
[thoughtful] Só que com atrito, **a parte do ritmo próprio vai morrendo, e o batimento vai sumindo junto.** Depois de uns dez segundos, sobra uma oscilação regular, no ritmo do motor, com cinco centímetros. É o mesmo vai e vem no volume que você escuta quando duas notas quase iguais tocam juntas. Batimento no começo de um oscilador forçado é a assinatura do transiente.

---

### B5-1 · máquina de lavar: passar pela ressonância
**Tela:** máquina de lavar de frente (camada Three.js ortográfica, x de −6,5 a −2,5, y de −2,5 a 1,5), tambor com uma toalha embolada de um lado (desbalanceada); a máquina balança nas molas da suspensão. À direita, a curva A(ω) da suspensão excitada por massa desbalanceada (A ∝ r²/√((1 − r²)² + (2ζr)²), r = ω/ω₀: começa em zero, pico estreito e depois desce para um **patamar baixo e constante**, nunca a zero; nota pequena `CURVA ESQUEMÁTICA`, GEO) (painel com origem (0,6, −2,5), ω de 0 a 6,5 u, A de 0 a 2 u, pico estreito em x = 1,6 u) com um cursor violeta que anda da esquerda para a direita enquanto a centrifugação acelera: o cursor passa pelo pico (a máquina chacoalha forte) e vai até a direita (máquina calma). Mostrador `rpm` violeta subindo até `1.200 rpm = 20 Hz`.
**Coluna (a partir de 2,5, x = 0,6):**
- B5-1.1 `SUSPENSÃO: ALGUNS Hz` (2,5) [ensina]
- B5-1.2 `CENTRIFUGAÇÃO: 1.200 rpm = 20 Hz` (1,75) [mecânica]
- B5-1.3 `ω ≫ ω₀: INÉRCIA MANDA, CALMA` (1,0) [ensina]

**Gatilho de palco:** B5-1.p1 ("passa pelo pico") o cursor cruza o pico e a máquina chacoalha.

**Fala:**
[curious] Você já viu isso na sua casa. A máquina de lavar começa a centrifugar e, por alguns segundos, chacoalha a ponto de andar no chão. Depois acalma, mesmo girando mais rápido. Por quê?
[thoughtful] A roupa embolada de um lado é o motor: uma força que gira no ritmo do tambor. **A suspensão do tambor tem uma frequência natural baixinha, de alguns hertz.** **Na centrifugação, o tambor vai a mil e duzentas rotações por minuto, vinte voltas por segundo.**
[thoughtful] Acelerando, o tambor **passa pelo pico** da ressonância da suspensão: é o chacoalhão. **Lá em cima, o ritmo do motor está muito acima do natural: a inércia manda, e a resposta é pequena.** A máquina é projetada para passar rápido pelo pico e trabalhar longe dele.

---

### B5-2 · a taça de cristal (Three.js)
**Tela:** cena Three.js em tela cheia (retícula some em fade): taça de vidro de revolução, transparente com contorno, câmera de cima e depois inclinada 35°. A borda deforma no modo de ressonância: círculo → elipse deitada → círculo → elipse em pé (ε exagerado a 6 %, legenda `DEFORMAÇÃO EXAGERADA`, GEO). Ondas de som (arcos concêntricos azuis finos) chegando da esquerda. Depois, em Manim, uma seta dupla laranja marca a amplitude da deformação da borda, e essa medida vira a altura do ponto num gráfico pequeno A(ω) (painel no canto direito, origem (2,5, −2,8)) com o pico muito estreito e o cursor violeta parado no topo. Nada de "desenrolar" a borda num eixo de frequência.
**Coluna (canto direito, x = 2,5, a partir de 2,5):**
- B5-2.1 `MODO DA BORDA: ALGUMAS CENTENAS DE Hz` (2,5) [ensina]
- B5-2.2 `POUCO ATRITO: PICO ALTO` (1,75) [ensina]
- B5-2.3 `MUITO GRANDE: HOOKE DEIXA DE VALER` (1,0) [ensina]

**Gatilhos de palco:** B5-2.p1 ("vira elipse") a deformação começa; B5-2.p2 ("Se alguém canta exatamente nessa nota") chegam os arcos de som e o cursor violeta sobe ao topo do pico.

**Fala:**
[curious] E a taça de cristal? Bate de leve com a unha e ela canta uma nota pura. **Essa nota é a frequência natural da borda, algumas centenas de hertz.** O que vibra é a borda, que **vira elipse**, volta a ser círculo e vira elipse para o outro lado.
[thoughtful] **O cristal tem muito pouco atrito interno, então o pico é altíssimo.** **Se alguém canta exatamente nessa nota**, forte e por vários segundos, cada onda de som empurra a borda junto com a velocidade dela, e a deformação vai crescendo, igualzinho ao nosso bloco.
[thoughtful, emphatic] **Até que a deformação fica tão grande que o vidro deixa de se comportar como mola**, e aí a nossa equação não vale mais... [short pause] ele trinca. Não é fácil, viu? Precisa de um som muito forte, bem afinado. Mas é a mesma física da bancada.

---

### B5-3 · carro, alto-falante, rádio, ponte
**Tela:** quatro ícones 2D pequenos em fila (camada Three.js ortográfica), y = 0,5, x = −5,5; −2; 1,5; 5: carro com o painel tremendo e um mostrador de rpm; alto-falante com o cone; rádio com o dial; ponte com soldados. Embaixo de cada um, uma linha. O cartão `ENSINO MÉDIO` pequeno volta (x = 6,0, y = 2,6) e a linha 3 ganha ✓.
**Coluna (uma linha embaixo de cada ícone, y = −1,0, centradas):**
- B5-3.1 `CARRO: VIBRA NUMA ROTAÇÃO` [ensina]
- B5-3.2 `ALTO-FALANTE: ZUMBE NUMA NOTA` [ensina]
- B5-3.3 `RÁDIO: ESCOLHE A ESTAÇÃO` [ensina]
- B5-3.4 `PONTE: QUEBRA O PASSO` + ✓ no cartão [ensina]

**Fala:**
[thoughtful] E ela aparece em todo canto. **O carro que vibra o painel numa rotação certa do motor, e passa quando você acelera.** **O alto-falante barato que zumbe numa nota específica**, a nota em que a caixa ressoa.
[thoughtful] **O rádio é ressonância de propósito: um circuito elétrico com a mesma equação, ajustado para responder forte à frequência de uma estação e quase nada às outras.** **E a tropa que atravessa uma ponte quebra o passo**, para a marcha não virar o motor no ritmo da ponte. Os três exemplos do ensino médio estavam certos. Agora você sabe a conta por trás deles.

---

### S1 · síntese
**Tela:** limpa (retícula). À esquerda, o painel A(ω) da bancada (pico 15,8 cm) e embaixo δ(ω); à direita, a coluna.
**Coluna (x = 0,6):**
- S.1 `x = x_h + x_p` (2,0) [ensina]
- S.2 `A = F₀ / √((k − mω²)² + (bω)²)` (1,0) [ensina]
- S.3 `DEVAGAR: JUNTO · RÁPIDO: OPOSTO · NO RITMO: ¼ DE VOLTA` (0,0, duas sublinhas) [ensina]

**Fala:**
[calm, satisfied] Então a resposta da pergunta do começo. **Quando alguém sacode um oscilador, o movimento é a soma de dois: o ritmo próprio, que o atrito apaga em alguns segundos, e o ritmo do motor, que fica.** **E quanto o bloco responde depende de como o ritmo do motor se compara com o natural.** **Devagar, ele copia a força; rápido, ele fica do lado oposto e quase parado; e no ritmo próprio, a mola e a inércia se anulam, o atraso é um quarto de volta, a força empurra sempre a favor, e só o atrito segura a amplitude.** Por isso só um ritmo faz o bloco enlouquecer.

---

### S2 · CTA e gancho
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): três curvas A(ω) da família (b pequeno, médio, grande), sobrepostas, com a de menos atrito acendendo; duas setinhas horizontais brancas medindo a largura de cada pico na meia altura **sem número**. Pergunta `POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?` (y = 2,6) e cartão `PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA` (y = −2,6). A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se agora você sabe por que só um ritmo faz o bloco enlouquecer, se inscreve no Parallax Lab, ativa o sininho e manda para aquele amigo que acha que ressonância é só a taça quebrando.
[curious] E fica uma pergunta. **Com menos atrito, o pico não fica só mais alto: ele fica mais fino.** O rádio precisa disso para não pegar duas estações juntas. Quem decide a largura do pico, e quanta energia o motor gasta para manter tudo isso? No próximo vídeo, a gente mede.
[happy] Até a próxima!

## 6. Ficha (proposta para `videos_longos/yt_0079_oscilador_forcado_ressonancia/ficha.md`)

```
id: yt_0079
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.2-T2
modulo: 2.2 Oscilações amortecidas e forçadas
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 4, §4.3 (a)–(c) e §4.4 (a)–(b) com os Exemplos; Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.8. Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 07 · OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA
abertura: gancho de episódio (motor sacudindo a ponta da mola em três ritmos: copia, quase parado e ao contrário, enlouquece) + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B3-2, B3-5 "quase", B5-3; selo no B3-3, B3-4, B4-1, B4-3)
título: OSCILADOR FORÇADO, TRANSIENTE E RESSONÂNCIA
pergunta narrativa: por que só um ritmo faz o bloco enlouquecer?
pergunta_central: qual é o movimento de um oscilador amortecido sacudido por uma força senoidal, desde o instante em que o motor liga, e o que fixa a amplitude e o atraso da resposta?
pre_requisitos: MHS e sua solução; ponteiros girando (fasores); oscilador amortecido subcrítico e^{−γt} cos(ω_d t + φ); derivada de seno e cosseno; limite por derivada (L'Hôpital em uma linha)
payoff_principal: m ẍ + b ẋ + k x = F₀ cos ωt; F₀ = kD; x = x_h + x_p; transiente × estacionário; C = F₀/(k − mω²) e os três limites; x = (F₀/2mω₀) t sen ω₀t; ponteiros ⇒ A = F₀/√((k − mω²)² + (bω)²), tg δ = bω/(k − mω²); A(ω₀) = F₀/(bω₀); δ(ω₀) = π/2; força em fase com a velocidade; ω_pico = √(k/m − b²/2m²), velocidade com pico exato em ω₀; envelope (F₀/bω₀)(1 − e^{−γt}); batimento do transiente
aplicações/exemplos: bancada (m 0,50 kg, k 20 N/m, ω₀ 6,32 rad/s, D 2 cm, b 0,40 kg/s; 2,2 cm / 15,8 cm / 0,43 cm); balanço; carrinho de bebê na calçada (pedrinhas rápidas); máquina de lavar (1.200 rpm = 20 Hz); taça de cristal; carro numa rotação; alto-falante; rádio; tropa na ponte
duracao_alvo: ≈ 17:15 (3 palavras/s; versão completa)
3d_threejs: taça de cristal com a borda no modo de ressonância (B5-2), câmera de cima → inclinada 35°; timeline.json com a borda projetada; aparatos 2D como camada Three.js ortográfica por quadro (bancada com motor e amortecedor, balanço, máquina de lavar, ícones do B5-3)
solido_3d: nenhum do arsenal Blender; taça de cristal é geometria nova em Three.js (perfil de revolução + borda r(φ,t) = R[1 + ε cos 2φ cos ωt])
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: m ẍ + b ẋ + k x = F₀ cos ωt; F₀ = kD; m = 0,50 kg, k = 20 N/m, D = 0,020 m, b = 0,40 kg/s; ω₀ = √(k/m); ω_d = √(ω₀² − b²/4m²); x_h = B e^{−γt} cos(ω_d t + φ₀) com γ = b/2m; x_p = A cos(ωt − δ), A = F₀/√((k − mω²)² + (bω)²), tg δ = bω/(k − mω²), δ ∈ [0, π]; sem atrito C = F₀/(k − mω²) e x = (F₀/m)(cos ωt − cos ω₀t)/(ω₀² − ω²); ressonância x = (F₀/2mω₀) t sen ω₀t; ω_pico = √(k/m − b²/2m²) = √(ω₀² − 2γ²); B3-5 exagerado com b = 0,7√(km); bancada na tela 1 u = 12 cm; família b = (0,2; 0,4; 0,7; 1,0; 2,0)·√(km)
hipóteses: atrito viscoso linear; Hooke; força senoidal; motor impõe o suporte; amortecedor preso ao chão; pequenas oscilações
cores: x, A, D laranja #D2823A (x_h #F2A65E tracejado, x_p #B8692E); ω, ω₀, ω_d, v, T, f violeta #9C8CFF; F, F₀ azul #5AA2FF; k azul-gelo #9CC7FF; m rosa #FF7EB6; b e b/2m vermelho HEAT #FF5A36; δ, φ₀ âmbar #FFC24D; corpos aço #7A8696; óleo HEAT 20 %
gancho do próximo: família A(ω) com o pico mais fino com menos atrito; "POR QUE MENOS ATRITO DEIXA O PICO MAIS FINO?"; cartão "PRÓXIMO VÍDEO: FATOR DE QUALIDADE, LARGURA E ENERGIA" (2.2-T3)
```

## 7. QA (pontos para o handoff)

0. **H1:** três tempos integrados pela EDO completa (b = 0,40 kg/s) partindo do repouso; amplitudes que a régua mostra no fim de cada tempo: 2,2 cm (ω = 2), 0,43 cm (ω = 15), ≥ 15 cm (ω₀, depois de ~8 s); traço da mão e do bloco no mesmo painel; no tempo rápido o traço laranja visivelmente oposto ao azul.
0b. **Ponte:** cartão R1 com selo cinza GEO; ✓ turquesa na linha 2 no B3-2.6, `✓ QUASE` na linha 1 no B3-5, ✓ na linha 3 no B5-3.4; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` sempre em y = +3,05 (B3-3, B3-4, B4-1, B4-3); nenhum livro citado.
1. **Conta inteira:** B1-1.3 → 1.5 (glyph map com os termos atravessando a igualdade); B1-2.1 → 2.5; B2-1.1 → 1.6 (derivada escrita, cos ωt dos dois lados, divisão por m); B2-2 (termo riscado por glyph map em cada limite); B2-3.2 → 3.5 (limite por derivada escrito, números substituídos antes do resultado); B3-1.1 → 1.6 (derivadas como rotação de ponteiro; Pitágoras; tangente); B3-2.3 → 2.5; B3-5.1 → 5.5 (derivada do denominador escrita, ω cancelado).
2. **Gráficos na retícula:** origem de cada painel num cruzamento inteiro; escalas em 1 u ou 0,5 u (com os fatores físicos da §5); assíntota do B2-2 exatamente em ω₀; todas as δ(ω) cruzando π/2 no mesmo ponto; envelope do B4-3 tangente à reta F₀t/2mω₀ em t = 0.
3. **Física na animação:** toda curva x(t) e todo movimento da bancada por integração da EDO completa (RK4, passo ≤ 1/240 s) com os números da §6, nunca "à mão"; os ponteiros do B3-1 com os comprimentos proporcionais para a bancada em ω = 0,9 ω₀ (para o triângulo não ser degenerado); a taça com ε anunciado como exagerado.
4. **Three.js (B5-2):** taça de revolução, borda com r(φ, t) = R[1 + ε cos 2φ cos ωt]; alinhamento Manim × 3D ≤ 2 px pelo `timeline.json`; câmera parada no quadro da transição para o 2D; fundo igual ou transparente; sem sombra, brilho ou partícula.
5. **Cores:** b e γ sempre HEAT, inclusive no expoente; ω, ω₀, ω_d violeta com índice; δ âmbar; x_h/x_p/soma no trio laranja do padrão; F azul e v violeta no B3-4 lado a lado.
6. **Narração:** "ômega", "ômega zero", "phi"; nunca letra solta (sempre "a constante de amortecimento", "a constante da mola", "a força máxima do motor", "a frequência do motor", "a frequência natural", "o atraso", "a amplitude", "o curso da mão"); tags só `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[short pause]`, `[calm, satisfied]`, `[happy]`, `[excited]`; sem `[slowly]`; "No próximo vídeo" só no S2; nenhuma menção a vídeo anterior.
7. **Texto:** mínimo 18 px a 1080p (eixos e unidades 16 px); linhas longas (R.1, B1-1.3, B1-2.4, B2-3.2, B3-1.4, B3-1.5, B3-5.2, B4-1.1, S.3) quebram em duas sublinhas com o mesmo gatilho se passarem de x = 7,6 u; nunca encolher por escala. Linhas mistas (`B, φ₀: CONDIÇÕES INICIAIS`, `ω ≫ ω₀: INÉRCIA MANDA`) com o símbolo em MathTex e só o texto em `txt()` (Space Grotesk). Linha de número troca de unidade na própria tela (`0,063 m/s = 6,3 cm/s`, `0,158 m = 15,8 cm`).
7b. **Bancada:** escala 1 u = 12 cm em todas as cenas; no pico de 15,8 cm nada encosta (mola ≥ 0,6 u, bloco a ≥ 0,3 u do cilindro, pistão dentro do cilindro); medir no quadro do pico do H1, B3-4 e B4-3.
8. `FLASH POR QUADRO` zero; Q-VAZIO ≤ 0,5 s (palco novo no 1º gatilho de cada lote); seta × rótulo ≥ 12 px; CTA em dois tempos.

## 8. Verificação

`verificacao/verifica_22t2.py` (sympy + scipy), saída em `saida.txt`: **36/36 OK**, mais `verifica_22t2_v1_1.py` (saída `saida_v1_1.txt`, **8/8 OK**: ω_pico = √(ω₀² − 2γ²), derivada do B3-5, pico com b = 0,7√(km) em 0,869 ω₀ e de ωA em ω₀, diferença na bancada 0,40 %, unidades, layout da bancada sem colisão, colisão da v1, patamar da máquina de lavar). A v1 cobre: linearidade e superposição; tentativa sem atrito (C, forma com ω₀, limites lento e rápido); solução do repouso sem atrito (resolve a EDO, condições iniciais, forma do Moysés (4.3.18)); limite ω → ω₀ e a ressonância t sen ω₀t (resolve a EDO); estacionário com atrito (os dois coeficientes zeram, sen δ > 0); ponteiros (ẋ e ẍ como rotações de 90° e 180°); A(0) = F₀/k, A(ω₀) = F₀/(bω₀), b → 0 volta ao sem atrito; pico exato, segunda derivada, desaparecimento em b² = 2km, velocidade com pico exato em ω₀; números da bancada (6,32 rad/s, 0,99 s, 2,22 cm e 2,5°, 15,8 cm e 90°, 0,43 cm e 176°, pico em 6,299 rad/s, 4,47 kg/s); família do Sears (5,0 / 2,6 / 1,5 / 1,15 / sem pico); três condições iniciais convergindo (erro 0,03 mm aos 20 s); envelope 1 − e^{−γt} (erro < 0,1 cm) e inclinação inicial 6,3 cm/s; batimento sem atrito (4,74 s, 10,7 cm) e com atrito morrendo (5,15 cm); potência média ½F₀ωA sen δ ≥ 0; 1.200 rpm = 20 Hz.

Plausibilidade: bloco de meio quilo numa mola de 20 N/m, uma ida e volta por segundo ✔ (mola de brinquedo/escritório); amortecimento que mata o transiente em ~10 s ✔; 15,8 cm de pico com 2 cm de curso da mão ✔ (já se faz em sala com mola e massa na mão); máquina de lavar 1.200 rpm ✔.

**Observação sobre o Sears:** o texto do §13.8 diz que A fica máxima em ω_d = √(k/m); a própria Fig. 13.28 mostra o pico deslocando para baixo com b maior. O vídeo segue a conta (B3-5) e o Moysés.

## 9. Pontos para o Kaio

1. **Número/EP:** yt_0079 · FÍSICA II · EP. 07 (o 2.2-T1 amortecidas com yt_0078 · EP. 06, proposto à thread dele). Confirmar.
2. **Gancho:** a mão sacudindo a mola em três ritmos, na bancada do módulo com motor. Escolhi isso em vez da taça porque dá para fazer em casa e já mostra as três respostas (copia, ao contrário, enlouquece); a taça vem no B5-2 como aplicação.
3. **3D:** uma cena Three.js, a taça de cristal com a borda virando elipse (estava na reserva do padrão para este vídeo). Recomendo aprovar. Sem ela, o B5-2 vira um corte 2D da borda (−10 s).
4. **Divisão com o T3:** Q, largura e potência ficam para o 2.2-T3 (atlas). Aqui a família de curvas mostra o pico mais alto e mais fino com menos atrito, sem nomear Q; vira o gancho do CTA. Também mostro o pico exato (B3-5), que o Moysés deixa como problema (P.10): se preferir guardar para o 2.2-E1, o B3-5 sai (−43 s) e a ponte fica só com a ✓ da linha 2.
5. **Notação:** combinada com a thread do T1: γ = b/2m e ω_d no transiente, como no padrão; a amplitude e o atraso ficam escritos com b, m e k (forma do Sears), que é o que os ponteiros dão direto. O gancho do T1 (`E SE ALGUÉM EMPURRAR?`) é pago no H1.
6. **Duração:** ≈ 17:15 de fala (o render costuma sair ~1 min maior, ~18 min), dentro dos 15–20, cobrindo §4.3 e §4.4(a) do Moysés inteiros, o transiente da §4.4(b) e o §13.8 do Sears com todas as aplicações dele.
7. **Fluxo:** depois de você aprovar a proposta, refino Gemini/GPT da narração e o handoff v1 do preview silencioso; voz só no handoff final depois do preview aprovado.

## 10. Cobertura dos livros (regra do Kaio: nada de fora)

| Livro · seção | Conteúdo | Onde entra |
|---|---|---|
| Moysés v2 §4.3 intro | oscilações livres × forçadas; a força externa repõe energia; exemplos: microfone, tímpano, balanço, circuito de rádio, elétrons sob a luz | H1, A1, B1-1 (fala) |
| Moysés v2 §4.3(a) | F₀ cos ωt; m ẍ + k x = F₀ cos ωt; ω₀² = k/m; equação inomogênea; superposição para inomogêneas; solução geral = homogênea + particular; transiente × estacionário, τ_d; notação complexa z = z₀ e^{iωt}; A = F₀/m|ω₀² − ω²|; φ = 0 ou −π; x = A cos(ωt + φ) | B1-2, B1-3, B2-1 (a notação complexa é trocada pela tentativa C cos ωt e, no B3-1, pelos ponteiros, que são a mesma conta em linguagem geométrica; ver §9 se o Kaio quiser a versão complexa na tela) |
| Moysés v2 §4.3(b) | baixas frequências (dominado pela força restauradora, φ = 0, equilíbrio estático), altas (dominado pela inércia, φ = −π, |x| → 0), ressonância (A → ∞, balanço), Fig. 4.6 (A e φ com salto), o modelo deixa de valer (dissipação e não linearidade), soldados na ponte, cantora e cálice | B2-2, B2-3, B5-2, B5-3 |
| Moysés v2 §4.3(c) | solução geral (4.3.16), repouso (4.3.17), (4.3.18) batimento para ω perto de ω₀, limite (4.3.19), crescimento linear (4.3.20), Fig. 4.7 | B2-3 |
| Moysés v2 §4.4(a) | m ẍ + ρ ẋ + k x = F₀ cos ωt; z₀ = F₀/m(ω₀² − ω² + iγω); A²(ω), φ(ω) = −tg⁻¹(γω/(ω₀² − ω²)) | B3-1 (pelos ponteiros, γ = b/m) |
| Moysés v2 §4.4(b) | amortecimento fraco, aproximação perto de ω₀ (4.4.9)–(4.4.11), Fig. 4.8, A_máx = F₀/mω₀γ, fator Q = A(ω₀)/A(0), semilargura Δω = γ = 1/τ_d, variável α = ω/ω₀ e Fig. 4.9 (curvas por Q, pico abaixo de α = 1), transiente (4.4.17) e Fig. 4.10 | A_máx e o pico abaixo de ω₀: B3-2, B3-5. Fig. 4.9 vira a família do B3-2/B3-3 (com b no lugar de Q). Transiente e Fig. 4.10: B4-1 a B4-4. **Q, semilargura e a aproximação lorentziana: 2.2-T3** |
| Moysés v2 Exemplos (p. 85) | circuito RLC ressonante, sintonia de rádio, seletividade, elétrons forçados pela luz, faixas de absorção, dispersão | B5-3 (rádio). Seletividade e Q: 2.2-T3. Absorção/dispersão da luz: fica para Física IV (a fala do B1-1 cita "elétron sacudido pela luz") |
| Moysés v2 §4.5 | balanço de energia, potência fornecida, regime estacionário | 2.2-T3 (aqui só a frase "o motor só dá energia" do B3-4, verificada) |
| Moysés v2 Problemas cap. 4 | P.1 (verificar 4.3.20), P.7 (força F₀ sen ωt do repouso), P.8 (força exponencial), P.10 (ω exato do pico de A e de ωA) | P.1 e P.10 estão dentro do vídeo (B2-3, B3-5); P.7 e P.8 para o 2.2-E1 |
| Sears v2 §13.8 | força propulsora, balanço do primo, joaninha, Eq. 13.46, Fig. 13.28 (família b = 0,2√(km) … 2,0√(km), b ≥ √(2km) sem pico), A → F_máx/k, pico ∝ 1/b, "ressonância e suas consequências": balanço, carro numa rotação, alto-falante barato, rádio, soldados na ponte, asa de avião, cão ofegante | B1-1, B3-2, B3-4, B5-3 (joaninha, asa (também fora da fala desde a v1.1) e cão ficam de fora para não poluir; podem entrar no E1 ou num curto) |
| Sears v2 13.63 | A₁ com b₁ em ω = √(k/m); amplitudes para 3b₁ e b₁/2 | 2.2-E1 (aplicação direta do A(ω₀) = F₀/bω₀ do B3-2) |
| Sears v2 §16.5 (ressonância e som) | curva de ressonância de um tubo | módulo 2.5/2.6 |

## 11. O que mudou da v1 para a v1.1 (refino do Gemini, filtrado em 2026-12-02)

A base continua sendo a v1. Do refino entrou só o que corrige erro ou soma; cada item foi conferido na física e na conta (`verifica_22t2_v1_1.py`, 8/8).

**Erros reais que o refino achou (corrigidos):**
1. Bancada em 1 u = 4 cm: o pico de 15,8 cm (3,95 u) atravessava o suporte e o cilindro. A correção do Gemini (1 u = 8 cm, ou 5 cm no H1) ainda colide, porque o pistão precisa de curso de ida e volta. Adotado **1 u = 12 cm** com bloco de 0,8 u e cilindro longo (−3 a 0), bloco em −5, medido sem colisão e livre da coluna (§5, item 42).
2. B3-4: "metade do tempo o motor empurra a favor e metade freia" estava errado (só vale longe da ressonância; a fração em que ele freia é |π/2 − δ|/π). Virou "em parte de cada volta".
3. B3-5: com b = 1,0√(km) o calombo era raso (1,15·D) e o pico caía na borda do eixo. Agora é **b = 0,7√(km)** (curva da própria família do Sears): pico de A em 0,869 ω₀, pico de ωA em ω₀, eixo A/D de 0,8 a 1,6.
4. Conta inteira e unidades: `C =` no B2-1.6; `(F₀/m)` mantido no limite do B2-3.3; `0,063 m/s = 6,3 cm/s` e `A(ω₀) = … = 0,158 m = 15,8 cm` (a v1 pulava a troca de unidade); `|C| → ∞`.
5. `𝒟(ω)` colidia com o D do curso da mão: virou `g(ω)`. E o pico ganhou a forma `√(ω₀² − 2γ²)`, com `ω_d = √(ω₀² − γ²)` ao lado (a oscilação livre tira um gama ao quadrado, o pico tira dois; ponte direta com o EP. 06).
6. "Quatro milésimos" (relativo) parecia contradizer a tela (6,325 − 6,299 = 0,026): virou "menos de meio por cento" (0,40 %).
7. Ficha: "prédio" trocado pelo carrinho de bebê que está na fala; `x_h` duplicado removido. Fala do B5-3: saiu a frase do avião/asa, que o §10 dizia estar fora. Digitação no B2-2 ("Quem a mola manda").
8. H1: o mostrador estava na ordem DEVAGAR, NO RITMO, RÁPIDO, diferente da fala; o amortecedor "invisível mas apagado a 40 %" virou "presente e discreto (30 %)". B1-1: saiu a terceira seta (resultante sem rótulo).

**Somas aceitas:** frase do 2º quadrante no B3-3 (com gatilho de palco novo B3-3.p2); "a parte livre entra com a mesma amplitude e sinal trocado" e "os sinais de menos se cancelam" no B2-3; "derivar e multiplicar por constante são operações lineares" no B1-2; ômega e ômega zero apresentados pelo nome (B1-1, B2-1); "tropa que precisa quebrar o passo" e "Tudo isso faz sentido" no R1 (o "é verdade" brigava com o "quase certa" do B3-5); "pouco mais de um terço" no B4-2; "vai e vem no volume" no lugar de "uóuóuó" (risco no ElevenLabs); seta dupla da borda no B5-2 no lugar da borda "desenrolada"; curva da máquina de lavar com patamar (excitação por massa desbalanceada, item 44); gatilhos B2-3.p3, B3-5.p1 e B3-5.7; tags `[thoughtful, emphatic]` em seis conceitos-chave, `[short pause]` em quatro viradas e `[excited]` no triângulo do B3-1 (todas na lista validada do `roteiro_voz_elevenlabs_v4.md`).

**Não aceito:** o texto corrido do Gemini no lugar do meu (regra do refino); a bancada em 8 cm ou 5 cm (colide); "como se a mola e a massa cuidassem uma da outra" e "primeiro cheque do ensino médio está pago" (imagens que confundem); a nova CTA ("manda para aquele amigo…" já estava na v1).

**Números:** 3.104 palavras ≈ 17:15 de fala (v1: 3.009 ≈ 16:43), 112 gatilhos na fala, todos os intervalos entre 5 e 40 palavras.

**Quadros-alvo v1.1** (`quadros_alvo_v1_1/`, 23 + folha): todos refeitos com a bancada em 12 cm/u, **todas as origens de gráfico em cruzamento inteiro** (lição da avaliação do preview do EP. 06), H1 devagar/rápido já no estacionário, B3-5 com b = 0,7√(km), B4-2 com três cores e rótulos na ponta, B5-1 com patamar e B5-2 com a seta dupla. Onde a §5 e os alvos divergirem numa posição, vale o alvo (lista no handoff v1, §4.1).
