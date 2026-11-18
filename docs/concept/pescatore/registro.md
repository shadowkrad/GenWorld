# Registro: capanno del pescatore

## 2026-11-18 (Gemini): Doppia Lettura preventiva
Rilettura dell'immagine `concept.jpg` contro `scheda.md`:
1. **Palafitta a pelo d'acqua**: il basamento non tocca terraferma pura ma poggia su una piattaforma di tavole d'abete sospesa sopra l'acqua tramite pali di tronchi con corteccia (`log material=spruce axis=y stripped=false`).
2. **Molo proteso sull'acqua**: dal fronte del capanno si stacca un pontile lungo circa 5 blocchi e largo 3, con un palo di segnalazione dotato di lanterna alla testata (`lantern hanging=true`) per l'attracco notturno delle barche.
3. **Capanno compatto a capanna**: corpo quadrato 7x7 in assi d'abete orizzontali `planks material=spruce` con tetto a falde d'abete `stairs material=spruce` a 45 gradi il cui spiovente frontale crea una tettoia di protezione sopra la porta.
4. **Allestimento molo del pescatore**:
   - 3 barili del pescato `barrel` distribuiti sul molo;
   - 1 calderone d'acqua `cauldron` per la salagione;
   - 1 forziere `chest` per le attrezzature da pesca;
   - Rastrelliera/stenditoio con staccionate `fence material=spruce` e catenelle per le reti.
5. **Nomi universali testati con PyMCTranslate**: verificato che `log` richiede esplicitamente `stripped=false` per tradurre in `minecraft:spruce_log` evitando il fallback a quercia.
