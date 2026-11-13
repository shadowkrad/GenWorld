# Scheda: casetta rurale

Immagine: `concept.jpg` (in questa cartella). Ingombro nel codice attuale: 15 x 20 x 17 (con orto).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento / zoccolo (1-2 blocchi) | `cobblestone`, `mossy_cobblestone` | pietra a vista con muschio alla base |
| Pilastri d'angolo e architravi | `log material=spruce axis=y`, `axis=x/z` | tronco d'abete grezzo |
| Muri e timpani | `planks material=spruce`, `log material=spruce stripped=true` (orizzontale) | assi d'abete alternate a tronchi scortecciati; **non quercia** |
| Falda del tetto | `stairs material=dark_oak` | gradoni in quercia scura |
| Colmo e sottogronda | `slab material=dark_oak`, `planks material=dark_oak` | |
| Porta | `door material=spruce` | |
| Tettuccio sull'ingresso | `stairs material=spruce` su `fence material=spruce` | piccola tettoia a sbalzo |
| Finestre | `glass_pane` | incassate |
| Scuri | `trapdoor material=spruce open=true` | verticali ai lati dei vetri |
| Canna fumaria | `cobblestone` / `wall material=cobblestone` | massiccia, restringe a 1x1 in cima |
| Comignolo | `campfire` racchiuso da 4 `trapdoor material=spruce open=true` | botole **in piedi**, a collare attorno al fuoco |
| Orto | `farmland moisture=7`, `water`, `wheat age=7`, carote | |
| Recinto dell'orto | `fence material=spruce`, `fence_gate material=spruce` | |
| Illuminazione | `lantern hanging=true` | sotto la gronda, appesa a una catena |

## Decisioni

- 2026-11-13 (Gemini, confermato): muri e telaio in **abete**, tetto in **quercia scura**. Nel codice c'era
  `oak` per un'ereditarieta' dalla palette "prato": errore, non scelta.

- 2026-11-13 (Gemini, confermato): le botole del comignolo sono `open=true`, cioe' in piedi a collare attorno al
  fuoco (`open=false` le stenderebbe come ripiani).
- 2026-11-13 (Claude): il camino e' una canna di ciottoli lungo il muro di testata, vicino al colmo, larga 2 x 2
  sopra la falda e 1 x 1 sotto il cappello.

## Da confermare

- Gronda: l'immagine ha uno sbalzo a gradoni con mensole sotto il timpano; il codice ha una fila di scale rovesciate.

## Per Claude (motore)

- palette fissa per la tipologia (vedi `STATO.md`), camino a due sezioni, gronda a gradoni, test di palette.
