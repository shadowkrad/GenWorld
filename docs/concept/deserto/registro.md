# Registro di Allineamento Metodo v3: Dimora del Deserto (Riad / Casbah)

- **Stato**: nuovo `concept.jpg`, `interno.jpg` (spaccato 1:1) e `scheda.md` v3 **approvati da Alessio il 2026-12-06** — **consegnata a Claude per l'implementazione in codice**, in sostituzione del vecchio cubo `9 × 10` con baldacchino rosso-giallo.
- **Misure di riferimento**: impianto **14 × 12** a L attorno a cortiletto murato `6 × 6` con vasca d'acqua, ala principale Ovest `8 × 12` (`H = 5` + merli e pergola in abete), ala bassa Est `6 × 6` (`H = 4` in `mud_bricks` con scala esterna) e torretta del vento *Badgir* `6 × 6` sul retro-sinistra (`H = 11` al pinnacolo turchese). Nei lotti piccoli (`< 14 × 12`) può restare il ripiego parametrico compatto.

## Cronologia
- **2026-11-14 / 2026-11-18**: prima iterazione cubo `9 × 10` con tendone rosso-giallo implementata in `edifici.py` (`_terrazza_deserto`).
- **2026-12-06 (Gemini su richiesta di Alessio)**: rifatto integralmente il concept come **Riad / Casbah arabo-moresco `14 × 12`** (`concept.jpg` + `interno.jpg` 1:1 + `scheda.md` v3); rimosse le vecchie viste ortografiche `frontale.jpg` e `laterale.jpg` riferite al cubo precedente. Pronto per la costruzione (a mano in diorama da Alessio oppure via codice da Claude in `deserti.py` / `edifici.py` con aggiornamento di `DESERTO_MATERIALI` in `tests/test_concept.py`).

## Costruzione di Claude, 2026-12-06 (`genworld/deserti.py`)
Il Riad e' in codice, scritto regione per regione dalla scheda (non da un mondo rifatto a mano): tre ali, torretta, cortile, nel riferimento "facciata a SUD" e girato sulle quattro direzioni come baita e locanda (`edifici.costruisci` -> `posa_riad`). Nei lotti piu' piccoli di 14 x 12 resta la dimora compatta di prima (`_terrazza_deserto`, con i suoi test in `test_concept.py`). Nei villaggi il lotto si riprogetta 14 x 14 (`insediamenti._progetta_lotto(deserto=True)`). Test: `tests/test_deserti.py`. Catalogo/diorama: `esporta_struttura.py` (lotto 14 x 12 nella sabbia, porta a sud).

**Confronto a occhio nel viewer con `concept.jpg`, e dove il codice segue l'immagine invece della scheda:**
- **Torretta alta fino a +15** (pareti y 5..10, cornice 11, cupola d'abete a due gradoni 12..13, terracotta turchese 14, pinnacolo 15), non 11 come dice la scheda: nell'immagine il fusto e' alto piu' di una volta e mezza la sua larghezza. Le feritoie sono due per lato, alte tre; le teste di trave sporgono fra le feritoie (non a nord: uscirebbero dal lotto).
- **Portale nel muro EST** (varco a z = 9..10, vicino all'angolo sud-est), non nel sud: nell'immagine l'arco sta sul lato destro della cinta; il muro sud e' chiuso.
- **Tappeto turchese 2 x 4 davanti alla torretta**, non sotto la pergola; la pergola 4 x 4 (staccionata + botole) sta a sud-ovest della terrazza.
- Mosaico dell'atrio in terracotta smaltata (cyan/arancio), come dall'interno; la loggia della torretta ha tappeto turchese, due forzieri e lanterna.
- Nomi universali: la terracotta turchese si chiama `stained_terracotta color=cyan` (con `terracotta color=cyan` esce quella nuda); il vaso d'azalea e' `flower_pot plant=azalea_bush` (la fiorita non ha un nome universale). Tutti i 62 blocchi diversi si traducono in Java 1.21.4 (`TestTraduzione`).

**Differenze note:** rampa esterna a 4 gradini larga 2 (nella scheda 5); la cucina dell'ala Est ha un solo ingresso con porta e uno vuoto; manca il piano superiore dell'ala Est (e' un tetto con parapetto basso); mancano le vetrate di vetro e il "Voxel" delle finestre ad arco (sono botole aperte). Da guardare in gioco: l'altezza della torretta e le proporzioni del cortile.

**2026-12-13 (Alessio):** i due vasi di terracotta vuoti hanno un cespuglio secco.
