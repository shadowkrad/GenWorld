# Registro: ranch e recinto cavalli

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Gemini | Valori della tettoia: 3 di profondita' x 6 di larghezza, 4 pali `fence oak` alti 3, copertura `slab oak` a base + 3 con travi di `fence oak` sul perimetro; dentro 2 `hay_block`, 1 `chest`, 1 `lantern`. | scheda |
| 2026-11-13 | Claude | Palette `concept_ranch` (muri `planks oak`, telaio `log oak`, tetto `stairs oak` con il bordo `stairs cobblestone`, zoccolo `cobblestone`); recinto 8 x 5 (interno 6 x 3) con la tettoia di Gemini (`recinto_ranch`, usato anche dai cavalli); fieno, baule, abbeveratoio `cauldron`, lanterna sotto la copertura. Niente comignolo. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora

1. **Abbaini e sfiatatoi del fienile** (`oak_trapdoor` sul colmo): non ancora.
2. **Soppalco aperto con balle di fieno** nella casa: non ancora.
3. **Tettoia**: nel concept ha lanterne sospese sui pali e forzieri piu' numerosi; ora una lanterna e un baule.
4. **Terreno calpestato** (`dirt_path`, `coarse_dirt`) nel recinto: non ancora.
5. Il tetto bicolore e' fatto sul bordo esterno (un solo giro di scale di ciottoli); nell'immagine il bordo puo' essere piu' spesso.

## Modifica dal gioco, 2026-12-01
Il proprietario ha rifatto la tenuta nella mini mappa "Tenuta con Ranch & Recinto" e l'ho riportata nel codice: ora il ranch ha un disegno a mano, `genworld/tenute.py` (`posa_ranch`), con test in `tests/test_tenute.py`. Il codice riproduce il suo mondo blocco per blocco (724 blocchi di struttura uguali, 0 aggiunti, 0 tolti; l'unica differenza e' una ghiaia sepolta a 2 blocchi sotto il prato). E' un edificio nuovo, non un ritocco:

- **Casa di abete 12 x 7** con la porta sul fronte, tetto a ciottoli con soppalco del fienile (balle di fieno, due letti, lanterne, camino con fuoco da campo e cappello di botole) e interno con banco da lavoro, due forzieri con trappola, scaffali, librerie incise, barili e vasi di fiori.
- **Recinto cavalli 10 x 7** di staccionate di abete con cancelletto, tettoia con tetto di scale e lastre, fieno, abbeveratoio e composter.
- **Vialetto e suolo:** vialetto di ghiaia che arriva dalla strada fino alla porta, terra battuta e terra a chiazze, basamento di ciottoli sotto la casa, una tettoia bassa di lastre davanti alla porta.
- **Due cornici a terra** sulle scale della sala, con una campana e una spiga di grano (sono entita': `Cornice` con la faccia "up").

**Come si adatta:** e' un disegno di 17 x 17, non si stira. Nel pianificatore dei villaggi il lotto del ranch ora e' sempre 17 x 17 (prima 7..10) e non si sovrappone ai lotti vicini; la facciata e' centrata sul lato della strada e la porta guarda `ed.porta`. I cavalli stanno nel recinto del disegno (`recinto_ranch`). Un lotto piu' piccolo di 17 (per esempio nei test) usa ancora il ranch parametrico di prima.

**Differenze note con la scheda:** i pali e le assi sono di abete, non di quercia; niente abbaini sul colmo (le botole stanno solo sul camino). **Aperta:** prova in gioco.
