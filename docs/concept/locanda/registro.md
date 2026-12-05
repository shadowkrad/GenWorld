# Registro: locanda

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-14 | Claude | Palette `concept_locanda`: piano terra `cobblestone` con cantonali `stone_bricks`, piano alto `planks spruce` con montanti e travi di `log dark_oak` (moduli di 3 fra i montanti, una finestra 1x2 per modulo a ogni piano, persiane `trapdoor spruce`, fioriere sotto le finestre del piano alto); tetto `stairs dark_oak` con colmo `planks dark_oak` e due abbaini a capanna (cornice di assi, tettoia di lastre `dark_oak`); portone a due battenti `door oak` con le cerniere opposte; camino di ciottoli con fuoco da campo e botole in piedi; fuori l'insegna (braccio di `fence oak` con lanterna), un barile e un tavolo con panca per lato del portone. Nessuna sostituzione per bioma. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora

1. **Balcone sul fianco** del piano alto (pavimento d'abete su pali, ringhiera di staccionata): non ancora.
2. **Abbeveratoio e cavallo** a sinistra: non ancora.
3. **Insegna**: ora un braccio con lanterna; nell'immagine e' una tavola dipinta sagomata (`hanging_sign`?).
4. **Camino**: e' alto e a ciottoli puri; nell'immagine esce vicino al colmo ed e' piu' basso con il cappello di legno.
5. **Tavoli**: fatti di staccionata e tappeto; nell'immagine sono tavoli con lastre e panche piu' lunghe.
6. **Imposte del piano alto**: una sola coppia per finestra; nell'immagine le finestre sono piu' larghe (3 pannelli).

## Confronto viste_costruito vs concept (Gemini, 2026-11-23 — Metodo v3)
Confrontati `interno.jpg` con `viste_costruito/pianta_0_Y4.jpg`, `pianta_1_Y8.jpg` e `sezione_x12.jpg`:
1. **Piano terra taverna (`pianta_0_Y4` vs `interno.jpg`):**
   - Nel costruito l'interno e' un **guscio vuoto** con una sola lanterna solitaria a x=9, z=9.
   - Nel concept ci sono:
     * Grande camino d'angolo in pietra (3x3 con focolare aperto ardente);
     * Bancone taverna a L in legno d'abete con retrobanco di botti (`barrel`) a parete per la mescita;
     * 2-3 tavoli per avventori con panche in abete e candele sui tavoli;
     * Scala d'accesso al piano superiore in `stairs material=spruce` con ringhiera d'abete.
2. **Primo piano alloggi (`pianta_1_Y8` vs `interno.jpg`):**
   - Nel costruito e' un piano vuoto non tramezzato.
   - Nel concept ci sono 3 camere ospiti arredate (ciascuna con letto bianco `bed white`, comodino con vasetto di papavero, forziere `chest` e finestra con persiana) collegate da un corridoio con lanterne.
3. **Soletta intermedia (`sezione_x12`):**
   - Nel costruito la soletta e' a quota Y7; confermata quota Y7 nel concept, con vano scala per il passaggio.

## Interni costruiti (Claude, 2026-11-23)
`edifici._interni_locanda` dal retrofit di Gemini, bloccato da `TestLocanda`: taverna con camino di pietra e fuoco, bancone a L con
lanterna e scaffale di botti sul fondo, due tavoli di lastre con candele e panche, **scala d'abete** di quattro gradini lungo il
muro nord (il primo a livello del solaio, vano aperto sopra i gradini), al primo piano **tre camere** con letto bianco, forziere,
banco con lanterna e pareti divisorie. Tutto e' relativo alla porta (u laterale, v profondita').
Restano: la ringhiera della scala (c'e' solo il montante), i comodini con i fiori, la porta delle camere.


## Modifica dal gioco, 2026-12-05
Il proprietario ha rifatto la locanda nella mini mappa "Locanda del Borgo (2 piani)" e l'ho riportata nel codice: ora la locanda ha un disegno a mano, `genworld/locande.py` (`posa_locanda`), con test in `tests/test_locande.py`. Rileggendo il suo mondo: 3258 blocchi uguali, 0 tolti, 0 cambiati; i 6 "aggiunti" sono la prima fila di ghiaia del cortile, che cade fuori dal bordo del diorama.

- **Edificio 14 x 8 a due piani:** piano terra di pietra (mattoni di pietra, ciottoli anche muschiosi), piano alto di legno con i tronchi a vista, finestre di vetro, tetto di scale con il camino che finisce in due fuochi da campo.
- **Interni:** sala con barili, forzieri, due alambicchi, il calderone, vasi decorati, librerie intagliate; al piano alto le stanze con 6 letti, porte e scale a pioli.
- **Fuori:** il cortile di ghiaia davanti all'ingresso (con la torcia) e il sentiero di lato.
- **Due manichini spogli**, senza armatura: entita' (`locande.manichini`).

**Come si adatta:** un disegno di 18 x 18 che non si stira; la facciata (il cortile) guarda la strada (`ed.porta`). Nei villaggi, quando esce la locanda, il lotto si riprogetta di 18 x 18 come gia' per il ranch (`insediamenti._progetta_lotto`); un lotto piu' piccolo (per esempio nel diorama di prima, 12 x 12) usa ancora la locanda parametrica.

**Aperta:** prova in gioco; la scheda va rivista da Gemini con il nuovo disegno. Nelle citta' vere d'Italia la locanda non c'e' (esce solo nei villaggi di campagna).
