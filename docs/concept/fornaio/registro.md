# Registro di Allineamento Metodo v3: La Casa del Fornaio (`fornaio`)

- **Stato**: `concept.jpg`, `interno.jpg`, `frontale.jpg`, `laterale.jpg` e `scheda.md` v3 generati e verificati il **2026-12-12** — **in attesa di approvazione visiva di Alessio** per l'implementazione in codice da parte di Claude.
- **Misure bloccate**: lotto **11 × 10** (`H = 11` al colmo, `H = 13` al comignolo), 2 piani con piano terra in pietra (`stone_bricks`/`cobblestone`), banco vetrina con `2` `cake` sotto tendalino `orange_wool`/`white_wool`, covoni `hay_block` e `barrel`, fianco destro largo `3` con legnaia coperta e forno a cupola in `bricks` + `smoker` + canna fumaria fumante (`campfire`), secondo piano a graticcio (`spruce_log` + `calcite`/`white_terracotta`) e laboratorio interno con `smoker`, `furnace`, banco impasto, `composter` e alloggio superiore.

## Cronologia
- **2026-12-12 (richiesta di Alessio tramite Claude in `CANALE.md`)**: progettato il pacchetto completo v3 della casa del fornaio (`11 × 10`, città + villaggi medio-grandi, palette unica canonica `concept_fornaio`).

- **2026-12-12 (Claude, approvato da Alessio)**: in codice in `genworld/fornai.py` (11 x 10, quattro direzioni, sotto 11 x 10 resta la
  casa comune), diorama e mini mondo "Casa del Fornaio". Scelte dove immagine e scheda divergono (ha deciso l'immagine): portone
  **doppio**; tetto col colmo est-ovest e senza gronda sul retro (il muro sta sul bordo del lotto); canna fumaria di 1 x 1; bocca del
  forno (falo' e affumicatoio) sul fianco destro. In citta' circa 12 lotti adatti su 100 senza mestiere; nei villaggi 1 casa su 10.
  Confrontato col visualizzatore su due angolazioni; **non provato in un insediamento generato**.
