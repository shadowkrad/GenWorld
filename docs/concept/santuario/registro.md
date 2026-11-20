# Registro santuario (Claude, 2026-11-20)

`siti.disegna_santuario`, mezzo 6 (13 x 13): cappella 7 x 7 chiusa, piede di ciottoli muschiosi (2 corsi), pareti di
mattoni con inserti muschiosi, portale sporgente con arco e porta di quercia scura, gradino, finestre di vetro giallo
(3 per fianco, 2 ai lati del portale, una nel timpano), tetto a capanna a 45 gradi d'ardesia con bordo di pietra chiara sui
timpani, campanile a vela con campana e croce di muretti, dentro tappeto rosso, altare col leggio e candele, baule dei
pellegrini in `(x, y + 1, z - 1)` (invariato per `libri_pellegrini`), lanterna; sagrato selciato con muretto e varco,
due panche d'abete, fontanella (calderone), due lampioni a braccio, candele alla soglia. Bloccato da `test_siti.py`.
**Orientamento:** la facciata guarda a SUD (+z), non a -z come nella scheda (lo avevo detto: adatto io la rotazione);
cosi' l'altare resta a nord e il baule nella posizione che il codice dei libri gia' usa.
Riacceso: `siti.TIPI_SPENTI` e' vuoto.

## Non coincide ancora
- la porta e' piatta (nell'immagine e' un arco con stipiti a scale): ora c'e' solo un architrave con gradino-sporgenza;
- fontana: un calderone al posto della vaschetta di mattoni con acqua;
- panche piu' lunghe (due blocchi) e muretto con pilastrini; tetto con bordo chiaro anche sulle gronde laterali;
- vetrate colorate piu' strette.
