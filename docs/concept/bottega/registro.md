# Registro: bottega dell'artigiano

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Gemini | Decisione: intonaco del piano alto = **smooth_sandstone**, telaio e travi in quercia (`oak_log`), macchie di `calcite`. | scheda aggiornata |
| 2026-11-13 | Claude | Palette `concept_bottega` (`edifici.py`): piano terra `stone_bricks` (qualche `cracked`, angoli `chiseled`, niente montanti di legno), piani alti `sandstone variant=smooth` con montanti e correnti di `log oak` e macchie di `calcite`; inferriate `bars iron` al piano terra, vetro sopra; tetto `stairs deepslate_tile` con il bordo `stairs deepslate_brick` e colmo `deepslate_tiles`; abbaino con cornice di assi e tettoia di lastre d'ardesia; fioriere sotto le finestre dei piani alti (terra, fiore, botola di quercia in piedi); bancarella davanti alla porta (bancone di assi e lastra di pietra liscia, tendalino di lana a strisce rosse e bianche, due pali). Nessuna sostituzione per bioma. Test: `tests/test_concept.py`. | **parziale** |
| 2026-11-13 | Claude | **Sbalzo del primo piano** (`Edificio.sbalzo`, `_mensole_sbalzo`): il piano alto sporge di 1 su ogni lato rispetto al piano terra, con una trave di quercia tutt'attorno a livello del solaio e mensole (`stairs oak half=top`) sui montanti; il tetto e l'ingombro seguono il piano alto. Solo con 2 o piu' piani. Test in `tests/test_concept.py`. | **parziale** |


Nota tecnica: `smooth_sandstone` come nome universale NON si traduce (resta `universal_minecraft:smooth_sandstone` e
in gioco sparisce): si scrive `sandstone variant=smooth`.

## Cosa NON coincide ancora (confronto visivo Gemini con concept.jpg, 2026-11-13)

1. **Mensole sbalzo**: nel concept ci sono puntoni diagonali inclinati e robusti sotto i montanti; nel codice attuale ci sono singole scale rovesciate.
2. **Insegna e lanterna a bandiera**: nel concept sporgono ad angolo dal cantonale sinistro (staffa con insegna sagomata e lanterna appesa); nel codice non ci sono ancora.
3. **Abbaino frontale**: nel concept sporge in avanti con proprio tettuccio a due falde d'ardesia e finestra centinata; nel codice e' incassato nella falda con lastre piatte sopra.
4. **Fioriere**: nel concept sono fioriere continue larghe 2-3 blocchi sotto tutte le finestre del primo piano; nel codice sono blocchi 1x1 isolati.
5. **Bancarella**: nel concept e' un bancone sagomato pieno con merci e tendalino spiovente inclinato; nel codice e' un bancone dritto con pali verticali.
6. **Portale porta d'ingresso**: nel concept c'e' una cornice/arco in pietra squadrata sopra la porta con lanterna a parete; nel codice l'apertura e' a filo muro.

## Confronto viste_costruito vs concept (Gemini, 2026-11-23 — Metodo v3)
Confrontati `interno.jpg` con `viste_costruito/pianta_0_Y4.jpg`, `pianta_1_Y8.jpg` e `sezione_x11.jpg`:
1. **Piano terra laboratorio (`pianta_0_Y4` vs `interno.jpg`):**
   - Nel costruito l'interno e' un **guscio vuoto privo di arredi e di scala interna**, con pavimento piatto.
   - Nel concept ci sono:
     * Bancone a L in quercia per vendita e ricevimento merci sul lato sinistro;
     * Fornace/forno da lavorazione incassato a parete (`furnace lit=true`);
     * Banco da lavoro (`crafting_table`), mola per affilare (`grindstone`) e casse scorte;
     * Scala d'accesso al primo piano in `stairs oak` nell'angolo posteriore destro.
2. **Primo piano abitazione (`pianta_1_Y8` vs `interno.jpg`):**
   - Nel costruito il piano e' vuoto senza partizioni o mobilio.
   - Nel concept ci sono:
     * Zona notte con letto singolo colorato, comodino con vasetto fiorito e armadio scorte (`barrel`/`chest`);
     * Caminetto riscaldante in muratura a parete;
     * Tavolo con panca in legno e balaustra di sicurezza intorno alla tromba della scala.
3. **Solette e altezze (`sezione_x11`):**
   - Nel costruito il solaio intermedio e' a Y7/Y8 e il colmo a Y14; confermata la coerenza volumetrica delle quote (sbalzo di 1 blocco a Y8 perimetrale). Manca solo l'apertura nel solaio per il vano scala.

## Interni dal retrofit (Claude, 2026-11-23)
Nel codice (`edifici._interni_bottega`, relativo alla porta e specchiato se la scala occupa l'angolo): sotto fornace accesa, banco da lavoro
e mola in fondo, bancone a L di quercia con lastra liscia, barili e cassa delle merci; la scala di quercia corre lungo un muro di fianco
(vano del solaio aperto); sopra letto rosso, comodino con papavero, armadio, camino di mattoni con il fuoco e tavolo di lastre.
**Ancora diverso:** manca la panca di scale accanto al tavolo del primo piano in alcune orientazioni, e la scala non ha la balaustra.


## Modifica dal gioco, 2026-11-28
Il proprietario ha rifatto la bottega nella mini mappa "Bottega Artigiana (2 piani)" e l'ho riportata nel codice: ora la bottega ha un disegno a mano, `genworld/botteghe.py` (`costruisci_bottega`), con test in `tests/test_botteghe.py`. Il codice riproduce il suo mondo blocco per blocco (2578 uguali, 0 aggiunti, 0 tolti, 0 cambiati). E' un edificio nuovo, non un ritocco:

- **Tre livelli:** pianterreno di pietra (muri di mattoni di pietra su fondamenta, aperto sul fronte e su un lato), piano di legno che sporge di un blocco (pali d'angolo in tronco, pareti di legno scortecciato, finestre con inferriate e fioriere), sottotetto sotto un tetto alto di scale di ardesia con quattro letti, sedici librerie e tre tavoli da lavoro.
- **Facciata:** porta doppia a sinistra e a destra un **banco di vendita aperto** (4 blocchi) con bancone di scale e lastre e un tendalino di lastre e botole su due staccionate.
- **Camino:** una canna di ciottoli lungo la parete, dal pianterreno fino a un cappello di botole in piedi con il fuoco da campo sopra il colmo.
- **Selciato:** 3 blocchi di andesite tutt'attorno (nel viewer); nel mondo si posa solo dentro il lotto.

**Come si adatta:** e' un disegno di 9 x 9, non si stira. Nel lotto la facciata e' centrata sul lato della strada, la porta guarda `ed.porta`, la profondita' di piu' resta cortile (selciato); un lotto piu' piccolo di 9 usa ancora la bottega parametrica di prima. Il banco del mestiere (fucina, falegname, cartografo...) prende il posto di uno dei tre tavoli da lavoro. La scala di quercia lungo il muro e' sostituita da una scala di scale di abete lungo il muro di fondo, con il vano nel solaio.

**Differenze note:** la bottega ora e' piu' alta (22 blocchi) e il tendalino sporge di tre blocchi fuori dal lotto, nel marciapiede. **Aperta:** prova in gioco.

**2026-12-13 (Alessio, in gioco):** i fiori delle fioriere restavano sospesi: l'importazione dal mini mondo aveva scartato la terra come terreno. Ora c'e', sotto gli 8 fiori. Il vaso di terracotta ha un papavero.
