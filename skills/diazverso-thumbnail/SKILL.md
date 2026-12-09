---
name: diazverso-thumbnail
description: "Use para criar, gerar com o kit e revisar as thumbnails A/B de um vídeo Diazverso: conceitos com ângulos diferentes, arte renderizada pelo kit de motion (obra, tipografia de impacto, Nox) e conferência no tamanho do celular."
---

# Diazverso — Direção de thumbnails (thumbnail-brief)

**Objetivo:** criar **dois conceitos visuais realmente diferentes** para uma mesma tese e promessa do vídeo, sem fabricar a imagem, o link do Drive ou alegar taxa de cliques. Fazer **thumbnail para vídeo longo ou Short apenas quando houver uso editorial da peça**; não assumir que Shorts exigem a mesma embalagem.

## Entradas mínimas

- `production_id` (`VD_####` ou `SH_####`), `format`, `thesis` (tese aprovada ou marcada preliminar), `promise` (o que o vídeo realmente entrega), `title` (título proposto), `subject` (personagem/elemento principal) e `assets` com disponibilidade e situação de direitos **verificadas**.
- Quando o roteiro ainda não estiver aprovado, produzir conceitos **PRELIMINARES**, sem alegar thumbnail final.
- Consultar `../diazverso-core/SKILL.md` para a direção HQ contemporânea/madura. Não duplicar o núcleo editorial.

## Variantes por formato

Short (SH_): criar e revisar somente a variante A, vertical 9:16. Não criar B nem teste A/B. Nos passos abaixo, referências ao par A/B e sua diferenciação se aplicam somente a vídeos longos (VD_); no Short, executar os mesmos cuidados de composição, direitos e legibilidade para A. Enviar apenas A ao Content Lab e deixar THUMBNAIL B vazia na planilha.

## Duas propostas A/B para vídeos longos

1. Reduzir a tese a **uma pergunta/tensão visual** diretamente respondida no roteiro. Não acrescentar conflito, fato, resultado ou personagem inexistente apenas para gerar curiosidade.
2. As variantes A/B são slots, não modelos. Escolha exclusivamente `SCENIC_TYPE`, `LAYERED_OUTLINE` ou `HQ_CAPTION_BOXES`, conforme as [receitas](references/modelo-palavra.md). Preserve a peça aprovada e mantenha ângulos editoriais distintos.
3. Aplicar o [modelo do canal](references/modelo-palavra.md): composição limpa, sem moldura nem colagem de quadrinhos como padrão, foco em expressão, ação ou evidência que se entende de relance; texto e Nox complementam sem competir. A cada pesquisa, descobrir referências pertinentes brasileiras e estrangeiras seguindo a janela e o piso da [pesquisa comparativa de longos](../diazverso-pesquisa/references/pautas-comparativas.md).
4. Escolher artes de quadrinhos/desenhos com emoção clara; filme/live-action somente a pedido explícito do criador, conforme o [modelo](references/modelo-palavra.md). Texto **curto e forte**: uma palavra ou uma frase de até quatro palavras que zomba, provoca ou instiga ("FRAUDE", "VIROU PILHA"), grande na imagem. Não repete o título; cria contraste ou completa a promessa, e o vídeo cumpre o que ela diz. Use Anton licenciada nos modelos de contorno/HQ e Saira Extra Condensed Black licenciada no cenográfico; este usa uma palavra, sem acentos na exibição por preferência do criador.
5. Usar o Nox canônico de `assets/brand/nox/Nox.png` e suas poses, quando acrescentar identidade ou comentário sem competir com assunto; não redesenhar. Nos três modelos, posicione no canto esquerdo ou direito olhando para dentro, com espanto, mostrando cabeça e no máximo mãos. Preservar posição, escala e pose aprovadas ao revisar. Pose nova exige Character Lock e revisão real.
6. Arte HQ madura com contraste e profundidade a serviço da ideia, não painéis/balões infantis automáticos. Diretrizes de cor são hipóteses para o designer, **não validação de contraste de pixels**.
7. Teste de leitura: conferir a arte em cerca de 160 px e borrada (assunto, expressão e palavra precisam sobreviver); sem o texto, a imagem ainda diz algo; sem o título, ainda há tensão. Interrogação na arte não melhora o clique. Pesquisar assets com prévia real, fonte, direitos e recorte verificados, apresentando uma escolha por vez entre A e B.
8. Cada asset indicado deve registrar direitos, evidência e fonte. Ausência de material aprovado gera `PENDENTE DE DIREITOS`, não troca silenciosa por imagem de terceiros.
9. Cada variante deve documentar `angle`, `visual_metaphor`, `layout`, `on_image_text`, `focus`, `contrast_plan`, `nox`, `assets_used`, `rationale`. Entregar dois conceitos A/B e uma recomendação editorial **sem prever CTR**.


## Gerar a imagem com o kit

Use as [receitas dos três modelos](references/modelo-palavra.md). Renderize no kit com `thumbnails_generate` e `style: "kit"` quando houver suporte; caso contrário, importe a composição pronta. Escolha capa inteira ou PNG pelo enquadramento. O modelo com contorno requer recorte separado entre preenchimento e contorno. Abra as artes e as prévias de celular e confirme que as duas versões ficaram vinculadas na aba **Título e thumbnail**.

## Contrato e validador offline

O JSON de conceito pode ser validado com:

```bash
python skills/diazverso-thumbnail/scripts/validate_thumbnail_brief.py <brief.json>
```

Veja `examples/thumbnail-brief.example.json`. O validador checa completude, promessas, diferenciação A/B, referências de assets e direitos declarados, e retorna estado `BRIEF_READY_FOR_HUMAN_CREATIVE_REVIEW` ou pendências. **Não gera a imagem**, não faz OCR, não comprova o direito legal, não inspeciona dimensões e não cria link do Drive. A geração e revisão do arquivo real pertencem à thumbnail-review e aos gates humanos. O revisor deve comparar o visual final com o briefing e o roteiro e confirmar legibilidade em tamanho reduzido.

## Inspeção de arquivo final — thumbnail-review

Depois de uma ferramenta de imagem realmente gerar as variantes e de os arquivos serem salvos em uma pasta local autorizada, executar `python skills/diazverso-thumbnail/scripts/review_thumbnail.py <revisao.json> --root <pasta-de-arquivos>`. O JSON referencia `production_id`, `brief_id` e variantes `A/B`, cada uma com `path`, `sha256` calculado sobre o **arquivo real**, `drive_link` (HTTPS real), `nox_used`, `reviewer` e seis `visual_checks` com status/evidência: `mobile_text_legibility`, `promise_matches_script`, `focal_point`, `contrast_readability`, `brand_identity`, `nox_character_lock`. Se Nox não aparece, marcar `NAO_APLICAVEL` somente nesse último campo; se aparece, exigir revisão `APROVADO` com evidência **após character-lock**.

O revisor confere arquivos PNG/JPEG locais pelo cabeçalho, hash SHA-256, dimensões **16:9 e pelo menos 1280×720**, sintaxe do link do Google Drive, completude da rubrica humana e referência da revisão. **Leitura de cabeçalho não garante decodificação total, validade gráfica ou conteúdo legível.** O código **não realiza OCR**, não reconhece Nox, não confirma identidade ou direitos, **não verifica por acesso conectado se o link aponta ao mesmo arquivo no Drive** e não transforma automaticamente notas fornecidas em aprovação verificada. Antes de marcar `titulo_thumbnail` como `APROVADO` em approval, abrir as imagens reais em tamanho reduzido, confirmar identidade, arte, título/roteiro, direitos e **ler de volta** o arquivo e link do Drive. Sem arquivos reais, permanecer `PENDENTE`.


**Segurança:** somente uma ferramenta de imagem realmente disponível e autorizada pode criar a arte; a produção termina no kit de postagem **manual** pelo criador. O plugin nunca publica, agenda nem envia vídeos; só registra o agendamento que o criador fez. Arquivos de thumbnail levam o número da produção: `TH_0001_A`/`TH_0001_B` no longo, `TH_0001` no Short.
