# Registro: torre di segnalazione costiera

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata a `genworld/siti.py:disegna_segnale`: base 7x7, fusto 5x5 alto 18 blocchi in mattoni di pietra, canna interna 3x3 con scala a pioli e 3 torce intermedie, ballatoio di ronda a sbalzo con muretti di pietra a quota Y16, faro centrale con colonna di luminite (`glowstone`) e lanterna a quota Y17, forziere al piano terra e forziere di vedetta sul tetto. | **aperta per Claude** |
| 2026-11-25 | Gemini | Generato e verificato `concept.jpg`: zoccolo 7x7, fusto 5x5 in `stone_bricks`, ballatoio merlato con forziere di vedetta e colonna di `glowstone` + `lantern` su promontorio costiero coincidono con la scheda. | **concept.jpg presente** |

## Note per Claude (costruzione e verifiche)
1. **Piena rispondenza con `genworld/siti.py`:**
   - Coordinate esatte del fusto: `x-2..x+2`, `z-2..z+2`, altezza fino a `y+14`;
   - Posizione scala a pioli a `x-1, z+1` da `y+1` a `y+15`;
   - Luminite a `(x, y+15..y+16, z)` e lanterna a `(x, y+17, z)`;
   - Forzieri a `(x+1, y+1, z-1)` e `(x, y+16, z)`.
