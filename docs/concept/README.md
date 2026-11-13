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
