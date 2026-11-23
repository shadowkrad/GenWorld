# Scheda Tecnica v3: Arena del Devastatore (Sito d'Esplorazione)

Anfiteatro fortificato circolare/ottagonale di pietra e mattoni con torrette lanterne, colonne d'agguato e pedana centrale per lo scontro con il boss Devastatore.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_arena`, `_spazio`)
- **Ingombro Pianta**: 25 x 25 blocchi (da `x - 12` a `x + 12`, da `z - 12` a `z + 12`).
- **Altezza Totale**: 8 blocchi (da `y - 1` a `y + 6`).
- **Platea Pavimentata**: 25 x 25 a quota `y - 1` in mattoni di pietra muschiosi (`mossy_stone_bricks`).
- **Cinta Muraria d'Anello**: Spessore 1 blocco, altezza 4 blocchi (`y .. y + 3`) in mattoni di pietra (`stone_bricks`).
- **Coronamento**: Parapetto perimetrale in muretti di mattoni di pietra a quota `y + 4`.
- **8 Torrette/Pilastri Esteri**: Pilastri 1 x 1 in mattoni di pietra cesellati (`chiseled_stone_bricks`) alti 6 blocchi (`y .. y + 5`) con lanterna a `y + 6` posti agli 4 angoli e alle 4 mediane cardinali.
- **4 Colonne Interne**: Pilastri 1 x 1 in mattoni di pietra alti 5 blocchi (`y .. y + 4`) a coordinate `(x ± 6, z ± 6)`.
- **Pedana Centrale del Boss**: Piattaforma 5 x 5 a quota `y` in mattoni di pietra spaccati (`cracked_stone_bricks`).
- **Ingresso**: Varco aperto luce 3 a Sud `(x - 1 .. x + 1, y .. y + 2, z + 12)`.
- **Zona Tesoro**: 2 forzieri monumentali a Nord in `(x, y, z - 10)` e `(x - 2, y, z - 10)` rivolti a Sud.
- **Boss Arena**: Devastatore con nome cerimoniale (`Brontolo il Devastatore`, `Zanna Rossa`, `Cornogrande`, `il Rovinatore`) posizionato al centro `(x, y, z)`.

---

## 2. Pianta Quotata e Disposizione Spaziale

```
                     [Nord: z - 12]
         T-------T-------T-------T-------T
         |#             [F][F]          #|  Legenda:
         |   .       .       .       .   |  # = Mura anello (stone_bricks H=4)
         |     C                   C     |  T = Torretta esterna (chiseled H=6 + Lanterna)
         |                               |  C = Colonna interna (stone_bricks H=5)
         |                               |  P = Pedana centrale 5x5 (cracked_stone_bricks)
         T                               T  B = Boss Devastatore (ravager al centro)
         |           P P P P P           |  [F] = Forziere tesoro (boss_arena, facing=south)
         |           P P P P P           |  = = Varco d'ingresso aperto luce 3
         |           P P B P P           |  . = Pavimento arena (mossy_stone_bricks a y-1)
         |           P P P P P           |
         |           P P P P P           |
         T                               T
         |                               |
         |                               |
         |     C                   C     |
         |   .       .       .       .   |
         |#             ===             #|
         T-------T-------+-------T-------T
                     [Sud: z + 12]
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Platea pavimento arena | `mattoni_m` | `minecraft:mossy_stone_bricks` | Quota `y - 1` |
| Muro anello perimetrale | `mattoni` | `minecraft:stone_bricks` | Spessore 1, quota `y .. y + 3` |
| Parapetto superiore | `muretto` | `minecraft:stone_brick_wall` | Quota `y + 4` lungo il perimetro |
| 8 Torrette d'angolo e mediane | `mattoni_s` | `minecraft:chiseled_stone_bricks` | Quota `y .. y + 5` |
| Lanterne torrette | `lanterna` | `minecraft:lantern` | `[hanging=false]` a quota `y + 6` |
| 4 Colonne interne d'agguato | `mattoni` | `minecraft:stone_bricks` | Quota `y .. y + 4` in `(x ± 6, z ± 6)` |
| Pedana centrale da duello | `mattoni_c` | `minecraft:cracked_stone_bricks` | 5 x 5 a quota `y` |
| Forzieri del bottino (x2) | `forziere` | `minecraft:chest` | `[facing=south]` a `(x, y, z-10)` e `(x-2, y, z-10)` |
| Boss guardiano | mob | `minecraft:ravager` | Boss capo con nome custom a `(x, y, z)` |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `boss_arena`
- **Contenuto tipico**: Diamanti (2-6), smeraldi (4-12), mele d'oro (2-4), selle, armature per cavalli di diamante, lingotti di ferro e lingotti d'oro.
