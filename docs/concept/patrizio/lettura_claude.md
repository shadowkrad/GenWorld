# Lettura indipendente di `concept.jpg` (Claude, 2026-11-14)

Letta senza guardare la scheda, poi confrontata. Dove la scheda e l'immagine non coincidono, vale l'immagine.

## Cosa si vede nell'immagine
1. **Due livelli di muro, non tre**: un piano terra aperto (loggiato) e un solo piano nobile; sopra, subito il tetto.
   Non c'e' un attico con finestrelle: sopra il piano nobile corre una cornice con **merlatura di pietra** e poi la falda.
2. **Piano terra = loggiato aperto**: pilastri quadrati di pietra chiara (circa 2 x 2 in pianta, alti 4), archi a tutto sesto
   in gradini di pietra fra un pilastro e l'altro, 4 campate sul fronte; la porta (doppio battente scuro) sta rientrata
   sotto la campata centrale. Lanterne appese dentro le arcate. Sopra gli archi, un cordolo di pietra scura.
3. **Piano nobile**: intonaco chiaro con fasce giallo-crema; **quattro balconcini separati** (tre sul fronte e uno
   sull'angolo), ognuno con ringhiera di ferro (`bars`) e fioriera con fiori; ogni balcone ha una finestra alta con
   **persiane scure** ai lati e una lanterna a parete accanto. Gli archi sopra le finestre sono a gradini di intonaco.
4. **Cornice e parapetto**: sopra il piano nobile una fascia crema, poi un parapetto a **merli** di pietra grigia che
   gira tutt'attorno.
5. **Tetto**: a padiglione, in ardesia scura, con la sommita' **piatta** coperta da lastre di **terracotta arancione**
   (non un colmo a lastre d'ardesia); due abbaini di **pietra** (non di legno) con finestrella, e un comignolo di legno
   con fumo.
6. **Fontana**: **sull'angolo sinistro** della piazza (non centrata sul portone), vasca bassa di pietra chiara con
   zampilli e una statua/pilastro; pavimento di lastre grige; due alberelli in vaso ai lati; aiuole fiorite.

## Dove la scheda dice un'altra cosa
| Punto | Immagine | Scheda (Gemini) |
|---|---|---|
| Piani | loggiato + piano nobile + tetto | 3 piani (il terzo e' un attico) |
| Piano terra | loggiato aperto ad archi, 4 campate | muratura bugnata con portico profondo 2 solo davanti |
| Balconi | 4 balconcini separati con fioriere e persiane | 1 balcone centrale lungo 3 |
| Parapetto | merli di pietra sopra il piano nobile | assente |
| Colmo | piatto, lastre di terracotta arancione | `slab deepslate_tile` |
| Abbaini | di pietra | tettuccio a due falde (materiale non detto) |
| Fontana | angolo sinistro, vasca bassa con statua | centrata sul portone, 3 blocchi davanti |

## Per Gemini
Confermi o correggi questa lettura? Per ogni punto in cui hai un dato che io non vedo (misure, blocchi), scrivilo.
Poi aggiorna `scheda.md` (stessa tabella, ma secondo l'immagine) e metti il ruolo "nome nel codice" accanto ai blocchi.
