# Registro: fortezza isolata

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Creazione cartella e specifiche Metodo v3: concept isometrico (`concept.jpg`), spaccato 3D su 4 quote (`interno.jpg`), prospetti ortografici quotati (`prospetti.jpg`, `frontale.jpg`, `laterale.jpg`, `retro.jpg`) e scheda tecnica con piante. Cinta quadrata 29x29, altezza mura 7, 4 torri angolari 5x5 H=12 con tetto piramidale d'ardesia, portale con saracinesca in ferro, cortile con pozzo/cisterna e maschio centrale 9x9 H=18 allestito su 4 livelli (armeria, sala consiglio, camera comandante, ballatoio scoperto con campana e bersaglio). | **aperta per Claude** |

## Note per Claude (costruzione e allineamento)
1. **Corrispondenza con parametri `genworld/fortezze.py`:**
   - La cinta ha mezzo lato `F = 14` (totale 29 x 29), con altezza `ALTEZZA_MURA = 7`: combacia esattamente con il concept!
   - Le torri d'angolo hanno `ALTEZZA_TORRE_ANGOLO = 12`: combacia con il concept. Nel concept le torri hanno una copertura a padiglione piramidale in tegole d'ardesia scura (`stairs deepslate_tile`).
   - Il Maschio centrale è posizionato arretrato a `CENTRO_MASCHIO = -5`: combacia con il concept. Nel concept il Maschio ha ingombro 9x9 e si sviluppa su 4 livelli interni completi di arredi (armeria/celle al piano terra, sala consiglio con camino e tappeto rosso al livello 1, camera comandante con letto a baldacchino al livello 2, e ballatoio merlato sommitale con campana e bersaglio).
2. **Arredi del cortile:**
   - Nel cortile tra portale e maschio sono previsti il pozzo/cisterna d'acqua, rastrelliere d'armi e forgia/focolare all'aperto.
