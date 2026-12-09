# Composições de thumbnail do Diazverso

## Escolher e preparar a arte

Existem exatamente três modelos: **SCENIC_TYPE**, **LAYERED_OUTLINE** e **HQ_CAPTION_BOXES**. A e B são os dois slots de um vídeo longo; qualquer um dos três modelos pode ocupar cada slot. Short usa somente A em 9:16. Escolha ângulos distintos e preserve as imagens e versões aprovadas ao revisar.

Use arte de quadrinhos ou desenho com expressão e ação que sustentem a promessa. Filme ou live-action entram a pedido do criador. Importe os originais conferidos no Content Lab com origem e direitos. Nos modelos de palavra, use PNG transparente separado do cenário, conservando cabelo, mãos e silhueta e evitando rosto duplicado no fundo. Não apresente recriação editorial como frame oficial.

## Palavra cenográfica — SCENIC_TYPE

`layout: "cenografico"`. Uma única palavra alta e condensada atrás do personagem. Use **Saira Extra Condensed Black** (`scenicType.font: "saira"`, SIL OFL) como ponto de partida aprovado. A identificação da fonte das referências não é exata. Compare o desenho dos glifos, os espaços internos fechados, a densidade, altura, largura e espaçamento; esticar uma fonte inadequada não substitui essa comparação.

O kit ajusta a largura pela tinta dos glifos e pela altura, com limite de compressão. Palavras longas demais pedem encurtamento, sem cortar letras. Teste BIZARRO, COVARDIA, ENLOUQUECEU, ACABOU, ESTRANHO, GUERRA, EGOISTA e uma palavra excessiva como PARALELEPIPEDO. Em quatro letras, tente 2+2. Blocos maiores podem separar-se junto ao personagem, desde que a palavra permaneça inequívoca em 160 e 320 px. Sem barra visível entre os blocos.

A palavra ocupa quase toda a largura; comece com altura de 68% e base em 78% do quadro. Centralize e ajuste poucos pontos conforme a arte. Degradê vertical com a cor temática no topo, preservada por cerca de 60–70% da altura das letras, e branco perto da base. Brilho discreto na parte colorida e sombra de separação; sem contorno frontal ou LED neste modelo. Cenário escuro e desfocado, porém reconhecível. Luz e sombra destacam o personagem com rosto natural, sem halo exagerado.

O criador prefere as palavras sem acento: `omitAccents: true` modifica só a exibição; **EGOÍSTA vira EGOISTA**, sem trocar a palavra. Preserve a grafia original quando esse ajuste estiver desligado.

```json
{
  "label": "B", "layout": "cenografico", "text": "EGOISTA", "tone": "azul",
  "mediaId": "<png-do-personagem>", "backgroundMediaId": "<cenario>",
  "background": "cena", "texture": "nenhuma", "zoom": 1,
  "scenicType": {"font": "saira", "height": 0.68, "bottom": 0.78, "splitAt": 3, "gap": 0.24, "omitAccents": true, "colorUntil": 0.63, "glow": 0.28, "shadow": true},
  "backgroundEffects": {"blur": 6, "brightness": 0.45, "saturation": 0.7, "vignette": 0.4},
  "subject": {"x": 90, "y": 8, "width": 950, "height": 720},
  "subjectLighting": {"exposure": 1.1, "key": 0.75, "fill": 0.25, "rim": 0.6, "softness": 0.35}
}
```

Referências de linguagem visual: [Não Adivinho](https://www.youtube.com/watch?v=hFEq5eT_bEg), [Backup Reverso](https://www.youtube.com/@backupreverso) e [referência enviada pelo criador](https://youtu.be/Oc_drBy1wjY). Compare tipografia e profundidade sem copiar pessoas ou cenas, alegar fonte exata ou prever CTR.

## Palavra com contorno — LAYERED_OUTLINE

`layout: "palavra"`, `solidText: false`, `outline: "branco"`. Preenchimento luminoso atrás do recorte, contorno fino da mesma palavra ou frase à frente. Preserve expressão e leitura sem riscar os olhos. Use Anton licenciada (SIL OFL), texto curto de até quatro palavras e `texture: "nenhuma"`. `textStyle: {size,letterSpacing}`, `textY`, `textX` e `subject: {x,y,width,height}` ajustam a composição em coordenadas de 1280×720. O caractere `/` quebra em até duas linhas.

```json
{
  "label": "A", "layout": "palavra", "text": "SEM GUERRAS",
  "solidText": false, "outline": "branco", "tone": "verde",
  "mediaId": "<png-do-personagem>", "background": "preto", "texture": "nenhuma",
  "textY": 0.24, "textStyle": {"size": 215, "letterSpacing": 2},
  "subject": {"x": 280, "y": 40, "width": 720, "height": 720},
  "baseNeon": {"color": "#53FFA0", "intensity": 0.77, "height": 0.045, "curve": 0.76}
}
```

Se usar LED inferior, escolha a cor pelo personagem ou atmosfera, com arco sutil e pouca área iluminada. Ajuste brilho sem subir a faixa sobre a arte. Não use o modelo de texto sólido frontal como opção de criação.

## Caixinhas de HQ — HQ_CAPTION_BOXES

`layout: "hq"`. **Cena de apoio à esquerda**, com opacidade reduzida e máscara suave; **personagem ou cena principal à direita**, com enquadramento inteiro quando couber. Sem divisão dura. `mediaId` é a principal à direita e `mediaIdB` a cena de apoio à esquerda. Pode usar um quadro pronto quando ele já entrega essa composição.

Caixas no canto inferior esquerdo: afirmação amarela com texto preto, meio-tom fino, borda preta, inclinação discreta e sombra dura; pergunta menor vermelha com texto branco, abaixo e deslocada. Anton, caixa-alta e frases curtas. Até dez palavras somando `text` e `question`, sem repetir o título. Preserve o rosto.

`hqBoxes` ajusta `statement`, `question` e `dots`; cada caixa aceita `{x,y,width,size,rotate}` em 1280×720. No editor, caixas podem ser arrastadas. Se o Nox estiver no canto inferior esquerdo, mantenha-o atrás das caixinhas na ordem de camadas (Z). Ajuste sua altura no quadro (Y) e sua escala para que a cabeça e, se a pose permitir, a mão apareçam acima da borda superior das caixas, sem cobrir o texto. As caixas ocultam o corpo na sobreposição; não coloque a mão numa camada à frente delas. Confira a posição final na prévia.

## Nox opcional nos três modelos

Importe o pacote canônico antes de usar. Nox no **canto esquerdo ou direito**, olhando para dentro da cena, com espanto/reação pertinente. Mostre a cabeça e, no máximo, as mãos, com o corpo oculto. Confira em tamanho de celular que a reação está legível: se o Nox ficar pequeno demais, aumente a escala e ajuste o recorte, sem competir com o foco. Use `humor: "surpreso"`, a pose canônica adequada (por exemplo `pose: "assustado"`) e `characterCorner: "esquerda"` ou `"direita"`. Espelhe quando necessário para olhar para a composição. Não redesenhe o personagem e não o acrescente automaticamente a uma peça aprovada.

## Editar, conferir e salvar

A abertura do editor mostra **o arquivo atualmente vinculado**, identificado como Atual, sem filtro novo. Só depois de um ajuste aparece Prévia das alterações; segurar o botão de comparação mostra a atual. Arquivo importado é editado sobre seus pixels, sem reconstruir textos ou cenas com receita antiga. Imagem ausente precisa ser identificada como indisponível, sem substituição por uma arte aleatória.

Os três modelos permitem ajustar imagens, texto/tamanho, saturação, brilho e contraste. `grade` controla a cena e o recorte, preservando texto e caixas. Compare com a atual e confira o rosto natural. No modelo cenográfico, `subjectLighting` ajusta a exposição, luz principal, preenchimento, bordas e suavidade do recorte.

Gere pelo kit com `thumbnails_generate`, `style: "kit"` e `variants` explícitas. Em revisão, envie somente o slot alterado. Abra os PNGs e as prévias pequenas, confira legibilidade, oclusão, camadas, recorte do Nox, sombras, origem e direitos. Leia de volta `creative.packaging.thumbnailVariants` e os vínculos A/B. Não regenere uma imagem aprovada apenas para testar o editor; cancele o rascunho. Preserve os títulos e versões anteriores.
