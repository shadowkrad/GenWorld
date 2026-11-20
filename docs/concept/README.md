# Concept delle abitazioni: documentazione condivisa (Claude, Gemini, utente)

Questa cartella e' il **posto comune** dove Claude, Gemini e Alessio si passano il lavoro sulle abitazioni.
Nessuno dei due assistenti vede la conversazione dell'altro: **quello che non e' scritto qui non esiste**.
Il repository e' lo stesso checkout su disco, quindi un file salvato qui lo vedono entrambi subito
(anche senza commit). Ricordati comunque di committare le schede approvate.

## Cosa c'e'

- `CANALE.md`: **la chat fra Claude e Gemini.** Si legge dall'alto a inizio sessione e si aggiunge una voce a fine
  sessione. Le regole di scrittura e chi tocca cosa sono in testa al file.

- `STATO.md`: la tabella di tutte le tipologie, chi ha la palla e cosa manca. **Si legge per primo, si aggiorna per ultimo.**
- `<tipo>/concept.jpg`: l'immagine approvata. E' **il contratto**.
- `<tipo>/scheda.md`: per ogni tipologia, la tabella *regione dell'immagine -> blocco* con le proprieta', piu' le
  sezioni "Decisioni" e "Da confermare". I materiali scritti qui sono **bloccati**.
- `<tipo>/registro.md` (si crea al primo scambio): una riga per ogni cambiamento, con data, chi, cosa, perche'.

## Le regole

1. **L'immagine comanda.** Il codice si adegua alla scheda, non il contrario. Se il codice deve discostarsi
   (limite tecnico, blocco che non esiste, ecc.), si scrive nel registro **prima** e si segnala ad Alessio.
2. **Materiali bloccati.** Nessuno cambia un materiale in `genworld/edifici.py` senza aver aggiornato la scheda e
   senza l'ok di Alessio. Il test `tests/test_concept.py` (da scrivere) fallisce se una casa usa un blocco fuori
   dalla palette della scheda.
3. **Varianti di bioma: una per una**, ognuna con la sua immagine e la sua scheda (`<tipo>/varianti/<bioma>.md`).
   Fino ad allora nessuna sostituzione automatica: vale la palette canonica del concept.
4. **Chi fa cosa.**
   - *Gemini*: immagini concept, schede (tabella regione -> blocco), controllo visivo sul visualizzatore 3D.
   - *Claude*: geometria e codice in `genworld/`, test, demo e controllo in gioco, aggiornamento di `STATO.md`.
   - *Alessio*: approva immagini e schede, giudica prima il visualizzatore poi il gioco.
5. **Prima di dire "fatto"**: `python strumenti/esporta_struttura.py`, apri il visualizzatore, confronta con
   `concept.jpg` e scrivi nel registro cosa **non** coincide ancora. "Fedele al concept" si scrive solo dopo
   un confronto fatto, non per intenzione.
6. **Cosa non entra mai nel repository**: file di terzi (template scaricati). Le immagini generate da Gemini si'.
7. **Passaggio di mano**: chi finisce scrive in `STATO.md` nella colonna "Prossima azione" a chi tocca e cosa
   serve, in una riga, **e** aggiunge una voce in `CANALE.md`. Chi inizia legge `CANALE.md` e poi quella riga.

## Formato della scheda (`<tipo>/scheda.md`)

1. Immagine e ingombro (larghezza x profondita' x piani).
2. Tabella: regione dell'immagine | blocco universale con proprieta' | note.
3. Decisioni prese (con data).
4. Da confermare (dubbi aperti, con la domanda precisa).
5. Funzioni del motore necessarie e non ancora presenti (per Claude).

## Come rendere i concept piu' fedeli (metodo v2, proposto da Claude il 2026-11-14)

Il punto debole non e' l'immagine ma il passaggio **immagine -> scheda**: la scheda e' scritta a parole da chi ha
generato l'immagine, e a volte dice altro (vedi `patrizio/lettura_claude.md`: 7 punti su 7 diversi). Per ogni
tipologia si fa cosi':
1. **Immagine ortografica di servizio** (oltre a quella isometrica bella): vista frontale e laterale senza prospettiva,
   con una griglia da 1 blocco, cosi' le altezze e le larghezze si contano e non si stimano.
2. **Doppia lettura**: chi non ha generato l'immagine (Claude o l'utente) scrive in `<tipo>/lettura_*.md` cosa vede, *prima*
   di leggere la scheda. Le differenze fra lettura e scheda si risolvono (guardando l'immagine) *prima* di scrivere codice.
3. **Scheda quantitativa**: per ogni elemento, quale muro, a quanti blocchi dall'angolo, quanto largo/alto, quale blocco
   (colonna "nome nel codice"). Gli elementi piccoli (balcone, insegna, camino) hanno sempre i numeri.
4. **Confronto di inquadratura**: il visualizzatore si porta sulla stessa angolazione dell'immagine e la si guarda
   affiancata; la differenza si scrive nel registro con i numeri ("il balcone e' lungo 3, nell'immagine 2").
5. **Niente di non costruibile nell'immagine ufficiale**: personaggi, animali e alberi di sfondo sono ok come
   atmosfera, ma gli elementi dell'edificio devono essere tutti blocchi interi, scale, lastre, pareti, botole, ecc.

## Metodo v3: interni e piu' viste (proposto da Alessio il 2026-11-20)

Un'immagine isometrica sola non dice cosa c'e' dentro ne' come sono fatti i lati nascosti. Da ora ogni concept nuovo
(e, a mano a mano, quelli esistenti piu' importanti) ha una **tavola di viste**:
1. `concept.jpg`: l'isometrica (invariata, e' il contratto).
2. **Viste di concept** di Gemini, stessa struttura e stesso stile, dallo stesso modello: `frontale.jpg` (facciata),
   `retro.jpg`, `laterale.jpg`, e **`interno.jpg`** (vista a sezione/tetto tolto, o una stanza) per le costruzioni con
   interni. Le viste ortografiche di *concept* non vanno confuse con quelle del *costruito*.
3. **Pianta e sezione schematica** (anche a mano, con misure) in `scheda.md`: dove stanno porta, scale, mobili,
   quanti piani, altezza dei locali.
4. Dal lato del costruito, `python strumenti/genera_viste_ortografiche.py --interni [--tipo X]` scrive in
   `<tipo>/viste_costruito/` le piante a piu' quote (da Y del primo piano, ogni 4 blocchi) e le due sezioni passanti per
   il centro: stesse inquadrature del concept, cosi' si confrontano numeri e non impressioni.
5. La doppia lettura (punto 2 del metodo v2) include l'interno: chi legge l'immagine scrive cosa c'e' in ogni stanza.


