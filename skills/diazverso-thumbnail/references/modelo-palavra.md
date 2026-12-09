# Composições de thumbnail do Diazverso

## Escolher e preparar a arte

Use arte 2D de quadrinhos ou desenho em que a expressão, a pose ou a ação sustente a promessa do vídeo. A arte pode ocupar o quadro inteiro, como uma capa de HQ, ou entrar como PNG recortado com transparência real. Em B, mesmo partindo de uma capa inteira, extraia o personagem como PNG separado para posicioná-lo entre as duas camadas do texto. Se reaproveitar a capa como fundo, reenquadre e alinhe o recorte com ela ou use outra área da capa para evitar rosto duplicado.

Conserve cabelo, capuz, mãos e outros elementos importantes no recorte. Prefira originais com resolução suficiente para o tamanho do rosto na composição e verifique o alpha sobre um fundo contrastante. Use filme ou live-action só a pedido do criador. Importe a arte conferida no Content Lab e registre origem e direitos. Uma arte editorial recriada precisa ser identificada como tal.

## Montar A e B no Content Lab

Use `thumbnails_generate` com `style: "kit"` e envie `variants` explicitamente. As duas usam `layout: "palavra"`, Anton e `texture: "nenhuma"`. Escreva o texto em `text`, usando `/` para quebrar em até duas linhas. Ajuste `textY`, tamanho e espaçamento em `textStyle`, e o recorte em `subject: {x,y,width,height}`, com medidas relativas a 1280×720. Preserve o rosto e mantenha até quatro palavras. Escolha as cores de acordo com o contraste e a arte. Omitir `border` e selo. Se o Nox contribuir para a ideia, use `humor`, `pose` e `characterPlacement` com o pacote canônico importado.

### A · Texto sólido na frente

Use `solidText: true`. A frase aparece inteira sobre a arte, com sombra discreta. Comece pelo terço inferior e ajuste para preservar os olhos e a expressão. Use `tone: "branco"` como ponto de partida e aumente a separação entre texto e arte quando necessário.

- **Capa ou quadro inteiro:** ponha a mesma mídia em `mediaId` e `backgroundMediaId`, use `background: "cena"` e retire a camada de recorte da área visível com `subject: {x: -1280, y: 0, width: 100, height: 100}`. Use `backgroundEffects` com `blur: 0` para manter a arte nítida.
- **PNG recortado:** ponha o PNG em `mediaId`, deixe `subject` dentro do quadro e escolha um fundo limpo ou uma arte de apoio com `backgroundMediaId`. O texto continua na frente.

Base para uma capa inteira, substituindo o ID, o texto e a cor pelo conteúdo da produção:

```json
{
  "label": "A",
  "layout": "palavra",
  "text": "A CONTA/CHEGOU",
  "solidText": true,
  "tone": "branco",
  "textY": 0.72,
  "textStyle": {"size": 165, "letterSpacing": 2},
  "mediaId": "<id-da-capa>",
  "backgroundMediaId": "<id-da-capa>",
  "background": "cena",
  "focus": "50% 42%",
  "zoom": 1,
  "backgroundEffects": {"blur": 0, "brightness": 0.82, "saturation": 1.1, "vignette": 0.7},
  "subject": {"x": -1280, "y": 0, "width": 100, "height": 100},
  "texture": "nenhuma",
  "baseNeon": {"color": "#53FFA0", "intensity": 0.77, "height": 0.045, "curve": 0.76}
}
```

### B · Personagem entre o preenchimento e o contorno

Use `solidText: false` e `outline: "branco"`. O kit desenha o preenchimento luminoso atrás do PNG e o contorno fino da mesma frase na frente. Encaixe o personagem no texto e preserve área visível do preenchimento em cada palavra. O contorno em cima da silhueta mantém a leitura. Posicione a frase sem riscar os olhos. O personagem fica grande e nítido sobre um fundo que sustente o contraste.

Base para PNG sobre fundo escuro, adaptando escala, cor e posição à arte:

```json
{
  "label": "B",
  "layout": "palavra",
  "text": "SEM GUERRAS",
  "solidText": false,
  "outline": "branco",
  "tone": "verde",
  "textY": 0.24,
  "textStyle": {"size": 215, "letterSpacing": 2},
  "mediaId": "<id-do-png-recortado>",
  "background": "preto",
  "focus": "50% 0%",
  "zoom": 1.7,
  "subject": {"x": 280, "y": 40, "width": 720, "height": 720},
  "texture": "nenhuma",
  "baseNeon": {"color": "#53FFA0", "intensity": 0.77, "height": 0.045, "curve": 0.76}
}
```

### C · Caixinhas de HQ no canto inferior esquerdo (alternativa em teste)

Terceira composição operacional, em teste. Ocupa o slot de A ou de B no Content Lab, que só tem dois; registre no brief qual foi substituída e que a composição é `HQ_CAPTION_BOXES`. A cena inteira, um frame ou uma capa, fica em tela cheia, sem recorte do personagem, e o rosto é o ponto de foco. As caixinhas ficam no canto inferior esquerdo, como legenda de quadrinho sobre o quadro:

- **Caixa principal:** fundo amarelo com meio-tom fino, borda preta, leve inclinação e sombra dura. Texto em Anton preto, caixa-alta, de uma linha, até quatro palavras. É a afirmação, que ancora o ângulo do vídeo ("ELE ESCOLHEU FICAR").
- **Caixa secundária:** menor, vermelha, texto branco em Anton, encostada na principal e deslocada para baixo e à esquerda. É a pergunta ou a tensão que o vídeo responde ("UM FINAL FELIZ?"). Não repete o título.
- As duas juntas ocupam o terço inferior esquerdo e deixam o rosto livre. Em cena escura, clareie e dê contraste ao quadro antes de montar (veja abaixo), de modo que a legenda não seja a única coisa que se lê.

Receita no kit: `layout: "hq"`, `mediaId` com o frame ou a capa (cobre o quadro), `text` com a afirmação e `question` com a pergunta (até 60 caracteres). `hqBoxes` ajusta a posição (`x`, `y`, `width`, `size`, `rotate`) de `statement` e `question` e o meio-tom em `dots`; sem ele valem os padrões do canto inferior esquerdo. O limite desse layout é 10 palavras somando afirmação e pergunta, contra 4 nos demais. Na tela **Título e thumbnail**, clicar na miniatura abre o editor em tela cheia, onde as caixas se arrastam. Confira o PNG e a prévia de 320 px como nas demais e registre a origem e os direitos do frame.

#### Realce cinematográfico da arte

Em frames de filme escuros ou lavados, use `grade` na receita, de qualquer layout. O preset `{"preset": "cinema"}` aplica contraste em curva suave, calor nos realces, sombras em azul-petróleo, nitidez sutil e vinheta leve, e só preenche os valores que você não informou. Ajuste `contrast`, `saturation`, `brightness`, `curve`, `warmth`, `teal`, `sharpen` e `vignette` conforme a arte. O filtro atua na cena e no recorte; texto, caixinhas e borda ficam fora. Compare com o original e confirme que o rosto continua natural, sem queimar nem criar halo. No editor em tela cheia, o botão "Look cinematográfico" aplica o preset e os controles refinam o resultado.

### LED inferior nas duas

Inclua `baseNeon` em A e B. Escolha `color` em hexadecimal a partir do personagem, dos poderes ou da atmosfera da obra. Use o verde do exemplo para uma leitura de energia verde como a do Destino. Parta de `intensity: 0.77`, `height: 0.045` e `curve: 0.76`. A base fica claramente brilhante, sobe pouco e desaparece rápido em transparência. O ponto mais alto fica no centro e diminui para os lados, com curvatura sutil. O kit dá textura fina à própria faixa. Ajuste a intensidade conforme a arte sem ampliar a área iluminada se a base só precisar de mais brilho.

## Conferir e salvar

No longo, renderize A e B. Para Short, envie só A e componha para 9:16. Em revisão de uma variante, envie só a variante que mudou. Omitir a lista inteira reutiliza receitas salvas, por isso, ao aplicar este padrão a uma produção existente, envie os parâmetros atualizados explicitamente. Se a versão do Content Lab não aceitar um campo, confira `motion_kit` e informe a lacuna.

Abra os PNGs em `output/thumbnails/` e as prévias de 320 px de `output/previas/`. Verifique se rosto e texto se leem de relance, se o preenchimento em B ainda aparece, se o contorno está alinhado e se o LED fica na base. Leia de volta os vínculos A/B e `creative.packaging.thumbnailVariants`. As versões renderizadas e vinculadas aparecem na aba **Título e thumbnail**.
