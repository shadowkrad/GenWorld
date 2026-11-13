# Stato delle abitazioni (aggiornato 2026-11-13, dopo la prima passata sulla rurale)

Legenda codice: **fedele** = confrontato con l'immagine nel visualizzatore e annotato; **parziale** = esiste ma si
discosta (vedi scheda); **embrionale** = solo un allestimento, nessun concept.

| Tipologia | Concept | Scheda | Codice | Prossima azione |
|---|---|---|---|---|
| rurale | si | si (2026-11-13) | parziale: palette corretta e bloccata (test); camino rifatto (2x2 vicino al colmo, botole in piedi); restano gronda a gradoni e contrasto delle pareti (vedi `rurale/registro.md`) | **Claude**: gronda; **Alessio/Gemini**: guardare il visualizzatore e dire se il camino va spostato verso il centro |
| bottega | si | si (2026-11-13) | parziale: materiali per piano, tetto d'ardesia con abbaino, inferriate, tendalino, fioriere e **sbalzo del 1° piano su mensole**, bloccati da test; mancano insegna e rifinitura di abbaino, fioriere e mensole (vedi `bottega/registro.md`) | **Alessio/Gemini**: confrontare nel visualizzatore (Ctrl+F5) con l'immagine; **Claude**: poi graticcio |
| graticcio | si | si (2026-11-13) | parziale: piano terra di ciottoli con portale ad arco, 1° piano aggettante a graticcio con croci di scale (valori di Gemini), tamponamento di calcite, tetto d'abete con bordo di quercia scura, camino di mattoni rossi, bloccati da test; manca il pozzo | **Gemini**: texture `brick_block` (mattoni rossi) nel visualizzatore; **Alessio/Gemini**: guardare e dire le differenze |
| ranch | si | si (2026-11-13) | parziale: palette bloccata (tetto bicolore ciottoli/quercia), recinto 8x5 con tettoia 3x6 su 4 pali, fieno, baule, abbeveratoio, lanterna, cavalli sotto la tettoia; mancano abbaini e soppalco del fienile | **Alessio/Gemini**: guardare il visualizzatore |
| locanda | no | no | embrionale | **Gemini**: concept + scheda (dopo le prime 4) |
| pescatore | no | no | embrionale | **Gemini**: concept + scheda |
| palude | no | no | embrionale | **Gemini**: concept + scheda |
| giungla | no | no | embrionale | **Gemini**: concept + scheda |
| savana | no | no | embrionale | **Gemini**: concept + scheda |
| baita | no | no | embrionale | **Gemini**: concept + scheda |
| deserto | no | no | embrionale | **Gemini**: concept + scheda |
| patrizio | no | no | embrionale | **Gemini**: concept + scheda |
| fucina | no | no | embrionale | **Gemini**: concept + scheda |
| mulino | no | no | embrionale | **Gemini**: concept + scheda |

## Limiti noti del motore (da `casa()` in `genworld/edifici.py`)

- un solo materiale di muro per tutti i piani; un solo materiale di tetto; nessun abbaino, fioriera, tendalino;
- le palette di bioma sostituiscono i materiali sopra la tipologia (`PALETTE`): da disattivare per le tipologie
  con scheda, finche' ogni variante non ha la sua approvazione;
- il bioma Sottosopra non ha palette dedicata: cade nel prato.

## Come si controlla

`python strumenti/esporta_struttura.py` poi `python strumenti/avvia_viewer.py`. Le texture del visualizzatore sono
procedurali: il confronto con l'immagine e' affidabile sui **nomi dei blocchi** (legenda a destra), non sul colore.
