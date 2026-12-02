---
name: diazverso-criar-cenas
description: "Use para criar uma cena, variante, extra ou transição nova no kit de motion do Content Lab, ou para elevar uma cena existente ao nível cinematográfico do canal: receita visual, princípios de animação, arquivos a mexer, checklist de pronto e armadilhas."
---

# Criar cenas para o Content Lab

O kit de motion mora no Content Lab (`ContentLab/src/motion/kit/`), não no plugin. Esta skill diz como escrever uma cena no padrão do canal. A cena de referência é o `elencoCinema`. Para **usar** cenas num vídeo, a skill é `../diazverso-motion/SKILL.md`.

## Receita visual

Toda cena nova precisa de:

1. **Câmera virtual que se move de verdade.** Entra com estouro ou antecipação (`anticipate`, `pop`), empurra devagar durante a cena, troca de foco e dá soco nos impactos. Nunca parada.
2. **2.5D com parallax.** Fundo, meio e frente em planos separados, com velocidades e escalas diferentes. O `Background` já vai para um plano próprio.
3. **Luz de cinema** com `LuzCinema` (`fx.tsx`): luz-chave de um lado, contraluz e vinheta com sombra de baixo. **Halftone nunca por cima do texto ou do personagem**: ele só existe nos fundos (a `LuzCinema` vem com `halftone` desligado). Os `flashes` acompanham as trocas.
4. **Disney:** antecipação, aceleração e frenagem, overshoot, squash e stretch no pouso. Nada linear.
5. **Neon de UMA cor** (`TextoBrilho`) junto do assunto. Sem gradiente, extrusão ou contorno duplo.
6. **Identidade de HQ:** halftone, Anton e as cores do kit. As cores do personagem ficam para o glitch.
7. **Sem caixa preta** atrás de título, nome ou carimbo. Só a `frase` tem caixa, com borda colorida.
8. **Vinheta** e partículas de poeira ou luz em deriva, para dar ar. Com mídia de obra, o preto fica **em volta** (sala, faixas, vinheta) e nada escurece ou tinge a mídia por cima; a força da vinheta vem de `vinhetaObra` (`fx.tsx`, também `obra` na `LuzCinema`): desenho mais suave que filme e série. Referência: `luz-sombra.tsx`.
9. **16:9 e 9:16 desenhados à parte.** No vertical, o conteúdo fica entre 12% e 72% da altura.

## Princípios de animação profissional

| Princípio | Helper do kit | Regra na cena |
|---|---|---|
| Easy in/out | `ease`, `pop`, `slide`, `anticipate` (`fx.tsx`), `curvaEmpurrao`, `curvaRevela` (`movimento.tsx`) | Todo `interpolate` de posição, escala ou rotação leva `easing`, ou é uma sequência de keyframes com overshoot. |
| Motion blur | `Rastro` / `useRastro` (`movimento.tsx`) | Calcular a posição em `f` e em `f - 1` e passar a diferença como `dx`/`dy`. |
| Pullback | `CameraQuadro` e `resolverCamera` (`cinema.tsx`) | Começar no detalhe e abrir para revelar. |
| Parallax | planos com fator `d`, como o `plano(d)` do `hudGame` | O fundo anda menos que a frente. |
| Match cut / track match | `transicao: "janela"` (`passagens.tsx`), `saida: "mergulho"` do título | A forma que sai continua na que entra. |
| Wipe | `transicao: "empurrar"` | Passagem entre beats; a cena não precisa simular. |
| Glitch | `GlitchPersonagem` (`movimento.tsx`), paleta `PALETA_GLITCH` | Só em erro ou virada. |
| Mask reveal | `MascaraSobe` (`movimento.tsx`) | A palavra sobe de trás de uma linha. |
| Split text | `useTemposFala` e `itemAtual` (`movimento.tsx`) | Cada palavra ou linha entra quando é falada; aceitar a prop `tempos`. |
| Tirar a cara de digital | `Film`, `TexturaAnalogica` | Já vêm na composição; não somar outro grão. |

## Onde mexer

Os caminhos são relativos a `ContentLab/`; arquivos citados só pelo nome ficam em `src/motion/kit/`.

| O quê | Arquivo |
|---|---|
| Componente da cena | um arquivo `.tsx` em `src/motion/kit/`, com `export const SCENES_<GRUPO>` |
| Registro | mapa `SCENES` em `scenes.tsx` |
| Contrato | `MOTION_SCENES` em `src/core/contracts.js`. Beat ou plano novo: `motionBeatSchema`/`motionPlanSchema` e o zod do `motion_plan_set` em `src/adapters/mcp-server.js` |
| Catálogo | `catalog.json`: `cenas.<nome>` com `uso`, `props`, `exemplo` (mídias como `media:<nome>`), `previa.segundos`, `som` e `variantes` (prévia `cena:variante`). Extras em `extras`; transições em `transicoes.tipos` |
| Prévia na Documentação | `src/server/brand-docs.js` (`withDemoMedia` troca `media:*` pelas imagens de demonstração; `recorte`, `personagem` e `grupo` viram PNG recortado) e `src/ui/KitPreview.jsx` |
| Mídia da obra | `Img`, `Media` e `useAsset` de `stage.tsx`. Eles espelham filme, desenho e série sozinhos. Nunca usar o `Img` do `remotion` direto |
| Transição entre beats | `passagens.tsx` (`PassagemBeat`, `passagemDe`, `DURACAO_TRANSICAO`, `quadrosTransicao`); a duração de cada uma vem de `duracaoTransicao` do beat (0,15–3 s, no máximo 75% do beat). Animação interna da transição sempre proporcional a `quadros`, nunca em quadros fixos |
| Plano automático | `src/server/motion-planner.js` |
| Testes | `*.test.jsx` em `src/motion/kit/` (jsdom, `useCurrentFrame` mockado). Seguir `movimento.test.jsx` e `cinema-lote1.test.jsx` |
| Documentação do app | `MOTION.md` em `docs/` |

## Checklist de pronto

- [ ] Componente com câmera, 2.5D, `LuzCinema`, Disney e sem caixa preta; texto neon de uma cor.
- [ ] Movimento rápido com `Rastro`; nenhum movimento linear.
- [ ] Mídia da obra pelo helper de `stage.tsx`, para o espelhamento valer.
- [ ] Registrado em `SCENES` e em `MOTION_SCENES`.
- [ ] Catálogo com `uso`, `props`, `exemplo`, `som` e `previa.segundos` longo o bastante para mostrar a cena inteira (15 s ou mais em cenas de roteiro); variantes com exemplo próprio.
- [ ] Exemplo que funciona com `withDemoMedia`, conferido na aba Documentação.
- [ ] Testes: registro, contrato, catálogo e o comportamento principal (entra, move, sai).
- [ ] Verificação visual em 16:9 **e** 9:16: quadros do `MotionRenderer.stills` ou o app. Olhar início, meio e fim.
- [ ] `npm run check` passa (testes e build).
- [ ] Sem nome legado, alias ou compatibilidade com plano antigo. Cena substituída sai do kit, do contrato e do catálogo.
- [ ] `MOTION.md` do Content Lab atualizado; no plugin, `python3 scripts/build_kit_reference.py`, `python3 scripts/build_skill_graph.py` e `python3 scripts/validate_plugin.py` (VALID); a cena entra em `GRUPOS` do gerador e, se mudar o uso, em `../diazverso-motion/SKILL.md`.
- [ ] Commits locais; sem push.

## Armadilhas já vistas

- **Moiré:** linhas finas repetidas, de 1 a 2 px, viram listras quando a prévia reduz o vídeo. Usar gradiente senoidal e período proporcional à menor dimensão do quadro, como em `TelaTV`.
- **Catálogo em cache:** o servidor lê o `catalog.json` na partida. Reiniciar o Content Lab (`npm run dev`) para ver cena nova na Documentação ou no `motion_kit`.
- **WebGL:** o navegador embutido pode não ter WebGL. Cenas 3D (`three.tsx`) só se conferem por render headless (`gl: "swangle"`).
- **`clipPath` SVG:** dentro de `<clipPath>` só entram formas e `<text>`, nunca `<g>`. A transformação vai em cada elemento.
- **Hooks:** nunca chamar `useCurrentFrame` ou `useRastro` dentro de condição ou de JSX condicional.
- **jsdom:** o estilo é normalizado (`translate(10px, 0px)` vira `translate(10px)`; `url(#id)` ganha aspas). Escrever testes com regex tolerante.
- **Tamanho do texto:** usar `fit` de `stage.tsx`. Palavra longa no 9:16 estoura sem ele.
- **Fundo do beat:** o `Background` vai para um plano próprio (`BackgroundSlot`) na fusão fluida. Não desenhar fundo como `div` solto se ele precisa cruzar entre beats.
