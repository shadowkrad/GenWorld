# Stato di Sviluppo - Mondo Vivo e Abitazioni Nostre (Novembre 2026)

Documento di handoff e allineamento per lo sviluppo di GenWorld.  
**Ramo di lavoro attivo**: `gemini/mondo-vivo`  
**Test suite**: 240/240 superati (`tests/test_edifici.py`, `tests/test_avamposti.py`, `tests/test_torri.py`, `tests/test_vulcani.py`, `tests/test_citta.py`, `tests/test_fauna.py`).

---

## 1. Abitazioni Nostre: Catalogo delle 14 Tipologie Procedurali Native

Per eliminare la dipendenza dai template terzi di `templates/` e disporre di strutture proprietarie originali, il modulo `genworld/edifici.py` è stato potenziato con 14 tipologie native procedurali:

| Tipologia | Nome | Ambiente / Bioma | Caratteristiche Distintive |
|---|---|---|---|
| 1. `rurale` | Casetta Rurale | Pianura / Villaggio | Rustica a falde, travi a vista, orticello e camino. |
| 2. `bottega` | Bottega Artigiana | Città / Borghi | Piano terra commerciale con vetrina, bancone e cassa; alloggio al 1° piano. |
| 3. `graticcio` | Casa a Graticcio | Città medievali | Telaio a traliccio in travi scure, intonaco bianco e 1° piano aggettante. |
| 4. `locanda` | Locanda con Alloggi | Borghi / Snodi viari | Ampia sala comune, tavoli, bancone mescita, camere da letto al piano superiore. |
| 5. `pescatore` | Capanna del Pescatore | Coste / Fiumi | Banchina in legno, passerella a palafitta sull'acqua, essiccatoio, barili. |
| 6. `palude` | Palafitta di Palude | Paludi / Acquitrini | Fondazioni su pali di legno e fango, terrazzino su pelo d'acqua, canne. |
| 7. `giungla` | Rifugio della Giungla | Giungla tropicale | Architettura aperta in bambù e legno tropicale, tetto a padiglione, pergolati fioriti. |
| 8. `savana` | Dimora della Savana | Savana / Altipiani | Legno d'acacia e terracotta, terrazza panoramica piatta per osservazione. |
| 9. `baita` | Baita Montana | Montagna / Taiga / Neve | Zoccolo massiccio in pietra, pareti in abete, tetto spiovente anti-neve con camino. |
| 10. `deserto` | Casa del Deserto | Deserto / Mesa | Mattoni di arenaria e terracotta, patio ombreggiato, tetto piano con parapetto. |
| 11. `patrizio` | Palazzo Patrizio | Città (Lotti nobili) | Imponente dimora su 3 piani, facciata simmetrica, balconata d'onore, biblioteca. |
| 12. `fucina` | Fucina del Fabbro | Città / Villaggi | Cappa in mattoni, focolare con lava, altoforno (`blast_furnace`), incudine (`anvil`), mola (`grindstone`). |
| 13. `mulino` | Mulino a Vento | Campagna / Campi coltivati | Torre ottagonale/verticale, grande pala eolica a croce girevole, macina a terra. |
| 14. `ranch` | Tenuta Rustica con Ranch | Pianure aperte / Campagna | Casa rustica con ampio recinto esterno in staccionata (`fence`), mangiatoia (`hay_block`), abbeveratoio ad acqua (`water`). Spawning automatico di 1-2 cavalli all'interno tramite `genworld/fauna.py`. |

### Integrazione nei Lotti e nella Generazione
* **`genworld/edifici.py:scegli_tipologia(...)`**: funzione euristica che seleziona dinamicamente la tipologia ottimale in base al mestiere assegnato all'edificio (es. `fabbro` -> `fucina`, `pescatore` -> `pescatore`, `oste`/`locandiere` -> `locanda`), alla classe sociale (`nobile` -> `patrizio`), al bioma di appartenenza (`savana`, `giungla`, `palude`, `deserto`, `neve`), alle dimensioni del lotto e al contesto (cittadino vs rurale).
* **`genworld/citta.py` & `genworld/insediamenti.py`**: integrano la chiamata a `scegli_tipologia` nella pianificazione dei lotti, garantendo un'assegnazione coerente e non più casuale o limitata a un unico modello.
* **`genworld/fauna.py:per_ranch(edifici)`**: scansiona gli edifici di tipo `ranch` e popola il relativo recinto con cavalli, collegata al motore in `motore._fauna`.
* **Dimensione Sottosopra**: le tipologie sono universali. La pipeline procedurale del Sottosopra applica la conversione dei materiali in ardesia, legno pallido marcito e fuochi d'anima in modo speculare, preservando geometrie e arredi senza bisogno di duplicare le classi edilizie.

---

## 2. Avamposti e Bivacchi Dinamici (`genworld/avamposti.py`)

* **Falò di Segnalazione**:
  * Il falò centrale dell'accampamento usa `signal_fire="true"` con una balla di fieno (`hay_block`) posta a quota `base - 1`. La colonna di fumo denso sale fino a 25-30 blocchi di altezza, rendendo l'avamposto visibile e navigabile da grande distanza.
* **Tenda da Bivacco**:
  * Struttura a volta in lana e tappeti colorati sopra la cassa dei rifornimenti, con un letto da campo (`letto`, `letto_piedi`) per simulare un rifugio abitato.
* **Dettagli Ambientali**:
  * Calderone da campo per le razioni, bersaglio d'allenamento (`target`) e ceppo di spacco per la legna.

---

## 3. Torri delle Missioni Dinamiche (`genworld/torri.py`)

* **Campana d'Allarme (`bell`)**:
  * Posizionata sull'architrave dell'ingresso principale con affaccio esterno verso il percorso di ronda.
* **Zona Addestramento**:
  * Bersaglio da tiro con l'arco (`target`) con balla di fieno addossata lungo il sentiero esterno alla torre.
* **Sala Comando**:
  * Leggio con libro degli ordini aperto (`has_book="true"`).
* **Boss/Capo Torre**:
  * Equipaggiato con scudo da combattimento (`shield`) nella mano secondaria (`offhand`) per aumentare la sfida e la credibilità visiva.

---

## 4. Vulcani e Raffreddamento Lavico (`genworld/vulcani.py`, `genworld/pietre.py`, `genworld/motore.py`)

* **Fumarole del Cratere**:
  * Sfiati vulcanici attivi posizionati sull'orlo e all'interno della caldera con fumo denso (`campfire signal_fire="true"` + fieno sottostante) e screziature geologiche in `crying_obsidian`.
* **Raffreddamento Termico a Contatto**:
  * In `genworld/motore.py:_colate`, quando la lava incontra l'acqua naturale (`cls_c == M.ACQUA`), l'impatto termico raffredda la colata trasformando immediatamente il blocco in `obsidian`.
* **Stabilità Numerica**:
  * Risolto il `RuntimeWarning` di overflow/invalid value nei calcoli esponenziali dei gradienti ripidi tramite `np.clip` preventivo.

---

## 5. Cinte Curve e Torretta 4x4 (`genworld/cinte.py`, `genworld/ponti.py`)

* **Parapetto Continuo**:
  * Sostituzione delle staccionate con muretto continuo in mattoni di pietra (`stone_brick_wall`).
  * Scale rovesciate (`stairs`) posizionate nei nodi di raccordo diagonale e sui cambi di quota, garantendo continuità estetica e assenza di discontinuità visive.
* **Torretta 4x4**:
  * Corpo cavo accessibile, scala a pioli, botola, soppalco in legno e copertura a piramide.

---

## 6. Storico Commit su Branch `gemini/mondo-vivo`

```
00ea62e Texture procedurali 16x16 pixel-art stile Minecraft nel 3D Viewer e fix slider sezione verticale
a4d697f Portico rurale ampio e accessibile senza ostacoli davanti alla porta, tettoia continua e facciata pulita
38d0e24 Fix orientamento e adesione botole attorno al camino e alle persiane
12f28ec Camino con botole aperte attorno al campfire, orientamento facciata e finestre rurale fedeli al concept
5344333 Riprogettazione casetta rurale fedele al concept art, mulino a pale rotanti e tenda avamposto
d327bb7 Correzione orientamento scale tetto e rendering gradini nel 3D viewer
ba2fea2 3D Voxel Viewer interattivo e rifinitura parapetto cinta
fba33c8 Coordinate mondo vivo
83fde59 Integrazione motore abitazioni native
8665739 Documentazione stato mondo vivo
e076c0b gitignore: ignora terra16k_dem.npz
ea5bf2a Integrazione organica: assegnazione dinamica delle 14 tipologie (citta/villaggi), spawning cavalli nel ranch e raffreddamento lavico su acqua
175875f Abitazioni Nostre: catalogo di 14 tipologie procedurali native con allestimenti tematici e stili di bioma
5b03ea0 Vulcani: fumarole attive con fumo denso (campfire/fieno) sull'orlo del cratere e fix warning gradiente
2366419 Migliorie dinamiche: bivacco con tenda e falò di segnalazione (avamposti); campana, bersaglio e scudo per le torri con capo
8b08bc5 Cinte curve: parapetto a muretto continuo (stone_brick_wall) con scale rovesciate di raccordo sui gradoni diagonali
a99639e Ponte nuovo e torre 4x4 per cinte curve
```

---

## 7. Linee Guida per Claude e Prossimi Passi

1. **Test Suite di Riferimento**:
   ```bash
   C:\venvs\genworld\Scripts\python.exe -m pytest tests/test_edifici.py tests/test_avamposti.py tests/test_torri.py tests/test_vulcani.py tests/test_citta.py tests/test_fauna.py
   ```
2. **Generazione Mappa di Prova (1024x1024)**:
   ```bash
   C:\venvs\genworld\Scripts\python.exe esempi/genera_mappa.py --lato 1024 --uscita mondi/prova --nome "Prova" --versione 26.3.0 --sottosopra --ferrovie 2 --miniere 3 --processi 3
   ```
3. **Cosa Verificare in Gioco**:
   * Villaggi e città: presenza delle nuove tipologie (ranch con cavalli nel recinto, mulini con pale a croce, fucine con incudine e altoforno, palazzi patrizi a 3 piani).
   * Avamposti: fumo alto del falò di segnalazione, tenda da bivacco e calderone.
   * Torri: campana sull'ingresso, bersaglio d'addestramento e capo scudato.
   * Vulcani: fumarole sulfuree attive e colate di lava che diventano ossidiana a contatto con i corsi d'acqua.
   * Cinte curve: continuità dei parapetti in `stone_brick_wall` con scale rovesciate di raccordo sui gradoni.

---

## 8. Mondo Generato per Collaudo: `mondi/mondo_vivo`

Generato con successo mondo completo da 1024x1024 (4096 chunk in 287s) con 100% abitazioni procedurali native (`--templates=`):

### Punti Chiave da Visitare in Gioco (`/tp @s X Y Z`):
* **Città Murate (Cinte Curve + Nuove Tipologie Edilizie)**:
  * **Granvalle**: `/tp @s 261 75 -326` (mura tonde, palazzi patrizi, botteghe, graticcio, fucine)
  * **Villabianca**: `/tp @s -143 75 169` (mura tonde)
  * **Rivabella**: `/tp @s 325 75 -130` (mura tonde, porto, pescatore)
  * **Pietrafonda**: `/tp @s 197 75 322` (mura ovali, ranch con cavalli nel recinto)
  * **Valdargento**: `/tp @s 445 75 275` (mura ovali)
* **Vulcani Attivi (Fumarole solforose + Ossidiana su acqua)**:
  * **Cratere Vulcano Est**: `/tp @s 131 140 -255`
  * **Cratere Vulcano Ovest**: `/tp @s -219 140 -150`
* **Torri Dinamiche (Campana, Bersaglio, Boss Scudato, Leggio)**:
  * **Torre di Brenna Mano di Ferro**: `/tp @s -128 72 -57`
  * **Torre del Mago Ottavian Cenere**: `/tp @s 44 72 -233`
  * **Torre di Hilda Cuordipietra**: `/tp @s 17 82 108`
  * **Torre di Ivor il Custode**: `/tp @s -180 75 -327`
* **Avamposti & Bivacchi Dinamici (Fumo alto, tenda e calderone)**:
  * **Accampamento delle Ceneri**: `/tp @s 4 82 -206`
  * **Accampamento del Lupo**: `/tp @s 446 70 -207`
  * **Bivacco dell'Esule**: `/tp @s 496 82 324`
  * **Campo dei Predoni**: `/tp @s 185 75 -324`
* **Mulini a Vento con Pale a Croce**:
  * **Mulino Alto**: `/tp @s 113 75 -189`
  * **Mulino del Vento**: `/tp @s 79 82 311`
  * **Mulino della Piana**: `/tp @s -301 82 145`

