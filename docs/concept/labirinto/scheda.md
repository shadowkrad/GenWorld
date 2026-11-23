# Scheda Tecnica v3: Labirinto di Siepi (Sito d'Esplorazione)

Labirinto di siepi procedurale con percorso generato ad albero (DFS) e radura centrale con forziere del tesoro e guardiano.

---

## 1. Dati Generali e Rilievo d'Ingombro
- **Codice generatore**: `genworld/siti.py` (`disegna_labirinto`, `_labirinto`)
- **Ingombro Pianta**: 17 x 17 blocchi (da `x0 = x - 8` a `x0 + 16 = x + 8`, da `z0 = z - 8` a `z0 + 16 = z + 8`).
- **Altezza Totale**: 11 blocchi (da `y - 6` a `y + 4`).
- **Spazio di Fondazione**: `y - 6 .. y - 2` riempimento di terra solida; `y - 1` manto erboso.
- **Quota Calpestio Sentieri**: `y` (terra battuta ed erba naturale).
- **Altezza Siepi**: 3 blocchi (`y .. y + 2`).
- **Volume Aereo Libero**: `y .. y + 4` (spazio a cielo aperto ripulito).
- **Ingresso**: Varco aperto a Sud-Ovest in `(x0, z0 + 1)` per quote `y .. y + 2`.
- **Radura Centrale**: Piazza 3 x 3 centrata in `(cx, cz) = (x0 + 8, z0 + 8)` con pavimento in mattoni di pietra muschiosi a quota `y - 1`.

---

## 2. Pianta Quotata e Disposizione Spaziale

```
          [Nord: z0]
       +-----------------+
       |#################|  Legenda:
       |#   #       #   #|  # = Siepe di foglie di quercia (H=3)
       |# # # ### # # # #|  . = Sentiero a cielo aperto (largh. 1 blocco)
       |# #   #   #   # #|  P = Piazzetta centrale 3x3 (mattoni muschiosi)
       |# ##### ### ### #|  T = Forziere del tesoro (mago_tesoro)
       |#     #   #     #|  L = Lanterna su cippo angolare
       |### # # P P P # #|  R = Guardiano (Ragno delle caverne)
       |#   # # P T P # #|  I = Ingresso aperto (Sud-Ovest)
       |# ### # P P P # #|
       |#       #   # R #|
       |# ### ### # ### #|
       |#   #     #     #|
       |# # ##### ##### #|
       |# #             #|
       |# ### ######### #|
       |I               #|
       |#################|
       +-----------------+
 [Ovest: x0]          [Est: x0 + 16]
          [Sud: z0 + 16]
```

---

## 3. Tabella Materiali Universali (Java 1.20.4)

| Elemento Architettonico | Alias Interno | Blocco Minecraft (Java 1.20.4) | Proprietà di Stato |
|---|---|---|---|
| Mura del labirinto | `siepe` | `minecraft:oak_leaves` | `[distance=1,persistent=true]` |
| Pavimento radura centrale | `mattoni_m` | `minecraft:mossy_stone_bricks` | - |
| Suolo sentieri e contorno | `erba` | `minecraft:grass_block` | `[snowy=false]` |
| Substrato di fondazione | `terra` | `minecraft:dirt` | - |
| Illuminazione radura | `lanterna` | `minecraft:lantern` | `[hanging=false]` (a terra in `cx-1, cz-1` e `cx+1, cz+1`) |
| Forziere centrale | `forziere` | `minecraft:chest` | `[facing=south]` |
| Guardiano della radura | mob | `minecraft:cave_spider` | Entità guardiana a `(cx+1, y, cz-1)` |

---

## 4. Bottino e Ricompense
- **Tabella Loot**: `mago_tesoro`
- **Contenuto tipico**: Perle dell'ender, lapislazzuli, bottiglie d'esperienza, libri incantati, smeraldi, mele dorate.
