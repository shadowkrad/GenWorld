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

## Modifica dal gioco, 2026-11-27
Il proprietario ha rifatto la radura nella mini mappa "Labirinto di siepi" (`genworld/mini_mappe.py`, riletta con `--rileggi`). Riportato nel codice (`siti.disegna_labirinto`) e nel viewer: la radura centrale e' una **piazza 5 x 5** senza siepe, selciata di mattoni muschiosi, con **quattro paletti di staccionata e una lanterna sopra agli angoli** (le due lanterne di prima, dentro il 3 x 3, sono tolte); il forziere resta al centro. Le altre differenze lette (una trentina di colonne di siepe spostate, i valori `distance` delle foglie) sono ritocchi al labirinto casuale: il generatore ne fa uno diverso per ogno sito, quindi non si fissano. Nota: nel mondo i 16 blocchi del bordo della piazza erano "infested mossy stone bricks" (come i mattoni muschiosi, ma ne escono pesciolini d'argento se si rompono): nel codice ho messo i mattoni muschiosi normali.
