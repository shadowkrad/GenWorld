# Scheda: dimora del deserto

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: 9 x 10 x 1 piano (con terrazza a gradoni e scaletta esterna).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Misure e Quote Geometriche di Dettaglio
- **Sedime e Inviluppo:** Pianta **9 x 10** a terra, 1 piano abitabile con terrazza praticabile sul tetto.
- **Pareti e Struttura:**
  - Quota: da `base` a `base + 4` (altezza utile 4 blocchi).
  - Muratura principale: arenaria liscia `sandstone variant=smooth`.
  - Cantonali e fasce decorative: `sandstone variant=cut` e `sandstone variant=chiseled`.
  - Portale d'ingresso: con scalino d'accesso e porta in legno chiaro `door material=birch`.
- **Terrazza Sul Tetto (Tetto Piano Praticabile):**
  - Quota pavimento terrazza: `base + 4`, calpestabile in `sandstone variant=smooth`.
  - Parapetto perimetrale: alto 1 blocco (a quota `base + 5`), sagomato a gradoni con `stairs material=sandstone` e `slab material=sandstone`, con piccoli merletti decorativi agli angoli.
- **Scaletta Esterna a Giorno:**
  - Posizione: appoggiata a una parete laterale, larga 1 blocco, sale da quota `base` fino a quota `base + 4`.
  - Gradini: in `stairs material=sandstone` con muretto o corrimano di protezione.
- **Baldacchino Parasole Sulla Terrazza:**
  - Ingombro: **3 x 4** blocchi sulla terrazza.
  - Montanti: 4 paletti di staccionata chiara `fence material=birch` alti 2 blocchi (da quota `base + 5` a `base + 6`).
  - Copertura: tendalino a strisce alternate in lana rossa e gialla `wool color=red` e `wool color=yellow`.
- **Arredi e Dettagli Esterni:**
  - Vasi in terracotta con cactus `flower_pot plant=cactus` (tradotto in Java come `minecraft:potted_cactus`) posizionati agli angoli della terrazza e a lato dell'ingresso.
  - Finestre con scuri aperti in `trapdoor material=birch open=true`.
  - Terreno circostante in sabbia `sand` con arbusti secchi `plant plant_type=dead_bush`.

| Regione dell'immagine | Blocco universale (nome nel codice) | Nome Java | Note e Misure |
|---|---|---|---|
| Pareti principali | `sandstone variant=smooth` | `minecraft:smooth_sandstone` | arenaria liscia chiara |
| Cantonali e rilievi | `sandstone variant=cut`, `sandstone variant=chiseled` | `minecraft:cut_sandstone`, `minecraft:chiseled_sandstone` | modanature e rilievi cesellati |
| Terrazza sul tetto | `sandstone variant=smooth` | `minecraft:smooth_sandstone` | pavimento piano praticabile a quota base+4 |
| Parapetto a gradoni | `stairs material=sandstone`, `slab material=sandstone` | `minecraft:sandstone_stairs`, `minecraft:sandstone_slab` | parapetto sagomato alto 1 blocco |
| Scaletta esterna | `stairs material=sandstone` | `minecraft:sandstone_stairs` | scala 1 blocco su parete laterale |
| Montanti baldacchino | `fence material=birch` | `minecraft:birch_fence` | 4 montanti alti 2 blocchi |
| Tendalino parasole | `wool color=red`, `wool color=yellow` | `minecraft:red_wool`, `minecraft:yellow_wool` | telo a strisce 3x4 |
| Porta e scuri finestre | `door material=birch`, `trapdoor material=birch` | `minecraft:birch_door`, `minecraft:birch_trapdoor` | infissi in legno chiaro |
| Vasi con cactus | `flower_pot plant=cactus` | `minecraft:potted_cactus` | decorazioni desertiche (vaso con cactus) |
| Lanterna d'ingresso | `lantern hanging=true` | `minecraft:lantern` | sopra o a lato della porta |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): stile orientale desertico in arenaria liscia e intagliata, baldacchino rosso/giallo.
- 2026-11-14: specificate quote della terrazza, scaletta esterna a giorno, misure baldacchino (3x4 su pali di betulla) e parapetto sagomato.
