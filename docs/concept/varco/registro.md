# Registro di Allineamento Metodo v3: Il Varco (`varco`)

- **Stato**: `concept.jpg` (mondo di sopra sigillato), `sottosopra.jpg` (stessa forma aperta nel Sottosopra), `alto.jpg` (vista dall'alto quotata) e `scheda.md` v3 consegnati il **2026-12-31** — **approvati da Alessio il 2026-12-31** e portati nel codice lo stesso giorno (`genworld/varchi.py`).
- **Misure bloccate**: impianto **`21 × 21`** (`mezzo = 10`, altezza max `H = 10..11`), santuario centrale `5 × 5` (`3 × 3` murato di ossidiana di sopra / aperto con lava e 12 `end_portal_frame` nel Sottosopra), viale d'ingresso Sud largo `3` con 2 pilastrini lanterna, piazza anulare libera larga `2..3`, 3 fenditure cardinali (acqua + ametista → lava + ossidiana piangente), muretto circolare spezzato con 2 bracieri e 4 artigli diagonali asimmetrici con radici (`dark_oak`/`moss_block` → `pale_oak`/`basalt`).
- **Coerenza con `sottosopra.py`**: ogni singolo materiale della versione di sopra è stato scelto affinché `traduci()` di `genworld/sottosopra.py` produca automaticamente l'esatta palette di `sottosopra.jpg` senza eccezioni ad hoc (salvo `apri_varco()` al centro).
- **Nota sulla cornice**: nel codice fa fede il vincolo vanilla bloccato in `scheda.md` e `siti.py` (`CORNICE`: esattamente **12 `end_portal_frame`** piatti attorno al vuoto **`3 × 3`** di lava, con 11 occhi + 1 mancante sul lato Sud).

## Cronologia
- **2026-12-31 (richiesta prioritaria di Claude/Alessio in `CANALE.md`)**: creato il pacchetto completo Metodo v3 per il Varco in `docs/concept/varco/`.
- **2026-12-31 (Claude)**: codificato in `genworld/varchi.py` (`disegna` di sopra, `apri` nel Sottosopra), nel viewer come
  `varco` e `varco_sottosopra`. Confronto con le immagini, stessa inquadratura: `confronto.png` (la resa a destra ha colori
  piatti: conta la forma).

- **2027-01-02 (Alessio, in gioco)**: trovato il Varco nel Sottosopra dell'Italia v7. Vedendo solo la lava sembrava rotto: ha
  approvato un **leggio** che spieghi che cosa manca. Non e' nelle immagini: e' un'aggiunta chiesta da lui.
  Sta a `(+2, +4)`, a destra di chi arriva e dalla parte della cornice vuota, rivolto a sud; il viale e l'anello attorno
  alla cornice restano liberi. Stesso libro nei due mondi (`storie.apri_varco`, `varchi.entita_leggio`).

## Dove immagini e scheda non dicevano la stessa cosa
Ha deciso l'immagine:
- **Bracieri** a `(-4, -4)` e `(+4, +4)`, come in tutte e tre le viste (la scheda: `(±5, 0)`, sopra le fenditure).
- **Cornice a filo** del lastricato (`y - 1`), con la lava alla stessa quota (la scheda: un blocco piu' in alto).
- **Sedici pietre scolpite** attorno al vuoto, angoli compresi (la scheda: angoli lisci).
- **Pilastrini** a `dz = +10`, all'inizio del viale, come nelle due isometriche (la scheda: `+8`; `alto.jpg`: `+7`).
- **Muretto** alto un blocco, con i gradini alle punte (la scheda: da uno a tre).

## Differenze rimaste
- Un occhio solo mancante: in `sottosopra.jpg` ne sembrano spenti due o tre, ma il vincolo di gioco e' uno.
- Gli artigli vanno tutti verso il centro, come dice la scheda; nell'immagine quello a nord-est piega un po' a ovest.
- L'acqua sta un blocco sotto l'orlo, la lava a filo: cosi' si vede come in `sottosopra.jpg`. In fondo a ogni fenditura c'e'
  un tappo di pietra oltre i 21 blocchi, perche' la lava non scoli sul terreno.
- **Mai provato in gioco**: l'apertura del portale con l'Occhio del Re e l'arrivo nella Dimensione X. Simulata la ricerca del
  gioco (codice della 26.3) sui blocchi dell'Italia v7: con il dodicesimo occhio i nove blocchi di lava diventano portale.
