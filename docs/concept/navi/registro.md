# Registro di Allineamento Metodo v3: Veliero d'Alto Mare Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (scrittura generatore procedurale al posto dei `.schem` in `monumenti.py`/`porti.py`, viewer e test)
- **Riferimento Codice**: `genworld/monumenti.py:530-565` (`pianifica_navi`), `genworld/porti.py:267-305`
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`: scafo 25x7 in quercia scura, ponte d'abete, 2 alberi con vele quadre bianche, bompresso e cassero di poppa coerenti con la scheda)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Scafo | 25 x 7 blocchi | 25 x 7 blocchi | Conforme |
| Pescaggio | 3 blocchi sotto il pelo dell'acqua | Quota -3 .. 0 rispetto al mare | Conforme |
| Altezza Totale | 18 blocchi (compresi alberi maestri) | 18 blocchi | Conforme |
| Materiale Scafo | Quercia scura (`dark_oak`) | `dark_oak_planks` / `stripped_dark_oak_log` | Conforme |
| Ponte | Assi d'abete (`spruce_planks`) | `spruce_planks` | Conforme |
| Vele | Lana bianca a vela quadra | `white_wool` su pennoni | Conforme |
| Alberatura | 2 alberi verticali con coffa di vedetta | Tronchi d'abete e staccionate | Conforme |
| Forziere | Cabina del capitano | Forziere carte nautiche | Conforme |

---

## 3. Note Costruttive
- La nave procedurale manda in pensione definitiva i vecchi schemi esterni `.schem`, garantendo che ogni veliero ormeggiato o in mare aperto sia generato con blocchi nativi, galleggiamento idraulico perfetto e senza scafi troncati o galleggianti a mezz'aria.
