---
titulo: Padrão comum a TODOS os longos (vale em qualquer série)
versao: v1 · 2026-12-07 · rascunho para virar docs/padrao_video_longo.md (parte comum)
---

# Padrão comum dos longos

Regra de ouro: este arquivo vale para qualquer longo, de qualquer série. O arquivo da série (`SERIE_*.md`) só traz as DIFERENÇAS (fundo, paleta, cabeçalho, 3D, vocabulário). Ao trocar de série, leia primeiro este e depois só o da série. Se um deles contradiz o outro, o da série vence apenas no que ele lista como exceção.

Onde já está no repo: `docs/padrao_video_longo.md` §1–§9, `docs/regra_narracao_tela_voz.md`, `AGENTS.md`. Marcado [só memória] = ainda não está em `docs/`.

## 1. Estrutura (repo §1)
Hook (15–40 s, sem fórmula, pergunta) → bem-vindos → título + "NESTE VÍDEO" → retomada (uma frase) → desenvolvimento → síntese (pergunta do hook respondida, 2–3 equações) → CTA com logo, INSCREVA-SE e prévia do próximo vídeo.
- Pode citar vídeos anteriores da série e dos pré-requisitos sempre; "No próximo vídeo" e o cartão PRÓXIMO VÍDEO ficam (o Kaio posta em ordem de EP). [só memória]
- Nunca citar livro na tela nem na fala (fontes só na descrição do YouTube). [só memória, 2026-10-28]
- Numeração interna do módulo ("3.1", "2.2-T1") nunca aparece na tela, na fala nem na descrição. Aparece só "SÉRIE · EP. NN". [só memória, 2026-12-02]
- Duração: 15–20 min de teoria (média real), ~30 min de exercícios integradores; sempre completo, nunca cortar âncora para caber. [só memória]

## 2. Tela (repo §2, §3)
- Pouca escrita; tudo fora do MathTex em Space Grotesk MAIÚSCULAS; símbolo matemático nunca dentro de `txt()`.
- Tag do canto (2 linhas: título do vídeo pequeno e apagado + título da cena em branco) e watermark à direita.
- Esquerda = aparato/desenho; direita = coluna da conta. Um aparato só que atravessa o vídeo.
- Nunca uma cena só de álgebra: sempre desenho ou animação junto. Variáveis nascem no desenho e voam para a conta. Exercício: esquema fixo, álgebra à direita. [só memória]
- Sem efeitos não pedidos: nada de partículas, tracer/pontinho correndo, "palco vivo", sombras, brilho em seta. Movimento só com animações simples do Manim. [só memória]
- Portão de "tela parada" não é medido por % de pixels: erro é só tela vazia (> 0,5 s) ou fala sobre algo que ainda não está na tela. [só memória]
- Definição formal sempre com figura própria. [só memória]

## 3. Álgebra (repo §8, §9)
- Caneta finíssima, glifo a glifo, esquerda → direita; termo com origem no desenho voa (`TransformFromCopy`); manipulação com `TransformByGlyphMap`; nada de `FadeIn` de linha pronta. QA FLASH POR QUADRO com zero eventos.
- Conta inteira: fórmula-mãe → origem de cada valor → escada sem pular degrau (primitiva [G]ₐᵇ, substituição com limites novos, MMC, unidades, literal antes do numérico). Resultado reutilizado vira chip no topo.
- Operadores neutros: `d`, `dt`, ∫, lim, t e números ficam brancos; só a grandeza leva cor (cor por símbolo, não por equação). [só memória]
- Cor forte: MathTex colorido por grandeza (≥ 50% dos glifos), cores nunca esmaecidas (o Kaio já reclamou de "muito branco"). [só memória]

## 4. Narração (repo §5 e `regra_narracao_tela_voz.md`)
- A tela mostra, a voz conversa: não lê número por número e não encurta; ação + resultado em conta mecânica; em conceito, exemplo, aplicação e interpretação; tom de professor de cursinho, conectivos, rigor.
- Nome completo da grandeza ("a velocidade da barra"), não a letra solta. Quando a letra for lida, na caixa da tela (R, r, S...).
- Pronúncia no ElevenLabs: θ "téta" (nunca "teta" nem o símbolo); φ "phi"; ω "ômega"; λ "lâmbda"; γ "gama"; "decibéis"; ξ nunca pronunciado ("o deslocamento do ar"). [parcial no repo: só a Física II]
- Tags v4 em inglês, uma por trecho; sem [slowly]; [pause] não existe, use [short pause].
- Cadência para orçar: 3 palavras/s com a voz Dioke atual. [só memória]
- Ponte com ensino médio: só quando ensina algo, no máximo ~5 menções por vídeo, tom de extensão, nunca disputa. [só memória, 2026-12-03]
- Voz = WAV contínuo; a cena segue a voz; nunca silêncio inserido; atraso ≤ 0,2 s. [só memória]

## 5. Fluxo de trabalho e QA
- Fases: proposta → quadros-alvo → HANDOFF v1 do preview silencioso → avaliação → correções → narração refinada (Gemini filtrado; base é sempre a versão do projeto) → HANDOFF FINAL (correções + voz + 1080p + entrega). Voz só depois do refino.
- Preview 960×540/15 fps só da cena afetada; 1080p/30 CRF 14 uma vez, no fechamento.
- Todo handoff visual inclui "liberdade de acabamento" (física, retícula, paleta e gatilhos travados; sem efeitos novos). [só memória]
- QA de preview: medir por script tela vazia e emendas entre cenas; conferir o quadro-alvo ANTES do handoff contra as regras da série.
- Letras/números do desenho em múltiplos da grade da série (ver arquivo da série).

## 6. Como declarar a série numa ficha
`Série pública: **NOME DA SÉRIE · EP. NN**`, `disciplina:`, `bloco:`, `modulo:`, `fundo:` (apontar para o `SERIE_*.md`), `3d_threejs:`. Campo novo sugerido: `padrao_serie: SERIE_xxx.md`, para o agente ler o arquivo certo.

Série nova: o primeiro handoff do EP. 01 traz o `SERIE_<nome>.md` respondido a partir de `QUESTIONARIO_serie_nova.md` e cria `assets/<serie>/` (fundo.py + paleta.py); nenhum vídeo de série nova é implementado sem esse arquivo no repo.
