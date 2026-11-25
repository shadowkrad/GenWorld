# Registro di Allineamento Metodo v3: Portale del Nether in Rovina

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (scrittura codice procedurale in `avamposti.py` al posto dei template `.nbt`, viewer e test)
- **Riferimento Codice**: `genworld/avamposti.py` (`RAGGIO_PORTALE = 4`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`: base 9x9, cornice 5x7 spezzata in alto, `gold_block` e `chest` coincidono 1:1 con la scheda)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Pianta | 9 x 9 blocchi (`RAGGIO_PORTALE = 4`) | 9 x 9 blocchi | Conforme |
| Altezza Portale | 7..8 blocchi di luce/cornice | H=8 blocchi | Conforme |
| Materiali Cornice | Ossidiana pura e ossidiana piangente | `obsidian` e `crying_obsidian` | Conforme |
| Piattaforma d'Attacco | Netherrck e magma su raggio 4 | `netherrack`, `magma_block` | Conforme |
| Blocco Aureo | 1 blocco d'oro sul basamento | `gold_block` votivo | Conforme |
| Forziere | Forziere antico con bottino dimensionale | Baule del portale in rovina | Conforme |

---

## 3. Note Costruttive
- Il portale in rovina procedurale sostituisce integralmente i vecchi file `.nbt` di terzi, introducendo un landmark raro e spettacolare perfettamente integrato nel terreno di superficie.
