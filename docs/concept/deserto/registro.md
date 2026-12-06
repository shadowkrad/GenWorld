# Registro di Allineamento Metodo v3: Dimora del Deserto (Riad / Casbah)

- **Stato**: nuovo `concept.jpg`, `interno.jpg` (spaccato 1:1) e `scheda.md` v3 **approvati da Alessio il 2026-12-06** — **consegnata a Claude per l'implementazione in codice**, in sostituzione del vecchio cubo `9 × 10` con baldacchino rosso-giallo.
- **Misure di riferimento**: impianto **14 × 12** a L attorno a cortiletto murato `6 × 6` con vasca d'acqua, ala principale Ovest `8 × 12` (`H = 5` + merli e pergola in abete), ala bassa Est `6 × 6` (`H = 4` in `mud_bricks` con scala esterna) e torretta del vento *Badgir* `6 × 6` sul retro-sinistra (`H = 11` al pinnacolo turchese). Nei lotti piccoli (`< 14 × 12`) può restare il ripiego parametrico compatto.

## Cronologia
- **2026-11-14 / 2026-11-18**: prima iterazione cubo `9 × 10` con tendone rosso-giallo implementata in `edifici.py` (`_terrazza_deserto`).
- **2026-12-06 (Gemini su richiesta di Alessio)**: rifatto integralmente il concept come **Riad / Casbah arabo-moresco `14 × 12`** (`concept.jpg` + `interno.jpg` 1:1 + `scheda.md` v3); rimosse le vecchie viste ortografiche `frontale.jpg` e `laterale.jpg` riferite al cubo precedente. Pronto per la costruzione (a mano in diorama da Alessio oppure via codice da Claude in `deserti.py` / `edifici.py` con aggiornamento di `DESERTO_MATERIALI` in `tests/test_concept.py`).
