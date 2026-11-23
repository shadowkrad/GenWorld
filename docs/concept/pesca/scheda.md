# Scheda Tecnica v3: Capanno del Pescatore di Riva (Sito d'Esplorazione)

Capanno in legno d'abete e assi di quercia su palafitte di riva lacustre/marittima, dotato di molo d'attracco esteso con palafitte sommerse, bitta, lanterna segnaletica, forziere del pescatore e barili di stoccaggio.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_pesca`, `_spazio`)
- **Ingombro Pianta Complessivo**: 14 x 5 blocchi:
  - Capanno: 7 x 5 blocchi (da `x - 3` a `x + 3`, da `z - 2` a `z + 2`).
  - Molo sporgente a Est: 6 x 3 blocchi (da `x + 4` a `x + 9`, da `z - 1` a `z + 1`).
- **Altezza Totale**: 8 blocchi (da `y - 3` su palafitte a `y + 4` col tetto).
- **Spazio di Rispetto**: `_spazio(d, s, 5, 7, 4)` ripulisce l'area attorno alla capanna.
- **Quota Pavimento Capanno**: `y` (assi di quercia, 7 x 5).
- **Pareti del Capanno**: Assi d'abete (`spruce_planks`) alte 3 blocchi (`y + 1 .. y + 3`), interno cavo 5 x 3 ad aria.
- **Aperture Capanno**:
  - Porta d'ingresso a Est: varco 1 x 2 ad aria in `(x + 3, y + 1 .. y + 2, z)` rivolto verso il molo.
  - Finestra a Ovest: blocco di vetro in `(x - 3, y + 2, z - 2)`.
- **Copertura del Capanno**:
  - Solaio di copertura: 7 x 5 assi di quercia a quota `y + 4`.
  - Cornicione perimetrale a sbalzo: 9 x 7 lastre di pietra (`stone_slab`) a quota `y + 4`.
- **Molo & Palafitte Sommerse**:
  - Piano di calpestio del molo: 6 x 3 assi di quercia da `x + 4` a `x + 9` a quota `y`.
  - 4 Pali di sostegno immersi in acqua: tronchi verticali di quercia (`oak_log`) da `y - 3` a `y - 1` a coordinate `(x + 4, z ± 1)` e `(x + 8, z ± 1)`.
  - Bitta di testa molo: due staccionate a `(x + 9, y + 1, z ± 1)` con lanterna da ormeggio a `(x + 9, y + 2, z - 1)`.
- **Arredi Interni**:
  - Forziere del pescatore in `(x - 2, y + 1, z)` rivolto a Est (`east`).
  - 2 Barili da salagione/conserva ai lati del baule in `(x - 2, y + 1, z + 1)` e `(x - 2, y + 1, z - 1)`.
  - Lanterna a sospensione appesa a soffitto al centro della stanza in `(x, y + 3, z)`.

---

## 2. Pianta Quotata e Disposizione Spaziale

```
           [Nord: z - 2]
        +-------------+
        |  B          |
        |  [F]      = =======L  (Molo 6x3)
        |  B          |=======
        +-------------+
        |   Capanno   |
   [Ovest: x - 3]  [Est: x + 3] ---> Molo fino a x + 9
           [Sud: z + 2]

Legenda:
[F] = Forziere del pescatore (facing=east)
B = Barile di legno (conserva pesce)
= = Varco porta verso il pontile
=== = Tavolato del molo in assi (x+4..x+9, z-1..z+1)
L = Lanterna su staccionata di testata molo
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Pavimento capanno | `assi` | `minecraft:oak_planks` | 7 x 5 a quota `y` |
| Pareti perimetrali | `assi_ab` | `minecraft:spruce_planks` | Quota `y + 1 .. y + 3` |
| Tetto piano travi | `assi` | `minecraft:oak_planks` | 7 x 5 a quota `y + 4` |
| Cornicione a sbalzo | `lastra` | `minecraft:stone_slab` | `[type=bottom]` 9 x 7 a quota `y + 4` |
| Finestra vista lago/mare | `vetro` | `minecraft:glass` | A `(x - 3, y + 2, z - 2)` |
| Tavolato del molo | `assi` | `minecraft:oak_planks` | 6 x 3 a quota `y` |
| Pali di palafitta immersi | `tronco` | `minecraft:oak_log` | `[axis=y]` da `y - 3` a `y - 1` |
| Bitta del molo | `recinto` | `minecraft:oak_fence` | A `(x + 9, y + 1, z ± 1)` |
| Lanterna di segnalazione molo | `lanterna` | `minecraft:lantern` | `[hanging=false]` a `(x + 9, y + 2, z - 1)` |
| Lanterna interna capanno | `lanterna_app` | `minecraft:lantern` | `[hanging=true]` a `(x, y + 3, z)` |
| Forziere del pescatore | `forziere` | `minecraft:chest` | `[facing=east]` a `(x - 2, y + 1, z)` |
| Barili di conserva | `barile` | `minecraft:barrel` | A `(x - 2, y + 1, z ± 1)` |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `pesca` (mappata su `pescatore` in `genworld/bauli.py`)
- **Contenuto tipico**: Merluzzo crudo (3-8), salmone crudo (2-6), merluzzo cotto (3-8), canna da pesca con ami fortunati, smeraldi, secchio d'acqua.
