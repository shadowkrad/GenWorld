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
