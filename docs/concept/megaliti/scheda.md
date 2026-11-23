# Scheda: megaliti e ruderi antichi

Comprende i tre antichi monumenti di pietra posati sui rilievi e sulle colline prima della civiltà medievale (`genworld/ruderi.py`):
1. **Cromlech (Cerchio di Pietre / Stonehenge)**: 17 x 7 x 17
2. **Tempio in Rovina (Colonnato Antico)**: 11 x 8 x 7
3. **Dolmen**: 7 x 4 x 7

Palette: **canonica pietra naturale e muschio**. Nessuna sostituzione automatica per bioma.

---

## Piante e rilievi geometrici (Metodo v3)

```
1. CROMLECH (CERCHIO DI PIETRE, 17 x 7 x 17):
   - Geometria: cerchio di raggio r = 7 blocchi attorno al centro (x=8, z=8);
   - Composizione perimetrale: 11 menhir eretti (ciascuno alto 3-5 blocchi), di cui statisticamente 2-3 crollati distesi al suolo (spezzoni orizzontali di 3 blocchi);
   - Trilite centrale monumentale (x=8, z=8):
     * 2 pilastri verticali paralleli alti 4 blocchi;
     * 1 architrave massiccio monolitico orizzontale in cima lungo 3 blocchi a quota Y4;
     * Blocco d'altare al centro a quota Y1 con candela accesa (`candle lit=true`);
   - Terreno: letto circolare di muschio (`moss_carpet` e `moss_block`) frammisto a erba selvatica.

2. TEMPIO IN ROVINA (11 x 8 x 7):
   - Basamento: zoccolo rettangolare 11 x 7 in mattoni di pietra squadrata (`stone_bricks`);
   - Colonnato: due file parallele di colonne classiche (interasse 3 blocchi), spezzate a altezze asimmetriche (quote da 2 a 5 blocchi);
   - Architrave superstite: trave orizzontale monolitica ancora sospesa in bilico su una coppia di colonne intatte;
   - Rocchi di colonna e capitelli crollati sul pavimento ricoperto di crepe e muschio.

3. DOLMEN (7 x 4 x 7):
   - Basamento: 7 x 7 con terriccio e muschio;
   - Struttura megalitica: 2 grandi monoliti verticali paralleli (alti 2 blocchi, spessore 1-2);
   - Lastra di copertura (tavola): grande lastra orizzontale di pietra grezza (3x3 o 3x4) posata sopra i due montanti a quota Y3.
```

## Materiali bloccati

| Regione | Blocco universale | Note |
|---|---|---|
| Monoliti e menhir | `andesite`, `mossy_cobblestone`, `cobblestone`, `stone`, `mossy_stone_bricks` | pietre megalitiche intemperizzate |
| Basamento tempio | `stone_bricks`, `mossy_stone_bricks`, `cracked_stone_bricks` | podio classico con gradini |
| Colonne tempio | `stone_bricks`, `stone_brick_wall`, `smooth_stone` | rocchi e fusti di colonna |
| Pavimento e muschio | `moss_carpet`, `moss_block`, `coarse_dirt`, `short_grass` | letto vegetale antico |
| Altare e fiamma | `stone`, `candle lit=true`, `candle color=white` | candela rituale nel cuore del cromlech |

## Decisioni
- 2026-11-20: inseriti nel piano generale della Fase 3.
- 2026-11-23: formalizzata scheda quantitativa v3 per le tre tipologie canoniche di `ruderi.py` (Cromlech 17x7x17, Tempio 11x8x7, Dolmen 7x4x7).
