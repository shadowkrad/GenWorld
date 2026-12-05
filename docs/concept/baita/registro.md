# Registro di allineamento: baita montana

## 2026-11-14 | Doppia Lettura preventiva (Gemini)
Rilettura dell'immagine `concept.jpg` contro `scheda.md`:
1. **Tetto molto spiovente (falda alpina)**: le falde del tetto scendono molto in basso sui fianchi (fino a 1 blocco da terra), creando l'effetto tipico dello chalet alpino. Il colmo e' alto e coperto di neve (`snow`).
2. **Legnaia a vista**: sul fianco destro o nel portico d'ingresso c'e' una catasta di tronchi d'abete sdraiati (`log material=spruce stripped=true axis=x`) con copertura a lastre.
3. **Pareti a tronchi orizzontali**: muratura in tronchi scortecciati orizzontali (`log material=spruce stripped=true axis=x/z`) con cantonali d'angolo verticali con corteccia (`log material=spruce axis=y`).
4. **Camino massiccio**: canna fumaria in ciottoli `cobblestone` che svetta oltre il colmo del tetto con fumo `campfire`.
5. **Viste ortografiche**: generate in `frontale.jpg` e `laterale.jpg` con griglia da 1 blocco e quote Y.

## 2026-11-14 sera (Claude): implementazione

Palette `concept_baita` (nessuna sostituzione per bioma), costruzione sul `casa()` comune:
- pareti a **tronchi orizzontali scortecciati** (`log spruce stripped=true`, asse lungo il muro), cantonali **in piedi**
  (`log spruce axis=y`), zoccolo di **due corsi** di `cobblestone`;
- una finestra 1x2 per modulo di 3 con persiane `trapdoor spruce` aperte;
- tetto `stairs spruce` con colmo `slab spruce`; **neve a strisce** (`snow layers=2`) su un giro di tegole si' e uno no
  sugli spioventi;
- camino di `cobblestone` che esce dal tetto con fuoco da campo e botole d'abete;
- **portico con legnaia** accanto alla porta (`_allestisci_baita`): tettoia di lastre d'abete su due pali, ringhiera di
  staccionata, 6 tronchi scortecciati sdraiati su due strati, lanterna appesa.
Test in `tests/test_concept.py` (palette per ogni stile e porta, tronchi, zoccolo, neve, camino, portico).

### Cosa NON coincide ancora
1. (fatto) Falda alpina: vedi sotto.
2. **Neve**: sul terreno attorno e sul tetto a lastre piene; qui solo strisce di `snow layers=2` su un giro si' e uno no.
   Nota: uno strato di neve sopra una scala non e' appoggiato come in gioco normale: puo' sparire al primo
   aggiornamento di blocco vicino. Da provare in gioco.
3. **Legnaia**: nel concept sta sotto una tettoia con lastre di neve, sul lato destro; qui accanto alla porta.
4. **Camino**: nel concept e' una canna di ciottoli larga 1 con cappello di neve, molto alta oltre il colmo; qui e' piu' basso.
5. **Panchina, pala, pozze ghiacciate, alberi innevati** attorno: non fanno parte della casa; non ancora.

## 2026-11-18 (Claude): falda alpina (numeri di Gemini)

Gemini: mantenere i 45 gradi e allungare la gronda cosi' che la falda finisca a `base + 1` / `base + 2`. Fatto con
`Edificio.gronda_tetto` (3 per la baita): le scale d'abete scendono fino a un blocco da terra con una sporgenza di 3
oltre i muri. Il timpano (il muro triangolare delle testate) ora sta solo sopra i muri e dentro di essi, altrimenti la
gronda lunga lo faceva sporgere fuori dalla casa. Test: `test_le_falde_scendono_fin_quasi_a_terra`.
Nel visualizzatore il tetto scende fin quasi al suolo: la casa si vede soprattutto dalla testata, come nel concept.
Resta: la neve di `snow layers=2` su un giro si' e uno no e' una resa semplice di quella del concept.

## 2026-11-18 (Claude): la porta era nascosta dal tetto (segnalato da Alessio)

Alessio: "la porta viene quasi nascosta dal tetto" e "e' lontana da una vera capanna". Causa: con la gronda di 3 il
colmo correva lungo la facciata (la pianta 9 x 9 o piu' larga che profonda), quindi la porta stava sotto la falda lunga,
che scendeva fino a un blocco da terra e la copriva. Mia scelta sbagliata: avevo seguito alla lettera il consiglio
"allunga la gronda" senza controllare cosa succedeva alla porta.
Correzione: **il colmo corre perpendicolare alla facciata** (`lungo_x` dipende dalla porta) e la campata del tetto e'
la larghezza del fronte. Cosi' la porta sta sotto la *testata* (il triangolo del tetto), riparata dallo sbalzo ma
libera; le due falde basse scendono sui fianchi come in uno chalet. Test: `test_la_porta_non_e_coperta_dal_tetto`
(tre blocchi davanti alla porta, fino all'architrave, nessun tetto; per 4 porte e 3 piante). Con il codice vecchio fallisce.



## Modifica dal gioco, 2026-12-05
Il proprietario ha rifatto la baita nella mini mappa "Baita Montana (spiovente)" e l'ho riportata nel codice: ora la baita ha un disegno a mano, `genworld/baite.py` (`posa_baita`), con test in `tests/test_baite.py`. Rileggendo il suo mondo: 2293 blocchi uguali, 0 tolti; i 30 "cambiati" sono l'erba del bordo che il gioco segna innevata o no da se', i 167 "aggiunti" sono neve fuori dal diorama.

- **12 x 11, porta sul lato dei gradini:** zoccolo di ciottoli, pareti di tronchi e assi, finestre, tetto spiovente di scale, camino con due fuochi in cima.
- **Interni:** fumatoio, banco da lavoro, barili, tre forzieri, scaffali, vaso decorato, tappeti, lanterne; al piano del sottotetto due letti arancioni.
- **La neve** attorno e sul tetto non fa parte del disegno: nel mondo la mette il clima; nel diorama del catalogo e' quella del suo mondo.
- **Non riportati:** le due cornici vuote a terra e i quattro pupazzi di neve (`snow_golem`).

**Come si adatta:** il disegno non si stira; la facciata guarda la strada (`ed.porta`). Nei villaggi il lotto della baita si progetta di 12 x 12 come gia' per il ranch e la locanda; nelle citta' di montagna va dove il lotto e' almeno 12 x 11, altrove resta la baita parametrica di prima.

**Aperta:** prova in gioco; la scheda va rivista da Gemini con il nuovo disegno.
