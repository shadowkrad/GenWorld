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

## 2026-11-18 sera (Claude): implementazione `_costruisci_pescatore`

Lettura indipendente dell'immagine (prima della scheda): capanno di assi scure su una **piattaforma di tavole retta da
grossi pali di tronco quadrati** che escono dall'acqua e salgono sopra il tavolato; **striscia di piattaforma davanti** con
barili, baule e calderone; un **molo largo** con ringhiera di staccionata che porta alla riva; tetto a capanna di scale con
colmo di lastre; reti stese sul tetto, pesci appesi a una corda, una barchetta ormeggiata, una lanterna su un palo alla
riva. Le misure di Gemini coincidono (capanno 7 x 7, molo largo 3 camminabili, barili, baule, calderone, lanterna).
**Fatto**: lotto 9 x 13; capanno 7 x 7 in fondo con la sua palette (porta sotto la testata come nella baita);
tavolato a base - 1 su piattaforma 9 x 9 e molo 5 x 4; 11 pali di tronco dal fondale fin sopra il tavolato; ringhiera di
`fence spruce` sui lati e ai bordi del molo; palo di testa alto 3 con lanterna in cima; 3 barili (2 in piedi, 1 coricato),
baule e calderone con acqua sulla striscia davanti. Test in `tests/test_concept.py`.
Il visualizzatore ora mostra il capanno su un laghetto (modifica a `esporta_struttura.py`).

### Cosa NON coincide ancora
1. **Barchetta ormeggiata**, **reti sul tetto**, **pesci appesi a una corda**, **ragnatela di corda** accanto alla porta: non fatti.
2. **Scalinata** fra molo e piattaforma (nel concept sono 3 gradini larghi): qui il molo arriva a filo del tavolato.
3. **Controventi a X** fra i pali sotto la piattaforma: non fatti.
4. **Cappelli dei pali** (blocchi quadrati piu' larghi in cima): qui pali lisci.
5. **Molo ad L**: nel concept il molo fa una curva verso la riva; qui e' dritto.
6. **Tettoia sopra la porta** (la falda frontale che si allunga di 1-2 blocchi): non fatta.
7. **Lampione sulla riva** (palo con lanterna): non fatto.

