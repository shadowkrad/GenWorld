# Registro: casetta rurale

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Claude | Palette canonica `concept_rurale` (`stile_effettivo` in `edifici.py`): muri `planks spruce`, telaio `log spruce`, tetto `stairs dark_oak`, colmo `planks dark_oak`, zoccolo `cobblestone` con `mossy_cobblestone` ogni 6 blocchi circa, un corso di `log spruce stripped` sotto l'architrave, tettoia del portico `stairs spruce`, catasta `log spruce stripped`. Il bioma non cambia piu' i materiali. Test: `tests/test_concept.py`. | **parziale** |
| 2026-11-13 | Claude | Camino rifatto (`_camino_rurale`): canna di ciottoli lungo il muro di testata, vicino al colmo, larga 2 x 2 sopra la falda, 1 x 1 sotto il cappello (fuoco da campo e 4 botole `spruce open=true`). Botole confermate in piedi da Gemini. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora (verificato nel visualizzatore il 2026-11-13)

1. **Posizione del camino**: nel codice sta sul bordo vicino alla testata della casa; nell'immagine esce dalla falda
   un po' piu' verso il centro del tetto. Da vedere se serve spostarlo.
2. **Gronda**: nell'immagine ha uno sbalzo a gradoni con mensole sotto il timpano; nel codice e' una fila di scale
   rovesciate.
3. **Colore e screziatura delle pareti**: nell'immagine le assi sono piu' chiare dei montanti; nel codice il contrasto
   e' basso.
4. **Finestre e scuri**: gli scuri sono botole `spruce` aperte (come in scheda); controllare numero e posizione.
5. **Interno**: arredo e luci non fanno parte della scheda (nessun vincolo).
