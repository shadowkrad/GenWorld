# Registro di Allineamento Metodo v3: Cimitero Rurale Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (passaggio a default al posto dei template `.nbt`, viewer e test)
- **Riferimento Codice**: `genworld/avamposti.py:721-789` (`_carica_cimitero_procedurale`, `RAGGIO_CIMITERO = 5`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`: nota che in `concept.jpg` la cripta sul fondo appare leggermente più ampia ~5x5 con tetto a gradoni rispetto al 3x3 piatto di `_carica_cimitero_procedurale`)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Pianta | 11 x 11 blocchi (`RAGGIO_CIMITERO = 5`) | 11 x 11 blocchi | Conforme |
| Mura di Cinta | Ciottoli (`cobblestone`) altezza 2 blocchi | Mura H=2 in `cobblestone` | Conforme |
| Cancello | In $dz = 5, dx = 0$ in `oak_fence_gate` | Cancello Sud in quercia | Conforme |
| Cripta | 3 x 3 al centro, pareti H=3 a scacchi, tetto a quota `base + 3` | Cripta 3x3 in `cracked`/`mossy` | Conforme |
| Interno Cripta | Ragnatela al centro a quota `base` | `cobweb` al centro | Conforme |
| Lapidi | Muretti di ciottoli disposti a passi pari ($dx \ne 0$) | Griglia ordinata di lapidi | Conforme |
| Rovi | Cespugli secchi (`dead_bush`) a coordinate $(|dx|, |dz|) = (3, 3)$ | 4 cespugli secchi d'angolo | Conforme |
| Vialetto | Asse centrale $dx = 0$ sgombro | Accesso diretto alla cripta | Conforme |

---

## 3. Note Costruttive
- Il cimitero procedurale sostituisce integralmente il template esterno `.nbt`, eliminando ogni file statico di terzi e assicurando perfetta integrazione col generatore di biomi.

## Confronto di Claude con concept.jpg, 2026-11-25
La cripta del cimitero procedurale (`_carica_cimitero_procedurale`) e' ora **5 x 5**, con pareti alte tre di mattoni crepati e muschiosi, varco a sud con architrave, interno vuoto con la ragnatela, tetto a gradoni (5 x 5, 3 x 3, cuspide), come nel concept; test in `test_avamposti.py`. Muro di cinta, cancello, vialetto libero, lapidi e rovi c'erano gia'. **Non fatto:** il sentiero di terra battuta a croce dell'immagine. **Attenzione:** oggi il cimitero procedurale resta solo il ripiego, se c'e' un template `.nbt` si usa quello (`templates/cimiteri`). Per sostituire davvero il template bisogna toglierlo dalla configurazione: decisione di Alessio.

## Senza template, 2026-11-26
Per decisione di Alessio il cimitero del generatore e' ora quello procedurale: `gui.py` non passa piu' `templates/cimiteri` (la cartella resta sul disco; `Opzioni.templates_cimitero` e' vuota di default). Il sentiero a croce dell'immagine resta da fare.
