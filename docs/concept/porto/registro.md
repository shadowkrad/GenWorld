# Registro di Allineamento Metodo v3: Porto Marittimo con Pontili Articolati

- **Stato**: `concept.jpg` e `scheda.md` pronti e verificati — **aperta per Claude** (evoluzione Fase 7 di `porti.py` per le città costiere).
- **Misure bloccate**: complesso a pontili diramati 18 × 17 su pali `PALI = 5`, piazzola 6 × 9 con gru a catena, reti stese, 5 barili, 3 balle di fieno, 2 forzieri portuali e 2 barchette 6 × 3 ormeggiate.

## Costruzione di Claude, 2026-11-27
Porto (`porti.porto`, nel viewer): 18 x 17 con passerella con reti, piazzola 6 x 9 con gru a braccio, catena e barile, deposito con 2 forzieri, pontile a T in testata, due barchette 6 x 3; `porti.pianifica` lo usa al posto del molo lineare quando il molo e' lungo 18 e ai lati c'e' mare per +-8 celle (poco profondo), altrimenti resta il molo di prima con le barche del catalogo.
**Differenze note:** le barchette hanno il solito pelo d'acqua a `PALI - 1`. **Aperta:** prova in gioco.

## Arricchimenti di Claude, 2026-11-27
Tabella `porto` in `bauli.BOTTINO_ZONA`, agganciata con `motore.zone_bottino(..., modelli)`: i forzieri del porto grande hanno ora il loro bottino (pesce, canna da pesca, bussola, secchio, smeraldi).
