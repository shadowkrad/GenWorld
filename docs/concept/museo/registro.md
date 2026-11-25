# Registro di Allineamento Metodo v3: Museo delle Meraviglie

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (confronto col viewer)
- **Riferimento Codice**: `genworld/siti.py:1068-1092` (`disegna_museo`)
- **Ultima Revisione**: 2026-11-25 (generato spaccato 3D `concept.jpg`: edificio 15x11 in arenaria con cornicione aggettante, parete nord a doppia libreria, 4 teche vetrate, leggio centrale, passatoia rossa, lanterne appese e forziere coincidono)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Edificio | 15 x 11 blocchi (`x - 7 .. x + 7, z - 5 .. z + 5`) | 15 x 11 blocchi | Conforme |
| Basamento | `arenaria_s` (`smooth_sandstone`) a quota `y` | 15 x 11 a quota `y` | Conforme |
| Murature | `arenaria` (`sandstone`) da `y + 1` a `y + 5` | `minecraft:sandstone` H=5 | Conforme |
| Solaio Tetto | `arenaria_s` a `y + 5` | 15 x 11 a `y + 5` | Conforme |
| Cornicione Monumentale | `arenaria_s` 17 x 13 a `y + 6` (`x - 8 .. x + 8, z - 6 .. z + 6`) | 17 x 13 a `y + 6` | Conforme |
| Portale Ingresso | Varco 3 blocchi ad aria `x - 1 .. x + 1, y + 1 .. y + 3, z + 5` | Portale luce 3 a Sud | Conforme |
| Archivio a Parete Nord | `libreria` da `x - 6` a `x + 6` su quote `y + 1` e `y + 2` | 26 blocchi librerie | Conforme |
| 4 Teche Espositive | Basamento in vetro e capitello libreria a `(x ± 3/5, z - 3)` | 4 teche vetro + libreria | Conforme |
| Leggio | In `(x, y + 1, z - 2)` orientato `south` | `minecraft:lectern` south | Conforme |
| Passatoia | `tappeto` da `x - 2` a `x + 2` a quota `y + 1` | Passatoia centrale | Conforme |
| Illuminazione | 3 lanterne appese a `y + 4` (centro e laterali) | 3 lanterne a soffitto | Conforme |
| Forziere Reperti | In `(x - 6, y + 1, z + 3)`, loot `museo`, `east` | `(x - 6, y + 1, z + 3)`, `east` | Conforme |

---

## 3. Note Costruttive
- Il museo sorge vicino alla città più importante (a 40-70 blocchi dal centro cittadino, secondo `_museo` in `siti.py:1270-1308`), fungendo da raccordo monumentale tra l'urbanistica e i reperti storici del mondo.
- La combinazione di arenaria levigata e arenaria tagliata conferisce all'edificio una nobiltà classica immediatamente riconoscibile.
