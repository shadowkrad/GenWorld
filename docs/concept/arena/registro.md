# Registro di Allineamento Metodo v3: Arena del Devastatore

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (confronto col viewer)
- **Riferimento Codice**: `genworld/siti.py:393-419` (`disegna_arena`)
- **Ultima Revisione**: 2026-11-25 (generato `concept.jpg`: anfiteatro 25x25 in mattoni muschiosi, varco sud, 8 torrette esterne con lanterne, 4 colonne interne, pedana 5x5 col Devastatore e 2 forzieri a nord coincidono 1:1)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Pianta | 25 x 25 blocchi (`x - 12 .. x + 12, z - 12 .. z + 12`) | 25 x 25 blocchi | Conforme |
| Platea Pavimento | `mattoni_m` (`mossy_stone_bricks`) a `y - 1` | `minecraft:mossy_stone_bricks` a `y - 1` | Conforme |
| Mura d'Anello | `mattoni` (`stone_bricks`) spessore 1, `y .. y + 3` | `minecraft:stone_bricks` H=4 | Conforme |
| Parapetto Perimetrale | `muretto` (`stone_brick_wall`) a `y + 4` | `minecraft:stone_brick_wall` a `y + 4` | Conforme |
| 8 Torrette Esterne | `mattoni_s` (`chiseled_stone_bricks`) `y .. y + 5` con lanterna a `y + 6` | `minecraft:chiseled_stone_bricks` H=6 + lanterna | Conforme |
| 4 Colonne Interne | `mattoni` (`stone_bricks`) `y .. y + 4` a `(x ± 6, z ± 6)` | 4 colonne `minecraft:stone_bricks` H=5 | Conforme |
| Pedana Centrale | 5 x 5 in `mattoni_c` (`cracked_stone_bricks`) a quota `y` | 5 x 5 in `cracked_stone_bricks` a quota `y` | Conforme |
| Ingresso | Varco 3 blocchi ad aria `x - 1 .. x + 1` sul lato Sud (`z + 12`) | Varco luce 3 a Sud | Conforme |
| Forzieri del Tesoro | 2 forzieri a `(x, y, z-10)` e `(x-2, y, z-10)`, `boss_arena`, `south` | 2 forzieri `boss_arena` rivolti a sud | Conforme |
| Boss Guardiano | `devastatore` (`ravager`) a `(x, y, z)` con nome da `NOMI_DEVASTATORE` | `minecraft:ravager` boss capo | Conforme |

---

## 3. Note Costruttive
- L'arena sfrutta lo spazio libero scavato attorno da `_spazio(d, s, 13, 10, 10)` per garantire che non vi siano pendenze del terreno che ostruiscano la visuale o lo scontro.
- L'illuminazione perimetrale su 8 torrette alte 6 blocchi impedisce lo spawn di altri mob ostili non voluti durante il duello col boss.
