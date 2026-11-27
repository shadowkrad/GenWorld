# Registro di Allineamento Metodo v3: Relitto Marino Affondato

- **Stato**: `concept.jpg`, `interno.jpg` e `scheda.md` pronti e verificati — **aperta per Claude** (nuova struttura Fase 7).
- **Misure bloccate**: 23 × 9 × 11 blocchi sul fondale marino, scafo spezzato in 2 tronconi su scoglio muschioso, 3 forzieri (`relitto_tesoro`, `relitto_provviste`, `relitto_mappe`), 5 barili, teschio e presidio `drowned`.

## Costruzione di Claude, 2026-11-27
Relitto (`relitti.py`, tipo `relitto`, fondale 15-45 sotto il mare, lontano dalla costa), test in `tests/test_siti.py`, nel viewer. 23 x 9, due tronconi su uno scoglio di ciottoli muschiosi, tre forzieri (`relitto_tesoro`, `relitto_provviste`, `relitto_mappe`), moncone d'albero con vela e catene, cabina con leggio e teschio, barili, oro grezzo, alghe e coralli, 3 annegati (nuova specie `annegato` in `torri.SPECIE`, libera di muoversi in `sicurezza.SPECIE_LIBERE`).
**Differenze note:** lo scafo non e' inclinato; i blocchi non sono `waterlogged` (i forzieri hanno una bolla d'aria intorno solo se la cella non e' acqua: qui e' mare, quindi la scrittura lascia l'acqua). **Aperta:** prova in gioco.
