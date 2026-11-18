# Scheda: torre di guardia con capo

Immagine: `concept.jpg` (in questa cartella).
Ingombro: circa 7 x 7 alla base, altezza 20-25 blocchi.
Palette: **canonica = quella dell'immagine**.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento | `cobblestone` | solida base in pietra grezza |
| Fusto della torre | `stone_bricks`, `stone_bricks variant=cracked` | muratura regolare in mattoni di pietra |
| Feritoie | `bars material=iron` | aperture strette d'avvistamento |
| Sbalzo del coronamento (caditoie) | `stairs material=dark_oak half=top`, `log material=dark_oak` | aggetto difensivo in legno scuro |
| Parapetto merlato (merlature) | `wall material=stone_brick`, `stone_bricks` | merli e feritoie per arcieri |
| Campana d'allarme | `bell` sotto un archetto di pietra o legno | per dare l'allarme |
| Bersaglio d'addestramento | `target` | bersaglio per tiro con l'arco |
| Sala comando e arredi | `chest`, `fletching_table`, rastrelliera armi | equipaggiamento guardie |
| Illuminazione | `lantern hanging=true` | lanterne sugli angoli delle merlature |

## Struttura e Quote di Scansione Verticale
- **Basamento (quota `base` a `base + 5`)**: base quadrata 7 x 7 in `cobblestone` e `stone_bricks`, zoccolo massiccio e contrafforti d'angolo a scarpa.
- **Fusto snello (quota `base + 6` a `base + 16`)**: fusto 5 x 5 in `stone_bricks`, cantonali in `log material=spruce axis=y stripped=false`, feritoie strette con `iron_bars` o `wall material=cobblestone`.
- **Ballatoio e Caditoie (quota `base + 17` a `base + 20`)**: sbalzo a mensola di 1 blocco per lato (ritorno a 7 x 7), camminamento di ronda in legno/pietra, merlatura guelfa alternata (`wall material=stone_brick` e `stone_bricks`).
- **Copertura / Cuspide (quota `base + 21` a `base + 24`)**: tetto a padiglione piramidale a 4 falde in `stairs material=dark_oak` con colmo a guglia e parafulmine `lightning_rod`.
- **Allestimento tattico**: campana d'allarme `bell` sospesa, bersaglio `target`, tavolo per frecce `fletching_table`, forziere `chest`.

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): torre difensiva alta in pietra con merlatura a sbalzo, campana e bersaglio.
- 2026-11-18 (specifiche tecniche Gemini per Claude): quote verticali 7x7x22 bloccate per l'implementazione della torre.
