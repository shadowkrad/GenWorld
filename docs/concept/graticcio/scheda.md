# Scheda: casa a graticcio medievale

Immagine: `concept.jpg`. Piano terra in pietra, primo piano aggettante a graticcio bianco, tetto ripido.
Palette canonica = quella dell'immagine.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Piano terra | `cobblestone`, cantonali `stone_bricks` | muratura irregolare |
| Arco del portale | `stairs material=stone_brick half=top` | portale archivoltato |
| Porta | `door material=dark_oak` | massiccia, con ferramenta |
| Graticcio (travi verticali e a X) | `log material=dark_oak` (o spruce) orientati | telaio scuro a vista |
| Tamponamento | `calcite` (prima scelta), alternative `concrete_powder color=white`, `diorite` | bianco gesso |
| Cordolo / sbalzo | `stairs material=dark_oak half=top`, `trapdoor material=dark_oak` | marcapiano aggettante |
| Finestre | `glass_pane` | strette, rettangolari |
| Persiane | `trapdoor material=dark_oak open=true` | |
| Tetto a due falde ripide | `stairs material=spruce`, colmo `slab material=spruce` | |
| Bordo e frontone | `stairs material=dark_oak` | incornicia la falda |
| Camino laterale | `brick_block` | mattoni rossi |
| Comignolo | `stairs material=brick` + `campfire` | |
| Pozzo | `cobblestone`, `fence material=spruce`, `stairs material=spruce`, `chain`, secchio | sul fianco sinistro |

## Da confermare

- Travi a X: quali blocchi diagonali? (Le travi diagonali richiedono blocchi a gradino: `stairs`/`slab` o log orientati.)
- Tamponamento: `calcite` o `diorite`?

## Per Claude (motore)

Stessa estensione di `casa()` della bottega + pattern a X del graticcio e camino con materiale proprio.
