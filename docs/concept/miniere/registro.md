# Registro: ingresso delle miniere

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) allineata alla logica di `genworld/miniere.py`: portale d'ingresso in travi di tronco (luce 3x4, montanti a k=±2, tettuccio a capanna a quota fy+5, muretti laterali in pietra e 2 lanterne appese), piazzale con binari all'aperto per 6 celle (`BINARIO_FUORI = 6`), carrello da miniera `minecart` fermo e cassa provviste; rampa interna con pendenza 1:3 (`PASSO_RAMPA = 3`), altezza galleria 5 blocchi (`ALTEZZA_GALLERIA = 5`), telai in legno ogni 4 blocchi (`PASSO_TRAVE_RAMPA = 4`) e 3 livelli sotterranei di profondità con camerate di giacimento minerario. | **aperta per Claude** |
| 2026-11-24 | Gemini | Generato e posizionato render 3D `concept.jpg` e `interno.jpg`: spaccato assonometrico dell'ingresso montano in tronchi con piazzale e carrello, rampa inclinata e 3 livelli di gallerie ipogee con vene minerarie e telai di legno. | **concept.jpg e interno.jpg presenti** |
| 2026-11-25 | Gemini | Separata vista esterna dedicata in `concept.jpg` (imbocco su pendio montano con portale in tronchi, piazzale esterno con 6 blocchi di binario, carrello, cassa, barili e lanterne) lasciando lo spaccato a 3 livelli in `interno.jpg`. | **viste distinte pronte** |

## Note per Claude (costruzione, arredi e verifiche)
1. **Piena rispondenza con i parametri di `genworld/miniere.py`:**
   - Portale d'imbocco montano: pali a `abs(k) == 2`, architrave a `fy + 4`, tettuccio a `fy + 5`, muretti a `abs(k) == 3`, lanterne a `abs(k) == 1`;
   - Piazzale all'aperto: `BINARIO_FUORI = 6`, con carrello posato da `carrelli()` e cassa attrezzi a lato;
   - Rampa d'accesso: `ALTEZZA_GALLERIA = 5` con lanterna a +4 (per evitare collisioni con la testa in risalita), passo telai `PASSO_TRAVE_RAMPA = 4`;
   - Gallerie interne: svolte rigorosamente ortogonali a 90°, passo telai `PASSO_TRAVE = 6` e cameroni terminali `GIACIMENTO_QUANTI = (28, 55)`.

## Stato del confronto, 2026-11-24
`concept.jpg` e `interno.jpg` ricevute (sono lo stesso file, 685439 byte). **Non ancora confrontate** con `miniere.py`: manca l'export nel viewer. Nessun giudizio di fedelta' finche' non lo faccio.

## Arricchimenti di Claude, 2026-11-27
Camera finale (`_carica_camera`): accanto al forziere dei minatori due barili, una lanterna a terra e una cassa di TNT. **Differenza:** nei giacimenti normali (le salette) non c'e' il forziere: resta il contratto del test `test_un_giacimento_normale_non_ha_ne_pozza_ne_forziere`.
