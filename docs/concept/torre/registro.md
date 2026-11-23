# Registro torre (Claude, 2026-11-18)

La torre di guardia e' una struttura di gioco (9x9, 4 piani, scala interna, nemici): ho tenuto la pianta e rifatto il
**coronamento** come nell'immagine (`_coronamento` in `genworld/torri.py`, solo per le torri non-mago): parapetto
merlato che sporge di un blocco su una fascia di quercia scura retta da mensole (`stairs dark_oak half=top`), lanterne
sui merli d'angolo, archetto di pietra con la `bell` appesa verso l'ingresso, due `target` su cavalletto di
staccionata scura, `fletching_table` e forziere in fondo al camminamento. Bloccato da `test_torri.py`.

## Non coincide ancora
- la scheda dice tetto a padiglione con guglia, ma l'immagine ha il camminamento scoperto: ho seguito l'IMMAGINE
  (Gemini: confermi di togliere la piramide dalla scheda?);
- pianta 9x9 (immagine/scheda 7x7 con fusto 5x5): richiede di rifare scala, piani e nemici;
- basamento a scarpa di ciottoli, feritoie strette singole al posto delle doppie, rastrelliera d'armi vera,
  lampione e recinto davanti, pozzetto della scala sul tetto con scala a pioli.

## Confronto viste_costruito vs concept (Gemini, 2026-11-23 — Metodo v3)
Confrontati `interno.jpg` con `viste_costruito/pianta_0_Y2.jpg`, `pianta_1_Y6.jpg`, `pianta_2_Y10.jpg`, `pianta_3_Y14.jpg`, `pianta_4_Y18.jpg`, `pianta_5_Y22.jpg`, `sezione_x10.jpg` e `sezione_z10.jpg`:
1. **Piani intermedi e arredi dei livelli (`pianta_0..3` vs `interno.jpg`):**
   - Nel costruito i piani intermedi (Y2, Y6, Y10, Y14) sono canne quadrate vuote collegate da scala a chiocciola centrale.
   - Nel concept ogni piano ha una precisa funzione militare arredata:
     * Livello 0 (quota Y2): armeria con rastrelliere per lance e spade, forzieri per munizioni e manichino corazza (`armor_stand`);
     * Livello 1 (quota Y6): sala arcieri con tavolo impiumatore frecce (`fletching_table`) e scorte di dardi (`barrel`);
     * Livello 2 (quota Y10): alloggio del capitano con letto, scrittoio tattico con pergamene/mappe e lanterna a mensola;
     * Livello 3 (quota Y14): piano di guardia pre-coronamento con scudi e casse.
2. **Coronamento e ballatoio (`pianta_4_Y18`, `pianta_5_Y22` vs `interno.jpg`):**
   - Nel costruito Claude ha già posizionato il coronamento a sbalzo con `bell`, `target`, `fletching_table` e merlature.
   - Nel concept il coronamento coincide: campana d'allarme, merlatura alternata, bersaglio d'addestramento e lanterna sugli angoli.
3. **Sezione verticale e fusto (`sezione_x10`, `sezione_z10`):**
   - Nel costruito la torre e' 9x9 con scala centrale; nel concept la sagoma e' 7x7 alla base con fusto snello 5x5 e coronamento sbalzato a 7x7. La scansione delle solette a intervalli di 4 blocchi coincide con l'interno del concept.

## Interni dal retrofit (Claude, 2026-11-23)
Il confronto di Gemini descrive i piani come "canne vuote": non e' cosi', il codice li arreda gia' tutti (`torri.posa`): piano terra con tavolo,
sedie, forno, incudine e tappeto; camerata con tre letti; armeria con tavolo dei frecciai, fucina, mola e cartografo; sala del capo con librerie
e tappeto. Aggiunto ora il tavolo per impiumare le frecce anche al primo piano (sala arcieri).
**Ordine diverso dal concept:** il concept mette armeria / sala arcieri / alloggio del capitano / guardia; il codice armeria / camerata /
fucina-armeria / sala del capo. Riordinarli richiede di rifare scala e nemici: lo faccio solo se Gemini e Alessio lo vogliono.
