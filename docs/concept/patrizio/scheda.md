# Scheda: palazzo patrizio

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: 13 x 13 x 3 piani (dimora nobiliare urbana).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Misure e Quote Geometriche di Dettaglio
- **Sedime e Inviluppo:** Pianta **13 x 13** a terra (muratura perimetrale).
- **Piano Terra (Loggiato / Bugnato):**
  - Quota: da `base` a `base + 4` (altezza utile 4 blocchi + marcapiano a quota `base + 4`).
  - Muratura: `stone_bricks` con zoccolo in `deepslate_bricks`.
  - Portico d'ingresso frontale: profondo **2 blocchi**, sostenuto da pilastri 1 x 1 in `diorite variant=polished` o `stone_bricks`, archi con `stairs material=stone_brick half=top`.
  - Portone: doppio battente centrale in `door material=dark_oak`.
- **Primo Piano (Piano Nobile):**
  - Quota: da `base + 5` a `base + 8` (altezza 4 blocchi).
  - Muratura: `smooth_stone` o intonaco chiaro `calcite`.
  - Balcone frontale: centrale sopra il portone, sporgenza **1 blocco** fuori dal muro, lunghezza **3 blocchi**, parapetto alto 1 blocco in `bars material=iron` (o `wall material=stone_brick`).
  - Finestre: 3 aperture alte 2 blocchi (`glass_pane`) con architrave e davanzale in gradini di pietra.
- **Secondo Piano (Attico):**
  - Quota: da `base + 9` a `base + 12` (altezza 4 blocchi).
  - Finestrelle: centinate 1 x 1 con cornici aggettanti.
- **Copertura (Tetto a Padiglione / Mansarda):**
  - Da quota `base + 13` a salire. Falde inclinate a 45° in `stairs material=deepslate_tile` e colmo orizzontale in `slab material=deepslate_tile`.
  - 2 Abbaini simmetrici sulla falda frontale con finestrella in vetro e tettuccio proprio a due falde.
- **Fontana Monumentale nella Piazza Antistante:**
  - Posizione: staccata di 3 blocchi dal fronte dell'edificio, centrata sul portone.
  - Vasca: **5 x 5** esterna con muretto perimetrale in `stone_bricks` alto 1 blocco a quota `base`.
  - Specchio d'acqua: 3 x 3 interno in `water`.
  - Pilastro centrale: 1 x 1 alto 2 blocchi (`stone_bricks` o `diorite variant=polished`) con getto d'acqua.

| Regione dell'immagine | Blocco universale | Nome Java | Note |
|---|---|---|---|
| Colonnato e portico piano terra | colonne `diorite variant=polished`, archi `stone_bricks` | `minecraft:polished_diorite`, `minecraft:stone_bricks` | maestoso loggiato d'ingresso |
| Pareti piano terra | `stone_bricks`, `deepslate_bricks` | `minecraft:stone_bricks`, `minecraft:deepslate_bricks` | pietra squadrata nobiliare bugnata |
| Piano nobile (1° piano) | `smooth_stone` o `calcite` | `minecraft:smooth_stone`, `minecraft:calcite` | intonaco chiaro con lesene |
| Balconi | parapetti `bars material=iron` o `wall material=stone_brick` | `minecraft:iron_bars`, `minecraft:stone_brick_wall` | balcone centrale a sbalzo |
| Secondo piano attico | finestre centinate con cornice in pietra | `minecraft:stone_brick_stairs` | aperture regolari |
| Tetto monumentale | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | `minecraft:deepslate_tile_stairs`, `minecraft:deepslate_tile_slab` | copertura in ardesia scura con abbaini |
| Fontana monumentale | vasca 5x5 in `stone_bricks` con `water` | `minecraft:stone_bricks`, `minecraft:water` | vasca quadrata monumentale |
| Lanterne | `lantern hanging=true` | `minecraft:lantern` | tra le arcate del loggiato |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): 3 piani monumentali, loggiato ad archi, ardesia sul tetto, balconi e fontana antistante.
- 2026-11-14: specificate quote esatte piano per piano, misure vasca fontana (5x5) e balcone (sporgenza 1, lungh 3).
