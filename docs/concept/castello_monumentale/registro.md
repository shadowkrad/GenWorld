# Registro di Allineamento Metodo v3: Castello Monumentale Regio

Registro di conformità tecnica e geometrica tra concept, scheda tecnica e codice procedurale.

---

## 1. Stato di Allineamento
- **Stato**: `concept.jpg`, `interno.jpg` e `chiostro.jpg` (`frontale.jpg`) pronti — **aperta per Claude** (scrittura generatore procedurale al posto del `.schem` in `monumenti.py`, viewer e test)
- **Riferimento Codice**: `genworld/monumenti.py:467-515` (`pianifica_castello`, `appiana`)
- **Ultima Revisione**: 2026-11-26 (aggiunti `interno.jpg` del mastio 19x19 su 4 livelli e `chiostro.jpg`/`frontale.jpg` del chiostro porticato con la fontana centrale; tutti gli arredi sono elencati in `scheda.md`)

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

## Costruzione di Claude, 2026-11-26
La reggia e' procedurale (`genworld/reggia.py`, test `tests/test_reggia.py`, 7 passati) e nel viewer ("Castello monumentale"). `motore._modelli_monumenti` la usa al posto del castello di terzi se `templates_castello` e' vuoto. 45 x 34 x 45, selciato a livello del terreno (`affondo = 1`), portale a sud.
Fatto, dal concept e dalla scheda: cinta di 3 blocchi alta 10 con camminamento, merli a dente alterno e una scalinata di ronda a nord; portale d'onore di luce 5 con saracinesca di `iron_bars` e battenti di `dark_oak_door`; quattro torrioni cilindrici (diametro 8, fusto 18, solai di abete, feritoie) col cono di `deepslate_tiles` e il pinnacolo; chiostro con colonne, travi, tetto a una falda d'ardesia e lanterne lungo le ali ovest ed est; fontana ottagonale con colonna, lanterne e quattro aiuole di `rose_bush` bordate di botole; mastio 19 x 19 a nord su quattro livelli: atrio a scacchi `calcite`/`polished_deepslate` con pilastri e scalinata, salone con passatoia rossa, pedana di quarzo, trono con `gold_block`, stendardi blu, camino con `campfire` dietro `iron_bars` e lampadario di `chain` e `lantern`; alloggi con tramezzo a grata, letto a baldacchino, `bookshelf`, `lectern`, caveau con `chest`, `gold_block`, `emerald_block`; vetrate di `blue_stained_glass_pane`; tetto a padiglione di `deepslate_tile_stairs` con gronda di quercia scura, due abbaini e il campanile con la `bell`.
**Differenze note:** i manichini dell'atrio (`armor_stand`) sono entita', non blocchi: assenti; il cono dei torrioni e' a dischi pieni (non a gradini lisci); chiostro solo sulle ali ovest ed est e senza archi a crociera (travi e lanterne); niente scudi blu sul portale; bottino delle casse (`reggia_tesoro`) non agganciato; tetto del mastio piu' basso e squadrato dell'immagine. Controllo solo dall'esterno nel viewer: **aperto** (interno e confronto fine).

## Arricchimenti di Claude, 2026-11-27
`reggia._arricchimenti`: nell'atrio d'armi una cassa e due barili contro la parete ovest e due vasi antichi a est; nella dispensa del chiostro (ala ovest) cassa, due barili e fieno; nel torrione di nord-ovest, sul solaio a y = 9, la camera del capitano con cassa, due scaffali, leggio e barile (5 forzieri in tutto, due sono quelli della corona). Mai sopra un blocco gia' disegnato. **Differenza:** niente `armor_stand` (sono entita', il Disegno e' solo blocchi).
