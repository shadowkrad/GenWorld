# Scheda: casa sull'albero (Fase 2 — Campagna)

Immagine: `concept.jpg` (in questa cartella).
Ingombro: **13 x 13 x 18** (piattaforma **7 x 7** a quota `base + 6`, capanna **5 x 5** a quota `base + 7..base + 12`, chioma ellissoide attorno alla cima fino a quota `base + 18`).
Terreno canonico: **bosco** (quercia / betulla).
Palette: **canonica = quella dell'immagine**. Tutti i blocchi verificati su PyMCTranslate (Java 1.20.4).

## Pianta e scansione verticale (Metodo v3)

```
PIANTA PIATTAFORMA E CAPANNA (quota base + 6 / base + 7):
  +---+---+---+---+---+---+---+
  | F | F | F | F | F | F | F |  F = ringhiera (fence material=spruce)
  | F | L | c | . | . | . | F |  L = letto (bed red) | c = crafting_table
  | F | . | T | T | T | . | F |  T = tronco centrale (log material=oak 3x3 a quota base..base+5,
  | F | . | T | T | T | . | F |      1x1 al centro della stanza a quota base+7..base+12)
  | F | . | T | T | T | . | F |  B = baule (chest)
  | F | . | . | D | B | . | F |  D = porta (door material=spruce facing=south)
  | F | F | F | H | F | F | F |  H = botola/foro scala a pioli (ladder facing=north sul tronco)
  +---+---+---+---+---+---+---+
       fronte Sud (+z)

SCANSIONE VERTICALE:
  Y+13..Y+18: Chioma dell'albero (leaves material=oak, volume ellissoidale 13x13x6)
  Y+10..Y+12: Tetto a capanna/padiglione (stairs material=spruce, colmo slab material=spruce)
  Y+07..Y+09: Pareti capanna 5x5 (planks material=oak, cantonali log material=oak)
              Finestre con glass_pane e vasi da fiori (flower_pot con poppy)
              Porta a sud con lanterna appesa (lantern hanging=true)
  Y+06:       Piattaforma calpestabile 7x7 (planks material=spruce) con ringhiera fence spruce
  Y+04..Y+05: Puntoni e staffe diagonali di supporto a mensola (stairs/slabs/logs oak)
  Y+01..Y+05: Fusto del tronco 3x3 (log material=oak axis=y) con scala (ladder)
  Y+00:       Terreno erba con radici a contrafforte, 3 balle di fieno (hay_block), forzieri e barili
```

## Tabella materiali (verificati PyMCTranslate)

| Regione dell'immagine | Blocco universale | Note |
|---|---|---|
| Tronco maestoso e radici | `log material=oak axis=y stripped=false` | 3x3 alla base con radici svasate |
| Puntoni diagonali di sostegno | `stairs material=oak`, `slab material=oak`, `log material=oak` | staffe a sbalzo sotto la piattaforma |
| Piattaforma 7x7 | `planks material=spruce`, `slab material=spruce` | tavolato in abete con foro scala a sud |
| Ringhiera perimetrale | `fence material=spruce` | parapetto di protezione con varco scala |
| Pareti della capanna 5x5 | `planks material=oak`, `log material=oak axis=y` | pareti calde con cantonali in tronco |
| Copertura a falde | `stairs material=spruce`, `slab material=spruce` | tetto rustico incastonato tra i rami |
| Porta e botola d'accesso | `door material=spruce`, `trapdoor material=spruce` | porta rivolta a sud (+z) e botola scala |
| Scala di salita sul tronco | `ladder facing=north` | fissa sulla parete sud del tronco fino alla botola |
| Finestre e fioriere | `glass_pane`, `flower_pot`, `plant plant_type=poppy` | finestrelle con papaveri sui davanzali |
| Chioma e rami superiori | `leaves material=oak` | chioma densa attorno alla sommità |
| Arredi interni | `bed color=red`, `crafting_table`, `chest`, `lantern hanging=true` | letto, banco da lavoro, baule e lanterna |
| Dettagli a terra | `hay_block axis=y`, `barrel facing=up`, `chest`, funghi | catasta di fieno e provviste tra le radici |

## Decisioni
- 2026-11-20 (mockup Claude): prova di volumetria a blocchi 7x7 / 13x13 nel viewer.
- 2026-11-21 (Gemini -> Claude): approvato concept ufficiale `concept.jpg` con puntoni di supporto diagonali a mensola, porta a sud con lanterna, davanzali con fiori, arredi interni (letto, tavolo da lavoro, cassa) e dettagli a terra.
