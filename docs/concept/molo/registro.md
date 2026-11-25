# Registro di Allineamento Metodo v3: Molo Portuale Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (aggancio definitivo al posto dei template, viewer e test)
- **Riferimento Codice**: `genworld/porti.py:38-61` (`molo`, `PALI = 5`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Larghezza | 3 blocchi ($z \in [0, 2]$) | 3 blocchi ($z \in [0, 2]$) | Conforme |
| Lunghezza | Parametrica tra 8 e 18 blocchi (`LUNGHEZZA_MOLO = (8, 18)`) | Parametrica da 8 a 18 blocchi | Conforme |
| Altezza Pali Sommersi | 5 blocchi (`PALI = 5`, da $y = 0$ a $y = 4$) | 5 blocchi | Conforme |
| Quota Tavolato | $y = \text{PALI} = 5$ in `{legno}_planks` | Quota $y = 5$ | Conforme |
| Passo dei Pali | $x \pmod 4 == 0$ e testata $x = L - 1$ sui lati $z \in \{0, 2\}$ | Ogni 4 blocchi e a fine molo | Conforme |
| Ringhiera | `{legno}_fence` a $y = 6$ per $x \ge 2$ | Quota $y = 6$ per $x \ge 2$ | Conforme |
| Lanterne Marittime | `lantern` a $y = 7$ sui pali con $x \ge 2$ | Quota $y = 7$ sui montanti | Conforme |
| Accesso da Terra | Libero da ringhiera per $x < 2$ | Imbocco libero 2 blocchi | Conforme |

---

## 3. Note Costruttive
- Il molo sostituisce integralmente i vecchi modelli statici esterni, adattandosi perfettamente alla profondità del fondale e alla conformazione della costa.

## Confronto di Claude con concept.jpg, 2026-11-25
Fatto: nei pali montanti (x >= 2) il tronco sale di un blocco sopra il tavolato e regge la lanterna; fra un palo e l'altro resta la staccionata (test in `test_porti.py`). Il resto (3 x 13, pali ogni 4, imbocco libero, tavolato d'abete) corrisponde. Il molo e' gia' procedurale (`porti.py`): **chiuso**, salvo la prova in gioco.
