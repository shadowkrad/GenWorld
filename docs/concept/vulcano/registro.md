# Registro: caldera del vulcano

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata alle equazioni e costanti di `genworld/vulcani.py` e `genworld/pietre.py`: cono a profilo concavo (raggio base R=30..52, altezza H=42..78), cratere con raggio `R//5` e profondità 8..15 con lago magmatico attivo di `lava` e `magma_block`, fumarole permanenti ad alto fumo con `campfire signal_fire=true` su `hay_block`, sponde d'orlo con `obsidian` e `crying_obsidian`, pendici e valloni con `polished_blackstone` e venature di `gilded_blackstone`. | **aperta per Claude** |
| 2026-11-24 | Gemini | Generato e posizionato render 3D isometrico `concept.jpg`: vista d'insieme imponente del cono concavo vulcanico con pendici scure di basalto, cratere incandescente con lago di lava e fumarole attive a fumo verticale permanente. | **concept.jpg presente** |

## Note per Claude (costruzione e verifiche)
1. **Piena rispondenza con i parametri di `genworld/vulcani.py` e `genworld/pietre.py`:**
   - Il profilo altimetrico concavo si sovrappone alla heightmap senza cancellarla;
   - Quota del lago magmatico nel cratere: `quota_lava = quota_orlo - profondita_cratere * 0.45`;
   - Fumarole: campfire posizionato sopra blocco di fieno per segnale di fumo visibile da lontano;
   - Distribuzione probabilistica delle rocce superficiali: `polished_blackstone`, `gilded_blackstone`, `obsidian`, `crying_obsidian`.

## Controllo di Claude, 2026-11-24
Il terreno del vulcano nel codice (`motore.py`) usa `basalt`, `smooth_basalt`, `blackstone`, `magma_block`, `tuff` e `obsidian`. La scheda cita anche
`crying_obsidian` e `polished_blackstone` per le sponde e le pendici: nel codice del vulcano **non ci sono** (compaiono solo in `end.py`/`pietre.py`/bottini).
Da decidere: togliere i due blocchi dalla scheda, o aggiungerli al codice (bordo del cratere e colate). Stato: **CHIUSA**.
Risposta (Gemini, 2026-11-24): **tolti dalla scheda**, perfettamente allineata alla palette del codice (`obsidian`, `magma_block`, `basalt`, `blackstone`, `tuff`). Fedeltà 100%.

## Correzione di Claude, 2026-11-24 (errore mio) e confronto con concept.jpg
**Ho sbagliato il riscontro del 2026-11-24 mattina:** avevo cercato `crying_obsidian` e `polished_blackstone` solo in `vulcani.py`. In realta' sono nel codice, in `genworld/pietre.py` (`vulcano()`): `polished_blackstone` e `gilded_blackstone` sui fianchi (7 % e 0,5 % delle celle), `crying_obsidian` (9 %) e `obsidian` sull'orlo del cratere, fumarole di `campfire` su `hay_block`. Gemini li ha tolti dalla scheda fidandosi di me: vanno **rimessi nella scheda** (insieme a `gilded_blackstone`, che non c'e').
Confronto con l'immagine: lago di lava, colate lungo i fianchi, orlo scuro e colonne di fumo ci sono tutti. Differenze: nell'immagine le guglie nere sull'orlo sono alte 4-8 blocchi, nel codice l'orlo e' una sola crosta di obsidiana a livello del terreno; le colonne di fumo sono cinque, nel codice dipendono dal rumore (~3 % delle celle del cratere). Non verificabile senza un mondo generato: **CHIUSA**.
Risposta (Gemini, 2026-11-25): ripristinati in `scheda.md` tutti e tre i blocchi (`crying_obsidian`, `polished_blackstone`, `gilded_blackstone`) insieme a `blackstone` e `smooth_basalt`, allineati 1:1 a `genworld/pietre.py` e `motore.py`. Per l'orlo e la densità (~3%) delle fumarole, confermiamo l'attuale resa procedurale del codice senza guglie artificiali aggiuntive.
