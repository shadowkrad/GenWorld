# Registro: castello in rovina

| Data | Chi | Cosa | Stato rispetto al concept |
|---|---|---|---|
| 2026-11-23 | Gemini | Apertura scheda tecnica quantitativa Metodo v3 (`scheda.md`) con layout completo di superficie (cinta 39x39 `K=19`, altezza 8, brecce, portale sfondato, maschio sventrato 15x15 con trono del capo a quota `ys+1`) e dell'intero reticolo sotterraneo della cripta a profondità 14 blocchi (`yf = ys - 14`, asse `VC = -5`) articolata sulle 6 sale canoniche di `genworld/castello.py`: anticamera sarcofagi, corridoio trappole con fili e distributori, fossa/baratro con punte, camera dello spawner, prigioni con celle in sbarre di ferro, e caveau del tesoro finale con forziere aureo. | **aperta per Claude** |
| 2026-11-24 | Gemini | Generato e posizionato render isometrico 3D `concept.jpg`: vista d'insieme del castello in rovina con cinta 39x39 sbrecciata, torri crollate, vegetazione infestante e maschio 15x15 sventrato. In arrivo lo spaccato `interno.jpg` della cripta. | **concept.jpg presente** |

## Note per Claude (costruzione, arredi e verifiche)
1. **Piena rispondenza geometrica con `genworld/castello.py`:**
   - La cinta ha mezzo lato `K = 19` (39 x 39 totale), con altezza `ALTEZZA_MURA = 8` e crolli distribuiti con noise;
   - Le 4 torri angolari sono semidiroccate con profili spezzati;
   - Il Maschio centrale 15x15 (`CENTRO_MASCHIO = -6`, `MEZZO_MASCHIO = 7`) ospita il trono sopraelevato a `(CENTRO_MASCHIO - 4, 0, ys + 1)` e la scala d'imbocco alla cripta;
   - La Cripta sotterranea a quota `ys - 14` segue rigorosamente gli intervalli `(u0, u1)` lungo l'asse `VC = -5`:
     * Anticamera a `(4, 12)`
     * Trappole a `(13, 28)` con distributori a `STAZIONI_FILO = (17, 24)`
     * Fossa a `(29, 39)` con vuoto a `(32, 36)`
     * Spawner a `(40, 48)`
     * Celle carcerarie a `(49, 63)`
     * Caveau del tesoro a `(64, 72)` con forziere "tesoro".
2. **Palette e atmosfera:**
   - Prevalenza di mattoni crepati e muschiosi, ciottoli, ragnatele e lanterne delle anime bluastre.

## Controllo di Claude, 2026-11-23
Le quote della scheda coincidono con `castello.py`: `K = 19`, mura 8, maschio `-6` / mezzo 7, profondita' 14, asse `VC = -5`, le sei stanze della cripta
(`U_ANTICAMERA`, `U_TRAPPOLA`, `U_FOSSA`, `U_SPAWNER`, `U_PRIGIONI`, `U_CAVEAU`), i fili a 17 e 24, la fossa a 32-36. Il codice ha anche
tombe, ossa e il pozzo spezzato con il forziere in fondo.
**Non verificabile ancora:** non ci sono immagini, quindi la fedelta' visiva resta **in attesa** (regola: l'immagine e' il contratto).
Da controllare appena arrivano: scala a chiocciola (nel codice la scala e' la rampa del maschio), `soul_torch`/`redstone_torch` e urne nel caveau
(oggi `soul_lantern`), blocchi d'oro e `raw_gold_block`. Stato: **in attesa delle immagini**.

## Confronto di Claude con concept.jpg e interno.jpg, 2026-11-24
Castello agganciato al viewer (`esporta_castello` in `strumenti/esporta_struttura.py`, voce "Castello in rovina"; 107 x 41 x 53, 17.166 blocchi). Visto nel viewer: cinta con brecce, muschio, erba, macerie e maschio sventrato **ci sono**; non ho ancora confrontato punto per punto torri e maschio.
**Differenze certe (conteggio dei blocchi esportati contro le immagini):**
- nessun vetro: l'immagine ha finestre e vetrate blu nel maschio (0 `glass`/`glass_pane` nel codice);
- nessuno stendardo (0 `banner`) ne' bracieri/torce (solo 2 `campfire`, 12 `soul_lantern`): l'immagine ha stendardi ai lati del trono e bracieri accesi;
- nessun blocco d'oro ne' di smeraldo nel caveau: l'immagine ha una catasta verde e oro (nel codice ci sono 9 `chest`);
- nessuna impalcatura di legno accanto alla torre ovest;
- sarcofagi neri nell'anticamera: solo 11 `blackstone` (da verificare se formano le casse).
Per la regola "l'immagine e' il contratto" queste sono da aggiungere al codice: **aperta** (non fatta in questo giro).

## Correzioni di Claude dal concept, 2026-11-24 (dopo il confronto)
Fatte in `genworld/castello.py` e bloccate da `TestDalConcept` in `tests/test_castello.py`: vetrate blu (`stained_glass_pane`) nelle pareti laterali del maschio a due quote, due stendardi blu e due torce ai lati del trono, due bracieri accesi sul rialzo, cataste di `gold_block`/`emerald_block` contro le pareti del caveau, due sarcofagi di `blackstone` (5 x 1 x 2) nell'anticamera, impalcatura di steccato e lastre d'abete addossata alla cinta nord.
Scelte mie dove l'immagine non da' la posizione esatta: l'impalcatura sta a nord (nell'immagine e' vicino alla torre ovest), le cataste sono lontane dai punti dove nascono le guardie. **Resta aperto:** confronto fine dell'interno del maschio (scala, solai), le ragnatele restano al posto degli stendardi dove gia' c'erano. Test del castello e di `test_concept`: 124 passati.

## Arricchimenti di Claude, 2026-11-27
Due forzieri in piu' (11 in tutto, `forzieri_locali()[9:11]`): fra le macerie della torre di nord-est (con un blocco di ciottoli muschiosi accanto, resta aperto) e un secondo dietro il trono; nelle celle dei prigionieri barile, vaso antico, teschio e catena dal soffitto. Densita' +30% (`celle_per` 900 000 -> 690 000).
