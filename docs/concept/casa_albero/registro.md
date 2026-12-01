# Registro casa sull'albero (Claude, 2026-11-21)

`siti.disegna_casa_albero` allineata al concept di Gemini: tronco 3x3 con ciocchi a terra, piattaforma d'abete 7x7 a y+6 con
puntoni a mensola (gradini di quercia rovesciati e tronchi), capanna 5x5 d'assi con cantonali di tronco, pilastro di tronco
al centro, porta d'abete a sud con lanterna, tre finestre di vetro sottile, letto rosso, banco da lavoro e baule dentro,
tetto a padiglione d'abete nella chioma, ringhiera con varco, scala a pioli, tre balle di fieno, baule e barili a terra.
Voce "Casa sull'Albero" nel viewer (con Spaccato si vede l'interno). **Non si pianifica ancora** (`maschera: None`).

## Non coincide ancora
- vasi di papaveri sui davanzali e catena della lanterna; radici piu' svasate; staffe sagomate piu' grandi;
- chioma ellissoidale liscia (nel concept irregolare); funghi e felci a terra;
- mancano la maschera di pianificazione (bosco) e l'inserimento nel mondo.

## Modifica dal gioco, 2026-12-01
Il proprietario ha rifatto la casa nella mini mappa "Casa sull'Albero" e l'ho riportata nel codice: ora ha un disegno a mano, `genworld/case_albero.py`, con test in `tests/test_case_albero.py`. Il codice riproduce il suo mondo blocco per blocco (1942 uguali, 0 aggiunti, 0 tolti, 0 cambiati):

- **Albero:** quercia dal tronco 3 x 3 (da y a y + 5), con un anello di tronchi d'abete a livello del prato alla base, poi un tronco singolo che sale nella chioma.
- **Chioma:** 514 blocchi di foglie di quercia fisse (non cadono), da y + 12 a y + 18, che coprono la capanna e il tetto.
- **Piattaforma e capanna:** piattaforma di lastre d'abete con la ringhiera, capanna di assi di quercia con i cantonali di tronco, porta di quercia scura a sud, tetto a padiglione di scale d'abete; dentro letto, banco da lavoro, vaso di fiori, lanterna e il baule con il bottino.
- **A terra:** scala a pioli lungo il tronco, balle di fieno, due barili e un baule.

**Differenze note con la scheda e col disegno di prima:** la chioma e' molto piu' fitta, il pilastro dentro la stanza e' sostituito dal baule, la ringhiera e le provviste sono come le ha messe lui. **Aperta:** prova in gioco.
