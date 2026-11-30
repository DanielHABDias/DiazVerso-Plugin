# Próximas etapas: mais cenas no nível do `elencoCinema`

Decisão do criador: o `elencoCinema` é hoje a melhor cena do Content Lab, a mais bonita e a mais motion design. O caminho é criar mais cenas nessa pegada cinematográfica e levar as cenas antigas a esse mesmo nível. Contexto da referência: `docs/analise-referencia-SBJRUVkdHyA.md`. Estado atual: `docs/progresso-motion-referencia.md`.

## O que faz o `elencoCinema` funcionar (receita a repetir)

- Câmera virtual que se move de verdade: zoom no foco, abre, troca de foco, com anticipate, overshoot e ease.
- Vários planos em 2.5D (fundo, personagem, texto à frente) com parallax e luz.
- Texto neon de uma cor, junto da cabeça, sem caixa preta.
- Flashes curtos nas trocas, vinheta com sombra de baixo, roteiro por passos com duração.
- Prévia longa (15 s ou mais) que mostra a cena inteira.

## Novas cenas a criar

1. `hudGame`: barra de vidas e transição em degraus de pixel, para virada de capítulo ou de tensão.
2. `inserto`: cartão sobre fundo desfocado (flashback, vídeo vertical, print).
3. Saída "mergulho" do título: a câmera entra na palavra e cai na cena seguinte.
4. `recorte` saindo voando e troca de fundo no meio do `elencoCinema`.
5. Versões cinematográficas de cenas de dado: `numero`, `formula`, `lista` e `cta` com câmera, luz e profundidade.
6. Cena de confronto: dois personagens com câmera alternando o foco e fala flutuante.
7. Cena de revelação: faixas de cinema, push-in lento no rosto e título neon atrás do personagem.

## Cenas antigas a elevar

- Reavaliar `numero`, `formula`, `lista` e `cta`: elevar ao nível acima ou remover, depois de o criador ver o resultado.
- Passar câmera, luz, vinheta e parallax nas cenas que ainda são planas.

## Critérios de pronto, para cada cena

- Prévia com `previa.segundos` e exemplo com mídias de demonstração.
- Conferida em 16:9 e em 9:16, e em render real em vídeo.
- Catálogo do plugin regerado (`build_kit_reference.py`, `build_skill_graph.py`, `validate_plugin.py`).
- Cenas redundantes ou infantis removidas, sem nome legado.

## Verificações ainda abertas

- Render real em vídeo da fala flutuante, das capas e do cartaz.
- Prévias em 9:16 e variantes `capaQuadrinho:polaroide` e `:painel`, `titulo:empilhar`, `evidencia:fecharRosto`.
