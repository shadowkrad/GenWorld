# Schema tecnico: citta', villaggi e campagna

Letto dal codice il 2026-12-31 (`genworld/motore.py::pianifica`, `genworld/citta.py`, `genworld/edifici.py`).

## 1. Ordine di generazione (tutta la mappa, prima di scrivere i chunk)

1. Scelta dei siti: le citta' vere (nel loro punto); quelle automatiche si spengono con "solo citta' reali".
2. **Citta' e villaggi** (`citta.pianifica`): terreno spianato, strade interne, lotti, case, mura, banchi.
   Subito dopo, le palafitte del pescatore sulle rive di laghi e fiumi larghi (`capanni.py`).
3. Campi, poderi e frutteti attorno agli abitati.
4. Strade e ponti fra un abitato e l'altro (partono dai quattro punti fuori dalle porte).
   Attorno a case, mura e palafitte costano carissimo: una strada di campagna non taglia piu' dentro un abitato.
5. Caverne, miniere, dungeon, castelli in rovina, fortezze, torri, accampamenti, cimiteri, portali.
   Castelli e fortezze cercano prima un posto piatto, poi una collina dolce da spianare (`pianori.py`).
6. Arredi urbani, case isolate (solo da template), monumenti, porti.
7. Vegetazione e fauna.
8. Isole, ferrovia e stazioni, luoghi da scoprire (mulino a vento, fattoria, maniero, santuario...).
9. Nomi, pericolo dei luoghi, storie, Varco, incarichi, cartelli, libri, mappe e premi (sezione "Avventure").

## 2. Citta' murata e villaggio: la stessa pianta

|                       | Citta' murata                        | Villaggio (senza mura)          |
|-----------------------|--------------------------------------|---------------------------------|
| Mezzo lato            | 52, 44 o 36                          | 38, 30, 24 o 20                 |
| Quando                | sito con raggio >= 30, se ci sta     | se la cinta non trova posto     |
| Cinta                 | 3 di spessore, torri, 4 porte        | no                              |
| Fosso e ponti         | 3 di larghezza, 3 di profondita'     | no                              |
| Circonvallazione      | si'                                  | no                              |
| Banchi in piazza      | 4 (2 nella piu' piccola)             | 2 (nessuno sotto 30)            |
| Scelta delle case     | **identica**                         | **identica**                    |

```text
            porta nord
   +-----------||-----------+   fosso, poi cinta (3)
   |  circonvallazione      |
   |  [casa][casa]||[casa]  |   prima le case lungo le strade: gli assi
   |  [casa] orto ||  [casa]|   e la circonvallazione
   |  [casa]    (PIAZZA)    |
   ====porta====  fontana ====porta====   assi larghi 3
   |  [casa]    ( banchi )  |
   |  [casa] orto ||  [casa]|   poi quelle dentro gli isolati, col vialetto;
   |  [casa][casa]||[casa]  |   nel resto giardini, orti e recinti
   +-----------||-----------+
            porta sud
```

* Il terreno si adatta alla pianta: piana alla quota mediana, fiumi interrati, scarpate 1 su 2 all'esterno.
* Forma: quadrato, rettangolo, ovale o tondo (opzione `forme_citta`).
* **Le case (dal 2026-12-13, regola di Alessio):** non si tagliano piu' i lotti per poi scegliere la casa. Si sceglie
  la casa e le si trova posto lungo gli assi e, con le mura, lungo la circonvallazione. Ognuna prenota **tutto** il
  suo ingombro, misurato costruendola a secco (`ingombri.margini`): tetto, scuri, pozzo, bancarella, orto. Se non
  entra, in quel posto non si mette. Fra due ingombri restano almeno 2 blocchi.
* **Rotazione:** a ogni posto si prova prima la casa usata meno in quell'abitato; a parita', i negozi verso la piazza e
  le abitazioni in periferia, poi la casa meno vista in tutto il mondo (`citta.lotti`).
* **Dentro gli isolati:** finito il fronte delle strade si aggiungono case nello spazio rimasto, finche' le case non
  occupano il 50% (citta') o il 40% (villaggio). Un vialetto porta da ogni porta alla strada.
* **Sei prove:** ogni abitato si dispone sei volte e si tiene la disposizione piu' piena e piu' varia.
* **Piazza:** nessun ingombro entro il raggio del lastricato + 4, ne' a meno di 3 dai banchi.
* **Spazio avanzato:** giardini, orti, recinti e piazzette.
* Piani: 2 al centro, 1 in periferia (contano solo per le case parametriche).

## 3. Quali case (`citta.case_possibili`)

| Abitato                 | Case in rotazione                                                                                   |
|-------------------------|-----------------------------------------------------------------------------------------------------|
| Citta' murata           | bottega, fucina, fornaio, locanda (1), palazzo patrizio (1), graticcio grande (2), casa a graticcio |
| Villaggio senza mura    | come sopra senza il palazzo, piu' mulino (1), ranch (1), casetta rurale                             |
| Savana, giungla, palude | le case di sopra piu' quella del bioma, tre volte per giro                                          |
| Montagna o neve         | baita (due volte per giro), piccola baita, fucina, fornaio, bottega, locanda (1), casa a graticcio  |
| Deserto                 | fucina, riad, piccola dimora; il suolo resta sabbia                                                 |

Il bioma e' quello che copre almeno un terzo dell'abitato; senza mappa dei biomi decide il terreno che c'era prima di
spianare. Fino al 2026-12-31 baite e case del deserto non uscivano mai: si guardava il terreno gia' spianato.
Fra parentesi quante al massimo per abitato. In un villaggio piccolo non tutti i tipi ci stanno.
Fuori dalle mura non si costruiscono case: ci sono campi, strade, accampamenti, luoghi e ferrovia.

## 4. Note

* `insediamenti.pianifica` (il vecchio villaggio a griglia) non e' chiamato dal generatore: lo usano solo i test.
  `edifici.scegli_tipologia` non decide piu' le case delle citta'.
* Prima della regola nuova, su 335 coppie di case vicine in 12 citta' della v6, 88 si toccavano o si compenetravano e
  39 avevano un passaggio di un blocco.

## 5. Italia v7 (generata il 2026-12-31)

143 abitati: 83 con le mura, 60 senza. 1919 case di 14 tipi: 438 del fornaio, 407 a graticcio, 281 fucine,
214 botteghe, 106 locande, 89 baite, 79 palafitte, 71 palazzi patrizi, 64 della savana, 61 rurali, 44 ranch, 37 mulini,
18 di pescatori, 10 della giungla. La casa del deserto non compare: nel mondo non c'e'
deserto, solo 61 chunk su 65536 di terre aride.
Abitati poco pieni: Siracusa, Belluno, Orvieto, Vieste. Collaudo del piano senza difetti; `verifica_avventure.py`
sul mondo scritto: tutto a posto. Tempo di scrittura: 1 ora e 51 minuti con 3 processi, Sottosopra compreso.

Mai provati in gioco: apertura del Varco con l'Occhio del Re, arrivo da Vecna, Porta dell'Alba.

### La v6, per confronto (2026-12-02)

143 abitati: 83 con le mura, 60 senza. 2260 case: 1151 a graticcio, 869 botteghe, 239 fucine, 1 palazzo patrizio.
La v6 e' precedente ai disegni rifatti dal 5 dicembre in poi (graticcio, locanda, stazione, baita, riad, mulino,
palazzo, fornaio): li' si vedono ancora le versioni di prima.

## Avventure

Tutto con mezzi del gioco normale: libri scritti, scambi dei villici, mappe, oggetti addosso ai capi. Una sola
eccezione, il passaggio alla Dimensione X, che usa una funzione del datapack `sottosopra`.

* **Pericolo** (`cimeli.py`): da 1 a 5, secondo il tipo di luogo e la distanza dalla citta' di partenza (la piu' vicina
  al centro). Da qui dipendono vita e arma unica dei capi (il "cimelio"), e quanto pagano gli incarichi.
* **Nomi** (`nomi.py`): un solo elenco per tutto il mondo, luoghi e persone. `con("a", nome)` mette l'articolo.
* **Incarichi** (`incarichi.py`): facili vicino alla partenza, difficili lontano; i tipi si alternano.
* **Storie** (`storie.py`): una per castello o fortezza, 16 trame. Comincia da un cantastorie in piazza, passa per
  quattro-sei luoghi (in ognuno un libro e la mappa per il successivo) e finisce col nemico. I piu' vicini, fino a
  sette, danno una Gemma della Corona.
* **La Corona**: la Corona Spenta sta addosso al re del castello piu' lontano. Il Custode, nella citta' di partenza, la
  rifa' con le gemme. Il forziere del re contiene l'Occhio del Re.
* **Il Varco** (`varchi.py`, solo con il Sottosopra): cornice di portale dell'End con undici occhi su dodici, vicino al castello del
  re. Di qua e' murato; nel Sottosopra e' aperto. Con l'Occhio del Re si passa nella Dimensione X.
* **La Dimensione X** (`end.py`): si arriva su un'isola collegata dai ponti alla cittadella di Vecna. Il suo Cuore vale
  l'ultima ricompensa del Custode. Dietro il mastio, la Porta dell'Alba riporta a casa. L'isola del drago non si tocca.
* **Il Sottosopra** (`sottosopra.py`): la stessa mappa, chunk per chunk, coi materiali del Nether. Gli oggetti unici
  restano solo nel mondo di sopra.
* **Il leggio del Varco**: accanto alla cornice, nei due mondi, un libro dice che manca un occhio, chi lo tiene e dove.
* **I portali** (`punti.py`): a mondo scritto si compila l'elenco `poi` dei portali, di sopra e nel Sottosopra. Senza, i
  server derivati da Paper non li riconoscono e ne costruiscono un secondo accanto.
* **Luoghi rari** (`siti.py`): si piazzano per primi i tipi che trovano meno posto.

Controlli: `--collaudo` sul piano (nomi doppi, oggetti senza un posto, storie incomplete) e, a mondo scritto,
`python esempi/verifica_avventure.py mondi/<nome>`, che legge i file del mondo e li confronta col piano.
