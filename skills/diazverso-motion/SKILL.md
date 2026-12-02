---
name: diazverso-motion
description: "Use para montar o vídeo Diazverso como uma composição única de motion design no Content Lab (roteiro em beats, cenas HQ do kit do Content Lab, personagem em poses, cenas das obras, som com função narrativa), no ritmo das referências do canal, a partir de roteiro aprovado e narração ou sem narração."
---

# Motion: o vídeo como composição única

O vídeo do canal é **uma composição Remotion** escrita como **roteiro em beats**, não clips colados. O kit de motion é do Content Lab (ferramenta neutra): o agente lê as cenas, props e SFX válidos em `motion_kit` e vê as cenas tocando na aba Documentação (`kit_docs`). Esta skill traz o padrão do canal para usar esse kit. O kit faz o trabalho visual:

- enquadramento e movimento de câmera quando ajudam a revelar ou orientar; plano estável quando a evidência precisa respirar;
- grão, linhas de scan e vinheta;
- palavras gigantes com aberração cromática;
- o personagem do projeto, importado com `character_import`, em poses de stop motion (no canal Diazverso, o personagem do projeto é o Nox: pacote importado de [diazverso-nox](../diazverso-nox/SKILL.md));
- painéis HQ, meio-tom e linhas de velocidade;
- tremor, clarão e efeitos somente quando reforçam um acontecimento.

O roteiro em beats diz **o que** aparece, **quando** e **com qual som**.

**Lista completa do kit:** [catálogo do kit de motion](references/catalogo-kit.md) traz todas as cenas (com quando usar, props principais e som sugerido), todos os fundos e todos os sons do Content Lab, gerados a partir do catálogo. Esta skill acrescenta o padrão do canal; se a lista e o `motion_kit` divergirem, vale o `motion_kit`. Para criar uma cena nova ou elevar uma existente no próprio kit, usar `../diazverso-criar-cenas/SKILL.md`.

## Fluxo

1. Partir do roteiro aprovado, do [padrão de edição](references/padrao-de-edicao.md) (o nível que todo vídeo e todo Short precisa ter: abertura, ritmo, personagem, imagens, áudio da obra, som, tela final) e do [padrão visual](../diazverso-core/references/padrao-visual.md). Para decisões de corte, composição, luz e movimento, consultar [direção audiovisual](references/direcao-audiovisual.md); [linguagem das referências](references/linguagem.md) fornece exemplos de função.
2. Reunir as **cenas das obras** citadas: imagens e trechos curtos, com direitos conferidos ([imagens e direitos](../diazverso-core/references/imagens-e-direitos.md)). Nomes de arquivo descritivos (`batman-1940.jpg`) ajudam a casar mídia e fala.
3. Com narração: gerar ou gravar a narração, depois **transcrever com tempos por palavra**. Ancorar cada beat no ponto da fala a que a informação visual corresponde, pelos tempos reais das palavras; não obrigar início/fim de frase como limite. Sem narração: o texto na tela conduz, e os tempos seguem a música (tempos de 0,5 s a 120 BPM).
4. Escrever os beats com as cenas de `motion_kit`: trocas de informação guiadas pela função; 1,5–3 s é referência diagnóstica, não limite. Sustentar a prova ou o respiro enquanto necessário e justificar períodos sem avanço.
   - **Gancho:** `titulo`. **Evidência:** `evidencia`, `pagina` e `comparacao`.
   - **Opinião, piada ou dúvida:** `aparte` sobre a cena, com poses; `personagem` com `poses` só às vezes. **Princípio:** `formula`. **Aplicação:** `lista`. **Dado:** `numero` (neon gigante com push-in e soco de câmera; não é mais gráfico de linha).
   - **Respiro e payoff:** `frase`. **Encerramento:** `cta`.
   - **Passagem entre beats** (`transicao` do beat que entra): `fluida` é a base; **`empurrar`** (wipe: a cena nova empurra a anterior no mesmo plano, com `direcao`) é a passagem preferida do canal entre beats de tipos diferentes, porque mantém a sensação de mesmo plano com beat novo; `janela` no gancho (a palavra do título vira a janela para a primeira cena da obra); `glitch` nas cores do personagem em erro, desmentido ou virada; `corte` com `flash` só como golpe. Quando usar cada uma: [transições e movimento](references/transicoes-e-movimento.md).
   - **Variar a forma, não só o cartão:** quando o vídeo começar a repetir painel, cartão e conexão, usar as cenas de profundidade (`carrossel3d` para comparar, `tunelQuadros` para descer por etapas, `cuboRevelacao` para ideias em giro, `paginaDeitada` para páginas e capturas, `titulo` com `modo: "empilhar"` para ganchos com fundo que muda, `palavraProfunda` para o clímax, `capaQuadrinho` para personagem ou edição em moldura de HQ, `mesaPolaroid` para reunir suspeitos ou vilões e `mesaQuadrinhos` para uma sequência de painéis de HQ caindo na mesa) e `evidencia` com `tela: "forte"` para trechos de filme. Ver [cenas narrativas](references/cenas-narrativas.md).
5. Selecionar eventos relevantes para o som, no quadro certo, e uma trilha **licenciada** abaixando sob a voz. Onde entra cada som, como criar um som novo e como buscar sons prontos no Openverse: [som](references/som.md). Música: [música](../diazverso-decupagem/references/musica.md).
6. Revisar frames de prévia antes do render: o assunto aparece? O texto é legível? Há sobreposição? A prova fica visível tempo suficiente? O movimento e a transição preservam o foco? Corrigir um achado por vez.
7. Enviar o render final à fila e encerrar o turno, conforme a [regra principal](../diazverso/SKILL.md#regras-inegociáveis). Quando o criador voltar e o render estiver concluído, conferir o vídeo, escuta completa e o kit de publicação (`../diazverso-criacao-video/SKILL.md`).

Para investigação, ramificações, revelações, mudança de vínculo (`vinculo`), lembrança e retorno (`memoria`), alternância entre responsabilidades (`duplaVida`), linha do tempo navegável por capítulos (`trilhaViva`), personagem em close (`personagemClose`) e pensamentos em balões (`pensamentoVivo`), consultar [uso narrativo das cenas do kit](references/cenas-narrativas.md). A implementação e os exemplos executáveis ficam exclusivamente no Content Lab; a lista de nomes válidos está no [catálogo do kit](references/catalogo-kit.md). Para encaixes, comparação alinhada, detalhe/contexto, faixas, anotações, retorno de imagem, texto com recorte, reações do personagem e transições 2D, ler [montagens e transições 2D](references/montagens-2d.md).

## Contrato

Cada beat segue o contrato `contentlab-motion-v1` do Content Lab:

```json
{ "id": "b001", "scene": "evidencia", "at": 12.4, "duration": 2.6,
  "props": { "midia": "media:<id>", "rotulo": "BATMAN #1 (1940)", "humor": "surpreso" },
  "sfx": [{ "name": "camera", "at": 0, "volume": 0.5 }], "flash": false }
```

- Os beats ficam **em ordem e contíguos**.
- As mídias aparecem como `media:<id>`. O editor resolve esse id e copia para a pasta pública só os arquivos citados.
- A composição também recebe os tempos das palavras, para a legenda palavra a palavra e para abaixar a trilha sob a voz. A legenda fica o tempo todo nos Shorts; no vídeo longo, só no gancho e nos apartes do personagem (`legenda: false` nos outros beats).
- O `cta` não tem nome de canal fixo: pôr `titulo: "DIAZVERSO"` nas props.

## Tradução das cenas com som original

Aplicar a [regra de seleção e idioma](../diazverso/SKILL.md#regras-inegociáveis). Com a cena em inglês:

1. Transcrever o trecho real e traduzir todas as falas, inclusive interjeições; usar início/fim reais de cada frase, sem estimar pelos tempos da narração.
2. Manter um único beat `evidencia` com o vídeo em movimento e `som: true`, dentro de uma `pausa` da narração. A tradução não reinicia nem fatia o vídeo.
3. Usar `extras` do kit: `tipo: "caixinha"`, `preset: "livre"`, `texto`, `canto`, `at` e `duracao`. `at` é relativo ao início do beat. Dividir o diálogo em frases curtas e trocar a caixinha conforme a fala; Anton, contraste alto, margens seguras e posição que preserve rostos e ação. Respeitar os limites de texto/duração do kit.
4. Não usar `props.legenda` para despejar o diálogo inteiro de uma vez. Não exibir a legenda da narração nesses beats (`legenda: false`); as caixinhas traduzem o áudio da obra. A tradução é obrigatória mesmo no vídeo longo.
5. Conferir prévias no início, meio e fim de cada troca; na retomada após o render, conferir a tradução, o sincronismo, a ausência do narrador e a volta da frase inteira depois da cena.

## Como o vídeo se monta

- **A cena da obra é a base.** Em muitos beats ela fica sozinha, em tela cheia (`evidencia` com `cheia: true`), sem motion design por cima. Nos outros, ela ganha painel, rótulo, legenda e fundo.
- **Variar com propósito.** Manter fundo, cor, enquadramento ou composição se isso ajuda a continuidade; variar quando muda a informação, emoção ou foco. Preferir Half-Tone (`halftone`) e meio-tom (`meio-tom`), alternando com estrelas, cores sólidas (`solido`) e espirais hipnóticas nas três cores de destaque. O Half-Tone é o antigo fundo pontilhado chamado papel; os IDs `papel` e `papel-dobras` são fundos distintos de papel amassado, disponíveis no kit, mas não são a base estética do canal. Não usar página decorativa como estética; páginas reais de HQ são conteúdo. Em `evidencia`, definir `fundo` explicitamente; na `telafinal`, usar `pagina: false`.
- **O personagem do projeto entra quando tem função:** opinião, dúvida, explicação, reação ou humor, em aparte ou cena `personagem`, sem quota de frequência. Ele só aparece se o pacote dele foi importado no projeto (`../diazverso-contentlab/SKILL.md`, passo 3); sem ele, o Content Lab não gera `aparte` nem a cena `personagem`:
  - **Aparte (`aparte`):** a cena da obra desfoca e o personagem aparece **inteiro**, subindo pela borda de baixo, com as pernas fora do quadro. Trocar a pose em stop motion quando muda a intenção ou gesto: corte seco do PNG, sem deformar membros; tremor só quando útil. Ele gesticula com as mãos (pensando com a mão na frente do rosto, arminha, apontando, dando de ombros, facepalm…), com um balão de ícone ou texto acima. No fim ele sai de uma vez e o fundo volta nítido.
  - **Variações de aparte:** `personagemClose` amplia o personagem e alterna ideias em balões; `pensamentoVivo` mantém até três pensamentos ao redor dele. Importar o personagem, escolher poses pelo sentido e conferir os olhos e as áreas seguras. Consultar o guia narrativo acima para props, tempos, som e continuidade.
  - **Cena `personagem` com `poses`:** a mesma troca de poses em cena própria, com texto curto de impacto ao lado.
  - **Reação no canto** (`humor` em `evidencia`): rara.
  - **Poses:** um PNG pronto por pose (gesto e olhos desenhados), com variantes sorteadas, em cada fala, escolhidos pelo tom: pergunta pensa, opinião aponta, erro é facepalm, piada é arminha ou rindo ([poses](../diazverso-nox/references/poses.md)). Manter ou trocar a pose conforme o sentido, sem rodízio obrigatório. A expressão vem do desenho da pose; `humor` só escolhe a pose pelo tom.
- **Extras por cima de qualquer cena** (campo `extras` do beat):
  - **caixinhas de CTA de meio de vídeo** (`tipo: "caixinha"`): pequenas, num canto, sem parar o vídeo; entram com antecipação, fazem o gesto e saem. Presets: `inscricao` (vermelha, botão do YouTube; o cursor clica e vira INSCRITO), `inscricaoClara` (branca, texto preto), `instagram` (cores e logo do Instagram, @diasverso), `like`, `sininho`, `comenta`, `produto` (produto recomendado na descrição), `curso` (curso na descrição), `opiniao`, `spoiler`, `fonte` e `livre` (texto do criador, raro; também traduz falas em inglês). **Ao longo do vídeo:** inscrição perto de 20%, like perto de 55%, sininho ou instagram depois de 60%, produto/curso quando o assunto toca no que está na descrição, comenta perto do fim. Nunca a mesma em seguida (60–90 s entre caixinhas), nunca sobre rosto, legenda ou fala importante; canto padrão inferior-esquerdo no 16:9 e superior-direito no 9:16. Som: `pop` na entrada e `clique` no gesto. O plano automático já põe inscrição, like e (vídeo longo) sininho;
  - **recortes PNG** do que está sendo falado, que estalam na tela em stop motion; `saida: "voar"` faz o recorte afundar e sair voando para cima (adesivo de meme);
  - **fala flutuante** (`tipo: "falaFlutuante"`, ou a prop `fala` da `evidencia`): a palavra-chave da narração, uma por vez (~0,6 s), branca, sem caixa, no espaço vazio ao lado da cabeça de quem aparece na obra. `ancora` é o ponto da cabeça (0–1); os tempos de cada palavra saem de `narration_transcript` (start da palavra − `at` do beat). Usar nos clipes da obra em que o personagem fala ou reage; não somar com a legenda no mesmo trecho;
  - **onda sonora** (`tipo: "ondaSonora"`): barras QUADRADAS que reagem à narração de verdade (o render lê o áudio da narração montada; sem áudio, pulsa nas palavras da transcrição). `posicao` (canto-inferior-esquerdo, canto-inferior-direito, base, topo), `estilo` (`barras`, `espelhada`, `blocos`, `degraus`), `cor`. Discreta, em trechos só de voz ou cenas paradas de texto; não junto da legenda na base.

### Obras de filme, desenho e série (regra fixa)

- **Mídia de obra de filme, desenho ou série sai sempre ESPELHADA** (flip horizontal) em qualquer cena, extra ou thumbnail do kit: evidência, capas, polaroides, mesas, recortes, elenco, cartaz, painéis 3D, carrossel, túnel, cubo. Jogo e HQ não espelham. Marcar o tipo na importação (`media_import_files` com `obra: filme|desenho|serie|jogo|hq|outro`) ou no beat (`obra`); `espelhar: false` no beat desliga. Só a mídia espelha: texto, legenda, logo e o personagem nunca.
- **Filtro de TV forte** nas cenas de filme, desenho e série: a `evidencia` já usa `tela: "forte"` por padrão quando a obra é desse tipo (linhas suaves, máscara RGB, borda curva, banda e ruído, proporcionais à menor dimensão, iguais no 16:9 e no 9:16). `tela` aceita `leve`, `forte` ou número 0–1.
- **Moldura em cena crua:** sempre que a cena da obra aparece sozinha, em tela cheia e na íntegra (`evidencia` com `cheia`, sem `camera`, sem fala flutuante e sem reação), entra a moldura: marca d'água DIAZVERSO no topo e, embaixo, a caixinha que abre do meio com o nome da obra (`moldura: { obra, subtitulo, estilo: "hq" | "cinema" | "cantos" }` no beat; sem nome, usa o `rotulo`). Mídia dentro de cena do kit (cartaz, capa, polaroide, elenco, evidência com câmera) não leva moldura; `moldura: false` desliga. Moldura + espelhamento + TV forte juntos descaracterizam o trecho.

## Nível de edição (referência do canal)

A base é a cena da obra em tela cheia, com cortes de 1 a 3 s; o motion entra em ilhas de 3 a 10 s (abertura, comparação, título de capítulo). Toda ilha tem câmera em movimento.

- **Do rosto para a cena:** `evidencia` com `camera: { preset: "zoomRosto", rosto: {x, y} }` começa no rosto e abre para o quadro inteiro (imagem ou vídeo); `fecharRosto` faz o inverso no fim do beat, com `faixas: true` para o letterbox entrar no fechamento. Dividir um momento longo em dois beats com a mesma mídia (um fecha no rosto, o seguinte abre dele) faz parecer o mesmo plano.
- **Abertura em cartaz:** `apresentacaoPersonagem` com `modo: "cartaz"` (vilões/heróis em PNG no degradê vermelho, palavra caindo letra a letra atrás do central, push-in até os olhos com faixas). Uma vez, no gancho.
- **Molduras de HQ:** `capaQuadrinho` (capa, painel ou polaroide; com `camera` começa no rosto e abre para a capa) e `mesaPolaroid` (mural visto de cima; o mergulho no destaque emenda com a mesma mídia em `evidencia` cheia no beat seguinte).
- **Luz de cinema em toda cena:** o kit aplica a camada compartilhada `LuzCinema` (luz-chave direcional, contraluz fino, vinheta com sombra de baixo e clarão curto nas trocas) nas cenas planas e nas narrativas. Não é prop: já vem ligada; a identidade de HQ (contorno, cor chapada, halftone nos fundos) permanece. Texto, personagem e tudo que fica na frente nunca levam halftone por cima.
- **Entradas do `titulo`:** `entrada` aceita `estouro` (padrão), `queda`, `escrito` (a palavra é traçada à mão com ponta de caneta e depois preenchida), `abrir` (abre do meio para fora com um fio de luz) `pular` (sai de baixo da tela e salta para o lugar) e `mascara` (mask reveal: uma linha de luz se abre e a palavra sobe de trás dela). Cada palavra entra quando é falada (tempos da transcrição; `tempos` fixa à mão). `saida: "mergulho"` faz a câmera entrar na última palavra e estourar na cor dela, para cair na cena seguinte.
- **Estilos da `frase`:** `estilo` aceita `caixas` (padrão), `maquina` (digitada com cursor), `carimbo` (bate no lugar com tremor), `camera` (as linhas ficam e a câmera passa de uma a outra) e `mascara` (cada caixa sobe de trás de uma linha de luz). Todos mantêm a caixa com contorno; com transcrição, cada linha entra quando a primeira palavra dela é falada.
- **Personagem em planos:** `personagem` aceita `enquadramento` (`inteiro`, `meio`, `close`) e `entrada` (`pulo`, `deslizar`). `elencoCinema` e o `cartaz` aceitam até 10 PNGs (personagens ou empresas; de 5 em diante, em duas fileiras) e `apresentacaoPersonagem` em atos, até 10 atos.
- **Cenas de ritmo e confronto:**
  - `hudGame`: **confronto de jogo de luta**, sempre com dois lados: lutador da esquerda e da direita (PNG de personagem, pessoa ou empresa; `esquerda`/`direita`: `{ nome, midia, retrato?, cor?, vida? }`), HUD em cima (retrato, nome, barra de vida, relógio), VS, ROUND e FIGHT!, `golpes` (`{ at, de, texto }`: quem ataca avança, estouro de HQ com a onomatopeia, soco de câmera, a barra de quem apanha cai) e K.O. quando uma vida zera. Variante `hudGame:empresas` (sem nocaute, `final: "EMPATE?"`). Para rivalidades e "quem venceria".
  - `confronto`: campo e contracampo de cinema entre dois PNGs (`a`, `b`, `falas: [{ de: "a"|"b", texto }]`, `titulo`, `fechamento`): plano dos dois com luz dividida, um plano sobre o ombro por fala (troca em chicote), palavras acendendo junto da cabeça. Falas parafraseadas, nunca inventadas como canônicas.
  - `ranking`: contagem regressiva de top 3 a 10 (`itens` na ordem do ranking, o primeiro é o nº 1): a câmera viaja do último ao primeiro, número gigante aceso atrás do painel, o nº 1 com raios, clarão e tremor.
  - `capitulo`: abertura de capítulo (`numero`, `titulo`, `subtitulo`, `total`, `midia` para a tira de filme): número gigante em contorno com meio-tom, CAPÍTULO N em neon, título caindo, trilha de capítulos e mergulho no número. Variante `capitulo:semMidia`.
  - `vozNarrador`: a voz em destaque, com o personagem (ou um PNG) à frente e a onda sonora quadrada gigante atrás reagindo à narração; `estilo` `espelhada` (padrão), `barras`, `blocos`, `degraus` (variantes com esses nomes). Para trechos de fala sem imagem forte, abertura com a voz do narrador, opinião e chamada direta.
  - `inserto` (cartão de flashback, print ou vídeo vertical sobre a própria mídia desfocada; `estilo` `cartao`, `flashback` ou `vertical`).
  - **Luz e sombra** (`lanterna`, `revelacao`, `silhueta`, `persianas`): o preto em volta e a luz revelando, sem escurecer nem tingir a mídia da obra; vinheta mais suave em desenho (`obra: "desenho"`). `persianas` nunca leva mídia de obra. Quando usar cada uma: [cenas narrativas](references/cenas-narrativas.md#luz-e-sombra).
  - `elencoCinema` aceita `fundoTroca: { midia, at }`: o fundo dissolve na foto do lugar e os recortes ficam (variante `elencoCinema:fundoTroca`).
- **Câmera nas cenas narrativas e de personagem:** as mesas narrativas (dossie, bifurcacao, vinculo…) têm câmera de cinema (entrada com estouro, dolly, inclinação, soco nos impactos), fundo `quadrinhos` desfocado por padrão, título neon e cards em 2.5D; o palco editorial (personagemPrimeiroPlano, personagemAlternado, enquadramentoAlternado…) também. `personagemClose` corta entre três enquadramentos a cada balão (close, plano médio do outro lado, super close em contra-plongée); `personagemReacao` dá um soco de câmera na cena quando o personagem entra. A cena `personagem` não tem mais caixa preta: texto de HQ com contorno em fundo claro (espiral) e neon em fundo escuro.
- **`paginaDeitada`** foi refeita: a página fica numa mesa escura sob uma luminária, a câmera desliza e se ergue, e `marca: { x, y, w, h }` pinta um trecho com marca-texto e aproxima; a palavra final é neon.
- **Faixas:** campo `faixas` do beat: `cinema` (letterbox preto) em momentos dramáticos, `ornamento` (faixas finas decoradas) em trechos de filme.
- **Fundos de ilha:** `gradiente` (vermelho → preto por padrão; `tom` muda a cor do alto) e `grade-neon` (piso neon estilo Tron) para títulos de capítulo.

## Fundos e acabamento

Escolher `fundo` entre as opções aceitas pela cena no `motion_kit`, não apenas pelo catálogo geral. Half-Tone (`halftone`) é o fundo pontilhado quente, anteriormente chamado papel; `meio-tom` é outra opção do kit e também é preferida no canal. O kit ainda oferece `gradiente` (degradê vertical de cinema, vermelho → preto por padrão), `grade-neon` (piso em perspectiva com linhas neon), `estrelas`, `quadrinhos` (colagem grande de painéis de HQ do kit, sem emendas, desfocada e com vinheta, para ambientar sem roubar atenção), `espiral` e `solido` (cor sólida, preta por padrão; `tom` escolhe a cor). Os papéis procedurais são distintos: `papel` tem facetas amassadas; `papel-dobras`, vincos mais realistas. Eles mudam em passos de stop motion. Disponibilidade no aplicativo não os torna o fundo padrão do canal.

- **Animação:** toda entrada e virada tem antecipação, aceleração/desaceleração e overshoot (princípios Disney); planos 2.5D com parallax em camadas e luz em toda cena; movimento rápido deixa rastro (motion blur direcional). Os dez princípios de animação profissional e onde cada um vive no kit: [transições e movimento](references/transicoes-e-movimento.md).
- **Textura:** `textura` do plano tira a cara de digital: `filme` (padrão: poeira, risco de película, exposição e oscilação de projetor sobre o grão), `papel` (soma fibra de papel, para vídeos de HQ e ensaio) ou `nenhuma` (só se o criador pedir imagem limpa).
- **Caixas:** nunca caixa ou fundo preto atrás de título ou carimbo; só a cena `frase` mantém a caixa, com borda colorida.

O fundo `espiral` cobre as duas proporções durante a rotação e o pulsar; não acrescentar máscaras ou ampliação para compensar uma falha antiga. Conferir os indicadores de foco nos cantos da revelação, carimbos de conclusão legíveis e contraste dos títulos sobre a obra. Título é opcional: omitir quando não acrescentar informação, em vez de preencher a barra por hábito.

## Shorts (9:16)

Todas as cenas do kit são diagramadas para 1080×1920:

- o conteúdo fica entre 12% e 72% da altura;
- a legenda fica acima da interface do Shorts;
- os painéis empilham, a comparação vira em cima e embaixo e a fórmula vira coluna.

O Short segue o mesmo [padrão de edição](references/padrao-de-edicao.md) do vídeo longo, no mesmo nível: cadência pela informação, abertura forte, personagem quando acrescenta função, legenda o tempo todo, trilha audível e um trecho com o áudio da obra quando houver fala marcante.

## 3D

A cena `paineis3d` do kit é aquela em que a câmera voa por painéis HQ no espaço, cada um com imagem ou vídeo da obra como textura e um rótulo. Vídeo no painel não liga áudio original; para uma fala da obra, usar a cena e a pausa apropriadas. As props de cada painel são `midia` e `rotulo`; não inventar `inicio` nessa cena: preparar o recorte da mídia antes. O render precisa de WebGL; o editor usa `gl: "swangle"`, que funciona sem placa de vídeo e leva cerca de 4 s de render por segundo de cena. É cena de destaque: escolher quando a perspectiva espacial esclarece a informação; custo/limites do motor devem ser conferidos no ambiente real.

## Thumbnail

A thumbnail sai do mesmo kit do Content Lab: a composição `KitThumb` renderiza um still de 1280×720. O contrato está em `motion_kit` (`thumbnail`):

- **modelo do canal (`layout: "palavra"` quando compatível):** composição limpa sem moldura nem colagem de quadrinhos por padrão, recorte emocional, palavra complementar à promessa e personagem sem competir; consultar [modelo](../diazverso-thumbnail/references/modelo-palavra.md) e confirmar parâmetros no catálogo;
- `layout: "centro"` (rosto grande no meio, palavra embaixo), `layout: "lado"`, `fundo: "cena"` e o VS com duas mídias ficam para casos específicos;
- um selo curto opcional.

Pelo Content Lab: `thumbnails_generate`. A direção e a revisão ficam em `../diazverso-thumbnail/SKILL.md`.

## Assets

- **Nox (o personagem do projeto no canal):** o pacote fica em `assets/brand/nox/` (o `Nox.png` canônico e `poses/` com os PNGs e o `catalogo.json`). Ele entra em cada projeto do Content Lab por `character_import` ([personagem do canal (Nox)](../diazverso-nox/SKILL.md)).
- **SFX:** os do Content Lab valem no plano (`motion_kit`). As gravações e licenças vigentes são as do aplicativo; arquivos e receitas locais do plugin são referências, não substitutos automáticos dos sons do kit. Onde cada som entra: [som](references/som.md).
- **Fonte:** Anton, em `assets/brand/fonts/anton/`.

## Limites

- O kit não busca nem licencia mídia.
- Números inventados para explicar uma ideia levam a marca "simulação".
- Prévia e render são do Content Lab, pelo MCP (`motion_preview`, `render_start`).
- Não declarar escuta, retenção ou aprovação sem arquivos reais e a decisão do criador.
