<!-- GERADO por scripts/build_kit_reference.py a partir de ContentLab/src/motion/kit/catalog.json e ContentLab/src/server/brand-docs.js. Não editar à mão.
     Regenerar na raiz do plugin: python3 scripts/build_kit_reference.py -->

# Catálogo do kit de motion (Content Lab)

Lista completa de cenas, fundos e sons do kit de motion que o Content Lab entrega ao Diazverso. A fonte da verdade é o próprio kit: `motion_kit` (catálogo e regras) e `kit_docs` (prévias). Quando este arquivo e o catálogo divergirem, vale o catálogo. Contagem: 61 cenas, 10 fundos, 42 sons. Orientação editorial de quando usar cada cena está em [cenas narrativas](cenas-narrativas.md) e [montagens e transições 2D](montagens-2d.md).

## Cenas

Cada linha traz o uso do catálogo, as props principais (nomes; os tipos e exemplos estão em `motion_kit`) e o som sugerido. Sons marcados como eventos vêm do exemplo de 4 s a 30 fps: recalcular com `narrativeEvents` conforme duração, props e fps reais, e gravar a saída em `sfx` do beat.

### Gancho e título (1)

Palavras gigantes (corte, empilhar; entradas queda, escrito, abrir, pular; saída mergulho) e viradas de tese.

- **`titulo`**. Quando: Gancho e viradas: palavras gigantes (1 a 5 por beat), com luz de cinema (halftone, contraluz, vinheta) e clarão em cada troca. modo corte (padrão): uma palavra por vez, com entrada à escolha; modo empilhar: as palavras ficam empilhadas e a cor do fundo muda a cada uma numa cortina circular. Props: `palavras`, `modo`, `entrada`, `cores`, `fundo`, `tom`, `tons`, `saida`. Som: `impact` quando a palavra bate (na queda, ~0,3 s depois do início da palavra; no pular, no pouso, ~0,5 s); escrito: `type` ou `riser` curto; abrir: `whoosh-curto-sintetico`; modo empilhar: `whoosh-curto-sintetico` na cortina; saída mergulho: `whoosh-rapido` nos últimos 0,5 s.

### Evidência da obra (8)

Cena da obra (`media:<id>`) como base visual; a fala decide o recorte e o tempo.

- **`evidencia`**. Quando: Cena da obra (imagem ou vídeo) em tela cheia ou num painel HQ. Com `camera` a mídia segue pontos-chave: zoomRosto começa no rosto e abre para a cena toda (imagem e vídeo); com `fala`, as palavras da narração aparecem uma a uma ao lado da cabeça de quem fala. Etiqueta, legenda e reação do personagem opcionais. Props: `midia`, `rotulo`, `legenda`, `humor`, `movimento`, `fundo`, `tela`, `cheia`, `inicio`, `som`, `volume`, `zoom`, `foco`, `ajuste`, `camera`, `fala`. Som: `camera` na entrada; `whoosh-lento` quando a câmera abre do rosto (zoomRosto) ou fecha nele.
- **`paginaDeitada`**. Quando: A mídia (página web, documento, captura) fica sobre uma mesa escura, iluminada por uma luminária (poça de luz quente com halftone e vinheta), em perspectiva; a câmera desliza pela página e se ergue. Com marca, o trecho é pintado com marca-texto, contornado em vermelho e a câmera aproxima; no fim a página escurece e a palavra acende em neon. Props: `midia`, `rotulo`, `palavra`, `inicio`, `fundo`, `marca`. Som: `whoosh-longo-sintetico` no deslize; `impact` na palavra.
- **`lupaEvidencia`**. Quando: Inspecionar detalhe da mesma fonte com lente ampliada, sem fabricar outra evidência. Props: `titulo`, `fundo`, `tom`, `midia`, `foco`, `ampliacao`, `detalhe`, `fonte`. Som: `camera`, `swish`, `ding` (eventos do exemplo; recalcular com narrativeEvents).
- **`anotacaoCena`**. Quando: Vídeo pausa em um frame escolhido, recebe marca localizada e retoma do mesmo frame. Props: `len`, `titulo`, `fundo`, `tom`, `cena`, `em`, `pausa`, `ponto`, `marca`, `texto`. Som: `tick`, `swish` (eventos do exemplo; recalcular com narrativeEvents).
- **`capaQuadrinho`**. Quando: Personagem ou cena da obra dentro de uma moldura de HQ: capa (logotipo, número, selo), painel com legenda ou polaroide com fita. A capa cai com antecipação e assenta; reflexo no papel; câmera sempre em movimento. Com camera zoomRosto começa no rosto e abre até a capa inteira. PNG recortado estoura a moldura (cabeça na frente do logotipo). Apresentar personagem, edição clássica, 'a primeira aparição'. Props: `midia`, `moldura`, `logo`, `numero`, `selo`, `cor`, `inclinacao`, `camera`, `textoLateral`, `vazar`, `inicio`, `fundo`, `tom`. Som: `camera` quando a capa assenta (~0,3 s); `whoosh-lento` se a câmera abrir do rosto.
- **`mesaPolaroid`**. Quando: Mural de polaroides visto de cima: 1 a 6 fotos em cartões coloridos com clipes caem uma a uma numa mesa branca com luz de janela; a câmera deriva e gira devagar e, com mergulho, acelera até a foto destaque até ela encher o quadro (o beat seguinte abre a mesma mídia em tela cheia e parece a mesma cena). Suspeitos, elenco, linha de investigação, 'os 5 vilões'. Props: `fotos`, `cor`, `superficie`, `luzJanela`, `destaque`, `mergulho`, `titulo`. Som: `camera` na entrada (um por cartão é demais: só no primeiro e no destaque); `whoosh-lento` começando no mergulho (~66% do beat).
- **`mesaQuadrinhos`**. Quando: Mesa de quadrinhos vista de cima, irmã da mesaPolaroid: 1 a 6 painéis de HQ (borda de tinta, legenda amarela, onomatopeia vermelha, meio-tom) caem um a um sobre uma página de papel com meio-tom; cada um bate na mesa (a sombra encolhe, a mesa treme e a onomatopeia estoura). A câmera deriva e gira devagar e, com mergulho, acelera até o painel destaque até ele encher o quadro (o beat seguinte abre a mesma mídia em tela cheia). Sequência de cenas de uma obra, cronologia de HQ, 'as 5 melhores páginas'. Props: `paineis`, `superficie`, `destaque`, `mergulho`, `luzJanela`, `titulo`. Som: `camera` na entrada do primeiro painel e no destaque; `impact` leve no pouso das onomatopeias; `whoosh-lento` começando no mergulho (~66% do beat).
- **`inserto`**. Quando: Inserto: um cartão (flashback, vídeo vertical, print, recorte de jornal) flutuando sobre uma cópia desfocada e escurecida da própria mídia; o cartão entra com antecipação, projeta sombra, balança em 2.5D e a câmera empurra devagar. O estilo flashback usa sépia, grão e faixas de cinema; vertical mostra vídeo de celular em pé. Props: `midia`, `rotulo`, `estilo`, `inicio`, `giro`, `fundo`, `tom`. Som: `whoosh-curto-sintetico` na entrada do cartão.

### Personagem (PNG livre e Nox) (13)

Personagem do projeto (`character_import`) em poses, ou PNG livre de personagem citado. Sem o pacote importado, não use as cenas de personagem nem `aparte`.

- **`personagem`**. Quando: Reação, dúvida, humor ou explicação do personagem do projeto, com texto de impacto ao lado e luz de cinema (precisa de personagem). O enquadramento muda a câmera: corpo inteiro, do joelho para cima ou close no rosto. Props: `humor`, `texto`, `subtexto`, `fundo`, `tom`, `lado`, `poses`, `enquadramento`, `entrada`. Som: —.
- **`aparte`**. Quando: Aparte do personagem do projeto (momentos cômicos, opinião; precisa de personagem): a cena da obra desfoca e o personagem aparece INTEIRO subindo pela borda de baixo (pernas fora do quadro); cada fala é uma pose nova em stop motion (troca seca, sem animação entre poses), com balão de ícone ou texto; depois ele sai de uma vez e o fundo volta nítido. Props: `midia`, `falas`, `fundo`, `tom`, `inicio`. Som: —.
- **`personagemClose`**. Quando: Personagem do projeto muito grande, com recorte de pernas pela borda; balões de ícones/ideias e troca seca de pose. Requer character_import. Props: `len`, `fundo`, `tom`, `ideias`, `lado`, `midia`, `inicio`, `poses`. Som: `pop` (eventos do exemplo; recalcular com narrativeEvents).
- **`pensamentoVivo`**. Quando: Personagem grande com até três balões surgindo ao redor, mantendo os anteriores; ideias simultâneas, opinião e humor. Requer character_import. Props: `len`, `fundo`, `tom`, `ideias`, `poses`, `conclusao`. Som: `pop`, `ding` (eventos do exemplo; recalcular com narrativeEvents).
- **`personagemPrimeiroPlano`**. Quando: PNG grande de um lado e obra do outro, separados por divisória inclinada; troca de poses a cada 0,8 s. Props: `len`, `titulo`, `fundo`, `tom`, `cena`, `poses`, `humor`, `texto`. Som: `pop` (eventos do exemplo; recalcular com narrativeEvents).
- **`personagemReacao`**. Quando: O personagem entra e sai por corte, depois do acontecimento; troca de PNG no meio da reação. Props: `len`, `titulo`, `fundo`, `tom`, `cena`, `poses`, `humor`, `texto`, `em`, `ate`. Som: `pop`, `tick` (eventos do exemplo; recalcular com narrativeEvents).
- **`personagemAlternado`**. Quando: Personagem em destaque, corte para obra em tela cheia, retorno em outra posição e pose. Sem transição de corpo. Props: `len`, `titulo`, `fundo`, `tom`, `cena`, `poses`, `humor`, `texto`. Som: `pop`, `camera` (eventos do exemplo; recalcular com narrativeEvents).
- **`personagemDestaque`**. Quando: Um PNG livre de personagem da obra (ex.: Capitão América) grande, com contraluz na cor da luz, brilho nas bordas, sombra no chão, respiração leve e entrada com antecipação; obra desfocada ao fundo em parallax 2.5D (3 camadas). Use no lugar do Nox quando o personagem da obra é o assunto. Props: `personagem`, `midia`, `inicio`, `luz`, `palavra`, `fundo`, `tom`. Som: `whoosh-lento` na entrada; `impact` se houver palavra.
- **`elencoCinema`**. Quando: Cena cinematográfica num plano contínuo (sem corte seco) com 1 a 10 PNGs de personagens ou empresas, em 2.5D com câmera virtual (zoom, panorâmica, dolly, inclinação) e parallax. Um roteiro de passos divide o beat: mostra todos, foca um (os outros escurecem, desfocam e recuam), escreve texto brilhante em Anton atrás/ao lado/em cima, dá zoom no texto, desliza para o lado, passa ao próximo e pode voltar a um já mostrado. Introduções de lista ('os 4 mais perigosos') e troca de personagem ou empresa. Props: `personagens`, `roteiro`, `luz`, `fundo`, `tom`, `vinheta`, `sombraBaixo`, `fundoTroca`. Som: `whoosh` grave na entrada; `swish` a cada troca de foco; impacto + clarão nos passos com flash; zoom-texto com subida (`riser`) curta.
- **`apresentacaoPersonagem`**. Quando: Apresentação de personagens em PNG livre. modo atos (padrão): 1 a 10 personagens em atos no mesmo plano (2.5D com parallax, ideal para introduções): em cada ato o herói salta com antecipação e assenta com peso (sombra no chão reage), o título NEON gigante acende ATRÁS dele, o herói desliza para o lado com overshoot e o título/subtítulo acompanham, a descrição acende em neon ao lado da cabeça, a câmera vai até ela com inércia e volta ao herói; na troca tudo gira 180° com luz varrendo, o fundo muda de cor (cortina circular ou fade) e o próximo ato revela outro personagem. Contraluz na cor do ato, faíscas na frente e vinheta de cinema. modo cartaz: abertura de cartaz de cinema com vários PNGs juntos (veja a variante cartaz). Props: `modo`, `atos`, `fundo`, `troca`, `flash`, `vinheta`, `sombraBaixo`, `cartaz: personagem`, `cartaz: grupo`, `cartaz: titulo`, `cartaz: cor`, `cartaz: tom`, `cartaz: fundo`, `cartaz: foco`, `cartaz: aproximacao`, `cartaz: faixas`, `cartaz: flash`, `cartaz: atrasoLetra`. Som: atos: `whoosh-lento` na troca de ato, `impact` quando o herói assenta. cartaz: impact-grave-eco no clarão (0 s), `tick` baixo por letra ou `impact` quando a palavra assenta (~30% do beat), `riser-reverso` terminando no fim do mergulho. *Entrada atual do catálogo do Content Lab. O catálogo é a referência final: esta cena está sendo reescrita em outra sessão, então confira `motion_kit` antes de usar.*
- **`confronto`**. Quando: Confronto de cinema (campo e contracampo) entre dois personagens em PNG: abre no plano dos dois com a luz dividida (uma cor de cada lado) e faixas de cinema; cada fala vira um plano sobre o ombro (quem fala nítido em plano médio; quem ouve é um ombro escuro e desfocado na borda), com troca em chicote (whip pan) e as palavras acendendo uma a uma em neon junto da cabeça; fecha no plano dos dois. Para debates, discussões famosas da obra (parafraseadas, nunca falas inventadas como canônicas), dilemas entre dois lados (Batman x Coringa, Goku x Vegeta). Props: `a`, `b`, `falas`, `titulo`, `fechamento`, `midia`, `inicio`, `fundo`, `tom`. Som: `whoosh-rapido` em cada troca de plano (chicote); `sub` baixo na abertura; nenhum som sobre as palavras.
- **`vozNarrador`**. Quando: A voz em destaque: o personagem do projeto (ou um PNG `midia`) à frente, com contraluz, e atrás dele uma onda sonora QUADRADA gigante que reage à narração de verdade (no render lê o áudio da narração montada; sem áudio, pulsa nas palavras da transcrição; na prévia, um envelope sintético). 2.5D: a onda distante anda menos que o personagem; a câmera empurra devagar e respira com o volume. Use em trechos de fala sem imagem forte da obra, abertura com a voz do narrador, opinião e chamadas diretas ao público. Props: `estilo`, `cor`, `texto`, `midia`, `humor`, `pose`, `barras`, `fundo`, `tom`. Som: nenhum: a própria narração é o som; no máximo um `whoosh-lento` na entrada.
- **`cta`**. Quando: Encerramento: nome do canal (opcional), personagem trocando de pose, pergunta para os comentários; com midia e video, vira a chamada para o vídeo completo (a thumbnail num painel com o título embaixo) Com luz de cinema, clarões em cada entrada e push-in. Props: `pergunta`, `titulo`, `botao`, `tom`, `midia`, `video`. Som: —.

### Conceitos narrativos (16)

Relações, causas, hipóteses e percursos sobre a obra. Orientação editorial de quando usar: [cenas narrativas](cenas-narrativas.md).

- **`dossie`**. Quando: Cruzar pistas e distinguir suspeita, hipótese e prova; não substitui a galeria sequencial. Props: `titulo`, `fundo`, `tom`, `pistas`, `conclusao`. Som: `camera`, `pop`, `ding`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`cronologiaRamos`**. Quando: Cronologia com ponto de divergência e até três desdobramentos; para sequência linear use LinhaDoTempoHQ. Props: `titulo`, `fundo`, `tom`, `origem`, `ramos`. Som: `whoosh`, `pop`, `swish` (eventos do exemplo; recalcular com narrativeEvents).
- **`revelacaoCamadas`**. Quando: Ocultações retiradas em sequência sobre uma revelação; camadas superiores saem primeiro. Props: `titulo`, `fundo`, `tom`, `revelacao`, `camadas`, `conclusao`. Som: `whoosh`, `whoosh-rapido`, `impact`, `sub` (eventos do exemplo; recalcular com narrativeEvents).
- **`contradicao`**. Quando: Uma afirmação é riscada quando a evidência entra; não é uma comparação simétrica. Props: `titulo`, `fundo`, `tom`, `afirmacao`, `prova`, `veredito`, `virada`. Som: `whoosh`, `error`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`efeitoDomino`**. Quando: Encadeamento causal de consequências em cascata, com tombamento progressivo. Props: `titulo`, `fundo`, `tom`, `etapas`, `conclusao`. Som: `impact`, `sub` (eventos do exemplo; recalcular com narrativeEvents).
- **`constelacao`**. Quando: Relações simultâneas ao redor da tese; não é o percurso entre nós de BrainstormHQ. Props: `titulo`, `fundo`, `tom`, `tese`, `ideias`, `ligacoes`. Som: `pop`, `tick`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`bifurcacao`**. Quando: Comparar possibilidades mutuamente exclusivas e realçar a escolha; rotular hipótese. Props: `titulo`, `fundo`, `tom`, `pergunta`, `opcoes`, `escolhida`, `conclusao`, `virada`. Som: `pop`, `swish`, `impact`, `sub` (eventos do exemplo; recalcular com narrativeEvents).
- **`limiar`**. Quando: Identificar o cruzamento de um limite; valores precisam de fonte ou simulação. Props: `titulo`, `fundo`, `tom`, `de`, `valor`, `limite`, `maximo`, `rotulo`, `antes`, `depois`, `fonte`. Som: `tick`, `error`, `ding` (eventos do exemplo; recalcular com narrativeEvents).
- **`balancaCusto`**. Quando: Pesar ganho contra sacrifício; inclinação é julgamento editorial declarado. Props: `titulo`, `fundo`, `tom`, `ganho`, `custo`, `pesoGanho`, `pesoCusto`, `fonte`. Som: `camera`, `swish`, `impact`, `sub` (eventos do exemplo; recalcular com narrativeEvents).
- **`ecoVisual`**. Quando: Reconhecer recorrências através de sobreposição de fontes, sem confundir continuidades. Props: `titulo`, `fundo`, `tom`, `ocorrencias`, `motivo`. Som: `camera`, `tick`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`pecaAusente`**. Quando: Tornar a lacuna visível e revelar a peça só quando existir evidência. Props: `titulo`, `fundo`, `tom`, `contexto`, `ausente`, `pergunta`, `revelar`, `virada`. Som: `camera`, `tick`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`convergencia`**. Quando: Frentes independentes avançam em paralelo para o mesmo acontecimento. Props: `titulo`, `fundo`, `tom`, `frentes`, `encontro`. Som: `camera`, `whoosh-lento`, `impact`, `sub` (eventos do exemplo; recalcular com narrativeEvents).
- **`vinculo`**. Quando: Mostrar como uma relação muda após um acontecimento, mantendo os dois personagens em quadro. Props: `titulo`, `fundo`, `tom`, `pessoas`, `antes`, `depois`, `acontecimento`, `virada`. Som: `camera`, `impact` (eventos do exemplo; recalcular com narrativeEvents).
- **`memoria`**. Quando: Abrir uma lembrança sobre o momento presente e retornar a ele; identificar a fonte de cada cena. Props: `titulo`, `fundo`, `tom`, `presente`, `lembranca`, `retorno`. Som: `camera`, `swish`, `whoosh-lento` (eventos do exemplo; recalcular com narrativeEvents).
- **`duplaVida`**. Quando: Alternar o foco entre duas responsabilidades simultâneas sem escolher vencedor. Props: `titulo`, `fundo`, `tom`, `lados`, `trocas`. Som: `camera`, `swish` (eventos do exemplo; recalcular com narrativeEvents).
- **`trilhaViva`**. Quando: Linha do tempo navegável para contar uma história em capítulos (5, 20, 40, quantos forem). A câmera corre de lado pela linha; cada beat é um movimento: de um capítulo a outro, entrando num deles (tela cheia, a mídia toca) ou saindo de um para voltar à linha. Para trás, rebobina: tela escurece, ícone de voltar no alto e linhas de fita. Reutilize a mesma lista de capítulos em beats diferentes ao longo do vídeo para voltar à linha depois de outras cenas. Props: `len`, `fundo`, `tom`, `titulo`, `capitulos`, `de`, `ate`, `entrar`, `sair`, `fragmentos`. Som: `whoosh`, `whoosh-lento`, `camera` (eventos do exemplo; recalcular com narrativeEvents).

### Montagens 2D (11)

Recortes, faixas, enquadramentos, páginas e fichas sobre imagens planas. Orientação: [montagens e transições 2D](montagens-2d.md).

- **`pagina`**. Quando: Página HQ de 2–3 painéis em sequência (mídia ou personagem), com onomatopeia e conclusão digitada. Props: `paineis`, `conclusao`. Som: —.
- **`comparacao`**. Quando: Dois lados frente a frente (obras, versões, escolhas) com VS e veredito. Props: `esquerda`, `direita`, `veredito`. Som: —.
- **`ficha`**. Quando: Ficha de atributos com barras e carimbo (personagem, poder, comparação de stats). Props: `titulo`, `itens`, `carimbo`, `midia`, `humor`. Som: —.
- **`formula`**. Quando: Princípio como fórmula com cartas; cartas podem virar; carimbo final com zoom. Com luz de cinema, fundo grade-neon, câmera que segue cada termo e carimbo em neon. Props: `titulo`, `termos`, `operadores`, `carimbo`, `humor`, `fundo`, `tom`. Som: —.
- **`lista`**. Quando: Lista como fichas empilhadas em perspectiva com ✓ (etapas, erros, exemplos) Com luz de cinema e câmera que desce e aproxima a cada ficha. Props: `titulo`, `subtitulo`, `prefixo`, `itens`, `conclusao`, `humor`, `fundo`, `tom`. Som: —.
- **`montagemEncaixe`**. Quando: Recortes diagonais com bordas de tinta e contorno azul ou vermelho entram em sequência; o último cresce até tela cheia e o contorno desaparece na ampliação. Props: `len`, `titulo`, `fundo`, `tom`, `cenas`. Som: `camera`, `whoosh-lento` (eventos do exemplo; recalcular com narrativeEvents).
- **`enquadramentoAlternado`**. Quando: Cortes secos alternam imagens ou vídeos alinhados, com rótulo e foco configurável por fonte. Props: `len`, `titulo`, `fundo`, `tom`, `cenas`, `ordem`. Som: `camera`, `swish` (eventos do exemplo; recalcular com narrativeEvents).
- **`faixasSequenciais`**. Quando: Até três fontes dividem a tela; a faixa ativa expande e toca, enquanto as outras congelam e escurecem. Props: `len`, `titulo`, `fundo`, `tom`, `cenas`. Som: `swish` (eventos do exemplo; recalcular com narrativeEvents).
- **`divisaoResolvida`**. Quando: Duas fontes em tela dividida; a divisória se desloca até a escolhida preencher o quadro. Props: `len`, `titulo`, `fundo`, `tom`, `cenas`, `escolhida`, `virada`. Som: `whoosh-lento` (eventos do exemplo; recalcular com narrativeEvents).
- **`legendaVirada`**. Quando: Mesma mídia, expressão curta com palavra riscada e substituída no instante da virada. Props: `len`, `titulo`, `fundo`, `tom`, `cena`, `prefixo`, `antes`, `depois`, `sufixo`, `virada`. Som: `type` (eventos do exemplo; recalcular com narrativeEvents).
- **`telafinal`**. Quando: Tela final do vídeo longo, depois da narração (5–20 s, o tempo dos elementos finais do YouTube): página HQ ComicPageCTA com dois quadros de vídeo, a bolinha do canal no meio e o personagem acenando; a trilha continua e sai em fade (precisa de personagem). Props: `titulo`, `esquerda`, `direita`, `manchete`, `chamada`, `inscricao`, `canal`, `pose`, `icone`, `pagina`. Som: —.

### Profundidade 3D (4)

Câmera virtual sobre painéis e quadros. Exige WebGL no render; é destaque (no máximo 1 a cada ~30 s).

- **`paineis3d`**. Quando: Voo de câmera por painéis HQ no espaço: cada painel é uma imagem da obra; linha do tempo, sequência de casos ou abertura de capítulo. Props: `paineis`, `conclusao`, `fundo`, `tom`. Som: —.
- **`carrossel3d`**. Quando: Anel de quadros que orbita e para no destaque, que cresce à frente: comparar várias obras, versões ou fases sem cortar entre elas (2–6 quadros). Props: `quadros`, `destaque`, `legenda`, `fundo`. Som: `whoosh-longo-sintetico` na entrada; `impact` quando o destaque para.
- **`tunelQuadros`**. Quando: A câmera voa por uma fila de quadros no espaço e atravessa o último, onde a palavra de impacto estala: sensação de avanço, escalada ou descida (3–7 quadros). Props: `quadros`, `palavra`, `fundo`. Som: `riser-sintetico` durante o voo; `impact` na palavra.
- **`palavraProfunda`**. Quando: Palavra gigante ENTRE a obra escurecida ao fundo e um recorte PNG à frente, com extrusão girando devagar no espaço (ou de frente, só com parallax, com girar false). Props: `palavra`, `midia`, `recorte`, `cor`, `fundo`, `girar`. Som: `impact` na entrada; `sub` se a palavra for o clímax.

### Motion design (6)

Número neon, frase, símbolos, ranking, abertura de capítulo e confronto de jogo de luta sobre fundos do kit.

- **`frase`**. Quando: Respiro: frase em caixas Anton com contorno que entram linha a linha sobre um fundo que varia, com luz de cinema; pode riscar uma palavra e fechar com destaque gigante. O estilo troca o jeito de entrar sem perder a caixa e a borda. Props: `linhas`, `riscar`, `destaque`, `humor`, `fundo`, `tom`, `estilo`. Som: —.
- **`numero`**. Quando: Número gigante em cena: o valor conta como neon (uma cor, sem caixa) sobre a grade-neon, com push-in de câmera, soco com clarão e tremor quando assenta, partículas de luz e marcos que acendem ao longo da contagem. Dados, porcentagens, valores. Props: `valor`, `de`, `sufixo`, `rotulo`, `tendencia`, `fonte`, `marcos`, `humor`, `fundo`, `tom`. Som: —.
- **`cuboRevelacao`**. Quando: Cubo que gira 90° a cada face, com solavanco de stop motion: listas curtas e viradas ('por outro lado…') sem cortar a cena (2–4 faces). Props: `faces`, `fundo`. Som: `tick` ou `swish` a cada giro; sem trilha de impacto.
- **`hudGame`**. Quando: Confronto de jogo de luta: dois lutadores (PNG recortado de personagem, pessoa ou empresa), um de cada lado, frente a frente, com o HUD de jogo de luta em cima (retrato, nome, barra de vida e relógio). Roteiro fixo: degraus de pixel abrem, os dois entram e um VS gigante bate no centro; ROUND e FIGHT! estouram; em cada golpe quem ataca recua, avança e acerta, a câmera dá um soco no contato, a tela treme, sai um estouro de HQ com a onomatopeia e a barra de quem apanha cai (a branca de dano vem atrás). Se uma vida zera, K.O. em neon e o perdedor fica cinza. Use para rivalidades (Goku x Vegeta, Marvel x DC, duas empresas), 'quem venceria', virada de capítulo com disputa. Não é barra de vida solta: sempre dois lados. Props: `esquerda`, `direita`, `golpes`, `rodada`, `texto`, `final`, `tempo`, `fundo`, `tom`. Som: `riser` no começo e `impact` no VS (~8% do beat); `laser-8bit` no FIGHT! (~33%); `impact` + `tapa` em cada golpe; `game-over-8bit` no K.O..
- **`ranking`**. Quando: Ranking em contagem regressiva (top 3 a top 10): os itens ficam numa fila de painéis de HQ em 2.5D e a câmera viaja do último colocado até o primeiro. Abre num plano geral com o título em neon; em cada posição o painel em foco cresce à frente, o número acende gigante atrás dele, nome e valor estouram embaixo e os outros recuam no escuro. O nº 1 chega com antecipação, clarão, raios de luz e tremor. Para listas ('os 5 vilões mais fortes', 'as 3 maiores bilheterias'); para apresentar personagens sem ordem, use elencoCinema. Props: `itens`, `titulo`, `luz`, `fundo`, `tom`. Som: `whoosh-rapido` em cada troca de posição; `riser-reverso` antes do nº 1 e `impact` + `sub` na chegada dele.
- **`capitulo`**. Quando: Abertura de capítulo (virada de capítulo do roteiro): número do capítulo gigante em contorno com meio-tom ao fundo, CAPÍTULO N em neon, título caindo letra a letra, subtítulo opcional, trilha de capítulos embaixo (anteriores acesos, o atual carregando) e, com `midia`, uma tira de filme com a cena da obra atrás do título. Faixas de cinema; no fim a câmera mergulha no número e entrega ao próximo beat. Não usar para o gancho (use titulo). Props: `numero`, `titulo`, `subtitulo`, `total`, `midia`, `inicio`, `cor`, `mergulho`, `fundo`, `tom`. Som: `riser` curto no começo, `impact` quando o título assenta (~0,6 s), `whoosh-lento` no mergulho final.

### Transições entre mídias (2)

Passagem orgânica de uma mídia para outra. Não encadear duas transições orgânicas seguidas.

- **`transicaoLiquida`**. Quando: Transição orgânica: uma bolha líquida ondulante nasce num ponto e se espalha até cobrir a tela, com borda de cor e gotas; por dentro aparece a próxima mídia. Props: `cena`, `proxima`, `cor`, `origem`, `tom`. Som: `whoosh-longo-sintetico`; `boing-elastico` em tom leve.
- **`transicaoOnda`**. Quando: Transição orgânica: uma borda em onda senoidal varre a tela (sobe no vertical) com espuma e bolhas na crista, trazendo a próxima mídia. Props: `cena`, `proxima`, `cor`, `tom`. Som: `whoosh-lento` ou `swish`.

## Fundos

Escolha o fundo entre as opções aceitas pela cena (`motion_kit`). Os nomes e a ordem vêm do catálogo.

- **`estrelas`**. Quando usar: Fundo padrão de `titulo`; também uma das opções de `frase`, sem disputar a palavra gigante.
- **`espiral`**. Quando usar: Padrão de `personagem`: giro hipnótico nas cores de destaque, para reação, humor e opinião.
- **`meio-tom`**. Quando usar: Pontilhado de HQ em grade regular; alterna com `halftone` e `estrelas` para não repetir a mesma base.
- **`solido`**. Quando usar: Cor sólida; `tom` escolhe a cor (preto por padrão em `frase`). Em `titulo`, `tom` branco deixa as letras vermelhas.
- **`grade-neon`**. Quando usar: Piso em perspectiva com linhas neon (estilo Tron; `tom` muda a cor): título de capítulo ou tema de jogo/tecnologia, com moderação.
- **`gradiente`**. Quando usar: Degradê vertical de cinema (vermelho → preto por padrão; `tom` muda a cor do alto): abertura em cartaz, títulos de capítulo e letras em queda.
- **`papel`**. Quando usar: Papel amassado de facetas, para quando o suporte de papel faz parte do assunto. Não é a base estética do canal.
- **`papel-dobras`**. Quando usar: Papel com vincos mais realistas; mesma regra de `papel`, quando o vinco serve à ideia.
- **`halftone`**. Quando usar: Pontilhado quente em tom de papel (antigo nome "papel" do canal) e padrão de `evidencia`; base estética preferida.
- **`quadrinhos`**. Quando usar: Colagem grande de painéis de HQ, sem emendas, desfocada e com vinheta; ambienta sem roubar a atenção.

Paleta de tons (`tom` e `cores`): `amarelo`, `vermelho`, `azul`, `branco`, `tinta`. `cores` aceita também `#RRGGBB`.

## Sons

Nomes válidos em `beat.sfx[].name`. Origem como registrada em brand-docs.js: CC0 (Freesound), Pixabay / acervo do criador, ou original procedural (síntese própria, sem amostra de terceiros). Conferir a licença por arquivo no registro do Content Lab antes de publicar.

- **`pop`**. Quando: Personagem entra no aparte, balão estala, caixinha ou recorte aparece.. Origem: CC0 (Freesound).
- **`tick`**. Quando: Cada degrau de um número subindo.. Origem: Original (procedural).
- **`type`**. Quando: Texto sendo digitado.. Origem: Pixabay / acervo do criador.
- **`whoosh`**. Quando: Corte seco para cena nova (alterna com swish).. Origem: CC0 (Freesound).
- **`swish`**. Quando: Corte seco para cena nova (alterna com whoosh).. Origem: CC0 (Freesound).
- **`impact`**. Quando: Palavra gigante, título ou virada, no quadro em que bate.. Origem: CC0 (Freesound).
- **`sub`**. Quando: Camada grave junto do impact, só nas viradas fortes.. Origem: CC0 (Freesound).
- **`glitch`**. Quando: Erro, “não é bem assim”.. Origem: Original (procedural).
- **`riser`**. Quando: Tensão antes da revelação; termina no corte.. Origem: Pixabay / acervo do criador.
- **`riser-reverso`**. Quando: Prato invertido que cresce até o corte; comece ~2,9 s antes da revelação.. Origem: Pixabay / acervo do criador.
- **`ding`**. Quando: Valor final de um número.. Origem: Pixabay / acervo do criador.
- **`error`**. Quando: Erro, “não é bem assim”.. Origem: Pixabay / acervo do criador.
- **`camera`**. Quando: Painel da HQ ou frame da obra entrando.. Origem: CC0 (Freesound).
- **`clique`**. Quando: Caixinha de inscrição ou like sendo clicada.. Origem: CC0 (Freesound).
- **`sino`**. Quando: Sininho, notificação, “acertou”. Meme: no máximo 1 a cada 1–2 min.. Origem: CC0 (Freesound).
- **`explosao`**. Quando: Revelação enorme. Meme: no máximo 1 a cada 1–2 min.. Origem: CC0 (Freesound).
- **`tapa`**. Quando: Piada física, correção seca.. Origem: CC0 (Freesound).
- **`tapa-eco`**. Quando: Tapa de meme, com eco. No máximo 1 a cada 1–2 min.. Origem: CC0 (Freesound).
- **`whoosh-rapido`**. Quando: Cortes de ritmo acelerado.. Origem: CC0 (Freesound).
- **`whoosh-lento`**. Quando: Transição longa, voo de câmera, entrada de capítulo (~1 s antes).. Origem: CC0 (Freesound).
- **`boom-sintetico`**. Quando: Impacto grave sintetizado (~0,75 s), outro timbre além do impact. Compare na mesma cena.. Origem: Original (procedural).
- **`ding-sintetico`**. Quando: Valor final ou acerto, sintetizado (~0,65 s), outro timbre além do ding.. Origem: Original (procedural).
- **`riser-sintetico`**. Quando: Subida de tensão sintetizada (1,5 s); termina no corte. Outro timbre além do riser.. Origem: Original (procedural).
- **`whoosh-longo-sintetico`**. Quando: Passagem longa sintetizada (~1,2 s) para transição de câmera, outro timbre além do whoosh-lento.. Origem: Original (procedural).
- **`whoosh-curto-sintetico`**. Quando: Passagem curta sintetizada (~0,28 s) para corte seco, outro timbre além do whoosh.. Origem: Original (procedural).
- **`impacto-grave-eco`**. Quando: Impacto de cinema com eco longo (~2,4 s) na revelação ou virada máxima. Sintetizado; no máximo 1 a cada 1–2 min.. Origem: Original (procedural).
- **`queda-grave`**. Quando: Reação de desânimo, voz grave descendente (~1,25 s), em piada de decepção. Meme: no máximo 1 a cada 1–2 min.. Origem: Original (procedural).
- **`erro-duplo`**. Quando: Dois bipes de erro de sistema (~0,62 s) para “errado”, “não é bem assim”. Outro timbre além do error.. Origem: Original (procedural).
- **`arranhao-disco`**. Quando: Arranhão de disco que para (~1,1 s): interrupção, “pera aí”, mudança brusca de assunto.. Origem: Original (procedural).
- **`trombone-triste`**. Quando: Wah-wah descendente (~2,45 s) para fracasso cômico. Meme: no máximo 1 a cada 1–2 min.. Origem: Original (procedural).
- **`buzina-tripla`**. Quando: Buzina de ar em três toques (~1,85 s) para comemoração exagerada. Meme: no máximo 1 a cada 1–2 min.. Origem: Original (procedural).
- **`boing-elastico`**. Quando: Mola de desenho (~0,95 s): pulo, quique, objeto ou personagem que salta.. Origem: Original (procedural).
- **`grilos`**. Quando: Silêncio constrangedor (~2,5 s, estéreo), depois de piada sem graça ou pergunta sem resposta.. Origem: Original (procedural).
- **`fanfarra-curta`**. Quando: Tá-dá curto (~1,45 s) para revelação, conquista ou apresentação.. Origem: Original (procedural).
- **`bip-censura`**. Quando: Bip de 1 kHz (0,8 s) cobrindo palavrão ou spoiler; corte o comprimento conforme a palavra.. Origem: Original (procedural).
- **`clang-metal`**. Quando: Pancada metálica (~1,8 s): espada, armadura, objeto de metal ou golpe seco de efeito.. Origem: Original (procedural).
- **`registradora`**. Quando: Caixa registradora (~1,25 s) para dinheiro, bilheteria, orçamento ou lucro.. Origem: Original (procedural).
- **`stinger-suspense`**. Quando: Golpe dramático dissonante (~2,5 s, estéreo) para revelação sombria ou reviravolta.. Origem: Original (procedural).
- **`swipe`**. Quando: Passagem de dedo na tela (~0,42 s, esquerda para direita): troca de card, lista ou tela.. Origem: Original (procedural).
- **`moeda-8bit`**. Quando: Moeda de jogo retrô (~0,6 s): ponto ganho, acerto, item coletado.. Origem: Original (procedural).
- **`game-over-8bit`**. Quando: Fim de jogo retrô (~1,65 s): derrota, plano que deu errado.. Origem: Original (procedural).
- **`laser-8bit`**. Quando: Disparo de laser retrô (~0,32 s): tiro, raio, ataque de energia em tom de jogo.. Origem: Original (procedural).

## Beat

Campos de cada beat (contrato `contentlab-motion-v1`). Os beats ficam em ordem e contíguos: o `at` do próximo é o `at` mais o `duration` do anterior.

- **`scene`**: um nome da seção Cenas. **`at`** e **`duration`** em segundos; **`props`** conforme a cena.
- **`sfx`**: até 16 itens `{ name, at, volume }`; `name` da seção Sons, `at` em segundos relativos ao beat (de -2 a 120), `volume` de 0 a 1 (padrão 0,5). Um som por evento; no máximo dois em camada.
- **`transicao`**: `fluida` (padrão) faz o beat anterior se dissolver por baixo do novo e o fundo se transformar sem cortar; `corte` é troca seca, com `flash` opcional. Use `corte` só para golpe proposital (virada, susto).
- **`flash`** (padrão `true`): clarão que acompanha a troca seca; o canal o usa junto de `transicao: corte`.
- **`legenda`** (opcional): Short (9:16): legenda palavra a palavra o tempo todo, acima da interface do Shorts. Vídeo longo (16:9): legenda só no gancho dos primeiros segundos e nos apartes do personagem. Nos demais beats, `legenda: false`.
- **`extras`** (até 6, por cima da cena; tempos relativos ao beat): `tipo: "caixinha"` com `preset` (inscricao, inscricaoClara, instagram, like, sininho, comenta, produto, curso, opiniao, spoiler, fonte, livre), `texto`, `canto` (superior-esquerdo, superior-direito, inferior-esquerdo, inferior-direito), `at`, `duracao`; ou `tipo: "recorte"` com `midia: "media:<id>"` (PNG transparente), `lado`, `tamanho`, `at`, `duracao`, `giro`; ou `tipo: "falaFlutuante"` com `ancora`, `ancoraFim`, `lado`, `afastamento`, `palavras`, `passo`, `at`, `tamanho`, `destaque`, `entrada`, `cor` (palavra-chave da narração no espaço vazio ao lado da cabeça do personagem da obra, sincronizada com a fala; sem caixa e sem contorno, sombra suave; grotesca pesada (Inter Black). Não usar junto da legenda no mesmo trecho); ou `tipo: "ondaSonora"` com `posicao`, `estilo`, `cor`, `tamanho`, `barras`, `at`, `duracao` (onda quadrada discreta que reage à narração por cima de qualquer cena (lê o áudio da narração montada no render). Use em trechos só de voz, cenas paradas de texto ou para marcar quem está falando; não use junto da legenda na base). Caixinha: CTA pequeno de meio de vídeo, num canto, sem parar o vídeo: entra com antecipação, faz o gesto (clique vira INSCRITO/SEGUINDO, sino balança, like estoura) e sai. Ao longo do vídeo: inscrição perto de 20%, like perto de 55%, sininho ou instagram depois de 60%, produto/curso quando o assunto toca no que está na descrição, comenta perto do fim. Não repetir a mesma em seguida (no mínimo ~60–90 s entre caixinhas), nunca sobre o rosto, a legenda ou uma fala importante; som: pop na entrada e clique no gesto. Recorte: `saida` corte (padrão: some de uma vez) | voar (adesivo de meme: afunda e sai voando para cima girando). Extras com variantes aparecem na Documentação como `caixinha:inscricao`, `caixinha:inscricaoClara`, `caixinha:instagram`, `caixinha:like`, `caixinha:sininho`, `caixinha:comenta`, `caixinha:produto`, `caixinha:curso`, `caixinha:livre`, `recorte:voar`, `ondaSonora:canto`, `ondaSonora:base`, `ondaSonora:blocos`.
- **`obra`** (opcional): `filme`, `desenho`, `serie`, `jogo`, `hq` ou `outro`; filme, desenho e série saem espelhados em qualquer cena e com TV forte na evidência. **`espelhar`** (opcional) força ou desliga o espelhamento. **`moldura`** (opcional): `{ obra, subtitulo, estilo: hq|cinema|cantos, marca }`, `true` ou `false`; ligada por padrão na cena crua da obra (evidencia cheia sem câmera, fala ou reação).
- **`faixas`** (opcional): `cinema` (letterbox preto que entra em 0,25 s) ou `ornamento` (faixas finas decoradas, trechos de filme) durante o beat inteiro.
- **`variantes`** (campo de cena no catálogo): outros modos da mesma cena com exemplo próprio, mostrados na Documentação como `cena:variante`.
- **`tela`** na cena `evidencia`: filtro de TV: 'leve' (ou true) | 'forte' | número 0–1. Padrão: 'forte' quando a obra do beat (ou da mídia) é filme, desenho ou série; nenhum nos outros casos. Forte = linhas de varredura, máscara RGB, borda curva com aberração, banda que rola e ruído, proporcional à menor dimensão do quadro (igual em 16:9 e 9:16).
- **`previa`** (campo de cena no catálogo, `previa.segundos`): duração da prévia de referência. Hoje: `titulo` (4 s), `frase` (5 s), `personagem` (5 s), `evidencia` (5 s), `pagina` (5 s), `numero` (5 s), `ficha` (5 s), `formula` (5 s), `lista` (5 s), `comparacao` (5 s), `cta` (5 s), `paineis3d` (5 s), `aparte` (5 s), `telafinal` (5 s), `dossie` (5 s), `cronologiaRamos` (5 s), `revelacaoCamadas` (5 s), `contradicao` (5 s), `efeitoDomino` (5 s), `constelacao` (5 s), `lupaEvidencia` (5 s), `bifurcacao` (5 s), `limiar` (5 s), `balancaCusto` (5 s), `ecoVisual` (5 s), `pecaAusente` (5 s), `convergencia` (5 s), `vinculo` (5 s), `memoria` (5 s), `duplaVida` (5 s), `trilhaViva` (5 s), `personagemClose` (5 s), `pensamentoVivo` (5 s), `montagemEncaixe` (5 s), `enquadramentoAlternado` (5 s), `faixasSequenciais` (5 s), `anotacaoCena` (5 s), `personagemPrimeiroPlano` (5 s), `personagemReacao` (5 s), `personagemAlternado` (5 s), `legendaVirada` (5 s), `divisaoResolvida` (5 s), `carrossel3d` (5 s), `tunelQuadros` (5 s), `cuboRevelacao` (5 s), `paginaDeitada` (6 s), `palavraProfunda` (4 s), `personagemDestaque` (5 s), `elencoCinema` (16 s), `transicaoLiquida` (5 s), `transicaoOnda` (5 s), `apresentacaoPersonagem` (18 s), `capaQuadrinho` (5 s), `mesaPolaroid` (6 s), `mesaQuadrinhos` (6 s), `hudGame` (7 s), `inserto` (5 s), `confronto` (9 s), `vozNarrador` (6 s), `ranking` (10 s), `capitulo` (5 s).
- **`humor`** (props de cenas com personagem): `bravo`, `feliz`, `surpreso`, `tedio`, `confuso`, `piscada`, `determinado`, `triste`. Escolhe a pose pelo tom; a expressão vem do PNG.

Regras do kit (catálogo `regras`):

- Troca de informação conforme a função e o tempo de leitura; câmera fixa ou móvel conforme a cena.
- Mostre o assunto: cenas da obra (media:<id>) quando a fala cita personagem, edição, cena ou dado; o personagem do projeto (se houver) quando a fala é reação, dúvida ou explicação.
- Palavras gigantes (titulo) no gancho e nas viradas; frase (estrelas) como respiro; repetir composição quando ajudar a continuidade.
- Sons em eventos relevantes, não em toda troca: whoosh/swish na troca, impact nas palavras gigantes, pop quando o personagem entra, tick em números, camera em painéis, riser antes do payoff.
- Beats em segundos, contíguos e em ordem (at do próximo = at + duration do anterior). Com narração, alinhe ao ponto de sentido nos tempos reais da fala.
- Números inventados para explicar uma ideia levam fonte 'simulação'; dados reais levam a fonte.
- Cena 3D (paineis3d) é destaque: no máximo 1 a cada ~30 s.
- Shorts 9:16: todas as cenas são diagramadas para vertical; o conteúdo fica entre 12% e 72% da altura e a legenda acima da interface do Shorts.
- A base do vídeo é a cena da obra; em muitos beats ela fica sozinha, em tela cheia (evidencia com cheia=true), sem motion design por cima.
- Com personagem no projeto (character_import), ele entra em opinião e humor: aparte (inteiro, subindo pela borda, pernas fora do quadro) com poses em stop motion; corpo inteiro em cena própria (personagem) só às vezes. Sem personagem, não use aparte nem a cena personagem.
- Variar quando a informação ou a intenção muda; manter elementos para continuidade.
- Caixinhas HQ de lembrete (inscreva-se, like, opinião, spoiler) e recortes PNG do que está sendo falado entram como extras ao longo do vídeo.
- Legenda palavra a palavra: nos Shorts (9:16) o tempo todo; no vídeo longo (16:9) só em trechos — o gancho dos primeiros segundos e os apartes do personagem — com legenda: false nos outros beats.
- Trecho com o áudio original da obra: o plano ganha pausas [{ em, duracao }] (em = segundo da narração montada, entre duas palavras); durante a pausa a voz para, a trilha abaixa e o beat é evidencia com som:true e inicio no trecho. Os beats seguintes andam duracao segundos para frente.
- Vídeo longo termina com telafinal (5–20 s) depois da última fala; a trilha continua até o fim e sai em fade (music.fade).
- Use imagem grande (pelo menos ~1000 px no lado maior) quando ela ocupa a tela; capa vertical entra em painel em pé (evidencia sem cheia) ou em tela cheia com foco no rosto.
- Mídia de filme, desenho ou série sai sempre ESPELHADA (flip horizontal) em qualquer cena, extra ou thumbnail do kit, e com filtro de TV forte na evidência; jogo e HQ não. Marque o tipo na importação (`obra`) ou no beat (`obra`; `espelhar: false` desliga). Texto, legenda, logo e o personagem do canal nunca espelham
- Cena da obra CRUA em tela cheia (evidencia com cheia, sem câmera, fala flutuante ou reação) leva a moldura: marca d'água do canal em cima e caixinha com o nome da obra (`moldura: { obra, subtitulo }` no beat). Mídia dentro de cena do kit não leva moldura
