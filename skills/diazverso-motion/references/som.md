# Som da edição: onde entra, de onde vem

A voz manda. Os SFX marcam o que acontece na tela, e a trilha fica por baixo. Cada som tem função perceptível: evento, ação, transição, ambiente ou antecipação. O silêncio também tem função.

## 1. Onde pôr cada som

Lista completa dos 42 sons do kit, com uso e origem: [catálogo do kit](catalogo-kit.md). Esta seção só orienta onde cada um entra.

O som cai no quadro do evento, não no começo do beat por hábito. Não sonorizar cada corte: usar corte silencioso se a voz, a música ou a continuidade já conduzirem.

| Evento na tela | Som do kit | Quando |
| --- | --- | --- |
| Corte seco que pede reforço | `whoosh` ou `swish`, alternando; `whoosh-rapido` nos cortes de ritmo acelerado | alinhar o ataque ao corte; antecipar só após escutar o arquivo atual |
| Transição longa, câmera voando, entrada de capítulo | `whoosh-lento` | ajustar o movimento à gravação atual (arquivo de ~2,16 s), conferindo o ponto de chegada |
| Botão, caixinha de inscrição ou like sendo "clicada" | `clique` | no quadro do clique da caixinha |
| Sininho, notificação, "acertou" | `sino` | no quadro em que o ícone aparece |
| Explosão, revelação enorme | `explosao` | no quadro do estouro; abaixar a trilha junto |
| Piada física, "toma!", correção seca, meme | `tapa` (seco) ou `tapa-eco` (o tapa de meme, com eco) | na palavra da piada; `tapa-eco` no máximo uma vez a cada 1–2 minutos |
| Palavra gigante, título, virada | `impact` (+ `sub` só nas viradas fortes) | no quadro em que a palavra bate |
| O personagem entra no aparte, balão estala, caixinha ou recorte aparece | `pop` | no quadro do estalo |
| Número subindo | `tick` em cada degrau e `ding` no valor final | acompanha o contador |
| Texto sendo digitado | `type` | enquanto as letras aparecem |
| Painel da HQ, frame da obra | `camera` | quando o painel entra |
| Erro, "não é bem assim" | `error` ou `glitch` | na palavra do erro |
| Tensão antes da revelação | `riser` ou `riser-reverso` | `riser` dura ~1,82 s; o prato invertido `riser-reverso` cresce por ~2,90 s até o corte. Posicionar o início para a chegada coincidir com a revelação |

Sons de meme (`tapa-eco`, `explosao`, `sino`) perdem a graça quando repetem: no máximo um a cada 1–2 minutos de vídeo longo, um por Short.

Regras:

- **Um som principal por evento**, no máximo dois em camada (por exemplo `impact` + `sub`).
- **Variar com função:** não repetir efeito por hábito; manter assinatura sonora quando intencional, alternar ou omitir quando cansar.
- **Não cobrir a fala:** corte (`whoosh`, `swish`) em 0,3; `impact`, `pop` e `camera` entre 0,35 e 0,45; `explosao` no máximo 0,35. Nunca empilhar `sub` e `impact` fortes junto da voz (satura o pico).
- **Silêncio é ferramenta:** testar pausa curta antes de virada quando útil; não interromper música ou voz automaticamente. Pontes sonoras podem manter continuidade entre planos.
- **Janela do som:** cada gesto sonorizado tem o ataque audível dentro da janela do movimento (`movimentoInício ≤ ataque < movimentoFim`, no tempo absoluto), nem antes nem depois. Medir o arquivo em segundos reais antes de alinhar e conferir no MP4, não só no plano. Movimento editorial sem som precisa ser decisão registrada, não esquecimento; não criar SFX só para cobrir movimento sem função.
- **Transições:** priorizar corte seco de **áudio** (o som para ou troca na batida; a transição visual segue [transições e movimento](transicoes-e-movimento.md); o empurrão não pede som em toda troca, o glitch leva `glitch` e a janela aceita `whoosh-lento` ou riser curto), cauda, riser completo, mudança de ambiência, J-cut/L-cut do áudio original e silêncio antes do payoff. `whoosh` só com motivo de movimento. Efeito de tensão fica com a duração real do arquivo; se não couber, antecipar no beat anterior ou encurtar com fade, nunca com corte seco.
- **Som da obra:** no plano comum, se a cena mostra um soco, uma explosão ou uma porta, o SFX combina com essa ação (soco → `impact`, porta → `camera` curto) e o vídeo da obra fica mudo. O áudio original entra só nos trechos escolhidos de 5–7 s (2–3 por vídeo longo, 1 por Short) com `pausas` no plano e `som: true` na cena, conforme o [padrão de edição](padrao-de-edicao.md).
- **Conferência da origem:** nos intervalos sem narrador, o áudio original acompanha o vídeo real da obra. Trilha/SFX criados para um painel, foto ou frame não são áudio original da obra; não criar uma pausa de narração para esse material. Escutar cada candidato, registrar fala/ação e fonte, abaixar a trilha do canal e verificar a reprodução efetiva no render.
- **A trilha se ouve:** cerca de 15–20 dB abaixo da voz enquanto ela fala (no Content Lab, `music.volume` ≈ 0,8 e `music.duck` ≈ 0,55), em volume constante durante toda a narração (sem subir nos respiros entre frases), quase muda sob o áudio da obra (`music.pausa` ≈ 0,08) e de volta ao volume cheio só depois da última fala, na tela final.
- **Conferir no render:** escutar o vídeo inteiro, medir o loudness (referência aprovada de cerca de −17 LUFS integrado com a voz em +4 dB, pico abaixo de −1 dBTP; ver o [mix preferido](../../diazverso-decupagem/references/musica.md)) e procurar som atrasado, adiantado ou empilhado.

## 2. Criar sons novos

As gravações vigentes pertencem ao kit do Content Lab, consultado por `motion_kit` e `kit_docs`. `pop`, `whoosh`, `swish`, `camera`, `sub` e `impact` usam gravações CC0; `ding`, `error`, `riser`, `type` e `riser-reverso` vêm da coleção do criador/Pixabay. Conferir os créditos e as condições por arquivo no [registro de licenças do Content Lab](https://github.com/DanielHABDias/ContentLab/blob/main/licenses/THIRD_PARTY.md). Não atribuir automaticamente aos sons atuais a origem sintética ou a licença das referências locais do plugin.

Durações aproximadas dos arquivos do kit, incluindo suas caudas:

| SFX | Segundos | SFX | Segundos |
| --- | ---: | --- | ---: |
| `pop` | 0,093 | `camera` | 0,295 |
| `whoosh` | 0,667 | `swish` | 0,330 |
| `whoosh-rapido` | 0,330 | `whoosh-lento` | 2,161 |
| `impact` | 2,000 | `sub` | 1,332 |
| `ding` | 0,589 | `error` | 0,310 |
| `riser` | 1,820 | `riser-reverso` | 2,902 |
| `type` | 0,150 | `tick` | 0,050 |
| `clique` | 0,090 | `sino` | 1,328 |
| `explosao` | 2,591 | `glitch` | 0,350 |
| `tapa` | 0,131 | `tapa-eco` | 1,500 |

Duração de arquivo não é instante de ataque nem de pico. Escutar antes de alinhar; se os arquivos mudarem, medir de novo. Para uma revelação em T, começar o `riser-reverso` aproximadamente em T − 2,902 s e conferir a chegada no render. Se não houver espaço no beat, antecipar no beat anterior com tempo relativo válido; não cortar a subida para caber por hábito.

Nas cenas narrativas, recalcular `narrativeEvents` com props, duração e fps reais e usar sua saída em `beat.sfx`. O helper mantém cerca de um som por segundo, prioriza viradas (`impact`, `error`, `sub`) e espaça sinais em geral por 0,3 s; `sub` pode reforçar `impact`. Não acrescentar som a cada cartão para compensar a redução automática. Conferir caudas entre beats e deixar diálogos emocionais respirarem.

Para um som que falta, buscar uma gravação licenciada ou criar uma receita original. O gerador local `../scripts/build_motion_sfx.mjs` serve para novos rascunhos sintéticos, sem substituir as gravações do kit. Para usar um novo nome no plano, acrescentar o WAV e a licença ao repositório do Content Lab e registrar no catálogo; só então `motion_kit` passa a aceitá-lo. Se distribuir o arquivo no plugin, atualizar também `assets/manifest.json` e validar.

## Outros timbres e fontes de efeitos

Consultar histórico Git e catálogo do Content Lab para identificar versão, arquivo, licença e função dos sons antigos. Não presumir que são procedurais. Comparar arquivo antigo e atual na mesma cena, com mesma fala, trilha e nível percebido; verificar ataque, cauda, inteligibilidade, clipping e função. **Sons sintetizados originais, outro tipo de timbre**, disponíveis no kit do Content Lab ao lado dos atuais (ouvir em Documentação, Kit): `boom-sintetico`, `ding-sintetico`, `riser-sintetico`, `whoosh-longo-sintetico` e `whoosh-curto-sintetico`. São procedurais, sem amostras de terceiros, e a escuta ainda está pendente. Usar nos mesmos lugares de `impact`, `ding`, `riser`, `whoosh-lento` e `whoosh`, comparando na mesma cena e fala antes de preferir um timbre. Fontes conhecidas: (1) a biblioteca builtin de uma versão anterior do Content Lab (`ContentLab/builtin-assets/sfx`, 54 arquivos, como `Riser metálico`, `Riser prato reverso`, `Whoosh 01/03`, `Clique 01`, `Ding`, `Pop 01`, `Transição Flash`), que mistura efeitos neutros com sons de memes, jogos e séries: **conferir a licença de cada arquivo antes de qualquer uso**; (2) cinco procedurais removidos do plugin no commit `6cfc644` (`boom`, `ding`, `riser`, `whoosh-long`, `whoosh-short`), recuperáveis com `git show 6cfc644^:assets/sfx/<arquivo>`. Se aprovado, integrar com identificador distinto e crédito válido, preservando os atuais e cenas aprovadas. Sem arquivo/licença ou acesso ao app, registrar pendência; não inventar áudio ou substituir automaticamente.

### Efeitos de meme, desenho e jogo (sintetizados)

Recriações originais por síntese procedural (sem amostras de terceiros) dos timbres mais reconhecíveis de edição, memes e jogos. Estão no kit do Content Lab e em `assets/sfx/motion/`; a escuta está pendente. Regerar com `python3 scripts/gerar-sons-famosos.py --force` no repositório do Content Lab. Os de humor seguem a regra dos memes: no máximo um a cada 1–2 minutos, um por Short.

- `impacto-grave-eco` (~2,40 s): revelação ou virada máxima, com eco longo; não em cortes comuns nem sob fala contínua (a cauda cobre a voz).
- `queda-grave` (~1,25 s): decepção cômica, “bruh”, depois da fala; não em tema sério nem sobre a voz.
- `erro-duplo` (~0,62 s): “errado”, “não é bem assim”, alternativa ao `error`; não para erro dramático (usar `glitch` ou `stinger-suspense`).
- `arranhao-disco` (~1,10 s): interrupção, “pera aí”, virada brusca de assunto; não em transição suave nem com a trilha seguindo (a trilha deve parar junto).
- `trombone-triste` (~2,45 s): fracasso cômico, plano que deu errado; não em perda real, morte ou tema sensível.
- `buzina-tripla` (~1,85 s): comemoração exagerada, ironia de “vitória”; não junto de outro som alto nem perto da fala.
- `boing-elastico` (~0,95 s): pulo, quique, algo que salta na tela; não em impacto pesado.
- `grilos` (~2,50 s, estéreo): silêncio constrangedor depois de piada ou pergunta sem resposta; não com trilha alta por cima (abaixar a trilha).
- `fanfarra-curta` (~1,45 s): revelação, conquista, “apresentando”; não em revelação sombria (usar `stinger-suspense`).
- `bip-censura` (0,80 s, 1 kHz constante): cobrir palavrão ou spoiler, cortado no tamanho da palavra; não como efeito de transição.
- `clang-metal` (~1,80 s): espada, armadura, objeto de metal, golpe seco; não em golpe de soco (usar `impact`).
- `registradora` (~1,25 s): dinheiro, bilheteria, orçamento, lucro; não em número que não seja valor em dinheiro (usar `tick` + `ding`).
- `stinger-suspense` (~2,50 s, estéreo): revelação sombria, reviravolta, ameaça; não em humor nem mais de uma vez por capítulo.
- `swipe` (~0,42 s, estéreo, esquerda para direita): troca de card, lista ou tela deslizando; não em corte sem movimento lateral.
- `moeda-8bit` (~0,60 s): ponto ganho, acerto, item coletado, em tom de jogo; não em valor final sério (usar `ding`).
- `game-over-8bit` (~1,65 s): derrota, fim da linha, em tom de jogo; não em tragédia real.
- `laser-8bit` (~0,32 s): tiro, raio, ataque de energia retrô; não em explosão (usar `explosao`).

## 3. Buscar sons prontos (Openverse)

O [Openverse](https://openverse.org) reúne sons com licença aberta (a maior parte do Freesound) e tem uma API pública sem chave:

```text
https://api.openverse.org/v1/audio/?q=<termo em inglês>&license_type=commercial&page_size=10
```

- **Filtro obrigatório:** `license_type=commercial`. O canal é monetizado.
- **Preferência:** CC0 (sem crédito). CC BY entra só com o crédito na descrição do vídeo (título, autor, licença, link). NC, ND e licenças desconhecidas não entram.
- **Campos a guardar:** `title`, `creator`, `license`, `license_version`, `foreign_landing_url`, `url` e `attribution`. O campo `duration` vem em milissegundos.
- **Pesquisar em inglês** e pelo som, não pela cena: `punch impact`, `glass shatter`, `door slam`, `swoosh`.
- **Preparar:** baixar o arquivo de `url`, converter para WAV 48 kHz mono, cortar o silêncio e normalizar o pico em −3 dBFS.
- **Registrar:** o arquivo vai para o catálogo como na seção 2, com `source` = `foreign_landing_url` e `rights` = licença e crédito.
- **Disponibilidade não é permissão:** conferir a licença na página de origem antes de usar.
- **Trilha:** a música continua seguindo [música](../../diazverso-decupagem/references/musica.md).
