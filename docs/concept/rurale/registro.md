# Registro: casetta rurale

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Claude | Palette canonica `concept_rurale` (`stile_effettivo` in `edifici.py`): muri `planks spruce`, telaio `log spruce`, tetto `stairs dark_oak`, colmo `planks dark_oak`, zoccolo `cobblestone` con `mossy_cobblestone` ogni 6 blocchi circa, un corso di `log spruce stripped` sotto l'architrave, tettoia del portico `stairs spruce`, catasta `log spruce stripped`. Il bioma non cambia piu' i materiali. Test: `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora (verificato nel visualizzatore il 2026-11-13)

1. **Camino**: nel codice e' una colonna 1x1 molto alta, all'angolo interno (fuori dalla falda); nell'immagine e' una canna
   di ciottoli larga 2 che esce dalla falda vicino al colmo e si restringe a 1 con il cappello. Da rifare: posizione
   (vicino al colmo, lungo il muro di testata), sezione 2x2 che passa a 1x1, altezza di 2-3 blocchi sopra la falda.
2. **Gronda**: nell'immagine ha uno sbalzo a gradoni con mensole sotto il timpano; nel codice e' una fila di scale
   rovesciate.
3. **Colore e screziatura delle pareti**: nell'immagine le assi sono piu' chiare dei montanti; nel codice il contrasto
   e' basso. Da guardare dopo aver sistemato il resto.
4. **Botole del comignolo**: scheda dice `open=false`, il codice usa `open=true` (anello verticale attorno al fuoco).
   Da confermare con l'immagine.
5. **Finestre e scuri**: gli scuri sono botole `spruce` aperte (come in scheda); controllare numero e posizione.
6. **Interno**: arredo e luci non fanno parte della scheda (nessun vincolo).
