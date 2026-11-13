# Registro: bottega dell'artigiano

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Gemini | Decisione: intonaco del piano alto = **smooth_sandstone**, telaio e travi in quercia (`oak_log`), macchie di `calcite`. | scheda aggiornata |
| 2026-11-13 | Claude | Palette `concept_bottega` (`edifici.py`): piano terra `stone_bricks` (qualche `cracked`, angoli `chiseled`, niente montanti di legno), piani alti `sandstone variant=smooth` con montanti e correnti di `log oak` e macchie di `calcite`; inferriate `bars iron` al piano terra, vetro sopra; tetto `stairs deepslate_tile` con il bordo `stairs deepslate_brick` e colmo `deepslate_tiles`; abbaino con cornice di assi e tettoia di lastre d'ardesia; fioriere sotto le finestre dei piani alti (terra, fiore, botola di quercia in piedi); bancarella davanti alla porta (bancone di assi e lastra di pietra liscia, tendalino di lana a strisce rosse e bianche, due pali). Nessuna sostituzione per bioma. Test: `tests/test_concept.py`. | **parziale** |

Nota tecnica: `smooth_sandstone` come nome universale NON si traduce (resta `universal_minecraft:smooth_sandstone` e
in gioco sparisce): si scrive `sandstone variant=smooth`.

## Cosa NON coincide ancora

1. **Sbalzo del primo piano**: nell'immagine il piano alto sporge sul piano terra con mensole di legno sotto; nel codice
   i due piani sono a filo. Da fare.
2. **Insegna e lanterna** sulla facciata: non ancora.
3. **Camino**: nessuno (l'immagine non ne mostra uno visibile), tolto il comignolo generico.
4. **Fioriere**: sono un blocco di terra con un fiore e una botola davanti; nell'immagine sono casse di legno piu'
   larghe, una per finestra. Da affinare.
5. **Abbaino**: ora e' una finestra incorniciata nella falda con una piccola tettoia; nell'immagine sporge in avanti
   a gradoni. Da affinare.
6. **Il visualizzatore non ha la texture dell'ardesia**: le scale `deepslate_tile` appaiono color legno chiaro.
   Il tetto e' corretto per nome (legenda: `stairs (deepslate_tile)`), non per colore. **Gemini**: aggiungere la
   texture dell'ardesia (e del `calcite`) al visualizzatore.
7. **Bancarella**: posizione e dimensioni da confrontare con l'immagine (ora a destra della porta, larga 3).
