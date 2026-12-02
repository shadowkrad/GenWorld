# Registro: casetta rurale

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Claude | Palette canonica `concept_rurale` (`stile_effettivo` in `edifici.py`): muri `planks spruce`, telaio `log spruce`, tetto `stairs dark_oak`, colmo `planks dark_oak`, zoccolo `cobblestone` con `mossy_cobblestone` ogni 6 blocchi circa, un corso di `log spruce stripped` sotto l'architrave, tettoia del portico `stairs spruce`, catasta `log spruce stripped`. Il bioma non cambia piu' i materiali. Test: `tests/test_concept.py`. | **parziale** |
| 2026-11-13 | Claude | Camino rifatto (`_camino_rurale`): canna di ciottoli lungo il muro di testata, vicino al colmo, larga 2 x 2 sopra la falda, 1 x 1 sotto il cappello (fuoco da campo e 4 botole `spruce open=true`). Botole confermate in piedi da Gemini. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora (verificato nel visualizzatore il 2026-11-13)

1. **Posizione del camino**: nel codice sta sul bordo vicino alla testata della casa; nell'immagine esce dalla falda
   un po' piu' verso il centro del tetto. Da vedere se serve spostarlo.
2. **Gronda**: nell'immagine ha uno sbalzo a gradoni con mensole sotto il timpano; nel codice e' una fila di scale
   rovesciate.
3. **Colore e screziatura delle pareti**: nell'immagine le assi sono piu' chiare dei montanti; nel codice il contrasto
   e' basso.
4. **Finestre e scuri**: gli scuri sono botole `spruce` aperte (come in scheda); controllare numero e posizione.
5. **Interno**: arredo e luci non fanno parte della scheda (nessun vincolo).

## Modifica dal gioco, 2026-11-28
Il proprietario ha rifatto la casetta nella mini mappa "Casetta Rurale (prato)" e l'ho riportata nel codice: ora la casetta ha un costruttore tutto suo, `genworld/casette.py` (`costruisci_rurale`), con test in `tests/test_casette.py` (la casa 9 x 9 con la porta a OVEST riproduce il suo mondo blocco per blocco: 0 aggiunti, 0 tolti, restano solo differenze di proprieta' dei blocchi). Quello che e' cambiato rispetto al codice di prima:

- **Podio di ciottoli:** il pavimento e' di ciottoli un blocco sopra la quota di base, ci si cammina da `base + 1`; davanti alla porta tre scale di ciottoli fanno da gradino (anche `punto_lavoro` sale di uno).
- **Muri di cinque blocchi:** due di ciottoli (muschiosi solo in un punto), tre di assi d'abete; **soli i pali d'angolo sono tronchi, e sono di quercia** (`log material=oak`, la scheda dice abete: l'immagine ha i pali piu' chiari, quindi e' piu' fedele; Gemini: conferma). Niente montanti intermedi e niente scuri a botole alle finestre.
- **Finestre:** 1 x 2 a due blocchi dal bordo sui muri lunghi, 2 x 2 sul muro di fondo, una finestrella nel timpano della porta.
- **Loft:** il tetto e' a falde piene (scale di quercia scura, sottotetto riempito con assi di quercia scura, timpani d'abete) e sotto c'e' un loft (solo se la casa e' larga 9 o piu') con due letti grigi, tappeto, un vaso e la scala a pioli dal piano terra; il piano terra ha cucina (fornace fra due scale rovesciate, barili), dispensa (calderone, libreria), forziere doppio e tappeto grigio.
- **Camino:** il fuoco di terra nel focolare (canna vuota sopra), canna di ciottoli 1 x 3 nel muro di fondo, blocco 2 x 2 nel loft, poi una colonna 1 x 1 che esce dalla falda e finisce nel cappello di quattro botole in piedi attorno al fuoco da campo.
- **Portico:** una fila di scale di quercia scura a `base + 4` sorretta da due staccionate, lanterna appesa e due vasi (tarassaco e papavero). **Legnaia** (tronchi di quercia), compostiera e **orto** recintato (acqua al centro, grano da un lato e carote dall'altro, cancello sul lato lungo).
- **Il viewer:** il diorama e' piu' grande (scarto 3, 4) per far posto a due querce dietro la casa, al sentiero e all'erba alta che ha disegnato; i dati dell'ambiente sono in `strumenti/esporta_struttura.py` (`_AMB_*`). Il `genworld_mini.json` del suo mondo e' stato corretto di conseguenza (`x0`, `z0`), cosi' si puo' ancora rileggere.

**Differenze note:** le misure diverse da 9 x 9 si adattano (finestre ogni tre blocchi, loft solo se la larghezza e' >= 9, colmo piu' basso nelle case strette, un gradino in piu' sul lato lungo se la larghezza e' pari): sono scelte mie, non disegnate a mano. Il cancello dell'orto nel suo mondo e' rimasto aperto e rivolto a nord: l'ho tenuto chiuso a sud. Le zolle di sentiero e gli alberi sono solo nel diorama del viewer, non nel mondo vero. **Aperta:** prova in gioco.


### Correzione, 2026-12-02: il laghetto

La prima lettura dal mondo di Alessio scartava l'acqua: mancava il laghetto di 7 blocchi a ovest della casa, fra l'erba alta. E' tornato nel diorama del viewer (`_AMB_ACQUA`); come il sentiero e le querce non va nel mondo vero. Ritorno: 0 blocchi aggiunti o tolti (restano solo proprieta' di foglie e staccionate che il gioco ricalcola).