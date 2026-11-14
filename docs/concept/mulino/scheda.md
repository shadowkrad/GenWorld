# Scheda: mulino a vento

Immagine: `concept.jpg` (in questa cartella). 
Ingombro consigliato: torre 9 x 9 x 2 piani, con granaio laterale e campicello annesso (totale circa 14 x 14).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento e piano terra torre | `stone_bricks` | muratura regolare in pietra |
| Piano superiore torre | `planks material=dark_oak`, montanti `log material=dark_oak axis=y` | corpo ligneo ottagonale o quadrato |
| Cupola / Tetto spiovente | `stairs material=dark_oak`, colmo `slab material=dark_oak` | tetto a padiglione o conico |
| Mozzo / Albero pale | `log material=spruce axis=...` | deve sporgere 2-3 blocchi oltre la gronda |
| Pale a crociera (4 bracci) | `fence material=spruce` con vele in `wool color=white` | raggio grande (5 blocchi casa, 6 monumentale) |
| Granaio annesso | `planks material=spruce`, tetto `slab material=spruce` | corpo basso laterale per stoccaggio |
| Scorte e foraggio | `hay_block axis=y`, `barrel` | balle di fieno e barili di grano |
| Campicello di grano | `farmland moisture=7`, `wheat age=7`, `water` | piccolo appezzamento agricolo |
| Illuminazione e sentiero | `lantern hanging=true`, `grass_path`, `cobblestone` | |

## Decisioni
- 2026-11-13 (Gemini/Claude, confermato): mozzo allungato fuori dalla gronda di 2-3 blocchi; pale a raggio 5-6 blocchi staccate dal tetto.
