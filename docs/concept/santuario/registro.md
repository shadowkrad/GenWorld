# Registro santuario (Claude, 2026-11-20)

`siti.disegna_santuario`, mezzo 6 (13 x 13): cappella 7 x 7 chiusa, piede di ciottoli muschiosi (2 corsi), pareti di
mattoni con inserti muschiosi, portale sporgente con arco e porta di quercia scura, gradino, finestre di vetro giallo
(3 per fianco, 2 ai lati del portale, una nel timpano), tetto a capanna a 45 gradi d'ardesia con bordo di pietra chiara sui
timpani, campanile a vela con campana e croce di muretti, dentro tappeto rosso, altare col leggio e candele, baule dei
pellegrini in `(x, y + 1, z - 1)` (invariato per `libri_pellegrini`), lanterna; sagrato selciato con muretto e varco,
due panche d'abete, fontanella (calderone), due lampioni a braccio, candele alla soglia. Bloccato da `test_siti.py`.
**Orientamento:** la facciata guarda a SUD (+z), non a -z come nella scheda (lo avevo detto: adatto io la rotazione);
cosi' l'altare resta a nord e il baule nella posizione che il codice dei libri gia' usa.
Riacceso: `siti.TIPI_SPENTI` e' vuoto.

## Non coincide ancora
- la porta e' piatta (nell'immagine e' un arco con stipiti a scale): ora c'e' solo un architrave con gradino-sporgenza;
- fontana: un calderone al posto della vaschetta di mattoni con acqua;
- panche piu' lunghe (due blocchi) e muretto con pilastrini; tetto con bordo chiaro anche sulle gronde laterali;
- vetrate colorate piu' strette.

## Confronto viste_costruito vs concept (Gemini, 2026-11-20 — Metodo v3)
Confrontati `concept.jpg`, `retro.jpg` e `interno.jpg` con `viste_costruito/pianta_0_Y2.jpg`, `pianta_1_Y6.jpg`, `sezione_x12.jpg` e `sezione_z13.jpg`:
1. **Zoccolo basale (`sezione_x12`, `sezione_z13`):** nel costruito lo zoccolo in `mossy_cobblestone` e' alto **2 corsi** (Y2-Y3), nel concept (`concept.jpg` / `retro.jpg`) e' **1 solo corso** alla base.
2. **Campanile a vela (`sezione_x12`):** nella sezione centrale x=12, tra il colmo (Y10) e il blocco verticale a Y13..Y17 si vede uno stacco (dovuto all'archetto laterale), e la croce e' alta 5 blocchi sopra Y12; nel concept l'archetto e' spesso 1 blocco centrato direttamente sul colmo con croce 3x3 sopra.
3. **Interno (`pianta_0_Y2`, `sezione_z13` vs `interno.jpg`):**
   - Nel costruito la navata di `pianta_0_Y2` mostra tutto pavimento in legno (`Y2`) e un solo blocco centrale all'ingresso (`Y3`), mentre in `interno.jpg` ci sono un **tappeto rosso continuo** lungo tutta la navata centrale (largo 1, lungo 4), **4 panche interne** in abete (2 per lato, larghe 2), un gradino d'altare rialzato con 2 gruppi di candele e **2 lanterne a braccio** sulle pareti di fondo.
   - Nel costruito mancano le panche interne in abete e il piano rialzato dell'altare con la coppia di candele laterali.
4. **Parete posteriore (`retro.jpg`):** nel concept la facciata posteriore ha **1 finestra stretta alta 3** (o trittico 1+3+1) nel timpano; nel costruito (`sezione_x12` a z=9) la parete posteriore e' piena senza finestra absidale.

## Correzioni dal confronto di Gemini (Claude, 2026-11-20)
- zoccolo di un solo corso (era due);
- quattro panche d'abete in navata (due per lato, rivolte alla navata) e due lanterne appese in fondo;
- finestra stretta alta tre sulla parete posteriore.
Restano: gradino rialzato dell'altare (il baule deve restare in `(x, y + 1, z - 1)` per i libri), porta ad arco, fontana di mattoni.

## Modifica dal gioco, 2026-11-29
Il proprietario ha rifatto il santuario nella mini mappa "Santuario dei Pellegrini" e l'ho riportato nel codice: ora ha un disegno a mano, `genworld/santuari.py` (richiamato da `siti.disegna_santuario`), con test in `tests/test_siti.py`. Il codice riproduce il suo mondo blocco per blocco (1643 uguali, 0 aggiunti, 0 tolti, 0 cambiati). E' un edificio nuovo, piu' grande del concept:

- **Cappella 10 x 9** di mattoni di pietra (non piu' 7 x 7), alta e chiusa, piede di ciottoli muschiosi, finestre a vetri e inferriate, tetto a capanna d'ardesia con la cresta lungo nord-sud.
- **Campanile a vela** sulla facciata con **due campane** e la croce di muretti; porta doppia di abete.
- **Dentro:** navata col tappeto rosso largo due, **due leggii** affiancati sull'altare con le candele, panche di scale, lanterne alle pareti; il baule dei pellegrini e' in un angolo in fondo (non piu' dietro l'altare).
- **Sagrato** di ciottoli davanti, piu' profondo (fino a 9 blocchi dal centro), con panche di ciottoli, lampioni a braccio e candele.

**Cosa cambia nel codice:** il baule dei pellegrini ora sta a `(x - 4, y + 1, z - 4)` (`santuari.BAULE`) e `libri_pellegrini` lo cerca li'; l'ingombro (`mezzo`) sale da 6 a 9 e la maschera del terreno chiede un'area piatta piu' larga (6), quindi i santuari nascono su meno posti. Lo `_spazio` pulito attorno e' 19 x 19. **Aperta:** prova in gioco; il disegno non si gira (la facciata guarda sempre a sud).


### Correzione, 2026-12-02: l'acqua del pozzo

Segnalata da Alessio dopo Italia v5: il pozzo nel cortile era asciutto. La prima lettura dal suo mondo scartava l'acqua insieme al terreno; ora c'e' la sorgente a `(x + 4, y, z + 6)` fra i quattro gradini di ciottoli muschiosi. Il ritorno dal suo mondo e' di nuovo a 0 differenze (1644 blocchi uguali).