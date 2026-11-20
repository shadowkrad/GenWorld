# Scheda: arredi urbani (Lotto 1 — Fase 1)

Immagini: `concept.jpg` (isometrica d'insieme dei 10 pezzi), `frontale.jpg` (prospetti frontali quotati).
*(Nota: `retro.jpg` e `laterale.jpg` verranno aggiunti al reset della quota immagini, ma tutti i pezzi sono simmetrici o completamente specificati dalle piante seguenti).*

Palette: **canonica da immagine** (`stone_bricks`, `cobblestone`, `spruce`, `lantern`, `bell`, `water`, `campfire`). Tutti i nomi universali verificati con PyMCTranslate (Java 1.20.4).

---

## Specifiche, ingombri e piante schematiche dei 10 arredi

### 1. Lampione (`lampione`) — 1 x 1 x 5
- **Base (Y+0):** `stone_bricks` (o zoccolo `wall material=stone_brick`)
- **Palo (Y+1..Y+3):** `fence material=spruce` (3 blocchi)
- **Braccio (Y+4):** `fence material=spruce` + 1 sporgenza orizzontale con `lantern hanging=true` sotto a Y+3.

### 2. Lampione a braccio (`lampione_braccio`) — 1 x 2 x 5
- Identico al lampione ma con piede snello (`wall material=stone_brick` alto 1) e braccio a L sporgente di 1 blocco verso la strada con `lantern hanging=true`.

### 3. Campana di piazza (`campana`) — 3 x 1 x 4
```
PROSPETTO FRONTALE:
  [S]           S = slab material=stone_brick (colmo centrale)
[P][P][P]       P = planks material=spruce / slab (architrave)
[F][B][F]       F = fence material=spruce | B = bell attachment=ceiling
[M] . [M]       M = stone_bricks (basamento pilastri)
```

### 4. Fontana piccola / Abbeveratoio (`fontana_piccola`) — 3 x 3 x 2 (bocca H=3)
```
PIANTA Y+0 (vasca):
[M][M][M]       M = stone_bricks (bordo)
[M][W][M]       W = water level=0 (al centro)
[M][M][M]       Sul lato posteriore: colonna M alta 3 con getto d'acqua
```

### 5. Braciere urbano (`braciere`) — 3 x 3 x 3
```
PIANTA Y+0 (basamento cobblestone):   Y+1 (braciere):
[C][C][C]                             [T][I][T]   C = cobblestone
[C][C][C]                             [I][F][I]   T = trapdoor spruce open=true
[C][C][C]                             [T][I][T]   I = bars material=iron (agli angoli)
                                                  F = campfire lit=true (o netherrack)
```

### 6. Fontana grande da piazza (`fontana`) — 5 x 5 x 4
```
PIANTA Y+0..Y+1 (vasca a gradini):
[S][S][S][S][S]    S = stairs material=stone_brick (bordo esterno)
[S][W][W][W][S]    W = water level=0
[S][W][M][W][S]    M = colonna centrale stone_bricks alta 4
[S][W][W][W][S]    (con acqua zampillante dalla sommita' Y+4)
[S][S][S][S][S]
```

### 7. Pozzo pubblico (`pozzo`) — 3 x 3 x 4
```
PIANTA Y+0 (parapetto):              COPERTURA Y+3..Y+4:
[C][C][C]                            Tetto a 2 falde / padiglione in
[C][W][C]   C = cobblestone          slab material=spruce su 4 pali
[C][C][C]   W = water                fence material=spruce (Y+1..Y+2) +
                                     lantern hanging=true sotto il colmo
```

### 8. Panchina (`panchina`) — 3 x 1 x 1
- **Seduta:** 3 `stairs material=spruce facing=north half=bottom` affiancate.
- **Braccioli laterali (estremita'):** `trapdoor material=spruce open=true` ai due lati esterni.

### 9. Piazzetta lastricata (`piazzetta`) — 5 x 5 x 1
- **Pavimentazione:** bordo `stone_bricks` / `smooth_stone` e centro 3x3 in `cobblestone`.
- **Angoli:** `flower_pot` (con `plant plant_type=fern` o `poppy`) sui 4 vertici.

### 10. Giardino / Aiuola urbana (`giardino`) — 5 x 5 x 2
- **Cordolo:** cornice esterna 5x5 in `trapdoor material=spruce open=true` (o `log material=oak`).
- **Interno:** `grass_block` con `leaves material=oak` (cespugli) e fiori (`plant plant_type=poppy`, `dandelion`).

---

## Tabella riepilogativa blocchi universali (verificati PyMCTranslate)

| Elemento | Blocco universale | Note |
|---|---|---|
| Pietra lavorata / basamenti | `stone_bricks`, `slab material=stone_brick`, `stairs material=stone_brick` | vasche, gradini, cornici |
| Muretti / colonne sottili | `wall material=stone_brick` | piede lampioni |
| Pietra grezza | `cobblestone`, `smooth_stone` | pozzo, piazzetta, braciere |
| Legno struttura / panche | `fence material=spruce`, `stairs material=spruce`, `slab material=spruce`, `planks material=spruce`, `trapdoor material=spruce open=true` | pali, coperture, sedute, cordoli |
| Fuoco e metalli | `campfire lit=true`, `netherrack`, `bars material=iron`, `lantern hanging=true`, `bell attachment=ceiling` | braciere, luci, campana |
| Acqua e verde | `water level=0`, `grass_block`, `leaves material=oak`, `flower_pot`, `plant` (`poppy`, `dandelion`, `fern`) | fontane, pozzo, giardini, vasi |

## Decisioni
- 2026-11-20 (Gemini -> Claude): approvato il catalogo completo dei 10 arredi urbani con piante quotate e blocchi verificati su PyMCTranslate.
