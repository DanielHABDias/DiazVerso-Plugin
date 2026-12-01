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

## Revisão de cenas existentes (pedido do criador)

Revisar cada uma, propor variações e atualizar. Nada disso foi implementado ainda.

- **`titulo`: mais modos de entrada.** Hoje aparece pulando de cima (ou empilhando em queda). Acrescentar:
  - escrito (a palavra se escreve, como à mão);
  - abrir do meio para fora;
  - pular na tela (sai da tela e salta para aparecer, em vez de cair);
  - revisar as outras variações já existentes.
- **`frase`: variações.** É uma cena muito boa por causa do contorno. Criar variações dela mantendo a borda.
- **Cenas de personagem:** avaliar quais variações fazem sentido (enquadramento, câmera, entrada).
- **`numero`: repensar.** É a que menos faz sentido, porque de repente vira um gráfico. Trocar por outra forma de representar números, coerente com o padrão Diazverso.
- **`paginaDeitada`:** ainda não ficou boa, mexer nela.
- **Iluminação em estilo cinema, sem perder o halftone.** Rever a luz das cenas para dar a pegada de cinema e manter a identidade de quadrinhos com halftone. O Carrossel 3D (`paineis3d`) é o bom exemplo de aplicação do halftone.
- **`elencoCinema`:** é a referência de motion design trabalhado. Permitir mais personagens, com limite de até 10, que podem ser personagens ou empresas (PNGs que a pessoa escolher).
- **Outras cenas com personagens** (`apresentacaoPersonagem` e afins): também aceitar mais que 3, até 10.
- **`mesaQuadrinhos`:** nova cena, irmã da `mesaPolaroid`, em que caem quadrinhos (painéis de HQ) em vez de polaroides.

## Critérios de pronto, para cada cena

- Prévia com `previa.segundos` e exemplo com mídias de demonstração.
- Conferida em 16:9 e em 9:16, e em render real em vídeo.
- Catálogo do plugin regerado (`build_kit_reference.py`, `build_skill_graph.py`, `validate_plugin.py`).
- Cenas redundantes ou infantis removidas, sem nome legado.

## Verificações ainda abertas

- Render real em vídeo da fala flutuante, das capas e do cartaz.
- Prévias em 9:16 e variantes `capaQuadrinho:polaroide` e `:painel`, `titulo:empilhar`, `evidencia:fecharRosto`.


## Estado em 1.32.0 (ContentLab f13a6e5, e40ae19, 4cc92cc)

Feito: luz de cinema com halftone compartilhada (`LuzCinema`); `titulo` com entradas escrito/abrir/pular e saída mergulho; `frase` com estilos maquina/carimbo/camera; `personagem` com enquadramentos; elenco até 10 PNGs (`elencoCinema`, cartaz, atos); `numero` refeito em neon; `paginaDeitada` refeita; `mesaQuadrinhos`, `hudGame`, `inserto`; `formula` e `lista` com câmera e luz; `cta` com luz.
Pendente: confronto (dois personagens com câmera alternando) e revelação (faixas, push-in no rosto, título atrás) como cenas próprias; `recorte` com `saida: voar` e troca de fundo no `elencoCinema`; render real em vídeo e prévias 9:16 das cenas novas; cenas 3D (WebGL) sem luz nova.


## Estado em 1.33.0 (ContentLab c888b53 … 3455262)

Feito: hudGame como confronto de luta; cenas novas `confronto`, `ranking`, `capitulo`, `vozNarrador` (onda sonora quadrada) e extra `ondaSonora`; caixinhas de CTA com presets; `recorte` com `saida: voar`; `fundoTroca` no `elencoCinema`; espelhamento de filme/desenho/série em todo o kit; filtro de TV proporcional; moldura de cena crua; câmera nas mesas narrativas e no palco editorial; personagemClose com enquadramentos. Itens 1, 4, 6 e 7 da lista de novas cenas: feitos (a revelação continua coberta pelo `cartaz`).
Pendente: `lista`, `ficha` e `cta` no nível do `numero`; render real em vídeo das cenas novas.
