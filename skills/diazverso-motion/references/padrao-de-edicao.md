# Padrão de edição do Diazverso

O nível que o canal exige em todo vídeo, longo (16:9) ou Short (9:16). Os números históricos são referências para investigar ritmo e acabamento, não quotas. A [direção audiovisual](direcao-audiovisual.md) orienta a decisão e o teste de cada cena. Cenas, props e sons valem pelo `motion_kit` do Content Lab.

## Abertura (primeiros 5 s e primeiros 30 s)

- **Primeira imagem:** assunto reconhecível, ação/expressão ou prova que confirma a promessa, em alta resolução; enquadrar para o foco, não ampliar miniatura de baixa resolução.
- **Primeiros 5 s:** entregar informação visual relevante e orientar o olhar; alternar planos, texto ou manter a imagem conforme a ideia. Não impor número de cortes, flash ou som por corte.
- **Primeiros 30 s:** entregar prova e promessa cedo; contadores e listas só quando correspondem à estrutura real.
- Legenda palavra a palavra no gancho, até a palavra de impacto escrita aparecer na tela.
- **Som da abertura:** a trilha começa na primeira nota, no quadro 0, e a narração com a legenda entra em 0,5 s, com a trilha já no volume de fundo ([abertura da trilha](../../diazverso-decupagem/references/musica.md#abertura); música mais alta nos primeiros 0,5 s e descida gradual depois).
- **Prévia dos primeiros 30 s com narração e som:** promessa visível cedo, primeira prova legível, holds suficientes para a leitura e a cena seguinte sem queda de energia. Se falhar, corrigir só os beats afetados.

## Ritmo e variedade (vídeo inteiro)

- Usar 1,5–3 s como referência para trocas de informação e ~2,5 s como ponto de partida histórico. Sustentar leitura, ação, reação ou respiro pelo tempo necessário; investigar estagnação sem contar cortes como qualidade.
- A obra é base da evidência; alternar com cenas explicativas conforme função, sem percentual fixo. `paineis3d` só quando profundidade ajuda.
- **Personagem:** escolher função, enquadramento, posição e pose pelo argumento. Não usar todas as poses nem exigir intervalo fixo; preservar olhos e evidência.
- Placar recorrente quando o roteiro conta vitórias ou derrotas ("KNULL 0 × 1 THOR"), na mesma caixinha e no mesmo canto.
- Rótulo amarelo só quando a imagem mostra exatamente o que ele diz (edição, obra, personagem).

## Imagens

- **Abrir cada imagem antes de usar.** O nome do arquivo pode estar errado: a imagem precisa mostrar o que a fala e o rótulo dizem. Imagem que não confere sai do beat; buscar evidência adequada ou reformular/registrar lacuna. `frase` ou `titulo` só como apoio breve, não substituto da prova.
- **Resolução:** em tela cheia, lado maior com pelo menos ~1000 px; abaixo disso, só em painel pequeno. Trocar miniaturas por arte grande da mesma obra.
- **Capas e pôsteres verticais** entram em painel em pé (o kit faz isso sozinho em `evidencia` sem `cheia`), com o rosto inteiro. Em tela cheia, usar `foco` no rosto.
- Desenho em 4:3: `zoom` 1,15 para preencher o 16:9 e cortar bordas.

## Vídeos da obra

- `inicio` no segundo exato do plano: trailer começa com logos e corta rápido. Antes de escolher, montar uma folha de contato do trailer (um quadro a cada 2 s) e conferir o quadro no `inicio` escolhido; plano mais curto que o beat não serve.
- **Trechos com o áudio da obra:** 2 ou 3 por vídeo longo, 1 por Short, em fala marcante ou piada da obra que reforça o argumento. A duração acompanha a fala ou a ação. Entram pelo campo `pausas` do plano (a narração para) e `evidencia` com `som: true`, com a obra numa caixinha no canto. A trilha fica quase muda por baixo (`music.pausa` ≈ 0,08). O áudio da obra entra e sai em fade, seguindo [Fades de som](../../diazverso-decupagem/references/musica.md#fades-de-som). Conferir a fala exata do trecho com Whisper antes e no render. Não usar trecho com canção licenciada (risco de Content ID).
- Esses intervalos obedecem à [regra de cena / som original](../../diazverso/SKILL.md#regras-inegociáveis): conferir que o asset é vídeo real da obra, a ação se move e o áudio pertence à cena. Fotos, painéis, slideshow e zoom/parallax com música/SFX não atendem, mesmo exportados como MP4. HQs/imagens ficam sob a narração; vídeos de apoio sob a voz ficam mudos. Na revisão, assistir e escutar cada intervalo, conferindo também a volta da narração e a identificação de adaptação/continuidade.

## Som

- SFX em eventos relevantes conforme [som](som.md), sem preencher cortes por hábito; preservar voz e não empilhar impactos fortes.
- **A trilha se ouve:** `music.volume` ≈ 0,8 e `music.duck` ≈ 0,55, ficando cerca de 15–20 dB abaixo da voz num volume **constante** durante toda a narração: não sobe nas pausas entre frases (sobe-e-desce a cada respiro é erro). Ela só volta ao volume cheio depois da última fala, na tela final. Trilha inaudível é erro.
- Uma faixa pode cobrir o vídeo todo com `music.trechos`: um trecho forte da própria faixa no gancho, a troca de trecho dentro de uma pausa com áudio da obra, e o final natural da faixa caindo sobre a tela final. Medir onde a faixa termina de verdade (o fim pode ser silêncio) antes de calcular.
- Troca de faixas: seguir [Troca de faixas](../../diazverso-decupagem/references/musica.md#troca-de-faixas).
- Nos longos, a trilha toca até o último quadro e sai em fade de ~4 s; no Short, o término segue a regra da skill de Shorts (até 1,00 s depois da última fala).
- Mix final: voz +4 dB e trilha −11 dB (cerca de −17 LUFS integrado, pico abaixo de −1 dBTP), conforme o [mix preferido](../../diazverso-decupagem/references/musica.md).

## Fim do vídeo longo

- `cta` com `titulo: "DIAZVERSO"` e as caixinhas de inscrição e sininho.
- **Tela final de 15–20 s** (`telafinal`, a ComicPageCTA do Content Lab) depois da última fala, só com a trilha: indique vídeos relacionados já publicados e reserve espaço para a inscrição. Em uma estreia sem relacionados, use a tela de inscrição com Nox, sem espaços vazios de vídeo. Inclua em "Assista também" só as indicações reais.

## Conferência do render

- Prévias de todo trecho alterado antes de renderizar; folha de contato dos frames.
- No arquivo final: duração, loudness e pico; os trechos com áudio da obra (a fala da obra aparece e a narração não); a tela final com música; os primeiros 5 s quadro a quadro.
- Fica só a versão final na pasta de saída; as anteriores vão para a lixeira quando o criador pedir.

## Shorts (9:16)

O Short tem exatamente este padrão, só que vertical:

- ritmo e enquadramento adaptados ao 9:16, com gancho visual forte e tempo suficiente para ler;
- **Personagem quando útil:** reação, explicação ou aparte sem encobrir prova, texto ou ação;
- legenda palavra a palavra o tempo todo;
- um trecho com o áudio da obra quando houver fala marcante;
- os mesmos níveis de som e trilha audível do começo ao fim;
- conteúdo entre 12% e 72% da altura (o kit diagrama todas as cenas para vertical);
- sem tela final; o `cta` fecha o Short. No corte do vídeo longo, o `cta` mostra a thumbnail do vídeo completo sob a chamada-padrão gravada pelo criador.
