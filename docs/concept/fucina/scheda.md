# Scheda: fucina del fabbro

Immagine: `concept.jpg` (in questa cartella).
Ingombro consigliato: 10 x 10 x 1 piano (tettoia aperta su pilastri).
Palette: **canonica = quella dell'immagine**. Nessuna sostituzione automatica per bioma.

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Basamento e pavimento | `cobblestone`, `stone_bricks` | lastrico in pietra resistente al fuoco |
| Pilastri portanti della tettoia | `log material=dark_oak axis=y` | montanti massicci a vista |
| Tettoia aperta | `stairs material=deepslate_tile`, `slab material=deepslate_tile` | tegole scure resistenti a scintille |
| Canna fumaria e cappa | `brick_block` | mattoni rossi d'argilla |
| Comignolo | `stairs material=brick` con `campfire lit=true` in cima | fumo costante |
| Altoforno da forgia | `blast_furnace lit=true` | cuore termico dell'officina |
| Incudine | `anvil facing=north damage=0` | posata su ceppo o pavimento |
| Mola d'affilatura | `grindstone face=floor facing=north` | |
| Vasca di tempra | `cauldron level=3` | colmo d'acqua per raffreddare il metallo |
| Arredi e scorte | `barrel`, `chest`, `lantern` | ceste di carbone e barre di ferro |

## Decisioni
- 2026-11-13 (proposta di Gemini, in attesa di revisione di Alessio): camino in mattoni rossi `brick_block` e tetto in ardesia `deepslate_tile`.
