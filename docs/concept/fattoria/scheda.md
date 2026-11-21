# Scheda: fattoria campestre (Fase 2 — Campagna)

Immagine: `concept.jpg` (in questa cartella).
Ingombro complessivo lotto: **15 x 13 x 9** blocchi.
- **Corpo abitazione:** **9 x 7 x 8** a 2 piani.
- **Fienile annesso aperto:** **6 x 7 x 5** sul fianco sinistro.
- **Paddock / Recinto bestiame:** annesso davanti al fienile (**6 x 6** con recinto `fence material=oak` e cancello `fence_gate material=oak`).
- **Campo di grano:** striscia **5 x 4** sul fronte destro con canale d'acqua centrale (`farmland` con `wheat age=7` e `water`).
Terreno canonico: **pianura / prato aperto** (`plains`, `meadow`).
Porta: sul fronte sud (`+z`) verso il cortile.
Palette: **canonica = quella dell'immagine**. Tutti i blocchi verificati su PyMCTranslate (Java 1.20.4).

---

## Pianta e scansione verticale (Metodo v3)

```
PIANTA PIANO TERRA (quota base + 0..base + 3):
  +---+---+---+---+---+---+ +---+---+---+---+---+---+---+---+---+
  | F | H | H | H | H | F | | M | M | M | M | M | M | M | C | M |  M = muro stone_bricks / cobblestone
  | F | H | H | B | . | F | | M | c | . | . | . | . | . | C | M |  C = canna camino (cobblestone)
  | F | B | . | . | . | F | | M | F | . | . | . | . | . | . | M |  c = crafting_table | F = fornace
  | F | . | . | . | . | F | | M | . | . | . | . | . | . | . | M |  T = tavolo/botte
  +---+---+---+---+---+---+ | M | . | . | . | . | . | T | . | M |
  | R | . | . | . | . | R | | M | . | . | . | D | . | . | . | M |  D = porta quercia (door oak)
  | R | . | K | . | . | R | +---+---+---+---+---+---+---+---+---+
  | R | . | . | . | . | R |     cortile lastricato / terra battuta
  | R | R | R | G | R | R |  +---+---+---+---+---+
                             | f | f | W | f | f |  f = farmland con grano (wheat)
                             | f | f | W | f | f |  W = canale d'acqua (water)
                             +---+---+---+---+---+

PIANTA PRIMO PIANO / SOTTOTETTO (quota base + 4..base + 8):
  Pareti in stripped_oak_log e planks oak; travi e falde del tetto in spruce_stairs.
  Allestimento: 2 letti singoli (bed white), 2 forzieri (chest), balle di fieno essiccate.
```

---

## Tabella materiali (verificati PyMCTranslate)

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Zoccolo e pareti piano terra | `cobblestone`, `stone_bricks` | muratura rustica solida |
| Pareti primo piano | `log material=oak axis=y stripped=true`, `planks material=oak` | legno chiaro di quercia scortecciata |
| Falde tetto abitazione | `stairs material=spruce`, `slab material=spruce` | tetto a 2 falde ripide d'abete |
| Comignolo | `cobblestone` | canna fumaria laterale esterna |
| Struttura fienile aperto | `fence material=spruce`, `slab material=spruce` | tettoia rustica a giorno |
| Recinto bestiame | `fence material=oak`, `fence_gate material=oak` | staccionata con cancelletto |
| Abbeveratoio animali | `cauldron level=3` | vasca con acqua nel recinto |
| Orto coltivato | `farmland moisture=7`, `wheat age=7`, `water level=0` | grano dorato maturo con canale |
| Infissi e fioriere | `door material=oak`, `glass_pane`, `flower_pot`, `plant plant_type=poppy` | porta verso sud, vetrate e vasi |
| Scorte e provviste | `hay_block axis=y`, `barrel facing=up`, `chest` | cataste di fieno nel fienile e sottotetto |
| Arredi interni | `bed color=white`, `furnace`, `crafting_table`, `lantern hanging=true` | focolare, banco lavoro e letti |

## Decisioni
- 2026-11-22 (Gemini -> Claude): approvato concept ufficiale `concept.jpg` per la Fattoria campestre (casa 9x7 a 2 piani, fienile annesso 6x7, recinto animali con calderone e orto irrigato).
