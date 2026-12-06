# HANDOFF · Registrar no repositório a didática dos longos (conta inteira + voz que conversa)

Para: Claude Code, no repositório `parallaxlab`, branch `main`. Só edita documentação, sem render.
Pedido do Kaio (2026-11-28): "registrar a parte da comunicação, didática, passo a passo detalhado sem pular um passo matemático, a narração sem ficar narrando termo a termo mas sim comunicativa, com exemplos, didática e raciocínio", como padrão de TODOS os longos (e curtos), não só do Cálculo III.

## Situação hoje (conferida em 2026-11-28 no commit 92e0a156)
- Já está no repositório: `AGENTS.md`, seção "Narração: a tela mostra, a voz conversa", e `docs/regra_narracao_tela_voz.md`. Os dois valem para todo vídeo novo.
- Falta:
  - `docs/padrao_video_longo.md` §5 (Narração) não cita essa regra.
  - `docs/decisoes.md` não tem a entrada de 2026-11-15, embora o próprio `regra_narracao_tela_voz.md` traga o texto pronto.
  - A **escada da conta inteira**, ou seja de onde vem cada termo, nunca foi registrada em `docs/`. Ela existe só nos handoffs do Cálculo III (yt_0030, yt_0034, yt_0035).

## O que fazer

### 1. `docs/padrao_video_longo.md`
**(a)** No começo da §5 (Narração), logo depois da primeira linha, acrescente:

> **Regra-mãe (desde 2026-11-15, vale para todo vídeo novo):** a tela mostra, a voz conversa. Detalhe em `docs/regra_narracao_tela_voz.md`. Resumo:
> - A voz **não lê termo a termo** o que está escrito ("meio, menos três dezesseis avos, mais…").
> - A voz **também não encurta**: a conversa ocupa o tempo que a leitura ocupava.
> - Em conta mecânica, a voz diz a ação e o resultado, como professor ("agora o MMC", "um menos o outro dá isso", "essa fração você já conhece").
> - Em definição, propriedade, símbolo novo e resultado, a voz explica: raciocínio (por que esse passo), exemplos e aplicações palpáveis, intuição antes da conta e interpretação depois. O tom é próximo, e o rigor se mantém.
> - Símbolo novo é lido uma vez ("lê-se…").
> - Ao roteirizar, marque cada linha da coluna como [ensina] ou [mecânica].

**(b)** Crie uma seção nova **§9. Conta inteira: nenhum passo pulado (regra permanente, 2026-11-14)** com o texto:

> Toda conta é desenvolvida na tela do básico ao avançado, sem pular degrau e sem "dá" escondido por seta. Cada número mostra de onde veio. Vale para longos e curtos, de Física e de Cálculo; vídeos já entregues não são refeitos.
>
> 1. **Fórmula-mãe primeiro.** A expressão geral é escrita antes de qualquer número (ex.: `rot F = ∂Q/∂x − ∂P/∂y`, `ω² = k/m`).
> 2. **Origem de cada valor.** Valores com origem no desenho (cota, componente, ponto, célula de tabela) **voam** da fonte (`TransformFromCopy`). Resultado vindo da geometria ganha chave no desenho (base · altura, πr²).
> 3. **Escada completa**, com os degraus que costumam ser pulados:
>    - integral: primitiva com colchete `[G]ₐᵇ` → `G(b) − G(a)` com os valores substituídos → número;
>    - substituição: a linha `u = …`, `du = …` e a linha dos limites novos, com o sinal quando o limite inverte;
>    - trigonometria: o triângulo no desenho;
>    - comprimento: saída − entrada;
>    - frações: o MMC, o cancelamento e a simplificação aparecem;
>    - física: unidades conferidas na tela e substituição numérica só depois da expressão literal final.
> 4. **Manipulação = `TransformByGlyphMap`** com mapa explícito. No cancelamento, o par acende na mesma cor e some junto. Sem linha órfã começando por "=".
> 5. **Resultado reutilizado** vira chip no topo da coluna, nunca linha estacionada no rodapé.
> 6. **Ritmo:** a animação não acelera para caber na voz; a cena se estica. A tela nunca escreve em silêncio, e a voz nunca fala de algo que ainda não está na tela.
> 7. **Handoff e QA:** todo handoff traz as contas escritas linha a linha. O QA lista cada degrau com o tempo em que aparece e confere a regra `FLASH POR QUADRO` (§8).

### 2. `docs/decisoes.md`
Acrescente, em ordem de data, duas entradas:
- `## 2026-11-14 — Conta inteira, sem pular degrau`: "Toda conta é desenvolvida na tela do básico ao avançado (fórmula-mãe, origem de cada número, escada completa, glyph map nas manipulações). Vale para longos e curtos novos de Física e Cálculo. Detalhe em `docs/padrao_video_longo.md` §9."
- `## 2026-11-15 — Narração: a tela mostra, a voz conversa`: use o texto pronto da seção "Texto para docs/decisoes.md" de `docs/regra_narracao_tela_voz.md`, acrescentando "Vale para longos e curtos de todas as séries, não só do Cálculo."

### 3. `AGENTS.md`
Na seção "Narração: a tela mostra, a voz conversa", acrescente um item:
- "Conta inteira, sem pular degrau: ver `docs/padrao_video_longo.md` §9."

## O que NÃO fazer
- Não alterar outras seções, `template/`, `assets/` nem vídeos.
- Não refazer vídeos entregues.
- Não renderizar nada.
- Commit só se o Kaio pedir (o AGENTS.md manda não commitar automaticamente).

## Condição de parada
As três edições foram feitas e o diff foi revisado. Reportar:
- os arquivos alterados;
- o diff resumido;
- a confirmação de que nenhuma outra seção mudou.
