# Scheda: dimora della savana

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: **9 x 11 x 1 piano** (edificio 9 x 7 + paddock annesso 9 x 4).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Misure e Quote Geometriche di Dettaglio
- **Sedime e Inviluppo Complessivo:** Pianta **9 x 11** a terra:
  - **Corpo abitativo:** rettangolo **9 x 7** a 1 piano (quota da `base` a `base + 4`).
  - **Paddock / Recinto bestiame:** annesso sul fronte a sinistra (5 x 4 nel lotto da 11), perimetrato da staccionata in acacia `fence material=acacia` con cancelletto `fence_gate material=acacia`, lasciando libero l'accesso alla porta a destra.
  - Allestimento paddock: 2 balle di fieno `hay_block axis=y`, 1 melone maturo `melon`, 2 barili `barrel`.
- **Pareti e Telaio:**
  - Quota: da `base` a `base + 4` (altezza utile 4 blocchi).
  - Basamento / zoccolo a terra (quota `base`): fango compresso `packed_mud`.
  - Pareti principali (da `base + 1` a `base + 4`): doghe orizzontali calde in assi d'acacia `planks material=acacia`.
  - Cantonali d'angolo: tronchi d'acacia verticali con corteccia `log material=acacia axis=y stripped=false` che salgono di 2 blocchi oltre la terrazza.
  - Trave di raccordo sotto la terrazza: in acacia.
- **Tetto Piano / Terrazza Solare (Quota `base + 4`):**
  - Quota pavimento terrazza: `base + 4`, calpestabile in assi d'acacia `planks material=acacia`.
  - Parapetto perimetrale: lastre di pietra liscia grigia `slab material=smooth_stone` (o `stone`).
  - Orto pensile di meloni sul tetto: terreno arato `farmland`, canale d'acqua `water` e coltura di meloni maturi `melon`.
  - Accesso alla terrazza: scala a pioli esterna `ladder` montata sulla parete esterna da quota `base` fino a `base + 5` con imbocco aperto nel parapetto.
- **Tenda Parasole sulla Terrazza:**
  - Ingombro: **3 x 4** blocchi in un angolo della terrazza.
  - Montanti: 4 staccionate d'acacia `fence material=acacia` alte 2 blocchi (da quota `base + 5` a `base + 6`).
  - Telo parasole: tendalino a strisce alternate di lana arancione e lana gialla `wool color=orange` e `wool color=yellow`.
- **Aperture & Arredi:**
  - Porta d'ingresso: a destra in legno d'acacia `door material=acacia`.
  - Finestre: schermate da persiane aperte in botole d'acacia `trapdoor material=acacia open=true`.
  - Lanterna: appesa sopra il portale d'ingresso `lantern hanging=true`.

| Regione dell'immagine | Blocco universale (nome nel codice) | Nome Java | Note e Misure |
|---|---|---|---|
| Zoccolo a terra | `packed_mud` | `minecraft:packed_mud` | fango compresso di basamento |
| Pareti principali | `planks material=acacia` | `minecraft:acacia_planks` | doghe d'acacia arancioni calde |
| Cantonali d'angolo | `log material=acacia axis=y stripped=false` | `minecraft:acacia_log` | tronchi d'acacia che svettano |
| Terrazza sul tetto | `planks material=acacia` | `minecraft:acacia_planks` | solaio calpestabile a quota base+4 |
| Parapetto terrazza | `slab material=smooth_stone` | `minecraft:smooth_stone_slab` | orlo protettivo in pietra grigia |
| Orto pensile sul tetto | `farmland`, `water`, `melon` | `minecraft:farmland`, `minecraft:water`, `minecraft:melon` | melonaia irrigata sulla terrazza |
| Scala esterna | `ladder` | `minecraft:ladder` | scala a pioli da terra a base+5 |
| Montanti baldacchino | `fence material=acacia` | `minecraft:acacia_fence` | 4 pali alti 2 blocchi |
| Tenda parasole | `wool color=orange`, `wool color=yellow` | `minecraft:orange_wool`, `minecraft:yellow_wool` | telo a strisce 3x4 arancio/giallo |
| Porta e scuri finestre | `door material=acacia`, `trapdoor material=acacia` | `minecraft:acacia_door`, `minecraft:acacia_trapdoor` | infissi in acacia arancione |
| Recinto paddock | `fence material=acacia`, `fence_gate material=acacia` | `minecraft:acacia_fence`, `minecraft:acacia_fence_gate` | recinto bestiame 5x4 a sinistra |
| Fieno, meloni e barili | `hay_block axis=y`, `melon`, `barrel` | `minecraft:hay_block`, `minecraft:melon`, `minecraft:barrel` | arredi paddock |
| Lanterna d'ingresso | `lantern hanging=true` | `minecraft:lantern` | illuminazione portale |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): stile savana arancione caldo, terrazza solare con tenda e meloni.
- 2026-11-18: riallineata la scheda alla lettura contrattuale dell'immagine (doghe acacia, orto pensile di meloni, orlo pietra liscia grigia, tenda arancio/giallo e recinto a sinistra).
