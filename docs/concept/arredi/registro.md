# Registro arredi urbani (Claude, 2026-11-20)

Rifatti da scheda (`genworld/arredi.py`, bloccati da `tests/test_arredi.py`): **lampione** (zoccolo di mattoni, palo e cappello
d'abete, lanterna sopra; 1x5x1), **campana** (due pilastri di mattoni con palo d'abete, architrave, lastra sul colmo; 3x4x1),
**fontana piccola** (vasca 3x3 con il becco sul lato posteriore; 3x3x3), **braciere** (basamento di ciottoli, gabbia di sbarre
agli angoli, sportelli d'abete, fuoco; 3x3x3), **pozzo** (pali e tetto d'abete, lanterna sopra l'acqua; 3x4x3),
**panchina** (tre gradini d'abete), **piazzetta** (vasi di felce agli angoli). Il legno per bioma (`con_legno`) ora
sostituisce anche `spruce_*`. Voce "Arredi urbani (10 pezzi)" nel viewer (`esporta_arredi`).

## Non toccati di proposito
- **Fontana grande** (9x9x9, vasca ottagonale con due piatti e tende di vetro): disegnata da un riferimento dato da Alessio
  in gioco; il concept chiede 5x5x4. Da decidere con Alessio prima di sostituirla.
- **Lampione a braccio**: pali di quercia scura e lanterne di rame ossidabili (varianti volute), diverso dal concept in
  abete; da decidere.
- **Giardino**: siepe con varco e cancello verso la strada (logica che il concept non ha); il concept ha un cordolo di
  botole d'abete. Da decidere.

## Non coincide ancora
- la piazzetta del concept e' un lastricato 5x5 con vasi; la nostra e' un pozzo con due panchine (riempitivo di lotto).
- panchina senza braccioli di botole (ingombro 3x1x1); lampione senza il pavimento lastricato attorno.

## Decisioni (Alessio/Gemini, 2026-11-20 16:35)
- **Fontana grande** 9x9x9 (riferimento di Alessio): canonica e intoccabile; il concept 5x5 resta come modulo secondario se serve.
- **Lampione a braccio** (quercia scura + rame) e **giardino** (siepe con varco): varianti volute, confermate.
- Quindi restano come sono; nessuna sostituzione.


## Modifica dal gioco, 2026-12-02

Alessio ha rifatto gli arredi nel suo mondo; riportati in `genworld/arredi.py` (ritorno: 0 blocchi aggiunti o tolti, restano solo le distanze delle foglie che il gioco ricalcola).

- **Lampione, lampione a braccio, campana:** lo zoccolo e' un muretto di mattoni di pietra. La campana ha la trave di staccionata d'abete, due lastre d'abete ai lati e una lastra di pietra alta in mezzo.
- **Fontana piccola:** gradini di ciottoli muschiosi ai lati e davanti, rivolti verso l'acqua, fondo di ciottoli muschiosi (nel terreno), pulsante di pietra sulla colonna, niente lastra in cima.
- **Braciere:** 5 x 5. Fuoco incassato nel basamento di ciottoli, recinto di sbarre attorno, quattro botole di quercia aperte a terra.
- **Pozzo:** gradini di mattoni muschiosi sui lati, due lanterne appese (davanti e dietro), lastra doppia al centro del tetto.
- **Panchina:** braccioli di botola di quercia ai due capi (5 x 1).
- **Piazzetta:** un selciato a filo del terreno (bordo di mattoni, ciottoli dentro) con le felci in vaso agli angoli; nei lotti di almeno 7 x 7 sopra ci restano il pozzo e le panchine (scelta mia: nel diorama 4 x 4 non ci stanno).

**Nel codice:** un disegno puo' avere strati nel terreno (`Disegno.sotto`, `Modello.meta['affondo']`) e la posa abbassa la base di tanto; il braciere in piazza cerca un posto 5 x 5.