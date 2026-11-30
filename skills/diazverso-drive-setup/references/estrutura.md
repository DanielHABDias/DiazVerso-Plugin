# Estrutura Google

Raiz Diazverso, planilha nativa Canal do YT — V1.0 (Diazverso), **Roteiros** e **Thumbnails**. A numeração é única e crescente entre longos e Shorts (quatro dígitos, sem reutilizar), então as pastas são planas: sem `Longos`/`Shorts` e sem pasta por vídeo. O tipo fica na coluna TIPO da planilha. Docs e imagens ficam diretamente nessas pastas, com o número no nome. Drives antigos que ainda têm as subpastas continuam válidos; não migrar nem apagar sem pedido.

Nomes: roteiro `{ID} — [tema] — Roteiro`; thumbnails `TH_0001_A` e `TH_0001_B` no longo e `TH_0001` no Short (que só tem A).

Bibliotecas opcionais: Assets, Backgrounds, Memes, Músicas e Sounds. Localizar por identidade, MIME e pai; ter um arquivo na biblioteca não comprova direitos.

## Planilha

Abas Produções, Ideias, Afiliados e Config (oculta). Cabeçalhos exatos são definidos em `../scripts/validate_sheet_schema.py`; validar a linha 1 antes de editar. Preservar abas desconhecidas e conteúdo fora da alteração autorizada.

- Ideias usa TF_####; produções usam uma sequência única entre longos e Shorts (quatro dígitos), por exemplo longo 1 e seus três Shorts 2, 3 e 4, e a próxima produção 5. Os IDs `VD_`/`SH_` já emitidos continuam válidos e nada é renumerado. Não reutilizar IDs emitidos. O contador único ainda depende do alinhamento do conector e do app; sem ele, o criador confere o próximo número livre.
- A ideia só sai de Ideias depois de conferir a produção, a origem, o vínculo e o Doc. Remoção exige autorização pertinente.
- Produções guarda tipo, tema, status, prioridade, títulos A/B, thumbnails A/B, roteiro, vínculos, planejamento, data/URL reais de publicação, revisão, observações e kit.
- Shorts usam somente TÍTULO A e THUMBNAIL A; deixar as duas colunas B vazias. Docs e kits de Shorts também têm uma única embalagem A, sem teste A/B.
- A planilha não guarda o roteiro inteiro: usar Doc nativo formatado e link na coluna ROTEIRO.
- Dados operacionais, inclusive data de publicação e revisão da fonte, permanecem necessários; não equivalem a cronologia do plugin.

## Escritas

Usar operações nativas por campo com máscara restrita, valores literais e validações preservadas. Não copiar valores, fórmulas ou chips específicos de outra produção. Antes de alterar, reler identidade, tipo e valores esperados; depois conferir retorno.

`sheets_batch.py` reserva linha, contador e operation_id no mesmo batch. Exige escritor único coordenado pelo host e histórico completo para inicializar contadores. Não cria lock distribuído. Em resposta perdida, reler e recalcular; não reenviar batch em cache.

Conferir CURRENT_SPREADSHEET_ID e IDs de pastas da própria instalação. Uma cópia de planilha pode conter vínculos de outra instalação; reparar os vínculos da cópia antes de utilizá-los. Config é configuração, não fonte de credenciais.

## Docs e mídia

Roteiro nativo: título, briefing, títulos/thumbnails, blocos de narração e audiovisual distinguíveis, fontes, revisões e kit não narrado. Usar named styles e índices UTF-16, e conferir conteúdo/estilos/pai após escrita.

Thumbnails exigem arquivo de imagem identificável e link direto, com conferência de identidade e pasta. Assets e Nox precisam de direitos e integridade. Itens em triagem não são aprovados automaticamente.

PUBLICADO exige postagem manual realmente confirmada, data e URL verificáveis. O plugin não envia, agenda ou ensina a postar.
