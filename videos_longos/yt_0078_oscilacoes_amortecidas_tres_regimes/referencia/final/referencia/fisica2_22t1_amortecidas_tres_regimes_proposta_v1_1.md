# Proposta v1.1 · Física II 2.2-T1 · Oscilações amortecidas: os três regimes
**yt_0078 · FÍSICA II · EP. 06** (provisório; combinado com a thread do 2.2-T2, que fica com yt_0079 · EP. 07; último em uso no repositório: yt_0077) · Atlas F2-2.2-T1 · teoria · 15–20 min · 2026-12-01

Padrão: `pautas/fisica2_padrao/PADRAO_fisica2_oscilacoes_ondas_v1.md` (aprovado 2026-11-28). Molde de forma: EP. 04 (`pautas/fisica2_21t4/fisica2_21t4_pequenas_oscilacoes_proposta_v1_2.md`), com as lições dos previews dele já embutidas (palco no 1º gatilho, texto ≥ 18 px a 1080p, curvas nunca cortadas na borda, rótulo ≥ 12 px de qualquer traço, selo fixo em y = +3,05, nada abaixo de y = −3,6 u). Gancho curto + bem-vindos + retomada de 1 frase + ponte do ensino médio. Fundo 43 "fio de luz" parado, retícula de 1 u = 120 px com origem no centro, desenho à esquerda e conta à direita.

Base (conferida nos PDFs de `docs\livros` em 2026-12-01, ver §10):
- **Moysés, *Curso de Física Básica* vol. 2, 5ª ed., cap. 4, §4.1 Oscilações amortecidas** (p. 71–73: força −ρẋ, ω₀² = k/m, γ = ρ/m, solução exponencial complexa, equação característica, raízes, subcrítico, ajuste das condições iniciais (4.1.13)) e **§4.2 Discussão dos resultados** (p. 73–77: (a) subcrítico, envoltória, "período" τ = 2π/ω, balanço de energia dE/dt = −ρẋ², energia média e^{−γt}, tempo de decaimento, fator de mérito Q; (b) supercrítico, duas exponenciais decrescentes, a lenta domina; (c) crítico, limite β → 0 que dá t e^{−γt/2}, Fig. 4.5 "o crítico é o que volta mais rápido", galvanômetros e balanças de precisão). **Problemas do cap. 4** (p. 94–95): P.1 (verificar o crítico), P.2 (Q = 10), P.3 (decremento logarítmico), P.4 (crítico com impulso), P.5 e P.6 (atrito viscoso sem mola).
- **Sears e Zemansky (Young & Freedman), *Física Universitária* vol. 2, 14ª ed., cap. 13, §13.7 Oscilações amortecidas** (p. 64–66: sino que para sozinho, relógio de pêndulo, F = −bv, Eq. 13.41–13.45, Fig. 13.26 com b = 0,1√(km) e 0,4√(km), b = 2√(km), superamortecimento "volta mais lentamente que no crítico", amortecedor do carro (Fig. 13.27) "criticamente amortecido ou ligeiramente subamortecido", suspensão superamortecida e a segunda saliência, diapasão e violão, energia dE/dt = −bv², análogo elétrico; Teste de compreensão: o nariz do avião), **Exemplo 13.6** (carro de 1.100 kg, k = 3,5·10⁴ N/m, T = 1,11 s, "o propósito dos amortecedores", p. 57) e **exercícios 13.59–13.62** (p. 77).
- **Feynman, *Lições* vol. 1, cap. 24, §24.2** (consulta: a amplitude cai com metade da rapidez da energia, porque a energia vai com o quadrado; o circuito elétrico como análogo).

Pacote:
- este arquivo: decisões, questão e solução verificada, fio, definição ↔ figura, storyboard âncora por âncora (Tela · Coluna · Fala com gatilhos em **negrito**), ficha, QA, verificação, pontos para o Kaio e cobertura dos livros;
- `verificacao/verifica_22t1.py` + `saida.txt`: sympy + scipy (as três soluções substituídas na EDO, condições iniciais, limites β → 0 e γ → 0, simulação numérica da corrida, faixa de 1 %, energia média, decremento medido em picos simulados, carro), **50/50 OK**;
- `quadros_alvo_v1_1/` (gerador `qa22t1.py`, 24 quadros + folha de contato).

Fase: **proposta v1.1** (refino do Gemini filtrado, §11) + quadros-alvo v1.1 + HANDOFF v1 do preview silencioso. Sem voz: a voz só vem no handoff final, depois do preview aprovado.

---

## 1. Decisões

| Tema | Decisão |
|---|---|
| Ideia única | **"Uma força que freia proporcional à velocidade transforma o MHS numa corrida entre duas taxas: a taxa de amortecimento γ = b/2m e a frequência natural ω₀. Quem ganha decide tudo: γ < ω₀ oscila apagando (subcrítico), γ > ω₀ escorre sem oscilar (supercrítico), γ = ω₀ é a fronteira, o jeito mais rápido de voltar sem passar (crítico)."** As três respostas saem do sinal de um único discriminante, γ² − ω₀² |
| Gancho de entrada | Três bancadas iguais (bloco de 0,50 kg, mola de 20 N/m), cada bloco preso a um pistão mergulhado num cilindro: **água, óleo, mel**. Os três puxados 10 cm e soltos juntos. Pergunta no topo: **`QUAL DELES PARA PRIMEIRO?`** Água passa direto e balança; mel escorre devagar; óleo volta e fica. A resposta (o óleo, 1,05 s, contra 5,7 s do mel e 11,5 s da água) não é dita no H1: é paga no B4-3 |
| Aparato (padrão §3) | A bancada do módulo 2.1 (massa–mola horizontal) **ganha o amortecedor**: pistão furado dentro de um cilindro de líquido, preso ao bloco do lado oposto à mola. É o aparato que atravessa o vídeo; no S2 o mesmo pistão ganha um motor (gancho do 2.2-T2) |
| Divisão com o 2.2-T2 (combinada por mensagem em 2026-12-01) | **T1:** força viscosa, EDO, energia dE/dt = −bv², equação característica, os três regimes com condições iniciais, envoltória, ω_d < ω₀, tempo de decaimento da amplitude (1/γ) e da energia (1/2γ), decremento logarítmico, corrida dos três, o amortecedor do carro, espiral de fase 3D, mapa das raízes. **Não entra:** força externa, ressonância, transiente (o T2 usa a solução homogênea daqui), e o **fator Q** (o atlas põe Q, largura e potência no 2.2-T3; aqui só a frase "quantas oscilações cabem nesse tempo vira uma nota de qualidade, que a gente vê no módulo"). O T2 não repete o amortecedor do carro |
| Notação (padrão §2, combinada com o T2) | `m ẍ + b ẋ + k x = 0`; **γ = b/2m** e **ω₀ = √(k/m)**; `ẍ + 2γ ẋ + ω₀² x = 0`; raízes `r = −γ ± √(γ² − ω₀²)`; subcrítico `ω_d = √(ω₀² − γ²)`; supercrítico `β = √(γ² − ω₀²)`. O Moysés escreve com γ_Moysés = b/m (expoente −γt/2); a ficha registra a conversão, a tela nunca mostra as duas |
| Cores | x, x₀, A laranja `#D2823A`; v, ẋ, ω₀, ω_d, T, τ violeta `#9C8CFF`; a, ẍ verde `#3FE08B`; **b, γ, β, F_b (força do amortecedor), P_diss, E_diss HEAT `#FF5A36`** (F_b em HEAT, e não no azul das forças, é escolha intencional: separa a força do amortecedor da força da mola no mesmo bloco); k azul-gelo `#9CC7FF`; m rosa `#FF7EB6`; F_mola azul `#5AA2FF`; K ciano `#35D9FF`; U magenta `#EA63FF`; E branco; φ âmbar `#FFC24D`; r, δ, números, operadores, `e`, `t`, `d` brancos; corpos aço `#7A8696`; líquidos: água `#6FA8B8`, óleo `#C9A24A`, mel `#D98B2B` (só nos cilindros, com 35 % de opacidade) |
| Ponte ensino médio → superior | **Passo 1 (R1):** cartão `COMO VOCÊ VIU NO ENSINO MÉDIO` com `COM ATRITO, A AMPLITUDE DIMINUI`, `A ENERGIA MECÂNICA NÃO SE CONSERVA`, `O AMORTECEDOR TIRA O BALANÇO DO CARRO`. **Passo 2:** ✓ turquesa na linha 2 no B1-3 (dE/dt = −bv²), na linha 1 no B3-1 (envoltória) e na linha 3 no B4-4 (crítico de propósito). **Slot fixo do mini-cartão:** canto superior direito, abaixo da marca d'água (caixa x de 4,4 a 7,6, y de 2,15 a 3,15; texto 11–12 px só no mini-cartão), entra no gatilho do ✓, fica ~3,5 s e sai em FadeOut; nunca sobre linha da coluna (a coluna dessas âncoras começa em y = 1,75). **Passo 3:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05) no B2-2 (três regimes de uma equação só), B3-2 (a frequência também muda), B4-3 (mais freio pode ser mais lento) e B5-2 (o mapa das raízes) |
| Retomada | Uma frase, sem citar vídeo: "até aqui, o bloco na mola oscilava para sempre, com a mesma amplitude; no mundo real, tudo que balança para", com `ẍ + ω₀² x = 0` na tela por 4 s e o bloco oscilando sem fim ao lado |
| Hipóteses | força de amortecimento linear na velocidade (fluido viscoso, velocidades pequenas; Moysés §4.1); m, k, b constantes; uma dimensão; mola ideal; bloco sem atrito com o trilho. A fala avisa uma vez que o atrito seco (força constante) é outro modelo, que não entra aqui |
| Conta inteira | EDO dividida por m com γ = b/2m escrito; dE/dt com a regra da cadeia e a substituição de mẍ; chute e^{rt} com as duas derivadas e o e^{rt} colocado em evidência e cancelado; Bhaskara com o 4 saindo da raiz; Euler numa linha; condições iniciais com x(0) e v(0) escritos; limite β → 0; números da bancada substituídos antes do resultado; tempo do crítico pela equação (1 + ω₀t)e^{−ω₀t} = 0,01; carro com √(km) |
| 3D | **Uma cena Three.js aprovada no padrão para este vídeo: a espiral de fase (x, v, t)**. No B5-1 a câmera trabalha: de lado ela mostra x(t) (a curva que o aluno já viu no gráfico); gira 90° e, olhando ao longo do eixo do tempo, a mesma curva vira a espiral no plano (x, v); três tubos (subcrítico em funil espiral, crítico e supercrítico entrando direto na origem). Aparatos 2D (bancadas, pistões, carro) como camada Three.js ortográfica por quadro, **exceção consolidada desde o EP. 03–04** (o `padrao_video_longo.md` ainda diz massa–mola em Manim 2D; vale a camada ortográfica da série); setas, rótulos, gráficos e contas são Manim |
| `solido_3d:` | `nenhum do arsenal Blender; espiral de fase é geometria nova em Three.js (tubo ao longo de (x(t), v(t)/ω₀, t) nos três regimes)` |
| Gancho do próximo | S2: o pistão do amortecedor ganha um motor que empurra o bloco num ritmo fixo. Pergunta `E SE ALGUÉM EMPURRAR?` e cartão `PRÓXIMO VÍDEO: OSCILADOR FORÇADO`. Combinado com a thread do 2.2-T2 |

## 2. Questão e solução verificada

**Questão.** Um bloco de massa m numa mola de constante k está preso a um pistão que se move num líquido viscoso, que aplica a força −bv. Deslocado e solto, como ele volta ao equilíbrio? Quantos jeitos diferentes existem, do que depende qual acontece, qual é o mais rápido, e quanto da energia sobra com o tempo?

**Solução.**

1. **Força viscosa.** `F_b = −b v` (Sears 13.40; Moysés 4.1.1 com ρ = b). Oposta à velocidade; proporcional a v para fluido viscoso em velocidades pequenas. `[b] = N/(m/s) = kg/s`. ✔
2. **Equação do movimento.** `m ẍ = −k x − b ẋ` ⇒ dividindo por m: `ẍ + (b/m) ẋ + (k/m) x = 0` ⇒ **`ẍ + 2γ ẋ + ω₀² x = 0`**, `γ = b/2m`, `ω₀² = k/m`. `[γ] = 1/s`: γ e ω₀ são duas taxas, comparáveis entre si. ✔ (sympy)
3. **Energia.** `E = ½ m ẋ² + ½ k x²` ⇒ `dE/dt = m ẋ ẍ + k x ẋ = ẋ (m ẍ + k x) = ẋ(−b ẋ)` ⇒ **`dE/dt = −b v² ≤ 0`** (Sears 13.45; Moysés 4.2.2). É a potência da força do amortecedor (força × velocidade). Zera nos pontos de volta (v = 0): o gráfico de E(t) é uma escada que desce com degraus planos nos extremos. ✔ (sympy; numérico: P ≤ 0 e zera nos pontos de volta)
4. **Chute exponencial.** `x = e^{rt}` ⇒ `ẋ = r e^{rt}`, `ẍ = r² e^{rt}` ⇒ `e^{rt}(r² + 2γ r + ω₀²) = 0` ⇒ como e^{rt} nunca é zero: **`r² + 2γ r + ω₀² = 0`** (equação característica, Moysés 4.1.5). ✔ Soma das raízes −2γ, produto ω₀². ✔
5. **Bhaskara.** `r = (−2γ ± √(4γ² − 4ω₀²))/2 = −γ ± √(γ² − ω₀²)` (Moysés 4.1.6 com γ dele = 2γ daqui). ✔ O sinal de `γ² − ω₀²` decide: **γ < ω₀ subcrítico** (raiz de número negativo: oscila), **γ = ω₀ crítico** (raiz dupla), **γ > ω₀ supercrítico** (duas raízes reais negativas). Em termos de b: `b_c = 2√(km)` (Sears 13.44). ✔
6. **Subcrítico.** `r = −γ ± i ω_d`, `ω_d = √(ω₀² − γ²)`. Com Euler (`e^{iθ} = cos θ + i sen θ`) e tomando a parte real: **`x(t) = A e^{−γt} cos(ω_d t + φ)`** (Moysés 4.1.12; Sears 13.42). ✔ (sympy: substituído na EDO dá 0)
   - Envoltória `±A e^{−γt}`; a curva encosta nela perto dos picos (não exatamente neles, porque o fator que decai desloca o máximo: diferença desprezível para γ ≪ ω₀). ✔
   - **A frequência cai:** `ω_d < ω₀` e `ω_d² + γ² = ω₀²` (o ponto (γ, ω_d) anda num quarto de círculo de raio ω₀). ✔
   - Limite γ → 0: volta o MHS. ✔
7. **Condições iniciais.** `x(t) = e^{−γt}[x₀ cos ω_d t + ((v₀ + γ x₀)/ω_d) sen ω_d t]` (Moysés 4.1.13). Confere `x(0) = x₀` e `v(0) = −γ x₀ + ω_d·(v₀ + γx₀)/ω_d = v₀`. ✔ (sympy)
8. **Decaimento.** Amplitude cai a 1/e em **`τ = 1/γ`**. Energia (média num período, γ ≪ ω₀): `Ē = ½ k A² e^{−2γt}` ⇒ cai a 1/e em **`1/(2γ)`**: a energia some duas vezes mais depressa que a amplitude, porque vai com o quadrado (Moysés 4.2.8–4.2.9; Feynman 24.2). ✔ (numérico: Ē(5 s)/Ē(0) = 0,01832 = e^{−4})
9. **Decremento logarítmico (Moysés P.3).** Picos consecutivos separados por `T_d = 2π/ω_d`: `x_{n+1}/x_n = e^{−γT_d}` ⇒ **`δ = ln(x_n/x_{n+1}) = γ T_d`**. Mede-se γ com uma régua e um cronômetro. Amplitude cai à metade em `ln 2/δ` períodos. ✔ (numérico: razão dos picos simulados 0,6715 = e^{−0,398})
10. **Supercrítico.** `β = √(γ² − ω₀²) < γ` ⇒ `r₁ = −(γ − β)`, `r₂ = −(γ + β)`, ambas negativas: **`x = C₁ e^{−(γ−β)t} + C₂ e^{−(γ+β)t}`**, soma de duas exponenciais que decaem (Moysés 4.2.15–16; Sears "C₁e^{−a₁t} + C₂e^{−a₂t}"). ✔ `C₁ = (v₀ + (γ+β)x₀)/2β`, `C₂ = −(v₀ + (γ−β)x₀)/2β`. ✔ A rápida some logo; quem manda no fim é a lenta, `γ − β`. Para γ ≫ ω₀: **`γ − β ≈ ω₀²/(2γ)`**: quanto mais freio, mais lenta a volta (o mel). ✔
11. **Crítico.** β = 0: as duas exponenciais viram uma só; falta uma solução. Moysés: `(e^{βt} − e^{−βt})/2β → t` quando β → 0 ⇒ `t e^{−γt}` também é solução. **`x(t) = (x₀ + (v₀ + γ x₀) t) e^{−γt}`**, γ = ω₀. ✔ (sympy: EDO, x(0), v(0), limite, e o subcrítico tende a ele quando ω_d → 0)
12. **Números da bancada.** m = 0,50 kg, k = 20 N/m ⇒ `ω₀ = √(20/0,50) = √40 = 6,32 rad/s`, `T₀ = 0,99 s`, `b_c = 2√(20·0,50) = 2√10 = 6,32 kg/s`. Como m = 0,50 kg, γ = b/2m = b (em s⁻¹). ✔
   - **Água** (b = 0,40 kg/s): `γ = 0,40 s⁻¹`, `ω_d = √(40 − 0,16) = 6,312 rad/s` (−0,2 %), `τ = 2,5 s`, `δ = 0,398` (cada pico 67 % do anterior; metade em 1,74 oscilação). ✔
   - **Óleo** (b = 6,32 kg/s = b_c): crítico, `x = 0,10 (1 + 6,32 t) e^{−6,32 t}` m. ✔
   - **Mel** (b = 25 kg/s): `γ = 25 s⁻¹`, `β = √(625 − 40) = 24,19 s⁻¹`, `r₁ = −0,81 s⁻¹`, `r₂ = −49,2 s⁻¹`; a lenta tem tempo 1/0,81 = 1,23 s; `ω₀²/2γ = 40/50 = 0,80 s⁻¹` (aproximação a 1,6 %). ✔
13. **A corrida (paga o gancho).** x₀ = 10 cm, v₀ = 0; "parou" = ficou de vez a menos de 1 mm (1 % de x₀). Integração numérica: **água 11,5 s, óleo 1,05 s, mel 5,7 s**. A água chega primeiro no zero (0,26 s), mas passa direto. O crítico pela equação `(1 + ω₀t) e^{−ω₀t} = 0,01` ⇒ `t = 1,05 s`. ✔ Crítico e supercrítico com v₀ = 0 nunca cruzam o zero. ✔
   - **Nuance (Sears: "criticamente amortecido ou ligeiramente subamortecido"):** se for aceito passar do zero por menos de 1 mm, o mais rápido é **b ≈ 0,83 b_c**: passa 1 % e volta, **0,66 s**, 37 % mais rápido que o crítico. O crítico é o mais rápido **sem passar do zero**. ✔ (otimização numérica)
14. **O carro (Sears Ex. 13.6).** m = 1.100 kg (carro + pessoa), k = 3,5·10⁴ N/m: `ω₀ = 5,64 rad/s`, `T₀ = 1,11 s`; **`b_c = 2√(3,5·10⁴ · 1.100) = 1,24·10⁴ kg/s`**. Amortecedor gasto: subcrítico, o carro quica. Amortecedor duro demais: supercrítico, a mola ainda está comprimida quando chega a segunda lombada (Sears). Projeto: crítico ou um pouco abaixo. ✔ Outros críticos de propósito: ponteiro de galvanômetro e balança de precisão (Moysés), mola de porta. Subcrítico de propósito: diapasão, corda de violão, sino (Sears). Nariz do avião depois de uma rajada: subcrítico (Sears, Teste 13.7).
15. **Espiral de fase.** No subcrítico, `(x, (v + γx)/ω_d)` gira com ω_d e o raio cai como `e^{−γt}`: no plano (x, v) a trajetória é uma espiral que entra na origem; empilhando no tempo, vira um funil (hélice do MHS que encolhe). Crítico e supercrítico: a trajetória entra na origem sem dar volta. ✔
16. **Mapa das raízes.** Para γ de 0 a ω₀, as duas raízes andam sobre o círculo |r| = ω₀ (parte real −γ = quanto apaga; parte imaginária ±ω_d = quanto oscila); em γ = ω₀ colidem em −ω₀; acima, separam-se no eixo real, uma para −∞ e outra para 0 (produto fixo ω₀²): a que vai para 0 é a do mel. ✔ (numérico)

## 3. O fio do vídeo (21 âncoras)

| Âncora | Ideia | Palavras | Tempo |
|---|---|---|---|
| H1 | gancho: água, óleo, mel; qual para primeiro? | 111 | 0:37 |
| A1 | bem-vindos, EP. 06, título, retomada | 86 | 0:29 |
| R1 | ponte: amplitude diminui, energia não se conserva, amortecedor | 92 | 0:31 |
| B1-1 | a força do amortecedor: −b v | 208 | 1:09 |
| B1-2 | a equação: duas taxas, γ e ω₀ | 223 | 1:14 |
| B1-3 | a energia escorre: dE/dt = −b v² (✓) | 215 | 1:12 |
| B2-1 | o chute exponencial e a equação característica | 177 | 0:59 |
| B2-2 | Bhaskara: um discriminante, três regimes (selo) | 214 | 1:11 |
| B3-1 | subcrítico: cosseno dentro da envoltória (✓) | 199 | 1:06 |
| B3-2 | a frequência também cai: o quarto de círculo (selo) | 192 | 1:04 |
| B3-3 | condições iniciais | 173 | 0:58 |
| B3-4 | tempo de decaimento: amplitude e energia | 176 | 0:59 |
| B3-5 | decremento logarítmico: medir γ com régua | 198 | 1:06 |
| B4-1 | supercrítico: duas exponenciais, a lenta manda | 228 | 1:16 |
| B4-2 | crítico: a raiz dupla e o t e^{−γt} | 191 | 1:04 |
| B4-3 | a corrida: quem para primeiro (paga o gancho; selo) | 219 | 1:13 |
| B4-4 | o carro: crítico de propósito (✓) | 213 | 1:11 |
| B5-1 | espiral de fase (Three.js) | 181 | 1:00 |
| B5-2 | o mapa das raízes (selo) | 207 | 1:09 |
| S1 | síntese | 124 | 0:41 |
| S2 | CTA + gancho do 2.2-T2 | 113 | 0:38 |
| **Total** | | **3.740** | **≈ 20:47** |

(Contagem por script da fala v1.1 do §5, sem as tags; 3 palavras/s; o render costuma sair ~1 min maior. 100 gatilhos (coluna + palco); intervalos entre gatilhos de 5 a 40 palavras; nenhuma letra solta na fala.)

## 4. Definição ↔ figura

| # | Definição ou resultado | Figura própria | Âncora |
|---|---|---|---|
| D1 | F_b = −b v | corte do amortecedor: cilindro com líquido, pistão furado preso ao bloco; setinhas finas do líquido passando pelos furos; seta v violeta no bloco e seta F_b HEAT oposta, com comprimento proporcional a v (cresce e zera com o vaivém) | B1-1 |
| D2 | ẍ + 2γẋ + ω₀²x = 0 | bancada com mola e amortecedor; sobre ela, as três forças (mola azul, amortecedor HEAT) e a etiqueta das duas taxas: γ sob o pistão, ω₀ sob a mola | B1-2 |
| D3 | dE/dt = −b v² | painel E(t) branco em escada (degraus planos nos extremos) com a barra K ciano + U magenta empilhada ao lado do bloco, encolhendo | B1-3 |
| D4 | equação característica | linha de conta na coluna + mini painel de e^{rt} para r < 0 (curva que decai) e r complexo (espiral desenrolada = cosseno que decai) | B2-1 |
| D5 | três regimes | árvore de três ramos saindo do discriminante γ² − ω₀², cada ramo com o seu mini x(t) | B2-2 |
| D6 | envoltória | gráfico x(t) laranja com as duas envoltórias ±A e^{−γt} tracejadas HEAT; bancada embaixo sincronizada | B3-1 |
| D7 | ω_d² + γ² = ω₀² | quarto de círculo de raio ω₀ (violeta); ponto (γ, ω_d) deslizando; catetos γ (HEAT) e ω_d (violeta) | B3-2 |
| D8 | x₀ e v₀ | duas curvas a partir do mesmo x₀: v₀ = 0 e v₀ > 0, tangentes iniciais marcadas | B3-3 |
| D9 | τ = 1/γ e 1/2γ | dois painéis empilhados: amplitude (laranja) e energia média (branca), com a marca 1/e em cada e a régua de tempo mostrando que a da energia é metade | B3-4 |
| D10 | decremento δ | gráfico com dois picos consecutivos e as alturas x_n, x_{n+1} marcadas com chaves laranja; régua do período T_d | B3-5 |
| D11 | supercrítico | x(t) como soma: as duas exponenciais (rápida, lenta) tracejadas e a soma cheia | B4-1 |
| D12 | crítico | x(t) crítico com a reta (x₀ + (v₀ + γx₀) t) e a exponencial e^{−γt} como dois fatores tracejados; produto cheio | B4-2 |
| D13 | a corrida | as três bancadas do H1 com os três x(t) no mesmo painel; faixa de ±1 mm (±1 %) cinza; três cronômetros | B4-3 |
| D14 | carro | silhueta lateral do carro sobre mola + amortecedor na roda; lombada; três respostas da carroceria | B4-4 |
| D15 | espiral de fase | Three.js: tubo (x, v/ω₀, t) em funil; câmera de lado → ao longo do eixo t | B5-1 |
| D16 | mapa das raízes | plano complexo (eixo real e imaginário), círculo de raio ω₀, as duas raízes como pontos HEAT/violeta andando com γ | B5-2 |

## 5. Storyboard âncora por âncora

Formato do EP. 01–04: **1 linha da coluna ↔ 1 gatilho em negrito**, na ordem; `[ensina]` = a voz explica; `[mecânica]` = a voz diz a ação e o resultado. Toda linha na caneta (glifo a glifo, traço finíssimo), no gatilho; termos com origem no desenho voam (`TransformFromCopy`); manipulação com `TransformByGlyphMap`. Fala: ω **"ômega"**, γ **"gama"**, β "beta", δ "delta", φ "phi"; sempre o nome da grandeza ("a constante de amortecimento", "a taxa de amortecimento", "a frequência natural", "a frequência amortecida", "a posição inicial", "a velocidade inicial"); nunca a letra solta.

**Coluna padrão:** alinhada à esquerda em x = +0,6 u, até x ≤ +7,6 u; linhas em y = 2,5; 1,75; 1,0; 0,25; −0,5; −1,25; −2,0; −2,75 (passo 0,75 u). Mais de 8 linhas: a coluna sobe e as de cima somem (ficam as últimas 3). **Painel padrão de gráfico:** à esquerda (x de −7 a −1), origem em cruzamento inteiro da retícula, sem grade própria; eixo t em 1 u = 0,5 s salvo indicação; x em 1 u = 5 cm. **Bancada padrão:** piso em y = −3,0, parede em x = −7,4, bloco 0,8 u, equilíbrio em x = −4,0, mola à esquerda, amortecedor à direita do bloco (cilindro de x = −3,0 a −1,4, haste do pistão saindo do bloco).

---

### H1 · qual deles para primeiro?
**Tela (camada Three.js ortográfica + Manim):** pergunta no topo `QUAL DELES PARA PRIMEIRO?` (branco, y = 3,05). Três bancadas empilhadas (pisos em y = 1,6; −0,4; −2,4), bloco 0,7 u, equilíbrio em x = −2, cilindros à direita com etiqueta pequena `ÁGUA`, `ÓLEO`, `MEL` (y do cilindro, x = +3,6, branco 18 px) e o líquido colorido translúcido. Linha vertical tracejada do equilíbrio atravessando as três. (1) Os três puxados 10 cm (1,2 u na tela) e travados por uma trava fina. (2) Solta: as três simulações reais da §2.13 em tempo real (água oscila e vai apagando, óleo volta e para, mel escorre); cada bloco deixa um rastro laranja de 0,5 s. Corta aos 2,1 s, antes de a resposta ficar óbvia, com os três congelados (água ainda balançando ±4,3 cm, mel ainda a 1,8 cm, óleo parado).
**Gatilho de palco:** H.p1 ("solta os três juntos") libera a trava.
**Coluna (centrada, y = −3,35, uma linha por vez; fora das bancadas):**
- H.1 `MESMO BLOCO, MESMA MOLA, MESMO PUXÃO` [ensina]
- H.2 `SÓ MUDA O LÍQUIDO` [ensina]
- H.3 `QUAL PARA PRIMEIRO?` [ensina]

**Fala:**
[curious] Olha essas três bancadas. **Mesmo bloco, mesma mola, e os três puxados exatamente os mesmos dez centímetros.** **A única diferença é o líquido** onde mergulha esse pistão preso no bloco: em cima água, no meio óleo, embaixo mel.
[curious] **Agora solta os três juntos.** A água passa direto, vai e volta, vai e volta. O mel mal se mexe, escorre bem devagarinho. E o óleo... volta e fica.
[thoughtful] **Então, qual deles para primeiro?** Se o mel freia muito mais, parece óbvio apostar nele. Mas quem chuta o mel vai se surpreender. E o mais bonito: os três obedecem à mesma equação. Muda um número só, e a natureza troca completamente de comportamento.

---

### A1 · bem-vindos e título
**Tela:** logo + `BEM-VINDOS AO PARALLAX LAB`; depois `FÍSICA II · EP. 06` (pequeno, turquesa) sobre `OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES` e `NESTE VÍDEO: COMO, E DE QUANTOS JEITOS, UMA OSCILAÇÃO PARA`. Some em ~3 s; o cabeçalho encolhe para o canto. Retomada: bancada sem amortecedor no centro (piso y = −1,0) com o bloco oscilando sem parar; `ẍ + ω₀² x = 0` em cima (y = 1,0, x em laranja, ω₀ violeta), por 4 s; o amortecedor entra encaixando no bloco no fim (prepara o B1-1).
**Coluna:**
- A.1 título + `NESTE VÍDEO: COMO, E DE QUANTOS JEITOS, UMA OSCILAÇÃO PARA`
- A.2 bancada + `ẍ + ω₀² x = 0`

**Fala:**
[happy] Bem-vindos ao Parallax Lab. **Hoje o assunto é o fim de toda oscilação: como ela para, e de quantos jeitos diferentes.**
[thoughtful] Até aqui, o bloco na mola oscilava para sempre, sempre com a mesma amplitude. **Aquela equação do movimento harmônico simples está aí na tela: só a mola puxando o bloco de volta, sem perda nenhuma.** Lindo no papel, mas no mundo real nada balança para sempre: o balanço para, o sino silencia, a corda do violão apaga. Hoje a gente coloca o freio nessa equação.

---

### R1 · como você viu no ensino médio
**Tela:** cartão `ENSINO MÉDIO` (borda GEO) com título `COMO VOCÊ VIU NO ENSINO MÉDIO`, centrado (x de −3,8 a 3,8, y de −1,5 a 2,5), três linhas, uma por gatilho, com desenhinho à esquerda de cada (curva que apaga, barra de energia diminuindo, rodinha de carro com mola). No 4º gatilho o selo `ENSINO SUPERIOR` (borda turquesa) com `COMO ELA DIMINUI? E POR QUE EXISTEM TRÊS JEITOS DE PARAR?`; o cartão encolhe para o canto superior direito (x ≈ 6,0, y ≈ 2,6, escala 0,45) e some antes do B1-1.
**Coluna (dentro do cartão):**
- R.1 `COM ATRITO, A AMPLITUDE DIMINUI` [ensina]
- R.2 `A ENERGIA MECÂNICA NÃO SE CONSERVA` [ensina]
- R.3 `O AMORTECEDOR TIRA O BALANÇO DO CARRO` [ensina]
- R.4 selo `ENSINO SUPERIOR`: `COMO ELA DIMINUI? E POR QUE EXISTEM TRÊS JEITOS DE PARAR?` [ensina]

**Fala:**
[thoughtful] No ensino médio essa história aparece em três frases soltas. **Com atrito, a amplitude vai diminuindo.**
[thoughtful] **Como o atrito trabalha contra o movimento, a energia mecânica não se conserva**: ela vai virando calor.
[thoughtful] **E o amortecedor do carro existe para a suspensão não ficar balançando** depois da lombada.
[curious] Tudo verdade. Só que ficam no ar as melhores perguntas: essa amplitude diminui como? Em linha reta, pela metade a cada volta? **E por que existem três jeitos completamente diferentes de parar, sendo que um deles é o que os engenheiros escolhem de propósito?**

---

### B1-1 · a força do amortecedor
**Tela:** limpa (retícula). Bancada padrão grande (escala 1,3, piso y = −2,4), com o amortecedor em corte: cilindro aço transparente com óleo, pistão com três furinhos, haste presa ao bloco. Zoom no pistão (caixa x de 0,8 a 4,6, y de −0,6 a 2,2, moldura turquesa fina): o óleo passando pelos furos (setinhas finas cor do líquido). O bloco vai e volta devagar; sobre ele a seta v violeta (y = piso + 2,5) e, no pistão, a seta F_b HEAT oposta, com comprimento proporcional a v (zera nos extremos, máxima no meio). No gatilho B1-1.4, gráfico pequeno F_b × v (x de −7 a −3, y de 0,5 a 2,5): reta pela origem com inclinação −b.
**Gatilho de palco:** B1-1.p1 ("o pistão tem furinhos") abre o zoom.
**Coluna:**
- B1-1.1 `F_b = −b v` (F_b e b HEAT, v violeta) [ensina]
- B1-1.2 `SINAL: SEMPRE CONTRA A VELOCIDADE` [ensina]
- B1-1.3 `b: CONSTANTE DE AMORTECIMENTO` [ensina]
- B1-1.4 `[b] = N/(m/s) = kg/s` [mecânica]
- B1-1.5 `VALE PARA FLUIDO VISCOSO E VELOCIDADE PEQUENA` [ensina]

**Fala:**
[thoughtful] Vamos abrir o amortecedor para ver o que acontece lá dentro. **Dentro do cilindro tem um líquido, e o pistão tem uns furinhos.** Quando o bloco anda, o pistão precisa empurrar o líquido através desses furos, e o líquido resiste.
[thoughtful] E resiste do jeito mais simples possível: **a força do amortecedor é proporcional à velocidade, com um sinal de menos na frente.**
[thoughtful] **Esse sinal de menos diz que ela aponta sempre contra o movimento:** o bloco vai para a direita, a força puxa para a esquerda; ele volta, ela inverte. Repara na seta: ela some lá na ponta, onde o bloco para por um instante, e é máxima bem no meio, onde ele passa mais rápido.
[thoughtful] **A constante de amortecimento mede o quanto o líquido segura.** Água segura pouco, mel segura muito.
[thoughtful] **E a unidade sai direto da fórmula: força dividida por velocidade**, que simplificando dá quilograma por segundo.
[thoughtful] **Esse modelo linear vale para fluido viscoso e velocidade pequena**, que é justamente o regime das pequenas oscilações. Em velocidade alta o escoamento vira turbulento e o arrasto passa a crescer com o quadrado da velocidade; e o atrito seco, de bloco arrastando na mesa, é outra história, com força constante. Aqui, o freio cresce juntinho com a velocidade.

---

### B1-2 · a equação: duas taxas
**Tela:** bancada padrão (escala 1, piso y = −3,0) com as duas forças: F_mola azul saindo do bloco para o equilíbrio (y = piso + 0,4) e F_b HEAT no pistão; sob a mola `k` azul-gelo, sob o pistão `b` HEAT, no bloco `m` rosa. No gatilho B1-2.5, duas etiquetas flutuam: sob a mola `ω₀` violeta, sob o pistão `γ` HEAT, e uma balança de dois pratos pequena (x = −4, y = 1,2) com γ num prato e ω₀ no outro (só o desenho, sem pender ainda).
**Coluna:**
- B1-2.1 `m ẍ = −k x − b ẋ` [mecânica]
- B1-2.2 `ẍ + (b/m) ẋ + (k/m) x = 0` [mecânica]
- B1-2.3 `γ = b / 2m` [ensina]
- B1-2.4 `ω₀² = k / m` [ensina]
- B1-2.5 `ẍ + 2γ ẋ + ω₀² x = 0` (TransformByGlyphMap a partir de B1-2.2) [ensina]
- B1-2.6 `[γ] = [ω₀] = 1/s` [ensina]

**Fala:**
[thoughtful] Agora vamos montar a segunda lei de Newton com as duas forças agindo juntas. **Massa vezes aceleração igual à força da mola, que puxa para o equilíbrio, somada à força do amortecedor, que vai contra a velocidade.**
[thoughtful] **Divide a equação inteira pela massa** e traz tudo para o mesmo lado. Aparecem duas frações, e cada uma delas ganha um nome próprio.
[thoughtful] **A constante de amortecimento dividida por duas vezes a massa a gente chama de gama, a taxa de amortecimento.** Esse dois no denominador parece estranho agora, mas guarda ele: daqui a pouco ele vai deixar a solução muito mais limpa.
[thoughtful] **E a constante da mola sobre a massa você já conhece: é ômega zero ao quadrado**, o quadrado da frequência natural, aquela que o bloco teria sem freio nenhum.
[thoughtful] **Pronto, essa é a equação do oscilador amortecido**: a aceleração, o termo do freio proporcional à velocidade e o termo da mola proporcional à posição, tudo somando zero.
[curious] Agora repara numa coisa linda: **gama e ômega zero têm exatamente a mesma unidade, um por segundo.** Os dois são taxas. Um mede quão rápido o freio come o movimento; o outro mede quão rápido a mola puxa o bloco de volta. Como têm a mesma unidade, dá para comparar um diretamente com o outro, e é essa disputa que vai decidir tudo neste vídeo.

---

### B1-3 · a energia escorre
**Tela:** bancada pequena embaixo (piso y = −3,0, escala 0,8) com água (subcrítico, γ = 0,40 s⁻¹) oscilando; ao lado do bloco, barra empilhada K ciano + U magenta (x = −0,6, base y = −3,0, altura máxima 2,0 u = 0,10 J). Painel E(t) à esquerda em cima (origem (−7, 0,2), t de 0 a 3 s em 1 u = 0,5 s, E de 0 a 0,10 J em 2,0 u): **escada** branca que desce com degraus planos nos instantes em que v = 0 (marcados com pontinhos laranja no topo de cada degrau), cursor sincronizado com a bancada. No gatilho B1-3.5, o mini-cartão ENSINO MÉDIO entra no slot fixo (§1) com ✓ na linha 2. Derivação toda em ẋ (sem misturar v), sem linha começando por `=`.
**Coluna:**
- B1-3.1 `E = ½ m ẋ² + ½ k x²` [mecânica]
- B1-3.2 `dE/dt = m ẋ ẍ + k x ẋ` [mecânica]
- B1-3.3 `dE/dt = ẋ (m ẍ + k x)` [mecânica]
- B1-3.4 `m ẍ + k x = −b ẋ` (voa da B1-2.1) [mecânica]
- B1-3.5 `dE/dt = −b ẋ² = −b v² ≤ 0` (✓ no cartão) [ensina]
- B1-3.6 `ZERA ONDE v = 0: A ESCADA` [ensina]

**Fala:**
[thoughtful] Para onde vai a energia desse movimento? **A energia mecânica total você já conhece: energia cinética do bloco mais energia potencial elástica da mola.**
[thoughtful] **Deriva no tempo, aplicando a regra da cadeia em cada termo**, como a gente faz sempre para ver a taxa de variação.
[thoughtful] **A velocidade aparece multiplicando os dois termos, então coloca a velocidade em evidência.**
[thoughtful] **E o que sobrou dentro do parêntese acabou de sair da segunda lei de Newton:** a parte da aceleração mais a da mola é exatamente a força do amortecedor.
[thoughtful, emphatic] **Resultado: a energia cai a uma taxa igual à constante de amortecimento vezes a velocidade ao quadrado.** Isso nada mais é do que a potência do freio, força vezes velocidade. E como a velocidade está ao quadrado, essa taxa nunca é positiva: o amortecedor só tira energia, nunca devolve. É aquilo que o ensino médio chamava de energia que não se conserva, agora com a taxa exata de quanto vira calor no líquido a cada instante.
[curious] **E olha o gráfico em cima: a energia não desce numa rampa lisa, ela desce em escada.** Nos extremos, onde o bloco inverte o sentido, a velocidade zera e a perda zera junto. Os degraus planos são exatamente os pontos de volta. O amortecedor só trabalha enquanto o bloco se mexe.

---

### B2-1 · o chute exponencial
**Tela:** coluna à direita; à esquerda, dois mini painéis empilhados (x de −7 a −1): em cima `r REAL, NEGATIVO` com e^{rt} decaindo (branco); embaixo `r COM PARTE IMAGINÁRIA` com um cosseno laranja que decai dentro de envoltória tracejada (aparece só no gatilho B2-1.6, como promessa).
**Coluna:**
- B2-1.1 `x = e^{r t}` [ensina]
- B2-1.2 `ẋ = r e^{r t}   ẍ = r² e^{r t}` [mecânica]
- B2-1.3 `r² e^{rt} + 2γ r e^{rt} + ω₀² e^{rt} = 0` [mecânica]
- B2-1.4 `e^{rt} (r² + 2γ r + ω₀²) = 0` [mecânica]
- B2-1.5 `r² + 2γ r + ω₀² = 0` (e^{rt} riscado por glyph map: `e^{rt} ≠ 0`) [ensina]
- B2-1.6 `EQUAÇÃO CARACTERÍSTICA` [ensina]

**Fala:**
[thoughtful] Como a gente resolve uma equação diferencial dessas? Truque clássico: procurar uma função que, quando você deriva, continua parecida com ela mesma. **E quem faz isso melhor do que ninguém é a exponencial**, com uma taxa ainda desconhecida multiplicando o tempo, esse expoente que aparece na tela.
[thoughtful] **A grande vantagem da exponencial é que cada derivada só derruba essa taxa para fora:** a primeira derivada puxa uma vez, a segunda puxa ao quadrado.
[thoughtful] **Substitui a posição e as duas derivadas na equação do movimento.**
[thoughtful] **Como a exponencial aparece em todos os termos, coloca ela em evidência.**
[thoughtful] **E uma exponencial nunca é zero, em instante nenhum, então quem tem que zerar é o parêntese.** Olha o milagre: uma equação diferencial virou uma equação do segundo grau comum, dessas que você resolve desde o nono ano.
[thoughtful] **Ela tem nome: equação característica.** Cada raiz dela representa um jeito possível de o sistema evoluir no tempo. Se a raiz for real e negativa, a exponencial só apaga suavemente. Se tiver parte imaginária, você vai ver que nasce uma oscilação lá dentro.

---

### B2-2 · um discriminante, três regimes
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` (y = +3,05) no gatilho B2-2.4. A coluna à direita faz a Bhaskara; à esquerda nasce a árvore (D5): caixa `γ² − ω₀²` (x = −4, y = 1,6) com três ramos descendo para três mini painéis x(t) (x centrados em −6,4, −4, −1,6; y = −1,6; 2,0 × 1,4 u cada): `< 0 SUBCRÍTICO` (cosseno que apaga), `= 0 CRÍTICO`, `> 0 SUPERCRÍTICO` (escorre devagar). Rótulos em 18 px.
**Coluna:**
- B2-2.1 `r = (−2γ ± √(4γ² − 4ω₀²)) / 2` [mecânica]
- B2-2.2 `r = −γ ± √(γ² − ω₀²)` [mecânica]
- B2-2.3 `γ² − ω₀²: QUEM GANHA A DISPUTA` [ensina]
- B2-2.4 `γ < ω₀ · γ = ω₀ · γ > ω₀` (os três ramos) [ensina]
- B2-2.5 `b_c = 2√(k m)` [mecânica]

**Fala:**
[thoughtful] **Aplica Bhaskara direto nessa equação do segundo grau.** Repara no que aparece dentro da raiz: um fator quatro multiplicando os dois termos.
[thoughtful] **O quatro sai da raiz como dois, e aí o numerador inteiro tem um dois que cancela com o dois de baixo.** Olha aquele dois do gama pagando a promessa: as raízes ficaram limpinhas, menos gama, mais ou menos a raiz da diferença dos quadrados.
[thoughtful, emphatic] **E agora a física inteira depende do sinal do que está lá dentro da raiz: gama ao quadrado menos ômega zero ao quadrado.** É o placar da disputa entre o freio e a mola.
[curious] **Três sinais possíveis, três regimes completamente diferentes.** Se o freio perde, a raiz é de número negativo e o bloco oscila apagando: é o subcrítico. Se o freio ganha, a raiz é real e o bloco escorre sem oscilar: é o supercrítico. E no empate exato, a raiz zera: é o amortecimento crítico. Isso o ensino médio não mostra: não é só o movimento ficando um pouco mais devagar; existe uma fronteira exata onde a natureza da solução muda.
[thoughtful] **Voltando para os parâmetros da bancada, esse empate acontece quando a constante de amortecimento vale duas vezes a raiz do produto da constante da mola pela massa.** Esse valor limite é o amortecimento crítico.

---

### B3-1 · subcrítico: o cosseno dentro da envoltória
**Tela:** painel grande x(t) à esquerda (origem (−7, 0,6), t de 0 a 6 s em 1 u = 1 s, x de −10 a +10 cm em ±1,6 u), curva da água (γ = 0,40 s⁻¹) desenhada junto com a bancada pequena embaixo (piso y = −3,0, a bancada da água do H1); envoltórias ±A e^{−γt} tracejadas HEAT nascendo no gatilho B3-1.5. Mini-cartão ENSINO MÉDIO no slot fixo (§1) com ✓ na linha 1 no gatilho B3-1.6.
**Coluna:**
- B3-1.1 `γ < ω₀ ⇒ γ² − ω₀² < 0` [ensina]
- B3-1.2 `r = −γ ± i ω_d` [mecânica]
- B3-1.3 `ω_d = √(ω₀² − γ²)` [ensina]
- B3-1.4 `e^{iθ} = cos θ + i sen θ` [ensina]
- B3-1.5 `x(t) = A e^{−γt} cos(ω_d t + φ)` [ensina]
- B3-1.6 `ENVOLTÓRIA: ±A e^{−γt}` [ensina]

**Fala:**
[thoughtful] Vamos olhar o primeiro caso, o da água: **o freio é fraco, gama é menor que ômega zero, então o que fica dentro da raiz é negativo.**
[thoughtful] **Raiz de número negativo traz a unidade imaginária:** a parte real continua sendo menos gama, e a parte imaginária ganha o nome de frequência amortecida.
[thoughtful] **Essa frequência amortecida é a raiz de ômega zero ao quadrado menos gama ao quadrado.** Guarda essa expressão, porque ela vai dar uma surpresa já já.
[curious] **E aqui entra a fórmula de Euler: a exponencial de um ângulo imaginário vira cosseno mais a unidade imaginária vezes seno.** Traduzindo para o movimento real: a parte imaginária da raiz faz o bloco oscilar, e a parte real faz a amplitude decair.
[thoughtful, emphatic] **Juntando as duas, a posição é um cosseno de verdade, multiplicado por uma exponencial decrescente**, com uma amplitude e uma fase ajustadas pelo começo do movimento.
[thoughtful] **Essas duas curvas tracejadas que abraçam o gráfico são a envoltória.** O cosseno fica preso entre elas, encostando perto de cada pico. E é assim que o ensino médio se completa: a amplitude não cai em linha reta, ela cai exponencialmente, perdendo sempre a mesma fração a cada intervalo igual de tempo.

---

### B3-2 · a frequência também cai
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no gatilho B3-2.1. À esquerda, quarto de círculo (D7): centro (−6, −2,0), raio 3,2 u = ω₀ (violeta), eixo horizontal `γ` HEAT e vertical `ω_d` violeta; ponto deslizando do topo (γ = 0, ω_d = ω₀) até o pé (γ = ω₀, ω_d = 0), com o triângulo retângulo desenhado (cateto γ HEAT, cateto ω_d violeta, hipotenusa ω₀). Marca fixa da água (γ = 0,40 s⁻¹ ⇒ ponto quase no topo, 0,2 % abaixo) e de Sears (γ = 0,2 ω₀ ⇒ 2 % abaixo).
**Coluna:**
- B3-2.1 `ω_d < ω₀` [ensina]
- B3-2.2 `ω_d² + γ² = ω₀²` [ensina]
- B3-2.3 `ÁGUA: ω_d = √(40 − 0,16) = 6,312 rad/s` [mecânica]
- B3-2.4 `ω₀ = 6,325 rad/s: 0,2 % MAIS LENTO` [mecânica]
- B3-2.5 `γ → ω₀ ⇒ ω_d → 0` [ensina]

**Fala:**
[curious] E tem um segundo efeito que o ensino médio nem menciona: **o freio não só derruba a amplitude, ele também deixa a oscilação mais lenta.** A frequência amortecida é sempre menor que a frequência natural.
[thoughtful] **E olha que geometria bonita sai daquela raiz: a frequência amortecida ao quadrado mais gama ao quadrado dá exatamente ômega zero ao quadrado.** É Pitágoras. Os dois são catetos de um triângulo retângulo de hipotenusa fixa, então conforme você aumenta o freio, o ponto vai escorregando por esse quarto de círculo.
[thoughtful] **Com os números da nossa bancada com água, a frequência cai só um fiozinho:** de seis vírgula trinta e dois e meio para seis vírgula trinta e um radianos por segundo.
[thoughtful] **A diferença é de apenas dois décimos de por cento.** Na prática, quando o freio é fraco, o ritmo quase não muda, e é por isso que um relógio de pêndulo bem feito quase não atrasa por causa do ar.
[thoughtful, emphatic] **Mas quando gama encosta em ômega zero, a frequência amortecida despenca até zero.** O período explode para o infinito: o bloco não consegue mais completar nenhuma volta. É a porta de saída do regime subcrítico.

---

### B3-3 · condições iniciais
**Tela:** painel x(t) (origem (−7, 0,6), t de 0 a 4 s em 1 u = 0,5 s, x ±10 cm em ±1,6 u) com duas curvas da água a partir do mesmo x₀ = 6 cm: v₀ = 0 (laranja cheio) e v₀ = +40 cm/s (laranja claro `#F2A65E`); em t = 0 duas tangentes curtas brancas mostrando as inclinações v₀.
**Coluna:**
- B3-3.1 `x = e^{−γt} [C₁ cos ω_d t + C₂ sen ω_d t]` [ensina]
- B3-3.2 `x(0) = C₁ = x₀` [mecânica]
- B3-3.3 `ẋ(0) = −γ C₁ + ω_d C₂ = v₀` [mecânica]
- B3-3.4 `C₂ = (v₀ + γ x₀) / ω_d` [mecânica]
- B3-3.5 `x(t) = e^{−γt} [x₀ cos ω_d t + ((v₀ + γx₀)/ω_d) sen ω_d t]` (quebra em duas sublinhas se passar de x = 7,6 u) [ensina]

**Fala:**
[thoughtful] Na prática, ninguém te entrega a amplitude e a fase prontas: te dizem de onde o bloco saiu e com que velocidade. **Para encaixar isso sem sofrimento, vale escrever a mesma solução separando cosseno e seno**, cada um com o seu coeficiente.
[thoughtful] **No instante inicial, a exponencial vale um, o cosseno vale um e o seno some: o primeiro coeficiente é direto a posição inicial.**
[thoughtful] **Agora deriva a posição e olha de novo o começo do movimento:** pela regra do produto aparecem dois termos, e a soma deles tem que bater com a velocidade inicial.
[thoughtful] **Isolando o segundo coeficiente, ele junta a velocidade inicial com o empurrão extra do amortecimento, dividido pela frequência amortecida.**
[thoughtful] **Pronto, a fórmula geral para qualquer partida.** Olha as duas curvas no gráfico: o mesmo bloco saindo da mesma posição, um solto parado e o outro recebendo um empurrãozinho. Eles começam com inclinações diferentes, mas os dois morrem dentro da mesma envoltória, exatamente no mesmo ritmo. Quem manda no decaimento é o aparelho, não o jeito que você soltou.

---

### B3-4 · tempo de decaimento: amplitude e energia
**Tela:** dois painéis empilhados à esquerda (D9), mesma escala de t (0 a 6 s, 1 u = 1 s, origem x = −7): em cima, a envoltória A₀ e^{−γt} laranja (origem y = 0,6, A = 1,6 u) com a marca `1/e` em t = 2,5 s; embaixo, a energia média Ē(t) = E₀ e^{−2γt} branca (origem y = −2,8, E₀ = 1,6 u) com a energia instantânea em escada fininha por baixo e a marca `1/e` em t = 1,25 s. Régua tracejada vertical ligando as duas marcas.
**Coluna:**
- B3-4.1 `A(t) = A₀ e^{−γt}` [ensina]
- B3-4.2 `τ = 1/γ` (τ violeta, γ HEAT) [ensina]
- B3-4.3 `ÁGUA: τ = 1/0,40 = 2,5 s` [mecânica]
- B3-4.4 `Ē ≈ ½ k A₀² e^{−2γt}` (média por ciclo, γ ≪ ω₀) [ensina]
- B3-4.5 `ENERGIA: 1/(2γ) = 1,25 s` [mecânica]

**Fala:**
[thoughtful] Quanto tempo leva para essa oscilação apagar? **A envoltória da amplitude cai exponencialmente, com gama vezes o tempo no expoente.** Como uma exponencial nunca zera de verdade, a gente mede pelo tempo que leva para sobrar uma fração fixa.
[thoughtful] **Esse tempo característico é um sobre gama:** é o tempo para a amplitude cair a um sobre o número de Euler, cerca de trinta e sete por cento do valor inicial.
[thoughtful] **Na bancada da água, essa divisão dá dois segundos e meio.**
[curious] Agora, e a energia? **Para amortecimento fraco, olhando a média em cada ciclo, a energia vai com o quadrado da amplitude, então o expoente dobra.**
[thoughtful, emphatic] **Por isso a energia some duas vezes mais depressa: em um segundo e vinte e cinco.** Esse fator dois pega muita gente de surpresa. Quando a amplitude ainda está em trinta e sete por cento, a energia já despencou para menos de catorze. É por isso que um sino parece silenciar antes de você parar de ver a vibração dele: o som que chega no seu ouvido acompanha a energia.

---

### B3-5 · decremento logarítmico: medir γ com régua
**Tela:** painel x(t) da água (como no B3-1, t de 0 a 6 s) com dois picos consecutivos destacados (1º e 2º máximos): chaves verticais laranja `x_n` e `x_{n+1}` do eixo até cada pico (picos reais, onde ẋ = 0: a razão e^{−γT_d} é exata entre eles, porque tg(ω_d t + φ) = −γ/ω_d se repete com passo 2π/ω_d, mesmo que o pico não caia no ponto de tangência com a envoltória); régua horizontal violeta `T_d` entre eles. No gatilho B3-5.5, contador de picos em cima do gráfico: `1 · 0,67 · 0,45 · 0,30 …`.
**Coluna:**
- B3-5.1 `x_{n+1} / x_n = e^{−γ T_d}` [ensina]
- B3-5.2 `δ = ln(x_n / x_{n+1}) = γ T_d` [ensina]
- B3-5.3 `ÁGUA: δ = 0,40 · 0,996 = 0,398` [mecânica]
- B3-5.4 `e^{−0,398} = 0,67` [mecânica]
- B3-5.5 `METADE EM ln 2 / δ = 1,7 OSCILAÇÃO` [mecânica]

**Fala:**
[curious] E se você só tiver o gráfico na mão, sem saber nada sobre o líquido? Dá para medir o amortecimento com uma régua e um cronômetro. **De um pico ao seguinte passa exatamente um período amortecido, então cada altura é a anterior multiplicada pelo mesmo fator exponencial.**
[thoughtful] **Tirando o logaritmo da razão entre dois picos seguidos, nasce o decremento logarítmico, chamado de delta:** ele é simplesmente gama vezes o período. Mediu dois picos e o tempo entre eles, você descobre gama na hora.
[thoughtful] **Na nossa água, a taxa de amortecimento vezes o período dá um decremento de quase zero vírgula quatro.**
[thoughtful] **Jogando esse valor na exponencial, a razão entre picos sai direto:** cada pico tem sessenta e sete por cento da altura do anterior, perdendo um terço do tamanho a cada volta.
[thoughtful] **Com o logaritmo de dois, a amplitude cai pela metade em menos de duas oscilações.** É exatamente assim que engenheiros medem o amortecimento de uma ponte, de um prédio ou de um diapasão: filma, mede dois picos e faz a conta. E quantas oscilações cabem antes de a energia se apagar vira uma nota de qualidade do oscilador, que a gente vai estudar ainda neste módulo.

---

### B4-1 · supercrítico: duas exponenciais, a lenta manda
**Tela:** painel x(t) do mel (origem (−7, −2,6), t de 0 a 6 s em 1 u = 1 s, x de 0 a 10 cm em 3,2 u). Duas exponenciais tracejadas: C₁e^{−0,81 t} (lenta, HEAT claro) e C₂e^{−49,2 t} (rápida, quase uma parede em t ≈ 0); a soma cheia laranja. Bancada do mel pequena no canto superior esquerdo (piso y = 1,4, escala 0,7).
**Coluna:**
- B4-1.1 `γ > ω₀:  β = √(γ² − ω₀²) < γ` [ensina]
- B4-1.2 `r₁ = −(γ − β)   r₂ = −(γ + β)` [mecânica]
- B4-1.3 `x = C₁ e^{−(γ−β)t} + C₂ e^{−(γ+β)t}` [ensina]
- B4-1.4 `MEL: β = √(625 − 40) = 24,19 s⁻¹` [mecânica]
- B4-1.5 `r₁ = −0,81 s⁻¹   r₂ = −49,2 s⁻¹` [mecânica]
- B4-1.6 `γ ≫ ω₀: γ − β ≈ ω₀² / 2γ` [ensina]

**Fala:**
[thoughtful] Agora vamos para o outro extremo, o do mel: **aqui o freio vence a disputa, gama é maior que ômega zero, e a raiz da diferença dos quadrados, que a gente chama de beta, é um número real, sempre menor que gama.**
[thoughtful] **Por isso as duas raízes continuam negativas:** uma mais perto de zero, menos gama mais beta, e outra bem mais negativa, menos gama menos beta.
[thoughtful] **A solução vira a soma de duas exponenciais decrescentes**, cada uma com a sua constante ajustada pela partida. Não aparece seno nem cosseno em lugar nenhum: o bloco não oscila.
[thoughtful] **No mel, a taxa de amortecimento é quase quatro vezes a frequência natural, então beta fica coladinho em gama**, como mostra a conta aí na tela.
[thoughtful] **Olha o abismo entre as duas raízes:** uma despenca a quase cinquenta por segundo, enquanto a outra fica arrastada, abaixo de um por segundo.
[curious] A exponencial rápida some num piscar de olhos; quem domina a curva quase o tempo todo é a lenta, que leva mais de um segundo só para cair a trinta e sete por cento. **E quando o freio é muito forte, essa taxa lenta encolhe para ômega zero ao quadrado sobre duas vezes gama.** Olha gama no denominador: quanto mais freio você coloca, mais devagar o bloco consegue voltar. O mel trava tanto que a mola quase não vence o líquido.

---

### B4-2 · crítico: a raiz dupla
**Tela:** painel x(t) do óleo (origem (−7, −2,6), t de 0 a 3 s em 1 u = 0,5 s, x de 0 a 10 cm em 3,2 u). Dois fatores tracejados: a reta `0,10 (1 + 6,32 t)` (branca fina, subindo) e a exponencial `e^{−6,32 t}` (HEAT); o produto cheio laranja. Bancada do óleo no canto superior esquerdo.
**Coluna:**
- B4-2.1 `γ = ω₀ ⇒ β = 0 ⇒ r = −γ (DUPLA)` [ensina]
- B4-2.2 `(e^{βt} − e^{−βt}) / 2β → t` (sublinha GEO: `EQUAÇÃO LINEAR: COMBINAÇÃO DE SOLUÇÕES É SOLUÇÃO`) [ensina]
- B4-2.3 `x = (C₁ + C₂ t) e^{−γt}` [ensina]
- B4-2.4 `x(t) = (x₀ + (v₀ + γx₀) t) e^{−γt}` [mecânica]
- B4-2.5 `ÓLEO: x = 0,10 (1 + 6,32 t) e^{−6,32 t}` [mecânica]

**Fala:**
[thoughtful] E exatamente no empate? **Beta zera e as duas raízes viram uma só, menos gama.** Só que uma equação de segunda ordem precisa de duas soluções independentes, para poder ajustar tanto a posição quanto a velocidade iniciais. Falta uma peça.
[curious] O jeito elegante de achar essa segunda solução é olhar o supercrítico bem pertinho do empate. Como a equação é linear, a diferença entre as duas exponenciais dividida por duas vezes beta continua sendo solução. **E quando beta vai para zero, essa razão converge exatamente para o próprio tempo.**
[thoughtful] **Então o tempo vezes a exponencial também resolve a equação, e a solução geral do crítico é uma função do primeiro grau multiplicada pela exponencial.**
[thoughtful] **Ajustando os dois coeficientes pela posição e pela velocidade iniciais, exatamente como fizemos antes, a fórmula fecha bonita aí na tela.**
[thoughtful] **Com os números do óleo, solto parado de dez centímetros, dá para ver os dois fatores em ação:** na frente, uma reta que começa em dez centímetros e tenta crescer; atrás, a exponencial que puxa tudo de volta para zero. E a exponencial sempre ganha. Solto parado, o bloco volta suave e nunca cruza o equilíbrio.

---

### B4-3 · a corrida: quem para primeiro
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no gatilho B4-3.5. Painel grande (origem (−7, −0,6), t de 0 a 12 s em 1 u = 1 s, x de −10 a +10 cm em ±2,0 u): os três x(t) do H1 juntos (água laranja claro, óleo laranja, mel laranja escuro `#B8692E`), faixa cinza translúcida de ±1 mm (**±0,02 u**, ±2,4 px a 1080p: invisível sem ampliação) e **lupa circular obrigatória** (×10, t de 0,4 a 1,4 s, x de −5 a +5 mm; círculo de raio 1,3 u em (−2,3, 1,6), ligada ao trecho por duas linhas finas GEO) e três cronômetros à direita do painel com os tempos em que cada curva entra de vez na faixa: `ÓLEO 1,05 s`, `MEL 5,7 s`, `ÁGUA 11,5 s`. Depois (B4-3.5), quarta curva turquesa fina: b = 0,83 b_c, passando 1 mm e voltando, `0,66 s`; o sobrepasso só é legível dentro da lupa. Ressalva para o QA: com um empurrão forte no sentido do equilíbrio, crítico e supercrítico podem cruzar o zero uma única vez; por isso a fala e a coluna dizem "solto parado".
**Coluna (à direita do painel, x = 0,6, só as três primeiras linhas visíveis por vez):**
- B4-3.1 `"PAROU" = DE VEZ A MENOS DE 1 mm` [ensina]
- B4-3.2 `(1 + ω₀ t) e^{−ω₀ t} = 0,01 ⇒ t = 1,05 s` [mecânica]
- B4-3.3 `ÓLEO 1,05 s · MEL 5,7 s · ÁGUA 11,5 s` [ensina]
- B4-3.4 `SOLTO PARADO, O CRÍTICO É O MAIS RÁPIDO SEM PASSAR DO ZERO` (quebra em duas sublinhas) [ensina]
- B4-3.5 `b = 0,83 b_c: PASSA 1 mm E VOLTA EM 0,66 s` [ensina]

**Fala:**
[curious] Agora sim, dá para pagar a pergunta lá do começo. **Primeiro, combinar o que significa parar: entrar de vez numa faixa bem estreita, de um milímetro em volta do equilíbrio.**
[thoughtful] **Para o óleo, dá para resolver na mão: a curva igual a um centésimo do deslocamento inicial crava pouco mais de um segundo.**
[short pause]
[excited] **E olha o placar da corrida: óleo em um vírgula zero cinco segundo, mel em quase seis, e água em onze e meio!** A água até chega primeiro no zero, em um quarto de segundo, mas passa direto e fica balançando. O mel nunca passa, mas se arrasta. Isso o ensino médio não mostra: mais freio não significa parar mais rápido. Passou do crítico, aumentar o freio só atrasa o retorno.
[thoughtful, emphatic] **Solto parado, o amortecimento crítico é o mais rápido de todos entre os que nunca passam do zero.** É a medida exata: freio forte o bastante para matar a oscilação, e nada além disso.
[curious] Agora dá uma olhada na lupa, porque tem um segredo que os engenheiros adoram. **Se você aceitar que o bloco passe um único milímetro do zero e volte, dá para ser ainda mais rápido: com oitenta e três por cento do crítico, ele estaciona em dois terços de segundo.** Por isso muita máquina real é projetada um tiquinho abaixo do crítico.

---

### B4-4 · o carro: crítico de propósito
**Tela:** silhueta lateral do carro (camada Three.js ortográfica, x de −7 a −0,5, y de −0,5 a 1,6), roda com mola (azul-gelo) e amortecedor (aço, com HEAT no líquido) desenhados por transparência; estrada com uma lombada em x = −3,5 (y = −2,0); o carro passa pela lombada três vezes, uma por regime, e, numa faixa dedicada à direita embaixo (x de 0,6 a 7,4, y de −3,4 a −1,8, com os nomes embaixo, abaixo da coluna, que vai de y = 1,75 a −1,25 por causa do mini-cartão), três mini respostas y(t) da carroceria: `GASTO` (subcrítico, quica), `NO PONTO` (crítico ou um pouco abaixo), `DURO DEMAIS` (supercrítico, a segunda lombada chega com a mola ainda comprimida: segunda lombada desenhada em x = −1,5 no terceiro passe). Mini-cartão ENSINO MÉDIO no slot fixo (§1) com ✓ na linha 3 no gatilho B4-4.5 (a coluna desta âncora começa em y = 1,75).
**Coluna:**
- B4-4.1 `CARRO + PESSOA: m = 1.100 kg, k = 3,5·10⁴ N/m` [ensina]
- B4-4.2 `ω₀ = √(3,5·10⁴ / 1.100) = 5,64 rad/s` [mecânica]
- B4-4.3 `b_c = 2√(3,5·10⁴ · 1.100) = 1,24·10⁴ kg/s` [mecânica]
- B4-4.4 `GASTO: QUICA · DURO: NÃO VOLTA A TEMPO` [ensina]
- B4-4.5 `PROJETO: CRÍTICO OU UM POUCO ABAIXO` (✓) [ensina]

**Fala:**
[thoughtful] O exemplo mais famoso disso está debaixo do seu carro. **Imagina um carro com motorista, mil e cem quilos, apoiado numa suspensão equivalente a uma mola de trinta e cinco mil newtons por metro.**
[thoughtful] **Calculando a frequência natural dessa suspensão, ela oscilaria um pouco menos de uma vez por segundo**: sem amortecedor, o carro ficaria num balanço bem enjoativo.
[thoughtful] **Jogando massa e mola na fórmula do crítico, o projeto pede uma constante de amortecimento na casa dos doze mil e quatrocentos quilogramas por segundo.**
[thoughtful] **Amortecedor gasto vira subcrítico: você passa a lombada e a carroceria fica quicando.** Já um amortecedor duro demais vira supercrítico: a suspensão volta tão devagar que, se vier uma segunda lombada logo na frente, a mola ainda está comprimida da primeira e o tranco vai direto para você.
[thoughtful, emphatic] **Por isso o amortecedor de carro é projetado no crítico ou um pouquinho abaixo, exatamente como a gente acabou de ver na corrida.** É o amortecedor do ensino médio, agora com projeto e número. A mesma lógica vale para o ponteiro de um instrumento de medida e para a balança de precisão: você quer ler rápido, sem o ponteiro tremer. Já o violão e o diapasão são o oposto: subcríticos de propósito, com o mínimo de freio, para o som durar.

---

### B5-1 · espiral de fase (Three.js)
**Tela (Three.js, a câmera trabalha):** eixos x (laranja), v/ω₀ (violeta) e t (branco) em perspectiva leve; tubo fino do subcrítico (γ = 0,15 ω₀ para a volta ficar visível; legenda `γ = 0,15 ω₀` 18 px) desenhando de t = 0 a 8 s ao longo do eixo t. (1) Câmera de lado, perpendicular ao plano (t, x): o tubo é exatamente o x(t) que o aluno conhece, e o painel Manim sobreposto coincide (≤ 2 px). (2) Câmera gira 90° em 4 s até olhar ao longo do eixo t: a mesma curva vira uma espiral no plano (x, v) entrando na origem; para exatamente no quadro da transição. Giro em torno do eixo vertical, **sem roll**: na vista de frente, x fica na vertical (laranja) e v/ω₀ na horizontal (violeta). (3) Entram, nessa vista, as trajetórias do crítico (γ = ω₀, laranja) e do supercrítico (**γ = 2,0 ω₀**, laranja escuro) que vão direto para a origem sem dar volta dentro de t ∈ [0, 8] s. (4) Câmera recua em três quartos: o funil inteiro, com o MHS sem freio (hélice de raio constante, fantasma GEO 30 %) ao lado para comparar. Rótulos e eixos de tela são Manim presos ao `timeline.json`. Sem sombra, brilho ou partícula.
**Coluna (centrada embaixo, y = −3,35):**
- B5-1.1 `DE LADO: x(t)` [ensina]
- B5-1.2 `DE FRENTE: O PLANO (x, v)` [ensina]
- B5-1.3 `SUBCRÍTICO: ESPIRAL` [ensina]
- B5-1.4 `CRÍTICO E SUPERCRÍTICO: DIRETO PARA O CENTRO` [ensina]
- B5-1.5 `O FUNIL: A HÉLICE QUE ENCOLHE` [ensina]

**Fala:**
[curious] Tem um jeito de enxergar os três regimes de uma vez só. Coloca a posição, a velocidade dividida pela frequência natural e o tempo em três eixos no espaço. **Olhando de lado, a curva é exatamente aquele gráfico da posição no tempo que você já domina.**
[short pause]
[curious] **Agora gira a câmera noventa graus e olha bem de frente, ao longo do eixo do tempo.** O tempo sai de cena e você vê só posição e velocidade: o chamado plano de fase.
[thoughtful] **O subcrítico vira uma espiral, mergulhando para o centro.** Cada volta é uma oscilação completa, e cada volta fecha pela mesma fração que a anterior.
[thoughtful] **Já o crítico e o supercrítico não dão volta nenhuma: mergulham direto para o centro**, que é o bloco parado no equilíbrio, posição zero e velocidade zero.
[excited] **Afasta a câmera e o desenho inteiro se revela: um funil.** Sem freio nenhum, essa curva seria uma hélice de raio constante, girando para sempre. O amortecimento agarra essa hélice e vai estrangulando, até ela colapsar num ponto. Toda oscilação amortecida termina no mesmo destino: o centro desse funil.

---

### B5-2 · o mapa das raízes
**Tela:** selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` no gatilho B5-2.5. Plano complexo à esquerda (D16): origem em (−3,2, −0,3), eixo real horizontal (−7,2 a −1,0) com `PARTE REAL: APAGA` HEAT logo à direita da origem, abaixo do eixo; eixo imaginário vertical (−2,7 a +2,1) com `PARTE IMAGINÁRIA: OSCILA` violeta na ponta de baixo; círculo tracejado violeta de raio 2,2 u = ω₀ (folga do selo em +3,05 e da barra de γ em −3,2). Duas bolinhas brancas (as raízes) com rastro: começam em ±i ω₀ (γ = 0, MHS), descem pelo círculo conforme um cursor γ (barra HEAT embaixo, y = −3,2) aumenta, colidem em −ω₀ (γ = ω₀) e se separam pelo eixo real: uma para a esquerda (some na borda), a outra de volta para a origem (marcada `MEL`). Marcas fixas: `ÁGUA` (quase no topo), `ÓLEO` (na colisão).
**Coluna:**
- B5-2.1 `r = −γ ± i ω_d` [ensina]
- B5-2.2 `|r|² = γ² + ω_d² = ω₀²` (círculo) [ensina]
- B5-2.3 `γ = ω₀: AS RAÍZES COLIDEM` [ensina]
- B5-2.4 `r₁ · r₂ = ω₀²` [ensina]
- B5-2.5 `UMA VAI PARA 0: MAIS FREIO, MAIS LENTO` [ensina]

**Fala:**
[curious] Última imagem, e é a que amarra a aula inteira. **Desenha as duas raízes da equação característica num plano: na horizontal a parte real, que diz quão rápido apaga; na vertical a parte imaginária, que diz quão rápido oscila.**
[thoughtful] Sem freio, as duas raízes ficam lá em cima e lá embaixo no eixo vertical: oscilação pura, sem apagar nada. **Aumenta o freio, e elas caminham sobre um círculo de raio igual à frequência natural**, exatamente aquele Pitágoras de antes.
[thoughtful, emphatic] **No amortecimento crítico, as duas raízes colidem no eixo real.** Acabou a parte imaginária, acabou a oscilação.
[curious] Aumenta o freio mais um pouco, e elas se separam andando pelo eixo real negativo. **Só que o produto dessas duas raízes continua travado em ômega zero ao quadrado**: se uma dispara para longe à esquerda, a outra é obrigada a voltar para perto do zero.
[short pause]
[thoughtful] **E uma raiz colada no zero significa uma exponencial que quase não decai: é o mel.** Isso o ensino médio não mostra: subcrítico, crítico e supercrítico não são três assuntos separados, são três trechos do mesmo caminho de duas raízes. E essa mesma figura vale para um circuito elétrico com resistor, indutor e capacitor, e para qualquer sistema na natureza que oscila e perde energia.

---

### S1 · síntese
**Tela:** limpa (retícula). Três mini painéis lado a lado em y = 1,2 (x = −5, 0, 5; 3,6 × 1,8 u): subcrítico, crítico, supercrítico, com o nome embaixo de cada. Embaixo, a coluna centrada.
**Coluna (centro):**
- S.1 `ẍ + 2γ ẋ + ω₀² x = 0` (−0,9)
- S.2 `r = −γ ± √(γ² − ω₀²)` (−1,65)
- S.3 `γ < ω₀ OSCILA · γ = ω₀ VOLTA MAIS RÁPIDO · γ > ω₀ ESCORRE` (−2,4)

**Fala:**
[calm, satisfied] Então, amarrando tudo. **Uma força de freio proporcional à velocidade produz uma única equação, controlada pela disputa entre duas taxas: a do amortecimento e a da mola.**
[calm, satisfied] **O sinal do discriminante decide o destino do movimento, separando os três regimes.**
[calm, satisfied] **Freio fraco oscila dentro de uma envoltória exponencial, um pouco mais lento que sem freio; no empate, o crítico volta o mais rápido possível sem cruzar o zero; e freio demais escorre cada vez mais devagar.** A pergunta lá do começo está respondida: nem o menos freado nem o mais freado. Quem para primeiro é o óleo, bem na fronteira. A amplitude cai em um sobre gama, a energia na metade desse tempo, e dois picos num gráfico já entregam o amortecimento do sistema.

---

### S2 · CTA e gancho
**Tela, em dois tempos:** (1) `self.clear()`: CTA padrão (logo, anéis, `INSCREVA-SE PARA ACOMPANHAR OS PRÓXIMOS VÍDEOS`), sozinho; (2) o CTA sai e entra a prévia (retícula de volta): a bancada do óleo (piso y = −1,0), e o pistão ganha um pequeno motor com biela (camada Three.js, x ≈ 3,5) que empurra o bloco num vaivém de ritmo fixo; o bloco começa a se mexer. Pergunta `E SE ALGUÉM EMPURRAR?` (y = 2,6) e cartão `PRÓXIMO VÍDEO: OSCILADOR FORÇADO` (y = −2,6). A prévia nunca se sobrepõe à logo.
**Fala:**
[happy] Se depois de hoje você nunca mais vai olhar para o amortecedor de um carro do mesmo jeito, se inscreve no Parallax Lab, ativa o sininho e manda esse vídeo para aquele amigo que acha que quanto mais freio, melhor.
[curious] E antes de ir, fica uma pergunta. Até agora a gente soltou o bloco e deixou o freio vencer. **Mas e se alguém continuar empurrando esse bloco, num ritmo fixo, para sempre?** O freio vai continuar tirando energia, e o empurrão vai continuar devolvendo. Quem ganha essa briga, e o que acontece quando o ritmo do empurrão bate certinho com o ritmo da mola? No próximo vídeo, o oscilador forçado.
[happy] Até a próxima!


## 6. Ficha (proposta para `videos_longos/yt_0078_oscilacoes_amortecidas_tres_regimes/ficha.md`)

```
id: yt_0078
formato: longo_horizontal
natureza: teoria_visual
disciplina: Física II
bloco: 2.2-T1
modulo: 2.2 Oscilações amortecidas e forçadas
referencia: Moysés, Curso de Física Básica vol. 2 (5ª ed.), cap. 4, §4.1–4.2 e problemas 1–4; Sears e Zemansky, Física Universitária vol. 2 (14ª ed.), cap. 13, §13.7, Exemplo 13.6, exercícios 13.59–13.62; Feynman, Lições vol. 1, cap. 24 (consulta). Livros só na descrição do YouTube
série pública: FÍSICA II · EP. 06 · OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES
abertura: gancho de episódio (água, óleo, mel: "QUAL DELES PARA PRIMEIRO?") + bem-vindos + retomada de 1 frase; ponte ensino médio → superior (R1; ✓ no B1-3, B3-1, B4-4; selo no B2-2, B3-2, B4-3, B5-2)
título: OSCILAÇÕES AMORTECIDAS: OS TRÊS REGIMES
pergunta narrativa: três blocos iguais, freados por água, óleo e mel: qual para primeiro, e por quê?
pergunta_central: como um oscilador com força de amortecimento −bv volta ao equilíbrio, quantos comportamentos existem e o que decide entre eles?
pre_requisitos: equação do MHS e solução; energia do oscilador; derivada da exponencial; equação do 2º grau; números complexos e fórmula de Euler (uma linha)
payoff_principal: F_b = −bv; ẍ + 2γẋ + ω₀²x = 0 com γ = b/2m; dE/dt = −bv²; equação característica; r = −γ ± √(γ² − ω₀²); b_c = 2√(km); subcrítico A e^{−γt}cos(ω_d t + φ), ω_d² + γ² = ω₀²; condições iniciais; τ = 1/γ e 1/2γ; decremento δ = γT_d; supercrítico com a lenta ≈ ω₀²/2γ; crítico (x₀ + (v₀ + γx₀)t)e^{−γt}; crítico = o mais rápido sem passar; 0,83 b_c com faixa de 1 %; espiral de fase; lugar das raízes
aplicações/exemplos: água/óleo/mel (m = 0,50 kg, k = 20 N/m; 11,5 / 1,05 / 5,7 s); relógio de pêndulo; sino; amortecedor do carro (Sears Ex. 13.6, b_c = 1,24·10⁴ kg/s); galvanômetro e balança de precisão; violão e diapasão; circuito RLC (uma frase)
duracao_alvo: ≈ 20:47 (3 palavras/s; versão completa)
3d_threejs: espiral de fase (x, v/ω₀, t) com câmera de lado → ao longo do eixo t → recuo (B5-1), timeline.json com origem, eixos e pontos da curva projetados; aparatos 2D como camada Three.js ortográfica por quadro (três bancadas com pistão e líquidos, bancada padrão com amortecedor em corte, carro com suspensão, motor com biela do S2)
solido_3d: nenhum do arsenal Blender; espiral de fase é geometria nova em Three.js (tubo ao longo de (x(t), v(t)/ω₀, t) nos três regimes)
fundo: fundo oficial da Física II (43 "fio de luz"), parado na câmera; gráficos sobre a retícula de 1 u; nada abaixo de y = −3,6 u; no Three.js a retícula sai em fade
física/matemática congelada: m ẍ + b ẋ + k x = 0; γ = b/2m; ω₀² = k/m; ω_d = √(ω₀² − γ²); β = √(γ² − ω₀²); bancada m = 0,50 kg, k = 20 N/m (ω₀ = 6,32 rad/s, b_c = 6,32 kg/s); água b = 0,40 kg/s; óleo b = b_c; mel b = 25 kg/s; x₀ = 10 cm, v₀ = 0 (H1, B4-3); faixa de parada ±1 mm; B3-3 x₀ = 6 cm, v₀ = 0 e 40 cm/s; espiral γ = 0,15 ω₀; carro m = 1.100 kg, k = 3,5·10⁴ N/m. Conversão: γ_Moysés = b/m = 2γ (Moysés escreve e^{−γt/2})
hipóteses: força viscosa linear em v; m, k, b constantes; uma dimensão; mola ideal; trilho sem atrito; atrito seco fora do modelo
cores: x, x₀, A laranja #D2823A; v, ω₀, ω_d, T, τ violeta #9C8CFF; a verde #3FE08B; b, γ, β, F_b, P_diss HEAT #FF5A36; k azul-gelo #9CC7FF; m rosa #FF7EB6; F_mola azul #5AA2FF; K ciano #35D9FF; U magenta #EA63FF; E branco; φ âmbar #FFC24D; r, δ brancos; líquidos água #6FA8B8, óleo #C9A24A, mel #D98B2B (35 %); corpos aço #7A8696
gancho do próximo: pistão com motor; "E SE ALGUÉM EMPURRAR?"; cartão "PRÓXIMO VÍDEO: OSCILADOR FORÇADO"; pago no 2.2-T2 (yt_0079)
```

## 7. QA (pontos para o handoff)

0. **H1 e B4-3:** lupa obrigatória no B4-3 com a faixa de ±1 mm em ±0,02 u; as três bancadas integram a EDO com os valores congelados (passo ≤ 1/240 s); x₀ = 10 cm = 1,2 u de tela no H1; corte do H1 aos 2,1 s (envoltória da água 4,3 cm, mel 1,8 cm, óleo < 0,1 mm); tempos de entrada na faixa de ±1 mm: 1,05 / 5,7 / 11,5 s, e a curva de 0,83 b_c em 0,66 s; crítico e mel nunca cruzam o zero; a água cruza em 0,26 s.
0b. **Ponte:** cartão R1 com selo cinza GEO; mini-cartão sempre no slot fixo do §1; ✓ turquesa na linha 2 no B1-3.5, linha 1 no B3-1.6, linha 3 no B4-4.5; selo `O QUE O ENSINO MÉDIO NÃO MOSTRA` sempre em y = +3,05 (B2-2, B3-2, B4-3, B5-2); nenhum livro citado.
1. **Conta inteira:** B1-2.1 → 2.5 (divisão por m e glyph map para 2γ); B1-3.1 → 3.5 (regra da cadeia, evidência, substituição voando da B1-2.1); B2-1.1 → 1.5 (e^{rt} riscado); B2-2.1 → 2.2 (o 4 saindo da raiz); B3-3.1 → 3.5; B4-1.4 → 1.5; B4-2.2 → 2.5; B4-3.2; B4-4.2 → 4.3, todos com números substituídos antes do resultado.
2. **Gráficos na retícula:** origem de cada painel num cruzamento inteiro; escalas da §5; envoltória tangente à curva perto dos picos (erro ≤ 2 px); escada de E(t) com os degraus exatamente nos instantes de v = 0; quarto de círculo com raio exato; plano complexo com origem em (−3,2, −0,3), círculo de raio 2,2 u e a colisão em (−5,4, −0,3); nenhuma curva cortada na borda do painel.
3. **Física na animação:** setas F_b proporcionais a v e zero nos extremos; barra K + U decrescendo com E(t); espiral de fase gerada pela mesma integração; raízes do B5-2 calculadas por `np.roots` a cada quadro.
4. **Three.js (B5-1):** tubo (x, v/ω₀, t) com γ = 0,15 ω₀ (crítico γ = ω₀, supercrítico γ = 2,0 ω₀); giro sem roll (x vertical, v/ω₀ horizontal na vista de frente); câmera de lado coincidindo com o painel Manim ≤ 2 px pelo `timeline.json`; giro de 90° em 4 s parando no quadro da transição; hélice sem freio em GEO 30 %; fundo igual ou transparente; sem sombra, brilho ou partícula.
5. **Cores:** γ, b, β e F_b sempre HEAT; ω₀ e ω_d violeta; na linha `γ = b/2m` HEAT, HEAT e rosa; líquidos só dentro dos cilindros.
6. **Narração:** "ômega", "gama", "beta", "delta", "phi"; nunca letra solta; nenhum livro na fala; tags só da lista validada: `[thoughtful]`, `[curious]`, `[thoughtful, emphatic]`, `[excited]` (2), `[short pause]` (3), `[calm, satisfied]`, `[happy]` (nunca `[calm]` sozinho); sem `[slowly]`; "No próximo vídeo" só no S2; nenhuma menção a vídeo anterior.
7. **Texto:** mínimo 18 px a 1080p (eixos e unidades 16 px); linhas longas (B3-3.5, B4-1.3, B4-3.5, B4-4.3, S.3) quebram em duas sublinhas com o mesmo gatilho se passarem de x = 7,6 u; nunca encolher por escala.
8. `FLASH POR QUADRO` zero; Q-VAZIO ≤ 0,5 s (palco novo no 1º gatilho de cada lote); seta × rótulo ≥ 12 px; CTA em dois tempos.

## 8. Verificação

`verificacao/verifica_22t1.py` (sympy + scipy), saída em `saida.txt`: **50/50 OK**. Cobre: forma canônica com γ = b/2m; dE/dt = −bv²; equação característica, raízes, soma e produto; subcrítico (forma com A e φ, forma com x₀ e v₀, x(0), v(0), ω_d² + γ² = ω₀², limite γ → 0); crítico (EDO, condições iniciais, limite β → 0 do Moysés, limite do subcrítico quando ω_d → 0); supercrítico (EDO, C₁ e C₂, raiz lenta ≈ ω₀²/2γ); números da bancada (ω₀, T₀, b_c, água, mel); corrida numérica (11,48 / 1,050 / 5,68 s; crítico analítico 1,0496 s; não cruzam o zero; água cruza em 0,259 s); ótimo com faixa de 1 % (ζ = 0,826, 0,663 s, sobrepasso 0,99 %); energia média e^{−2γt} (0,01832 em 5 s); potência ≤ 0 zerando nos pontos de volta; decremento (0,398; razão dos picos simulados 0,6715; metade em 1,74 período); carro (5,64 rad/s; 1,11 s; 12.410 kg/s); raízes no círculo, colisão em −ω₀, produto ω₀²; raio da espiral.

Plausibilidade: bloco de meio quilo em mola de 20 N/m oscila uma vez por segundo ✔; b = 25 kg/s num pistão em mel é plausível (força de 2,5 N a 10 cm/s) ✔; carro com período ~1 s e amortecedor de ~10⁴ N·s/m está na faixa de suspensões reais ✔.

## 9. Pontos para o Kaio

1. **Número/EP:** yt_0078 · FÍSICA II · EP. 06 (o 2.2-T2 fica com yt_0079 · EP. 07, combinado com aquela thread). Confirmar.
2. **Fator Q:** fica fora daqui (só uma frase anunciando "uma nota de qualidade que a gente vê ainda neste módulo"), porque o atlas reserva Q, largura e potência para o 2.2-T3 e o T2 também deixou para lá. Se você preferir definir Q aqui (Moysés trata no §4.2(a)), entra como B3-6, +45 s.
3. **Gancho água/óleo/mel:** os líquidos são rótulos de viscosidade (os valores de b são do pistão em cada líquido, escolhidos para dar subcrítico, crítico e supercrítico); a fala nunca diz que "óleo é sempre crítico".
4. **Nuance do 0,83 b_c (B4-3.5):** é o que justifica o "criticamente amortecido ou ligeiramente subamortecido" do Sears. Recomendo manter; sem ela o B4-3 perde ~20 s.
5. **Números complexos e Euler:** o vídeo usa Euler numa linha (B3-1.4). Se o EP. 02 já mostrou o fasor/hélice, a fala pode dizer "a hélice que você já conhece" sem citar o episódio.
6. **Duração:** ≈ 20:47 de fala (o render deve sair perto de 21:30; passa um pouco dos 20 min porque a fala refinada trocou leitura por conversa sem cortar nada, regra "sempre completo"), com tudo que Moysés e Sears tratam do tema, exceto Q.
7. **Fluxo:** depois de você aprovar a proposta, refino Gemini/GPT da narração em paralelo com o HANDOFF v1 do preview silencioso; voz só no handoff final, depois do preview aprovado.

## 10. Cobertura dos livros (regra do Kaio: nada de fora)

| Livro · seção | Conteúdo | Onde entra |
|---|---|---|
| Moysés v2 §4.1 | pêndulo (ar, suporte), tubo em U (viscosidade), diapasão (radiação sonora); força proporcional a v para velocidades pequenas; (4.1.1)–(4.1.3); solução e^{pt}; equação característica (4.1.5); raízes (4.1.6); subcrítico com i ω (4.1.7); combinação real (4.1.8)–(4.1.12); ajuste das condições iniciais (4.1.13) | B1-1, B1-2, B2-1, B2-2, B3-1, B3-3 (exemplos do pêndulo e do sino na fala do A1) |
| Moysés v2 §4.2(a) | envoltória (Fig. 4.1), "período" 2π/ω, ω < ω₀; balanço de energia dE/dt = −ρẋ² (4.2.2), E(t) completa (4.2.3), média (4.2.4)–(4.2.8), tempo de decaimento (4.2.9)–(4.2.10); **fator de mérito Q (4.2.11)–(4.2.14)** | B3-1, B3-2, B1-3, B3-4. **Q fica para o 2.2-T3** (ponto 2 do §9) |
| Moysés v2 §4.2(b) | supercrítico, β, duas exponenciais decrescentes, a lenta domina (Fig. 4.4) | B4-1 |
| Moysés v2 §4.2(c) | crítico, limite β → 0, t e^{−γt/2}, solução geral (4.2.18), Fig. 4.5 (comparação), "o crítico volta mais rápido", galvanômetro e balança de precisão | B4-2, B4-3, B4-4 |
| Moysés v2 Problemas cap. 4 | P.1 (verificar o crítico) e P.3 (decremento logarítmico) | P.3 vira teoria no B3-5; P.1 no 2.2-E1 |
| | P.2 (Q = 10), P.4 (crítico com impulso, 3,68 m em 1 s), P.5 e P.6 (atrito viscoso sem mola, velocidade terminal) | 2.2-E1 |
| Sears v2 §13.7 | sino, relógio de pêndulo; F = −bv (13.40); EDO (13.41); x = A e^{−(b/2m)t} cos(ω't + φ) (13.42); ω' (13.43); b = 2√(km) (13.44); superamortecimento C₁e^{−a₁t} + C₂e^{−a₂t}, "mais lentamente que no crítico"; diapasão e violão; amortecedor do carro (Fig. 13.27), "criticamente ou ligeiramente subamortecido", suspensão superamortecida e segunda saliência; energia (13.45); análogo elétrico; Teste: nariz do avião | A1, B1-1, B1-3, B2-2, B3-1, B4-1, B4-3, B4-4, B5-2 (o nariz do avião cabe numa frase do B4-4 se o refino quiser) |
| Sears v2 Ex. 13.6 | carro de 1.100 kg, k = 3,5·10⁴ N/m, T = 1,11 s, "o propósito dos amortecedores" | B4-4 |
| Sears v2 13.59–13.62 | energia perdida em 8 ciclos; ovo (b pelo decaimento); rato (frequência e b crítico); gráfico x(t) e energia perdida | 2.2-E1 |
| Feynman v1 §24.2 | amplitude cai com metade da rapidez da energia; Q alto; transiente; RLC | B3-4, B5-2 |

## 11. Refino v1 → v1.1 (Gemini, 2026-12-01, filtrado sobre esta base)

Base mantida; os 100 gatilhos são os mesmos, na mesma ordem. Fala completa também em `fisica2_22t1_narracao_v1_1.md`. Total: 3.740 palavras ≈ 20:47 (a v1 tinha 3.304; o tempo que era leitura de número virou conversa, sem corte).

**Entrou (erro real ou regra do projeto):**
1. B4-2: "o truque do Moysés" saiu (livro não aparece na fala nem na tela).
2. `[calm]` sozinho não está na lista validada do `roteiro_voz_elevenlabs_v4.md`: trocado por `[thoughtful]`; entraram 2 `[excited]` (placar do B4-3, funil do B5-1) e 3 `[short pause]` (antes do placar, do giro da câmera e da raiz do mel).
3. "A tela mostra, a voz conversa": leituras de equação e de números em sequência (A1, B1-2, B1-3, B2-2, B3-2, B3-5, B4-1, B4-2) viraram ação + resultado + interpretação.
4. Letras soltas na fala (r, t, e, i, a, c) trocadas pelo nome da grandeza.
5. Constantes `a, c` → `C₁, C₂` no B3-3 e no B4-2 (a é a aceleração, verde), unificadas com o supercrítico.
6. B1-3 todo em ẋ, sem a linha começando por `=`.
7. B3-4: `A₀` na envoltória (não `A(t) = A e^{−γt}`).
8. B4-2: uma frase dizendo por que a combinação é solução (equação linear). B4-2/B4-3: "solto parado" ao dizer que crítico e supercrítico não cruzam o zero.
9. B4-3: a faixa de ±1 mm é ±0,02 u (a v1 dizia 0,04); lupa ×10 obrigatória.
10. B5-2: origem (−3,2, −0,3), raio 2,2 u (folga do selo e da barra de γ).
11. Mini-cartão ENSINO MÉDIO com slot fixo (§1).
12. B4-4: faixa dedicada dos três mini-gráficos abaixo da coluna.
13. B5-1: supercrítico com γ = 2,0 ω₀ no 3D; giro sem roll (x vertical, v/ω₀ horizontal).
14. Nota da exceção Three.js ortográfico × `padrao_video_longo.md`; F_b em HEAT registrado como intencional.
15. H1 corta aos 2,1 s (óleo já parado, água ±4,3 cm, mel 1,8 cm).
16. Frases novas que somam: arrasto turbulento ∝ v² no B1-1; a pergunta do gancho respondida explicitamente no S1; "perdendo um terço a cada volta" no B3-5.

**Ajustado por mim sobre o texto do Gemini:**
- A1: saiu "Fala, pessoal!" (abertura padrão "Bem-vindos ao Parallax Lab").
- B1-2.1: "as duas se opondo ao movimento" estava impreciso (a mola puxa para o equilíbrio, não contra a velocidade): virou "a mola puxa para o equilíbrio, o amortecedor vai contra a velocidade".
- B2-2.2: "corta com o dois de fora e com o dois de baixo" virou "o numerador inteiro tem um dois que cancela com o dois de baixo".
- B3-4: "antes de você parar de sentir a vibração" virou "de ver a vibração".
