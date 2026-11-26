# Piano: portare tutto nel concept e nel viewer (2026-11-20)

Obiettivo: ogni struttura che il generatore mette nel mondo ha **un concept approvato, una scheda con materiali
bloccati da test, una voce nel viewer e un codice nostro** (niente modelli di terzi). Elenco completo in `PROPOSTE.md`.

## Il ciclo per ogni struttura (invariato, metodo v2)
1. Gemini: `concept.jpg` + `scheda.md` (tabella regione -> blocco, nomi universali verificati con PyMCTranslate, misure).
2. Claude: **doppia lettura** (prima l'immagine, poi la scheda), costruzione in `genworld/`, test dei materiali
   (`tests/test_concept.py`), voce nel viewer (`strumenti/esporta_struttura.py`), registro + STATO + CANALE, commit.
3. Alessio: guarda il viewer, dice cosa non torna; correzioni; si approva.
4. Solo a fine fase: una rigenerazione del mondo (4 h 40 per l'Italia) e prova in gioco.

## Fasi e ordine
| Fase | Contenuto | Richiesta a Gemini | Per me | Esito |
|---|---|---|---|---|
| **0** (subito) | Santuario | gia' fatta | riaccendere in `siti.TIPI_SPENTI` | santuario in viewer e nel mondo |
| **1: citta'** | arredi (lampione, campana, fontana, pozzo, braciere, panchina, piazzetta, giardino), banchi del mercato | 1 voce: sheet di arredi in un'immagine sola + banchi | `arredi.py`, `edifici.Banco` | citta' coerenti col concept |
| **2: campagna** | bordo strada (miliare, santella, carovana), **case isolate** nuove (fattoria, casa sull'albero, maniero) | 1 voce con 4 immagini | `bordostrada.py`, `isolate.py` (da riscrivere senza template) | strade vive, campagna ripopolata |
| **3: grandi** | fortezza isolata, castello in rovina, rovina con cripta, megaliti, ingresso miniere, vulcano | una immagine per voce | `fortezze.py`, `castello.py`, `dungeon.py`, `ruderi.py`, `miniere.py`, `vulcani.py` | luoghi principali nostri |
| **4: luoghi** | strega, tempio sommerso, torre del segnale, labirinto, arena, grotta, capanno di pesca, radura, stazione, museo | una per voce | `siti.py` (`disegna_*`) | tutti i siti nostri |
| **5: mura** | varco, ponte, torri piccole, torrioni, parapetto (fatti a mano) | immagini dai tuoi disegni | gia' in `motore.py`: solo viewer + test | mura nel viewer |
| **6: di terzi** | molo, faro, navi, cimitero, portale, castello monumentale, locomotiva | una per voce | `porti.py`, `monumenti.py`, `avamposti.py`, `ferrovie.py` | tolti tutti i template |
| **7: espansione & ricchezza** | relitto marino, rovine sommerse, piramide deserto (scheletri e trappole), tempio/fortezza giungla (pietra e liane), casa fungo nei boschi, porto con pontili e gru, grande Stonehenge con cripta + arricchimento forzieri/accessori sui 3 castelli e siti | `concept.jpg` + `interno.jpg` + `scheda.md` v3 | `siti.py`, `porti.py`, `ruderi.py`, `fortezze.py`, `castello.py`, `monumenti.py`, `bauli.py` | mondo ricco di esplorazione subacquea, desertica, tropicale e silvana |

Le fasi 1-2 sono le piu' visibili (ogni villaggio) e vengono prima; 3-4 sono luoghi sparsi; 5-6 chiudono il lavoro.

## Come lavoriamo in parallelo
- Gemini fa i concept **a lotti** (una voce nel CANALE con piu' strutture), io costruisco mentre lui prepara il lotto
  dopo: cosi' nessuno aspetta. Un lotto = una fase.
- Ogni struttura e' un commit separato con test; il viewer si ricarica con Ctrl+F5.
- Ogni fine fase: aggiornare STATO e PROPOSTE; solo a fine fase 2 e a fine fase 4 rigenero il mondo per provare.

## Rischi e decisioni aperte
- **Case isolate:** oggi non nascono; vanno riscritte come costruzioni procedurali (piu' lavoro di una casa normale).
- **Locomotiva a vapore:** e' un modello di terzi (Steamtrain): serve un concept anche per il treno, oppure restare con il modello.
- **Navi, molo, faro:** costruzioni complesse (navi su acqua); da valutare se vale la pena sostituirle.
- **Tempi di rigenerazione:** 4 h 40 per l'Italia; meglio meno rigenerazioni possibile.
- **Fedelta':** l'immagine e' il contratto; niente "fedele al concept" senza confronto visivo (accordo fedelta').

## Definizione di "fatto" per una struttura
Concept approvato, scheda con materiali bloccati, test verde, voce nel viewer controllata, registro delle differenze,
riga in STATO.md, nessun blocco sospeso (verificato in viewer e in gioco).
