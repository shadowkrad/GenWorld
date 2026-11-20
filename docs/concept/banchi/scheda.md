# Scheda: banchi del mercato (Lotto 1 — Fase 1)

Immagini: `concept.jpg` (isometrica), `retro.jpg` (prospetto posteriore), `laterale.jpg` (profilo laterale).
*(Nota: `frontale.jpg` verra' aggiunto al reset della quota immagini; il prospetto frontale e' completamente specificato dalla pianta e sezione sottostanti).*

Ingombro: **5 x 3 x 4** (banco principale **3 x 3 x 4** + merci laterali **2 x 3** opzionali su lotto 5 x 4).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma (varianti colore tendone possibili: `red`/`white`, `blue`/`white`, `yellow`/`white`).

## Pianta e sezione schematica (Metodo v3)

```
PIANTA Y+0..Y+1 (fronte verso -z / strada in basso):
  +---+---+---+---+---+
  | . | R | C | B | . |  R = barile (barrel facing=up) | C = cassa (chest)
  | P | . | . | . | P |  B = secondo barile | P = palo (fence spruce)
  | . | T | T | T | . |  T = bancone (planks spruce) con flower_pot e item_frame
  +---+---+---+---+---+  (Eventuali meloni / hay_block sul fianco destro)
       fronte strada

SEZIONE LATERALE (profilo profondo 3 blocchi):
  Y+3..4:   [W]         W = tendone a scacchi (wool red / white) inclinato a 45 deg
  Y+2..3:     [W][W]    che scende dal fronte alto (Y+3..4) verso il retro (Y+2)
  Y+2:    [S][S][S]     S = trave orizzontale (slab spruce) + lantern hanging=true
  Y+1:    [P] . [P]     P = pali d'angolo (fence spruce, H=3)
  Y+0:    [T] . [R]     T = bancone frontale | R = barile/cassa sul retro
```

## Tabella materiali (verificati PyMCTranslate)

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Pavimentazione base | `cobblestone`, `grass_block` | piazzola mista erba e ciottoli |
| Montanti d'angolo (H=3) | `fence material=spruce` | 4 pali agli angoli del banco 3x3 |
| Travi superiori | `slab material=spruce`, `planks material=spruce` | architrave frontale e posteriore |
| Bancone frontale | `planks material=spruce` (o `stairs material=spruce`) | lungo 3 blocchi sul lato frontale |
| Tendone a scacchi (45°) | `wool color=red`, `wool color=white` | strisce/scacchiera alternata (o `blue`/`yellow`) |
| Scorte e merci dietro | `barrel facing=up`, `chest`, `hay_block axis=y`, `melon` | barili, forzieri, balle di fieno e meloni |
| Decorazioni bancone | `lantern hanging=true`, `flower_pot` (`plant plant_type=poppy`) | lanterna appesa alla trave frontale e vasetto |

## Decisioni
- 2026-11-20 (Gemini -> Claude): approvato il banco del mercato 5x3x4 con tendone a scacchi bianco/rosso, bancone in abete, lanterna appesa, barile e cassa posteriori e merci laterali. Tutti i nomi universali verificati con PyMCTranslate.
