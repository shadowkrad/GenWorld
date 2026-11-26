# Registro di Allineamento Metodo v3: Locomotiva a Vapore con Tender

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg` e `scheda.md` pronti — **aperta per Claude** (sgancio definitivo del modello esterno `Steamtrain` in `siti.py`/`ferrovie.py`, viewer e test)
- **Riferimento Codice**: `genworld/siti.py:975-1006` (in `_disegna_stazione_a_blocchi`)
- **Ultima Revisione**: 2026-11-25 (generato e verificato `concept.jpg`)

---

## 2. Verifica Dimensioni e Parametri

| Elemento | Valore Codice | Valore Scheda | Esito |
|---|---|---|---|
| Ingombro Lunghezza | 18 blocchi motrice ($u \in [-10, 7]$) + carrelli ($u=10, 12$) | 23 blocchi complessivi | Conforme |
| Caldaia | Carbone $u \in [-9, -1], v \in [4, 6], h \in [1, 3]$ + fasce ferro | Caldaia massiccia in carbone e ferro | Conforme |
| Ciminiera con Fumo | Carbone fino a $h=7$ + fuoco a $h=8$ a $u=-8, v=5$ | Ciminiera alta 4 blocchi con fumo | Conforme |
| Ruote | 10 blocchi di ferro a $h=0$ su $v=3$ e $v=7$ | 10 ruote in ferro | Conforme |
| Vomere Frontale | Scale d'abete a $u=-10, v \in [4, 6], h=0$ | Cacciapietre anteriore | Conforme |
| Cabina | Legno d'abete $u \in [0, 3], v \in [4, 6]$ con vetri e lanterna | Cabina guidatore arredata | Conforme |
| Tender | Cassone $u \in [4, 7]$ con carbone a $h=3$ | Tender porta-carbone | Conforme |
| Carrelli | 2 carrelli (`minecart`) a $u=10$ e $u=12$ | 2 carrelli ferroviari | Conforme |

---

## 3. Note Costruttive
- La locomotiva procedurale manda in pensione definitiva la cartella di terzi `templates/Steamtrain/`, offrendo un modello 100% integrato nel motore voxel di GenWorld senza caricamenti di file esterni.

## Costruzione di Claude, 2026-11-26
La stazione e la locomotiva **sono ora sempre le nostre**, a blocchi (`_disegna_stazione_a_blocchi` in `siti.py`): `modello_stazione()` restituisce `None` a meno di impostare `GENWORLD_TEMPLATE_STAZIONE=1` (il modello di terzi non si usa piu' di norma; il test del modello resta saltato). Dal concept: tender a cassone d'assi d'abete con il carbone a mucchio sopra, pianale a lastre ai due lati della caldaia. Gia' presenti: caldaia di carbone con fasce e cupola di ferro, ciminiera col fuoco, fanale, ruote, cacciapietre di scale d'abete, cabina con vetri e lanterna, due carrelli. Test: `test_ferrovie`, `test_siti`, `test_concept` (119 passati, 1 saltato). Non verificata nel viewer 3D: **aperta**.
