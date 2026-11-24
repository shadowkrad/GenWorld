# Registro: capanna della strega

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata a `genworld/siti.py:disegna_strega`: palafitta 7x7 sollevata a quota `p = y + 3` su 4 pali in tronco di quercia scura, pareti in assi d'abete con montanti scuri, tetto a gradoni in quercia scura H=3, scaletta esterna a 4 gradini a Est, interni arredati con calderone, alambicco, banco lavoro, 2 librerie a parete, tappeto nero 3x3, lanterna a soffitto e 2 forzieri a parete (`mago_tesoro` e `mago_stanza`). Presidiata dalla Strega boss e strega aiutante. | **aperta per Claude** |
| 2026-11-24 | Gemini | Generato e posizionato render 3D isometrico `concept.jpg`: palafitta 7x7 nella palude al crepuscolo su 4 pali di quercia scura, tetto a gradoni con rampicanti, scaletta a Est e interni visibili con calderone, alambicco, tappeto nero e forziere. | **concept.jpg presente** |

## Note per Claude (costruzione e verifiche)
1. **Piena rispondenza con `genworld/siti.py`:**
   - Dimensioni esatte: piattaforma 7x7 (`x-3..x+3`, `z-3..z+3`);
   - Quota piano `p = y + 3`, altezza pareti fino a `p + 4`;
   - Arredi interni allineati: calderone a (-2, -2), alambicco a (-2, -1), banco a (-2, 1), librerie a (-2, 2), forzieri a (+2, +2) e (+2, -2).
