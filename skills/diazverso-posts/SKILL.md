---
name: diazverso-posts
description: "Use para criar posts (não vídeos) do Diazverso no Content Lab: carrossel, divulgação de vídeo, quiz e enquete 'o que você prefere', sempre em 1:1 (1080×1080) para YouTube Comunidade, Instagram e Facebook. Cobre estrutura, escolha de imagens, a ferramenta post_generate e a entrega para publicação manual."
---

# Posts 1:1 do Diazverso

Posts são tão importantes quanto o vídeo, principalmente na Comunidade do YouTube. **Formato único: 1:1, 1080×1080**, o mesmo material para as três plataformas. O Content Lab só **gera os arquivos**; o criador publica manualmente (a API pública do YouTube não cria posts da Comunidade). Nunca prometa publicar.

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
- Identidade: HQ, halftone, neon de uma cor, sem caixa preta atrás do título, Nox em pose quando ajudar (`pose`/`humor`). Fundos: solido, espiral, quadrinhos, gradiente, grade-neon.

## Fluxo

1. Projeto com mídias importadas (`media_list`/`media_search`). **Escolha você mesmo a imagem de cada opção** do quiz/enquete e passe em `opcoes[].midia`; a escolha automática do Content Lab só casa palavras com nome e obra da mídia e serve de reserva.
2. Chame `post_generate` (`path`, `tipo`, `nome`, e `cards`, `pergunta`/`opcoes`/`gabarito`, `video`, `legenda`, `hashtags`, `tom`, `fundo`).
3. Abra as prévias de 320 px em `output/previas/post-<nome>-*-celular.png` e confira leitura, margem e imagem certa em cada resposta. Ajuste e gere de novo.
4. Entregue ao criador a pasta `output/posts/<nome>/` e o `legenda.txt`.

## Saída

- `output/posts/<nome>/`: PNGs numerados 1080×1080 e `legenda.txt`.
- Quiz e enquete geram **dois pacotes**: `pacote-youtube/` (pergunta, `opcao-A..D.png` limpas, `texto-youtube.txt`; o criador monta a enquete nativa) e `pacote-instagram-facebook/` (imagens com a chamada "comenta a resposta", mais o card de gabarito com `gabaritoCard`).

## Calendário

Combine o post com o vídeo: divulgação no dia da publicação, quiz ou enquete do tema alguns dias antes ou depois, carrossel como resumo. Facebook aceitar 1:1 sem corte não foi confirmado em página oficial; confira a prévia ao publicar lá.

Documentação do app: POSTS.md na pasta docs do Content Lab e seção "Posts 1:1" da aba Documentação.
