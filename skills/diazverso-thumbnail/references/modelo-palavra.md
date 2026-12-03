# Thumbnail: quadrinhos, palavra e recorte emocional

## Escolha da arte

Priorizar artes de **quadrinhos e desenhos**, com expressão ou postura que transmita a emoção da promessa: tensão, tristeza, raiva, espanto, culpa ou determinação. Não usar PNG, foto, ator, frame ou pôster de filme/live-action por iniciativa própria. Usar arte de filme somente quando o criador pedir explicitamente. Essa regra é da thumbnail; as cenas dos vídeos continuam seguindo as necessidades do roteiro.

Pesquisar a cena e o estado narrativo que a tese pede (medo, derrota, luto), não só o personagem: um quadro famoso de outro momento pode enganar, e a thumbnail não sugere morte, dano ou derrota que a cena não mostra. Verificar se é o personagem correto e se a imagem comunica a emoção de verdade; não chamar uma expressão neutra de choro. Preferir originais com pelo menos 1800 px de altura quando o rosto ocupar grande parte da tela. Conferir resolução nativa: exportar em Full HD não cria detalhes que faltam na fonte. Buscar outra fonte quando o recorte depender de ampliar demais uma miniatura.

Separar o personagem em PNG com **alpha real**, sem pedaços de cenário, balões, títulos ou masthead da revista. Preservar cabeça, cabelo, touca, orelhas e mãos relevantes; não usar polígonos grosseiros atravessando a arte. Conferir sobre fundo contrastante. Quando autorizado pelo host e criador, ferramentas de recorte como BiRefNet/rembg podem ajudar; não instalar modelos por suposição. Se uma recriação for necessária e solicitada, usar ferramenta de imagem autorizada e registrar como arte editorial, sem apresentá-la como painel canônico. Fan art não implica licença do titular nem elimina direitos autorais.

Importar cada PNG no Content Lab assim que ficar pronto, registrar fonte e situação de direitos, abrir e conferir a mídia importada. O plugin fornece o Nox canônico; nunca redesenhá-lo.

## Camadas, de trás para a frente

1. **Fundo limpo:** cor, luz ou textura discreta que separe o assunto. Não usar colagem de quadrinhos nem moldura como padrão; escolher opção suportada pelo catálogo.
2. **Textura opcional:** meio-tom ou vinheta discreta só se não poluir ou reduzir leitura.
3. **Palavra principal** sólida, grande e brilhante em Anton, atrás do recorte.
4. **Personagem da obra**, grande e com halo preto. O rosto e a emoção precisam se ler no celular. Preservar a identidade e os elementos aprovados.
5. **Contorno fino da palavra principal**, alinhado com o preenchimento, na mesma cor e com brilho, na frente do recorte. Conferir que parte suficiente da palavra sólida continua visível.
6. **Palavra complementar opcional**, sólida em Anton, somente na frente. Sem borda pesada ou deformação arbitrária. Até quatro palavras somando os dois textos; complementar o título.
7. **Sem moldura por padrão.** Só usar se o criador solicitar outra direção.
8. **Nox canônico quando útil:** posição e escala subordinadas ao assunto e texto; pode ficar fora quando prejudicar o foco, conforme contrato e aprovação.

As cores das palavras podem variar conforme o conceito. Não inserir assinatura, nome do canal ou selo por padrão. Fundo claro ou escuro conforme contraste e promessa. A capa de referência preferida do criador é a do vídeo do **KNULL** (palavra "FRAUDE"): palavra gigante em Anton, vermelha com brilho, atrás do protagonista; contorno fino branco da mesma palavra na frente; fundo escuro e desfocado, sem colagem de quadrinhos; protagonista colorido e nítido no centro, ocupando a altura; Nox pequeno no canto inferior, sem competir. Estudar proporção, recorte, contraste e leitura em miniatura, sem copiar a arte nem tratá-la como template obrigatório.

## Receita do Content Lab

Usar **`thumbnails_generate`**, `style: "kit"`, `layout: "palavra"`. O Content Lab fornece o fundo, as camadas, as fontes e o contorno; o plugin define a direção e os parâmetros. Não escrever TSX específico do projeto nem alterar o app para cada thumbnail. Consultar `motion_kit` para o contrato atual. As medidas de estilo usam uma tela de referência 1280×720 e são escaladas pelo app; o longo é exportado em 1920×1080, com prévia de 320 px. No Short, somente A,9:16; adaptar o enquadramento e o texto para o vertical.

Direção de configuração: conferir `motion_kit` e a versão do aplicativo. Na implementação auditada do Content Lab, `background: "preto"` ou `"branco"` e `texture: "nenhuma"` são opções suportadas; omitir `border` na variante completa nova, ou desmarcar **Borda colorida** na interface. A implementação de `ThumbnailBorder` não desenha borda sem largura; não inventar flags. A configuração de uma variante deve preservar a outra e receitas aprovadas. Para deixar o Nox fora do layout palavra, omitir `humor` e `pose` em uma variante explicitamente enviada; não usar a geração automática sem variantes como garantia de ausência. Se o catálogo/versão instalada divergir, conferir o resultado e registrar a lacuna. A partir da implementação no app em 279c336, `characterPlacement: {x,y,height}` no layout palavra controla posição e altura em frações da tela. Confirmar no catálogo da versão instalada; se não houver suporte, usar controles existentes, sem inventar props. Confirmar sempre no arquivo gerado.

Completar cada variante com `label`, `mediaId` do PNG transparente, `text`, `tone`, `textY`, `humor`, `pose`, `side`, `focus` e `zoom`. O pacote do Nox precisa estar importado no projeto (`character_import`). Quando necessário:

- `subject: {x,y,width,height}` posiciona e dimensiona somente o recorte; ajustar para dar espaço à palavra e preservar os rostos. As medidas são relativas à tela 1280×720.
- `textStyle: {size,letterSpacing}` ajusta Anton sem trocar a fonte.
- `foregroundText: {text,x,y,width,size,letterSpacing,stretch,tone}` cria a palavra complementar frontal. Referência de escala para um longo: `{"text":"AMIGO","x":330,"y":500,"width":560,"size":165,"letterSpacing":1.65,"stretch":1.15,"tone":"verde"}`. Ajustar à imagem e à leitura; não impor essa posição a todos os vídeos.
- `backgroundMediaId` só quando o criador escolher outro fundo; o catálogo `quadrinhos` dispensa importar um arquivo.

O app salva a receita em `creative.packaging.thumbnailVariants`. Sem `variants`, `thumbnails_generate` reutiliza os parâmetros salvos. Para revisar somente B, enviar só B: o app preserva A e os demais metadados. Na interface, os mesmos controles ficam em **Título e thumbnail → Ajustar composição da thumbnail**. Não editar `project.json` diretamente.

## Conferência e entrega

Abrir a imagem inteira e a prévia de 320 px. Conferir o personagem e a emoção, qualidade do recorte e alpha, rosto e touca íntegros, palavra legível com preenchimento suficiente, fundo limpo, textura discreta se usada, ausência de moldura por padrão e Nox sem competir com o foco. Conferir cores e espessura no arquivo real; ajustar e gerar novamente se necessário.

Ler de volta a receita e os vínculos A/B gravados. Atualizar o kit com `deliverable_build`; não declarar aprovação humana sem o ok do criador. Publicação é manual.

## Referências de estilo aprovadas pelo criador (dez/2026)

Canais estudados: **Bart Geek** (@bartgeek) e **Aranha humana** (@LiwAranha). O que aproveitar:

- Uma única palavra grande, branca, em Anton, ocupando a largura. Tom `branco` é válido e forte; neon colorido não é obrigatório.
- Personagem em **arte 2D de quadrinho ou desenho**, colorido, grande, na frente do texto ou ocupando o quadro todo. **Nunca render 3D, modelo de jogo ou PNG de galeria** (o criador recusou o Destino 3D).
- Fundo na cor do personagem ou capa de HQ em cena cheia, sem cinza e sem preto vazio.
- **Sem meio-tom** na thumbnail (`texture: "nenhuma"`), salvo pedido do criador.
- Personagem **centralizado** quando sozinho; o rosto nunca coberto pelo texto.
- Capa de HQ inteira como arte: usar a capa como **fundo** (`background: "cena"` e `backgroundMediaId`), com `backgroundEffects` leves (sem blur) e a palavra do `text` desenhada por cima, **uma vez só**. Como `subject` é obrigatório no layout `palavra`, mandar o recorte para fora do quadro (`subject: {x: -1280, y: 0, width: 100, height: 100}`) e `solidText: true`. Nunca repetir a mesma palavra em `text` e em `foregroundText`: a de trás aparece como contorno fantasma sobre o rosto. Conferir a imagem grande, não só a prévia de 320 px.
- Balões pequenos e inclinados com uma dúvida perto do rosto (estilo Aranha humana) são opcionais; checar se o kit atual suporta antes de prometer.
