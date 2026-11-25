# Registro di Allineamento Metodo v3: Capanno del Pescatore di Riva

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (confronto col viewer)
- **Riferimento Codice**: `genworld/siti.py:797-821` (`disegna_pesca`)
- **Ultima Revisione**: 2026-11-25 (generato `concept.jpg`: capanno 7x5 con cornicione sporgente in lastre di pietra, spaccato con baule, barili e lanterna appesa, e molo 6x3 su pali immersi con lanterna coincidono)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Capanno | 7 x 5 blocchi (`x - 3 .. x + 3, z - 2 .. z + 2`) | 7 x 5 blocchi | Conforme |
| Quota Pavimento Capanno | `y` in `assi` (`oak_planks`) | `y` in `oak_planks` | Conforme |
| Pareti | `assi_ab` (`spruce_planks`) `y + 1 .. y + 3` | `spruce_planks` H=3 | Conforme |
| Tetto e Grondaia | `assi` a `y + 4` contornati da 9 x 7 `lastra` (`stone_slab`) | `oak_planks` + `stone_slab` a `y + 4` | Conforme |
| Ingresso | Porta verso Est in `(x + 3, y + 1 .. y + 2, z)` | Varco Est verso il molo | Conforme |
| Molo | 6 x 3 blocchi da `x + 4` a `x + 9` a quota `y` | 6 x 3 in `oak_planks` | Conforme |
| Palafitte Molo | Colonne di tronchi da `y - 3` a `y - 1` a `x + 4` e `x + 8` | `oak_log` immersi | Conforme |
| Bitta e Lanterna | Recinti a `x + 9` con lanterna a `y + 2` | Staccionata e lanterna | Conforme |
| Interni Capanno | Forziere in `x - 2, y + 1, z` (facing east) + 2 barili + lanterna appesa | Forziere + barili + lanterna appesa | Conforme |
| Tabella Loot | `pesca` (loot pescatore) | `pesca` | Conforme |

---

## 3. Note Costruttive
- Il capanno è orientato naturalmente verso il corpo idrico con il molo sporgente a Est, offrendo un perfetto attracco per barche ed esploratori via fiume/lago/mare.
