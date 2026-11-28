# Mapa interativo (Atlas Parallax Lab)

`mapa_parallax_lab.html` é a página publicada do atlas: trilhas de Física e Matemática, status dos vídeos e o
plano de vídeos de cada módulo. **É gerada** por `atlas/atlas.py` a partir de `atlas/dados/`; veja `atlas/LEIA-ME.md`.
Versão atual: 55 do Artifact (2026-11-28).

- Numeração da página: cada disciplina começa em 1.1; Eletromagnetismo segue o Griffiths. Cálculo I a IV seguem o Guidorizzi (vols. 1 a 4). Os IDs de `docs/mapa_curricular.md` ainda são os antigos: a conversão ainda não foi aplicada lá.
- Plano de vídeos (teoria 15–20 min, exercícios ≈ 30 min, cada vídeo com o que será tratado) para Física I–IV, Eletromagnetismo, Cálculo I–IV, Álgebra Linear, EDO e EDP: `docs/mapa_divisao_fisica_videos.md` e `docs/mapa_divisao_matematica_videos.md`. Módulos com longo já existente mantêm esses vídeos; a divisão vale para os próximos.
- Pré-requisitos do Cálculo, EDO e EDP reescritos em 2026-11-07 na ordem real de dependência.
- As disciplinas novas (Mecânica Analítica, Quântica, Estatística, Física Matemática, Experimental e Computacional, Mecânica dos Sólidos) e a divisão em vídeos são rascunho, em validação pelo Kaio.
- A página publicada tem o botão "Marcar vídeos" (só o dono grava); as marcações ficam no banco da página e são incorporadas aos dados com `atlas/atlas.py --incorporar`.
