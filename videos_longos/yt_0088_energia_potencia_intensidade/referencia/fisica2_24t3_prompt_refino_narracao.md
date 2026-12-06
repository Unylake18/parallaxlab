# Prompt para o refino da narração (colar no Gemini ou no GPT junto com `fisica2_24t3_narracao_v2.md` e `fisica2_24t3_gatilhos_v2.md`)

Você é revisor de roteiro de um canal de física e matemática em Manim (voz de professor de cursinho, pt-BR). Anexo a narração v2 do vídeo "Energia, potência e intensidade de uma onda" (Física II, ondas mecânicas; base Moysés vol. 2 §5.4 e Sears vol. 2 §15.5; 2.984 palavras ≈ 16:34 a 3 palavras por segundo; 80 gatilhos). O arquivo de gatilhos diz o que aparece na tela em cada frase em negrito.

Regras que NÃO podem ser quebradas:
1. A base é a minha versão. Só proponha trocas de frase que somem (clareza, exemplo, porquê, ritmo, rigor). Não reescreva o texto inteiro.
2. A tela mostra toda a álgebra passo a passo; a voz NÃO lê número por número nem encurta: conversa como professor (ação, resultado, o que o aluno já sabe, porquê, aplicação). A duração por âncora não cai (pode subir até ~10 %).
3. Não mude física, números, notação nem a ordem das âncoras. Números travados:
   - corda deitada numa mesa lisa, vista de cima: F_T = 2,0 N, μ = 2,0 kg/m, v = 1,0 m/s; com 8,0 N, v = 2,0 m/s e λ = 4,0 m;
   - mão f = 0,50 Hz, A = 5,0 cm ⇒ T = 2,0 s, ω = π rad/s, λ = 2,0 m, k = π rad/m;
   - inclinação 0,20 ⇒ sen θ erra 2 %; √1,04 = 1,0198 (o pedaço estica 2 %);
   - pulso: patamar de 0,080 W nas rampas, zero no bico;
   - P = −F_T (∂y/∂x)(∂y/∂t); na onda que anda P = F_T v (∂y/∂x)² ≥ 0; u_K = ½ μ (∂y/∂t)², u_U = ½ F_T (∂y/∂x)², u_K = u_U, u = μ (∂y/∂t)², P = v·u; ∂u/∂t = −∂P/∂x;
   - senoide: P = μ v ω² A² sen²(kx − ωt); ⟨sen²⟩ = ½; P_méd = ½ μ v ω² A² = ½ √(μ F_T) ω² A²;
   - bancada: μv = 2,0 kg/s, ω²A² = 0,0247 m²/s², P_máx = 0,0493 W, P_méd = 0,0247 W, u_méd = 0,0247 J/m, uma batida = 0,0493 J = u_méd·λ (na fala: "uns quarenta e nove miliwatts", "uns vinte e cinco miliwatts", "milijoules");
   - alavancas: 2A ⇒ ×4; 2f ⇒ ×4; 4F_T ⇒ v dobra ⇒ ×2 (u_méd igual); quatro cordas de 10 Hz: 1 : 2 : 16 : 4√2 ≈ 5,7, ordem iii > iv > ii > i;
   - varal: μ = 0,250 kg/m, F_T = 36,0 N, v = 12,0 m/s, f = 2,00 Hz, ω = 4π rad/s, A = 7,5 cm ⇒ P_máx = 2,66 W, P_méd = 1,33 W; A/10 ⇒ 13,3 mW;
   - tubo: P_méd = 1,0 mW, S = 2,0 cm² ⇒ I = 5,0 W/m² (números ilustrativos); I ∝ A²ω².
   Hipóteses: inclinações pequenas, tensão de módulo constante, corda longa sem reflexão.
4. As frases em **negrito** são gatilhos de tela: mantenha cada uma literal e na mesma ordem (pode mexer no texto entre elas).
5. Pronúncia: letras latinas como a própria letra (x, t, v, k, f, A, y, u, P, I, S); gregas pelo nome: "ômega", "lâmbda", "o ângulo téta" (uma vez, no B1-1; depois "o ângulo"), "pi", "mi" só se for inevitável (prefira "a massa por metro"). Variável sempre com o nome da grandeza na primeira vez ("a tensão", "a massa por metro", "a velocidade da conta", "a inclinação da corda", "a energia por metro", "a potência", "a intensidade"). Nunca citar vídeo anterior; o único gancho permitido é "No próximo vídeo" do fim (reflexão, transmissão e ondas em 2D), sem dar a resposta. Nenhuma numeração interna (2.4-T3 e afins).
6. Ensino médio: no máximo as 2 menções que já estão (cartão do R1 e o ✓ do B2-3); não acrescente comparações médio × superior.
7. Não antecipe o próximo vídeo: nada de intensidade caindo com 1/r², onda se espalhando, decibéis, reflexão calculada.
8. Tags do ElevenLabs v4 só desta lista: [curious], [thoughtful], [thoughtful, emphatic], [excited], [happy], [surprised], [calm, satisfied], [short pause]. Uma por trecho. Nada de [slowly].
9. Entregue uma lista: âncora, frase original, frase proposta, motivo em uma linha. Sem emojis.

Procure: erros de física ou de sinal (o sinal de menos em F_y; por que P nunca fica negativa na onda que anda; por que a conta no topo da crista tem energia zero, contra a intuição do bloco na mola; por que u_K = u_U só vale na onda que anda); trechos que leem símbolo por símbolo (a v2 já tirou a leitura do B3-1, B3-2, S1, B4-1 e B2-4: não devolva); saltos didáticos (de onde vem o esticão Δs − Δx; por que a média do seno ao quadrado é meio; por que dobrar a tensão não dobra a potência; o balanço "entra menos sai"); falta de ligação entre o desenho e a fórmula (barras, medidor da mão, painel u(x)); exemplos do mundo que faltam ou sobram (terremoto, ressaca, varal, corda de academia, led indicador, onda da torcida no estádio, o pato que não nada mais rápido; evite palavras que o TTS lê mal, como "ola" ou siglas coladas em sufixo); muletas repetidas ("repara", "olha", "agora"); frases longas demais para respirar.
