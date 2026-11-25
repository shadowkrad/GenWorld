# Registro di Allineamento Metodo v3: Castello Monumentale Regio

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (scrittura generatore procedurale al posto del `.schem` in `monumenti.py`, viewer e test)
- **Riferimento Codice**: `genworld/monumenti.py:467-515` (`pianifica_castello`, `appiana`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`: cinta 45x45, 4 torri cilindriche con coni d'ardesia, porticato + fontana ottagonale nel cortile e mastio palatino 19x19 coerenti con la scheda; in `concept.jpg` il mastio è arretrato verso il lato nord lasciando ampia la corte davanti al portale sud)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Pianta | 45 x 45 blocchi | 45 x 45 blocchi | Conforme |
| Altezza Cinta | 10 blocchi con beccatelli e merlatura | H=10 blocchi | Conforme |
| Torrioni Angolari | 4 torri cilindriche diametro 8, H=18 con tetti a cono H=24 | 4 torri coniche in ardesia | Conforme |
| Mastio Centrale | 19 x 19 blocchi su 4 livelli nobili, H=26 | Mastio palatino 4 piani | Conforme |
| Cortile d'Onore | Porticato con fontana centrale e chiostro | Chiostro e fontana | Conforme |
| Salone del Trono | Piano nobile con trono, camino e passatoia rossa | Piano nobile arredato | Conforme |
| Tetti | Tegole d'ardesia (`deepslate_tiles`) | Coperture scure monumentali | Conforme |

---

## 3. Note Costruttive
- Il castello monumentale regio sostituisce l'ultimo residuo dei vecchi file monolitici `.schem`, garantendo la completa transizione di GenWorld a un generatore 100% procedurale e proprietario.
