<!-- APAGAR APÓS USO: arquivo temporário de plano. Quando os posts estiverem implementados, mover o que sobrar para docs/pendencias.md e apagar este arquivo. -->

# Plano: posts para YouTube (Comunidade), Instagram e Facebook

Pedido do criador: poder criar **posts** (não vídeos) no Content Lab, tão importantes para o YouTube quanto o vídeo. Têm que ser chamativos, modernos, com a identidade Diazverso (HQ, halftone, neon de uma cor, Nox) e nada "papagaiado" (genérico, de modelo pronto).

## Tipos de post

1. **Carrossel de imagens**: sequência de cards (gancho, desenvolvimento, fecho com chamada). Principal no Instagram; também existe no YouTube e no Facebook.
2. **Divulgação de vídeo**: a thumbnail grande vira o formato do post, com recorte/recomposição pensada (não só cortar), título curto e chamada. Pode ser imagem única ou carrossel (thumbnail, bastidor, frase forte).
3. **Quiz**: pergunta com 2 a 4 opções, uma certa, cada opção com uma imagem escolhida para ela (personagem, obra, cena). Imagem de cada resposta tem que ser decidida pela IA a partir da pergunta e das mídias disponíveis.
4. **Enquete "o que você prefere"**: pergunta com 2 a 4 opções; a pessoa vota e vê quantos votaram em cada uma. Opções com texto e/ou imagem.

## Formatos (verificar na fase de pesquisa, não confiar nesta lista)

Os posts não usam 16:9 nem 9:16. Hipóteses a confirmar nas ajudas oficiais de cada plataforma:
- Instagram: feed em 4:5 (1080×1350) ou 1:1 (1080×1080); carrossel até 20 imagens.
- YouTube Comunidade: imagem em 1:1 (ou próximo); carrossel de imagens; enquete e quiz com texto ou imagem nas opções (confirmar limites de opções e de caracteres).
- Facebook: 1:1 ou 4:5.
- Definir um formato-mãe (provavelmente 4:5 ou 1:1) e exportar variações por plataforma, sem cortar texto importante (zona segura).

## Integração (decisão a tomar)

- Conexão via **MCP**: nova ferramenta/ferramentas no Content Lab para criar o post (projeto de post, cards, exportar PNG nos formatos corretos).
- A regra atual do plugin diz "o criador publica manualmente". Pesquisar o que as APIs permitem: Instagram Graph API publica carrossel e Facebook Pages API publica posts, mas a Comunidade do YouTube não tem criação de post na API pública (confirmar). **Decidir com o criador** se o MCP só gera os arquivos e o texto de legenda (e ele publica) ou se publica onde a API permitir. Nunca publicar sem ordem explícita.
- Enquete/quiz: o voto e a contagem só existem dentro da plataforma; o Content Lab gera a pergunta, as opções, as imagens de cada opção e o texto, e o criador cria a enquete na plataforma (a menos que a API permita).

## Etapas

1. **Pesquisa**: formatos e limites oficiais por plataforma; APIs de publicação; skills/plugins e padrões bons de carrossel e quiz (buscar skills existentes de carrossel, design de carrossel de alta retenção, quizzes) para integrar. Resumir em poucas linhas, com fontes.
2. **Design**: linguagem visual dos posts Diazverso (tipografia, grade, halftone, neon de uma cor, Nox em poses, numeração e seta de "arrasta", capa forte, último card com chamada), variações por tipo. Evitar visual genérico de template.
3. **Kit**: renderização em quadro estático (reaproveitar o `MotionRenderer`/Thumbnail do kit) nos formatos de post; cards como componentes do kit com `previa` e exemplo na Documentação; sem compat com legado.
4. **Content Lab**: novo tipo de projeto/aba "Posts" (ou fluxo curto), ferramentas MCP, escolha automática de imagens para respostas de quiz, conversão de thumbnail em post de divulgação, exportação em PNG por plataforma e arquivo de legenda/hashtags.
5. **Testes de geração**: gerar exemplos reais de cada tipo (carrossel de 5 a 8 cards, divulgação de um vídeo existente, quiz de 4 opções, enquete de 2 opções), em cada formato, conferir em tamanho de celular e mostrar ao criador antes de seguir.
6. **Plugin**: skill dedicada a posts (quando usar cada tipo, estrutura de carrossel, texto curto, legendas, calendário junto do vídeo), regerar catálogo e skill graph, validar.

## Critérios de pronto

- Cada tipo gerado com mídias de demonstração, nos formatos de cada plataforma, conferido visualmente.
- Documentado no catálogo do plugin e na Documentação do app.
- Decisão sobre publicação (só gerar x publicar) registrada.
- Push só com OK explícito do criador.
