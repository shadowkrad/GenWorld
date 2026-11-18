# Scheda: dimora della savana

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: **9 x 11 x 1 piano** (edificio 9 x 7 + paddock annesso 9 x 4).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Misure e Quote Geometriche di Dettaglio
- **Sedime e Inviluppo Complessivo:** Pianta **9 x 11** a terra:
  - **Corpo abitativo:** rettangolo **9 x 7** a 1 piano (quota da `base` a `base + 4`).
  - **Paddock / Recinto bestiame:** annesso a un fianco o frontale, ingombro **9 x 4**, perimetrato da staccionata in acacia `fence material=acacia` con cancelletto `fence_gate material=acacia`.
  - Allestimento paddock: 2 balle di fieno `hay_block axis=y`, 1 cespo di melone maturo `melon`, terra battuta in terra brulla `coarse_dirt`.
- **Pareti e Telaio:**
  - Quota: da `base` a `base + 4` (altezza utile 4 blocchi).
  - Basamento / zoccolo a terra (quota `base`): fango compresso `packed_mud`.
  - Pareti principali (da `base + 1` a `base + 4`): mattoni di fango `mud_bricks`.
  - Cantonali d'angolo e montanti: tronchi d'acacia scortecciati verticali `log material=acacia stripped=true axis=y`.
  - Architravi e rilievi sottotetto: terracotta naturale `terracotta` e architravi in acacia scortecciata.
- **Tetto Piano / Terrazza Solare (Quota `base + 4`):**
  - Quota pavimento terrazza: `base + 4`, calpestabile in lastre di mattoni di fango `slab material=mud_brick` o assi d'acacia `planks material=acacia`.
  - Parapetto protettivo (a quota `base + 5`): staccionata in acacia `fence material=acacia` con cantonali d'angolo pieni o lastre `slab material=mud_brick`.
  - Accesso alla terrazza: scala a pioli esterna `ladder` montata sulla parete esterna da quota `base` fino a `base + 4`.
- **Tenda Parasole sulla Terrazza:**
  - Ingombro: **3 x 4** blocchi in un angolo della terrazza.
  - Montanti: 4 staccionate d'acacia `fence material=acacia` alte 2 blocchi (da quota `base + 5` a `base + 6`).
  - Telo parasole: tendalino a strisce alternate di lana arancione e lana bianca `wool color=orange` e `wool color=white`.
- **Aperture & Arredi:**
  - Porta d'ingresso: in legno d'acacia `door material=acacia`.
  - Finestre / Feritoie: strette (1x1 o 1x2), schermate da botole in acacia `trapdoor material=acacia open=true`.
  - Lanterna: appesa sopra il portale o sotto il baldacchino `lantern hanging=true`.

| Regione dell'immagine | Blocco universale (nome nel codice) | Nome Java | Note e Misure |
|---|---|---|---|
| Zoccolo a terra | `packed_mud` | `minecraft:packed_mud` | fango compresso di basamento |
| Pareti principali | `mud_bricks` | `minecraft:mud_bricks` | mattoni di fango cotti al sole |
| Cantonali e montanti | `log material=acacia stripped=true axis=y` | `minecraft:stripped_acacia_log` | tronchi d'acacia scortecciati |
| Terrazza sul tetto | `slab material=mud_brick`, `planks material=acacia` | `minecraft:mud_brick_slab`, `minecraft:acacia_planks` | solaio calpestabile a quota base+4 |
| Parapetto terrazza | `fence material=acacia`, `slab material=mud_brick` | `minecraft:acacia_fence`, `minecraft:mud_brick_slab` | protezione perimetrale alta 1 blocco |
| Scala esterna | `ladder` | `minecraft:ladder` | scala a pioli su parete esterna |
| Montanti baldacchino | `fence material=acacia` | `minecraft:acacia_fence` | 4 pali alti 2 blocchi |
| Tenda parasole | `wool color=orange`, `wool color=white` | `minecraft:orange_wool`, `minecraft:white_wool` | telo a strisce 3x4 |
| Porta e scuri finestre | `door material=acacia`, `trapdoor material=acacia` | `minecraft:acacia_door`, `minecraft:acacia_trapdoor` | infissi in acacia arancione |
| Recinto paddock | `fence material=acacia`, `fence_gate material=acacia` | `minecraft:acacia_fence`, `minecraft:acacia_fence_gate` | recinto bestiame 9x4 |
| Fieno e meloni | `hay_block axis=y`, `melon` | `minecraft:hay_block`, `minecraft:melon` | arredi paddock e scorte agricole |
| Lanterna d'ingresso | `lantern hanging=true` | `minecraft:lantern` | illuminazione portale |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): mattoni di fango, acacia scortecciata, terrazza solare con tenda e meloni.
- 2026-11-18: specificate quote quantitative (corpo 9x7 + paddock 9x4, terrazza quota base+4 con tenda arancio/bianco 3x4, scala a pioli `ladder` esterna).
