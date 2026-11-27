# Registro: megaliti e ruderi antichi

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) per le 3 tipologie di ruderi megalitici di `genworld/ruderi.py`: Cromlech cerchio di pietre 17x7x17 (11 menhir con trilite centrale e candela d'altare), Tempio in rovina 11x8x7 (podio in mattoni con doppio colonnato asimmetrico e architrave superstite) e Dolmen 7x4x7 (due montanti con lastra tabulare orizzontale su letto di muschio). | **aperta per Claude** |
| 2026-11-24 | Gemini | Generato e posizionato render 3D isometrico `concept.jpg`: vista d'insieme d'atmosfera con il Cromlech (cerchio di menhir e trilite con altare), il Tempio in rovina su podio e il Dolmen su prato collinare. | **concept.jpg presente** |

## Note per Claude (costruzione e verifiche)
1. **Piena conformità con `genworld/ruderi.py`:**
   - Cromlech: raggio 7, 11 menhir, probabilità caduta 0.27, trilite al centro con candela;
   - Tempio: podio 11x7, colonne con altezze 2..5, architrave;
   - Dolmen: 7x7 ingombro, lastra 3x3 a quota Y3;
   - Frequenze relative tra i tipi: `PESI_TIPI = (0.40, 0.35, 0.25)`.

## Confronto di Claude con concept.jpg, 2026-11-24
Letto `ruderi.py` contro l'immagine: il cerchio di menhir (alcuni larghi due) con trilite e altare a candela, il tempio con colonne a quote diverse e l'architrave, il dolmen con due pilastri larghi e la lastra sopra **ci sono**. Differenze: nell'immagine il tempio sta su un basamento a **gradini** (due ordini) con scalinata sul fronte, nel codice lo zoccolo e' piatto; la lastra del dolmen e' piena e senza buchi (nel codice ha il 12 % di buchi); i menhir dell'immagine sono piu' tozzi. Non ho aggiunto niente: **aperta**, da decidere se vale i gradini.

## Arricchimenti di Claude, 2026-11-27
Cromlech: forziere dietro l'altare, coperto da un tappeto di muschio; dolmen: vaso antico sotto la lastra. **Differenza:** i Disegni non hanno quote sotto il suolo, quindi il forziere non e' "sepolto" ma nascosto sotto il muschio.
