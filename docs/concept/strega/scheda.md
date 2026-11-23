# Scheda: capanna della strega

Palafitta magica isolata nelle acque basse della palude (`genworld/siti.py:disegna_strega`):
- Ingombro: 7 x 7 (piattaforma palafitta), altezza totale circa 11 blocchi (pali alti 3-6 blocchi nell'acqua/fango, altezza interna utile 4 blocchi, tetto a gradoni H=3).
- Posizione piano utile: elevato a quota `p = y + 3` sopra l'acqua.

Palette: **canonica palude magica** (quercia scura, abete, calderone e alambicco). Nessuna sostituzione automatica per bioma.

---

## Pianta e interni schematici (Metodo v3)

```
PIANTA PALAFITTA (7 x 7, quota p = y + 3):
  +---+---+---+---+---+---+---+
  | P | A | A | A | A | A | P |  P = Pali portanti angolari in quercia scura (dark_oak_log axis=y)
  | A | K | B | . | . | F | A |  A = Pareti esterne in assi d'abete (spruce_planks)
  | A | L | . | . | . | . | A |  K = Calderone da pozioni (cauldron level=3)
  | A | . | t | t | t | . | . |  B = Alambicco da alchimia (brewing_stand)
  | A | c | t | t | t | . | D |  L = Banco da lavoro (crafting_table) | c = Librerie magiche (bookshelf)
  | A | C | C | . | . | F | A |  t = Tappeto cerimoniale nero centrale (carpet color=black 3x3)
  | P | A | A | A | A | A | P |  F = Forzieri magici a parete (chest tipo mago_tesoro e mago_stanza)
  +---+---+---+---+---+---+---+  D = Porta aperta a Est (+x) con lanterna sul portico
                      | s |      s = Scaletta esterna a 4 gradini (stairs dark_oak)
                      | s |
                      | s |
                      | s |

SCANSIONE VERTICALE:
- Quota y..y+2: 4 pali di sostegno angolari immersi nell'acqua/fango (`log material=dark_oak`);
- Quota p (y+3): pavimento a piattaforma 7x7 in assi scure (`planks material=dark_oak`);
- Quota p+1..p+4: pareti in assi d'abete (`planks material=spruce`) con montanti angolari scuri (`log material=dark_oak`), finestre in vetro (`glass`), e porta a filo pavimento;
- Quota p+5..p+7: tetto a padiglione a gradoni in assi e lastre di quercia scura (`planks dark_oak` e `slab dark_oak`);
- Allestimento interno: lanterna appesa al centro della volta (`lantern hanging=true`), calderone, alambicco, librerie fino al soffitto, 2 forzieri e tappeto nero 3x3.
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Pali della palafitta | `log material=dark_oak axis=y` | montanti 1x1 affondati nell'acqua |
| Pavimento piattaforma | `planks material=dark_oak` | tavolato scuro resistente all'umidità |
| Pareti della capanna | `planks material=spruce` | assi d'abete calde a contrasto |
| Montanti d'angolo | `log material=dark_oak axis=y` | cantonali in legno massiccio |
| Tetto a gradoni | `planks material=dark_oak`, `slab material=dark_oak` | copertura piramidale a gradoni |
| Scaletta d'accesso | `stairs material=dark_oak`, `planks material=dark_oak` | 4 gradini che scendono verso terra |
| Finestre | `glass` | finestre quadrate semplici |
| Alchimia e magia | `brewing_stand`, `cauldron` | banco di distillazione e calderone |
| Mobili e tomi | `bookshelf`, `crafting_table`, `chest` | librerie piene di libri di pozioni |
| Pavimentazione interna | `carpet color=black` | tappeto rituale 3x3 al centro |
| Illuminazione | `lantern hanging=true`, `lantern` | una lanterna a soffitto, una sul portico |

## Decisioni
- 2026-11-20: inserita nel piano generale della Fase 4 come luogo d'esplorazione della palude.
- 2026-11-23: formalizzata scheda quantitativa v3 allineata alle coordinate esatte di `genworld/siti.py:disegna_strega` (palafitta 7x7 su pali a p=y+3, scaletta a Est, alambicco, calderone, librerie e 2 forzieri).
