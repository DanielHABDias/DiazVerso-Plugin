---
name: diazverso-nox
description: "Use para pôr o Nox no vídeo ou na thumbnail, escolher poses do catálogo e criar ou revisar uma pose nova sem mudar a identidade do personagem."
---

# Nox

**Fonte única:** `assets/brand/nox/Nox.png` (PNG 1024×1536, integridade no `assets/manifest.json`). Preservar a imagem de referência aprovada. Pose nova não é automática. Acessórios pedidos pelo criador, como chapéu sobre o capuz e óculos transparentes, são permitidos sem trocar o traje, esconder os olhos ou descaracterizar o Nox.

## Na edição

O Content Lab não traz o Nox: em cada projeto, o pacote `assets/brand/nox/` (poses e `assets/brand/nox/poses/catalogo.json`) entra como personagem por `character_import`, com os direitos confirmados (`../diazverso-contentlab/SKILL.md`). Depois, o Nox entra pelo kit (`../diazverso-motion/SKILL.md`) em opinião, explicação, dúvida, reação ou humor, conforme a cena; no aparte: a cena desfoca e ele sobe inteiro pela borda de baixo. Ele gesticula em **stop motion**: troca o desenho inteiro conforme gesto e intenção, sem obrigação de frequência ou de usar todas as poses.

Cada pose é um PNG pronto (gesto e olhos desenhados) em `assets/brand/nox/poses/`. Variantes `-b` são sorteadas. O [catálogo e as regras de uso](references/poses.md) listam as 33 poses (36 PNGs, incluindo variantes) com gesto, olhos e tons. A expressão vem do desenho da pose: o kit não desenha olhos, só escolhe a pose pelo tom.

## Na thumbnail

O Nox pode entrar na thumbnail quando reforçar identidade ou comentário sem disputar o foco; nos três modelos, usar o canto esquerdo ou direito, olhando para dentro da cena com espanto. Mostrar a cabeça e, no máximo, as mãos; manter o corpo fora do quadro. Usar a pose canônica e `characterCorner` conforme a composição. Aplicar o [modelo de thumbnail](../diazverso-thumbnail/references/modelo-palavra.md). Preservar posição, escala e pose aprovadas em revisões posteriores.

## Pose nova

1. Gerar pela ferramenta de imagem com o `Nox.png` como referência, com o pedido de [poses](references/poses.md). A ferramenta precisa permitir uso comercial.
2. **Character Lock:** comparar lado a lado com o `Nox.png` e reprovar se silhueta, proporções, paleta, roupa ou estilo mudarem, ou se aparecer boca, nariz, pupila ou íris. Os olhos são formas amarelas luminosas sólidas; reflexos das lentes dos óculos não são pupilas.
3. Salvar com nome novo, registrar no `assets/manifest.json` e no `catalogo.json`, e rodar o validador. `scripts/character_lock.py <avaliacao.json> --root <plugin>` confere a identidade do arquivo e a avaliação registrada; ele não reconhece o personagem por visão.

No vídeo, o Nox entra quando ajuda a narrativa; não precisa estar em toda cena. Na thumbnail, seguir a regra acima. O criador publica manualmente.
