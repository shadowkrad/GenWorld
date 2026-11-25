# Registro di Allineamento Metodo v3: Labirinto di Siepi

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (confronto col viewer)
- **Riferimento Codice**: `genworld/siti.py:355-390` (`disegna_labirinto`, `_labirinto`)
- **Ultima Revisione**: 2026-11-25 (generato `concept.jpg`: siepi 17x17 H=3, radura muschiosa centrale con baule e ragno coincidono; in `concept.jpg` compaiono 4 lanterne agli angoli della radura anziché le 2 diagonali del codice)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Orizzontale | 17 x 17 blocchi (`N_LABIRINTO = 8`, `2n + 1`) | 17 x 17 blocchi | Conforme |
| Altezza Siepi | 3 blocchi (`y .. y + 2`) | 3 blocchi (`y .. y + 2`) | Conforme |
| Materiale Siepi | `oak_leaves` (`siepe`) | `minecraft:oak_leaves` | Conforme |
| Spazio Radura Centro | 3 x 3 (`cx - 1 .. cx + 1, cz - 1 .. cz + 1`) | 3 x 3 | Conforme |
| Pavimento Centro | `mossy_stone_bricks` (`mattoni_m`) a `y - 1` | `minecraft:mossy_stone_bricks` | Conforme |
| Forziere | `(cx, y, cz)`, orientamento South | `(cx, y, cz)`, `facing=south` | Conforme |
| Loot Table | `mago_tesoro` | `mago_tesoro` | Conforme |
| Illuminazione | 2 lanterne agli angoli diagonali della radura | 2 lanterne `minecraft:lantern` | Conforme |
| Guardiano | `ragno_grotta` (`cave_spider`) a `(cx + 1, y, cz - 1)` | `minecraft:cave_spider` | Conforme |

---

## 3. Note Costruttive
- Il labirinto è scavato con DFS da un reticolo perfetto, garantendo che ci sia un unico percorso o percorsi coerenti senza vicoli ciechi isolati.
- Il sentiero ha larghezza netta di 1 blocco, con siepi alte 3 blocchi che impediscono di scavalcare saltando.
- La radura centrale offre respiro visivo e accoglie il forziere su zoccolo muschioso.
