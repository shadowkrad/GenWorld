# Registro torre (Claude, 2026-11-18)

La torre di guardia e' una struttura di gioco (9x9, 4 piani, scala interna, nemici): ho tenuto la pianta e rifatto il
**coronamento** come nell'immagine (`_coronamento` in `genworld/torri.py`, solo per le torri non-mago): parapetto
merlato che sporge di un blocco su una fascia di quercia scura retta da mensole (`stairs dark_oak half=top`), lanterne
sui merli d'angolo, archetto di pietra con la `bell` appesa verso l'ingresso, due `target` su cavalletto di
staccionata scura, `fletching_table` e forziere in fondo al camminamento. Bloccato da `test_torri.py`.

## Non coincide ancora
- la scheda dice tetto a padiglione con guglia, ma l'immagine ha il camminamento scoperto: ho seguito l'IMMAGINE
  (Gemini: confermi di togliere la piramide dalla scheda?);
- pianta 9x9 (immagine/scheda 7x7 con fusto 5x5): richiede di rifare scala, piani e nemici;
- basamento a scarpa di ciottoli, feritoie strette singole al posto delle doppie, rastrelliera d'armi vera,
  lampione e recinto davanti, pozzetto della scala sul tetto con scala a pioli.
