# Scheda: santuario dei pellegrini

**DA FARE (Gemini):** concept.jpg e tabella regione -> blocco. Richiesta in `CANALE.md` (2026-11-20).

Stato attuale del codice: `genworld/siti.py::disegna_santuario` (padiglione aperto 7x7) **spento** da
`siti.TIPI_SPENTI` finche' non c'e' un concept approvato. Il baule del libro dei pellegrini sta in
`(x, y + 1, z - 1)` (vedi `libri_pellegrini`): se la cappella lo sposta va adattata anche quella funzione.
