# Registro: casa a graticcio

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-13 | Gemini | Valori: bianco = `calcite`; croce di Sant'Andrea per modulo 3x3 fra due montanti `log dark_oak`: centro `planks dark_oak`, quattro scale `stairs dark_oak` (basso sx/dx `bottom` east/west, alto sx/dx `top` east/west), triangoli di `calcite`. | scheda |
| 2026-11-13 | Claude | Palette `concept_graticcio`: piano terra `cobblestone` con cantonali `stone_bricks` e portale ad arco (chiave `stone_bricks`, spalle `stairs stone_brick half=top`); piano alto che sporge su trave e mensole di quercia scura, montanti `log dark_oak` ogni 4, moduli alterni con croce (valori di Gemini) o con finestra 1x2 e persiane `trapdoor dark_oak`; tetto `stairs spruce` con bordo `stairs dark_oak` e colmo `slab spruce`; camino di `brick_block` con cappello di `stairs brick` e fuoco da campo. Nessuna sostituzione per bioma. Test in `tests/test_concept.py`. | **parziale** |

## Cosa NON coincide ancora (confronto visivo Gemini con concept.jpg, 2026-11-13)

1. **Pozzo esterno**: nel concept e' presente sul fianco sinistro (3x3 con basamento in ciottoli, 4 pali di staccionata d'abete, cupolino spiovente, catena/secchio); nel codice non c'e' ancora.
2. **Camino laterale**: nel concept e' una massiccia canna fumaria esterna in mattoni d'argilla che sale da terra lungo il fianco e termina con un comignolo basso; nel codice spunta dal tetto ed e' un po' troppo stretto/alto.
3. **Travi a X (croci)**: le quattro scale con centro pieno funzionano bene e rendono l'effetto geometrico del graticcio; nel concept sotto il timpano ci sono anche controventature oblique singole.
4. **Lanterna a parete**: nel concept c'e' una lanterna in ferro appesa accanto al portale ad arco; nel codice manca ancora.
5. **Finestrelle piano terra**: nel concept ci sono piccole feritoie incassate nei ciottoli del piano terra; nel codice il piano terra e' cieco tranne il portale.
6. **Fioriere**: nel concept ci sono cassette fiorite sotto le finestre del primo piano; nel codice ci sono solo le persiane/botole.
7. (fatto da Gemini, commit a1b37b6) Texture dei mattoni rossi `brick_block` e `stairs (brick)` aggiunta al visualizzatore con corsi orizzontali e malta chiara (il camino ora e' rosso mattone, non grigio).

## Aggiornamento 2026-11-13 (Claude)

- **Pozzo esterno fatto** (`_pozzo`, misure di Gemini): anello di ciottoli 3x3 con acqua al centro, 4 pali di staccionata d'abete alti 2, cupolino di scale e lastre d'abete a base + 3, catena di staccionata; staccato di 2 blocchi dal muro, sul fianco ovest (porta a nord/sud) o nord (porta a est/ovest). Test in `tests/test_concept.py`.


## Modifica dal gioco, 2026-12-05
Il proprietario ha rifatto la casa a graticcio nella mini mappa "Casa a Graticcio (bosco)" e l'ho riportata nel codice: ora la casa ha un disegno a mano, `genworld/graticci.py` (`posa_graticcio`), con test in `tests/test_graticci.py`. Rileggendo il suo mondo: 3193 blocchi uguali, 0 tolti, 0 cambiati; i 27 "aggiunti" sono ciuffi d'erba fuori dal bordo del diorama.

- **Piano terra:** pietra e mattoni di pietra, porta sul lato del vialetto.
- **Piano alto a graticcio:** quarzo e legno di quercia scura con le finestre di vetro, sporge su tutti i lati; sotto le finestre le fioriere di terra con le botole.
- **Tetto:** quercia scura a capanna con il colmo di lastre.
- **Interni:** librerie (anche intagliate), letti, giradischi, alambicco, banco da lavoro, forziere, mola, barili, candele, tappeti, scale a pioli.
- **Pozzo coperto** a ovest con l'acqua, la lanterna appesa e il tetto di quercia scura; **vialetti** di ghiaia e sentiero dal pozzo e dalla porta fino alla strada.
- **Manichino** con l'armatura d'oro (stivali, gambali, corazza) al piano alto: un'entita' (`graticci.manichini`). Non riportati: la cornice vuota a terra e il cuscino.

**Come si adatta:** il disegno non si stira. Misura intera 18 x 19 (casa, pozzo e vialetti); sola casa 16 x 17 (senza pozzo e senza il pezzo di vialetto davanti); in un lotto piu' piccolo resta la casa a graticcio parametrica di prima. La facciata guarda la strada (`ed.porta`), centrata sul lato.

**Lotti grandi nelle citta':** i lotti erano 9..15, troppo piccoli. Ora l'ultimo lotto di ogni fila (quello verso la circonvallazione) e' grande 17..19 quando ci sta (`citta.LOTTO_GRANDE`): una citta' murata ne ha uno grande in entrambe le misure per quadrante. Un lotto di almeno 16 x 17 senza mestiere diventa una casa a graticcio (`edifici.LOTTO_GRATICCIO`); se c'e' un mestiere resta una bottega.

**Aperta:** prova in gioco; la scheda va rivista da Gemini con il nuovo disegno.
