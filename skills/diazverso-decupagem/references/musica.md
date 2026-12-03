# Música

O plugin não distribui trilhas. A música vem de uma fonte com licença para canal monetizado, escolhida pelo criador, e entra no catálogo da produção com evidência.

## Fontes aceitas

| Fonte | Condição |
| --- | --- |
| YouTube Audio Library | Uso no YouTube, inclusive monetizado. Conferir a coluna de atribuição de cada faixa e copiar o crédito exigido para a descrição. |
| Biblioteca assinada pelo criador (Epidemic Sound, Artlist ou equivalente) | Assinatura ativa que cubra o canal; registrar a licença ou o ID da faixa. |
| Trilha original encomendada ou composta | Contrato ou declaração de cessão. |
| Incompetech (Kevin MacLeod), CC BY 4.0 | Crédito na descrição: faixa, autor, incompetech.com e o link da licença. |

Não usar trilha de filmes, séries, jogos ou covers dessas trilhas; não usar faixa encontrada em vídeo de terceiros; não sintetizar "música" procedural como trilha final (os SFX procedurais continuam permitidos).
Arquivo no computador, no Drive ou numa biblioteca local não comprova licença nem ausência de Content ID. Antes do uso, conferir o tipo de licença e a atribuição na fonte e registrar a evidência; trilha comercial de obra não vira royalty-free.

## Registro

Cada faixa entra na produção com a licença verificável: no Content Lab, `media_import_files` com `role: "music"` e os direitos confirmados; fora dele, a evidência fica na pasta da produção (por exemplo, "YouTube Audio Library, sem atribuição"). Descrever o clima da faixa: tensão, mistério, épico contido, reflexivo, humor ou ação.

## Escolha pela função

Mapear clima por trecho (descoberta, tensão, impacto, humor, respiro); buscar faixas licenciadas com andamento e instrumentação que deixem espaço à voz. Comparar duas opções no mesmo trecho com nível semelhante e escutar transições, clareza e final; não escolher por fama, nem presumir licença de música ouvida em Reels. Guardar versão, fonte, licença, atribuição e trecho usado.

Tom por função: mistério crescente pede clima próprio, não jazz leve; brutalidade vem de textura e graves; esperança depois de uma crise pede emoção contida. Só trocar de faixa quando a função emocional muda, e lembrar que o silêncio antes do payoff pode valer mais que uma troca.

## Abertura

- A trilha começa na primeira nota da faixa, no quadro 0, em primeiro plano e sozinha com a imagem de abertura já em movimento.
- A narração e a legenda entram em 0,5 s (`pausas` com `em: 0` e `duracao: 0.5`). A trilha chega ao volume de fundo na entrada da narração, descendo em cerca de 0,2 s antes dela, e segue sem interrupção.
- Se o começo da faixa for suave demais para ficar em primeiro plano, aplicar ganho só no arquivo da trilha entre 0 e 0,3 s, voltando ao ganho normal em 0,5 s. Conferir o áudio do arquivo exportado nesse trecho.

## Troca de faixas

Esta é a única regra de troca de faixas do plugin.

- Uma trilha contínua é um único arquivo montado antes do plano (`media_import_files` com `role: "music"`), porque o plano aceita uma faixa por vez.
- A faixa que sai e a que entra se sobrepõem: o fade-out de uma acontece junto com o fade-in da outra, em fade cruzado de potência constante (`acrossfade` com curva `qsin`), de cerca de 6 s, sem silêncio entre elas.
- O fade cruzado cai na entrada do capítulo ou do bloco em que a função emocional muda, nunca no meio de uma frase nem durante um trecho com o áudio da obra.
- Montar a faixa que entra a partir do primeiro som real dela e medir o arquivo final: duração, ausência de silêncio na emenda e nível das duas faixas.
- Cada faixa usada recebe crédito na descrição.

## Uso

- Uma faixa pode cobrir o vídeo inteiro em trechos (`music.trechos` no Content Lab): um trecho forte da própria faixa no gancho, a troca de trecho só onde a trilha está quase muda (um trecho com o áudio da obra) e o final natural da faixa sobre a tela final. Trocar de faixa segue [Troca de faixas](#troca-de-faixas).
- Medir a faixa antes de planejar: muitas terminam em silêncio antes do fim do arquivo. Nos longos, a trilha toca até o último quadro e sai em fade de ~4 s; o Short termina até 1,00 s depois da última fala (ver [Shorts](../../diazverso-shorts/SKILL.md)).
- A trilha abaixa sob a voz (o kit faz isso pelos tempos das palavras), mas continua audível: cerca de 15–20 dB abaixo da voz (`music.volume` ≈ 0,8, `music.duck` ≈ 0,55). Fica constante durante toda a narração, sem subir nos respiros entre frases; só volta ao volume cheio depois da última fala (tela final). Silêncio de até 0,3 s antes de uma revelação, quando ajudar.
- **Mix preferido do criador (referência única de nível):** voz bem presente, com ganho de **+4 dB**, e trilha em **−11 dB** no mixer, com ducking moderado (limiar 0,045, razão 2, ataque 45 ms, liberação 400 ms). Foi o mix aprovado no VD_0007: cerca de −17 LUFS integrado e pico perto de −4,6 dBTP. Ajustar pelo ganho do mixer, sem regravar `narration.wav` nem renormalizar voz já tratada. Os valores são ponto de partida confirmado por escuta; medir a prévia e o render, e conferir em `kit_docs` como `music.volume` e `music.duck` se traduzem em dB.
- **SFX em eventos relevantes**, com função; nem todo beat requer efeito:
  - `whoosh` ou `swish` em troca de cena;
  - `pop` em texto que entra;
  - `tick` em números;
  - `impact` ou `sub` em contradição;
  - `ding` em revelação;
  - `glitch` em erro ou virada;
  - `riser` antes do payoff;
  - `camera` em evidência.

  Volume abaixo da voz, nos níveis de [som](../../diazverso-motion/references/som.md); o som não pode competir com a fala.
- Sem faixa aprovada, renderizar sem trilha e deixar o áudio pendente. Não preencher com música improvisada: a base rítmica sintetizada do kit é só rascunho.
