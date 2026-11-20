# Scheda: santuario dei pellegrini

Immagine: `concept.jpg` (in questa cartella).
Ingombro: corpo cappella **7 x 7** (o **9 x 7**) + sagrato anteriore recintato **9 x 4** sul lato frontale **`-z`** (ingombro totale **9 x 11** o adattabile a lotto **9 x 9**).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

## Orientamento e vincoli di codice
- **Facciata e porta:** sul lato **`-z`** (verso la strada/sentiero).
- **Baule dei pellegrini (`chest`):** deve trovarsi in `(x, y + 1, z - 1)` (o aggiornare `libri_pellegrini` in modo coerente con la posizione dell'altare in fondo alla navata).
- **Integrita' strutturale:** nessun blocco sospeso; tutti gli elementi (campanile a vela, croce, archi, lanterne a braccio) poggiano su muri o pali.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Zoccolo della cappella (base) | `mossy_cobblestone` | fila inferiore perimetrale a contatto col terreno |
| Sentiero e sagrato | `cobblestone` | vialetto d'ingresso al centro del sagrato |
| Pareti della cappella | `stone_bricks`, `stone_bricks variant=mossy` | muratura chiusa con inserti muschiosi sparsi |
| Portale ad arco (fronte `-z`) | `stone_bricks`, `stairs material=stone_brick` | arco sporgente di 1 blocco sulla facciata |
| Porta d'ingresso | `door material=dark_oak` | doppia o singola verso `-z` |
| Finestre laterali e timpano | `stained_glass_pane color=yellow` (o `bars material=iron`) | 3 per fianco lungo + 2 ai lati del portale + 1 nel timpano |
| Falde del tetto | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | tetto scuro a capanna a 45° |
| Cornice dei timpani e gronda | `stairs material=stone_brick`, `slab material=stone_brick` | bordo chiaro a contrasto lungo le falde e i timpani |
| Campanile a vela e croce | `stone_bricks`, `stairs material=stone_brick`, `wall material=stone_brick` | archetto sopra la facciata frontale con croce sommitale |
| Campana | `bell attachment=ceiling` | sospesa nell'archetto del campanile a vela |
| Muretto basso del sagrato | `wall material=stone_brick`, `stone_bricks` | recinto basso aperto al centro per il sentiero |
| Panche per i pellegrini | `stairs material=spruce` | 2-3 panche nel sagrato rivolte verso il sentiero |
| Piccola fontana del sagrato | `stone_bricks`, `water` (o `cauldron level=3`) | vaschetta con acqua sul lato destro del sagrato |
| Lampioni a braccio | `fence material=spruce`, `lantern hanging=true` | pali con braccio a L sui due lati del sagrato |
| Ceri / Candele | `candle candles=3 lit=true` | ai lati della soglia e sull'altare interno |
| Pavimento interno e navata | `planks material=spruce`, `carpet color=red` | tappeto rosso centrale dalla porta all'altare |
| Altare, leggio e baule | `slab material=stone_brick`, `lectern`, `chest` | leggio verso i fedeli e baule del libro pellegrini |

## Pianta e sezione schematica (Metodo v3)
Viste: `concept.jpg` (isometrica), `retro.jpg` (retro absidale), `interno.jpg` (spaccato interno).

```
PIANTA SCHEMATICA (quota pavimento interno = base + 1, altezza interna = 5 blocchi fino al colmo 8):
Lato -z/+z (Nord, altare)
  +---+---+---+---+---+---+---+
  | M | A | A | L | A | B | M |  M = muro pietra (stone_bricks)
  | M | . | P | R | P | . | M |  A = altare rialzato (slab stone_brick)
  | M | . | . | R | . | . | M |  L = leggio (lectern) | B = baule (chest)
  | M | . | P | R | P | . | M |  P = panche abete (stairs spruce)
  | M | . | . | R | . | . | M |  R = tappeto rosso (carpet red)
  +---+---+---+ D +---+---+---+  D = porta quercia scura (door dark_oak)
  | W | . | C | . | C | . | W |  W = muretto sagrato (wall stone_brick)
  | W | L | p | S | p | F | W |  C = candele | L = lampione | F = fontana
  +---+---+---+ S +---+---+---+  p = panche esterne | S = sentiero (cobblestone)
Lato frontale (ingresso)

SEZIONE LONGITUDINALE (altezza totale con campanile = 13 blocchi):
  Y+11..13: Croce (wall stone_brick) sopra archetto
  Y+08..10: Campanile a vela con campana (bell) sopra facciata
  Y+05..07: Tetto a capanna 45 deg (deepslate_tile + bordo stone_brick)
  Y+02..04: Pareti chiuse + finestre vetrate strette (1x2)
  Y+01:     Zoccolo mossy_cobblestone (1 corso) + pavimento legno interno
  Y+00:     Terreno / Sagrato cobblestone
```

## Decisioni
- 2026-11-20 (Gemini -> Claude): approvato il concept della cappella chiusa in mattoni di pietra con tetto d'ardesia bordato di pietra, campanile a vela con croce, sagrato recintato con fontana, panche, lampioni e candele. Tutti i nomi universali verificati con PyMCTranslate (nota: usare `stone_bricks variant=mossy` invece di `mossy_stone_bricks`).
