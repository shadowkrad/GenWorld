# Registro di Allineamento Metodo v3: Faro Costiero Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (aggancio definitivo al posto dei template, viewer e test)
- **Riferimento Codice**: `genworld/porti.py:63-112` (`faro`, `LATO_FARO = 7`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Pianta | 7 x 7 blocchi (`LATO_FARO = 7`, centro $c = 3$) | 7 x 7 blocchi | Conforme |
| Altezza Totale | 19 blocchi ($y \in [0, 18]$) | 19 blocchi | Conforme |
| Raggio Ordine Basso | Raggio 3.2 per $y \in [0, 5]$ | Raggio 3.2 | Conforme |
| Raggio Ordine Alto | Raggio 2.2 per $y \in [6, 13]$ | Raggio 2.2 | Conforme |
| Fasce Bicolori | Calcestruzzo bianco/rosso ogni 3 quote | `white_concrete` / `red_concrete` | Conforme |
| Ingresso | Varco $x = 3, z = 6, y \in [0, 1]$ a Sud | Varco Sud luce 1x2 | Conforme |
| Scala a Pioli | In $(3, y, 2)$ da $y = 1$ a $13$ rivolta a Sud | Scala continua a Nord | Conforme |
| Galleria di Vedetta | Lastre mattoni a $y = 14$ e staccionate quercia scura a $y = 15$ | Galleria panoramica | Conforme |
| Fanale Ottico | Vetro perimetro + 2 `sea_lantern` al centro a $y = 15, 16$ | Fanale a lanterne marine | Conforme |
| Tetto e Parafulmine | Lastre mattoni a $y = 17$ + `lightning_rod` a $y = 18$ | Cupola + parafulmine | Conforme |

---

## 3. Note Costruttive
- Il faro procedurale sostituisce completamente i vecchi modelli statici esterni (`.schem` / `.nbt`), eliminando ogni dipendenza da template di terzi per i porti di GenWorld.

## Confronto di Claude con concept.jpg, 2026-11-25
Il faro e' gia' procedurale (`porti.py`) e corrisponde: due ordini a fasce rosse e bianche, varco alla base, galleria con ringhiera scura, camera di vetro con lanterne marine, parafulmine. **Differenze lasciate:** nell'immagine il varco ha una porta di legno e il faro sta su uno scoglio con scalini e un barile; nel codice il varco e' vuoto e lo scoglio dipende dal terreno. Non le ho aggiunte: **aperta** (porta: dillo e la metto).

## Porta, 2026-11-26
Aggiunta la porta d'abete (due battenti) nel varco d'ingresso a sud, come nel concept; test in `test_porti.py`. Resta aperto solo lo scoglio con scalini e barile (dipende dal terreno).
