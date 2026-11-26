# Registro di Allineamento Metodo v3: Veliero d'Alto Mare Procedurale

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `interno.jpg` pronti — **aperta per Claude** (scrittura generatore procedurale al posto dei `.schem` in `monumenti.py`/`porti.py`, viewer e test)
- **Riferimento Codice**: `genworld/monumenti.py:530-565` (`pianifica_navi`), `genworld/porti.py:267-305`
- **Ultima Revisione**: 2026-11-26 (aggiunto spaccato longitudinale `interno.jpg`: ponte con boccaporto 2x2 in `spruce_trapdoor` e `ladder`, stiva H=3 con `barrel`, `hay_block`, `chest` e `lantern` appese, e cabina del capitano a poppa con `cartography_table`, `lectern`, `red_bed` e `chest`)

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

## Costruzione di Claude, 2026-11-26
Il veliero e' procedurale (`genworld/velieri.py`, test `tests/test_velieri.py`, 6 passati) e nel viewer ("Veliero d'alto mare"). `motore._modelli_monumenti` lo usa al posto delle navi di terzi (se `templates_nave` e' vuoto): 25 x 19 x 7, scafo di quercia scura con 3 blocchi di pescaggio e la stiva d'aria (scavata nel mare), ponte d'abete, bompresso, boccaporto 2 x 2 con la scala, stiva con barili, fieno e cassa, cassero di poppa con la cabina del capitano (porta, `red_bed`, tavolo cartografico, leggio, `chest`, lanterna), due alberi con pennoni, vele di lana (le inferiori grigio chiaro) e sartie di `chain`, fanale di poppa. Controllo a occhio nel viewer: assomiglia al concept.
**Differenze note:** il timone e' un barile (non c'e' il blocco ruota); manca l'ancora di tribordo; le vele sono piu' squadrate che a campana; il bottino delle casse (tabella `shipwreck_treasure`) non e' agganciato. Le barche ormeggiate nei porti (`porti._barche_al_largo`) ora usano lo stesso veliero (25 x 7: sta nel limite 26 x 12). **Aperta:** prova in gioco.
