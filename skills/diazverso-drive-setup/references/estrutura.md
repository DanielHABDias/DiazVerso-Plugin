# Estrutura Google

Raiz Diazverso, planilha nativa Canal do YT — V1.0 (Diazverso), **Roteiros** e **Thumbnails**. A numeração é única e crescente entre longos e Shorts (quatro dígitos, sem reutilizar), então as pastas são planas: sem `Longos`/`Shorts` e sem pasta por vídeo. O tipo fica na coluna TIPO da planilha. Docs e imagens ficam diretamente nessas pastas, com o número no nome. Drives antigos que ainda têm as subpastas continuam válidos; não migrar nem apagar sem pedido.

Nomes: roteiro `{ID} — [tema] — Roteiro`; thumbnails `TH_0001_A` e `TH_0001_B` no longo e `TH_0001` no Short (que só tem A), com o número da produção.

Bibliotecas opcionais: Assets, Backgrounds, Memes, Músicas e Sounds. Localizar por identidade, MIME e pai; ter um arquivo na biblioteca não comprova direitos.

## Planilha

Abas Produções, Ideias, Afiliados e Config (oculta). Cabeçalhos exatos são definidos em `../scripts/validate_sheet_schema.py`; validar a linha 1 antes de editar. Preservar abas desconhecidas e conteúdo fora da alteração autorizada.

- Ideias usa TF_####. Produções usam um ID único entre longos e Shorts, de uma sequência só começando em 1 (`VD_0001`, `SH_0002`, `VD_0003`...): o prefixo diz o tipo e o número nunca se repete nem é reaproveitado, nem de linha apagada, promovida ou cancelada. O Content Lab atribui o ID ao criar o projeto (`productionId`); planilha, Drive, thumbnails e roteiro usam o mesmo ID, e o do app prevalece. Sem `productionId`, o alocador da planilha usa o maior número já usado em qualquer prefixo (linhas e histórico) mais 1, e o contador de Config é uma marca-d'água que nunca diminui. O plugin nunca inventa um ID diferente do app.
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

STATUS inclui AGENDADO ao lado de PUBLICADO. AGENDADO registra que o criador agendou a publicação no YouTube: `PUBLICADO EM` traz a data futura (YYYY-MM-DD), com confirmação do criador e link opcional. Quando a data chega, o STATUS vira PUBLICADO. PUBLICADO exige postagem confirmada, data não futura e URL real verificável. O plugin nunca publica nem agenda, não ensina a postar e apenas registra o que o criador informar.
