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
