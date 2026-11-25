# Registro di Allineamento Metodo v3: Grotta dei Cristalli

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` presente e verificato — **aperta per Claude** (export viewer e confronto)
- **Riferimento Codice**: `genworld/siti.py:767-794` (`disegna_grotta`)
- **Ultima Revisione**: 2026-11-25 (generato spaccato 3D `concept.jpg`: pozzo verticale con scala a pioli dalla superficie, guscio di calcite, base di tufo, pareti d'ametista, laghetto ipogeo e pedana 3x3 col baule coincidono)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Quota Ipogea | `y = s.extra["fondo"]` | `y = s.extra["fondo"]` | Conforme |
| Guscio Geode | Ellissoide `calcite` raggio 15 x 9 x 15 centrato in `y + 5` | Ellissoide `calcite` R=15x9x15 | Conforme |
| Cavità Interna | Ellissoide `aria` raggio 14 x 8 x 14 centrato in `y + 5` | Ellissoide `aria` R=14x8x14 | Conforme |
| Basamento Tufo | `x-10..x+10, z-10..z+10`, quote `y-4..y-3` in `tuff` | 21 x 21 blocchi da `y-4` a `y-3` | Conforme |
| Lago Ipogeo | Ellissoide `acqua` raggio 8 x 1.5 x 8 a quota `y` | Lago d'acqua R=8x1.5x8 | Conforme |
| Vene di Ametista | 70 formazioni sul guscio (30% `budding_amethyst`, 70% `amethyst_block`) | 70 nodi sferici con ametista madre | Conforme |
| Pedana Tesoro | 3 x 3 in `ametista` a quota `y + 1` al centro | 3 x 3 in `amethyst_block` a `y + 1` | Conforme |
| Forziere | `(x, y + 2, z)`, `grotta`, `facing=south` | `(x, y + 2, z)`, loot `grotta` | Conforme |
| Pozzo d'Accesso | Da `sup` a `y + 4` con scala a pioli continua `pioli:west` | Pozzo verticale con ladder west | Conforme |
| Guardiano | `ragno_grotta` a `(x - 3, y + 2, z + 3)` | `minecraft:cave_spider` | Conforme |

---

## 3. Note Costruttive
- La grotta è una struttura ipogea tridimensionale perfettamente collegata alla superficie tramite pozzo verticale continuo con scala a pioli, consentendo l'esplorazione speleologica senza restare intrappolati.
- Il lago d'acqua funge da specchio per la luce dell'ametista, con la pedana del forziere posta esattamente all'asciutto nel mezzo.
