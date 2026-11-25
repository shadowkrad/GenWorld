# Registro di Allineamento Metodo v3: Radura dei Funghi Giganti

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (confronto col viewer)
- **Riferimento Codice**: `genworld/siti.py:823-840` (`disegna_radura`)
- **Ultima Revisione**: 2026-11-25 (generato `concept.jpg`: radura 17x17 su muschio, fungo sovrano rosso a cappa gradonata col forziere alla base e funghi satelliti rossi e bruni coincidono)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Radura | 17 x 17 blocchi (`x - 8 .. x + 8, z - 8 .. z + 8`) | 17 x 17 blocchi | Conforme |
| Suolo Radura | `muschio` (`moss_block`) a quota `y - 1` | `minecraft:moss_block` a `y - 1` | Conforme |
| Svuotamento Aereo | Da quota `y` a `y + 12` (altezza 13 blocchi) | `y .. y + 12` ad aria | Conforme |
| Fungo Sovrano | Centro `(0, 0)`, gambo H=9, cappa R=3 (7x7) + cupola (5x5) rossa | Fungo maestro rosso H=10 | Conforme |
| Funghi Satelliti | 5 funghi entro raggio 6, altezza 4..8, cappe alternate rosso/bruno | 5 funghi satellite R=2 (5x5) | Conforme |
| Materiali Gambi | `fungo_gambo` (`mushroom_stem`) | `minecraft:mushroom_stem` | Conforme |
| Forziere | In `(x + 1, y, z + 1)`, loot `radura`, rivolto a Sud | `(x + 1, y, z + 1)`, `facing=south` | Conforme |

---

## 3. Note Costruttive
- La radura crea una piacevole apertura d'atmosfera organica e fatata all'interno delle dense foreste temperate e boreali del mondo di gioco.
- Il manto in blocchi di muschio attutisce i passi e rende l'area visivamente inconfondibile rispetto all'erba circostante.
