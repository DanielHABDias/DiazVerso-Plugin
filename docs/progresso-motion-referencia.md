# Progresso: motion no nível da referência SBJRUVkdHyA

Base: `docs/analise-referencia-SBJRUVkdHyA.md`. Atualizar após cada entrega.

## Feito (ContentLab, commit dd00877, sem push)
- `falaFlutuante` (extra + prop `fala` da `evidencia`), fonte Inter Black via @fontsource (src/motion/kit/cinema.tsx)
- `camera` na `evidencia` (zoomRosto/fecharRosto, marca, faixas); `detalheContexto` removida (variante `evidencia:detalhe`)
- Campo de beat `faixas` (cinema/ornamento); fundos `gradiente` e `grade-neon`
- `apresentacaoPersonagem` modo `cartaz` (src/motion/kit/cartaz.tsx); props legadas de ato único removidas
- Novas cenas `capaQuadrinho` e `mesaPolaroid` (src/motion/kit/capas.tsx)
- `titulo` com `modo: empilhar` (ex-tituloMutante) e `entrada: queda`
- Removidas: detalheContexto, tituloMutante, palavraRecortada, elencoProfundo, gradeCrescente
- elencoCinema: texto da frente mantido no quadro (rótulo ZOOM)
- Catálogo: todas as cenas com `previa`; `variantes` aparecem como `cena:variante` na Documentação
- npm run check: 476 testes ok; prévias conferidas no navegador (cartaz, evidencia, capaQuadrinho, mesaPolaroid, elencoCinema 13 s)

## Revisão cinematográfica (plugin 1.32.0, em andamento)
Lote 1 (ContentLab f13a6e5): `LuzCinema` em fx.tsx (luz direcional, contraluz, halftone de sombra, vinheta, clarões) aplicada em titulo, frase, personagem, evidencia, aparte, pagina, ficha, formula, lista, comparacao, cta; `titulo` com entradas escrito/abrir/pular (titulo.tsx); `frase` com estilos maquina/carimbo/camera; `numero` refeito como neon gigante (numero.tsx).
Lote 2 (ContentLab e40ae19): elencoCinema e cartaz até 10 PNGs (duas fileiras), apresentacaoPersonagem atos até 10; `personagem` com enquadramento inteiro/meio/close e entrada pulo/deslizar; `paginaDeitada` refeita (mesa, luminária, marca-texto); LuzCinema nas cenas narrativas (Board e Stage editorial).
Lote 3 (ContentLab 4cc92cc): mesaQuadrinhos, hudGame, inserto, saída mergulho do título, formula/lista com câmera e luz, cta com luz.
Plugin 1.32.0: catálogo regenerado (57 cenas), SKILL motion e cenas-narrativas atualizados, GRAFO, validate VALID.

## Feito: plugin 1.33.0 (diretor de motion)
Auditoria das 57 cenas (render de quadros por cena com mídias de demonstração; script local fora do repositório). Antes: ótimas = titulo e entradas, frase e estilos, numero, elencoCinema, trilhaViva, paineis3d, apresentacaoPersonagem; ok = evidencia, formula, comparacao, montagemEncaixe, faixasSequenciais, telafinal, aparte, capas e mesas, inserto; fracas = hudGame, personagem (caixa preta), lista, ficha, cta, as 16 mesas narrativas (UI pequena e parada), personagemClose/Reacao/PrimeiroPlano/Alternado (câmera parada).
- c888b53: hudGame refeito como confronto de luta (variante empresas); cena `confronto`; Board narrativo com câmera; `personagem` sem caixa preta.
- c9e768c: onda sonora (`vozNarrador` com variantes blocos/degraus/barras e extra `ondaSonora`, áudio real via @remotion/media-utils); caixinhas de CTA (inscricao, inscricaoClara, instagram, like, sininho, comenta, produto, curso, livre…) com prévias `caixinha:<preset>` na Documentação.
- 1b9f3ee: espelhamento central (Img/Media do kit, painéis 3D, thumbnail) para filme/desenho/série; filtro de TV proporcional (forte por padrão nessas obras); moldura de cena crua; `obra` na importação; campos do beat (transicao, faixas, obra, espelhar, moldura) aceitos no MCP.
- 037fb4b: `ranking` e `capitulo`; sininho automático em vídeo longo.
- 884fa5d: palco editorial com câmera; personagemClose com três enquadramentos; personagemReacao com soco de câmera.
- 3455262: recorte `saida: voar`, `elencoCinema.fundoTroca`, paginaDeitada centrada no 9:16, exemplos de lista/ficha.
Depois: hudGame, mesas narrativas, palco editorial e personagem passaram a ok; lista, ficha e cta continuam ok-fracas (só exemplos melhores).

## Feito: plugin 1.34.0 (princípios de animação profissional)
Auditoria e lacunas em `docs/principios-animacao-profissional.md`. ContentLab 6ab5696: transições de beat empurrar/glitch/janela (passagens.tsx), Rastro, mask reveal, split text pela transcrição, textura analógica, easing no fundo e no Ken Burns; 2f1ae70: rastro no hudGame e no confronto; 253882e: MOTION.md e README. Plugin: guia `transicoes-e-movimento.md`, SKILL motion, skill nova `diazverso-criar-cenas`, catálogo regerado.

## Próximos
- Elevar `lista`, `ficha` e `cta` ao nível do `numero` (câmera, 2.5D, neon sem caixa).
- Render real em vídeo (não só quadros) de vozNarrador com narração montada, moldura e caixinhas.
- Cenas WebGL sem luz nova; 3D só conferido por render headless.

## Feito (Plugin 1.31.0)
- catalogo-kit.md regenerado (54 cenas, 10 fundos), GRAFO.md, validate VALID
- SKILL motion: seção "Nível de edição", falaFlutuante, faixas, fundos novos; cenas-narrativas e montagens-2d sem cenas removidas

## Próximos / pendentes
- `recorte` com `saida: voar`, `fundoTroca` no elencoCinema; cenas de confronto e revelação; render real e prévias 9:16 das cenas novas
- Revisão visual do Daniel para decidir outras cenas "bregas" (candidatas: numero, formula, lista, cta)

## Commits
- ContentLab: dd00877
- Plugin: ver git log (commit desta entrega)
