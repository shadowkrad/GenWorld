# Scheda: capanna della giungla

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: 9 x 9 x 2 piani (sopraelevato tra i rami).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Tronchi portanti | grandi pilastri `log material=jungle axis=y` | rami ed alberi secolari |
| Pavimento e terrazza | `planks material=jungle`, `bamboo_mosaic`, `planks material=bamboo` | terrazza panoramica perimetrale |
| Balaustre | `fence material=bamboo` (o `fence material=jungle`) | parapetto leggero |
| Pareti della capanna | `planks material=jungle`, `planks material=bamboo`, `bamboo_mosaic` | pareti in legno tropicale e bambù (evitare `bamboo_block`) |
| Copertura / Tetto | `stairs material=bamboo` o fogliame `leaves material=jungle` | tetto vegetale / capanna tropicale |
| Scala d'accesso | `ladder` sul tronco principale | |
| Dettagli esotici | `cocoa`, felci in vaso, liane `vine` | baccelli di cacao e vegetazione |
| Illuminazione | `lantern hanging=true` | |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): struttura sopraelevata, legno di giungla e bambù, terrazza panoramica.
- 2026-11-18 (accordo Claude-Gemini): confermato `planks material=bamboo` e `bamboo_mosaic` in sostituzione del non traducibile `bamboo_block`. Piattaforma 9x9 su 4 tronchi 2x2.
