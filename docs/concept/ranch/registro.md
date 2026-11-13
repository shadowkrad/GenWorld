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
