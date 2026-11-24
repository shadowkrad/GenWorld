# Registro di Allineamento Metodo v3: Cimitero Rurale Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: Allineato al 100%
- **Riferimento Codice**: `genworld/avamposti.py:721-789` (`_carica_cimitero_procedurale`, `RAGGIO_CIMITERO = 5`)
- **Ultima Revisione**: Fase 6 (Strutture Procedurali di Terzi Sostituite)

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
