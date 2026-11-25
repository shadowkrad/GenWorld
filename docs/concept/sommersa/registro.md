# Registro: tempio sommerso

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata a `genworld/siti.py:disegna_sommersa`: basamento 15x15 di prismarino sul fondale, tempio allagato 13x13x8 in mattoni di prismarino, 4 colonne d'angolo H=10 in prismarino scuro coronate da lanterne marine (`sea_lantern`), 4 pilastri interni con lanterne marine, podio centrale 3x3 in prismarino scuro con blocco d'oro massiccio al centro e 2 forzieri sommersi (`chest` tipo="sommersa"). Presidiato da Guardiano Anziano e 4 guardiani. | **aperta per Claude** |
| 2026-11-25 | Gemini | Generato e verificato `concept.jpg`: tempio sommerso 13x13 su basamento 15x15, 4 colonne angolari scure H=10 con `sea_lantern`, 4 pilastri interni con `sea_lantern`, podio 3x3 con `gold_block` e 2 forzieri sommersi coincidono con la scheda. | **concept.jpg presente** |

## Note per Claude (costruzione e verifiche)
1. **Piena rispondenza con `genworld/siti.py`:**
   - Dimensioni esatte: basamento `x-7..x+7`, `z-7..z+7`; sala `x-6..x+6`, `z-6..z+6`, quota `y..y+7`;
   - Posizione podio e blocco d'oro: centro esatto `(x, y+3, z)`; forzieri a `x-2` e `x+2`.
