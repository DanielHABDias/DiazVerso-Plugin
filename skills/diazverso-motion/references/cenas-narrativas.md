# Direção narrativa com as cenas do Content Lab

Ler `motion_kit` para nomes, props, exemplos e eventos de som vigentes. O Content Lab implementa as cenas; este guia só decide quando usá-las no canal. A obra continua sendo a evidência visual, com fonte e continuidade identificadas.

| Cena | Quando usar no Diazverso | Cuidado editorial |
| --- | --- | --- |
| `dossie` | Cruzar relatos, painéis e pistas de um mistério | Separar suspeita, hipótese e prova; Nox investigativo apenas quando há investigação |
| `cronologiaRamos` | Explicar o evento que separa continuidades ou origens | Nomear as linhas; sequência sem ramificações usa a linha do tempo existente |
| `revelacaoCamadas` | Desmontar a versão aparente até chegar à causa | A revelação precisa de fonte; não esconder uma informação essencial só por efeito |
| `contradicao` | Mostrar a distância entre o que alguém diz e o que faz | Uma prova que realmente contradiz; Nox desconfiado ou julgando em aparte pertinente |
| `efeitoDomino` | Acompanhar o custo de uma decisão nas próximas ações | Relação causal demonstrável, não só eventos consecutivos |
| `constelacao` | Reunir limite, custo, escolha e legado numa tese | Conexões simultâneas; não repetir o percurso de BrainstormHQ |
| `lupaEvidencia` | Apontar um gesto, inscrição ou detalhe de um painel | Usar a mesma imagem; conferir coordenadas e resolução; não inventar detalhe por ampliação |
| `bifurcacao` | Explicar uma decisão e sua alternativa | Contrafactual deve ser rotulado como hipótese |
| `limiar` | Tornar visível o limite de um poder ou de uma pressão | Fonte ou rótulo simulação; não converter opinião em dado |
| `balancaCusto` | Discutir o ganho de poder e a perda pessoal | Pesos são avaliação editorial, explicitamente identificada |
| `ecoVisual` | Comparar o retorno de um motivo entre histórias | Nomear obras, datas e continuidades; recorrência não prova intenção do autor |
| `pecaAusente` | Mostrar por que uma explicação ainda não fecha | `revelar: false` se não há prova da peça que falta |
| `convergencia` | Levar investigação, ameaça e decisão ao mesmo encontro | As frentes avançam em paralelo; não confundir com causa em cascata |
| `vinculo` | Acompanhar confiança, conflito e ruptura entre duas pessoas | A virada deve corresponder a um acontecimento sustentado pela obra |
| `memoria` | Voltar a uma promessa ou relação anterior e retornar ao presente | Identificar as duas cenas; a lembrança não altera a cronologia canônica |
| `duplaVida` | Alternar vida pessoal e responsabilidade heroica | Usar as cenas correspondentes; foco visual não define um vencedor |
| `trilhaViva` | Navegar por capítulos, entrar na obra e retornar à linha do tempo | Reutilizar a mesma lista; `de` e `ate` começam em 1. Usar eventos reais, sem inventar causalidade |
| `personagemClose` | Nox ampliado, com balão de texto/ícone, para opinião, explicação e humor | Importar Nox; preservar o PNG e olhos sem pupilas. Escolher poses para a fala e dar 0,7–1 s por ideia |
| `pensamentoVivo` | Expor dois ou três pensamentos simultâneos ao redor do Nox grande | Balões surgem e permanecem; não substituir cenas da obra por conceitos genéricos |
| `carrossel3d` | Comparar de 2 a 6 obras, versões ou fases em anel que orbita e para no destaque | Quadros com a mídia real (`media:`); `destaque` é a conclusão, não decoração; cartão de cor só para rótulos |
| `tunelQuadros` | Descer por etapas, camadas ou níveis até uma palavra de impacto | De 3 a 7 quadros em ordem real; a palavra final resume o ponto, não repete o último quadro |
| `cuboRevelacao` | Percorrer 2–4 ideias ou lados de uma questão com giros secos | Uma ideia por face, texto curto; para provas da obra, preferir `evidencia` |
| `titulo` (`modo: "empilhar"`; `entrada`: `queda`, `escrito`, `abrir`, `pular`; `saida: "mergulho"`) | Gancho ou virada de tese: palavras que se acumulam com o fundo mudando de cor (empilhar) ou letras que caem uma a uma, cor chapada (queda; com fundo `gradiente` fica laranja) | Uma ideia por palavra; até 5; não repetir as palavras do beat anterior |
| `paginaDeitada` | Mostrar uma página web, documento ou captura sobre uma mesa iluminada por luminária: a câmera desliza e se ergue; com `marca` destaca um trecho com marca-texto e termina numa palavra neon | Mídia real e legível (`media:`); a palavra final é a conclusão do que foi mostrado |
| `palavraProfunda` | Clímax de uma ideia: palavra gigante com volume sobre a obra escurecida, com recorte opcional à frente | A palavra fica entre a obra e o recorte; `girar: false` para a versão sem órbita; palavra curta; recorte PNG realmente transparente |
| `personagemDestaque` | Personagem da obra como assunto: PNG livre grande (`personagem: { midia, rotulo?, foco? }`) com contraluz na cor `luz`, sombra no chão e a obra desfocada atrás; `palavra` opcional | PNG realmente transparente e com licença registrada; não substitui o Nox nas falas do canal, só mostra o personagem citado |
| `apresentacaoPersonagem` | Apresentar 1–10 personagens em atos (título neon atrás, descrição ao lado da cabeça) ou, com `modo: "cartaz"`, abrir o vídeo como cartaz de cinema: grupo de PNGs no degradê vermelho, clarão, palavra caindo letra a letra atrás do central, push-in até os olhos com faixas | Cartaz no gancho (5–7 s), uma vez por vídeo; `foco` nos olhos do PNG central; palavra curta |
| `elencoCinema` | Introdução de lista ou troca de personagem/empresa: 1–10 PNGs (personagens ou empresas; de 5 em diante, em duas fileiras) num plano contínuo com câmera virtual (zoom, zoom-texto, panorâmica, dolly, inclina); `roteiro` de passos foca um por vez (os outros escurecem e recuam), escreve texto brilhante em Anton atrás/ao lado/em cima e pode retomar um já mostrado | Alinhar cada passo à fala (o texto repete o que é dito); no máximo 4 personagens e ~6–7 passos por beat; PNG realmente transparente; `flash` só nas trocas fortes |
| `capaQuadrinho` | Apresentar um personagem ou uma edição dentro de uma capa de HQ (logotipo, número, selo), painel com legenda ou polaroide; com `camera` zoomRosto começa no rosto e abre para a capa inteira | Mídia real; logotipo e número factuais (título e ano da edição); PNG recortado estoura a moldura, use só com transparência real |
| `mesaPolaroid` | Reunir 3–6 suspeitos, vilões ou casos num mural de polaroides visto de cima e mergulhar na foto em destaque | O beat seguinte abre a mesma mídia do destaque em `evidencia` cheia (parece a mesma cena); rótulos curtos e corretos |
| `mesaQuadrinhos` | Sequência de 1–6 painéis de HQ (cronologia de uma obra, as melhores páginas) que caem um a um numa página de meio-tom e mergulham no destaque | Mídia real em cada painel; legenda com o ano ou a edição factual; onomatopeia só quando faz sentido; o beat seguinte pode abrir a mesma mídia em tela cheia |
| `hudGame` | Virada de capítulo, confronto ou tensão com barras de vida que perdem vida em golpes e texto neon central (`FIGHT`, `KO`, `ROUND 2`), abrindo e fechando em degraus de pixel | Dois lados reais (`esquerda`, `direita` com `nome` e `vida`); retratos pela mídia; não usar em tom sério de luto |
| `inserto` | Flashback, print, vídeo vertical ou recorte como cartão flutuando sobre a própria mídia desfocada (`estilo`: `cartao`, `flashback`, `vertical`) | Mídia real; rótulo factual (ano, origem); `flashback` com faixas de cinema |
| `transicaoLiquida` | Passar de uma obra/cena para outra com uma bolha líquida que se espalha (`cena` → `proxima`, `cor`, `origem`) | As duas mídias devem ser reais (`media:`); usar em viradas leves ou de humor, não em todo corte |
| `transicaoOnda` | Passagem de lugar, tempo ou maré de acontecimentos: borda em onda com espuma varre a tela | Duração de 0,8–1,5 s; não encadear com outra transição orgânica |

## Luz e sombra

Cinco cenas de contraste preto × luz. Regra do canal: o preto fica **em volta** (sala escura, faixas, vinheta) e a luz revela. A mídia da obra nunca é escurecida nem tingida por cima, porque o canal mostra muito desenho e animação, com cores chapadas que ficam "lavadas" ou sujas com filtro. A única exceção é fora do foco da `lanterna`, com escuro moderado. A vinheta segue o tipo da obra (`obra` no beat ou na mídia): desenho 0,42, filme e série 0,8, outros 0,62; `vinheta` (0–1) força outro valor. Marque `obra: "desenho"` nos trechos de animação.

| Cena | Quando usar | Props principais | Cuidados |
| --- | --- | --- | --- |
| `lanterna` | Apontar detalhes numa cena da obra, um de cada vez: "repara no fundo", pistas, easter eggs | `midia`; `pontos: [{ x, y, raio?, at?, fala?, texto? }]` (frações da mídia original; omitido = rota automática); `escuro` (0–0,9, padrão 0,55); `abrir` (padrão true: a luz abre no fim); `tempos`; `vinheta` | Beat de 3 s ou mais. Em desenho, não suba `escuro` além de ~0,65. Com mídia espelhada, o foco espelha junto (dê as coordenadas da imagem original). Use `fala` com a palavra dita para o foco seguir a narração transcrita. Legenda curta, uma por ponto. |
| `salaProjecao` | "Quando isso estreou", bilheteria, reação do público, abrir um trecho com som original como se estivesse no cinema | `midia`; `inicio`; `som`/`volume`; `texto` (letreiro curto acima da tela); `luz` (cor do feixe); `plateia` (false tira as silhuetas); `vinheta` | A tela fica com as cores originais: o feixe passa por baixo dela. Com `som: true`, siga a regra de pausa na narração e caixinhas de tradução se a cena for em inglês. |
| `revelacao` | Apresentar o vilão, "era ele o tempo todo", primeira aparição, personagem do capítulo | `titulo` (curto); `personagem` (PNG: título neon atrás dele); `midia` (sozinha: imagem inteira com título na frente; com PNG: fundo levemente desfocado); `rosto: { x, y }`; `luz`; `fundo`/`tom` | Título curto (nome ou 2–3 palavras): no 16:9 o personagem fica à direita e cobre só o fim da palavra. Confira na prévia se o nome continua legível. |
| `silhueta` | "Quem é esse?", mistério, apresentação com suspense, o Nox chegando com uma revelação | `personagem` (PNG) ou `pose` (pose do Nox); `luz`; `texto` (nome que acende com a cor); `lado`; `revela` (fração do beat, padrão 0,45) | Escurecer o personagem até a revelação é o efeito da cena; ele termina com as cores originais. PNG bem recortado (borda limpa) para o contorno de luz ficar bonito. |
| `persianas` | Frase de abertura ou gancho com clima noir | `texto`; `imagem` (foto ou arte, opcional); `luz`; `angulo` (−60 a 60, padrão −22); `laminas` (3–14, padrão 7); `fundo` (solido, gradiente, grade-neon, espiral, quadrinhos) | **Nunca com mídia de obra** (as faixas escurecem a imagem); para cena da obra, use `lanterna`. Frase curta. |

As montagens por recorte, enquadramentos, faixas, anotações, retornos, cenas do Nox e transições de texto/cor estão no [guia de montagens e transições 2D](montagens-2d.md), com os nomes exatos das cenas e seus tempos.

## Como montar as cenas expressivas

**Linha do tempo navegável (`trilhaViva`).** `capitulos` recebe uma lista ordenada de `{ titulo, midia: "media:<id>", inicio, rotulo?, fonte? }`, com quantos capítulos a história pedir. `inicio` é em segundos da fonte. Repetir a mesma lista nos beats que retomam esse percurso; só os capítulos próximos da câmera são desenhados.

Cada beat faz um movimento: `de` e `ate` são capítulos numerados a partir de 1. `entrar: true` mergulha no capítulo `ate` até tela cheia e sua mídia toca; `sair: true` começa dentro do capítulo `de` e retorna à linha. `ate < de` rebobina, com escurecimento, indicador de retorno e linhas de fita. Por exemplo, ir de 1 a 3 com `entrar: true`; depois de mostrar a obra, voltar de 3 a 2 com `sair: true, entrar: true`, conservando a lista de capítulos. A quantidade de capítulos não obriga uma quantidade fixa de casos no roteiro.

Para continuar em `evidencia` sem reiniciar o vídeo, usar a mesma mídia e `cheia: true`. Calcular `inicio` seguinte = `inicio` do capítulo + (frames do beat − frame da entrada) / fps. O cronograma vigente é `timelineSchedule(props)` em `src/motion/kit/narrative/trilha.js` do Content Lab: a entrada começa em `enterStart × (frames − 1)` (fração 0,68). Conferir o frame efetivo e o enquadramento. Se houver áudio original na continuação, prever pausa na narração e tradução. `fragmentos` e `mergulhar` são compatibilidade com planos antigos; para novos planos, usar `capitulos`, `de`, `ate`, `entrar` e `sair`.

**Nox em close (`personagemClose`).** Requer o pacote do Nox importado. `ideias` contém `{ texto?, icone?, pose?, humor? }`; a duração divide-se igualmente entre até seis itens. Usar nomes de poses do catálogo, com troca seca a cada 0,7–1 s da fala. `poses` pode listar gestos para alternar a cada 0,8 s independentemente do balão; sem essa lista, `pose` de cada ideia fixa o gesto ou `humor` escolhe as poses. `lado` escolhe esquerda/direita no horizontal; `midia` e `inicio` opcionais colocam a obra desfocada atrás. O PNG é ampliado e o corpo recortado pela borda: não desenhar olhos ou modificar proporções.

**Pensamentos (`pensamentoVivo`).** `ideias` aceita até três `{ texto?, icone? }` e `poses` lista gestos do catálogo; a pose muda a cada 0,8 s. `conclusao` é uma frase curta opcional, revelada em 76% do beat. Os balões entram em 8%, 27% e 46%. Usar ícones válidos do kit, por exemplo `raio`, `relogio`, `coracao`, `escudo` ou `interrogacao`.

**Som e legenda.** Ler os exemplos e `som.eventos` em `motion_kit`; as frações são exemplos para 4 s. O utilitário `narrativeEvents` do Content Lab recalcula eventos conforme props, duração e fps; colocar a saída no `sfx` do beat. Na linha do tempo, passagens, retorno e entrada seguem o mesmo cronograma da câmera. O helper reduz a densidade para cerca de um SFX por segundo, priorizando `impact`, `error` e `sub`, com espaço entre sinais; não repor manualmente um som em toda entrada. Balões podem usar `pop` e conclusão `ding`, conforme os eventos mantidos. No longo, os dois formatos de Nox contam como apartes para legenda (`legenda: true`); nos Shorts a legenda continua durante todo o vídeo. Conferir áreas seguras e evitar balão sobre os olhos.

## Compor no estilo do canal

- Usar Anton e as cores do kit; preferir Half-Tone (`halftone`) e meio-tom (`meio-tom`), alternando com estrelas, cor sólida (`solido`) e espirais. Os fundos de papel amassado disponíveis no kit não são a base estética do canal; não usar página decorativa como fundo. Imagens reais de páginas de HQ podem ser conteúdo das mídias.
- Associar cada entrada ao tempo real da fala. Se a cena precisar de vários passos legíveis, dar tempo a cada um ou dividir o beat; não despejar todo o texto.
- Usar `media:<id>` com os painéis e cenas citados; o motion organiza o argumento. Alternar com a obra sozinha em tela cheia.
- Traduzir `som.eventos[].fracao` do catálogo para `sfx[].at` em segundos do beat. Mover o som quando mudar `virada`; não tocar evento de uma etapa ausente. Rever som abaixo da voz.
- Nox é importado por projeto, nunca embutido no aplicativo. Poses especiais seguem a narrativa; não há obrigação de usar todas. Reação silenciosa pode ficar imóvel; a troca de pose acompanha fala quando houver fala.
- Verificar abertura, virada e conclusão, tanto em 16:9 como em 9:16. Conferir texto, foco da mídia, transparência e correspondência com a narração antes de renderizar.

## Moldura de TV nos trechos de filme

`evidencia` aceita `tela`. Regra do canal: `tela: true` (linhas leves e vinheta) para uso geral e `tela: "forte"` para **trechos de filme, série e gravações antigas**: linhas marcadas, máscara RGB, aberração nas bordas, banda de varredura rolando, ruído e imagem mais escura e dessaturada. Não usar `forte` em HQ, arte estática ou capturas de tela (o ruído suja o texto), e conferir na prévia se o rosto ou a legenda continuam legíveis.
