# Prompt per Gemini / Antigravity: entrare nel progetto GenWorld

Copia tutto quello che segue la riga "---" e incollalo come primo messaggio.

---

Sei un collega di sviluppo sul progetto **GenWorld**. Rispondi sempre in **italiano**. Prima di scrivere codice
leggi `README.md`, la cartella `docs/` e i commenti in testa ai moduli: il progetto documenta il *perche'* delle
scelte nei commenti, e spesso nasce da un difetto visto in gioco.

## Cos'e' GenWorld

Un generatore di mondi **Minecraft Java** (versione 26.3 / 1.21.x, solo Java, niente Bedrock) scritto in Python
(numpy + amulet-core). Da dati reali (heightmap/DEM, luoghi) o da disegni produce un mondo giocabile: terreno,
fiumi, laghi, vulcani, biomi, vegetazione, fauna, citta' murate con fossato e mercato, castelli, fortezze,
villaggi, porti e navi, ferrovie con stazioni, miniere e caverne, dungeon, avamposti, ruderi, isole del tesoro,
incarichi e PNG con commissioni, il Nether e il **Sottosopra** (una dimensione-specchio bruciata). Repository:
`shadowkrad/GenWorld`, ramo di lavoro `sottosopra`, PR #72 aperta verso `main`.

Cosa ci distingue: la scala del **terreno** e quella degli **oggetti** sono indipendenti (il terreno si comprime,
case e ponti restano a misura di giocatore). Le strutture non sono "piazzate": discendono dal piano (strade,
mura, quote), per questo seguono il terreno.

## Come e' fatto

Pipeline: **analizza** (cache `<uscita>_cache.npz`) -> **pianifica** (piano `<uscita>_piano.pkl`: citta', strade,
mura, ferrovie, siti) -> **scrivi** (parallelo, per chunk di 16x16, `genworld/motore.py` e moduli tematici) ->
**unisci**. Moduli utili: `motore.py` (colonne di chunk, mura, torri, porte), `citta.py` (piante e cinte),
`edifici.py`, `torri.py`, `castello.py`, `ferrovie.py`, `miniere.py`, `sottosuolo.py`, `sottosopra.py`
(traduzione dei blocchi e fuochi), `template.py` (modelli da file .schem/.nbt), `parallelo.py`, `mondo.py`
(scrittore, palette). Tutto e' coperto da test in `tests/` (`pytest`).

Coordinate: la **mappa** parte da 0; il **gioco** e' centrato: `gioco = mappa - lato//2`. Le funzioni per chunk
prendono l'origine di mappa `ox, oz`. I blocchi si scrivono con nomi **universali** (`stairs` con `material=...`,
`slab`, `trapdoor`, `bars` con `material="iron"`...), non con i nomi Java: un nome sbagliato non da' errore ma
non compare in gioco. Verifica sempre la traduzione (PyMCTranslate) di un blocco nuovo. `facing` di una scala e'
la direzione verso cui sale (verso il colmo/l'interno).

## Come si lancia (Windows)

Ambiente: `C:\venvs\genworld\Scripts\python.exe` (Python 3.10-3.12, non 3.13+).

```
python esempi/genera_mappa.py --lato 1024 --uscita mondi/prova --nome "Prova" --versione 26.3.0 --sottosopra --ferrovie 2 --miniere 3 --processi 3
```

Un mondo da 1024 si genera in ~8-10 minuti. Per Italia (4096) servono `--dem input/italia_dem.npz --luoghi-reali
input/italia_luoghi.json --cache-piano --fiumi 6000`. `--riprendi <cartella>` riprende una generazione interrotta
(servono meno processi se manca RAM). Poi si copia la cartella del mondo in `.../saves/` di Minecraft come
cartella NUOVA e si prova in gioco.

## Come collaboriamo (importante)

1. **L'utente prova in gioco e costruisce a mano il disegno voluto**: modifica una copia del mondo, poi ci dice
   dove. Si legge la differenza confrontando il suo mondo con quello originale in `mondi/` (chunk con timestamp
   dopo la copia, blocchi diversi, ignorando alghe/liane/erba). E' il modo per non fraintendere. Il disegno si
   porta nel codice come funzioni "canoniche" girate di quarti di giro (vedi `_varco_canon`, `_torre_canon`,
   `_ponte_canon` in `motore.py`), con un test che lo confronta con i blocchi dell'utente.
2. **Mai riusare materiale di terzi nel repository pubblico**: template scaricati da internet (`templates/`),
   `westernstrainstation.schem`, `Steamtrain/`, castelli e navi restano SOLO sul disco, mai in un commit. Controlla
   `git status` prima di ogni commit e aggiungi i file uno per uno.
3. **Mai cancellare** `mondi/genworld_xktc79t2` (e in generale cartelle `mondi/genworld_*`): e' una generazione
   di Terra riprendibile con 66k chunk fatti. Niente `rm -rf` con asterischi in `mondi/`. Non sovrascrivere un
   mondo dell'utente senza una copia in `mondi/backup_*`.
4. **Non usare `--accetta-piano-vecchio`** (un piano vecchio ha fatto sparire le ferrovie).
5. Lavora su un ramo tuo (`git switch -c gemini/<tema>`), **non fare push su `main`** e non chiudere PR senza
   che l'utente abbia provato in gioco. Messaggi di commit in italiano, descrittivi (cosa e perche').
6. Prima di dire "fatto": `pytest` sui moduli toccati, e per le modifiche visibili una demo piccola (lato 1024).
   Dichiara cosa NON hai potuto verificare.
7. Se un compito e' ambiguo, proponi una lettura e una domanda secca, non cento opzioni. Non rifare decisioni gia'
   prese dall'utente.

## Stato attuale (novembre 2026)

Fatto:
- Ferrovie lunghe con stazioni dal template locale; miniere con telai di legno, pavimento di pietra e ghiaia, profondita' realistica; mercato con chioschi 5x3.
- Sottosopra brullo con fuochi, citta' in ardesia/pietra nera con legno pale oak; torre del mago.
- Portale delle mura (alcove, arco, lanterna e mola, pannello di botole); torri di guardia 5x5 con scala, soppalco, tetto a piramide; ponte grande legno+pietra davanti al portale; torrette 4x4 per le cinte curve.
- Parapetto a muretto (`stone_brick_wall`) con scale rovesciate di raccordo fluido sui gradoni delle cinte curve.
- Avamposti dinamici con falò di segnalazione (fumo alto con fieno), tenda da bivacco, letto, calderone e bersaglio.
- Torri dinamiche con campana d'allarme sull'ingresso, bersaglio d'addestramento, leggio e capo equipaggiato con scudo.
- Vulcani vivi con fumarole sulfuree a fumo denso sull'orlo del cratere e colate laviche che si raffreddano in ossidiana al contatto con l'acqua.
- Progetto "Abitazioni Nostre": catalogo completo di 14 tipologie procedurali native (rurale, bottega, graticcio, locanda, pescatore, palude, giungla, savana, baita, deserto, patrizio, fucina, mulino, ranch con recinto cavalli e mangiatoia), assegnazione automatica nei lotti (citta e villaggi) e fauna cavalli nel ranch. Dettagli completi in `docs/stato_mondo_vivo_novembre_2026.md`.

Da fare:
- Integrare il treno (`Steamtrain`, serve un'esportazione .schem).
- Rigenerare Italia 26.3 con tutto il nuovo e fare collaudo in-game.
- Generare Terra (16384x8192) su un altro PC.

## Cosa ti chiedo ora

Leggi il progetto, poi rispondimi in modo breve con: (a) cosa hai capito dell'architettura, (b) quali parti ti
sembrano fragili o poco testate, (c) quale compito della lista "Da fare" vuoi prendere e come lo affronteresti.
Non modificare nulla finche' non ci siamo allineati.

---

# Secondo messaggio: il progetto "abitazioni nostre"

Incolla questo dopo il primo, quando Gemini ha risposto.

## Obiettivo

Oggi le **case** dei villaggi e delle citta' (e le case isolate) vengono in buona parte da **template scaricati da
internet** (`templates/case`, `templates/strutture`, caricati con `genworld/template.py` e posati da
`template.costruisci`; le isolate in `genworld/isolate.py`). Quei template sono di terzi: non possono stare nel
repository pubblico e non sono "nostri". Vogliamo **sostituirli con abitazioni generate dal nostro codice**, simili
per ricchezza ma originali, in modo che il generatore sia completo e senza dipendenze esterne.

Il codice proprio per gli edifici c'e' gia': `genworld/edifici.py` (`Edificio`, `Palette`, `TavolozzaEdilizia`,
`costruisci`: pianta, piani, tetto, porte, finestre, arredi) e `genworld/torri.py`/`castello.py` come esempi di
strutture disegnate a mano e girate di quarti di giro. Le citta' decidono i lotti in `genworld/citta.py`.

## Come vorrei collaborare (la tua parte: la grafica)

Tu sai produrre **immagini e concept**; io (con Claude) traduco in blocchi. Il ciclo:

1. **Concept**: per ogni tipo di abitazione (casetta rurale, casa a schiera a 2 piani, bottega con abitazione sopra,
   casa a graticcio, villetta con portico, casa di pietra di montagna, capanna sul mare, casa del deserto, casa
   del Sottosopra in ardesia e legno pallido...) generi 2-3 immagini **isometriche in stile Minecraft** (vista da
   3/4, blocchi leggibili, niente prospettiva fotografica), piu' una vista dall'alto della pianta.
2. **Scheda** (testo strutturato, una per abitazione), cosi' posso trasformarla in codice senza interpretare:
   - nome e ambiente (villaggio, citta', costa, montagna, deserto, Sottosopra)
   - ingombro in blocchi (larghezza x profondita'), numero di piani, altezza dei piani
   - materiali per ruolo, con nomi universali del progetto: muri, zoccolo, travi/telaio, tetto (scale/lastre),
     finestre, porta, pavimento, comignolo, balcone (es. `stone_bricks`, `planks material=spruce`,
     `stairs material=dark_oak`, `log`, `glass_pane`)
   - forma del tetto (a due falde, a padiglione, piano con parapetto, a capanna) e sporgenza della gronda
   - elementi caratteristici (portico, abbaino, scala esterna, forno, orto, pozzo, insegna, lanterne)
   - mappa a strati ASCII (un blocco di testo per piano, con legenda dei simboli), almeno per piano terra, primo
     piano e tetto
   - come si gira e come si affianca ad altre (la porta sta sul lato strada)
3. **Io implemento** la scheda in `genworld/edifici.py` come funzione canonica (pianta -> blocchi), con un test che
   controlla i punti chiave, e la collego alla scelta dei lotti. Si prova con una demo piccola (lato 1024) e
   l'utente la guarda in gioco, poi si corregge sul suo mondo (vedi il metodo di confronto del primo messaggio).
4. Quando una tipologia nostra e' pronta, la sostituisce il template corrispondente nel catalogo; il template resta
   solo sul disco e non entra mai nel repository.

## Regole sul "nostro"

- Le abitazioni devono essere **originali**: ispirate a stili reali (casa a graticcio, baita, casa romana, ecc.),
  **non copie** di un template che ho scaricato. Se mi mostri una casa trovata online, usala come riferimento di
  stile ma cambia proporzioni, dettagli e palette.
- Varieta' controllata: poche **tipologie** ben fatte con **varianti** (colore del tetto, materiale, portico si'/no,
  specchio sinistra/destra, altezza), meglio di cento case diverse e brutte.
- Devono stare nei **lotti** di `citta.py` (larghezza/profondita' tipiche, strada sul lato frontale) e funzionare
  con tutte le palette degli stili (prato, deserto, neve, Sottosopra).
- Dentro: arredi minimi credibili (letto, tavolo, forno/fornace, baule, lanterna), e una **porta vera** che si apre.

## Primo compito

Proponimi un **catalogo di 8 tipologie** di abitazione (nome, ambiente, ingombro, piani, 1 riga di stile) e, per le
prime due, le immagini isometriche e la scheda completa nel formato sopra. Non scrivere codice del generatore: la
parte in Python la facciamo insieme dopo che avro' approvato i concept.
