---
name: diazverso-posts
description: "Use para criar posts (não vídeos) do Diazverso no Content Lab: carrossel, divulgação de vídeo, quiz e enquete 'o que você prefere', sempre em 1:1 (1080×1080) para YouTube Comunidade, Instagram e Facebook. Cobre estrutura, escolha de imagens, a ferramenta post_generate e a entrega para publicação manual."
---

# Posts 1:1 do Diazverso

Posts são tão importantes quanto o vídeo, principalmente na Comunidade do YouTube. **Formato único: 1:1, 1080×1080**, o mesmo material para as três plataformas. Post é uma entidade própria do Content Lab, **independente de projeto de vídeo**: fica na aba **Posts** da barra lateral (e pelas ferramentas MCP). O Content Lab só **gera os arquivos**; o criador publica manualmente (a API pública do YouTube não cria posts da Comunidade). Nunca prometa publicar.

## Escolha do tipo

| Objetivo | `tipo` | Estrutura |
| --- | --- | --- |
| Ensinar ou contar uma ideia em partes | `carrossel` (2 a 10 cards) | capa com gancho, 1 ideia por card (`conteudo`, `lista`, `citacao`), `fecho` com chamada |
| Chamar para um vídeo novo | `divulgacao` | thumbnail A (ou B) recomposta em 1:1, selo, chamada; cards extras opcionais (bastidor, frase forte) |
| Engajar com acerto/erro | `quiz` (2 a 4 opções, uma correta) | pergunta + uma imagem por resposta, sem imagem principal; gabarito opcional |
| Engajar com preferência | `enquete` (2 a 4 opções) | pergunta + opções com texto e/ou imagem |

## Regras de conteúdo

- Capa forte: promessa curta de até 6 palavras, `*palavra*` em neon de uma cor. Um card, uma ideia; texto curto, lido em 1 segundo no celular.
- Último card do carrossel sempre com chamada (inscrever, comentar, ver o vídeo).
- Texto da opção do quiz: até 30 caracteres (36 na enquete), por causa do limite do YouTube.
- Imagens de obra precisam de direitos confirmados; obra espelhada segue a regra do kit.
- Identidade: HQ, halftone, neon de uma cor, sem caixa preta atrás do título, personagem do projeto em pose quando ajudar (`pose`/`humor`; no canal Diazverso, o Nox). Fundos: solido, espiral, quadrinhos, gradiente, grade-neon.

## Fluxo

1. Crie ou retome o post: `post_list` (sem `id` lista; com `id` traz o post inteiro). Não precisa de projeto de vídeo; só a divulgação pode vincular um (`path`) para puxar a thumbnail e o personagem.
2. Importe as imagens com `post_media_import` (`postId`, `sources` do computador ou `fromProject` com mídias de um projeto; informe `rights` e `obra`). **Escolha você mesmo a imagem de cada opção** do quiz/enquete e passe em `opcoes[].midia`; a escolha automática só casa palavras com nome e obra da mídia e ignora imagens com direitos pendentes.
3. Chame `post_generate`: sem `postId` cria um post novo (`nome`, `tipo`); com `postId` atualiza e regenera. Campos: `cards`, `titulo`, `video`, `pergunta`, `opcoes`, `gabarito`, `gabaritoCard`, `legenda`, `hashtags`, `tom`, `fundo`, `pose`, `humor`. Campos de conteúdo enviados substituem o salvo.
4. Abra as prévias de 320 px e confira leitura, margem e a imagem certa em cada resposta. Ajuste e gere de novo.
5. Entregue a pasta do post (`pasta` no retorno) e o `legenda.txt`. O criador também edita e gera pela aba Posts.

## Saída

- Cada post fica em `<dados do app>/posts/<id>/`: `post.json`, `midias/`, `output/` (PNGs numerados 1080×1080, `legenda.txt`, pacotes) e `previas/`.
- Quiz e enquete geram **dois pacotes**: `pacote-youtube/` (pergunta, `opcao-A..D.png` limpas, `texto-youtube.txt`; o criador monta a enquete nativa) e `pacote-instagram-facebook/` (imagens com a chamada "comenta a resposta", mais o card de gabarito com `gabaritoCard`).

## Calendário

Combine o post com o vídeo: divulgação no dia da publicação, quiz ou enquete do tema alguns dias antes ou depois, carrossel como resumo. Facebook aceitar 1:1 sem corte não foi confirmado em página oficial; confira a prévia ao publicar lá.

Documentação do app: POSTS.md na pasta docs do Content Lab e seção "Posts 1:1" da aba Documentação.
